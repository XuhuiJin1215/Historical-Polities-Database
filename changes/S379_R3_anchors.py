"""S379 — Governance revision R3: the anchors under rubric v3.0/v3.1.

Scope (roadmap "Stage 3 close", R3; S376 P5, S377 D8, S378 D2 and D7): re-check all 26 anchors on G8 (the five Governance tests and
the G8.3 rule) and G9 (Social welfare on livelihoods); add four modern Governance anchors (an effective autocracy, a weak
democracy, a predatory personal regime, a collapsed state); rubric v3.1 (G6: V-Dem fiscal capacity and merit appointment;
G9.2 mass-death shares; the anchor section rewritten). Every anchor row is rewritten with its Governance line naming the tests
(G7) and records rubric 3.1; Duration, Area and Population are recomputed and asserted unchanged.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-02-S379-R3.md):
  D1  Four modern anchors (27–30): 'a' Singapore 1965–1991 Gov A (+5), Mali 1992–2012 Gov B -> C (-1), Zaire 1977–1990
      Gov D -> C (-2), Somalia's TNG 2000–2004 Gov D (-4), each graded by G8.3 | 'b' the stored grades kept as anchors.
  D2  Zaire's Order: 'a' ordinary (Shaba I and II: weeks-long invasions of one province, repelled with foreign troops) -> C |
      'b' weak -> D.
  D3  The four S377 rule mismatches: 'a' Achaemenid A kept (Law strong: the king's data, royal judges, Egyptian law redacted),
      Mali A kept (Law strong: Ibn Battuta on justice and safety), Abbasid A -> B (Succession weak: the Fourth Fitna),
      Inca A -> B (Law ordinary: customary law under inspectors, no courts) | 'b' all four B (the S377 dry-run reading).
  D4  Athens 479–404 BCE: 'a' Gov S -> B (the 411 coup split the state: Succession weak; A not met, so not S) | 'b' S kept.
  D5  The other 21 anchors: 'a' grades kept; Governance lines re-worded to the tests (G7), flagged ones (Venice, UK, Mughals,
      Ghana) read on the tests | 'b' UK Gov S -> B (Administration ordinary on V-Dem merit appointment, 18th percentile).
  D6  Social welfare anchors: 'a' Mongol Empire C -> D (G9: over a third of North China's people lost in the conquest that
      ended in 1234, inside the phase), Mali 1992–2012 C -> D (HDI 175th of 187); the rest kept, lines naming the livelihood
      fact | 'b' Mongol kept at C.
  D7  G9.2 mass-death shares (rubric v3.1) | D8 G6 V-Dem wording (rubric v3.1) | D9 versioning, the vdem_v16 source row now:
      documents only, nothing in this script beyond the source row and rubric_version '3.1'.
Notes (S379 application): every anchor row's note_en/note_zh records the anchor number, the five tests, the G8.3 result and the
  decision (D-number) behind a kept or changed grade, so the reasons can be traced from the data.
Run from the repo root:  python changes/S379_R3_anchors.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S379'
RUBRIC = '3.1'
TODAY = '2026-12-02'
d = Data('.', session=SES)

# ------------------------------------------------------------------ sources (accessed 2026-12-02; search extracts)
SRC = [
    ('vdem_v16', 'Coppedge, Gerring, Knutsen, Lindberg, Teorell et al., V-Dem Country-Year Dataset v16 (V-Dem Institute, University '
     'of Gothenburg, March 2026), via the vdemdata repository (vdeminstitute/vdemdata, release v16)',
     'https://github.com/vdeminstitute/vdemdata',
     'Capacity variables used under rubric G6 (v3.1): v2stfisccap (state fiscal source of revenue), v2stcritrecadm (criteria for '
     'appointment in the state administration), v2svstterr (territory under state control), read as percentiles among the '
     "year's independent states; e_civil_war (to 2006). Regime class (v2x_regime) never decides a grade. Subset kept in "
     'notes/source/vdem-v16-capacity-subset.csv (S378).'),
    ('ibn_battuta_gibb', 'Ibn Battuta, Travels in Asia and Africa 1325–1354, tr. H. A. R. Gibb (London, 1929), the visit to Mali '
     '(1352–1353), via the Fordham Internet Medieval Sourcebook and course extracts',
     'https://sourcebooks.fordham.edu/source/1354-ibnbattuta.asp',
     'Mali under Mansa Sulayman: travellers went unescorted for the safety of the roads; the sultan punished injustice without '
     'mercy; the goods of foreigners who died were held in trust. Supports Order and Law strong (S379 D3).'),
    ('iranica_data', 'Encyclopaedia Iranica, "DĀTA" (law), with F. R. Magdalene, "Judicial and legal systems ii. Achaemenid" (2009)',
     'https://iranicaonline.org/articles/data',
     "Darius I's inscriptions present the king's law (data) as holding the countries in order; the king's law was newly imposed "
     'in Babylonia beside local law; royal judges and recorded private litigation. Supports Law strong for P00085-02 (S379 D3).'),
    ('wang_jinping_2018', 'Jinping Wang, In the Wake of the Mongols: The Making of a New Social Order in North China, 1200–1600 '
     '(Harvard University Asia Center, 2018), publisher summary',
     'https://muse.jhu.edu/book/75208',
     'The Mongol conquest of north China (1211–1234) wiped out more than a third of the population. Supports Social welfare D for '
     'P00561-02 under G9/G9.2 (S379 D6).'),
    ('quah_singapore_2018', 'Jon S. T. Quah, "Why Singapore works: five secrets of Singapore\'s success", Public Administration '
     'and Policy 21(1) (2018); Britannica, "Singapore since 1990" (Goh Chok Tong succeeded Lee Kuan Yew in late 1990)',
     'https://doi.org/10.1108/PAP-06-2018-002',
     'An effective public bureaucracy and the Corrupt Practices Investigation Bureau minimised corruption; Lee Kuan Yew was '
     'succeeded by Goh Chok Tong on 28 November 1990. Supports Administration, Law and Succession strong (S379 D1).'),
    ('bti_mali_2014', 'Bertelsmann Stiftung, BTI 2014 Mali Country Report (HDI 0.344, rank 182 of 187) and BTI 2010 (life '
     'expectancy 54); Britannica, "Mali: Independent Mali" (Tuareg risings 2006 and 2007; the 2012 rebellion and coup)',
     'https://bti-project.org/fileadmin/api/content/en/downloads/reports/country_report_2014_MLI.pdf',
     'Mali ranked 175th of 187 in human development (BTI 2014 text); Tuareg rebellions 1990–1996, 2006 and 2007–2009 in the north. '
     'Supports Integration weak and Social welfare D for P01175-03 (S379 D1, D6).'),
    ('boussaid_shaba_2021', 'Farid Boussaid, "Brothers in Arms: Morocco\'s Military Intervention in Support of Mobutu of Zaire '
     'During the 1977 and 1978 Shaba Crises", The International History Review 43(1) (2021); Christian Science Monitor, '
     '"Bungle in the Jungle: How Zaire\'s Mobutu Failed" (19 May 1997)',
     'https://doi.org/10.1080/07075332.2020.1739113',
     'Moroccan troops (1977) and French and Belgian paratroopers (1978) defeated the Shaba invasions; civil servants living on '
     'pittances turned to extortion; Mobutu\'s fortune estimated at $4 billion in the mid-1980s; a CIA assessment ("Zaire: Incoherence and Decay in an Autocracy", '
     'CIA FOIA reading room 382551) records food shortages, inflation and deteriorating services. Supports Order ordinary, '
     'Administration and Law weak for P01163-09 (S379 D1, D2).'),
    ('undp_somalia_hdr_2001', 'UNDP, Human Development Report Somalia 2001 (Nairobi, 2001), as summarised in UN document '
     'DP/2002/29 and UN News (January 2002)',
     'https://digitallibrary.un.org/record/473873/files/DP_2002_29-EN.pdf',
     'HDI 0.284, among the five least developed countries; life expectancy 47; nearly a quarter of children die before five. '
     'Supports Social welfare D for P01343-01 (S379 D1).'),
    ('athens_411_britannica', 'Encyclopaedia Britannica, "Council of the Four Hundred"; PBS, "The Greeks: 411 BC"',
     'https://www.britannica.com/topic/Council-of-the-Four-Hundred',
     'The Four Hundred seized power in 411 BCE with soldiers; the fleet at Samos formed its own assembly; democracy was restored in '
     '410. Supports Succession weak for P00041-02 (S379 D4).'),
]
for sid, cit, url, note in SRC:
    d.add_source(sid, cit, url, TODAY, note)

DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
log = []


def anchor(no, scope, tests, src, gov, soc=None):
    """gov/soc: (grade, why_en, why_zh); soc None keeps the stored cell. tests: 'O A L S I' as + 0 -."""
    old = next(r for r in d.t['ratings'] if r['scope_id'] == scope)
    total = sum({'+': 1, '0': 0, '-': -1}[c] for c in tests.split())
    f = {k: old[k] for k in DIMS}
    for k in DIMS:
        f[f'{k}_why_en'], f[f'{k}_why_zh'] = old[f'{k}_why_en'], old[f'{k}_why_zh']
    f['note_en'], f['note_zh'] = anchor_note(no, tests, total, gov[0])
    for k, cell in (('gov', gov), ('soc', soc)):
        if cell is None:
            continue
        g, en, zh = cell
        assert len(en.split()) <= 25 and len(zh) <= 50, (scope, k, len(en.split()), len(zh))
        log.append((no, scope, k, old[k], g, tests if k == 'gov' else ''))
        f[k], f[f'{k}_why_en'], f[f'{k}_why_zh'] = g, en, zh
    d.set_rating(scope, source=src, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == scope)
    for q in ('dur', 'area', 'pop'):
        assert new[q] == old[q], (scope, q, old[q], new[q])
    return total


# ------------------------------------------------------------------ traceable reasons (Xuhui, S379 application: "label the reasons clearly")
# Each anchor row's note records its anchor number, the five tests, the G8.3 result and the decision behind its kept or changed grades.
REASON = {
 9: ("Kept Gov A (D3 a): Law strong, the king's data and royal judges (iranica_data).",
     '维持治理A（D3 a）：法令为强，王法（达塔）与王室法官（iranica_data）。'),
 10: ('Changed Gov A->B (D3 a): the Fourth Fitna (811-813) split the caliphate, Succession weak.',
      '治理A→B（D3 a）：第四次内战（811—813年）致哈里发国分裂，更替为弱。'),
 13: ('Changed Soc C->D (D6 a, G9.2): North China lost over a third of its people in the conquest ending 1234 (wang_jinping_2018).',
      '民生C→D（D6 a，G9.2）：至1234年征服结束，华北人口损失逾三分之一（wang_jinping_2018）。'),
 17: ("Kept Gov A (D3 a): Order and Law strong on Ibn Battuta's account of 1352 (ibn_battuta_gibb).",
      '维持治理A（D3 a）：据伊本·白图泰1352年记述，秩序与法令为强（ibn_battuta_gibb）。'),
 19: ('Changed Gov S->B (D4 a): the 411 BCE coup split Athens and the fleet at Samos, Succession weak; S needs A first.',
      '治理S→B（D4 a）：前411年政变致雅典与萨摩斯舰队分立，更替为弱；评S须先达A。'),
 23: ('Kept Gov S (D5 a): Administration read strong on census, registration and fiscal capacity despite V-Dem merit (18th pct).',
      '维持治理S（D5 a）：虽V-Dem择优程度仅第18百分位，据普查、登记与财政能力判行政为强。'),
 25: ('Changed Gov A->B (D3 a): Law ordinary, customary rules under inspectors without written code or courts.',
      '治理A→B（D3 a）：法令一般，习惯法由巡察官执行，无成文法典与法庭。'),
 27: ('Added as modern anchor 27, effective autocracy (D1 a); Gov A and Soc A kept.',
      '新增现代锚点27：有效之威权政体（D1 a）；治理A、民生A维持。'),
 28: ('Added as modern anchor 28, weak democracy (D1 a). Changed Gov B->C (elections give Succession only); Soc C->D (D6 a: HDI 175th of 187).',
      '新增现代锚点28：脆弱之民主政体（D1 a）。治理B→C（选举仅计更替一项）；民生C→D（D6 a：人类发展指数第175/187位）。'),
 29: ('Added as modern anchor 29, predatory personal regime (D1 a). Changed Gov D->C (D2 a: Order ordinary, Shaba invasions repelled); Soc D kept.',
      '新增现代锚点29：掠夺型个人统治（D1 a）。治理D→C（D2 a：秩序一般，沙巴入侵被击退）；民生D维持。'),
 30: ('Added as modern anchor 30, collapsed state (D1 a); Gov D and Soc D kept.',
      '新增现代锚点30：崩溃之国家（D1 a）；治理D、民生D维持。'),
}
ZT = {'O': '秩', 'A': '行', 'L': '法', 'S': '更', 'I': '整'}


def anchor_note(no, tests, total, g):
    t = tests.split()
    en_t = ' '.join(f'{k}{v}' for k, v in zip('OALSI', t))
    zh_t = ' '.join(f'{ZT[k]}{v}' for k, v in zip('OALSI', t))
    r_en, r_zh = REASON.get(no, ('Grades kept (D5 a); Governance line re-worded to the tests (G7).',
                                 '等级维持（D5 a）；治理理由改写为五项检验（G7）。'))
    s_en = ' plus the S test' if g == 'S' else ''
    s_zh = '，并合乎S检验' if g == 'S' else ''
    en = (f'Rubric anchor no. {no} (docs/rating-rubric.md §5, v3.1): grades and lines fixed there. S379 R3: Governance tests '
          f'{en_t} (+ strong, 0 ordinary, - weak; total {total:+d}) -> {g} by G8.3{s_en}. {r_en}')
    zh = (f'评级标尺锚点{no}（docs/rating-rubric.md §5，v3.1）：等级与理由以该处为准。S379 R3：治理五项 {zh_t}'
          f'（+强、0一般、-弱；合计{total:+d}），按G8.3为{g}{s_zh}。{r_zh}')
    return en, zh


E = 'enwiki'
# ------------------------------------------------------------------ D3, D4, D5, D6 a: the 26 anchors (tests O A L S I)
A = [
 (1, 'P00124-02', '+ + + 0 +', E,
  ('A', 'Order and integration: commanderies from Korea to the Hexi corridor; administration: county officials and xiaolian '
        'recruitment; law: codified Han statutes.',
   '秩序与整合：郡县自朝鲜至河西；行政：郡县官吏与察举孝廉；法令：汉律成文。'), None),
 (2, 'P00266-05', '+ + + 0 +', E,
  ('A', 'Administration: Three Departments, examinations, registers; law: the Tang Code; order until 755; the palace coups of 710 '
        'and 713 left the state whole.',
   '行政：三省六部、科举、户籍；法令：《唐律疏议》；755年前秩序安定；710、713年政变未致国裂。'), None),
 (3, 'P00426-02', '+ + + + 0', E,
  ('A', 'Administration: examination bureaucracy under civilian control; law: the Song Xingtong; order and succession: no '
        'internal war, orderly accessions.',
   '行政：科举官僚、文官治国；法令：《宋刑统》；秩序与更替：无内战，皇位传承有序。'), None),
 (4, 'P00681-01', '+ + + 0 +', E,
  ('A', 'Law: Gyeongguk daejeon (1485); administration: examination bureaucracy and land survey; order: no internal war '
        'before 1592; princes\' strifes settled.',
   '法令：《经国大典》（1485年）；行政：科举官僚与量田；秩序：1592年前无内战；王子之乱得以平息。'), None),
 (5, 'P00544-02', '+ 0 + + 0', E,
  ('B', 'Law: the Goseibai Shikimoku (1232); order and succession: Hōjō regents in orderly line; administration shared with the '
        'court, jitō autonomous.',
   '法令：《御成败式目》（1232年）；秩序与更替：北条执权相承有序；行政与朝廷分治，地头自主。'), None),
 (6, 'P00188-04', '0 0 0 0 0', E,
  ('C', 'All five tests ordinary: Xianbei clan leadership with borrowed Chinese titles, a small core held, little regular '
        'administration.',
   '五项皆一般：鲜卑部族统治，借用汉式官号，据守小片核心，常规行政薄弱。'), None),
 (7, 'P00105-02', '+ + + 0 +', E,
  ('A', 'Integration and administration: viceroys and dhamma officials across the subcontinent; law: edicts proclaimed in '
        'several scripts; order after Kalinga.',
   '整合与行政：省督与正法官遍及次大陆；法令：敕令以多种文字颁行；羯陵伽之后秩序安定。'), None),
 (8, 'P00782-02', '+ + + 0 +', E,
  ('A', 'Administration: mansabdari ranks and zabt survey; law: qazi courts, Fatawa-e-Alamgiri; succession wars settled without '
        'breaking the empire.',
   '行政：曼萨布达尔品级与扎布特丈量；法令：卡齐法庭、《阿拉姆吉尔法典》；继承战争未致帝国分裂。'), None),
 (9, 'P00085-02', '+ + + 0 +', 'enwiki;iranica_data',
  ('A', "Law: the king's data and royal judges, Egyptian law redacted; administration: satrapies, Royal Road; revolts in Ionia "
        'and Egypt suppressed.',
   '法令：王法（达塔）与王室法官，编订埃及法律；行政：行省与御道；伊奥尼亚、埃及叛乱均被平定。'), None),
 (10, 'P00313-02', '0 + + - +', E,
  ('B', 'Administration: diwans and the vizierate; law: qadi courts; succession weak: the Fourth Fitna (811–813) split the '
        'caliphate.',
   '行政：迪万与维齐尔；法令：卡迪法庭；更替为弱：第四次内战（811—813年）致哈里发国分裂。'), None),
 (11, 'P00621-02', '+ + + 0 +', E,
  ('A', "Administration: devshirme-trained officials and timar registers; law: Suleiman's kanun and kadi courts; fratricide "
        'kept succession unbroken.',
   '行政：德夫希尔梅官员与蒂马尔册籍；法令：苏莱曼法典与卡迪法庭；手足相残而继承未断。'), None),
 (12, 'P00201-02', '0 - 0 0 0', E,
  ('C', "Administration weak: a tribal confederation with little regular administration; order, law, succession and "
        'integration ordinary for the steppe.',
   '行政为弱：部落联盟，常规行政薄弱；秩序、法令、更替与整合属草原一般水平。'), None),
 (13, 'P00561-02', '+ + 0 - +', E,
  ('B', 'Administration: census, yam relays, darughachi; integration from Korea to Rus; succession weak: kurultai disputes '
        '(1241–1251) paralysed the empire.',
   '行政：户籍、驿站、达鲁花赤；整合自高丽至罗斯；更替为弱：1241—1251年汗位之争致帝国瘫痪。'),
  ('D', 'Conquest losses: North China lost over a third of its people by 1234; Baghdad sacked (1258).',
   '征服之损：至1234年华北人口损失逾三分之一；巴格达遭洗劫（1258年）。')),
 (14, 'P00002-01', '+ + 0 + +', E,
  ('A', 'Administration: vizier, nomarchs and a regular cattle census over the whole valley; order and succession unbroken '
        'through two dynasties.',
   '行政：维齐尔、诺姆长与定期牲畜普查遍及全河谷；秩序与更替历两王朝未断。'), None),
 (15, 'P00005-01', '- - 0 - -', E,
  ('D', 'Order, administration, succession and integration weak: many short reigns at Memphis, nomarchs independent, authority '
        'in name only.',
   '秩序、行政、更替与整合皆弱：孟菲斯诸王在位短暂，诺姆长自立，权威名存实亡。'), None),
 (16, 'P00152-07', '+ + 0 0 0', E,
  ('B', 'Order and administration: a king of kings with coinage and tribute from sub-kings; law and integration ordinary: '
        'sub-kings kept wide autonomy.',
   '秩序与行政：万王之王，铸币并收诸王贡赋；法令与整合一般：附属诸王自主较大。'), None),
 (17, 'P00582-02', '+ + + 0 +', 'enwiki;ibn_battuta_gibb',
  ('A', 'Order and law: Ibn Battuta found roads safe and injustice punished (1352); administration: farba governors; the 1360 '
        'dispute settled.',
   '秩序与法令：伊本·白图泰见道路安全、不公必惩（1352年）；行政：法尔巴总督；1360年争位平息。'), None),
 (18, 'P00542-07', '+ + 0 - +', E,
  ('B', 'Administration: palace and town chiefs under the Oba; order held across the kingdom; succession weak: contested '
        'accessions.',
   '行政：奥巴之下宫廷与城镇酋长；全境秩序维持；更替为弱：王位常有争夺。'),
  ('B', 'Planned capital with organised guilds; limited evidence beyond it.', '都城规划有序、行会组织完善；城外证据有限。')),
 (19, 'P00041-02', '+ + + - +', 'enwiki;athens_411_britannica',
  ('B', "Law: written laws and popular courts; administration: allotted magistrates; succession weak: the 411 coup split "
        'Athens and the fleet at Samos.',
   '法令：成文法与民众法庭；行政：抽签官职；更替为弱：411年政变致雅典与萨摩斯舰队分立。'), None),
 (20, 'P00142-01', '+ + + 0 +', E,
  ('A', 'Order: two centuries of Pax Romana; administration and law: provincial governors, jurists; succession contested in '
        '69 but unbroken.',
   '秩序：两百年罗马和平；行政与法令：行省总督与法学家；69年继承之争而国未裂。'), None),
 (21, 'P00297-02', '+ + + + 0', E,
  ('A', 'Succession: orderly doge elections for three centuries; administration and law: salaried magistracies, courts; Crete '
        'and Zara revolts.',
   '更替：三百年间总督选举有序；行政与法令：领薪官职与法庭；克里特、扎达尔屡叛。'), None),
 (22, 'P00812-02', '+ + + 0 +', E,
  ('A', 'Administration and law: provincial States, excise and courts; order held; 1672 crisis passed without breaking the '
        'Union.',
   '行政与法令：各省议会、消费税与法庭；秩序维持；1672年危机而联省未裂。'), None),
 (23, 'P00859-04', '+ + + + 0', 'enwiki;vdem_v16',
  ('S', 'Order, law and succession strong; census, registration and inspectorates; Westminster model and common law copied '
        'across continents.',
   '秩序、法令与更替皆强；人口普查、登记与监察制度；威斯敏斯特模式与普通法为各大洲效仿。'), None),
 (24, 'P01087-04', '+ + 0 0 +', E,
  ('B', 'Planning bureaucracy and order across the Union (administration, order, integration); the 1953 struggle and late-Stalin '
        'purges kept succession and law ordinary.',
   '计划官僚体系与全境秩序（行政、秩序、整合）；1953年权力斗争与斯大林晚期清洗使更替与法令仅属一般。'), None),
 (25, 'P00715-02', '+ + 0 0 +', E,
  ('B', 'Administration and integration: decimal hierarchy, quipu census, mitma resettlement; law ordinary: customary rules under '
        'inspectors, no courts.',
   '行政与整合：十进制层级、结绳户籍、移民制度；法令一般：习惯法由巡察官执行，无法庭。'), None),
 (26, 'P01174-04', '+ 0 0 + 0', 'enwiki;vdem_v16',
  ('B', 'Succession: peaceful transfers in 2000, 2008, 2016 and 2024; order: no civil war; administration middling (V-Dem '
        'capacity about the median).',
   '更替：2000、2008、2016、2024年和平交接；秩序：无内战；行政：V-Dem能力居中。'), None),
]

# ------------------------------------------------------------------ D1, D2 a: the four modern anchors (27–30)
M = [
 (27, 'P01207-04', '+ + + + +', 'enwiki;quah_singapore_2018;vdem_v16',
  ('A', 'Order: no insurgency; administration: merit civil service (V-Dem 99th percentile); law: CPIB; orderly succession '
        'to Goh (1990).',
   '秩序：无叛乱；行政：择优文官（V-Dem第99百分位）；法令：贪污调查局；1990年交接予吴作栋。'),
  ('A', 'Public housing for most citizens (HDB); the Central Provident Fund.', '多数国民住组屋（建屋局）；中央公积金。')),
 (28, 'P01175-03', '0 - 0 + -', 'enwiki;bti_mali_2014;vdem_v16',
  ('C', 'Succession strong (1992, 2002 elections); administration weak (V-Dem fiscal 18th percentile); integration weak: '
        'Tuareg risings, north outside control.',
   '更替强：1992、2002年选举；行政弱：V-Dem财政第18百分位；整合弱：北部图阿雷格起事失控。'),
  ('D', 'HDI 175th of 187 (2011); life expectancy about 54.', '人类发展指数居187国第175位（2011年）；预期寿命约54岁。')),
 (29, 'P01163-09', '0 - - 0 0', 'enwiki;boussaid_shaba_2021;vdem_v16',
  ('C', 'Administration and law weak: unpaid officials extorting, revenue diverted to Mobutu; order held, Shaba invasions '
        'repelled with foreign troops.',
   '行政与法令为弱：官员欠薪而勒索，财政流入蒙博托私囊；秩序维持，沙巴入侵赖外军击退。'),
  ('D', "Food shortages and failing services (CIA assessment); civil servants' pay fell to pittances.",
   '粮食短缺、公共服务衰败（中情局评估）；公务员薪俸微薄难以为生。')),
 (30, 'P01343-01', '- - - 0 -', 'enwiki;undp_somalia_hdr_2001;vdem_v16',
  ('D', 'Order, administration, law and integration weak: warlords held most of Mogadishu; no revenue; V-Dem territory control '
        '35 %.',
   '秩序、行政、法令与整合皆弱：军阀据摩加迪沙大部；无财政收入；V-Dem国家控制领土35%。'),
  ('D', 'HDI 0.284, among the five lowest; life expectancy 47; nearly a quarter of children died before five.',
   '人类发展指数0.284，居末五位；预期寿命47岁；近四分之一儿童五岁前夭折。')),
]

RULE = {5: 'S', 4: 'A', 3: 'B', 2: 'B'}
def rule(tests):
    t = tests.split(); total = sum({'+': 1, '0': 0, '-': -1}[c] for c in t); weak = t.count('-')
    if t[0] == '-':
        return 'D' if total <= -2 else 'C'
    if total >= 4 and weak == 0:
        return 'A'
    if total >= 2:
        return 'B'
    return 'C'

for no, scope, tests, src, gov, soc in A + M:
    total = anchor(no, scope, tests, src, gov, soc)
    r = rule(tests)
    # S needs A by the rule plus the S test (UK only); every other grade follows the rule
    assert gov[0] == r or (gov[0] == 'S' and r == 'A'), (no, scope, tests, r, gov[0])

print('S379: anchors rewritten:', len(A) + len(M))
for no, scope, k, a, b, t in log:
    if a != b:
        print(f'  {no:>2} {scope} {k}: {a} -> {b}  {t}')
d.save()
