"""S118 — S3-G01-G5a: East Asia gap-filling after 1500, part 1: Tümed, Zhou (Wu Sangui), Fujian (Geng Jingzhong), Pingnan Guo, Yettishar,
the Chinese Soviet Republic, and the screening records of the period.
PROPOSED 2026-11-11. Report notes/sessions/2026-11-11-S118-G01-G5a.md. Template: changes/S117_G01_G4f.py.

G5 split by size (S118): G5a (this) = the five adds of the S86 plan, the Three Feudatories' companions and the S86 records; G5b = the
Khalkha khanates and the Second East Turkestan Republic (screening defers C153, C169), the Xinjiang regimes of 1864 (Kucha, Khotan, the Ili
sultanate, Urumqi) and the Ming–Qing era-name sweep.

This script:
  1. Tümed (Altan Khan and the Shunyi wang) 1542/1551–1628/1632 — add (D1 start, D2 end).
  2. Zhou (Wu Sangui) 1673/1678–1681 — add (D3 start); Shang Zhixin, Wang Fuchen and Sun Yanling recorded i5_v3 (they took Wu's titles).
  3. Pingnan Guo (Du Wenxiu) 1856–1873 — add; Ma Dexin's Kunming (1863) recorded i3.
  4. Yettishar 1865–1877 — add (two phases: the khoja khans under Yakub Beg, then Yakub Beg as Badaulet).
  5. Chinese Soviet Republic 1931–1937/1934 — add (D5 end).
  6. Fujian (Geng Jingzhong) 1674–1676 — D4: add under the S114 D4 a rule, or record i1.
  7. Records of the S86 screening (C160, C162, C165, C166, C168, C171) and the Fujian People's Government (noticed).
  8. Flags: Yettishar's Ottoman flag (1873–1877) and the CSR's national flag (1934–1937); Xuhui runs fetch_media.py.

Switches (recommendation first):
  D1 'a' Tümed from 1542 (Gün Bilig's death: Altan leader of the Right Wing, at war with the Ming and the khagan on his own account; nominal
     start: the 1530s, Altan's Kokonor wars under his brother the jinong) | 'b' from 1551 (Darayisung's compromise and the title Gegeen Khan).
  D2 'a' Tümed to 1628 (Ligdan Khan took Köke Khota in the tenth month of 1627 and destroyed the Shunyi wang's regime in 1628; nominal end
     1632, Ombu's submission to the Later Jin) | 'b' to 1632 (Ombu's submission; Ligdan's conquest in the note).
  D3 'a' Zhou from 1673 (Wu Sangui proclaimed himself King of Zhou and counted 1674 as Zhou year 1) | 'b' from 1678 (emperor at Hengzhou;
     nominal start 1673).
  D4 'a' Fujian (Geng Jingzhong) 1674–1676 added (S114 D4 a: his own army, administration and coin, allied with but not appointed by Wu) |
     'b' recorded i1 (an ally inside Wu Sangui's revolt that never proclaimed a state).
  D5 'a' CSR to 1937 (formal dissolution, 22 September 1937; the Northwest Office at Bao'an and Yan'an carried the state after the Long March) |
     'b' to 1934 (the loss of the Central Soviet and the start of the Long March; Britannica dates the Jiangxi Soviet 1931–34; nominal end 1937).

Run from the repo root:  python changes/S118_G01_G5a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S118_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S118')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
NYUAN, MING, QING, TUNGNING, ROC, JAPAN, OTTOMAN, RUSSIA, KOKAND = ('P00663', 'P00664', 'P00831', 'P00826', 'P01062', 'P01032', 'P00621',
                                                                   'P00600', 'P00863')
MS327, QSG474, BRIT, CLIO, FOTW = 'mingshi327_ws', 'qingshigao474_ws', 'britannica', 'cliopatria', 'fotw'
DATE = '2026-11-11'

WS_NOTE = 'Read in the built-in browser on 2026-11-11 through the Wikisource API (the web fetch tool cannot reach zh.wikisource)'
d.add_source(MS327, 'Zhang Tingyu et al., Ming shi (明史), ch. 327, Foreign states 8: the Tatars (外國八·韃靼), read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/明史/卷327', DATE, WS_NOTE + ': Altan made Shunyi wang (1571); his death (Wanli 10, 1582); Huang Taiji '
             '(Sengge, renamed Qiqingha) invested and dead three years later; Chürüke (Chelike) succeeded in 1587; Bushugtu invested in 1613, by then '
             'master of only twelve tribes outside Shanxi and Datong; Ligdan (Hudun Tu) of the Chahar')
d.add_source(QSG474, 'Zhao Erxun et al., Qing shi gao (清史稿), ch. 474, Biographies 261: Wu Sangui, Geng Jingzhong, Shang Zhixin, Sun Yanling '
             '(吳三桂、耿精忠、尚之信、孫延齡), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/清史稿/卷474', DATE,
             WS_NOTE + ': Wu Sangui King of Zhou and Generalissimo (Kangxi 12/11, 1673), Zhou year 1 (1674), coin Liyong; emperor at Hengzhou with the '
             'era Zhaowu (1678), death; Wu Shifan (Honghua); Geng Jingzhong\'s revolt (Kangxi 13/3, 1674), title Generalissimo, coin Yumin, surrender '
             '(1676); Shang Zhixin and Sun Yanling under Wu\'s titles')

# ------------------------------------------------------------------ vocabulary
d.add_term('titles', source=W + ';' + QSG474, id='title.dayuanshuai', en='Generalissimo', zh='大元帅', parent='',
           note_en='Supreme military title taken by a rebel ruler as head of his state (Wu Sangui\'s 天下都招讨兵马大元帅, Du Wenxiu\'s 总统兵马大元帅)',
           note_zh='起事君主为一国之首所称之最高军号（吴三桂天下都招讨兵马大元帅、杜文秀总统兵马大元帅）', gender='m', rank_note='')
d.add_term('titles', source=W + ';' + MS327, id='title.khatun', en='Khatun', zh='哈屯', parent='',
           note_en='Consort of a Mongol khan; used for a khan\'s widow who held power', note_zh='蒙古汗之妻；亦指掌权之汗孀', gender='f', rank_note='')
d.add_term('ethnic_groups', source=W, id='eth.hui', en='Hui', zh='回', parent='eth.sinitic_peoples', level='people', wikidata='',
           note_en='Chinese-speaking Muslims (the Hui of the Qing sources)', note_zh='操汉语之穆斯林（清代文献之回民）')
def place(pid, en, zh, men, mzh, nen, nzh, req, country='CHN', src=W):
    # coordinates left empty so that fetch_wikidata.py fills them (S116a lesson); '~' = coordinates only
    d.add_term('places', source=src, id=pid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=country, note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid, req)
place('place.fengzhou_tan', 'Fengzhou plain', '丰州滩', 'Hohhot', '呼和浩特',
      'The Tümed plain (Fengzhou plain) north of the Yellow River bend, Altan Khan\'s pastures and Chinese farm settlements (banshen) before the '
      'walled city was built; the point is that of Hohhot (approximate).',
      '黄河河套以北之土默川（丰州滩），筑城以前俺答汗之牧地与汉人板升；坐标取呼和浩特（近似）。', '~Hohhot')
place('place.guihua', 'Köke Khota (Guihua)', '库库和屯（归化城）', 'Hohhot', '呼和浩特',
      'The city built by Altan Khan and Jönggen Qatun (1572), named Guihua by the Ming (1575).', '俺答汗与三娘子所筑之城（1572年），明赐名归化（1575年）。',
      'Hohhot')
place('place.hengzhou', 'Hengzhou (Dingtian)', '衡州（定天府）', 'Hengyang', '衡阳',
      'Wu Sangui\'s imperial seat in 1678, renamed Dingtian; the point is that of Hengyang (approximate).', '1678年吴三桂称帝之所，改名定天府；坐标取衡阳（近似）。',
      '~Hengyang')
place('place.dali_pingnan', 'Dali', '大理', 'Dali City', '大理市',
      'Dali, Du Wenxiu\'s capital (1856–1873); the point is that of Dali City (approximate).', '大理，杜文秀之都（1856—1873年）；坐标取大理市（近似）。',
      '~Dali City')
place('place.kashgar', 'Kashgar', '喀什噶尔', 'Kashgar', '喀什',
      'Kashgar, Yettishar\'s capital (1865–1877); the coordinates only, since the item is stored on place.shule.', '喀什噶尔，哲德沙尔之都（1865—1877年）；仅取坐标，其数据项已存于place.shule。',
      '~Kashgar')
place('place.ruijin', 'Ruijin', '瑞金', 'Ruijin', '瑞金', 'The capital of the Chinese Soviet Republic (1931–1934).', '中华苏维埃共和国首都（1931—1934年）。', 'Ruijin')
if SW['D5'] == 'a':
  place('place.baoan', 'Bao\'an', '保安', 'Zhidan County', '志丹县', 'Bao\'an, seat of the Communist centre in 1936; the point is that of Zhidan County '
      '(approximate).', '保安，1936年中共中央驻地；坐标取志丹县（近似）。', '~Zhidan County')
if SW['D5'] == 'a':
  place('place.yanan', 'Yan\'an', '延安', 'Yan\'an', '延安', 'Seat of the Communist centre from January 1937.', '1937年1月起中共中央驻地。', 'Yan\'an')

# ------------------------------------------------------------------ helpers (as S117)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='CHN'):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.khan', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W, acting='false'):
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
TECH_C = C_('The ordinary technology of its region and time.', '其地其时通行之技术。')
def han_attrs(pid, s, e, src, cert_rel='probable', nrel='State rites of the Qing order kept; no cult of its own is recorded',
              nrel_zh='沿用清朝之祀典；未见其自有之崇祀'):
    attr(pid, 'ethnic_group', 'eth.han', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.chinese', 'official', s, e, primary='false', nen='Spoken language of the administration', nzh='官府口语')
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, nen='Written administration in Literary Chinese', nzh='以文言文书面行政')
    attr(pid, 'religion', 'rel.chinese_folk_religion', 'official', s, e, cert=cert_rel, src=src, nen=nrel, nzh=nrel_zh)
    attr(pid, 'ideology', 'ideo.confucianism', 'official', s, e, cert='probable', src=src,
         nen='Ming-style dress, offices and examinations restored', nzh='恢复明制衣冠、官制与科举')

# ================================================================== 1. Tümed, 1542/1551–1628/1632 (D1, D2)
SRC_T = W + ';' + MS327 + ';' + BRIT
START_T = 1542 if SW['D1'] == 'a' else 1551
END_T = 1628 if SW['D2'] == 'a' else 1632
t_start_en = ('From 1542 (S118 D1 a): after the death of his elder brother Gün Bilig, the jinong of the Right Wing, Altan Khan, who held the Tümed as '
              'his patrimony, became the de facto leader of the Right Wing (enwiki, zhwiki; Britannica: chief from 1543) and made his own wars and '
              'demands on the Ming (raids of 1542; besieged Beijing, 1550) and on the khagan, whom he drove east after 1547; in 1551 Darayisung granted '
              'him the title Gegeen Khan in a compromise. Nominal start: the 1530s (Altan\'s Kokonor wars of 1532 and 1534 and his raids from 1529, '
              'fought under the jinong). ') if SW['D1'] == 'a' else (
              'From 1551 (S118 D1 b): the khagan Darayisung, driven east by Altan Khan after 1547, made a compromise with him and granted him the '
              'title Gegeen Khan, recognising his rule over the Right Wing. Nominal start: 1542 (Altan leader of the Right Wing after the death of his '
              'brother the jinong Gün Bilig). ')
t_start_zh = ('自1542年起（S118 D1 a）：其兄右翼济农衮必里克卒后，世领土默特之俺答汗成为右翼实际首领（英文、中文维基；大英百科作1543年为首领），'
              '自行对明（1542年入寇；1550年围北京）及蒙古大汗用兵，1547年后逐大汗东迁；1551年打来孙汗妥协，授以格根汗之号。名义起始：1530年代'
              '（俺答于1532、1534年两征青海，1529年起寇边，皆在济农之下）。') if SW['D1'] == 'a' else (
              '自1551年起（S118 D1 b）：1547年后为俺答所逼东迁之打来孙汗与之妥协，授以格根汗之号，承认其统治右翼。名义起始：1542年（其兄济农衮必里克卒，'
              '俺答为右翼首领）。')
t_end_en = ('Ends 1628 (S118 D2 a): Ligdan Khan of the Chahar took Köke Khota in the tenth month of 1627 after beating the Tümed and Yongshiyebu at '
            'Zhaocheng, Bushugtu fled to the Ordos, and in the ninth month of 1628 the Shunyi wang\'s regime ("Great Ming Golden State") came to an end '
            '(zhwiki); the Ming transferred the Tümed subsidies to the Chahar. Nominal end: 1632 (Bushugtu\'s son Ombu submitted to Hong Taiji of the '
            'Later Jin; in 1636 the remaining Tümed were made two banners under Qing officers).') if SW['D2'] == 'a' else (
            'Ends 1632 (S118 D2 b): Ligdan Khan of the Chahar took Köke Khota in 1627 and broke the Shunyi wang\'s regime in 1628, but when Hong Taiji '
            'drove Ligdan west in 1632, Bushugtu\'s son Ombu submitted to the Later Jin; in 1636 the remaining Tümed were made two banners under Qing '
            'officers.')
t_end_zh = ('1628年而止（S118 D2 a）：察哈尔林丹汗于1627年十月召城之战败土默特、永谢布联军，取库库和屯，卜失兔西逃河套，1628年九月顺义王政权（“大明金国”）亡'
            '（中文维基）；明以土默特之市赏转予察哈尔。名义终止：1632年（卜失兔之子俄木布降后金皇太极；1636年残部编为左右二翼，由清官统辖）。') if SW['D2'] == 'a' else (
            '1632年而止（S118 D2 b）：察哈尔林丹汗1627年取库库和屯，1628年顺义王政权瓦解；1632年皇太极逐林丹汗西走，卜失兔之子俄木布降后金；'
            '1636年残部编为左右二翼，由清官统辖。')
TUM = newp('tumed', fields={'name_en': 'Tümed', 'name_zh': '土默特', 'founder_en': 'Altan Khan', 'founder_zh': '俺答汗', 'enwiki': 'Tumed'},
    spans=[{'start': START_T, 'end': END_T, 'certainty': 'probable', 'source': SRC_T,
            'note_en': t_start_en +
                       'Altan ruled from the Fengzhou plain north of the Yellow River bend, where Chinese refugees and White Lotus followers farmed in '
                       'walled settlements (banshen) under Zhao Quan; he took Karakorum (1552), drove the Oirat west, and his sons held the Kokonor '
                       'pastures (Ming shi ch. 327). After his grandson\'s defection (1570) he made peace with the Longqing court: he was invested as '
                       'Shunyi wang (1571) and eleven border markets opened; the title was a nominal tie that left him his own army, wars and pastures '
                       '(Lattimore, via enwiki). He and Jönggen Qatun built Köke Khota (1572; named Guihua by the Ming, 1575), and in 1578 he met Sonam '
                       'Gyatso in Kokonor, gave him the title Dalai and made the Gelug teaching the religion of his realm (Britannica). His successors '
                       'Sengge Düüreng (1582–1585/86), Namudai Sechen (Chürüke, 1587–1607) and Bushugtu (from 1607; invested 1613) kept the Ming title, '
                       'with Jönggen Qatun ("Lady Zhongshun") holding the army\'s tally for three of them; after her death the tribes no longer obeyed '
                       'the khan (Ming shi). ' + t_end_en + ' Labelled "Tümed" (enwiki "Tumed", the people; Cliopatria "Tümed"); zhwiki calls the '
                       'khanate "Great Ming Golden State" (大明金国). Evidence tier A: the Ming records of Altan from 1542 (Ming shi ch. 327).',
            'note_zh': t_start_zh +
                       '俺答居黄河河套以北之丰州滩，汉人流民与白莲教徒在赵全等率领下于板升筑堡耕种；1552年取哈剌和林，逐瓦剌西去，诸子据青海牧地（《明史》卷三百二十七）。'
                       '1570年其孙把汉那吉降明后，与隆庆朝议和：1571年受封顺义王，开边市十一处；王号为名义羁縻，其军队、征战与牧地仍自主（拉铁摩尔，据英文维基）。'
                       '与三娘子筑库库和屯（1572年；1575年明赐名归化），1578年会索南嘉措于青海，上达赖之号，奉格鲁派为国教（大英百科）。其后辛爱黄台吉（1582—1585/86年）、'
                       '扯力克（1587—1607年）、卜失兔（1607年起；1613年受封）相继袭顺义王，三娘子（忠顺夫人）历配三王、主兵柄；三娘子卒后诸部不听号令（《明史》）。'
                       + t_end_zh + '标作“土默特”（英文维基 Tumed，族名；Cliopatria “Tümed”）；中文维基称其汗国为“大明金国”。证据等级A：《明史》卷三百二十七自1542年起之俺答记载。'}],
    phases=[P(START_T, 1571, 'Altan Khan\'s wars', '俺答汗征战时期',
              f'From Altan Khan\'s leadership of the Right Wing ({START_T}): raids on the Ming and the siege of Beijing (1550), the capture of Karakorum '
              'and the Kokonor wars, until the peace with the Ming (1571).',
              f'自俺答汗领右翼（{START_T}年）起：寇明、围北京（1550年），取哈剌和林、征青海，至与明议和（1571年）。'),
            P(1571, END_T, 'Shunyi wang and the tribute markets', '顺义王与通贡互市',
              'From the peace with the Ming (1571), marked by Altan Khan\'s investiture as Shunyi wang: the border markets, Köke Khota, the Gelug '
              'conversion (1578) and the succession of the Shunyi wang, until ' +
              ('Ligdan Khan\'s conquest (1628).' if SW['D2'] == 'a' else 'Ombu\'s submission to the Later Jin (1632).'),
              '自与明议和（1571年，以俺答受封顺义王为标志）起：互市、库库和屯、皈依格鲁派（1578年）与顺义王之承袭，至' +
              ('林丹汗之征服（1628年）。' if SW['D2'] == 'a' else '俄木布降后金（1632年）。'))],
    src=SRC_T, reason=f'Tümed {START_T}–{END_T}, Altan Khan\'s khanate (screening C152; S118 D1 {SW["D1"]}, D2 {SW["D2"]})')
add(TUM, 'Altan Khan', '俺答汗', START_T, 1582, alt_en='Anda; Tösheetü Sechen Khan; Gegeen Khan', alt_zh='阿勒坦汗；土谢图彻辰汗；格根汗', src=SRC_T,
    nen='Second son of the jinong Bars Bolud; Gegeen Khan from Darayisung (1551); Shunyi wang from the Ming (1571); died 13 January 1582 (Wanli 9/12/19)',
    nzh='济农巴尔斯博罗特次子；1551年打来孙授格根汗之号；1571年明封顺义王；1582年1月13日（万历九年十二月十九日）卒')
add(TUM, 'Sengge Düüreng', '辛爱黄台吉', 1582, 1586, ep='circa', cert='disputed', alt_en='Huang Taiji; Qiqingha', alt_zh='黄台吉；乞庆哈', src=W + ';' + MS327,
    nen='Altan\'s eldest son; invested as Shunyi wang and renamed Qiqingha (1582); died three years after his investiture (Ming shi; zhwiki 1586)',
    nzh='俺答长子；1582年封顺义王，改名乞庆哈；“立三岁而死”（《明史》；中文维基作1586年）')
add(TUM, 'Namudai Sechen', '扯力克', 1587, 1607, alt_en='Chürüke; Chelike', alt_zh='那木大；撦力克', src=W + ';' + MS327,
    nen='Son of Sengge; succeeded in the spring of 1587 (Ming shi; zhwiki 1586); married Jönggen Qatun; died 15 May 1607 (zhwiki)',
    nzh='辛爱之子；1587年春嗣（《明史》；中文维基作1586年）；娶三娘子；1607年5月15日卒（中文维基）')
add(TUM, 'Bushugtu', '卜失兔', 1607, END_T if SW['D2'] == 'a' else 1628, ep='circa' if SW['D2'] == 'b' else '', cert='disputed',
    alt_en='Boshoqtu', alt_zh='博硕克图', src=W + ';' + MS327,
    nen='Grandson of Namudai; claimed the throne in 1607 against Jönggen Qatun\'s candidate Sunang, married her in 1611 and was invested by the Ming '
        'on 25 July 1613; fled to the Ordos when Ligdan took Köke Khota (1627) and died in the late 1620s',
    nzh='扯力克之孙；1607年争位，三娘子立其孙素囊相抗，1611年与三娘子合婚，1613年7月25日明封顺义王；1627年林丹汗取库库和屯，西走河套，1620年代末卒')
add(TUM, 'Jönggen Qatun', '三娘子', 1607, 1611, role='regent', title='title.khatun', cert='probable', src=W + ';' + MS327,
    nen='Altan\'s widow ("Lady Zhongshun"), wife of three Shunyi wang; held the army\'s tally and the seal and withheld them from Bushugtu until 1611',
    nzh='俺答之妻（忠顺夫人），历配三王；掌兵符印信，至1611年始交卜失兔')
if SW['D2'] == 'b':
    add(TUM, 'Ombu', '俄木布', 1628, 1632, sp='circa', cert='disputed', src=W,
        nen='Son of Bushugtu; led the remaining Tümed after Ligdan\'s conquest and submitted to Hong Taiji (1632); later deprived of his rank',
        nzh='卜失兔之子；林丹汗征服后领土默特余众，1632年降皇太极；后以罪废爵')
attr(TUM, 'ethnic_group', 'eth.mongol', 'ruling', START_T, END_T, src=W)
attr(TUM, 'ethnic_group', 'eth.han', 'minor', max(1550, START_T), END_T, primary='false', cert='disputed', src=W + ';' + MS327, sp='circa',
     nen='Chinese refugees and captives in the banshen settlements of the Fengzhou plain (tens of thousands by the 1560s; share estimated)',
     nzh='丰州滩板升之汉人流民与俘户（1560年代已数以万计；比例为估计）')
attr(TUM, 'language', 'lang.mongolian', 'official', START_T, END_T, src=W, nen='Mongolian in the Uyghur-derived script (the Altan Khan chronicle)',
     nzh='以回鹘式蒙古文书写（《阿勒坦汗传》）')
attr(TUM, 'religion', 'rel.tengrism', 'official', START_T, 1578, primary='false', cert='probable', src=W,
     nen='Mongol shamanic religion until the Gelug conversion (ongghon images and blood sacrifice, abolished in 1578)', nzh='皈依格鲁派前之蒙古萨满信仰（翁衮与血祭，1578年废）')
attr(TUM, 'religion', 'rel.vajrayana_buddhism', 'official', 1578, END_T, src=W + ';' + BRIT,
     nen='Gelug Buddhism from Altan\'s meeting with Sonam Gyatso (1578); the 4th Dalai Lama was Altan\'s great-grandson (1589)',
     nzh='1578年俺答会索南嘉措后奉格鲁派；四世达赖喇嘛为俺答之曾孙（1589年）')
attr(TUM, 'government_type', 'gov.confed.tribal', '', START_T, END_T, src=W + ';' + BRIT,
     nen='A Chinggisid khan over the twelve Tümed tribes, with a Chinese-style secretariat of deserters at the Fengzhou plain (Britannica)',
     nzh='黄金家族之汗统十二土默特，于丰州滩设由汉人降者组成之汉式衙署（大英百科）')
attr(TUM, 'capital', 'place.fengzhou_tan', 'seat', START_T, 1572, primary='false', src=W, nen='Camps and banshen of the Fengzhou plain before the city',
     nzh='筑城以前丰州滩之营帐与板升')
attr(TUM, 'capital', 'place.guihua', 'seat', 1572, END_T if SW['D2'] == 'b' else 1627, src=W + ';' + BRIT,
     nen='Köke Khota (Guihua) from 1572; taken by Ligdan in 1627', nzh='1572年起库库和屯（归化城）；1627年为林丹汗所取')
d.add_relation(TUM, NYUAN, 'vassal_of', start=START_T, end=1628, certainty='probable', source=W,
               note_en='Nominal: the Chahar khagan kept the supreme title (Darayisung to Ligdan); Altan and his heirs made their own wars and treaties',
               note_zh='名义：察哈尔大汗保有最高汗号（打来孙至林丹汗）；俺答及其后嗣自行征战议和')
d.add_relation(TUM, MING, 'vassal_of', start=1571, end=1628, certainty='certain', source=MS327 + ';' + BRIT,
               note_en='Nominal: the Shunyi wang title and tribute markets (Lattimore: "more or less mutually beneficial")',
               note_zh='名义：顺义王号与通贡互市（拉铁摩尔：大体互利）')
d.add_relation(TUM, NYUAN if SW['D2'] == 'a' else QING, 'merged_into', start=END_T, certainty='probable', source=W,
               note_en='Ligdan Khan of the Chahar conquered the Tümed' if SW['D2'] == 'a' else 'Ombu submitted to Hong Taiji',
               note_zh='察哈尔林丹汗征服土默特' if SW['D2'] == 'a' else '俄木布降皇太极')
if SW['D1'] == 'a':
    d.link_event('E00593', TUM, role='party', source=W + ';' + BRIT, note_en='Altan Khan besieged Beijing', note_zh='俺答汗兵临北京')
ev('Altan Khan\'s investiture', '俺答封贡', 'evt.treaty', 1571, 1571, [(TUM, 'party', 'phase'), (MING, 'party')],
   'After Altan\'s grandson Daiching Ejei defected, the Longqing court invested Altan as Shunyi wang and opened border markets in exchange for Zhao Quan '
   'and the other Chinese plotters.', '俺答之孙把汉那吉降明后，隆庆朝封俺答为顺义王，开边市互市，换回赵全等叛人。', src=W + ';' + MS327 + ';' + BRIT)
ev('Altan Khan\'s meeting with Sonam Gyatso', '仰华寺会晤', 'evt.conversion', 1578, 1578, [(TUM, 'party')],
   'At Kokonor Altan gave Sonam Gyatso the title Dalai and received the title of Chakravartin khan; the Tümed adopted Gelug Buddhism and abolished blood '
   'sacrifice.', '俺答于青海仰华寺上索南嘉措“达赖喇嘛”之号，受“转千金法轮咱克喇瓦尔第彻辰汗”之号；土默特奉格鲁派，废血祭。', src=W + ';' + BRIT)
ev('Ligdan Khan\'s conquest of the Tümed', '林丹汗西征土默特', 'evt.invasion', 1627, 1628,
   [(TUM, 'affected', 'end' if SW['D2'] == 'a' else ''), (NYUAN, 'party')],
   'Ligdan Khan beat the Tümed and Yongshiyebu at Zhaocheng, took Köke Khota and drove Bushugtu to the Ordos; the Shunyi wang\'s regime ended in 1628.',
   '林丹汗召城之战败土默特、永谢布，取库库和屯，卜失兔西走河套；1628年顺义王政权亡。', src=W)
if SW['D2'] == 'b':
    ev('Submission of the Tümed to the Later Jin', '土默特降后金', 'evt.invasion', 1632, 1632, [(TUM, 'affected', 'end'), (QING, 'party')],
       'On Hong Taiji\'s campaign against Ligdan Khan, Ombu submitted with the remaining Tümed of Köke Khota.', '皇太极征林丹汗，途经土默川，俄木布率余众降。', src=W)
NO_EST_T = ('No count survives; Cliopatria\'s "Tümed" (2,616 thousand km², 1552–1581) draws Altan\'s raiding range over western Mongolia and the Oirat '
            'lands, and its 1582–1699 shape is the Kokonor, so it is not used (D11). ')
NO_EST_TZ = '无户口可考；Cliopatria之“Tümed”（1552—1581年261.6万平方公里）包括俺答兵锋所及之蒙古西部与瓦剌之地，1582—1699年之形状则为青海，故不用（D11）。'
M(ids(TUM)[0], 800, 1560, W + ';' + MS327 + ';' + CLIO, 0.4, 1560,
  'Estimate at 1560: the Tümed lands from the Great Wall to the Gobi and the Kokonor pastures of Altan\'s sons (about 800 thousand km²); the Ordos under '
  'its own jinong is not counted (§7b). Population: the Ming counted Altan\'s own following at "over 100,000", with 30,000 picked horsemen, besides '
  'the Chinese of the banshen and the Kokonor camps. ' + NO_EST_T,
  '1560年之估计：长城以北至戈壁之土默特地与俺答诸子之青海牧地（约80万平方公里）；鄂尔多斯自有济农，不计（§7b）。人口：明人称俺答“有众十馀万，精锐者可三万”，'
  '另有板升汉人与青海诸营。' + NO_EST_TZ)
M(ids(TUM)[1], 800, 1580, W + ';' + MS327 + ';' + CLIO, 0.5, 1580,
  'Estimate at 1580: as in 1560, with Köke Khota and the farming settlements grown under the peace (about 800 thousand km²); after 1607 the khan held only '
  'twelve tribes outside Shanxi and Datong (Ming shi). ' + NO_EST_T,
  '1580年之估计：同1560年，和议之下库库和屯与农业聚落渐盛（约80万平方公里）；1607年后汗仅辖山西、大同边外十二部（《明史》）。' + NO_EST_TZ)
rate(TUM, [dict(
    econ=C_('Pastoral wealth with Chinese farm settlements; markets refused, so goods taken by raids.', '游牧之富兼汉人板升农垦；互市被拒，以掳掠取物。'),
    mil=B_('Besieged Beijing (1550), took Karakorum, drove the Oirat west and conquered Kokonor.', '围北京（1550年），取哈剌和林，逐瓦剌，征青海。'),
    cult=C_('Steppe culture with Chinese and White Lotus refugees; no lasting works yet.', '草原文化兼汉人与白莲教流民；尚无传世之作。'),
    tech=TECH_C,
    gov=C_('A khan\'s camp with a Chinese-style secretariat of deserters (Britannica).', '汗帐兼由汉人降者组成之汉式衙署（大英百科）。'),
    soc=C_('Twelve Tümed tribes under one Chinggisid house, with Chinese settlers.', '黄金家族统十二土默特，兼有汉人移民。')),
  dict(
    econ=B_('Eleven border markets and Köke Khota made the Tümed a hub of steppe–Ming trade.', '十一处边市与库库和屯使土默特成为草原与明贸易之枢纽。'),
    mil=C_('Peace on the Ming border for decades; later tribes no longer obeyed the khan.', '明边数十年无战；后期诸部不听汗命。'),
    cult=B_('Brought Gelug Buddhism to the Mongols; named the Dalai Lama; translations into Mongolian.', '引格鲁派入蒙古；上达赖喇嘛之号；译经入蒙古文。'),
    tech=TECH_C,
    gov=C_('A khan\'s court at Köke Khota; disputed successions after 1607.', '库库和屯之汗廷；1607年后争位。'),
    soc=C_('Mongol tribes and Chinese farmers side by side; blood sacrifice abolished.', '蒙古诸部与汉人农户并居；废血祭。'))])
d.add_name(TUM, 'historiographic', 'Great Ming Golden State', '大明金国', start=str(START_T), end=str(END_T), source=W,
           note_en='zhwiki\'s name for the khanate of the Shunyi wang', note_zh='中文维基对顺义王汗国之称')
d.add_name(TUM, 'alternative', 'Shunyi wang', '顺义王', start='1571', end=str(END_T), source=MS327, note_en='The Ming title of its khans (1571–1628)',
           note_zh='其汗之明朝封号（1571—1628年）')
d.set_crosswalk(TUM, 'Tümed', relation='part', wikidata='Q3402317', source=CLIO,
                note_en='Cliopatria 1547–1699: its 1547–1581 shapes take in Altan\'s raiding range, the 1582–1699 shapes are the Kokonor; overlaps our years only in part',
                note_zh='Cliopatria 1547—1699年：1547—1581年之形状含俺答兵锋所及，1582—1699年则为青海；与本条年代部分重合')

# ================================================================== 2. Zhou (Wu Sangui), 1673/1678–1681 (D3)
SRC_Z = W + ';' + QSG474 + ';' + BRIT
START_Z = 1673 if SW['D3'] == 'a' else 1678
z_start_en = ('From 1673 (S118 D3 a): on 28 December 1673 (Kangxi 12/11/21) Wu Sangui, the feudatory Prince Pingxi of Yunnan and Guizhou, killed the '
              'governor Zhu Guozhi and rose as "King of Zhou and Generalissimo of All Under Heaven", restored Ming dress, and counted 1674 as Zhou year 1, '
              'with his own officials, coin (Liyong) and army (Qing shi gao ch. 474; zhwiki). Nominal start: 1662 (Wu\'s feudatory regime in Yunnan, '
              'with officials of his own choosing and a third of the empire\'s revenue, under the Qing). ') if SW['D3'] == 'a' else (
              'From 1678 (S118 D3 b): Wu Sangui proclaimed himself emperor of Zhou at Hengzhou on the first day of the third month (era Zhaowu). '
              'Nominal start: 1673 (King of Zhou and Generalissimo from Kangxi 12/11, with Zhou year 1 counted from 1674). ')
z_start_zh = ('自1673年起（S118 D3 a）：康熙十二年十一月二十一日（1673年12月28日），平西王吴三桂杀云南巡抚朱国治，自号“周王天下都招讨兵马大元帅”，蓄发易衣冠，'
              '以次年为周元年，自置官属，铸“利用”钱，统其军（《清史稿》卷四百七十四；中文维基）。名义起始：1662年（吴三桂藩镇云南，自选官吏，'
              '岁费占天下三分之一，仍属清）。') if SW['D3'] == 'a' else (
              '自1678年起（S118 D3 b）：吴三桂于三月朔在衡州称帝，国号周，改元昭武。名义起始：1673年（康熙十二年十一月自号周王天下都招讨兵马大元帅，以次年为周元年）。')
ZHO = newp('zhou', fields={'name_en': 'Zhou', 'name_zh': '周', 'qualifier_en': 'Wu Sangui', 'qualifier_zh': '吴三桂', 'founder_en': 'Wu Sangui',
                           'founder_zh': '吴三桂', 'wikidata': 'Q10920088'},
    spans=[{'start': START_Z, 'end': '1681', 'certainty': 'certain', 'source': SRC_Z,
            'note_en': z_start_en +
                       'By 1674 Yunnan, Guizhou, Hunan, Sichuan and Guangxi were his; Geng Jingzhong (Fujian), Wang Fuchen (Shaanxi) and Shang Zhixin '
                       '(Guangdong, 1676) joined the revolt, the last two under Wu\'s titles. Wu offered to divide China at the Yangtze through the Dalai '
                       'Lama (refused) and held the Yangtze line for four years, but lost ground after 1676. He proclaimed himself emperor at Hengzhou '
                       '(March 1678, era Zhaowu; Britannica: "Dazhou") and died on 2 October 1678; his grandson Wu Shifan was enthroned at Guiyang (era '
                       'Honghua) and fell back on Yunnan (1680). Ends 1681: Zhao Liangdong\'s army broke into Kunming and Wu Shifan killed himself in '
                       'December 1681. Labelled "Zhou (Wu Sangui)" (zhwiki 吴周; Britannica "Dazhou"); enwiki has no article of its own (its "Wu Zhou" is Wu '
                       'Zetian\'s), so the Wikidata item is zhwiki\'s (Q10920088).',
            'note_zh': z_start_zh +
                       '至1674年，云南、贵州、湖南、四川、广西皆入其手；耿精忠（福建）、王辅臣（陕西）、尚之信（广东，1676年）相继响应，后二者受吴之封号。吴三桂托达赖喇嘛请'
                       '划江而治（不许），相持长江四年，1676年后渐蹙。1678年三月在衡州称帝，改元昭武（大英百科作“大周”），同年10月2日卒；其孙吴世璠于贵阳即位，改元洪化，'
                       '退保云南（1680年）。1681年而止：赵良栋军攻入昆明，吴世璠于1681年12月自杀。标作“周（吴三桂）”（中文维基 吴周；大英百科 Dazhou）；英文维基无专条'
                       '（其“Wu Zhou”为武周），故用中文维基之数据项（Q10920088）。'}],
    phases=[P(START_Z, 1681, 'Wu Sangui and Wu Shifan', '吴三桂与吴世璠',
              (f'From Wu Sangui\'s rising as King of Zhou ({START_Z})' if SW['D3'] == 'a' else 'From Wu Sangui\'s proclamation as emperor at Hengzhou (1678)') +
              ': the war of the Three Feudatories on the Yangtze, the empire at Hengzhou and Wu Shifan\'s retreat to Yunnan, until the fall of Kunming '
              '(1681).',
              (f'自吴三桂称周王（{START_Z}年）起' if SW['D3'] == 'a' else '自吴三桂于衡州称帝（1678年）起') + '：三藩之乱相持长江、衡州称帝与吴世璠退保云南，至昆明陷落（1681年）。')],
    src=SRC_Z, reason=f'Zhou (Wu Sangui) {START_Z}–1681 (screening C157; S118 D3 {SW["D3"]})')
if SW['D3'] == 'a':
    add(ZHO, 'Wu Sangui', '吴三桂', 1673, 1678, title='title.king_wang', src=SRC_Z, alt_en='Generalissimo of All Under Heaven', alt_zh='天下都招讨兵马大元帅',
        nen='King of Zhou and Generalissimo from Kangxi 12/11 (December 1673); Zhou year 1 = 1674', nzh='康熙十二年十一月起称周王、天下都招讨兵马大元帅；以1674年为周元年')
add(ZHO, 'Wu Sangui', '吴三桂', 1678, 1678, title='title.emperor', src=SRC_Z, alt_en='Emperor Zhaowu', alt_zh='周太祖（昭武）',
    nen='Emperor of Zhou at Hengzhou from the first day of the third month of 1678 (era Zhaowu); died of dysentery on 2 October 1678 (Britannica)',
    nzh='1678年三月朔于衡州称帝，改元昭武；同年10月2日病卒（大英百科）')
add(ZHO, 'Wu Shifan', '吴世璠', 1678, 1681, title='title.emperor', src=SRC_Z, alt_en='Emperor Honghua', alt_zh='吴世璠（洪化）',
    nen='Grandson of Wu Sangui, enthroned at Guiyang (era Honghua from 1679); killed himself when Kunming fell (December 1681)',
    nzh='吴三桂之孙，于贵阳即位（1679年起改元洪化）；昆明陷落时自杀（1681年12月）')
han_attrs(ZHO, START_Z, 1681, SRC_Z)
attr(ZHO, 'government_type', 'gov.mon.absolute', '', START_Z, 1681, src=SRC_Z,
     nen='A military monarchy: king, then emperor, with a court of grand secretaries and six ministries and generals as provincial commanders',
     nzh='军事君主制：先称王后称帝，设大学士、六部，以诸将为各路总管')
attr(ZHO, 'capital', 'place.kunming', 'seat', START_Z, 1681, src=SRC_Z,
     nen='Kunming, the base of the realm; Wu himself directed the war from Changde and Hengzhou, and Wu Shifan was at Guiyang (1678–1680)',
     nzh='昆明为其根本；吴三桂亲驻常德、衡州督战，吴世璠居贵阳（1678—1680年）')
attr(ZHO, 'capital', 'place.hengzhou', 'seat', 1678, 1678, primary='false', src=SRC_Z, nen='Hengzhou, renamed Dingtian, the imperial seat of 1678',
     nzh='衡州，改称定天府，1678年之帝都')
d.add_relation(ZHO, QING, 'merged_into', start=1681, certainty='certain', source=SRC_Z, note_en='Kunming fell and Wu Shifan killed himself',
               note_zh='昆明陷落，吴世璠自杀')
d.link_event('E00690', ZHO, role='party', marks='start' if SW['D3'] == 'a' else '', source=SRC_Z,
             note_en='Wu Sangui\'s rising as King of Zhou began the revolt', note_zh='吴三桂称周王起兵，三藩之乱始')
ev('Wu Sangui\'s proclamation as emperor', '吴三桂衡州称帝', 'evt.succession', 1678, 1678, [(ZHO, 'party', 'start' if SW['D3'] == 'b' else '')],
   'Wu Sangui proclaimed himself emperor of Zhou at Hengzhou, renamed Dingtian, with the era Zhaowu, created nobles and held examinations; he died in '
   'the autumn.', '吴三桂于衡州称帝，国号周，改元昭武，以衡州为定天府，大封诸将，开科取士；同年秋卒。', src=SRC_Z)
ev('Fall of Kunming (1681)', '昆明之役（1681年）', 'evt.siege', 1681, 1681, [(ZHO, 'affected', 'end'), (QING, 'party')],
   'Three Qing armies from Hunan, Guangxi and Sichuan besieged Kunming; Zhao Liangdong\'s troops broke in and Wu Shifan killed himself.',
   '清军自湖南、广西、四川三路合围昆明；赵良栋军先入，吴世璠自杀。', src=SRC_Z)
Z_AY = 1675 if SW['D3'] == 'a' else 1678
M(ids(ZHO)[0], 1500 if SW['D3'] == 'a' else 1300, Z_AY, W + ';' + QSG474, 12 if SW['D3'] == 'a' else 9, Z_AY,
  ('Estimate at 1675:' if SW['D3'] == 'a' else 'Estimate at 1678 (about 1.3 million km² and 9 million people after the losses in Jiangxi, Shaanxi and Guangdong; at its 1675 height):') + ' Yunnan, Guizhou, Hunan, Sichuan and Guangxi, with parts of Shaanxi and Jiangxi held by commanders under Wu\'s titles (about 1.5 '
  'million km²; Cliopatria has no shape for Zhou, D11). Population: estimate for these provinces after the Ming–Qing wars (Qing registers counted taxed '
  'adult males only).',
  ('1675年之估计：' if SW['D3'] == 'a' else '1678年之估计（江西、陕西、广东既失，约130万平方公里、900万人；以下为1675年极盛时）：') + '云南、贵州、湖南、四川、广西，及受吴封号诸将所据之陕西、江西部分（约150万平方公里；Cliopatria无其形状，D11）。人口：明清之际战乱后诸省之估计'
  '（清册仅计纳丁）。')
rate(ZHO, [dict(
    econ=C_('Provincial revenues, mints and the tea-for-horse trade, strained by eight years of war.', '诸省赋入、铸钱与茶马互市，为八年战事所竭。'),
    mil=B_('Took and held south China for years; held the Yangtze line against the Qing until 1676.', '据有南方诸省多年；与清相持长江至1676年。'),
    cult=C_('Restored Ming dress and examinations; no lasting cultural mark.', '恢复明朝衣冠与科举；无持久之文化影响。'),
    tech=TECH_C,
    gov=C_('Court and ministries on the Ming model, but allies drifted away and surrendered.', '仿明设朝廷六部，然盟友离心相继降清。'),
    soc=C_('Han society of the south; little popular support for a former Qing collaborator.', '南方汉人社会；曾附清之吴三桂难得民心。'))])
d.add_name(ZHO, 'historiographic', 'Wu Zhou', '吴周', start=str(START_Z), end='1681', source=W, note_en='zhwiki title (Zhou of the Wu family)',
           note_zh='中文维基条目名（吴氏之周）')
d.add_name(ZHO, 'official', 'Great Zhou', '大周', start='1678', end='1681', source=BRIT + ';' + QSG474, note_en='The empire proclaimed at Hengzhou (Britannica "Dazhou")',
           note_zh='衡州所建之国号（大英百科 Dazhou）')
X(name_en='Guangdong under Shang Zhixin', name_zh='尚之信据广东', start=1676, end=1677, outcome='i5_v3', related_polity_id=ZHO, source=W + ';' + QSG474 + ';' + BRIT,
  reason_en='In the spring of 1676 Shang Zhixin confined his loyal father Shang Kexi and joined the revolt, taking from Wu Sangui the titles Generalissimo '
            'for Punitive Campaigns and Prince Fude, while Wu sent his own governor-general to Zhaoqing; within a year he seized Wu\'s governor and '
            'surrendered (1677). A commander under Wu\'s titles and supervision, without external action of his own (I5 V3), for about a year; part of the '
            'Zhou (S118).',
  reason_zh='1676年春尚之信围平南王府、罢其父尚可喜，投吴三桂，受招讨大将军、辅德亲王之号，吴三桂另遣董重民为两广总督驻肇庆；不及一年诱捕董重民降清（1677年）。'
            '受吴封号与监临之将领，无自主对外行动（I5 V3），约一年；属周（S118）。')
X(name_en='Shaanxi under Wang Fuchen', name_zh='王辅臣据陕西', start=1674, end=1676, outcome='i5_v3', related_polity_id=ZHO, source=W + ';' + QSG474,
  reason_en='Wang Fuchen, Qing commander at Pingliang, rose in December 1674 and took from Wu Sangui the post of Commander of the Eastern Route of Shaanxi '
            'and the rank of Generalissimo; besieged by Tuhai, he surrendered in 1676. A commander under Wu\'s appointment (I5 V3); part of the Zhou (S118).',
  reason_zh='平凉提督王辅臣1674年12月叛，受吴三桂陕西东路总管、大将军之职；为图海所围，1676年降。受吴委任之将领（I5 V3）；属周（S118）。')
X(name_en='Guangxi under Sun Yanling', name_zh='孙延龄据广西', start=1674, end=1677, outcome='i5_v3', related_polity_id=ZHO, source=W + ';' + QSG474,
  reason_en='Sun Yanling, commander of Kong Youde\'s old army at Guilin, joined the revolt in 1674 as Wu Sangui\'s Prince Linjiang; when he sought to '
            'surrender, Wu\'s grandson Wu Shizong seized Guilin and killed him (1677), and his wife Kong Sizhen took over his troops. A prince under Wu\'s '
            'title (I5 V3); part of the Zhou (S118).',
  reason_zh='桂林孙延龄领孔有德旧部，1674年响应，受吴三桂临江王之号；欲降清，吴三桂遣从孙吴世琮袭桂林杀之（1677年），其妻孔四贞领其众。受吴封号之王（I5 V3）；属周（S118）。')

# ================================================================== 3. Pingnan Guo (Du Wenxiu), 1856–1873
SRC_P = W + ';' + BRIT
PNG = newp('pingnan', fields={'name_en': 'Pingnan Guo', 'name_zh': '平南国', 'founder_en': 'Du Wenxiu', 'founder_zh': '杜文秀', 'enwiki': 'Panthay Rebellion'},
    spans=[{'start': '1856', 'end': '1873', 'certainty': 'certain', 'source': SRC_P,
            'note_en': 'From the capture of Dali (1856): after the Kunming massacre of Muslims (1856) set off risings across Yunnan, Du Wenxiu, a Muslim '
                       'scholar of Baoshan, took Dali and in the ninth month made himself Generalissimo of the Armed Forces (zhwiki), with a Grand '
                       'Commander, generals and a Chinese-style bureaucracy of Hui, Han and other peoples; the rebels named their state Pingnan Guo '
                       '("Pacified South"), and Du ruled as Sultan Sulayman (enwiki; Britannica). It dated by the sexagenary cycle, without an era '
                       '(zhwiki). At its height (1860–1868) it held fifty-three towns of western and central Yunnan, printed the first Chinese woodblock '
                       'Qur\'an, and besieged Kunming (1867–1868), which Ma Rulong held for the Qing. It sought arms and recognition from British Burma '
                       '(the Sladen mission, 1868; Prince Hassan\'s embassy to London, 1872). Ends 1873: Qing armies besieged Dali; Du took poison and was '
                       'carried to the Qing camp (26 December 1872 by the zhwiki date), Dali was occupied and sacked in January 1873, and the last '
                       'resistance at Momien (Tengyue) broke in May 1873 (enwiki; Britannica: rebellion 1855–73). Labelled "Pingnan Guo" (its own name, '
                       'enwiki); the enwiki article is "Panthay Rebellion" (the rebellion, Q1230569).',
            'note_zh': '自取大理（1856年）起：1856年昆明屠回引发全省回民起事，保山回族士人杜文秀取大理，九月建政权，自任总统兵马大元帅（中文维基），设大都督、大将军及'
                       '回、汉等族共任之汉式官僚；起事者称其国为“平南国”，杜文秀称苏丹苏莱曼（英文维基；大英百科）。以干支纪年，不用年号（中文维基）。全盛时（1860—1868年）'
                       '据滇西、滇中五十三城，刻中国最早之木刻本《古兰经》，围昆明（1867—1868年），时马如龙为清守之。曾向英属缅甸求援求认（1868年斯莱登使团；1872年'
                       '哈桑亲王使伦敦）。1873年而止：清军围大理，杜文秀服毒，被抬至清营（据中文维基为1872年12月26日），1873年1月大理陷落遭屠，同年5月腾越最后抵抗瓦解'
                       '（英文维基；大英百科：1855—1873年）。标作“平南国”（其自称，英文维基）；英文维基条目为“Panthay Rebellion”（起事，Q1230569）。'}],
    phases=[P(1856, 1873, 'Reign of Du Wenxiu', '杜文秀时期',
              'From the capture of Dali (1856): the sultanate of Du Wenxiu in western Yunnan, its height (1860–1868) and the siege of Kunming, until the '
              'Qing capture of Dali (1873).', '自取大理（1856年）起：杜文秀据滇西之政权，其全盛（1860—1868年）与围昆明，至清军陷大理（1873年）。')],
    src=SRC_P, reason='Pingnan Guo 1856–1873, Du Wenxiu\'s state at Dali (screening C158)')
add(PNG, 'Du Wenxiu', '杜文秀', 1856, 1872, title='title.dayuanshuai', src=SRC_P, alt_en='Sultan Sulayman', alt_zh='苏丹苏莱曼',
    nen='Generalissimo of the Armed Forces (总统兵马大元帅) from the ninth month of 1856, styled Sultan Sulayman; took poison at the fall of Dali (December 1872)',
    nzh='1856年九月起任总统兵马大元帅，称苏丹苏莱曼；大理陷落时服毒（1872年12月）')
attr(PNG, 'ethnic_group', 'eth.hui', 'ruling', 1856, 1873, src=W, nen='Hui Muslim leadership; a third of the military posts and most civil posts held by Han (enwiki)',
     nzh='回族穆斯林领导；武职三分之一及大部分文职由汉人担任（英文维基）')
attr(PNG, 'language', 'lang.chinese', 'official', 1856, 1873, primary='false', src=W, nen='Spoken language of the administration', nzh='官府口语')
attr(PNG, 'language', 'lang.literary_chinese', 'official', 1856, 1873, src=W, nen='Proclamations and documents in Literary Chinese', nzh='文告公文用文言文')
attr(PNG, 'language', 'lang.classical_arabic', 'official', 1856, 1873, primary='false', cert='disputed', src=W,
     nen='Du mandated the use of Arabic by his regime (enwiki); a Qur\'an printed at Dali', nzh='杜文秀令其政权使用阿拉伯文（英文维基）；大理刻印《古兰经》')
attr(PNG, 'religion', 'rel.sunni_islam', 'official', 1856, 1873, src=W,
     nen='Islam of the ruling Hui, with Confucianism, Buddhism and the Yi religion "honoured" alongside it ("three teachings of one heart", zhwiki)',
     nzh='回族统治者之伊斯兰教，儒、佛与彝族宗教亦受尊重（“三教同心”，中文维基）')
attr(PNG, 'government_type', 'gov.mon.absolute', '', 1856, 1873, src=W, nen='A sultan-generalissimo with a Chinese-style civil and military bureaucracy',
     nzh='苏丹兼大元帅，设汉式文武官僚')
attr(PNG, 'capital', 'place.dali_pingnan', 'seat', 1856, 1873, src=W, nen='Dali, the generalissimo\'s headquarters', nzh='大理，大元帅府所在')
d.add_relation(PNG, QING, 'merged_into', start=1873, certainty='certain', source=SRC_P, note_en='Dali taken by Cen Yuying\'s army', note_zh='岑毓英军陷大理')
ev('Panthay Rebellion', '云南回变', 'evt.revolt', 1856, 1873, [(PNG, 'party', 'start'), (QING, 'party')],
   'After the Kunming massacre of 1856, Muslim risings spread across Yunnan; Du Wenxiu\'s state at Dali became their centre, and the Qing, using Ma Rulong '
   'and French artillery, crushed it by 1873.', '1856年昆明屠回后，云南各地回民起事；杜文秀据大理为其中心，清廷借马如龙及法国炮械，至1873年平之。', src=SRC_P)
ev('Siege of Kunming (1867–1868)', '围攻昆明（1867—1868年）', 'evt.siege', 1867, 1868, [(PNG, 'party'), (QING, 'party')],
   'Du Wenxiu\'s eastern expedition took dozens of towns and besieged Kunming for over a year, but failed to take it and fell back on Dali.',
   '杜文秀东征，连下数十城，围昆明一年余不克，退守大理。', src=W)
ev('Fall of Dali (1872–1873)', '大理之陷（1872—1873年）', 'evt.siege', 1872, 1873, [(PNG, 'affected', 'end'), (QING, 'party')],
   'The Qing besieged Dali; Du Wenxiu took poison and surrendered himself, and the city was taken and its defenders massacred.',
   '清军围大理；杜文秀服毒出降，城陷，守众被屠。', src=SRC_P)
M(ids(PNG)[0], 200, 1860, W + ';' + CLIO, 2.5, 1860,
  'Estimate at 1860: western and central Yunnan, the fifty-three towns of Du\'s height (about 200 thousand km²); Cliopatria\'s "Panthay Rebellion" '
  '(342–409 thousand km², 1856–1872) draws almost the whole province, Kunming and the Qing-held east included, and is taken as an upper bound (D11). '
  'Population: estimate for the region before the war\'s losses (Yunnan had perhaps 7–8 million in 1850).',
  '1860年之估计：滇西与滇中，全盛时五十三城（约20万平方公里）；Cliopatria“Panthay Rebellion”（1856—1872年34.2万至40.9万平方公里）几包全省，含昆明及清所据之滇东，'
  '视为上限（D11）。人口：战乱损耗前该地区之估计（1850年云南约700万至800万）。')
rate(PNG, [dict(
    econ=C_('Light taxes and caravan trade with Burma; Yunnan\'s mines and trade disrupted by war.', '轻赋，与缅甸之马帮贸易；云南矿业与商贸为战乱所毁。'),
    mil=C_('Held western Yunnan for sixteen years; failed before Kunming (1867–1868).', '据滇西十六年；围昆明不克（1867—1868年）。'),
    cult=C_('Printed the first Chinese woodblock Qur\'an; tolerated three teachings.', '刻中国最早之木刻本《古兰经》；三教并尊。'),
    tech=TECH_C,
    gov=C_('A Chinese-style bureaucracy shared by Hui, Han and other peoples.', '回、汉等族共任之汉式官僚。'),
    soc=C_('Multi-ethnic rebel society of Hui, Han, Bai, Yi and Shan.', '回、汉、白、彝、掸诸族之起事社会。'))])
d.add_name(PNG, 'alternative', 'Panthay Sultanate', '大理苏丹国', start='1856', end='1873', source=W, note_en='enwiki (the Burmese name of the Yunnan Muslims)',
           note_zh='英文维基（缅人对云南回民之称）')
d.set_crosswalk(PNG, 'Panthay Rebellion', relation='same', wikidata='Q1230569', source=CLIO, note_en='Snapshots 1856–1872 (the whole province drawn)',
                note_zh='快照为1856—1872年（绘及全省）')
X(name_en='Ma Dexin\'s Kunming', name_zh='马德新据昆明', start=1863, end=1863, outcome='i3', related_polity_id=PNG, source=W,
  reason_en='When Ma Rulong left Kunming in 1863, the Hui rebels seized the city and the scholar Ma Dexin declared himself "King who pacifies the South", '
            'took the official seals and dropped the Qing era, meaning to hand over to Du Wenxiu; Ma Rulong returned with Qing troops within weeks and '
            'confined him (enwiki "Du Wenxiu"). Weeks, not about a year (I3). No independent source could be read (§10 S4).',
  reason_zh='1863年马如龙离昆明，回军入城，学者马德新自称“平南王”，收官印，停用清年号，欲归杜文秀；数周内马如龙率清军回城，软禁之（英文维基 Du Wenxiu）。'
            '仅数周，不足约一年（I3）。未能读到独立来源（§10 S4）。')

# ================================================================== 4. Yettishar, 1865–1877
SRC_Y = W + ';' + BRIT
YET = newp('yettishar', fields={'name_en': 'Yettishar', 'name_zh': '哲德沙尔', 'founder_en': 'Yakub Beg', 'founder_zh': '阿古柏', 'enwiki': 'Yettishar'},
    spans=[{'start': '1865', 'end': '1877', 'certainty': 'certain', 'source': SRC_Y,
            'note_en': 'From Buzurg Khan\'s rule at Kashgar (1865): in the Muslim risings of 1864 the Kyrgyz beg Siddiq took the native city of Kashgar and '
                       'asked Kokand for a khoja of the Afaqi house; the Kokandi regent sent Buzurg Khan, son of Jahangir Khoja, with the officer Yakub '
                       'Beg, who reached Kashgar in January 1865, expelled Siddiq (March) and enthroned Buzurg (April 1865; zhwiki), took Yengisar and the '
                       'Chinese citadel of Kashgar (1 September 1865), Yarkand (1866) and Khotan (1866). Kokand\'s claim on Buzurg was never enforced '
                       '(enwiki). After Buzurg\'s failed revolt Yakub put him aside (sent to Mecca), set up his cousin Katta Töre for less than four '
                       'months, and in May 1867 ruled in his own name as Badaulet; he took Kucha (1867), Turfan and Urumqi (1870–1872), was named '
                       'Ataliq Ghazi by the Emir of Bukhara (1866) and emir by the Ottoman sultan (1873), whose flag flew over Kashgar, and signed '
                       'treaties with Russia (1872) and Britain (1874), which "in effect gave Kashgaria international recognition" (Britannica). Zuo '
                       'Zongtang\'s army took Urumqi (1876) and Turfan (May 1877; Britannica ends the kingdom then); Yakub died at Korla in late May '
                       '1877, his sons fought over the succession, and the realm split between Beg Quli at Kashgar, Hakim Khan Töre at Aksu and Niyaz '
                       'Beg at Khotan. Ends 1877: the Qing entered Kashgar on 18 December 1877 (Yarkand 21 December; Khotan 2 January 1878). '
                       'Labelled "Yettishar" ("Seven Cities", enwiki; zhwiki 哲德沙尔汗国); also Kashgaria. Evidence tier A.',
            'note_zh': '自布素鲁克于喀什噶尔为汗（1865年）起：1864年回民起事中，柯尔克孜伯克思的克据喀什噶尔回城，向浩罕请白山派和卓；浩罕摄政阿里木库里遣张格尔之子布素鲁克，'
                       '以阿古柏随行，1865年1月抵喀什噶尔，3月逐思的克，4月立布素鲁克（中文维基），9月1日取喀什噶尔汉城，又取英吉沙尔、叶尔羌（1866年）、和阗（1866年）。'
                       '浩罕对布素鲁克之宗主权从未实行（英文维基）。布素鲁克兵变失败后被遣往麦加，阿古柏立其堂兄卡塔条勒不足四月，1867年5月自称毕杜勒特（洪福之王）；取库车'
                       '（1867年）、吐鲁番与乌鲁木齐（1870—1872年），1866年受布哈拉埃米尔“阿塔利克加齐”之号，1873年受奥斯曼苏丹埃米尔之封，喀什噶尔悬奥斯曼旗，'
                       '与俄（1872年）、英（1874年）立约，“实际上使喀什噶利亚获得国际承认”（大英百科）。左宗棠军取乌鲁木齐（1876年）与吐鲁番（1877年5月；大英百科以此为终），'
                       '阿古柏1877年5月下旬死于库尔勒，诸子争位，国分为伯克胡里之喀什噶尔、艾克木汗之阿克苏、尼牙孜之和阗。1877年而止：清军1877年12月18日入喀什噶尔'
                       '（叶尔羌12月21日；和阗1878年1月2日）。标作“哲德沙尔”（“七城”，英文维基；中文维基 哲德沙尔汗国）；亦称喀什噶利亚。证据等级A。'}],
    phases=[P(1865, 1867, 'Khoja khans under Yakub Beg', '阿古柏扶立和卓汗时期',
              'Short phase: from Buzurg Khan\'s enthronement at Kashgar (1865), a khanate of the Afaqi khojas held by Yakub Beg\'s army, until Yakub Beg '
              'took the rule in his own name (1867): a change of ruling house (Ph2b).',
              '短阶段：自布素鲁克于喀什噶尔为汗（1865年）起，阿古柏之军所拥白山派和卓之汗国，至阿古柏自立（1867年）：统治家族更替（Ph2b）。'),
            P(1867, 1877, 'Reign of Yakub Beg', '阿古柏时期',
              'From Yakub Beg\'s rule as Badaulet (1867): the conquest of the Tarim and Urumqi, the Russian and British treaties and Ottoman suzerainty, '
              'until the Qing reconquest (1877).', '自阿古柏称毕杜勒特（1867年）起：征服塔里木与乌鲁木齐，与俄英立约，受奥斯曼宗主，至清军收复（1877年）。')],
    src=SRC_Y, reason='Yettishar 1865–1877, Yakub Beg\'s state in the Tarim Basin (screening C159)')
add(YET, 'Buzurg Khan', '布素鲁克', 1865, 1866, ep='circa', src=W, alt_en='Buzurg Khan Töre', alt_zh='布士尔克',
    nen='Son of Jahangir Khoja, enthroned at Kashgar by Yakub Beg (April 1865); revolted, was confined and sent away (1866/1867)',
    nzh='张格尔之子，1865年4月阿古柏立于喀什噶尔；兵变失败，被囚并遣出（1866/1867年）')
add(YET, 'Yakub Beg', '阿古柏', 1865, 1867, role='effective_ruler', title='title.ataliq', src=W, alt_en='Muhammad Yakub Beg', alt_zh='穆罕默德·雅霍甫伯克',
    nen='Commander of Buzurg\'s army and holder of real power; Ataliq Ghazi from the Emir of Bukhara (1866)', nzh='布素鲁克军之统帅，实掌大权；1866年受布哈拉埃米尔阿塔利克加齐之号')
add(YET, 'Katta Töre', '卡塔条勒', 1867, 1867, src=W, alt_en='Mämätimin', alt_zh='买买提明',
    nen='Buzurg\'s cousin, set up by Yakub Beg for less than four months and then poisoned (zhwiki)', nzh='布素鲁克之堂兄，阿古柏立之不足四月即毒杀（中文维基）')
add(YET, 'Yakub Beg', '阿古柏', 1867, 1877, title='title.emir', src=SRC_Y, alt_en='Badaulet; Ataliq Ghazi; Yakub Padishah', alt_zh='毕杜勒特；阿塔利克加齐',
    nen='Ruled in his own name as Badaulet from May 1867; emir by Ottoman grant (1873/1875); died at Korla in late May 1877 (date and cause disputed)',
    nzh='1867年5月起以毕杜勒特之号自立；奥斯曼封埃米尔（1873/1875年）；1877年5月下旬死于库尔勒（日期与死因有争议）')
add(YET, 'Beg Quli Beg', '伯克胡里', 1877, 1877, src=W, title='title.emir',
    nen='Yakub\'s eldest surviving son, held Kashgar, killed his brother Haq Quli (June 1877) and beat Hakim Khan Töre at Aksu (August); fled to Russia '
        '(December 1877)', nzh='阿古柏长子，据喀什噶尔，1877年6月杀其弟海古拉，8月败艾克木汗于阿克苏；1877年12月逃入俄境')
add(YET, 'Hakim Khan Töre', '艾克木汗', 1877, 1877, role='rival_claimant', src=W,
    nen='A khoja of Buzurg\'s house, proclaimed khan at Korla and held Aksu (June–August 1877)', nzh='布素鲁克之侄，于库尔勒自立为汗，据阿克苏（1877年6—8月）')
attr(YET, 'ethnic_group', 'eth.uzbek', 'ruling', 1865, 1877, cert='disputed', src=W,
     nen='The Kokandi ("Andijani") officers and troops; Yakub himself was of Tajik or Uzbek descent (disputed)', nzh='浩罕（“安集延”）将士；阿古柏本人为塔吉克或乌兹别克人（有争议）')
attr(YET, 'ethnic_group', 'eth.uyghur', 'predominant', 1865, 1877, primary='false', src=W, nen='The Turki of the oases (later called Uyghurs)',
     nzh='诸绿洲之“突厥”居民（后称维吾尔）')
attr(YET, 'language', 'lang.chagatai_turkic', 'official', 1865, 1877, src=W, nen='Chagatai, the written language of the oases', nzh='察合台文，诸绿洲之书面语')
attr(YET, 'religion', 'rel.sunni_islam', 'official', 1865, 1877, src=W, nen='Sharia as supreme law, with religious courts (zhwiki)', nzh='以沙里亚为最高法，设宗教法庭（中文维基）')
attr(YET, 'ideology', 'ideo.islamism', 'official', 1867, 1877, cert='probable', src=W,
     nen='An Islamic state under a harsh application of sharia, recognised by the caliph-sultan', nzh='严施沙里亚之伊斯兰政权，受哈里发苏丹承认')
attr(YET, 'government_type', 'gov.mon.absolute', '', 1865, 1877, src=W, nen='A khoja khan, then the emir, with begs as military governors of the oases',
     nzh='先为和卓汗，后为埃米尔，以伯克为各城军政长官')
attr(YET, 'capital', 'place.kashgar', 'seat', 1865, 1877, src=SRC_Y, nen='Kashgar; Yakub spent his last campaigns at Aksu and Korla', nzh='喀什噶尔；阿古柏晚年驻阿克苏、库尔勒')
d.add_relation(YET, OTTOMAN, 'vassal_of', start=1873, end=1877, certainty='probable', source=SRC_Y,
               note_en='Nominal: Ottoman suzerainty, the title of emir and the Ottoman flag over Kashgar; military instructors sent', note_zh='名义：奥斯曼宗主、埃米尔之号与喀什噶尔所悬奥斯曼旗；派军事教官')
d.add_relation(YET, QING, 'merged_into', start=1877, certainty='certain', source=SRC_Y, note_en='Reconquered by Zuo Zongtang\'s army', note_zh='左宗棠军收复')
d.link_event('E00704', YET, role='party', marks='start', source=W, note_en='Yettishar arose in the Muslim risings of 1864–1865', note_zh='哲德沙尔起于1864—1865年回民起事')
ev('Yakub Beg\'s seizure of power', '阿古柏自立', 'evt.coup', 1867, 1867, [(YET, 'party', 'phase')],
   'Yakub Beg put down Buzurg Khan\'s revolt, removed him and his cousin Katta Töre, and in May 1867 took the rule as Badaulet.',
   '阿古柏平布素鲁克兵变，废之及其堂兄卡塔条勒，1867年5月自称毕杜勒特。', src=W)
ev('Russo-Kashgarian Treaty', '俄阿条约', 'evt.treaty', 1872, 1872, [(YET, 'party'), (RUSSIA, 'party')],
   'Russia recognised Yakub Beg\'s state in a commercial treaty (Kaulbars), with trade at 2.5 per cent duties.', '俄国以通商条约（考尔巴斯）承认阿古柏政权，关税百分之二点五。', src=SRC_Y)
ev('Anglo-Kashgarian Treaty', '英阿条约', 'evt.treaty', 1874, 1874, [(YET, 'party')],
   'The Forsyth mission signed a treaty of commerce and friendship with exchange of envoys (2 February 1874).', '福赛思使团订通商友好条约，互派使节（1874年2月2日）。', src=SRC_Y)
ev('Qing reconquest of Xinjiang', '清军收复新疆之战', 'evt.invasion', 1876, 1878, [(YET, 'affected', 'end'), (QING, 'party')],
   'Zuo Zongtang\'s armies took Urumqi (1876), the Dabancheng passes and Turfan (1877) and, after Yakub Beg\'s death, the Tarim cities to Kashgar and Khotan.',
   '左宗棠军取乌鲁木齐（1876年）、达坂城与吐鲁番（1877年），阿古柏死后连下南疆诸城至喀什噶尔、和阗。', src=SRC_Y)
NO_EST_Y = 'No count survives and Cliopatria has no shape for Yettishar (D11). '
NO_EST_YZ = '无户口可考，Cliopatria亦无其形状（D11）。'
M(ids(YET)[0], 500, 1867, W + ';' + BRIT, 0.7, 1867,
  'Estimate at 1867: Kashgar, Yengisar, Yarkand and Khotan with their deserts and mountains (about 500 thousand km²). Population: estimate for these oases. '
  + NO_EST_Y, '1867年之估计：喀什噶尔、英吉沙尔、叶尔羌、和阗及其沙漠山地（约50万平方公里）。人口：诸绿洲之估计。' + NO_EST_YZ)
M(ids(YET)[1], 1150, 1871, W + ';' + BRIT, 1, 1871,
  'Estimate at 1871: the whole Tarim Basin from Kashgar to Korla and Karashahr, with Turfan and Urumqi: the modern Kashgar, Kizilsu, Hotan, Aksu and '
  'Bayingolin prefectures with Turpan and Ürümqi (about 1.15 million km²). Population: the oases '
  'of Kashgaria, about a million (estimate). ' + NO_EST_Y,
  '1871年之估计：自喀什噶尔至库尔勒、喀喇沙尔之整个塔里木盆地，及吐鲁番、乌鲁木齐，即今喀什、克孜勒苏、和田、阿克苏、巴音郭楞诸地州及吐鲁番、乌鲁木齐（约115万平方公里）。人口：南疆诸绿洲约百万（估计）。' + NO_EST_YZ)
rate(YET, [dict(
    econ=C_('Oasis agriculture and caravan trade, unsettled by war.', '绿洲农业与驼队贸易，为战乱所扰。'),
    mil=C_('A small Kokandi force took the western oases and the Chinese citadels.', '浩罕小股兵力取西部诸城及清军城堡。'),
    cult=C_('Islamic culture of the oases under a khoja khan.', '和卓汗治下之绿洲伊斯兰文化。'),
    tech=TECH_C,
    gov=D_('Puppet khoja khans set up and removed by Yakub Beg; coups within two years.', '阿古柏立废傀儡和卓汗；两年内数度政变。'),
    soc=C_('Turki oasis society under Kokandi officers.', '浩罕将领治下之绿洲突厥社会。')),
  dict(
    econ=D_('Heavy taxes, slavery and a sharp fall in trade (enwiki, zhwiki).', '赋税繁重、奴隶买卖，贸易大衰（英文、中文维基）。'),
    mil=C_('A standing army of about 60,000 with British arms; fell quickly to Zuo Zongtang.', '常备军约六万，配英国军械；遇左宗棠军即溃。'),
    cult=C_('Sharia courts and schools; no lasting cultural works.', '设教法法庭与学校；无传世之作。'),
    tech=TECH_C,
    gov=C_('Treaties with Russia and Britain and Ottoman recognition; begs as military governors.', '与俄英立约，受奥斯曼承认；以伯克为军政长官。'),
    soc=D_('Harsh sharia, slavery and risings against the "Andijanis"; locals welcomed the Qing.', '严酷教法、奴隶制与反“安集延人”起事；居民迎清军。'))])
d.add_name(YET, 'alternative', 'Kashgaria', '喀什噶利亚', start='1865', end='1877', source=SRC_Y, note_en='Britannica "kingdom of Kashgaria"', note_zh='大英百科“喀什噶利亚王国”')
d.add_name(YET, 'historiographic', 'Badaulet Khanate', '洪福汗国', start='1867', end='1877', source=W, note_en='From Yakub Beg\'s title Badaulet ("the fortunate"; zhwiki)',
           note_zh='因阿古柏毕杜勒特（洪福之王）之号得名（中文维基）')
d.add_flag(YET, start=1873, end=1877, commons_file='Flag of the Ottoman Empire (eight pointed star).svg', evidence='attested', certainty='probable',
           name_en='Flag of the Ottoman Empire', name_zh='奥斯曼帝国国旗', source=W + ';' + FOTW,
           note_en='Yettishar flew the Ottoman flag after accepting Ottoman suzerainty: by April 1875 it had flown over Kashgar for two years (enwiki "Flag of '
                   'East Turkestan", after the envoy Yaqub Khan Töre\'s petitions). No flag of its own is attested before 1873.',
           note_zh='哲德沙尔受奥斯曼宗主后悬奥斯曼旗：至1875年4月已在喀什噶尔悬挂两年（英文维基“东突厥斯坦旗帜”，据使臣雅霍甫汗条勒之呈文）。1873年前未见其自有之旗。')

# ================================================================== 5. Chinese Soviet Republic, 1931–1937/1934 (D5)
SRC_C = W + ';' + BRIT
END_C = 1937 if SW['D5'] == 'a' else 1934
c_end_en = ('After the fifth encirclement campaign the Red Army broke out of the Central Soviet (16 October 1934) on the Long March; the state\'s central '
            'government continued as its Northwest Office at Wayaobao, Bao\'an and Yan\'an, with the Shaanxi–Gansu and Hubei–Henan–Shaanxi soviets. After '
            'the Xi\'an Incident (1936) the party negotiated a second united front, and the CSR was dissolved on 22 September 1937, its northern area '
            'reconstituted as the Shaan-Gan-Ning Border Region of the Republic of China. Ends 1937 (S118 D5 a).') if SW['D5'] == 'a' else (
            'Ends 1934 (S118 D5 b): after the fifth encirclement campaign the Red Army broke out of the Central Soviet (16 October 1934) on the Long '
            'March and the state lost its territory; Britannica dates the Jiangxi Soviet 1931–34. Nominal end: 1937 (the central government continued '
            'as its Northwest Office at Bao\'an and Yan\'an until the CSR was dissolved on 22 September 1937 in the second united front).')
c_end_zh = ('第五次“围剿”后，红军于1934年10月16日突围离开中央苏区，开始长征；中央政府以西北办事处续存于瓦窑堡、保安、延安，辖陕甘及鄂豫陕苏区。西安事变（1936年）后'
            '中共与国民党议成第二次合作，1937年9月22日中华苏维埃共和国取消，其北方区域改为中华民国陕甘宁边区。1937年而止（S118 D5 a）。') if SW['D5'] == 'a' else (
            '1934年而止（S118 D5 b）：第五次“围剿”后，红军于1934年10月16日突围离开中央苏区，开始长征，国失其地；大英百科以江西苏维埃为1931—1934年。名义终止：1937年'
            '（中央政府以西北办事处续存于保安、延安，至1937年9月22日第二次国共合作时取消）。')
CSR = newp('csr', fields={'name_en': 'Chinese Soviet Republic', 'name_zh': '中华苏维埃共和国', 'founder_en': 'Mao Zedong', 'founder_zh': '毛泽东',
                          'enwiki': 'Chinese Soviet Republic'},
    spans=[{'start': '1931', 'end': str(END_C), 'certainty': 'certain', 'source': SRC_C,
            'note_en': 'From its proclamation at Ruijin (7 November 1931; Britannica): the First National Soviet Congress joined the Communist base areas '
                       '(soviets) south of the Yellow River into one state, with Mao Zedong as Chairman of the Central Executive Committee and of the '
                       'Council of People\'s Commissars; it had its own army, courts, schools, taxes, bank (1 February 1932) and currency, a land law, '
                       'and the Outline of the Constitution (1934). At its height (1933) it governed over 3.4 million people in the Central Soviet '
                       '(enwiki: about 70,000 km²), with the Eyuwan, Xiang-E-Xi, Xianggan, Minzhegan and other soviets. ' + c_end_en +
                       ' The Communist areas of 1937–1949 were a part of the Republic, not a separate polity (screening C167).',
            'note_zh': '自于瑞金宣告成立（1931年11月7日；大英百科）起：第一次全国苏维埃代表大会将黄河以南诸革命根据地（苏区）合为一国，毛泽东任中央执行委员会主席兼人民委员会'
                       '主席；有其军队、法院、学校、税收、国家银行（1932年2月1日）与货币，颁土地法及《宪法大纲》（1934年）。全盛时（1933年）中央苏区治民三百四十余万'
                       '（英文维基：约7万平方公里），另有鄂豫皖、湘鄂西、湘赣、闽浙赣等苏区。' + c_end_zh + '1937—1949年之中共地区属中华民国之一部，非另一政权（筛选C167）。'}],
    phases=([P(1931, 1934, 'Jiangxi period', '江西时期',
               'Short phase: the Long March (1934) took the state out of the south, a change historiography treats as the end of a period. From the proclamation at Ruijin (1931): the Central Soviet and the other base areas, land reform and the encirclement campaigns, until the '
               'start of the Long March (1934).', '短阶段：长征（1934年）使国家离开南方，史学视为一时期之终。自瑞金宣告成立（1931年）起：中央苏区与诸根据地、土地革命与反“围剿”，至长征开始（1934年）。'),
             P(1934, 1937, 'Long March and the Northwest', '长征与西北时期',
               'Short phase: from the start of the Long March (1934), which cost the state almost all its southern territory and moved its centre to '
               'northern Shaanxi, until its dissolution in the second united front (1937); historiography treats it as a period of its own.',
               '短阶段：自长征开始（1934年）起，国家几尽失南方领土，中心移至陕北，至第二次国共合作时取消（1937年）；史学视之为独立时期。')]
            if SW['D5'] == 'a' else [
             P(1931, 1934, 'Jiangxi period', '江西时期',
               'From the proclamation at Ruijin (1931): the Central Soviet and the other base areas, land reform and the encirclement campaigns, until the '
               'start of the Long March (1934).', '自瑞金宣告成立（1931年）起：中央苏区与诸根据地、土地革命与反“围剿”，至长征开始（1934年）。')]),
    src=SRC_C, reason=f'Chinese Soviet Republic 1931–{END_C} (screening C167; S118 D5 {SW["D5"]})')
add(CSR, 'Mao Zedong', '毛泽东', 1931, END_C, role='head_of_state', title='title.chairman_of_the_central_executive_committee', src=SRC_C,
    nen='Chairman of the Central Executive Committee from the First Congress (1931), re-elected at the Second (1934)', nzh='第一次全苏大会（1931年）起任中央执行委员会主席，第二次（1934年）连任')
add(CSR, 'Mao Zedong', '毛泽东', 1931, 1934, role='head_of_government', title='title.chairman_of_the_council_of_peoples_commissars', src=SRC_C,
    nen='Chairman of the Council of People\'s Commissars until the Second Congress (January–February 1934)', nzh='人民委员会主席，至第二次全苏大会（1934年1—2月）')
add(CSR, 'Zhang Wentian', '张闻天', 1934, END_C, role='head_of_government', title='title.chairman_of_the_council_of_peoples_commissars', src=W,
    alt_en='Luo Fu', alt_zh='洛甫', nen='Chairman of the Council of People\'s Commissars from the Second Congress (1934)', nzh='第二次全苏大会（1934年）起任人民委员会主席')
add(CSR, 'Bo Gu', '博古', 1931, min(1935, END_C), role='party_leader', title='title.general_secretary_of_ccp', src=W, alt_en='Qin Bangxian', alt_zh='秦邦宪',
    nen='Head of the CCP\'s provisional centre ("in overall charge", not formally general secretary) from September 1931; replaced after the Zunyi '
        'Conference (1935)', nzh='1931年9月起任中共临时中央负总责（非正式总书记）；遵义会议后去职（1935年）')
if SW['D5'] == 'a':
    add(CSR, 'Zhang Wentian', '张闻天', 1935, 1937, role='party_leader', title='title.general_secretary_of_ccp', src=W, alt_en='Luo Fu', alt_zh='洛甫',
        nen='In overall charge of the CCP centre from February 1935, after the Zunyi Conference', nzh='遵义会议后，1935年2月起在中共中央负总责')
    add(CSR, 'Mao Zedong', '毛泽东', 1935, 1937, role='effective_ruler', title='title.chairman_of_the_central_executive_committee', src=W,
        nen='Dominant in military command after the Zunyi Conference (1935)', nzh='遵义会议（1935年）后主导军事指挥')
attr(CSR, 'ethnic_group', 'eth.han', 'ruling', 1931, END_C, src=W)
attr(CSR, 'language', 'lang.chinese', 'official', 1931, END_C, src=W, nen='Written vernacular Chinese in laws and notices', nzh='法令文告用白话文')
attr(CSR, 'ideology', 'ideo.marxism_leninism', 'official', 1931, END_C, src=SRC_C, nen='A soviet state of workers and peasants on the Comintern model',
     nzh='仿共产国际模式之工农苏维埃国家')
attr(CSR, 'government_type', 'gov.party.communist', '', 1931, END_C, src=SRC_C,
     nen='Soviets under the Chinese Communist Party, with landlords, rich peasants and clergy barred from voting', nzh='中共领导之苏维埃，地主、富农、宗教人士无选举权')
attr(CSR, 'capital', 'place.ruijin', 'seat', 1931, 1934, src=SRC_C, nen='Ruijin (named Ruijing as capital)', nzh='瑞金（为首都时改称瑞京）')
if SW['D5'] == 'a':
    attr(CSR, 'capital', 'place.baoan', 'seat', 1936, 1937, primary='false', src=W, nen='Bao\'an (1936), after Wayaobao', nzh='保安（1936年），在瓦窑堡之后')
    attr(CSR, 'capital', 'place.yanan', 'seat', 1937, 1937, primary='false', src=W, nen='Yan\'an from January 1937', nzh='1937年1月起延安')
d.add_relation(CSR, ROC, 'merged_into', start=END_C, certainty='certain', source=SRC_C,
               note_en='Dissolved in the second united front; its area became the Shaan-Gan-Ning Border Region of the Republic', note_zh='第二次国共合作中取消；其地改为中华民国陕甘宁边区')
ev('First National Congress of the Chinese Soviet Republic', '中华苏维埃第一次全国代表大会', 'evt.congress', 1931, 1931, [(CSR, 'party', 'start')],
   'Delegates of the soviets met at Ruijin, proclaimed the Chinese Soviet Republic and elected Mao Zedong chairman.', '各苏区代表会于瑞金，宣告成立中华苏维埃共和国，选毛泽东为主席。',
   src=SRC_C)
ev('Encirclement campaigns', '国民政府对中央苏区的围剿', 'evt.civil_war', 1930, 1934, [(CSR, 'party'), (ROC, 'party')],
   'Five Nationalist campaigns against the Central Soviet; the first four were repulsed, the fifth (1933–1934) with blockhouses forced the Red Army out.',
   '国民政府五次“围剿”中央苏区；前四次被击退，第五次（1933—1934年）以堡垒推进迫使红军撤离。', src=SRC_C)
ev('Long March', '长征', 'evt.war', 1934, 1935, [(CSR, 'party', 'phase' if SW['D5'] == 'a' else 'end')],
   'The Red Army broke out of the Central Soviet and marched about 10,000 km to northern Shaanxi; of some 86,000 who broke out, a fraction arrived.',
   '红军突破中央苏区，转战约万公里至陕北；突围之八万六千余人中仅少数抵达。', src=SRC_C)
if SW['D5'] == 'a':
    d.link_event('E00742', CSR, role='party', source=W, note_en='Led to the talks on a second united front', note_zh='促成第二次国共合作之谈判')
    ev('Second United Front', '第二次国共合作', 'evt.treaty', 1937, 1937, [(CSR, 'party', 'end'), (ROC, 'party')],
       'The CCP\'s manifesto of 22 September 1937 abolished the soviet government and placed the Red Army nominally under the National Government.',
       '1937年9月22日中共宣言取消苏维埃政府，红军名义上归国民政府统辖。', src=SRC_C)
M(ids(CSR)[0], 297.5, 1933, CLIO + ';' + W, 6, 1933,
  'Cliopatria (gis): "Communist Party of China" 1932–1935 snapshot, all the soviets drawn (enwiki gives about 70,000 km² for the Central Soviet). '
  'Population: estimate, the 3.4 million of the Central Soviet (enwiki) with the Eyuwan, Xiang-E-Xi and other soviets.',
  'Cliopatria（gis）：“Communist Party of China”1932—1935年快照，含诸苏区（英文维基称中央苏区约7万平方公里）。人口：估计，中央苏区340万（英文维基）加鄂豫皖、湘鄂西等苏区。',
  amethod='gis', acert='probable', psrc=W + ';' + BRIT)
if SW['D5'] == 'a':
    M(ids(CSR)[1], 41.6, 1936, CLIO + ';' + W, 0.5, 1936,
      'Cliopatria (gis): 1936–1937 snapshot, the northern Shaanxi soviet (in 1934 the Central Soviet was still held, measured in the previous phase). '
      'Population: estimate for northern Shaanxi.',
      'Cliopatria（gis）：1936—1937年快照，陕北苏区（1934年尚有中央苏区，计入前一阶段）。人口：陕北之估计。', amethod='gis', acert='probable', psrc=W + ';' + BRIT)
CSR_G1 = dict(
    econ=C_('Land redistribution, a state bank, currency and bonds under blockade.', '封锁下土地分配，设国家银行、发行货币与公债。'),
    mil=B_('Built the Red Army to some 200,000 and repulsed four encirclement campaigns (Britannica).', '红军扩至约二十万，击退四次“围剿”（大英百科）。'),
    cult=C_('Schools and mass organisations; propaganda culture.', '兴办学校与群众团体；宣传文化。'),
    tech=C_('Radio and coded telegraphy in the Red Army; otherwise rural technology.', '红军用无线电与密电；余为乡村技术。'),
    gov=C_('Constitution, courts and soviets, but purges and leftist policies after 1932.', '有宪法、法院与苏维埃，然1932年后有肃反与左倾政策。'),
    soc=C_('Poor peasants raised, landlords and rich peasants dispossessed and disfranchised.', '贫农翻身，地主富农被剥夺财产与选举权。'))
CSR_G2 = dict(
    econ=D_('A poor loess region after the loss of the southern soviets.', '失南方苏区后据贫瘠之黄土高原。'),
    mil=C_('Survived the Long March with heavy losses; held northern Shaanxi.', '长征中损失惨重而存续；据守陕北。'),
    cult=C_('Party schools and propaganda in northern Shaanxi.', '陕北之党校与宣传。'),
    tech=C_('Radio and coded telegraphy in the Red Army; otherwise rural technology.', '红军用无线电与密电；余为乡村技术。'),
    gov=C_('The central government reduced to its Northwest Office; party leadership reshaped at Zunyi.', '中央政府缩为西北办事处；遵义会议改组领导。'),
    soc=C_('Peasant society of northern Shaanxi under land reform.', '陕北农民社会，行土地革命。'))
rate(CSR, [CSR_G1, CSR_G2] if SW['D5'] == 'a' else [CSR_G1])
d.add_name(CSR, 'alternative', 'Jiangxi Soviet', '江西苏维埃', start='1931', end='1934', source=SRC_C, note_en='Often used for the whole state (enwiki; Britannica)',
           note_zh='常以指全国（英文维基；大英百科）')
d.set_crosswalk(CSR, 'Communist Party of China', relation='part', wikidata='Q17427', source=CLIO,
                note_en='Cliopatria 1932–1949; the CSR is its 1932–1937 part', note_zh='Cliopatria 1932—1949年；中华苏维埃共和国为其1932—1937年部分')
d.add_flag(CSR, start=1934, end=END_C, commons_file='National Flag of Chinese Soviet Republic.svg', evidence='official', certainty='certain',
           name_en='Flag of the Chinese Soviet Republic', name_zh='中华苏维埃共和国国旗', source=W + ';' + FOTW,
           note_en='Red with the national emblem, adopted by the Second National Soviet Congress (1934), after the draft constitution of January 1934 '
                   '(art. 77; enwiki "Flag of the Chinese Soviet Republic"). No state flag is attested for 1931–1933 (Red Army flags only).',
           note_zh='红底加国徽，第二次全苏大会（1934年）通过，依1934年1月宪法草案第七十七条（英文维基“中华苏维埃共和国国旗”）。1931—1933年未见国旗（仅有红军军旗）。')

# ================================================================== 6. Fujian (Geng Jingzhong), 1674–1676 (D4)
GENG_EN = ('Geng Jingzhong, the hereditary Prince Jingnan of Fujian since 1671, rose in the third month of 1674 (Kangxi 13), confined the governor-general '
           'Fan Chengmo, called himself Generalissimo of the Armed Forces (总统兵马大将军), restored Ming dress and struck the coin Yumin (Qing shi gao '
           'ch. 474); his generals took southern Zhejiang and eastern Jiangxi, and he invited Zheng Jing of Tungning, who instead seized Zhangzhou and '
           'Quanzhou. He allied with Wu Sangui but took no title from him. When Prince Giyešu\'s army came down from Zhejiang he surrendered (1676).')
GENG_ZH = ('耿精忠1671年袭靖南王，康熙十三年三月（1674年）反，拘总督范承谟，自称总统兵马大将军，蓄发易衣冠，铸“裕民通宝”（《清史稿》卷四百七十四）；其将陷浙南、赣东，'
           '又招东宁郑经为援，郑经反取漳、泉。与吴三桂结盟而未受其封号。康亲王杰书自浙江南下，1676年降清。')
if SW['D4'] == 'a':
    FUJ = newp('fujian', fields={'name_en': 'Fujian', 'name_zh': '福建', 'qualifier_en': 'Geng Jingzhong', 'qualifier_zh': '耿精忠',
                                 'founder_en': 'Geng Jingzhong', 'founder_zh': '耿精忠'},
        spans=[{'start': '1674', 'end': '1676', 'certainty': 'certain', 'source': W + ';' + QSG474 + ';' + BRIT,
                'note_en': 'From Geng Jingzhong\'s revolt (1674; S118 D4 a, under the S114 D4 a rule: his own army, administration and revenue, beyond the '
                           'Qing court\'s control): ' + GENG_EN + ' Ends 1676. Nominal start: 1660 (the Geng feudatory in Fujian under the Qing). Labelled '
                           '"Fujian (Geng Jingzhong)" as the S115 regional regimes; no Wikipedia article of its own.',
                'note_zh': '自耿精忠起兵（1674年；S118 D4 a，依S114 D4 a规则：自有军队、行政与赋入，清廷不能节制）起：' + GENG_ZH +
                           '1676年而止。名义起始：1660年（耿氏藩镇福建，属清）。标作“福建（耿精忠）”，同S115之地方政权；维基无专条。'}],
        phases=[P(1674, 1676, 'Revolt of Geng Jingzhong', '耿精忠之乱',
                  'From Geng Jingzhong\'s revolt (1674): Fujian with southern Zhejiang and eastern Jiangxi in alliance with Wu Sangui, until his surrender '
                  '(1676).', '自耿精忠起兵（1674年）起：据福建及浙南、赣东，与吴三桂结盟，至其降清（1676年）。')],
        src=W + ';' + QSG474, reason='Fujian (Geng Jingzhong) 1674–1676, under the S114 D4 a rule (S118 D4 a)')
    add(FUJ, 'Geng Jingzhong', '耿精忠', 1674, 1676, title='title.dajiangjun', src=W + ';' + QSG474, alt_en='Prince Jingnan', alt_zh='靖南王',
        nen='Generalissimo of the Armed Forces (总统兵马大将军) from the third month of 1674; surrendered in 1676 and was executed in 1682',
        nzh='1674年三月起称总统兵马大将军；1676年降清，1682年被磔')
    han_attrs(FUJ, 1674, 1676, W + ';' + QSG474)
    attr(FUJ, 'government_type', 'gov.mon.absolute', '', 1674, 1676, src=W + ';' + QSG474,
         nen='A feudatory prince\'s military regime with its own generals, officials and coin', nzh='藩王之军事政权，自置将吏，自铸钱')
    attr(FUJ, 'capital', 'place.fuzhou', 'seat', 1674, 1676, src=W + ';' + QSG474, nen='Fuzhou, the Jingnan prince\'s seat', nzh='福州，靖南王府所在')
    d.add_relation(FUJ, QING, 'merged_into', start=1676, certainty='certain', source=W + ';' + QSG474, note_en='Geng Jingzhong surrendered to Prince Giyešu',
                   note_zh='耿精忠降康亲王杰书')
    d.link_event('E00690', FUJ, role='party', marks='start', source=QSG474, note_en='Geng Jingzhong joined the revolt (1674)', note_zh='耿精忠响应三藩之乱（1674年）')
    ev('Surrender of Geng Jingzhong', '耿精忠降清', 'evt.invasion', 1676, 1676, [(FUJ, 'affected', 'end'), (QING, 'party'), (TUNGNING, 'party')],
       'Prince Giyešu\'s army crossed from Zhejiang into Fujian while Zheng Jing held the southern coast; Geng Jingzhong surrendered at Fuzhou.',
       '康亲王杰书自浙江入闽，郑经据闽南沿海；耿精忠于福州降。', src=W + ';' + QSG474)
    M(ids(FUJ)[0], 160, 1675, W + ';' + QSG474, 4, 1675,
      'Estimate at 1675: Fujian (less Zhangzhou and Quanzhou, taken by Zheng Jing) with southern Zhejiang (Wenzhou, Taizhou) and eastern Jiangxi (about '
      '160 thousand km²; no Cliopatria shape, D11). Population: estimate (Fujian had perhaps 4–5 million after the coastal evacuation).',
      '1675年之估计：福建（漳、泉为郑经所取除外）及浙南（温州、台州）、赣东（约16万平方公里；Cliopatria无其形状，D11）。人口：估计（迁界后福建约四五百万）。')
    rate(FUJ, [dict(
        econ=C_('Fujian\'s revenues and coin (Yumin) under war and the coastal evacuation.', '战乱与迁界下之福建赋入与裕民钱。'),
        mil=C_('Took southern Zhejiang and eastern Jiangxi; lost the coast to Zheng Jing.', '取浙南、赣东；沿海反为郑经所夺。'),
        cult=C_('Restored Ming dress; no cultural mark.', '恢复明朝衣冠；无文化建树。'),
        tech=TECH_C,
        gov=C_('A feudatory\'s officials and generals; allies turned on him within two years.', '藩府之将吏；两年内盟友反目。'),
        soc=C_('Han society of Fujian, harmed by the evacuation of the coast.', '福建汉人社会，受迁界之害。'))])
    d.add_name(FUJ, 'alternative', 'Jingnan feudatory', '靖南藩', start='1674', end='1676', source=QSG474, note_en='The fief of the Prince Jingnan',
               note_zh='靖南王之藩')
else:
    X(name_en='Fujian under Geng Jingzhong', name_zh='耿精忠据福建', start=1674, end=1676, outcome='i1', related_polity_id=ZHO, source=W + ';' + QSG474 + ';' + BRIT,
      reason_en='S118 D4 b. ' + GENG_EN + ' Recorded as a feudatory in revolt alongside Wu Sangui that never proclaimed a state of its own, rather than as '
                'a regime under the S114 D4 a rule.',
      reason_zh='S118 D4 b。' + GENG_ZH + '视为与吴三桂同叛之藩镇，未自建国号，不依S114 D4 a规则立为政权。')

# ================================================================== 7. Records of the S86 screening and noticed regimes
X(name_en='Republic of Ezo', name_zh='虾夷共和国', start=1869, end=1869, outcome='i3', related_polity_id=JAPAN, source=W + ';' + BRIT,
  reason_en='Screening C160. Enomoto Takeaki\'s Tokugawa remnant held Hakodate from late 1868 and set up the Ezo Island Government by election (January '
            '1869); the imperial army took Hakodate in June 1869. About five months as a government (enwiki; Britannica: Enomoto surrendered in 1869): under the I3 threshold of about a year.',
  reason_zh='筛选C160。榎本武扬率幕府残部1868年末据箱馆，1869年1月选举成立虾夷岛政府；1869年6月官军取箱馆。作为政府约五个月（英文维基）：不足I3约一年之限。')
X(name_en='Manchu Restoration', name_zh='张勋复辟', start=1917, end=1917, outcome='i3', related_polity_id=ROC, source=W + ';' + BRIT,
  reason_en='Screening C162. Zhang Xun\'s troops restored Puyi in Beijing from 1 to 12 July 1917 (event E00736 of the Republic of China); Duan Qirui retook Beijing on 14 July (Britannica). About two weeks (I3).',
  reason_zh='筛选C162。张勋之兵于1917年7月1日至12日在北京拥溥仪复辟（中华民国事件E00736）；7月14日段祺瑞收复北京（大英百科）。约两周（I3）。')
X(name_en='Chinese soviets before 1931', name_zh='1928—1931年之苏区', start=1928, end=1931, outcome='non_polity', related_polity_id=ROC, source=W + ';' + CLIO,
  reason_en='Screening C165. The Communist base areas from the Jinggang Mountains (1928) to the founding congress were separate soviets under the party\'s '
            'regional committees, without a state of their own until the Chinese Soviet Republic was proclaimed (1931, S118); Cliopatria "Chinese '
            'Communists" 1928–1931.',
  reason_zh='筛选C165。自井冈山（1928年）至成立大会之中共根据地为各地区委领导之分散苏区，至中华苏维埃共和国宣告成立（1931年，S118）前无统一国家；Cliopatria“Chinese Communists”1928—1931年。')
X(name_en='Beiping National Government (Enlarged Conference)', name_zh='扩大会议北平国民政府', start=1930, end=1930, outcome='i3', related_polity_id=ROC,
  source=W + ';' + CLIO,
  reason_en='Screening C166. The Enlarged Conference of Wang Jingwei, Yan Xishan and Feng Yuxiang set up a rival National Government at Beiping in '
            'September 1930 during the Central Plains War (E00741); it dissolved when Zhang Xueliang entered the war for Nanjing that autumn. A rival '
            'government of the same republic for about two months (I3; v1.9); Cliopatria "Anti-Kuomintang Coalition".',
  reason_zh='筛选C166。中原大战（E00741）中，汪精卫、阎锡山、冯玉祥之扩大会议于1930年9月在北平另立国民政府；同年秋张学良助南京入关，即解散。同一共和国之对立政府约两月'
            '（I3；v1.9）；Cliopatria“Anti-Kuomintang Coalition”。')
X(name_en='Fujian People\'s Government', name_zh='福建人民政府', start=1933, end=1934, outcome='i3', related_polity_id=ROC, source=W + ';' + BRIT,
  reason_en='Noticed (S118). The 19th Route Army\'s leaders proclaimed the People\'s Revolutionary Government of the Republic of China at Fuzhou on 22 '
            'November 1933; Nanjing\'s armies ended it on 13 January 1934 (enwiki; Britannica: the revolt led Nanjing to reassert control of the province). Under two months (I3).',
  reason_zh='附带发现（S118）。十九路军将领于1933年11月22日在福州宣布成立中华共和国人民革命政府；1934年1月13日为南京军所平（英文维基）。不足两月（I3）。')
X(name_en='First East Turkestan Republic', name_zh='东突厥斯坦伊斯兰共和国', start=1933, end=1934, outcome='i3', related_polity_id=ROC, source=W,
  reason_en='Screening C168. The Turkic Islamic Republic of East Turkestan was proclaimed at Kashgar on 12 November 1933; the Hui forces of Ma Zhancang '
            'and Ma Fuyuan took Kashgar in February 1934, and enwiki ends it on 16 April 1934. About five months (I3). No independent source could be read for the dates (§10 S4).',
  reason_zh='筛选C168。东突厥斯坦伊斯兰共和国1933年11月12日于喀什噶尔宣布成立；1934年2月马占仓、马福元之回军取喀什噶尔，英文维基以1934年4月16日为终。约五个月（I3）。其年代未能读到独立来源（§10 S4）。')
X(name_en='Mengjiang (with the Mongol Military Government)', name_zh='蒙疆（蒙古军政府）', start=1936, end=1945, outcome='i2_t3', related_polity_id=JAPAN, source=W + ';' + BRIT,
  reason_en='Screening C171. The Mongol Military Government (12 May 1936) and the Mengjiang United Autonomous Government (1939) under Prince Demchugdongrub '
            'were created by the Kwantung Army, and from 1940 placed under the Wang Jingwei regime (X0038); returned to China in 1945 (Britannica: Japanese-occupied Inner Mongolia under the Federated Mengjiang Commission, 1937). A state created by a '
            'patron (I2 T3), as Manchukuo (X0037).',
  reason_zh='筛选C171。德王之蒙古军政府（1936年5月12日）与蒙疆联合自治政府（1939年）为关东军所建，1940年起名义上隶汪精卫政权（X0038）；1945年归还中国。'
            '扶植国家（I2 T3），同满洲国（X0037）。')

d.save()
print('S118 new polities:', NEW, 'switches:', SW)
