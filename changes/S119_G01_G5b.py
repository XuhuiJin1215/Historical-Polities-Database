"""S119 — S3-G01-G5b: East Asia gap-filling after 1500, part 2: the Khalkha khanates (Tüsheet, Zasagt, Setsen, and the Khotogoid Altan
Khans) and the Second East Turkestan Republic (screening defers C153 and C169).
PROPOSED 2026-11-11; DECIDED and APPLIED 2026-11-11 (Xuhui: D1–D4 a, D5 b). Report notes/sessions/2026-11-11-S119-G01-G5b.md. Template: changes/S118_G01_G5a.py.

G5b split by size (S119): G5b (this) = the two screening tests the S86 plan deferred (C153 Khalkha, C169 Second ETR); G5c = the Xinjiang regimes
of 1864 (Rashidin's Kucha, Habibullah's Khotan, the Taranchi sultanate of Ili, Tuo Ming's Urumqi; merged_into Yettishar P01541 or Russia);
G5d = the Ming–Qing era-name sweep (zhwiki navboxes 明朝年号/清朝年号 起事政權).

This script:
  1. Tüsheet Khan khanate c. 1580/1587–1688/1691 — add (D1 start, D2 end).
  2. Zasagt Khan khanate 1596–1688/1691 — add (D2 end).
  3. Setsen Khan khanate 1634/1627–1688/1691 — add (D2 end, D3 start).
  4. Khotogoid Altan Khans c. 1609–1682 — D4: add, or record i5_v3 (inside the Zasagt khanate).
  5. Second East Turkestan Republic 1944–1946/1949 — D5: record i2_t3 (Soviet-made), or add 1944–1946.
  6. Record noticed: Tsogtu Khong Tayiji in Kokonor (1634–1637), defer.

Switches (recommendation first):
  D1 'a' Tüsheet from c. 1580 (Abtai acclaimed khan after his Oirat wars, before he met the Dalai Lama: the Asaragchi chronicle and the Altan Khan
     biography call him Sayin Khan) | 'b' from 1587 (the Third Dalai Lama's grant of the khan title at Guihua; enwiki "first khan of the Tüsheet").
  D2 'a' the three khanates end 1688 (Galdan's invasion: the khans fled and submitted to the Qing, which settled and fed them inside its borders;
     nominal end 1691, Dolon Nor) | 'b' end 1691 (the Dolon Nor assembly, the banner system imposed).
  D3 'a' Setsen from 1634 (Sholoi took the khan title after Ligdan Khan's death; the Qing shi gao: "at first the Khalkha were subject to the
     Chahar") | 'b' from 1627 (enwiki's reign list: Sholoi succeeded his brother in 1627 and was the first Sechen Khan).
  D4 'a' Khotogoid Altan Khans c. 1609–1682 added (nominally under the Zasagt khan, in fact independent: own wars with the Oirats and the Zasagt
     khan, own embassies with Russia) | 'b' recorded i5_v3 (a junior branch of the Zasagt house whose rulers never took the khan title in Mongol
     sources).
  D5 'a' Second East Turkestan Republic recorded i2_t3, 1944–1949 (organised, armed and commanded through Soviet consuls and officers; the Soviets
     abducted its president in 1946; Forbes 1986: "almost certainly Soviet-instigated", "high degree of political control") | 'b' added 1944–1946
     (its own provisional government, army and three districts; Soviet aid withdrawn after August 1945).

Run from the repo root:  python changes/S119_G01_G5b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S119_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S119')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
NYUAN, QING, DZUNGAR, KHOSHUT, ROC, USSR_NOTE = 'P00663', 'P00831', 'P00828', 'P00835', 'P01062', None
QSG521, FORBES, BAWDEN, CLIO, FOTW = 'qingshigao521_ws', 'forbes1986', 'bawden1968', 'cliopatria', 'fotw'
DATE = '2026-11-11'
WEI, KAMALOV = 'wei2021', 'kamalov2010'

WS_NOTE = 'Read in the built-in browser on 2026-11-11 through the Wikisource API (the web fetch tool cannot reach zh.wikisource)'
d.add_source(QSG521, 'Zhao Erxun et al., Qing shi gao (清史稿), ch. 521, Biographies 308, Dependencies 4: the Khalkha Tüsheet Khan, Setsen Khan, '
             'Sain Noyon and Zasagt Khan divisions (藩部四·喀爾喀), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/清史稿/卷521', DATE,
             WS_NOTE + ': no khan title among the Khalkha until Abtai; Gombodorj (Gunbu) the first Tüsheet Khan, Sholoi the first Setsen Khan, '
             'Subadai the first Zasagt Khan, "the three khans"; "at first the Khalkha were subject to the Chahar"; letters and tribute from 1635–1638 '
             '(the nine whites); the Tengis affair (1646); the eight jasaks (1655); Erinchin\'s killing of the Zasagt khan Wangshug (1662); Galdan\'s '
             'invasion and the khans\' flight (1688); the Dolon Nor assembly (1691)')
d.add_source(FORBES, 'Andrew D. W. Forbes, Warlords and Muslims in Chinese Central Asia: A Political History of Republican Sinkiang 1911–1949 '
             '(Cambridge University Press, 1986), ch. 6 and appendix III', 'https://archive.org/details/dli.pahar.3598', DATE,
             'Read through the archive.org full text (web fetch, parts only): p. 193 "high degree of political control exercised by the Soviet Union '
             'over the Kulja regime"; p. 216 the ETR "re-established in all but name" in 1947; p. 233 the Ili rising "manifestly Soviet-orientated, '
             'and almost certainly Soviet-instigated"; p. 236 Ali Khan Töre kidnapped by Soviet officials (1946); p. 259 a Russian vice-president (Polinov)')
d.add_source(BAWDEN, 'C. R. Bawden, The Modern History of Mongolia (London: Weidenfeld & Nicolson, 1968; Routledge reprint), ch. 2',
             'https://www.taylorfrancis.com/books/9781136188220', DATE,
             'Read through the publisher\'s search extract only: from 1691, the Convention of Dolonnor, "Mongolia\'s world position underwent a radical '
             'change. Up till then the various khans, though not entirely independent in action, had played some sort of international role"; the '
             'Qing reorganised the three aimaks into banners in 1691')

if SW['D5'] == 'b':
    d.add_source(WEI, 'Zikui Wei, "Nationalism or Geopolitics: The Rise of Guerillas and Patterns of Military Conflict during the Expansion of the Ili '
                 'Rebellion, 1944–46", Social Science History 45 (2021)', 'https://www.cambridge.org/core/journals/social-science-history/article/'
                 'nationalism-or-geopolitics-the-rise-of-guerillas-and-patterns-of-military-conflict-during-the-expansion-of-the-ili-rebellion-194446/'
                 'A44019B5514041E39CF32D6675504B32', DATE, 'Read through a search extract only: the nationalist theory (Benson 1990: the Soviet Union '
                 'provided only "tacit support") against the geopolitical theory (Wang 1999: a puppet regime set up to recover Soviet interests); Wei '
                 'argues that both geopolitical and local factors explain the rebellion')
    d.add_source(KAMALOV, 'Ablet Kamalov, article on the Eastern Turkestan Republic (1944–49) and its historiography, Toyo Bunko Research Library 12 (2010) '
                 '(title not read)', 'https://www.orientalstudies.ru/eng/images/pdf/a_kamalov_2010.pdf', DATE,
                 'Read through a search extract only: the historiography is divided — Mainland Chinese and Soviet works treat the ETR as part of the '
                 'Chinese revolution, Taiwanese works as exclusively a Soviet puppet state, Turkish works close to the Taiwanese view on the Soviet role')

# ------------------------------------------------------------------ vocabulary
if SW['D5'] == 'b':
  d.add_term('languages', source=W, id='lang.uyghur', en='Uyghur', zh='维吾尔语', parent='lang.turkic', level='language', iso639_3='uig',
             glottocode='uigh1240', wikidata='', note_en='Modern Uyghur (from the 1920s name; earlier written form Chagatai)',
             note_zh='现代维吾尔语（1920年代定名；此前之书面语为察合台语）')
def place(pid, en, zh, men, mzh, nen, nzh, req, country='CHN', src=W):
    # coordinates left empty so that fetch_wikidata.py fills them (S116a lesson); '~' = coordinates only
    d.add_term('places', source=src, id=pid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=country, note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid, req)
place('place.erdene_zuu', 'Erdene Zuu', '额尔德尼召', 'Kharkhorin', '哈拉和林', 'Erdene Zuu monastery, founded by Abtai Khan beside the ruins of '
      'Karakorum (1585), the Tüsheet khans\' religious centre and burial place.', '阿巴岱汗于哈拉和林废墟旁所建之额尔德尼召（光显寺，1585年），土谢图汗之宗教中心与葬地。',
      'Erdene Zuu Monastery', country='MNG')

# ------------------------------------------------------------------ helpers (as S118)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='MNG'):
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
TECH_C = C_('The ordinary technology of the steppe in its time.', '其时草原通行之技术。')
ECON_STEPPE = C_('Herding economy with tribute trade to the Qing and trade with Russia.', '游牧经济，兼对清朝贡贸易及对俄贸易。')
def mongol_attrs(pid, s, e, nrel_en, nrel_zh, rel_src=W, gov_en='A Chinggisid khan over his otog and their noyans, without a fixed capital',
                 gov_zh='黄金家族之汗统其鄂托克及诺颜，无固定都城'):
    attr(pid, 'ethnic_group', 'eth.mongol', 'ruling', s, e, src=W, nen='The Khalkha Mongols', nzh='喀尔喀蒙古')
    attr(pid, 'language', 'lang.mongolian', 'official', s, e, src=W, nen='Mongolian in the Uyghur-derived script', nzh='以回鹘式蒙古文书写')
    attr(pid, 'religion', 'rel.vajrayana_buddhism', 'official', s, e, src=rel_src, nen=nrel_en, nzh=nrel_zh)
    attr(pid, 'government_type', 'gov.confed.tribal', '', s, e, src=W + ';' + QSG521, nen=gov_en, nzh=gov_zh)
    attr(pid, 'capital', 'place.itinerant', 'seat', s, e, src=W + ';' + QSG521, nen='The khan\'s ordo moved between seasonal pastures',
         nzh='汗之斡耳朵随季节游牧')

START_TU = 1580 if SW['D1'] == 'a' else 1587
END_K = 1688 if SW['D2'] == 'a' else 1691
START_SE = 1634 if SW['D3'] == 'a' else 1627
SRC_K = W + ';' + QSG521 + ';' + BAWDEN
END_EN = ('Ends 1688 (S119 D2 a): Galdan Boshugtu Khan of the Dzungars invaded Khalkha with 30,000 men (spring–summer 1688), routed the khans and '
          'sacked Erdene Zuu; the khans, the Jebtsundamba Khutugtu and their people fled south and submitted to the Kangxi Emperor, who settled them on '
          'the pastures of the Inner Mongol banners and fed them from the granaries of Guihua and Zhangjiakou (Qing shi gao ch. 521). Nominal end: '
          '1691 (at the Dolon Nor assembly the khans did homage, their old titles were replaced by Qing ranks and their people organised into '
          'banners; Bawden: until then the khans "had played some sort of international role").') if SW['D2'] == 'a' else (
          'Ends 1691 (S119 D2 b): after Galdan\'s invasion (1688) drove the khans and their people into Inner Mongolia, the Dolon Nor assembly '
          '(May–June 1691) made them subjects of the Qing: their titles of noyan and jinong were replaced by Qing ranks and their people organised into '
          'jasak banners (Qing shi gao ch. 521; Bawden).')
END_ZH = ('1688年而止（S119 D2 a）：准噶尔噶尔丹博硕克图汗率三万人入喀尔喀（1688年春夏），三汗大败，额尔德尼召被掠；诸汗、哲布尊丹巴与部众南逃，内附康熙帝，'
          '清廷安置于内札萨克诸部界内，发归化城、张家口仓米赈之（《清史稿》卷五百二十一）。名义终止：1691年（多伦会盟，诸汗朝见，改济农、诺颜旧号为清爵，编旗佐；'
          '鲍登：此前诸汗“曾发挥某种国际作用”）。') if SW['D2'] == 'a' else (
          '1691年而止（S119 D2 b）：噶尔丹入侵（1688年）后诸汗率部众入内蒙古，多伦会盟（1691年五六月）使之臣服清朝：改诺颜、济农旧号为清爵，编札萨克旗佐'
          '（《清史稿》卷五百二十一；鲍登）。')
NO_EST_K = ('No count survives, and Cliopatria v0.21 labels Mongolia 1582–1690 "Golden Horde" (a mislabelled shape), so it is not used (D11). ')
NO_EST_KZ = '无户口可考；Cliopatria v0.21将1582—1690年之蒙古标作“Golden Horde”（标注错误），故不用（D11）。'

# ================================================================== 1. Tüsheet Khan khanate, c. 1580/1587–1688/1691 (D1, D2)
tu_start_en = ('From c. 1580 (S119 D1 a): Abtai (1554–1588), grandson of Geresenje, after leading campaigns against the Oirat from 1567 to 1580 '
               '(and setting his son over the Khoshut), was acclaimed khan by the Khalkha before he met the Dalai Lama: the Asaragchi chronicle says he '
               '"was first honoured as Tüsheet khan" and the Altan Khan biography (1607) calls him Sayin Khan on his arrival (zhwiki, after Uyunbilig '
               '2008). Nominal start: 1549 (the division of the Seven Khalkha otog among Geresenje\'s sons; the Left Wing under Noyonkhu). ') \
    if SW['D1'] == 'a' else (
               'From 1587 (S119 D1 b): the Third Dalai Lama, met at Guihua, named Abtai (1554–1588) khan with the title Vajra (Ochirai) Khan (enwiki: '
               '"first khan of the Tüsheet Khanate"); "at first the Khalkha had no khan title; when Abtai went to the Dalai Lama and brought back the '
               'scriptures, the people submitted to him and he was called khan" (Qing shi gao ch. 521). Nominal start: c. 1580 (Abtai acclaimed khan '
               'after his Oirat wars, Asaragchi chronicle). ')
tu_start_zh = ('约1580年起（S119 D1 a）：格哷森札之孙阿巴岱（1554—1588年）于1567—1580年连年征卫拉特（以其子监和硕特），谒达赖喇嘛之前已被喀尔喀推为汗：《阿萨喇克其史》称其'
               '“最初被尊奉为土谢图汗”，《俺答汗传》（1607年）称其为赛音汗（中文维基，据乌云毕力格2008）。名义起始：1549年（格哷森札诸子分领喀尔喀七鄂托克；左翼属诺诺和）。') \
    if SW['D1'] == 'a' else (
               '自1587年起（S119 D1 b）：阿巴岱（1554—1588年）于归化城谒三世达赖喇嘛，受“瓦齐赉汗”之号（英文维基：土谢图汗国第一代汗）；“初喀尔喀无汗号，自阿巴岱'
               '赴唐古特谒达赖喇嘛迎经典归，为众所服，以汗称”（《清史稿》卷五百二十一）。名义起始：约1580年（阿巴岱征卫拉特后被推为汗，《阿萨喇克其史》）。')
TUS = newp('tusheet', fields={'name_en': 'Tüsheet Khanate', 'name_zh': '土谢图汗部', 'founder_en': 'Abtai Sain Khan', 'founder_zh': '阿巴岱',
                              'enwiki': 'Tüsheet Khan'},
    spans=[{'start': START_TU, 'end': END_K, 'start_precision': 'circa' if SW['D1'] == 'a' else '', 'certainty': 'probable', 'source': SRC_K,
            'note_en': tu_start_en +
                       'Abtai built Erdene Zuu beside the ruins of Karakorum (1585), met the Dalai Lama at Guihua (1587) and made Gelug Buddhism the '
                       'religion of the Khalkha; his son Eriyekhei took the title Mergen Khan, and Eriyekhei\'s son Gombodorj (Gunbu) was the first to '
                       'bear the title Tüsheet Khan, one of "the three khans" with Sholoi of the Setsen and Subadai of the Zasagt (Qing shi gao ch. 521). '
                       'Passes I5 V1–V3 against the Chahar khagan, whose supremacy was nominal: the Tüsheet khans made their own wars on the Oirat, '
                       'their own peace and code with them (1640) and their own embassies to the Qing (from 1637) and to Russia (letters to the tsar '
                       'over Selenginsk, 1672 and 1675, zhwiki). Gombodorj\'s son Zanabazar was enthroned as the first Jebtsundamba Khutugtu (1639). '
                       'The Qing received the "nine whites" tribute from 1638 and made the khan one of the eight jasaks of Khalkha (1655): a nominal '
                       'tie that left the khans their own wars, which in the 1680s were fought against the Zasagt khan (Chakhundorj killed Shar, 1687). ' +
                       END_EN + ' Labelled "Tüsheet Khanate" (enwiki "Tüsheet Khan"; Qing 土謝圖汗部). Evidence tier A (I4 v1.24): first contemporary '
                       'record 1607 (the Altan Khan biography), Qing records from 1637.',
            'note_zh': tu_start_zh +
                       '阿巴岱于哈拉和林废墟旁建额尔德尼召（1585年），1587年于归化城谒达赖喇嘛，奉格鲁派为喀尔喀之宗教；其子额列克号墨尔根汗，额列克之子衮布始号土谢图汗，'
                       '与车臣汗硕垒、扎萨克图汗素巴第同时称“三汗”（《清史稿》卷五百二十一）。对察哈尔大汗合I5 V1—V3：大汗之宗主权为名义，土谢图汗自征卫拉特，'
                       '自与卫拉特议和立法（1640年），自遣使于清（1637年起）与俄（1672、1675年致书沙皇争色楞格斯克，中文维基）。衮布之子扎那巴扎尔立为第一世哲布尊丹巴'
                       '（1639年）。1638年起清受“九白”之贡，1655年以其汗为喀尔喀八扎萨克之一：名义羁縻，诸汗征战仍自主，1680年代与扎萨克图汗相攻（1687年察珲多尔济杀沙喇）。'
                       + END_ZH + '标作“土谢图汗部”（英文维基 Tüsheet Khan；清称土谢图汗部）。证据等级A（I4 v1.24）：最早同时代记载为1607年（《俺答汗传》），1637年起有清代档案。'}],
    phases=[P(START_TU, 1655, 'Abtai Khan to Gombodorj', '阿巴岱汗至衮布',
              f'From Abtai\'s khanship ({START_TU}): the Oirat wars, Erdene Zuu and the conversion of the Khalkha, the Mongol–Oirat Code (1640) and the '
              'first tribute to the Qing, until Gombodorj\'s death (1655).',
              f'自阿巴岱称汗（{START_TU}年）起：征卫拉特，建额尔德尼召，喀尔喀皈依佛教，《蒙古—卫拉特法典》（1640年）与初贡清朝，至衮布卒（1655年）。'),
            P(1655, END_K, 'Reign of Chakhundorj', '察珲多尔济时期',
              'From the accession of Chakhundorj and the eight jasaks (1655): the feud with the Zasagt khans, the dispute with Russia over Selenginsk '
              'and Zanabazar\'s art, until ' + ('Galdan\'s invasion (1688).' if SW['D2'] == 'a' else 'the Dolon Nor assembly (1691).'),
              '自察珲多尔济嗣位、设八扎萨克（1655年）起：与扎萨克图汗之争，与俄争色楞格斯克，扎那巴扎尔之造像，至' +
              ('噶尔丹入侵（1688年）。' if SW['D2'] == 'a' else '多伦会盟（1691年）。'))],
    src=SRC_K, reason=f'Tüsheet Khanate {START_TU}–{END_K}, Khalkha khanate (screening C153; S119 D1 {SW["D1"]}, D2 {SW["D2"]})')
add(TUS, 'Abtai Sain Khan', '阿巴岱', START_TU, 1588, sp='circa' if SW['D1'] == 'a' else '', src=SRC_K, alt_en='Ochirai Sain Khan; Vajra Khan',
    alt_zh='斡齐赖赛因汗；瓦齐赉汗', nen='Grandson of Geresenje; acclaimed khan after his Oirat wars, given the title Vajra Khan by the Third Dalai Lama (1587); '
    'died 1588 and was buried at Erdene Zuu', nzh='格哷森札之孙；征卫拉特后被推为汗，1587年三世达赖授瓦齐赉汗号；1588年卒，葬额尔德尼召')
add(TUS, 'Eriyekhei Mergen Khan', '额列克', 1588, '', src=W + ';' + QSG521, alt_en='Erkhi', alt_zh='墨尔根汗',
    nen='Son of Abtai; the end of his reign is not known (enwiki 1610?, variant list 1636)', nzh='阿巴岱之子；卒年不详（英文维基作1610年？，另一表作1636年）')
add(TUS, 'Gombodorj', '衮布', '', 1655, src=W + ';' + QSG521, alt_en='Gunbu; Ochirai Tüsheet Khan', alt_zh='衮布多尔济；斡齐赖土谢图汗',
    nen='Son of Eriyekhei, the first to bear the title Tüsheet Khan; attested as khan in the Qing records from 1637; father of Zanabazar; died 1655',
    nzh='额列克之子，始号土谢图汗；1637年起见于清代档案；扎那巴扎尔之父；1655年卒')
add(TUS, 'Chakhundorj', '察珲多尔济', 1655, END_K, src=W + ';' + QSG521, alt_en='Chikhundorj; Ochirai Sain Khan', alt_zh='斡齐赖赛因汗',
    nen='Son of Gombodorj (1634–1699); fled to the Qing before Galdan (1688) and kept his khan title at Dolon Nor (1691)',
    nzh='衮布之子（1634—1699年）；1688年避噶尔丹投清，1691年多伦会盟保留汗号')
mongol_attrs(TUS, START_TU, END_K, 'Gelug Buddhism made the religion of the Khalkha after Abtai\'s meeting with the Dalai Lama (1587); the Jebtsundamba '
             'line from 1639', '阿巴岱谒达赖喇嘛（1587年）后奉格鲁派为喀尔喀之宗教；1639年起有哲布尊丹巴世系', rel_src=W + ';' + QSG521)
attr(TUS, 'capital', 'place.erdene_zuu', 'secondary', 1585, END_K, primary='false', src=W, nen='Erdene Zuu, the khans\' religious centre and burial place',
     nzh='额尔德尼召，诸汗之宗教中心与葬地')
d.add_relation(TUS, NYUAN, 'vassal_of', start=START_TU, end=1634, certainty='probable', source=W + ';' + QSG521,
               note_en='Nominal: the Chahar khagan kept the supreme title until Ligdan\'s death; the Khalkha khans made their own wars and treaties',
               note_zh='名义：察哈尔大汗保有最高汗号至林丹汗卒；喀尔喀诸汗自行征战议和')
d.add_relation(TUS, QING, 'vassal_of', start=1655, end=END_K, certainty='probable', source=QSG521,
               note_en='Nominal: one of the eight jasaks of Khalkha with the nine whites tribute; the khans kept their own succession, wars and Russian dealings',
               note_zh='名义：喀尔喀八扎萨克之一，岁贡九白；诸汗之继承、征战与对俄交涉仍自主')
d.add_relation(TUS, QING, 'merged_into', start=END_K, certainty='certain', source=QSG521 + ';' + BAWDEN,
               note_en='Chakhundorj submitted to the Kangxi Emperor (1688); banners imposed at Dolon Nor (1691)', note_zh='察珲多尔济内附康熙帝（1688年）；多伦会盟编旗（1691年）')
ev('Abtai Khan\'s meeting with the Third Dalai Lama', '阿巴岱谒三世达赖', 'evt.conversion', 1587, 1587,
   [(TUS, 'party', 'start' if SW['D1'] == 'b' else '')],
   'Abtai travelled to Guihua, met Sonam Gyatso, received the title Vajra Khan and on his return banned shamanism and made Gelug Buddhism the religion '
   'of the Khalkha.', '阿巴岱赴归化城谒索南嘉措，受瓦齐赉汗号，归后禁萨满，奉格鲁派为喀尔喀之宗教。', src=W + ';' + QSG521)
ev('Enthronement of Zanabazar', '扎那巴扎尔坐床', 'evt.religious', 1639, 1639, [(TUS, 'party')],
   'An assembly of Khalkha nobles at Erdene Zuu (or Shireet Tsagaan Nuur) enthroned the four-year-old son of Gombodorj as spiritual head of the '
   'Khalkha, later recognised as the first Jebtsundamba Khutugtu.', '喀尔喀诸诺颜于额尔德尼召（一说锡勒图察罕淖尔）会集，奉衮布四岁之子为喀尔喀宗教领袖，后认定为第一世哲布尊丹巴。')
NOTE_TU = ('Estimate: the later Tüsheet Khan and Sain Noyon aimags (split from it in 1725): the modern Töv, Selenge, Bulgan, Orkhon, Darkhan-Uul, '
           'Dundgovi, Arkhangai, Övörkhangai and Bayankhongor aimags with parts of Ömnögovi and Dornogovi (about 550 thousand km²). ')
NOTE_TUZ = '估计：后之土谢图汗部与赛音诺颜部（1725年析出）之地，即今中央、色楞格、布尔干、鄂尔浑、达尔汗乌勒、中戈壁、后杭爱、前杭爱、巴彦洪戈尔诸省及南戈壁、东戈壁之一部（约55万平方公里）。'
M(ids(TUS)[0], 550, 1640, W + ';' + QSG521, 0.25, 1640, NOTE_TU + 'Population: estimate for the Khalkha Left Wing under the Tüsheet line. ' + NO_EST_K,
  NOTE_TUZ + '人口：土谢图一系所领喀尔喀左翼之估计。' + NO_EST_KZ)
M(ids(TUS)[1], 550, 1680, W + ';' + QSG521, 0.3, 1680, NOTE_TU + 'Population: estimate; the Qing shi gao counts tens of thousands of households '
  'arriving with the khans in 1688. ' + NO_EST_K, NOTE_TUZ + '人口：估计；《清史稿》记1688年随汗来归者数以万户计。' + NO_EST_KZ)
rate(TUS, [dict(
    econ=C_('Herding economy; markets at Guihua and tribute to the Qing from 1638.', '游牧经济；归化城互市，1638年起贡清。'),
    mil=C_('Abtai beat the Oirat and set his son over the Khoshut; his son was soon killed.', '阿巴岱败卫拉特，以子监和硕特；其子旋被杀。'),
    cult=B_('Erdene Zuu, the Gelug conversion of the Khalkha and the Jebtsundamba line (1639).', '额尔德尼召、喀尔喀皈依格鲁派与哲布尊丹巴世系（1639年）。'),
    tech=TECH_C,
    gov=C_('A khan over the Left Wing otog; laws made in common with the Oirat (1640).', '汗统左翼诸鄂托克；与卫拉特共立法典（1640年）。'),
    soc=C_('Khalkha noyans and their herders; monasteries took a share of people and herds.', '喀尔喀诺颜与牧民；寺院渐领属民与畜群。')),
  dict(
    econ=ECON_STEPPE,
    mil=C_('Fought the Zasagt khans and Russian forts; routed by Galdan in 1688.', '与扎萨克图汗及俄国城堡相攻；1688年为噶尔丹所溃。'),
    cult=B_('Zanabazar\'s bronze sculpture and the Soyombo script (1686) made Khalkha a centre of Buddhist art.', '扎那巴扎尔之铜像与索永布文字（1686年）使喀尔喀成佛教艺术中心。'),
    tech=TECH_C,
    gov=C_('Khan and Khutugtu ruled together; letters to the tsar and the Kangxi Emperor.', '汗与呼图克图共治；致书沙皇与康熙帝。'),
    soc=C_('Noyans, herders and a growing monastic estate (the shabi).', '诺颜、牧民与渐增之寺院属民（沙毕）。'))])
d.add_name(TUS, 'alternative', 'Tüsheet Khan', '土谢图汗', start=str(START_TU), end=str(END_K), source=W + ';' + QSG521,
           note_en='enwiki title (the khans\' title, used for their realm)', note_zh='英文维基条目名（汗号，亦指其领地）')
d.add_name(TUS, 'alternative', 'Khalkha Left Wing', '喀尔喀左翼', start=str(START_TU), end=str(END_K), source=QSG521,
           note_en='The Left Wing of the Seven Khalkha, which the Tüsheet khans led (Qing shi gao)', note_zh='喀尔喀七部之左翼，土谢图汗为其长（《清史稿》）')

# ================================================================== 2. Zasagt Khan khanate, 1596–1688/1691 (D2)
ZAS = newp('zasagt', fields={'name_en': 'Zasagt Khanate', 'name_zh': '扎萨克图汗部', 'founder_en': 'Subadai', 'founder_zh': '素巴第',
                             'enwiki': 'Zasagt Khan'},
    spans=[{'start': 1596, 'end': END_K, 'start_precision': 'circa', 'certainty': 'probable', 'source': SRC_K,
            'note_en': 'From c. 1596: Subadai, son of Laikhur Khan, chief of the Khalkha Right Wing, was raised as the first Zasagt Khan (zhwiki 1596; '
                       'enwiki\'s reign list 1596–1650) and was one of "the three khans" (Qing shi gao ch. 521). Nominal start: the 1580s (Laikhur, of '
                       'Geresenje\'s eldest son Ashikhai\'s line, made khan of the Right Wing by Abtai; murdered 1587 in enwiki\'s text, 1596 in its '
                       'list). The khanate held the western Khalkha between the Khangai and the Altai. Passes I5 V1–V3 against the Chahar khagan, '
                       'whose supremacy was nominal (Laikhur\'s war on the Oirat, 1606), and against the Qing: in 1638 it planned a raid on Guihua and '
                       'fled before Hong Taiji, and in 1647 Subadai wrote to the Qing without naming himself, "a small state" in the Shunzhi '
                       'Emperor\'s reply (Qing shi gao). Its khan Norob was one of the eight jasaks (1655). In 1662 Erinchin Lobsang, the Khotogoid '
                       'Altan Khan, killed the khan Wangshug, and many of its people went over to the Tüsheet khan; Tsengün, named khan with Qing '
                       'confirmation (1670), quarrelled with the Tüsheet khan over them, and his son Shar, allied with Galdan, was killed by Chakhundorj '
                       '(1687). ' + END_EN + ' Labelled "Zasagt Khanate" (enwiki "Zasagt Khan"; Qing 扎薩克圖汗部). Evidence tier A (I4 v1.24): first '
                       'contemporary record 1638 (the Qing records), before the midpoint (1642).',
            'note_zh': '约1596年起：喀尔喀右翼长赉瑚尔汗之子素巴第被推为第一代扎萨克图汗（中文维基1596年；英文维基世系表1596—1650年），与土谢图汗、车臣汗同称“三汗”'
                       '（《清史稿》卷五百二十一）。名义起始：1580年代（格哷森札长子阿什海之后赉瑚尔为右翼长，阿巴岱立为汗；英文维基正文作1587年被杀，表作1596年）。'
                       '其地为杭爱山至阿尔泰之喀尔喀西部。对察哈尔大汗合I5 V1—V3，大汗之宗主权为名义（赉瑚尔1606年征卫拉特）；对清亦然：1638年谋掠归化城，皇太极亲征而遁；'
                       '1647年素巴第上书不称名，顺治帝复书称之“弹丸小国”（《清史稿》）。1655年其汗诺尔布为八扎萨克之一。1662年和托辉特阿拉坦汗额璘沁罗卜藏杀扎萨克图汗旺舒克，'
                       '部众多投土谢图汗；成衮继汗位（1670年清廷准袭），与土谢图汗争属众，其子沙喇附噶尔丹，为察珲多尔济所杀（1687年）。' + END_ZH +
                       '标作“扎萨克图汗部”（英文维基 Zasagt Khan；清称扎萨克图汗部）。证据等级A（I4 v1.24）：最早同时代记载为1638年（清代档案），早于中点（1642年）。'}],
    phases=[P(1596, 1662, 'Subadai to Wangshug', '素巴第至旺舒克',
              'From Subadai\'s accession as Zasagt Khan (1596): the khanate of the western Khalkha, its wars with the Oirat and its defiance of the Qing, '
              'until Erinchin Lobsang killed the khan Wangshug (1662).',
              '自素巴第称扎萨克图汗（1596年）起：喀尔喀西部之汗国，与卫拉特相攻、与清相抗，至额璘沁罗卜藏杀旺舒克（1662年）。'),
            P(1662, END_K, 'From the killing of Wangshug', '旺舒克被杀以后',
              'From the killing of the khan Wangshug by the Khotogoid Altan Khan (1662): the loss of people to the Tüsheet khan, the feud over their '
              'return and Shar\'s alliance with Galdan, until ' + ('Galdan\'s invasion (1688).' if SW['D2'] == 'a' else 'the Dolon Nor assembly (1691).'),
              '自和托辉特阿拉坦汗杀旺舒克（1662年）起：部众流入土谢图汗部，争还属众，沙喇附噶尔丹，至' +
              ('噶尔丹入侵（1688年）。' if SW['D2'] == 'a' else '多伦会盟（1691年）。'))],
    src=SRC_K, reason=f'Zasagt Khanate 1596–{END_K}, Khalkha khanate (screening C153; S119 D2 {SW["D2"]})')
add(ZAS, 'Subadai', '素巴第', 1596, 1650, sp='circa', src=W + ';' + QSG521, alt_en='Bogd Zasagt Khan', alt_zh='扎萨克图汗',
    nen='Son of Laikhur Khan; the first to bear the title Zasagt Khan; died 1650 (Qing shi gao: Shunzhi 7)', nzh='赉瑚尔汗之子；始号扎萨克图汗；1650年（顺治七年）卒')
add(ZAS, 'Norob', '诺尔布', 1650, 1661, ep='circa', src=W + ';' + QSG521, alt_en='Norob Bishrelt Khan', alt_zh='毕锡呼勒图汗',
    nen='Son of Subadai; one of the eight jasaks (1655)', nzh='素巴第之子；八扎萨克之一（1655年）')
add(ZAS, 'Wangshug', '旺舒克', 1661, 1662, sp='circa', src=W + ';' + QSG521,
    nen='Son of Norob (enwiki: Vanchig); killed by Erinchin Lobsang (Kangxi 1, 1662); enwiki also lists a "Chu Mergen" khan killed in 1661', nzh='诺尔布之子；康熙元年（1662年）为额璘沁所杀；英文维基另列1661年被杀之“楚墨尔根”')
add(ZAS, 'Tsengün', '成衮', 1662, 1686, ep='circa', cert='disputed', src=W + ';' + QSG521,
    nen='Brother of Wangshug; khan from 1662 (enwiki), confirmed by the Qing in 1670 (Qing shi gao: Kangxi 9)', nzh='旺舒克之弟；英文维基作1662年嗣，《清史稿》作康熙九年（1670年）清准袭')
add(ZAS, 'Shar', '沙喇', 1686, 1687, sp='circa', src=W + ';' + QSG521, nen='Son of Tsengün; met Galdan at Gurban Kheger and was killed by Chakhundorj (1687)',
    nzh='成衮之子；会噶尔丹于固尔班赫格尔，为察珲多尔济所杀（1687年）')
add(ZAS, 'Tsevenjab', '策旺扎布', 1687, END_K, src=W + ';' + QSG521, nen='Brother of Shar; fled to the Qing (1688), made Prince of the First Rank at Dolon Nor '
    '(1691) and khan again in 1703', nzh='沙喇之弟；1688年投清，1691年多伦会盟封和硕亲王，1703年复袭汗号')
mongol_attrs(ZAS, 1596, END_K, 'Gelug Buddhism, as among all the Khalkha after Abtai\'s conversion', '阿巴岱皈依后，喀尔喀皆奉格鲁派')
d.add_relation(ZAS, NYUAN, 'vassal_of', start=1596, end=1634, certainty='probable', source=W + ';' + QSG521,
               note_en='Nominal: the Chahar khagan kept the supreme title until Ligdan\'s death', note_zh='名义：察哈尔大汗保有最高汗号至林丹汗卒')
d.add_relation(ZAS, QING, 'vassal_of', start=1655, end=END_K, certainty='probable', source=QSG521,
               note_en='Nominal: one of the eight jasaks of Khalkha with the nine whites tribute', note_zh='名义：喀尔喀八扎萨克之一，岁贡九白')
d.add_relation(ZAS, QING, 'merged_into', start=END_K, certainty='certain', source=QSG521 + ';' + BAWDEN,
               note_en='Tsevenjab fled to the Qing (1688); banners imposed at Dolon Nor (1691)', note_zh='策旺扎布投清（1688年）；多伦会盟编旗（1691年）')
M(ids(ZAS)[0], 300, 1640, W + ';' + QSG521, 0.15, 1640,
  'Estimate: the later Zasagt Khan aimag between the Khangai and the Altai (the modern Govi-Altai and Zavkhan aimags with parts of Khövsgöl and Uvs), '
  'without the Khotogoid (about 300 thousand km²). Population: estimate for the Right Wing. ' + NO_EST_K,
  '估计：后之扎萨克图汗部，杭爱山至阿尔泰山之地（今戈壁阿尔泰、扎布汗二省及库苏古尔、乌布苏之一部），和托辉特不计（约30万平方公里）。人口：右翼之估计。' + NO_EST_KZ)
M(ids(ZAS)[1], 300, 1670, W + ';' + QSG521, 0.1, 1670,
  'Estimate: the same pastures (about 300 thousand km²); population lower after many of its people went over to the Tüsheet khan (1662). ' + NO_EST_K,
  '估计：牧地如前（约30万平方公里）；1662年后部众多投土谢图汗，人口减少。' + NO_EST_KZ)
rate(ZAS, [dict(
    econ=C_('Herding economy of the western Khalkha.', '喀尔喀西部之游牧经济。'),
    mil=C_('Wars with the Oirat; withdrew before Hong Taiji (1638).', '与卫拉特相攻；皇太极亲征（1638年）即遁。'),
    cult=C_('Gelug Buddhism; no centre of its own of note.', '奉格鲁派；无著名宗教中心。'),
    tech=TECH_C,
    gov=C_('A khan over the Right Wing otog with a Khotogoid branch acting on its own.', '汗统右翼诸鄂托克，和托辉特一支自行其是。'),
    soc=C_('Khalkha noyans and herders.', '喀尔喀诺颜与牧民。')),
  dict(
    econ=C_('Herding economy, weakened by the loss of people.', '游牧经济，因属众流失而弱。'),
    mil=D_('Its khan killed in 1662 and again in 1687; could not recover its people.', '其汗于1662、1687年两度被杀；不能收回属众。'),
    cult=C_('Gelug Buddhism of the Khalkha.', '喀尔喀之格鲁派。'),
    tech=TECH_C,
    gov=D_('Succession broken by killings; relied on Qing and Dalai Lama mediation and Galdan.', '继承因仇杀中断；仰赖清与达赖调解及噶尔丹。'),
    soc=C_('Khalkha noyans and herders, many dispersed.', '喀尔喀诺颜与牧民，多流散。'))])
d.add_name(ZAS, 'alternative', 'Jasaghtu Khan', '札萨克图汗', start='1596', end=str(END_K), source=W, note_en='Other spellings: Zasagtu, Jasaktu',
           note_zh='又作札萨克图')
d.add_name(ZAS, 'alternative', 'Khalkha Right Wing', '喀尔喀右翼', start='1596', end=str(END_K), source=QSG521,
           note_en='The Right Wing of the Seven Khalkha, which the Zasagt khans led (Qing shi gao)', note_zh='喀尔喀七部之右翼，扎萨克图汗为其长（《清史稿》）')

# ================================================================== 3. Setsen Khan khanate, 1634/1627–1688/1691 (D2, D3)
se_start_en = ('From 1634 (S119 D3 a): "at first the Khalkha were subject to the Chahar" (Qing shi gao ch. 521); after Ligdan Khan died (1634) '
               'Sholoi, great-grandson of Geresenje\'s son Amin Durai, raised as khan by the Üjümchin, Sönid and other tribes that had fled to him, '
               'styled himself Mahasamadi Setsen Khan and called on Ligdan\'s widow and son to join him (zhwiki); in 1635 he wrote to Hong Taiji. '
               'Nominal start: 1627 (enwiki\'s reign list dates Sholoi\'s succession to his brother from 1627; enwiki\'s text "early 1630s"). ') \
    if SW['D3'] == 'a' else (
               'From 1627 (S119 D3 b): Sholoi, great-grandson of Geresenje\'s son Amin Durai, succeeded his brother Khar Zagal in 1627 and was the '
               'first to bear the title Setsen Khan (enwiki\'s reign list; its text gives "the early 1630s", the title from the Fifth Dalai Lama). The '
               'Qing shi gao says the Khalkha were at first subject to the Chahar, and zhwiki dates his khan title after Ligdan\'s death (1634). ')
se_start_zh = ('1634年起（S119 D3 a）：“初，喀尔喀服属于察哈尔”（《清史稿》卷五百二十一）；林丹汗卒（1634年）后，格哷森札之子阿敏都喇勒之曾孙硕垒为来附之乌珠穆沁、'
               '苏尼特等部所推，自称玛哈萨嘛谛车臣汗，并致书囊囊太后与额哲招其来投（中文维基）；1635年致书皇太极。名义起始：1627年（英文维基世系表作1627年硕垒继其兄；'
               '正文作“1630年代初”）。') if SW['D3'] == 'a' else (
               '1627年起（S119 D3 b）：阿敏都喇勒之曾孙硕垒1627年继其兄哈尔扎噶勒，为第一代车臣汗（英文维基世系表；正文作“1630年代初”，汗号受自五世达赖）。'
               '《清史稿》称喀尔喀初服属察哈尔，中文维基以其称汗在林丹汗卒（1634年）后。')
SET = newp('setsen', fields={'name_en': 'Setsen Khanate', 'name_zh': '车臣汗部', 'founder_en': 'Sholoi', 'founder_zh': '硕垒', 'enwiki': 'Sechen Khan'},
    spans=[{'start': START_SE, 'end': END_K, 'certainty': 'probable', 'source': SRC_K,
            'note_en': se_start_en +
                       'The khanate held the eastern Khalkha along the Kherlen. Passes V1–V3: Sholoi sold horses to the Ming against Hong Taiji\'s ban '
                       '(1636), drew the Sönid prince Tengis into revolt against the Qing and sent his son Bumba with 30,000 men to support him (1646), '
                       'and had his tribute refused in 1652 (Qing shi gao). His son Babu (1655–1683) was one of the eight jasaks (1655); Babu\'s son '
                       'Norob joined the Tüsheet khan in offering the Kangxi Emperor an honorific title (1687), which was declined. In 1688 Norob and his '
                       'eldest son Ilden Arabtan died, and the taiji Namjal brought the child khan Ömkhei and over 100,000 households to the Qing. ' +
                       END_EN + ' Labelled "Setsen Khanate" (enwiki "Sechen Khan"; Qing 車臣汗部). Evidence tier A (I4 v1.24): first contemporary '
                       'record 1635 (Sholoi\'s letter to Hong Taiji in the Qing records).',
            'note_zh': se_start_zh +
                       '其地为克鲁伦河一带之喀尔喀东部。合V1—V3：硕垒违皇太极之禁与明互市卖马（1636年），诱苏尼特腾机思叛清，遣子本巴率三万人往援（1646年），1652年罢贡'
                       '（《清史稿》）。其子巴布（1655—1683年）为八扎萨克之一（1655年）；巴布之子诺尔布与土谢图汗同上康熙帝尊号（1687年），不受。1688年诺尔布及长子伊勒登阿喇布坦'
                       '相继卒，台吉纳木扎勒携幼汗乌默客及十万余户内附。' + END_ZH +
                       '标作“车臣汗部”（英文维基 Sechen Khan；清称车臣汗部）。证据等级A（I4 v1.24）：最早同时代记载为1635年（硕垒致皇太极书，见清代档案）。'}],
    phases=[P(START_SE, END_K, 'Setsen khans of the eastern Khalkha', '喀尔喀东部之车臣汗',
              f'From Sholoi\'s khanship ({START_SE}): the eastern Khalkha on the Kherlen, the Tengis affair (1646) and the tribute relations with the Qing, '
              'until ' + ('Galdan\'s invasion (1688).' if SW['D2'] == 'a' else 'the Dolon Nor assembly (1691).'),
              f'自硕垒称汗（{START_SE}年）起：克鲁伦河一带之喀尔喀东部，腾机思事件（1646年）与对清朝贡，至' +
              ('噶尔丹入侵（1688年）。' if SW['D2'] == 'a' else '多伦会盟（1691年）。'))],
    src=SRC_K, reason=f'Setsen Khanate {START_SE}–{END_K}, Khalkha khanate (screening C153; S119 D2 {SW["D2"]}, D3 {SW["D3"]})')
add(SET, 'Sholoi', '硕垒', START_SE, 1655, src=W + ';' + QSG521, alt_en='Mahasamadi Setsen Khan; Gegeen Setsen Khan', alt_zh='玛哈萨嘛谛车臣汗',
    nen='Son of Mörö Buima (1577–1655); the first to bear the title Setsen Khan (enwiki list: from 1627; zhwiki: after Ligdan\'s death)',
    nzh='谟啰贝玛之子（1577—1655年）；始号车臣汗（英文维基表作1627年起；中文维基作林丹汗卒后）')
add(SET, 'Babu', '巴布', 1655, 1683, src=W + ';' + QSG521, nen='Fifth son of Sholoi; one of the eight jasaks (1655)', nzh='硕垒第五子；八扎萨克之一（1655年）')
add(SET, 'Norob', '诺尔布', 1683, 1688, src=W + ';' + QSG521, nen='Son of Babu; died in 1688 (Qing shi gao)', nzh='巴布之子；1688年卒（《清史稿》）')
add(SET, 'Ilden Arabtan', '伊勒登阿喇布坦', 1688, 1688, cert='disputed', src=W + ';' + QSG521,
    nen='Eldest son of Norob; died soon after his father (Qing shi gao; enwiki 1688–1690)', nzh='诺尔布长子；随父卒（《清史稿》；英文维基作1688—1690年）')
add(SET, 'Ömkhei', '乌默客', 1688, END_K, src=W + ';' + QSG521, nen='Grandson of Norob, a child; brought to the Qing by the taiji Namjal (1688) and kept the '
    'khan title at Dolon Nor (1691)', nzh='诺尔布之孙，年幼；1688年台吉纳木扎勒携之内附，1691年多伦会盟保留汗号')
mongol_attrs(SET, START_SE, END_K, 'Gelug Buddhism, as among all the Khalkha', '喀尔喀皆奉格鲁派')
d.add_relation(SET, QING, 'vassal_of', start=1655, end=END_K, certainty='probable', source=QSG521,
               note_en='Nominal: one of the eight jasaks of Khalkha with the nine whites tribute', note_zh='名义：喀尔喀八扎萨克之一，岁贡九白')
d.add_relation(SET, QING, 'merged_into', start=END_K, certainty='certain', source=QSG521 + ';' + BAWDEN,
               note_en='Ömkhei and his people came over to the Qing (1688); banners imposed at Dolon Nor (1691)', note_zh='乌默客率众内附（1688年）；多伦会盟编旗（1691年）')
M(ids(SET)[0], 400, 1660, W + ';' + QSG521, 0.35, 1688,
  'Estimate: the later Setsen Khan aimag along the Kherlen (the modern Dornod, Khentii, Sükhbaatar, Govisümber and most of Dornogovi; about 400 '
  'thousand km²). Population: the Qing shi gao counts over 100,000 households arriving with Ömkhei in 1688, which may include other groups; '
  'estimate. ' + NO_EST_K,
  '估计：后之车臣汗部，克鲁伦河一带（今东方、肯特、苏赫巴托尔、戈壁苏木贝尔诸省及东戈壁大部；约40万平方公里）。人口：《清史稿》记1688年随乌默客来归者十万余户，'
  '或含他部；估计。' + NO_EST_KZ)
rate(SET, [dict(
    econ=C_('Herding economy; horse trade with the Ming and tribute to the Qing.', '游牧经济；与明互市卖马，贡清。'),
    mil=C_('Sent 30,000 men for Tengis (1646) and was beaten by the Qing.', '遣三万人援腾机思（1646年），为清军所败。'),
    cult=C_('Gelug Buddhism of the Khalkha.', '喀尔喀之格鲁派。'),
    tech=TECH_C,
    gov=C_('A khan over the eastern otog and the tribes that fled the Chahar collapse.', '汗统东部诸鄂托克及察哈尔溃散后来附诸部。'),
    soc=C_('Khalkha noyans and herders with Chahar refugees.', '喀尔喀诺颜、牧民及察哈尔流民。'))])
d.add_name(SET, 'alternative', 'Sechen Khan', '车臣汗', start=str(START_SE), end=str(END_K), source=W, note_en='enwiki title (the khans\' title)',
           note_zh='英文维基条目名（汗号）')

# ------------------------------------------------------------------ shared Khalkha events
KHO = None
if SW['D4'] == 'a':
    SRC_H = W + ';' + QSG521
    KHO = newp('khotogoid', fields={'name_en': 'Altan Khanate', 'name_zh': '阿拉坦汗部', 'qualifier_en': 'Khotogoid', 'qualifier_zh': '和托辉特',
                                    'founder_en': 'Sholoi Ubashi Khong Tayiji', 'founder_zh': '硕垒乌巴什', 'enwiki': 'Altan Khan of the Khalkha'},
        spans=[{'start': 1609, 'end': 1682, 'start_precision': 'circa', 'end_precision': '', 'certainty': 'probable', 'source': SRC_H,
                'note_en': 'From c. 1609 (S119 D4 a): Sholoi Ubashi Khong Tayiji, a grandson of the Zasagt line\'s founder Ashikhai, occupied the former '
                           'Oirat heartland around Lake Uvs and the Kirgis Nor (enwiki, after Grousset: "about 1609"; zhwiki: set over the Oirat by '
                           'Laikhur after his victory of 1606) and took the name Altan Khan, by which the Russians knew his successors; Mongol chronicles '
                           'call them khong tayiji. Nominally under the Zasagt khan but in fact independent (zhwiki), passing I5 V1–V3: they ruled the '
                           'Uriankhai of the Tannu range, drove the Oirat west (1620, 1623), lost Sholoi to them (1623), received and sent Russian '
                           'embassies from 1616, took part in the Mongol–Oirat Code (1640), and Ombo Erdeni was made one of the eight jasaks beside the '
                           'Zasagt khan (1655). Erinchin Lobsang killed the Zasagt khan Wangshug (1662), was driven north by the Tüsheet khan, regained '
                           'his lands with Dzungar and Qing help, and was captured by the Zasagt khan in 1682 (enwiki). Ends 1682: Erinchin\'s capture, '
                           'after which the Khotogoid came under the Zasagt khan and the Dzungars (nominal end 1691: Erinchin "disappeared from the '
                           'records"; the Khotogoid became a banner of the Zasagt aimag). Labelled "Altan Khanate (Khotogoid)" (enwiki "Altan Khan of '
                           'the Khalkha"; zhwiki 阿拉坦汗王朝, 和托辉特部). Evidence tier A (I4 v1.24): first contemporary record 1616 (the Russian '
                           'embassy reports).',
                'note_zh': '约1609年起（S119 D4 a）：扎萨克图一系始祖阿什海之孙硕垒乌巴什珲台吉据乌布苏湖、吉尔吉斯湖一带瓦剌故地（英文维基据格鲁塞作“约1609年”；中文维基：'
                           '1606年赉瑚尔战胜后使之管理卫拉特），号阿拉坦汗，俄国人以此称其后嗣；蒙古史书称之为珲台吉。名义上隶扎萨克图汗，实际独立（中文维基），合I5 V1—V3：'
                           '辖唐努山之乌梁海，逐卫拉特西去（1620、1623年），硕垒于1623年为卫拉特所杀，1616年起与俄国互遣使节，与盟《蒙古—卫拉特法典》（1640年），1655年'
                           '俄木布额尔德尼与扎萨克图汗同为八扎萨克之一。额璘沁罗卜藏杀扎萨克图汗旺舒克（1662年），为土谢图汗所逐北走，借准噶尔与清之助复其地，1682年为扎萨克图汗所擒'
                           '（英文维基）。1682年而止：额璘沁被擒，和托辉特归扎萨克图汗与准噶尔（名义终止1691年：额璘沁“自记载中消失”；和托辉特后为扎萨克图汗部之一旗）。'
                           '标作“阿拉坦汗部（和托辉特）”（英文维基 Altan Khan of the Khalkha；中文维基 阿拉坦汗王朝、和托辉特部）。证据等级A（I4 v1.24）：最早同时代记载为1616年（俄国使节报告）。'}],
        phases=[P(1609, 1682, 'Altan Khans of the Khotogoid', '和托辉特之阿拉坦汗',
                  'From Sholoi Ubashi\'s occupation of the Uvs country (c. 1609): the wars with the Oirat, the Russian embassies and the Uriankhai, until '
                  'Erinchin Lobsang\'s capture (1682).', '自硕垒乌巴什据乌布苏一带（约1609年）起：与卫拉特相攻，与俄通使，辖乌梁海，至额璘沁罗卜藏被擒（1682年）。')],
        src=SRC_H, reason='Altan Khanate (Khotogoid) c. 1609–1682 (noticed with C153; S119 D4 a)', codes='MNG;RUS')
    add(KHO, 'Sholoi Ubashi Khong Tayiji', '硕垒乌巴什', 1609, 1623, sp='circa', title='title.khong_tayiji', src=SRC_H, alt_en='Altan Khan',
        alt_zh='阿拉坦汗', nen='Grandson of Ashikhai; killed by the Oirat warrior Sain Serdenggi in 1623', nzh='阿什海之孙；1623年为卫拉特勇士赛因色尔滕吉所杀')
    add(KHO, 'Ombo Erdeni', '俄木布额尔德尼', 1623, 1652, title='title.khong_tayiji', src=SRC_H, alt_en='Badma Erdeni Khong Tayiji; Altan Khan',
        alt_zh='阿拉坦汗', nen='Son of Sholoi Ubashi; beaten by Güshi Khan and Khara Khula (1630); one of the eight jasaks (1655, Qing shi gao); died or '
        'abdicated 1652 (zhwiki; enwiki gives his son\'s accession as 1652 or c. 1658)', nzh='硕垒乌巴什之子；1630年为固始汗、哈剌忽剌所败；1652年卒或让位（中文维基）')
    add(KHO, 'Erinchin Lobsang Tayiji', '额璘沁罗卜藏', 1652, 1682, title='title.khong_tayiji', cert='disputed', src=SRC_H, alt_en='Lobsang Taiji; Altan Khan',
        alt_zh='罗卜藏台吉；阿拉坦汗', nen='Son of Ombo Erdeni; killed the Zasagt khan Wangshug (1662); captured by the Zasagt khan (1682)',
        nzh='俄木布额尔德尼之子；杀扎萨克图汗旺舒克（1662年）；1682年为扎萨克图汗所擒')
    mongol_attrs(KHO, 1609, 1682, 'Gelug Buddhism, as among all the Khalkha', '喀尔喀皆奉格鲁派',
                 gov_en='A Chinggisid khong tayiji over the Khotogoid and the Uriankhai', gov_zh='黄金家族之珲台吉统和托辉特及乌梁海')
    d.add_relation(KHO, ZAS, 'vassal_of', start=1609, end=1682, certainty='probable', source=W,
                   note_en='Nominal: a branch of the Zasagt house, "nominally under the Zasagt khan but in fact independent" (zhwiki)',
                   note_zh='名义：扎萨克图汗一支，“名义上隶属于札萨克图汗部，实际上为一独立部落”（中文维基）')
    d.add_relation(KHO, ZAS, 'merged_into', start=1682, certainty='probable', source=W, note_en='Erinchin Lobsang captured by the Zasagt khan',
                   note_zh='额璘沁罗卜藏为扎萨克图汗所擒')
    ev('Oirat war of 1623', '1623年卫拉特之战', 'evt.war', 1623, 1623, [(KHO, 'affected'), ('P00689', 'party')],
       'The Four Oirat combined against the Altan Khan; Sholoi Ubashi was killed and the Oirat began to regain the western steppe.',
       '四卫拉特合兵反击阿拉坦汗，硕垒乌巴什被杀，卫拉特渐复西部草原。')
    ev('Capture of Erinchin Lobsang', '额璘沁罗卜藏被擒', 'evt.war', 1682, 1682, [(KHO, 'affected', 'end'), (ZAS, 'party')],
       'The Zasagt khan captured the last Altan Khan of the Khotogoid, who disappears from the records by 1691.', '扎萨克图汗擒和托辉特末代阿拉坦汗，其人至1691年自记载中消失。', src=W)
    M(ids(KHO)[0], 250, 1640, W, 0.05, 1640,
      'Estimate: the Uvs basin and the Kirgis Nor with the Uriankhai of the Tannu range (parts of the modern Uvs and Khövsgöl aimags and of Tuva; '
      'about 250 thousand km²). Population: estimate. No independent source could be read for the extent (§10 S4). ' + NO_EST_K,
      '估计：乌布苏盆地、吉尔吉斯湖及唐努山乌梁海（今乌布苏、库苏古尔之一部及图瓦之一部；约25万平方公里）。人口：估计。' + NO_EST_KZ)
    rate(KHO, [dict(
        econ=C_('Herding economy with tribute from the Uriankhai and trade with Russia.', '游牧经济，兼收乌梁海贡赋并与俄贸易。'),
        mil=C_('Drove the Oirat west (1620, 1623) and lost to them (1630).', '逐卫拉特西去（1620、1623年），后为其所败（1630年）。'),
        cult=C_('Gelug Buddhism of the Khalkha.', '喀尔喀之格鲁派。'),
        tech=TECH_C,
        gov=C_('A khong tayiji with his own envoys to Moscow.', '珲台吉自遣使于莫斯科。'),
        soc=C_('Khotogoid nobles over herders and Uriankhai hunters.', '和托辉特贵族统牧民与乌梁海猎民。'))])
    d.add_name(KHO, 'alternative', 'Khotogoid', '和托辉特', start='1609', end='1682', source=W, note_en='The people and their division', note_zh='部名')
    d.add_name(KHO, 'alternative', 'Altyn Khan', '阿勒坦汗', start='1609', end='1682', source=W, note_en='The Russian sources\' name for its rulers',
               note_zh='俄国文献对其君主之称')

for pid in [TUS, ZAS, SET, KHO]:
    if pid:
        d.link_event('E00672', pid, role='party', source=W, note_en='Party to the code agreed by the Khalkha and Oirat princes (1640)',
                     note_zh='喀尔喀与卫拉特诸王公共立法典（1640年）')
ev('Tengis affair', '腾机思事件', 'evt.war', 1646, 1646, [(TUS, 'party'), (SET, 'party'), (QING, 'party')],
   'The Sönid prince Tengis fled the Qing to the Khalkha; Prince Dodo pursued him, and the Tüsheet and Setsen khans sent 20,000 and 30,000 men to his '
   'aid and were beaten.', '苏尼特部长腾机思叛清奔喀尔喀，豫亲王多铎追剿，土谢图汗、车臣汗分遣二万、三万人往援，皆败。', src=W + ';' + QSG521)
ev('Eight jasaks of Khalkha', '喀尔喀八扎萨克', 'evt.treaty', 1655, 1655,
   [(TUS, 'party', 'phase'), (SET, 'party'), (ZAS, 'party'), (KHO, 'party') if KHO else (None,), (QING, 'party')],
   'After an oath at the Imperial Clan Court, the Qing named eight jasaks of Khalkha, the three khans among them, who sent sons to court and the nine '
   'whites tribute.', '盟于宗人府后，清设喀尔喀八扎萨克，三汗皆在其列，遣子弟入朝，贡九白。', src=QSG521)
ev('Killing of the Zasagt khan Wangshug', '额璘沁袭杀旺舒克', 'evt.assassination', 1662, 1662,
   [(ZAS, 'affected', 'phase'), (KHO, 'party') if KHO else (None,), (TUS, 'party')],
   'Erinchin Lobsang, the Khotogoid Altan Khan, killed the Zasagt khan; the Tüsheet khan drove him out and took in many of the Zasagt people.',
   '和托辉特额璘沁罗卜藏袭杀扎萨克图汗旺舒克；土谢图汗逐之，收扎萨克图部众甚多。', src=W + ';' + QSG521)
ev('Galdan\'s invasion of Khalkha', '噶尔丹侵喀尔喀', 'evt.invasion', 1688, 1688,
   [(TUS, 'affected', 'end' if SW['D2'] == 'a' else ''), (ZAS, 'affected', 'end' if SW['D2'] == 'a' else ''),
    (SET, 'affected', 'end' if SW['D2'] == 'a' else ''), (DZUNGAR, 'party')],
   'Galdan Boshugtu Khan invaded with 30,000 men, beat Chakhundorj and sacked Erdene Zuu; the khans and the Jebtsundamba Khutugtu fled to the Qing.',
   '噶尔丹博硕克图汗率三万人入侵，败察珲多尔济，掠额尔德尼召；诸汗与哲布尊丹巴投清。', src=W + ';' + QSG521)
if SW['D2'] == 'b':
    for pid in (TUS, ZAS, SET):
        d.link_event('E00695', pid, role='party', marks='end', source=QSG521 + ';' + BAWDEN, note_en='The khans did homage and their people were made into banners',
                     note_zh='诸汗朝见，部众编旗')

# ================================================================== 5. Second East Turkestan Republic (D5)
ETR_EN = ('The Ili rising began in Gongha (Nilka) county (October 1944) and in Ghulja (7 November 1944), and the East Turkestan Republic was proclaimed '
          'there on 12 November 1944 under Elihan Töre, holding the Ili, Tarbagatai and Altai districts; it advanced to the Manas river (September '
          '1945). It was organised from the Soviet consulate at Ghulja, armed from the Soviet Union and commanded by Soviet officers (Aleksandrov, '
          'Polinov, a Russian vice-president; Soviet regular troops took the Airambek airfield); when the Sino-Soviet treaty of August 1945 turned '
          'Moscow to mediation, the ETR negotiated with Zhang Zhizhong, the Soviets abducted Elihan Töre to Tashkent (June 1946), and on 27 June 1946 '
          'the provisional government was dissolved into the Ili district council of a Xinjiang coalition government. After the coalition broke '
          '(1947) the Three Districts were again ruled from Ghulja "in all but name" as the ETR until they joined the PRC (1949). Forbes: the rising '
          'was "manifestly Soviet-orientated, and almost certainly Soviet-instigated", with a "high degree of political control exercised by the '
          'Soviet Union over the Kulja regime" (pp. 193, 233); enwiki\'s infobox calls it a Soviet satellite state.')
ETR_ZH = ('1944年10月巩哈（尼勒克）县、11月7日伊宁相继起事，11月12日于伊宁宣布成立东突厥斯坦共和国，艾力汗·吐烈为主席，据伊犁、塔城、阿山三区，1945年9月进至玛纳斯河。'
          '其组织出自苏联驻伊宁领事馆，军械来自苏联，由苏联军官指挥（亚历山德罗夫、波利诺夫，副主席一人为俄人；苏军正规部队攻下艾林巴克机场）；1945年8月中苏条约后苏联转而斡旋，'
          '东突与张治中谈判，1946年6月苏联将艾力汗·吐烈劫往塔什干，6月27日临时政府改组为新疆联合政府下之伊犁专区参议会。联合政府破裂（1947年）后，三区复由伊宁统治，'
          '“除名称外”即东突政权，至1949年并入中华人民共和国。福布斯：起事“显然亲苏，几可确定为苏联所策动”，“苏联对伊宁政权行使高度政治控制”（第193、233页）；英文维基信息框称之为苏联卫星国。')
SRC_E = W + ';' + FORBES
SRC_EB = SRC_E + ';' + WEI + ';' + KAMALOV
if SW['D5'] == 'a':
    X(name_en='Second East Turkestan Republic (Three Districts)', name_zh='东突厥斯坦共和国（三区）', start=1944, end=1949, outcome='i2_t3',
      related_polity_id=ROC, source=SRC_E + ';' + CLIO,
      reason_en='Screening C169, S119 D5 a. ' + ETR_EN + ' A state made by a patron that failed I2 T3 on its own: the patron armed and commanded its '
                'forces, set its course, and removed its president by fiat (as Mengjiang, X0180). Its territory counts to nobody (§7b). Cliopatria '
                '"East Turkestan Republic" 1945–1949 (274 thousand km²).',
      reason_zh='筛选C169，S119 D5 a。' + ETR_ZH + '扶植国家，自身不合I2 T3：保护国武装并指挥其军队，左右其方针，并以命令撤换其主席（同蒙疆X0180）。其领土不计入任何政权（§7b）。'
                'Cliopatria“East Turkestan Republic”1945—1949年（27.4万平方公里）。')
else:
    ETR = newp('etr', fields={'name_en': 'East Turkestan Republic', 'name_zh': '东突厥斯坦共和国', 'qualifier_en': 'Ghulja', 'qualifier_zh': '伊宁',
                              'founder_en': 'Elihan Töre', 'founder_zh': '艾力汗·吐烈', 'enwiki': 'Second East Turkestan Republic'},
        spans=[{'start': 1944, 'end': 1946, 'certainty': 'disputed', 'source': SRC_EB,
                'note_en': 'From 1944 (S119 D5 b). ' + ETR_EN + ' Counted here as a state by its own provisional government, National Army and three '
                           'districts, Soviet aid having ceased after August 1945 (enwiki); the Soviet direction is disputed rather than proven as '
                           'installation of its rulers (I2 T3). The historiography is divided (Kamalov 2010; Wei 2021): Benson (1990) reads the rising as '
                           'Turkic Muslim nationalism with only "tacit" Soviet support, Wang (1999) and Taiwanese works as a Soviet puppet regime, and '
                           'Wei finds both local and geopolitical causes; decided as a polity by Xuhui (S119 D5 b, 2026-11-11). Ends 1946: the provisional government dissolved itself into the Ili district council '
                           '(27 June 1946). The Three Districts of 1947–1949 were not proclaimed a state (recorded separately). Labelled "East '
                           'Turkestan Republic (Ghulja)"; often called the Second East Turkestan Republic. Evidence tier A.',
                'note_zh': '自1944年起（S119 D5 b）。' + ETR_ZH + '此处以其自有临时政府、民族军与三区计为国家；1945年8月后苏联援助停止（英文维基）；苏联之主导有争议，未能证明为'
                           '安置其统治者（I2 T3）。史学分歧（卡马洛夫2010；魏2021）：本森（1990）视起事为突厥穆斯林民族主义，苏联仅“默许支持”；王大刚（1999）与台湾著作视之为苏联傀儡政权；'
                           '魏兼重地方与地缘因素；经Xuhui决定立为政权（S119 D5 b，2026年11月11日）。1946年而止：临时政府改组为伊犁专区参议会（1946年6月27日）。1947—1949年之三区未宣布为国家（另行记录）。标作“东突厥斯坦共和国'
                           '（伊宁）”，常称第二东突厥斯坦共和国。证据等级A。'}],
        phases=[P(1944, 1946, 'Provisional government at Ghulja', '伊宁临时政府时期',
                  'Short phase: the whole polity, from the proclamation at Ghulja (1944) to the dissolution of the provisional government (1946).',
                  '短阶段：即整个政权，自伊宁宣布成立（1944年）至临时政府解散（1946年）。')],
        src=SRC_E, reason='East Turkestan Republic (Ghulja) 1944–1946 (screening C169; S119 D5 b)', codes='CHN')
    add(ETR, 'Elihan Töre', '艾力汗·吐烈', 1944, 1946, role='head_of_state', title='title.chairman_of_the_provisional_government', src=SRC_E,
        alt_en='Ali Khan Tore', alt_zh='伊力汗·吐烈', nen='An Uzbek scholar from Tokmok; chairman from 12 November 1944; abducted to the USSR on 16 June 1946',
        nzh='托克马克之乌兹别克学者；1944年11月12日任主席；1946年6月16日被劫往苏联')
    add(ETR, 'Hakim Beg Khoja', '阿奇木伯克·霍加', 1946, 1946, role='head_of_state', title='title.chairman_of_the_provisional_government', acting='true',
        src=W, nen='Vice-chairman, acting after Elihan Töre\'s removal until the dissolution (June 1946)', nzh='副主席，艾力汗·吐烈被劫后代理至解散（1946年6月）')
    attr(ETR, 'ethnic_group', 'eth.uyghur', 'ruling', 1944, 1946, src=W, nen='A slight Uyghur majority in the government, with Kazakh, Uzbek and Russian members',
         nzh='政府中维吾尔人略多，另有哈萨克、乌兹别克、俄罗斯人')
    attr(ETR, 'ethnic_group', 'eth.kazakh', 'majority', 1944, 1946, primary='false', src=W, nen='Over half of the population was Kazakh (enwiki)',
         nzh='人口过半为哈萨克人（英文维基）')
    attr(ETR, 'language', 'lang.uyghur', 'official', 1944, 1946, src=W, nen='Uyghur named the official language in the 1944 precepts (struck out in 1945)',
         nzh='1944年施政纲领定维吾尔语为官方语言（1945年删去）')
    attr(ETR, 'religion', 'rel.sunni_islam', 'official', 1944, 1946, cert='probable', src=W,
         nen='The 1945 precepts promised "special support" to Islam with freedom for other religions', nzh='1945年施政纲领许以伊斯兰教“特别支持”，兼许他教自由')
    attr(ETR, 'government_type', 'gov.provisional', '', 1944, 1946, src=W, nen='An interim government pending a settlement', nzh='待定局之临时政府')
    attr(ETR, 'capital', 'place.ghulja', 'seat', 1944, 1946, src=W, nen='Ghulja (Yining)', nzh='伊宁')
    d.add_relation(ETR, ROC, 'split_from', start=1944, certainty='certain', source=SRC_E, note_en='The Ili rising (1944)', note_zh='伊宁事变（1944年）')
    d.add_relation(ETR, ROC, 'merged_into', start=1946, certainty='certain', source=SRC_E,
                   note_en='Dissolved into the Ili district council of the Xinjiang coalition government', note_zh='改组为新疆联合政府下之伊犁专区参议会')
    ev('Ili Rebellion', '伊宁事变', 'evt.revolt', 1944, 1946, [(ETR, 'party', 'start'), (ROC, 'party')],
       'Soviet-backed Turkic rebels took Ghulja and the three northern districts of Xinjiang and pushed the Chinese armies back to the Manas river.',
       '苏联支持之突厥语诸族起事者取伊宁及新疆北部三区，逼中国军队退至玛纳斯河。', src=SRC_E)
    ev('Formation of the Xinjiang coalition government', '新疆省联合政府成立', 'evt.treaty', 1946, 1946, [(ETR, 'party', 'end'), (ROC, 'party')],
       'Under the peace terms of January and June 1946 the ETR\'s provisional government became the Ili district council and its leaders joined the '
       'provincial government under Zhang Zhizhong (1 July 1946).', '依1946年1月及6月之和平条款，东突临时政府改为伊犁专区参议会，其领导人加入张治中之省政府（1946年7月1日）。', src=SRC_E)
    M(ids(ETR)[0], 273.8, 1945, CLIO, 0.7, 1944,
      'Cliopatria "East Turkestan Republic" (1945): 273.8 thousand km² (gis). Population: the 1944 estimate of 705,168 cited by enwiki.',
      'Cliopatria“East Turkestan Republic”（1945年）：27.38万平方公里（gis）。人口：英文维基所引1944年估计705,168人。',
      psrc=W, amethod='gis', acert='probable', pcert='probable', pmethod='census')
    rate(ETR, [dict(
        econ=D_('War economy of three pastoral districts dependent on Soviet supply.', '依赖苏联供给之三区游牧战时经济。'),
        mil=B_('Destroyed the Chinese garrisons of three districts and advanced to the Manas river.', '歼灭三区中国守军，进至玛纳斯河。'),
        cult=C_('Uyghur and Kazakh press and schools; no lasting works.', '维吾尔、哈萨克文报刊与学校；无传世之作。'),
        tech=C_('The ordinary technology of its region, with Soviet arms.', '其地通行之技术，兼苏联军械。'),
        gov=D_('Soviet advisers directed policy; its president was abducted by the patron (1946).', '苏联顾问左右政策；其主席为保护国所劫（1946年）。'),
        soc=D_('Massacres and expulsion of Han civilians (1944–1945).', '屠杀与驱逐汉族平民（1944—1945年）。'))])
    d.add_name(ETR, 'alternative', 'Second East Turkestan Republic', '第二东突厥斯坦共和国', start='1944', end='1946', source=W, note_en='enwiki title',
               note_zh='英文维基条目名')
    d.set_crosswalk(ETR, 'East Turkestan Republic', relation='same', wikidata='Q10988528', source=CLIO,
                    note_en='Cliopatria 1945–1949 includes the Three Districts after the dissolution', note_zh='Cliopatria 1945—1949年，含解散后之三区')
    d.add_flag(ETR, start=1944, end=1946, commons_file='Flag of the East Turkestan Republic (Seypidin).png', evidence='attested', certainty='probable',
               name_en='Flag of the East Turkestan Republic', name_zh='东突厥斯坦共和国旗', source=W + ';' + FOTW,
               note_en='A green flag with a star and crescent, described by Seypidin Azizi at Ghulja after the founding (enwiki "Flag of East Turkestan"); '
                       'National Army banners with star and crescent were presented in April 1945 (zhwiki). Other flags are reported by former officials.',
               note_zh='绿底星月旗，赛福鼎·艾则孜记其建国次日于伊宁所见（英文维基“东突厥斯坦旗帜”）；1945年4月授民族军星月军旗（中文维基）。另有前官员所述他旗。')
    X(name_en='Three Districts (after the ETR)', name_zh='三区（东突解散后）', start=1946, end=1949, outcome='i3', related_polity_id=ROC, source=SRC_E,
      reason_en='S119 D5 b. After the provisional government was dissolved (June 1946) the Ili, Tarbagatai and Altai districts were a part of the '
                'Xinjiang coalition government and, after it broke (1947), were ruled from Ghulja again (Forbes: the ETR "re-established in all but '
                'name"), but no state was proclaimed; they joined the PRC in 1949. Not a proclaimed state (I3).',
      reason_zh='S119 D5 b。临时政府解散（1946年6月）后伊犁、塔城、阿山三区为新疆联合政府之一部，联合政府破裂（1947年）后复由伊宁统治（福布斯：“除名称外”东突复建），'
                '但未宣布建国；1949年并入中华人民共和国。非宣布之国家（I3）。')

# ================================================================== 6. Records
if SW['D4'] == 'b':
    X(name_en='Altan Khans of the Khotogoid', name_zh='和托辉特阿拉坦汗', start=1609, end=1682, start_precision='circa', outcome='i5_v3',
      related_polity_id=ZAS, source=W + ';' + QSG521,
      reason_en='S119 D4 b. The Khotogoid khong tayiji Sholoi Ubashi (c. 1609–1623), Ombo Erdeni (1623–1652) and Erinchin Lobsang (1652–1682) ruled the '
                'Uvs country and the Uriankhai as a branch of the Zasagt house; Mongol chronicles give them no khan title, and they are recorded as part '
                'of the Zasagt khanate (zhwiki: nominally under it), although they made their own wars and Russian embassies.',
      reason_zh='S119 D4 b。和托辉特珲台吉硕垒乌巴什（约1609—1623年）、俄木布额尔德尼（1623—1652年）、额璘沁罗卜藏（1652—1682年）以扎萨克图汗之一支统乌布苏一带及乌梁海；'
                '蒙古史书不称其为汗，此处记为扎萨克图汗部之一部（中文维基：名义上隶属之），虽其自行征战并与俄通使。')
X(name_en='Tsogtu Khong Tayiji in Kokonor', name_zh='绰克图台吉据青海', start=1634, end=1637, outcome='defer', related_polity_id=TUS, source=W,
  reason_en='Noticed (S119). Tsogtu Khong Tayiji, a Khalkha prince of the Left Wing and ally of Ligdan Khan, moved to Kokonor after 1624, held it from '
            'about 1634, sent his son Arslan against the Gelug in Tibet and was killed by Güshi Khan at Ulaan Khoshuu (early 1637; E00651). A '
            'possible regime under the S114 D4 rule (own army and territory, no title of state); to be tested with an independent source when the '
            'Kokonor and Khoshut material is next opened. No independent source could be read in this session (§10 S4).',
  reason_zh='附带发现（S119）。喀尔喀左翼诺颜绰克图台吉为林丹汗之盟友，1624年后移牧青海，约1634年起据之，遣子阿尔斯兰攻藏地格鲁派，1637年初为固始汗败杀于乌兰和硕（E00651）。'
            '或可依S114 D4规则立为政权（自有军队与领土，无国号）；待再开青海、和硕特资料时以独立来源检验。本次未能读到独立来源（§10 S4）。')

d.save()
print('S119 new polities:', NEW, 'switches:', SW)
