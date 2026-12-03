"""S116 — S3-G01-G4e: East Asia gap-filling 907–1500, part 5: the Tibetan and south-western states, with the Duan governors of Dali.
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S116-G01-G4e.md. Template: changes/S115_G01_G4d.py.

G4e was split by size in S116: the steppe states (Kerait, Naiman, Tatars, Merkit) go to G4f.

This script:
  1. Tsongkha (Gusiluo's kingdom, Qingtang) 1008/1032–1104 — add (D1 decides the start).
  2. Guge c. 912–1630 — add; D2 decides the Sakya–Yuan period 1277–c. 1363 (dependency gap, or one continuous span).
  3. Xiliangfu (the Liangzhou Tibetans, the Six Valleys) c. 906/948–1016 — add (D3 decides the start).
  4. Ziqi 1100–1259 — add.
  5. The Duan governors of Dali — D4: add Dali (Duan governors) 1365–1382 (a), from 1368 (b), or record i1 (c); 1254–1365 recorded i5_v3.
  6. Records: Luodian (defer), the Luo clan's Ghost State (defer), Mucheng's Hezhou (defer), Purang after 1088 (defer), the Tibetan
     era of fragmentation (non_polity, screening C126).
  7. Events of the polities added, and the Ming conquest of Yunnan (1381–1382) with Ming and the Northern Yuan.

Switches (recommendation first):
  D1 'a' Tsongkha from 1008 (Gusiluo enthroned as tsenpo at Kuozhou and then Zongge by Li Lizun and Wenbuqi; the Song shi records his
     state, its lunpo and its war with Song from 1014) | 'b' from 1032 (the move to Qingtang after Wenbuqi's coup, zhwiki's founding date;
     nominal start 1008).
  D2 'a' Guge with a dependency gap 1277–1363 (after Grags pa lde's death Guge was dominated by the Sakya regime under the Yuan, which
     administered Ngari through its Ngari Korsum marshal office; the house survived and Guge revived after 1363) | 'b' one continuous
     span c. 912–1630 (Sakya overlordship as investiture and tribute; no proof that the house lost its own administration).
  D3 'a' Xiliangfu from c. 906 (enwiki and Tuttle: independent of the Guiyi Circuit by 906; one regime of the city whose leadership passed
     from the Han garrison's descendants to Tibetan chiefs chosen by the townsmen, an internal change, R2) | 'b' from 948 (the first
     Tibetan chief, Zhebu Jiashi, chosen by the townsmen; nominal start 906).
  D4 'a' Dali (Duan governors) 1365–1382 (after the Prince of Liang killed Duan Gong, Duan Bao broke with Liang, sent his own embassy to
     Zhu Yuanzhang and held western Yunnan with his own army; I1 under the S114 D4 rule) | 'b' from 1368 (the fall of the Yuan court:
     only then could no Yuan authority appoint or remove the Duan; nominal start 1365) | 'c' record i1 (hereditary Yuan route
     governors who never claimed a state).

Run from the repo root:  python changes/S116_G01_G4e.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S116_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4')}
assert all(SW[k] in 'ab' for k in ('D1', 'D2', 'D3')) and SW['D4'] in 'abc', SW
d = Data('.', session='S116')
W = 'enwiki;zhwiki'
E = 'enwiki'
Z = 'zhwiki'
EA = 'reg.east_asia'
TIBET_EMP, DALI, NSONG, SSONG, LIAO, XIA = 'P00265', 'P00411', 'P00426', 'P00519', 'P00390', 'P00472'
MONGOL, YUAN, NYUAN, MING = 'P00561', 'P00603', 'P00663', 'P00664'
GUIYI, GANZHOU, RINPUNG, LADAKH, LATER_HAN = 'P00345', 'P00365', 'P00714', 'P01384', 'P00414'
SS492, MS313, JK2021, BRIT = 'songshi492_ws', 'mingshi313_ws', 'jahoda_kalantari2021', 'britannica'

WS_NOTE = 'Read in the built-in browser on 2026-11-10 through the Wikisource API (the web fetch tool cannot reach zh.wikisource)'
d.add_source(SS492, 'Toqto\'a et al., Song shi (宋史), ch. 492, Foreign states 8: Tibet; Gusiluo, Dongzhan, Aligu, Xiazheng, Zhao Sizhong (吐蕃、唃廝囉、董氈、'
             '阿里骨、瞎征、趙思忠傳), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/宋史/卷492', '2026-11-10', WS_NOTE)
d.add_source(MS313, 'Zhang Tingyu et al., Ming shi (明史), ch. 313, Yunnan native officials 1: Yunnan, Dali and others (雲南土司一), read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/明史/卷313', '2026-11-10', WS_NOTE)
d.add_source(JK2021, 'Christian Jahoda and Christiane Kalantari (eds.), Early West Tibetan Buddhist Monuments: Architecture, Art, History and Texts '
             '(Vienna: Austrian Academy of Sciences Press, 2021; Denkschriften 534), introduction', 'https://doi.org/10.1553/978OEAW87776', '2026-11-10',
             'Open-access PDF of the introduction (austriaca.at) read with the web fetch tool on 2026-11-10 (summary): the West Tibetan kingdom founded '
             'when local clans invited Kyide Nyimagon to kingship in a Tiger year, "most probably 906"')

# ------------------------------------------------------------------ vocabulary
d.add_term('titles', source=W, id='title.zongguan', en='Zongguan', zh='总管', gender='m',
           note_en='Hereditary governor (zongguan) of Dali under the Yuan, held by the Duan house from 1261; kept untranslated (A.4)',
           note_zh='元代大理世袭总管，段氏自1261年世袭；保留原称（A.4）')
def place(pid, en, zh, men, mzh, lat, lon, nen, nzh, req, country='CHN', src='enwiki;zhwiki'):
    d.add_term('places', source=src, id=pid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=country, lat=lat, lon=lon, note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid, req)
place('place.qingtang', 'Qingtang', '青唐', 'Xining', '西宁', 36.6239, 101.7787,
      'Qingtang (Shanzhou), Gusiluo\'s seat from 1032, renamed Xining by the Song in 1104; the point is that of Xining.',
      '青唐城（鄯州），1032年起唃厮啰所居，1104年宋改名西宁；坐标取今西宁。', '~Xining')
if SW['D1'] == 'a':
    place('place.zongge', 'Zongge', '宗哥', 'Ping\'an, Haidong', '海东平安区', 36.5020, 102.1080,
          'Zongge city, Gusiluo\'s seat under Li Lizun (about 1014–1023); the point is that of Ping\'an District, Haidong (approximate).',
          '宗哥城，李立遵时唃厮啰所居（约1014—1023年）；坐标取今海东平安区（近似）。', '~Ping\'an, Haidong')
place('place.purang', 'Purang', '普兰', 'Purang County', '普兰县', 30.2904, 81.1771,
      'Purang, the first seat of the West Tibetan kingdom; the point is that of Purang County seat.', '普兰，西部藏地王国最初之都；坐标取今普兰县城。', 'Purang County')
place('place.tholing', 'Tholing', '托林', 'Zanda County', '札达县', 31.4847, 79.8017,
      'Tholing on the Sutlej, Guge\'s capital from the time of Yeshe-Ö (monastery founded 997).', '象泉河畔之托林，益西沃时起为古格都城（997年建寺）。', 'Tholing')
place('place.tsaparang', 'Tsaparang', '扎布让', 'Zanda County', '札达县', 31.4790, 79.6720,
      'Tsaparang, the citadel capital of Guge by the 15th century to 1630.', '扎布让，至迟15世纪起为古格都城，至1630年。', 'Tsaparang')
place('place.xiliang', 'Xiliang', '西凉府', 'Wuwei', '武威', 37.9278, 102.6380,
      'Liangzhou, called Xiliang Prefecture (Xiliangfu) or the Hexi Circuit, seat of the Liangzhou regime (about 906–1016); the point is that of Wuwei.',
      '凉州，称西凉府或河西军，凉州政权治所（约906—1016年）；坐标取今武威。', '~Wuwei, Gansu')
place('place.miluolong', 'Miluolong', '弥鹿笼', 'Luxi County, Yunnan', '云南泸西县', 24.5320, 103.7660,
      'Biluolong or Miluolong, the Ziqi capital in the Milu valley (modern Luxi, Yunnan); location approximate; the point is that of Luxi County.',
      '必罗笼（弥鹿笼），自杞都城，在弥鹿川（今云南泸西）；地望大致；坐标取泸西县（近似）。', '~Luxi County, Yunnan')

# ------------------------------------------------------------------ helpers (as S115)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='CHN'):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.king', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    if s == '' and not sp:
        sp = 'unknown'
    if e == '' and not ep:
        ep = 'unknown'
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
def M(sid, a, ay, asrc, p, py, nen, nzh, psrc=None, acert='disputed', pcert='disputed'):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method='estimate', area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method='estimate', population_source=psrc or asrc,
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
        d.set_rating(sid, source='enwiki;zhwiki', rated_on='2026-11-10', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='new polity graded per phase under rubric v2.1 (standards v1.35 §9, V45)', source='enwiki')
def TIER(y, src_en, src_zh):
    return (f'Evidence tier A (I4 v1.24): first contemporary record {y} ({src_en}).', f'证据等级A（I4 v1.24）：最早同时代记载为{y}年（{src_zh}）。')
TECH_C = C_('The standard technology of its region and time.', '其时其地通行之技术。')
NOCULT = D_('No cultural work of its own in the record.', '史无本朝之文化建树。')
THIN_G = C_('Limited evidence; C by default (rubric G5).', '史料有限；依G5默认为C。')

# ================================================================== 1. Tsongkha, 1008/1032–1104 (D1)
SRC_T = W + ';' + SS492
START_T = 1008 if SW['D1'] == 'a' else 1032
TT = TIER(1014, 'the Song records of Cao Wei\'s battle with "Gusiluo of Zongge" at Sandu valley, in the Song shi', '《宋史》所载曹玮与“宗哥唃廝囉”战于三都谷之宋廷记录')
t_start_en = ('From Gusiluo\'s enthronement (about 1008; S116 D1 a): a boy of the old royal line, born in Gaochang (997), brought to Hezhou at twelve '
              'and set up as tsenpo by the monk Li Lizun of Zongge and the chief Wenbuqi of Miaochuan, first at Kuozhou and then at Zongge, with Li Lizun as '
              'lunpo (chief minister); the Song shi records the realm "growing strong" at Zongge, its war with Song at Sandu valley (1014) and its tribute '
              '(1015). After the defeat Gusiluo moved to Miaochuan with Wenbuqi as lunpo (about 1024), and when Wenbuqi rebelled (1032) he killed him and '
              'moved to Qingtang. ') if SW['D1'] == 'a' else (
              'From the move to Qingtang (1032; S116 D1 b, zhwiki: "with this the Gusiluo state is held to be founded"): Gusiluo, set up as tsenpo by Li '
              'Lizun of Zongge about 1008 and then ruling at Miaochuan with Wenbuqi as lunpo, killed Wenbuqi after his attempted coup and moved to Qingtang. '
              'Nominal start: 1008 (enthronement at Kuozhou and Zongge under the lunpo Li Lizun). ')
t_start_zh = ('自唃厮啰立为赞普（约1008年；S116 D1 a）起：唃厮啰为吐蕃王族之后，997年生于高昌，十二岁至河州，宗哥僧李立遵、邈川大酋温逋奇立之为赞普，先在廓州，后居宗哥城，'
              '李立遵为论逋（相）；《宋史》载其“部族寖彊”、1014年与宋战于三都谷、1015年入贡。战败后唃厮啰徙邈川，以温逋奇为论逋（约1024年）；1032年温逋奇作乱，'
              '唃厮啰杀之，徙居青唐。') if SW['D1'] == 'a' else (
              '自徙居青唐（1032年；S116 D1 b，中文维基：“至此，唃厮啰国被认为立国”）起：唃厮啰约1008年为宗哥李立遵立为赞普，后居邈川以温逋奇为论逋；温逋奇政变未遂，'
              '唃厮啰杀之，徙居青唐。名义起始：1008年（以李立遵为论逋，立于廓州、宗哥）。')
TSONG = newp('tsongkha', fields={'name_en': 'Tsongkha', 'name_zh': '唃厮啰', 'founder_en': 'Gusiluo', 'founder_zh': '唃厮啰', 'enwiki': 'Tsongkha'},
    spans=[{'start': START_T, 'end': '1104', 'start_precision': 'circa' if SW['D1'] == 'a' else 'exact', 'certainty': 'probable', 'source': SRC_T,
            'note_en': t_start_en +
                       'At Qingtang he beat off Li Yuanhao\'s invasion (1035–1036), took in the Liangzhou Tibetans and many Uyghurs after Xia took Liangzhou, '
                       'and grew rich on the trade of Gaochang and the west through Qingtang; the Song gave him the titles of a military governor (from 1032) '
                       'and an annual stipend, and he greeted the Song envoy Liu Huan (1040) with "is my uncle the Son of Heaven well?" without bowing: a '
                       'nominal relationship. The realm was divided among his sons before his death (Mozhanjiao at Zongge, Xiazhan at Kangu, Xiazhan\'s son '
                       'Mucheng at Hezhou); Dongzhan, the strongest, held the land north of the Yellow River (Song shi). Wang Shao took the Xihe region and '
                       'Hezhou from Mucheng (1072–1073); Dongzhan, Prince of Wuwei (1081), died in 1086 (Song shi: Yuanyou 1; zhwiki\'s table has 1083), and '
                       'his adopted son Aligu and Aligu\'s son Xiazheng followed. Not a gap in 1099: Wang Zhan took Miaochuan and Qingtang (seventh to ninth '
                       'month of 1099), but the Tibetans retook Qingtang within weeks and Xibawen and his son Xisheluosa held it (intercalary ninth month), '
                       'under a year (§3.3a). Ends 1104: Wang Hou took Huangzhou (Miaochuan) and Shanzhou (Qingtang) in 1103–1104 and renamed Qingtang '
                       'Xining; Xisheluosa fled to the Kokonor. Song annexation followed (Longyou protectorate, 1116). Some scholars see the realm as a '
                       'tribal confederation rather than a state (zhwiki). Nominal start used by enwiki: 997 (Gusiluo\'s birth). ' + TT[0],
            'note_zh': t_start_zh +
                       '居青唐时，击退李元昊之侵（1035—1036年）；元昊取凉州后，潘罗支旧部及回纥数万归之；高昌诸国商人皆趋鄯州贸易，以故富强。宋授以节度使等官（1032年起）、'
                       '岁给俸钱；1040年宋使刘涣至，唃厮啰“平揖不拜”，称“阿舅天子安否”：名义关系。生前其地已分于诸子（磨毡角居宗哥，瞎毡居龛谷，瞎毡子木征居河州），'
                       '“董氊最彊，獨有河北之地”（《宋史》）。1072—1073年王韶自木征手中取熙河及河州；董毡1081年进封武威郡王，1086年卒（《宋史》元祐元年；中文维基表作1083年），'
                       '养子阿里骨及其子瞎征相继。1099年非中断：王赡七至九月取邈川、青唐，旬月间蕃众复夺青唐，溪巴温父子据之（闰九月），不足一年（§3.3a）。1104年而止：'
                       '王厚1103—1104年取湟州（邈川）、鄯州（青唐），改青唐为西宁，溪赊罗撒遁入青海。宋旋置陇右都护府（1116年）。或以其为部落联盟而非政权（中文维基）。'
                       '英文维基之名义起始：997年（唃厮啰生年）。' + TT[1]}],
    phases=([P(1008, 1032, 'Zongge and Miaochuan', '宗哥、邈川时期',
               'From Gusiluo\'s enthronement (about 1008): the young tsenpo at Zongge and Miaochuan under the lunpos Li Lizun and Wenbuqi, until Wenbuqi\'s '
               'coup and the move to Qingtang (1032).',
               '自唃厮啰立为赞普（约1008年）起：幼主居宗哥、邈川，论逋李立遵、温逋奇当国，至温逋奇政变、徙居青唐（1032年）。')] if SW['D1'] == 'a' else []) + [
            P(1032, 1065, 'Gusiluo at Qingtang', '唃厮啰居青唐时期',
              'From the move to Qingtang (1032): Gusiluo ruling in his own right, allied with Song against Xia, until his death (1065).',
              '自徙居青唐（1032年）起：唃厮啰亲政，联宋抗夏，至其卒（1065年）。'),
            P(1065, 1104, 'Dongzhan to Xisheluosa', '董毡至溪赊罗撒',
              'From Dongzhan\'s accession (1065): the divided realm under Dongzhan, Aligu and Xiazheng, losing the Xihe region to Song (1072), until the Song '
              'conquest of Qingtang (1104).',
              '自董毡嗣位（1065年）起：董毡、阿里骨、瞎征据分裂之国，1072年失熙河于宋，至宋取青唐（1104年）。')],
    src=SRC_T, reason=f'Tsongkha {START_T}–1104, a Tibetan kingdom in Qinghai (screening C127; S116 D1 {SW["D1"]})')
add(TSONG, 'Gusiluo', '唃厮啰', START_T, 1065, title='title.tsenpo', sp='circa' if SW['D1'] == 'a' else '', alt_en='Gyelsé', alt_zh='欺南陵温篯逋',
    src=SRC_T, nen='Born 997 at Gaochang; personal name Qinanling Wenqianbu; enthroned about 1008' + ('' if SW['D1'] == 'a' else ' (before the span)') +
                   '; died 1065 (Song shi: winter of Zhiping 2)',
    nzh='997年生于高昌；本名欺南陵温篯逋；约1008年立' + ('' if SW['D1'] == 'a' else '（在本政权起始前）') + '；1065年卒（《宋史》：治平二年冬）')
if SW['D1'] == 'a':
    add(TSONG, 'Li Lizun', '李立遵', 1008, 1023, title='title.lonchen', role='effective_ruler', sp='circa', ep='circa', alt_en='Zongge Seng', alt_zh='宗哥僧',
        src=SRC_T, nen='Monk of Zongge, lunpo (chief minister) who held power for the young Gusiluo and sought the title of tsenpo from Song; broke with him '
                       'after Sandu valley (1014)', nzh='宗哥僧，为论逋（相），挟幼主专权，向宋求赞普之号；三都谷战后与唃厮啰不协')
    add(TSONG, 'Wenbuqi', '温逋奇', 1024, 1032, title='title.lonchen', role='effective_ruler', sp='circa', src=SRC_T,
        nen='Chief of Miaochuan, lunpo after the move to Miaochuan; imprisoned Gusiluo in a pit and was killed (1032)',
        nzh='邈川大酋，徙邈川后为论逋；囚唃厮啰于阱中，旋被杀（1032年）')
add(TSONG, 'Dongzhan', '董毡', 1065, 1086, title='title.tsenpo', src=SRC_T, nen='Third son of Gusiluo; Prince of Wuwei (1081); died 1086 (Song shi; zhwiki 1083)',
    nzh='唃厮啰第三子；1081年封武威郡王；1086年卒（《宋史》；中文维基作1083年）')
add(TSONG, 'Aligu', '阿里骨', 1086, 1096, title='title.tsenpo', src=SRC_T, nen='Adopted son of Dongzhan, of Khotanese birth; died 1096',
    nzh='董毡养子，本于阗人；1096年卒')
add(TSONG, 'Xiazheng', '瞎征', 1097, 1099, title='title.tsenpo', src=SRC_T, alt_en='Bangbiaoqian', alt_zh='邦彪篯',
    nen='Son of Aligu; fled to the Song army (eighth month of 1099); died at Dengzhou 1102', nzh='阿里骨子；1099年八月降宋；1102年卒于邓州')
add(TSONG, 'Longza', '陇拶', 1099, 1099, title='title.tsenpo', src=SRC_T, alt_en='Zhao Huaide', alt_zh='赵怀德',
    nen='Son of Mucheng, set up at Qingtang by Xinmouqinzhan (eighth month of 1099); surrendered to Wang Zhan (ninth month); later the Song\'s Prince '
        'of Anhua', nzh='木征之子，1099年八月为心牟钦毡立于青唐；九月降王赡；后为宋安化郡王')
add(TSONG, 'Xisheluosa', '溪赊罗撒', 1099, 1104, title='title.tsenpo', src=SRC_T,
    nen='Son of Xibawen (a kinsman of Dongzhan), with whom he held Qingtang after the Song withdrawal (1099); fled to the Kokonor (1104)',
    nzh='溪巴温（董毡疏族）之子，宋军退后与其父据青唐（1099年）；1104年遁入青海')
attr(TSONG, 'ethnic_group', 'eth.tibetan', 'ruling', START_T, 1104, src=SRC_T)
attr(TSONG, 'language', 'lang.classical_tibetan', 'official', START_T, 1104, cert='probable', src=E, nen='The written language of the Tibetan polities of the age',
     nzh='其时吐蕃诸政权之书面语')
attr(TSONG, 'religion', 'rel.vajrayana_buddhism', 'official', START_T, 1104, src=SRC_T, nen='"They revere the Buddha" (Song shi); Gusiluo was called "son of Buddha"',
     nzh='“尊釋氏”（《宋史》）；唃厮啰意为“佛子”')
attr(TSONG, 'government_type', 'gov.mon.absolute', '', START_T, 1104, src=SRC_T,
     nen='A tsenpo with a lunpo (chief minister) over the Tibetan tribes of Amdo; some see a tribal confederation (zhwiki)',
     nzh='赞普以论逋辅政，统安多吐蕃诸部；或以为部落联盟（中文维基）')
if SW['D1'] == 'a':
    attr(TSONG, 'capital', 'place.zongge', 'seat', 1008, 1024, primary='false', sp='circa', ep='circa', src=SRC_T, nen='Zongge city (after Kuozhou), under Li Lizun',
         nzh='宗哥城（继廓州之后），李立遵时')
    attr(TSONG, 'capital', 'place.ledu', 'seat', 1024, 1032, primary='false', sp='circa', src=SRC_T, nen='Miaochuan (modern Ledu), under Wenbuqi',
         nzh='邈川（今乐都），温逋奇时')
attr(TSONG, 'capital', 'place.qingtang', 'seat', 1032, 1104, src=SRC_T, nen='Qingtang (Shanzhou), from 1032', nzh='青唐（鄯州），1032年起')
d.add_relation(TSONG, NSONG, 'vassal_of', start=1032, end=1104, certainty='certain', source=SS492,
               note_en='Nominal: Song titles and stipends from 1032 (military governor, Prince of Wuwei); Gusiluo "greeted the envoy without bowing"',
               note_zh='名义：1032年起受宋官爵俸禄（节度使、武威郡王）；唃厮啰见宋使“平揖不拜”')
d.add_relation(TSONG, NSONG, 'merged_into', start=1104, certainty='certain', source=SS492, note_en='Wang Hou took Qingtang and renamed it Xining',
               note_zh='王厚取青唐，改名西宁')
if SW['D1'] == 'a':
    ev('Battle of Sandu Valley', '三都谷之战', 'evt.battle', 1014, 1014, [(TSONG, 'affected'), (NSONG, 'party')],
       'Cao Wei routed the army of Gusiluo, Li Lizun and the Qiang of Lanzhou and Hezhou at Sandu valley near Fuqiang (ninth month of 1014); enwiki dates it 1017.',
       '曹玮大破唃厮啰、李立遵及兰州、河州诸羌之兵于伏羌砦三都谷（1014年九月）；英文维基系于1017年。', src=SRC_T)
ev('Wenbuqi\'s coup', '温逋奇之乱', 'evt.coup', 1032, 1032, [(TSONG, 'affected', 'start' if SW['D1'] == 'b' else '')],
   'The lunpo Wenbuqi imprisoned Gusiluo in a pit; freed by a guard, Gusiluo killed him and moved his seat to Qingtang.',
   '论逋温逋奇囚唃厮啰于阱中，守阱人出之，唃厮啰集兵杀温逋奇，徙居青唐。', src=SRC_T)
ev('Li Yuanhao\'s invasion of Tsongkha', '李元昊攻唃厮啰', 'evt.invasion', 1035, 1036, [(TSONG, 'affected'), (XIA, 'party')],
   'Li Yuanhao crossed the Yellow River against Qingtang; Gusiluo moved the markers of the fords, and the Xia army drowned "eight or nine in ten" in its retreat.',
   '李元昊渡河攻河湟，唃厮啰潜移其插帜于深处，夏军败归视帜而渡，溺死十八九。', src=SRC_T)
ev('Wang Shao\'s Xihe campaign', '王韶熙河之役', 'evt.invasion', 1072, 1073, [(TSONG, 'affected'), (NSONG, 'party')],
   'Wang Shao took Wushengjun (Xizhou) and Hezhou from Mucheng; the Song set up the Xihe circuit, and Tsongkha turned to Xia.',
   '王韶自木征手中取武胜军（熙州）、河州，宋置熙河路，唃厮啰国转而联夏。', src=SRC_T)
ev('Wang Zhan\'s capture of Qingtang', '王赡取青唐', 'evt.invasion', 1099, 1099, [(TSONG, 'affected'), (NSONG, 'party')],
   'Wang Zhan took Miaochuan and Qingtang; Xiazheng and Longza surrendered, but the Tibetans retook Qingtang within weeks and the Song withdrew.',
   '王赡取邈川、青唐，瞎征、陇拶相继出降；旬月间蕃众复夺青唐，宋军撤出。', src=SRC_T)
ev('Song conquest of Qingtang', '宋取青唐', 'evt.invasion', 1103, 1104, [(TSONG, 'affected', 'end'), (NSONG, 'party')],
   'Wang Hou took Huangzhou and Shanzhou with thirty thousand men; Qingtang was renamed Xining and Xisheluosa fled to the Kokonor.',
   '王厚率兵三万复湟、鄯，改青唐为西宁，溪赊罗撒遁入青海。', src=SRC_T)
TS_EST = ('No count survives; an order of magnitude from the Song shi\'s figures for its troops ("sixty or seventy thousand trained soldiers", the levy of '
          '1081 of 30,000 plus 120,000 men) and for the tribes under it. No Cliopatria polygon of its own (Cliopatria\'s "Tibetans" covers the plateau). ')
TS_EST_Z = '无户口可考；据《宋史》所载兵数（“勝兵六七萬”，1081年发兵三万及六部兵十二万）及所统部族估其数量级。Cliopatria无其单独多边形（“Tibetans”覆盖全高原）。'
tg = []
if SW['D1'] == 'a':
    M(ids(TSONG)[0], 40, 1020, 'enwiki;zhwiki;' + SS492, 0.3, 1020,
      'Estimate at 1020: Zongge, Miaochuan and Kuozhou on the Huang river (about 40 thousand km²). ' + TS_EST,
      '1020年之估计：湟水流域之宗哥、邈川、廓州（约4万平方公里）。' + TS_EST_Z)
    tg.append(dict(
        econ=C_('Tribute and horse trade with Song from 1015.', '1015年起向宋入贡、市马。'),
        mil=D_('Routed by Cao Wei at Sandu valley (1014).', '1014年为曹玮大破于三都谷。'),
        cult=NOCULT, tech=TECH_C,
        gov=D_('A boy tsenpo under self-serving lunpos; the people "did not adhere".', '幼主受制于论逋，“國人不附”。'),
        soc=C_('Tibetan tribes of the Huang valley rallying to a royal heir.', '湟水吐蕃诸部归附王裔。')))
i0 = 1 if SW['D1'] == 'a' else 0
M(ids(TSONG)[i0], 120, 1050, 'enwiki;zhwiki;' + SS492, 0.6, 1050,
  'Estimate at 1050: from Sandu valley (Gangu) to the Kokonor, north to the Qilian range and south to Golog (zhwiki), about 120 thousand km². ' + TS_EST,
  '1050年之估计：东南至三都谷（甘谷），西至青海湖，北接祁连山，南至果洛（中文维基），约12万平方公里。' + TS_EST_Z)
M(ids(TSONG)[i0 + 1], 90, 1081, 'enwiki;zhwiki;' + SS492, 0.6, 1081,
  'Estimate at 1081: the land north of the Yellow River after the loss of Xihe and Hezhou to Song (1072–1073), about 90 thousand km². ' + TS_EST,
  '1081年之估计：1072—1073年失熙河、河州于宋后之河北之地，约9万平方公里。' + TS_EST_Z)
tg += [dict(
    econ=B_('Qingtang the hub of Gaochang\'s and Khotan\'s trade with Song; "rich and strong".', '青唐为高昌、于阗通宋商路之枢纽，“以故富強”。'),
    mil=B_('Twice destroyed Li Yuanhao\'s armies at the fords (1035–1036) and kept Xia out.', '两败李元昊于河湟（1035—1036年），夏不敢窥其境。'),
    cult=C_('Buddhist kingship; a centre of the Amdo revival of monastic Buddhism.', '佛子之王；安多佛教复兴之中心。'),
    tech=TECH_C,
    gov=C_('Tsenpo, lunpo and "written laws"; realm divided among sons.', '赞普、论逋，“立文法”；诸子分领其地。'),
    soc=C_('Took in the Liangzhou Tibetans and tens of thousands of Uyghurs.', '收纳潘罗支旧部及回纥数万。')),
  dict(
    econ=C_('Tribute of pearls, frankincense, ivory and horses to Song.', '向宋贡真珠、乳香、象牙、马。'),
    mil=C_('Fielded 150,000 men for Song (1081); lost Xihe to Wang Shao.', '1081年为宋发兵十五万；熙河为王韶所取。'),
    cult=C_('Buddhist kingship continued.', '佛教王统延续。'),
    tech=TECH_C,
    gov=D_('Harsh rule under Aligu and Xiazheng; succession strife and secession.', '阿里骨、瞎征峻刑嗜杀；继承纷争，部众离析。'),
    soc=D_('Feuds among the chiefs; 1099–1104 lost to Song.', '诸酋相攻；1099—1104年为宋所并。'))]
rate(TSONG, tg)
d.add_name(TSONG, 'alternative', 'Gusiluo', '唃厮啰国', start=str(START_T), end='1104', source=W, note_en='After its founder (zhwiki title)', note_zh='以其建立者为名（中文维基条目名）')
d.add_name(TSONG, 'historiographic', 'Qingtang', '青唐', start='1032', end='1104', source=W, note_en='After its seat (Qingtang kingdom, Qingtang Tibetans)',
           note_zh='以其都城为名（青唐国、青唐吐蕃）')
d.set_crosswalk(TSONG, 'Tibetans', relation='part', wikidata='Q187985', source=E,
                note_en='Cliopatria\'s "Tibetans" (850–1259) covers the plateau in the era of fragmentation; no entity of its own',
                note_zh='Cliopatria之“Tibetans”（850—1259年）覆盖分裂时期之高原；无单独实体')

# ================================================================== 2. Guge, c. 912–1630 (D2)
SRC_G = W + ';' + JK2021 + ';' + BRIT
TG = TIER(1042, 'the Tabo renovation inscription of about 1042 naming Ye shes \'od (Jahoda and Kalantari 2021); the Tibetan histories are later',
          '约1042年塔波寺重修题记载益西沃之名（Jahoda、Kalantari 2021）；藏文史书晚出')
G_END1 = 1277 if SW['D2'] == 'a' else 1630
g_s1_en = ('From Kyide Nyimagon\'s kingdom in Ngari (about 912; enwiki and the Ladakh chronicles; Jahoda and Kalantari 2021: invited by the local clans to '
           'kingship in a Tiger year, "most probably 906"): a great-grandson of Langdarma who fled Central Tibet (910), married into the \'Bro house of Purang '
           'and ruled Purang, Guge, Maryul (Ladakh) and Zanskar (Britannica: a scion of the old royal family "migrated to western Tibet and founded successor '
           'kingdoms there"). At his death (about 930) the realm was divided: Maryul to Palgyigon, Zanskar to Detsukgon, and the core, Guge and Purang, to '
           'Tashigon, whose son Yeshe-Ö (Srong nge) reunited Zanskar and Spiti with it, issued the great edict of 986 and the religious edict of 988, '
           'founded Tholing (997) and sent Rinchen Zangpo to Kashmir; Byang chub \'Od invited Atiśa (1042). After rTse lde\'s murder (1088) a brother '
           'became king in Purang and the usurping nephew dBang lde carried the line on in Guge (one polity: §3.2); Karakhanid invasions cost the lives '
           'of \'Od lde (1037) and bKra shis rtse (before 1137); in the 13th century outsiders (dGe \'bum, La ga) ruled, and the Mongol khagan gave Ngari '
           'nominally to Drigung (1240); Grags pa lde, a prince of Lho stod, reunited Guge about 1265. ')
g_s1_zh = ('自吉德尼玛衮立国于阿里（约912年；英文维基、《拉达克王统记》；Jahoda、Kalantari 2021：当地诸氏族于虎年迎立为王，“最可能为906年”）起：朗达玛曾孙，910年逃出卫藏，'
           '娶普兰没卢氏之女，据普兰、古格、玛域（拉达克）、赞斯卡（不列颠百科：王族后裔“徙于西藏西部，建继起诸国”）。约930年卒，国分为三：玛域归长子贝吉衮，赞斯卡归德祖衮，'
           '本土古格、普兰归扎西衮；其子益西沃（松艾）复并赞斯卡、斯匹提，986年颁大诏书，988年颁法律，997年建托林寺，遣仁钦桑布赴迦湿弥罗；绛曲沃迎请阿底峡（1042年）。'
           '1088年泽德被杀，其弟王普兰，篡位之侄旺德于古格续其王统（同一政权：§3.2）；喀喇汗朝入侵，沃德（1037年）、扎西孜（1137年前）相继战死；13世纪外人（格本、拉嘎）'
           '据之，1240年蒙古大汗名义上以阿里予止贡寺；约1265年洛堆王子扎巴德重统古格。')
if SW['D2'] == 'a':
    g_spans = [{'start': '912', 'end': '1277', 'start_precision': 'circa', 'certainty': 'disputed', 'source': SRC_G,
                'note_en': g_s1_en + 'Ends 1277: after Grags pa lde\'s death Guge was dominated by the Sakya regime, the Yuan\'s viceroys of Tibet (enwiki; Britannica: '
                           'the Sakya lamas "became viceroys of Tibet on behalf of the Mongol emperors", with the land reorganised into myriarchies), and the Yuan '
                           'administered Ngari through its Ngari Korsum marshal office (zhwiki); its kings are unknown until the 1390s (S116 D2 a). ' + TG[0],
                'note_zh': g_s1_zh + '1277年而止：扎巴德卒后，古格为萨迦政权所控，萨迦为元之西藏总制（英文维基；不列颠百科：萨迦喇嘛“代蒙古皇帝为西藏之总督”，地分万户），'
                           '元以纳里速古鲁孙元帅府统阿里（中文维基）；至1390年代其王名皆不可考（S116 D2 a）。' + TG[1]},
               {'start': '1363', 'end': '1630', 'start_precision': 'circa', 'certainty': 'disputed', 'source': SRC_G,
                'note_en': 'After a dependency gap (1277–1363: Sakya and Yuan rule over Ngari), Guge "was again strengthened" as the Yuan and its Sakya protégés '
                           'declined (enwiki; Britannica: the fall of the Yuan "brought down Sa-skya after 80 years of power"). The royal house survived: the '
                           'kings of the 1390s were sons of earlier Guge rulers (Petech and Vitali, in enwiki), so the same house and title return (§3.3a v1.9, '
                           'as Goryeo under the Yuan). Guge took Purang (1378), briefly ruled Ladakh in the late 14th century, acknowledged the Rinpungpa rulers '
                           'of Tsang from 1499 (tribute, own house and army: I5), and its kings built lavishly and favoured the Gelug. The Jesuits António de '
                           'Andrade and Manuel Marques reached Tsaparang (1624) and were allowed a church. Ends 1630: rebel commanders called in Sengge Namgyal '
                           'of Ladakh, who besieged Tsaparang; Tashi Drakpa De surrendered on terms and was deported to Ladakh with his kin (zhwiki: 1635). '
                           'Ladakh held Guge until the Tibetan conquest of 1679–1680.',
                'note_zh': '经依附中断（1277—1363年：萨迦与元朝统治阿里）后，元及其所扶萨迦衰落，古格“复强”（英文维基；不列颠百科：元亡“使掌权八十年之萨迦随之倾覆”）。'
                           '王室未绝：1390年代诸王为古格先王之子（毕达克、维塔利，见英文维基），故同一王室、同一王号复立（§3.3a v1.9，同元代之高丽）。古格1378年取普兰，'
                           '14世纪末一度统治拉达克，1499年起奉藏地仁蚌巴为主（入贡而自有王统与军队：I5），诸王大兴佛寺、崇奉格鲁派。1624年耶稣会士安德拉德、马奎斯至扎布让，'
                           '获准建堂。1630年而止：叛将引拉达克森格南杰围扎布让，赤扎西扎巴德约降，与宗族被徙拉达克（中文维基作1635年）。拉达克据古格至1679—1680年西藏收复。'}]
else:
    g_spans = [{'start': '912', 'end': '1630', 'start_precision': 'circa', 'certainty': 'disputed', 'source': SRC_G,
                'note_en': g_s1_en + 'Not a gap 1277–1363 (S116 D2 b): after Grags pa lde\'s death Guge was dominated by the Sakya regime, the Yuan\'s viceroys of '
                           'Tibet (enwiki; Britannica), but its kings, unknown by name until the 1390s, were sons of earlier rulers, and overlordship with '
                           'investiture and tribute does not end a polity (I5, the Rus model). Guge revived after 1363, took Purang (1378), acknowledged the '
                           'Rinpungpa from 1499 and received the Jesuits at Tsaparang (1624). Ends 1630: rebel commanders called in Sengge Namgyal of Ladakh, '
                           'who besieged Tsaparang; Tashi Drakpa De surrendered and was deported to Ladakh (zhwiki: 1635). ' + TG[0],
                'note_zh': g_s1_zh + '1277—1363年非中断（S116 D2 b）：扎巴德卒后古格为元之西藏总制萨迦政权所控（英文维基；不列颠百科），然诸王（1390年代前名不可考）'
                           '为先王之子，宗主之册封、入贡不终结政权（I5，罗斯模式）。1363年后古格复强，1378年取普兰，1499年起奉仁蚌巴为主，1624年耶稣会士至扎布让。1630年而止：'
                           '叛将引拉达克森格南杰围扎布让，赤扎西扎巴德降，被徙拉达克（中文维基作1635年）。' + TG[1]}]
g_ph = [P(912, 930, 'Kyide Nyimagon\'s Ngari', '吉德尼玛衮之阿里',
          'From Kyide Nyimagon\'s establishment in Ngari (about 912): one kingdom over Purang, Guge, Maryul and Zanskar until its division among his sons (about 930).',
          '自吉德尼玛衮立国阿里（约912年）起：统普兰、古格、玛域、赞斯卡为一国，至其分于诸子（约930年）。'),
        P(930, 1037, 'Purang-Guge to the Karakhanid war', '普兰-古格至喀喇汗之战',
          'From the division of the realm (about 930): Guge and Purang under Tashigon, Yeshe-Ö and Lha lde, the age of the great edicts and of Tholing, until '
          '\'Od lde fell against the Karakhanids (1037).',
          '自分国（约930年）起：扎西衮、益西沃、拉德统古格、普兰，颁大诏书、建托林寺，至沃德战死于喀喇汗军（1037年）。'),
        P(1037, 1088, 'Byang chub \'Od and rTse lde', '绛曲沃与泽德',
          'From the Karakhanid invasion (1037): the monk-king Byang chub \'Od, who invited Atiśa, and his son rTse lde, until rTse lde\'s murder and the '
          'separation of Purang (1088).',
          '自喀喇汗入侵（1037年）起：僧王绛曲沃迎请阿底峡，其子泽德继之，至泽德被杀、普兰分立（1088年）。'),
        P(1088, 1137, 'Guge without Purang', '普兰分立后之古格',
          'From the separation of Purang (1088): dBang lde\'s line in Guge alone, until bKra shis rtse fell in a new Karakhanid invasion (about 1137).',
          '自普兰分立（1088年）起：旺德一系独据古格，至扎西孜战死于喀喇汗再度入侵（约1137年）。'),
        P(1137, 1277, 'From the second Karakhanid invasion', '自喀喇汗再侵',
          'From the Karakhanid invasion (about 1137): regencies, temporary division and outside rulers, until Grags pa lde reunited Guge (about 1265) and '
          'died (1277).',
          '自喀喇汗再侵（约1137年）起：摄政、一度分裂、外人据位，至扎巴德重统古格（约1265年）而卒（1277年）。')]
if SW['D2'] == 'a':
    g_ph += [P(1363, 1499, 'Revival of Guge', '古格复兴',
               'From the decline of Sakya rule (about 1363): the Guge kings again independent, taking Purang (1378), until they acknowledged the Rinpungpa (1499).',
               '自萨迦衰落（约1363年）起：古格诸王复立，1378年取普兰，至奉仁蚌巴为主（1499年）。')]
else:
    g_ph += [P(1277, 1378, 'Under Sakya overlordship', '萨迦宗主时期',
               'From Grags pa lde\'s death (1277): Guge dominated by the Sakya regime of the Yuan, its kings unknown by name, until it took Purang (1378).',
               '自扎巴德卒（1277年）起：古格为元之萨迦政权所控，王名不可考，至取普兰（1378年）。'),
             P(1378, 1499, 'Guge and Purang reunited', '古格并普兰',
               'From the conquest of Purang (1378): Guge independent again under rNam rgyal lde and his sons, until they acknowledged the Rinpungpa (1499).',
               '自取普兰（1378年）起：朗杰德父子治下古格复立，至奉仁蚌巴为主（1499年）。')]
g_ph += [P(1499, 1630, 'From the Rinpungpa overlordship', '自奉仁蚌巴为主',
           'From the submission to the Rinpungpa (1499): Guge as a tributary of Tsang with its capital at Tsaparang, until the Ladakhi conquest (1630).',
           '自奉仁蚌巴为主（1499年）起：古格以扎布让为都，为藏地之属国，至拉达克攻灭（1630年）。')]
GUGE = newp('guge', fields={'name_en': 'Guge', 'name_zh': '古格', 'founder_en': 'Kyide Nyimagon', 'founder_zh': '吉德尼玛衮', 'enwiki': 'Guge'},
            spans=g_spans, phases=g_ph, src=SRC_G, codes='CHN;IND',
            reason=f'Guge c. 912–1630, the West Tibetan kingdom (screening C128; S116 D2 {SW["D2"]})')
KG = 'title.king'
for en, zh, s, e, sp, ep, nen, nzh in [
        ('Kyide Nyimagon', '吉德尼玛衮', 912, 930, 'circa', 'circa', 'Great-grandson of Langdarma; founder in Ngari; divided the realm among three sons', '朗达玛曾孙；阿里立国者；分国于三子'),
        ('Tashigon', '扎西衮', 930, 967, 'circa', 'circa', 'Second son of Nyimagon; received Guge and Purang (attested 947)', '尼玛衮次子；得古格、普兰（947年见载）'),
        ('Yeshe-Ö', '益西沃', 967, 988, '', '', 'Srong nge; king and lama; great edict 986, religious edict 988; founded Tholing (997); abdicated 988 (enwiki Yeshe-Ö: c. 975)',
         '松艾；王而为僧；986年颁大诏书，988年颁法律；997年建托林寺；988年逊位（英文维基另作约975年）'),
        ('Khor re', '柯热', 988, 996, '', '', 'Brother (or uncle) of Yeshe-Ö in the Petech–Vitali list', '毕达克、维塔利王表作益西沃之弟（或叔）'),
        ('Lha lde', '拉德', 996, 1024, '', '', 'Son of Khor re', '柯热之子'),
        ('\'Od lde', '沃德', 1024, 1037, '', '', 'Son of Lha lde; killed by the Karakhanids (1037)', '拉德之子；1037年为喀喇汗军所杀'),
        ('Byang chub \'Od', '绛曲沃', 1037, 1057, '', '', 'Brother of \'Od lde, a monk who took secular power; invited Atiśa (1042)', '沃德之弟，以僧掌政；迎请阿底峡（1042年）'),
        ('rTse lde', '泽德', 1057, 1088, '', '', 'Son of Byang chub \'Od; murdered by his nephew (1088)', '绛曲沃之子；1088年为其侄所杀'),
        ('dBang lde', '旺德', 1088, 1095, '', 'circa', 'Nephew of rTse lde, who usurped the throne in Guge', '泽德之侄，篡位于古格'),
        ('bSod nams rtse', '索南孜', 1095, '', 'circa', '', 'Son of dBang lde (reigned into the early 12th century)', '旺德之子（在位至12世纪初）'),
        ('bKra shis rtse', '扎西孜', '', 1137, '', 'circa', 'Son of bSod nams rtse; killed in a Karakhanid invasion before 1137', '索南孜之子；1137年前战死于喀喇汗入侵'),
        ('rTse \'bar btsan', '孜巴赞', 1137, '', 'circa', '', 'Son of bKra shis rtse (12th century; dates unknown); his uncle Jo bo rGyal po was regent', '扎西孜之子（12世纪）；其叔觉卧杰波摄政'),
        ('sPyi lde btsan', '吉德赞', 1160, '', 'century', '', 'Son of rTse \'bar btsan (12th century; dates unknown)', '孜巴赞之子（12世纪；年代不详）'),
        ('rNam lde btsan', '朗德赞', 1190, '', 'century', '', 'Son of sPyi lde btsan (12th or 13th century; dates unknown)', '吉德赞之子（12或13世纪；年代不详）'),
        ('Nyi ma lde', '尼玛德', 1210, '', 'century', '', 'Son of rNam lde btsan (12th or 13th century; dates unknown)', '朗德赞之子（12或13世纪；年代不详）'),
        ('dGe \'bum', '格本', 1230, '', 'century', '', 'Probably an outsider (13th century; dates unknown)', '或为外人（13世纪；年代不详）'),
        ('La ga', '拉嘎', '', 1260, '', 'circa', 'Of foreign origin; died about 1260', '外来者；约1260年卒'),
        ('Chos rgyal Grags pa', '却杰扎巴', 1260, 1265, 'circa', 'circa', 'Ruled about 1260–1265', '约1260—1265年在位'),
        ('Grags pa lde', '扎巴德', 1265, 1277, 'circa', '', 'A prince from Lho stod who reunited Guge and subdued the Ya rtse (Khasa) kingdom; died 1277',
         '洛堆王子，重统古格，降服亚泽（卡萨）王国；1277年卒')]:
    add(GUGE, en, zh, s, e, title=KG, sp=sp, ep=ep, src=W + ';' + JK2021 if s and int(s) < 1100 else W, nen=nen + ' (Petech and Vitali, in enwiki)', nzh=nzh + '（毕达克、维塔利，见英文维基）')
add(GUGE, 'Jo bo rGyal po', '觉卧杰波', 1140, '', sp='century', title='title.regent_shezheng', role='regent', nen='Brother of bKra shis rtse, regent in the mid-12th century (Petech and Vitali, in enwiki)',
    nzh='扎西孜之弟，12世纪中叶摄政（毕达克、维塔利，见英文维基）')
for en, zh, s, e, sp, ep, nen, nzh in [
        ('rNam rgyal lde', '朗杰德', 1396, 1424, 'circa', '', 'Son of a Guge ruler; first known king after the Sakya period', '古格先王之子；萨迦时期后首位可考之王'),
        ('Phun tshogs lde', '平措德', 1424, 1449, '', '', 'Nam mkha\'i dBang po Phun tshogs lde, son of rNam rgyal lde', '南喀旺波平措德，朗杰德之子'),
        ('Sang rgyas lde', '桑杰德', 1449, '', '', '', 'rNam ri Sang rgyas lde, son of Phun tshogs lde', '朗日桑杰德，平措德之子'),
        ('bLo bzang Rab brtan', '洛桑饶丹', '', 1485, '', 'circa', 'Son of Sang rgyas lde; died about 1485', '桑杰德之子；约1485年卒'),
        ('sTod tsha \'Phags pa lha', '帕巴拉', 1485, 1499, 'circa', 'floruit', 'Son of bLo bzang Rab brtan; reigned until after 1499', '洛桑饶丹之子；1499年后仍在位'),
        ('Shakya \'od', '释迦沃', 1505, '', 'century', '', 'Son of \'Phags pa lha (early 16th century; dates unknown)', '帕巴拉之子（16世纪初；年代不详）'),
        ('Jig rten dBang phyug Pad kar lde', '白嘎德', 1537, 1555, 'floruit', 'floruit', 'Attested 1537–1555; probably son of Shakya \'od', '1537—1555年见载；或为释迦沃之子'),
        ('Ngag gi dBang phyug', '阿吉旺秋', 1560, '', 'century', '', '16th century; dates unknown', '16世纪；年代不详'),
        ('Nam mkha dBang phyug', '南喀旺秋', 1570, '', 'century', '', '16th century; dates unknown', '16世纪；年代不详'),
        ('Khri Nyi ma dBang phyug', '赤尼玛旺秋', 1585, '', 'century', '', 'Late 16th century; dates unknown', '16世纪末；年代不详'),
        ('Khri Grags pa\'i dBang phyug', '赤扎巴旺秋', 1600, '', 'floruit', '', 'Attested about 1600', '约1600年见载'),
        ('Khri Nam rgyal Grags pa lde', '赤朗杰扎巴德', 1618, '', 'floruit', '', 'Attested 1618', '1618年见载'),
        ('Tashi Drakpa De', '赤扎西扎巴德', 1622, 1630, 'floruit', '', 'Khri bKra shis Grags pa lde; received the Jesuits (1624); surrendered to Ladakh and was deported (1630)',
         '赤扎西扎巴德；接纳耶稣会士（1624年）；1630年降于拉达克，被徙')]:
    add(GUGE, en, zh, s, e, title=KG, sp=sp, ep=ep, nen=nen + ' (Petech and Vitali, in enwiki)', nzh=nzh + '（毕达克、维塔利，见英文维基）')
G_SP = [(912, 1277), (1363, 1630)] if SW['D2'] == 'a' else [(912, 1630)]
def gattr(att, val, role, s, e, **kw):
    """Guge attribute rows cut to its spans (D2 a: one row per span; the first is primary, as P00411)."""
    first = True
    for a0, a1 in G_SP:
        lo, hi = max(s, a0), min(e, a1)
        if lo > hi:
            continue
        k = dict(kw)
        if not first:
            k['primary'] = 'false'
            k.pop('sp', None)
        elif kw.get('primary') == 'false':
            pass
        attr(GUGE, att, val, role, lo, hi, **k)
        first = False
gattr('ethnic_group', 'eth.tibetan', 'ruling', 912, 1630, src=W)
gattr('language', 'lang.classical_tibetan', 'official', 912, 1630, src=W + ';' + JK2021, nen='Edicts, inscriptions and translations in written Tibetan',
      nzh='诏书、题记与译经皆用藏文')
gattr('religion', 'rel.vajrayana_buddhism', 'official', 912, 1630, src=W + ';' + JK2021,
      nen='Buddhist kingship from the founders; the second diffusion from Yeshe-Ö; Gelug patronage in the 15th–16th centuries',
      nzh='立国即崇佛；益西沃开后弘期上路弘法；15—16世纪崇奉格鲁派')
gattr('government_type', 'gov.mon.absolute', '', 912, 1630, src=W, nen='Hereditary kingship of the Yarlung line, with monk-kings and regents', nzh='雅隆王统世袭，间有僧王与摄政')
attr(GUGE, 'capital', 'place.purang', 'seat', 912, 967, primary='false', sp='circa', ep='circa', cert='probable', src=W,
     nen='Purang, the first seat (enwiki Purang-Guge Kingdom; the Guge article puts Nyimagon\'s capital in Guge)', nzh='普兰，最初之都（英文维基“普兰-古格王国”；“古格”条则谓尼玛衮都于古格）')
gattr('capital', 'place.tholing', 'seat', 967, 1400, sp='circa', ep='century', src=W, nen='Tholing, from Yeshe-Ö', nzh='托林，益西沃时起')
attr(GUGE, 'capital', 'place.tsaparang', 'seat', 1400, 1630, primary='false', sp='century', src=W, nen='Tsaparang, by the 15th century', nzh='扎布让，至迟15世纪起')
if SW['D2'] == 'a':
    d.add_relation(GUGE, RINPUNG, 'vassal_of', start=1499, end=1565, certainty='probable', source=E, note_en='The Guge king acknowledged the Rinpungpa rulers of Tsang',
                   note_zh='古格王奉藏地仁蚌巴为主')
else:
    d.add_relation(GUGE, YUAN, 'vassal_of', start=1277, end=1363, certainty='probable', source=E + ';' + BRIT,
                   note_en='Dominated by the Sakya regime, the Yuan\'s viceroys of Tibet (D2 b)', note_zh='受元之西藏总制萨迦政权控制（D2 b）')
    d.add_relation(GUGE, RINPUNG, 'vassal_of', start=1499, end=1565, certainty='probable', source=E, note_en='The Guge king acknowledged the Rinpungpa rulers of Tsang',
                   note_zh='古格王奉藏地仁蚌巴为主')
d.add_relation(GUGE, LADAKH, 'merged_into', start=1630, certainty='certain', source=W, note_en='Conquered by Sengge Namgyal; held by Ladakh until 1679–1680',
               note_zh='为森格南杰所灭；拉达克据之至1679—1680年')
ev('Division of Kyide Nyimagon\'s kingdom', '吉德尼玛衮分国', 'evt.partition', 930, 930, [(GUGE, 'affected', 'phase')],
   'At his death Nyimagon divided Ngari: Maryul (Ladakh) to Palgyigon, Guge and Purang to Tashigon, Zanskar to Detsukgon (the "three divisions of Ngari").',
   '尼玛衮卒，分阿里为三：玛域（拉达克）归贝吉衮，古格、普兰归扎西衮，赞斯卡归德祖衮（“阿里三围”）。', src=W, start_precision='circa')
ev('Founding of Tholing Monastery', '托林寺创建', 'evt.religious', 997, 997, [(GUGE, 'party')],
   'Yeshe-Ö founded Tholing with Tabo and Khochar; with Rinchen Zangpo\'s translations it began the western branch of the second diffusion of Buddhism.',
   '益西沃建托林寺及塔波、科迦二寺；与仁钦桑布之译经开后弘期上路弘法。', src=W + ';' + JK2021)
ev('Karakhanid invasion of Ngari', '喀喇汗入侵阿里', 'evt.invasion', 1037, 1037, [(GUGE, 'affected', 'phase')],
   '\'Od lde was killed fighting the Karakhanids, who ravaged Ngari; his brother, the monk Byang chub \'Od, took secular power.',
   '沃德与喀喇汗军战死，阿里遭蹂躏；其弟僧人绛曲沃掌世俗之政。', src=E)
ev('Atiśa in Guge', '阿底峡入古格', 'evt.religious', 1042, 1042, [(GUGE, 'party')],
   'Invited by Byang chub \'Od, the Bengali master Atiśa reached Tholing, where he wrote the Lamp for the Path; the Kadam school grew from his teaching.',
   '应绛曲沃之请，孟加拉高僧阿底峡至托林，撰《菩提道灯论》；噶当派由其教法而兴。', src=W + ';' + BRIT)
ev('Separation of Purang', '普兰分立', 'evt.partition', 1088, 1088, [(GUGE, 'affected', 'phase')],
   'rTse lde was murdered by his nephew dBang lde, who kept Guge; a brother of rTse lde became king of Purang, breaking up the Guge–Purang kingdom.',
   '泽德为其侄旺德所杀，旺德据古格；泽德之弟王普兰，古格-普兰王国自此分裂。', src=E)
ev('Second Karakhanid invasion of Guge', '喀喇汗再侵古格', 'evt.invasion', 1137, 1137, [(GUGE, 'affected', 'phase')],
   'A new Karakhanid invasion cost the life of the king bKra shis rtse; his brother Jo bo rGyal po ruled as regent.',
   '喀喇汗再度入侵，国王扎西孜战死；其弟觉卧杰波摄政。', src=E, start_precision='circa')
ev('Sakya domination of Guge', '萨迦控制古格', 'evt.annexation', 1277, 1277, [(GUGE, 'affected', 'end' if SW['D2'] == 'a' else 'phase'), (YUAN, 'party')],
   'After Grags pa lde\'s death Guge came under the Sakya regime, the Yuan\'s viceroys of Tibet; its kings disappear from the record until the 1390s.',
   '扎巴德卒后，古格为元之西藏总制萨迦政权所控；其王至1390年代不见于记载。', src=E + ';' + BRIT)
ev('Guge\'s conquest of Purang', '古格并普兰', 'evt.annexation', 1378, 1378, [(GUGE, 'party', 'phase' if SW['D2'] == 'b' else '')],
   'As Sakya power waned, Guge took over Purang, which it later contested with Mustang and finally integrated.',
   '萨迦衰后，古格取普兰，后与木斯塘相争，终并之。', src=E)
ev('Guge\'s submission to the Rinpungpa', '古格奉仁蚌巴', 'evt.treaty', 1499, 1499, [(GUGE, 'affected', 'phase'), (RINPUNG, 'party')],
   'The Guge king had to acknowledge the Rinpungpa rulers of Tsang as overlords.', '古格王被迫奉藏地仁蚌巴为宗主。', src=E)
ev('Jesuit mission at Tsaparang', '耶稣会扎布让传教', 'evt.religious', 1624, 1630, [(GUGE, 'party')],
   'António de Andrade and Manuel Marques reached Tsaparang (1624) and returned to build a church with the king\'s leave; the lamas\' resentment fed the revolt of 1630.',
   '安德拉德、马奎斯1624年至扎布让，翌年复来，获王准建教堂；喇嘛之怨成为1630年叛乱之由。', src=W)
ev('Ladakhi conquest of Guge', '拉达克灭古格', 'evt.invasion', 1630, 1630, [(GUGE, 'affected', 'end'), (LADAKH, 'party')],
   'Called in by rebel commanders, Sengge Namgyal of Ladakh besieged Tsaparang; the king surrendered and was deported to Ladakh with his kin.',
   '应叛将之请，拉达克森格南杰围扎布让；古格王降，与宗族被徙拉达克。', src=W)
G_EST = 'No count survives; an order of magnitude for the high valleys of western Tibet (D11). No Cliopatria polygon of its own. '
G_EST_Z = '无户口可考；按西藏西部高原河谷估其数量级（D11）。Cliopatria无其单独多边形。'
gm = [(150, 925, 0.12, 'Purang, Guge, Maryul (Ladakh with Rutog) and Zanskar under one king, about 150 thousand km² of inhabited valleys and plateau. ',
       '普兰、古格、玛域（拉达克及日土）、赞斯卡统于一王，有人居之河谷与高原约15万平方公里。'),
      (70, 1000, 0.08, 'Guge and Purang with Zanskar, Spiti and Upper Kinnaur, which Yeshe-Ö ruled, about 70 thousand km². ',
       '益西沃所统古格、普兰及赞斯卡、斯匹提、上金瑙尔，约7万平方公里。'),
      (70, 1050, 0.08, 'As before: Guge, Purang, Spiti and Upper Kinnaur, about 70 thousand km². ', '同前：古格、普兰、斯匹提、上金瑙尔，约7万平方公里。'),
      (40, 1100, 0.05, 'Guge alone after Purang\'s separation, about 40 thousand km² (modern Zanda and neighbouring valleys). ', '普兰分立后仅有古格，约4万平方公里（今札达及邻近河谷）。'),
      (40, 1200, 0.05, 'Guge alone, at times divided, about 40 thousand km². ', '仅有古格，时或分裂，约4万平方公里。')]
if SW['D2'] == 'b':
    gm += [(40, 1320, 0.05, 'Guge under Sakya overlordship, about 40 thousand km². ', '萨迦宗主下之古格，约4万平方公里。')]
gm += [(60, 1420, 0.09, 'Guge with Purang (from 1378), about 60 thousand km². ', '并普兰（1378年起）之古格，约6万平方公里。'),
       (60, 1600, 0.12, 'Guge and Purang, about 60 thousand km², at the time of the Jesuit reports of irrigated fields at Tsaparang. ',
        '古格、普兰，约6万平方公里，时耶稣会士称扎布让一带灌溉良田。')]
for sid, (a, y, p, en, zh) in zip(ids(GUGE), gm):
    M(sid, a, y, 'enwiki;zhwiki;' + JK2021, p, y, f'Estimate at {y}: ' + en + G_EST, f'{y}年之估计：' + zh + G_EST_Z)
gr = [dict(econ=C_('Highland farming and the India–Tibet trade route.', '高原农牧与印藏商道。'),
           mil=C_('Built a large kingdom from a hundred followers.', '以百人起家而建大国。'),
           cult=C_('Buddhist royal foundations begin.', '王室始建佛寺。'), tech=TECH_C,
           gov=C_('Kingship founded with the local \'Bro house; realm divided at death.', '与没卢氏结合立王统；卒后分国。'),
           soc=C_('Imperial heirs and old Zhangzhung clans joined.', '吐蕃王裔与象雄旧族相结合。')),
      dict(econ=C_('Endowments for monasteries levied on farmers and nomads.', '令农牧民纳供养寺院。'),
           mil=C_('Held Ngari; Yeshe-Ö\'s captivity by the Karluks is a later legend.', '保有阿里；益西沃被葛逻禄所俘为后世传说。'),
           cult=B_('Tholing, Tabo and Rinchen Zangpo\'s translations: the second diffusion of Buddhism.', '托林、塔波与仁钦桑布之译经：后弘期上路弘法。'),
           tech=TECH_C,
           gov=C_('Great edict (986) and religious law (988) under a king-monk.', '王僧颁大诏书（986年）与法律（988年）。'),
           soc=C_('Monastic order rebuilt; nobles urged to found temples.', '重建僧团，劝贵族建寺。')),
      dict(econ=C_('Gold enough to invite Indian masters.', '有黄金延请印度高僧。'),
           mil=D_('A king killed and the country ravaged by the Karakhanids (1037).', '1037年国王为喀喇汗所杀，国土遭蹂躏。'),
           cult=B_('Atiśa at Tholing; the Fire-Dragon council (1076).', '阿底峡驻托林；火龙年大法会（1076年）。'),
           tech=TECH_C,
           gov=C_('A monk took secular power; murder of rTse lde (1088).', '僧人掌世俗之政；1088年泽德被杀。'),
           soc=C_('Buddhist reform under royal patronage.', '王室护持下之佛教改革。')),
      dict(econ=C_('Trade and farming of the Sutlej valley.', '象泉河谷之商贸与农耕。'),
           mil=D_('A king killed in a new Karakhanid invasion.', '国王战死于喀喇汗再侵。'),
           cult=C_('Royal temple building continued.', '王室续建佛寺。'), tech=TECH_C,
           gov=C_('A usurping nephew\'s line; Purang lost.', '篡位之侄一系；失普兰。'), soc=THIN_G),
      dict(econ=THIN_G, mil=C_('Grags pa lde reunited Guge and subdued Ya rtse.', '扎巴德重统古格，降服亚泽。'),
           cult=C_('Murals of the Zhag cave temple (13th century).', '扎格石窟壁画（13世纪）。'), tech=TECH_C,
           gov=D_('Regencies, division and outside rulers.', '摄政、分裂、外人据位。'), soc=THIN_G)]
if SW['D2'] == 'b':
    gr += [dict(econ=THIN_G, mil=THIN_G, cult=THIN_G, tech=TECH_C, gov=D_('Kings unknown by name under Sakya and Yuan control.', '萨迦、元朝控制下王名不可考。'), soc=THIN_G)]
gr += [dict(econ=C_('Revenues for lavish royal building.', '财力足以大兴王室营造。'),
            mil=C_('Took Purang (1378) and briefly ruled Ladakh.', '1378年取普兰，一度统治拉达克。'),
            cult=B_('Tsaparang\'s Red and White temples; Guge Paṇḍita\'s histories.', '扎布让红庙、白庙；古格班智达之史著。'), tech=TECH_C,
            gov=C_('Hereditary kings favouring the Gelug.', '世袭诸王崇奉格鲁派。'), soc=C_('Monastic revival in western Tibet.', '西藏西部寺院复兴。')),
       dict(econ=C_('Irrigated crops at Tsaparang (Andrade, 1624).', '扎布让灌溉良田（安德拉德，1624年）。'),
            mil=D_('Conquered by Ladakh after a revolt (1630).', '叛乱后为拉达克所灭（1630年）。'),
            cult=B_('Guge-style murals and sculpture; a Jesuit church tolerated.', '古格风格之壁画雕塑；容许耶稣会建堂。'), tech=TECH_C,
            gov=D_('King and lama brother at odds; commanders rebelled.', '王与其喇嘛弟失和；将领叛乱。'),
            soc=C_('Religious conflict over the Jesuit mission.', '因耶稣会传教而起宗教冲突。'))]
rate(GUGE, gr)
d.add_name(GUGE, 'historiographic', 'Purang-Guge Kingdom', '普兰-古格王国', start='930', end='1088', source=E, note_en='The kingdom before Purang separated (enwiki article)',
           note_zh='普兰分立前之王国（英文维基条目）')
d.add_name(GUGE, 'alternative', 'Ngari Korsum', '阿里三围', start='912', end='930', source=E, note_en='"The three divisions of Ngari", Nyimagon\'s realm',
           note_zh='“阿里三围”，尼玛衮之国')
d.set_crosswalk(GUGE, 'Tibetans', relation='part', wikidata='Q187985', source=E,
                note_en='Cliopatria\'s "Tibetans" (850–1259) covers the plateau in the era of fragmentation; no entity of its own', note_zh='Cliopatria之“Tibetans”（850—1259年）覆盖分裂时期之高原；无单独实体')
d.set_crosswalk(GUGE, 'Tibet', relation='part', wikidata='Q521263', source=E,
                note_en='Cliopatria\'s "Tibet" (1363–1952) covers the plateau under successive regimes', note_zh='Cliopatria之“西藏”（1363—1952年）涵盖历代政权下之高原')

# ================================================================== 3. Xiliangfu, c. 906/948–1016 (D3)
SRC_X = W + ';' + SS492
START_X = 906 if SW['D3'] == 'a' else 948
TX = TIER(930, 'the Later Tang record of Sun Chao\'s envoy Tuoba Chenghui, preserved in the Song shi', '《宋史》所存后唐时孙超使者拓拔承诲之记录')
x_start_en = ('From about 906 (S116 D3 a; enwiki and Tuttle: Liangzhou slipped from the Guiyi Circuit about 881–882 and the Liangzhou regime established itself '
              'by 906): the city was held by the descendants of 2,500 Yunzhou soldiers stationed there under the Tang, cut off since Huang Chao\'s rising, '
              'with a magistrate, judges and commanders "dressed and speaking much like Han", amid Tibetan tribes. Its acting governor Sun Chao sent tribute '
              'to Later Tang (926–930) and was made prefect; when he died (948) the townsmen chose the Tibetan Zhebu Jiashi in his place, an internal change '
              'of leadership in the same regime (R2). ') if SW['D3'] == 'a' else (
              'From 948 (S116 D3 b), when on Sun Chao\'s death the townsmen chose the Tibetan Zhebu Jiashi as acting governor and Later Han confirmed him. '
              'Nominal start: about 906 (enwiki: the Liangzhou regime, cut off from the Guiyi Circuit, established by 906 under the descendants of the Tang '
              'garrison, whose acting governor Sun Chao sent tribute to Later Tang). ')
x_start_zh = ('自约906年起（S116 D3 a；英文维基及Tuttle：约881—882年凉州脱离归义军，至906年凉州政权已立）：其城为唐时戍守之郓州兵二千五百人之后裔所据，黄巢乱后与朝廷隔绝，'
              '城中有县令、判官、都押衙，“衣服言語略如漢人”，四面皆吐蕃诸部。权知留后孙超于后唐天成中（926—930年）入贡，授凉州刺史；948年孙超卒，州人推吐蕃土人折逋嘉施代之，'
              '为同一政权内之领导更替（R2）。') if SW['D3'] == 'a' else (
              '自948年起（S116 D3 b）：孙超卒，州人推吐蕃土人折逋嘉施权知留后，后汉授之。名义起始：约906年（英文维基：凉州脱离归义军，至906年已由唐戍兵后裔立政权，'
              '其权知留后孙超向后唐入贡）。')
XL = newp('xiliangfu', fields={'name_en': 'Xiliangfu', 'name_zh': '西凉府', 'founder_en': '', 'founder_zh': '', 'enwiki': 'Xiliangfu'},
    spans=[{'start': START_X, 'end': '1016', 'start_precision': 'circa' if SW['D3'] == 'a' else 'exact', 'certainty': 'disputed' if SW['D3'] == 'a' else 'probable',
            'source': SRC_X,
            'note_en': x_start_en +
                       'Later Zhou sent Shen Shihou as governor (953), but he was forced out within a few years and "Liangzhou was given no governor again" '
                       '(Song shi). Under the Song the Zhebu chiefs governed as "acting prefects of Xiliang" and chiefs of the Six Valleys tribes (Zhebu Gezhi '
                       '966, Ayudan 991–993, Yulongbo from 993), asking for titles; the Song official Ding Weiqing, sent to buy horses (996), stayed as '
                       'nominal prefect at their request. Panluozhi, "great chief of the Six Valleys", offered 60,000 horsemen against Li Jiqian (1001–1003) '
                       'and, when Jiqian took Xiliang and killed Ding Weiqing (eleventh month of 1003), feigned surrender, rallied the Six Valleys and the '
                       'Zhelong tribes and routed him; Jiqian died of his wound (early 1004). Panluozhi was murdered by Jiqian\'s partisans among the Zhelong '
                       '(sixth month of 1004) and the chiefs chose his brother Siduodu. Song titles (military governor of Shuofang) and gifts were nominal: a '
                       'tribal confederation under one chief with its own army, war and diplomacy (I1; I5 v1.12 tribal confederation). Ends 1016: the Tanguts '
                       'took Liangzhou (1015; Twitchett, in enwiki) and the Ganzhou Uyghurs, once allies, took it from them and scattered the Six Valleys '
                       '(1016); the remnant went over to Gusiluo. Xia took Liangzhou in 1032. ' + TX[0],
            'note_zh': x_start_zh +
                       '后周以申师厚为河西节度使（953年），未几为其所迫擅还，“涼州亦不復命帥”（《宋史》）。宋时折逋氏为“知西涼府”兼六谷诸部首领（折逋葛支966年，阿喻丹991—993年，'
                       '喻龙波993年起），屡求官号；宋殿直丁惟清996年往凉州市马，为其所留，权知州事。六谷大首领潘罗支请以骑兵六万讨李继迁（1001—1003年）；1003年十一月继迁陷西凉府，'
                       '杀丁惟清，潘罗支伪降，集六谷诸豪及者龙族合击，继迁中流矢，1004年初死。同年六月潘罗支为者龙族中继迁余党所杀，诸豪立其弟厮铎督。宋所授朔方军节度使等官及赐予皆为名义：'
                       '一首领统率之部落联盟，自有兵、自战自和（I1；I5 v1.12部落联盟）。1016年而止：党项1015年取凉州（Twitchett，见英文维基），旧日盟友甘州回鹘复夺之，'
                       '六谷部遂散（1016年），余众归唃厮啰。1032年西夏取凉州。' + TX[1]}],
    phases=([P(906, 948, 'The garrison town', '戍兵之城',
               'From about 906: Liangzhou held by the descendants of the Tang garrison under an acting governor, amid Tibetan tribes, until Sun Chao\'s death (948).',
               '自约906年起：唐戍兵后裔以权知留后据凉州，四面吐蕃诸部，至孙超卒（948年）。')] if SW['D3'] == 'a' else []) + [
            P(948, 1001, 'The Zhebu chiefs', '折逋氏时期',
              'From Zhebu Jiashi\'s election (948): Tibetan chiefs of the Zhebu house as acting prefects of Xiliang, under nominal Five Dynasties and Song titles, '
              'until Panluozhi rose to lead the Six Valleys (by 1001).',
              '自州人推折逋嘉施（948年）起：折逋氏吐蕃首领以五代、宋之名义官号知西凉府，至潘罗支为六谷大首领（1001年前）。'),
            P(1001, 1016, 'Panluozhi and Siduodu', '潘罗支与厮铎督',
              'From Panluozhi\'s leadership (by 1001): the Six Valleys confederation at war with Li Jiqian and Li Deming, until the Tangut and Uyghur conquests (1015–1016).',
              '自潘罗支为大首领（1001年前）起：六谷部联盟与李继迁、李德明相攻，至党项、回鹘相继取凉州（1015—1016年）。')],
    src=SRC_X, reason=f'Xiliangfu (the Liangzhou Tibetans) {START_X}–1016 (S116 D3 {SW["D3"]})')
JD = 'title.jiedushi'
if SW['D3'] == 'a':
    add(XL, 'Sun Chao', '孙超', 930, 948, title=JD, sp='floruit', src=SRC_X,
        nen='Acting governor (liuhou) of the Hexi Circuit, made prefect of Liangzhou by Later Tang (926–930); died 948', nzh='权知西凉府留后，后唐天成中授凉州刺史、河西军节度留后；948年卒')
add(XL, 'Zhebu Jiashi', '折逋嘉施', 948, '', title=JD, src=SRC_X, nen='A Tibetan of the town chosen by the townsmen and confirmed as acting governor by Later Han (948)',
    nzh='州人推之权知留后，后汉授之（948年）')
add(XL, 'Zhebu Gezhi', '折逋葛支', 966, 966, title='title.chieftain', sp='floruit', ep='floruit', src=SRC_X, nen='"Acting prefect of Xiliang" (attested 966)',
    nzh='“知西涼府”（966年见载）')
add(XL, 'Zhebu Ayudan', '折逋阿喻丹', 991, 993, title='title.chieftain', sp='floruit', src=SRC_X, nen='Acting prefect of Xiliang and deputy commissioner of the left wing; died 993',
    nzh='权知西凉州、左厢押蕃落副使；993年卒')
add(XL, 'Zhebu Yulongbo', '折逋喻龙波', 993, 996, title='title.chieftain', ep='floruit', src=SRC_X, nen='Brother of Ayudan; acting prefect of Xiliang (attested to 996)',
    nzh='阿喻丹之弟；知西凉府（至996年见载）')
add(XL, 'Panluozhi', '潘罗支', 1001, 1004, title='title.chieftain', sp='floruit', src=SRC_X,
    nen='Great chief of the Six Valleys; killed Li Jiqian\'s army (1004); murdered by the Zhelong (sixth month of 1004); posthumously Prince of Wuwei',
    nzh='六谷大首领；1004年大败李继迁；同年六月为者龙族所杀；宋赠武威郡王')
add(XL, 'Siduodu', '厮铎督', 1004, 1016, title='title.chieftain', src=SRC_X, nen='Brother of Panluozhi, chosen by the chiefs; Song military governor of Shuofang; last attested 1012',
    nzh='潘罗支之弟，诸豪所立；宋授朔方军节度使；最后见载于1012年')
if SW['D3'] == 'a':
    attr(XL, 'ethnic_group', 'eth.han', 'ruling', 906, 948, primary='false', src=SS492, nen='Descendants of the Tang garrison from Yunzhou', nzh='唐郓州戍兵之后裔')
attr(XL, 'ethnic_group', 'eth.tibetan', 'ruling', 948, 1016, src=SRC_X)
attr(XL, 'language', 'lang.literary_chinese', 'official', START_X, 1016, src=SS492, nen='Petitions and titles in Chinese to the Five Dynasties and Song courts',
     nzh='上中原诸朝表状、官号用汉文')
attr(XL, 'language', 'lang.classical_tibetan', 'official', 948, 1016, primary='false', cert='probable', src=E, nen='Language of the Tibetan chiefs (enwiki: Tibetan)',
     nzh='吐蕃首领之语言（英文维基：藏语）')
attr(XL, 'religion', 'rel.mahayana_buddhism', 'official', START_X, 1016, cert='probable', src=SRC_X,
     nen='Buddhist: the seven-storey wooden pagoda of the city; Siduodu restored the Hongyuan Dayun temple (1004)', nzh='佛教：城中七级木浮图；1004年修洪元大云寺')
if SW['D3'] == 'a':
    attr(XL, 'government_type', 'gov.military', '', 906, 948, primary='false', src=SS492, nen='An acting governor of the old Tang garrison, with commanders and judges', nzh='唐戍兵之权知留后，置都押衙、判官')
attr(XL, 'government_type', 'gov.confed.tribal', '', 948, 1016, src=SRC_X, nen='Tibetan chiefs of the Six Valleys under an elected great chief', nzh='六谷吐蕃诸部共推大首领')
attr(XL, 'capital', 'place.xiliang', 'seat', START_X, 1016, src=SRC_X)
if SW['D3'] == 'a':
    d.add_relation(XL, GUIYI, 'split_from', start=906, certainty='probable', source=E, note_en='Liangzhou slipped from the Guiyi Circuit about 881–882 (enwiki)',
                   note_zh='约881—882年凉州脱离归义军（英文维基）')
d.add_relation(XL, NSONG, 'vassal_of', start=960, end=1016, certainty='certain', source=SS492,
               note_en='Nominal: Song titles, gifts and horse trade; the chiefs fought Xia on their own account', note_zh='名义：受宋官号、赐予，互市马匹；诸首领自与夏战')
d.add_relation(XL, GANZHOU, 'merged_into', start=1016, certainty='probable', source=W, note_en='The Ganzhou Uyghurs took Liangzhou and scattered the Six Valleys',
               note_zh='甘州回鹘取凉州，六谷部散')
ev('Li Jiqian\'s capture of Xiliang', '李继迁陷西凉府', 'evt.siege', 1003, 1004, [(XL, 'affected'), (XIA, 'party')],
   'Li Jiqian took Xiliang and killed the Song official Ding Weiqing; Panluozhi feigned surrender, rallied the Six Valleys and routed him, and Jiqian died of an arrow wound.',
   '李继迁陷西凉府，杀知州丁惟清；潘罗支伪降，集六谷诸部合击，大败之，继迁中流矢死。', src=SRC_X)
ev('Assassination of Panluozhi', '潘罗支遇害', 'evt.assassination', 1004, 1004, [(XL, 'affected')],
   'Riding to aid the Zhelong against Li Jiqian\'s partisans, Panluozhi was killed in their tent by the Mibanzhu and Ribu Jiluodan clans.',
   '潘罗支率百余骑赴援者龙族，为迷般嘱、日逋吉罗丹二族戕于帐中。', src=SRC_X)
ev('Uyghur conquest of Liangzhou', '甘州回鹘取凉州', 'evt.invasion', 1015, 1016, [(XL, 'affected', 'end'), (GANZHOU, 'party')],
   'The Tanguts took Liangzhou (1015), and the Ganzhou Uyghurs drove them out and scattered the Six Valleys (1016); the remnant fled to Gusiluo.',
   '党项取凉州（1015年），甘州回鹘逐之，六谷部遂散（1016年），余众奔唃厮啰。', src=W)
X_EST = ('Population: the old register the chief Zhebu Youlongbo quoted to the Song court (998: 25,693 households, 128,193 people in the five Tang '
         'counties; "now three hundred Han households"), taken as an order of magnitude with the tribes (D11). No Cliopatria polygon of its own. ')
X_EST_Z = '人口：折逋游龙钵于998年向宋廷所述旧籍（唐五县户二万五千六百九十三、口十二万八千一百九十三；“今有漢民三百戶”），连同诸部估其数量级（D11）。Cliopatria无其单独多边形。'
xm = []
if SW['D3'] == 'a':
    xm.append((30, 930, 0.08, 'The town and its plain, about 30 thousand km². ', '城及其平川，约3万平方公里。'))
xm += [(40, 998, 0.13, 'Liangzhou "from Yuanzhou in the east, 1,500 li, to the Ganzhou border 600 li in the west", a plain "two thousand li round" (Song shi), about 40 thousand km². ',
        '凉州“東至故原州千五百里……西至甘州同城界六百里”，“周回平川二千里”（《宋史》），约4万平方公里。'),
       (50, 1004, 0.15, 'The Six Valleys with the allied Zhelong tribes, about 50 thousand km². ', '六谷部及所结者龙诸族，约5万平方公里。')]
for sid, (a, y, p, en, zh) in zip(ids(XL), xm):
    M(sid, a, y, 'enwiki;zhwiki;' + SS492, p, y, f'Estimate at {y}: ' + en + X_EST, f'{y}年之估计：' + zh + X_EST_Z)
xr = []
if SW['D3'] == 'a':
    xr.append(dict(econ=C_('Farming plain and the Hexi road; tribute to Later Tang.', '凉州平川农耕与河西道；向后唐入贡。'),
                   mil=D_('A garrison town hemmed in by tribes.', '为诸部所围之戍城。'), cult=NOCULT, tech=TECH_C,
                   gov=C_('Acting governor with magistrate, judges and commanders.', '权知留后，置县令、判官、都押衙。'),
                   soc=C_('A Han enclave of a few hundred households among Tibetans.', '吐蕃中仅数百户之汉人飞地。')))
xr += [dict(econ=C_('Horses sold to Song in the thousands.', '向宋卖马动辄数千匹。'),
            mil=C_('Held the town against tribes and Tanguts.', '据城抗诸部与党项。'), cult=NOCULT, tech=TECH_C,
            gov=D_('Chiefs threatened by their own people; a court governor driven out.', '首领常受部众胁迫；朝廷所遣节度被逐。'),
            soc=C_('Han farmers and Tibetan tribes side by side.', '汉民耕作与吐蕃诸部杂居。')),
       dict(econ=C_('Five thousand horses in one tribute (1002).', '一次贡马五千匹（1002年）。'),
            mil=B_('Routed Li Jiqian, founder of the Xia state, who died of his wound (1004).', '大败西夏奠基者李继迁，继迁伤重而死（1004年）。'),
            cult=C_('Restored the Hongyuan Dayun temple.', '修洪元大云寺。'), tech=TECH_C,
            gov=C_('A great chief chosen by the chiefs; strict and fair (Song shi).', '诸豪共推大首领；“剛決平恕”（《宋史》）。'),
            soc=D_('Plague from 1006; murder of Panluozhi by rival clans.', '1006年起瘟疫；潘罗支为敌对部族所杀。'))]
rate(XL, xr)
d.add_name(XL, 'alternative', 'Six Valleys tribes', '六谷部', start='948', end='1016', source=W, note_en='The tribes of the six valleys round Liangzhou (Liugu Tibetans)',
           note_zh='凉州周围六谷之诸部（六谷蕃部）')
d.add_name(XL, 'official', 'Hexi Circuit', '河西军', start=str(START_X), end='1016', source=SS492, note_en='"The Hexi Circuit is the old Liangzhou" (Song shi)',
           note_zh='“河西軍即古涼州”（《宋史》）')
d.set_crosswalk(XL, 'Tibetans', relation='part', wikidata='Q187985', source=E,
                note_en='Cliopatria\'s "Tibetans" (850–1259) covers the plateau in the era of fragmentation; no entity of its own', note_zh='Cliopatria之“Tibetans”（850—1259年）覆盖分裂时期之高原；无单独实体')

# ================================================================== 4. Ziqi, 1100–1259
TZQ = TIER(1175, 'Fan Chengda\'s Guihai yuheng zhi (1175) and Zhou Qufei\'s Lingwai daida (1178) on the Ziqi horse trade', '范成大《桂海虞衡志》（1175年）、周去非《岭外代答》（1178年）所载自杞贩马')
ZQ = newp('ziqi', fields={'name_en': 'Ziqi', 'name_zh': '自杞', 'founder_en': 'Ziqi', 'founder_zh': '自杞', 'enwiki': 'Ziqi (kingdom)'},
    spans=[{'start': '1100', 'end': '1259', 'start_precision': 'circa', 'certainty': 'probable', 'source': W,
            'note_en': 'From about 1100 (enwiki, zhwiki, after the Yi-language records in Yiwen guji yu xinan bianjiang lishi): a kingdom of the Yushi branch '
                       'of the Eastern Cuan Wuman (ancestors of the Yi), one of the 37 tribes of eastern Yunnan that moved east after Nanzhao fell; the strongest '
                       'of several small Wuman kingdoms, with its capital at Biluolong (Miluolong) in the Milu valley (modern Luxi, Yunnan). Outside the '
                       'Song and Dali: it bought Dali horses and sold them to the Song horse office at Yongzhou (Lingwai daida: "Ziqi is strong and fierce"), '
                       'a nominal tributary of Song. Under Axie (1176–1205) it defeated Dali, Luodian and the Ly of Annan and became the strongest power '
                       'between Yunnan and the Red River (the Song official Wu Jing: "only the Ziqi have of late grown strong, alone mighty among the '
                       'barbarians"). After taking Dali the Mongols invaded it with Dali\'s maps (1253–); helped by the Song it inflicted heavy losses, but '
                       'was conquered and massacred in 1259. Only Wikipedia (with the Song texts it quotes) was read; certainty at most probable. ' + TZQ[0],
            'note_zh': '自约1100年起（英文维基、中文维基，据《彝文古籍与西南边疆历史》）：东爨乌蛮（彝族先民）于矢部所建，滇东三十七部之一，南诏亡后东徙；为乌蛮诸小国中最强者，'
                       '都必罗笼（弥鹿笼），在弥鹿川（今云南泸西）。处宋与大理之外：从大理买马，转卖于宋邕州买马司（《岭外代答》：“自杞人強悍”），名义上为宋之属国。阿谢在位时'
                       '（1176—1205年）败大理、罗殿及安南李朝，成为云南至红河间最强之国（宋臣吴儆：“惟是自杞一族，近年以來，國勢強盛，獨雄於諸蠻”）。蒙古灭大理后据其地图来攻'
                       '（1253年起）；自杞得宋援，予蒙古军重创，终于1259年被灭，其地遭屠戮。只读维基百科（及其所引宋人文献）；确定度至多为可能。' + TZQ[1]}],
    phases=[P(1100, 1176, 'Ziqi to Asi', '自杞至阿巳',
              'From about 1100: the Ziqi kingdom of the Wuman in the Milu valley, trading Dali horses to Song, until Axie\'s accession (1176).',
              '自约1100年起：乌蛮自杞国据弥鹿川，转贩大理马于宋，至阿谢即位（1176年）。'),
            P(1176, 1259, 'From Axie to the Mongol conquest', '自阿谢至蒙古灭国',
              'From Axie\'s accession (1176): Ziqi\'s victories over Dali, Luodian and Annan, and its resistance to the Mongols until the conquest (1259).',
              '自阿谢即位（1176年）起：自杞败大理、罗殿、安南，后抗蒙古，至灭国（1259年）。')],
    src=W, reason='Ziqi 1100–1259, a Wuman kingdom in eastern Yunnan (S113 era-name sweep; S116)')
for en, zh, s, e, ro, ti, nen, nzh in [
        ('Ziqi', '自杞', 1100, 1136, 'monarch', 'title.king_wang', 'Founder; the kingdom bears his name', '建国者；国以其名'),
        ('Awei', '阿维', 1136, 1158, 'monarch', 'title.king_wang', '', ''),
        ('Asi', '阿巳', 1158, 1162, 'regent', 'title.regent_shezheng', 'Regent; the rulers of 1162–1176 are unknown', '摄政；1162—1176年之君不可考'),
        ('Axie', '阿谢', 1176, 1205, 'monarch', 'title.king_wang', 'Defeated Dali, Luodian and Annan', '败大理、罗殿、安南'),
        ('Amo', '阿摩', 1205, 1240, 'monarch', 'title.king_wang', '', ''),
        ('Naju', '郍句', 1240, 1259, 'monarch', 'title.king_wang', 'Last king; fought the Mongols until the conquest (1259)', '末代国王；抗蒙古至灭国（1259年）')]:
    add(ZQ, en, zh, s, e, title=ti, role=ro, cert='probable', src=W, nen=(nen + '; ' if nen else '') + 'list from the Yi-language records, via enwiki and zhwiki',
        nzh=(nzh + '；' if nzh else '') + '据彝文古籍，见英文、中文维基')
attr(ZQ, 'ethnic_group', 'eth.yi', 'ruling', 1100, 1259, src=W, nen='The Yushi branch of the Eastern Cuan Wuman, ancestors of the Yi', nzh='东爨乌蛮于矢部，彝族先民')
attr(ZQ, 'government_type', 'gov.mon.absolute', '', 1100, 1259, cert='probable', src=W, nen='Hereditary kings of the Wuman', nzh='乌蛮世袭君长')
attr(ZQ, 'capital', 'place.miluolong', 'seat', 1100, 1259, cert='probable', src=Z)
d.add_relation(ZQ, NSONG, 'vassal_of', start=1100, end=1127, certainty='probable', source=E, note_en='Nominal tributary ("Southwestern barbarians")', note_zh='名义属国（“西南夷”）')
d.add_relation(ZQ, SSONG, 'vassal_of', start=1127, end=1259, certainty='probable', source=E, note_en='Nominal tributary; horse trade at Yongzhou; Song aid against the Mongols',
               note_zh='名义属国；邕州互市马匹；宋援抗蒙古')
d.add_relation(ZQ, MONGOL, 'merged_into', start=1259, certainty='certain', source=W, note_en='Conquered by the Mongols after the fall of Dali', note_zh='大理亡后为蒙古所灭')
ev('Mongol conquest of Ziqi', '蒙古灭自杞', 'evt.invasion', 1253, 1259, [(ZQ, 'affected', 'end'), (MONGOL, 'party')],
   'Using maps of Ziqi taken at Dali, the Mongols invaded; with Song help Ziqi held out for years at heavy cost to them, until it fell (1259) and was massacred.',
   '蒙古据大理所得自杞地图来攻；自杞得宋援，坚守数年，予蒙古重创，1259年终被灭，其地遭屠戮。', src=W)
ZQ_EST = 'No count survives; an order of magnitude for the Wuman country of eastern Yunnan and south-western Guizhou (D11). No Cliopatria polygon. '
ZQ_EST_Z = '无户口可考；按滇东、黔西南乌蛮之地估其数量级（D11）。Cliopatria无多边形。'
M(ids(ZQ)[0], 30, 1150, W, 0.25, 1150, 'Estimate at 1150: the first territory, about modern Qianxinan in Guizhou with the Milu valley (about 30 thousand km²). ' + ZQ_EST,
  '1150年之估计：初有之地，约今贵州黔西南及弥鹿川（约3万平方公里）。' + ZQ_EST_Z)
M(ids(ZQ)[1], 70, 1200, W, 0.4, 1200, 'Estimate at 1200: at its height, from near Kunming to Wenshan and Maguan, east to Anlong, Longlin and Xilin (zhwiki), about 70 thousand km². ' + ZQ_EST,
  '1200年之估计：盛时西至今昆明，南至文山、马关，东至安龙、隆林、西林（中文维基），约7万平方公里。' + ZQ_EST_Z)
rate(ZQ, [dict(econ=C_('Middleman of the Dali horse trade to Song.', '大理马转售于宋之中间商。'),
               mil=C_('Forced passage through Luodian to reach Yongzhou.', '强行假道罗殿至邕州。'), cult=NOCULT, tech=TECH_C, gov=THIN_G,
               soc=C_('Wuman settlers spreading east of Yunnan.', '乌蛮东徙聚居。')),
          dict(econ=C_('Chief source of the Song cavalry\'s horses.', '宋军马之主要来源。'),
               mil=B_('Beat Dali, Luodian and Annan; long resistance to the Mongols.', '败大理、罗殿、安南；久抗蒙古。'), cult=NOCULT, tech=TECH_C, gov=THIN_G,
               soc=D_('Ended in a Mongol massacre (1259).', '终遭蒙古屠戮（1259年）。'))])

# ================================================================== 5. The Duan governors of Dali (D4)
SRC_D = W + ';' + MS313
DU_EN = ('The Duan house served the Mongols after the conquest of Dali: Duan Xingzhi and then Duan Shi were made hereditary governors (zongguan) of Dali '
         'with a tiger tally (1261), and from 1274 Sayyid Ajall\'s Yunnan branch secretariat made Dali a route under the province, with a Yuan pacification '
         'commissioner beside the Duan ("they kept the Duan descendants to guard their land", Ming shi ch. 313). Duan Gong, the tenth governor, saved Yunnan '
         'for the Prince of Liang against Ming Yuzhen\'s Xia army (1363) and married his daughter Agai, but the prince, fearing him, had him killed at Kunming '
         '(1365). ')
DU_ZH = ('大理亡后段氏事蒙古：段兴智、段实相继为世袭大理总管，赐虎符（1261年）；1274年赛典赤置云南行省，大理改为路，元设宣抚使与段氏同治（《明史》卷三百十三：“仍錄段氏子孫守其土”）。'
         '第十代总管段功于1363年为梁王击退明玉珍之夏军，梁王以女阿盖妻之，旋忌之，1365年诱杀于昆明。')
X(name_en='The Duan governors of Dali under the Yuan', name_zh='元代大理段氏总管', start=1254, end=1365 if SW['D4'] != 'b' else 1368, outcome='i5_v3', related_polity_id=YUAN,
  source=SRC_D, reason_en=DU_EN + 'Hereditary office under a Yuan province, with no war or diplomacy of its own and Yuan officials beside it: not a polity (I5 V3; '
                                  'the Yuan took over the administration, so not a dependency gap of the Dali Kingdom, §3.3a v1.9). The Dali Kingdom (P00411) ends '
                                  '1254 with its note "nominally continued". S116 D4 ' + SW['D4'] + '.',
  reason_zh=DU_ZH + '元行省下之世袭官职，无自主之战和，旁有元官同治：非政权（I5 V3；元已接管行政，故非大理国之依附中断，§3.3a v1.9）。大理国（P00411）止于1254年，'
                    '其注记已言“名义延续”。S116 D4 ' + SW['D4'] + '。')
if SW['D4'] in 'ab':
    START_D = 1365 if SW['D4'] == 'a' else 1368
    TD = TIER(1381, 'Duan Ming\'s letters to Fu Youde and the Ming records of the conquest, in the Ming shi; the Yuan records of the Duan governors are earlier',
              '《明史》所载段明致傅友德书及明军平大理之记录；元代段氏总管之记录更早')
    d_start_en = ('From Duan Gong\'s death (1365; S116 D4 a): ' if SW['D4'] == 'a' else 'From 1368 (S116 D4 b), when the Yuan court fell and no Yuan authority '
                  'could any longer appoint or remove the Duan. Nominal start: 1365 (Duan Bao\'s succession and break with the Prince of Liang). Before: ')
    d_start_zh = '自段功被杀（1365年；S116 D4 a）起：' if SW['D4'] == 'a' else '自1368年起（S116 D4 b）：元廷既亡，元已无从任免段氏。名义起始：1365年（段宝嗣位，与梁王决裂）。此前：'
    DUAN = newp('dali_duan', fields={'name_en': 'Dali', 'name_zh': '大理', 'qualifier_en': 'Duan governors', 'qualifier_zh': '段氏总管',
                                     'founder_en': 'Duan Bao', 'founder_zh': '段宝'},
        spans=[{'start': START_D, 'end': '1382', 'start_precision': 'exact', 'certainty': 'disputed', 'source': SRC_D,
                'note_en': d_start_en + DU_EN + 'His son Duan Bao, raised by his sister Sengnu to avenge him, broke with the prince: "from then on the Prince of '
                           'Liang lost the support of the Duan" (zhwiki); hearing that Zhu Yuanzhang had founded his state in Jiangnan, he sent his uncle Duan '
                           'Zhen by way of Huichuan "with a memorial submitting to him" (Ming shi ch. 313): diplomacy of his own, outside the Yuan (I1 under '
                           'the S114 D4 rule: the court could no longer appoint, remove or overrule him). When the Ming took Kunming (1381), Duan Ming wrote to Fu '
                           'Youde that "Dali is a foreign state of the Tang frontier" and asked to keep it "after the precedent of Tang and Song" as a tributary; '
                           'Fu Youde refused. Ends 1382: Lan Yu and Mu Ying forced the Xiaguan pass, took Dali and captured Duan Shi; the Ming made Dali a '
                           'prefecture. The ruler list is confused in the sources (Ming shi: Duan Shi and Duan Ming both sons of Duan Bao; Fang Hui doubts Duan '
                           'Shi existed). Labelled "Dali (Duan governors)": no state title was proclaimed (§8). ' + TD[0],
                'note_zh': d_start_zh + DU_ZH + '其子段宝由其姊僧奴抚育以报父仇，与梁王决裂：“從此梁王又失去段氏的支持”（中文维基）；“聞太祖開基江南，遣其叔段真由會川奉表歸款”'
                           '（《明史》卷三百十三）：自行外交，不在元之体制内（I1依S114 D4规则：朝廷已不能任免节制）。1381年明军取昆明，段明致书傅友德，称“大理乃唐交綏之外國”，'
                           '请“依唐、宋故事”为外藩入贡，傅友德不许。1382年而止：蓝玉、沐英破下关，取大理，擒段世；明改大理路为府。诸书所载世系相混（《明史》以段世、段明皆段宝子；'
                           '方慧疑无段世其人）。标作“大理（段氏总管）”：未立国号（§8）。' + TD[1]}],
        phases=[P(START_D, 1382, 'Duan Bao to Duan Shi', '段宝至段世',
                  ('From Duan Gong\'s death (1365)' if SW['D4'] == 'a' else 'From the fall of the Yuan court (1368)') +
                  ': western Yunnan under Duan Bao and his sons, hostile to the Prince of Liang, until the Ming conquest of Dali (1382).',
                  ('自段功被杀（1365年）' if SW['D4'] == 'a' else '自元廷覆亡（1368年）') + '起：段宝父子据滇西，与梁王为敌，至明军平大理（1382年）。')],
        src=SRC_D, reason=f'Dali (Duan governors) {START_D}–1382, the Duan governors after their break with the Prince of Liang (S114 D4 rule; S116 D4 {SW["D4"]})')
    ZG = 'title.zongguan'
    add(DUAN, 'Duan Bao', '段宝', START_D, 1381, title=ZG, src=SRC_D, nen='Son of Duan Gong; succeeded 1365; sent a memorial of submission to Zhu Yuanzhang',
        nzh='段功之子；1365年嗣；遣使奉表归款于朱元璋')
    add(DUAN, 'Duan Ming', '段明', 1381, 1381, title=ZG, src=SRC_D, nen='Son (or nephew) of Duan Bao; wrote to Fu Youde asking to keep Dali as a tributary; died in the twelfth month of 1381',
        nzh='段宝之子（或侄）；致书傅友德请为外藩；1381年十二月卒')
    add(DUAN, 'Duan Shi', '段世', 1381, 1382, title=ZG, src=SRC_D, alt_en='Duan Xinju Shi', alt_zh='段信苴世',
        nen='Brother (zhwiki) or son (Ming shi) of Duan Bao; held Xiaguan with 50,000 men; captured 1382 and pardoned at Nanjing', nzh='段宝之弟（中文维基）或子（《明史》）；列兵五万扼下关；1382年被擒，赦于南京')
    attr(DUAN, 'ethnic_group', 'eth.bai', 'ruling', START_D, 1382, src=W, nen='The Duan claimed Han descent from Wuwei (Yuan records)', nzh='段氏自称武威汉人之后（元代记载）')
    attr(DUAN, 'language', 'lang.literary_chinese', 'official', START_D, 1382, src=MS313, nen='Letters to the Ming generals in Literary Chinese', nzh='致明将书用文言文')
    attr(DUAN, 'religion', 'rel.mahayana_buddhism', 'official', START_D, 1382, cert='probable', src=W, nen='The Buddhism of Dali (Azhali tradition)', nzh='大理之佛教（阿吒力教）')
    attr(DUAN, 'government_type', 'gov.mon.absolute', '', START_D, 1382, src=W, nen='Hereditary rule of the Duan house as governors', nzh='段氏世袭总管之治')
    attr(DUAN, 'capital', 'place.yangjumie', 'seat', START_D, 1382, src=SRC_D, nen='Dali city', nzh='大理城')
    d.add_relation(DUAN, DALI, 'claims_succession_of', certainty='probable', source=MS313,
                   note_en='The Duan house of the Dali Kingdom; Duan Ming called Dali "a foreign state" and asked for "the precedent of Tang and Song"',
                   note_zh='大理国段氏之后；段明称“大理乃唐交綏之外國”，请“依唐、宋故事”')
    d.add_relation(DUAN, YUAN, 'split_from', start=START_D, certainty='disputed', source=W, note_en='Break with the Prince of Liang after Duan Gong\'s murder',
                   note_zh='段功被杀后与梁王决裂')
    d.add_relation(DUAN, MING, 'merged_into', start=1382, certainty='certain', source=MS313, note_en='Lan Yu and Mu Ying took Dali; Dali route made a prefecture',
                   note_zh='蓝玉、沐英取大理；改大理路为府')
    if SW['D4'] == 'a':
        ev('Killing of Duan Gong', '段功被杀', 'evt.assassination', 1365, 1365, [(DUAN, 'affected', 'start'), (YUAN, 'party')],
           'Fearing that Duan Gong would "swallow Golden Horse and Jade Cock" (all Yunnan), the Prince of Liang had him killed at Kunming; Princess Agai took her life.',
           '梁王疑段功欲“吞金馬，咽碧雞”，诱杀之于昆明通济桥；阿盖公主殉之。', src=W)
    M(ids(DUAN)[0], 40, 1375, W + ';' + MS313, 0.45, 1375,
      'Estimate at 1375: the Dali route and the neighbouring country of western Yunnan held by the Duan (about 40 thousand km²); no count survives (D11). No Cliopatria polygon.',
      '1375年之估计：段氏所据大理路及滇西邻近之地（约4万平方公里）；无户口可考（D11）。Cliopatria无多边形。')
    rate(DUAN, [dict(econ=C_('The Erhai basin and its trade routes.', '洱海盆地及其商道。'),
                     mil=C_('Held the Xiaguan pass with 50,000 men; repelled the first assault (1382).', '列兵五万守下关，曾却明军首攻（1382年）。'),
                     cult=C_('Dali\'s Buddhist tradition continued.', '延续大理佛教传统。'), tech=TECH_C,
                     gov=C_('Hereditary rule; own diplomacy with Zhu Yuanzhang and the Ming generals.', '世袭统治；自与朱元璋及明将通使。'),
                     soc=C_('Bai society under its old ruling house.', '白族社会仍奉旧王族。'))])
else:
    X(name_en='Dali under Duan Bao and his sons', name_zh='段宝父子据大理', start=1365, end=1382, outcome='i1', related_polity_id=YUAN, source=SRC_D,
      reason_en='S116 D4 c. ' + DU_EN + 'Duan Bao broke with the Prince of Liang and sent a memorial of submission to Zhu Yuanzhang; Duan Ming asked the Ming to keep '
                'Dali as a tributary (1381) and Duan Shi fought at Xiaguan (1382). But the Duan never claimed a state and kept the Yuan office of zongguan: a '
                'regional holder within the Yuan order and then a native official awaiting the Ming (Ming shi ch. 313 files them with the native officials).',
      reason_zh='S116 D4 c。' + DU_ZH + '段宝与梁王决裂，奉表归款于朱元璋；段明1381年请为外藩，段世1382年战于下关。然段氏未尝立国，仍以元之总管为名：为元体制内之据地者，'
                '继而待明之土官（《明史》卷三百十三列之于土司）。')

d.add_event(name_en='Ming conquest of Yunnan', name_zh='明平云南', type='evt.invasion', start='1381', end='1382', source=W + ';' + MS313,
            note_en='Fu Youde, Lan Yu and Mu Ying took Kunming (the Prince of Liang drowned himself, early 1382 by the Western calendar), then forced the Xiaguan '
                    'pass and took Dali.',
            note_zh='傅友德、蓝玉、沐英取昆明，梁王赴滇池死；继破下关，取大理。',
            links=[(MING, 'party'), (NYUAN, 'affected')] + ([(NEW['dali_duan'], 'affected', 'end')] if SW['D4'] in 'ab' else []))

# ================================================================== 6. Records
X(name_en='Luodian', name_zh='罗殿', start=842, end=1280, outcome='defer', related_polity_id=SSONG, source=Z,
  reason_en='A Wuman (Yi) state in western Guizhou: the Tang named its chief Apei King of Luodian (842); it split into several small states in the Five '
            'Dynasties, and the Song-era Luodian, with its king at Puli (Puding), sold Dali horses to Song and had a script of its own; its chief Luo Azi '
            'submitted to the Yuan (zhwiki). No ruler list, dates or continuity between the Tang and Song states can be established from the sources read '
            '(zhwiki only; no enwiki article): deferred to the Stage 3 close.',
  reason_zh='黔西乌蛮（彝）之国：唐会昌二年封其鬼主阿佩为罗甸王（842年）；五代分为数小国，宋之罗殿王居普里（今普定），转贩大理马于宋，有文字；元时首领罗阿资内附（中文维基）。'
            '所读资料不能定其世系、年代及唐、宋两罗殿之延续（仅中文维基；英文维基无条目）：暂缓至第三阶段收尾。')
X(name_en='The Luo clan\'s Ghost State', name_zh='罗氏鬼国', start=1000, end=1280, outcome='defer', related_polity_id=SSONG, source=Z,
  reason_en='A Wuman (Yi) chiefdom of the Shuixi country in Guizhou that, according to zhwiki, alternated with Luodian as great ghost-chief (da guizhu) of the '
            'Wuman tribes and fought the Mongols; the later Ming native office of Shuixi descends from it. Whether it was one state with Luodian or a '
            'separate one is disputed (Wang Yanyu 1984): deferred to the Stage 3 close. Dates are placeholders for the Song era.',
  reason_zh='黔西水西之乌蛮（彝）首领国，据中文维基与罗殿轮为乌蛮诸部之大鬼主，曾抗蒙古；明之水西土司出于此。与罗殿为一国抑或二国，学界有争议（王燕玉1984）：暂缓至第三阶段收尾。'
            '年代为宋代之占位。')
X(name_en='Mucheng\'s Hezhou', name_zh='木征据河州', start=1065, end=1074, outcome='defer', related_polity_id=TSONG, source=SS492 + ';' + E,
  reason_en='When Gusiluo\'s realm was divided, Xiazhan\'s son Mucheng held Hezhou; after Gusiluo\'s death (1065) he acted on his own, sided with Xia and '
            'closed the Khotan road, until Wang Shao took Hezhou (1072) and he submitted to Song (1074; Song shi, Zhao Sizhong). Whether Hezhou was a state of '
            'its own or a branch of Tsongkha, like Zongge and Kangu under Gusiluo\'s other sons, is deferred to the Stage 3 close; it is described in '
            'Tsongkha\'s span note.',
  reason_zh='唃厮啰之地既分，瞎毡子木征居河州；唃厮啰卒（1065年）后自行其是，附夏，阻于阗贡道，至1072年王韶取河州，1074年降宋（《宋史·趙思忠傳》）。河州为独立政权抑或如宗哥、'
            '龛谷为唃厮啰国之分支，暂缓至第三阶段收尾；已述于唃厮啰国之注记。')
X(name_en='Purang after 1088', name_zh='1088年后之普兰', start=1088, end=1378, outcome='defer', related_polity_id=GUGE, source=E,
  reason_en='After rTse lde\'s murder (1088) one of his brothers became a separate king of Purang; Purang was later contested between Guge and Mustang until '
            'Guge took it (1378) (enwiki, after Petech and Vitali). No ruler list or dates read: deferred to the Stage 3 close (a G03 question with '
            'Mustang and the Khasa kingdom).',
  reason_zh='1088年泽德被杀后，其一弟别王普兰；后古格与木斯塘争之，至1378年古格取之（英文维基，据毕达克、维塔利）。未见王表与年代：暂缓至第三阶段收尾（与木斯塘、卡萨王国同属G03问题）。')
X(name_en='Tibetan era of fragmentation', name_zh='吐蕃分裂时期', start=842, end=1259, outcome='non_polity', related_polity_id=TIBET_EMP, source=W + ';' + BRIT,
  reason_en='Screening C126: the period after Langdarma\'s death when "Tibet was a mere congeries of separate lordships" (Britannica), not one polity; '
            'Cliopatria draws it as "Tibetans" (850–1259). The kingdoms that pass I1–I4 are tested on their own: Tsongkha, Guge and Xiliangfu (S116).',
  reason_zh='筛选C126：朗达玛死后之时期，“西藏仅为诸领主之集合”（不列颠百科），非一政权；Cliopatria绘作“Tibetans”（850—1259年）。符合I1—I4之诸国单独检验：唃厮啰、古格、西凉府（S116）。')

d.save()
print('S116 new polities:', NEW, 'switches:', SW)
