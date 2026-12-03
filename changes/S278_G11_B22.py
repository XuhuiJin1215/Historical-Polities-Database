"""S278 — S3-G11-B22: Spain, Portugal and Andorra from 1873: the First Spanish Republic (P01036), the Restoration kingdom (P01037), the Second
Republic (P01099), the Spanish State (P01106), the Kingdom of Spain from 1975 (P01257), the Portuguese Republic (P01059) and the Co-principality of
Andorra (P00606) (standards v1.58; S250 screening, batch plan B22). Every ruler row checked against the English Wikipedia lists ("List of prime
ministers of Spain", "List of presidents of Portugal", "List of prime ministers of Portugal", "List of co-princes of Andorra", "Head of Government of
Andorra") and WorldStatesmen "Spain" (Spain.html), "Portugal" (Portugal.htm) and "Andorra" (Andorra.html), read in the built-in browser
(2026-11-23); spans, re-phasing, dated attributes, codes, per-phase measures, events, flags, names, relations, administrations (W10), crosswalk
(Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S278). Report notes/sessions/2026-11-23-S278-G11-B22.md. Templates: changes/S277_G11_B21.py, changes/S273_G11_B19a.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Andorra before the constitution of 1993 (S250 §7): 'a' a polity from the paréage of 1278 (the co-princes are Andorra's own sovereigns under
     the paréages, the French co-prince acting as its own head of state is agency, I2 T1 as the standards already read it; the Consell de la Terra
     from 1419 governed and taxed the valleys and Andorra stayed neutral in its neighbours' wars) | 'b' a polity from 1993 only, with 1278–1993
     recorded (I1: the co-princes conducted its relations and defence).
  D2 Andorra 1812–1814: 'a' a gap (Napoleon's decree of 26 January 1812 annexed Catalonia with Andorra to the French Empire as part of the
     department of Sègre, the French status of co-ruler unconfirmed, until the French collapse and the Treaty of Paris, 1814) | 'b' inside the
     span (the valleys' council kept meeting; the annexation was never published in the Bulletin des lois).
  D3 The Carlist state of Carlos VII (1872/1873–1876; not screened): 'a' rival-claimant rows of the Spanish polities (S273 call: rival
     governments that keep the monarchy's name and order are rows, not polities; S217 R3 a) | 'b' a polity 1873–1876 (Estella, Oñate).

Run from the repo root:  python changes/S278_G11_B22.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S278')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
SE = 'reg.south_europe'
R1, RES, R2, FRA_, ESP, POR, AND = 'P01036', 'P01037', 'P01099', 'P01106', 'P01257', 'P01059', 'P00606'
CAST, PKG, ARAG, FEMP, FREP, FR3, FR4, FR5, VICHY = 'P00579', 'P00528', 'P00539', 'P00920', 'P00904', 'P01033', 'P01115', 'P01157', 'P02099'
TAG = ('S3-G11-B22 (S278): ', 'S3-G11-B22（S278）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, HOG, HOS, RIV = 'monarch', 'regent', 'head_of_government', 'head_of_state', 'rival_claimant'
PM_S, PM_Z, PRES, KING = 'title.prime_minister_shouxiang', 'title.prime_minister', 'title.president', 'title.king'
EPI, FCP = 'title.episcopal_co_prince', 'title.french_co_prince'
PROV = 'title.president_of_the_provisional_government_linshizhengfuzhuxi'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LE=('enwiki_spain_b22', 'English Wikipedia, "List of prime ministers of Spain" (rendered tables), "First Spanish Republic", "Restoration (Spain)", '
        '"Second Spanish Republic", "Francoist Spain", "Spain", "Demographics of Spain", "Flag of Spain" and the event articles (read through the API '
        'in the built-in browser, S278)', 'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Spain',
        'The heads of government with their cabinets and the heads of state beside them, from the Provisional Government of 1868 to Sánchez III '
        '(2023); the Republic of 1873–1874 with its Presidents of the Executive Power; the Regency Ministry of Cánovas (31 December 1874); the '
        'Second Republic and the Nationalist and Francoist governments; the population series 1858–2024; the flags of 1873, 1875, 1931, 1936–1945, '
        '1945, 1977 and 1981.'),
    LP=('enwiki_portugal_b22', 'English Wikipedia, "List of presidents of Portugal", "List of prime ministers of Portugal" (rendered tables), "Portugal", '
        '"First Portuguese Republic", "Ditadura Nacional", "Estado Novo (Portugal)", "Demographics of Portugal", "Flag of Portugal" and the event '
        'articles (read through the API in the built-in browser, S278)', 'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Portugal',
        'The presidents from Teófilo Braga (5 October 1910) to António José Seguro (9 March 2026), with the ministries that held the presidency ex '
        'officio; the prime ministers from Braga to Montenegro (2 April 2024); the population series 1886–2025; the flag presented 1 December 1910 '
        'and decreed 19 June 1911.'),
    LA=('enwiki_andorra_b22', 'English Wikipedia, "List of co-princes of Andorra", "Head of Government of Andorra", "Andorra", "History of Andorra", '
        '"Demographics of Andorra", "Flag of Andorra", "Sègre (department)", "French departments of Catalonia" (read through the API in the built-in '
        'browser, S278)', 'https://en.wikipedia.org/wiki/List_of_co-princes_of_Andorra',
        'The bishops of Urgell and the counts of Foix, kings of Navarre and France and French heads of state as co-princes from the paréage of 1278; '
        'the annexations to Aragon (1396, 1512–1513) and to the French Empire (1812–1813, the department of Sègre, created 26 January 1812); the '
        'French renunciation 1793–1806; the Consell de la Terra (1419), the New Reform (1866), the French occupation of 1933, Skossyreff (1934), the '
        'Executive Council (1982) and the constitution of 1993; 467.63 km² and 79,034 people (2021).'),
    WA=('worldstatesmen_andorra_b22', 'WorldStatesmen.org, "Andorra" (Andorra.html: chronology, co-princes, vicars, syndics, heads of government) (read in '
        'the built-in browser, S278)', 'https://www.worldstatesmen.org/Andorra.html',
        'The condominium of the paréage (8 September 1278, ratified 1282, amended 1288); occupied by Aragon 1396 and 1512–1513; the Consell de la Terra '
        '(11 February 1419); the counts of Foix to 20 October 1620, then the kings of France; the French renunciation 22 August 1793 – 27 March '
        '1806; Andorra incorporated into French-occupied Catalonia 26 January 1812 – 1814, the status of the French co-ruler unconfirmed; the former '
        'status confirmed by the Treaty of Paris (30 May 1814); the Consell General (31 May 1866); French gendarmes 1933, 1936–1940 and 1944–1945; '
        'Pétain styled co-prince (24 September 1940); the Principality (4 May 1993). The bishops of Urgell with days and vacancies; the heads of '
        'government from 8 January 1982.'),
    AR=('archontology_andorra_b22', 'Archontology.org, "Andorra: French co-princes 1806–" (notes on the imperial decree of 27 March 1806 and the incorporation '
        'of 26 January 1812) (read through a search extract, S278)', 'https://www.archontology.org/nations/andorra/00_1806_td_fr.php',
        'An imperial decree of 27 March 1806 restored France\'s representative in Andorra and the tribute without naming the co-ruler; after the '
        'incorporation of Andorra into Catalonia (26 January 1812) as a territory occupied by the French army, the status of the French co-ruler '
        'remained unconfirmed.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
WE, WP = 'worldstatesmen_spain', 'worldstatesmen_portugal'          # added in S273; re-read 2026-11-23 for the years after 1873 and 1910
SS = ';'.join((W, LE, WE))
SP_ = ';'.join((W, LP, WP))
SA = ';'.join((W, LA, WA))


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs((2026 if e in ('', None) else int(e)) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2 a): a change of government type', '强制分界（Ph2 a）：政体更替')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n >= 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': '' if e in ('', None) else str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ date notes (S272 mini-format): 'D.M.Y', 'M.Y', 'Y', ranges with '–', terms with '; '
MON_EN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
def _tok(t, fill=()):
    if t in ('present', ''):
        return ('present', '至今', [])
    c = t.startswith('c'); t = t[1:] if c else t
    q = '?' in t; t = t.replace('?', '')
    parts = t.split('.')
    if fill and len(parts[-1]) < 3:
        parts = parts + list(fill[len(parts):])
    y = parts[-1]; m = parts[-2] if len(parts) >= 2 else ''; dd = parts[-3] if len(parts) >= 3 else ''
    def mon(x, zh):
        if not x:
            return ''
        if zh:
            return f'{x}月'
        return '/'.join(MON_EN[int(v) - 1] for v in x.split('/'))
    en = ' '.join(v for v in (dd, mon(m, False), y) if v)
    zh = f'{y}年' + (mon(m, True) if m else '') + (f'{dd}日' if dd else '')
    return ('c. ' if c else '') + en + ('?' if q else ''), ('约' if c else '') + zh + ('？' if q else ''), parts
def _rng(r):
    if '–' not in r:
        return _tok(r)[:2]
    a, b = r.split('–')
    be, bz, bp = _tok(b)
    ae, az, _ = _tok(a, bp)
    return f'{ae} – {be}', f'{az}—{bz}'
def D(s):
    if s in ('', None):
        return 'not listed', '未列'
    out = [_rng(t.strip()) for t in s.split(';')]
    return '; '.join(o[0] for o in out), '；'.join(o[1] for o in out)
def N(wiki, ws='=', xen='', xzh='', wsname='WorldStatesmen'):
    we, wz = D(wiki)
    if ws is None:
        en, zh = f'enwiki list: {we}', f'英文维基列表：{wz}'
    else:
        se, sz = (we, wz) if ws == '=' else D(ws)
        en, zh = f'enwiki list: {we}; {wsname}: {se}', f'英文维基列表：{wz}；{wsname}：{sz}'
    return en + (f'. {xen}' if xen else ''), zh + (f'。{xzh}' if xzh else '')


# ------------------------------------------------------------------ 0. vocabulary
def g_(x):
    return f'{float(x):g}'
d.set_term('places', 'place.andorra_la_vella', lat=g_('42.5063'), lon=g_('1.5218'), wikidata='Q1863', source=W,
           reason='coordinates and QID from the enwiki API "Andorra la Vella" (S278)')
d.add_term('titles', id='title.president_of_the_executive_power', en='President of the Executive Power', zh='行政权力主席',
           note_en='Presidente del Poder Ejecutivo: head of state and government of the Spanish Republic of 1873–1874',
           note_zh='西班牙1873—1874年共和国之国家与政府首脑', gender='n', rank_note='', source=W)
d.add_term('titles', id='title.president_of_the_national_defence_junta', en='President of the National Defence Junta', zh='国防洪他主席',
           note_en='Presidente de la Junta de Defensa Nacional: head of the Nationalist military junta at Burgos (24 July – 1 October 1936)',
           note_zh='布尔戈斯国民军军政府之首脑（1936年7月24日—10月1日）', gender='n', rank_note='', source=W)

# ------------------------------------------------------------------ 1. polities and spans
d.set_polity(R1, source=SS, enwiki='First Spanish Republic', wikidata='Q497777', present_day_codes='ESP')
assert [(s['start'], s['end']) for s in d.spans(R1)] == [('1873', '1874')]
d.set_span(R1, 1, start_precision=X, end_precision=X, certainty=C, source=SS,
           note_en=TAG[0] + 'The (First) Spanish Republic, proclaimed by the Cortes in joint session after Amadeo I abdicated (11 February 1873), a change of '
           'state form (R1). The federal constitution drafted in 1873 was never adopted; the cantonal rising (from 12 July 1873) and the Carlist war '
           'divided the country. After General Pavía dissolved the Cortes (3 January 1874), Francisco Serrano governed the same republic as President of '
           'the Executive Power without a constitution (v1.9: a phase). Ends with Martínez Campos\'s pronunciamiento at Sagunto (29 December 1874) and the '
           'proclamation of Alfonso XII (WorldStatesmen: the monarchy restored 29 December 1874; Serrano to 30 December). Carlos VII\'s Carlist state in '
           'Navarre and the Basque provinces is entered as a rival claimant (D3 a).',
           note_zh=TAG[1] + '（第一）西班牙共和国，阿马德奥一世退位后由议会两院联席会议宣告成立（1873年2月11日），国家形态变更（R1）。1873年起草之联邦宪法从未通过；'
           '州郡起义（1873年7月12日起）与卡洛斯派战争使国家分裂。帕维亚将军解散议会（1874年1月3日）后，弗朗西斯科·塞拉诺以行政权力主席身份无宪法统治同一共和国'
           '（v1.9：阶段）。1874年12月29日马丁内斯·坎波斯在萨贡托发动军事宣言、拥立阿方索十二世而止（WorldStatesmen：1874年12月29日君主制复辟；塞拉诺至12月30日）。'
           '卡洛斯七世在纳瓦拉与巴斯克诸省之卡洛斯派国家记为对立王位主张者（D3 a）。')

d.set_polity(RES, source=SS, enwiki='Restoration (Spain)', wikidata='Q1044536', present_day_codes='ESP')
assert [(s['start'], s['end']) for s in d.spans(RES)] == [('1874', '1931')]
d.set_span(RES, 1, start_precision=X, end_precision=X, certainty=C, source=SS,
           note_en=TAG[0] + 'The Spanish Monarchy of the Restoration, from the proclamation of Alfonso XII at Sagunto (29 December 1874; Cánovas\'s Regency '
           'Ministry from 31 December, the king in Madrid 14 January 1875), son of the deposed Isabella II. The gap since 1873 is short, but the new '
           'constitutional order of 1876 makes it a separate polity (§3.4; `restoration_of` Bourbon Spain, P00579). The Carlist war ended in February 1876. '
           'Primo de Rivera\'s dictatorship (1923–1930) and Berenguer\'s and Aznar\'s governments by decree (1930–1931) ruled under the same king (a phase). '
           'Ends when the republicans won the cities in the municipal elections (12 April 1931), the Republic was proclaimed and Alfonso XIII left the '
           'country (14 April 1931).',
           note_zh=TAG[1] + '复辟时期之西班牙君主国，自被废之伊莎贝拉二世之子阿方索十二世于萨贡托被拥立（1874年12月29日；12月31日起卡诺瓦斯之摄政内阁，国王1875年1月'
           '14日抵马德里）起算。距1873年之中断虽短，然1876年新宪政秩序使其成为独立政体（§3.4；`restoration_of`波旁西班牙，P00579）。卡洛斯派战争于1876年2月结束。'
           '普里莫·德·里韦拉独裁（1923—1930年）及贝伦格尔、阿斯纳尔之敕令统治（1930—1931年）均在同一国王之下（阶段）。1931年4月12日市镇选举共和派赢得各城市，'
           '4月14日宣告共和、阿方索十三世离国而止。')

d.set_polity(R2, source=SS, enwiki='Second Spanish Republic', wikidata='Q178038', present_day_codes='ESP')
assert [(s['start'], s['end']) for s in d.spans(R2)] == [('1931', '1939')]
d.set_span(R2, 1, start_precision=X, end_precision=X, certainty=C, source=SS,
           note_en=TAG[0] + 'The (Second) Spanish Republic, proclaimed on 14 April 1931 after the municipal elections and Alfonso XIII\'s departure (R1); the '
           'Provisional Government ruled until the constitution of 9 December 1931 and the election of Alcalá-Zamora as president. From July 1936 the '
           'Nationalist Spanish State (P01106) was a rival polity in the civil war; the government moved to Valencia (6 November 1936) and Barcelona (31 '
           'October 1937). Ends with the Nationalist victory (Madrid 28 March, Valencia 30 March, the war declared over 1 April 1939); Casado\'s National '
           'Defence Council (5 March 1939) lasted under a month. Nominal end: 1977 (the government in exile, dissolved after the elections of June 1977).',
           note_zh=TAG[1] + '（第二）西班牙共和国，市镇选举后阿方索十三世离国，于1931年4月14日宣告（R1）；临时政府执政至1931年12月9日宪法颁布、阿尔卡拉-萨莫拉当选总统。'
           '1936年7月起国民军之西班牙国（P01106）为内战中之对立政体；政府迁往巴伦西亚（1936年11月6日）与巴塞罗那（1937年10月31日）。国民军胜利（3月28日马德里、'
           '3月30日巴伦西亚陷落，1939年4月1日宣布战争结束）而止；卡萨多之国防委员会（1939年3月5日）不足一月。名义终止：1977年（流亡政府，1977年6月大选后解散）。')

d.set_polity(FRA_, source=SS, enwiki='Francoist Spain', wikidata='Q13474305', present_day_codes='ESP')
assert [(s['start'], s['end']) for s in d.spans(FRA_)] == [('1936', '1975')]
d.set_span(FRA_, 1, start_precision=X, end_precision=X, certainty=C, source=SS,
           note_en=TAG[0] + 'The Spanish State (Estado Español), from the military rising (17–18 July 1936) and the National Defence Junta at Burgos (24 July '
           '1936), which named Franco head of state (1 October 1936): a rival polity of the Republic until 1939, held by its own army and administration, '
           'a new state order in the claim to all Spain (S217 R3 a), unlike Joseph Bonaparte\'s French-installed kingdom (1808–1813), which is not counted '
           '(I2 T3). German and Italian forces fought for it by agreement. The Law of Succession (1947) declared Spain a kingdom with Franco as head of state '
           'for life (a phase, v1.4). Ends with Franco\'s death (20 November 1975) and the proclamation of Juan Carlos I (22 November 1975).',
           note_zh=TAG[1] + '西班牙国，自军事起事（1936年7月17—18日）及布尔戈斯国防洪他（1936年7月24日）任命佛朗哥为国家元首（1936年10月1日）起算：至1939年为共和国之'
           '对立政体，以本国军队与行政维持，以新国家秩序主张全西班牙（S217 R3 a），与法国扶立之约瑟夫·波拿巴王国（1808—1813年，依I2 T3不计入）不同。德意军队依约为之作战。'
           '1947年《继承法》宣布西班牙为王国、佛朗哥为终身国家元首（阶段，v1.4）。1975年11月20日佛朗哥去世、11月22日胡安·卡洛斯一世即位而止。')

d.set_polity(ESP, source=SS, enwiki='Spain', wikidata='Q29', present_day_codes='ESP')
assert [(s['start'], s['end']) for s in d.spans(ESP)] == [('1975', '')]
d.set_span(ESP, 1, start_precision=X, certainty=C, source=SS,
           note_en=TAG[0] + 'The Kingdom of Spain, from the proclamation of Juan Carlos I (22 November 1975), grandson of Alfonso XIII: a monarchy restored after '
           'more than 25 years (§3.3; `restoration_of` P01037) and separate from the Spanish State by the new constitutional order of the transition, the Law '
           'for Political Reform (approved by referendum, 15 December 1976) and the Constitution of 1978 (in force 29 December 1978) (§3.4).',
           note_zh=TAG[1] + '西班牙王国，自阿方索十三世之孙胡安·卡洛斯一世即位（1975年11月22日）起算：中断逾25年后复辟之君主制（§3.3；`restoration_of` P01037），'
           '并因民主过渡之新宪政秩序——《政治改革法》（1976年12月15日公投通过）与1978年宪法（1978年12月29日生效）——而与西班牙国分立（§3.4）。')

d.set_polity(POR, source=SP_, enwiki='Portugal', wikidata='Q45', present_day_codes='PRT')
assert [(s['start'], s['end']) for s in d.spans(POR)] == [('1910', '')]
d.set_span(POR, 1, start_precision=X, certainty=C, source=SP_,
           note_en=TAG[0] + 'The Portuguese Republic, from the revolution of 5 October 1910 that overthrew Manuel II (R1). The Provisional Government (1910–1911), '
           'the First Republic under the constitution of 1911, the military dictatorship (28 May 1926), the Estado Novo (constitution of 1933), the Carnation '
           'Revolution (25 April 1974) and the constitution of 1976 are phases of one republic (v1.9). The Monarchy of the North (January–February 1919) is '
           'recorded in X1031. The colonies counted to the republic until their independence (1974–1975; Macau to 1999) (§7b).',
           note_zh=TAG[1] + '葡萄牙共和国，自1910年10月5日革命推翻曼努埃尔二世（R1）起算。临时政府（1910—1911年）、1911年宪法下之第一共和国、军事独裁（1926年5月28日）、'
           '新国家（1933年宪法）、康乃馨革命（1974年4月25日）与1976年宪法均为同一共和国之阶段（v1.9）。北方君主国（1919年1—2月）记于X1031。殖民地计入共和国至其独立'
           '（1974—1975年；澳门至1999年）（§7b）。')

d.set_polity(AND, source=SA, enwiki='Andorra', wikidata='Q228', present_day_codes='AND', founder_en='Pere d\'Urtx and Roger-Bernard III',
             founder_zh='佩雷·德·乌尔蒂斯与罗热-贝尔纳尔三世')
assert [(s['start'], s['end']) for s in d.spans(AND)] == [('1278', '')]
d.add_gap(AND, last_year=1812, resume_year=1814, source=';'.join((W, LA, WA, AR)),
          reason_en='Napoleon\'s decree of 26 January 1812 annexed Catalonia with Andorra to the French Empire (department of Sègre) (D2 a)',
          reason_zh='拿破仑1812年1月26日敕令将加泰罗尼亚连同安道尔并入法兰西帝国（塞格雷省）（D2 a）')
d.set_span(AND, 1, start_precision=X, end_precision=X, certainty=C, source=';'.join((W, LA, WA)),
           note_en=TAG[0] + 'The Valleys of Andorra, a co-principality from the paréage of 8 September 1278 (amended 1288), by which the Count of Foix and the '
           'Bishop of Urgell shared sovereignty, each represented by a vicar and taking tribute in alternate years (D1 a: the co-princes are Andorra\'s own '
           'sovereigns, and the French co-prince acting as its head of state is agency, I2 T1). The Consell de la Terra (11 February 1419) governed and '
           'taxed the parishes; the valleys stayed neutral in the wars of their neighbours. Occupied by Aragon in 1396 and 1512–1513 (each under about a '
           'year, inside the span). The Foix title passed to the kings of Navarre (1479) and to the French crown (Henry IV, 1589; united 20 October 1620); '
           'the French Republic renounced it (22 August 1793) and Napoleon restored it (27 March 1806). Ends with Napoleon\'s decree of 26 January 1812 '
           'that annexed Catalonia with Andorra to the French Empire (D2 a).',
           note_zh=TAG[1] + '安道尔诸谷，自1278年9月8日共治协定（1288年修订）起为共治公国：富瓦伯爵与乌赫尔主教共享主权，各遣代理官，隔年征收贡赋（D1 a：共治亲王为安道尔'
           '本国君主，法国共治亲王充任其元首属代理关系，I2 T1）。土地委员会（1419年2月11日）治理并征税各教区；诸谷于邻国战争中保持中立。1396年与1512—1513年为阿拉贡'
           '所占（各约一年以内，在时段内）。富瓦之衔传至纳瓦拉国王（1479年）及法国王室（亨利四世，1589年；1620年10月20日并入）；法兰西共和国放弃之（1793年8月22日），'
           '拿破仑恢复之（1806年3月27日）。1812年1月26日拿破仑敕令将加泰罗尼亚连同安道尔并入法兰西帝国而止（D2 a）。')
d.set_span(AND, 2, start_precision=X, certainty=C, source=';'.join((W, LA, WA, AR)),
           note_en='After a gap (1812–1814: annexed to the French Empire with Catalonia, part of the department of Sègre and from 1813 Sègre-Ter; the French '
           'co-ruler\'s status unconfirmed), the co-principality was restored as French authority in Catalonia collapsed (1814) and its former status was '
           'confirmed by the Treaty of Paris (30 May 1814), under the same co-princes (§3.3). The New Reform (1866) created an elected General Council; '
           'French gendarmes intervened in 1933 and garrisoned the valleys 1936–1940 and 1944–1945 under the French co-prince\'s authority; Boris '
           'Skossyreff\'s proclamation as king (July 1934) lasted under a month. The Executive Council (1982) and the constitution of 14 March 1993 (in '
           'force 4 May 1993) made it a parliamentary co-principality; a member of the United Nations from 28 July 1993.',
           note_zh='经中断（1812—1814年：随加泰罗尼亚并入法兰西帝国，属塞格雷省，1813年起属塞格雷-特尔省；法国共治者之地位未获确认）后，法国在加泰罗尼亚之统治瓦解'
           '（1814年），共治公国恢复，其原有地位由《巴黎条约》（1814年5月30日）确认，共治亲王如旧（§3.3）。新改革（1866年）设民选总委员会；法国宪兵于1933年干预，'
           '并在法国共治亲王授权下于1936—1940年与1944—1945年驻防诸谷；鲍里斯·斯科瑟廖夫自立为王（1934年7月）不足一月。行政委员会（1982年）与1993年3月14日宪法'
           '（5月4日生效）使之成为议会制共治公国；1993年7月28日加入联合国。')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[R1] = d.rephase(R1, [
    P(1873, 1874, 'The federal republic', '联邦共和国',
      'From the proclamation (11 February 1873): the Constituent Cortes and the draft federal constitution, the presidencies of Figueras, Pi y Margall, '
      'Salmerón and Castelar, the cantonal rising and the Carlist war, until Pavía\'s coup (3 January 1874).',
      '自宣告成立（1873年2月11日）起：制宪议会与联邦宪法草案，菲格拉斯、皮·伊·马尔加尔、萨尔梅龙与卡斯特拉尔诸任，州郡起义与卡洛斯派战争，至帕维亚政变（1874年1月3日）止。',
      short=('the whole first part of a short span: the parliamentary republic ended by a coup', '短时段之前半：议会制共和国为政变所终')),
    P(1874, 1874, 'Serrano\'s unitary republic', '塞拉诺之单一制共和国',
      'From Pavía\'s coup (January 1874; Ph2 a): Serrano as President of the Executive Power without Cortes, the fall of Cartagena and the war in the '
      'north, until the pronunciamiento of Sagunto (December 1874).',
      '自帕维亚政变（1874年1月；Ph2 a）起：塞拉诺以行政权力主席身份无议会统治，卡塔赫纳陷落与北方战事，至萨贡托军事宣言（1874年12月）止。')],
    source=SS, reason='re-phased (§1a)')
PH[RES] = d.rephase(RES, [
    P(1874, 1885, 'Reign of Alfonso XII', '阿方索十二世时期',
      'From the proclamation at Sagunto (1874): the end of the Carlist war (1876), the Constitution of 1876 and the turno of Conservatives and Liberals, '
      'the Peace of Zanjón in Cuba (1878), until the king\'s death and the Pact of El Pardo (1885).',
      '自萨贡托拥立（1874年）起：卡洛斯派战争结束（1876年），1876年宪法与保守、自由两党轮替，古巴之桑洪和约（1878年），至国王去世与埃尔帕尔多协定（1885年）止。'),
    P(1885, 1902, 'Regency of Maria Christina', '玛丽亚·克里斯蒂娜摄政时期',
      'From the Pact of El Pardo (1885): Maria Christina regent for the posthumous Alfonso XIII, universal male suffrage (1890), the Cuban War of '
      'Independence, the Spanish–American War and the loss of Cuba, Puerto Rico and the Philippines (1898), until the king came of age (1902).',
      '自埃尔帕尔多协定（1885年）起：玛丽亚·克里斯蒂娜为遗腹子阿方索十三世摄政，成年男子普选（1890年），古巴独立战争，美西战争与失去古巴、波多黎各、菲律宾（1898年），'
      '至国王成年（1902年）止。'),
    P(1902, 1923, 'Alfonso XIII\'s personal reign', '阿方索十三世亲政时期',
      'From Alfonso XIII\'s majority (1902): Maura and Canalejas, the Tragic Week (1909), the protectorate in Morocco (1912), neutrality in the First World '
      'War and the crisis of 1917, the disaster of Annual (1921), until Primo de Rivera\'s coup (1923).',
      '自阿方索十三世成年（1902年）起：毛拉与卡纳莱哈斯，悲剧周（1909年），摩洛哥保护地（1912年），第一次世界大战中立与1917年危机，阿努瓦尔之败（1921年），'
      '至普里莫·德·里韦拉政变（1923年）止。'),
    P(1923, 1931, 'Primo de Rivera and the dictablanda', '普里莫·德·里韦拉与“软独裁”',
      'From Primo de Rivera\'s coup (13 September 1923; Ph2 a): the Military and Civil Directories, the landing at Alhucemas and the end of the Rif War '
      '(1925–1927), Berenguer\'s and Aznar\'s governments, until the municipal elections and the Republic (1931).',
      '自普里莫·德·里韦拉政变（1923年9月13日；Ph2 a）起：军事与文官执政府，阿卢塞马斯登陆与里夫战争结束（1925—1927年），贝伦格尔与阿斯纳尔之政府，至市镇选举与共和'
      '（1931年）止。',
      short=('a mandatory boundary (Ph2 a): the constitution suspended and military rule under the same king, the end of the span', '强制分界（Ph2 a）：同一国王下中止宪法、实行军人统治，至时段之终'))],
    source=SS, reason='re-phased (§1a)')
PH[R2] = d.rephase(R2, [
    P(1931, 1931, 'The Provisional Government', '临时政府时期',
      'From the proclamation (14 April 1931): Alcalá-Zamora\'s and Azaña\'s provisional governments, the Constituent Cortes elected in June, until the '
      'constitution (9 December 1931).',
      '自宣告成立（1931年4月14日）起：阿尔卡拉-萨莫拉与阿萨尼亚之临时政府，6月选出之制宪议会，至宪法颁布（1931年12月9日）止。'),
    P(1931, 1936, 'The reformist and conservative bienniums', '改革两年与保守两年',
      'From the constitution (December 1931; Ph2 a): Azaña\'s reforms, the Catalan statute and the agrarian law, the election of 1933 and the Radical and '
      'CEDA governments, the Revolution of 1934 in Asturias and Catalonia, the Popular Front\'s victory (February 1936), until the military rising (July '
      '1936).',
      '自宪法颁布（1931年12月；Ph2 a）起：阿萨尼亚之改革，加泰罗尼亚自治章程与土地法，1933年大选与激进党、西班牙右翼自治联盟政府，1934年阿斯图里亚斯与加泰罗尼亚'
      '革命，人民阵线获胜（1936年2月），至军事起事（1936年7月）止。',
      short=('a mandatory boundary (Ph2 a) at the start; the civil war that cut the republic\'s territory at the end (Ph3)', '始于强制分界（Ph2 a），终于分割共和国领土之内战（Ph3）')),
    P(1936, 1939, 'The Civil War', '内战时期',
      'From the military rising (17–18 July 1936; Ph3: half the territory lost to the Nationalists): the workers\' militias and revolution, the governments '
      'of Giral, Largo Caballero and Negrín at Valencia and Barcelona, Soviet aid and the International Brigades, the Ebro (1938), until the fall of '
      'Catalonia and Madrid (1939).',
      '自军事起事（1936年7月17—18日；Ph3：半数领土失于国民军）起：工人民兵与革命，希拉尔、拉尔戈·卡瓦列罗与内格林于巴伦西亚、巴塞罗那之政府，苏联援助与国际纵队，'
      '埃布罗河之战（1938年），至加泰罗尼亚与马德里陷落（1939年）止。',
      short=('the territory halved by the civil war (Ph3), the end of the span', '内战使领土减半（Ph3），至时段之终'))],
    source=SS, reason='re-phased (§1a)')
PH[FRA_] = d.rephase(FRA_, [
    P(1936, 1939, 'The Nationalist zone in the Civil War', '内战中之国民军区',
      'From the rising (July 1936): the National Defence Junta, Franco\'s appointment as head of state (1 October 1936) and the Technical Junta at Burgos, '
      'the unification of the Falange and the Carlists (1937), German and Italian aid, the first government (1938), until the final offensive (1939).',
      '自起事（1936年7月）起：国防洪他，佛朗哥受命为国家元首（1936年10月1日）与布尔戈斯技术洪他，长枪党与卡洛斯派合并（1937年），德意援助，首届政府（1938年），'
      '至最后攻势（1939年）止。',
      short=('the civil war, a period of its own before the state held all Spain (Ph3)', '内战，国家据有全西班牙前之独立时期（Ph3）')),
    P(1939, 1959, 'Autarky and the early Franco regime', '自给自足与早期佛朗哥政权',
      'From the end of the Civil War (1939; Ph3: all Spain held): repression and autarky, non-belligerence and the Blue Division, the Law of Succession '
      '(1947), the concordat and the Pact of Madrid with the United States (1953), admission to the United Nations (1955), until the Stabilization Plan '
      '(1959).',
      '自内战结束（1939年；Ph3：据有全西班牙）起：镇压与自给自足，非交战国与蓝色师团，《继承法》（1947年），政教协定与美西马德里协定（1953年），加入联合国（1955年），'
      '至稳定计划（1959年）止。'),
    P(1959, 1969, 'The Stabilization Plan and desarrollismo', '稳定计划与发展主义',
      'From the Stabilization Plan (1959): the technocrats\' development plans, mass tourism and emigration, the "Spanish miracle", the Organic Law of the '
      'State (1967), until Franco named Juan Carlos his successor (1969).',
      '自稳定计划（1959年）起：技术官僚之发展计划，大众旅游与移民，“西班牙奇迹”，《国家组织法》（1967年），至佛朗哥指定胡安·卡洛斯为继承人（1969年）止。'),
    P(1969, 1975, 'Late Francoism', '佛朗哥晚期',
      'From the designation of Juan Carlos as successor (22 July 1969): the Burgos trial (1970), Carrero Blanco\'s government and assassination (1973), '
      'Arias Navarro, the Green March, until Franco\'s death (1975).',
      '自指定胡安·卡洛斯为继承人（1969年7月22日）起：布尔戈斯审判（1970年），卡雷罗·布兰科之政府及其遇刺（1973年），阿里亚斯·纳瓦罗，绿色进军，至佛朗哥去世（1975年）止。',
      short=('a period of its own in historiography (the tardofranquismo), the end of the span', '史学上之独立时期（佛朗哥晚期），至时段之终'))],
    source=SS, reason='re-phased (§1a)')
PH[ESP] = d.rephase(ESP, [
    P(1975, 1978, 'The transition', '民主过渡',
      'From Juan Carlos I\'s proclamation (1975): Suárez\'s government, the Law for Political Reform (1976), the legalisation of the parties and the '
      'elections of June 1977, the Moncloa Pacts, until the Constitution (December 1978).',
      '自胡安·卡洛斯一世即位（1975年）起：苏亚雷斯政府，《政治改革法》（1976年），政党合法化与1977年6月大选，蒙克洛亚协定，至宪法（1978年12月）止。'),
    P(1978, 1996, 'The UCD and the González years', '民主中间联盟与冈萨雷斯时期',
      'From the Constitution (1978; Ph2 a): the autonomous communities, the coup attempt of 23 February 1981, González\'s Socialist governments (1982), '
      'NATO and the European Communities (1986), the Olympics and Expo of 1992, until the elections of 1996.',
      '自宪法（1978年；Ph2 a）起：自治区，1981年2月23日未遂政变，冈萨雷斯之社会党政府（1982年），北约与欧洲共同体（1986年），1992年奥运会与世博会，至1996年大选止。'),
    P(1996, 2008, 'Aznar, Zapatero and the boom', '阿斯纳尔、萨帕特罗与繁荣',
      'From the elections of 1996: Aznar\'s Popular Party governments, the euro (1999, notes 2002), the Madrid train bombings and Zapatero (2004), the '
      'building boom, until the financial crisis (2008).',
      '自1996年大选起：阿斯纳尔之人民党政府，欧元（1999年，2002年发行纸币），马德里列车爆炸案与萨帕特罗（2004年），建筑繁荣，至金融危机（2008年）止。'),
    P(2008, '', 'Crisis and fragmented politics', '危机与碎片化政治',
      'From the financial crisis (2008): austerity and the indignados, Rajoy, Juan Carlos I\'s abdication (2014), the Catalan referendum (2017), '
      'Sánchez\'s governments, the COVID-19 pandemic.',
      '自金融危机（2008年）起：紧缩与“愤怒者”运动，拉霍伊，胡安·卡洛斯一世退位（2014年），加泰罗尼亚公投（2017年），桑切斯政府，新冠疫情。')],
    source=SS, reason='re-phased (§1a)')
PH[POR] = d.rephase(POR, [
    P(1910, 1911, 'The Provisional Government', '临时政府时期',
      'From the revolution of 5 October 1910: Braga\'s provisional government, the law separating church and state, the new flag, until the constitution '
      '(August 1911).', '自1910年10月5日革命起：布拉加之临时政府，政教分离法，新国旗，至宪法颁布（1911年8月）止。'),
    P(1911, 1926, 'The First Republic', '第一共和国',
      'From the constitution of 1911 (Ph2 a): Arriaga\'s presidency, Afonso Costa\'s Democrats, the war on the Western Front (1916–1918), Sidónio Pais\'s '
      'New Republic (1917–1918) and the Monarchy of the North (1919), forty-five governments, until the coup of 28 May 1926.',
      '自1911年宪法（Ph2 a）起：阿里亚加任总统，阿方索·科斯塔之民主党，西线作战（1916—1918年），西多尼奥·派斯之“新共和国”（1917—1918年）与北方君主国（1919年），'
      '四十五届政府，至1926年5月28日政变止。'),
    P(1926, 1933, 'The National Dictatorship', '国家专政',
      'From the coup of 28 May 1926 (Ph2 a): Gomes da Costa and Carmona, the revolt of February 1927, Salazar at the Finance Ministry (1928) and as prime '
      'minister (1932), until the constitution of the Estado Novo (1933).',
      '自1926年5月28日政变（Ph2 a）起：戈麦斯·达科斯塔与卡尔莫纳，1927年2月起事，萨拉查掌财政部（1928年）并任总理（1932年），至新国家宪法（1933年）止。',
      short=('a mandatory boundary (Ph2 a): military rule between the republic and the Estado Novo', '强制分界（Ph2 a）：共和国与新国家之间之军人统治')),
    P(1933, 1961, 'Salazar\'s Estado Novo', '萨拉查之新国家',
      'From the constitution of 1933 (Ph2 a): the corporative one-party state of the National Union, neutrality in the Second World War with the Azores '
      'bases, NATO (1949), the colonies made overseas provinces (1951), Delgado\'s campaign (1958), until the outbreak of the Colonial War (1961).',
      '自1933年宪法（Ph2 a）起：国民联盟之社团主义一党国家，第二次世界大战中立并出借亚速尔基地，北约（1949年），殖民地改为海外省（1951年），德尔加多之竞选（1958年），'
      '至殖民地战争爆发（1961年）止。'),
    P(1961, 1974, 'The Colonial War and Caetano', '殖民地战争与卡埃塔诺',
      'From the Angolan rising and the loss of Goa (1961; Ph3): the wars in Angola, Guinea and Mozambique, emigration to France, Caetano succeeding Salazar '
      '(1968), until the Carnation Revolution (1974).',
      '自安哥拉起义与失去果阿（1961年；Ph3）起：安哥拉、几内亚与莫桑比克之战，移民法国，卡埃塔诺继萨拉查（1968年），至康乃馨革命（1974年）止。'),
    P(1974, 1976, 'The Carnation Revolution and the PREC', '康乃馨革命与革命进程',
      'From the Armed Forces Movement\'s coup (25 April 1974; Ph2 a): the Junta of National Salvation and the provisional governments, decolonisation, the '
      'nationalisations and the "hot summer" of 1975, 25 November 1975, until the constitution (1976).',
      '自武装部队运动政变（1974年4月25日；Ph2 a）起：救国委员会与诸临时政府，非殖民化，国有化与1975年“热夏”，1975年11月25日，至宪法（1976年）止。'),
    P(1976, 1986, 'The early constitutional democracy', '早期宪政民主',
      'From the constitution of 1976 (Ph2 a): Eanes\'s presidency and Soares\'s governments, the IMF programmes, the revision of 1982 that abolished the '
      'Council of the Revolution, until accession to the European Communities (1986).',
      '自1976年宪法（Ph2 a）起：埃亚内斯任总统与苏亚雷斯政府，国际货币基金组织计划，1982年修宪废除革命委员会，至加入欧洲共同体（1986年）止。'),
    P(1986, 2011, 'European integration', '欧洲一体化',
      'From accession to the European Communities (1986; Ph3): Cavaco Silva\'s majorities, Expo \'98, the euro (1999), the handover of Macau (1999), '
      'Guterres, Barroso and Sócrates, until the bailout of 2011.',
      '自加入欧洲共同体（1986年；Ph3）起：卡瓦科·席尔瓦之多数政府，1998年世博会，欧元（1999年），澳门移交（1999年），古特雷斯、巴罗佐与苏格拉底，至2011年纾困止。'),
    P(2011, '', 'The troika and after', '“三驾马车”及其后',
      'From the bailout by the European Union and the IMF (May 2011): Passos Coelho\'s austerity, Costa\'s governments with the left (2015), the '
      'COVID-19 pandemic, Montenegro (2024) and Seguro\'s presidency (2026).',
      '自欧盟与国际货币基金组织纾困（2011年5月）起：帕索斯·科埃略之紧缩，科斯塔联合左翼之政府（2015年），新冠疫情，蒙特内格罗（2024年）与塞古罗任总统（2026年）。')],
    source=SP_, reason='re-phased (§1a)')
PH[AND] = d.rephase(AND, [
    P(1278, 1419, 'The paréages and the counts of Foix', '共治协定与富瓦伯爵',
      'From the first paréage (1278): the second paréage forbidding castles (1288), the syndics as the valleys\' representatives (1364), Gaston Fébus, '
      'the Aragonese occupation of 1396, until the Consell de la Terra (1419).',
      '自第一次共治协定（1278年）起：禁止筑堡之第二次共治协定（1288年），代表诸谷之理事（1364年），加斯东·费布斯，1396年阿拉贡占领，至土地委员会（1419年）止。'),
    P(1419, 1620, 'The Consell de la Terra', '土地委员会时期',
      'From the founding of the Consell de la Terra (1419): the Justice Courts (1433), the Foix title passing to the kings of Navarre (1479), the '
      'Aragonese occupation of 1512–1513, the Tribunal de Corts (1601), the sometent militia (1617), until the Foix title joined the French crown (1620).',
      '自土地委员会成立（1419年）起：司法法庭（1433年），富瓦之衔传至纳瓦拉国王（1479年），1512—1513年阿拉贡占领，宫廷法庭（1601年），民兵（1617年），'
      '至富瓦之衔并入法国王室（1620年）止。'),
    P(1620, 1793, 'Under the kings of France', '法国国王为共治亲王时期',
      'From the union of Foix with the French crown (1620): the co-lords styled co-princes, the Casa de la Vall (1702), neutrality in the War of the '
      'Spanish Succession and exemption from the Nueva Planta, Fiter i Rossell\'s Manual Digest (1748), until the French Republic renounced the co-principality (1793).',
      '自富瓦并入法国王室（1620年）起：共治领主称共治亲王，谷地之家（1702年），西班牙王位继承战争中中立并免于新基本法令，菲特·伊·罗塞尔之《手册汇要》（1748年），'
      '至法兰西共和国放弃共治（1793年）止。',
      long_=('no datable turning point changed the government or territory between the union with the French crown and the Revolution', '并入法国王室至大革命之间无改变政体或领土之可确定转折')),
    P(1793, 1812, 'Revolution and Napoleon', '大革命与拿破仑',
      'From the French renunciation (1793): the bishop of Urgell sole co-prince, Napoleon\'s restoration of the French co-principality (1806), until the '
      'annexation to the French Empire (1812).', '自法国放弃共治（1793年）起：乌赫尔主教为唯一共治亲王，拿破仑恢复法国共治（1806年），至并入法兰西帝国（1812年）止。'),
    P(1814, 1866, 'The restored co-principality', '恢复之共治公国',
      'From the restoration (1814): the valleys\' neutrality in the Carlist wars, the oligarchic council of the parishes, the Andorran Question between '
      'the co-princes, until the New Reform (1866).', '自恢复（1814年）起：卡洛斯派战争中诸谷之中立，各教区之寡头委员会，共治亲王之间之“安道尔问题”，至新改革（1866年）止。'),
    P(1866, 1933, 'The New Reform', '新改革时期',
      'From the New Reform (1866; Ph2 a): the General Council elected by the heads of households, the tricolour flag, the casino conflict and the Revolution '
      'of 1881, roads and the first hotels, until the unrest and the French intervention of 1933.',
      '自新改革（1866年；Ph2 a）起：由户主选出之总委员会，三色旗，赌场之争与1881年革命，道路与首批旅馆，至1933年动乱与法国干预止。'),
    P(1933, 1982, 'Male suffrage and the tourist economy', '男子普选与旅游经济',
      'From the unrest, the French gendarmes and the election of 1933 with universal male suffrage: Skossyreff (1934), neutrality in the Spanish Civil War '
      'and the Second World War, Radio Andorra and mass tourism, women\'s suffrage (1970), until the Executive Council (1982).',
      '自1933年动乱、法国宪兵与男子普选之选举起：斯科瑟廖夫（1934年），西班牙内战与第二次世界大战中立，安道尔电台与大众旅游，女子选举权（1970年），至行政委员会（1982年）止。'),
    P(1982, 1993, 'The Executive Council', '行政委员会时期',
      'From the first separation of powers (1982): Òscar Ribas Reig the first head of government, the customs agreement with the European Community '
      '(1990), until the constitution (1993).', '自首次分权（1982年）起：奥斯卡尔·里瓦斯·雷格为首任政府首脑，与欧洲共同体之关税协定（1990年），至宪法（1993年）止。',
      short=('a period of its own between the first government and the constitution (Ph3)', '首届政府与宪法之间之独立时期（Ph3）')),
    P(1993, '', 'The constitutional co-principality', '宪政共治公国',
      'From the constitution of 1993 (Ph2 a): the co-princes as constitutional heads of state, membership of the United Nations (1993) and the Council of '
      'Europe (1994), the monetary agreement and the euro (2011), the association negotiations with the European Union.',
      '自1993年宪法（Ph2 a）起：共治亲王为立宪国家元首，加入联合国（1993年）与欧洲委员会（1994年），货币协定与欧元（2011年），与欧盟之联系协定谈判。')],
    source=SA, reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk_id(rid, s, e, wiki, ws='=', xen='', xzh='', src=None, sp=X, ep=X, cert=C, acting=F, wsname='WorldStatesmen', **f):
    global N_SET
    nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.set_ruler(rid, source=src or SS, start=str(s), end=str(e), start_precision=sp, end_precision=ep if e != '' else '', is_acting=acting,
                certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def find(pid_, name, s, role=None):
    rs = [r for r in d.t['rulers'] if r['polity_id'] == pid_ and r['name_en'] == name and r['start'] == str(s) and (role is None or r['role'] == role)]
    assert len(rs) == 1, (pid_, name, s, role, len(rs))
    return rs[0]
def chk(pid_, name, old, role, s, e, wiki, ws='=', xen='', xzh='', **kw):
    chk_id(find(pid_, name, old, role)['ruler_id'], s, e, wiki, ws, xen, xzh, **kw)
def add(pid_, role, title, en, zh, s, e, wiki, ws='=', xen='', xzh='', src=None, cert=C, sp=X, ep=X, acting=F, wsname='WorldStatesmen', **f):
    global N_ADD
    if wiki == '':
        nen, nzh = f'{wsname}: {D(ws)[0]}' + (f'. {xen}' if xen else ''), f'{wsname}：{D(ws)[1]}' + (f'。{xzh}' if xzh else '')
    else:
        nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.add_ruler(pid_, source=src or SS, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep if e != '' else '', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def dele(rid, why):
    global N_DEL
    d.delete_ruler(rid, reason=why, source=W)
    N_DEL += 1

# --- the First Republic: 5 legacy rows (enwiki "List of prime ministers of Spain"; WorldStatesmen "Spain": Presidents of the Executive Power)
PEP = 'title.president_of_the_executive_power'
for rid, s, e, wiki, ws, xe, xz in [
        ('R019105', 1873, 1873, '12.2.1873–11.6.1873', '12.2.1873–24.2.1873; 24.2.1873–11.6.1873', 'The presidents of the National Assembly Rivero (11–12 '
         'February) and Martos (24 February) held the office for a day each', '国民议会议长里韦罗（2月11—12日）与马尔托斯（2月24日）各代行一日'),
        ('R019106', 1873, 1873, '11.6.1873–18.7.1873', '=', '', ''),
        ('R019107', 1873, 1873, '18.7.1873–7.9.1873', '=', '', ''),
        ('R019108', 1873, 1874, '7.9.1873–3.1.1874', '=', 'Overthrown by Pavía\'s coup', '为帕维亚政变所推翻'),
        ('R019109', 1874, 1874, '3.1.1874–26.2.1874', '3.1.1874–30.12.1874', 'The enwiki list gives his premiership; President of the Executive Power to the '
         'end of 1874 (WorldStatesmen; Primo de Rivera acting 30–31 December)', '英文维基列表所列为其总理任期；行政权力主席至1874年底（WorldStatesmen；普里莫·德·'
         '里韦拉12月30—31日代理）')]:
    chk_id(rid, s, e, wiki, ws, xe, xz, title_id=PEP)
add(R1, HOG, PM_S, 'Francisco Serrano', '弗朗西斯科·塞拉诺', 1874, 1874, '3.1.1874–26.2.1874', '4.1.1874–26.2.1874', 'President of the Council beside his '
    'executive presidency', '于行政权力主席之外兼任内阁主席')
add(R1, HOG, PM_S, 'Juan de Zavala', '胡安·德·萨瓦拉', 1874, 1874, '26.2.1874–29.6.1874', '26.2.1874–3.9.1874', 'Sagasta acted for him from 29 June '
    '(WorldStatesmen)', '6月29日起萨加斯塔代理（WorldStatesmen）')
add(R1, HOG, PM_S, 'Práxedes Mateo Sagasta', '普拉克塞德斯·马特奥·萨加斯塔', 1874, 1874, '3.9.1874–31.12.1874', '29.6.1874–31.12.1874', 'Acting for '
    'Zavala until 3 September (WorldStatesmen)', '至9月3日为萨瓦拉代理（WorldStatesmen）')
add(R1, RIV, KING, 'Carlos VII', '卡洛斯七世', 1873, 1874, '', '2.5.1872–28.2.1876', 'The Carlist king, claimant in the Third Carlist War, with his '
    'court at Estella and a state with ministries, courts, mint and posts in Navarre and the Basque provinces (from August 1873); clipped to the span '
    '(D3 a)', '卡洛斯派国王，第三次卡洛斯战争中之王位主张者，以埃斯特利亚为宫廷，自1873年8月起于纳瓦拉与巴斯克诸省设有部会、法院、铸币与邮政；按时段截取（D3 a）',
    src=';'.join((W, WE)))

# --- the Restoration: 51 legacy rows (enwiki list of prime ministers; WorldStatesmen "Spain")
chk(RES, 'Antonio Cánovas del Castillo', 1874, HOG, 1874, 1875, '31.12.1874–12.9.1875', '9.1.1875–12.9.1875', 'President of the Regency Ministry from 31 '
    'December 1874; WorldStatesmen lists him as regent 31 December 1874 – 14 January 1875 and as prime minister from 9 January 1875',
    '1874年12月31日起任摄政内阁主席；WorldStatesmen列其为摄政（1874年12月31日—1875年1月14日），1875年1月9日起为首相')
chk(RES, 'Alfonso XII', 1874, MON, 1874, 1885, '29.12.1874–25.11.1885', '31.12.1874–25.11.1885', 'Proclaimed at Sagunto; in exile until 9 January 1875',
    '于萨贡托被拥立；至1875年1月9日在流亡中')
chk(RES, 'Maria Christina of Austria', 1885, REG, 1885, 1902, '25.11.1885–17.5.1902', '25.11.1885–17.5.1886; 17.5.1886–16.5.1902', 'Regent during her '
    'pregnancy and for the posthumous Alfonso XIII', '于怀孕期间及为遗腹子阿方索十三世摄政')
chk(RES, 'Alfonso XIII', 1886, MON, 1886, 1931, '17.5.1886–14.4.1931', '=', 'Born king; left the country after the municipal elections', '生而为王；市镇选举后离国')
RPM = [  # name, legacy start, s, e, enwiki, WorldStatesmen, note_en, note_zh
    ('Joaquín Jovellar', 1875, 1875, 1875, '12.9.1875–2.12.1875', '=', '', ''),
    ('Antonio Cánovas del Castillo', 1875, 1875, 1879, '2.12.1875–7.3.1879', '=', 'Second time', '第二次'),
    ('Arsenio Martínez-Campos', 1879, 1879, 1879, '7.3.1879–9.12.1879', '=', '', ''),
    ('Antonio Cánovas del Castillo', 1879, 1879, 1881, '9.12.1879–8.2.1881', '=', 'Third time', '第三次'),
    ('Práxedes Mateo Sagasta', 1881, 1881, 1883, '8.2.1881–13.10.1883', '=', 'First time under the monarchy', '君主制下第一次'),
    ('José Posada Herrera', 1883, 1883, 1884, '13.10.1883–18.1.1884', '=', '', ''),
    ('Antonio Cánovas del Castillo', 1884, 1884, 1885, '18.1.1884–27.11.1885', '=', 'Fourth time', '第四次'),
    ('Práxedes Mateo Sagasta', 1885, 1885, 1890, '27.11.1885–5.7.1890', '=', 'The "long parliament"', '“长期议会”'),
    ('Antonio Cánovas del Castillo', 1890, 1890, 1892, '5.7.1890–11.12.1892', '=', '', ''),
    ('Práxedes Mateo Sagasta', 1892, 1892, 1895, '11.12.1892–23.3.1895', '=', '', ''),
    ('Antonio Cánovas del Castillo', 1895, 1895, 1897, '23.3.1895–8.8.1897', '=', 'Assassinated', '遇刺'),
    ('Marcelo Azcárraga', 1897, 1897, 1897, '21.8.1897–4.10.1897', '8.8.1897–4.10.1897', 'Acting from Cánovas\'s death (WorldStatesmen)', '自卡诺瓦斯遇刺起代理（WorldStatesmen）'),
    ('Práxedes Mateo Sagasta', 1897, 1897, 1899, '4.10.1897–4.3.1899', '=', 'The war of 1898', '1898年战争'),
    ('Francisco Silvela', 1899, 1899, 1900, '4.3.1899–23.10.1900', '=', '', ''),
    ('Marcelo Azcárraga', 1900, 1900, 1901, '23.10.1900–6.3.1901', '=', '', ''),
    ('Práxedes Mateo Sagasta', 1901, 1901, 1902, '6.3.1901–6.12.1902', '=', 'Last time', '最后一次'),
    ('Francisco Silvela', 1902, 1902, 1903, '6.12.1902–20.7.1903', '=', '', ''),
    ('Raimundo Fernández-Villaverde', 1903, 1903, 1903, '20.7.1903–5.12.1903', '=', '', ''),
    ('Antonio Maura', 1903, 1903, 1904, '5.12.1903–16.12.1904', '=', 'First time', '第一次'),
    ('Marcelo Azcárraga', 1904, 1904, 1905, '16.12.1904–27.1.1905', '=', '', ''),
    ('Raimundo Fernández-Villaverde', 1905, 1905, 1905, '27.1.1905–23.6.1905', '=', '', ''),
    ('Eugenio Montero Ríos', 1905, 1905, 1905, '23.6.1905–1.12.1905', '=', '', ''),
    ('Segismundo Moret', 1905, 1905, 1906, '1.12.1905–6.7.1906', '=', 'First time; his four-day second ministry (30 November – 4 December 1906) is not entered',
     '第一次；其四日之第二届内阁（1906年11月30日—12月4日）未录'),
    ('José López Domínguez', 1906, 1906, 1906, '6.7.1906–30.11.1906', '=', '', ''),
    ('Antonio González de Aguilar', 1906, 1906, 1907, '4.12.1906–25.1.1907', '=', 'Marquis of la Vega de Armijo', '拉维加德阿米霍侯爵'),
    ('Antonio Maura', 1907, 1907, 1909, '25.1.1907–21.10.1909', '=', 'The "long government"; fell after the Tragic Week', '“长期政府”；悲剧周后下台'),
    ('Segismundo Moret', 1909, 1909, 1910, '21.10.1909–9.2.1910', '=', '', ''),
    ('José Canalejas', 1910, 1910, 1912, '9.2.1910–12.11.1912', '=', 'Assassinated', '遇刺'),
    ('Álvaro de Figueroa', 1912, 1912, 1913, '14.11.1912–27.10.1913', '=', 'Count of Romanones; first time', '罗马诺内斯伯爵；第一次'),
    ('Eduardo Dato', 1913, 1913, 1915, '27.10.1913–9.12.1915', '=', '', ''),
    ('Álvaro de Figueroa', 1915, 1915, 1917, '9.12.1915–19.4.1917', '=', '', ''),
    ('R019145', 1917, 1917, 1917, '19.4.1917–11.6.1917', '=', 'Marquis of Alhucemas; first time', '阿卢塞马斯侯爵；第一次'),
    ('Eduardo Dato', 1917, 1917, 1917, '11.6.1917–3.11.1917', '=', 'The crisis of 1917', '1917年危机'),
    ('R019147', 1917, 1917, 1918, '3.11.1917–22.3.1918', '=', '', ''),
    ('Antonio Maura', 1918, 1918, 1918, '22.3.1918–9.11.1918', '=', 'The national government', '全国政府'),
    ('Álvaro de Figueroa', 1918, 1918, 1919, '5.12.1918–14.4.1919', '5.12.1918–15.4.1919', '', ''),
    ('Antonio Maura', 1919, 1919, 1919, '14.4.1919–20.7.1919', '15.4.1919–20.7.1919', '', ''),
    ('Joaquín Sánchez de Toca', 1919, 1919, 1919, '20.7.1919–12.12.1919', '=', '', ''),
    ('Manuel Allendesalazar', 1919, 1919, 1920, '12.12.1919–5.5.1920', '=', '', ''),
    ('Eduardo Dato', 1920, 1920, 1921, '5.5.1920–8.3.1921', '=', 'Assassinated', '遇刺'),
    ('Manuel Allendesalazar', 1921, 1921, 1921, '13.3.1921–14.8.1921', '=', '', ''),
    ('Antonio Maura', 1921, 1921, 1922, '14.8.1921–8.3.1922', '=', 'After the disaster of Annual', '阿努瓦尔之败后'),
    ('José Sánchez-Guerra', 1922, 1922, 1922, '8.3.1922–7.12.1922', '=', '', ''),
    ('Manuel García Prieto', 1922, 1922, 1923, '7.12.1922–15.9.1923', '=', 'Overthrown by Primo de Rivera\'s coup', '为普里莫·德·里韦拉政变所推翻'),
    ('Miguel Primo de Rivera', 1923, 1923, 1930, '15.9.1923–30.1.1930', '=', 'President of the Military Directory, from 3 December 1925 of the Council of '
     'Ministers', '军事执政府主席，1925年12月3日起为部长会议主席'),
    ('Dámaso Berenguer', 1930, 1930, 1931, '30.1.1930–18.2.1931', '=', 'The dictablanda', '“软独裁”'),
    ('Juan Bautista Aznar-Cabañas', 1931, 1931, 1931, '18.2.1931–14.4.1931', '=', '', '')]
for name, old, s, e, wiki, ws, xe, xz in RPM:
    if name.startswith('R0'):
        chk_id(name, s, e, wiki, ws, xe, xz)
    else:
        chk(RES, name, old, HOG, s, e, wiki, ws, xe, xz)
add(RES, HOG, PM_S, 'Manuel García Prieto', '曼努埃尔·加西亚·普列托', 1918, 1918, '9.11.1918–5.12.1918', '=', 'Fourth time (26 days)', '第四次（26日）')
add(RES, HOG, PM_S, 'Antonio Magaz', '安东尼奥·马加斯', 1924, 1925, '', '5.9.1924–31.10.1925', 'Marquis of Magaz, vice-president of the Military Directory, '
    'acting while Primo de Rivera commanded in Morocco (not in the enwiki list)', '马加斯侯爵，军事执政府副主席，于普里莫·德·里韦拉在摩洛哥指挥期间代理（英文维基列表未列）',
    acting=T, cert=PR, src=';'.join((W, WE)))
add(RES, RIV, KING, 'Carlos VII', '卡洛斯七世', 1874, 1876, '', '2.5.1872–28.2.1876', 'The Carlist king; Estella fell on 19 February and he crossed into '
    'France on 28 February 1876 (D3 a)', '卡洛斯派国王；埃斯特利亚于1876年2月19日陷落，其于2月28日越境入法国（D3 a）', src=';'.join((W, WE)))

# --- the Second Republic: 20 legacy rows; heads of government re-titled to the Spanish usage of the other Spanish polities (首相)
chk_id('R020327', 1931, 1931, '14.4.1931–14.10.1931', '=', 'President of the Provisional Government', '临时政府主席', title_id=PROV)
chk_id('R020328', 1931, 1931, '14.10.1931–11.12.1931', '=', 'President of the Provisional Government, head of state until the election '
    'of a president', '临时政府主席，至选出总统前为国家元首', title_id=PROV)
if True:
    chk_id('R020331', 1931, 1936, '1931–1936', '11.12.1931–7.4.1936', 'President of the Republic under the constitution; removed by the Cortes',
           '宪法下之共和国总统；为议会罢免')
chk(R2, 'Diego Martínez Barrio', 1936, HOS, 1936, 1936, '', '8.4.1936–11.5.1936', 'Interim, as president of the Cortes (the enwiki list of prime ministers '
    'shows no president between Alcalá-Zamora and Azaña)', '以议会议长身份临时代理（英文维基首相列表于阿尔卡拉-萨莫拉与阿萨尼亚之间未列总统）', acting=T)
chk(R2, 'Manuel Azaña', 1936, HOS, 1936, 1939, '1936–1939', '11.5.1936–3.3.1939', 'In exile in France from 5 February 1939; resigned', '1939年2月5日起流亡法国；辞职')
R2PM = [
    ('Niceto Alcalá-Zamora', 1931, 1931, 1931, '14.4.1931–14.10.1931', '=', 'President of the Provisional Government', '临时政府主席'),
    ('Manuel Azaña', 1931, 1931, 1933, '14.10.1931–12.9.1933', '=', 'Azaña I–III', '阿萨尼亚第一至三届内阁'),
    ('R020332', 1933, 1933, 1933, '12.9.1933–8.10.1933', '=', 'First time', '第一次'),
    ('Diego Martínez Barrio', 1933, 1933, 1933, '8.10.1933–16.12.1933', '=', 'Held the election of 1933', '主持1933年大选'),
    ('R020334', 1933, 1933, 1934, '16.12.1933–28.4.1934', '=', 'Lerroux II–III', '莱鲁斯第二、三届内阁'),
    ('Ricardo Samper', 1934, 1934, 1934, '28.4.1934–4.10.1934', '=', '', ''),
    ('Alejandro Lerroux', 1934, 1934, 1935, '4.10.1934–25.9.1935', '=', 'Lerroux IV–VI, with the CEDA', '莱鲁斯第四至六届内阁，与西班牙右翼自治联盟合作'),
    ('Joaquín Chapaprieta', 1935, 1935, 1935, '25.9.1935–14.12.1935', '=', '', ''),
    ('Manuel Portela Valladares', 1935, 1935, 1936, '14.12.1935–19.2.1936', '=', '', ''),
    ('Manuel Azaña', 1936, 1936, 1936, '19.2.1936–10.5.1936', '=', 'The Popular Front government', '人民阵线政府'),
    ('Santiago Casares Quiroga', 1936, 1936, 1936, '13.5.1936–18.7.1936', '13.5.1936–19.7.1936', '', ''),
    ('Diego Martínez Barrio', 1936, 1936, 1936, '18.7.1936–19.7.1936', '19.7.1936', 'One day, after the military rising', '军事起事后一日'),
    ('José Giral', 1936, 1936, 1936, '19.7.1936–4.9.1936', '=', '', ''),
    ('Francisco Largo Caballero', 1936, 1936, 1937, '4.9.1936–17.5.1937', '=', '', ''),
    ('Juan Negrín', 1937, 1937, 1939, '17.5.1937–31.3.1939', '17.5.1937–6.3.1939', 'Overthrown in Madrid by Casado\'s coup (5–6 March 1939)', '为卡萨多政变（1939年3月5—6日）推翻于马德里')]
for name, old, s, e, wiki, ws, xe, xz in R2PM:
    if name.startswith('R0'):
        chk_id(name, s, e, wiki, ws, xe, xz, title_id=PM_S)
    else:
        chk(R2, name, old, HOG, s, e, wiki, ws, xe, xz, title_id=PM_S)

# --- the Spanish State: 4 legacy rows; 2 added
chk(FRA_, 'Francisco Franco', 1936, HOS, 1936, 1975, '1.10.1936–20.11.1975', '=', 'Head of state with the personal style Caudillo of Spain; named by the '
    'National Defence Junta; head of state for life under the Law of Succession (1947)', '以“西班牙领袖”为个人称号之国家元首；由国防洪他任命；依《继承法》（1947年）为终身国家元首')
chk(FRA_, 'Francisco Franco', 1938, HOG, 1938, 1973, '30.1.1938–9.6.1973', '31.1.1938–9.6.1973', 'President of the Government (Franco I–VIII)', '政府主席（佛朗哥第一至八届政府）')
chk(FRA_, 'Luis Carrero Blanco', 1973, HOG, 1973, 1973, '9.6.1973–20.12.1973', '=', 'Assassinated by ETA', '为埃塔所刺杀')
chk(FRA_, 'Carlos Arias Navarro', 1974, HOG, 1973, 1975, '31.12.1973–20.11.1975', '3.1.1974–20.11.1975', 'Row to the end of the span; continued under '
    'Juan Carlos I (P01257). Fernández-Miranda acted 20 December 1973 – 3 January 1974 (under a month)', '行至时段之终；于胡安·卡洛斯一世下续任（P01257）。'
    '费尔南德斯-米兰达于1973年12月20日—1974年1月3日代理（不足一月）')
add(FRA_, HOS, 'title.president_of_the_national_defence_junta', 'Miguel Cabanellas', '米格尔·卡瓦内利亚斯', 1936, 1936, '', '24.7.1936–1.10.1936',
    'President of the National Defence Junta at Burgos, the senior general of the rising', '布尔戈斯国防洪他主席，起事诸将中资历最深者', src=';'.join((W, WE)))
add(FRA_, HOS, 'title.head_of_state', 'Juan Carlos', '胡安·卡洛斯', 1974, 1974, '', '19.7.1974–2.9.1974', 'Prince of Spain, acting head of state during '
    'Franco\'s illness (first time; the second, 30 October – 20 November 1975, lasted under a month)', '西班牙亲王，于佛朗哥患病期间代理国家元首（第一次；第二次1975年'
    '10月30日—11月20日不足一月）', acting=T, src=';'.join((W, WE)))

# --- the Kingdom of Spain: 10 legacy rows
chk(ESP, 'Carlos Arias Navarro', 1975, HOG, 1975, 1976, '5.12.1975–1.7.1976', '3.1.1974–2.7.1976', 'Continued from the Spanish State (P01106); Arias II from '
    '5 December 1975', '自西班牙国（P01106）续任；1975年12月5日起为阿里亚斯第二届政府')
chk(ESP, 'Juan Carlos I', 1975, MON, 1975, 2014, '22.11.1975–19.6.2014', '=', 'Abdicated', '退位')
for name, old, s, e, wiki, ws, xe, xz in [
        ('Adolfo Suárez', 1976, 1976, 1981, '5.7.1976–26.2.1981', '=', 'Suárez I–III', '苏亚雷斯第一至三届政府'),
        ('Leopoldo Calvo-Sotelo', 1981, 1981, 1982, '26.2.1981–2.12.1982', '=', '', ''),
        ('Felipe González', 1982, 1982, 1996, '2.12.1982–5.5.1996', '=', 'González I–IV', '冈萨雷斯第一至四届政府'),
        ('José María Aznar', 1996, 1996, 2004, '5.5.1996–17.4.2004', '=', '', ''),
        ('José Luis Rodríguez Zapatero', 2004, 2004, 2011, '17.4.2004–21.12.2011', '=', '', ''),
        ('Mariano Rajoy', 2011, 2011, 2018, '21.12.2011–1.6.2018', '21.12.2011–2.6.2018', 'Removed by a motion of no confidence', '为不信任动议罢免'),
        ('Pedro Sánchez', 2018, 2018, '', '2.6.2018–present', '=', 'Sánchez I–III', '桑切斯第一至三届政府')]:
    chk(ESP, name, old, HOG, s, e, wiki, ws, xe, xz)
chk(ESP, 'Felipe VI', 2014, MON, 2014, '', '19.6.2014–present', '=', '', '')

# --- the Portuguese Republic: 70 legacy rows (one deleted), 18 prime ministers added from 1974
chk(POR, 'Teófilo Braga', 1910, HOS, 1910, 1911, '5.10.1910–24.8.1911', '=', 'President of the Provisional Government', '临时政府主席', src=SP_, title_id=PROV)
chk(POR, 'Teófilo Braga', 1910, HOG, 1910, 1911, '5.10.1910–4.9.1911', '5.10.1910–3.9.1911', 'President of the Provisional Government', '临时政府主席', src=SP_)
PHS = [  # presidents: name, legacy start, s, e, enwiki, WorldStatesmen, note_en, note_zh, acting
    ('Manuel de Arriaga', 1911, 1911, 1915, '24.8.1911–26.5.1915', '24.8.1911–29.5.1915', 'Resigned', '辞职', F),
    ('Teófilo Braga', 1915, 1915, 1915, '29.5.1915–5.10.1915', '=', 'Elected by Congress to complete the term', '国会选出以补足任期', F),
    ('Bernardino Machado', 1915, 1915, 1917, '5.10.1915–5.12.1917', '5.10.1915–11.12.1917', 'Deposed by Sidónio Pais', '为西多尼奥·派斯所废', F),
    ('João do Canto e Castro', 1918, 1918, 1919, '14.12.1918–5.10.1919', '15.12.1918–5.10.1919', 'The ministry held the presidency ex officio 14–16 December 1918',
     '1918年12月14—16日由内阁依职权代行', F),
    ('António José de Almeida', 1919, 1919, 1923, '5.10.1919–5.10.1923', '=', 'The only president of the First Republic to complete his term', '第一共和国唯一任满之总统', F),
    ('Manuel Teixeira Gomes', 1923, 1923, 1925, '5.10.1923–11.12.1925', '=', 'Resigned', '辞职', F),
    ('Bernardino Machado', 1925, 1925, 1926, '11.12.1925–31.5.1926', '=', 'Deposed after the coup of 28 May 1926', '1926年5月28日政变后被废', F),
    ('José Mendes Cabeçadas', 1926, 1926, 1926, '31.5.1926–17.6.1926', '=', 'Acting as head of the junta (WorldStatesmen); the enwiki list numbers him president',
     '以军政府首脑身份代理（WorldStatesmen）；英文维基列表列为正式总统', F),
    ('Manuel Gomes da Costa', 1926, 1926, 1926, '29.6.1926–9.7.1926', '17.6.1926–9.7.1926', 'The ministry held the presidency ex officio from 17 June (enwiki); '
     'acting (WorldStatesmen)', '6月17日起由内阁依职权代行（英文维基）；代理（WorldStatesmen）', F),
    ('Óscar Carmona', 1926, 1926, 1951, '9.7.1926–18.4.1951', '9.7.1926–15.4.1935; 26.4.1935–18.4.1951', 'The ministry held the presidency ex officio until 29 '
     'November 1926; elected 1928, 1935, 1942 and 1949; died in office', '至1926年11月29日由内阁依职权代行；1928、1935、1942、1949年当选；卒于任上', F),
    ('António de Oliveira Salazar', 1951, 1951, 1951, '18.4.1951–9.8.1951', '=', 'Interim, as prime minister, after Carmona\'s death', '卡尔莫纳卒后以总理身份临时代理', T),
    ('Francisco Craveiro Lopes', 1951, 1951, 1958, '9.8.1951–9.8.1958', '=', '', '', F),
    ('Américo Tomás', 1958, 1958, 1974, '9.8.1958–25.4.1974', '=', 'Deposed by the Carnation Revolution', '为康乃馨革命所废', F),
    ('António de Spínola', 1974, 1974, 1974, '25.4.1974–30.9.1974', '=', 'President of the Junta of National Salvation, president of the republic from 15 May 1974; '
     'resigned', '救国委员会主席，1974年5月15日起为共和国总统；辞职', F),
    ('Francisco da Costa Gomes', 1974, 1974, 1976, '30.9.1974–14.7.1976', '=', '', '', F),
    ('António Ramalho Eanes', 1976, 1976, 1986, '14.7.1976–9.3.1986', '=', 'The first president elected under the constitution of 1976', '1976年宪法下首位民选总统', F),
    ('Mário Soares', 1986, 1986, 1996, '9.3.1986–9.3.1996', '=', '', '', F),
    ('Jorge Sampaio', 1996, 1996, 2006, '9.3.1996–9.3.2006', '=', '', '', F),
    ('Aníbal Cavaco Silva', 2006, 2006, 2016, '9.3.2006–9.3.2016', '=', '', '', F),
    ('Marcelo Rebelo de Sousa', 2016, 2016, 2026, '9.3.2016–9.3.2026', '=', '', '', F),
    ('António José Seguro', 2026, 2026, '', '9.3.2026–present', '=', 'Elected in the presidential election of 2026 (WorldStatesmen, enwiki checked 2026-11-23)',
     '2026年总统选举当选（2026年11月23日核对WorldStatesmen与英文维基）', F)]
for name, old, s, e, wiki, ws, xe, xz, act in PHS:
    chk(POR, name, old, HOS, s, e, wiki, ws, xe, xz, src=SP_, acting=act)
chk(POR, 'Sidónio Pais', 1918, HOS, 1917, 1918, '12.12.1917–14.12.1918', '11.12.1917–14.12.1918', 'The ministry he headed held the presidency ex officio '
    'from 12 December 1917; elected president 28 April 1918; assassinated', '其所领导之内阁自1917年12月12日起依职权代行总统；1918年4月28日当选总统；遇刺', src=SP_)
PPM = [  # prime ministers 1910–1974
    ('João Chagas', 1911, 1911, 1911, '4.9.1911–13.11.1911', '3.9.1911–12.11.1911', 'First time', '第一次'),
    ('Augusto de Vasconcelos', 1911, 1911, 1912, '13.11.1911–16.6.1912', '12.11.1911–16.6.1912', '', ''),
    ('Duarte Leite', 1912, 1912, 1913, '16.6.1912–9.1.1913', '=', 'Vasconcelos interim 23–30 September 1912 (enwiki)', '1912年9月23—30日瓦斯孔塞洛斯临时代理（英文维基）'),
    ('Afonso Costa', 1913, 1913, 1914, '9.1.1913–9.2.1914', '=', 'First time', '第一次'),
    ('Bernardino Machado', 1914, 1914, 1914, '9.2.1914–12.12.1914', '=', 'First time', '第一次'),
    ('Vítor Hugo de Azevedo Coutinho', 1914, 1914, 1915, '12.12.1914–25.1.1915', '=', '', ''),
    ('Joaquim Pimenta de Castro', 1915, 1915, 1915, '25.1.1915–14.5.1915', '=', 'Overthrown by the revolt of 14 May 1915', '为1915年5月14日起事所推翻'),
    ('José de Castro', 1915, 1915, 1915, '17.5.1915–29.11.1915', '=', 'Acting for Chagas to 29 May (WorldStatesmen)', '至5月29日为沙加斯代理（WorldStatesmen）'),
    ('Afonso Costa', 1915, 1915, 1916, '29.11.1915–16.3.1916', '29.11.1915–15.3.1916', 'Second time', '第二次'),
    ('António José de Almeida', 1916, 1916, 1917, '16.3.1916–25.4.1917', '15.3.1916–25.4.1917', 'The Sacred Union government of the war', '战时神圣联盟政府'),
    ('Afonso Costa', 1917, 1917, 1917, '25.4.1917–8.12.1917', '25.4.1917–7.12.1917', 'Third time; Norton de Matos interim twice for under a month each (enwiki)',
     '第三次；诺顿·德·马托斯两度临时代理，各不足一月（英文维基）'),
    ('Sidónio Pais', 1917, 1917, 1918, '8.12.1917–14.12.1918', '7.12.1917–14.12.1918', 'President of the Revolutionary Junta to 12 December 1917', '至1917年12月12日为革命委员会主席'),
    ('João Tamagnini Barbosa', 1918, 1918, 1919, '23.12.1918–27.1.1919', '=', '', ''),
    ('José Relvas', 1919, 1919, 1919, '27.1.1919–30.3.1919', '=', 'During the Monarchy of the North (X1031)', '北方君主国期间（X1031）'),
    ('Domingos Leite Pereira', 1919, 1919, 1919, '30.3.1919–30.6.1919', '30.3.1919–29.6.1919', 'First time', '第一次'),
    ('Alfredo de Sá Cardoso', 1919, 1919, 1920, '30.6.1919–21.1.1920', '29.6.1919–2.2.1920', 'Reappointed 15–21 January 1920 (enwiki)', '1920年1月15—21日再任（英文维基）'),
    ('Domingos Leite Pereira', 1920, 1920, 1920, '21.1.1920–8.3.1920', '2.2.1920–8.3.1920', 'Second time', '第二次'),
    ('António Maria Baptista', 1920, 1920, 1920, '8.3.1920–6.6.1920', '=', 'Died in office', '卒于任上'),
    ('António Maria da Silva', 1920, 1920, 1920, '26.6.1920–19.7.1920', '=', 'First time', '第一次'),
    ('António Granjo', 1920, 1920, 1920, '19.7.1920–20.11.1920', '=', 'First time', '第一次'),
    ('Álvaro de Castro', 1920, 1920, 1920, '20.11.1920–30.11.1920', '=', 'First time', '第一次'),
    ('Liberato Pinto', 1920, 1920, 1921, '30.11.1920–2.3.1921', '=', '', ''),
    ('Bernardino Machado', 1921, 1921, 1921, '2.3.1921–23.5.1921', '=', 'Second time', '第二次'),
    ('Tomé de Barros Queirós', 1921, 1921, 1921, '23.5.1921–30.8.1921', '=', '', ''),
    ('António Granjo', 1921, 1921, 1921, '30.8.1921–19.10.1921', '=', 'Murdered in the Bloody Night', '于“血腥之夜”遇害'),
    ('Manuel Maria Coelho', 1921, 1921, 1921, '19.10.1921–5.11.1921', '=', '', ''),
    ('Carlos Maia Pinto', 1921, 1921, 1921, '5.11.1921–16.12.1921', '=', '', ''),
    ('Francisco Cunha Leal', 1921, 1921, 1922, '16.12.1921–7.2.1922', '16.12.1921–6.2.1922', '', ''),
    ('António Maria da Silva', 1922, 1922, 1923, '7.2.1922–15.11.1923', '6.2.1922–15.11.1923', 'Second time', '第二次'),
    ('António Ginestal Machado', 1923, 1923, 1923, '15.11.1923–18.12.1923', '15.11.1923–17.12.1923', '', ''),
    ('Álvaro de Castro', 1923, 1923, 1924, '18.12.1923–7.7.1924', '18.12.1923–6.7.1924', 'Second time', '第二次'),
    ('Alfredo Rodrigues Gaspar', 1924, 1924, 1924, '7.7.1924–22.11.1924', '6.7.1924–22.11.1924', '', ''),
    ('José Domingues dos Santos', 1924, 1924, 1925, '22.11.1924–15.2.1925', '=', '', ''),
    ('Vitorino Guimarães', 1925, 1925, 1925, '15.2.1925–1.7.1925', '=', '', ''),
    ('R019681', 1925, 1925, 1925, '1.7.1925–1.8.1925', '=', 'Third time', '第三次'),
    ('Domingos Leite Pereira', 1925, 1925, 1925, '1.8.1925–18.12.1925', '1.8.1925–17.12.1925', 'Third time', '第三次'),
    ('R019684', 1925, 1925, 1926, '18.12.1925–30.5.1926', '17.12.1925–30.5.1926', 'Fourth time; overthrown by the coup of 28 May 1926', '第四次；为1926年5月28日政变所推翻'),
    ('José Mendes Cabeçadas', 1926, 1926, 1926, '30.5.1926–19.6.1926', '30.5.1926–17.6.1926', '', ''),
    ('Manuel Gomes da Costa', 1926, 1926, 1926, '19.6.1926–9.7.1926', '17.6.1926–9.7.1926', '', ''),
    ('António Óscar Carmona', 1926, 1926, 1928, '9.7.1926–18.4.1928', '=', '', ''),
    ('José Vicente de Freitas', 1928, 1928, 1929, '18.4.1928–8.7.1929', '=', '', ''),
    ('Artur Ivens Ferraz', 1929, 1929, 1930, '8.7.1929–21.1.1930', '=', '', ''),
    ('Domingos Oliveira', 1930, 1930, 1932, '21.1.1930–5.7.1932', '=', '', ''),
    ('António de Oliveira Salazar', 1932, 1932, 1968, '5.7.1932–25.9.1968', '5.7.1932–27.9.1968', 'Incapacitated by a stroke and replaced', '中风失能后被替换'),
    ('Marcello Caetano', 1968, 1968, 1974, '25.9.1968–25.4.1974', '27.9.1968–25.4.1974', 'Deposed by the Carnation Revolution', '为康乃馨革命所废')]
for name, old, s, e, wiki, ws, xe, xz in PPM:
    if name.startswith('R0'):
        chk_id(name, s, e, wiki, ws, xe, xz, src=SP_)
    else:
        chk(POR, name, old, HOG, s, e, wiki, ws, xe, xz, src=SP_)
dele(find(POR, 'José Ramos Preto', 1920, HOG)['ruler_id'], 'acting prime minister for 20 days (6–26 June 1920, WorldStatesmen "acting"): acting rulers only '
     'from one month (A.3)')
for en, zh, s, e, wiki, ws, xe, xz, act in [
        ('Adelino da Palma Carlos', '阿德利诺·达·帕尔马·卡洛斯', 1974, 1974, '16.5.1974–18.7.1974', '15.5.1974–17.7.1974', 'First Provisional Government', '第一届临时政府', F),
        ('Vasco Gonçalves', '瓦斯科·贡萨尔维斯', 1974, 1975, '18.7.1974–19.9.1975', '17.7.1974–19.9.1975', 'Second to Fifth Provisional Governments', '第二至五届临时政府', F),
        ('José Pinheiro de Azevedo', '若泽·皮涅罗·德·阿泽维多', 1975, 1976, '19.9.1975–23.7.1976', '=', 'Sixth Provisional Government; Almeida e Costa acted for '
         'him from 23 June 1976 (30 days)', '第六届临时政府；1976年6月23日起阿尔梅达·埃·科斯塔代理（30日）', F),
        ('Mário Soares', '马里奥·苏亚雷斯', 1976, 1978, '23.7.1976–28.8.1978', '=', 'First and Second Constitutional Governments', '第一、二届宪政政府', F),
        ('Alfredo Nobre da Costa', '阿尔弗雷多·诺布雷·达·科斯塔', 1978, 1978, '28.8.1978–22.11.1978', '28.8.1978–21.11.1978', 'Presidential initiative government', '总统提名政府', F),
        ('Carlos Mota Pinto', '卡洛斯·莫塔·平托', 1978, 1979, '22.11.1978–1.8.1979', '21.11.1978–31.7.1979', '', '', F),
        ('Maria de Lourdes Pintasilgo', '玛丽亚·德卢尔德斯·平塔西尔戈', 1979, 1980, '1.8.1979–3.1.1980', '31.7.1979–3.1.1980', 'The first woman prime minister', '首位女总理', F),
        ('Francisco Sá Carneiro', '弗朗西斯科·萨·卡内罗', 1980, 1980, '3.1.1980–4.12.1980', '=', 'Killed in an air crash', '死于空难', F),
        ('Diogo Freitas do Amaral', '迪奥戈·弗雷塔斯·多·阿马拉尔', 1980, 1981, '4.12.1980–9.1.1981', '=', 'Interim after Sá Carneiro\'s death (36 days)', '萨·卡内罗死后临时代理（36日）', T),
        ('Francisco Pinto Balsemão', '弗朗西斯科·平托·巴尔塞芒', 1981, 1983, '9.1.1981–9.6.1983', '=', '', '', F),
        ('Mário Soares', '马里奥·苏亚雷斯', 1983, 1985, '9.6.1983–6.11.1985', '=', 'Second time: the central bloc with the PSD', '第二次：与社会民主党组成中间集团', F),
        ('Aníbal Cavaco Silva', '阿尼瓦尔·卡瓦科·席尔瓦', 1985, 1995, '6.11.1985–28.10.1995', '=', '', '', F),
        ('António Guterres', '安东尼奥·古特雷斯', 1995, 2002, '28.10.1995–6.4.2002', '=', '', '', F),
        ('José Manuel Durão Barroso', '若泽·曼努埃尔·杜朗·巴罗佐', 2002, 2004, '6.4.2002–17.7.2004', '=', 'Resigned to become President of the European Commission',
         '辞职出任欧盟委员会主席', F),
        ('Pedro Santana Lopes', '佩德罗·桑塔纳·洛佩斯', 2004, 2005, '17.7.2004–12.3.2005', '=', '', '', F),
        ('José Sócrates', '若泽·苏格拉底', 2005, 2011, '12.3.2005–21.6.2011', '=', '', '', F),
        ('Pedro Passos Coelho', '佩德罗·帕索斯·科埃略', 2011, 2015, '21.6.2011–26.11.2015', '=', '', '', F),
        ('António Costa', '安东尼奥·科斯塔', 2015, 2024, '26.11.2015–2.4.2024', '=', '', '', F),
        ('Luís Montenegro', '路易斯·蒙特内格罗', 2024, '', '2.4.2024–present', '=', '', '', F)]:
    add(POR, HOG, PM_Z, en, zh, s, e, wiki, ws, xe, xz, src=SP_, acting=act)

# --- Andorra: 128 legacy rows (6 deleted: bishops copied into the French column, and a split episcopate joined), 6 added.
#     The episcopal co-princes against enwiki "List of co-princes of Andorra" and WorldStatesmen "Andorra" (days and vacancies);
#     the French co-princes against enwiki (years); WorldStatesmen names them only as the counts of Foix (to 1620), the kings of France and the French heads of state.
EP = [  # rid, s, e, enwiki years, WorldStatesmen dates, note_en, note_zh, acting
    ('R010108', 1278, 1293, '1278–1293', '8.9.1278–12.1.1293', 'A party to the paréage', '共治协定之一方', F),
    ('R010110', 1295, 1308, '1295–1308', '19.12.1295–3.11.1308', '', '', F),
    ('R010112', 1309, 1326, '1309–1326', '29.7.1309–12.5.1326', '', '', F),
    ('R010114', 1326, 1341, '1326–1341', '27.6.1326–3.10.1341', '', '', F),
    ('R010115', 1341, 1347, '1341–1347', '17.12.1341–1344', 'The end year differs (died 1344 or 1347)', '终年两说（卒于1344年或1347年）', F),
    ('R010117', 1348, 1350, '1348–1350', '13.6.1348–17.12.1350', '', '', F),
    ('R010119', 1351, 1361, '1351–1361', '25.10.1351–20.2.1361', '', '', F),
    ('R010121', 1362, 1364, '1362–1364', '12.1.1362–29.6.1364', '', '', F),
    ('R010122', 1365, 1370, '1365–1370', '10.2.1365–1370', '', '', F),
    ('R010124', 1370, 1387, '1370–1387', '20.9.1370–3.5.1387', '', '', F),
    ('R010126', 1388, 1415, '1388–1415', '11.3.1388–15.4.1415', '', '', F),
    ('R010130', 1415, 1436, '1415–1436', '15.11.1416–14.4.1436', '', '', F),
    ('R010131', 1436, 1461, '1436–1461', '19.7.1437–16.8.1461', 'Miquel d\'Épila disputed the see (to 1457)', '米克尔·德埃皮拉争夺主教座（至1457年）', F),
    ('R010133', 1461, 1466, '1461–1466', '23.9.1461–1.12.1466', 'Cardinal from 1461', '1461年起为枢机', F),
    ('R010139', 1515, 1530, '1515–1530', '18.4.1515–24.10.1530', '', '', F),
    ('R010141', 1532, 1533, '1532–1533', '15.5.1532–10.1.1533', '', '', F),
    ('R010142', 1534, 1551, '1534–1551', '8.6.1534–26.10.1551', '', '', F),
    ('R010143', 1552, 1556, '1552–1556', '22.10.1552–13.4.1556', '', '', F),
    ('R010145', 1556, 1560, '1556–1560', '24.4.1556–23.9.1560', '', '', F),
    ('R010146', 1561, 1571, '1561–1571', '8.8.1561–1.2.1571', '', '', F),
    ('R010147', 1572, 1576, '1572–1576', '9.6.1572–4.7.1576', '', '', F),
    ('R010149', 1578, 1579, '1578–1579', '21.2.1578–23.8.1579', '', '', F),
    ('R010150', 1580, 1586, '1580–1586', '9.5.1580–8.12.1586', '', '', F),
    ('R010151', 1588, 1609, '1588–1609', '29.1.1588–22.9.1609', '', '', F),
    ('R010152', 1610, 1620, '1610–1620', '26.5.1610–24.2.1620', '', '', F),
    ('R010154', 1622, 1627, '1622–1627', '8.8.1622–3.1.1627', '', '', F),
    ('R010155', 1627, 1633, '1627–1633', '17.5.1627–21.2.1632', 'The end year differs', '终年两说', F),
    ('R010156', 1634, 1651, '1634–1651', '9.1.1634–2.1651', '', '', F),
    ('R010158', 1655, 1663, '1655–1663', '25.10.1655–26.11.1663', '', '', F),
    ('R010159', 1664, 1670, '1664–1670', '23.6.1664–29.4.1670', '', '', F),
    ('R010160', 1670, 1681, '1670–1681', '22.12.1670–16.3.1681', '', '', F),
    ('R010161', 1682, 1688, '1682–1688', '16.2.1682–16.8.1688', '', '', F),
    ('R010162', 1689, 1694, '1689–1694', '23.5.1689–19.10.1694', '', '', F),
    ('R010163', 1695, 1714, '1695–1714', '4.7.1695–17.1.1714', '', '', F),
    ('R010164', 1714, 1737, '1714–1737', '17.9.1714–27.8.1737', 'Kept Andorra out of the Nueva Planta decrees', '使安道尔免于新基本法令', F),
    ('R010166', 1738, 1747, '1738–1747', '5.5.1738–12.5.1747', '', '', F),
    ('R010167', 1747, 1756, '1747–1756', '15.5.1747–2.10.1756', '', '', F),
    ('R010168', 1757, 1762, '1757–1762', '28.3.1757–8.9.1762', '', '', F),
    ('R010169', 1763, 1771, '1763–1771', '21.3.1763–22.4.1771', '', '', F),
    ('R010170', 1771, 1779, '1771–1779', '11.11.1771–1.3.1779', '', '', F),
    ('R010172', 1780, 1783, '1780–1783', '18.9.1780–23.5.1783', '', '', F),
    ('R010173', 1785, 1795, '1785–1795', '14.2.1785–8.12.1795', '', '', F),
    ('R010174', 1797, 1812, '1797–1812', '24.7.1797–26.1.1812', 'Sole co-prince 1797–1806; first time, to the annexation', '1797—1806年为唯一共治亲王；第一次，至被吞并', F),
    ('R010177', 1814, 1816, '1814–1816', '1814–23.9.1816', 'Second time', '第二次', F),
    ('R010180', 1817, 1824, '1817–1824', '28.7.1817–27.9.1824', '', '', F),
    ('R010181', 1824, 1827, '1824–1827', '20.12.1824–21.5.1827', '', '', F),
    ('R010183', 1827, 1851, '1827–1851', '25.6.1827–22.8.1851', 'In exile at Montpellier October 1835 – 1847', '1835年10月至1847年流亡蒙彼利埃', F),
    ('R010187', 1853, 1879, '1853–1879', '30.3.1853–26.8.1879', 'Ratified the New Reform (22 April 1866); in exile from August 1875', '批准新改革（1866年4月22日）；1875年8月起流亡', F),
    ('R010191', 1879, 1901, '1879–1901', '23.3.1879–24.9.1901', 'Apostolic administrator to 22 September 1879', '至1879年9月22日为宗座署理', F),
    ('R010196', 1901, 1901, '1901', '24.9.1901–27.12.1901', '', '', F),
    ('R010197', 1902, 1902, '1902', '2.1.1902–10.9.1902', 'Apostolic administrator, acting', '宗座署理，代理', T),
    ('R010198', 1902, 1906, '1902–1906', '10.9.1902–6.12.1906', '', '', F),
    ('R010201', 1907, 1919, '1907–1919', '11.7.1907–2.7.1919', '', '', F),
    ('R010203', 1919, 1920, '1919–1920', '2.7.1919–23.5.1920', 'Apostolic administrator, acting', '宗座署理，代理', T),
    ('R010206', 1920, 1940, '1920–1940', '23.5.1920–31.1.1940', 'Had Skossyreff arrested (1934); in exile at San Remo August 1936 – April 1938',
     '下令逮捕斯科瑟廖夫（1934年）；1936年8月至1938年4月流亡圣雷莫', F),
    ('R010210', 1940, 1943, '1940–1943', '31.1.1940–4.4.1943', 'Apostolic administrator, acting', '宗座署理，代理', T),
    ('R010211', 1943, 1969, '1943–1969', '4.4.1943–29.4.1969', '', '', F),
    ('R010216', 1969, 1971, '1969–1971', '29.4.1969–31.1.1971', 'Apostolic administrator (bishop of Lleida), acting', '宗座署理（莱里达主教），代理', T),
    ('R010218', 1971, 2003, '1971–2003', '31.1.1971–12.5.2003', 'Co-signed the constitution of 1993', '共同签署1993年宪法', F),
    ('R010227', 2003, 2025, '2003–2025', '12.5.2003–31.5.2025', '', '', F),
    ('R010235', 2025, '', '2025–present', '31.5.2025–present', '', '', F)]
for rid, s, e, wiki, ws, xe, xz, act in EP:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SA, acting=act)
chk_id('R010134', 1467, 1472, '1467–1472', '27.11.1467–11.12.1472', 'Bishop of Urgell (administrator), later Pope Alexander VI; re-titled: the legacy row '
       'had him as French co-prince', '乌赫尔主教（署理），后为教宗亚历山大六世；改正称号：旧行误作法国共治亲王', src=SA, title_id=EPI)
chk_id('R010200', 1906, 1907, '1907', '6.12.1906–11.7.1907', 'Apostolic vicar, acting', '宗座代牧，代理', src=SA, acting=T)
chk_id('R010136', 1472, 1515, '1472–1512; 1513–1515', '11.12.1472–8.1.1515', 'Bishop of Urgell; one episcopate across the Aragonese occupation of 1512–1513, '
       'which enwiki uses to split the list; re-titled: the legacy row had him as French co-prince', '乌赫尔主教；一任主教横跨1512—1513年阿拉贡占领期（英文维基据此'
       '分列）；改正称号：旧行误作法国共治亲王', src=SA, title_id=EPI)
dele('R010138', 'the second half of Pere Folc de Cardona\'s episcopate (1513–1515), joined to R010136 (WorldStatesmen: one episcopate 11 December 1472 – 8 '
     'January 1515)')
for rid in ('R010118', 'R010120', 'R010123', 'R010125'):
    dele(rid, 'a bishop of Urgell copied into the French co-prince column (the counts of Foix Gaston III and his successors held that title; enwiki list, '
         'WorldStatesmen)')
add(AND, MON, EPI, 'Joan Punyet', '若安·普涅特', 1551, 1552, '', '26.10.1551–22.10.1552', 'Bishop of Cyrene, apostolic administrator acting during the '
    'vacancy (not in the enwiki list)', '昔兰尼主教，于主教出缺期间以宗座署理身份代理（英文维基列表未列）', src=SA, acting=T, cert=PR)
WSF = ('WorldStatesmen lists the French co-princes collectively: the counts and countesses of Foix to 20 October 1620, then the kings of France',
       'WorldStatesmen仅总列法国共治亲王：至1620年10月20日为富瓦伯爵及女伯爵，此后为法国国王')
WSP = ('WorldStatesmen lists the French co-princes collectively as the heads of state of France (from 27 March 1806; vacant 21 September 1792 – 27 March '
       '1806; status unconfirmed 26 January 1812 – 1814)', 'WorldStatesmen仅总列法国共治亲王为法国元首（1806年3月27日起；1792年9月21日—1806年3月27日空缺；'
       '1812年1月26日—1814年地位未获确认）')
FR = [  # rid, s, e, enwiki years, note_en, note_zh, acting, period (0 = Foix, 1 = France)
    ('R010109', 1278, 1302, '1278–1302', 'Count of Foix, a party to the paréage', '富瓦伯爵，共治协定之一方', F, 0),
    ('R010111', 1302, 1315, '1302–1315', 'Count of Foix', '富瓦伯爵', F, 0), ('R010113', 1315, 1343, '1315–1343', 'Count of Foix', '富瓦伯爵', F, 0),
    ('R010116', 1343, 1391, '1343–1391', 'Count of Foix (Gaston Fébus)', '富瓦伯爵（加斯东·费布斯）', F, 0),
    ('R010127', 1391, 1398, '1391–1398', 'Count of Foix', '富瓦伯爵', F, 0), ('R010128', 1398, 1413, '1398–1413', 'Countess of Foix', '富瓦女伯爵', F, 0),
    ('R010129', 1413, 1436, '1413–1436', 'Count of Foix; ratified the Consell de la Terra (1419)', '富瓦伯爵；批准土地委员会（1419年）', F, 0),
    ('R010132', 1436, 1472, '1436–1472', 'Count of Foix', '富瓦伯爵', F, 0),
    ('R010135', 1472, 1483, '1472–1483', 'Count of Foix, King of Navarre from 1479', '富瓦伯爵，1479年起为纳瓦拉国王', F, 0),
    ('R010137', 1483, 1517, '1483–1517', 'Queen of Navarre, Countess of Foix', '纳瓦拉女王、富瓦女伯爵', F, 0),
    ('R010140', 1517, 1555, '1517–1555', 'King of Navarre, Count of Foix', '纳瓦拉国王、富瓦伯爵', F, 0),
    ('R010144', 1555, 1572, '1555–1572', 'Queen of Navarre, Countess of Foix', '纳瓦拉女王、富瓦女伯爵', F, 0),
    ('R010148', 1572, 1610, '1572–1610', 'King of Navarre, King of France as Henry IV from 1589; his edict of 1607 named the French head of state co-lord',
     '纳瓦拉国王，1589年起为法国国王亨利四世；其1607年敕令以法国元首为共治领主', F, 0),
    ('R010153', 1610, 1643, '1610–1643', 'King of France (Foix united to the crown 1620)', '法国国王（富瓦于1620年并入王室）', F, 0),
    ('R010157', 1643, 1715, '1643–1715', 'King of France', '法国国王', F, 1), ('R010165', 1715, 1774, '1715–1774', 'King of France', '法国国王', F, 1),
    ('R010171', 1774, 1792, '1774–1792', 'King of France, deposed', '法国国王，被废', F, 1),
    ('R010175', 1806, 1812, '1806–1812', 'Emperor of the French; restored the co-principality (27 March 1806)', '法国皇帝；恢复共治（1806年3月27日）', F, 2),
    ('R010176', 1814, 1815, '1814–1815', 'King of France', '法国国王', F, 2),
    ('R010178', 1815, 1815, '1815', 'Emperor of the French in the Hundred Days', '百日王朝之法国皇帝', F, 2),
    ('R010179', 1815, 1824, '1815–1824', 'King of France', '法国国王', F, 2), ('R010182', 1824, 1830, '1824–1830', 'King of France', '法国国王', F, 2),
    ('R010184', 1830, 1848, '1830–1848', 'King of the French', '法国人的国王', F, 2),
    ('R010185', 1848, 1852, '1848–1852', 'President of the French Republic', '法兰西共和国总统', F, 2),
    ('R010186', 1852, 1870, '1852–1870', 'Emperor of the French; ratified the New Reform (1869)', '法国皇帝；批准新改革（1869年）', F, 2)] + [
    (rid, s, e, f'{s}–{e}' if s != e else f'{s}', 'President of the French Republic', '法兰西共和国总统', F, 2) for rid, s, e in [
        ('R010188', 1871, 1873), ('R010189', 1873, 1879), ('R010190', 1879, 1887), ('R010192', 1887, 1894), ('R010193', 1894, 1895), ('R010194', 1895, 1899),
        ('R010195', 1899, 1906), ('R010199', 1906, 1913), ('R010202', 1913, 1920), ('R010204', 1920, 1920), ('R010205', 1920, 1924), ('R010207', 1924, 1931),
        ('R010208', 1931, 1932), ('R010209', 1932, 1940), ('R010212', 1947, 1954), ('R010213', 1954, 1959), ('R010214', 1959, 1969), ('R010217', 1969, 1974),
        ('R010220', 1974, 1981), ('R010221', 1981, 1995), ('R010226', 1995, 2007), ('R010229', 2007, 2012), ('R010232', 2012, 2017)]] + [
    ('R010215', 1969, 1969, '1969', 'President of the Senate, acting President of the French Republic (28 April – 20 June 1969)', '参议院议长，代理法兰西共和国总统'
     '（1969年4月28日—6月20日）', T, 2),
    ('R010219', 1974, 1974, '1974', 'President of the Senate, acting President of the French Republic (2 April – 27 May 1974)', '参议院议长，代理法兰西共和国总统'
     '（1974年4月2日—5月27日）', T, 2),
    ('R010233', 2017, '', '2017–present', 'President of the French Republic', '法兰西共和国总统', F, 2)]
for rid, s, e, wiki, xe, xz, act, per in FR:
    w2 = WSF if per < 2 else WSP
    chk_id(rid, s, e, wiki, None, f'{xe}. {w2[0]}', f'{xz}。{w2[1]}', src=SA, acting=act)
for en, zh, s, e, xe, xz in [
        ('Philippe Pétain', '菲利普·贝当', 1940, 1944, 'Chief of the French State, who assumed the style of co-prince on 24 September 1940; the French vicar stayed loyal to '
         'Vichy until 14 September 1944 (WorldStatesmen); the enwiki list leaves 1940–1947 blank', '法兰西国元首，1940年9月24日起自称共治亲王；法国代理官至1944年9月14日'
         '效忠维希（WorldStatesmen）；英文维基列表1940—1947年空缺'),
        ('Charles de Gaulle', '夏尔·戴高乐', 1944, 1946, 'Chairman of the Provisional Government of the French Republic, head of state from the liberation (the French '
         'vicar answered to Free France from 14 September 1944) to 26 January 1946', '法兰西共和国临时政府主席，自解放起为国家元首（法国代理官自1944年9月14日起听命于'
         '自由法国），至1946年1月26日'),
        ('Félix Gouin', '费利克斯·古安', 1946, 1946, 'Chairman of the Provisional Government (26 January – 24 June 1946)', '临时政府主席（1946年1月26日—6月24日）'),
        ('Georges Bidault', '乔治·比多', 1946, 1946, 'Chairman of the Provisional Government (24 June – 28 November 1946)', '临时政府主席（1946年6月24日—11月28日）'),
        ('Léon Blum', '莱昂·布鲁姆', 1946, 1947, 'Chairman of the Provisional Government (16 December 1946 – 16 January 1947)', '临时政府主席（1946年12月16日—1947年1月16日）')]:
    add(AND, MON, FCP, en, zh, s, e, '', '1940–1947', f'{xe}. The French head of state as co-prince (the French rows of P02099 and P01115)',
        f'{xz}。法国元首为共治亲王（P02099与P01115之法国行）', src=SA, cert=PR, wsname='WorldStatesmen (the French heads of state as co-princes)')
for rid, s, e, wiki, ws, xe, xz in [
        ('R010222', 1982, 1984, '8.1.1982–21.5.1984', '=', 'The first head of government, chairing the Executive Council', '首任政府首脑，主持行政委员会'),
        ('R010223', 1984, 1990, '21.5.1984–12.1.1990', '=', '', ''),
        ('R010224', 1990, 1994, '12.1.1990–7.12.1994', '=', 'Second time; the constitution of 1993', '第二次；1993年宪法'),
        ('R010225', 1994, 2005, '7.12.1994–27.5.2005', '=', '', ''),
        ('R010228', 2005, 2009, '27.5.2005–5.6.2009', '=', '', ''),
        ('R010230', 2009, 2011, '5.6.2009–28.4.2011', '=', 'López Agràs acted until 12 May 2011 (14 days)', '洛佩斯·阿格拉斯代理至2011年5月12日（14日）'),
        ('R010231', 2011, 2019, '12.5.2011–23.3.2015; 1.4.2015–16.5.2019', '=', 'Two terms with Saboya acting for nine days (2015)', '两届，其间萨沃亚代理九日（2015年）'),
        ('R010234', 2019, '', '16.5.2019–present', '16.5.2019–26.4.2023; 15.5.2023–present', 'Gallardo acted 26 April – 15 May 2023 (19 days)', '加利亚多于2023年4月26日—5月15日代理（19日）')]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SA)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
ALL = (R1, RES, R2, FRA_, ESP, POR, AND)
SRC = {R1: SS, RES: SS, R2: SS, FRA_: SS, ESP: SS, POR: SP_, AND: SA}
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])

# government types (Ph2 a: each change at a phase start)
for pid_, s, e, val, nen, nzh in [
        (R1, 1873, 1874, 'gov.rep.parliamentary', 'The Cortes elected the President of the Executive Power, who led the government; the federal constitution was never '
         'adopted', '议会选举行政权力主席并由其领导政府；联邦宪法始终未通过'),
        (R1, 1874, 1874, 'gov.military', 'Serrano\'s executive after Pavía\'s coup, without Cortes or constitution', '帕维亚政变后塞拉诺之行政权力，无议会亦无宪法'),
        (RES, 1874, 1923, 'gov.mon.constitutional', 'The Constitution of 1876: king and Cortes, the turno of the dynastic parties managed through caciquismo; universal male '
         'suffrage from 1890', '1876年宪法：国王与议会，经地方豪强操控之王朝两党轮替；1890年起成年男子普选'),
        (RES, 1923, 1931, 'gov.military', 'The constitution suspended; Primo de Rivera\'s Military (1923) and Civil (1925) Directories, then government by decree under '
         'Berenguer and Aznar', '中止宪法；普里莫·德·里韦拉之军事（1923年）与文官（1925年）执政府，其后贝伦格尔与阿斯纳尔之敕令统治'),
        (R2, 1931, 1931, 'gov.provisional', 'The Provisional Government of the Republic and the Constituent Cortes', '共和国临时政府与制宪议会'),
        (R2, 1931, 1939, 'gov.rep.parliamentary', 'The constitution of 1931: a unicameral Cortes, a president elected for six years and a government responsible to the '
         'Cortes', '1931年宪法：一院制议会，任期六年之民选总统，对议会负责之政府'),
        (FRA_, 1936, 1975, 'gov.personalist', 'Franco as head of state, of government and of the single movement (FET y de las JONS) with the Fundamental Laws; the '
         'National Defence Junta (July–September 1936) lasted under a year', '佛朗哥兼任国家元首、政府首脑及唯一运动（西班牙传统主义长枪党）领袖，依诸基本法统治；'
         '国防洪他（1936年7—9月）不足一年'),
        (ESP, 1975, 1978, 'gov.mon', 'The king under the Fundamental Laws of the Spanish State until the Constitution, with the Law for Political Reform (1976) and the '
         'elected Cortes (1977)', '宪法颁布前国王依西班牙国诸基本法统治，并有《政治改革法》（1976年）与民选议会（1977年）'),
        (ESP, 1978, '', 'gov.mon.constitutional', 'The Constitution of 1978: a parliamentary monarchy with autonomous communities', '1978年宪法：设自治区之议会君主制'),
        (POR, 1910, 1911, 'gov.provisional', 'The Provisional Government of the Republic', '共和国临时政府'),
        (POR, 1911, 1926, 'gov.rep.parliamentary', 'The constitution of 1911: a president elected by Congress and governments responsible to it; Sidónio Pais\'s '
         'presidentialist rule (December 1917 – December 1918) is noted, not a row', '1911年宪法：国会选举总统，政府对国会负责；西多尼奥·派斯之总统制统治（1917年12月—'
         '1918年12月）记于注中，不另立行'),
        (POR, 1926, 1933, 'gov.military', 'The National Dictatorship of the armed forces', '武装部队之国家专政'),
        (POR, 1933, 1974, 'gov.party', 'The Estado Novo: the corporative constitution of 1933 with the National Union (from 1970 People\'s National Action) as the only '
         'legal party', '新国家：1933年社团主义宪法，国民联盟（1970年起为人民国民行动）为唯一合法政党'),
        (POR, 1974, 1976, 'gov.provisional', 'The Junta of National Salvation, the Armed Forces Movement and six provisional governments; the Constituent Assembly '
         '(1975)', '救国委员会、武装部队运动与六届临时政府；制宪议会（1975年）'),
        (POR, 1976, '', 'gov.rep.semi_presidential', 'The constitution of 1976: an elected president and a government responsible to the Assembly of the Republic; the '
         'Council of the Revolution to 1982', '1976年宪法：民选总统与对共和国议会负责之政府；革命委员会至1982年'),
        (AND, 1278, 1812, 'gov.mon.feudal', 'Two co-lords under the paréages, each with a vicar (veguer) and tribute in alternate years; the Consell de la Terra of the '
         'parishes from 1419', '共治协定下之两位共治领主，各设代理官，隔年征贡；1419年起有各教区之土地委员会'),
        (AND, 1814, 1866, 'gov.mon.feudal', 'The co-princes, their vicars and the oligarchic council of the parishes', '共治亲王、其代理官与各教区之寡头委员会'),
        (AND, 1866, 1993, 'gov.mon', 'The co-princes with a General Council elected by the heads of households (New Reform, 1866), by all men from 1933 and all adults '
         'from 1970; the Executive Council from 1982', '共治亲王与由户主选出之总委员会（新改革，1866年），1933年起由全体男子、1970年起由全体成年人选出；1982年起设行政委员会'),
        (AND, 1993, '', 'gov.mon.constitutional', 'The constitution of 1993: a parliamentary co-principality, the co-princes as constitutional heads of state', '1993年宪法：'
         '议会制共治公国，共治亲王为立宪国家元首')]:
    A(pid_, 'government_type', val, '', s, e, nen, nzh)
SPS = {pid_: [(int(s['start']), int(s['end']) if s['end'] else '') for s in d.spans(pid_)] for pid_ in ALL}
for pid_, a_, b_, role_, nen, nzh in [
        (R1, 1873, 1874, 'predominant', 'Catholic Christianity, maintained by the state under the Constitution of 1869, which allowed other cults; separation was planned, '
         'not enacted', '天主教，依1869年宪法由国家供养，允许其他宗教；政教分离仅有计划，未实施'),
        (RES, 1874, 1931, 'official', 'Catholic Christianity, the religion of the state (Constitution of 1876, art. 11), other cults tolerated in private',
         '天主教，国教（1876年宪法第11条），他教私下容许'),
        (R2, 1931, 1939, 'predominant', 'Catholic Christianity; no state religion under the constitution of 1931', '天主教；1931年宪法下无国教'),
        (FRA_, 1936, 1975, 'official', 'Catholic Christianity, the religion of the state (National Catholicism; the concordat of 1953)', '天主教，国教（国家天主教主义；1953年政教协定）'),
        (POR, 1910, '', 'predominant', 'Catholic Christianity; church and state separated by the law of 1911 (the concordat of 1940 restored church property)',
         '天主教；1911年法律政教分离（1940年政教协定归还教会财产）')]:
    A(pid_, 'religion', 'rel.catholicism', role_, a_, b_, nen, nzh)
A(ESP, 'religion', 'rel.catholicism', 'official', 1975, 1978, 'Catholic Christianity, the religion of the state until the Constitution', '天主教，宪法颁布前为国教')
A(ESP, 'religion', 'rel.catholicism', 'majority', 1978, '', 'Catholic Christianity, no longer the state religion (art. 16); a declining majority', '天主教，不再为国教（第16条）；'
  '比例下降之多数', cert=PR)
for a_, b_ in SPS[AND]:
    A(AND, 'religion', 'rel.catholicism', 'official', a_, b_, 'Catholic Christianity; the Bishop of Urgell is co-prince', '天主教；乌赫尔主教为共治亲王')
for pid_ in (R1, RES, R2, FRA_, ESP):
    a_, b_ = SPS[pid_][0]
    A(pid_, 'language', 'lang.spanish', 'official', a_, b_, 'Castilian Spanish' + ('; Catalan, Basque and Galician co-official in their communities' if pid_ == ESP else
      '; Catalan official in Catalonia under the statute of 1932' if pid_ == R2 else ''), '卡斯蒂利亚西班牙语' + ('；加泰罗尼亚语、巴斯克语与加利西亚语于其自治区同为官方语言'
      if pid_ == ESP else '；1932年自治章程下加泰罗尼亚语为加泰罗尼亚官方语言' if pid_ == R2 else ''))
    A(pid_, 'ethnic_group', 'eth.spaniard', 'predominant', a_, b_, 'Spaniards, with Catalans, Basques and Galicians; the colonial peoples of Cuba, Puerto Rico and the '
      'Philippines to 1898 and of Africa' if pid_ in (R1, RES) else 'Spaniards, with Catalans, Basques and Galicians', '西班牙人，兼有加泰罗尼亚人、巴斯克人与加利西亚人；'
      '1898年前之古巴、波多黎各、菲律宾及非洲之殖民地民族' if pid_ in (R1, RES) else '西班牙人，兼有加泰罗尼亚人、巴斯克人与加利西亚人', cert=PR)
    A(pid_, 'ethnic_group', 'eth.spaniard', 'ruling', a_, b_, 'Spanish (Castilian-speaking) governments', '西班牙（讲卡斯蒂利亚语）政府')
A(POR, 'language', 'lang.portuguese', 'official', 1910, '', 'Portuguese (Mirandese recognised 1999)', '葡萄牙语（1999年承认米兰达语）')
A(POR, 'ethnic_group', 'eth.portuguese', 'predominant', 1910, '', 'Portuguese, with the colonial peoples of Africa and Asia to 1975', '葡萄牙人，1975年前兼有亚非殖民地民族', cert=PR)
A(POR, 'ethnic_group', 'eth.portuguese', 'ruling', 1910, '', 'Portuguese governments', '葡萄牙政府')
for a_, b_ in SPS[AND]:
    A(AND, 'language', 'lang.catalan', 'official', a_, b_, 'Catalan', '加泰罗尼亚语')
    A(AND, 'ethnic_group', 'eth.catalan', 'ruling', a_, b_, 'The Andorran heads of households and parishes (Catalan-speaking)', '安道尔户主与各教区（讲加泰罗尼亚语）')
A(AND, 'ethnic_group', 'eth.catalan', 'predominant', 1278, 1812, 'Catalan-speaking Andorrans of the six parishes', '六教区讲加泰罗尼亚语之安道尔人', cert=PR)
A(AND, 'ethnic_group', 'eth.catalan', 'predominant', 1814, 1950, 'Catalan-speaking Andorrans of the six parishes', '六教区讲加泰罗尼亚语之安道尔人', cert=PR)
A(AND, 'ethnic_group', 'eth.catalan', 'major', 1950, '', 'Andorran nationals, a minority since the immigration of the tourist economy', '安道尔公民，旅游经济带来移民后成为少数', cert=PR)
A(AND, 'ethnic_group', 'eth.spaniard', 'major', 1950, '', 'Spanish residents, the largest foreign group, with Portuguese and French', '西班牙籍居民，最大之外籍群体，另有葡萄牙人与法国人', cert=PR)
for pid_, s, e, pl, nen, nzh in [
        (R1, 1873, 1874, 'place.madrid', 'Madrid', '马德里'), (RES, 1874, 1931, 'place.madrid', 'Madrid', '马德里'),
        (R2, 1931, 1936, 'place.madrid', 'Madrid', '马德里'),
        (R2, 1936, 1937, 'place.valencia', 'Valencia (WorldStatesmen: 6 November 1936 – 31 October 1937)', '巴伦西亚（WorldStatesmen：1936年11月6日—1937年10月31日）'),
        (R2, 1937, 1939, 'place.barcelona', 'Barcelona (31 October 1937 – 26 January 1939), then Figueres and Elda', '巴塞罗那（1937年10月31日—1939年1月26日），后为菲格雷斯与埃尔达'),
        (FRA_, 1936, 1939, 'place.burgos', 'Burgos, seat of the Junta and the government (WorldStatesmen: 18 July 1936 – 18 October 1939)', '布尔戈斯，洪他与政府驻地'
         '（WorldStatesmen：1936年7月18日—1939年10月18日）'),
        (FRA_, 1939, 1975, 'place.madrid', 'Madrid (Franco at El Pardo)', '马德里（佛朗哥居埃尔帕尔多宫）'), (ESP, 1975, '', 'place.madrid', 'Madrid', '马德里'),
        (POR, 1910, '', 'place.lisbon', 'Lisbon', '里斯本'),
        (AND, 1278, 1812, 'place.andorra_la_vella', 'Andorra la Vella, where the Consell met (in the Casa de la Vall from 1702)', '安道尔城，委员会集会之地（1702年起于谷地之家）'),
        (AND, 1814, '', 'place.andorra_la_vella', 'Andorra la Vella (the Casa de la Vall)', '安道尔城（谷地之家）')]:
    A(pid_, 'capital', pl, 'seat', s, e, nen, nzh, cert=PR if (pid_ == AND and s == 1278) else C)

# ------------------------------------------------------------------ 5. names, relations
for pid_, typ, en, zh, s, e, nen, nzh in [
        (R1, 'official', 'Spanish Republic', '西班牙共和国', 1873, 1874, 'República Española', '西班牙共和国'),
        (RES, 'official', 'Spanish Monarchy', '西班牙君主国', 1874, 1931, 'Monarquía Española (WorldStatesmen)', '西班牙君主国（WorldStatesmen）'),
        (RES, 'historiographic', 'Restoration', '复辟时期', 1874, 1931, 'La Restauración', '复辟时期'),
        (R2, 'official', 'Spanish Republic', '西班牙共和国', 1931, 1939, 'República Española', '西班牙共和国'),
        (FRA_, 'official', 'Spanish State', '西班牙国', 1936, 1975, 'Estado Español; declared a kingdom in 1947', '西班牙国；1947年宣布为王国'),
        (ESP, 'official', 'Spanish State', '西班牙国', 1975, 1978, 'Estado Español until the Constitution', '宪法颁布前为西班牙国'),
        (ESP, 'official', 'Spain', '西班牙', 1978, '', 'España (Constitution of 1978); Reino de España in common use', '西班牙（1978年宪法）；常称西班牙王国'),
        (POR, 'official', 'Portuguese Republic', '葡萄牙共和国', 1910, '', 'República Portuguesa', '葡萄牙共和国'),
        (POR, 'historiographic', 'National Dictatorship', '国家专政', 1926, 1933, 'Ditadura Nacional', '国家专政'),
        (POR, 'historiographic', 'Third Portuguese Republic', '葡萄牙第三共和国', 1976, '', 'The republic of the constitution of 1976', '1976年宪法之共和国'),
        (AND, 'official', 'Valleys of Andorra', '安道尔诸谷', 1278, 1812, 'Valls d\'Andorra (WorldStatesmen: Valle Handorrensis)', '安道尔诸谷（WorldStatesmen：Valle Handorrensis）'),
        (AND, 'official', 'Valleys of Andorra', '安道尔诸谷', 1814, 1993, 'Valls d\'Andorra', '安道尔诸谷'),
        (AND, 'official', 'Principality of Andorra', '安道尔公国', 1993, '', 'Principat d\'Andorra (constitution of 1993)', '安道尔公国（1993年宪法）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)
d.add_relation(ESP, RES, 'restoration_of', certainty=C, source=SS, note_en='Juan Carlos I, grandson of Alfonso XIII, after 44 years (§3.3)',
               note_zh='阿方索十三世之孙胡安·卡洛斯一世，相隔44年（§3.3）')

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²; colonies count to the state, §7b)
def M(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    pe = '' if pm != 'estimate' else '; rough estimate'
    pz = '' if pm != 'estimate' else '；粗略估计'
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{pe}).',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{pz}）。')
def GA(a, ay, name, yrs_, en_x='', zh_x=''):
    return (a, ay, 'gis', CLIO, PR, f'Cliopatria "{name}" {yrs_}' + (f'; {en_x}' if en_x else ''), f'Cliopatria“{name}”{yrs_}年' + (f'；{zh_x}' if zh_x else ''))
def PA(a, ay, en, zh, src=W, cert=C):
    return (a, ay, 'published', src, cert, en, zh)
def DA(a, ay, en, zh, src=W):
    return (a, ay, 'derived', src, PR, en, zh)
def EP_(p, py, en, zh, cert=DI, src=W):
    return (p, py, 'estimate', src, cert, en, zh)
def PP(p, py, en, zh, src=W, m='published', cert=C):
    return (p, py, m, src, cert, en, zh)
def MM(a, p):
    return M(a[0], a[1], a[2], a[3], a[4], a[5], a[6], p[0], p[1], p[2], p[3], p[4], p[5], p[6])
SE_, LS_, LP2, LA2 = '(Spanish Empire)', ';'.join((W, LE)), ';'.join((W, LP)), ';'.join((W, LA))
SPAIN = ('enwiki "Spain": 505,990 km²', '英文维基“西班牙”：505,990平方公里')
PORT = ('enwiki "Portugal": 92,230 km², with the Azores and Madeira', '英文维基“葡萄牙”：92,230平方公里，含亚速尔与马德拉')
ANDA = ('enwiki "Andorra": 467.63 km², the borders unchanged since 1278', '英文维基“安道尔”：467.63平方公里，边界自1278年未变')
MEAS = {
  R1: [MM(GA(985.0, 1873, 'First Spanish Republic', '1873–1876', 'with Cuba, Puerto Rico, the Philippines and the African posts', '含古巴、波多黎各、菲律宾与非洲据点'),
          EP_(24.0, 1873, 'Spain 16.37 million (enwiki series, 1873) with Cuba, Puerto Rico and the Philippines', '西班牙1637万（英文维基序列，1873年），加古巴、波多黎各与菲律宾', src=LS_)),
       MM(GA(985.0, 1874, 'First Spanish Republic', '1873–1876', 'the same layer', '同一图层'),
          EP_(24.1, 1874, 'Spain 16.43 million (1874) with the colonies', '西班牙1643万（1874年），加殖民地', src=LS_))],
  RES: [MM(GA(988.57, 1882, SE_, '1880–1884'), EP_(24.7, 1880, 'Spain 16.86 million (1880) with Cuba, Puerto Rico and the Philippines', '西班牙1686万（1880年），加古巴、波多黎各与菲律宾', src=LS_)),
        MM(GA(1294.16, 1892, SE_, '1890–1894', 'with the Carolines and the Sahara coast', '含加罗林群岛与撒哈拉海岸'),
           EP_(26.7, 1890, 'Spain 17.76 million (1890) with the colonies', '西班牙1776万（1890年），加殖民地', src=LS_)),
        MM(GA(854.14, 1915, SE_, '1912–1921', 'Spain with the Moroccan protectorate and the African colonies after 1898', '1898年后西班牙连同摩洛哥保护地与非洲殖民地'),
           EP_(20.5, 1910, 'Spain 19.77 million (1910) with the protectorate and colonies', '西班牙1977万（1910年），加保护地与殖民地', src=LS_)),
        MM(GA(854.14, 1927, SE_, '1926–1929'), EP_(23.0, 1925, 'Spain 22.16 million (1925) with the protectorate and colonies', '西班牙2216万（1925年），加保护地与殖民地', src=LS_))],
  R2: [MM(DA(854.09, 1931, 'Cliopatria "Second Spanish Republic" 1932–1935 (no layer for 1931); the frontiers unchanged', 'Cliopatria“Second Spanish Republic”1932—1935年（1931年无图层）；边界未变', src=';'.join((CLIO, W))), EP_(24.3, 1931, 'Spain 23.51 million (1931) with the protectorate and colonies', '西班牙2351万（1931年），加保护地与殖民地', src=LS_)),
       MM(GA(854.09, 1934, 'Second Spanish Republic', '1932–1935', 'the same layer', '同一图层'),
          EP_(24.9, 1933, 'Spain about 24.1 million (1933, between the 1931 and 1936 figures) with the protectorate and colonies', '西班牙约2410万（1933年，介于1931与1936年数之间），加保护地与殖民地', src=LS_)),
       MM(GA(647.12, 1937, 'Second Spanish Republic', '1936–1937', 'the Republican zone; 515.5 in 1938', '共和国区；1938年为51.55万'),
          EP_(14.0, 1937, 'the Republican zone of a Spain of 25 million', '全西班牙2500万中之共和国区', src=LS_))],
  FRA_: [MM(GA(338.69, 1938, 'Spanish Nationalists', '1938', '207.7 in 1936–1937; the Moroccan protectorate and the islands not drawn', '1936—1937年为20.77万；摩洛哥保护地与岛屿未绘'),
            EP_(12.0, 1937, 'the Nationalist zone with the protectorate', '国民军区加保护地', src=LS_)),
         MM(GA(854.24, 1950, 'Francoist Spain', '1945–1957', 'with the Moroccan protectorate (to 1956), Ifni, the Sahara and Guinea', '含摩洛哥保护地（至1956年）、伊夫尼、撒哈拉与几内亚'),
            EP_(27.9, 1945, 'Spain 26.77 million (1945) with the protectorate and colonies', '西班牙2677万（1945年），加保护地与殖民地', src=LS_)),
         MM(GA(813.94, 1965, 'Francoist Spain', '1961–1972', 'after the Moroccan independence and Tarfaya (1958)', '摩洛哥独立与塔尔法亚（1958年）之后'),
            EP_(32.3, 1965, 'Spain 32.06 million (1965) with the Sahara, Ifni and Guinea', '西班牙3206万（1965年），加撒哈拉、伊夫尼与几内亚', src=LS_)),
         MM(GA(784.33, 1974, 'Francoist Spain', '1973–1975', 'after Guinea (1968) and Ifni (1969), with the Sahara', '几内亚（1968年）与伊夫尼（1969年）之后，含撒哈拉'),
            EP_(34.5, 1972, 'Spain 34.41 million (1972) with the Sahara', '西班牙3441万（1972年），加撒哈拉', src=LS_))],
  ESP: [MM(PA(505.99, 1977, SPAIN[0] + '; the Sahara handed over by the Madrid Accords (1975–1976)', SPAIN[1] + '；撒哈拉依马德里协定移交（1975—1976年）', src=LS_),
           PP(35.95, 1976, 'enwiki series: 35.95 million (1976)', '英文维基序列：3595万（1976年）', src=LS_)),
        MM(PA(505.99, 1990, SPAIN[0], SPAIN[1], src=LS_), PP(38.85, 1990, 'enwiki series: 38.85 million (1990)', '英文维基序列：3885万（1990年）', src=LS_)),
        MM(PA(505.99, 2000, SPAIN[0], SPAIN[1], src=LS_), PP(40.47, 2000, 'enwiki series: 40.47 million (2000)', '英文维基序列：4047万（2000年）', src=LS_)),
        MM(PA(505.99, 2024, SPAIN[0], SPAIN[1], src=LS_), PP(48.63, 2024, 'enwiki series: 48.63 million (2024)', '英文维基序列：4863万（2024年）', src=LS_))],
  POR: [MM(GA(1965.04, 1911, 'Portuguese Republic', '1911', 'with Angola, Mozambique, Guinea, Cape Verde, São Tomé, India, Macau and Timor', '含安哥拉、莫桑比克、几内亚、佛得角、圣多美、印度、澳门与帝汶'),
           EP_(13.5, 1910, 'Portugal 5.89 million (1910) with the colonies', '葡萄牙589万（1910年），加殖民地', src=LP2)),
        MM(GA(2201.91, 1920, 'Portuguese Republic', '1919–1923', 'with the colonies after the frontier settlements', '边界确定后含殖民地'),
           EP_(14.0, 1920, 'Portugal 6.03 million (1920) with the colonies', '葡萄牙603万（1920年），加殖民地', src=LP2)),
        MM(DA(2201.91, 1930, 'Cliopatria "Portuguese Republic" 1924–1925 (no layer for 1926–1975); the frontiers unchanged', 'Cliopatria“Portuguese Republic”1924—1925年'
              '（1926—1975年无图层）；边界未变', src=';'.join((CLIO, W))), EP_(15.5, 1930, 'Portugal 6.80 million (1930) with the colonies', '葡萄牙680万（1930年），加殖民地', src=LP2)),
        MM(DA(2201.91, 1950, 'Cliopatria "Portuguese Republic" 1924–1925 (no layer for 1926–1975); the frontiers unchanged to 1954', 'Cliopatria“Portuguese Republic”'
              '1924—1925年（1926—1975年无图层）；边界至1954年未变', src=';'.join((CLIO, W))),
           EP_(19.7, 1950, 'Portugal 8.41 million (1950) with Angola, Mozambique and the smaller colonies', '葡萄牙841万（1950年），加安哥拉、莫桑比克与较小殖民地', src=LP2)),
        MM(DA(2198.0, 1965, 'the colonial empire less Portuguese India (lost 1954–1961, about 4 thousand km²)', '殖民帝国减去葡属印度（1954—1961年丧失，约4千平方公里）', src=';'.join((CLIO, W))),
           EP_(23.0, 1965, 'Portugal 9.00 million (1965) with the colonies', '葡萄牙900万（1965年），加殖民地', src=LP2)),
        MM(PA(92.23, 1976, PORT[0] + ', with Macau; the African colonies independent 1974–1975', PORT[1] + '，含澳门；非洲殖民地于1974—1975年独立', src=LP2),
           PP(9.31, 1975, 'enwiki series: 9.31 million (1975), with the returnees', '英文维基序列：931万（1975年），含归国者', src=LP2)),
        MM(PA(92.23, 1980, PORT[0], PORT[1], src=LP2), PP(9.82, 1980, 'enwiki series: 9.82 million (1980)', '英文维基序列：982万（1980年）', src=LP2)),
        MM(PA(92.23, 1995, PORT[0], PORT[1], src=LP2), PP(10.04, 1995, 'enwiki series: 10.04 million (1995)', '英文维基序列：1004万（1995年）', src=LP2)),
        MM(PA(92.23, 2024, PORT[0], PORT[1], src=LP2), PP(11.39, 2024, 'enwiki series: 11.39 million (2024)', '英文维基序列：1139万（2024年）', src=LP2))],
  AND: [MM(PA(0.468, 1350, ANDA[0], ANDA[1], src=LA2, cert=PR), EP_(0.003, 1350, 'a few thousand in the six parishes', '六教区数千人', src=LA2)),
        MM(PA(0.468, 1500, ANDA[0], ANDA[1], src=LA2, cert=PR), EP_(0.0032, 1500, 'a few thousand', '数千人', src=LA2)),
        MM(PA(0.468, 1700, ANDA[0], ANDA[1], src=LA2, cert=PR), EP_(0.004, 1700, 'about 4,000', '约4000人', src=LA2)),
        MM(PA(0.468, 1800, ANDA[0], ANDA[1], src=LA2, cert=PR), EP_(0.0045, 1800, 'about 4,500', '约4500人', src=LA2)),
        MM(PA(0.468, 1840, ANDA[0], ANDA[1], src=LA2), EP_(0.005, 1840, 'about 5,000', '约5000人', src=LA2)),
        MM(PA(0.468, 1900, ANDA[0], ANDA[1], src=LA2), EP_(0.0052, 1900, 'about 5,000', '约5000人', src=LA2)),
        MM(PA(0.468, 1950, ANDA[0], ANDA[1], src=LA2), PP(0.0061, 1950, 'enwiki "Demographics of Andorra": 6,100 (1950)', '英文维基“安道尔人口”：6100人（1950年）', src=LA2)),
        MM(PA(0.468, 1990, ANDA[0], ANDA[1], src=LA2), PP(0.0527, 1990, 'enwiki "Demographics of Andorra": 52,700 (1990)', '英文维基“安道尔人口”：52,700人（1990年）', src=LA2)),
        MM(PA(0.468, 2021, ANDA[0], ANDA[1], src=LA2), PP(0.079, 2021, 'enwiki "Andorra": 79,034 (2021)', '英文维基“安道尔”：79,034人（2021年）', src=LA2))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end']) if x['end'] else 2026) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 9999)))]
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    # Spain
    ('Cantonal Rebellion', '诸州叛乱', 'evt.revolt', 1873, 1874, [(R1, 'affected', '')],
     'Intransigent federalists proclaimed independent cantons at Cartagena, Valencia, Seville and other cities (from 12 July 1873); Cartagena held out until 12 January 1874 (X1031).',
     '不妥协之联邦派于卡塔赫纳、巴伦西亚、塞维利亚等城宣告独立州郡（1873年7月12日起）；卡塔赫纳坚守至1874年1月12日（X1031）。', dict(wikidata='Q3100354', source=SS)),
    ('Pavía coup', '帕维亚政变', 'evt.coup', 1874, 1874, [(R1, 'party', PH_)],
     'General Manuel Pavía\'s troops dissolved the Cortes as Castelar fell (3 January 1874); Serrano took power as President of the Executive Power.',
     '曼努埃尔·帕维亚将军之部队于卡斯特拉尔下台之际解散议会（1874年1月3日）；塞拉诺以行政权力主席身份掌权。', dict(source=SS)),
    ('Pronunciamiento of Sagunto', '萨贡托军事宣言', 'evt.coup', 1874, 1874, [(R1, 'affected', EN_), (RES, 'party', ST_)],
     'General Martínez Campos proclaimed Alfonso XII king at Sagunto (29 December 1874); the government in Madrid gave way.', '马丁内斯·坎波斯将军于萨贡托拥立阿方索十二世（1874年12月29日）；马德里政府让步。',
     dict(source=SS)),
    ('Spanish Constitution of 1876', '1876年西班牙宪法', 'evt.constitution', 1876, 1876, [(RES, 'party', '')],
     'Cánovas\'s constitution of king and Cortes, the state religion and the restricted suffrage later widened (30 June 1876); in force until 1923.',
     '卡诺瓦斯之宪法：国王与议会、国教及后来扩大之有限选举权（1876年6月30日）；施行至1923年。', dict(wikidata='Q2995223', source=SS)),
    ('Pact of El Pardo', '埃尔帕尔多协定', 'evt.succession', 1885, 1885, [(RES, 'party', PH_)],
     'At Alfonso XII\'s death Cánovas and Sagasta agreed to alternate in power and support the regency of Maria Christina (November 1885).', '阿方索十二世去世时卡诺瓦斯与萨加斯塔约定轮流执政并支持玛丽亚·克里斯蒂娜摄政（1885年11月）。',
     dict(wikidata='Q3360300', source=SS)),
    ('Cuban War of Independence', '古巴独立战争', 'evt.war', 1895, 1898, [(RES, 'party', '')],
     'Martí\'s and Gómez\'s insurrection against Spanish rule (24 February 1895), fought with reconcentration camps, until the American intervention.', '马蒂与戈麦斯反抗西班牙统治之起义'
     '（1895年2月24日），伴以集中营，至美国干预。', dict(wikidata='Q1514908', source=SS)),
    ('Spanish–American War', '美西战争', 'evt.war', 1898, 1898, [(RES, 'party', '')],
     'The United States defeated Spain at Manila Bay and Santiago de Cuba (April–August 1898); Spain lost Cuba, Puerto Rico, the Philippines and Guam.', '美国于马尼拉湾与圣地亚哥'
     '击败西班牙（1898年4—8月）；西班牙失去古巴、波多黎各、菲律宾与关岛。', dict(wikidata='Q12583', source=SS)),
    ('Majority of Alfonso XIII', '阿方索十三世成年亲政', 'evt.succession', 1902, 1902, [(RES, 'party', PH_)],
     'Alfonso XIII came of age and swore the constitution (17 May 1902), ending his mother\'s regency.', '阿方索十三世成年并宣誓遵守宪法（1902年5月17日），其母摄政结束。', dict(source=SS)),
    ('Tragic Week (Spain)', '悲剧周', 'evt.revolt', 1909, 1909, [(RES, 'affected', '')],
     'A general strike against the call-up for Morocco turned into riots and church burnings in Barcelona (26 July – 2 August 1909); Ferrer\'s execution brought down Maura.',
     '反对征召赴摩洛哥之总罢工于巴塞罗那演变为暴乱与焚烧教堂（1909年7月26日—8月2日）；费雷尔被处决导致毛拉下台。', dict(wikidata='Q1142553', source=SS)),
    ('Spanish crisis of 1917', '1917年西班牙危机', 'evt.revolt', 1917, 1917, [(RES, 'affected', '')],
     'The officers\' juntas, the assembly of parliamentarians at Barcelona and the general strike of August 1917 shook the turno system.', '军官委员会、巴塞罗那议员大会与1917年8月总罢工撼动轮替制度。',
     dict(source=SS)),
    ('Rif War', '里夫战争', 'evt.war', 1921, 1926, [(RES, 'party', '')],
     'Abd el-Krim\'s Riffians destroyed Silvestre\'s army at Annual (July 1921); the Franco-Spanish landing at Alhucemas (1925) ended the Republic of the Rif (1926).',
     '阿卜杜·克里姆之里夫人于阿努瓦尔歼灭西尔韦斯特雷之军（1921年7月）；法西联军阿卢塞马斯登陆（1925年）终结里夫共和国（1926年）。', dict(wikidata='Q766437', source=SS)),
    ('1923 Spanish coup d\'état', '1923年西班牙政变', 'evt.coup', 1923, 1923, [(RES, 'party', PH_)],
     'Primo de Rivera, captain general of Catalonia, rose (13 September 1923) and Alfonso XIII made him head of a Military Directory.', '加泰罗尼亚都督普里莫·德·里韦拉起事（1923年9月13日），阿方索十三世命其主持军事执政府。',
     dict(wikidata='Q16141511', source=SS)),
    ('1931 Spanish local elections', '1931年西班牙市镇选举', 'evt.election', 1931, 1931, [(RES, 'affected', EN_), (R2, 'party', ST_)],
     'The republican-socialist coalition won the provincial capitals (12 April 1931); the Republic was proclaimed on 14 April and the king left.', '共和-社会主义联盟赢得各省会'
     '（1931年4月12日）；4月14日宣告共和，国王离国。', dict(wikidata='Q3587316', source=SS)),
    ('Spanish Constitution of 1931', '1931年西班牙宪法', 'evt.constitution', 1931, 1931, [(R2, 'party', PH_)],
     'The Constituent Cortes adopted the republican constitution (9 December 1931): a unicameral parliament, regional autonomy, separation of church and state, women\'s suffrage.',
     '制宪议会通过共和宪法（1931年12月9日）：一院制议会，地区自治，政教分离，女性选举权。', dict(wikidata='Q2745432', source=SS)),
    ('Revolution of 1934', '1934年革命', 'evt.revolt', 1934, 1934, [(R2, 'affected', '')],
     'The Socialist-led general strike became an armed rising in Asturias, crushed by the army, while Companys proclaimed the Catalan State (October 1934; X1031).',
     '社会党领导之总罢工于阿斯图里亚斯演变为武装起义，为军队镇压；孔帕尼斯宣布加泰罗尼亚国（1934年10月；X1031）。', dict(wikidata='Q16782534', source=SS)),
    ('1936 Spanish general election', '1936年西班牙大选', 'evt.election', 1936, 1936, [(R2, 'party', '')],
     'The Popular Front won the elections of 16 February 1936 and Azaña formed a government.', '人民阵线赢得1936年2月16日大选，阿萨尼亚组阁。', dict(wikidata='Q3586943', source=SS)),
    ('Spanish coup of July 1936', '1936年7月西班牙政变', 'evt.coup', 1936, 1936, [(R2, 'affected', PH_), (FRA_, 'party', ST_)],
     'Army garrisons rose in Morocco and across Spain (17–18 July 1936); the coup failed in Madrid and Barcelona and became a civil war.', '摩洛哥及西班牙各地驻军起事（1936年7月17—18日）；'
     '政变于马德里与巴塞罗那失败，演变为内战。', dict(wikidata='Q2436825', source=SS)),
    ('Spanish Civil War', '西班牙内战', 'evt.civil_war', 1936, 1939, [(R2, 'party', EN_), (FRA_, 'party', PH_)],
     'The Republic and the Nationalists fought from July 1936 until Franco declared the war over (1 April 1939), with German and Italian aid to one side and Soviet aid and the International Brigades to the other.',
     '共和国与国民军自1936年7月交战，至佛朗哥宣布战争结束（1939年4月1日）；一方获德意援助，另一方获苏联援助与国际纵队。', dict(wikidata='Q10859', source=SS)),
    ('Law of Succession to the Headship of the State', '国家元首继承法', 'evt.constitution', 1947, 1947, [(FRA_, 'party', '')],
     'The fundamental law, approved by referendum (6 July 1947), declared Spain a kingdom with Franco as head of state for life and the right to name his successor.',
     '经公投通过（1947年7月6日）之基本法宣布西班牙为王国，佛朗哥为终身国家元首并有权指定继承人。', dict(wikidata='Q3258402', source=SS)),
    ('Pact of Madrid', '马德里协定', 'evt.treaty', 1953, 1953, [(FRA_, 'party', '')],
     'Agreements with the United States gave bases in Spain in return for economic and military aid (26 September 1953).', '与美国之协定以在西班牙之基地换取经济与军事援助（1953年9月26日）。',
     dict(wikidata='Q7123123', source=SS)),
    ('Spanish Stabilization Plan', '西班牙稳定计划', 'evt.reform', 1959, 1959, [(FRA_, 'party', PH_)],
     'The technocrats\' plan devalued the peseta and opened the economy (July 1959), ending autarky.', '技术官僚之计划使比塞塔贬值并开放经济（1959年7月），结束自给自足。', dict(source=SS)),
    ('Designation of Juan Carlos as Franco\'s successor', '指定胡安·卡洛斯为佛朗哥继承人', 'evt.succession', 1969, 1969, [(FRA_, 'party', PH_)],
     'The Cortes approved Franco\'s proposal of Prince Juan Carlos as his successor with the title of king (22 July 1969).', '议会批准佛朗哥提名胡安·卡洛斯亲王为以国王称号继位之继承人（1969年7月22日）。',
     dict(source=SS)),
    ('Assassination of Luis Carrero Blanco', '刺杀路易斯·卡雷罗·布兰科', 'evt.assassination', 1973, 1973, [(FRA_, 'affected', '')],
     'ETA killed the prime minister with a bomb in Madrid (20 December 1973).', '埃塔于马德里以炸弹炸死首相（1973年12月20日）。', dict(wikidata='Q4992248', source=SS)),
    ('Death of Francisco Franco', '弗朗西斯科·佛朗哥之死', 'evt.succession', 1975, 1975, [(FRA_, 'affected', EN_), (ESP, 'party', ST_)],
     'Franco died (20 November 1975) and the Cortes proclaimed Juan Carlos I king (22 November 1975).', '佛朗哥去世（1975年11月20日），议会宣布胡安·卡洛斯一世为国王（1975年11月22日）。', dict(source=SS)),
    ('Law for Political Reform', '政治改革法', 'evt.reform', 1976, 1977, [(ESP, 'party', '')],
     'Suárez\'s law, passed by the Francoist Cortes and approved by referendum (15 December 1976), opened the way to the elections of June 1977.', '苏亚雷斯之法律经佛朗哥派议会通过并经公投批准'
     '（1976年12月15日），为1977年6月大选铺路。', dict(source=SS)),
    ('Spanish Constitution of 1978', '1978年西班牙宪法', 'evt.constitution', 1978, 1978, [(ESP, 'party', PH_)],
     'Approved by referendum (6 December 1978) and in force on 29 December 1978: a parliamentary monarchy with autonomous communities.', '经公投批准（1978年12月6日），12月29日生效：设自治区之议会君主制。',
     dict(wikidata='Q847664', source=SS)),
    ('1981 Spanish coup attempt', '1981年西班牙未遂政变', 'evt.coup', 1981, 1981, [(ESP, 'affected', '')],
     'Civil Guards under Tejero held the Congress hostage (23 February 1981) until the king ordered the army to uphold the constitution.', '特赫罗率国民警卫队挟持众议院（1981年2月23日），'
     '至国王下令军队维护宪法。', dict(wikidata='Q215337', source=SS)),
    ('1986 enlargement of the European Communities', '1986年欧洲共同体扩大', 'evt.treaty', 1986, 1986, [(ESP, 'party', ''), (POR, 'party', PH_)],
     'Spain and Portugal joined the European Communities (1 January 1986).', '西班牙与葡萄牙加入欧洲共同体（1986年1月1日）。', dict(wikidata='Q18109198', source=';'.join((W, LE, LP)))),
    ('1996 Spanish general election', '1996年西班牙大选', 'evt.election', 1996, 1996, [(ESP, 'party', PH_)],
     'The Popular Party won the elections of 3 March 1996 and Aznar formed a government.', '人民党赢得1996年3月3日大选，阿斯纳尔组阁。', dict(wikidata='Q1633198', source=SS)),
    ('2008–2014 Spanish financial crisis', '2008—2014年西班牙金融危机', 'evt.economic_crisis', 2008, 2014, [(ESP, 'affected', PH_)],
     'The collapse of the building boom brought mass unemployment, a banking rescue (2012) and austerity.', '建筑繁荣之崩溃带来大规模失业、银行纾困（2012年）与紧缩。',
     dict(wikidata='Q2479178', source=SS)),
    ('Abdication of Juan Carlos I', '胡安·卡洛斯一世退位', 'evt.succession', 2014, 2014, [(ESP, 'party', '')],
     'Juan Carlos I abdicated in favour of his son Felipe VI (19 June 2014).', '胡安·卡洛斯一世退位，传位于其子费利佩六世（2014年6月19日）。', dict(wikidata='Q17118518', source=SS)),
    ('2017 Catalan independence referendum', '2017年加泰罗尼亚独立公投', 'evt.election', 2017, 2017, [(ESP, 'affected', '')],
     'The Catalan government held a referendum declared illegal (1 October 2017); after the declaration of independence the Senate imposed direct rule (article 155).',
     '加泰罗尼亚政府举行被裁定违法之公投（2017年10月1日）；宣布独立后参议院实施直接管治（第155条）。', dict(wikidata='Q27145747', source=SS)),
    ('COVID-19 pandemic in Spain', '2019冠状病毒病西班牙疫情', 'evt.epidemic', 2020, 2022, [(ESP, 'affected', '')],
     'Spain declared a state of alarm (14 March 2020) with one of Europe\'s strictest lockdowns.', '西班牙宣布紧急状态（2020年3月14日），实施欧洲最严之一之封锁。',
     dict(wikidata='Q84166704', source=SS)),
    # Portugal
    ('Portuguese Constitution of 1911', '1911年葡萄牙宪法', 'evt.constitution', 1911, 1911, [(POR, 'party', PH_)],
     'The Constituent Assembly adopted the republican constitution (21 August 1911) and elected Arriaga president.', '制宪议会通过共和宪法（1911年8月21日）并选阿里亚加为总统。',
     dict(wikidata='Q5308309', source=SP_)),
    ('Portugal during World War I', '第一次世界大战中之葡萄牙', 'evt.war', 1916, 1918, [(POR, 'party', '')],
     'Germany declared war after Portugal seized German ships (9 March 1916); the Portuguese corps was broken at La Lys (April 1918), and Portugal fought in Africa.',
     '葡萄牙扣押德国船只后德国宣战（1916年3月9日）；葡萄牙军团于利斯河之战被击溃（1918年4月），并于非洲作战。', dict(wikidata='Q1063884', source=SP_)),
    ('28 May 1926 coup d\'état', '1926年5月28日政变', 'evt.coup', 1926, 1926, [(POR, 'party', PH_)],
     'General Gomes da Costa marched from Braga and the army ended the First Republic (28 May 1926).', '戈麦斯·达科斯塔将军自布拉加进军，军队终结第一共和国（1926年5月28日）。',
     dict(wikidata='Q732219', source=SP_)),
    ('Portuguese Constitution of 1933', '1933年葡萄牙宪法', 'evt.constitution', 1933, 1933, [(POR, 'party', PH_)],
     'Salazar\'s corporative constitution, approved by plebiscite (19 March 1933, in force 11 April), founded the Estado Novo.', '萨拉查之社团主义宪法经公民投票通过（1933年3月19日，4月11日生效），'
     '奠定新国家。', dict(source=SP_)),
    ('Portuguese Colonial War', '葡萄牙殖民地战争', 'evt.war', 1961, 1974, [(POR, 'party', PH_)],
     'Wars against the independence movements in Angola (from 1961), Guinea (1963) and Mozambique (1964) until the Carnation Revolution.', '对安哥拉（1961年起）、几内亚（1963年）与'
     '莫桑比克（1964年）独立运动之战争，至康乃馨革命。', dict(wikidata='Q609836', source=SP_)),
    ('Carnation Revolution', '康乃馨革命', 'evt.revolution', 1974, 1974, [(POR, 'party', PH_)],
     'The Armed Forces Movement overthrew Caetano almost without bloodshed (25 April 1974).', '武装部队运动几乎不流血地推翻卡埃塔诺（1974年4月25日）。', dict(wikidata='Q193245', source=SP_)),
    ('Constitution of Portugal (1976)', '1976年葡萄牙宪法', 'evt.constitution', 1976, 1976, [(POR, 'party', PH_)],
     'The Constituent Assembly adopted the constitution (2 April 1976, in force 25 April 1976).', '制宪议会通过宪法（1976年4月2日，4月25日生效）。', dict(wikidata='Q2093009', source=SP_)),
    ('Handover of Macau', '澳门回归', 'evt.annexation', 1999, 1999, [(POR, 'party', '')],
     'Portugal transferred Macau to the People\'s Republic of China (20 December 1999).', '葡萄牙将澳门移交中华人民共和国（1999年12月20日）。', dict(wikidata='Q847839', source=SP_)),
    ('2010–2014 Portuguese financial crisis', '2010—2014年葡萄牙金融危机', 'evt.economic_crisis', 2010, 2014, [(POR, 'affected', PH_)],
     'The debt crisis forced Portugal to request a bailout from the European Union and the IMF (April–May 2011) under the troika\'s programme to 2014.',
     '债务危机迫使葡萄牙向欧盟与国际货币基金组织求援（2011年4—5月），在“三驾马车”计划下至2014年。', dict(wikidata='Q3002776', source=SP_)),
    # Andorra
    ('Paréage of Andorra (1278)', '安道尔共治协定（1278年）', 'evt.treaty', 1278, 1278, [(AND, 'party', ST_)],
     'With Peter III of Aragon as mediator, the Count of Foix and the Bishop of Urgell agreed to share sovereignty over Andorra (8 September 1278; amended 1288).',
     '经阿拉贡国王佩德罗三世调停，富瓦伯爵与乌赫尔主教约定共享安道尔主权（1278年9月8日；1288年修订）。', dict(source=SA)),
    ('Founding of the Consell de la Terra', '土地委员会之成立', 'evt.reform', 1419, 1419, [(AND, 'party', PH_)],
     'The co-princes allowed the parishes a council of their own, the Consell de la Terra (11 February 1419), the forerunner of the General Council.', '共治亲王准各教区设立本身之委员会，'
     '即土地委员会（1419年2月11日），总委员会之前身。', dict(source=SA)),
    ('Union of Foix with the French crown', '富瓦并入法国王室', 'evt.unification', 1620, 1620, [(AND, 'party', PH_)],
     'Louis XIII united the County of Foix and Navarre with the French crown lands (20 October 1620); the French co-principality passed to the head of the French state.',
     '路易十三将富瓦伯国与纳瓦拉并入法国王室领地（1620年10月20日）；法国共治亲王之位归法国国家元首。', dict(source=SA)),
    ('French renunciation of the co-principality of Andorra', '法国放弃安道尔共治', 'evt.reform', 1793, 1793, [(AND, 'party', PH_)],
     'The French Republic refused the feudal tribute and renounced the co-principality (22 August 1793); Napoleon restored it (27 March 1806).', '法兰西共和国拒收封建贡赋并放弃共治'
     '（1793年8月22日）；拿破仑于1806年3月27日恢复之。', dict(source=SA)),
    ('French annexation of Catalonia (1812)', '法国吞并加泰罗尼亚（1812年）', 'evt.annexation', 1812, 1812, [(AND, 'affected', EN_), (FEMP, 'party', '')],
     'Napoleon\'s decree (26 January 1812) annexed Catalonia with Andorra to the French Empire in four departments; Andorra fell in Sègre (D2 a).', '拿破仑敕令（1812年1月26日）将加泰罗尼亚连同'
     '安道尔并入法兰西帝国，分为四省；安道尔属塞格雷省（D2 a）。', dict(wikidata='Q3044810', source=';'.join((W, LA, WA, AR)))),
    ('New Reform (Andorra)', '新改革（安道尔）', 'evt.reform', 1866, 1866, [(AND, 'party', PH_)],
     'Guillem d\'Areny-Plandolit\'s reform, ratified by Bishop Caixal (22 April 1866) and Napoleon III (1869), created a General Council elected by the heads of households.',
     '吉列姆·达雷尼-普兰多利特之改革，经卡沙尔主教（1866年4月22日）与拿破仑三世（1869年）批准，设由户主选出之总委员会。', dict(source=SA)),
    ('1933 Andorran parliamentary election', '1933年安道尔议会选举', 'evt.election', 1933, 1933, [(AND, 'party', PH_)],
     'After the seizure of the Casa de la Vall by the Joves Andorrans and the French gendarmes\' intervention (August 1933), the council was elected by all men.',
     '“安道尔青年”占领谷地之家、法国宪兵干预（1933年8月）后，委员会由全体男子选出。', dict(wikidata='Q4754577', source=SA)),
    ('Boris Skossyreff\'s proclamation in Andorra', '鲍里斯·斯科瑟廖夫于安道尔之宣告', 'evt.coup', 1934, 1934, [(AND, 'affected', '')],
     'The adventurer Boris Skossyreff, accepted by the General Council, proclaimed himself King Boris I (8 July 1934) until the bishop\'s Spanish police arrested him (20 July).',
     '冒险家鲍里斯·斯科瑟廖夫获总委员会接纳，自称鲍里斯一世国王（1934年7月8日），至主教之西班牙警察将其逮捕（7月20日）。', dict(source=SA)),
    ('Creation of the Executive Council of Andorra', '安道尔行政委员会之设立', 'evt.reform', 1982, 1982, [(AND, 'party', PH_)],
     'The co-princes approved the first separation of powers: the Executive Council under a head of government, Òscar Ribas Reig (8 January 1982).', '共治亲王批准首次分权：设行政委员会'
     '由政府首脑主持，首任为奥斯卡尔·里瓦斯·雷格（1982年1月8日）。', dict(source=SA)),
    ('Constitution of Andorra', '安道尔宪法', 'evt.constitution', 1993, 1993, [(AND, 'party', PH_)],
     'Approved by referendum (14 March 1993) and in force on 4 May 1993: Andorra a sovereign parliamentary co-principality; it joined the United Nations on 28 July 1993.',
     '经公投批准（1993年3月14日），5月4日生效：安道尔为主权议会制共治公国；1993年7月28日加入联合国。', dict(wikidata='Q2462267', source=SA))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop('source', W), **kw))
LINKS = [('E05533', R1, 'party', ST_, 'The Cortes proclaimed the Republic', '议会宣告共和'),
         ('E05532', RES, 'party', '', 'The war ended with the fall of Estella and Carlos VII\'s flight (February 1876)', '埃斯特利亚陷落、卡洛斯七世出逃（1876年2月）而战争结束'),
         ('E05498', POR, 'party', ST_, 'The revolution founded the republic', '革命建立共和国'),
         ('E04070', POR, 'party', '', 'A founding member', '创始成员国'),
         ('E04626', ESP, 'party', '', 'A signatory of the treaty on European Union', '欧洲联盟条约签字国'),
         ('E04626', POR, 'party', '', 'A signatory of the treaty on European Union', '欧洲联盟条约签字国'),
         ('E04225', AND, 'affected', '', 'The former status of Andorra was confirmed by the settlement of 1814', '1814年之安排确认安道尔原有地位')]
for eid, pid_, role, mk, nen, nzh in LINKS:
    if not any(r['event_id'] == eid and r['polity_id'] == pid_ for r in d.t['event_polities']):
        d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=W)

# ------------------------------------------------------------------ 8. flags (§7c, strict; notes/scripts/s278_flag_check.py)
for pid_, s, e, file_, en, zh, src, nen, nzh in [
        (R1, 1873, 1874, 'Flag of Spain (1873–1874).svg', 'Flag of the Spanish Republic', '西班牙共和国国旗', SS,
         'The red-yellow-red flag with the royal symbols removed from the arms (WorldStatesmen: 11 February 1873 – 29 December 1874; enwiki "Flag of Spain").',
         '去除纹章上王室标志之红黄红旗（WorldStatesmen：1873年2月11日—1874年12月29日；英文维基“西班牙国旗”）。'),
        (RES, 1874, 1931, 'Flag of Spain (1785–1873, 1875–1931).svg', 'Flag of Spain', '西班牙国旗', SS,
         'The red-yellow-red flag with the crowned arms, re-established by royal decree in 1875 (WorldStatesmen: 29 December 1874 – 27 April 1931).',
         '饰王冠纹章之红黄红旗，1875年依王室敕令恢复（WorldStatesmen：1874年12月29日—1931年4月27日）。'),
        (R2, 1931, 1939, 'Flag of Spain (1931–1939).svg', 'Flag of the Spanish Republic', '西班牙共和国国旗', SS,
         'The red, yellow and purple tricolour (WorldStatesmen: 27 April 1931 – 31 March 1939; enwiki "Flag of Spain").', '红黄紫三色旗（WorldStatesmen：1931年4月27日—1939年3月31日；英文维基“西班牙国旗”）。'),
        (FRA_, 1938, 1945, 'Flag of Spain (1938–1945).svg', 'Flag of Spain', '西班牙国旗', SS,
         'The red-yellow-red flag with the eagle of Saint John (1938); the bicolour restored by the National Defence Junta (29 August 1936) is not matched to a Commons file.',
         '饰圣约翰之鹰之红黄红旗（1938年）；国防洪他恢复之双色旗（1936年8月29日）未能对应Commons文件。'),
        (FRA_, 1945, 1975, 'Flag of Spain (1945–1977).svg', 'Flag of Spain', '西班牙国旗', SS,
         'The model fixed by the flag regulation of 11 October 1945, in force until 1977 (enwiki "Flag of Spain").', '1945年10月11日旗帜条例所定之式样，施行至1977年（英文维基“西班牙国旗”）。'),
        (ESP, 1975, 1977, 'Flag of Spain (1945–1977).svg', 'Flag of Spain', '西班牙国旗', SS,
         'The 1945 model, kept from Franco\'s death until 21 January 1977 (enwiki "Flag of Spain").', '1945年式样，自佛朗哥去世沿用至1977年1月21日（英文维基“西班牙国旗”）。'),
        (ESP, 1977, 1981, 'Flag of Spain (1977–1981).svg', 'Flag of Spain', '西班牙国旗', SS,
         'The model approved on 21 January 1977, with the eagle\'s wings opened, until the arms of 1981 (enwiki "Flag of Spain").', '1977年1月21日批准之式样，鹰翼展开，至1981年纹章（英文维基“西班牙国旗”）。'),
        (ESP, 1981, '', 'Flag of Spain.svg', 'Flag of Spain', '西班牙国旗', SS,
         'The flag of the Constitution of 1978 (art. 4) with the arms adopted on 19 December 1981 (enwiki "Flag of Spain"; WorldStatesmen: adopted 28 October 1981).',
         '1978年宪法（第4条）之国旗，饰1981年12月19日采用之纹章（英文维基“西班牙国旗”；WorldStatesmen：1981年10月28日采用）。'),
        (POR, 1910, '', 'Flag of Portugal.svg', 'Flag of Portugal', '葡萄牙国旗', SP_,
         'The green and red flag with the armillary sphere, adopted provisionally on 29 November 1910 (presented 1 December) and decreed on 19 June 1911 (WorldStatesmen; enwiki "Flag of Portugal").',
         '饰浑天仪之绿红旗，1910年11月29日临时采用（12月1日公布），1911年6月19日颁令确定（WorldStatesmen；英文维基“葡萄牙国旗”）。'),
        (AND, 1993, '', 'Flag of Andorra.svg', 'Flag of Andorra', '安道尔国旗', SA,
         'The blue, yellow and red vertical tricolour with the arms, standardised in 1993; the civil tricolour of the New Reform (1866) and the horizontal variants are not matched '
         'to Commons files (enwiki "Flag of Andorra").', '饰纹章之蓝黄红竖三色旗，1993年规范化；新改革时期（1866年）之民用三色旗与横条变体未能对应Commons文件（英文维基“安道尔国旗”）。')]:
    d.add_flag(pid_, start=s, end=e, start_precision=X, end_precision=X if e != '' else '', commons_file=file_, name_en=en, name_zh=zh, evidence='official',
               certainty=C, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 9. administrations (W10): occupations on the polities' land
AD = []
for kw in [
        dict(name_en='Aragonese occupation of Andorra (1396)', name_zh='阿拉贡占领安道尔（1396年）', type='military_occupation', start=1396, end=1396, admin_polity_ids=ARAG,
             present_day_codes='AND', certainty=PR, source=SA,
             note_en='The Crown of Aragon briefly annexed the valleys during its war with Foix (WorldStatesmen: occupied by Aragon, 1396); inside the span.',
             note_zh='阿拉贡联合王国与富瓦交战期间短暂吞并诸谷（WorldStatesmen：1396年为阿拉贡占领）；在时段内。'),
        dict(name_en='Aragonese occupation of Andorra (1512–1513)', name_zh='阿拉贡占领安道尔（1512—1513年）', type='military_occupation', start=1512, end=1513,
             admin_polity_ids=ARAG, present_day_codes='AND', certainty=PR, source=SA,
             note_en='Ferdinand II\'s conquest of Navarre brought a brief annexation of the valleys to the Crown of Aragon (WorldStatesmen: 1512–1513); inside the span.',
             note_zh='斐迪南二世征服纳瓦拉之际诸谷短暂并入阿拉贡联合王国（WorldStatesmen：1512—1513年）；在时段内。'),
        dict(name_en='Andorra in the French departments of Catalonia (1812–1814)', name_zh='法属加泰罗尼亚诸省中之安道尔（1812—1814年）', type='military_occupation', start=1812,
             end=1814, admin_polity_ids=FEMP, native_polity_id=AND, present_day_codes='AND', certainty=C, source=';'.join((W, LA, WA, AR)), wikidata='Q3044810',
             note_en='Annexed by the decree of 26 January 1812 as part of the department of Sègre (prefecture Puigcerdà; from 7 March 1813 Sègre-Ter), a territory held by '
             'the French army; the departments were suppressed on 10 March 1814 (the gap of D2 a).', note_zh='依1812年1月26日敕令并入塞格雷省（省会普伊格塞尔达；1813年3月7日起'
             '为塞格雷-特尔省），为法军所据之领土；诸省于1814年3月10日撤销（D2 a之中断）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (R1, 'First Spanish Republic', 'same', 'Q497777', 'One snapshot 1873–1876 (985.0 thousand km², with the colonies; date_check: drawn to 1876)',
         '一快照1873—1876年（98.50万平方公里，含殖民地；date_check：绘至1876年）'),
        (RES, 'Kingdom of Spain', 'part', 'Q29', 'Snapshots 1877–1931 (984.4 to 1,294.2 thousand km², with the colonies; also drawn as "(Spanish Empire)")',
         '快照1877—1931年（98.44万至129.42万平方公里，含殖民地；亦绘为“(Spanish Empire)”）'),
        (R2, 'Second Spanish Republic', 'same', 'Q178038', 'Snapshots 1932–1938 (854.1, then the Republican zone 647.1 and 515.5 thousand km²)',
         '快照1932—1938年（85.41万，其后共和国区64.71万与51.55万平方公里）'),
        (FRA_, 'Spanish Nationalists', 'part', 'Q2742116', 'Snapshots 1936–1938: the Nationalist zone (207.7 and 338.7 thousand km²)', '快照1936—1938年：国民军区（20.77万与33.87万平方公里）'),
        (FRA_, 'Francoist Spain', 'same', 'Q13474305', 'Snapshots 1939–1975 (854.2 to 784.3 thousand km², with the protectorate and colonies)',
         '快照1939—1975年（85.42万至78.43万平方公里，含保护地与殖民地）'),
        (ESP, 'Kingdom of Spain', 'part', 'Q29', 'Snapshots 1976–2024 (506.5 thousand km²)', '快照1976—2024年（50.65万平方公里）'),
        (POR, 'Portuguese Republic', 'same', 'Q167360', 'Snapshots 1911–1925 (1,965.0 to 2,201.9 thousand km², with the colonies); no layer 1926–1975',
         '快照1911—1925年（196.50万至220.19万平方公里，含殖民地）；1926—1975年无图层'),
        (POR, 'Portugal', 'part', 'Q45', 'Snapshots 1976–2024 (97.0 and 96.5 thousand km², above the published 92.2)', '快照1976—2024年（9.70万与9.65万平方公里，高于公布之9.22万）'),
        (AND, 'Principality of Andorra', 'same', 'Q228', 'Snapshots 1815–2024 (0.38 thousand km², below the published 0.468; date_check: no layer before 1815)',
         '快照1815—2024年（0.38千平方公里，低于公布之0.468千；date_check：1815年前无图层）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Republic of Venice 1205–1508 (no. 21: A B A B A B); the G10 modern states; S277 Italy (Economy A only for the miracle years).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
NOW = g('D', 'No army of its own beyond a militia.', '除民兵外无自有军队。')
PAS = g('C', 'Pastoral farming, iron forges and trade across the passes.', '畜牧、铁匠铺与过山口之贸易。')
EUB = g('B', 'Advanced industry and research.', '先进工业与研究。')
RT = {
  R1: [CC(g('C', 'Agrarian economy disrupted by war and cantons.', '农业经济为战争与州郡起义所扰。'), g('C', 'Fought Carlists, cantons and Cuban rebels at once.', '同时与卡洛斯派、州郡与古巴叛军作战。'),
          g('B', 'Galdós and the realist novel; Castelar\'s oratory.', '加尔多斯与现实主义小说；卡斯特拉尔之演说。'), NT, g('D', 'Four presidents in a year; the state dissolving.', '一年四任总统；国家瓦解。'),
          g('D', 'Civil war, cantonal violence and abolition of noble titles unenforced.', '内战、州郡暴力。')),
       CC(g('C', 'Agrarian economy disrupted by war.', '农业经济为战争所扰。'), g('C', 'Retook Cartagena; war in the north.', '收复卡塔赫纳；北方战事。'), OC, NT,
          g('D', 'Military rule without Cortes or constitution.', '无议会无宪法之军人统治。'), g('D', 'Carlist war and repression.', '卡洛斯派战争与镇压。'))],
  RES: [CC(g('C', 'Railways, mining and Catalan textiles on an agrarian base.', '农业基础上之铁路、采矿与加泰罗尼亚纺织。'), g('C', 'Won the Carlist war; Cuba pacified at Zanjón.', '赢得卡洛斯派战争；桑洪和约平定古巴。'),
           g('B', 'Galdós, Clarín and the Catalan Renaixença.', '加尔多斯、克拉林与加泰罗尼亚复兴。'), NT, g('C', 'Stable turno managed by caciquismo.', '靠地方豪强操控之稳定轮替。'), ORD),
        CC(g('C', 'Protectionism and the Catalan industry; colonial trade lost in 1898.', '保护主义与加泰罗尼亚工业；1898年失去殖民贸易。'), g('D', 'Defeated by the United States; Cuba and the Philippines lost.', '为美国击败；失去古巴与菲律宾。'),
           g('A', 'Gaudí\'s modernisme, Albéniz and the Generation of \'98.', '高迪之现代主义、阿尔贝尼斯与九八年一代。'), NT, g('C', 'Turno politics, male suffrage rigged.', '轮替政治，男子普选遭操纵。'),
           g('C', 'Anarchist bombings and emigration.', '无政府主义爆炸与移民。')),
        CC(g('B', 'Neutral wartime boom and industrial growth.', '中立带来战时繁荣与工业增长。'), g('D', 'Routed at Annual (1921).', '于阿努瓦尔溃败（1921年）。'),
           g('A', 'Picasso, Unamuno, Ortega, Falla and Ramón y Cajal\'s school.', '毕加索、乌纳穆诺、奥尔特加、法利亚与拉蒙-卡哈尔学派。'), g('B', 'Cajal\'s neuroscience; Torres Quevedo\'s machines.', '卡哈尔之神经科学；托雷斯·克韦多之机器。'),
           g('C', 'The turno decaying amid assassinations.', '轮替制于暗杀中衰败。'), g('C', 'Strikes, pistolerismo and the crisis of 1917.', '罢工、枪手暗杀与1917年危机。')),
        CC(g('B', 'Public works and the boom of the 1920s.', '公共工程与1920年代之繁荣。'), g('C', 'Won the Rif War with France.', '与法国联手赢得里夫战争。'),
           g('A', 'The Generation of \'27: Lorca, Dalí, Buñuel, Miró.', '二七年一代：洛尔迦、达利、布努埃尔、米罗。'), g('B', 'Hydroelectric dams and the CAMPSA monopoly.', '水电大坝与石油专营公司。'),
           g('C', 'A paternalist dictatorship without legitimacy.', '缺乏合法性之家长式独裁。'), ORD)],
  R2: [CC(g('C', 'The Depression reaching Spain.', '大萧条波及西班牙。'), g('C', 'Azaña\'s army reform began.', '阿萨尼亚之军队改革起步。'), g('A', 'The Generation of \'27 at its height.', '二七年一代之巅峰。'), NT,
          g('C', 'A provisional government framing a constitution.', '制定宪法之临时政府。'), g('C', 'Church burnings and land hunger.', '焚烧教堂与土地渴求。')),
       CC(g('C', 'Depression, falling exports and agrarian conflict.', '萧条、出口下降与土地冲突。'), g('C', 'Crushed the Asturian rising.', '镇压阿斯图里亚斯起义。'),
          g('A', 'Lorca\'s theatre, La Barraca and the Misiones Pedagógicas.', '洛尔迦之戏剧、巴拉卡剧团与教育使团。'), NT, g('C', 'A democracy polarised between left and right.', '左右两极分化之民主。'),
          g('B', 'Schools, women\'s suffrage, divorce and the Catalan statute.', '学校、女性选举权、离婚与加泰罗尼亚自治章程。')),
       CC(g('D', 'Collectivised and war-wrecked economy.', '集体化而遭战争破坏之经济。'), g('C', 'Held Madrid; lost the Ebro and Catalonia.', '守住马德里；失埃布罗河与加泰罗尼亚。'),
          g('B', 'Guernica and the war\'s art and poster culture.', '《格尔尼卡》与战时艺术及海报文化。'), NT, g('D', 'Revolutionary committees and rival authorities.', '革命委员会与对立权力机构。'),
          g('D', 'Civil war, revolutionary terror and refugees.', '内战、革命恐怖与难民。'))],
  FRA_: [CC(g('C', 'A war economy on the farming regions.', '依托农业区之战时经济。'), g('B', 'Won the civil war with German and Italian aid.', '借德意援助赢得内战。'), OC, NT,
            g('C', 'A military junta becoming a personal dictatorship.', '军政府转为个人独裁。'), g('D', 'Mass executions behind the lines.', '后方大规模处决。')),
         CC(g('D', 'Autarky, rationing and the hunger years.', '自给自足、配给与饥饿岁月。'), g('C', 'Blue Division; a large conscript army.', '蓝色师团；庞大征兵军队。'), OC, NT,
            g('C', 'Personal dictatorship with Fundamental Laws.', '依诸基本法之个人独裁。'), g('D', 'Repression, prison camps and censorship.', '镇压、集中营与审查。')),
         CC(g('A', 'The Spanish miracle: growth of 7% a year and mass tourism.', '西班牙奇迹：年增长7%与大众旅游。'), g('C', 'A conscript army with American bases.', '征兵军队与美国基地。'),
            g('B', 'Dalí, Buero Vallejo and the new cinema.', '达利、布埃罗·巴列霍与新电影。'), g('B', 'Industrialisation: SEAT, steel and dams.', '工业化：西亚特汽车、钢铁与水坝。'),
            g('C', 'Technocrats inside an authoritarian state.', '威权国家中之技术官僚。'), g('B', 'Rising incomes, urbanisation and social security.', '收入上升、城市化与社会保障。')),
         CC(g('B', 'Growth until the oil shock.', '石油危机前之增长。'), g('C', 'A conscript army; the Sahara abandoned.', '征兵军队；放弃撒哈拉。'), g('B', 'The Latin American boom read in Barcelona; Saura\'s cinema.', '巴塞罗那出版之拉美文学爆炸；绍拉之电影。'),
            g('B', 'Industry and engineering of the period.', '同期之工业与工程。'), g('C', 'A dictatorship in its final crisis.', '处于最后危机之独裁。'), g('C', 'Strikes, ETA terrorism and executions.', '罢工、埃塔恐怖主义与处决。'))],
  ESP: [CC(g('C', 'Inflation and the oil crisis.', '通胀与石油危机。'), g('C', 'A conscript army loyal to the king.', '效忠国王之征兵军队。'), g('B', 'The movida beginning and a free press.', '“马德里新潮”起步与新闻自由。'), NT,
           g('B', 'A negotiated transition to democracy.', '协商式民主过渡。'), g('C', 'Terrorism and strikes.', '恐怖主义与罢工。')),
        CC(g('B', 'Industrial restructuring, then EC-driven growth.', '工业重组，其后欧共体推动之增长。'), g('C', 'NATO membership; a professionalising army.', '加入北约；军队职业化。'),
           g('A', 'Almodóvar, the movida and Barcelona 1992.', '阿尔莫多瓦、“马德里新潮”与1992年巴塞罗那。'), EUB, g('B', 'A consolidated parliamentary democracy.', '巩固之议会民主。'),
           g('B', 'The welfare state, health service and autonomies.', '福利国家、医疗服务与自治区。')),
        CC(g('B', 'Euro-era boom built on housing.', '以住房为基础之欧元时代繁荣。'), g('C', 'NATO missions in the Balkans, Iraq and Afghanistan.', '巴尔干、伊拉克与阿富汗之北约任务。'),
           g('B', 'Film, architecture and the Guggenheim Bilbao.', '电影、建筑与毕尔巴鄂古根海姆。'), EUB, g('B', 'Alternation of PP and PSOE.', '人民党与工人社会党轮替。'),
           g('B', 'Immigration, same-sex marriage and rising incomes.', '移民、同性婚姻与收入上升。')),
        CC(g('B', 'Crisis, unemployment, then recovery.', '危机、失业，其后复苏。'), g('C', 'NATO and EU missions.', '北约与欧盟任务。'), g('B', 'Global reach of Spanish film, music and sport.', '西班牙电影、音乐与体育之全球影响。'),
           EUB, g('C', 'Fragmented parliaments and the Catalan crisis.', '碎片化议会与加泰罗尼亚危机。'), g('B', 'High life expectancy amid unemployment.', '失业中之高预期寿命。'))],
  POR: [CC(g('C', 'A poor agrarian economy with colonies.', '拥有殖民地之贫穷农业经济。'), g('C', 'A small army and navy.', '小规模陆海军。'), OC, NT, g('C', 'A revolutionary provisional government.', '革命临时政府。'),
           g('C', 'Anticlerical laws and strikes.', '反教权法律与罢工。')),
        CC(g('D', 'Inflation, debt and war costs.', '通胀、债务与战争开支。'), g('C', 'Beaten at La Lys; held the African colonies.', '败于利斯河；守住非洲殖民地。'),
           g('B', 'Pessoa and the Orpheu modernists.', '佩索阿与《俄耳甫斯》现代派。'), NT, g('D', 'Forty-five governments in sixteen years.', '十六年四十五届政府。'), g('C', 'Political violence and emigration.', '政治暴力与移民。')),
        CC(g('C', 'Salazar balanced the budget.', '萨拉查平衡预算。'), g('C', 'An army in politics.', '干政之军队。'), OC, NT, g('C', 'Military dictatorship moving to Salazar.', '军事独裁过渡至萨拉查。'), ORD),
        CC(g('C', 'Corporatist stagnation and colonial trade.', '社团主义停滞与殖民贸易。'), g('C', 'Neutral; NATO founder with Azores bases.', '中立；北约创始国并出借亚速尔基地。'), OC, NT,
           g('C', 'An orderly one-party state with secret police.', '有秘密警察之有序一党国家。'), g('D', 'Poverty, illiteracy and censorship.', '贫困、文盲与审查。')),
        CC(g('B', 'EFTA-era growth and emigrant remittances.', '欧洲自由贸易联盟时期之增长与侨汇。'), g('C', 'Thirteen years of war on three fronts.', '三条战线十三年战争。'), OC, NT,
           g('C', 'Caetano\'s limited liberalisation failed.', '卡埃塔诺之有限自由化失败。'), g('C', 'War casualties and mass emigration.', '战争伤亡与大规模移民。')),
        CC(g('D', 'Nationalisations and capital flight.', '国有化与资本外逃。'), g('D', 'The army withdrew from Africa.', '军队撤出非洲。'), OC, NT, g('D', 'Revolutionary turmoil and coups.', '革命动荡与政变。'),
           g('C', 'Half a million returnees absorbed.', '吸纳五十万归国者。')),
        CC(g('C', 'IMF programmes and slow growth.', '国际货币基金组织计划与缓慢增长。'), g('C', 'A NATO army reduced after decolonisation.', '非殖民化后缩减之北约军队。'), OC, NT,
           g('B', 'Democracy consolidated under military tutelage to 1982.', '于军方监护下至1982年巩固之民主。'), g('B', 'The national health service (1979).', '国民医疗服务（1979年）。')),
        CC(g('B', 'EU funds, the euro and convergence.', '欧盟资金、欧元与趋同。'), g('C', 'NATO and peacekeeping missions.', '北约与维和任务。'), g('B', 'Saramago\'s Nobel and Siza\'s architecture.', '萨拉马戈获诺贝尔奖与西扎之建筑。'),
           EUB, g('B', 'Stable alternation of PS and PSD.', '社会党与社会民主党稳定轮替。'), g('B', 'Welfare and education expanded.', '福利与教育扩大。')),
        CC(g('C', 'Bailout, austerity, then recovery.', '纾困、紧缩，其后复苏。'), g('C', 'NATO and EU missions.', '北约与欧盟任务。'), g('B', 'Fado as world heritage; tourism culture.', '法朵成为世界遗产；旅游文化。'),
           EUB, g('B', 'A stable parliamentary democracy.', '稳定之议会民主。'), g('B', 'High life expectancy, emigration of the young.', '高预期寿命，青年外移。'))],
  AND: [CC(PAS, NOW, g('C', 'Romanesque churches of the parishes.', '各教区之罗马式教堂。'), NT, g('C', 'Two co-lords and their vicars.', '两位共治领主及其代理官。'), ORD),
        CC(PAS, NOW, OC, NT, g('C', 'The council, courts and the foc i lloc tax.', '委员会、法院与户税。'), ORD),
        CC(PAS, NOW, g('C', 'The Manual Digest and Catalan writing.', '《手册汇要》与加泰罗尼亚语著作。'), NT, g('C', 'Oligarchic council under distant co-princes.', '遥远共治亲王下之寡头委员会。'), ORD),
        CC(PAS, NOW, OC, NT, g('C', 'One co-prince, then Napoleon\'s restoration.', '一位共治亲王，其后拿破仑恢复。'), ORD),
        CC(PAS, NOW, OC, NT, g('C', 'An oligarchic council of the parishes.', '各教区之寡头委员会。'), ORD),
        CC(g('C', 'Spas, smuggling and the first hotels.', '温泉、走私与首批旅馆。'), NOW, OC, NT, g('C', 'An elected council of heads of households.', '户主选出之委员会。'), g('C', 'The Revolution of 1881 and emigration.', '1881年革命与移民。')),
        CC(g('B', 'Hydroelectricity, banking, tourism and duty-free trade.', '水电、银行、旅游与免税贸易。'), NOW, g('C', 'Radio Andorra\'s pop music.', '安道尔电台之流行音乐。'), NT,
           g('C', 'Male suffrage under French gendarmes.', '法国宪兵下之男子普选。'), g('B', 'High incomes and social insurance (1968).', '高收入与社会保险（1968年）。')),
        CC(g('B', 'Tourism, retail and banking.', '旅游、零售与银行。'), NOW, OC, NT, g('C', 'A first executive under the co-princes.', '共治亲王下之首届行政机构。'), g('B', 'High incomes and life expectancy.', '高收入与预期寿命。')),
        CC(g('B', 'Banking, tourism and skiing; the euro.', '银行、旅游与滑雪；欧元。'), NOW, OC, NT, g('B', 'A constitutional parliamentary co-principality.', '立宪议会制共治公国。'),
           g('B', 'Very high life expectancy and incomes.', '极高之预期寿命与收入。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| administrations', AD[0], '…', AD[-1])
