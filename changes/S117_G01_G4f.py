"""S117 — S3-G01-G4f: East Asia gap-filling 907–1500, part 6: the steppe states before 1206 (Kerait, Naiman, Tatars, Merkit).
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S117-G01-G4f.md. Template: changes/S116_G01_G4e.py.

G4f was split from G4e in S116. No further split was needed (two adds, five records).

This script:
  1. Kerait c. 1130/1165–1203 — add (D1 decides the start); the Zubu chiefs under the Liao (1089–1130) recorded i5_v1.
  2. Naiman c. 1175–1206/1204 — add (D2 decides the end: Buyruq Khan's capture 1206, or Tayang Khan's defeat 1204).
  3. Tatars and Merkit (screening C132, C133) — D3: non_polity (a) or defer (b); no single supreme ruler is recorded for either.
  4. Records: Jamukha's gur-khan league of 1201 (non_polity); the Ongud and the Oirat of Quduqa Beki (noticed: defer).
  5. Events of the polities added (and links to E00555, the Battle of Chakirmaut).

Switches (recommendation first):
  D1 'a' Kerait from c. 1130 (the end of Liao rule on the steppe: Yelü Dashi left the Northwestern Route's seat at Kedun on the Tuul for the
     west; the Kerait khans Kurchakus and Toghrul then ruled without an overlord in Mongolia; nominal start 1089, Mogusi appointed chief of the
     Zubu tribes by the Liao) | 'b' from c. 1165 (Toghrul's accession, the first khan whose reign is narrated in detail; nominal start c. 1130).
  D2 'a' Naiman to 1206 (Tayang Khan fell at Chakirmaut in 1204, but his brother Buyruq Khan ruled the mountain Naiman on his own until the
     Mongols captured him at the Ulugh-tagh in 1206; nominal end 1208, Kuchlug and Toqto'a beaten at the Irtysh) | 'b' to 1204 (Chakirmaut:
     the Naiman steppe khanate and its people submitted; Buyruq's mountain remnant in the note).
  D3 'a' Tatars and Merkit recorded non_polity (confederations of tribes, each under its own chiefs, with no supreme ruler and no standing
     common institutions: I5 v1.12) | 'b' both deferred to the Stage 3 close.

Run from the repo root:  python changes/S117_G01_G4f.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S117_{k}', 'a') for k in ('D1', 'D2', 'D3')}
assert all(SW[k] in 'ab' for k in ('D1', 'D2', 'D3')), SW
d = Data('.', session='S117')
W = 'enwiki;zhwiki'
E = 'enwiki'
EA = 'reg.east_asia'
LIAO, JIN, XIA, QARA_KHITAI, KHAMAG, MONGOL, OIRAT = 'P00390', 'P00507', 'P00472', 'P00515', 'P00522', 'P00561', 'P00689'
LS25, LS26, LS30, JS121, YS1, BRIT, IRAN = 'liaoshi25_ws', 'liaoshi26_ws', 'liaoshi30_ws', 'jinshi121_ws', 'yuanshi1_ws', 'britannica', 'iranica'

WS_NOTE = 'Read in the built-in browser on 2026-11-10 through the Wikisource API (the web fetch tool cannot reach zh.wikisource)'
d.add_source(LS25, 'Toqto\'a et al., Liao shi (遼史), ch. 25, Annals of Daozong 5 (道宗紀五), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/遼史/卷25',
             '2026-11-10', WS_NOTE + ': Mogusi of the Zubu made chief of the tribes (Da\'an 5, 1089); his revolt from 1092')
d.add_source(LS26, 'Toqto\'a et al., Liao shi (遼史), ch. 26, Annals of Daozong 6 (道宗紀六), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/遼史/卷26',
             '2026-11-10', WS_NOTE + ': the chiefs of the Zubu, the Nianbage (Naiman) and the Meilijí (Merkit) ask for their old lands and bring tribute '
             '(Shouchang 3, 1097); Mogusi captured and executed (Shouchang 6, 1100)')
d.add_source(LS30, 'Toqto\'a et al., Liao shi (遼史), ch. 30, Annals of Tianzuo 4, with Yelü Dashi (天祚紀四、耶律大石), read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/遼史/卷30', '2026-11-10', WS_NOTE + ': Yelü Dashi at Kedun gathers the seven prefectures and eighteen tribes, '
             'among them the Zubu and the Mi\'erji (Merkit), and leads them west')
d.add_source(JS121, 'Toqto\'a et al., Jin shi (金史), ch. 121, Loyal officials 1: Nian\'ge Hannu (忠義一·粘割韓奴), read on Chinese Wikisource',
             'https://zh.wikisource.org/wiki/金史/卷121', '2026-11-10', WS_NOTE + ': in the Dading era the ruler of the Nianba\'en (Naiman), Saliya Yintesi, '
             'asked to give up the tablets and seals received from the Qara Khitai and to receive those of the Jin')
d.add_source(YS1, 'Song Lian et al., Yuan shi (元史), ch. 1, Annals of Taizu (太祖紀), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/元史/卷001',
             '2026-11-10', WS_NOTE + ': Wang Khan of the Kerait, his father Qurjaqus, his uncle the Gur Khan and his brother Erke Qara; the Naiman khans Inanch, '
             'Tayang and Buyruq; the Tatar and Merkit chiefs; the campaigns of 1196–1208')

# ------------------------------------------------------------------ vocabulary
d.add_term('ethnic_groups', source=W, id='eth.kerait', en='Kerait', zh='克烈', parent='', level='people', wikidata='Q1116691',
           note_en='Language affiliation debated (Turkic titles; the Yuan counted them among the Mongols, Tao Zongyi); no Glottolog classification',
           note_zh='语言归属有争议（称号多为突厥语；元人列为蒙古，见陶宗仪）；Glottolog未归类')
d.add_term('ethnic_groups', source=W, id='eth.naiman', en='Naiman', zh='乃蛮', parent='', level='people', wikidata='Q727307',
           note_en='Language affiliation debated (Turkic titles and Uyghur script; often taken as Mongolised Turks); no Glottolog classification',
           note_zh='语言归属有争议（突厥语称号、畏兀儿文字；常视为蒙古化之突厥人）；Glottolog未归类')
def place(pid, en, zh, men, mzh, nen, nzh, req, country='MNG', src=W):
    # '~' requests: coordinates left empty so that fetch_wikidata.py fills them as approx (S116a lesson)
    d.add_term('places', source=src, id=pid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=country, note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid, req)
place('place.qara_tun', 'Black Forest of the Tuul', '土兀剌河黑林', 'Ulaanbaatar', '乌兰巴托',
      'The Black Forest (Qara Tün) on the Tuul river, Wang Khan\'s camp; the point is that of Ulaanbaatar (approximate).',
      '土兀剌河（土拉河）之黑林（合剌屯），王汗之营；坐标取乌兰巴托（近似）。', '~Ulaanbaatar')
place('place.black_irtysh', 'Black Irtysh', '黑额尔齐斯河', 'Burqin County', '布尔津县',
      'The pastures of the Black Irtysh and the Altai, the Naiman khans\' camps; the point is that of Burqin County (approximate).',
      '黑额尔齐斯河与阿尔泰山之牧地，乃蛮诸汗之营；坐标取布尔津县（近似）。', '~Burqin County', country='CHN')

# ------------------------------------------------------------------ helpers (as S116)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='MNG'):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.khan', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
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
TECH_C = C_('The standard technology of the steppe in its time.', '其时草原通行之技术。')
NO_EST = ('No count survives and Cliopatria has no polygon of its own (D11); an order of magnitude from the extent of its pastures in the Yuan shi, '
          'the Secret History and Rashid al-Din (via enwiki and zhwiki), scaled against Khamag Mongol (P00522). ')
NO_EST_Z = '无户口可考，Cliopatria亦无其单独多边形（D11）；据《元史》、《蒙古秘史》、拉施特（经英文、中文维基）所述牧地范围，参照蒙兀国（P00522）估其数量级。'

# ================================================================== 1. Kerait, c. 1130/1165–1203 (D1)
SRC_K = W + ';' + YS1 + ';' + LS26 + ';' + IRAN + ';' + BRIT
START_K = 1130 if SW['D1'] == 'a' else 1165
LIAO_EN = ('Under the Liao the Kerait were the leading tribe of the Zubu (Northern Zubu), whose chiefs the Liao appointed: the Liao made Mogusi '
           '(Marghus Buyruq Khan, the grandfather of Toghrul) chief of the Zubu tribes in 1089 (Liao shi ch. 25); he rose in 1092, killed the '
           'Northwestern Route\'s commissioner (1094) and was captured and executed in 1100 (ch. 26); the Zubu kept bringing tribute (1101, 1106, 1110s), '
           'and Yelü Dashi summoned them with the Merkit and sixteen other tribes to Kedun on the Tuul, the Route\'s seat, before leading them west '
           '(ch. 30; Iranica: 1129). ')
LIAO_ZH = ('辽时克烈为阻卜（北阻卜）之首部，其酋长由辽任命：辽于1089年以磨古斯（马儿忽思·不亦鲁黑汗，王汗之祖父）为阻卜诸部长（《辽史》卷二十五）；1092年起兵，'
           '1094年诱杀西北路招讨使，1100年被擒磔死（卷二十六）；其后阻卜仍入贡（1101、1106年及1110年代），耶律大石会阻卜、密儿纪等十八部王众于土拉河畔西北路治所可敦城，'
           '率之西行（卷三十；《伊朗百科》：1129年）。')
k_start_en = ('From the end of Liao rule on the steppe (about 1130; S117 D1 a): ' + LIAO_EN + 'After Dashi\'s departure no power ruled Mongolia, and '
              'Mogusi\'s son Kurchakus (Qurjaqus Buyruq Khan) ruled the Kerait as khan; the Qara Khitai counted them among their vassals (Iranica), a '
              'nominal relationship that left them their own wars (I1). Nominal start: 1089 (Mogusi appointed chief of the Zubu tribes by the Liao). '
              ) if SW['D1'] == 'a' else (
              'From Toghrul\'s accession (about 1165; S117 D1 b), the first khan whose reign is narrated in detail. ' + LIAO_EN + 'Under Kurchakus '
              '(Qurjaqus Buyruq Khan), Mogusi\'s son, the Kerait were already ruled by their own khans, but nothing of his reign is dated. Nominal start: '
              'about 1130 (the end of Liao rule on the steppe; Kurchakus as khan). ')
k_start_zh = ('自辽对草原统治之终（约1130年；S117 D1 a）起：' + LIAO_ZH + '大石西去后，蒙古高原已无宗主，磨古斯之子忽儿札胡思·盃禄汗为克烈之汗；西辽以之为附庸（《伊朗百科》），'
              '然仅属名义，克烈自行征战（I1）。名义起始：1089年（辽以磨古斯为阻卜诸部长）。') if SW['D1'] == 'a' else (
              '自脱斡邻勒嗣位（约1165年；S117 D1 b）起，为首位事迹有详载之汗。' + LIAO_ZH + '磨古斯之子忽儿札胡思·盃禄汗时克烈已由本部之汗统治，然其事无年可考。'
              '名义起始：约1130年（辽对草原统治之终；忽儿札胡思为汗）。')
KT_EN = ('Evidence tier B (I4 v1.24): no contemporary written record of the khanate or its khans was found within the first half of its years; the Liao '
         'records of Mogusi (1089–1100) come before it, and the khans are known from the Secret History (1228/1240), the Yuan shi and Rashid al-Din, '
         'written later.')
KT_ZH = ('证据等级B（I4 v1.24）：其年数前半未见同时代文字记载其汗国或诸汗；辽对磨古斯之记载（1089—1100年）在其前，诸汗事迹出自较晚之《蒙古秘史》（1228/1240年）、'
         '《元史》与拉施特。')
KER = newp('kerait', fields={'name_en': 'Kerait', 'name_zh': '克烈', 'founder_en': 'Kurchakus Buyruq Khan' if SW['D1'] == 'a' else 'Toghrul',
                             'founder_zh': '忽儿札胡思·盃禄' if SW['D1'] == 'a' else '脱斡邻勒', 'enwiki': 'Keraites'},
    spans=[{'start': START_K, 'end': '1203', 'start_precision': 'circa', 'certainty': 'disputed', 'source': SRC_K,
            'note_en': k_start_en +
                       'Toghrul, son of Kurchakus, succeeded about 1165 and killed his brothers; his uncle the Gur Khan drove him out, and Yesügei of the '
                       'Mongols restored him (before 1171), becoming his anda (sworn brother). His brother Erke Qara drove him out again with the army of '
                       'the Naiman khan Inanch (about 1194); Toghrul fled through Xi Xia, the Uyghurs and the Qara Khitai and was restored with Temüjin\'s '
                       'help (about 1196–1198): rival khans of the same house, an internal struggle and not a gap. With Temüjin and the Jin commander '
                       'Wanyan Xiang he crushed the Tatars (1196) and received the Jin title of wang, hence Wang Khan (Ong Khan); he fought the Merkit '
                       '(1183, about 1198) and the Naiman (1199, 1202). Britannica calls him "at that time the most powerful Mongol prince". Ends 1203: '
                       'after the battle of the Khalakhaljid Sands, Temüjin surprised the Kerait at the Jeje\'er heights and they surrendered after three '
                       'days; Toghrul was killed by a Naiman border guard and his son Senggüm died in Kucha; Temüjin dispersed the Kerait among the '
                       'Mongols. Labelled "Kerait" (enwiki "Keraites"; zhwiki 克烈); the realm had no name of its own beyond the people\'s. ' + KT_EN,
            'note_zh': k_start_zh +
                       '忽儿札胡思之子脱斡邻勒约1165年嗣位，杀诸弟；其叔菊儿罕逐之，蒙古也速该助其复位（1171年前），结为安答。其弟额儿客合剌借乃蛮亦难赤汗之兵复逐之'
                       '（约1194年），脱斡邻勒经西夏、回鹘奔西辽，赖铁木真之助复位（约1196—1198年）：同族争汗，属内争而非中断。与铁木真、金将完颜襄共破塔塔儿（1196年），'
                       '受金封王，故称王汗；先后攻蔑儿乞（1183年、约1198年）与乃蛮（1199、1202年）。大英百科称其为“当时最强之蒙古君主”。1203年而止：合兰真沙陀之战后，'
                       '铁木真袭克烈于折折运都山，三日而降；王汗为乃蛮边将所杀，桑昆死于龟兹；铁木真分克烈之众于诸部。标作“克烈”（英文维基 Keraites，中文维基 克烈）；'
                       '其国无部名以外之称。' + KT_ZH}],
    phases=([P(1130, 1165, 'Kurchakus Buyruq Khan', '忽儿札胡思·盃禄汗时期',
               'From the end of Liao rule on the steppe (about 1130): the Kerait under Kurchakus, nominal vassals of the Qara Khitai, at war with the Merkit '
               'and the Tatars, until his death and Toghrul\'s accession (about 1165).',
               '自辽对草原统治之终（约1130年）起：忽儿札胡思治下之克烈，名义上附于西辽，与蔑儿乞、塔塔儿相攻，至其卒、脱斡邻勒嗣位（约1165年）。')]
            if SW['D1'] == 'a' else []) + [
            P(1165, 1203, 'Toghrul (Wang Khan)', '脱斡邻勒（王汗）时期',
              'From Toghrul\'s accession (about 1165): his struggles with the Gur Khan and Erke Qara, his alliance with Yesügei and Temüjin and the Jin title '
              'of 1196, until the Mongol conquest (1203).',
              '自脱斡邻勒嗣位（约1165年）起：与菊儿罕、额儿客合剌争汗，与也速该、铁木真结盟，1196年受金封王，至为蒙古所灭（1203年）。')],
    src=SRC_K, tier='B', reason=f'Kerait {START_K}–1203, a steppe khanate on the Tuul and Orkhon (screening C130; S117 D1 {SW["D1"]})')
if SW['D1'] == 'a':
    add(KER, 'Kurchakus Buyruq Khan', '忽儿札胡思·盃禄', 1130, 1165, sp='circa', ep='circa', cert='disputed', alt_en='Qurjaqus', alt_zh='忽儿察忽思', src=W + ';' + YS1,
        nen='Son of Mogusi (Marghus); accession date unknown (khan by the end of Liao rule); captured with his wife by the Tatars at one time (Rashid al-Din)',
        nzh='磨古斯（马儿忽思）之子；即位年不详（辽统治结束时已为汗）；曾与其妻为塔塔儿所掳（拉施特）')
add(KER, 'Toghrul', '脱斡邻勒', 1165, 1170, sp='circa', ep='circa', cert='disputed', alt_en='Wang Khan', alt_zh='王汗', src=W + ';' + YS1,
    nen='First reign: son of Kurchakus; killed his brothers Tai Temür and Buqa Temür; driven out by his uncle the Gur Khan',
    nzh='首次在位：忽儿札胡思之子；杀其弟台帖木儿、不花帖木儿；为其叔菊儿罕所逐')
add(KER, 'Gur Khan', '菊儿罕', 1170, 1171, sp='circa', ep='circa', cert='disputed', src=W + ';' + YS1,
    nen='Toghrul\'s uncle, known only by this title; drove Toghrul out and was himself driven to Xi Xia by Yesügei (before Yesügei\'s death, 1171)',
    nzh='脱斡邻勒之叔，仅知其号；逐脱斡邻勒，旋为也速该逐至西夏（也速该卒于1171年之前）')
add(KER, 'Toghrul', '脱斡邻勒', 1171, 1194, sp='circa', ep='circa', cert='disputed', alt_en='Wang Khan', alt_zh='王汗', src=W + ';' + YS1,
    nen='Second reign: restored by Yesügei, his anda; led the campaign against the Merkit to free Börte (1183); driven out by Erke Qara',
    nzh='二次在位：其安答也速该助其复位；1183年率军攻蔑儿乞救孛儿帖；为额儿客合剌所逐')
add(KER, 'Erke Qara', '额儿客合剌', 1194, 1196, sp='circa', ep='circa', cert='disputed', alt_en='Yelike Hala', alt_zh='也力可哈剌', src=W + ';' + YS1,
    nen='Toghrul\'s brother, set up by the Naiman khan Inanch with a Naiman army; fled to the Naiman again when Toghrul returned',
    nzh='脱斡邻勒之弟，乃蛮亦难赤汗发兵立之；脱斡邻勒归，复奔乃蛮')
add(KER, 'Toghrul', '脱斡邻勒', 1196, 1203, sp='circa', cert='disputed', alt_en='Wang Khan', alt_zh='王汗', src=W + ';' + YS1,
    nen='Third reign: restored with Temüjin\'s help (zhwiki 1196; enwiki about 1198); Jin title of wang (1196); his son Ilqa Senggüm led the army from '
        'about 1203; killed by the Naiman border guard Qori Sübechi (1203)',
    nzh='三次在位：赖铁木真之助复位（中文维基1196年；英文维基约1198年）；1196年受金封王；约1203年起其子亦剌合·桑昆领兵；为乃蛮边将火力速八赤所杀（1203年）')
attr(KER, 'ethnic_group', 'eth.kerait', 'ruling', START_K, 1203, src=W)
attr(KER, 'language', 'lang.middle_mongol', 'official', START_K, 1203, cert='disputed', src=W,
     nen='Spoken language disputed: Turkic titles (buyruq), but the Yuan counted the Kerait among the Mongols and Petrushevsky held them Mongolic-speaking',
     nzh='口语有争议：称号为突厥语（盃禄），然元人列克烈于蒙古，彼特鲁舍夫斯基以为操蒙古语')
attr(KER, 'religion', 'rel.nestorian_christianity', 'official', START_K, 1203, cert='probable', src=W,
     nen='The khan and, by the Syriac accounts, 200,000 of his people were baptised by the Church of the East about 1007–1009; Toghrul\'s own faith is not '
         'recorded', nzh='据叙利亚文记载，约1007—1009年其汗及部众二十万受东方教会洗礼；王汗本人之信仰无载')
attr(KER, 'government_type', 'gov.confed.tribal', '', START_K, 1203, src=W,
     nen='A khan with a "central" army of men of many tribes loyal to him alone and an "outer" ring of tribes on their own pastures (Rashid al-Din, via enwiki)',
     nzh='汗有由诸部之人组成、只忠于汗之“中军”，外围诸部各居其牧地（拉施特，据英文维基）')
attr(KER, 'capital', 'place.qara_tun', 'seat', START_K, 1203, cert='probable', src=W + ';' + YS1,
     nen='The Black Forest (Qara Tün) on the Tuul; the khans moved between camps (enwiki also names Orta Balagasun)',
     nzh='土兀剌河之黑林（合剌屯）；诸汗游徙诸营（英文维基另称斡耳朵八剌合孙）')
if SW['D1'] == 'a':
    d.add_relation(KER, QARA_KHITAI, 'vassal_of', start=1130, certainty='disputed', source=W + ';' + IRAN,
                   note_en='Nominal: the Qara Khitai realm "comprised" the Nestorian Kereyits (Iranica); no tribute or governor is recorded; years unknown',
                   note_zh='名义：西辽境内“包括”信景教之克烈（《伊朗百科》）；无纳贡或监临之记载；年代不详')
d.add_relation(KER, JIN, 'vassal_of', start=1196, end=1203, certainty='disputed', source=W + ';' + YS1,
               note_en='Nominal: the Jin title of wang given to Toghrul after the Tatar campaign (1196)', note_zh='名义：1196年征塔塔儿后金封脱斡邻勒为王')
d.add_relation(KER, KHAMAG, 'merged_into', start=1203, certainty='certain', source=YS1 + ';' + BRIT,
               note_en='Temüjin conquered the Kerait and dispersed them among the Mongols', note_zh='铁木真灭克烈，分其众于诸部')
ev('Gur Khan\'s seizure of the Kerait', '菊儿罕夺克烈汗位', 'evt.succession', 1170, 1171, [(KER, 'affected'), (KHAMAG, 'party')],
   'Toghrul\'s uncle the Gur Khan drove him out after he had killed his brothers; Yesügei came to Toghrul\'s aid, drove the Gur Khan to Xi Xia and restored him.',
   '脱斡邻勒杀诸弟，其叔菊儿罕起兵逐之；也速该助脱斡邻勒，逐菊儿罕至西夏，夺其部众归之。', src=W + ';' + YS1, start_precision='circa', end_precision='circa')
ev('Erke Qara\'s seizure of the Kerait', '额儿客合剌夺克烈汗位', 'evt.coup', 1194, 1196, [(KER, 'affected')],
   'Inanch, khan of the Naiman, sent an army that set up Toghrul\'s brother Erke Qara; Toghrul fled to the Qara Khitai and returned destitute, to be restored '
   'with Temüjin\'s help.', '乃蛮亦难赤汗发兵立脱斡邻勒之弟额儿客合剌；脱斡邻勒奔西辽，困乏而归，赖铁木真之助复位。', src=W + ';' + YS1,
   start_precision='circa', end_precision='circa')
ev('Jin campaign against the Tatars', '金征塔塔儿', 'evt.war', 1196, 1196, [(JIN, 'party'), (KER, 'party'), (KHAMAG, 'party')],
   'When the Tatar chief Megüjin Se\'ültü broke with the Jin, Wanyan Xiang drove him north; Temüjin and Toghrul killed him at the Ulja river, and the Jin '
   'gave Toghrul the title of wang.', '塔塔儿部长蔑兀真笑里徒背金约，完颜襄逐之北走；铁木真与脱斡邻勒杀之于浯勒札河，金封脱斡邻勒为王。', src=W + ';' + YS1)
ev('Battle of the Khalakhaljid Sands', '合兰真沙陀之战', 'evt.battle', 1203, 1203, [(KER, 'party'), (KHAMAG, 'party')],
   'Toghrul and Senggüm attacked Temüjin after a failed plot to kill him; Senggüm was wounded and the Kerait withdrew.',
   '王汗、桑昆谋害铁木真不成，举兵攻之；桑昆中箭，克烈退兵。', src=W + ';' + YS1)
ev('Mongol conquest of the Kerait', '蒙古灭克烈', 'evt.invasion', 1203, 1203, [(KER, 'affected', 'end'), (KHAMAG, 'party')],
   'Temüjin surprised the Kerait at the Jeje\'er heights; they surrendered after three days, and Toghrul was killed by a Naiman guard as he fled.',
   '铁木真夜袭克烈于折折运都山，三日而降；王汗出走，为乃蛮边将所杀。', src=W + ';' + YS1)
kg = []
if SW['D1'] == 'a':
    M(ids(KER)[0], 350, 1150, W + ';' + YS1, 0.35, 1150,
      'Estimate at 1150: the Tuul, upper Orkhon and Kherlen pastures of central Mongolia south to the Gobi (about 350 thousand km²). ' + NO_EST, '1150年之估计：蒙古中部土拉河、鄂尔浑河上游与克鲁伦河之牧地，南至戈壁（约35万平方公里）。' + NO_EST_Z)
    kg.append(dict(
        econ=C_('Pastoral nomads trading with the Uyghurs and the Jin frontier.', '游牧，与回鹘及金边贸易。'),
        mil=C_('Wars with the Merkit and Tatars; the khan once captured by Tatars.', '与蔑儿乞、塔塔儿相攻；其汗曾为塔塔儿所掳。'),
        cult=C_('A Christian (Church of the East) ruling house among the nomads.', '游牧民中奉东方教会之汗族。'),
        tech=TECH_C,
        gov=C_('Limited evidence; C by default (rubric G5).', '史料有限；依G5默认为C。'),
        soc=C_('A confederation of Kerait clans under one ruling lineage.', '克烈诸氏族奉一王统。')))
M(ids(KER)[-1], 450, 1199, W + ';' + YS1 + ';' + BRIT, 0.45, 1199,
  'Estimate at 1199: central Mongolia from the Khangai to the Kherlen and south to the Gobi, with the tribes that followed Wang Khan (about 450 thousand km²). '
  + NO_EST, '1199年之估计：蒙古中部，西起杭爱山，东至克鲁伦河，南至戈壁，连同归附王汗之诸部（约45万平方公里）。' + NO_EST_Z)
kg.append(dict(
    econ=C_('Pastoral wealth; Wang Khan rebuilt his following with Temüjin\'s booty.', '游牧之富；王汗以铁木真所献虏获重聚部众。'),
    mil=B_('Led coalitions against the Merkit, the Tatars and the Naiman; "the most powerful Mongol prince" (Britannica).', '统联军攻蔑儿乞、塔塔儿、乃蛮；大英百科称其为当时最强蒙古君主。'),
    cult=C_('Church of the East among the elite; source of the Prester John legend.', '贵族奉东方教会；祭司王约翰传说之源。'),
    tech=TECH_C,
    gov=D_('Fratricide and three expulsions by kinsmen; the son ruled the army in his last years.', '杀弟、三度为亲族所逐；晚年兵权归其子。'),
    soc=C_('Kerait clans with followers of many tribes; dispersed after 1203.', '克烈诸氏族及诸部从者；1203年后被分散。')))
rate(KER, kg)
d.add_name(KER, 'alternative', 'Kerait Khanate', '克烈汗国', start=str(START_K), end='1203', source=W, note_en='The khanate (screening label)',
           note_zh='其汗国（筛选标签）')
d.add_name(KER, 'alternative', 'Keraites', '克烈部', start=str(START_K), end='1203', source=W, note_en='enwiki title (the people); zhwiki also 克烈部',
           note_zh='英文维基条目名（族名）；中文维基亦作克烈部')

# ================================================================== 2. Naiman, c. 1175–1206/1204 (D2)
SRC_N = W + ';' + JS121 + ';' + LS26 + ';' + YS1 + ';' + BRIT
END_N = 1206 if SW['D2'] == 'a' else 1204
n_end_en = ('Tayang Khan fell at Chakirmaut (1204) with the Merkit, Kerait and Oirat contingents of his coalition, and the steppe Naiman submitted; his brother '
            'Buyruq Khan ruled the mountain Naiman on his own until the Mongols captured him hunting at the Ulugh-tagh (1206; Yuan shi). Ends 1206 (S117 D2 a). '
            'Nominal end: 1208 (Tayang\'s son Kuchlug and the Merkit Toqto\'a beaten at the Irtysh; Kuchlug fled to the Qara Khitai, whose throne he took in '
            '1211).') if SW['D2'] == 'a' else (
            'Ends 1204 (S117 D2 b): Tayang Khan fell at Chakirmaut with the Merkit, Kerait and Oirat contingents of his coalition, and the Naiman submitted '
            'to Temüjin. Nominal end: 1206 (his brother Buyruq Khan ruled the mountain Naiman until the Mongols captured him at the Ulugh-tagh; Kuchlug fled '
            'to the Qara Khitai after the Irtysh, 1208).')
n_end_zh = ('太阳汗1204年败死于纳忽崖，与之结盟之蔑儿乞、克烈、斡亦剌诸部皆溃，草原乃蛮降；其兄不欲鲁罕独据山地乃蛮，至1206年猎于兀鲁塔山为蒙古所擒（《元史》）。'
            '1206年而止（S117 D2 a）。名义终止：1208年（太阳汗子屈出律与蔑儿乞脱脱败于也儿的石河，屈出律奔西辽，1211年夺其位）。') if SW['D2'] == 'a' else (
            '1204年而止（S117 D2 b）：太阳汗败死于纳忽崖，与之结盟之蔑儿乞、克烈、斡亦剌诸部皆溃，乃蛮降于铁木真。名义终止：1206年（其兄不欲鲁罕据山地乃蛮，'
            '至为蒙古擒于兀鲁塔山；屈出律1208年也儿的石河败后奔西辽）。')
NAI = newp('naiman', fields={'name_en': 'Naiman', 'name_zh': '乃蛮', 'founder_en': 'Inanch Bilge', 'founder_zh': '亦难察必勒格', 'enwiki': 'Naimans'},
    spans=[{'start': '1175', 'end': str(END_N), 'start_precision': 'circa', 'certainty': 'probable', 'source': SRC_N,
            'note_en': 'From the break with the Qara Khitai (about 1175), at the first attested ruler (I4 v1.16): in the Dading era (1161–1189) the ruler of the '
                       'Nianba\'en (Naiman), Saliya Yintesi, with the Kangli chief Bogu and over 30,000 households, asked the Jin to take back "the tablets and '
                       'seals that Dashi had granted" and give him its own (Jin shi ch. 121); scholars take Yintesi for Inanch Bilge Khan (zhwiki), and enwiki '
                       'dates the end of Naiman subjection to the Qara Khitai to 1175. The Naiman held the Altai and the Black Irtysh, from the Khangai in '
                       'the east to the Irtysh in the west, "a great country with a numerous people" (Rashid al-Din, via zhwiki), and kept their records '
                       'in the Uyghur script under a golden seal (their keeper of the seal Tata-tonga later taught the Mongols to write; Britannica). '
                       'Inanch sent an army that set up Erke Qara over the Kerait (about 1194). After his death (about 1198) his sons divided the realm: '
                       'Tayang Khan (Baibuqa) held the steppe Naiman on the Black Irtysh, Buyruq Khan the mountain Naiman (Güchügüd) by Lake Kizil-Bash; '
                       'one house and title, not two polities. Temüjin and Toghrul campaigned against Buyruq (1199) and beat him with Jamukha\'s league at '
                       'Köyiten (1202). ' + n_end_en + ' Nominal start: 1097 (the Liao shi, ch. 26, records the Naiman chief Tugusa bringing tribute with '
                       'the Zubu and Merkit chiefs); before about 1175 the Naiman held the Qara Khitai\'s tablets and seals and no khan of theirs is dated. '
                       'Evidence tier A (I4 v1.24): first contemporary record in the Dading era, about 1175 (the Jin court\'s record of Saliya Yintesi\'s '
                       'embassy, in the Jin shi).',
            'note_zh': '自脱离西辽（约1175年）、以首位可考之君主起（I4 v1.16）：金世宗大定年间（1161—1189年），“粘拔恩君長撒里雅寅特斯率康里部長孛古及戶三萬餘求內附，'
                       '乞納前大石所降牌印，受朝廷牌印”（《金史》卷一百二十一）；学者推断寅特斯即亦难赤必勒格汗（中文维基），英文维基以乃蛮臣属西辽至1175年止。乃蛮据阿尔泰山'
                       '与黑额尔齐斯河，东起杭爱山，西至也儿的石河，“国大民众”（拉施特，据中文维基），以畏兀儿字金印行文书（其掌印官塔塔统阿后教蒙古人以文字；大英百科）。'
                       '亦难赤约1194年发兵立额儿客合剌于克烈。约1198年亦难赤卒，二子分国：太阳汗（拜不花）据黑额尔齐斯河之草原乃蛮，不欲鲁罕据乞则里八寺海之山地乃蛮'
                       '（古出古惕）；同一家族与称号，非二政权。铁木真与脱斡邻勒1199年征不欲鲁罕，1202年于阔亦田败之与札木合之盟。' + n_end_zh +
                       '名义起始：1097年（《辽史》卷二十六载粘八葛长秃骨撒与阻卜、梅里急之长同来贡）；约1175年前乃蛮受西辽牌印，其汗无年可考。'
                       '证据等级A（I4 v1.24）：最早同时代记载为大定年间约1175年（金廷关于撒里雅寅特斯遣使之记录，见《金史》）。'}],
    phases=[P(1175, END_N, 'Inanch Bilge to Tayang and Buyruq', '亦难赤至太阳汗、不欲鲁罕',
              'From the break with the Qara Khitai (about 1175): the Naiman under Inanch Bilge and, after the division of about 1198, under his sons Tayang '
              'and Buyruq, until ' + ('Buyruq\'s capture (1206).' if SW['D2'] == 'a' else 'Tayang\'s defeat at Chakirmaut (1204).'),
              '自脱离西辽（约1175年）起：亦难赤必勒格治下，约1198年后其子太阳汗、不欲鲁罕分治，至' +
              ('不欲鲁罕被擒（1206年）。' if SW['D2'] == 'a' else '太阳汗败死于纳忽崖（1204年）。'))],
    src=SRC_N, reason=f'Naiman 1175–{END_N}, a steppe khanate in the Altai (screening C131; S117 D2 {SW["D2"]})', codes='CHN;MNG')
add(NAI, 'Inanch Bilge', '亦难察必勒格', 1175, 1198, sp='circa', ep='circa', cert='disputed', alt_en='Inanch Bilge Bögü Khan', alt_zh='亦难赤必勒格·卜古汗',
    src=SRC_N, nen='Probably the "Yintesi" of the Jin shi (Dading era); set up Erke Qara over the Kerait (about 1194); his brother Narqish Tayang is named by '
                   'Rashid al-Din without dates', nzh='或即《金史》大定年间之“寅特斯”；约1194年立额儿客合剌于克烈；其兄纳儿黑失·太阳见于拉施特，无年可考')
add(NAI, 'Tayang Khan', '太阳汗', 1198, 1204, sp='circa', alt_en='Baibuqa', alt_zh='拜不花', src=W + ';' + YS1,
    nen='Son of Inanch; held the steppe Naiman on the Black Irtysh; killed at Chakirmaut (1204)', nzh='亦难赤之子；据黑额尔齐斯河之草原乃蛮；1204年死于纳忽崖之战')
add(NAI, 'Buyruq Khan', '不欲鲁罕', 1198, END_N, sp='circa', alt_en='Buyirugh', alt_zh='不亦鲁黑', src=W + ';' + YS1,
    nen='Son of Inanch, Tayang\'s brother; ruled the mountain Naiman (Güchügüd) by Lake Kizil-Bash; captured by the Mongols at the Ulugh-tagh (1206)'
        + ('' if SW['D2'] == 'a' else ', after the end of the span'),
    nzh='亦难赤之子，太阳汗之兄；据乞则里八寺海之山地乃蛮（古出古惕）；1206年为蒙古擒于兀鲁塔山' + ('' if SW['D2'] == 'a' else '（在本政权终止后）'))
attr(NAI, 'ethnic_group', 'eth.naiman', 'ruling', 1175, END_N, src=W)
attr(NAI, 'language', 'lang.old_uyghur', 'official', 1175, END_N, cert='probable', src=W + ';' + BRIT,
     nen='Records kept in the Uyghur script by the keeper of the seal Tata-tonga (zhwiki; Britannica); the spoken language is disputed (Turkic or Mongolic)',
     nzh='掌印官塔塔统阿以畏兀儿字掌文书（中文维基；大英百科）；口语有争议（突厥语或蒙古语）')
attr(NAI, 'religion', 'rel.nestorian_christianity', 'official', 1175, END_N, cert='disputed', src=W,
     nen='Church of the East among the ruling house, beside shamanism and Buddhism (enwiki, zhwiki)', nzh='汗族奉东方教会，兼有萨满教与佛教（英文、中文维基）')
attr(NAI, 'government_type', 'gov.confed.tribal', '', 1175, END_N, src=W,
     nen='A khan (tayang) over the Naiman tribes, with a written administration under a golden seal; divided between two khans of the house after about 1198',
     nzh='太阳汗统乃蛮诸部，以金印行文书；约1198年后同族二汗分治')
attr(NAI, 'capital', 'place.black_irtysh', 'seat', 1175, END_N, cert='probable', src=W,
     nen='The Black Irtysh and the Altai pastures (Tayang\'s horde on the Black Irtysh)', nzh='黑额尔齐斯河及阿尔泰山之牧地（太阳汗之帐在黑额尔齐斯河畔）')
d.add_relation(NAI, (MONGOL if SW['D2'] == 'a' else KHAMAG), 'merged_into', start=END_N, certainty='certain', source=YS1 + ';' + BRIT,
               note_en='Buyruq Khan captured at the Ulugh-tagh' if SW['D2'] == 'a' else 'Tayang Khan defeated at Chakirmaut; the Naiman submitted',
               note_zh='不欲鲁罕于兀鲁塔山被擒' if SW['D2'] == 'a' else '太阳汗败于纳忽崖；乃蛮降')
ev('Mongol–Kerait campaign against Buyruq Khan', '蒙古、克烈征不欲鲁罕', 'evt.war', 1199, 1199, [(NAI, 'affected'), (KER, 'party'), (KHAMAG, 'party')],
   'Temüjin and Toghrul pursued Buyruq Khan to the Kizil-Bash; Toghrul slipped away by night, and the Naiman general Kökse\'ü Sabraq fell on the Kerait '
   'until Temüjin\'s four generals came to their rescue.', '铁木真与王汗追不欲鲁罕至黑辛八石；王汗夜遁，乃蛮骁将曲薛吾撒八剌袭克烈，赖铁木真四杰援之。',
   src=W + ';' + YS1)
ev('Battle of Köyiten', '阔亦田之战', 'evt.battle', 1202, 1202, [(NAI, 'party'), (KER, 'party'), (KHAMAG, 'party')],
   'Buyruq Khan with the Merkit, the Oirat and the tribes of Jamukha\'s league attacked Temüjin and Toghrul; a storm turned against the Naiman shamans\' '
   'spell, and the coalition broke.', '不欲鲁罕会蔑儿乞、斡亦剌及札木合诸部来侵；乃蛮巫师祭风雪，风反逆其阵，联军溃散。', src=W + ';' + YS1)
d.link_event('E00555', NAI, role='affected', marks='end' if SW['D2'] == 'b' else '', source=YS1,
             note_en='Tayang Khan killed; the steppe Naiman submitted' + ('' if SW['D2'] == 'b' else ' (Buyruq held out to 1206)'),
             note_zh='太阳汗死；草原乃蛮降' + ('' if SW['D2'] == 'b' else '（不欲鲁罕坚持至1206年）'))
if SW['D2'] == 'a':
    ev('Capture of Buyruq Khan', '擒不欲鲁罕', 'evt.invasion', 1206, 1206, [(NAI, 'affected', 'end'), (MONGOL, 'party')],
       'After the kurultai, Chinggis Khan sent his army against the mountain Naiman; Buyruq Khan was taken while hunting at the Ulugh-tagh.',
       '即位之后，成吉思汗复发兵征乃蛮；不欲鲁罕猎于兀鲁塔山，被擒以归。', src=W + ';' + YS1)
M(ids(NAI)[0], 600, 1190, W + ';' + YS1 + ';' + JS121, 0.55, 1190,
  'Estimate at 1190: the Altai and the Black Irtysh from the Khangai to the Irtysh, north to the upper Ob (about 600 thousand km²; zhwiki\'s bounds after '
  'Rashid al-Din); "more Naimans than Mongols" (enwiki). The 30,000 households of the Jin shi included the Kangli. ' + NO_EST,
  '1190年之估计：东起杭爱山，西至也儿的石河，北抵鄂毕河上游之阿尔泰山与黑额尔齐斯河地区（约60万平方公里；据中文维基所引拉施特之四至）；“乃蛮多于蒙古”（英文维基）。'
  '《金史》三万余户包括康里。' + NO_EST_Z)
rate(NAI, [dict(
    econ=C_('Pastoral wealth of the Altai; trade with the Uyghurs and Qara Khitai.', '阿尔泰之游牧财富；与回鹘、西辽通商。'),
    mil=B_('Made and unmade Kerait khans; the last great rival of Temüjin, with allies from all Mongolia (1204).', '废立克烈之汗；联合全蒙古诸部，为铁木真最后之劲敌（1204年）。'),
    cult=B_('Uyghur-script chancery; its seal-keeper taught the Mongols to write (Britannica).', '用畏兀儿文字；其掌印官教蒙古人文字（大英百科）。'),
    tech=TECH_C,
    gov=C_('Written records under a golden seal, but the realm split between two brothers.', '以金印行文书，然国分于兄弟二汗。'),
    soc=C_('A large Turco-Mongol confederation with Christian and Buddhist elites.', '大型突厥—蒙古部落联盟，贵族兼奉景教与佛教。'))])
d.add_name(NAI, 'alternative', 'Naiman Khanate', '乃蛮汗国', start='1175', end=str(END_N), source=W, note_en='The khanate (screening label)',
           note_zh='其汗国（筛选标签）')
d.add_name(NAI, 'historiographic', 'Nianbage', '粘八葛', start='1175', end=str(END_N), source=W + ';' + LS26 + ';' + JS121,
           note_en='The Liao and Jin name (Liao shi 粘八葛, Jin shi 粘拔恩)', note_zh='辽、金之称（《辽史》粘八葛，《金史》粘拔恩）')

# ================================================================== 3. Records
X(name_en='The Zubu chiefs under the Liao', name_zh='辽代阻卜酋长', start=1089, end=1130, outcome='i5_v1', related_polity_id=LIAO, source=LS25 + ';' + LS26 + ';' + LS30,
  reason_en='The Kerait were the leading tribe of the (Northern) Zubu, whose chiefs the Liao appointed: the Liao made Mogusi chief of the Zubu tribes on '
            'Yelü Tabuye\'s recommendation (1089), and his revolt (1092–1100) ended with his execution; the Zubu kept bringing tribute, and the Liao '
            'Northwestern Route kept its seat at Kedun on the Tuul until Yelü Dashi led the tribes west. An appointed office under the Liao (I5 V1), with '
            'a Liao garrison in its land. The Kerait (S117) start at the end of Liao rule (nominal start 1089 in its span note).',
  reason_zh='克烈为（北）阻卜之首部，其酋长由辽任命：辽因耶律挞不也之荐以磨古斯为阻卜诸部长（1089年），其叛（1092—1100年）以被磔而终；阻卜仍岁贡，辽西北路治所'
            '可敦城在土拉河畔，至耶律大石率诸部西去。为辽所任之职（I5 V1），其地有辽戍。克烈（S117）自辽统治结束起（其注记以1089年为名义起始）。')
TAT_EN = ('The Tatars of the Hulun and Buir lakes were a confederation of tribes (Rashid al-Din names six or nine: the Alchi, Chagan, Tutukli\'ut, '
          'Ayiri\'ut-Buiru\'ut and others), each under its own chiefs; Jin used them against the Mongols. The sources name several Tatar chiefs acting at '
          'once and never a supreme khan: Megüjin Se\'ültü, who broke with the Jin and was killed in 1196; Alaq Udur and others beaten in 1201; the Alchi '
          'and Chagan Tatars destroyed separately in 1202 (Yuan shi ch. 1; Secret History via enwiki). ')
TAT_ZH = ('呼伦、贝尔二湖之塔塔儿为诸部之联盟（拉施特列六或九部：按赤、察罕、都塔兀惕、阿亦里兀惕—备鲁兀惕等），各有首领；金用之以制蒙古。史载塔塔儿诸首领同时并立，'
          '未见共主：蔑兀真笑里徒背金约，1196年被杀；阿剌兀都儿等1201年败；按赤、察罕二部1202年分别被灭（《元史》卷一；《蒙古秘史》据英文维基）。')
MER_EN = ('The Merkit of the Selenga and lower Orkhon were three tribes, the Uduyit, Uvas and Qa\'at, each with its own chief: Toqto\'a Beki of the Uduyit, '
          'Dayir Usun of the Uvas and Qa\'atai Darmala of the Qa\'at raided Temüjin\'s camp together (about 1181), but Dayir Usun submitted on his own in '
          '1204, giving his daughter Qulan, while Toqto\'a fled to the Naiman and fell at the Irtysh (1208; Yuan shi ch. 1). No supreme khan or standing '
          'common institution is recorded. ')
MER_ZH = ('色楞格河与鄂尔浑河下游之蔑儿乞为兀都亦惕、兀洼思、合阿惕三部，各有首领：兀都亦惕之脱黑脱阿别乞、兀洼思之答亦儿兀孙、合阿惕之合阿台答儿马剌约1181年共袭铁木真营；'
          '然1204年答亦儿兀孙独自献女忽兰来降，脱黑脱阿奔乃蛮，1208年死于也儿的石河（《元史》卷一）。未见共主或常设共同机构。')
if SW['D3'] == 'a':
    X(name_en='Tatar confederation', name_zh='塔塔儿部', start=1125, end=1202, outcome='non_polity', related_polity_id=JIN, source=W + ';' + YS1 + ';' + BRIT,
      reason_en='Screening C132 (S117 D3 a). ' + TAT_EN + 'A confederation of tribes without a supreme ruler or standing common institutions is not a polity '
                '(I5 v1.12); the Jin dealt with its chiefs one by one. Britannica: the Tatars "were exterminated" (1202). Dates: from the fall of the Liao, '
                'whose Zubu the Tatars had been, to their destruction.',
      reason_zh='筛选C132（S117 D3 a）。' + TAT_ZH + '无共主亦无常设共同机构之部落联盟非政权（I5 v1.12）；金亦分别对待其首领。大英百科：塔塔儿“被灭绝”（1202年）。'
                '年代：自辽亡（塔塔儿原为辽之阻卜）至其被灭。')
    X(name_en='Merkit', name_zh='蔑儿乞', start=1125, end=1208, outcome='non_polity', related_polity_id='', source=W + ';' + YS1 + ';' + LS26 + ';' + BRIT,
      reason_en='Screening C133 (S117 D3 a). ' + MER_EN + 'Three tribes under separate chiefs who sometimes fought together: not a polity (I5 v1.12). The Liao '
                'shi names a Meilijí chief, Hulu\'ba, bringing tribute in 1097 and the Mi\'erji among the tribes Yelü Dashi gathered at Kedun. Dates: from '
                'the fall of the Liao to Toqto\'a\'s death.',
      reason_zh='筛选C133（S117 D3 a）。' + MER_ZH + '三部各有首领，时而联兵：非政权（I5 v1.12）。《辽史》载梅里急长忽鲁八1097年来贡，耶律大石于可敦城所会诸部亦有密儿纪。'
                '年代：自辽亡至脱黑脱阿死。')
else:
    X(name_en='Tatar confederation', name_zh='塔塔儿部', start=1125, end=1202, outcome='defer', related_polity_id=JIN, source=W + ';' + YS1 + ';' + BRIT,
      reason_en='Screening C132 (S117 D3 b). ' + TAT_EN + 'Whether any of these chiefs ruled the whole confederation cannot be settled from the sources read '
                '(Rashid al-Din\'s Tatar chapter was not read): deferred to the Stage 3 close.',
      reason_zh='筛选C132（S117 D3 b）。' + TAT_ZH + '所读资料不能断其诸首领中是否有统领全部者（未读拉施特之塔塔儿章）：暂缓至第三阶段收尾。')
    X(name_en='Merkit', name_zh='蔑儿乞', start=1125, end=1208, outcome='defer', related_polity_id='', source=W + ';' + YS1 + ';' + LS26 + ';' + BRIT,
      reason_en='Screening C133 (S117 D3 b). ' + MER_EN + 'Whether Toqto\'a Beki was supreme over all three tribes cannot be settled from the sources read: '
                'deferred to the Stage 3 close.',
      reason_zh='筛选C133（S117 D3 b）。' + MER_ZH + '所读资料不能断脱黑脱阿是否统领三部：暂缓至第三阶段收尾。')
X(name_en='Jamukha\'s gur-khan league', name_zh='札木合称局儿罕之盟', start=1201, end=1201, outcome='non_polity', related_polity_id=KHAMAG, source=W + ';' + YS1,
  reason_en='The Onggirat, Dörben, Ikires, Qatagin, Qorolas, Tatar and Salji\'ut chiefs met on the Ergüne, raised Jamukha as gur-khan and swore an oath '
            'against Temüjin and Toghrul (1201; Yuan shi ch. 1); they were beaten the same year. A single-war league without standing common '
            'institutions: not a polity (I5 v1.12).',
  reason_zh='弘吉剌、朵鲁班、亦乞剌思、哈答斤、火鲁剌思、塔塔儿、散只兀诸部会于犍河，共立札木合为局儿罕，盟誓以攻铁木真与王汗（1201年；《元史》卷一）；同年即败。'
            '一战之盟，无常设共同机构：非政权（I5 v1.12）。')
X(name_en='Ongud', name_zh='汪古', start=1125, end=1204, outcome='defer', related_polity_id=JIN, source=W + ';' + YS1,
  reason_en='Noticed: the Ongud (White Tatars) of the Yinshan guarded the Jin frontier wall; their chief Alaqush Digit Quri warned Temüjin of Tayang\'s plan and '
            'joined him (1203–1204; Yuan shi ch. 1). Whether they were a polity of their own or a Jin frontier tribe (I5 V3) is deferred to the Stage 3 '
            'close; no ruler list or dates before Alaqush were read.',
  reason_zh='附带发现：阴山之汪古（白达达）为金守边墙；其部主阿剌忽思剔吉忽里以太阳汗之谋告铁木真，举部来归（1203—1204年；《元史》卷一）。其为独立政权抑或金之边部'
            '（I5 V3），暂缓至第三阶段收尾；未读阿剌忽思以前之世系与年代。')
X(name_en='Oirat under Quduqa Beki', name_zh='忽都合别乞时之斡亦剌', start=1201, end=1207, outcome='defer', related_polity_id=OIRAT, source=W + ';' + YS1,
  reason_en='Noticed: the forest Oirat west of Lake Baikal under Quduqa Beki joined Jamukha\'s league (1201) and Tayang\'s coalition (1204) and submitted to '
            'Chinggis Khan in 1207. One chief is named, but nothing of the tribe\'s organisation or earlier rulers was read: deferred to the Stage 3 close. '
            'The Oirat Confederation of the 15th century is P00689.',
  reason_zh='附带发现：贝加尔湖以西林中之斡亦剌，首领忽都合别乞，1201年入札木合之盟，1204年从太阳汗，1207年降成吉思汗。仅知一首领，未读其部之组织与先代首领：'
            '暂缓至第三阶段收尾。15世纪之瓦剌联盟为P00689。')

d.save()
print('S117 new polities:', NEW, 'switches:', SW)
