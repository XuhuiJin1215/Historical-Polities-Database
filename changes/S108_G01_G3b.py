"""S108 — S3-G01-G3b: East Asia gap-filling 617–907 (second part): Xueyantuo, Huang Chao's Qi, the Yaonian Khitan, Kabhanda,
and the remaining era-name regimes of the Tang (exclusions).
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S108-G01-G3b.md. Template: changes/S107_G01_G3a.py.

G3b was split again by size (S88): the autonomous circuits (Hebei's three, Pinglu, Huaixi with Li Xilie's Chu, Qin Zongquan,
Dong Chang, Dingnan before 982, Zhao before 910, Xuanwu before Later Liang) need a rule decision first (report §3, D5) and about a
hundred ruler rows; they go to G3c, which applies the rule Xuhui chooses here. Nothing in this script touches them.

New polities (default switches): Xueyantuo (628–646), Qi (Huang Chao, 881–884), Khitan (Yaonian, 730–907), Kabhanda (c. 436–c. 730).

Switches (recommendation first; see the report for the tests):
  D1 Qi (Huang Chao) ends: 'a' 884 (death at Langhu Valley; the court and the Bajing camp at Chenzhou survived the loss of
     Chang'an, with Qin Zongquan's Caizhou as a vassal) | 'b' 883 (loss of Chang'an; afterwards a roving army).
  D2 The Yaonian Khitan confederation (730–907): 'a' a polity of its own (I1/I5: an elected khagan, a military chief, own wars;
     Uyghur and Tang overlordship nominal), distinct from the Liao by historiography (R2 v1.11) | 'b' not a polity (non_polity).
  D3 Kabhanda (Tashkurgan): 'a' add c. 436–c. 730 (tier A; one long phase) | 'b' keep deferred (X0068).
  D4 Li Jinzhong's Khitan khaganate (696–697): 'a' i3 (five months as khagan, then a war without a proclaimed ruler) | 'b' defer.

Run from the repo root:  python changes/S108_G01_G3b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S108_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4')}
d = Data('.', session='S108')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
TANG, ETURK, STURK, UYG, LIAO = 'P00266', 'P00263', 'P00294', 'P00308', 'P00390'
J199, J200, X219, X221, L54, LS63, WS102 = ('jiutangshu199b_ws', 'jiutangshu200b_ws', 'xintangshu219_ws', 'xintangshu221a_ws', 'liangshu54_ws',
                                             'liaoshi63_ws', 'weishu102_ws')

WS_NOTE = 'Read in full in the built-in browser on 2026-11-10 (the web fetch tool cannot reach zh.wikisource)'
for args in [
        (J199, 'Liu Xu et al., Jiu Tangshu (旧唐书), ch. 199b, Northern Di (北狄: 铁勒, 契丹, 奚, 室韦, 靺鞨, 霫), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/舊唐書/卷199下', '2026-11-10', WS_NOTE),
        (J200, 'Liu Xu et al., Jiu Tangshu (旧唐书), ch. 200b, biographies of Zhu Ci, Huang Chao and Qin Zongquan (朱泚、黄巢、秦宗权), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/舊唐書/卷200下', '2026-11-10', WS_NOTE),
        (X219, 'Ouyang Xiu et al., Xin Tangshu (新唐书), ch. 219, Northern Di (北狄: 契丹, 奚 …), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/新唐書/卷219', '2026-11-10', WS_NOTE),
        (X221, 'Ouyang Xiu et al., Xin Tangshu (新唐书), ch. 221a, Western Regions (西域上: 喝盘陀, 于阗 …), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/新唐書/卷221上', '2026-11-10', WS_NOTE),
        (L54, 'Yao Silian, Liang shu (梁书), ch. 54, Various Barbarians (诸夷: 渴盘陁国 …), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/梁書/卷54', '2026-11-10', WS_NOTE),
        (LS63, 'Toqto\'a et al., Liao shi (辽史), ch. 63, Genealogical table (世表), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/遼史/卷63', '2026-11-10', WS_NOTE)]:
    d.add_source(*args)

# ------------------------------------------------------------------ vocabulary: places
PLACES = [
    dict(id='place.tola_xueyantuo', en='Tola court (Xueyantuo)', zh='独逻河牙帐（薛延陀）', modern_en='Tuul River', modern_zh='土拉河', country='MNG',
         note_en='The Xueyantuo court "north of Mount Duweijian, south of the Tola River" (630–646; Jiu Tangshu ch. 199b); the point is that of the Tuul (Tola) River (approximate).',
         note_zh='薛延陀牙帐，“在都尉揵山北，独逻河之南”（630—646年；《旧唐书》卷一百九十九下）；坐标取土拉河（近似）。', req='~Tuul River'),
    dict(id='place.tashkurgan', en='Tashkurgan', zh='塔什库尔干', modern_en='Tashkurgan', modern_zh='塔什库尔干', country='CHN',
         note_en='The walled capital of Kabhanda in the Pamirs, "backed by the Sita River" (Xin Tangshu ch. 221a; Xuanzang); modern Tashkurgan Town.',
         note_zh='葱岭朅盘陀国都城，“负徙多河”（《新唐书》卷二百二十一上；玄奘）；今塔什库尔干镇。', req='Tashkurgan')]
if SW['D3'] != 'a':
    PLACES = [p for p in PLACES if p['id'] != 'place.tashkurgan']
for pl in PLACES:
    req = pl.pop('req')
    d.add_term('places', source='enwiki', **pl)
    d.request_wikidata('places', pl['id'], req)

# ------------------------------------------------------------------ helpers (as S107)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A'):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': tier, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.khagan', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role='monarch', title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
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
def G(g, en, zh):
    return (g, en, zh)
C_ = lambda en, zh: G('C', en, zh)
def rate(pid, grades):
    phs = ids(pid)
    assert len(phs) == len(grades), (pid, phs)
    for sid, g in zip(phs, grades):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (pid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;zhwiki', rated_on='2026-11-10', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='new polity graded per phase under rubric v2.1 (standards v1.35 §9, V45)', source='enwiki')
DENS_N = 'Population estimate: an order of magnitude; every credible value gives the same grade (D11).'
DENS_Z = '人口估计：数量级；一切可信数值所得等级相同（D11）。'

# ================================================================== 1. Xueyantuo, 628–646
XYT = newp('xueyantuo', fields={'name_en': 'Xueyantuo', 'name_zh': '薛延陀', 'present_day_codes': 'MNG;CHN;RUS', 'founder_en': 'Yinan', 'founder_zh': '夷男',
                                'enwiki': 'Xueyantuo'},
    spans=[{'start': '628', 'end': '646', 'certainty': 'certain', 'source': 'enwiki;' + J199,
            'note_en': 'From Yinan\'s revolt against Illig Qaghan of the Eastern Turks (Zhenguan 2, 628): with 70,000 households he routed Illig\'s army, '
                       'the Tiele tribes that left Illig "together made him their lord", and Taizong sent Qiao Shiwang by a secret road to invest him as '
                       'Zhenzhu Bilge Khagan, with drum and standard; his court stood below Mount Yudujun (Ötüken), and the Uyghur, Bayegu, Adie, Tongluo, '
                       'Pugu and Xi tribes were his subjects (Jiu Tangshu ch. 199b). The khaganate passes I1 and I5 (an elected khagan of the Tiele '
                       'tribes with his own wars, against the Turks in 630, the Karluks and Kyrgyz in 632 and Tang\'s client Qilibi in 641); Tang '
                       'investiture and the marriage negotiations of 642 were a nominal tie (I1). After 630 the court moved east to the Tola River. '
                       'Ends 646: Bazhuo (Duomi Khagan) was killed by the Uyghurs after raiding Xiazhou; Li Daozong and Ashina She\'er crushed the '
                       'remnants, Duomozhi gave up the khan title and surrendered to Li Ji, and the Tiele tribes asked to be made Tang prefectures '
                       '(Jiu Tangshu ch. 199b). Nominal start: c. 605 (Yishibo as the lesser "Yiedie Khagan" of the Tiele revolt against the Western '
                       'Turks, under Qibi Geleng\'s khaganate; the titles were given up c. 611). Evidence tier A (I4 v1.24): first contemporary record '
                       '628 (Tang court records used by the Jiu Tangshu).',
            'note_zh': '自夷男反攻东突厥颉利可汗起（贞观二年，628年）：率部落七万余家大破颉利，颉利部诸姓多叛归夷男，“共推为主”；太宗遣游击将军乔师望从间道赍册书'
                       '拜为真珠毗伽可汗，赐以鼓纛；建牙于郁督军山（于都斤）下，回纥、拔野古、阿跌、同罗、仆骨、霫诸部皆属焉（《旧唐书》卷一百九十九下）。符合I1、I5'
                       '（铁勒诸部推举之可汗，自行征战：630年击突厥，632年服葛逻禄、黠戛斯，641年攻唐所立之俟利苾）；唐之册封及642年请婚为名义关系（I1）。630年后'
                       '东迁独逻河。646年而止：拔灼（多弥可汗）寇夏州后为回纥所杀；江夏王道宗、阿史那社尔破其余众，咄摩支去可汗之号降于李勣，铁勒诸部请置州县'
                       '（《旧唐书》卷一百九十九下）。名义起始：约605年（铁勒叛西突厥，乙失钵为也咥小可汗，属契苾哥楞之可汗国；约611年去号）。证据等级A（I4 v1.24）：'
                       '最早同时代记载为628年（《旧唐书》所据唐朝廷记录）。'}],
    phases=[P(628, 646, 'Reigns of Yinan and his sons', '夷男父子在位时期',
              'From Yinan\'s revolt against Illig (628): the Tiele khaganate north of the Gobi, from Ötüken and then the Tola, until the Tang–Uyghur war of 646.',
              '自夷男反攻颉利（628年）起：漠北铁勒汗国，先都于都斤，后居独逻河，至646年唐与回纥之役。')],
    src='enwiki;' + J199, reason='S86 C083')
d.add_name(XYT, 'alternative', 'Sir-Tardush', '薛延陀', source='enwiki', note_en='Western reconstruction of the name (Thomsen); Golden reads Sir', note_zh='西方学者之拟音（汤姆森）；高登读作Sir')
attr(XYT, 'capital', 'place.otuken', 'seat', 628, 630, primary='false', src=J199, nen='The court below Mount Yudujun, 6,000 li north-west of Chang\'an', nzh='郁督军山下牙帐，在京师西北六千里')
attr(XYT, 'capital', 'place.tola_xueyantuo', 'seat', 630, 646, src=J199, nen='After Illig\'s fall the court moved east, north of Mount Duweijian and south of the Tola', nzh='颉利亡后东返，建庭于都尉揵山北、独逻河之南')
attr(XYT, 'ethnic_group', 'eth.tiele', 'ruling', 628, 646, src=J199, nen='The Xue and Yantuo tribes of the Tiele; their officials, arms and customs "mostly as the Turks"', nzh='铁勒之薛、延陀二部；“其官方兵器及风俗，大抵与突厥同”')
attr(XYT, 'language', 'lang.old_turkic', 'official', 628, 646, cert='probable', src='enwiki', nen='Spoken language of the Tiele court; no inscription of the khaganate survives', nzh='铁勒牙帐之口语；汗国无碑铭传世')
attr(XYT, 'religion', 'rel.tengrism', 'official', 628, 646, cert='probable', src='enwiki')
attr(XYT, 'government_type', 'gov.confed.tribal', '', 628, 646, src=J199, nen='A khaganate of the Tiele tribes; the khagan\'s two sons as lesser khagans of the north and south (638)', nzh='铁勒诸部之汗国；638年其二子为南北部小可汗')
add(XYT, 'Yinan', '夷男', 628, 645, alt_en='Zhenzhu Bilge Khagan', alt_zh='真珠毗伽可汗', src='enwiki;' + J199,
    nen='Grandson of Yishibo; invested by Taizong (628); died in the winter of 645 while Taizong was in Goguryeo', nzh='乙失钵之孙；628年受太宗册封；645年冬太宗在辽东时卒')
add(XYT, 'Bazhuo', '拔灼', 645, 646, alt_en='Duomi Khagan', alt_zh='颉利俱利薛沙多弥可汗', src='enwiki;' + J199,
    nen='Younger son of Yinan; killed his brother Tulishi and took the throne; raided Xiazhou and was killed by the Uyghurs (646)', nzh='夷男少子；袭杀其兄突利失而自立；寇夏州，为回纥所杀（646年）')
add(XYT, 'Duomozhi', '咄摩支', 646, 646, alt_en='Yitewushi Khagan', alt_zh='伊特勿失可汗', src='enwiki;' + J199,
    nen='Nephew of Yinan, chosen by the remnants who fled west; gave up the khan title and surrendered to Li Ji (646)', nzh='夷男兄子，为西遁余众所推；去可汗之号，降于李勣（646年）')
d.add_relation(XYT, TANG, 'vassal_of', start=628, end=646, certainty='certain', source=J199, note_en='Nominal: Tang investiture of the khagan and his sons', note_zh='名义上：唐册封可汗及其二子')
d.add_relation(XYT, TANG, 'merged_into', start=646, source=J199, note_en='The Tiele tribes made Tang prefectures under the Yanran Protectorate (647)', note_zh='铁勒诸部置为州府，隶燕然都护（647年）')
E_XYT0 = ev('Xueyantuo revolt against Illig Qaghan', '薛延陀反攻颉利', 'evt.revolt', 628, 628, [(XYT, 'party', 'start'), (ETURK, 'affected')],
            'Yinan led the Tiele tribes against Illig Qaghan, routed his army and was acclaimed their lord; Tang invested him as khagan.',
            '夷男率铁勒诸部反攻颉利，大破之，诸部共推为主；唐册封为可汗。', src='enwiki;' + J199)
d.link_event('E00353', XYT, 'party', note_en='The Xueyantuo were Tang\'s allies against Illig and took over the steppe north of the Gobi', note_zh='薛延陀与唐共击颉利，尽有漠北', source='enwiki')
ev('Battle of Nuozhenshui', '诺真水之战', 'evt.battle', 641, 641, [(XYT, 'party'), (TANG, 'party')],
   'Dadu She\'s army of 200,000, attacking Tang\'s client Qilibi, was routed by Li Ji\'s dismounted lancers on the Nuozhen River.',
   '大度设率二十万众攻思摩，为李勣长槊步阵所破于诺真水。', src='enwiki;' + J199)
ev('Tang–Xueyantuo war', '唐灭薛延陀之战', 'evt.invasion', 646, 646, [(XYT, 'affected', 'end'), (TANG, 'party')],
   'After the Uyghurs killed Duomi Khagan, Li Daozong and Ashina She\'er crushed the Xueyantuo; Duomozhi surrendered to Li Ji.',
   '回纥杀多弥可汗后，李道宗、阿史那社尔破薛延陀余众；咄摩支降于李勣。', src='enwiki;' + J199)
M(ids(XYT)[0], 2300, 641, 'estimate', 'enwiki', 1.1, 641,
  'Estimate: "east to the Shiwei, west to the Altai, south to the Turks, north to the Hanhai" (Jiu Tangshu ch. 199b), the steppe north of the Gobi '
  '(about 2.3 million km²; compare the Eastern Turkic polygon, 2.7–2.8 million, and the Uyghur, 3.0–3.9 million). "200,000 picked troops" and 70,000 households '
  'at the start; the subject tribes are not counted separately (§7b). ' + DENS_N,
  '估计：“东至室韦，西至金山，南至突厥，北临瀚海”（《旧唐书》卷一百九十九下），即漠北草原（约230万平方公里；参照东突厥多边形270—280万、回鹘300—390万）。'
  '“胜兵二十万”，初附七万余家；属部不另计（§7b）。' + DENS_Z)
rate(XYT, [dict(
    econ=C_('Pastoral tribes without a treasury: the bride-price herds took a levy on every tribe.', '诸部游牧而无府藏：聘财羊马须遍敛诸部。'),
    mil=G('B', 'Routed Illig (628), subdued the Karluks and Kyrgyz (632); destroyed at Nuozhenshui (641).', '破颉利（628年），服葛逻禄、黠戛斯（632年）；诺真水败绩（641年）。'),
    cult=C_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
    tech=C_('Drilled dismounted archers with horse-holders, a Tiele innovation.', '教习步战，以人执马，铁勒之新法。'),
    gov=C_('A khagan with lesser khagans for the two wings.', '可汗之下置南北两部小可汗。'),
    soc=C_('Families of failed horse-holders enslaved to reward fighters.', '执马者失应接，没其家口以赏战人。'))])

# ================================================================== 2. Qi (Huang Chao), 881–884 (D1)
QE = 884 if SW['D1'] == 'a' else 883
END_A = ('Ends 884: driven from Chang\'an by Li Keyong (fourth month of 883), Huang Chao kept his court in the field, received the submission of '
         'Qin Zongquan at Caizhou and besieged Chenzhou for about three hundred days from a camp "built as a palace", the Bajing camp; Li Keyong broke '
         'the siege (fourth month of 884) and routed him at Wangman Ford, and his nephew Lin Yan killed him in Langhu Valley near Mount Tai (sixth month '
         'of 884; Jiu Tangshu ch. 200b). The loss of the capital while holding a court, an army and a vassal is not a gap (§3.3a; S108 D1 a).')
END_B = ('Ends 883, when Li Keyong drove him from Chang\'an (fourth month): the siege of Chenzhou and the flight to Langhu Valley, where his nephew '
         'Lin Yan killed him (sixth month of 884), were the campaign of a roving army without a defined territory (I3; S108 D1 b).')
END_AZ = ('884年而止：883年四月为李克用逐出长安后，黄巢行朝犹存，蔡州秦宗权称臣，围陈州近三百日，营“为宫阙之制，曰八仙营”；884年四月李克用解陈州之围，'
          '败之于王满渡，六月其甥林言斩巢于泰山狼虎谷（《旧唐书》卷二百下）。失其都城而行朝、军队、藩属犹存，不为间断（§3.3a；S108 D1 a）。')
END_BZ = ('883年四月为李克用逐出长安而止：其后围陈州及走狼虎谷、六月为其甥林言所杀（884年），乃无确定领土之流动军队（I3；S108 D1 b）。')
QI = newp('qi_huangchao', fields={'name_en': 'Qi', 'name_zh': '齐', 'qualifier_en': 'Huang Chao', 'qualifier_zh': '黄巢', 'present_day_codes': 'CHN',
                                  'founder_en': 'Huang Chao', 'founder_zh': '黄巢'},
    spans=[{'start': '881', 'end': str(QE), 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + J200,
            'note_en': 'From Huang Chao\'s enthronement in the Tang palace at Chang\'an (thirteenth day of the twelfth month of Guangming 1, 16 January 881), '
                       'eight days after he took the capital: state name Great Qi, era Jintong, four chancellors and the Tang officials of the fourth rank '
                       'and below kept in office (Jiu Tangshu ch. 200b). It is counted from the proclamation of a state (I3; S103 D3, S107). ' +
                       (END_A if SW['D1'] == 'a' else END_B) + ' Nominal start: 878 (the rebel army made him "Heaven-Storming Grand General" with the '
                       'era Wangba; a commander\'s title over a roving army, I3). Evidence tier A (I4 v1.24): first contemporary record 881 (Tang court '
                       'records used by the Jiu Tangshu).',
            'note_zh': '自黄巢于长安唐宫即位起（广明元年十二月十三日，881年1月16日），在入京后八日：国号大齐，年号金统，置四相，唐官四品以下留任（《旧唐书》'
                       '卷二百下）。自建立政权起算（I3；S103 D3，S107）。' + (END_AZ if SW['D1'] == 'a' else END_BZ) + '名义起始：878年（部众推为冲天大将军，'
                       '建元王霸；乃统流动军队之将号，I3）。证据等级A（I4 v1.24）：最早同时代记载为881年（《旧唐书》所据唐朝廷记录）。'}],
    phases=[P(881, QE, 'Great Qi of Huang Chao', '黄巢大齐',
              'Short phase: the whole polity. From the enthronement at Chang\'an (881): the Qi court in the Tang capital, besieged by the Tang armies'
              + (', and from 883 the siege of Chenzhou, until Huang Chao\'s death (884).' if SW['D1'] == 'a' else ', until the loss of Chang\'an (883).'),
              '短阶段：政权全期。自长安即位（881年）起：大齐朝廷据唐都，为唐诸军所围' + ('，883年后围陈州，至黄巢死（884年）。' if SW['D1'] == 'a' else '，至失长安（883年）。'))],
    src='enwiki;' + J200, reason='S86 C103')
d.add_name(QI, 'official', 'Great Qi', '大齐', source=J200, note_en='The state name proclaimed at Chang\'an (881)', note_zh='881年于长安所建国号')
attr(QI, 'capital', 'place.changan', 'seat', 881, 883, src=J200, nen='The Tang palace at Chang\'an', nzh='长安唐宫')
if SW['D1'] == 'a':
    attr(QI, 'capital', 'place.itinerant', 'seat', 883, 884, primary='false', src=J200, nen='The Bajing camp before Chenzhou, "built as a palace" (883–884)', nzh='陈州城北之八仙营，“为宫阙之制”（883—884年）')
attr(QI, 'ethnic_group', 'eth.han', 'ruling', 881, QE, src=J200)
attr(QI, 'language', 'lang.literary_chinese', 'official', 881, QE, src=J200, nen='Edicts and appointments of a Chinese-style court', nzh='汉式朝廷之诏令除授')
attr(QI, 'language', 'lang.middle_chinese', 'official', 881, QE, primary='false', src='enwiki')
attr(QI, 'religion', 'rel.chinese_folk_religion', 'official', 881, QE, src=J200, nen='The state rites of a Chinese-style court', nzh='汉式朝廷之国家祭祀')
attr(QI, 'ideology', 'ideo.confucianism', 'official', 881, QE, cert='probable', src='enwiki')
attr(QI, 'government_type', 'gov.mon.absolute', '', 881, QE, src=J200, nen='An emperor with an empress, four chancellors, palace army commanders and a Privy Council', nzh='称帝，立皇后，置四相、左右军中尉、枢密使')
add(QI, 'Huang Chao', '黄巢', 881, QE, title='title.emperor', src='enwiki;' + J200,
    nen='Salt trader of Yuanju; "Heaven-Storming Grand General" (878); emperor of Qi at Chang\'an (881); killed by his nephew Lin Yan in Langhu Valley (884)',
    nzh='冤句盐贩；878年称冲天大将军；881年于长安称帝，国号齐；884年为其甥林言斩于狼虎谷')
d.add_relation(QI, TANG, 'merged_into', start=QE, source=J200, note_en='The rebellion crushed; its lands returned to the Tang circuits', note_zh='乱平，其地归唐诸镇')
d.link_event('E00379', QI, 'party', note_en='The rebellion in which Huang Chao proclaimed Qi', note_zh='黄巢于此乱中建齐', source='enwiki')
ev('Huang Chao\'s capture of Chang\'an', '黄巢陷长安', 'evt.invasion', 881, 881, [(QI, 'party', 'start'), (TANG, 'affected')],
   'Huang Chao forced the Tong Pass, Xizong fled to Sichuan, and the rebels entered Chang\'an; Huang took the throne eight days later.',
   '黄巢破潼关，僖宗奔蜀，巢军入长安；八日后巢即位。', src='enwiki;' + J200)
d.link_event('E00425', QI, 'affected', marks='' if SW['D1'] == 'a' else 'end', note_en='Huang Chao abandoned Chang\'an', note_zh='黄巢弃长安', source='enwiki;' + J200)
if SW['D1'] == 'a':
    ev('Siege of Chenzhou', '陈州之围', 'evt.siege', 883, 884, [(QI, 'party'), (TANG, 'party')],
       'Huang Chao besieged Chenzhou for about three hundred days; Zhao Chou held out until Li Keyong and the eastern governors relieved it.',
       '黄巢围陈州近三百日；赵犨固守，至李克用会关东诸侯来援。', src='enwiki;' + J200)
    ev('Battle of Wangman Ford', '王满渡之战', 'evt.battle', 884, 884, [(QI, 'affected', 'end'), (TANG, 'party')],
       'Li Keyong routed Huang Chao\'s army at Wangman Ford; Huang fled into the Mount Tai hills, where his nephew killed him in Langhu Valley.',
       '李克用大破黄巢于王满渡；巢走泰山，为其甥林言斩于狼虎谷。', src='enwiki;' + J200)
M(ids(QI)[0], 45, 881, 'estimate', 'enwiki', 1.6, 881,
  'Estimate: Chang\'an with the Jingzhao, Tong and Hua prefectures that Qi held between the Tang armies at Fengxiang, Weibei and Shazhou (about 45 thousand km²); '
  'the governors who submitted briefly (Heyang, Hezhong, Pinglu, Zhongwu) and returned to Tang are not counted (§7b). ' + DENS_N,
  '估计：齐据于凤翔、渭北、沙苑唐军之间之长安及京兆、同、华诸州（约4.5万平方公里）；一度归附而复反正之诸镇（河阳、河中、平卢、忠武）不计（§7b）。' + DENS_Z)
rate(QI, [dict(
    econ=G('D', 'Chang\'an starved under blockade; at Chenzhou the army ate captives.', '长安被围而饥；陈州城下以俘为粮。'),
    mil=C_('Held Chang\'an over two years; broken at Liangtianpo and Wangman Ford.', '据长安两年余；梁田陂、王满渡败绩。'),
    cult=C_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
    tech=C_('The standard technology of Tang China.', '唐代中国通行之技术。'),
    gov=C_('Kept Tang officials of the fourth rank and below under four chancellors.', '留唐四品以下官，置四相。'),
    soc=G('D', 'Mass executions of Tang officials and the massacre of Chang\'an\'s people (881).', '大杀唐官，屠长安士民（881年）。'))])

# ================================================================== 3. Khitan (Yaonian), 730–907 (D2)
X(name_en='Dahe Khitan confederation', name_zh='大贺氏契丹联盟', start=628, end=730, outcome='i5_v3', related_polity_id=TANG, source='enwiki;' + J199 + ';' + X219,
  reason_en='The Dahe-led confederation of eight Khitan tribes was subject to the Eastern Turks (a Turkic tudun over it, Liao shi) until 628, then the Tang '
            'Songmo Area Command (648), whose chiefs were Tang area commanders and prefects with a Tang general to "supervise and pacify" them (715); '
            'its wars were the overlords\' campaigns, and it was under Qapaghan 697–714. It had no external action of its own (I5 V3), except the '
            'revolt of 696–697 (recorded separately). The independent Khitan are counted from 730 (Yaonian confederation, S108)',
  reason_zh='大贺氏所领契丹八部联盟，628年前臣属东突厥（以吐屯统之，《辽史》），其后为唐松漠都督府（648年），酋长为唐之都督、刺史，并置将军“以镇抚之”'
            '（715年）；其战事皆宗主之役，697—714年附于默啜。除696—697年之叛（另录）外无自主对外行动（I5 V3）。独立之契丹自730年起计（遥辇氏联盟，S108）')
if SW['D4'] == 'a':
    X(name_en='Khitan khaganate (Li Jinzhong)', name_zh='契丹无上可汗（李尽忠）', start=696, end=697, outcome='i3', related_polity_id=TANG,
      source='enwiki;zhwiki;' + J199 + ';' + LS63,
      reason_en='Li Jinzhong, Tang governor of Songmo, and Sun Wanrong killed the area commander Zhao Wenhui, took Yingzhou and called Li "Wushang Khagan" '
                '(fifth month of 696); Li died in the ninth or tenth month and no successor was proclaimed, Qapaghan sacked their base at Xincheng, and '
                'Sun Wanrong fought on as commander until his army broke and his servant killed him (sixth month of 697): a khaganate of about five months, '
                'then a war without a proclaimed state (I3; S108 D4 a)',
      reason_zh='松漠都督李尽忠与孙万荣杀营州都督赵文翙，据营州，尽忠自号无上可汗（696年五月）；九、十月间尽忠死，未立继者，默啜袭破其新城，孙万荣以帅继战，'
                '至697年六月兵溃，为家奴所杀：可汗之号约五月，其后为无所拥立之战事（I3；S108 D4 a）')
else:
    X(name_en='Khitan khaganate (Li Jinzhong)', name_zh='契丹无上可汗（李尽忠）', start=696, end=697, outcome='defer', related_polity_id=TANG,
      source='enwiki;zhwiki;' + J199 + ';' + LS63,
      reason_en='Li Jinzhong as "Wushang Khagan" at Yingzhou (fifth month of 696) and Sun Wanrong\'s war to the sixth month of 697: about thirteen months in all, '
                'but only five under a proclaimed khagan (S108 D4 b); to be revisited at the Stage 3 close',
      reason_zh='李尽忠于营州自号无上可汗（696年五月）及孙万荣之战至697年六月：前后约十三月，而有可汗之号者仅五月（S108 D4 b）；待第三阶段收尾复核')

KH = None
if SW['D2'] == 'a':
    KH = newp('khitan_yaonian', fields={'name_en': 'Khitan', 'name_zh': '契丹', 'qualifier_en': 'Yaonian', 'qualifier_zh': '遥辇', 'present_day_codes': 'CHN;MNG',
                                        'founder_en': 'Ketuyu', 'founder_zh': '可突于'},
        spans=[{'start': '730', 'end': '907', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + J199 + ';' + X219 + ';' + LS63,
                'note_en': 'From the coup of the military chief Ketuyu (730), who killed the Dahe ruler Li Shaogu, set up Qulie, the first khagan of the Yaonian '
                           'line (Liao shi ch. 63), and took the Khitan and the Xi over to the Second Turkic Khaganate (Jiu Tangshu ch. 199b, Xin Tangshu ch. 219). '
                           'Tang had Ketuyu and Qulie killed through Li Guozhe (734), but Nieli killed Li Guozhe (735) and enthroned Zuwu Khagan; from then the '
                           'confederation chose its khagans from the Yaonian lineage while the military chief (yilijin) held real power. It passes I1 and I5 '
                           '(S108 D2 a): a standing khaganate with its own wars (Dushan 733, the defeat of An Lushan on the Huang River 751, the conquest of the '
                           'Xi and Shiwei under Qinde); the Tang titles of 735–746, the Uyghur seal and tribute (755–840) and the Tang seal of 842 were nominal '
                           'ties, since the khagans kept sending their own tribute missions (Xin Tangshu ch. 219: 29 in all). It is a polity distinct from the '
                           'Liao (R2 v1.11: historiography treats Abaoji\'s state as new). Ends 907, when the last khagan, Qinde (Hendejin), died (twelfth month '
                           'of Tianyou 3, early 907) and Abaoji of the Yila, "unwilling to hand over after three years, called himself king and had a state" (Xin '
                           'Tangshu ch. 219); the Liao is counted from that year (S98 D1). Certainty probable: the dates of most khagans are unknown, and Miao '
                           'Runbo (2019) separates the Liao shi\'s Yaonian khagans from the Tang-invested leaders. Evidence tier A (I4 v1.24): first contemporary '
                           'record 730 (Tang court records used by the Tang histories).',
                'note_zh': '自军事首领可突于之变起（730年）：杀大贺氏之主李邵固，立遥辇氏首任可汗屈烈（《辽史》卷六十三），胁奚众共降突厥（《旧唐书》卷一百九十九下，'
                           '《新唐书》卷二百一十九）。734年唐借李过折斩可突于、屈烈，735年泥礼杀过折，立阻午可汗；此后联盟于遥辇氏中推举可汗，实权在夷离堇。符合I1、I5'
                           '（S108 D2 a）：常设之汗国，自行征战（733年都山之战，751年潢水大败安禄山，钦德时役服奚、室韦）；735—746年之唐官爵、755—840年之回鹘印与贡、'
                           '842年之唐印均为名义关系，可汗仍自遣使朝贡（《新唐书》卷二百一十九：前后二十九次）。与辽为不同政权（R2 v1.11：史家以阿保机之国为新建）。'
                           '907年而止：末任可汗钦德（痕德堇）卒（天祐三年十二月，907年初），迭剌部耶律阿保机“建鼓旗为一部，不肯代，自号为王而有国”（《新唐书》卷二百一十九）；'
                           '辽自是年起计（S98 D1）。确定性probable：多数可汗年代不详，苗润博（2019）以《辽史》遥辇诸可汗与唐所册封之首领为两系。证据等级A（I4 v1.24）：'
                           '最早同时代记载为730年（两《唐书》所据唐朝廷记录）。'}],
        phases=[P(730, 755, 'From Ketuyu\'s coup', '自可突于之变',
                  'From Ketuyu\'s coup (730): the Yaonian khagans between the Second Turkic Khaganate and Tang, the wars of Dushan (733) and the Huang River (751), until the An Lushan Rebellion (755).',
                  '自可突于之变（730年）起：遥辇可汗周旋于后突厥与唐之间，都山（733年）、潢水（751年）之战，至安史之乱（755年）。'),
                P(755, 842, 'Under Uyghur overlordship', '回鹘宗主时期',
                  'From the An Lushan Rebellion (755): the confederation under the Uyghur seal and tribute, still sending its own missions to Tang, until the Uyghur collapse and the Tang seal (842).',
                  '自安史之乱（755年）起：联盟用回鹘印、输贡于回鹘，仍自遣使入唐，至回鹘破亡、改授唐印（842年）。'),
                P(842, 907, 'From the fall of the Uyghurs', '自回鹘破亡',
                  'From Qushu\'s return to Tang allegiance (842): the khagans Xierzhi and Qinde, the subjugation of the Xi and Shiwei and the raids on You and Ji, until Abaoji\'s election (907).',
                  '自屈戍复附于唐（842年）起：习尔之、钦德二可汗，役服奚、室韦，入寇幽、蓟，至阿保机受推（907年）。')],
        src='enwiki;' + J199 + ';' + X219, reason='S98 Q2 (Yaonian Khitan before 907), D2 a')
    d.add_name(KH, 'historiographic', 'Yaonian confederation', '遥辇氏联盟', source='enwiki', note_en='The second Khitan confederation (730–907), after the Dahe', note_zh='继大贺氏之后第二契丹部落联盟（730—907年）')
    attr(KH, 'capital', 'place.itinerant', 'seat', 730, 907, src=J199, nen='The khagan\'s camps on the Huang (Xar Moron) and Tuhezhen (Laoha) rivers, moving with the seasons', nzh='可汗牙帐在潢水、土护真水间，随季迁徙')
    attr(KH, 'ethnic_group', 'eth.khitan', 'ruling', 730, 907, src=J199, nen='The Yaonian lineage and the eight (later ten and twenty) tribes', nzh='遥辇氏及八部（后十部、二十部）')
    attr(KH, 'language', 'lang.khitan', 'official', 730, 907, cert='probable', src='enwiki', nen='Spoken language of the confederation; the Khitan scripts were created only in 920 and 925', nzh='联盟之口语；契丹文字迟至920、925年始创')
    attr(KH, 'religion', 'rel.tengrism', 'official', 730, 907, cert='probable', src='enwiki;' + J199, nen='The Khitan cults of Heaven and the sun and the sacred Mount Muye', nzh='契丹祭天、拜日及木叶山之祀')
    attr(KH, 'government_type', 'gov.confed.tribal', '', 730, 907, src='enwiki;' + X219, nen='An elected khagan of the Yaonian lineage, a military chief (yilijin) with the real power, and tribal chiefs replaced every three years', nzh='遥辇氏推举之可汗，实权在夷离堇，八部大人三岁一代')
    for args in [
            ('Qulie', '屈烈', 730, 734, '', '', 'Wa Khagan', '洼可汗', 'Set up by Ketuyu (730); killed with him by Li Guozhe (734). Li Guozhe then led the tribes as Tang\'s Songmo governor until Nieli killed him (735)',
             '可突于所立（730年）；734年与可突于同为李过折所斩。其后李过折以唐松漠都督统其部，至735年为泥礼所杀', 'zhwiki;' + J199 + ';' + LS63),
            ('Dinian Zuli', '迪辇组里', 735, '', '', 'unknown', 'Zuwu Khagan', '阻午可汗', 'Enthroned by Nieli (735); the Liao shi identifies him with Tang\'s Li Huaixiu (745), which Miao Runbo disputes',
             '泥礼所立（735年）；《辽史》以为即唐之李怀秀（745年），苗润博不从', 'zhwiki;' + LS63),
            ('Kailuo', '楷落', 746, '', '', 'unknown', 'Hula Khagan', '胡剌可汗', 'Invested by Tang as Prince Gongren and Songmo governor (746)', '746年唐封恭仁王，代松漠都督', 'zhwiki;' + X219 + ';' + LS63),
            ('Su Khagan', '苏可汗', 790, '', 'century', 'unknown', '', '', 'Third of the Liao shi\'s Yaonian khagans after Zuwu; reign c. the 780s–800s, dates unknown', '《辽史》遥辇可汗之一；约当唐德宗时，年代不详', 'zhwiki;' + LS63),
            ('Xianzhi Khagan', '鲜质可汗', 810, '', 'century', 'unknown', '', '', 'Reign c. the 800s–810s, dates unknown; took 700 Xi households (Liao shi). Cai Meibiao identifies him with Xierzhi', '约当唐宪宗时，年代不详；俘奚七百户（《辽史》）。蔡美彪以为即习尔之', 'zhwiki;' + LS63),
            ('Zhaogu Khagan', '昭古可汗', 830, '', 'century', 'unknown', '', '', 'Reign c. the 820s–830s, dates unknown', '约当唐文宗时，年代不详', 'zhwiki;' + LS63),
            ('Qushu', '屈戍', 842, 842, 'floruit', 'floruit', 'Yelan Khagan', '耶澜可汗', 'Broke with the Uyghurs and received a Tang seal, "the seal of the Khitan who serve the state" (842)', '脱离回鹘，842年受唐赐“奉国契丹之印”', 'zhwiki;' + X219 + ';' + J199),
            ('Xierzhi', '习尔之', 860, 885, 'circa', 'circa', 'Bala Khagan', '巴剌可汗', 'Sent envoys twice in the Xiantong era (860–874); "the tribes grew strong" (Xin Tangshu)', '咸通中再遣使入朝；“部落浸强”（《新唐书》）', 'zhwiki;' + X219),
            ('Qinde', '钦德', 885, 907, 'circa', '', 'Hendejin Khagan', '痕德堇可汗', 'Subjugated the Xi and Shiwei and raided You and Ji; fought Liu Rengong; died early in 907, when Abaoji took the leadership', '役服奚、室韦，寇幽、蓟；与刘仁恭交战；907年初卒，阿保机代之', 'zhwiki;' + X219 + ';' + LS63)]:
        en, zh, s, e, sp, ep, aen, azh, nen, nzh, src = args
        add(KH, en, zh, s, e, sp=sp, ep=ep, alt_en=aen, alt_zh=azh, nen=nen, nzh=nzh, src=src, cert='disputed' if sp in ('century', 'unknown') or ep == 'unknown' else '')
    d.add_relation(KH, STURK, 'vassal_of', start=730, end=734, certainty='certain', source=J199 + ';' + X219, note_en='Ketuyu took the Khitan and the Xi over to the Turks', note_zh='可突于胁奚众共降突厥')
    d.add_relation(KH, TANG, 'vassal_of', start=735, end=755, certainty='probable', source=X219, note_en='Nominal: Songmo titles and princesses, broken by revolts (745, 751)', note_zh='名义上：松漠都督之号与和亲，屡叛（745、751年）')
    d.add_relation(KH, UYG, 'vassal_of', start=755, end=840, certainty='probable', source=X219 + ';' + J199, note_en='Nominal: the Uyghur seal and tribute; the khagans still sent their own missions to Tang', note_zh='名义上：用回鹘印、输贡；可汗仍自遣使入唐')
    d.add_relation(KH, TANG, 'vassal_of', start=842, end=907, certainty='certain', source=X219 + ';' + J199, note_en='Nominal: the Tang seal of 842 and occasional tribute', note_zh='名义上：842年唐印，时有朝贡')
    d.add_relation(KH, LIAO, 'succeeded_by', start=907, source=X219 + ';' + LS63, note_en='Abaoji of the Yila tribe replaced the Yaonian lineage as khagan', note_zh='迭剌部阿保机代遥辇氏为可汗')
    ev('Ketuyu\'s coup', '可突于之变', 'evt.coup', 730, 730, [(KH, 'party', 'start'), (TANG, 'affected'), (STURK, 'affected')],
       'The military chief Ketuyu killed the Dahe ruler Li Shaogu, set up Qulie and took the Khitan and Xi over to the Turks.',
       '契丹衙官可突于杀李邵固，立屈烈，胁奚众共降突厥。', src='enwiki;' + J199 + ';' + X219)
    ev('Battle of Dushan', '都山之战', 'evt.battle', 733, 733, [(KH, 'party'), (TANG, 'party'), (STURK, 'party')],
       'With Turkic troops Ketuyu routed Xue Chuyu\'s army below Mount Du near the Yu Pass; two Tang generals and 6,000 men were killed.',
       '可突于引突厥兵于渝关都山下大破薛楚玉所部，唐二将及六千余人战殁。', src='enwiki;' + J199 + ';' + X219)
    ev('Battle of the Huang River', '潢水之战', 'evt.battle', 751, 751, [(KH, 'party'), (TANG, 'party')],
       'An Lushan led over 100,000 men from Youzhou, Yunzhong, Pinglu and Hedong against the Khitan court and was routed south of the Huang River.',
       '安禄山发幽州、云中、平卢、河东兵十余万袭契丹牙帐，大败于潢水之南。', src='enwiki;' + J199 + ';' + X219)
    d.link_event('E00415', KH, 'affected', note_en='The Uyghur collapse ended Uyghur overlordship over the Khitan', note_zh='回鹘破亡，契丹脱离其羁属', source='enwiki;' + X219)
    d.link_event('E00497', KH, 'affected', marks='end', note_en='Abaoji replaced the Yaonian lineage', note_zh='阿保机代遥辇氏', source='enwiki;' + X219)
    PN = ' Not counted: the Xi and Shiwei as subject peoples (§7b, vassal polities and tributaries).'
    PZ = '奚、室韦作为属部不计（§7b）。'
    for sid, a, ay, p, py, nen, nzh in zip(ids(KH), (120, 140, 230), (751, 800, 900), (0.32, 0.42, 0.5), (751, 800, 900),
            ('Estimate: the eight tribes between the Huang (Xar Moron) and Tuhezhen (Laoha) rivers and the Lenggeng hills, "2,000 li" across (Jiu Tangshu); 43,000 troops under the Dahe (about 120 thousand km²).',
             'Estimate: the same pastures under twenty tribes after Nieli\'s reorganisation (about 140 thousand km²).',
             'Estimate: the confederation at its widest under Qinde, from the Liao River to the Shiwei pastures (about 230 thousand km²; compare Cliopatria\'s Liao of 911, 266 thousand km²).'),
            ('估计：潢水、土护真水之间及冷陉山之八部，“地方二千里”（《旧唐书》）；大贺氏时胜兵四万三千（约12万平方公里）。',
             '估计：泥礼重整为二十部后之同一牧地（约14万平方公里）。',
             '估计：钦德时联盟极盛，东至辽水、北至室韦牧地（约23万平方公里；参照Cliopatria 911年之辽，26.6万平方公里）。')):
        M(sid, a, ay, 'estimate', 'enwiki', p, py, nen + PN + ' ' + DENS_N, nzh + PZ + DENS_Z)
    CULT_N = C_('No cultural work of its own in the record; no script before 920.', '史无本朝之文化建树；920年前无文字。')
    TECH_N = C_('Steppe herding and hunting with some millet farming.', '草原畜牧、狩猎，兼种穄。')
    rate(KH, [
        dict(econ=C_('Herds and hunting; Nieli is credited with teaching farming and weaving (Liao shi).', '畜牧、射猎；《辽史》称涅里教耕织。'),
             mil=G('B', 'Destroyed a Tang army at Dushan (733) and routed An Lushan on the Huang River (751).', '都山大破唐军（733年），潢水大败安禄山（751年）。'),
             cult=CULT_N, tech=TECH_N, gov=C_('An elected khagan beside a military chief who held the power.', '推举之可汗与掌实权之夷离堇并立。'),
             soc=C_('No record of its treatment of the people.', '史无治民之记。')),
        dict(econ=C_('Herding, with tribute to the Uyghurs and trade at Youzhou.', '畜牧，输贡回鹘，互市幽州。'),
             mil=C_('Few recorded wars; Xianzhi\'s raid took 700 Xi households.', '战事少见记载；鲜质可汗俘奚七百户。'),
             cult=CULT_N, tech=TECH_N, gov=C_('Khagans chosen in the Yaonian lineage, chiefs replaced every three years.', '可汗推自遥辇氏，部落大人三岁一代。'),
             soc=C_('No record of its treatment of the people.', '史无治民之记。')),
        dict(econ=C_('Herding with Chinese captives settled to farm, the start of Abaoji\'s salt and iron.', '畜牧，以汉俘耕种，阿保机盐铁之始。'),
             mil=G('B', 'Subjugated the Xi and Shiwei and raided You and Ji (Xin Tangshu).', '役服奚、室韦，入寇幽、蓟（《新唐书》）。'),
             cult=CULT_N, tech=TECH_N, gov=C_('The khaganate weakened as the Yila military chief rose.', '迭剌部夷离堇坐大，可汗日弱。'),
             soc=C_('No record of its treatment of the people.', '史无治民之记。'))])
else:
    X(name_en='Khitan (Yaonian confederation)', name_zh='契丹（遥辇氏联盟）', start=730, end=907, outcome='non_polity', related_polity_id=LIAO,
      source='enwiki;zhwiki;' + J199 + ';' + X219 + ';' + LS63,
      reason_en='A tribal confederation whose khagans, chosen in the Yaonian lineage, stood beside military chiefs who held the power, and which owed '
                'tribute and seals to the Turks, Tang and the Uyghurs in turn; recorded as the Liao\'s background, not as a state (S108 D2 b)',
      reason_zh='部落联盟：遥辇氏推举之可汗与掌实权之夷离堇并立，先后受突厥、唐、回鹘之印与贡；作为辽之前史记录，不视为国家（S108 D2 b）')

# ================================================================== 4. Kabhanda, c. 436–c. 730 (D3)
KB = None
if SW['D3'] == 'a':
    d.delete_exclusion('X0068', reason='Added as a polity after the test with the Tang-era records (S108 D3 a)', source='enwiki;' + X221)
    d.t['retired_ids'][-1]['reason_zh'] = '据唐代记载检验后增列为政权（S108 D3 a）'   # delete_exclusion takes no Chinese reason (V14)
    KB = newp('kabhanda', fields={'name_en': 'Kabhanda', 'name_zh': '朅盘陀', 'present_day_codes': 'CHN', 'note_en': '', 'note_zh': ''},
        spans=[{'start': '436', 'end': '730', 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed',
                'source': 'enwiki;' + WS102 + ';' + L54 + ';' + X221,
                'note_en': 'From its first embassy to the Northern Wei in the Taiyan era (c. 436), one of the nine states whose envoys reached Pingcheng (Wei shu '
                           'ch. 102). A kingdom of the Pamirs at Tashkurgan: "twelve towns" and a king of the Gesha house (Liang shu ch. 54, embassy of 546); '
                           '"its king was originally from Shule, and the throne passed down in the family", with 1,000 soldiers, and an embassy to Tang in 635 '
                           '(Xin Tangshu ch. 221a); Xuanzang (c. 644) found its king of the line of a Han princess and the sun god. After the Han the Western '
                           'Regions held fewer than thirty states, so it is tested on its own (I6 F1; S106); the Hephthalite and Western Turkic overlordships '
                           'were nominal ties (I1). Tang\'s protectorate over the Pamir states after 658 left its kings in place and is not recorded as a '
                           'gap, since no source dates it. Ends c. 730: "in the Kaiyuan era (713–741) Tang conquered the state and set up the Congling '
                           'garrison, the farthest outpost of Anxi" (Xin Tangshu ch. 221a); the year is not recorded, so the end is set c. 730, certainty '
                           'disputed (S108 D3 a). The Han-era Puli at the same site is not counted (filtered under I6 in the Han period, S106). Evidence tier '
                           'A (I4 v1.24): first contemporary record c. 436 (Wei shu).',
                'note_zh': '自太延中首次遣使北魏起（约436年），为遣使至平城之九国之一（《魏书》卷一百二）。葱岭塔什库尔干之国：“国有十二城”，王姓葛沙氏（《梁书》卷五十四，'
                           '546年遣使）；“其王本疏勒人，世相承为之”，胜兵千人，贞观九年（635年）遣使来朝（《新唐书》卷二百二十一上）；玄奘（约644年）记其王为汉公主与日天之'
                           '后。汉以后西域诸国不足三十，故单独检验（I6 F1；S106）；嚈哒、西突厥之宗主为名义关系（I1）。658年后唐对葱岭诸国之羁縻保留其王，史无系年，'
                           '不录为间断。约730年而止：“开元中破平其国，置葱岭守捉，安西极边戍也”（《新唐书》卷二百二十一上）；年份不载，故终止定为约730年，确定性disputed'
                           '（S108 D3 a）。同地之汉代蒲犁不计（汉代依I6筛除，S106）。证据等级A（I4 v1.24）：最早同时代记载为约436年（《魏书》）。'}],
        phases=[P(436, 730, 'Kingdom of Kabhanda', '朅盘陀国',
                  'Long phase: the record names no turning point between the first embassy (c. 436) and the Tang conquest (c. 730). A Pamir kingdom of twelve towns on the route from Kashgar to Badakhshan.',
                  '长阶段：自首次遣使（约436年）至唐破其国（约730年），史无可系年之转折。葱岭十二城之国，当疏勒通巴达赫尚之道。')],
        src='enwiki;' + WS102 + ';' + X221, reason='S106 X0068 (deferred) tested with the Tang-era records, D3 a')
    d.add_name(KB, 'alternative', 'Hepantuo', '喝盘陀', source=X221, note_en='Also Kepantuo (渴槃陁, Wei shu, Liang shu), Hantuo, Kegaundan (Xin Tangshu)', note_zh='又作渴槃陁（《魏书》《梁书》）、汉陀、渴馆檀（《新唐书》）')
    attr(KB, 'capital', 'place.tashkurgan', 'seat', 436, 730, src=X221, sp='circa', ep='circa', nen='"Ruled from within the Congling; its walled city backs onto the Sita River"', nzh='“治葱岭中，都城负徙多河”')
    attr(KB, 'ethnic_group', 'eth.saka', 'ruling', 436, 730, cert='probable', src=X221, sp='circa', ep='circa', nen='"People and speech like Khotan" (Xin Tangshu): an Eastern Iranian people', nzh='“貌、言如于阗”（《新唐书》）：东伊朗语民族')
    attr(KB, 'religion', 'rel.buddhism', 'official', 436, 730, cert='probable', src='enwiki', sp='circa', ep='circa', nen='Buddhist monasteries and stupas described by Xuanzang (c. 644)', nzh='玄奘所记之佛寺与佛塔（约644年）')
    attr(KB, 'government_type', 'gov.mon', '', 436, 730, src=L54 + ';' + X221, sp='circa', ep='circa', nen='Hereditary kings of the Gesha house over twelve towns', nzh='葛沙氏世袭之王，统十二城')
    d.add_relation(KB, TANG, 'merged_into', start=730, certainty='disputed', source=X221, note_en='Conquered in the Kaiyuan era and made the Congling garrison of Anxi', note_zh='开元中破平其国，置葱岭守捉，隶安西')
    M(ids(KB)[0], 25, 640, 'estimate', 'enwiki', 0.025, 640,
      'Estimate: the Tashkurgan valley and the Sarikol pastures, about 25 thousand km² (the modern Taxkorgan county); "1,000 soldiers" (Xin Tangshu) to 2,000 (earlier lists). '
      + DENS_N, '估计：塔什库尔干河谷及色勒库尔牧地，约2.5万平方公里（今塔什库尔干县）；“胜兵千人”（《新唐书》）至二千。' + DENS_Z)
    rate(KB, [dict(
        econ=C_('Wheat, herds and the transit of the Pamir route.', '麦、畜牧与葱岭商道之过境。'),
        mil=C_('A thousand soldiers in the mountains; no recorded war of its own.', '山中胜兵千人；史无自主战事之记。'),
        cult=C_('A Buddhist kingdom with monasteries noted by Xuanzang.', '玄奘所记有佛寺之佛国。'),
        tech=C_('Walled towns and mountain farming of the Pamirs.', '葱岭城郭与山地农业。'),
        gov=C_('Hereditary kings over twelve towns.', '世袭之王统十二城。'),
        soc=C_('Killing and robbery punished by death, other crimes by fines (Xin Tangshu).', '杀人剽劫者死，余得赎（《新唐书》）。'))])

# ================================================================== 5. exclusions: the era-name regimes of the Tang (standards §2a)
for en, zh, s, e, out, rel, src, ren, rzh in [
        ('Jintong (Wang Mosha)', '进通（王摩沙）', 623, 623, 'i3', TANG, 'zhwiki',
         'A man of Xizhou who rose as "Marshal" with the era Jintong (first month of 623) and was put down by Wei Yan (Zizhi tongjian ch. 190, through zhwiki): a commander\'s title, no state and no recorded territory',
         '巂州人王摩沙起兵，自称元帅，改元进通（623年正月），唐遣卫彦讨之（《资治通鉴》卷一百九十，据中文维基）：将号，未建政权，亦无可考之领土'),
        ('Emperor Wenjia (Chen Shuozhen)', '文佳皇帝（陈硕真）', 653, 653, 'i3', TANG, 'zhwiki',
         'Chen Shuozhen of Muzhou called herself Emperor Wenjia (tenth month of 653) and took Muzhou and Yuqian; she was captured within about two months (eleventh month)',
         '睦州陈硕真自称文佳皇帝（653年十月），陷睦州、於潜；约两月后被擒（十一月）'),
        ('Zhongyuan Kefu (Li Chongfu)', '中元克复（李重福）', 710, 710, 'i3', TANG, 'zhwiki',
         'Emperor Zhongzong\'s son proclaimed himself emperor at Luoyang with the era Zhongyuan Kefu (eighth month of 710) and was dead within days',
         '中宗庶长子李重福于洛阳称帝，改元中元克复（710年八月），数日而亡'),
        ('Liang (Duan Zizhang)', '梁（段子璋）', 761, 761, 'i3', TANG, 'zhwiki',
         'The prefect of Zizhou called himself King of Liang with the era Huanglong at Mianzhou (fourth month of 761) and was killed by Cui Guangyuan\'s officer the next month',
         '梓州刺史段子璋于绵州自称梁王，改元黄龙（761年四月），次月为崔光远部将所斩'),
        ('Baosheng (Yuan Chao)', '宝胜（袁晁）', 762, 763, 'i3', TANG, 'zhwiki',
         'The Taizhou rebel used the era Baosheng and took ten prefectures of eastern Zhejiang (eighth month of 762) until Li Guangbi\'s generals captured him (fourth month of 763): about eight months, a rising rather than a state',
         '台州袁晁建元宝胜，连克浙东十州（762年八月），至李光弼诸将擒之（763年四月）：约八月，为民变而非政权'),
        ('Li Chenghong\'s court', '李承宏伪朝', 763, 763, 'i2_t3', TANG, 'zhwiki',
         'A Tang prince set up as emperor by the Tibetan general Ma Chongying and the renegade Gao Hui during the Tibetan occupation of Chang\'an (fifteen days, tenth month of 763): installed by a foreign patron (I2 T3) and gone with its army',
         '吐蕃陷长安期间（763年十月，十五日），吐蕃将马重英与唐叛将高晖所立之宗室：外国所立（I2 T3），随其军退而亡'),
        ('Qin / Han (Zhu Ci)', '秦、汉（朱泚）', 783, 784, 'i3', TANG, 'enwiki;zhwiki;' + J200,
         'The mutinous Jingyuan troops made Zhu Ci emperor of Great Qin at Chang\'an (era Yingtian, tenth month of 783), renamed Han (era Tianhuang, 784); Li Sheng retook Chang\'an on the 28th day of the fifth month of 784 and Zhu Ci was killed in flight: about seven and a half months (Jiu Tangshu ch. 200b). Screening C101',
         '泾原乱兵迎朱泚于长安称大秦皇帝（783年十月，应天元年），784年改国号汉（天皇元年）；784年五月二十八日李晟收复京师，泚西走被杀：约七月半（《旧唐书》卷二百下）。筛选C101'),
        ('Luoping (Qiu Fu)', '罗平（裘甫）', 859, 860, 'i3', TANG, 'zhwiki',
         'The Zhedong rebel took Xiangshan (twelfth month of 859), called himself "Commander of All Armies under Heaven" with the era Luoping (860) and was captured by Wang Shi (sixth month of 860): a commander\'s title over a rising of about half a year',
         '浙东裘甫攻克象山（859年十二月），自称天下都知兵马使，建元罗平（860年），为王式所擒（860年六月）：将号，起事约半年'),
        ('Jianzhen (Li Yun)', '建贞（李熅）', 886, 886, 'i3', TANG, 'zhwiki',
         'Zhu Mei, governor of Jingnan (Binning), made the Tang prince Li Yun regent and then emperor at Chang\'an (era Jianzhen, tenth month of 886) against Xizong; Zhu Mei was killed by his own officer in the twelfth month and Li Yun soon after: a usurpation within the Tang court, about eight months in all',
         '静难节度使朱玫奉襄王李熅监国，旋于长安称帝（886年十月，建贞），与僖宗对立；十二月朱玫为部将所杀，李熅随亡：唐廷内部之篡立，前后约八月')]:
    X(name_en=en, name_zh=zh, start=s, end=e, outcome=out, related_polity_id=rel, source=src, reason_en='S108 era-name sweep (Li Chongzhi 2001 via zhwiki 中国年号列表): ' + ren,
      reason_zh='S108年号表核查（李崇智2001，据中文维基《中国年号列表》）：' + rzh)

d.save()
print('S108: switches', SW, 'new polities', NEW)
