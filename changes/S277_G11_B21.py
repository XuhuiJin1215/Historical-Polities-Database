"""S277 — S3-G11-B21: the Papal States (P00317), the Vatican City State (P01098) and the Italian Republic (P01120); the Italian Regency of
Carnaro and the Free State of Fiume tested (screening C111) (standards v1.58; S250 screening, batch plan B21). Every ruler row checked against
the English Wikipedia lists ("List of popes", "List of presidents of Italy", "List of prime ministers of Italy") and WorldStatesmen
"Popes of the Catholic Church" (Catholic.html), "Vatican City" (Vatican.html), "Italy" (Italy.htm), "Italian States P–V" (Italy_states2.htm:
Papal State) and "Croatia" (Croatia.html: Fiume), read in the built-in browser (2026-11-23); re-phasing, dated attributes, codes, per-phase
measures, events, flags, relations, administrations (W10), records, crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S277). Report notes/sessions/2026-11-23-S277-G11-B21.md. Templates: changes/S276_G11_B20b.py, changes/S275_G11_B20a.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The imperial nominations of popes (Otto III 996–1003; Henry III 1046–1057): 'a' phases of the Papal States (the emperor's voice in the
     election was the patriciate the Romans themselves conferred, the popes so chosen ruled through papal institutions and made their own wars,
     Leo IX at Civitate 1053) | 'b' dependency gaps 996–1003 and 1046–1057 (V1: the overlord's choice of an outsider), with a record.
  D2 The Italian Regency of Carnaro (C111): 'a' recorded `i3` (d'Annunzio held Fiume from 12 September 1919 in Italy's name and proclaimed a
     state only on 8 September 1920; expelled 29 December 1920: under four months as a proclaimed state, S151 R6 a) | 'b' added 1919–1920.
  D3 The Free State of Fiume (C111): 'a' recorded `i2_t2` (recognised by the Treaty of Rapallo, but its own governments lasted 31 December
     1920 – 27 April 1921 and 5 October 1921 – 3 March 1922; Italian commissioners governed between them and Italian troops and annexationist
     governments after the Fascist coup) | 'b' added 1921–1922 (nominal end 1924).

Run from the repo root:  python changes/S277_G11_B21.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S277')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
SE = 'reg.south_europe'
PAP, VAT, REP = 'P00317', 'P01098', 'P01120'
ITA, BYZ, FRK, MFR, IT9, HRE, LOM, VEN, FREP, FEMP, BNAP, AUS, JUL, FR2, FR2E, UK, USA, FR3, YUG = (
    'P00870', 'P00176', 'P00225', 'P00337', 'P02128', 'P00338', 'P00257', 'P00297', 'P00904', 'P00920', 'P00877', 'P00726', 'P00972',
    'P01001', 'P01008', 'P00859', 'P00895', 'P01033', 'P01079')
TAG = ('S3-G11-B21 (S277): ', 'S3-G11-B21（S277）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, HOG, HOS, RIV, EFF = 'monarch', 'regent', 'head_of_government', 'head_of_state', 'rival_claimant', 'effective_ruler'
POPE, PM, PRES = 'title.pope', 'title.prime_minister', 'title.president'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LP=('enwiki_popes_b21', 'English Wikipedia, "List of popes", "Papal States", "Flag of Vatican City", "Vatican City", "Alberic II of Spoleto", '
        '"Antipope Clement III", "Antipope Anacletus II", "Antipope John XXIII", "Commune of Rome", "Constitutio Romana", "Avignon Papacy", '
        '"List of prime ministers of the Papal States" and the event articles (read through the API in the built-in browser, S277)',
        'https://en.wikipedia.org/wiki/List_of_popes',
        'The popes with the days of their pontificates (Stephen II from 26 March 752 to Leo XIV from 8 May 2025), the antipopes and interregna; '
        'the Papal States 756–1870 with the interregna of 1798–1799, 1809–1814 and 1849–1850, the capital at Avignon 1309–1376, the red and yellow '
        'flag to 1808 and the yellow and white flag from 1825; Alberic II princeps of Rome 932–954; the Vatican City State from 7 June 1929.'),
    WC=('worldstatesmen_popes_b21', 'WorldStatesmen.org, "Popes of the Catholic Church" (Catholic.html) and "Italian States P–V" (Italy_states2.htm: '
        'Papal State) (read in the built-in browser, S277)', 'https://www.worldstatesmen.org/Catholic.html',
        'The popes and antipopes with days; the chronology of the Papal State: the Donation of Pepin (14 April 754, confirmed 756), the Privilegium '
        'Ottonianum (962), Avignon 9 March 1309 – 17 January 1377, Rome occupied by France 10 February 1798 and the Roman Republic, the Neapolitan '
        'occupation 30 September 1799 – 3 July 1800, the restoration of 3 July 1800, the French occupation of Rome from 2 February 1808 and the '
        'annexation of 17 May 1809, the restoration of 14 March 1814 (government handed over 11 May 1814), the Austrian and French occupations of '
        '1831–1838, the Fundamental Statute of 14 March 1848, the Roman Republic of 9 February – 4 July 1849, the French garrison of Rome 1849–1870, '
        'the Austrian garrisons in the Legations 1849–1859, the Sardinian annexations of 1860 and the capitulation of 20 September 1870; '
        'population 2,185,000 (1782) and 3,126,000 (1857).'),
    WV=('worldstatesmen_vatican_b21', 'WorldStatesmen.org, "Vatican City (Holy See)" (Vatican.html) (read in the built-in browser, S277)',
        'https://www.worldstatesmen.org/Vatican.html',
        'The Vatican City State from 7 June 1929; the popes as sovereigns with the cardinals governing during each vacancy; the secretaries of state, '
        'the governor (1929–1952) and the presidents of the Pontifical Commission and of the Governorate; the flag adopted 7 June 1929; the Fundamental '
        'Law of 7 June 2023; population 882 (2024).'),
    LI=('enwiki_italy_rep_b21', 'English Wikipedia, "List of presidents of Italy", "List of prime ministers of Italy", "Italy", "Demographics of Italy", '
        '"Constitution of Italy" (read through the API in the built-in browser, S277)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Italy',
        'The heads of state from De Nicola (provisional head of state from 1 July 1946, president 1 January – 12 May 1948) to Mattarella; the prime '
        'ministers from De Gasperi to Meloni with their cabinets; the area of 302,068 km².'),
    WI=('worldstatesmen_italy_b21', 'WorldStatesmen.org, "Italy" (Italy.htm: heads of state and prime ministers of the republic) (read in the '
        'built-in browser, S277)', 'https://www.worldstatesmen.org/Italy.htm',
        'De Gasperi acting head of state to 1 July 1946; De Nicola provisional head of state 1 July 1946 – 1 January 1948 and president to 12 May '
        '1948; the presidents with the acting presidents of the Senate (Merzagora 6–29 December 1964, Fanfani 1978, Spadolini 28 April – 28 May '
        '1992, Mancino 1999, Grasso 2015); the prime ministers from De Gasperi (10 December 1945) to Meloni (22 October 2022).'),
    WF=('worldstatesmen_fiume_b21', 'WorldStatesmen.org, "Croatia" (Croatia.html: Fiume) and English Wikipedia "Free State of Fiume", "Italian '
        'Regency of Carnaro", "List of governors and heads of state of Fiume" (read in the built-in browser, S277)',
        'https://www.worldstatesmen.org/Croatia.html',
        'D\'Annunzio Commander of the City of Fiume from 12 September 1919 and, from the Regency proclaimed on 8 September 1920, its head, until 28–29 '
        'December 1920; the Free State under the Treaty of Rapallo (12 November 1920): the National Council and the provisional government under '
        'Grossich 31 December 1920 – 27 April 1921, extraordinary and Italian high commissioners 27 April – 5 October 1921, Zanella 5 October 1921 – '
        '3 March 1922, the Fascist coup, the committee of national defence, Italian military commanders, Depoli and the Italian military governor '
        'Giardino from 17 September 1923; annexed by Italy under the Treaty of Rome (in force 22 February 1924).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SP = ';'.join((W, LP, WC))
SV = ';'.join((W, LP, WV))
SR = ';'.join((W, LI, WI))
SF = ';'.join((W, WF))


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
    se, sz = (we, wz) if ws == '=' else D(ws)
    en = f'enwiki list: {we}; {wsname}: {se}' + (f'. {xen}' if xen else '')
    zh = f'英文维基列表：{wz}；{wsname}：{sz}' + (f'。{xzh}' if xzh else '')
    return en, zh
def yr(s, i):
    """year of the start (i=0) or end (i=1) of a 'D.M.Y–D.M.Y' range"""
    t = s.split('–')[i].strip()
    return '' if t in ('present', '') else int(t.split('.')[-1].lstrip('c'))


# ------------------------------------------------------------------ 0. vocabulary
def g_(x):
    return f'{float(x):g}'
d.add_term('places', id='place.avignon', en='Avignon', zh='阿维尼翁', note_en='Seat of the popes 1309–1377 (papal from 1348)',
           note_zh='1309—1377年教宗驻地（1348年起归教廷）', modern_en='Avignon', modern_zh='阿维尼翁', country='FRA', lat=g_('43.9493'), lon=g_('4.8055'),
           wikidata='Q6397', source=W)
d.set_term('places', 'place.vatican_city', lat=g_('41.9029'), lon=g_('12.4534'), wikidata='Q237', source=W,
           reason='coordinates and QID from the enwiki API "Vatican City" (S277)')
d.add_term('titles', id='title.princeps_of_the_romans', en='Princeps of the Romans', zh='罗马人之元首',
           note_en='Alberic II\'s title as ruler of Rome over the popes (princeps atque omnium Romanorum senator, 932–954)',
           note_zh='阿尔贝里克二世凌驾教宗统治罗马之称号（罗马人之元首暨元老，932—954年）', gender='m', rank_note='', source=W)
d.add_term('titles', id='title.provisional_head_of_state', en='Provisional Head of State', zh='临时国家元首',
           note_en='Capo provvisorio dello Stato of Italy (1 July 1946 – 1 January 1948)', note_zh='意大利临时国家元首（1946年7月1日—1948年1月1日）',
           gender='n', rank_note='', source=W)

# ------------------------------------------------------------------ 1. polities and spans (spans kept; notes rewritten with sources)
d.set_polity(PAP, source=SP, enwiki='Papal States', wikidata='Q170174', present_day_codes='ITA;VAT;FRA')
assert [(s['start'], s['end']) for s in d.spans(PAP)] == [('756', '1798'), ('1800', '1809'), ('1814', '1870')]
d.set_span(PAP, 1, start_precision=X, end_precision=X, certainty=C, source=SP,
           note_en=TAG[0] + 'The State of the Church, from the Donation of Pepin: after his second campaign against the Lombards Pepin handed the Exarchate '
           'and the Pentapolis to Stephen II (756; promised at Quierzy, 754), joined to the Duchy of Rome the popes already governed in practice (the '
           'Byzantine provinces to 756 are recorded in X1013). The popes dated their acts by the emperors at Constantinople until Adrian I (781), a '
           'nominal tie kept as `vassal_of` P00176 (Cliopatria draws an "allegiance" to 869). Under Frankish and then Ottonian and Salian protection '
           '(the Constitutio Romana of 824, the Privilegium Ottonianum of 962) the popes kept their own militia, revenue and wars (V2, V3); the emperors\' '
           'voice in papal elections, which Otto III and Henry III used to name outsiders (996–1003, 1046–1057), was the patriciate the Romans '
           'conferred, so these are phases (D1 a). The Commune of Rome (from 1143–1144) ruled the city, not the state; the popes resided at Avignon '
           '1309–1377. Ends with the French occupation of Rome (10 February 1798) and the Roman Republic (15 February 1798; recorded in X1024); Pius VI '
           'was deported and died at Valence (29 August 1799).',
           note_zh=TAG[1] + '教会国，自丕平献土起：丕平第二次征伐伦巴第后，将拉韦纳总督区与五城区交予斯德望二世（756年；754年于基耶尔济允诺），并入教宗事实上已治理之罗马'
           '公国（756年前之拜占庭行省记于X1013）。至哈德良一世（781年）教宗仍以君士坦丁堡皇帝纪年，此名义联系记为`vassal_of` P00176（Cliopatria绘“效忠”至869年）。'
           '在法兰克、继为奥托与萨利安皇帝保护之下（824年《罗马宪章》，962年《奥托特许状》），教宗保有本国民兵、财赋与战事（V2、V3）；皇帝于教宗选举中之发言权，'
           '奥托三世与亨利三世据以任命外人（996—1003年，1046—1057年），乃罗马人所授之“罗马贵族”地位，故作阶段处理（D1 a）。罗马公社（1143—1144年起）治罗马城而非'
           '全国；1309—1377年教宗驻阿维尼翁。1798年2月10日法军占领罗马、2月15日成立罗马共和国（记于X1024）而止；庇护六世被押解出境，卒于瓦朗斯（1799年8月29日）。')
d.set_span(PAP, 2, start_precision=X, end_precision=X, certainty=C, source=SP,
           note_en='After a gap (1798–1800: the Roman Republic under the French, then Neapolitan occupation; recorded as administrations), Pius VII, elected '
           'at Venice (14 March 1800), received Rome from the Neapolitan commander (22 June – 3 July 1800) and papal government resumed (§3.3: an elected '
           'successor by the state\'s own process). The French occupied the Marche (1807–1808) and Rome itself (2 February 1808) while the pope still '
           'governed from the Quirinal; ends when Napoleon annexed the remaining Papal States to France (decree of 17 May 1809, proclaimed in Rome 10 '
           'June 1809); Pius VII was arrested (6 July 1809).',
           note_zh='经中断（1798—1800年：法国卵翼之罗马共和国，继为那不勒斯占领；另记为行政区）后，于威尼斯当选之庇护七世（1800年3月14日）自那不勒斯统帅手中接收罗马'
           '（1800年6月22日—7月3日），教宗政府恢复（§3.3：依本国程序选出之继任者）。法军占领马尔凯（1807—1808年）与罗马本城（1808年2月2日），其时教宗仍于奎里纳尔宫'
           '施政；拿破仑将余下之教宗国并入法国（1809年5月17日敕令，6月10日于罗马宣布）而止；庇护七世被捕（1809年7月6日）。')
d.set_span(PAP, 3, start_precision=X, end_precision=X, certainty=C, source=SP,
           note_en='After a gap (1809–1814: annexed to the French Empire as the departments of Rome and Trasimène), Pius VII himself was restored (14 March '
           '1814; government handed over 11 May 1814, his entry 24 May 1814); the Congress of Vienna returned the Legations (1815). The Roman Republic of '
           '9 February – 4 July 1849 lasted under a year and the papal commission governed from 1 August 1849 (§3.3a); French troops garrisoned Rome '
           '1849–1870 and Austrian troops the Legations 1849–1859 (administrations, inside the span). Sardinia annexed the Romagna (March 1860) and the '
           'Marche and Umbria (November–December 1860). Ends with the Italian capture of Rome (20 September 1870); Rome and Latium were annexed after the '
           'plebiscite (9 October 1870).',
           note_zh='经中断（1809—1814年：并入法兰西帝国为罗马与特拉西梅诺二省）后，庇护七世本人复位（1814年3月14日；5月11日移交政府，5月24日入城）；维也纳会议归还诸使节区'
           '（1815年）。1849年2月9日至7月4日之罗马共和国不足一年，1849年8月1日起教宗委员会施政（§3.3a）；1849—1870年法军驻防罗马，1849—1859年奥军驻防诸使节区'
           '（行政区，在时段内）。撒丁并吞罗马涅（1860年3月）与马尔凯、翁布里亚（1860年11—12月）。1870年9月20日意大利攻占罗马而止；公投后并吞罗马与拉齐奥（1870年10月9日）。')

d.set_polity(VAT, source=SV, enwiki='Vatican City', wikidata='Q237', present_day_codes='VAT')
assert [(s['start'], s['end']) for s in d.spans(VAT)] == [('1929', '')]
d.set_span(VAT, 1, start_precision=X, certainty=C, source=SV,
           note_en=TAG[0] + 'The State of the Vatican City, created by the Lateran Treaty (signed 11 February 1929, in force 7 June 1929) as the temporal '
           'territory of the Holy See, with the pope as sovereign holding legislative, executive and judicial power (Fundamental Laws of 1929, 2000 and '
           '2023). A new polity linked to the Papal States by `restoration_of`: the gap since 1870 far exceeds 25 years (§3.3). German forces surrounded '
           'but did not occupy it (September 1943 – June 1944); Italy is responsible for its defence.',
           note_zh=TAG[1] + '梵蒂冈城国，依《拉特朗条约》（1929年2月11日签订，6月7日生效）设为圣座之世俗领土，教宗为君主，握立法、行政与司法之权（1929年、2000年与2023年'
           '《基本法》）。新政体，以`restoration_of`连接教宗国：自1870年起之中断远逾25年（§3.3）。德军包围而未占领（1943年9月—1944年6月）；防务由意大利负责。')

d.set_polity(REP, source=SR, enwiki='Italy', wikidata='Q38', present_day_codes='ITA')
assert [(s['start'], s['end']) for s in d.spans(REP)] == [('1946', '')]
d.set_span(REP, 1, start_precision=X, certainty=C, source=SR,
           note_en=TAG[0] + 'The Italian Republic, from the institutional referendum of 2 June 1946 (results proclaimed 10–18 June; Umberto II left on 13 June) '
           'that ended the monarchy (R1); De Gasperi exercised the functions of head of state until the Constituent Assembly elected De Nicola provisional '
           'head of state (1 July 1946). The constitution took effect on 1 January 1948. The collapse of the party system in 1992–1994 (the "Second '
           'Republic") is a phase (v1.9).',
           note_zh=TAG[1] + '意大利共和国，自1946年6月2日国体公投（6月10—18日宣布结果；翁贝托二世6月13日离境）废除君主制（R1）起算；德加斯佩里代行国家元首职权，至制宪会议'
           '选德尼科拉为临时国家元首（1946年7月1日）。宪法于1948年1月1日生效。1992—1994年政党体制崩解（“第二共和国”）为阶段（v1.9）。')

# ------------------------------------------------------------------ 2. records (C111): the Regency of Carnaro (D2 a) and the Free State of Fiume (D3 a)
X_CARN = d.add_exclusion(name_en='Italian Regency of Carnaro', name_zh='卡尔纳罗意大利摄政国', start=1919, end=1920, start_precision=X, end_precision=X,
                         region_id=SE, outcome='i3', related_polity_id=ITA, source=SF,
                         reason_en='Tested (S277, screening C111; D2 a): Gabriele d\'Annunzio\'s legionaries seized Fiume (12 September 1919) and he declared '
                         'it annexed to Italy, governing as Commander of the City under the Italian National Council while Italy disowned and blockaded him; '
                         'he proclaimed the Regency with the Charter of Carnaro only on 8 September 1920 and was driven out by the Italian army ("Bloody '
                         'Christmas", 24–29 December 1920). Before September 1920 an administration without a proclaimed state (S151 R6 a), afterwards under '
                         'four months as a state (I3).',
                         reason_zh='已检验（S277，筛选C111；D2 a）：加布里埃莱·邓南遮之军团夺取阜姆（1919年9月12日），宣布其并入意大利，以“阜姆城统帅”身份与意大利'
                         '民族委员会共治，意大利政府则否认并封锁之；至1920年9月8日方以《卡尔纳罗宪章》宣告摄政国，旋为意军逐出（“血腥圣诞”，1920年12月24—29日）。1920年9月'
                         '前为未宣告国家之管治（S151 R6 a），其后作为国家不足四个月（I3）。')
X_FIUM = d.add_exclusion(name_en='Free State of Fiume', name_zh='阜姆自由邦', start=1920, end=1924, start_precision=X, end_precision=X,
                         region_id=SE, outcome='i2_t2', related_polity_id=ITA, source=SF,
                         reason_en='Tested (S277, screening C111; D3 a): Italy and the Kingdom of Serbs, Croats and Slovenes recognised the independent State '
                         'of Fiume by the Treaty of Rapallo (12 November 1920). Its own governments lasted only 31 December 1920 – 27 April 1921 (the National '
                         'Council and Grossich\'s provisional government) and 5 October 1921 – 3 March 1922 (Zanella, elected by the Autonomists); in between, '
                         'extraordinary and then Italian high commissioners (the commander of the Italian troops) governed, and after the Fascist coup of 3 March '
                         '1922 Italian troops held the city behind annexationist governments and from 17 September 1923 an Italian military governor, until '
                         'the Treaty of Rome annexed it (in force 22 February 1924): never about a year under a government of its own (I2 T2).',
                         reason_zh='已检验（S277，筛选C111；D3 a）：意大利与塞尔维亚人、克罗地亚人和斯洛文尼亚人王国依《拉帕洛条约》（1920年11月12日）承认独立之阜姆国。'
                         '其本国政府仅存于1920年12月31日—1921年4月27日（民族委员会与格罗西奇临时政府）及1921年10月5日—1922年3月3日（自治派选出之扎内拉）；其间由特别专员、'
                         '继由意大利高级专员（意军指挥官）施政，1922年3月3日法西斯政变后意军据城扶持主张并入之政府，1923年9月17日起由意大利军事总督治理，至《罗马条约》'
                         '并吞（1924年2月22日生效）：从未有约一年之本国政府（I2 T2）。')

# ------------------------------------------------------------------ 3. re-phasing (§1a)
PH = {}
PH[PAP] = d.rephase(PAP, [
    P(756, 800, 'Foundation under Frankish protection', '法兰克保护下之建国',
      'From the Donation of Pepin (756): the popes free of Byzantine Ravenna, Charlemagne\'s conquest of the Lombard kingdom (774) and the confirmation '
      'of the donation, Adrian I dating by his own pontificate (781), until Leo III crowned Charlemagne emperor (800).',
      '自丕平献土（756年）起：教宗摆脱拜占庭之拉韦纳，查理曼征服伦巴第王国（774年）并确认献土，哈德良一世以本人在位纪年（781年），至良三世为查理曼加冕称帝（800年）止。'),
    P(800, 932, 'Carolingian empire and the Roman nobility', '加洛林帝国与罗马贵族',
      'From the imperial coronation (800; Ph3): the Constitutio Romana (824), the Saracen raid (846) and the Leonine Wall, Nicholas I, the victory at '
      'Ostia (849) and the Garigliano (915), the factional papacy and the house of Theophylact, until Alberic II seized Rome (932).',
      '自帝国加冕（800年；Ph3）起：《罗马宪章》（824年），撒拉森人袭击（846年）与利奥城墙，尼古拉一世，奥斯提亚（849年）与加里利亚诺（915年）之胜，派系教廷与'
      '狄奥菲拉克特家族，至阿尔贝里克二世夺取罗马（932年）止。'),
    P(932, 962, 'Principate of Alberic II', '阿尔贝里克二世之元首统治',
      'From Alberic II\'s rising against Hugh of Italy (932): the princeps of the Romans named and controlled the popes and reformed the monasteries; his '
      'son Octavian became John XII (955), until the imperial coronation of Otto I and the Privilegium Ottonianum (962).',
      '自阿尔贝里克二世起兵反意大利之于格（932年）起：罗马人之元首任命并控制教宗，改革修道院；其子屋大维成为若望十二世（955年），至奥托一世加冕与《奥托特许状》（962年）止。'),
    P(962, 1046, 'Ottonian protection and the Roman houses', '奥托保护与罗马世家',
      'From the Privilegium Ottonianum (962): Otto I\'s deposition of John XII, Otto III\'s popes Gregory V and Sylvester II (996–1003; D1 a), the '
      'Crescentii and the Tusculan popes, until Henry III\'s Council of Sutri (1046).',
      '自《奥托特许状》（962年）起：奥托一世废黜若望十二世，奥托三世所立之格里高利五世与西尔维斯特二世（996—1003年；D1 a），克雷申齐家族与图斯库卢姆家族之教宗，'
      '至亨利三世召开苏特里会议（1046年）止。'),
    P(1046, 1059, 'The imperial reform popes', '帝国所立之改革教宗',
      'From the Council of Sutri (1046; D1 a): the German popes named by Henry III, Leo IX\'s reforming synods and his war against the Normans '
      '(Civitate, 1053), until the election decree and the Norman alliance (1059).',
      '自苏特里会议（1046年；D1 a）起：亨利三世所命之德意志教宗，良九世之改革会议及其对诺曼人之战（奇维塔泰，1053年），至选举敕令与诺曼同盟（1059年）止。'),
    P(1059, 1122, 'Gregorian reform and the Investiture Controversy', '格里高利改革与叙任权斗争',
      'From the election decree In nomine Domini and the Treaty of Melfi (1059): Gregory VII and Canossa (1077), the antipope Clement III in Rome and the '
      'Norman sack (1084), the First Crusade preached by Urban II, the acquisition of Benevento, until the Concordat of Worms (1122).',
      '自选举敕令《以天主之名》与梅尔菲条约（1059年）起：格里高利七世与卡诺莎（1077年），对立教宗克勉三世据罗马与诺曼人劫掠（1084年），乌尔班二世宣讲第一次'
      '十字军，取得贝内文托，至《沃尔姆斯宗教协定》（1122年）止。'),
    P(1122, 1198, 'The Commune of Rome and the Hohenstaufen', '罗马公社与霍亨斯陶芬',
      'From the Concordat of Worms (1122): the schism of Anacletus II, the Commune of Rome and Arnold of Brescia (from 1143–1144), Frederick Barbarossa '
      'and the Treaty of Venice (1177), the settlement with the Commune (1188), until Innocent III (1198).',
      '自《沃尔姆斯宗教协定》（1122年）起：安那克勒图二世之分裂，罗马公社与布雷西亚之阿诺德（1143—1144年起），腓特烈一世与威尼斯和约（1177年），与公社之和解'
      '（1188年），至英诺森三世（1198年）止。'),
    P(1198, 1309, 'The papal monarchy of the thirteenth century', '十三世纪之教宗君主制',
      'From Innocent III\'s recuperations of Spoleto and the March of Ancona (1198): the wars with Frederick II, Charles of Anjou called in (1266), the '
      'Romagna ceded by Rudolf I (1278), Boniface VIII and Anagni (1303), until Clement V settled at Avignon (1309).',
      '自英诺森三世收复斯波莱托与安科纳边区（1198年）起：与腓特烈二世之战，召请安茹之查理（1266年），鲁道夫一世让与罗马涅（1278年），博义八世与阿纳尼事件（1303年），'
      '至克莱门特五世定居阿维尼翁（1309年）止。'),
    P(1309, 1378, 'The Avignon papacy', '阿维尼翁教廷',
      'From Clement V\'s settlement at Avignon (1309; Ph3: the capital moved): the papal lands under legates and rebel signori, Cola di Rienzo (1347), '
      'Albornoz\'s reconquest and the Constitutiones Aegidianae (1353–1367), Avignon bought (1348), the return of Gregory XI (1377), until the Western '
      'Schism (1378).',
      '自克莱门特五世定居阿维尼翁（1309年；Ph3：迁都）起：教宗领地由使节治理而多反叛领主，柯拉·迪·里恩佐（1347年），阿尔沃诺斯之收复与《埃吉迪奥宪章》（1353—1367年），'
      '购得阿维尼翁（1348年），格里高利十一世返回（1377年），至西方教会大分裂（1378年）止。'),
    P(1378, 1417, 'The Western Schism', '西方教会大分裂',
      'From the double election of 1378: the Roman popes against the Avignon and later the Pisan line, Ladislaus of Naples in Rome (1408–1414), until the '
      'Council of Constance elected Martin V (1417).',
      '自1378年双重选举起：罗马一系教宗对抗阿维尼翁一系及后来之比萨一系，那不勒斯之拉迪斯拉斯据罗马（1408—1414年），至康斯坦茨会议选出马丁五世（1417年）止。'),
    P(1417, 1494, 'The Renaissance papacy', '文艺复兴教廷',
      'From Martin V\'s election (1417): the return to Rome (1420), Eugene IV\'s exile and the councils of Basel and Florence, Nicholas V\'s library and '
      'the Peace of Lodi, Pius II and Sixtus IV\'s Sistine Chapel, until the French invasion of Italy (1494).',
      '自马丁五世当选（1417年）起：重返罗马（1420年），尤金四世流亡与巴塞尔、佛罗伦萨会议，尼古拉五世之图书馆与洛迪和约，庇护二世与西斯都四世之西斯廷礼拜堂，'
      '至法国入侵意大利（1494年）止。'),
    P(1494, 1527, 'The Borgia and the warrior popes', '波吉亚与尚武教宗',
      'From the French invasion (1494): Alexander VI and Cesare Borgia\'s conquest of the Romagna, Julius II\'s wars and conquests (Perugia and Bologna '
      '1506), the League of Cambrai and the Holy League, Bramante, Michelangelo and Raphael, Leo X, until the Sack of Rome (1527).',
      '自法国入侵（1494年）起：亚历山大六世与切萨雷·波吉亚征服罗马涅，尤利乌斯二世之战事与征服（1506年佩鲁贾与博洛尼亚），康布雷同盟与神圣同盟，布拉曼特、米开朗琪罗'
      '与拉斐尔，良十世，至罗马之劫（1527年）止。'),
    P(1527, 1648, 'The Counter-Reformation papacy', '反宗教改革时期之教廷',
      'From the Sack of Rome (1527): the settlement of Charles V (1530), the Council of Trent (1545–1563), Sixtus V\'s Rome and the war on banditry, '
      'Ferrara (1598) and Urbino (1625–1631) devolved, Baroque Rome and the Wars of Castro, until the Peace of Westphalia (1648).',
      '自罗马之劫（1527年）起：查理五世之安排（1530年），特伦托会议（1545—1563年），西斯都五世之罗马与剿匪，费拉拉（1598年）与乌尔比诺（1625—1631年）归还，'
      '巴洛克罗马与卡斯特罗战争，至威斯特伐利亚和约（1648年）止。'),
    P(1648, 1798, 'The late papal state', '晚期教宗国',
      'From the Peace of Westphalia (1648), against which Innocent X protested: the bull against nepotism (1692), Comacchio held by imperial troops '
      '(1708–1725), Benedict XIV\'s reforms, the suppression of the Jesuits (1773), the Treaty of Tolentino (1797), until the French occupation of Rome '
      '(1798).',
      '自依诺森十世所抗议之威斯特伐利亚和约（1648年）起：反裙带之诏书（1692年），帝国军占科马基奥（1708—1725年），本笃十四世之改革，取缔耶稣会（1773年），'
      '托伦蒂诺条约（1797年），至法军占领罗马（1798年）止。',
      long_=('no datable turning point before the French invasion: Benedict XIV\'s reforms and the suppression of the Jesuits changed neither the territory nor the government', '法国入侵前无可确定年代之转折：本笃十四世之改革与取缔耶稣会均未改变领土与政体')),
    P(1800, 1809, 'Pius VII and Napoleon', '庇护七世与拿破仑',
      'From Pius VII\'s return to Rome (1800): Consalvi\'s government and the Concordat of 1801, the coronation of Napoleon (1804), the French occupation '
      'of the Marche and of Rome (1808), until the annexation to France (1809).',
      '自庇护七世返回罗马（1800年）起：孔萨尔维之政府与1801年政教协定，拿破仑加冕（1804年），法军占领马尔凯与罗马（1808年），至并入法国（1809年）止。',
      short=('the whole span', '即时段全部')),
    P(1814, 1848, 'The Restoration', '复辟时期',
      'From Pius VII\'s restoration (1814): the Legations returned (1815), Consalvi\'s motu proprio of 1816, the risings of 1831 and the Austrian and French '
      'occupations (1831–1838), Gregory XVI, Pius IX\'s amnesty and reforms (1846–1847), until the Fundamental Statute (1848).',
      '自庇护七世复位（1814年）起：归还诸使节区（1815年），孔萨尔维1816年自动诏书，1831年起事与奥法占领（1831—1838年），格里高利十六世，庇护九世之大赦与改革'
      '（1846—1847年），至《根本法》（1848年）止。'),
    P(1848, 1860, 'The Statute, the Roman Republic and the foreign garrisons', '《根本法》、罗马共和国与外国驻军',
      'From the Fundamental Statute (1848): Rossi\'s murder and the pope\'s flight to Gaeta, the Roman Republic (1849) and its fall to the French, '
      'Antonelli\'s government under French and Austrian garrisons, until the loss of the Romagna, the Marche and Umbria (1860).',
      '自《根本法》（1848年）起：罗西遇刺与教宗出奔加埃塔，罗马共和国（1849年）为法军所灭，法奥驻军下安东内利之政府，至失罗马涅、马尔凯与翁布里亚（1860年）止。'),
    P(1860, 1870, 'Rome and Latium', '罗马与拉齐奥',
      'From the Sardinian annexations and Castelfidardo (1860; Ph3: two-thirds of the territory lost): the rump of Latium under the French garrison, the '
      'September Convention (1864), Mentana (1867), the First Vatican Council, until the capture of Rome (1870).',
      '自撒丁并吞与卡斯泰尔菲达尔多之战（1860年；Ph3：丧失三分之二领土）起：法军驻防下之拉齐奥残余，九月协定（1864年），门塔纳之战（1867年），第一次梵蒂冈大公会议，'
      '至攻占罗马（1870年）止。')],
    source=SP, reason='re-phased (§1a)')

PH[VAT] = d.rephase(VAT, [
    P(1929, 1958, 'Pius XI and Pius XII', '庇护十一世与庇护十二世',
      'From the Lateran Treaty (1929): the new state\'s railway station, radio and governorate, neutrality in the Second World War with Rome as an open '
      'city, the Vatican\'s diplomacy in the Cold War, until Pius XII\'s death (1958).',
      '自《拉特朗条约》（1929年）起：新国家之火车站、电台与总督府，第二次世界大战中立而罗马为不设防城市，冷战中之梵蒂冈外交，至庇护十二世逝世（1958年）止。'),
    P(1958, 1978, 'The Second Vatican Council', '第二次梵蒂冈大公会议时期',
      'From the conclave of 1958: John XXIII and the Second Vatican Council (1962–1965), Paul VI\'s reforms of the Curia and the Ostpolitik, until the '
      'conclaves of 1978.',
      '自1958年选举起：若望二十三世与第二次梵蒂冈大公会议（1962—1965年），保禄六世之教廷改革与东方政策，至1978年两次选举止。'),
    P(1978, 2005, 'John Paul II', '若望·保禄二世',
      'From the conclave of October 1978: John Paul II\'s journeys and his role in the fall of communism in Poland, the revised concordat with Italy (1984), '
      'the Fundamental Law of 2000, until his death (2005).',
      '自1978年10月选举起：若望·保禄二世之出访及其于波兰共产政权倒台中之作用，与意大利之修订政教协定（1984年），2000年《基本法》，至其逝世（2005年）止。'),
    P(2005, '', 'Benedict XVI, Francis and Leo XIV', '本笃十六世、方济各与良十四世',
      'From the conclave of 2005: Benedict XVI and his resignation (2013), Francis and the financial reforms and new Fundamental Law (2023), Leo XIV '
      '(2025).',
      '自2005年选举起：本笃十六世及其辞职（2013年），方济各与财政改革及新《基本法》（2023年），良十四世（2025年）。')],
    source=SV, reason='re-phased (§1a)')

PH[REP] = d.rephase(REP, [
    P(1946, 1948, 'The Constituent Assembly', '制宪会议时期',
      'From the referendum (1946): De Nicola provisional head of state, De Gasperi\'s coalitions of the parties of the Resistance, the Peace Treaty of Paris '
      '(1947) and the exclusion of the Left from government, until the constitution took effect (1948).',
      '自公投（1946年）起：德尼科拉任临时国家元首，德加斯佩里之抵抗运动诸党联合政府，巴黎和约（1947年）与左派被排除出政府，至宪法生效（1948年）止。',
      short=('a mandatory boundary (Ph2 a): the provisional government gave way to the constitutional republic', '强制分界（Ph2 a）：临时政府让位于宪政共和国')),
    P(1948, 1963, 'Centrism and the economic miracle', '中间派与经济奇迹',
      'From the constitution (1948): the Christian Democrats\' victory of 1948, NATO (1949), the land reform and the Cassa per il Mezzogiorno, the Treaty '
      'of Rome (1957) and the economic miracle, until the first organic centre-left government (1963).',
      '自宪法（1948年）起：1948年天主教民主党之胜，北约（1949年），土地改革与南方基金，罗马条约（1957年）与经济奇迹，至首届有机中左政府（1963年）止。'),
    P(1963, 1976, 'The centre-left and the strategy of tension', '中左政府与紧张策略',
      'From Moro\'s first government with the Socialists (1963): nationalised electricity, the hot autumn of 1969 and the Statute of Workers, Piazza '
      'Fontana and the first Years of Lead, divorce (1970, upheld 1974), the oil shock, until the elections of 1976.',
      '自莫罗与社会党组成之首届政府（1963年）起：电力国有化，1969年“热秋”与《劳工法》，丰塔纳广场爆炸与铅色年代之始，离婚法（1970年，1974年公投维持），石油危机，'
      '至1976年大选止。'),
    P(1976, 1992, 'National solidarity and the Pentapartito', '全国团结与五党联盟',
      'From the elections of 1976: Andreotti\'s governments of national solidarity, Moro\'s kidnapping and murder (1978), the Bologna bombing (1980), '
      'Craxi\'s Pentapartito and the public debt, until the Mani pulite investigations (1992).',
      '自1976年大选起：安德烈奥蒂之全国团结政府，莫罗遭绑架杀害（1978年），博洛尼亚爆炸案（1980年），克拉克西之五党联盟与公共债务，至“净手运动”调查（1992年）止。'),
    P(1992, 1994, 'Tangentopoli and the end of the First Republic', '“贿赂之都”与第一共和国之终',
      'From the Mani pulite investigations and the Mafia murders of Falcone and Borsellino (1992): the lira forced out of the European exchange-rate '
      'mechanism, Amato\'s and Ciampi\'s technical governments, the referendum on the electoral law (1993), until the elections of 1994.',
      '自“净手运动”调查与法尔科内、博尔塞利诺遭黑手党杀害（1992年）起：里拉被迫退出欧洲汇率机制，阿马托与钱皮之技术型政府，选举法公投（1993年），至1994年大选止。',
      short=('the collapse of the party system that had governed since 1948 (Ph3; v1.9)', '1948年以来执政之政党体制崩解（Ph3；v1.9）')),
    P(1994, 2011, 'The Second Republic', '第二共和国',
      'From the elections of 1994: alternation between Berlusconi\'s centre-right and Prodi\'s centre-left, the euro (1999, notes 2002), the constitutional '
      'reform of 2001, the financial crisis, until the sovereign-debt crisis brought Monti\'s government (2011).',
      '自1994年大选起：贝卢斯科尼之中右与普罗迪之中左轮替，欧元（1999年，2002年发行纸币），2001年宪法改革，金融危机，至主权债务危机催生蒙蒂政府（2011年）止。'),
    P(2011, '', 'Technocrats and populists', '技术官僚与民粹派',
      'From Monti\'s government (2011): austerity, the elections of 2013 and 2018 and the Five Star Movement and League government, the COVID-19 pandemic '
      '(2020), Draghi\'s national unity government, Meloni\'s right-wing government (2022).',
      '自蒙蒂政府（2011年）起：紧缩，2013年与2018年大选及五星运动与联盟党政府，新冠疫情（2020年），德拉吉之全国团结政府，梅洛尼之右翼政府（2022年）。')],
    source=SR, reason='re-phased (§1a)')

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def rid_row(rid):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    return r
def chk_id(rid, s, e, wiki, ws='=', xen='', xzh='', src=None, sp=X, ep=X, cert=C, wsname='WorldStatesmen', **f):
    global N_SET
    nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.set_ruler(rid, source=src or SP, start=str(s), end=str(e), start_precision=sp, end_precision=ep if e != '' else '', is_acting=F, certainty=cert,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def find(pid_, name, s, role=None):
    rs = [r for r in d.t['rulers'] if r['polity_id'] == pid_ and r['name_en'] == name and r['start'] == str(s) and (role is None or r['role'] == role)]
    assert len(rs) == 1, (pid_, name, s, role, len(rs))
    return rs[0]
def add(pid_, role, title, en, zh, s, e, wiki, ws='=', xen='', xzh='', src=None, cert=C, sp=X, ep=X, acting=F, wsname='WorldStatesmen', **f):
    global N_ADD
    if wiki == '':
        nen, nzh = f'{wsname}: {D(ws)[0]}' + (f'. {xen}' if xen else ''), f'{wsname}：{D(ws)[1]}' + (f'。{xzh}' if xzh else '')
    elif ws is None:
        nen, nzh = f'enwiki: {D(wiki)[0]}' + (f'. {xen}' if xen else ''), f'英文维基：{D(wiki)[1]}' + (f'。{xzh}' if xzh else '')
    else:
        nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.add_ruler(pid_, source=src or SP, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep if e != '' else '', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1

# --- the popes of the Papal States: 157 legacy rows checked against enwiki "List of popes" and WorldStatesmen "Popes of the Catholic Church";
#     rows clipped to the spans; popes of under a month were never in the list (A.3)
POPES = '''R005731|26.3.752–26.4.757|=|Pope from 752; sovereign from the Donation (756)|752年起为教宗；自献土（756年）起为君主
R005732|29.5.757–28.6.767|=||
R005733|7.8.768–24.1.772|=||
R005734|1.2.772–26.12.795|9.2.772–25.12.795||
R005735|26.12.795–12.6.816|27.12.795–12.6.816|Crowned Charlemagne emperor (800)|为查理曼加冕称帝（800年）
R005736|22.6.816–24.1.817|=||
R005737|25.1.817–11.2.824|=||
R005738|6.6.824–27.8.827|8.5.824–27.8.827|Accepted the Constitutio Romana (824)|接受《罗马宪章》（824年）
R005739|31.8.827–10.10.827|=||
R005740|20.12.827–25.1.844|=||
R005741|25.1.844–27.1.847|=||
R005742|10.4.847–17.7.855|=|Built the Leonine Wall; victor at Ostia (849)|筑利奥城墙；奥斯提亚之胜（849年）
R005743|29.9.855–17.4.858|=||
R005744|24.4.858–13.11.867|=||
R005745|14.12.867–14.12.872|=||
R005746|14.12.872–16.12.882|=||
R005747|16.12.882–15.5.884|=||
R005748|17.5.884–8.7.885|15.5.884–7.885||
R005749|9.885–14.9.891|=||
R005750|6.10.891–4.4.896|=||
R005751|22.5.896–14.8.897|=||
R005752|14.8.897–11.897|8.897–11.897||
R005753|18.1.898–5.1.900|4.898–26.3.900||
R005754|1.2.900–30.7.903|6.900–7.903||
R005755|30.7.903–12.903|8.903–10.903|Deposed by the antipope Christopher|为对立教宗克里斯托弗所废
R005756|29.1.904–14.4.911|=||
R005757|14.4.911–6.913|4.911–6.913||
R005758|7.7.913–5.2.914|7/8.913–2/3.914||
R005759|3.914–28.5.928|3.914–5.928|Deposed and killed at Marozia's order|为马罗齐娅下令废黜并杀害
R005760|28.5.928–2.929|5/6.928–12.928||
R005761|3.2.929–13.2.931|12.928–15.3.931||
R005762|15.3.931–12.935|3.931–12.935|Marozia's son, held by his brother Alberic II from 932|马罗齐娅之子，932年起受其弟阿尔贝里克二世控制
R005763|3.1.936–13.7.939|=|Named by Alberic II|阿尔贝里克二世所命
R005764|14.7.939–30.10.942|14.7.939–10.942|Named by Alberic II|阿尔贝里克二世所命
R005765|30.10.942–1.5.946|30.10.942–5.946|Named by Alberic II|阿尔贝里克二世所命
R005766|10.5.946–8.11.955|=|Named by Alberic II|阿尔贝里克二世所命
R005769|22.5.964–23.6.964|=|Elected by the Romans after John XII's death; deposed by Otto I|若望十二世卒后罗马人所选；为奥托一世所废
R005770|1.10.965–6.9.972|=||
R005771|19.1.973–8.6.974|19.1.973–6.974|Murdered on Crescentius I's orders|为克雷申齐乌斯一世下令杀害
R005772|10.974–10.7.983|=||
R005773|12.983–20.8.984|=||
R005774|20.8.985–1.4.996|8.985–1.4.996||
R005775|3.5.996–18.2.999|=|Bruno of Carinthia, Otto III's cousin, named by the emperor (D1 a)|卡林西亚之布鲁诺，奥托三世之堂弟，皇帝所命（D1 a）
R005776|2.4.999–12.5.1003|=|Gerbert of Aurillac, named by Otto III (D1 a)|欧里亚克之热尔贝，奥托三世所命（D1 a）
R005777|16.5.1003–6.11.1003|=||
R005778|25.12.1003–18.7.1009|=||
R005779|31.7.1009–12.5.1012|=||
R005780|18.5.1012–9.4.1024|=|The first Tusculan pope|首位图斯库卢姆家族教宗
R005781|14.5.1024–6.10.1032|24.6.1024–9.11.1032||
R005782|21.10.1032–31.12.1044|1.1.1033–13.1.1045|First pontificate|第一次在位
R005783|13.1.1045–10.3.1045|=|WorldStatesmen lists him as an antipope|WorldStatesmen列为对立教宗
R005784|10.3.1045–1.5.1045|=|Second pontificate; sold the office to Gregory VI|第二次在位；将教职售予格里高利六世
R005785|1.5.1045–20.12.1046|5.5.1045–20.12.1046|Deposed at Sutri|于苏特里被废
R005786|24.12.1046–9.10.1047|=|Suidger of Bamberg, named by Henry III (D1 a)|班贝格之苏伊德格，亨利三世所命（D1 a）
R005787|8.11.1047–17.7.1048|=|Third pontificate|第三次在位
R005788|12.2.1049–19.4.1054|=|Bruno of Egisheim, named by Henry III (D1 a); led the papal army at Civitate (1053)|埃吉斯海姆之布鲁诺，亨利三世所命（D1 a）；率教廷军战于奇维塔泰（1053年）
R005789|13.4.1055–28.7.1057|=|Gebhard of Eichstätt, named by Henry III (D1 a)|艾希施泰特之格布哈德，亨利三世所命（D1 a）
R005790|2.8.1057–29.3.1058|=||
R005791|6.12.1058–27.7.1061|=|Issued the election decree (1059)|颁布选举敕令（1059年）
R005792|30.9.1061–21.4.1073|1.10.1061–21.4.1073||
R005793|22.4.1073–25.5.1085|=|Driven from Rome (1084); died at Salerno|被逐出罗马（1084年）；卒于萨莱诺
R005794|24.5.1086–16.9.1087|=||
R005795|12.3.1088–29.7.1099|=||
R005796|13.8.1099–21.1.1118|=||
R005797|24.1.1118–29.1.1119|=||
R005798|2.2.1119–13.12.1124|=||
R005799|21.12.1124–13.2.1130|15.12.1124–13.2.1130||
R005800|14.2.1130–24.9.1143|=|In exile while Anacletus II held Rome (1130–1138)|安那克勒图二世据罗马时流亡在外（1130—1138年）
R005801|26.9.1143–8.3.1144|=||
R005802|12.3.1144–15.2.1145|=|Killed attacking the Commune on the Capitol|进攻卡比托利欧之公社时身亡
R005803|15.2.1145–8.7.1153|18.2.1145–8.7.1153||
R005804|12.7.1153–3.12.1154|9.7.1153–3.12.1154||
R005805|4.12.1154–1.9.1159|=||
R005806|7.9.1159–30.8.1181|=||
R005807|1.9.1181–25.11.1185|=||
R005808|25.11.1185–20.10.1187|=||
R005809|21.10.1187–17.12.1187|=||
R005810|19.12.1187–20.3.1191|19.12.1187–25.3.1191|Made peace with the Commune (1188)|与公社议和（1188年）
R005811|30.3.1191–8.1.1198|10.4.1191–8.1.1198||
R005812|8.1.1198–16.7.1216|=||
R005813|18.7.1216–18.3.1227|=||
R005814|19.3.1227–22.8.1241|8.3.1227–22.8.1241||
R005815|25.6.1243–7.12.1254|=||
R005816|12.12.1254–25.5.1261|=||
R005817|29.8.1261–2.10.1264|=||
R005818|5.2.1265–29.11.1268|=||
R005819|1.9.1271–10.1.1276|=|Elected after a vacancy of almost three years|空位近三年后当选
R005820|21.1.1276–22.6.1276|=||
R005821|11.7.1276–18.8.1276|=||
R005822|8.9.1276–20.5.1277|16.9.1276–20.5.1277||
R005823|25.11.1277–22.8.1280|=||
R005824|22.2.1281–28.3.1285|=||
R005825|2.4.1285–3.4.1287|=||
R005826|22.2.1288–4.4.1292|15.2.1288–4.4.1292||
R005827|5.7.1294–13.12.1294|=|Abdicated|退位
R005828|24.12.1294–11.10.1303|=||
R005829|22.10.1303–7.7.1304|=||
R005830|5.6.1305–20.4.1314|=|At Avignon from March 1309|1309年3月起驻阿维尼翁
R005831|7.8.1316–4.12.1334|=|At Avignon|驻阿维尼翁
R005832|20.12.1334–25.4.1342|30.12.1334–25.4.1342|At Avignon (WorldStatesmen prints 1335)|驻阿维尼翁（WorldStatesmen作1335年）
R005833|7.5.1342–6.12.1352|=|At Avignon; bought the city (1348)|驻阿维尼翁；购得该城（1348年）
R005834|18.12.1352–12.9.1362|=|At Avignon; sent Albornoz to Italy|驻阿维尼翁；遣阿尔沃诺斯赴意大利
R005835|28.9.1362–19.12.1370|=|At Avignon; in Rome 1367–1370|驻阿维尼翁；1367—1370年在罗马
R005836|30.12.1370–27.3.1378|30.12.1370–26.3.1378|Returned to Rome (17 January 1377)|返回罗马（1377年1月17日）
R005837|8.4.1378–15.10.1389|=|The Roman line of the Schism|大分裂中之罗马一系
R005838|2.11.1389–1.10.1404|=||
R005839|17.10.1404–6.11.1406|=||
R005840|30.11.1406–4.7.1415|=|Resigned at the Council of Constance|于康斯坦茨会议辞位
R005841|11.11.1417–20.2.1431|=|Entered Rome in 1420|1420年入罗马
R005842|3.3.1431–23.2.1447|=|In exile from Rome 1434–1443|1434—1443年流亡于罗马之外
R005843|6.3.1447–24.3.1455|=||
R005844|8.4.1455–6.8.1458|=||
R005845|19.8.1458–15.8.1464|19.8.1458–14.8.1464||
R005846|30.8.1464–26.7.1471|=||
R005847|9.8.1471–12.8.1484|=||
R005848|29.8.1484–25.7.1492|=||
R005849|11.8.1492–18.8.1503|=||
R005850|31.10.1503–21.2.1513|1.11.1503–21.2.1513||
R005851|9.3.1513–1.12.1521|=||
R005852|9.1.1522–14.9.1523|=||
R005853|26.11.1523–25.9.1534|19.11.1523–25.9.1534|Prisoner of the imperial army in Castel Sant'Angelo (May–December 1527)|为帝国军所囚于圣天使堡（1527年5—12月）
R005854|13.10.1534–10.11.1549|=||
R005855|7.2.1550–29.3.1555|27.2.1550–23.3.1555||
R005856|23.5.1555–18.8.1559|=||
R005857|26.12.1559–9.12.1565|25.12.1559–9.12.1565||
R005858|7.1.1566–1.5.1572|=||
R005859|13.5.1572–10.4.1585|=||
R005860|24.4.1585–27.8.1590|28.4.1585–27.8.1590||
R005861|5.12.1590–16.10.1591|=||
R005862|29.10.1591–30.12.1591|=||
R005863|30.1.1592–3.3.1605|20.1.1592–3.3.1605|Annexed Ferrara (1598)|并吞费拉拉（1598年）
R005864|16.5.1605–28.1.1621|1.4.1605–28.1.1621|WorldStatesmen's start is that of Leo XI|WorldStatesmen之起始日为良十一世者
R005865|9.2.1621–8.7.1623|=||
R005866|6.8.1623–29.7.1644|=|Annexed Urbino (1625–1631)|并吞乌尔比诺（1625—1631年）
R005867|15.9.1644–7.1.1655|=||
R005868|7.4.1655–22.5.1667|=||
R005869|20.6.1667–9.12.1669|=||
R005870|29.4.1670–22.7.1676|26.4.1670–22.7.1676||
R005871|21.9.1676–12.8.1689|=||
R005872|6.10.1689–1.2.1691|=||
R005873|12.7.1691–27.9.1700|=||
R005874|23.11.1700–19.3.1721|=||
R005875|8.5.1721–7.3.1724|=||
R005876|29.5.1724–21.2.1730|=||
R005877|12.7.1730–6.2.1740|=||
R005878|17.8.1740–3.5.1758|=||
R005879|6.7.1758–2.2.1769|=||
R005880|19.5.1769–22.9.1774|=||'''
for line in POPES.split('\n'):
    rid, wiki, ws, xe, xz = line.split('|')
    s, e = yr(wiki, 0), yr(wiki, 1)
    s = max(s, 756)
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SP)
# rows clipped at the gaps and the end, and the two split pontificates (A.2)
chk_id('R005881', 1775, 1798, '15.2.1775–29.8.1799', '=', 'Deported by the French (February 1798) and died a prisoner at Valence; row clipped to the span',
       '为法军押解出境（1798年2月），囚死于瓦朗斯；行截至时段')
chk_id('R005882', 1800, 1809, '14.3.1800–20.8.1823', '=', 'Elected at Venice; arrested by the French (6 July 1809); row clipped to the span',
       '于威尼斯当选；为法军逮捕（1809年7月6日）；行截至时段')
chk_id('R023872', 1814, 1823, '14.3.1800–20.8.1823', '=', 'Restored 14 March 1814, entered Rome 24 May 1814 (WorldStatesmen)', '1814年3月14日复位，5月24日入罗马（WorldStatesmen）')
chk_id('R005883', 1823, 1829, '28.9.1823–10.2.1829')
chk_id('R005884', 1829, 1830, '31.3.1829–30.11.1830')
chk_id('R005885', 1831, 1846, '2.2.1831–1.6.1846')
chk_id('R005886', 1846, 1870, '16.6.1846–7.2.1878', '=', 'In exile at Gaeta and Portici (24 November 1848 – 12 April 1850); row clipped to the end of the Papal States (1870)',
       '流亡加埃塔与波尔蒂奇（1848年11月24日—1850年4月12日）；行截至教宗国之终（1870年）')
chk_id('R005767', 955, 963, '16.12.955–6.12.963', '16.12.955–6.11.963', 'Alberic II\'s son; crowned Otto I (962), deposed by Otto\'s synod (December 963); first term',
       '阿尔贝里克二世之子；为奥托一世加冕（962年），为奥托之会议所废（963年12月）；第一次在位')
add(PAP, MON, POPE, 'John XII', '若望十二世', 964, 964, '26.2.964–14.5.964', '', 'Returned to Rome and drove out Leo VIII; second term (WorldStatesmen does not list it)',
    '返回罗马逐良八世；第二次在位（WorldStatesmen未列）', src=SP)
chk_id('R005768', 963, 964, '6.12.963–26.2.964', '=', 'Named by Otto I\'s synod; this first term is listed without a number in enwiki and as an antipope by WorldStatesmen',
       '奥托一世之会议所立；此第一次在位英文维基未编号，WorldStatesmen列为对立教宗', cert=DI)
add(PAP, MON, POPE, 'Leo VIII', '良八世', 964, 965, '23.6.964–1.3.965', '=', 'Restored by Otto I; second term', '奥托一世复立；第二次在位', src=SP)
# --- rival claimants who held Rome for a year or more (A.3 rival claimants; the Avignon and the other antipopes are not entered: report §4)
add(PAP, RIV, POPE, 'Clement III', '克勉三世', 1080, 1100, '25.6.1080–8.9.1100', '=', 'Guibert of Ravenna, set up by Henry IV against Gregory VII; enthroned in Rome '
    '(March 1084) and held the city or part of it at times until 1098; an antipope', '拉韦纳之吉贝尔，亨利四世所立以对抗格里高利七世；1084年3月于罗马即位，至1098年间时而据有'
    '全城或部分；对立教宗', src=SP)
add(PAP, RIV, POPE, 'Anacletus II', '安那克勒图二世', 1130, 1138, '14.2.1130–25.1.1138', '=', 'Pietro Pierleoni, elected by the majority of the cardinals and '
    'holding Rome with the support of the Romans and Roger II of Sicily while Innocent II was in exile; an antipope', '彼得罗·皮耶尔莱奥尼，多数枢机所选，得罗马人与西西里'
    '之罗杰二世支持据有罗马，英诺森二世则流亡在外；对立教宗', src=SP)
add(PAP, RIV, POPE, 'John XXIII', '若望二十三世', 1410, 1415, '25.5.1410–29.5.1415', '17.5.1410–29.5.1415', 'Baldassarre Cossa, the Pisan line, recognised by '
    'most of Italy and holding Rome 1411–1413; deposed at Constance; an antipope', '巴尔达萨雷·科萨，比萨一系，为意大利大部分所承认，1411—1413年据有罗马；于康斯坦茨被废；'
    '对立教宗', src=SP)
add(PAP, EFF, 'title.princeps_of_the_romans', 'Alberic II', '阿尔贝里克二世', 932, 954, '932–954', None, 'Alberic II of Spoleto, son of Marozia, overthrew his '
    'mother and Hugh of Italy and ruled Rome as princeps and senator of all the Romans, naming the popes from Leo VII to Agapetus II (enwiki "Alberic II '
    'of Spoleto")', '斯波莱托之阿尔贝里克二世，马罗齐娅之子，推翻其母与意大利之于格，以全体罗马人之元首暨元老统治罗马，任命良七世至阿加佩图斯二世诸教宗（英文维基'
    '“斯波莱托之阿尔贝里克二世”）', src=';'.join((W, LP)), cert=C, sp=X, ep=X)

# --- the Vatican City State: 9 legacy rows (enwiki "List of popes"; WorldStatesmen "Vatican City": the popes as sovereigns)
for rid, s, e, wiki, ws, xe, xz in [
        ('R020318', 1929, 1939, '6.2.1922–10.2.1939', '7.6.1929–10.2.1939', 'Pope from 1922; sovereign of the Vatican City State from 7 June 1929',
         '1922年起为教宗；1929年6月7日起为梵蒂冈城国君主'),
        ('R020319', 1939, 1958, '2.3.1939–9.10.1958', '=', '', ''),
        ('R020320', 1958, 1963, '28.10.1958–3.6.1963', '=', '', ''),
        ('R020321', 1963, 1978, '21.6.1963–6.8.1978', '=', '', ''),
        ('R020322', 1978, 1978, '26.8.1978–28.9.1978', '=', '', ''),
        ('R020323', 1978, 2005, '16.10.1978–2.4.2005', '=', '', ''),
        ('R020324', 2005, 2013, '19.4.2005–28.2.2013', '=', 'Resigned; Pope Emeritus to his death (31 December 2022)', '辞位；荣休教宗至其逝世（2022年12月31日）'),
        ('R020325', 2013, 2025, '13.3.2013–21.4.2025', '=', '', ''),
        ('R020326', 2025, '', '8.5.2025–present', '=', '', '')]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SV)

# --- the Italian Republic: 12 heads of state and 45 prime ministers (legacy) checked against enwiki and WorldStatesmen "Italy"
r = find(REP, 'Enrico De Nicola', 1946, HOS)
chk_id(r['ruler_id'], 1946, 1948, '1.7.1946–1.1.1948', '=', 'Elected by the Constituent Assembly (28 June 1946); De Gasperi exercised the functions from 13 June to 1 '
       'July 1946 (under a month)', '制宪会议选出（1946年6月28日）；1946年6月13日至7月1日由德加斯佩里代行（不足一月）', src=SR, title_id='title.provisional_head_of_state')
add(REP, HOS, PRES, 'Enrico De Nicola', '恩里科·德尼科拉', 1948, 1948, '1.1.1948–12.5.1948', '=', 'President under the constitution', '宪法下之总统', src=SR)
for name, s, e, wiki, ws, xe, xz in [
        ('Luigi Einaudi', 1948, 1955, '12.5.1948–11.5.1955', '=', '', ''),
        ('Giovanni Gronchi', 1955, 1962, '11.5.1955–11.5.1962', '=', '', ''),
        ('Antonio Segni', 1962, 1964, '11.5.1962–6.12.1964', '=', 'Incapacitated by a stroke (7 August 1964); resigned', '中风失能（1964年8月7日）；辞职'),
        ('Giuseppe Saragat', 1964, 1971, '29.12.1964–29.12.1971', '=', '', ''),
        ('Giovanni Leone', 1971, 1978, '29.12.1971–15.6.1978', '=', 'Resigned', '辞职'),
        ('Sandro Pertini', 1978, 1985, '9.7.1978–29.6.1985', '=', 'Resigned shortly before the end of his term', '任期届满前不久辞职'),
        ('Francesco Cossiga', 1985, 1992, '3.7.1985–28.4.1992', '29.6.1985–28.4.1992', 'Acting as President of the Senate from 29 June 1985; resigned',
         '1985年6月29日起以参议院议长身份代理；辞职'),
        ('Oscar Luigi Scalfaro', 1992, 1999, '28.5.1992–15.5.1999', '=', '', ''),
        ('Carlo Azeglio Ciampi', 1999, 2006, '18.5.1999–15.5.2006', '=', '', ''),
        ('Giorgio Napolitano', 2006, 2015, '15.5.2006–14.1.2015', '=', 'Re-elected (2013); resigned', '连任（2013年）；辞职'),
        ('Sergio Mattarella', 2015, '', '3.2.2015–present', '=', 'Re-elected (2022)', '连任（2022年）')]:
    r = find(REP, name, s, HOS)
    chk_id(r['ruler_id'], s, e, wiki, ws, xe, xz, src=SR)
add(REP, HOS, PRES, 'Cesare Merzagora', '切萨雷·梅尔扎戈拉', 1964, 1964, '10.8.1964–29.12.1964', '6.12.1964–29.12.1964', 'President of the Senate, acting for the '
    'incapacitated Segni from 10 August and after his resignation (enwiki "List of presidents of Italy", note b); WorldStatesmen lists only the weeks '
    'after the resignation', '参议院议长，8月10日起代行失能之塞尼职权，并于其辞职后代理（英文维基“意大利总统列表”注b）；WorldStatesmen仅列辞职后数周', src=SR,
    acting=T, cert=PR)
add(REP, HOS, PRES, 'Giovanni Spadolini', '乔瓦尼·斯帕多利尼', 1992, 1992, '28.4.1992–28.5.1992', '=', 'President of the Senate, acting after Cossiga\'s resignation '
    '(one month)', '参议院议长，科西加辞职后代理（一个月）', src=SR, acting=T)
PMS = [  # name, legacy start, s, e, enwiki, WorldStatesmen, note_en, note_zh
    ('Alcide De Gasperi', 1946, 1946, 1953, '10.12.1945–17.8.1953', '=', 'Prime minister since December 1945 under the monarchy; row from the republic (June 1946), '
     'eight cabinets (De Gasperi II–VIII in the republic)', '自1945年12月君主制下任总理；行自共和国（1946年6月）起，共和国时期之第二至第八届内阁'),
    ('Giuseppe Pella', 1953, 1953, 1954, '17.8.1953–19.1.1954', '=', '', ''),
    ('Amintore Fanfani', 1954, 1954, 1954, '19.1.1954–10.2.1954', '=', 'First time; defeated in the confidence vote', '第一次；未获信任投票'),
    ('Mario Scelba', 1954, 1954, 1955, '10.2.1954–6.7.1955', '=', '', ''),
    ('Antonio Segni', 1955, 1955, 1957, '6.7.1955–20.5.1957', '=', 'First time', '第一次'),
    ('Adone Zoli', 1957, 1957, 1958, '20.5.1957–2.7.1958', '=', '', ''),
    ('Amintore Fanfani', 1958, 1958, 1959, '2.7.1958–16.2.1959', '=', 'Second time', '第二次'),
    ('Antonio Segni', 1959, 1959, 1960, '16.2.1959–26.3.1960', '=', 'Second time', '第二次'),
    ('Fernando Tambroni', 1960, 1960, 1960, '26.3.1960–27.7.1960', '26.3.1960–26.7.1960', '', ''),
    ('Amintore Fanfani', 1960, 1960, 1963, '27.7.1960–22.6.1963', '26.7.1960–22.6.1963', 'Third time (Fanfani III–IV)', '第三次（范法尼第三、四届内阁）'),
    ('Giovanni Leone', 1963, 1963, 1963, '22.6.1963–5.12.1963', '=', 'First time', '第一次'),
    ('Aldo Moro', 1963, 1963, 1968, '5.12.1963–25.6.1968', '=', 'First time (Moro I–III), the organic centre-left', '第一次（莫罗第一至三届内阁），有机中左'),
    ('Giovanni Leone', 1968, 1968, 1968, '25.6.1968–13.12.1968', '25.6.1968–12.12.1968', 'Second time', '第二次'),
    ('Mariano Rumor', 1968, 1968, 1970, '13.12.1968–6.8.1970', '12.12.1968–6.8.1970', 'First time (Rumor I–III)', '第一次（鲁莫尔第一至三届内阁）'),
    ('Emilio Colombo', 1970, 1970, 1972, '6.8.1970–18.2.1972', '=', '', ''),
    ('Giulio Andreotti', 1972, 1972, 1973, '18.2.1972–8.7.1973', '=', 'First time (Andreotti I–II)', '第一次（安德烈奥蒂第一、二届内阁）'),
    ('Mariano Rumor', 1973, 1973, 1974, '8.7.1973–23.11.1974', '=', 'Second time (Rumor IV–V)', '第二次（鲁莫尔第四、五届内阁）'),
    ('Aldo Moro', 1974, 1974, 1976, '23.11.1974–30.7.1976', '23.11.1974–29.7.1976', 'Second time (Moro IV–V)', '第二次（莫罗第四、五届内阁）'),
    ('Giulio Andreotti', 1976, 1976, 1979, '30.7.1976–5.8.1979', '29.7.1976–4.8.1979', 'Second time (Andreotti III–V), national solidarity', '第二次（安德烈奥蒂第三至五届内阁），全国团结'),
    ('Francesco Cossiga', 1979, 1979, 1980, '5.8.1979–18.10.1980', '4.8.1979–18.10.1980', '', ''),
    ('Arnaldo Forlani', 1980, 1980, 1981, '18.10.1980–28.6.1981', '=', '', ''),
    ('Giovanni Spadolini', 1981, 1981, 1982, '28.6.1981–1.12.1982', '=', 'The first prime minister outside the Christian Democrats', '首位非天主教民主党籍总理'),
    ('Amintore Fanfani', 1982, 1982, 1983, '1.12.1982–4.8.1983', '=', 'Fourth time', '第四次'),
    ('Bettino Craxi', 1983, 1983, 1987, '4.8.1983–18.4.1987', '4.8.1983–17.4.1987', '', ''),
    ('Amintore Fanfani', 1987, 1987, 1987, '18.4.1987–29.7.1987', '=', 'Fifth time', '第五次'),
    ('Giovanni Goria', 1987, 1987, 1988, '29.7.1987–13.4.1988', '=', '', ''),
    ('Ciriaco De Mita', 1988, 1988, 1989, '13.4.1988–23.7.1989', '=', '', ''),
    ('Giulio Andreotti', 1989, 1989, 1992, '23.7.1989–28.6.1992', '=', 'Third time (Andreotti VI–VII)', '第三次（安德烈奥蒂第六、七届内阁）'),
    ('Giuliano Amato', 1992, 1992, 1993, '28.6.1992–28.4.1993', '28.6.1992–29.4.1993', 'First time', '第一次'),
    ('Carlo Azeglio Ciampi', 1993, 1993, 1994, '28.4.1993–11.5.1994', '29.4.1993–11.5.1994', 'The first non-parliamentarian prime minister', '首位非议员总理'),
    ('Silvio Berlusconi', 1994, 1994, 1995, '11.5.1994–17.1.1995', '=', 'First time', '第一次'),
    ('Lamberto Dini', 1995, 1995, 1996, '17.1.1995–18.5.1996', '=', '', ''),
    ('Romano Prodi', 1996, 1996, 1998, '18.5.1996–21.10.1998', '=', 'First time', '第一次'),
    ('Massimo D\'Alema', 1998, 1998, 2000, '21.10.1998–26.4.2000', '=', '', ''),
    ('Giuliano Amato', 2000, 2000, 2001, '26.4.2000–11.6.2001', '=', 'Second time', '第二次'),
    ('Silvio Berlusconi', 2001, 2001, 2006, '11.6.2001–17.5.2006', '=', 'Second time (Berlusconi II–III)', '第二次（贝卢斯科尼第二、三届内阁）'),
    ('Romano Prodi', 2006, 2006, 2008, '17.5.2006–8.5.2008', '=', 'Second time', '第二次'),
    ('Silvio Berlusconi', 2008, 2008, 2011, '8.5.2008–16.11.2011', '=', 'Third time', '第三次'),
    ('Mario Monti', 2011, 2011, 2013, '16.11.2011–28.4.2013', '=', '', ''),
    ('Enrico Letta', 2013, 2013, 2014, '28.4.2013–22.2.2014', '=', '', ''),
    ('Matteo Renzi', 2014, 2014, 2016, '22.2.2014–12.12.2016', '=', '', ''),
    ('Paolo Gentiloni', 2016, 2016, 2018, '12.12.2016–1.6.2018', '=', '', ''),
    ('Giuseppe Conte', 2018, 2018, 2021, '1.6.2018–13.2.2021', '=', 'Two cabinets (Conte I–II)', '两届内阁（孔特第一、二届）'),
    ('Mario Draghi', 2021, 2021, 2022, '13.2.2021–22.10.2022', '=', '', ''),
    ('Giorgia Meloni', 2022, 2022, '', '22.10.2022–present', '=', 'The first woman prime minister', '首位女总理')]
for name, old, s, e, wiki, ws, xe, xz in PMS:
    r = find(REP, name, old, HOG)
    chk_id(r['ruler_id'], s, e, wiki, ws, xe, xz, src=SR)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows; legacy undated rows replaced
ALL = (PAP, VAT, REP)
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
SRC = {PAP: SP, VAT: SV, REP: SR}
SPANS = {pid_: [(int(s['start']), int(s['end']) if s['end'] else '') for s in d.spans(pid_)] for pid_ in ALL}
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])

for a_, b_ in SPANS[PAP]:
    A(PAP, 'government_type', 'gov.theocracy', '', a_, b_, 'The pope as elected sovereign, governing through the Curia, cardinal legates and governors; the Fundamental Statute of '
      '1848 lasted under a year (suspended by the pope\'s flight in November 1848, revoked in 1849)' if a_ == 1814 else 'The pope as elected sovereign, governing through the '
      'Curia, cardinal legates and rectors of the provinces', '教宗为选举产生之君主，经教廷、枢机使节与总督施政；1848年《根本法》不足一年（1848年11月教宗出奔而中止，1849年废除）'
      if a_ == 1814 else '教宗为选举产生之君主，经教廷、枢机使节与各省长官施政')
    A(PAP, 'religion', 'rel.catholicism', 'official', a_, b_, 'Catholic Christianity, the religion of the state; the Jews of Rome and Ancona confined to ghettos from 1555',
      '天主教，国教；1555年起罗马与安科纳之犹太人居于隔都')
    A(PAP, 'language', 'lang.latin', 'official', a_, b_, 'Latin, the language of the Curia and of papal law', '拉丁语，教廷与教宗法令之语言')
    A(PAP, 'language', 'lang.italian', 'predominant', a_, b_, 'Central Italian dialects (Romanesco, Umbrian, Marchigiano), with Romagnol and Emilian in the Legations',
      '中部意大利诸方言（罗马方言、翁布里亚方言、马尔凯方言），诸使节区兼用罗马涅语与艾米利亚语', cert=PR)
    A(PAP, 'ethnic_group', 'eth.italian', 'predominant', a_, b_, 'Italians of Latium, Umbria, the Marche and the Romagna', '拉齐奥、翁布里亚、马尔凯与罗马涅之意大利人')
for s, e, val, nen, nzh in [(756, 1309, 'eth.italian', 'The Roman clergy and nobility; popes mostly from Rome and Latium, with German popes under the emperors', '罗马教士与贵族；'
                             '教宗多出自罗马与拉齐奥，帝国时期间有德意志籍教宗'),
                            (1309, 1378, 'eth.french', 'The Avignon popes and a largely French college of cardinals', '阿维尼翁诸教宗与以法国人为主之枢机团'),
                            (1378, 1798, 'eth.italian', 'Italian popes and curia (Adrian VI the only non-Italian after 1523)', '意大利籍教宗与教廷（1523年后仅哈德良六世非意大利籍）'),
                            (1800, 1809, 'eth.italian', 'Italian popes and curia', '意大利籍教宗与教廷'), (1814, 1870, 'eth.italian', 'Italian popes and curia', '意大利籍教宗与教廷')]:
    A(PAP, 'ethnic_group', val, 'ruling', s, e, nen, nzh)
for s, e, pl, nen, nzh in [(756, 1309, 'place.rome', 'Rome (the Lateran)', '罗马（拉特朗宫）'),
                           (1309, 1377, 'place.avignon', 'Avignon, in the papal Comtat Venaissin\'s neighbourhood, bought from Naples in 1348 (WorldStatesmen: 9 March 1309 – 17 January 1377)',
                            '阿维尼翁，邻教廷之孔塔韦奈桑，1348年购自那不勒斯（WorldStatesmen：1309年3月9日—1377年1月17日）'),
                           (1377, 1798, 'place.rome', 'Rome (the Vatican from 1377)', '罗马（1377年起梵蒂冈）'), (1800, 1809, 'place.rome', 'Rome (the Quirinal)', '罗马（奎里纳尔宫）'),
                           (1814, 1870, 'place.rome', 'Rome; the pope at Gaeta and Portici 1848–1850', '罗马；1848—1850年教宗驻加埃塔与波尔蒂奇')]:
    A(PAP, 'capital', pl, 'seat', s, e, nen, nzh)

A(VAT, 'government_type', 'gov.theocracy', '', 1929, '', 'The pope as elected sovereign with full legislative, executive and judicial power (Fundamental Laws of 1929, 2000, 2023), '
  'exercised through the Pontifical Commission and the Governorate', '教宗为选举产生之君主，握全部立法、行政与司法权（1929年、2000年、2023年《基本法》），经宗座委员会与总督府行使')
A(VAT, 'religion', 'rel.catholicism', 'official', 1929, '', 'Catholic Christianity', '天主教')
A(VAT, 'language', 'lang.italian', 'official', 1929, '', 'Italian, the language of the state\'s laws and administration', '意大利语，国家法律与行政之语言')
A(VAT, 'language', 'lang.latin', 'liturgical', 1929, '', 'Latin, the official language of the Holy See', '拉丁语，圣座之官方语言')
A(VAT, 'ethnic_group', 'eth.italian', 'major', 1929, '', 'Italians among a citizenry of clergy, Swiss Guards and lay staff from many nations (WorldStatesmen: Italian, Swiss, '
  'other)', '国民为来自多国之神职人员、瑞士近卫队与平信徒职员，其中意大利人居多（WorldStatesmen：意大利人、瑞士人及其他）', cert=PR)
A(VAT, 'capital', 'place.vatican_city', 'seat', 1929, '', 'Vatican City', '梵蒂冈城')

A(REP, 'government_type', 'gov.provisional', '', 1946, 1948, 'The Constituent Assembly, the provisional head of state and the governments of the anti-fascist parties under the '
  'provisional decrees of 1944 and 1946', '依1944年与1946年临时法令之制宪会议、临时国家元首与反法西斯诸党政府')
A(REP, 'government_type', 'gov.rep.parliamentary', '', 1948, '', 'The constitution of 1948: a president elected by parliament and a government responsible to both chambers',
  '1948年宪法：议会选举总统，政府对两院负责')
A(REP, 'religion', 'rel.catholicism', 'official', 1946, 1985, 'Catholic Christianity, the sole religion of the state under the Lateran Treaty (art. 1), confirmed by the '
  'constitution (art. 7), until the revised concordat (signed 1984, in force 3 June 1985)', '天主教，依《拉特朗条约》（第1条）为唯一国教，宪法（第7条）确认，至修订政教协定'
  '（1984年签订，1985年6月3日生效）')
A(REP, 'religion', 'rel.catholicism', 'majority', 1985, '', 'Catholic Christianity, no longer the state religion; most Italians remain Catholics', '天主教，不再为国教；'
  '多数意大利人仍为天主教徒', cert=PR)
A(REP, 'language', 'lang.italian', 'official', 1946, '', 'Italian; German, French and Slovene co-official in their regions', '意大利语；德语、法语与斯洛文尼亚语于其地区同为官方语言')
A(REP, 'ethnic_group', 'eth.italian', 'predominant', 1946, '', 'Italians', '意大利人')
A(REP, 'ethnic_group', 'eth.italian', 'ruling', 1946, '', 'Italian parties and governments', '意大利政党与政府')
A(REP, 'capital', 'place.rome', 'seat', 1946, '', 'Rome', '罗马')

# ------------------------------------------------------------------ 6. names, relations
for pid_, typ, en, zh, s, e, nen, nzh in [
        (PAP, 'official', 'State of the Church', '教会国', 756, 1798, 'Stato della Chiesa; Status Ecclesiasticus', '教会国（拉丁语Status Ecclesiasticus）'),
        (PAP, 'official', 'State of the Church', '教会国', 1800, 1809, 'Stato della Chiesa', '教会国'),
        (PAP, 'official', 'State of the Church', '教会国', 1814, 1870, 'Stato della Chiesa; Stati della Santa Chiesa in the Statute of 1848', '教会国；1848年《根本法》称圣教会诸国'),
        (VAT, 'official', 'State of the Vatican City', '梵蒂冈城国', 1929, '', 'Stato della Città del Vaticano', '梵蒂冈城国'),
        (REP, 'official', 'Italian Republic', '意大利共和国', 1946, '', 'Repubblica Italiana', '意大利共和国'),
        (REP, 'historiographic', 'First Republic', '第一共和国', 1948, 1994, 'The party system of 1948–1994', '1948—1994年之政党体制'),
        (REP, 'historiographic', 'Second Republic', '第二共和国', 1994, '', 'The bipolar party system from 1994', '1994年起之两极政党体制')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)
old_alt = [r for r in d.t['polity_names'] if r['polity_id'] == PAP and r['name_en'] == 'State of the Church' and r['name_type'] == 'alternative']
assert len(old_alt) == 1
d.t['polity_names'].remove(old_alt[0]); d._touch('polity_names')
d._note('delete_row', PAP, 'polity_names: alternative "State of the Church" (undated) replaced by the dated official name', W)

for args, kw in [((PAP, BYZ, 'vassal_of'), dict(start='756', end='781', certainty=PR, source=SP, note_en='Nominal: the popes dated their acts by the emperors\' years until '
                                                 'Adrian I (781); no Byzantine authority in practice', note_zh='名义：至哈德良一世（781年）教宗以皇帝年号纪年；拜占庭无实际权力')),
                 ((PAP, FRK, 'vassal_of'), dict(start='800', end='843', certainty=PR, source=SP, note_en='Imperial protection: the emperor\'s missi in Rome and the papal oath '
                                                 'of the Constitutio Romana (824) (D1 a)', note_zh='帝国保护：罗马之皇帝钦差与《罗马宪章》之教宗誓言（824年）（D1 a）')),
                 ((PAP, MFR, 'vassal_of'), dict(start='843', end='855', certainty=PR, source=SP, note_en='Lothair I as emperor', note_zh='洛泰尔一世为皇帝')),
                 ((PAP, IT9, 'vassal_of'), dict(start='855', end='875', certainty=PR, source=SP, note_en='Louis II as emperor, to his death (875)', note_zh='路易二世为皇帝，至其卒（875年）')),
                 ((PAP, HRE, 'vassal_of'), dict(start='962', end='1059', certainty=PR, source=SP, note_en='The Privilegium Ottonianum: the emperor\'s consent before a pope\'s '
                                                 'consecration, until the election decree of 1059 (D1 a)', note_zh='《奥托特许状》：教宗祝圣前须皇帝同意，至1059年选举敕令（D1 a）'))]:
    d.add_relation(*args, **kw)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def M(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    pe = '' if pm != 'estimate' else '; rough estimate'
    pz = '' if pm != 'estimate' else '；粗略估计'
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{pe}).',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{pz}）。')
def GA(a, ay, name, yrs_, en_x='', zh_x=''):
    return (a, ay, 'gis', CLIO, PR, f'Cliopatria "{name}" {yrs_}' + (f'; {en_x}' if en_x else ''), f'Cliopatria“{name}”{yrs_}年' + (f'；{zh_x}' if zh_x else ''))
def PA(a, ay, en, zh, src=W, cert=C):
    return (a, ay, 'published', src, cert, en, zh)
def DA(a, ay):
    return (a, ay, 'derived', ';'.join((W, LI)), PR, 'enwiki "Italy": 302,068 km², less Trieste\'s Zone A (about 222 km²) under the Allied Military Government until the London '
            'Memorandum of 1954; the frontier of the Peace Treaty of 1947', '英文维基“意大利”：302,068平方公里，减去1954年伦敦备忘录前由盟军军政府治理之的里雅斯特A区（约222平方公里）；'
            '1947年和约之边界')
def EP(p, py, en, zh, cert=DI, src=W):
    return (p, py, 'estimate', src, cert, en, zh)
def CP(p, py, en, zh, src=W, m='census'):
    return (p, py, m, src, PR, en, zh)
def MM(a, p):
    return M(a[0], a[1], a[2], a[3], a[4], a[5], a[6], p[0], p[1], p[2], p[3], p[4], p[5], p[6])
PS = 'Papal States'
MEAS = {
  PAP: [MM(GA(20.23, 785, PS, '783–787'), EP(0.8, 785, 'the Duchy of Rome, the Exarchate and the Pentapolis', '罗马公国、总督区与五城区')),
        MM(GA(15.87, 860, PS, '850–879'), EP(0.7, 860, 'Latium and the nearer provinces', '拉齐奥及邻近诸省')),
        MM(GA(15.97, 945, PS, '936–960'), EP(0.75, 945, 'Latium and the nearer provinces', '拉齐奥及邻近诸省')),
        MM(GA(15.87, 1000, PS, '990–1033'), EP(0.8, 1000, 'Latium and the nearer provinces', '拉齐奥及邻近诸省')),
        MM(GA(15.95, 1050, PS, '1046–1055'), EP(0.85, 1050, 'Latium and the nearer provinces', '拉齐奥及邻近诸省')),
        MM(GA(16.11, 1100, PS, '1085–1146'), EP(0.9, 1100, 'Latium, Sabina and the Campagna', '拉齐奥、萨宾与坎帕尼亚')),
        MM(GA(16.04, 1160, PS, '1147–1201'), EP(1.0, 1160, 'Latium, Sabina and the Campagna', '拉齐奥、萨宾与坎帕尼亚')),
        MM(GA(39.5, 1290, PS, '1285–1313', 'with the Duchy of Spoleto, the March of Ancona and the Romagna (from 1278)', '含斯波莱托公国、安科纳边区与罗马涅（1278年起）'),
           EP(2.0, 1290, 'the papal provinces before the Black Death', '黑死病前之教宗诸省')),
        MM(GA(39.5, 1360, PS, '1314–1462', 'the lands claimed, much held by rebel signori until Albornoz', '所主张之领地，阿尔沃诺斯前多为叛离领主所据'),
           EP(1.5, 1360, 'after the Black Death', '黑死病之后')),
        MM(GA(39.5, 1400, PS, '1314–1462'), EP(1.4, 1400, 'about 1400', '约1400年')),
        MM(GA(39.45, 1470, PS, '1463–1486'), EP(1.6, 1470, 'about 1470', '约1470年')),
        MM(GA(40.67, 1510, PS, '1507–1528'), EP(1.8, 1510, 'about 1510', '约1510年')),
        MM(GA(41.74, 1620, PS, '1600–1652', 'with Ferrara (1598) and Urbino (1631)', '含费拉拉（1598年）与乌尔比诺（1631年）'), EP(1.9, 1620, 'about 1620', '约1620年')),
        MM(GA(41.74, 1782, PS, '1748–1796'), CP(2.19, 1782, 'WorldStatesmen: 2,185,000 in 1782', 'WorldStatesmen：1782年218.5万', src=WC, m='published')),
        MM(GA(29.94, 1804, PS, '1803–1805', 'without the Legations, ceded at Tolentino (1797)', '不含托伦蒂诺条约（1797年）所割之诸使节区'),
           EP(1.9, 1804, 'without the Legations', '不含诸使节区')),
        MM(GA(39.32, 1830, PS, '1815–1847'), EP(2.7, 1830, 'about 1830', '约1830年')),
        MM(GA(39.32, 1853, PS, '1849–1858'), CP(3.12, 1853, 'the census of 1853: 3,124,668 (enwiki); WorldStatesmen: 3,126,000 in 1857', '1853年户口统计：3,124,668（英文维基）；WorldStatesmen：1857年312.6万', src=';'.join((W, WC)))),
        MM(GA(14.07, 1865, PS, '1861–1869', 'Rome and Latium', '罗马与拉齐奥'), EP(0.7, 1865, 'Rome and Latium', '罗马与拉齐奥'))],
  VAT: [MM(PA(0.44, 1930, 'De Agostini atlas of 1930: 44 hectares, corrected to 49 in 1945–1946 (enwiki "Vatican City", note)', '1930年德阿戈斯蒂尼地图集：44公顷，1945—1946年版更正为49公顷'
              '（英文维基“梵蒂冈城”注）', cert=PR), EP(0.001, 1930, 'about 1,000', '约1000人')),
        MM(PA(0.49, 1960, 'enwiki "Vatican City": 0.49 km²', '英文维基“梵蒂冈城”：0.49平方公里', cert=PR), EP(0.001, 1960, 'about 1,000', '约1000人')),
        MM(PA(0.49, 1990, 'enwiki "Vatican City": 0.49 km²', '英文维基“梵蒂冈城”：0.49平方公里', cert=PR), EP(0.0009, 1990, 'about 900', '约900人')),
        MM(PA(0.49, 2024, 'enwiki "Vatican City": 0.49 km²', '英文维基“梵蒂冈城”：0.49平方公里', cert=PR),
           CP(0.000882, 2024, 'the Vatican City State: 882 at the end of 2024 (WorldStatesmen, enwiki)', '梵蒂冈城国：2024年底882人（WorldStatesmen、英文维基）', src=WV, m='published'))],
  REP: [MM(DA(301.85, 1947), EP(45.5, 1946, 'about 1946', '约1946年', cert=PR)),
        MM(DA(301.85, 1951), CP(47.52, 1951, 'the census of 1951', '1951年人口普查')),
        MM(PA(302.07, 1971, 'enwiki "Italy": 302,068 km²', '英文维基“意大利”：302,068平方公里', src=';'.join((W, LI))), CP(54.14, 1971, 'the census of 1971', '1971年人口普查')),
        MM(PA(302.07, 1981, 'enwiki "Italy": 302,068 km²', '英文维基“意大利”：302,068平方公里', src=';'.join((W, LI))), CP(56.56, 1981, 'the census of 1981', '1981年人口普查')),
        MM(PA(302.07, 1993, 'enwiki "Italy": 302,068 km²', '英文维基“意大利”：302,068平方公里', src=';'.join((W, LI))), EP(56.8, 1993, 'ISTAT estimate for 1993', '1993年意大利统计局估计', cert=PR)),
        MM(PA(302.07, 2001, 'enwiki "Italy": 302,068 km²', '英文维基“意大利”：302,068平方公里', src=';'.join((W, LI))), CP(57.0, 2001, 'the census of 2001', '2001年人口普查')),
        MM(PA(302.07, 2021, 'enwiki "Italy": 302,068 km²', '英文维基“意大利”：302,068平方公里', src=';'.join((W, LI))), CP(59.03, 2021, 'the permanent census of 2021', '2021年常设人口普查'))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end']) if x['end'] else 2026) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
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

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Donation of Pepin', '丕平献土', 'evt.treaty', 756, 756, [(PAP, 'party', ST_), (FRK, 'party', '')],
     'After his second campaign against Aistulf, Pepin the Short gave Stephen II the Exarchate and the Pentapolis taken from the Lombards (756; promised at Quierzy, 754).',
     '矮子丕平第二次征伐艾斯图尔夫后，将得自伦巴第人之总督区与五城区授予斯德望二世（756年；754年于基耶尔济允诺）。', dict(wikidata='Q973573', source=SP)),
    ('Constitutio Romana', '罗马宪章', 'evt.treaty', 824, 824, [(PAP, 'party', ''), (FRK, 'party', '')],
     'Lothair I and Eugene II placed imperial missi in Rome and required the pope-elect\'s oath to the emperor before consecration (11 November 824).',
     '洛泰尔一世与尤金二世约定于罗马设皇帝钦差，教宗当选人祝圣前须向皇帝宣誓（824年11月11日）。', dict(wikidata='Q258782', source=SP)),
    ('Muslim raid on Rome', '穆斯林袭击罗马', 'evt.invasion', 846, 846, [(PAP, 'affected', '')],
     'Arab raiders sacked St Peter\'s and St Paul\'s outside the walls (August 846); Leo IV then built the Leonine Wall.', '阿拉伯袭掠者洗劫城外之圣彼得与圣保禄大殿（846年8月）；良四世随后筑利奥城墙。',
     dict(wikidata='Q979633', source=SP)),
    ('Alberic II\'s seizure of Rome', '阿尔贝里克二世夺取罗马', 'evt.coup', 932, 932, [(PAP, 'party', PH_)],
     'Alberic II roused the Romans against his mother Marozia and her husband Hugh of Italy and ruled Rome as princeps until 954.', '阿尔贝里克二世鼓动罗马人反抗其母马罗齐娅及其夫意大利之于格，'
     '以元首身份统治罗马至954年。', dict(source=';'.join((W, LP)))),
    ('Council of Sutri', '苏特里会议', 'evt.religious', 1046, 1046, [(PAP, 'party', PH_), (HRE, 'party', '')],
     'Henry III\'s synod deposed Sylvester III and Gregory VI and, at Rome, Benedict IX, and the emperor had Clement II elected (December 1046; D1 a).',
     '亨利三世之会议废黜西尔维斯特三世与格里高利六世，并于罗马废本笃九世，皇帝使克莱门特二世当选（1046年12月；D1 a）。', dict(wikidata='Q259431', source=SP)),
    ('Papal election decree of 1059', '1059年教宗选举敕令', 'evt.reform', 1059, 1059, [(PAP, 'party', PH_)],
     'Nicholas II\'s bull In nomine Domini gave the election of the pope to the cardinal bishops, leaving the emperor only an undefined honour (April 1059).',
     '尼古拉二世之诏书《以天主之名》将教宗选举权交予枢机主教，皇帝仅保留未明定之荣誉（1059年4月）。', dict(wikidata='Q514121', source=SP)),
    ('Sack of Rome (1084)', '罗马之劫（1084年）', 'evt.siege', 1084, 1084, [(PAP, 'affected', '')],
     'Robert Guiscard\'s Normans relieved Gregory VII in Castel Sant\'Angelo and sacked the city (May 1084); Gregory left with them for Salerno.',
     '罗贝尔·吉斯卡尔之诺曼人为圣天使堡中之格里高利七世解围并洗劫罗马城（1084年5月）；格里高利随之赴萨莱诺。', dict(wikidata='Q2259892', source=SP)),
    ('Commune of Rome', '罗马公社', 'evt.revolt', 1143, 1144, [(PAP, 'affected', '')],
     'The Romans revived the Senate on the Capitol against the pope (1143–1144); the Commune ruled the city until its settlement with Clement III (1188).',
     '罗马人于卡比托利欧恢复元老院以对抗教宗（1143—1144年）；公社治理该城，至与克莱门特三世和解（1188年）。', dict(wikidata='Q5154037', source=SP)),
    ('Innocent III\'s recuperations', '英诺森三世之收复', 'evt.annexation', 1198, 1201, [(PAP, 'party', PH_)],
     'Innocent III took back the Duchy of Spoleto and the March of Ancona from the imperial officials after Henry VI\'s death (1198–1201).',
     '亨利六世卒后英诺森三世自帝国官员手中收回斯波莱托公国与安科纳边区（1198—1201年）。', dict(source=SP)),
    ('Avignon Papacy', '阿维尼翁教廷', 'evt.religious', 1309, 1377, [(PAP, 'party', PH_)],
     'Seven popes resided at Avignon (WorldStatesmen: 9 March 1309 – 17 January 1377) while legates governed the papal lands.', '七位教宗驻阿维尼翁（WorldStatesmen：1309年3月9日—'
     '1377年1月17日），教宗领地由使节治理。', dict(wikidata='Q202558', source=SP)),
    ('Constitutiones Aegidianae', '埃吉迪奥宪章', 'evt.reform', 1357, 1357, [(PAP, 'party', '')],
     'Cardinal Albornoz, reconquering the papal lands (1353–1367), issued the constitutions that governed them until 1816 (Fano, 1357).',
     '枢机阿尔沃诺斯收复教宗领地（1353—1367年）期间颁布治理其地至1816年之宪章（法诺，1357年）。', dict(wikidata='Q2995253', source=SP)),
    ('Council of Constance', '康斯坦茨会议', 'evt.congress', 1414, 1418, [(PAP, 'party', PH_), (HRE, 'party', '')],
     'The council ended the Western Schism: John XXIII deposed, Gregory XII resigned, Benedict XIII deposed, and Martin V elected (11 November 1417).',
     '大公会议结束西方教会大分裂：废若望二十三世，格里高利十二世辞位，废本笃十三世，选出马丁五世（1417年11月11日）。', dict(wikidata='Q154001', source=SP)),
    ('Sack of Rome (1527)', '罗马之劫（1527年）', 'evt.siege', 1527, 1527, [(PAP, 'affected', PH_), (HRE, 'party', '')],
     'Mutinous troops of Charles V stormed and sacked Rome (6 May 1527); Clement VII was held in Castel Sant\'Angelo until December.', '查理五世之哗变军队攻陷并洗劫罗马（1527年5月6日）；'
     '克莱门特七世被困圣天使堡至12月。', dict(wikidata='Q465627', source=SP)),
    ('Council of Trent', '特伦托会议', 'evt.religious', 1545, 1563, [(PAP, 'party', '')],
     'The council summoned by Paul III defined Catholic doctrine against the Reformation and the reform of the Church (1545–1563).', '保罗三世召集之大公会议针对宗教改革界定天主教教义并改革教会'
     '（1545—1563年）。', dict(wikidata='Q172991', source=SP)),
    ('Roman Republic (1798–1799)', '罗马共和国（1798—1799年）', 'evt.revolution', 1798, 1799, [(PAP, 'affected', EN_), (FREP, 'party', '')],
     'After Berthier occupied Rome (10 February 1798) a republic was proclaimed (15 February) and Pius VI deported; it fell to the Neapolitans (September 1799).',
     '贝尔蒂埃占领罗马（1798年2月10日）后宣告成立共和国（2月15日），庇护六世被押解出境；1799年9月为那不勒斯人所灭。', dict(wikidata='Q175881', source=SP)),
    ('Papal conclave of 1799–1800', '1799—1800年教宗选举秘密会议', 'evt.succession', 1799, 1800, [(PAP, 'party', ST_)],
     'The cardinals met at Venice under Austrian protection and elected Pius VII (14 March 1800), who regained Rome in July 1800.', '枢机团于奥地利保护下之威尼斯集会，选出庇护七世'
     '（1800年3月14日），其于1800年7月收回罗马。', dict(wikidata='Q2313661', source=SP)),
    ('Concordat of 1801', '1801年政教协定', 'evt.treaty', 1801, 1801, [(PAP, 'party', ''), (FREP, 'party', '')],
     'Pius VII and Bonaparte restored the Catholic Church in France (15 July 1801).', '庇护七世与波拿巴恢复天主教会在法国之地位（1801年7月15日）。', dict(wikidata='Q1428015', source=SP)),
    ('French annexation of the Papal States', '法国吞并教宗国', 'evt.annexation', 1809, 1809, [(PAP, 'affected', EN_), (FEMP, 'party', '')],
     'Napoleon\'s decree of Schönbrunn (17 May 1809) annexed Rome and Latium to France, proclaimed in Rome on 10 June; Pius VII was arrested on 6 July 1809.',
     '拿破仑之美泉宫敕令（1809年5月17日）将罗马与拉齐奥并入法国，6月10日于罗马宣布；庇护七世于1809年7月6日被捕。', dict(source=SP)),
    ('Fundamental Statute of the Papal States', '教宗国根本法', 'evt.constitution', 1848, 1848, [(PAP, 'party', PH_)],
     'Pius IX granted the Fundamental Statute for the Temporal Government of the States of the Church with two elected councils (14 March 1848); it lapsed '
     'with his flight (November 1848).', '庇护九世颁布《教会国世俗政府根本法》，设两院（1848年3月14日）；随其出奔而失效（1848年11月）。', dict(source=SP)),
    ('Roman Republic (1849)', '罗马共和国（1849年）', 'evt.revolution', 1849, 1849, [(PAP, 'affected', ''), (FR2, 'party', '')],
     'The Constituent Assembly proclaimed a republic (9 February 1849) under the triumvirate of Mazzini; French troops took Rome after a siege (3–4 July 1849).',
     '制宪议会宣告共和国（1849年2月9日），由马志尼等三执政领导；法军围城后取罗马（1849年7月3—4日）。', dict(wikidata='Q1072140', source=SP)),
    ('Battle of Castelfidardo', '卡斯泰尔菲达尔多之战', 'evt.battle', 1860, 1860, [(PAP, 'affected', PH_), (ITA, 'party', '')],
     'The Sardinian army defeated the papal army of Lamoricière (18 September 1860); the Marche and Umbria were annexed after plebiscites.', '撒丁军击败拉莫里西埃率领之教廷军（1860年9月18日）；'
     '公投后并吞马尔凯与翁布里亚。', dict(wikidata='Q1887932', source=SP)),
    ('Battle of Mentana', '门塔纳之战', 'evt.battle', 1867, 1867, [(PAP, 'party', ''), (FR2E, 'party', '')],
     'Papal and French troops defeated Garibaldi\'s volunteers marching on Rome (3 November 1867).', '教廷与法国军队击败向罗马进军之加里波第志愿军（1867年11月3日）。',
     dict(wikidata='Q2530200', source=SP)),
    ('First Vatican Council', '第一次梵蒂冈大公会议', 'evt.religious', 1869, 1870, [(PAP, 'party', '')],
     'The council defined papal infallibility (18 July 1870) and was suspended after the capture of Rome.', '大公会议界定教宗无误论（1870年7月18日），攻占罗马后休会。',
     dict(wikidata='Q190857', source=SP)),
    ('Papal conclave of 1958', '1958年教宗选举秘密会议', 'evt.succession', 1958, 1958, [(VAT, 'party', PH_)], 'The cardinals elected John XXIII (28 October 1958).',
     '枢机团选出若望二十三世（1958年10月28日）。', dict(wikidata='Q520640', source=SV)),
    ('Second Vatican Council', '第二次梵蒂冈大公会议', 'evt.religious', 1962, 1965, [(VAT, 'party', '')],
     'The council opened by John XXIII and closed by Paul VI reformed the liturgy and the Church\'s relations with the modern world (1962–1965).',
     '若望二十三世召开、保禄六世闭幕之大公会议改革礼仪及教会与现代世界之关系（1962—1965年）。', dict(wikidata='Q169789', source=SV)),
    ('Papal conclave of October 1978', '1978年10月教宗选举秘密会议', 'evt.succession', 1978, 1978, [(VAT, 'party', PH_)],
     'The cardinals elected Karol Wojtyła, John Paul II, the first non-Italian pope since 1523 (16 October 1978).', '枢机团选出卡罗尔·沃伊蒂瓦即若望·保禄二世，1523年后首位非意大利籍教宗'
     '（1978年10月16日）。', dict(wikidata='Q1421431', source=SV)),
    ('Fundamental Law of Vatican City State (2000)', '梵蒂冈城国基本法（2000年）', 'evt.constitution', 2000, 2001, [(VAT, 'party', '')],
     'John Paul II\'s new Fundamental Law (26 November 2000, in force 22 February 2001) replaced that of 1929.', '若望·保禄二世之新《基本法》（2000年11月26日颁布，2001年2月22日生效）'
     '取代1929年者。', dict(wikidata='Q441709', source=SV)),
    ('Papal conclave of 2005', '2005年教宗选举秘密会议', 'evt.succession', 2005, 2005, [(VAT, 'party', PH_)], 'The cardinals elected Benedict XVI (19 April 2005).',
     '枢机团选出本笃十六世（2005年4月19日）。', dict(wikidata='Q666536', source=SV)),
    ('Resignation of Pope Benedict XVI', '教宗本笃十六世辞职', 'evt.succession', 2013, 2013, [(VAT, 'party', '')],
     'Benedict XVI resigned (28 February 2013), the first pope to do so since 1415; Francis was elected on 13 March 2013.', '本笃十六世辞位（2013年2月28日），为1415年后首位辞位之教宗；'
     '方济各于2013年3月13日当选。', dict(wikidata='Q4451428', source=SV)),
    ('Papal conclave of 2025', '2025年教宗选举秘密会议', 'evt.succession', 2025, 2025, [(VAT, 'party', '')], 'The cardinals elected Leo XIV, the first pope from the United States '
     '(8 May 2025).', '枢机团选出首位美国籍教宗良十四世（2025年5月8日）。', dict(wikidata='Q133999044', source=SV)),
    ('Constitution of Italy', '意大利宪法', 'evt.constitution', 1948, 1948, [(REP, 'party', PH_)],
     'The constitution adopted by the Constituent Assembly (22 December 1947) took effect on 1 January 1948.', '制宪会议通过之宪法（1947年12月22日）于1948年1月1日生效。',
     dict(wikidata='Q719967', source=SR)),
    ('1948 Italian general election', '1948年意大利大选', 'evt.election', 1948, 1948, [(REP, 'party', '')],
     'The Christian Democrats won 48.5% against the Popular Front (18 April 1948).', '天主教民主党以48.5%击败人民阵线（1948年4月18日）。', dict(wikidata='Q632933', source=SR)),
    ('First Moro government', '莫罗第一届政府', 'evt.succession', 1963, 1963, [(REP, 'party', PH_)],
     'Aldo Moro formed the first organic centre-left government with the Socialists in the cabinet (5 December 1963).', '阿尔多·莫罗组成社会党入阁之首届有机中左政府（1963年12月5日）。',
     dict(wikidata='Q3112298', source=SR)),
    ('Years of Lead (Italy)', '铅色年代（意大利）', 'evt.revolt', 1969, 1988, [(REP, 'affected', '')],
     'Two decades of neo-fascist and far-left terrorism, from Piazza Fontana (1969) to the last killings of the Red Brigades (1988).', '自丰塔纳广场爆炸（1969年）至红色旅最后之谋杀（1988年），'
     '新法西斯与极左恐怖活动之二十年。', dict(wikidata='Q4850939', source=SR)),
    ('1976 Italian general election', '1976年意大利大选', 'evt.election', 1976, 1976, [(REP, 'party', PH_)],
     'The Communists reached 34.4% and the Christian Democrats governed with their abstention, the national solidarity (20–21 June 1976).', '共产党得票34.4%，天主教民主党在其弃权支持下执政，'
     '即全国团结（1976年6月20—21日）。', dict(wikidata='Q1791557', source=SR)),
    ('Kidnapping and murder of Aldo Moro', '阿尔多·莫罗绑架案', 'evt.assassination', 1978, 1978, [(REP, 'affected', '')],
     'The Red Brigades kidnapped Aldo Moro (16 March 1978) and killed him (9 May 1978).', '红色旅绑架阿尔多·莫罗（1978年3月16日）并杀害之（1978年5月9日）。',
     dict(wikidata='Q1634609', source=SR)),
    ('Mani pulite', '净手运动', 'evt.reform', 1992, 1994, [(REP, 'affected', PH_)],
     'The Milan investigations into political corruption (Tangentopoli) destroyed the governing parties (1992–1994).', '米兰对政治腐败（“贿赂之都”）之调查摧毁执政诸党（1992—1994年）。',
     dict(wikidata='Q921474', source=SR)),
    ('1994 Italian general election', '1994年意大利大选', 'evt.election', 1994, 1994, [(REP, 'party', PH_)],
     'Berlusconi\'s new Forza Italia and its allies won the first election under the mixed electoral law (27–28 March 1994).', '贝卢斯科尼新建之意大利力量党及其盟友赢得混合选举制下首次大选'
     '（1994年3月27—28日）。', dict(wikidata='Q520749', source=SR)),
    ('Monti government', '蒙蒂政府', 'evt.economic_crisis', 2011, 2011, [(REP, 'party', PH_)],
     'Under the pressure of the sovereign-debt crisis Berlusconi resigned and Mario Monti formed a technocratic government (16 November 2011).', '主权债务危机压力下贝卢斯科尼辞职，马里奥·蒙蒂'
     '组成技术官僚政府（2011年11月16日）。', dict(wikidata='Q715614', source=SR)),
    ('COVID-19 pandemic in Italy', '意大利新冠疫情', 'evt.epidemic', 2020, 2022, [(REP, 'affected', '')],
     'Italy was the first European country struck hard by the pandemic and the first to impose a national lockdown (9 March 2020).', '意大利为首个遭疫情重创之欧洲国家，并首先实施全国封锁'
     '（2020年3月9日）。', dict(wikidata='Q84104992', source=SR)),
    ('2022 Italian general election', '2022年意大利大选', 'evt.election', 2022, 2022, [(REP, 'party', '')],
     'The right-wing coalition led by Brothers of Italy won a majority (25 September 2022).', '意大利兄弟党领导之右翼联盟赢得多数（2022年9月25日）。', dict(wikidata='Q50379923', source=SR)),
    ('Treaty of Rapallo (1920)', '拉帕洛条约（1920年）', 'evt.treaty', 1920, 1920, [(ITA, 'party', ''), (YUG, 'party', '')],
     'Italy and the Kingdom of Serbs, Croats and Slovenes fixed their frontier and recognised the independent State of Fiume (12 November 1920; X1156).',
     '意大利与塞尔维亚人、克罗地亚人和斯洛文尼亚人王国划定边界并承认独立之阜姆国（1920年11月12日；X1156）。', dict(wikidata='Q871407', source=SF)),
    ('Treaty of Rome (1924)', '罗马条约（1924年）', 'evt.treaty', 1924, 1924, [(ITA, 'party', ''), (YUG, 'party', '')],
     'Italy annexed Fiume and Yugoslavia Sušak (signed 27 January, in force 22 February 1924).', '意大利吞并阜姆，南斯拉夫取苏沙克（1月27日签订，1924年2月22日生效）。',
     dict(wikidata='Q1262485', source=SF))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop('source', W), **kw))
LINKS = [('E04344', PAP, 'party', PH_, 'Leo III crowned Charlemagne emperor', '良三世为查理曼加冕'),
         ('E04793', PAP, 'affected', '', 'Charlemagne\'s conquest confirmed the donation (774)', '查理曼之征服确认献土（774年）'),
         ('E04833', PAP, 'party', '', 'Leo IV\'s fleet of the southern cities defeated the Saracens', '良四世与南方诸城舰队击败撒拉森人'),
         ('E04111', PAP, 'party', PH_, 'John XII crowned Otto I; the Privilegium Ottonianum', '若望十二世为奥托一世加冕；《奥托特许状》'),
         ('E04770', PAP, 'party', '', 'Leo IX\'s legates excommunicated the patriarch', '良九世之使节绝罚宗主教'),
         ('E05214', PAP, 'party', '', 'Gregory VII absolved Henry IV at Canossa', '格里高利七世于卡诺莎赦免亨利四世'),
         ('E04115', PAP, 'party', PH_, 'Calixtus II and Henry V ended the Investiture Controversy', '卡利克斯图斯二世与亨利五世结束叙任权斗争'),
         ('E05038', PAP, 'party', '', 'Frederick I recognised Alexander III and the papal rights over Rome', '腓特烈一世承认亚历山大三世及教廷对罗马之权利'),
         ('E05554', PAP, 'affected', '', 'The plague in the papal lands and at Avignon', '教宗领地与阿维尼翁之瘟疫'),
         ('E05555', PAP, 'party', PH_, 'The double election of Urban VI and Clement VII', '乌尔班六世与克莱门特七世之双重选举'),
         ('E05561', PAP, 'affected', PH_, 'Charles VIII passed through Rome (December 1494 – January 1495)', '查理八世经过罗马（1494年12月—1495年1月）'),
         ('E05146', PAP, 'party', '', 'Clement VII crowned Charles V at Bologna', '克莱门特七世于博洛尼亚为查理五世加冕'),
         ('E04049', PAP, 'affected', PH_, 'Innocent X\'s protest (Zelo domus Dei) against the peace', '依诺森十世反对和约之抗议（《圣殿之热忱》）'),
         ('E04225', PAP, 'party', ST_, 'The Legations returned to the pope (1815)', '诸使节区归还教宗（1815年）'),
         ('E05610', PAP, 'affected', '', 'The Romagna rose and joined Sardinia (1859–1860)', '罗马涅起事并归附撒丁（1859—1860年）'),
         ('E05631', PAP, 'affected', EN_, 'The end of the Papal States', '教宗国之终'),
         ('E05639', VAT, 'party', ST_, 'The Vatican City State created (in force 7 June 1929)', '设立梵蒂冈城国（1929年6月7日生效）'),
         ('E04070', REP, 'party', '', 'A founding member', '创始成员国'),
         ('E04586', REP, 'party', '', 'A founding member of the European Economic Community', '欧洲经济共同体创始成员国'),
         ('E04626', REP, 'party', '', 'A signatory of the treaty on European Union', '欧洲联盟条约签字国')]
for eid, pid_, role, mk, nen, nzh in LINKS:
    d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=W)

# ------------------------------------------------------------------ 9. flags (§7c, strict; notes/scripts/s277_flag_check.py)
for pid_, s, e, file_, en, zh, evid, cert, src, nen, nzh in [
        (PAP, 1825, 1870, 'Flag of the Papal States (1825-1870).svg', 'Yellow and white flag of the Papal States', '教宗国黄白旗', 'official', C, SP,
         'The yellow and white merchant flag with the tiara and keys that replaced the white merchant flag (17 September 1825) and served as the state flag on '
         'land (enwiki "Flag of Vatican City", "Papal States" infobox).', '饰三重冕与钥匙之黄白商船旗，取代白色商船旗（1825年9月17日），亦为陆上国旗（英文维基“梵蒂冈国旗”、'
         '“教宗国”信息框）。'),
        (VAT, 1929, 2023, 'Flag of the Vatican City - 2001 version.svg', 'Flag of the Vatican City State', '梵蒂冈城国国旗', 'official', C, SV,
         'The yellow and white bicolour with the tiara and keys, adopted with the state (7 June 1929; Fundamental Law of 1929, art. 19, and of 2000) (enwiki '
         '"Flag of Vatican City"; WorldStatesmen).', '饰三重冕与钥匙之黄白双色旗，随国家采用（1929年6月7日；1929年《基本法》第19条及2000年《基本法》）（英文维基“梵蒂冈国旗”；'
         'WorldStatesmen）。'),
        (VAT, 2023, '', 'Flag of Vatican City State - 2023 version.svg', 'Flag of the Vatican City State', '梵蒂冈城国国旗', 'official', C, SV,
         'The same design as redrawn in Annex A of the Fundamental Law of 2023 (art. 23) (enwiki "Flag of Vatican City", "Vatican City" infobox).',
         '2023年《基本法》（第23条）附件A所重绘之同一图案（英文维基“梵蒂冈国旗”、“梵蒂冈城”信息框）。'),
        (REP, 1946, '', 'Flag of Italy.svg', 'Flag of Italy', '意大利国旗', 'official', C, SR,
         'The green, white and red tricolour without the Savoy arms, adopted on 19 June 1946 and fixed by the constitution (art. 12) (enwiki "Flag of Italy").',
         '去萨伏依纹章之绿白红三色旗，1946年6月19日采用，经宪法（第12条）确立（英文维基“意大利国旗”）。')]:
    d.add_flag(pid_, start=s, end=e, start_precision=X, end_precision=X if e != '' else '', commons_file=file_, name_en=en, name_zh=zh, evidence=evid, certainty=cert,
               source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. administrations (W10): occupations and client states on the polities' land
AD = []
for kw in [
        dict(name_en='Roman Republic (1798–1799)', name_zh='罗马共和国（1798—1799年）', type='client_state', start=1798, end=1799, admin_polity_ids=FREP,
             native_polity_id=PAP, present_day_codes='ITA', certainty=C, source=SP, wikidata='Q175881',
             note_en='The sister republic set up under Berthier\'s occupation (February 1798), with French commissioners and generals over its consuls (T3, X1024), until '
             'the Neapolitans took Rome (September 1799).', note_zh='贝尔蒂埃占领下所立之姊妹共和国（1798年2月），法国专员与将领凌驾其执政之上（T3，X1024），至那不勒斯人取罗马'
             '（1799年9月）。'),
        dict(name_en='Neapolitan occupation of Rome (1799–1800)', name_zh='那不勒斯占领罗马（1799—1800年）', type='military_occupation', start=1799, end=1800,
             admin_polity_ids=BNAP, native_polity_id=PAP, present_day_codes='ITA', certainty=C, source=SP,
             note_en='The Neapolitan army held Rome (30 September 1799 – 3 July 1800) until it handed the government to Pius VII\'s legates.', note_zh='那不勒斯军据罗马'
             '（1799年9月30日—1800年7月3日），至将政府移交庇护七世之使节。'),
        dict(name_en='Austrian and French occupation of the Legations and Ancona (1831–1838)', name_zh='奥法占领诸使节区与安科纳（1831—1838年）', type='military_occupation',
             start=1831, end=1838, admin_polity_ids=f'{AUS};{JUL}', present_day_codes='ITA', certainty=C, source=SP,
             note_en='Austrian troops crushed the risings of 1831 and stayed in the Romagna; France held Ancona (1832–1838) as a counterweight, while the pope governed '
             '(inside the span).', note_zh='奥军镇压1831年起事并驻留罗马涅；法国据安科纳（1832—1838年）以为制衡，其间教宗仍施政（在时段内）。'),
        dict(name_en='French garrison of Rome (1849–1870)', name_zh='法国驻防罗马（1849—1870年）', type='military_occupation', start=1849, end=1870,
             admin_polity_ids=f'{FR2};{FR2E}', present_day_codes='ITA;VAT', certainty=C, source=SP,
             note_en='French troops took Rome from the Roman Republic (July 1849), handed the government to the pope\'s commission (1 August 1849) and garrisoned the city '
             'until August 1870 (withdrawn December 1866 – October 1867), while the pope governed (inside the span).', note_zh='法军自罗马共和国手中夺取罗马（1849年7月），'
             '将政府移交教宗委员会（1849年8月1日），驻防该城至1870年8月（1866年12月—1867年10月撤出），其间教宗仍施政（在时段内）。'),
        dict(name_en='Austrian occupation of the Legations and the Marche (1849–1859)', name_zh='奥地利占领诸使节区与马尔凯（1849—1859年）', type='military_occupation',
             start=1849, end=1859, admin_polity_ids=AUS, present_day_codes='ITA', certainty=C, source=SP,
             note_en='Austrian garrisons in Bologna, Ancona and the Romagna (8 May 1849 – 13 June 1859) under martial law, beside the papal administration (inside the span).',
             note_zh='奥军驻防博洛尼亚、安科纳与罗马涅（1849年5月8日—1859年6月13日）并行戒严，与教廷行政并存（在时段内）。'),
        dict(name_en='Inter-Allied occupation of Fiume (1918–1919)', name_zh='协约国共管阜姆（1918—1919年）', type='international_administration', start=1918, end=1919,
             admin_polity_ids=f'{ITA};{UK};{FR3};{USA}', present_day_codes='HRV', certainty=C, source=SF,
             note_en='An inter-Allied corps under Italian commanders held Fiume beside the Italian National Council (17 November 1918) until d\'Annunzio\'s seizure (12 '
             'September 1919; X1155).', note_zh='意大利指挥官统领之协约国部队与意大利民族委员会并据阜姆（1918年11月17日起），至邓南遮夺取（1919年9月12日；X1155）。'),
        dict(name_en='Fiume under Italian control (1922–1924)', name_zh='意大利控制下之阜姆（1922—1924年）', type='client_state', start=1922, end=1924, admin_polity_ids=ITA,
             present_day_codes='HRV', certainty=C, source=SF,
             note_en='After the Fascist coup (3 March 1922) Italian troops entered (17 March) behind annexationist governments of the constituent assembly\'s minority, and an '
             'Italian military governor ruled from 17 September 1923 until the annexation (22 February 1924; X1156).', note_zh='法西斯政变（1922年3月3日）后意军进入（3月17日）'
             '扶持制宪议会少数派之主张并入政府，1923年9月17日起由意大利军事总督治理，至吞并（1924年2月22日；X1156）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 11. records: X1155 (Carnaro, D2 a) and X1156 (Fiume, D3 a), above
assert (X_CARN, X_FIUM) == ('X1155', 'X1156'), (X_CARN, X_FIUM)

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (PAP, 'Papal States', 'same', 'Q170174', 'Snapshots 755–1870 (12.8 to 41.8 thousand km²); the layer "(Allegiance of Papal States to Byzantine Empire)" draws a nominal '
         'tie to 869, kept here only to 781', '快照755—1870年（1.28万至4.18万平方公里）；“（教宗国对拜占庭帝国之效忠）”图层绘名义联系至869年，本库仅记至781年'),
        (REP, 'Republic of Italy', 'same', 'Q38', 'Snapshots 1946–2024 (288.8 thousand km², below the published 302.1)', '快照1946—2024年（28.88万平方公里，低于公布之30.21万）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Republic of Venice 1205–1508 (no. 21: A B A B A B), Ottoman Empire 1451–1683 (no. 11: A S A B A B), Western Qin (no. 6: C C C C C C).
# G3: the Papal States are credited for their own patronage, not for Christianity; Vatican City is not credited with the Catholic Church.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
AGR = g('C', 'Agriculture, pilgrims and church revenues.', '农业、朝圣与教会收入。')
WEAK = g('D', 'A weak militia dependent on protectors.', '依赖保护者之弱小民兵。')
NOW = g('D', 'No army of weight.', '无足轻重之军力。')
RT = {
  PAP: [CC(AGR, WEAK, g('C', 'Church building and the Liber Pontificalis.', '教堂营建与《教宗名录》。'), NT, g('C', 'The papal curia taking over Byzantine offices.', '教廷承接拜占庭官署。'), ORD),
        CC(AGR, g('C', 'Won at Ostia; built the Leonine Wall.', '胜于奥斯提亚；筑利奥城墙。'), g('B', 'The Carolingian renewal of Roman churches and mosaics.', '加洛林时期罗马教堂与镶嵌画之复兴。'), NT,
           g('D', 'Factional strife and murdered popes after 882.', '882年后派系纷争、教宗被杀。'), g('D', 'Saracen raids and disorder in Rome.', '撒拉森人袭击与罗马之乱。')),
        CC(AGR, WEAK, OC, NT, g('C', 'Order under Alberic\'s princely rule.', '阿尔贝里克元首统治下之秩序。'), ORD),
        CC(AGR, WEAK, g('C', 'Sylvester II\'s learning; little building.', '西尔维斯特二世之学识；营建甚少。'), NT, g('D', 'Popes made and unmade by Roman houses.', '教宗由罗马世家废立。'),
           g('D', 'Violence of the Roman factions.', '罗马派系之暴力。')),
        CC(AGR, g('C', 'Leo IX\'s army beaten at Civitate.', '良九世之军败于奇维塔泰。'), OC, NT, g('B', 'Reforming synods across Latin Christendom.', '遍及拉丁基督教世界之改革会议。'), ORD),
        CC(AGR, g('C', 'Norman allies; Rome sacked in 1084.', '诺曼盟友；1084年罗马遭劫。'), OC, NT, g('A', 'Gregorian reform: papal government of the Latin Church and the election decree.',
           '格里高利改革：教宗治理拉丁教会与选举敕令。'), g('C', 'War over investiture and the sack of Rome.', '叙任权之战与罗马之劫。')),
        CC(AGR, WEAK, OC, NT, g('B', 'Papal chancery and canon law (Gratian, Alexander III).', '教廷文书院与教会法（格拉提安、亚历山大三世）。'), g('C', 'The commune\'s strife with the popes.', '公社与教宗之争。')),
        CC(g('B', 'Papal finance and Roman bankers across Europe.', '教廷财政与罗马银行家遍及欧洲。'), g('C', 'Fought Frederick II with allies and crusades.', '借盟友与十字军对抗腓特烈二世。'),
           g('B', 'Cosmatesque art and Cavallini, Giotto\'s Rome.', '科斯马蒂艺术与卡瓦利尼、乔托之罗马。'), NT, g('A', 'Innocent III\'s monarchy: the Fourth Lateran Council and a territorial state.',
           '英诺森三世之君主制：第四次拉特朗会议与领土国家。'), ORD),
        CC(g('B', 'The Avignon fiscal system, the richest court in Europe.', '阿维尼翁财政体系，欧洲最富之宫廷。'), g('C', 'Albornoz reconquered the lands with mercenaries.', '阿尔沃诺斯以雇佣军收复领地。'),
           g('B', 'The Palais des Papes and Simone Martini.', '教皇宫与西蒙·马蒂尼。'), NT, g('B', 'Centralised curia; the Aegidian constitutions.', '中央集权之教廷；《埃吉迪奥宪章》。'),
           g('D', 'Rome abandoned; the Black Death.', '罗马荒废；黑死病。')),
        CC(AGR, g('C', 'Mercenary wars; Rome taken by Naples.', '雇佣兵之战；罗马为那不勒斯所据。'), OC, NT, g('D', 'Rival popes and lost provinces.', '对立教宗与失陷之诸省。'),
           g('D', 'Schism, war and poverty in Rome.', '分裂、战争与罗马之贫困。')),
        CC(g('B', 'Alum of Tolfa and papal banking.', '托尔法明矾与教廷银行业。'), g('C', 'Mercenary armies in the Italian wars.', '意大利战争中之雇佣军。'),
           g('A', 'Nicholas V\'s library, Alberti, the Sistine Chapel frescoes.', '尼古拉五世之图书馆、阿尔贝蒂、西斯廷礼拜堂壁画。'), NT,
           g('B', 'A restored papal monarchy in Rome.', '在罗马重建之教宗君主制。'), ORD),
        CC(g('B', 'Curial finance, alum and indulgences.', '教廷财政、明矾与赎罪券。'), g('B', 'Julius II conquered Bologna and led coalitions.', '尤利乌斯二世征服博洛尼亚并主导联盟。'),
           g('A', 'Bramante, Michelangelo and Raphael: the High Renaissance in Rome.', '布拉曼特、米开朗琪罗与拉斐尔：罗马之文艺复兴盛期。'), g('C', 'Ordinary for its time; architecture under culture.',
           '同时代一般；建筑计入文化。'), g('B', 'The Borgia and Julius II built a centralised state.', '波吉亚与尤利乌斯二世建立中央集权国家。'), g('C', 'Nepotism and war.', '裙带与战争。')),
        CC(g('C', 'Taxes, debt (monti) and a stagnant countryside.', '赋税、公债（蒙蒂）与停滞之乡村。'), g('C', 'Joined the Holy League at Lepanto.', '参与勒班陀之神圣同盟。'),
           g('A', 'Baroque Rome: Bernini, Borromini, Caravaggio, Palestrina.', '巴洛克罗马：贝尔尼尼、博罗米尼、卡拉瓦乔、帕莱斯特里纳。'), g('B', 'The Gregorian calendar (1582).', '格里高利历（1582年）。'),
           g('B', 'Tridentine reform and Sixtus V\'s congregations.', '特伦托改革与西斯都五世之圣部。'), g('C', 'Banditry and the Inquisition.', '盗匪与宗教裁判所。')),
        CC(g('C', 'A poor, indebted agrarian state.', '贫困负债之农业国家。'), NOW, g('B', 'Late Baroque Rome and the Grand Tour.', '晚期巴洛克罗马与“壮游”。'), NT,
           g('C', 'Clerical administration, mild reforms.', '教士行政，温和改革。'), ORD),
        CC(AGR, NOW, OC, NT, g('C', 'Consalvi\'s reforms under French pressure.', '法国压力下孔萨尔维之改革。'), g('D', 'Occupation and requisitions.', '占领与征用。')),
        CC(AGR, NOW, g('B', 'Canova and Thorvaldsen; Rome as Europe\'s art school.', '卡诺瓦与托瓦尔森；罗马为欧洲艺术学府。'), NT, g('D', 'Clerical rule needing Austrian troops.', '须靠奥军之教士统治。'),
           g('D', 'Repression, ghettos and banditry.', '镇压、隔都与盗匪。')),
        CC(AGR, NOW, OC, NT, g('D', 'Revolution, exile and foreign garrisons.', '革命、流亡与外国驻军。'), g('D', 'Repression after 1849.', '1849年后之镇压。')),
        CC(AGR, g('C', 'Zouaves held Mentana with French help.', '朱阿夫兵在法军协助下守住门塔纳。'), OC, NT, g('C', 'Antonelli\'s rump state under French protection.', '法国保护下安东内利之残余国家。'), ORD)],
  VAT: [CC(g('C', 'The Lateran settlement endowed a tiny state.', '拉特朗协定资助之微型国家。'), NOW, g('B', 'The Vatican Library, museums and radio.', '梵蒂冈图书馆、博物馆与电台。'), NT,
           g('B', 'An absolute but orderly microstate.', '专制而有序之微型国家。'), g('B', 'Neutral haven in the war.', '战时中立之避难所。')),
        CC(g('C', 'Museums and the Institute for Religious Works.', '博物馆与宗教事业研究所。'), NOW, g('B', 'The Council and the museums\' reach.', '大公会议与博物馆之影响。'), NT, g('B', 'Curial reform under Paul VI.', '保禄六世之教廷改革。'), ORD),
        CC(g('C', 'Deficits and the IOR scandals.', '赤字与宗教事业研究所丑闻。'), NOW, g('B', 'Restored Sistine frescoes; global pilgrim centre.', '修复西斯廷壁画；全球朝圣中心。'), NT,
           g('B', 'The Fundamental Law of 2000.', '2000年《基本法》。'), ORD),
        CC(g('C', 'Financial reforms after scandals.', '丑闻后之财政改革。'), NOW, g('B', 'Museums among the most visited in the world.', '世界参观人数最多之博物馆之一。'), NT,
           g('B', 'Transparency laws and the 2023 Fundamental Law.', '透明法与2023年《基本法》。'), ORD)],
  REP: [CC(g('C', 'Reconstruction with Marshall aid beginning.', '马歇尔援助开始之重建。'), NOW, g('A', 'Neorealist cinema: Rossellini and De Sica.', '新现实主义电影：罗西里尼与德西卡。'), NT,
           g('B', 'A constituent assembly wrote a lasting constitution.', '制宪会议制定持久之宪法。'), g('D', 'Poverty and displacement after the war.', '战后之贫困与流离。')),
        CC(g('A', 'The economic miracle: Fiat, ENI, Olivetti.', '经济奇迹：菲亚特、埃尼、奥利维蒂。'), g('C', 'A NATO army of conscripts.', '北约成员之征兵军队。'),
           g('A', 'Fellini, design, fashion and literature.', '费里尼、设计、时装与文学。'), g('B', 'Olivetti computers and Natta\'s polypropylene (Nobel 1963).', '奥利维蒂计算机与纳塔之聚丙烯（1963年诺贝尔奖）。'),
           g('B', 'A stable parliamentary democracy under the DC.', '天主教民主党主导之稳定议会民主。'), g('B', 'Rising incomes; mass migration south to north.', '收入上升；南方向北方大规模迁徙。')),
        CC(g('B', 'Continued growth, then the oil shock.', '持续增长，继以石油危机。'), g('C', 'A NATO army of conscripts.', '北约成员之征兵军队。'),
           g('A', 'Italian cinema, design and Arte Povera.', '意大利电影、设计与贫穷艺术。'), g('B', 'Industrial engineering; the San Marco satellite.', '工业工程；圣马可卫星。'),
           g('C', 'Unstable cabinets and the strategy of tension.', '内阁不稳与紧张策略。'), g('B', 'The Statute of Workers, regions and pensions.', '《劳工法》、大区与养老金。')),
        CC(g('A', 'Overtaking Britain in GDP; industrial districts.', 'GDP超过英国；产业区。'), g('C', 'A NATO army of conscripts.', '北约成员之征兵军队。'),
           g('B', 'Eco, Fo and Italian fashion.', '艾柯、达里奥·福与意大利时装。'), g('B', 'Advanced industry and research.', '先进工业与研究。'), g('C', 'Terrorism, the P2 lodge and corruption.', '恐怖主义、P2共济会与腐败。'),
           g('B', 'The national health service (1978).', '国民医疗服务（1978年）。')),
        CC(g('C', 'Currency crisis and austerity.', '货币危机与紧缩。'), g('C', 'Peacekeeping abroad.', '海外维和。'), OC, NT, g('D', 'Collapse of the governing parties.', '执政诸党崩溃。'),
           g('C', 'Mafia murders and fiscal cuts.', '黑手党谋杀与财政削减。')),
        CC(g('B', 'A large economy with slow growth.', '规模大而增长缓慢之经济。'), g('C', 'Missions in the Balkans, Iraq and Afghanistan.', '巴尔干、伊拉克与阿富汗之任务。'),
           g('B', 'Design, fashion and cinema (Benigni).', '设计、时装与电影（贝尼尼）。'), g('B', 'Advanced industry and research.', '先进工业与研究。'), g('C', 'Alternation with chronic instability.', '轮替而长期不稳。'),
           g('B', 'Universal healthcare and pensions.', '全民医疗与养老金。')),
        CC(g('B', 'Debt crisis, stagnation and recovery funds.', '债务危机、停滞与复苏基金。'), g('C', 'NATO and EU missions.', '北约与欧盟任务。'), g('B', 'Global reach of design, food and fashion.', '设计、饮食与时装之全球影响。'),
           g('B', 'Advanced industry and research.', '先进工业与研究。'), g('C', 'Technocratic and populist governments.', '技术官僚与民粹政府。'), g('B', 'High life expectancy, ageing and pandemic losses.', '高预期寿命、老龄化与疫情损失。'))]}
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

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46); rulers inside spans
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| administrations', AD[0], '…', AD[-1], '| records', X_CARN, X_FIUM)
