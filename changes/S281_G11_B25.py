"""S281 — S3-G11-B25: Yugoslavia and its successors from 1943: socialist Yugoslavia (P01112), the Federal Republic of Yugoslavia / Serbia and
Montenegro (P01328, relabelled from "State Union of Serbia and Montenegro"), Montenegro (P01350), the Republic of Serbia (P01351), the Republic of
Kosovo (P01353), the Republic of Croatia (P01313), the Republic of Slovenia (P01319), the Republic of North Macedonia (P01318), Bosnia and
Herzegovina (P01326); the proclaimed states of the Yugoslav wars tested (screening C117): Republika Srpska 1992–1995 added (D1 a), the Republic of
Serbian Krajina recorded (D2 a), Herzeg-Bosnia and Western Bosnia recorded (S151 R6), the federal and entity units recorded (standards v1.58;
S250 screening, batch plan B25).
Every ruler row checked against the English Wikipedia lists ("List of heads of state of Yugoslavia", "List of prime ministers of Yugoslavia",
"President of the League of Communists of Yugoslavia", "President of Serbia and Montenegro", "Prime Minister of Serbia and Montenegro", "List of
presidents of Serbia", "List of prime ministers of Serbia", "List of presidents of Montenegro", "Prime Minister of Montenegro", "List of presidents
of Croatia", "List of prime ministers of Croatia", "President of Slovenia", "Prime Minister of Slovenia", "President of North Macedonia", "Prime
Minister of North Macedonia", "Chairman of the Presidency of Bosnia and Herzegovina", "List of heads of government of Bosnia and Herzegovina",
"President of Kosovo", "Prime Minister of Kosovo") and WorldStatesmen ("Serbia" with the Yugoslav lists, "Montenegro", "Croatia" with Krajina,
"Slovenia", "Macedonia" (Macedonia.htm), "Bosnia" with Republika Srpska, Herzeg-Bosnia and Western Bosnia, "Kosovo"), read in the built-in browser
(2026-11-23); office changes after June 2026 checked against news reports (web search, 2026-11-23). Spans, re-phasing, dated attributes, per-phase
measures, events, flags, names, administrations (W10), records, crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S281). Report notes/sessions/2026-11-23-S281-G11-B25.md. Templates: changes/S280_G11_B24.py, changes/S279_G11_B23.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Republika Srpska, 1992–1995 (screening C117): 'a' a polity (S184 R8 a: a proclaimed state with its own army, president, assembly and
     currency over about half of Bosnia for three and a half years; it defied Belgrade over the Vance–Owen and Contact Group plans, so it passes T3)
     | 'b' recorded i2_t3 with the Krajina (a client of the FRY, as enwiki's infobox calls it).
  D2 The Republic of Serbian Krajina, 1991–1995 (screening C117): 'a' recorded i2_t3 (S176 R5 a reading: Belgrade engineered the removal of its
     president Babić on 26 February 1992, nine weeks after the proclamation, and paid its army's officers) | 'b' a polity 1991–1995 (as Artsakh).
Run from the repo root:  python changes/S281_G11_B25.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S281')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
YU, FRY, MNE, SRB, KOS, CRO, SLO, MKD, BIH = 'P01112', 'P01328', 'P01350', 'P01351', 'P01353', 'P01313', 'P01319', 'P01318', 'P01326'
KYU, UK, USA = 'P01079', 'P00859', 'P00895'
SE = 'reg.south_europe'
TAG = ('S3-G11-B25 (S281): ', 'S3-G11-B25（S281）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
REG, HOG, HOS, EFF, PL = 'regent', 'head_of_government', 'head_of_state', 'effective_ruler', 'party_leader'
PRES, PM, RGT = 'title.president', 'title.prime_minister', 'title.regent_shezheng'
FEC, NKOJ, CCM = 'title.president_of_the_federal_executive_council', 'title.president_of_the_nkoj', 'title.chairman_of_the_council_of_ministers'
PPR = 'title.president_of_the_presidency'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LY=('enwiki_yugoslavia_b25', 'English Wikipedia, "List of heads of state of Yugoslavia", "List of prime ministers of Yugoslavia", "President of the League '
        'of Communists of Yugoslavia", "President of Serbia and Montenegro", "Prime Minister of Serbia and Montenegro" (rendered tables), "Democratic Federal '
        'Yugoslavia", "Ivan Ribar", "Socialist Federal Republic of Yugoslavia", "Serbia and Montenegro", "Flag of Yugoslavia" and the event articles (read '
        'through the API in the built-in browser, S281)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Yugoslavia',
        'Ribar as president of the Presidency (1945–1953; of AVNOJ\'s presidency from 4 December 1943 in his biography), Tito president 1953–1980, the '
        'presidents of the Presidency 1980–1992 with Bajramović and Kostić acting; Tito head of the NKOJ from 30 November 1943 and prime minister 7 March '
        '1945 – 29 June 1963, the presidents of the Federal Executive Council to Marković (20 December 1991) and Mitrović acting to 14 July 1992; the party '
        'leaders from Tito (5 January 1939) to Pančevski (17 May 1990); the FRY presidents and federal prime ministers 1992–2003 and Marović 2003–2006.'),
    WY=('worldstatesmen_serbia_b25', 'WorldStatesmen.org, "Serbia" (Serbia.html: the Yugoslav chronology, heads of state, royal regents, party leaders, '
        'prime ministers, the FRY presidents and federal prime ministers; the Serbian presidents and prime ministers from 1991) (read in the built-in '
        'browser, S281)', 'https://www.worldstatesmen.org/Serbia.html',
        'Yugoslavia reconstituted in rebellion as Democratic Federative Yugoslavia 29 November 1943; accord with the royal government 5 March 1945; the FPRY '
        '29 November 1945; the SFRY 7 April 1963; the FRY 27 April 1992; Kosovo under UN protection 12 June 1999; Serbia and Montenegro 4 February 2003; '
        'Montenegro seceded 3 June 2006, Serbia independent 5 June 2006; the royal regents 5 March – 29 November 1945; population 15,679,000 (1947), '
        '18,226,203 (1959), 21,441,297 (1975), 23,976,040 (1991), Serbia and Montenegro 10,832,545 (2006); Vučić president to 27 September 2026, Brnabić '
        'acting to 17 November 2026, Čupić acting from 19 November 2026.'),
    LS=('enwiki_serbia_b25', 'English Wikipedia, "List of presidents of Serbia", "List of prime ministers of Serbia" (rendered tables), "Serbia" (read through '
        'the API in the built-in browser, S281)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Serbia',
        'The presidents from Tadić (2004; from 5 June 2006 of independent Serbia) to Vučić (to 27 September 2026) with Đukić Dejanović, Brnabić and Čupić '
        'acting; the prime ministers from Koštunica (2004) to Macut (from 16 April 2025); 88,499 km² with Kosovo; census of 2022, 6,647,003 without Kosovo.'),
    LM=('enwiki_montenegro_b25', 'English Wikipedia, "List of presidents of Montenegro", "Prime Minister of Montenegro" (rendered tables), "Montenegro" (read '
        'through the API in the built-in browser, S281)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Montenegro',
        'Vujanović (2003–2018), Đukanović (2018–2023), Milatović (from 20 May 2023); the prime ministers from Đukanović (2003) to Spajić (from 31 October '
        '2023); 13,883 km²; census of 2023, 623,633.'),
    WM=('worldstatesmen_montenegro_b25', 'WorldStatesmen.org, "Montenegro" (Montenegro.html: presidents and prime ministers from 1990) (read in the built-in '
        'browser, S281)', 'https://www.worldstatesmen.org/Montenegro.html',
        'Presidents and prime ministers of Montenegro from 1990 to Milatović and Spajić.'),
    LC=('enwiki_croatia_b25', 'English Wikipedia, "List of presidents of Croatia", "List of prime ministers of Croatia" (rendered tables), "Croatia", "Republic '
        'of Serbian Krajina", "Milan Babić" (read through the API in the built-in browser, S281)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Croatia',
        'Tuđman (president of the Presidency from 30 May 1990) to Milanović (from 19 February 2020) with Pavletić acting; the prime ministers from Manolić to '
        'Plenković (from 19 October 2016); 56,561 km²; census of 2021, 3,871,833. The Krajina proclaimed 19 December 1991, 17,028 km² at its greatest '
        'extent; Milošević engineered Babić\'s removal in favour of Hadžić (26 February 1992); its presidents and prime ministers to August 1995.'),
    WC=('worldstatesmen_croatia_b25', 'WorldStatesmen.org, "Croatia" (Croatia.html: presidents and prime ministers from 1990; Krajina and the Srem-Baranja '
        'District) (read in the built-in browser, S281)', 'https://www.worldstatesmen.org/Croatia.html',
        'Tuđman president 25 July 1990 – 10 December 1999, Pavletić acting from 26 November 1999; Krajina independent (not recognised) 19 December 1991 – 5 '
        'August 1995, population 435,595 (1993); the Srem-Baranja District under UNTAES 15 January 1996 – 15 January 1998.'),
    LSL=('enwiki_slovenia_b25', 'English Wikipedia, "President of Slovenia", "Prime Minister of Slovenia" (rendered tables), "Slovenia" (read through the API in '
         'the built-in browser, S281)', 'https://en.wikipedia.org/wiki/Prime_Minister_of_Slovenia',
         'Kučan (from 10 May 1990) to Pirc Musar (from 23 December 2022); the prime ministers from Peterle (16 May 1990) to Golob (to 4 June 2026) and Janša '
         '(from 4 June 2026); 20,272 km²; census of 2002, 1,964,036.'),
    WSL=('worldstatesmen_slovenia_b25', 'WorldStatesmen.org, "Slovenia" (Slovenia.html: presidents and prime ministers from 1990) (read in the built-in browser, '
         'S281)', 'https://www.worldstatesmen.org/Slovenia.html', 'Presidents and prime ministers of Slovenia from 1990 to Pirc Musar and Janša (22 May 2026).'),
    LMK=('enwiki_macedonia_b25', 'English Wikipedia, "President of North Macedonia", "Prime Minister of North Macedonia" (rendered tables), "North Macedonia" '
         '(read through the API in the built-in browser, S281)', 'https://en.wikipedia.org/wiki/President_of_North_Macedonia',
         'Gligorov (from 27 January 1991) to Siljanovska-Davkova (from 12 May 2024) with Andov and Jordanovski acting; the prime ministers from Kljusev (20 '
         'March 1991) to Mickoski (from 23 June 2024); 25,436 km²; census of 2021, 1,836,713.'),
    WMK=('worldstatesmen_macedonia_b25', 'WorldStatesmen.org, "North Macedonia" (Macedonia.htm: presidents and prime ministers from 1991) (read in the built-in '
         'browser, S281)', 'https://www.worldstatesmen.org/Macedonia.htm', 'Presidents and prime ministers of North Macedonia from 1991.'),
    LB=('enwiki_bosnia_b25', 'English Wikipedia, "Chairman of the Presidency of Bosnia and Herzegovina", "List of heads of government of Bosnia and '
        'Herzegovina" (rendered tables), "Republika Srpska (1992–1995)", "Croatian Republic of Herzeg-Bosnia", "Autonomous Province of Western Bosnia" (read '
        'through the API in the built-in browser, S281)', 'https://en.wikipedia.org/wiki/Chairman_of_the_Presidency_of_Bosnia_and_Herzegovina',
        'Izetbegović president of the Presidency 3 March 1992 – 5 October 1996, the chairmen of the Presidency to Cvijanović (from 16 November 2026); the '
        'prime ministers and chairmen of the Council of Ministers from Pelivan to Krišto (from 25 January 2023). Republika Srpska proclaimed 9 January 1992, '
        'independence declared 7 April 1992, holding about 70% of the country by 1993, 49% at Dayton (14 December 1995); Herzeg-Bosnia proclaimed 18 November '
        '1991 within Bosnia and Herzegovina and abolished 14 August 1996; Western Bosnia 1993–1995.'),
    WB=('worldstatesmen_bosnia_b25', 'WorldStatesmen.org, "Bosnia and Hercegovina" (Bosnia.html: presidents, chairmen of the Presidency, prime ministers, High '
        'Representatives; Republika Srpska, Herzeg-Bosnia and Western Bosnia) (read in the built-in browser, S281)', 'https://www.worldstatesmen.org/Bosnia.html',
        'Republika Srpska: Plavšić and Koljević acting presidents 28 February – 12 May 1992, Karadžić 12 May 1992 – 19 July 1996, the prime ministers Đerić, '
        'Lukić, Kozić and Kasagić; population 1,391,593 (1996). Herzeg-Bosnia formally within Bosnia (a republic from 28 August 1993; the Federation from 31 '
        'May 1994). Western Bosnia an autonomous province (nominally) within Bosnia 27 September 1993 – 21 August 1994 and 17 December 1994 – 7 August 1995, '
        'a republic from 26 July 1995; population 52,908 (1991).'),
    LK=('enwiki_kosovo_b25', 'English Wikipedia, "President of Kosovo", "Prime Minister of Kosovo" (rendered tables), "Kosovo" (read through the API in the '
        'built-in browser, S281)', 'https://en.wikipedia.org/wiki/President_of_Kosovo',
        'Sejdiu to Shiroka Pula (from 7 October 2026) with Krasniqi, Osmani, Konjufca and Haxhiu acting; the prime ministers from Thaçi to Kurti; 10,887 km²; '
        'census of 2024, 1,585,566.'),
    WK=('worldstatesmen_kosovo_b25', 'WorldStatesmen.org, "Kosovo" (Kosovo.html: presidents, prime ministers, UNMIK) (read in the built-in browser, S281)',
        'https://www.worldstatesmen.org/Kosovo.html', 'Presidents and prime ministers of Kosovo from 2002; the UN Special Representatives from 13 June 1999.'),
    NW=('news_2026_b25', 'News reports found by web search, 2026-11-23: Meduza and UCL (Vučić\'s resignation, 27 September 2026); AP, B92 and N1 (Čupić elected '
        'Speaker and acting president, 19 November 2026); gov.si and Reuters (Janša\'s government, 4 June 2026); Hina and European Western Balkans (the BiH '
        'Presidency, 16 November 2026); Al Jazeera and Reuters (Shiroka Pula elected, 7 October 2026)', 'https://n1info.rs/english/news/student-lists-cupic-elected-parliament-speaker/',
        'Independent confirmation of the office changes of 2026.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SY = ';'.join((W, LY, WY))
SS = ';'.join((W, LS, WY))
SM = ';'.join((W, LM, WM))
SC = ';'.join((W, LC, WC))
SL = ';'.join((W, LSL, WSL))
SMK = ';'.join((W, LMK, WMK))
SB = ';'.join((W, LB, WB))
SK = ';'.join((W, LK, WK))


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs((2026 if e in ('', None) else int(e)) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2 a): a change of government type', '强制分界（Ph2 a）：政体更替')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n >= 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': '' if e in ('', None) else str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def SP(s, e, nen, nzh, sp=X, ep=X, cert=C, src=None):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=nen, note_zh=nzh)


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
d.add_term('places', id='place.jajce', en='Jajce', zh='亚伊采', modern_en='Jajce', modern_zh='亚伊采', country='BIH',
           lat=g_('44.3417'), lon=g_('17.2694'), wikidata='Q258429', source=W, note_en='Seat of the second session of AVNOJ (November 1943)',
           note_zh='反法西斯人民解放委员会第二次会议所在地（1943年11月）')
d.add_term('places', id='place.pale', en='Pale', zh='帕莱', modern_en='Pale', modern_zh='帕莱', country='BIH',
           lat=g_('43.8119'), lon=g_('18.5711'), wikidata='Q222084', source=W, note_en='', note_zh='')
for pl, lat, lon, q, nm in [('place.ljubljana', '46.0514', '14.5061', 'Q437', 'Ljubljana'), ('place.podgorica', '42.4414', '19.2628', 'Q23564', 'Podgorica'),
                            ('place.pristina', '42.6667', '21.1667', 'Q25270', 'Pristina'), ('place.sarajevo', '43.8564', '18.4131', 'Q11194', 'Sarajevo')]:
    d.set_term('places', pl, lat=g_(lat), lon=g_(lon), wikidata=q, source=W, reason=f'coordinates and QID from the enwiki API "{nm}" (S281)')
d.add_term('titles', id=NKOJ, en='President of the National Committee for the Liberation of Yugoslavia', zh='南斯拉夫民族解放委员会主席',
           note_en='Head of the NKOJ, the provisional government formed by AVNOJ at Jajce (30 November 1943 – 7 March 1945)',
           note_zh='南斯拉夫民族解放委员会首脑，该委员会为反法西斯人民解放委员会于亚伊采组建之临时政府（1943年11月30日—1945年3月7日）', gender='n', rank_note='', source=W)
d.add_term('titles', id=FEC, en='President of the Federal Executive Council', zh='联邦执行委员会主席',
           note_en='Head of the Yugoslav federal government (Savezno izvršno veće), 1953–1992', note_zh='南斯拉夫联邦政府（联邦执行委员会）首脑，1953—1992年',
           gender='n', rank_note='', source=W)

# ------------------------------------------------------------------ 1. polities, labels and spans
d.set_polity(YU, source=SY, enwiki='Socialist Federal Republic of Yugoslavia', wikidata='Q83286', present_day_codes='SRB;HRV;BIH;SVN;MKD;MNE;XKX')
assert [(s['start'], s['end']) for s in d.spans(YU)] == [('1943', '1992')]
d.set_span(YU, 1, start_precision=X, end_precision=X, certainty=C, source=SY,
           note_en=TAG[0] + 'Socialist Yugoslavia, counted from the second session of AVNOJ at Jajce (29 November 1943), which made itself the supreme legislative and '
           'executive body of Yugoslavia and set up the National Committee (NKOJ) under Tito as provisional government over the liberated territory, denying '
           'the exiled royal government its rights (I3 case note: the Partisans held a bounded territory with their own administration and army; the Kingdom of '
           'Yugoslavia ended in 1941, P01079). The Treaty of Vis (June 1944) and the Tito–Šubašić agreement merged the two governments (7 March 1945) under royal '
           'regents; the Constituent Assembly proclaimed the Federal People\'s Republic (29 November 1945), renamed the Socialist Federal Republic in 1963 (v1.7). '
           'A one-party federation of six republics, Communist until the League of Communists broke up (January 1990). Ends with the dissolution: Slovenia and '
           'Croatia declared independence (25 June 1991), Macedonia (September 1991) and Bosnia and Herzegovina (March 1992) followed, and Serbia and Montenegro '
           'formed the Federal Republic of Yugoslavia (27 April 1992), whose claim to continue the SFRY was not accepted (P01328).',
           note_zh=TAG[1] + '社会主义南斯拉夫，自反法西斯人民解放委员会于亚伊采召开第二次会议（1943年11月29日）起算；该会议自立为南斯拉夫最高立法与行政机构，设立以铁托为首之民族解放委员会'
           '为解放区临时政府，否认流亡王国政府之权利（I3案例注：游击队据有有界领土并自有行政与军队；南斯拉夫王国1941年已终，见P01079）。《维斯条约》（1944年6月）与铁托—苏巴希奇协定使'
           '两政府合并（1945年3月7日），由王室摄政代行；制宪议会宣告成立联邦人民共和国（1945年11月29日），1963年改称社会主义联邦共和国（v1.7）。由六共和国组成之一党联邦，'
           '共产党执政至南共联盟解体（1990年1月）。以解体终：斯洛文尼亚与克罗地亚宣布独立（1991年6月25日），马其顿（1991年9月）与波黑（1992年3月）继之，塞尔维亚与黑山组成南斯拉夫联盟共和国'
           '（1992年4月27日），其继承南斯拉夫社会主义联邦共和国之主张未获承认（P01328）。')

# --- the Federal Republic of Yugoslavia (P01328): relabelled (standards §8 label rule 2: the FRY covers 11 of its 14 years)
d.set_polity(FRY, source=SY, name_en='Federal Republic of Yugoslavia', name_zh='南斯拉夫联盟共和国', enwiki='Serbia and Montenegro', wikidata='Q37024',
             present_day_codes='SRB;MNE;XKX')
assert [(s['start'], s['end']) for s in d.spans(FRY)] == [('1992', '2006')]
d.set_span(FRY, 1, start_precision=X, end_precision=X, certainty=C, source=SY,
           note_en=TAG[0] + 'The Federal Republic of Yugoslavia, formed by Serbia and Montenegro under the constitution of 27 April 1992 after the other republics had '
           'seceded; its claim to continue the SFRY was not accepted, UN sanctions lay on it from May 1992 to 1995–1996, and it joined the UN as a new member '
           '(1 November 2000). Kosovo came under the UN Interim Administration (June 1999, administrations.csv) and the federal measures leave it out from then '
           '(§7b). After the overthrow of Milošević (5 October 2000) the Belgrade Agreement turned the federation into the State Union of Serbia and Montenegro '
           '(Constitutional Charter, 4 February 2003), a change of name and constitution of the same state (v1.7); the label follows the FRY, which covers 11 of '
           'the 14 years (§8 label rule 2). Ends with Montenegro\'s independence (3 June 2006, P01350); Serbia continued the union\'s international personality '
           '(5 June 2006, P01351).',
           note_zh=TAG[1] + '南斯拉夫联盟共和国，其他共和国脱离后由塞尔维亚与黑山依1992年4月27日宪法组成；其继承南斯拉夫社会主义联邦共和国之主张未获承认，1992年5月至1995—1996年受联合国制裁，'
           '2000年11月1日以新会员国身份加入联合国。1999年6月科索沃归联合国临时行政当局管理（见属地表），此后联邦之数据不计科索沃（§7b）。米洛舍维奇被推翻（2000年10月5日）后，'
           '《贝尔格莱德协定》将联邦改组为塞尔维亚和黑山国家联盟（《宪章》，2003年2月4日），属同一国家之国名与宪法变更（v1.7）；标签从南斯拉夫联盟共和国，其占14年中之11年（§8标签规则2）。'
           '以黑山独立（2006年6月3日，见P01350）终；塞尔维亚延续国家联盟之国际人格（2006年6月5日，见P01351）。')

for pid_, src, enw, q, s, nen, nzh in [
        (SRB, SS, 'Serbia', 'Q403', '2006',
         'The Republic of Serbia, independent from 5 June 2006, when the National Assembly declared it the successor of the State Union after Montenegro\'s '
         'secession; the constitution of 8 November 2006 claims Kosovo, which declared independence in 2008 (P01353; not counted to Serbia, §7b). A '
         'parliamentary republic; candidate for the European Union from 2012. After the Novi Sad canopy collapse (1 November 2024) student-led protests lasted '
         'two years; President Vučić resigned (27 September 2026) and the Student List won the election of 25 October 2026, the new government not yet formed '
         '(the Speaker acting as president).',
         '塞尔维亚共和国，2006年6月5日黑山脱离后国民议会宣布其为国家联盟之继承者而独立；2006年11月8日宪法主张拥有科索沃，后者于2008年宣布独立（见P01353；不计入塞尔维亚，§7b）。'
         '议会共和制；2012年起为欧盟候选国。诺维萨德雨棚坍塌（2024年11月1日）后学生主导之抗议持续两年；武契奇总统辞职（2026年9月27日），学生名单赢得2026年10月25日选举，新政府尚未组成'
         '（议长代行总统职权）。'),
        (MNE, SM, 'Montenegro', 'Q236', '2006',
         'Montenegro, independent after the referendum of 21 May 2006 (55.5% for independence; declared 3 June 2006). The Principality and Kingdom of Montenegro '
         '(ended 1916) are separate polities: the gap is far longer than 25 years (§3.3). A parliamentary republic under the constitution of 2007; a member of '
         'NATO from 2017; the Democratic Party of Socialists, in power since 1991, lost the election of 2020.',
         '黑山，2006年5月21日公投（55.5%赞成独立）后独立（6月3日宣布）。黑山公国与王国（1916年终）为另一政体：中断远逾二十五年（§3.3）。2007年宪法下之议会共和制；2017年起为北约成员；'
         '1991年起执政之社会主义者民主党于2020年选举失利。'),
        (CRO, SC, 'Croatia', 'Q224', '1991',
         'The Republic of Croatia, independent by the declaration of 25 June 1991 (in force 8 October 1991 after the Brioni moratorium). During the war of '
         '1991–1995 the Serbian Krajina held about a quarter of the territory (X1160, i2_t3; not a gap: the government held the rest, and the Krajina\'s land '
         'counts to nobody, §7b); Operation Storm (August 1995) retook it and Eastern Slavonia returned under UNTAES (1996–1998). Semi-presidential under '
         'Tuđman, parliamentary from the amendments of November 2000; a member of NATO from 2009 and of the European Union from 1 July 2013.',
         '克罗地亚共和国，依1991年6月25日宣言独立（布里俄尼暂停期后于1991年10月8日生效）。1991—1995年战争期间塞尔维亚克拉伊纳据有约四分之一领土（X1160，i2_t3；不构成中断：政府据有其余，'
         '克拉伊纳之地不计入任何政体，§7b）；风暴行动（1995年8月）收复之，东斯拉沃尼亚经联合国过渡行政当局（1996—1998年）归还。图季曼时期为半总统制，2000年11月修宪后为议会制；'
         '2009年起为北约成员，2013年7月1日起为欧盟成员。'),
        (SLO, SL, 'Slovenia', 'Q215', '1991',
         'The Republic of Slovenia, independent by the declaration of 25 June 1991; the Ten-Day War and the Brioni Agreement followed, and independence took '
         'effect on 8 October 1991. A parliamentary republic (constitution of 23 December 1991); a member of the European Union and NATO from 2004 and of the '
         'euro area from 2007.',
         '斯洛文尼亚共和国，1991年6月25日宣布独立；其后十日战争与布里俄尼协定，1991年10月8日独立生效。议会共和制（1991年12月23日宪法）；2004年起为欧盟与北约成员，2007年起加入欧元区。'),
        (MKD, SMK, 'North Macedonia', 'Q221', '1991',
         'The Republic of North Macedonia, independent after the referendum of 8 September 1991 as the Republic of Macedonia (constitution of 17 November 1991), '
         'admitted to the UN in 1993 under a provisional name because of the dispute with Greece. The Albanian insurgency of 2001 ended with the Ohrid '
         'Agreement; renamed North Macedonia under the Prespa Agreement (12 February 2019, v1.7); a member of NATO from 2020.',
         '北马其顿共和国，1991年9月8日公投后以马其顿共和国之名独立（1991年11月17日宪法），因与希腊之争端于1993年以临时名称加入联合国。2001年阿尔巴尼亚族叛乱以《奥赫里德协议》告终；'
         '依《普雷斯帕协议》改称北马其顿（2019年2月12日，v1.7）；2020年起为北约成员。'),
        (BIH, SB, 'Bosnia and Herzegovina', 'Q225', '1992',
         'Bosnia and Herzegovina, independent after the referendum of 29 February – 1 March 1992 (declared 3 March 1992). During the war of 1992–1995 the '
         'government held only part of the country: Republika Srpska (P02223, D1 a) held most of it, and Herzeg-Bosnia, which formally recognised the Sarajevo '
         'government, ran the Croat areas (X1161); not a gap. The Dayton Agreement (14 December 1995) made the state a union of two entities with a three-member '
         'Presidency (X1162, i1). The High Representative\'s powers to impose laws and dismiss officials (from 1997) are noted, not cut: the state passes I2 '
         '(disputed, S62).',
         '波斯尼亚和黑塞哥维那，1992年2月29日—3月1日公投后独立（1992年3月3日宣布）。1992—1995年战争期间政府仅据有部分国土：塞族共和国（P02223，D1 a）据有大半，黑塞哥-波斯尼亚'
         '形式上承认萨拉热窝政府而管辖克族地区（X1161）；不构成中断。《代顿协定》（1995年12月14日）使国家成为两实体之联合并设三人主席团（X1162，i1）。高级代表强行立法与罢免官员之权'
         '（1997年起）仅予注明，不予切分：国家符合I2（存疑，S62）。'),
        (KOS, SK, 'Kosovo', 'Q1246', '2008',
         'The Republic of Kosovo, from the declaration of independence (17 February 2008), counted under the I3 case note (S32): the government held almost all '
         'of the territory, though the four Serb-majority municipalities of the north stayed outside its effective control until the Brussels Agreement (2013) '
         'and the police operations of 2023. Before 2008 the territory was under the UN Interim Administration (1999–2008, administrations.csv). Supervised '
         'independence under the International Civilian Office ended on 10 September 2012; recognised by about half of the UN members, not by Serbia.',
         '科索沃共和国，自宣布独立（2008年2月17日）起，依I3案例注（S32）计：政府据有几乎全部领土，然北部四个塞族占多数之城市至《布鲁塞尔协定》（2013年）与2023年警务行动前不受其有效控制。'
         '2008年前该地区由联合国临时行政当局管理（1999—2008年，见属地表）。国际民事办事处之监督独立于2012年9月10日结束；约半数联合国会员国承认，塞尔维亚不承认。')]:
    d.set_polity(pid_, source=src, enwiki=enw, wikidata=q)
    assert [(x['start'], x['end']) for x in d.spans(pid_)] == [(s, '')], pid_
    d.set_span(pid_, 1, start_precision=X, certainty=C, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)


# --- Republika Srpska 1992–1995 (D1 a)
def ADD(fields, spans, phases, src, why):
    return d.add_polity(fields=dict(region_id=SE, evidence_tier='A', **fields), spans=spans, phases=phases, ratings={}, source=src, reason_en=why)

RS = ADD(dict(name_en='Republika Srpska', name_zh='塞族共和国', present_day_codes='BIH',
              founder_en='Radovan Karadžić', founder_zh='拉多万·卡拉季奇', wikidata='Q16761250', enwiki='Republika Srpska (1992–1995)'),
         [SP(1992, 1995, TAG[0] + 'Added (screening C117, D1 a; S184 R8 a): the Serbian Republic of Bosnia and Herzegovina, proclaimed by the Bosnian Serb '
             'assembly (9 January 1992; constitution 28 February 1992), which declared its independence from Bosnia and Herzegovina on 7 April 1992 and became '
             'Republika Srpska (12 August 1992). Its army (the VRS, from the JNA\'s Second Military District, 12 May 1992), president, assembly and currency '
             'held about 70% of the country by 1993 (Pale as seat). It passes I1–I3 as Artsakh (P01304): the FRY supplied officers\' pay and arms, but Belgrade '
             'never installed or replaced its leaders, and the assembly rejected the Vance–Owen plan (May 1993) and the Contact Group plan (1994) against '
             'Milošević, who then closed the Drina border (August 1994) (T3 passed, D1 a; enwiki calls it a client state, D1 b). Ends with the Dayton '
             'Agreement (14 December 1995), under which it became an entity of Bosnia and Herzegovina (X1162).',
             TAG[1] + '新增（筛选C117，D1 a；S184 R8 a）：波黑塞尔维亚共和国，由波黑塞族议会宣告成立（1992年1月9日；1992年2月28日宪法），1992年4月7日宣布脱离波黑独立，1992年8月12日'
             '改称塞族共和国。其军队（由南斯拉夫人民军第二军区改组，1992年5月12日）、总统、议会与货币至1993年据有约70%国土（以帕莱为驻地）。同阿尔察赫（P01304）符合I1—I3：南联盟提供军官薪饷'
             '与武器，然贝尔格莱德从未扶立或撤换其领导人，其议会违背米洛舍维奇而否决万斯—欧文计划（1993年5月）与联络小组计划（1994年），米洛舍维奇随即封锁德里纳河边界（1994年8月）'
             '（符合T3，D1 a；英文维基称其为附庸国，D1 b）。以《代顿协定》（1995年12月14日）终，依协定成为波黑之一实体（X1162）。', src=SB)],
         [P(1992, 1995, 'The Bosnian War', '波斯尼亚战争',
            'From the proclamation (1992): the war against the Bosnian government and the expulsion of non-Serbs, the siege of Sarajevo, the Vance–Owen and '
            'Contact Group plans rejected, the break with Belgrade (1994), Srebrenica and the NATO bombing (1995), until Dayton.',
            '自宣告成立（1992年）起：对波黑政府之战与驱逐非塞族居民，萨拉热窝之围，否决万斯—欧文与联络小组计划，与贝尔格莱德决裂（1994年），斯雷布雷尼察与北约空袭（1995年），至代顿止。',
            short=('the whole span, under ten years', '整个时段，不足十年'))],
         SB, 'S281: Republika Srpska (1992–1995), screening C117, D1 a')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[YU] = d.rephase(YU, [
    P(1943, 1945, 'Democratic Federal Yugoslavia', '南斯拉夫民主联邦',
      'From the second session of AVNOJ (1943): the NKOJ under Tito, recognition at Tehran, the Treaty of Vis (1944), the Belgrade offensive (October 1944), the '
      'Tito–Šubašić government and the royal regents (March 1945), until the Federal People\'s Republic (29 November 1945).',
      '自反法西斯人民解放委员会第二次会议（1943年）起：铁托领导之民族解放委员会，德黑兰会议承认，《维斯条约》（1944年），贝尔格莱德攻势（1944年10月），铁托—苏巴希奇政府与王室摄政'
      '（1945年3月），至联邦人民共和国（1945年11月29日）止。'),
    P(1945, 1953, 'The People\'s Republic and the break with Stalin', '人民共和国与苏南决裂',
      'From the proclamation of the republic (1945; Ph2 a: the one-party state): the constitution of 1946, nationalisation and collectivisation, the expulsion '
      'from the Cominform (1948), workers\' self-management (1950), until the constitutional law of 1953.',
      '自宣告共和（1945年；Ph2 a：一党制国家）起：1946年宪法，国有化与集体化，被逐出共产党情报局（1948年），工人自治（1950年），至1953年宪法性法律止。',
      short=('a mandatory boundary (Ph2 a): the one-party state, ended by the constitutional law of 1953', '强制分界（Ph2 a）：一党制国家，以1953年宪法性法律终')),
    P(1953, 1963, 'Self-management and non-alignment', '自治与不结盟',
      'From the constitutional law of 1953 (Ph3: Tito president and the Federal Executive Council): the London Memorandum (1954), reconciliation with Moscow '
      '(1955), the Belgrade conference of the Non-Aligned (1961), until the constitution of 1963.',
      '自1953年宪法性法律（Ph3：铁托任总统，设联邦执行委员会）起：《伦敦备忘录》（1954年），与莫斯科和解（1955年），贝尔格莱德不结盟会议（1961年），至1963年宪法止。'),
    P(1963, 1980, 'The Socialist Federal Republic under Tito', '铁托治下之社会主义联邦共和国',
      'From the constitution of 1963 (Ph3): the market reform (1965), Ranković\'s fall (1966), the Croatian Spring (1971), the constitution of 1974 and the '
      'collective Presidency, until Tito\'s death (4 May 1980).',
      '自1963年宪法（Ph3）起：市场改革（1965年），兰科维奇下台（1966年），克罗地亚之春（1971年），1974年宪法与集体主席团，至铁托逝世（1980年5月4日）止。'),
    P(1980, 1990, 'The collective leadership after Tito', '铁托之后之集体领导',
      'From Tito\'s death (1980; Ph3: the rotating Presidency): the debt crisis and inflation, the Kosovo protests (1981), the Serbian memorandum (1986) and '
      'Milošević\'s rise, the "anti-bureaucratic revolution" (1988–1989), until the break-up of the League of Communists (January 1990).',
      '自铁托逝世（1980年；Ph3：轮值主席团）起：债务危机与通胀，科索沃抗议（1981年），塞尔维亚科学院备忘录（1986年）与米洛舍维奇崛起，“反官僚革命”（1988—1989年），至南共联盟解体'
      '（1990年1月）止。'),
    P(1990, 1992, 'Multi-party politics and dissolution', '多党政治与解体',
      'From the break-up of the League of Communists (1990; Ph2 a: the end of one-party rule): Marković\'s reforms, the republican elections of 1990, the '
      'declarations of independence and the Ten-Day War (1991), the war in Croatia, until the FRY constitution (27 April 1992).',
      '自南共联盟解体（1990年；Ph2 a：一党统治结束）起：马尔科维奇改革，1990年各共和国选举，独立宣言与十日战争（1991年），克罗地亚战争，至南联盟宪法（1992年4月27日）止。')],
    source=SY, reason='re-phased (§1a)')
PH[FRY] = d.rephase(FRY, [
    P(1992, 2000, 'Milošević\'s Yugoslavia', '米洛舍维奇时期之南斯拉夫',
      'From the constitution of 1992: UN sanctions and hyperinflation (1993), the wars in Croatia and Bosnia and Dayton (1995), the protests of 1996–1997, the '
      'Kosovo War and the NATO bombing (1999), until the overthrow of Milošević (5 October 2000).',
      '自1992年宪法起：联合国制裁与恶性通胀（1993年），克罗地亚与波黑战争及代顿（1995年），1996—1997年抗议，科索沃战争与北约轰炸（1999年），至米洛舍维奇被推翻（2000年10月5日）止。',
      short=('a mandatory boundary (Ph2 a): Milošević\'s authoritarian rule, ended by the revolution of 5 October 2000',
             '强制分界（Ph2 a）：米洛舍维奇之威权统治，以2000年10月5日革命终')),
    P(2000, 2003, 'After the fall of Milošević', '米洛舍维奇倒台之后',
      'From the overthrow of Milošević (2000; Ph2 a): Koštunica\'s presidency, readmission to the UN, Milošević\'s extradition (2001), the Belgrade Agreement '
      '(2002), until the Constitutional Charter (4 February 2003).',
      '自米洛舍维奇被推翻（2000年；Ph2 a）起：科什图尼察任总统，重返联合国，引渡米洛舍维奇（2001年），《贝尔格莱德协定》（2002年），至《宪章》（2003年2月4日）止。'),
    P(2003, 2006, 'The State Union of Serbia and Montenegro', '塞尔维亚和黑山国家联盟',
      'From the Constitutional Charter (2003; Ph3: a loose union of two states with a joint president and council of ministers): Đinđić\'s assassination '
      '(March 2003), until Montenegro\'s independence (June 2006).',
      '自《宪章》（2003年；Ph3：设共同总统与部长会议之松散两国联盟）起：金吉奇遇刺（2003年3月），至黑山独立（2006年6月）止。',
      short=('a period of its own: the State Union under the Constitutional Charter', '独立时期：《宪章》下之国家联盟'))],
    source=SY, reason='re-phased (§1a)')
PH[SRB] = d.rephase(SRB, [
    P(2006, 2012, 'Tadić and the Democratic Party', '塔迪奇与民主党',
      'From independence (2006): the constitution of 2006, Kosovo\'s declaration of independence (2008), Cvetković\'s government, the arrests of Karadžić and '
      'Mladić, until the elections of 2012.',
      '自独立（2006年）起：2006年宪法，科索沃宣布独立（2008年），茨韦特科维奇政府，逮捕卡拉季奇与姆拉迪奇，至2012年选举止。',
      short=('a period of its own: the Democratic Party governments, ended by the elections of 2012', '独立时期：民主党执政，以2012年选举终')),
    P(2012, '', 'The Progressive Party years', '前进党时期',
      'From the elections of 2012 (Ph3: the Serbian Progressive Party in power): EU candidacy (2012), the Brussels Agreement with Pristina (2013), Vučić as prime '
      'minister and president, the protests after the Novi Sad canopy collapse (2024–2026), Vučić\'s resignation and the Student List\'s victory (2026).',
      '自2012年选举（Ph3：塞尔维亚前进党执政）起：欧盟候选国（2012年），与普里什蒂纳之《布鲁塞尔协定》（2013年），武契奇先后任总理与总统，诺维萨德雨棚坍塌后之抗议（2024—2026年），'
      '武契奇辞职与学生名单胜选（2026年）。')],
    source=SS, reason='re-phased (§1a)')
PH[MNE] = d.rephase(MNE, [
    P(2006, 2020, 'Independence under the Democratic Party of Socialists', '社会主义者民主党治下之独立',
      'From independence (2006): the constitution of 2007, Đukanović\'s governments, EU accession talks (2012), NATO membership (2017), the church law protests '
      '(2019–2020), until the election of 2020.',
      '自独立（2006年）起：2007年宪法，久卡诺维奇政府，入欧谈判（2012年），加入北约（2017年），宗教法抗议（2019—2020年），至2020年选举止。'),
    P(2020, '', 'After the Democratic Party of Socialists', '社会主义者民主党之后',
      'From the election of 2020 (Ph3: the end of thirty years of DPS rule): Krivokapić\'s and Abazović\'s governments, Milatović\'s election (2023), Spajić\'s '
      'government.',
      '自2020年选举（Ph3：社会主义者民主党三十年执政结束）起：克里沃卡皮奇与阿巴佐维奇政府，米拉托维奇当选（2023年），斯帕伊奇政府。',
      short=('a period of its own: the governments after the DPS', '独立时期：社会主义者民主党之后诸政府'))],
    source=SM, reason='re-phased (§1a)')
PH[KOS] = d.rephase(KOS, [
    P(2008, 2012, 'Supervised independence', '受监督之独立',
      'From the declaration of independence (2008): the constitution of 2008, the International Civilian Office and EULEX, the ICJ advisory opinion (2010), '
      'until the end of supervision (10 September 2012).',
      '自宣布独立（2008年）起：2008年宪法，国际民事办事处与欧盟法治团，国际法院咨询意见（2010年），至监督结束（2012年9月10日）止。',
      short=('a period of its own: independence under international supervision', '独立时期：国际监督下之独立')),
    P(2012, 2021, 'Full sovereignty and the Brussels dialogue', '完全主权与布鲁塞尔对话',
      'From the end of supervised independence (2012; Ph3): the Brussels Agreement with Serbia (2013), the Specialist Chambers, Thaçi\'s presidency and '
      'indictment (2020), Hoti\'s government, until the election of February 2021.',
      '自监督独立结束（2012年；Ph3）起：与塞尔维亚之《布鲁塞尔协定》（2013年），专门分庭，萨奇任总统及被起诉（2020年），霍蒂政府，至2021年2月选举止。',
      short=('a period of its own: from the end of supervision to Vetëvendosje\'s majority', '独立时期：自监督结束至自决运动获多数')),
    P(2021, '', 'Kurti\'s governments', '库尔蒂政府',
      'From the election of February 2021 (Ph3: Vetëvendosje\'s majority): Osmani\'s presidency, the northern crisis and Banjska (2023), the deadlock after the '
      'elections of 2025, Shiroka Pula\'s election (2026).',
      '自2021年2月选举（Ph3：自决运动获多数）起：奥斯马尼任总统，北部危机与班斯卡事件（2023年），2025年选举后之僵局，希罗卡·普拉当选（2026年）。',
      short=('a period of its own: the Vetëvendosje governments', '独立时期：自决运动政府'))],
    source=SK, reason='re-phased (§1a)')
PH[CRO] = d.rephase(CRO, [
    P(1991, 2000, 'Independence, war and Tuđman\'s presidency', '独立、战争与图季曼执政',
      'From the declaration of independence (1991): the war against the JNA and the Krajina, recognition (1992), Operations Flash and Storm (1995), the Erdut '
      'Agreement and Eastern Slavonia\'s return (1998), until Tuđman\'s death and the elections of 2000.',
      '自宣布独立（1991年）起：对南斯拉夫人民军与克拉伊纳之战，获承认（1992年），闪电与风暴行动（1995年），《埃尔杜特协定》与东斯拉沃尼亚归还（1998年），至图季曼逝世与2000年选举止。'),
    P(2000, 2013, 'Parliamentary democracy and the road to Europe', '议会民主与入欧之路',
      'From the elections and the amendments of 2000 (Ph2 a: the parliamentary system): Račan\'s coalition, Sanader\'s governments, NATO membership (2009), '
      'Kosor\'s anti-corruption drive, until accession to the European Union (2013).',
      '自2000年选举与修宪（Ph2 a：议会制）起：拉昌之联合政府，萨纳德尔政府，加入北约（2009年），科索尔之反腐，至加入欧盟（2013年）止。'),
    P(2013, '', 'Croatia in the European Union', '欧盟中之克罗地亚',
      'From accession to the European Union (1 July 2013; Ph3): Milanović\'s and Plenković\'s governments, the Zagreb earthquake (2020), the euro and the '
      'Schengen area (2023).',
      '自加入欧盟（2013年7月1日；Ph3）起：米拉诺维奇与普连科维奇政府，萨格勒布地震（2020年），加入欧元区与申根区（2023年）。')],
    source=SC, reason='re-phased (§1a)')
PH[SLO] = d.rephase(SLO, [
    P(1991, 2004, 'Independence and transition', '独立与转型',
      'From the declaration of independence (1991): the Ten-Day War, the constitution of 1991, Drnovšek\'s governments and the market transition, until '
      'membership of NATO and the European Union (2004).',
      '自宣布独立（1991年）起：十日战争，1991年宪法，德尔诺夫舍克政府与市场转型，至加入北约与欧盟（2004年）止。'),
    P(2004, '', 'Slovenia in the European Union and NATO', '欧盟与北约中之斯洛文尼亚',
      'From accession to NATO and the European Union (2004; Ph3): the euro (2007), the EU presidency (2008), the banking crisis and the protests of 2012–2013, '
      'the alternation of Janša\'s and centre-left governments.',
      '自加入北约与欧盟（2004年；Ph3）起：欧元（2007年），欧盟轮值主席国（2008年），银行危机与2012—2013年抗议，扬沙与中左翼政府之轮替。')],
    source=SL, reason='re-phased (§1a)')
PH[MKD] = d.rephase(MKD, [
    P(1991, 2001, 'Independence and the name dispute', '独立与国名争端',
      'From the referendum of 1991: the constitution of 1991, the Greek embargo and the Interim Accord (1995), the attempt on Gligorov (1995), the Kosovo '
      'refugee crisis (1999), until the insurgency of 2001.',
      '自1991年公投起：1991年宪法，希腊禁运与《临时协议》（1995年），刺杀格利戈罗夫未遂（1995年），科索沃难民危机（1999年），至2001年叛乱止。'),
    P(2001, 2017, 'The Ohrid settlement and Gruevski\'s governments', '奥赫里德协议与格鲁埃夫斯基政府',
      'From the insurgency and the Ohrid Agreement (2001; Ph3): decentralisation, EU candidacy (2005), Gruevski\'s VMRO-DPMNE governments and "Skopje 2014", '
      'the wiretap scandal (2015), until the storming of parliament and Zaev\'s government (2017).',
      '自叛乱与《奥赫里德协议》（2001年；Ph3）起：地方分权，欧盟候选国（2005年），格鲁埃夫斯基之内部马其顿革命组织政府与“斯科普里2014”，窃听丑闻（2015年），至冲击议会与扎耶夫政府'
      '（2017年）止。'),
    P(2017, '', 'Prespa and NATO', '普雷斯帕与北约',
      'From Zaev\'s government (2017; Ph3): the Prespa Agreement and the new name (2019), NATO membership (2020), the Bulgarian veto, Mickoski\'s government '
      '(2024).',
      '自扎耶夫政府（2017年；Ph3）起：《普雷斯帕协议》与新国名（2019年），加入北约（2020年），保加利亚否决，米茨科斯基政府（2024年）。',
      short=('a period of its own: from Zaev\'s government and Prespa to the present', '独立时期：自扎耶夫政府与普雷斯帕至今'))],
    source=SMK, reason='re-phased (§1a)')
PH[BIH] = d.rephase(BIH, [
    P(1992, 1995, 'The Bosnian War', '波斯尼亚战争',
      'From independence (1992): the war against Republika Srpska and, in 1993–1994, the Croat forces; the siege of Sarajevo, the Washington Agreement and the '
      'Federation (1994), Srebrenica and the NATO bombing (1995), until the Dayton Agreement.',
      '自独立（1992年）起：对塞族共和国及1993—1994年对克族武装之战；萨拉热窝之围，《华盛顿协议》与联邦（1994年），斯雷布雷尼察与北约空袭（1995年），至《代顿协定》止。',
      short=('a rare short war phase: the war of 1992–1995, ended by the Dayton Agreement', '罕见之短战争阶段：1992—1995年战争，以《代顿协定》终')),
    P(1995, '', 'Dayton Bosnia and Herzegovina', '代顿体制下之波黑',
      'From the Dayton Agreement (1995; Ph3: the state of two entities): the High Representative\'s Bonn powers (1997), Brčko District (2000), the failed '
      'constitutional reforms (2006), EU candidacy (2022), the Republika Srpska crisis (2025).',
      '自《代顿协定》（1995年；Ph3：两实体之国家）起：高级代表之波恩权力（1997年），布尔奇科特区（2000年），宪法改革失败（2006年），欧盟候选国（2022年），塞族共和国危机（2025年）。')],
    source=SB, reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk_id(rid, s, e, wiki, ws='=', xen='', xzh='', src=None, sp=X, ep=X, cert=C, acting=F, wsname='WorldStatesmen', **f):
    global N_SET
    nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.set_ruler(rid, source=src or SY, start=str(s), end=str(e), start_precision=sp, end_precision=ep if e != '' else '', is_acting=acting,
                certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, role, title, en, zh, s, e, wiki, ws='=', xen='', xzh='', src=None, cert=C, sp=X, ep=X, acting=F, wsname='WorldStatesmen', **f):
    global N_ADD
    if wiki == '':
        nen, nzh = f'{wsname}: {D(ws)[0]}' + (f'. {xen}' if xen else ''), f'{wsname}：{D(ws)[1]}' + (f'。{xzh}' if xzh else '')
    else:
        nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.add_ruler(pid_, source=src or SY, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep if e != '' else '', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
CLIP_EN, CLIP_ZH = 'clipped to the span', '按时段截取'

# --- socialist Yugoslavia: 28 legacy rows, 15 added
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R020636', 1943, 1953, '1.12.1945–14.1.1953', '30.11.1943–14.1.1953', 'President of the Presidency of AVNOJ and of the Provisional People\'s Assembly from 4 '
         'December 1943 (enwiki biography), then of the Constituent Assembly\'s and the National Assembly\'s Presidium; de jure head of state from 1945. '
         'WorldStatesmen also lists Vidmar and Simić for two days (29 November – 1 December 1945, not entered)', '1943年12月4日起任反法西斯人民解放委员会主席团及临时人民议会主席团主席'
         '（英文维基传记），其后任制宪议会与国民议会主席团主席；1945年起为法理上之国家元首。WorldStatesmen另列维德马尔与西米奇两日（1945年11月29日—12月1日，不录）', {}),
        ('R020638', 1953, 1980, '14.1.1953–4.5.1980', '=', 'President for life from 1974; died in office', '1974年起为终身总统；在任内逝世', {}),
        ('R020640', 1980, 1980, '4.5.1980–15.5.1980', '=', 'The first president of the rotating Presidency, for the rest of the term on Tito\'s death', '轮值主席团首任主席，于铁托逝世后任满余期', {}),
        ('R020642', 1980, 1981, '15.5.1980–15.5.1981', '15.5.1980–16.5.1981', '', '', {}),
        ('R020644', 1981, 1982, '15.5.1981–15.5.1982', '16.5.1981–16.5.1982', '', '', {}),
        ('R020646', 1982, 1983, '15.5.1982–15.5.1983', '16.5.1982–16.5.1983', '', '', {}),
        ('R020648', 1983, 1984, '15.5.1983–15.5.1984', '16.5.1983–16.5.1984', '', '', {}),
        ('R020650', 1984, 1985, '15.5.1984–15.5.1985', '16.5.1984–16.5.1985', '', '', {}),
        ('R020652', 1985, 1986, '15.5.1985–15.5.1986', '16.5.1985–16.5.1986', '', '', {}),
        ('R020654', 1986, 1987, '15.5.1986–15.5.1987', '16.5.1986–16.5.1987', '', '', {}),
        ('R020656', 1987, 1988, '15.5.1987–15.5.1988', '16.5.1987–16.5.1988', '', '', {}),
        ('R020658', 1988, 1989, '15.5.1988–15.5.1989', '16.5.1988–16.5.1989', '', '', {}),
        ('R020660', 1989, 1990, '15.5.1989–15.5.1990', '16.5.1989–16.5.1990', '', '', {}),
        ('R020661', 1990, 1991, '15.5.1990–15.5.1991', '16.5.1990–16.5.1991', 'His successor Mesić was blocked by the Serbian bloc until 30 June 1991', '其继任者梅西奇遭塞尔维亚集团阻挠至1991年6月30日', {}),
        ('R020662', 1991, 1991, '30.6.1991–5.12.1991', '=', 'The Presidency\'s Serbian bloc treated Kostić as acting president from 3 October 1991 (WorldStatesmen); resigned on '
         '5 December 1991', '主席团之塞尔维亚集团自1991年10月3日起视科斯蒂奇为代理主席（WorldStatesmen）；1991年12月5日辞职', {}),
        ('R020663', 1991, 1992, '5.12.1991–15.6.1992', '3.10.1991–15.6.1992', 'Acting president installed by Serbia and Montenegro; ' + CLIP_EN + ' (the SFRY ended on 27 April '
         '1992; the continuation is a row of P01328)', '塞尔维亚与黑山所扶立之代理主席；' + CLIP_ZH + '（南斯拉夫社会主义联邦共和国于1992年4月27日终；其后之任期见P01328）', {'is_acting_': T}),
        ('R020637', 1943, 1980, '5.1.1939–4.5.1980', '=', 'General secretary of the Communist Party (the League of Communists from 1952), president of the League from 1966; '
         + CLIP_EN, '共产党（1952年起为共产主义者联盟）总书记，1966年起任联盟主席；' + CLIP_ZH, {}),
        ('R020639', 1980, 1980, '4.5.1980–20.10.1980', '23.10.1979–20.10.1980', 'President of the Presidency of the Central Committee; acting for Tito from 23 October 1979 '
         '(WorldStatesmen)', '中央主席团主席；1979年10月23日起代行铁托之职（WorldStatesmen）', {}),
        ('R020641', 1980, 1981, '20.10.1980–20.10.1981', '=', '', '', {}),
        ('R020643', 1981, 1982, '20.10.1981–29.6.1982', '=', '', '', {}),
        ('R020645', 1982, 1983, '29.6.1982–30.6.1983', '=', '', '', {}),
        ('R020647', 1983, 1984, '30.6.1983–26.6.1984', '=', '', '', {}),
        ('R020649', 1984, 1985, '26.6.1984–25.6.1985', '=', '', '', {}),
        ('R020651', 1985, 1986, '25.6.1985–28.6.1986', '=', '', '', {}),
        ('R020653', 1986, 1987, '28.6.1986–30.6.1987', '=', '', '', {}),
        ('R020655', 1987, 1988, '30.6.1987–30.6.1988', '=', '', '', {}),
        ('R020657', 1988, 1989, '30.6.1988–17.5.1989', '=', '', '', {}),
        ('R020659', 1989, 1990, '17.5.1989–17.5.1990', '=', 'The League gave up its leading role at its 14th Congress (January 1990); Grbović (3 days) and Ivanović led the '
         'remnant (not entered: no longer a ruling party)', '联盟于第十四次代表大会（1990年1月）放弃领导地位；格尔博维奇（三日）与伊万诺维奇领导其残部（不录：已非执政党）', {})]:
    acting = f.pop('is_acting_', F)
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SY, acting=acting, **f)
add(YU, HOS, PPR, 'Sejdo Bajramović', '塞伊多·巴伊拉莫维奇', 1991, 1991, '16.5.1991–30.6.1991', '=', 'Acting president of the Presidency (45 days) while the Serbian bloc '
    'blocked Mesić', '塞尔维亚集团阻挠梅西奇期间之代理主席团主席（45日）', src=SY, acting=T)
for en, zh, kw in [('Srđan Budisavljević', '斯尔詹·布迪萨夫列维奇', {}), ('Ante Mandić', '安特·曼迪奇', {}), ('Dušan Sernec', '杜尚·塞尔内茨', {})]:
    add(YU, REG, RGT, en, zh, 1945, 1945, '', '5.3.1945–29.11.1945', 'Royal regent under the Tito–Šubašić agreement, representing Peter II, who was prevented from '
        'returning; removed when the Constituent Assembly abolished the monarchy (29 November 1945). Not on the enwiki list', '依铁托—苏巴希奇协定代表无法回国之彼得二世之王室摄政；'
        '制宪议会废除君主制时去职（1945年11月29日）。英文维基列表未列', src=SY, cert=PR, **kw)
add(YU, HOG, NKOJ, 'Josip Broz Tito', '约瑟普·布罗兹·铁托', 1943, 1945, '30.11.1943–7.3.1945', '=', 'Appointed by AVNOJ\'s Presidium president of the NKOJ and Marshal '
    '(enwiki "Democratic Federal Yugoslavia"); the royal government in exile had its own prime ministers (Purić, Šubašić), not entered', '获反法西斯人民解放委员会主席团任命为民族解放委员会主席'
    '与元帅（英文维基“南斯拉夫民主联邦”）；流亡王国政府另有其首相（普里奇、苏巴希奇），不录', src=SY)
add(YU, HOG, PM, 'Josip Broz Tito', '约瑟普·布罗兹·铁托', 1945, 1963, '7.3.1945–29.6.1963', '7.3.1945–30.6.1963', 'Head of the merged government, styled president of the '
    'Federal Executive Council from 14 January 1953', '合并政府之首脑，1953年1月14日起称联邦执行委员会主席', src=SY)
for en, zh, s, e, wiki, ws, xe, xz in [
        ('Petar Stambolić', '彼得·斯坦博利奇', 1963, 1967, '29.6.1963–16.5.1967', '30.6.1963–19.5.1967', '', ''),
        ('Mika Špiljak', '米卡·什皮利亚克', 1967, 1969, '16.5.1967–18.5.1969', '19.5.1967–18.5.1969', '', ''),
        ('Mitja Ribičič', '米蒂亚·里比契奇', 1969, 1971, '18.5.1969–30.7.1971', '=', '', ''),
        ('Džemal Bijedić', '杰马尔·比耶迪奇', 1971, 1977, '30.7.1971–18.1.1977', '=', 'Killed in a plane crash', '死于空难'),
        ('Veselin Đuranović', '韦塞林·久拉诺维奇', 1977, 1982, '18.1.1977–16.5.1982', '15.3.1977–16.5.1982', 'WorldStatesmen lists four vice-presidents as acting council from 18 '
         'January to 15 March 1977 (not entered)', 'WorldStatesmen列四位副主席于1977年1月18日至3月15日代理（不录）'),
        ('Milka Planinc', '米尔卡·普拉宁茨', 1982, 1986, '16.5.1982–15.5.1986', '16.5.1982–16.5.1986', 'The first woman to head the government', '首位女性政府首脑'),
        ('Branko Mikulić', '布兰科·米库利奇', 1986, 1989, '15.5.1986–16.3.1989', '16.5.1986–16.3.1989', 'Resigned on 30 December 1988; Milosavljević and Zemljarič acted for '
         'him (WorldStatesmen; not entered)', '1988年12月30日辞职；米洛萨夫列维奇与泽姆利亚里奇代行（WorldStatesmen；不录）'),
        ('Ante Marković', '安特·马尔科维奇', 1989, 1991, '16.3.1989–20.12.1991', '16.3.1989–14.7.1992', 'Resigned on 20 December 1991; WorldStatesmen keeps him in office to '
         'July 1992 with Mitrović acting', '1991年12月20日辞职；WorldStatesmen列其在任至1992年7月，由米特罗维奇代理')]:
    add(YU, HOG, FEC, en, zh, s, e, wiki, ws, xe, xz, src=SY)
add(YU, HOG, FEC, 'Aleksandar Mitrović', '亚历山大·米特罗维奇', 1991, 1992, '20.12.1991–14.7.1992', '=', 'Acting prime minister installed by Serbia and Montenegro; '
    + CLIP_EN + ' (the continuation is a row of P01328)', '塞尔维亚与黑山所扶立之代理总理；' + CLIP_ZH + '（其后之任期见P01328）', src=SY, acting=T)

# --- the Federal Republic of Yugoslavia: 11 legacy rows, 4 added
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R023199', 1992, 1993, '15.6.1992–1.6.1993', '15.6.1992–31.5.1993', 'Removed by the federal assembly at Milošević\'s instigation; Radulović acted 24 days (not '
         'entered)', '在米洛舍维奇授意下为联邦议会罢免；拉杜洛维奇代理24日（不录）', {}),
        ('R023201', 1993, 1997, '25.6.1993–25.6.1997', '=', 'Božović acted 28 days after him (not entered)', '其后博若维奇代理28日（不录）', {}),
        ('R023203', 1997, 2000, '23.7.1997–7.10.2000', '=', 'Forced to step down after the revolution of 5 October 2000', '2000年10月5日革命后被迫下台', {}),
        ('R023206', 2000, 2003, '7.10.2000–7.3.2003', '8.10.2000–7.3.2003', 'The only president elected directly', '唯一经直选之总统', {}),
        ('R023388', 2003, 2006, '7.3.2003–3.6.2006', '7.3.2003–4.6.2006', 'President of Serbia and Montenegro, also chairman of the Council of Ministers (offices merged)',
         '塞尔维亚和黑山总统，兼任部长会议主席（两职合一）', {}),
        ('R023198', 1992, 1992, '20.12.1991–14.7.1992', '=', 'Acting prime minister installed by Serbia and Montenegro; ' + CLIP_EN, '塞尔维亚与黑山所扶立之代理总理；' + CLIP_ZH,
         {'is_acting_': T, 'title_id': FEC}),
        ('R023200', 1992, 1993, '14.7.1992–9.2.1993', '14.7.1992–2.3.1993', 'President of the Federal Government', '联邦政府主席', {}),
        ('R023202', 1993, 1998, '9.2.1993–19.5.1998', '2.3.1993–20.5.1998', '', '', {}),
        ('R023204', 1998, 2000, '19.5.1998–4.11.2000', '20.5.1998–4.11.2000', 'Resigned on 9 October 2000 after the revolution', '革命后于2000年10月9日辞职', {}),
        ('R023205', 2000, 2001, '4.11.2000–24.7.2001', '=', 'Resigned over Milošević\'s extradition to the ICTY', '因米洛舍维奇被引渡至前南刑庭而辞职', {}),
        ('R023207', 2001, 2003, '24.7.2001–7.3.2003', '24.7.2001–17.3.2003', '', '', {})]:
    acting = f.pop('is_acting_', F)
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SY, acting=acting, **f)
add(FRY, HOS, PPR, 'Branko Kostić', '布兰科·科斯蒂奇', 1992, 1992, '5.12.1991–15.6.1992', '3.10.1991–15.6.1992', 'Acting president of the Presidency, continued from the '
    'SFRY (row R020663) until Ćosić\'s election; ' + CLIP_EN, '代理主席团主席，自南斯拉夫社会主义联邦共和国延续（见R020663）至乔西奇当选；' + CLIP_ZH, src=SY, acting=T)
add(FRY, HOG, CCM, 'Svetozar Marović', '斯韦托扎尔·马罗维奇', 2003, 2006, '7.3.2003–3.6.2006', None, 'Chairman of the Council of Ministers as president of the State Union '
    '(offices merged; WorldStatesmen: the federal premiership abolished)', '以国家联盟总统身份兼任部长会议主席（两职合一；WorldStatesmen：联邦总理职位废除）', src=SY)
add(FRY, EFF, PRES, 'Slobodan Milošević', '斯洛博丹·米洛舍维奇', 1992, 1997, '11.1.1991–23.7.1997', '=', 'President of Serbia (enwiki "List of presidents of Serbia"); held '
    'real power over the federation, whose president he had removed in 1993, until he became federal president himself (row R023203); ' + CLIP_EN, '塞尔维亚总统（英文维基'
    '“塞尔维亚总统列表”）；掌控联邦之实权，1993年曾使联邦总统去职，至其本人出任联邦总统（见R023203）；' + CLIP_ZH, src=SY, cert=PR,
    wsname='WorldStatesmen (Serbian presidents)')

# --- the Republic of Serbia: 11 legacy rows, 2 added
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R023427', 2006, 2012, '5.6.2006–5.4.2012', '11.7.2004–5.4.2012', 'President of Serbia from 11 July 2004; ' + CLIP_EN, '2004年7月11日起任塞尔维亚总统；' + CLIP_ZH, {}),
        ('R023430', 2012, 2017, '31.5.2012–31.5.2017', '=', '', '', {}),
        ('R023433', 2017, 2026, '31.5.2017–27.9.2026', '=', 'Resigned to lead his party\'s list in the parliamentary election (news reports, 27 September 2026; WorldStatesmen '
         'misprints the start as 31 March)', '辞职以领衔其政党参加议会选举（新闻报道，2026年9月27日；WorldStatesmen误印就任日为3月31日）', {'source': ';'.join((SS, NW))}),
        ('R023426', 2006, 2008, '5.6.2006–7.7.2008', '3.3.2004–7.7.2008', 'Prime minister from 3 March 2004; ' + CLIP_EN, '2004年3月3日起任总理；' + CLIP_ZH, {}),
        ('R023428', 2008, 2012, '7.7.2008–27.7.2012', '=', '', '', {}),
        ('R023429', 2012, 2014, '27.7.2012–27.4.2014', '=', '', '', {}),
        ('R023431', 2014, 2017, '27.4.2014–31.5.2017', '=', 'Dačić acted 29 days after him (not entered)', '其后达契奇代理29日（不录）', {}),
        ('R023432', 2017, 2024, '29.6.2017–20.3.2024', '=', '', '', {}),
        ('R023434', 2024, 2024, '20.3.2024–2.5.2024', '=', 'Acting prime minister (43 days)', '代理总理（43日）', {'is_acting_': T}),
        ('R023435', 2024, 2025, '2.5.2024–16.4.2025', '=', 'Resigned after the Novi Sad protests', '诺维萨德抗议后辞职', {}),
        ('R023436', 2025, '', '16.4.2025–present', '=', 'In office (caretaker after the election of 25 October 2026)', '在任（2026年10月25日选举后为看守总理）', {})]:
    acting = f.pop('is_acting_', F)
    src_ = f.pop('source', SS)
    chk_id(rid, s, e, wiki, ws, xe, xz, src=src_, acting=acting, **f)
add(SRB, HOS, PRES, 'Slavica Đukić Dejanović', '斯拉维察·久基奇·德亚诺维奇', 2012, 2012, '5.4.2012–31.5.2012', '=', 'Acting president as Speaker (56 days)',
    '以议长身份代理总统（56日）', src=SS, acting=T)
add(SRB, HOS, PRES, 'Ana Brnabić', '安娜·布尔纳比奇', 2026, 2026, '27.9.2026–17.11.2026', '=', 'Acting president as Speaker (51 days), until the new assembly met; '
    'Aleksandar Čupić, elected Speaker on 19 November 2026, acts since then (under a month, not entered; news reports)', '以议长身份代理总统（51日），至新议会召开；'
    '2026年11月19日当选议长之亚历山大·丘皮奇自此代理（不足一月，不录；新闻报道）', src=';'.join((SS, NW)), acting=T)

# --- Montenegro: 12 legacy rows
for rid, s, e, wiki, ws, xe, xz in [
        ('R023416', 2006, 2018, '3.6.2006–20.5.2018', '22.5.2003–20.5.2018', 'President of Montenegro from 22 May 2003 (acting from 25 November 2002); ' + CLIP_EN,
         '2003年5月22日起任黑山总统（2002年11月25日起代理）；' + CLIP_ZH),
        ('R023421', 2018, 2023, '20.5.2018–20.5.2023', '=', '', ''),
        ('R023424', 2023, '', '20.5.2023–present', '=', '', ''),
        ('R023414', 2006, 2006, '3.6.2006–10.11.2006', '8.1.2003–10.11.2006', 'Prime minister from 8 January 2003; ' + CLIP_EN, '2003年1月8日起任总理；' + CLIP_ZH),
        ('R023415', 2006, 2008, '10.11.2006–29.2.2008', '=', '', ''),
        ('R023417', 2008, 2010, '29.2.2008–29.12.2010', '=', '', ''),
        ('R023418', 2010, 2012, '29.12.2010–4.12.2012', '=', '', ''),
        ('R023419', 2012, 2016, '4.12.2012–28.11.2016', '=', '', ''),
        ('R023420', 2016, 2020, '28.11.2016–4.12.2020', '=', '', ''),
        ('R023422', 2020, 2022, '4.12.2020–28.4.2022', '=', '', ''),
        ('R023423', 2022, 2023, '28.4.2022–31.10.2023', '=', '', ''),
        ('R023425', 2023, '', '31.10.2023–present', '=', '', '')]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SM)

# --- Kosovo: 15 legacy rows
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R023455', 2008, 2010, '17.2.2008–27.9.2010', '10.2.2006–27.9.2010', 'President of Kosovo under UNMIK from 10 February 2006; ' + CLIP_EN + '; resigned after a court ruling',
         '2006年2月10日起任联合国科索沃特派团下之科索沃总统；' + CLIP_ZH + '；法院裁决后辞职', {}),
        ('R023457', 2010, 2011, '27.9.2010–22.2.2011', '=', 'Acting president as Speaker (148 days); again for three days in April 2011 (not entered)', '以议长身份代理总统（148日）；'
         '2011年4月再代理三日（不录）', {'is_acting_': T}),
        ('R023458', 2011, 2011, '22.2.2011–4.4.2011', '22.2.2011–30.3.2011', 'Election annulled by the Constitutional Court', '当选被宪法法院宣布无效', {}),
        ('R023459', 2011, 2016, '7.4.2011–7.4.2016', '=', '', '', {}),
        ('R023461', 2016, 2020, '7.4.2016–5.11.2020', '=', 'Resigned on his indictment by the Kosovo Specialist Chambers', '因被科索沃专门分庭起诉而辞职', {}),
        ('R023464', 2020, 2021, '5.11.2020–22.3.2021', '=', 'Acting president as Speaker (137 days); Konjufca acted 13 days after her (not entered)', '以议长身份代理总统（137日）；'
         '其后孔尤夫察代理13日（不录）', {'is_acting_': T}),
        ('R023466', 2021, 2026, '4.4.2021–4.4.2026', '=', '', '', {}),
        ('R023468', 2026, 2026, '4.4.2026–7.10.2026', '=', 'Acting president as Speaker (186 days) during the deadlock', '僵局期间以议长身份代理总统（186日）', {'is_acting_': T}),
        ('R023918', 2026, '', '7.10.2026–present', '=', 'Elected by the Assembly minutes after the constitutional deadline (news reports)', '于宪法期限届满数分钟后由议会选出（新闻报道）',
         {'source': ';'.join((SK, NW))}),
        ('R023456', 2008, 2014, '17.2.2008–9.12.2014', '9.1.2008–9.12.2014', 'Prime minister from 9 January 2008; ' + CLIP_EN, '2008年1月9日起任总理；' + CLIP_ZH, {}),
        ('R023460', 2014, 2017, '9.12.2014–9.9.2017', '=', '', '', {}),
        ('R023462', 2017, 2020, '9.9.2017–3.2.2020', '=', '', '', {}),
        ('R023463', 2020, 2020, '3.2.2020–3.6.2020', '=', 'Ousted by a vote of no confidence', '遭不信任投票罢免', {}),
        ('R023465', 2020, 2021, '3.6.2020–22.3.2021', '=', '', '', {}),
        ('R023467', 2021, '', '22.3.2021–present', '=', 'Re-elected in 2025 and 2026 after the snap elections', '2025与2026年提前选举后连任', {})]:
    acting = f.pop('is_acting_', F)
    src_ = f.pop('source', SK)
    chk_id(rid, s, e, wiki, ws, xe, xz, src=src_, acting=acting, **f)

# --- Croatia: 17 legacy rows
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R023021', 1991, 1999, '30.5.1990–10.12.1999', '25.7.1990–10.12.1999', 'President of the Presidency of SR Croatia from 30 May 1990, president of the republic from the '
         'constitution of 22 December 1990; incapacitated from 26 November 1999 and died in office; ' + CLIP_EN, '1990年5月30日起任克罗地亚社会主义共和国主席团主席，1990年12月22日宪法后'
         '任共和国总统；1999年11月26日起丧失行为能力，在任内逝世；' + CLIP_ZH, {}),
        ('R023025', 1999, 2000, '10.12.1999–2.2.2000', '26.11.1999–2.2.2000', 'Acting president as Speaker; Tomčić acted 16 days after him (not entered)', '以议长身份代理总统；'
         '其后托姆契奇代理16日（不录）', {'is_acting_': T}),
        ('R023027', 2000, 2010, '19.2.2000–18.2.2010', '18.2.2000–18.2.2010', '', '', {}),
        ('R023030', 2010, 2015, '19.2.2010–18.2.2015', '18.2.2010–18.2.2015', '', '', {}),
        ('R023032', 2015, 2020, '19.2.2015–18.2.2020', '18.2.2015–18.2.2020', '', '', {}),
        ('R023035', 2020, '', '19.2.2020–present', '18.2.2020–present', 'Re-elected in 2025', '2025年连任', {}),
        ('R023019', 1991, 1991, '24.8.1990–17.7.1991', '=', 'Prime minister from 24 August 1990; ' + CLIP_EN, '1990年8月24日起任总理；' + CLIP_ZH, {}),
        ('R023020', 1991, 1992, '17.7.1991–12.8.1992', '=', 'Government of national unity', '民族团结政府', {}),
        ('R023022', 1992, 1993, '12.8.1992–3.4.1993', '=', '', '', {}),
        ('R023023', 1993, 1995, '3.4.1993–7.11.1995', '=', '', '', {}),
        ('R023024', 1995, 2000, '7.11.1995–27.1.2000', '=', '', '', {}),
        ('R023026', 2000, 2003, '27.1.2000–23.12.2003', '=', '', '', {}),
        ('R023028', 2003, 2009, '23.12.2003–6.7.2009', '=', '', '', {}),
        ('R023029', 2009, 2011, '6.7.2009–23.12.2011', '=', '', '', {}),
        ('R023031', 2011, 2016, '23.12.2011–22.1.2016', '=', '', '', {}),
        ('R023033', 2016, 2016, '22.1.2016–19.10.2016', '=', '', '', {}),
        ('R023034', 2016, '', '19.10.2016–present', '=', '', '', {})]:
    acting = f.pop('is_acting_', F)
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SC, acting=acting, **f)

# --- Slovenia: 19 legacy rows
for rid, s, e, wiki, ws, xe, xz in [
        ('R023135', 1991, 2002, '10.5.1990–22.12.2002', '10.5.1990–22.12.2002', 'President of the Presidency from 10 May 1990 (to 23 December 1991 in enwiki, to 23 December '
         '1992 in WorldStatesmen), then president; ' + CLIP_EN, '1990年5月10日起任主席团主席（英文维基至1991年12月23日，WorldStatesmen至1992年12月23日），其后任总统；' + CLIP_ZH),
        ('R023140', 2002, 2007, '22.12.2002–23.12.2007', '23.12.2002–22.12.2007', '', ''),
        ('R023142', 2007, 2012, '23.12.2007–22.12.2012', '=', '', ''),
        ('R023145', 2012, 2022, '22.12.2012–22.12.2022', '23.12.2012–22.12.2022', '', ''),
        ('R023150', 2022, '', '23.12.2022–present', '=', '', ''),
        ('R023134', 1991, 1992, '16.5.1990–14.5.1992', '=', 'Chairman of the Executive Council from 16 May 1990, prime minister from 23 January 1992 (WorldStatesmen); ' + CLIP_EN,
         '1990年5月16日起任执行委员会主席，1992年1月23日起任总理（WorldStatesmen）；' + CLIP_ZH),
        ('R023136', 1992, 2000, '14.5.1992–7.6.2000', '=', 'Three cabinets', '三届内阁'),
        ('R023137', 2000, 2000, '7.6.2000–30.11.2000', '=', '', ''),
        ('R023138', 2000, 2002, '30.11.2000–19.12.2002', '=', 'Elected president (2002)', '当选总统（2002年）'),
        ('R023139', 2002, 2004, '19.12.2002–3.12.2004', '=', '', ''),
        ('R023141', 2004, 2008, '3.12.2004–21.11.2008', '=', '', ''),
        ('R023143', 2008, 2012, '21.11.2008–10.2.2012', '=', '', ''),
        ('R023144', 2012, 2013, '10.2.2012–20.3.2013', '=', 'Ousted by a vote of no confidence', '遭不信任投票罢免'),
        ('R023146', 2013, 2014, '20.3.2013–18.9.2014', '=', '', ''),
        ('R023147', 2014, 2018, '18.9.2014–13.9.2018', '=', '', ''),
        ('R023148', 2018, 2020, '13.9.2018–13.3.2020', '13.9.2018–3.3.2020', '', ''),
        ('R023149', 2020, 2022, '13.3.2020–1.6.2022', '3.3.2020–25.5.2022', '', ''),
        ('R023151', 2022, 2026, '1.6.2022–4.6.2026', '25.5.2022–22.5.2026', 'WorldStatesmen dates the change from parliament\'s vote on the prime minister (22 May 2026), enwiki from '
         'the new government (4 June 2026)', 'WorldStatesmen以议会选举总理之日（2026年5月22日）为交接，英文维基以新政府就职（2026年6月4日）为准'),
        ('R023152', 2026, '', '4.6.2026–present', '22.5.2026–present', 'Elected by parliament on 22 May 2026; his government took office on 4 June 2026 (gov.si)', '2026年5月22日'
         '获议会选举；其政府于2026年6月4日就职（斯洛文尼亚政府网）')]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SL if rid != 'R023152' else ';'.join((SL, NW)))

# --- North Macedonia: 23 legacy rows
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R023112', 1991, 1995, '27.1.1991–4.10.1995', '27.1.1991–19.11.1999', 'President of SR Macedonia from 27 January 1991, of the independent republic from 8 September 1991; '
         'gravely injured in the car bomb of 3 October 1995', '1991年1月27日起任马其顿社会主义共和国主席，1991年9月8日起任独立共和国总统；1995年10月3日汽车炸弹中重伤', {}),
        ('R023114', 1995, 1996, '4.10.1995–10.1.1996', '4.10.1995–17.11.1995', 'Acting president as Speaker', '以议长身份代理总统', {'is_acting_': T}),
        ('R023115', 1996, 1999, '10.1.1996–19.11.1999', '27.1.1991–19.11.1999', 'Resumed office; Klimovski acted 26 days after him (not entered)', '复任；其后克利莫夫斯基代理26日'
         '（不录）', {}),
        ('R023117', 1999, 2004, '15.12.1999–26.2.2004', '=', 'Killed in a plane crash', '死于空难', {}),
        ('R023119', 2004, 2004, '26.2.2004–12.5.2004', '=', 'Acting president as Speaker (76 days)', '以议长身份代理总统（76日）', {'is_acting_': T}),
        ('R023122', 2004, 2009, '12.5.2004–12.5.2009', '=', '', '', {}),
        ('R023124', 2009, 2019, '12.5.2009–12.5.2019', '=', '', '', {}),
        ('R023127', 2019, 2024, '12.5.2019–12.5.2024', '=', '', '', {}),
        ('R023132', 2024, '', '12.5.2024–present', '=', '', '', {}),
        ('R023111', 1991, 1992, '20.3.1991–4.9.1992', '=', '', '', {}),
        ('R023113', 1992, 1998, '4.9.1992–30.11.1998', '=', '', '', {}),
        ('R023116', 1998, 2002, '30.11.1998–1.11.2002', '=', '', '', {}),
        ('R023118', 2002, 2004, '1.11.2002–12.5.2004', '=', 'Elected president; Šekerinska acted twice for under a month (2004, not entered)', '当选总统；舍克林斯卡两度代理均不足一月'
         '（2004年，不录）', {}),
        ('R023120', 2004, 2004, '2.6.2004–18.11.2004', '=', '', '', {}),
        ('R023121', 2004, 2006, '12.12.2004–26.8.2006', '17.12.2004–27.8.2006', '', '', {}),
        ('R023123', 2006, 2016, '26.8.2006–18.1.2016', '27.8.2006–18.1.2016', '', '', {}),
        ('R023125', 2016, 2017, '18.1.2016–31.5.2017', '=', 'Caretaker before the elections of 2016', '2016年选举前之看守总理', {}),
        ('R023126', 2017, 2020, '31.5.2017–3.1.2020', '=', '', '', {}),
        ('R023128', 2020, 2020, '3.1.2020–30.8.2020', '=', 'Caretaker', '看守总理', {}),
        ('R023129', 2020, 2022, '30.8.2020–16.1.2022', '=', '', '', {}),
        ('R023130', 2022, 2024, '16.1.2022–28.1.2024', '=', '', '', {}),
        ('R023131', 2024, 2024, '28.1.2024–23.6.2024', '=', 'Caretaker before the elections of 2024; the first Albanian prime minister', '2024年选举前之看守总理；首位阿尔巴尼亚族总理', {}),
        ('R023133', 2024, '', '23.6.2024–present', '=', '', '', {})]:
    acting = f.pop('is_acting_', F)
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SMK, acting=acting, **f)

# --- Bosnia and Herzegovina: 63 legacy rows, 1 added
BH_HOS = [
    ('R023189', 1992, 1996, '3.3.1992–5.10.1996', '20.12.1990–14.12.1995', 'President of the Presidency of the Republic from 20 December 1990 (WorldStatesmen); ' + CLIP_EN,
     '1990年12月20日起任共和国主席团主席（WorldStatesmen）；' + CLIP_ZH),
    ('R023307', 1996, 1998, '5.10.1996–13.10.1998', '14.12.1995–13.10.1998', 'Chairman of the Dayton Presidency', '代顿体制主席团主席'),
    ('R023310', 1998, 1999, '13.10.1998–15.6.1999', '=', '', ''), ('R023311', 1999, 2000, '15.6.1999–14.2.2000', '=', '', ''),
    ('R023313', 2000, 2000, '14.2.2000–14.10.2000', '=', '', ''), ('R023315', 2000, 2001, '14.10.2000–14.6.2001', '=', '', ''),
    ('R023318', 2001, 2002, '14.6.2001–14.2.2002', '=', '', ''), ('R023320', 2002, 2002, '14.2.2002–28.10.2002', '=', '', ''),
    ('R023322', 2002, 2003, '28.10.2002–2.4.2003', '=', 'Resigned over the Orao affair; Čović acted 8 days (not entered)', '因奥拉奥事件辞职；乔维奇代理8日（不录）'),
    ('R023324', 2003, 2003, '10.4.2003–27.6.2003', '=', '', ''), ('R023325', 2003, 2004, '27.6.2003–28.2.2004', '=', '', ''),
    ('R023326', 2004, 2004, '28.2.2004–28.10.2004', '=', '', ''), ('R023327', 2004, 2005, '28.10.2004–28.6.2005', '=', '', ''),
    ('R023328', 2005, 2006, '28.6.2005–28.2.2006', '=', '', ''), ('R023329', 2006, 2006, '28.2.2006–6.11.2006', '=', '', ''),
    ('R023330', 2006, 2007, '6.11.2006–6.7.2007', '=', '', ''), ('R023331', 2007, 2008, '6.7.2007–6.3.2008', '=', '', ''),
    ('R023333', 2008, 2008, '6.3.2008–6.11.2008', '=', '', ''), ('R023334', 2008, 2009, '6.11.2008–6.7.2009', '=', '', ''),
    ('R023335', 2009, 2010, '6.7.2009–6.3.2010', '=', '', ''), ('R023336', 2010, 2010, '6.3.2010–10.11.2010', '=', '', ''),
    ('R023337', 2010, 2011, '10.11.2010–10.7.2011', '=', '', ''), ('R023338', 2011, 2012, '10.7.2011–10.3.2012', '=', '', ''),
    ('R023339', 2012, 2012, '10.3.2012–10.11.2012', '=', '', ''), ('R023340', 2012, 2013, '10.11.2012–10.7.2013', '=', '', ''),
    ('R023342', 2013, 2014, '10.7.2013–10.3.2014', '=', '', ''), ('R023343', 2014, 2014, '10.3.2014–17.11.2014', '=', '', ''),
    ('R023344', 2014, 2015, '17.11.2014–17.7.2015', '=', '', ''), ('R023345', 2015, 2016, '17.7.2015–17.3.2016', '=', '', ''),
    ('R023347', 2016, 2016, '17.3.2016–17.11.2016', '=', '', ''), ('R023348', 2016, 2017, '17.11.2016–17.7.2017', '=', '', ''),
    ('R023349', 2017, 2018, '17.7.2017–17.3.2018', '=', '', ''), ('R023350', 2018, 2018, '17.3.2018–20.11.2018', '=', '', ''),
    ('R023351', 2018, 2019, '20.11.2018–20.7.2019', '=', '', ''), ('R023352', 2019, 2020, '20.7.2019–20.3.2020', '=', '', ''),
    ('R023354', 2020, 2020, '20.3.2020–20.11.2020', '=', '', ''), ('R023355', 2020, 2021, '20.11.2020–20.7.2021', '=', '', ''),
    ('R023356', 2021, 2022, '20.7.2021–20.3.2022', '=', '', ''), ('R023357', 2022, 2022, '20.3.2022–16.11.2022', '=', '', ''),
    ('R023358', 2022, 2023, '16.11.2022–16.7.2023', '=', '', ''), ('R023359', 2023, 2024, '16.7.2023–16.3.2024', '=', '', ''),
    ('R023361', 2024, 2024, '16.3.2024–16.11.2024', '=', '', ''), ('R023362', 2024, 2025, '16.11.2024–16.7.2025', '=', '', ''),
    ('R023363', 2025, 2026, '16.7.2025–16.3.2026', '=', '', ''),
    ('R023364', 2026, 2026, '16.3.2026–16.11.2026', '=', 'The rotation ended with the new Presidency elected in October 2026 (news reports)', '轮值随2026年10月选出之新主席团而止（新闻报道）')]
for rid, s, e, wiki, ws, xe, xz in BH_HOS:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SB if rid != 'R023364' else ';'.join((SB, NW)))
add(BIH, HOS, 'title.chairman_of_the_presidency', 'Željka Cvijanović', '热利卡·茨维亚诺维奇', 2026, '', '16.11.2026–present', '=', 'Chair of the Presidency elected in October '
    '2026, for the first eight months of the term (third time as chair; news reports)', '2026年10月选出之主席团主席，任期首八个月（第三度任主席；新闻报道）', src=';'.join((SB, NW)))
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R023187', 1992, 1992, '3.3.1992–9.11.1992', '20.12.1990–10.11.1992', 'Prime minister from 20 December 1990; ' + CLIP_EN, '1990年12月20日起任总理；' + CLIP_ZH, {}),
        ('R023188', 1992, 1993, '9.11.1992–25.10.1993', '10.11.1992–25.10.1993', '', '', {}),
        ('R023190', 1993, 1996, '25.10.1993–30.1.1996', '=', '', '', {}),
        ('R023306', 1996, 1997, '30.1.1996–3.1.1997', '=', 'Prime minister of the Republic before the first Council of Ministers', '首届部长会议前之共和国总理', {'title_id': PM}),
        ('R023309', 1997, 2000, '3.1.1997–6.6.2000', '=', 'Co-chairman of the Council of Ministers with a Serb co-chairman (Bosić, then Mihajlović)', '与塞族共同主席（博西奇，后为米哈伊洛维奇）'
         '共任部长会议共同主席', {}),
        ('R023308', 1997, 1999, '3.1.1997–3.2.1999', '=', 'Co-chairman with Silajdžić', '与西莱季奇共任共同主席', {}),
        ('R023312', 1999, 2000, '3.2.1999–6.6.2000', '=', 'Co-chairman with Silajdžić', '与西莱季奇共任共同主席', {}),
        ('R023314', 2000, 2000, '6.6.2000–18.10.2000', '=', 'The first single chairman', '首位单一主席', {}),
        ('R023316', 2000, 2001, '18.10.2000–22.2.2001', '=', '', '', {}),
        ('R023317', 2001, 2001, '22.2.2001–18.7.2001', '=', '', '', {}),
        ('R023319', 2001, 2002, '18.7.2001–15.3.2002', '=', '', '', {}),
        ('R023321', 2002, 2002, '15.3.2002–23.12.2002', '=', '', '', {}),
        ('R023323', 2002, 2007, '23.12.2002–11.1.2007', '=', '', '', {}),
        ('R023332', 2007, 2012, '11.1.2007–12.1.2012', '=', '', '', {}),
        ('R023341', 2012, 2015, '12.1.2012–31.3.2015', '12.1.2012–11.2.2015', '', '', {}),
        ('R023346', 2015, 2019, '31.3.2015–23.12.2019', '11.2.2015–5.12.2019', 'The two lists date the changes from appointment (WorldStatesmen) or confirmation (enwiki)',
         '两列表分别以任命（WorldStatesmen）或确认（英文维基）定交接日', {}),
        ('R023353', 2019, 2023, '23.12.2019–25.1.2023', '5.12.2019–28.12.2022', '', '', {}),
        ('R023360', 2023, '', '25.1.2023–present', '28.12.2022–present', '', '', {})]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SB, **f)

# --- Republika Srpska: 7 rows added (D1 a)
for en, zh, s, e, ws, xe, xz in [('Biljana Plavšić', '比利亚娜·普拉夫希奇', 1992, 1992, '28.2.1992–12.5.1992', 'Acting president with Koljević as the two Serb members of the Bosnian '
                                  'Presidency, until the assembly made Karadžić president of the Presidency', '与科列维奇以波黑主席团两名塞族成员身份共同代理总统，至议会推卡拉季奇为主席团主席'),
                                 ('Nikola Koljević', '尼古拉·科列维奇', 1992, 1992, '28.2.1992–12.5.1992', 'Acting president with Plavšić', '与普拉夫希奇共同代理总统')]:
    add(RS, HOS, PRES, en, zh, s, e, '', ws, xe, xz, src=SB, cert=PR, acting=T)
add(RS, HOS, PRES, 'Radovan Karadžić', '拉多万·卡拉季奇', 1992, 1995, '1992–1995', '12.5.1992–19.7.1996', 'President of the Presidency to 17 December 1992, then president; '
    'resigned under international pressure (19 July 1996); ' + CLIP_EN + '; convicted of genocide by the ICTY', '至1992年12月17日任主席团主席，其后任总统；迫于国际压力辞职'
    '（1996年7月19日）；' + CLIP_ZH + '；被前南刑庭判犯种族灭绝罪', src=SB, wsname='WorldStatesmen', alt_name_en='', alt_name_zh='')
for en, zh, s, e, wiki, ws, xe, xz in [('Branko Đerić', '布兰科·杰里奇', 1992, 1993, '1992–1993', '22.4.1992–20.1.1993', '', ''),
                                       ('Vladimir Lukić', '弗拉迪米尔·卢基奇', 1993, 1994, '1993–1994', '20.1.1993–18.8.1994', '', ''),
                                       ('Dušan Kozić', '杜尚·科齐奇', 1994, 1995, '1994–1995', '18.8.1994–16.10.1995', '', ''),
                                       ('Rajko Kasagić', '拉伊科·卡萨吉奇', 1995, 1995, '1995', '16.10.1995–18.5.1996', CLIP_EN, CLIP_ZH)]:
    add(RS, HOG, PM, en, zh, s, e, wiki, ws, xe, xz, src=SB, wsname='WorldStatesmen')
# (the enwiki "lists" for Republika Srpska are the infobox years; the dates follow WorldStatesmen)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
OLD = (YU, FRY, MNE, SRB, KOS, CRO, SLO, MKD, BIH)
ALL = (YU, FRY, SRB, MNE, KOS, CRO, SLO, MKD, BIH, RS)
SRC = {YU: SY, FRY: SY, SRB: SS, MNE: SM, KOS: SK, CRO: SC, SLO: SL, MKD: SMK, BIH: SB, RS: SB}
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])

for pid_, s, e, val, nen, nzh, cert in [
        (YU, 1943, 1945, 'gov.provisional', 'AVNOJ and the NKOJ as provisional legislature and government, merged with the royal government under regents (March 1945)',
         '反法西斯人民解放委员会与民族解放委员会为临时立法与政府机构，1945年3月与王国政府合并并设摄政', C),
        (YU, 1945, 1990, 'gov.party.communist', 'The Communist Party (the League of Communists from 1952) as the only party; Tito president 1953–1980, then the collective '
         'Presidency', '共产党（1952年起为共产主义者联盟）为唯一政党；1953—1980年铁托任总统，其后为集体主席团', C),
        (YU, 1990, 1992, 'gov.rep.directorial', 'The collective Presidency of the republics and provinces and the federal government, after the League of Communists broke up '
         '(January 1990)', '南共联盟解体（1990年1月）后由各共和国与自治省组成之集体主席团及联邦政府执政', PR),
        (FRY, 1992, 2000, 'gov.auth', 'A federal parliamentary republic in form, ruled by Milošević and his Socialist Party with control of the police and media, through '
         'contested elections', '形式上为联邦议会共和制，由米洛舍维奇及其社会党掌控警察与媒体，经由有争议之选举统治', PR),
        (FRY, 2000, 2006, 'gov.rep.parliamentary', 'A federal, from 2003 confederal, parliamentary republic after the revolution of 5 October 2000', '2000年10月5日革命后之联邦'
         '（2003年起为邦联式）议会共和制', C),
        (SRB, 2006, '', 'gov.rep.parliamentary', 'A parliamentary republic with a directly elected president (constitution of 2006)', '设直选总统之议会共和制（2006年宪法）', C),
        (MNE, 2006, '', 'gov.rep.parliamentary', 'A parliamentary republic with a directly elected president (constitution of 2007)', '设直选总统之议会共和制（2007年宪法）', C),
        (KOS, 2008, '', 'gov.rep.parliamentary', 'A parliamentary republic with a president elected by the Assembly (constitution of 2008)', '总统由议会选举之议会共和制（2008年宪法）', C),
        (CRO, 1991, 2000, 'gov.rep.semi_presidential', 'The constitution of 1990: a strong directly elected president', '1990年宪法：权力强大之直选总统', C),
        (CRO, 2000, '', 'gov.rep.parliamentary', 'A parliamentary system from the constitutional amendments of November 2000', '2000年11月修宪后之议会制', C),
        (SLO, 1991, '', 'gov.rep.parliamentary', 'A parliamentary republic (constitution of 1991)', '议会共和制（1991年宪法）', C),
        (MKD, 1991, '', 'gov.rep.parliamentary', 'A parliamentary republic with a directly elected president (constitution of 1991)', '设直选总统之议会共和制（1991年宪法）', C),
        (BIH, 1992, '', 'gov.rep.directorial', 'A collective Presidency (seven members to 1996, three under the Dayton constitution) with a parliamentary government',
         '集体主席团（1996年前七人，代顿宪法下三人）与议会制政府', C),
        (RS, 1992, 1995, 'gov.rep.parliamentary', 'A unitary republic with an assembly and a president (enwiki: parliamentary republic), dominated by the Serb Democratic Party',
         '设议会与总统之单一制共和国（英文维基：议会共和制），由塞尔维亚民主党主导', PR)]:
    A(pid_, 'government_type', val, '', s, e, nen, nzh, cert=cert)
A(YU, 'ideology', 'ideo.marxism_leninism', 'official', 1945, 1990, 'Marxism–Leninism in the Titoist form of workers\' self-management and non-alignment',
  '以工人自治与不结盟为特征之铁托主义马克思列宁主义')

REL = [
    (YU, 1943, 1992, 'rel.eastern_orthodoxy', 'majority', 'Orthodox Christians about half of the population (WorldStatesmen, 1990); no state religion', '东正教徒约占人口半数'
     '（WorldStatesmen，1990年）；无国教'),
    (YU, 1943, 1992, 'rel.catholicism', 'major', 'Catholics about 30% (1990)', '天主教徒约30%（1990年）'),
    (YU, 1943, 1992, 'rel.islam', 'small', 'Muslims about 9% (1990)', '穆斯林约9%（1990年）'),
    (FRY, 1992, 2006, 'rel.eastern_orthodoxy', 'majority', 'Serbian Orthodox 62.6% (WorldStatesmen, 1995)', '塞尔维亚东正教62.6%（WorldStatesmen，1995年）'),
    (FRY, 1992, 2006, 'rel.islam', 'minor', 'Muslims 19% (1995), mostly Kosovo Albanians and Bosniaks of the Sandžak', '穆斯林19%（1995年），多为科索沃阿尔巴尼亚人与桑贾克之波什尼亚克人'),
    (SRB, 2006, '', 'rel.eastern_orthodoxy', 'predominant', 'Serbian Orthodox 81% (census of 2022); no state religion', '塞尔维亚东正教81%（2022年人口普查）；无国教'),
    (MNE, 2006, '', 'rel.eastern_orthodoxy', 'majority', 'Orthodox about 72% (census of 2011)', '东正教约72%（2011年人口普查）'),
    (MNE, 2006, '', 'rel.islam', 'minor', 'Muslims about 19% (2011)', '穆斯林约19%（2011年）'),
    (KOS, 2008, '', 'rel.sunni_islam', 'predominant', 'Muslims 95.6% (census of 2011, without the north); a secular state', '穆斯林95.6%（2011年人口普查，不含北部）；世俗国家'),
    (CRO, 1991, '', 'rel.catholicism', 'majority', 'Catholics 79% (census of 2021; 86% in 2001); no state religion', '天主教徒79%（2021年人口普查；2001年为86%）；无国教'),
    (SLO, 1991, '', 'rel.catholicism', 'majority', 'Catholics 57.8% (census of 2002)', '天主教徒57.8%（2002年人口普查）'),
    (MKD, 1991, '', 'rel.eastern_orthodoxy', 'majority', 'Orthodox 64.8% (census of 2002; 46.1% declared in 2021)', '东正教64.8%（2002年人口普查；2021年申报46.1%）'),
    (MKD, 1991, '', 'rel.islam', 'major', 'Muslims 33.3% (2002), mostly Albanians', '穆斯林33.3%（2002年），多为阿尔巴尼亚人'),
    (BIH, 1992, '', 'rel.islam', 'majority', 'Muslims 50.7% (census of 2013)', '穆斯林50.7%（2013年人口普查）'),
    (BIH, 1992, '', 'rel.eastern_orthodoxy', 'major', 'Orthodox 30.7% (2013)', '东正教30.7%（2013年）'),
    (BIH, 1992, '', 'rel.catholicism', 'minor', 'Catholics 15.2% (2013)', '天主教15.2%（2013年）'),
    (RS, 1992, 1995, 'rel.eastern_orthodoxy', 'predominant', 'Serbian Orthodox, after the expulsion of most non-Serbs', '塞尔维亚东正教，多数非塞族居民被驱逐之后')]
for pid_, s, e, val, role, nen, nzh in REL:
    A(pid_, 'religion', val, role, s, e, nen, nzh, cert=PR)
LANG = [
    (YU, 1943, 1992, 'lang.serbo_croatian', 'Serbo-Croatian, the language of the federal institutions and the army', '塞尔维亚—克罗地亚语，联邦机构与军队之语言'),
    (YU, 1943, 1992, 'lang.slovene', 'Slovene, official in Slovenia and in the federation', '斯洛文尼亚语，斯洛文尼亚及联邦之官方语言'),
    (YU, 1943, 1992, 'lang.macedonian', 'Macedonian, codified in 1945, official in Macedonia and in the federation', '马其顿语，1945年规范化，马其顿及联邦之官方语言'),
    (FRY, 1992, 2006, 'lang.serbo_croatian', 'Serbian in the Ekavian and Ijekavian forms (constitution of 1992)', '埃卡维与伊耶卡维两种形式之塞尔维亚语（1992年宪法）'),
    (SRB, 2006, '', 'lang.serbo_croatian', 'Serbian in Cyrillic (constitution of 2006); minority languages in Vojvodina', '西里尔字母之塞尔维亚语（2006年宪法）；伏伊伏丁那另有少数民族语言'),
    (MNE, 2006, '', 'lang.serbo_croatian', 'Montenegrin (constitution of 2007), with Serbian, Bosnian, Croatian and Albanian in official use', '黑山语（2007年宪法），塞尔维亚语、波斯尼亚语、'
     '克罗地亚语与阿尔巴尼亚语亦正式使用'),
    (KOS, 2008, '', 'lang.albanian', 'Albanian, official with Serbian (constitution of 2008)', '阿尔巴尼亚语，与塞尔维亚语同为官方语言（2008年宪法）'),
    (KOS, 2008, '', 'lang.serbo_croatian', 'Serbian, official with Albanian', '塞尔维亚语，与阿尔巴尼亚语同为官方语言'),
    (CRO, 1991, '', 'lang.serbo_croatian', 'Croatian', '克罗地亚语'),
    (SLO, 1991, '', 'lang.slovene', 'Slovene; Italian and Hungarian in the minority areas', '斯洛文尼亚语；少数民族地区另用意大利语与匈牙利语'),
    (MKD, 1991, '', 'lang.macedonian', 'Macedonian in Cyrillic', '西里尔字母之马其顿语'),
    (BIH, 1992, '', 'lang.serbo_croatian', 'Bosnian, Croatian and Serbian', '波斯尼亚语、克罗地亚语与塞尔维亚语'),
    (RS, 1992, 1995, 'lang.serbo_croatian', 'Serbian', '塞尔维亚语')]
for pid_, s, e, val, nen, nzh in LANG:
    A(pid_, 'language', val, 'official', s, e, nen, nzh)
A(MKD, 'language', 'lang.albanian', 'official', 2019, '', 'Albanian, co-official throughout the country under the language law in force from January 2019 (locally from the Ohrid '
  'Agreement)', '阿尔巴尼亚语，依2019年1月生效之语言法在全国为共同官方语言（《奥赫里德协议》后已在地方使用）', cert=PR)
ETH = [
    (YU, 1943, 1992, 'eth.serb', 'major', 'Serbs 36.3% (census of 1981, WorldStatesmen)', '塞尔维亚人36.3%（1981年人口普查，WorldStatesmen）'),
    (YU, 1943, 1992, 'eth.croat', 'minor', 'Croats 19.7% (1981)', '克罗地亚人19.7%（1981年）'),
    (YU, 1943, 1992, 'eth.bosniak', 'small', 'Muslims by nationality 8.9% (1981)', '穆斯林族8.9%（1981年）'),
    (YU, 1943, 1992, 'eth.slovene', 'small', 'Slovenes 7.8% (1981)', '斯洛文尼亚人7.8%（1981年）'),
    (YU, 1943, 1992, 'eth.albanian', 'small', 'Albanians 7.7% (1981)', '阿尔巴尼亚人7.7%（1981年）'),
    (YU, 1943, 1992, 'eth.macedonian', 'small', 'Macedonians 5.9% (1981)', '马其顿人5.9%（1981年）'),
    (FRY, 1992, 2006, 'eth.serb', 'majority', 'Serbs 62.1% (WorldStatesmen, 2000)', '塞尔维亚人62.1%（WorldStatesmen，2000年）'),
    (FRY, 1992, 2006, 'eth.albanian', 'minor', 'Albanians 17.1% (2000), in Kosovo', '阿尔巴尼亚人17.1%（2000年），居科索沃'),
    (SRB, 2006, '', 'eth.serb', 'predominant', 'Serbs 81% (census of 2022), with Hungarians, Bosniaks and Roma', '塞尔维亚人81%（2022年人口普查），另有匈牙利人、波什尼亚克人与罗姆人'),
    (MNE, 2006, '', 'eth.montenegrin', 'major', 'Montenegrins 41% (census of 2023)', '黑山人41%（2023年人口普查）'),
    (MNE, 2006, '', 'eth.serb', 'major', 'Serbs 33% (2023)', '塞尔维亚人33%（2023年）'),
    (KOS, 2008, '', 'eth.albanian', 'predominant', 'Albanians about 93% (census of 2011, without the north); Serbs mostly in the north', '阿尔巴尼亚人约93%（2011年人口普查，不含北部）；'
     '塞尔维亚人多居北部'),
    (CRO, 1991, '', 'eth.croat', 'predominant', 'Croats 91.6% (census of 2021; 78% in 1991 before the war)', '克罗地亚人91.6%（2021年人口普查；战前1991年为78%）'),
    (SLO, 1991, '', 'eth.slovene', 'predominant', 'Slovenes 83% (census of 2002)', '斯洛文尼亚人83%（2002年人口普查）'),
    (MKD, 1991, '', 'eth.macedonian', 'majority', 'Macedonians 58% (census of 2021; 64% in 2002)', '马其顿人58%（2021年人口普查；2002年为64%）'),
    (MKD, 1991, '', 'eth.albanian', 'major', 'Albanians 24% (2021)', '阿尔巴尼亚人24%（2021年）'),
    (BIH, 1992, '', 'eth.bosniak', 'majority', 'Bosniaks 50.1% (census of 2013)', '波什尼亚克人50.1%（2013年人口普查）'),
    (BIH, 1992, '', 'eth.serb', 'major', 'Serbs 30.8% (2013)', '塞尔维亚人30.8%（2013年）'),
    (BIH, 1992, '', 'eth.croat', 'minor', 'Croats 15.4% (2013)', '克罗地亚人15.4%（2013年）'),
    (RS, 1992, 1995, 'eth.serb', 'predominant', 'Serbs, after the expulsion of most Bosniaks and Croats (55% of the population of the same land in 1991, WorldStatesmen)',
     '塞尔维亚人，多数波什尼亚克人与克罗地亚人被驱逐之后（1991年同一地区塞族占55%，WorldStatesmen）')]
for pid_, s, e, val, role, nen, nzh in ETH:
    A(pid_, 'ethnic_group', val, role, s, e, nen, nzh, cert=PR)
for pid_, s, e, pl, nen, nzh, cert in [
        (YU, 1943, 1944, 'place.jajce', 'Jajce, where AVNOJ met (November 1943); the NKOJ moved with the Supreme Staff to Drvar and Vis (1944)', '亚伊采，反法西斯人民解放委员会集会之地'
         '（1943年11月）；民族解放委员会随最高司令部迁往德尔瓦尔与维斯（1944年）', PR),
        (YU, 1944, 1992, 'place.belgrade', 'Belgrade, from its liberation (20 October 1944)', '贝尔格莱德，自其解放（1944年10月20日）', C),
        (FRY, 1992, 2006, 'place.belgrade', 'Belgrade (Podgorica the seat of the State Union\'s court from 2003)', '贝尔格莱德（2003年起波德戈里察为国家联盟法院所在地）', C),
        (SRB, 2006, '', 'place.belgrade', 'Belgrade', '贝尔格莱德', C),
        (MNE, 2006, '', 'place.podgorica', 'Podgorica (Cetinje the old royal capital)', '波德戈里察（采蒂涅为旧王都）', C),
        (KOS, 2008, '', 'place.pristina', 'Pristina', '普里什蒂纳', C),
        (CRO, 1991, '', 'place.zagreb', 'Zagreb', '萨格勒布', C),
        (SLO, 1991, '', 'place.ljubljana', 'Ljubljana', '卢布尔雅那', C),
        (MKD, 1991, '', 'place.skopje', 'Skopje', '斯科普里', C),
        (BIH, 1992, '', 'place.sarajevo', 'Sarajevo, besieged 1992–1996', '萨拉热窝，1992—1996年被围', C),
        (RS, 1992, 1995, 'place.pale', 'Pale, the wartime seat (WorldStatesmen: de facto 1992–1998); Banja Luka the largest city', '帕莱，战时驻地（WorldStatesmen：1992—1998年为事实首府）；'
         '巴尼亚卢卡为最大城市', C)]:
    A(pid_, 'capital', pl, 'seat', s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (YU, 'official', 'Socialist Federal Republic of Yugoslavia', '南斯拉夫社会主义联邦共和国', 1963, 1992, 'Socijalistička Federativna Republika Jugoslavija from 7 April 1963',
         '1963年4月7日起称南斯拉夫社会主义联邦共和国'),
        (YU, 'alternative', 'Yugoslavia', '南斯拉夫', 1943, 1992, 'The common name', '通称'),
        (FRY, 'conventional', 'Serbia and Montenegro', '塞尔维亚和黑山', 1992, 2006, 'The name of the enwiki article for both periods', '英文维基条目对两时期之通称'),
        (FRY, 'official', 'State Union of Serbia and Montenegro', '塞尔维亚和黑山国家联盟', 2003, 2006, 'Državna zajednica Srbija i Crna Gora, the formal name under the '
         'Constitutional Charter (the previous label)', '《宪章》下之正式名称（原标签）'),
        (SRB, 'alternative', 'Serbia', '塞尔维亚', 2006, '', 'The short name', '简称'),
        (KOS, 'alternative', 'Kosovo', '科索沃', 2008, '', 'The short name', '简称'),
        (CRO, 'alternative', 'Croatia', '克罗地亚', 1991, '', 'The short name', '简称'),
        (SLO, 'alternative', 'Slovenia', '斯洛文尼亚', 1991, '', 'The short name', '简称'),
        (MKD, 'alternative', 'Former Yugoslav Republic of Macedonia', '前南斯拉夫马其顿共和国', 1993, 2019, 'The provisional name in the UN and other organisations (1993–2019)',
         '1993—2019年联合国等组织所用之临时名称'),
        (RS, 'official', 'Serbian Republic of Bosnia and Herzegovina', '波斯尼亚和黑塞哥维那塞尔维亚共和国', 1992, 1992, 'Srpska Republika Bosna i Hercegovina, to 12 August 1992',
         '至1992年8月12日之国名')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def M(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    pe = '' if pm != 'estimate' else '; rough estimate'
    pz = '' if pm != 'estimate' else '；粗略估计'
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{pe}).',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{pz}）。')
def GA(a, ay, name, yrs_, en_x='', zh_x=''):
    return (a, ay, 'gis', CLIO, PR, f'Cliopatria "{name}" {yrs_}' + (f'; {en_x}' if en_x else ''), f'Cliopatria“{name}”{yrs_}年' + (f'；{zh_x}' if zh_x else ''))
def PA(a, ay, en, zh, src=W, cert=C):
    return (a, ay, 'published', src, cert, en, zh)
def EA(a, ay, en, zh, src=W, cert=DI):
    return (a, ay, 'estimate', src, cert, en, zh)
def DA(a, ay, en, zh, src=W):
    return (a, ay, 'derived', src, PR, en, zh)
def EP_(p, py, en, zh, cert=DI, src=W):
    return (p, py, 'estimate', src, cert, en, zh)
def PP(p, py, en, zh, src=W, m='published', cert=C):
    return (p, py, m, src, cert, en, zh)
def MM(a, p):
    return M(a[0], a[1], a[2], a[3], a[4], a[5], a[6], p[0], p[1], p[2], p[3], p[4], p[5], p[6])
SFR = 'Socialist Federal Republic of Yugoslavia'
WYs = ';'.join((W, WY))
MEAS = {
  YU: [MM(GA(250.3, 1945, 'Yugoslavia', '1945', 'the territory at the end of the war', '战争结束时之领土'),
          EP_(15.4, 1945, 'between WorldStatesmen\'s 15,596,000 (1939) and 15,679,000 (1947), less about a million war dead', '介于WorldStatesmen之15,596,000人（1939年）与15,679,000人'
              '（1947年）之间，减去约百万战争死亡', src=WYs)),
       MM(GA(250.63, 1948, SFR, '1947–1948'), PP(15.679, 1947, 'WorldStatesmen: 15,679,000 (1947)', 'WorldStatesmen：15,679,000人（1947年）', src=WYs, m='estimate', cert=PR)),
       MM(PA(255.804, 1959, 'enwiki: 255,804 km², with Zone B of Trieste (1954)', '英文维基：255,804平方公里，含的里雅斯特B区（1954年）', src=';'.join((W, LY))),
          PP(18.226, 1959, 'WorldStatesmen: 18,226,203 (1959)', 'WorldStatesmen：18,226,203人（1959年）', src=WYs, m='estimate', cert=PR)),
       MM(GA(250.25, 1975, SFR, '1949–1990'), PP(21.441, 1975, 'WorldStatesmen: 21,441,297 (1975)', 'WorldStatesmen：21,441,297人（1975年）', src=WYs, m='estimate', cert=PR)),
       MM(GA(250.25, 1985, SFR, '1949–1990', 'the same layer', '同一图层'),
          PP(23.02, 1985, 'between WorldStatesmen\'s 21,441,297 (1975) and 23,976,040 (1991)', '介于WorldStatesmen之21,441,297人（1975年）与23,976,040人（1991年）之间', src=WYs,
             m='derived', cert=PR)),
       MM(GA(250.25, 1990, SFR, '1949–1990', 'before the secessions of 1991', '1991年各共和国脱离之前'),
          PP(23.976, 1991, 'WorldStatesmen: 23,976,040 (1991)', 'WorldStatesmen：23,976,040人（1991年）', src=WYs, m='estimate', cert=PR))],
  FRY: [MM(GA(101.82, 1997, 'Serbia-Montenegro', '1996–1999', 'the 1992–1995 layer (147.9) also takes in the Serb-held parts of Croatia and Bosnia', '1992—1995年图层（147.9）另含'
             '克罗地亚与波黑之塞族控制区'),
           EP_(10.5, 1997, 'the census of 1991 for Serbia with Kosovo (9.78 million) and Montenegro (0.62 million); WorldStatesmen gives 10,832,545 for 2006 with Kosovo',
               '1991年人口普查之塞尔维亚（含科索沃，978万）与黑山（62万）；WorldStatesmen称2006年含科索沃为10,832,545人', cert=PR, src=WYs)),
        MM(GA(90.69, 2002, 'Serbia-Montenegro', '2000–2005', 'without Kosovo under UNMIK', '不含联合国管理之科索沃'),
           PP(8.118, 2002, 'the censuses of Serbia without Kosovo (2002: 7,498,001) and Montenegro (2003: 620,145)', '塞尔维亚不含科索沃（2002年：7,498,001人）与黑山（2003年：620,145人）'
              '之人口普查', m='derived', cert=PR)),
        MM(GA(90.69, 2004, 'Serbia-Montenegro', '2000–2005', 'the same layer', '同一图层'),
           PP(8.118, 2004, 'the same censuses (2002–2003)', '同一人口普查（2002—2003年）', m='derived', cert=PR))],
  SRB: [MM(DA(77.612, 2011, 'enwiki: 88,499 km² with Kosovo, less Kosovo\'s 10,887', '英文维基：含科索沃88,499平方公里，减去科索沃10,887', src=';'.join((W, LS))),
           PP(7.187, 2011, 'census of 2011, 7,186,862 without Kosovo', '2011年人口普查，不含科索沃7,186,862人', m='census', cert=PR)),
        MM(DA(77.612, 2022, 'the same frontier', '同一边界', src=';'.join((W, LS))), PP(6.647, 2022, 'enwiki: census of 2022, 6,647,003 without Kosovo', '英文维基：2022年人口普查，'
           '不含科索沃6,647,003人', src=';'.join((W, LS)), m='census'))],
  MNE: [MM(PA(13.883, 2011, 'enwiki: 13,883 km²', '英文维基：13,883平方公里', src=';'.join((W, LM))), PP(0.62, 2011, 'census of 2011, 620,029', '2011年人口普查620,029人', m='census', cert=PR)),
        MM(PA(13.883, 2023, 'enwiki: 13,883 km²', '英文维基：13,883平方公里', src=';'.join((W, LM))), PP(0.6236, 2023, 'enwiki: census of 2023, 623,633', '英文维基：2023年人口普查623,633人',
           src=';'.join((W, LM)), m='census'))],
  KOS: [MM(PA(10.887, 2011, 'enwiki: 10,887 km² (the north largely outside the government\'s control until 2013)', '英文维基：10,887平方公里（北部至2013年大体不受政府控制）',
              src=';'.join((W, LK)), cert=PR), PP(1.7398, 2011, 'census of 2011, 1,739,825 without the north', '2011年人口普查，不含北部1,739,825人', m='census', cert=PR)),
        MM(GA(11.3, 2016, 'Kosovo', '2006–2023'), EP_(1.75, 2016, 'between the censuses of 2011 (1.74 million, without the north) and 2024 (1.59 million)', '介于2011年（174万，不含北部）'
           '与2024年（159万）人口普查之间', src=';'.join((W, LK)))),
        MM(PA(10.887, 2024, 'enwiki: 10,887 km²', '英文维基：10,887平方公里', src=';'.join((W, LK))), PP(1.5856, 2024, 'enwiki: census of 2024, 1,585,566', '英文维基：2024年人口普查1,585,566人',
           src=';'.join((W, LK)), m='census'))],
  CRO: [MM(GA(44.39, 1993, 'Republic of Croatia', '1992–1995', 'the government-held territory, without the Serbian Krajina (17,028 km² at its greatest extent, enwiki)', '政府控制之领土，'
              '不含塞尔维亚克拉伊纳（最大时17,028平方公里，英文维基）'),
           PP(4.35, 1993, 'the census of 1991 (4,784,265) less the Krajina\'s 435,595 (WorldStatesmen, 1993)', '1991年人口普查（4,784,265人）减去克拉伊纳之435,595人（WorldStatesmen，1993年）',
              src=';'.join((W, WC)), m='derived', cert=PR)),
        MM(PA(56.561, 2001, 'enwiki: 56,561 km²', '英文维基：56,561平方公里', src=';'.join((W, LC))), PP(4.437, 2001, 'census of 2001, 4,437,460', '2001年人口普查4,437,460人', m='census', cert=PR)),
        MM(PA(56.561, 2021, 'enwiki: 56,561 km²', '英文维基：56,561平方公里', src=';'.join((W, LC))), PP(3.8718, 2021, 'enwiki: census of 2021, 3,871,833', '英文维基：2021年人口普查3,871,833人',
           src=';'.join((W, LC)), m='census'))],
  SLO: [MM(PA(20.272, 2002, 'enwiki: 20,272 km²', '英文维基：20,272平方公里', src=';'.join((W, LSL))), PP(1.964, 2002, 'enwiki: census of 2002, 1,964,036', '英文维基：2002年人口普查1,964,036人',
           src=';'.join((W, LSL)), m='census')),
        MM(PA(20.272, 2021, 'enwiki: 20,272 km²', '英文维基：20,272平方公里', src=';'.join((W, LSL))), PP(2.109, 2021, 'census of 2021, about 2.11 million (enwiki estimate of 2026: 2,138,751)',
           '2021年人口普查约211万（英文维基2026年估计：2,138,751人）', m='census', cert=PR))],
  MKD: [MM(GA(25.27, 1994, 'Former Yugoslav Republic of Macedonia', '1992–1999'), PP(1.946, 1994, 'census of 1994, 1,945,932', '1994年人口普查1,945,932人', m='census', cert=PR)),
        MM(PA(25.436, 2002, 'enwiki: 25,436 km²', '英文维基：25,436平方公里', src=';'.join((W, LMK))), PP(2.0225, 2002, 'census of 2002, 2,022,547', '2002年人口普查2,022,547人', m='census', cert=PR)),
        MM(PA(25.436, 2021, 'enwiki: 25,436 km²', '英文维基：25,436平方公里', src=';'.join((W, LMK))), PP(1.8367, 2021, 'enwiki: census of 2021, 1,836,713', '英文维基：2021年人口普查1,836,713人',
           src=';'.join((W, LMK)), m='census'))],
  BIH: [MM(GA(13.44, 1993, 'Bosnia and Herzegovina', '1992–1995', 'the government-held territory', '政府控制之领土'),
           EP_(2.0, 1993, 'the Bosniak-held areas and Sarajevo of the 4.38 million of 1991, before the Croat-held areas joined in the Federation (1994)', '1991年438万人中波什尼亚克人控制区'
               '与萨拉热窝之人口，克族控制区并入联邦（1994年）之前')),
        MM(PA(51.197, 2013, 'enwiki: 51,197 km²', '英文维基：51,197平方公里', cert=PR), PP(3.531, 2013, 'census of 2013, 3,531,159', '2013年人口普查3,531,159人', m='census', cert=PR))],
  RS: [MM(EA(35.8, 1993, 'about 70% of Bosnia and Herzegovina\'s 51,197 km² in 1993 (enwiki), 49% at Dayton; no Cliopatria layer', '1993年约占波黑51,197平方公里之70%（英文维基），代顿时为49%；'
             'Cliopatria无图层', src=';'.join((W, LB))),
          EP_(1.4, 1995, 'WorldStatesmen: 1,391,593 (1996)', 'WorldStatesmen：1,391,593人（1996年）', cert=PR, src=';'.join((W, WB))))]}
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
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer and censuses in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层与人口普查）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    # socialist Yugoslavia
    ('Second session of AVNOJ', '反法西斯人民解放委员会第二次会议', 'evt.congress', 1943, 1943, [(YU, 'party', ST_)],
     'At Jajce (29–30 November 1943) AVNOJ declared itself the supreme representative body of Yugoslavia, set up the NKOJ under Tito and resolved on a federal state.',
     '反法西斯人民解放委员会于亚伊采（1943年11月29—30日）宣布自身为南斯拉夫最高代表机构，设立铁托领导之民族解放委员会，并决议建立联邦国家。', dict(source=SY, place_id='place.jajce')),
    ('Tito–Šubašić agreements', '铁托—苏巴希奇协定', 'evt.treaty', 1944, 1945, [(YU, 'party', '')],
     'The Treaty of Vis (16 June 1944) and the Belgrade agreement (1 November 1944) merged the NKOJ and the royal government in exile; the joint government took office '
     'on 7 March 1945 under royal regents.', '《维斯条约》（1944年6月16日）与贝尔格莱德协定（1944年11月1日）使民族解放委员会与流亡王国政府合并；联合政府于1945年3月7日在王室摄政下就职。',
     dict(source=SY, wikidata='Q12959951')),
    ('Proclamation of the Federal People\'s Republic of Yugoslavia', '南斯拉夫联邦人民共和国宣告成立', 'evt.revolution', 1945, 1945, [(YU, 'party', PH_)],
     'The Constituent Assembly, elected on a single list, abolished the monarchy and proclaimed the republic (29 November 1945); the constitution followed on 31 January '
     '1946.', '以单一名单选出之制宪议会废除君主制并宣告成立共和国（1945年11月29日）；1946年1月31日颁布宪法。', dict(source=SY)),
    ('Tito–Stalin split', '苏南冲突', 'evt.congress', 1948, 1948, [(YU, 'party', '')],
     'The Cominform expelled the Yugoslav party (28 June 1948); Yugoslavia turned to self-management and Western aid.', '共产党情报局开除南斯拉夫共产党（1948年6月28日）；南斯拉夫转向自治与西方援助。',
     dict(source=SY, wikidata='Q1196099')),
    ('Yugoslav constitutional law of 1953', '1953年南斯拉夫宪法性法律', 'evt.constitution', 1953, 1953, [(YU, 'party', PH_)],
     'The law replaced most of the 1946 constitution, made Tito president of the republic and set up the Federal Executive Council (13 January 1953).', '该法取代1946年宪法之大部，'
     '使铁托出任共和国总统并设立联邦执行委员会（1953年1月13日）。', dict(source=SY)),
    ('London Memorandum (1954)', '1954年伦敦备忘录', 'evt.partition', 1954, 1954, [(YU, 'party', ''), ('P01120', 'party', '')],
     'Italy and Yugoslavia divided the Free Territory of Trieste: Zone A to Italy, Zone B to Yugoslavia (5 October 1954).', '意大利与南斯拉夫瓜分的里雅斯特自由区：A区归意大利，B区归南斯拉夫'
     '（1954年10月5日）。', dict(source=SY)),
    ('Belgrade conference of the Non-Aligned Movement', '贝尔格莱德不结盟运动会议', 'evt.congress', 1961, 1961, [(YU, 'party', '')],
     'Tito hosted the founding summit of the Non-Aligned Movement (1–6 September 1961).', '铁托主持不结盟运动成立峰会（1961年9月1—6日）。', dict(source=SY, place_id='place.belgrade')),
    ('Yugoslav constitution of 1963', '1963年南斯拉夫宪法', 'evt.constitution', 1963, 1963, [(YU, 'party', PH_)],
     'The constitution renamed the state the Socialist Federal Republic of Yugoslavia (7 April 1963).', '宪法将国家改称南斯拉夫社会主义联邦共和国（1963年4月7日）。', dict(source=SY)),
    ('Croatian Spring', '克罗地亚之春', 'evt.revolt', 1971, 1971, [(YU, 'party', '')],
     'A reform movement in Croatia for economic and national autonomy, suppressed by Tito (December 1971).', '克罗地亚追求经济与民族自治之改革运动，为铁托镇压（1971年12月）。',
     dict(source=SY, wikidata='Q616146')),
    ('1974 Yugoslav Constitution', '1974年南斯拉夫宪法', 'evt.constitution', 1974, 1974, [(YU, 'party', '')],
     'The constitution devolved power to the republics and autonomous provinces and provided for a collective Presidency after Tito, president for life (21 February '
     '1974).', '宪法向各共和国与自治省下放权力，规定铁托为终身总统，其后实行集体主席团（1974年2月21日）。', dict(source=SY, wikidata='Q1285081')),
    ('Death of Josip Broz Tito', '约瑟普·布罗兹·铁托逝世', 'evt.succession', 1980, 1980, [(YU, 'party', PH_)],
     'Tito died in Ljubljana (4 May 1980); the rotating Presidency took over.', '铁托于卢布尔雅那逝世（1980年5月4日）；轮值主席团接掌。', dict(source=SY, wikidata='Q1565426')),
    ('14th Congress of the League of Communists of Yugoslavia', '南斯拉夫共产主义者联盟第十四次代表大会', 'evt.congress', 1990, 1990, [(YU, 'party', PH_)],
     'The Slovene and then the Croatian delegations walked out (20–22 January 1990) and the League broke up, ending one-party rule.', '斯洛文尼亚与克罗地亚代表团先后退场（1990年1月20—22日），'
     '联盟解体，一党统治告终。', dict(source=SY)),
    ('Ten-Day War', '十日战争', 'evt.war', 1991, 1991, [(SLO, 'party', ''), (YU, 'party', '')],
     'The Slovene Territorial Defence fought the JNA after the declaration of independence (27 June – 7 July 1991); the Brioni Agreement ended the war.', '宣布独立后斯洛文尼亚领土防卫队'
     '与南斯拉夫人民军作战（1991年6月27日—7月7日）；《布里俄尼协定》结束战争。', dict(source=SL, wikidata='Q163883')),
    ('Croatian War of Independence', '克罗地亚独立战争', 'evt.war', 1991, 1995, [(CRO, 'party', ''), (YU, 'party', ''), (FRY, 'party', '')],
     'The war between Croatia and the JNA and the Krajina Serbs (1991–1995), with the UN-protected areas from 1992, ended by Operation Storm and the Erdut Agreement.',
     '克罗地亚与南斯拉夫人民军及克拉伊纳塞族之战（1991—1995年），1992年起设联合国保护区，以风暴行动与《埃尔杜特协定》告终。', dict(source=SC, wikidata='Q68969')),
    ('Constitution of the Federal Republic of Yugoslavia', '南斯拉夫联盟共和国宪法', 'evt.constitution', 1992, 1992, [(YU, 'party', EN_), (FRY, 'party', ST_)],
     'Serbia and Montenegro adopted a federal constitution (27 April 1992) after the other republics had seceded.', '其他共和国脱离后塞尔维亚与黑山通过联邦宪法（1992年4月27日）。', dict(source=SY)),
    # the FRY
    ('Bosnian War', '波斯尼亚战争', 'evt.war', 1992, 1995, [(BIH, 'party', PH_), (RS, 'party', ST_), (FRY, 'party', ''), (CRO, 'party', '')],
     'The war in Bosnia and Herzegovina (April 1992 – December 1995) between the Bosnian government, the Bosnian Serbs with the FRY\'s support and, in 1993–1994, the '
     'Bosnian Croats with Croatia\'s.', '波黑战争（1992年4月—1995年12月），交战方为波黑政府、获南联盟支持之波黑塞族，以及1993—1994年获克罗地亚支持之波黑克族。', dict(source=SB, wikidata='Q181533')),
    ('Washington Agreement (1994)', '1994年华盛顿协议', 'evt.treaty', 1994, 1994, [(BIH, 'party', ''), (CRO, 'party', '')],
     'Ended the Croat–Bosniak war and created the Federation of Bosnia and Herzegovina (18 March 1994).', '结束克族—波什尼亚克族战争，建立波斯尼亚和黑塞哥维那联邦（1994年3月18日）。',
     dict(source=SB, wikidata='Q1378244')),
    ('Srebrenica massacre', '斯雷布雷尼察大屠杀', 'evt.mass_atrocity', 1995, 1995, [(RS, 'party', ''), (BIH, 'affected', '')],
     'The Army of Republika Srpska killed about 8,000 Bosniak men and boys after taking the UN safe area (July 1995); the ICTY and ICJ judged it genocide.', '塞族共和国军攻占联合国安全区后'
     '杀害约八千名波什尼亚克族男子（1995年7月）；前南刑庭与国际法院认定为种族灭绝。', dict(source=SB, wikidata='Q170334')),
    ('Operation Storm', '风暴行动', 'evt.battle', 1995, 1995, [(CRO, 'party', '')],
     'The Croatian army retook most of the Krajina (4–7 August 1995); about 200,000 Serbs fled.', '克罗地亚军队收复克拉伊纳大部（1995年8月4—7日）；约二十万塞族人逃离。',
     dict(source=SC, wikidata='Q769377', place_id='place.knin')),
    ('Dayton Agreement', '代顿协定', 'evt.treaty', 1995, 1995, [(BIH, 'party', PH_), (RS, 'party', EN_), (FRY, 'party', ''), (CRO, 'party', '')],
     'Initialled at Dayton (21 November) and signed in Paris (14 December 1995): Bosnia and Herzegovina as a state of two entities, with a High Representative and '
     'NATO\'s IFOR.', '于代顿草签（11月21日）、于巴黎签署（1995年12月14日）：波黑为两实体之国家，设高级代表与北约执行部队。', dict(source=SB, wikidata='Q190315')),
    ('Erdut Agreement', '埃尔杜特协定', 'evt.treaty', 1995, 1995, [(CRO, 'party', '')],
     'Provided for Eastern Slavonia\'s peaceful return to Croatia under a UN transitional administration (12 November 1995).', '规定东斯拉沃尼亚在联合国过渡行政当局下和平归还克罗地亚'
     '（1995年11月12日）。', dict(source=SC, wikidata='Q321885')),
    ('Kosovo War', '科索沃战争', 'evt.war', 1998, 1999, [(FRY, 'party', '')],
     'The war between Yugoslav forces and the Kosovo Liberation Army (1998–1999), ended by NATO\'s bombing and the Kumanovo Agreement; Kosovo came under UNMIK.',
     '南联盟军队与科索沃解放军之战（1998—1999年），以北约轰炸与《库马诺沃协定》告终；科索沃归联合国科索沃特派团管理。', dict(source=SY, wikidata='Q190029')),
    ('NATO bombing of Yugoslavia', '北约轰炸南斯拉夫', 'evt.war', 1999, 1999, [(FRY, 'party', ''), (USA, 'party', ''), (UK, 'party', '')],
     'NATO air strikes on the FRY (24 March – 10 June 1999) until it withdrew its forces from Kosovo.', '北约空袭南联盟（1999年3月24日—6月10日），至其自科索沃撤军。', dict(source=SY, wikidata='Q155723')),
    ('Overthrow of Slobodan Milošević', '推翻斯洛博丹·米洛舍维奇', 'evt.revolution', 2000, 2000, [(FRY, 'party', PH_)],
     'Mass protests over the disputed presidential election forced Milošević to concede to Koštunica (5 October 2000).', '因总统选举争议引发之大规模抗议迫使米洛舍维奇向科什图尼察让步'
     '（2000年10月5日）。', dict(source=SY, wikidata='Q640607')),
    ('Constitutional Charter of Serbia and Montenegro', '塞尔维亚和黑山宪章', 'evt.constitution', 2003, 2003, [(FRY, 'party', PH_)],
     'The federal assembly adopted the charter of the State Union (4 February 2003), with a referendum option for each member after three years.', '联邦议会通过国家联盟宪章（2003年2月4日），'
     '各成员三年后可举行公投。', dict(source=SY)),
    ('Assassination of Zoran Đinđić', '佐兰·金吉奇遇刺', 'evt.assassination', 2003, 2003, [(FRY, 'party', '')],
     'The Serbian prime minister was shot in Belgrade (12 March 2003).', '塞尔维亚总理于贝尔格莱德遇刺（2003年3月12日）。', dict(source=SS, wikidata='Q3444768')),
    ('2006 Montenegrin independence referendum', '2006年黑山独立公投', 'evt.election', 2006, 2006, [(FRY, 'party', EN_), (MNE, 'party', ST_)],
     '55.5% voted for independence (21 May 2006), above the 55% threshold set by the EU; Montenegro declared independence on 3 June.', '55.5%选民赞成独立（2006年5月21日），超过欧盟所定55%门槛；'
     '黑山于6月3日宣布独立。', dict(source=SM, wikidata='Q1131784')),
    ('Serbian declaration of independence (2006)', '2006年塞尔维亚宣布独立', 'evt.independence', 2006, 2006, [(SRB, 'party', ST_)],
     'The National Assembly declared Serbia the successor of the State Union (5 June 2006); the new constitution was approved by referendum (October 2006).', '国民议会宣布塞尔维亚为国家联盟之继承者'
     '（2006年6月5日）；新宪法经公投通过（2006年10月）。', dict(source=SS)),
    # the successors
    ('Croatian declaration of independence', '克罗地亚宣布独立', 'evt.independence', 1991, 1991, [(CRO, 'party', ST_), (YU, 'affected', '')],
     'The Sabor declared independence (25 June 1991), suspended for three months under the Brioni Agreement and confirmed on 8 October 1991.', '克罗地亚议会宣布独立（1991年6月25日），'
     '依《布里俄尼协定》暂停三个月，1991年10月8日确认。', dict(source=SC)),
    ('Slovenian declaration of independence', '斯洛文尼亚宣布独立', 'evt.independence', 1991, 1991, [(SLO, 'party', ST_), (YU, 'affected', '')],
     'The Slovenian assembly declared independence (25 June 1991), in force on 8 October 1991 after the Brioni moratorium.', '斯洛文尼亚议会宣布独立（1991年6月25日），布里俄尼暂停期后于'
     '1991年10月8日生效。', dict(source=SL)),
    ('Macedonian independence referendum (1991)', '1991年马其顿独立公投', 'evt.election', 1991, 1991, [(MKD, 'party', ST_), (YU, 'affected', '')],
     'Voters approved independence (8 September 1991); the constitution followed on 17 November.', '选民批准独立（1991年9月8日）；11月17日颁布宪法。', dict(source=SMK)),
    ('Bosnian independence referendum (1992)', '1992年波黑独立公投', 'evt.election', 1992, 1992, [(BIH, 'party', ST_), (YU, 'affected', '')],
     'Boycotted by most Serbs, 99.7% of voters approved independence (29 February – 1 March 1992), declared on 3 March.', '多数塞族抵制下，99.7%选民赞成独立（1992年2月29日—3月1日），'
     '3月3日宣布。', dict(source=SB)),
    ('Proclamation of the Serbian Republic of Bosnia and Herzegovina', '波黑塞尔维亚共和国宣告成立', 'evt.independence', 1992, 1992, [(RS, 'party', ''), (BIH, 'affected', '')],
     'The Bosnian Serb assembly proclaimed the republic (9 January 1992) and declared its independence (7 April 1992).', '波黑塞族议会宣告成立共和国（1992年1月9日）并宣布独立（1992年4月7日）。',
     dict(source=SB)),
    ('Croatian constitutional amendments of 2000', '2000年克罗地亚修宪', 'evt.constitution', 2000, 2000, [(CRO, 'party', PH_)],
     'After the elections of January 2000 the Sabor replaced the semi-presidential system with a parliamentary one (9 November 2000).', '2000年1月选举后克罗地亚议会以议会制取代半总统制'
     '（2000年11月9日）。', dict(source=SC)),
    ('2009 enlargement of NATO', '2009年北约扩大', 'evt.treaty', 2009, 2009, [(CRO, 'party', ''), ('P01309', 'party', '')],
     'Croatia and Albania joined NATO (1 April 2009).', '克罗地亚与阿尔巴尼亚加入北约（2009年4月1日）。', dict(source=SC)),
    ('Croatian accession to the European Union', '克罗地亚加入欧盟', 'evt.treaty', 2013, 2013, [(CRO, 'party', PH_)],
     'Croatia became the 28th member of the European Union (1 July 2013).', '克罗地亚成为欧盟第28个成员国（2013年7月1日）。', dict(source=SC)),
    ('Croatian adoption of the euro', '克罗地亚采用欧元', 'evt.reform', 2023, 2023, [(CRO, 'party', '')],
     'Croatia adopted the euro and joined the Schengen area (1 January 2023).', '克罗地亚采用欧元并加入申根区（2023年1月1日）。', dict(source=SC)),
    ('Slovenian adoption of the euro', '斯洛文尼亚采用欧元', 'evt.reform', 2007, 2007, [(SLO, 'party', '')],
     'Slovenia was the first former communist state to adopt the euro (1 January 2007).', '斯洛文尼亚为首个采用欧元之前共产主义国家（2007年1月1日）。', dict(source=SL)),
    ('2001 insurgency in Macedonia', '2001年马其顿武装冲突', 'evt.revolt', 2001, 2001, [(MKD, 'party', PH_)],
     'The Albanian National Liberation Army fought the security forces (January–November 2001) until the Ohrid Agreement.', '阿尔巴尼亚族民族解放军与安全部队作战（2001年1月—11月），'
     '至《奥赫里德协议》。', dict(source=SMK, wikidata='Q817137')),
    ('Ohrid Agreement', '奥赫里德协议', 'evt.treaty', 2001, 2001, [(MKD, 'party', '')],
     'Ended the insurgency with constitutional rights for the Albanian community (13 August 2001).', '以保障阿尔巴尼亚族宪法权利结束叛乱（2001年8月13日）。', dict(source=SMK, wikidata='Q1363801')),
    ('2017 storming of the Macedonian Assembly', '2017年冲击马其顿议会事件', 'evt.coup', 2017, 2017, [(MKD, 'party', PH_)],
     'Supporters of VMRO-DPMNE stormed parliament after the election of an Albanian speaker (27 April 2017); Zaev formed a government on 31 May.', '内部马其顿革命组织支持者因阿尔巴尼亚族'
     '议长当选冲击议会（2017年4月27日）；扎耶夫于5月31日组阁。', dict(source=SMK)),
    ('Prespa Agreement', '普雷斯帕协议', 'evt.treaty', 2018, 2019, [(MKD, 'party', ''), ('P01246', 'party', '')],
     'Greece and Macedonia settled the name dispute (signed 17 June 2018); the country became North Macedonia on 12 February 2019.', '希腊与马其顿解决国名争端（2018年6月17日签署）；'
     '2019年2月12日该国改称北马其顿。', dict(source=SMK, wikidata='Q55153903')),
    ('North Macedonian accession to NATO', '北马其顿加入北约', 'evt.treaty', 2020, 2020, [(MKD, 'party', '')],
     'North Macedonia became the 30th member of NATO (27 March 2020).', '北马其顿成为北约第30个成员国（2020年3月27日）。', dict(source=SMK)),
    ('Montenegrin accession to NATO', '黑山加入北约', 'evt.treaty', 2017, 2017, [(MNE, 'party', '')],
     'Montenegro joined NATO (5 June 2017).', '黑山加入北约（2017年6月5日）。', dict(source=SM)),
    ('2020 Montenegrin parliamentary election', '2020年黑山议会选举', 'evt.election', 2020, 2020, [(MNE, 'party', PH_)],
     'The opposition won a majority (30 August 2020), ending the Democratic Party of Socialists\' rule since 1991.', '反对派赢得多数（2020年8月30日），结束社会主义者民主党自1991年以来之执政。',
     dict(source=SM)),
    ('2012 Serbian elections', '2012年塞尔维亚选举', 'evt.election', 2012, 2012, [(SRB, 'party', PH_)],
     'Nikolić won the presidency and the Progressive Party formed a government with the Socialists (May–July 2012).', '尼科利奇赢得总统选举，前进党与社会党组阁（2012年5—7月）。', dict(source=SS)),
    ('2013 Brussels Agreement', '2013年布鲁塞尔协定', 'evt.treaty', 2013, 2013, [(SRB, 'party', ''), (KOS, 'party', '')],
     'Serbia and Kosovo agreed to normalise relations, integrating the northern municipalities into Kosovo\'s institutions (19 April 2013).', '塞尔维亚与科索沃同意关系正常化，将北部城市纳入科索沃'
     '机构（2013年4月19日）。', dict(source=SK, wikidata='Q14605366')),
    ('2024–2026 Serbian anti-corruption protests', '2024—2026年塞尔维亚反腐抗议', 'evt.revolt', 2024, 2026, [(SRB, 'party', '')],
     'The collapse of the Novi Sad railway station canopy (1 November 2024, 16 dead) set off two years of student-led protests that brought down Vučević\'s government '
     '(2025) and led to Vučić\'s resignation (2026).', '诺维萨德火车站雨棚坍塌（2024年11月1日，16人死亡）引发持续两年之学生主导抗议，导致武切维奇政府下台（2025年）与武契奇辞职（2026年）。',
     dict(source=';'.join((SS, NW)))),
    ('2026 Serbian parliamentary election', '2026年塞尔维亚议会选举', 'evt.election', 2026, 2026, [(SRB, 'party', '')],
     'After Vučić\'s resignation (27 September 2026) the Student List won the snap election (25 October 2026), ending fourteen years of Progressive Party rule; its '
     'candidate Čupić was elected Speaker (19 November 2026).', '武契奇辞职（2026年9月27日）后学生名单赢得提前选举（2026年10月25日），结束前进党十四年执政；其候选人丘皮奇当选议长'
     '（2026年11月19日）。', dict(source=';'.join((SS, NW)))),
    ('2008 Kosovo declaration of independence', '2008年科索沃宣布独立', 'evt.independence', 2008, 2008, [(KOS, 'party', ST_), (SRB, 'affected', '')],
     'The Assembly of Kosovo declared independence (17 February 2008); the ICJ found it not contrary to international law (2010).', '科索沃议会宣布独立（2008年2月17日）；国际法院认定其'
     '不违反国际法（2010年）。', dict(source=SK, wikidata='Q861510')),
    ('End of supervised independence of Kosovo', '科索沃受监督独立结束', 'evt.reform', 2012, 2012, [(KOS, 'party', PH_)],
     'The International Steering Group closed the International Civilian Office (10 September 2012).', '国际指导小组关闭国际民事办事处（2012年9月10日）。', dict(source=SK)),
    ('2021 Kosovan parliamentary election', '2021年科索沃议会选举', 'evt.election', 2021, 2021, [(KOS, 'party', PH_)],
     'Vetëvendosje won half the vote (14 February 2021) and Kurti formed a government on 22 March.', '自决运动获得半数选票（2021年2月14日），库尔蒂于3月22日组阁。', dict(source=SK)),
]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop('source', W), **kw))
LINKS = [('E03627', SLO, 'party', PH_, 'Slovenia joined the European Union (1 May 2004)', '斯洛文尼亚加入欧盟（2004年5月1日）'),
         ('E03939', SLO, 'party', '', 'Slovenia joined NATO (29 March 2004)', '斯洛文尼亚加入北约（2004年3月29日）'),
         ('E02711', YU, 'affected', '', 'The end of the Soviet bloc removed Yugoslavia\'s strategic value to the West', '苏联集团终结使南斯拉夫对西方之战略价值消失')]
for eid, pid_, role, mk, nen, nzh in LINKS:
    if not any(r['event_id'] == eid and r['polity_id'] == pid_ for r in d.t['event_polities']):
        d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=W)

# ------------------------------------------------------------------ 8. flags (§7c, strict; notes/scripts/s281_flag_check.py)
for pid_, s, e, file_, en, zh, ev_, src, nen, nzh in [
        (YU, 1943, 1946, 'Flag of Yugoslavia (1943–1946).svg', 'Flag of Democratic Federal Yugoslavia', '南斯拉夫民主联邦国旗', 'attested', SY,
         'The blue, white and red tricolour with the red star, adopted by the Partisans at Stolice (26 September 1941; Commons) and used by the DFY (WorldStatesmen: de facto '
         '29 November 1943 – 31 January 1946); the row starts with the span.', '饰红星之蓝白红三色旗，游击队于斯托利采采用（1941年9月26日；维基共享），为南斯拉夫民主联邦所用（WorldStatesmen：'
         '事实上1943年11月29日—1946年1月31日）；本行自时段之始起。'),
        (YU, 1946, 1992, 'Flag of Yugoslavia (1946-1992).svg', 'Flag of Yugoslavia', '南斯拉夫国旗', 'official', SY,
         'The tricolour with the gold-edged red star, laid down in Article 4 of the constitution of 1946 (Commons; WorldStatesmen: 31 January 1946 – 27 April 1992).',
         '饰金边红星之三色旗，1946年宪法第4条所定（维基共享；WorldStatesmen：1946年1月31日—1992年4月27日）。'),
        (FRY, 1992, 2006, 'Flag of Serbia and Montenegro.svg', 'Flag of the Federal Republic of Yugoslavia', '南斯拉夫联盟共和国国旗', 'official', SY,
         'The plain blue, white and red tricolour, adopted on 27 April 1992 and kept by the State Union (Commons; enwiki "Flag of Yugoslavia").', '无饰之蓝白红三色旗，'
         '1992年4月27日采用，国家联盟沿用（维基共享；英文维基“南斯拉夫国旗”）。'),
        (SRB, 2006, '', 'Flag of Serbia.svg', 'Flag of Serbia', '塞尔维亚国旗', 'official', SS,
         'The red, blue and white tricolour with the lesser arms (adopted 2004, confirmed by the law of 2009); the row starts with independence.', '饰小国徽之红蓝白三色旗'
         '（2004年采用，2009年法律确认）；本行自独立起。'),
        (MNE, 2006, '', 'Flag of Montenegro.svg', 'Flag of Montenegro', '黑山国旗', 'official', SM,
         'The red flag with a gold border and the arms, adopted on 13 July 2004 (Commons); the row starts with independence.', '饰金边与国徽之红旗，2004年7月13日采用（维基共享）；本行自独立起。'),
        (KOS, 2008, '', 'Flag of Kosovo.svg', 'Flag of Kosovo', '科索沃国旗', 'official', SK,
         'The blue flag with the map of Kosovo and six stars, adopted on independence (17 February 2008).', '饰科索沃地图与六星之蓝旗，独立时采用（2008年2月17日）。'),
        (CRO, 1991, '', 'Flag of Croatia.svg', 'Flag of Croatia', '克罗地亚国旗', 'official', SC,
         'The red, white and blue tricolour with the chequered arms and crown of five historic shields, adopted on 21 December 1990; the row starts with independence.',
         '饰红白格纹国徽与五历史纹章冠之红白蓝三色旗，1990年12月21日采用；本行自独立起。'),
        (SLO, 1991, '', 'Flag of Slovenia.svg', 'Flag of Slovenia', '斯洛文尼亚国旗', 'official', SL,
         'The white, blue and red tricolour with the arms of Triglav, adopted on 24 June 1991 (Commons: construction sheet in the Official Gazette).', '饰特里格拉夫山国徽之白蓝红三色旗，'
         '1991年6月24日采用（维基共享：政府公报之制图规范）。'),
        (MKD, 1992, 1995, 'Flag of North Macedonia (1992–1995).svg', 'Flag of the Republic of Macedonia (1992–1995)', '马其顿共和国国旗（1992—1995年）', 'official', SMK,
         'The red flag with the Vergina sun, adopted on 11 August 1992 and replaced under the Interim Accord with Greece (5 October 1995).', '饰韦尔吉纳太阳之红旗，1992年8月11日采用，'
         '依与希腊之《临时协议》更换（1995年10月5日）。'),
        (MKD, 1995, '', 'Flag of North Macedonia.svg', 'Flag of North Macedonia', '北马其顿国旗', 'official', SMK,
         'The red flag with the yellow sun of eight rays, adopted on 5 October 1995.', '饰八道光芒黄色太阳之红旗，1995年10月5日采用。'),
        (BIH, 1992, 1998, 'Flag of Bosnia and Herzegovina (1992–1998).svg', 'Flag of the Republic of Bosnia and Herzegovina', '波斯尼亚和黑塞哥维那共和国国旗', 'official', SB,
         'The white flag with the arms of six lilies (the Kotromanić arms), adopted on 4 May 1992 and replaced by the flag imposed by the High Representative (4 February '
         '1998).', '饰六朵百合花纹章（科特罗曼尼奇家族纹章）之白旗，1992年5月4日采用，为高级代表所定之国旗取代（1998年2月4日）。'),
        (BIH, 1998, '', 'Flag of Bosnia and Herzegovina.svg', 'Flag of Bosnia and Herzegovina', '波斯尼亚和黑塞哥维那国旗', 'official', SB,
         'The blue flag with a yellow triangle and white stars, imposed by the High Representative (4 February 1998).', '饰黄色三角与白星之蓝旗，高级代表所定（1998年2月4日）。'),
        (RS, 1992, 1995, 'Flag of Republika Srpska.svg', 'Flag of Republika Srpska', '塞族共和国旗', 'official', SB,
         'The red, blue and white tricolour adopted by the Bosnian Serb assembly (1992) (Commons; WorldStatesmen).', '波黑塞族议会采用之红蓝白三色旗（1992年）（维基共享；WorldStatesmen）。')]:
    d.add_flag(pid_, start=s, end=e, start_precision=X, end_precision=X if e != '' else '', commons_file=file_, name_en=en, name_zh=zh, evidence=ev_,
               certainty=C, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 9. administrations (W10)
AD = []
for kw in [
        dict(name_en='United Nations Interim Administration Mission in Kosovo (1999–2008)', name_zh='联合国科索沃临时行政当局特派团（1999—2008年）', type='international_administration',
             start=1999, end=2008, admin_polity_ids='', native_polity_id='', present_day_codes='XKX', wikidata='Q504557', certainty=C, source=SK,
             note_en='Kosovo under UN Security Council Resolution 1244 (10 June 1999) and the Special Representatives (from 13 June 1999, WorldStatesmen), with NATO\'s KFOR and '
             'the Provisional Institutions of Self-Government (2001); the FRY (P01328), then Serbia (2006, P01351), kept formal sovereignty and continued as polities, so no native polity is set. Ends with the declaration of independence '
             '(17 February 2008, P01353); a residual mission remains.',
             note_zh='依联合国安理会第1244号决议（1999年6月10日）由特别代表（1999年6月13日起，WorldStatesmen）管理之科索沃，另有北约驻科部队与临时自治机构（2001年）；南联盟（P01328）及其后之塞尔维亚'
             '（2006年，P01351）保留形式主权并作为政体延续，故不设本土政体。以宣布独立（2008年2月17日，见P01353）终；尚留有剩余特派团。'),
        dict(name_en='United Nations Transitional Administration for Eastern Slavonia, Baranja and Western Sirmium', name_zh='联合国东斯拉沃尼亚、巴兰尼亚和西斯雷姆过渡行政当局',
             type='international_administration', start=1996, end=1998, admin_polity_ids='', native_polity_id='', present_day_codes='HRV', wikidata='Q1257607', certainty=C, source=SC,
             note_en='The last Serb-held part of Croatia under the Erdut Agreement, administered by UNTAES (15 January 1996 – 15 January 1998, WorldStatesmen) until its '
             'reintegration; Croatia (P01313) continued, so no native polity is set.', note_zh='依《埃尔杜特协定》由联合国过渡行政当局管理之克罗地亚最后塞族控制区（1996年1月15日—1998年1月15日，WorldStatesmen），至重新并入；克罗地亚（P01313）延续，故不设本土政体。'),
        dict(name_en='Zone A of the Free Territory of Trieste (1947–1954)', name_zh='的里雅斯特自由区A区（1947—1954年）', type='occupation_zone', start=1947, end=1954,
             admin_polity_ids=f'{UK};{USA}', native_polity_id='', present_day_codes='ITA', certainty=C, source=SY,
             note_en='Trieste and its hinterland under the Allied Military Government (British–American) until the London Memorandum gave it to Italy (1954); X1036.',
             note_zh='的里雅斯特及其腹地由盟军军政府（英美）管理，至《伦敦备忘录》划归意大利（1954年）；X1036。'),
        dict(name_en='Zone B of the Free Territory of Trieste (1947–1954)', name_zh='的里雅斯特自由区B区（1947—1954年）', type='occupation_zone', start=1947, end=1954,
             admin_polity_ids=YU, native_polity_id='', present_day_codes='SVN;HRV', certainty=C, source=SY,
             note_en='Northwestern Istria under the Yugoslav Army\'s military administration until the London Memorandum gave it to Yugoslavia (1954); X1036.',
             note_zh='伊斯特拉西北部由南斯拉夫军队军政府管理，至《伦敦备忘录》划归南斯拉夫（1954年）；X1036。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. records (D2 a; screening C117)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Republic of Serbian Krajina (1991–1995) with the Serb autonomous regions and the Srem-Baranja District (to 1998)', '塞尔维亚克拉伊纳共和国（1991—1995年）及塞族自治区与斯雷姆—巴拉尼亚区'
         '（至1998年）', 1991, 1998, '', '', 'i2_t3', FRY, SC,
         'Tested (S281, screening C117, D2 a): proclaimed on 19 December 1991 from the Serb autonomous regions of Croatia (1990–1991), it held up to 17,028 km² with its own '
         'army (the SVK, from March 1992), president and assembly until Operation Storm (August 1995); the Srem-Baranja District survived under UNTAES to 1998. It fails I2 '
         'T3 under the S176 R5 a reading: Milošević engineered the removal of its president Babić in favour of Hadžić (26 February 1992), nine weeks after the proclamation, '
         'Belgrade\'s secret police ran a parallel security structure (Babić\'s ICTY testimony) and the FRY paid the army\'s officers; enwiki calls it a client state of '
         'the FRY. D2 b would make it a polity 1991–1995 (as Artsakh).',
         '已检验（S281，筛选C117，D2 a）：由克罗地亚之塞族自治区（1990—1991年）于1991年12月19日宣告成立，自有军队（1992年3月起之塞尔维亚克拉伊纳军）、总统与议会，最多据有17,028平方公里，'
         '至风暴行动（1995年8月）；斯雷姆—巴拉尼亚区在联合国过渡行政当局下存续至1998年。依S176 R5 a之解读不符I2 T3：宣告成立九周后，米洛舍维奇策动以哈季奇取代其总统巴比奇（1992年2月26日），'
         '贝尔格莱德秘密警察操纵平行安全机构（巴比奇于前南刑庭之证词），南联盟支付其军官薪饷；英文维基称其为南联盟之附庸国。D2 b则使其为1991—1995年之政体（同阿尔察赫）。'),
        ('Croatian Republic of Herzeg-Bosnia (1991–1996) and the Autonomous Province of Western Bosnia (1993–1995)', '黑塞哥-波斯尼亚克罗地亚共和国（1991—1996年）与西波斯尼亚自治省（1993—1995年）',
         1991, 1996, '', '', 'i3', BIH, SB,
         'Tested (S281, screening C117; S151 R6 note): Herzeg-Bosnia, proclaimed on 18 November 1991 as a Croatian Community within Bosnia and Herzegovina and a republic of '
         'a proposed union from 28 August 1993, ran the Croat areas with the HVO but formally recognised the Sarajevo government and never proclaimed an independent state; '
         'it joined the Federation (1994) and was abolished in 1996 (the ICTY found that Croatia exercised overall control). Fikret Abdić\'s Western Bosnia was proclaimed '
         'an autonomous province (nominally) within Bosnia (27 September 1993), lost its territory for four months (August–December 1994) and declared independence only '
         'for its last twelve days (26 July – 7 August 1995). Neither proclaimed a state holding territory for about a year (I3).',
         '已检验（S281，筛选C117；S151 R6注）：黑塞哥-波斯尼亚于1991年11月18日以波黑境内之克族共同体宣告成立，1993年8月28日起为拟议联盟中之共和国，以克罗地亚国防委员会管辖克族地区，'
         '然形式上承认萨拉热窝政府，从未宣告独立国家；1994年并入联邦，1996年撤销（前南刑庭认定克罗地亚对其行使全面控制）。菲克雷特·阿卜迪奇之西波斯尼亚以（名义上）波黑境内之自治省宣告成立'
         '（1993年9月27日），曾失去领土四个月（1994年8—12月），仅于最后十二日（1995年7月26日—8月7日）宣布独立。二者皆未以宣告之国家据有领土约一年（I3）。'),
        ('Constituent units of the Yugoslav federations and of Bosnia and Herzegovina (the six socialist republics and two autonomous provinces 1945–1991; Serbia and '
         'Montenegro as republics of the FRY 1992–2006; the Federation of Bosnia and Herzegovina, Republika Srpska and Brčko District from 1995)', '南斯拉夫诸联邦与波黑之构成单位'
         '（1945—1991年六个社会主义共和国与两个自治省；1992—2006年南联盟之塞尔维亚与黑山两共和国；1995年起波斯尼亚和黑塞哥维那联邦、塞族共和国与布尔奇科特区）', 1945, '', '', '', 'i1', YU, SY,
         'Tested (S281): federal republics, provinces and entities with their own constitutions, assemblies, governments and presidents, but without their own armies '
         '(the entities\' armies were merged in 2006) or foreign policy beyond the federation\'s (I1). Montenegro\'s parallel currency and customs from 1999–2000 are noted '
         'in P01328; Republika Srpska\'s secessionist laws of 2025 did not end the state\'s authority (P01326).',
         '已检验（S281）：联邦共和国、自治省与实体，自有宪法、议会、政府与总统，然无自有军队（两实体军队于2006年合并）或联邦以外之外交（I1）。黑山1999—2000年起之平行货币与关税注于P01328；'
         '塞族共和国2025年之分离法律未终止国家之权力（P01326）。')]:
    kw = dict(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome, source=src, reason_en=ren, reason_zh=rzh)
    if rel:
        kw['related_polity_id'] = rel
    XS.append(d.add_exclusion(**kw))

# ------------------------------------------------------------------ 11. relations
for args, kw in [
        ((RS, BIH, 'split_from'), dict(start='1992', certainty=C, source=SB, note_en='The Bosnian Serb assembly declared independence (7 April 1992)', note_zh='波黑塞族议会宣布独立（1992年4月7日）')),
        ((RS, BIH, 'merged_into'), dict(start='1995', certainty=C, source=SB, note_en='An entity of Bosnia and Herzegovina under the Dayton Agreement (X1162)', note_zh='依《代顿协定》成为波黑之一实体'
                                        '（X1162）'))]:
    d.add_relation(*args, **kw)

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (YU, 'Yugoslavia', 'part', 'Q83286', 'Snapshot 1945 (250.3 thousand km²); the 1936–1940 snapshots are the Kingdom of Yugoslavia (P01079)', '快照1945年（25.03万平方公里）；1936—1940年快照属南斯拉夫王国（P01079）'),
        (YU, 'Yugoslav Partisans', 'part', 'Q83286', 'Snapshot 1944 (33.8 thousand km²): the Partisan-held territory of the DFY; date_check', '快照1944年（3.38万平方公里）：南斯拉夫民主联邦之游击队控制区；date_check'),
        (YU, 'Socialist Federal Republic of Yugoslavia', 'same', 'Q83286', 'Snapshots 1946–1991 (250.25 to 250.84 thousand km²)', '快照1946—1991年（25.03万至25.08万平方公里）'),
        (FRY, 'Serbia-Montenegro', 'same', 'Q37024', 'Snapshots 1992–2005; the 1992–1995 layer (147.9 thousand km²) includes the Serb-held parts of Croatia and Bosnia (X1160, P02223); date_check',
         '快照1992—2005年；1992—1995年图层（14.79万平方公里）含克罗地亚与波黑之塞族控制区（X1160、P02223）；date_check'),
        (SRB, 'Republic of Serbia', 'same', 'Q403', 'Snapshots 2006–2024 (76.5 thousand km²)', '快照2006—2024年（7.65万平方公里）'),
        (MNE, 'Montenegro', 'part', 'Q236', 'Snapshots 2006–2024 (13.9 thousand km²); the 1853–1915 snapshots are the Principality of Montenegro (P01011)', '快照2006—2024年（1.39万平方公里）；'
         '1853—1915年快照属黑山公国（P01011）'),
        (KOS, 'Kosovo', 'part', 'Q1246', 'Snapshots 2008–2024 (11.3 thousand km²); the 2000–2007 snapshots are Kosovo under UNMIK (administrations.csv)', '快照2008—2024年（1.13万平方公里）；'
         '2000—2007年快照属联合国管理下之科索沃（属地表）'),
        (CRO, 'Republic of Croatia', 'same', 'Q224', 'Snapshots 1992–2024 (44.4 thousand km² to 1995, then 52.5)', '快照1992—2024年（1995年前4.44万平方公里，其后5.25万）'),
        (SLO, 'Republic of Slovenia', 'same', 'Q215', 'Snapshots 1992–2024 (19.6 thousand km²)', '快照1992—2024年（1.96万平方公里）'),
        (MKD, 'Former Yugoslav Republic of Macedonia', 'same', 'Q221', 'Snapshots 1992–2024 (25.1 to 25.3 thousand km²)', '快照1992—2024年（2.51万至2.53万平方公里）'),
        (BIH, 'Bosnia and Herzegovina', 'same', 'Q225', 'Snapshots 1992–2024 (13.4 thousand km² to 1995, the government-held part; then 51.0)', '快照1992—2024年（1995年前为政府控制部分1.34万平方公里；'
         '其后5.10万）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: S279 Greece (the Hellenic Republic), S278 Portugal and Spain from 1974, S280 the Kingdom of Yugoslavia.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
EU_T = g('B', 'Modern European infrastructure and services.', '现代欧洲之基础设施与服务。')
RT = {
  YU: [CC(g('D', 'A war-wrecked economy.', '毁于战火之经济。'), g('B', 'The largest resistance army in occupied Europe.', '被占领欧洲最大之抵抗军。'), OC, NT,
          g('C', 'Provisional councils behind the front.', '战线后方之临时委员会。'), g('D', 'War, reprisals and civil war.', '战争、报复与内战。')),
       CC(g('C', 'Reconstruction and forced collectivisation.', '重建与强制集体化。'), g('B', 'A large army defying Stalin.', '敢于对抗斯大林之大规模军队。'), OC, NT,
          g('C', 'A one-party police state.', '一党警察国家。'), g('C', 'Purges, but social mobility.', '清洗，然社会流动增加。')),
       CC(g('B', 'Rapid growth under self-management.', '自治制度下之快速增长。'), g('B', 'A large army and non-aligned weight.', '大规模军队与不结盟之分量。'), g('B', 'Andrić\'s Nobel Prize (1961).', '安德里奇获诺贝尔奖（1961年）。'),
          NT, g('C', 'A stable one-party federation.', '稳定之一党联邦。'), g('B', 'Rising living standards.', '生活水平提高。')),
       CC(g('B', 'Market socialism and migrant remittances.', '市场社会主义与侨汇。'), g('B', 'A large army and territorial defence.', '大规模军队与全民防卫。'), g('B', 'The Black Wave cinema and Novi Sad.', '黑浪电影等文化成就。'),
          NT, g('C', 'One-party rule with devolution.', '下放权力之一党统治。'), g('B', 'Open borders and consumer prosperity.', '开放边境与消费繁荣。')),
       CC(g('D', 'Debt crisis and hyperinflation.', '债务危机与恶性通胀。'), g('C', 'A large but politicised army.', '规模庞大然政治化之军队。'), g('B', 'Sarajevo Olympics (1984); rock and cinema.', '萨拉热窝冬奥会（1984年）；摇滚与电影。'), NT,
          g('D', 'A paralysed collective leadership.', '瘫痪之集体领导。'), g('C', 'Rising nationalism and unemployment.', '民族主义与失业上升。')),
       CC(g('D', 'Marković\'s reform overtaken by war.', '马尔科维奇改革为战争所淹没。'), g('D', 'The JNA fractured along national lines.', '人民军按民族分裂。'), OC, NT,
          g('D', 'Federal institutions collapsing.', '联邦机构崩溃。'), g('D', 'War and ethnic cleansing begin.', '战争与种族清洗开始。'))],
  FRY: [CC(g('D', 'Sanctions and record hyperinflation (1993).', '制裁与创纪录之恶性通胀（1993年）。'), g('C', 'Lost the Kosovo war to NATO.', '于科索沃战争败于北约。'), OC, NT,
           g('D', 'Authoritarian rule and electoral fraud.', '威权统治与选举舞弊。'), g('D', 'Refugees, crime and emigration.', '难民、犯罪与外移。')),
        CC(g('C', 'Reform and foreign aid.', '改革与外援。'), g('C', 'A shrinking conscript army.', '缩编之征兵军队。'), OC, NT,
           g('C', 'Democratic but fractious.', '民主然纷争不断。'), g('C', 'Recovery from the 1990s.', '自1990年代复苏。')),
        CC(g('C', 'Growth after the reforms.', '改革后之增长。'), g('C', 'A small army.', '小规模军队。'), OC, NT,
           g('D', 'A union with weak joint institutions.', '共同机构薄弱之联盟。'), g('C', 'Ordinary for the region.', '本区域一般水平。'))],
  SRB: [CC(g('C', 'Middle income; the 2009 recession.', '中等收入；2009年衰退。'), g('C', 'A small professional army.', '小规模职业军队。'), OC, NT,
           g('C', 'Democratic, EU-oriented governments.', '民主而亲欧之政府。'), g('C', 'Emigration and an ageing population.', '外移与人口老化。')),
        CC(g('C', 'Growth with Chinese and EU investment.', '借中国与欧盟投资之增长。'), g('C', 'A modernised small army.', '现代化之小规模军队。'), OC, NT,
           g('C', 'Dominant-party rule, then mass protest.', '一党独大，继而大规模抗议。'), g('C', 'Emigration and protest.', '外移与抗议。'))],
  MNE: [CC(g('C', 'Tourism-led growth.', '旅游业带动之增长。'), g('D', 'A tiny army; NATO member from 2017.', '极小之军队；2017年起为北约成员。'), OC, NT,
           g('C', 'One party in power throughout.', '始终一党执政。'), g('C', 'Ordinary for the region.', '本区域一般水平。')),
        CC(g('C', 'Tourism and euro-based economy.', '旅游与欧元经济。'), g('D', 'A tiny army within NATO.', '北约内之极小军队。'), OC, NT,
           g('C', 'Peaceful alternation of power.', '和平之政权轮替。'), g('C', 'Ordinary for the region.', '本区域一般水平。'))],
  KOS: [CC(g('D', 'Poor, aid- and remittance-dependent.', '贫穷，依赖援助与侨汇。'), g('D', 'Security force only; KFOR protection.', '仅有安全部队；驻科部队保护。'), OC, NT,
           g('D', 'Supervised, with an uncontrolled north.', '受监督，北部失控。'), g('D', 'High unemployment and emigration.', '高失业与外移。')),
        CC(g('D', 'Poor, remittance-dependent.', '贫穷，依赖侨汇。'), g('D', 'A lightly armed security force.', '轻武装之安全部队。'), OC, NT,
           g('C', 'Elections and indicted leaders.', '选举与被起诉之领导人。'), g('D', 'Emigration and unemployment.', '外移与失业。')),
        CC(g('C', 'Faster growth and EU visa liberalisation.', '较快增长与欧盟免签。'), g('D', 'A small army in formation.', '组建中之小规模军队。'), OC, NT,
           g('C', 'A strong majority, then deadlock.', '强大多数，继而僵局。'), g('C', 'Emigration continues.', '外移持续。'))],
  CRO: [CC(g('D', 'War damage and corrupt privatisation.', '战争破坏与腐败私有化。'), g('B', 'Won the war with Operations Flash and Storm.', '以闪电与风暴行动赢得战争。'), OC, NT,
           g('D', 'Tuđman\'s semi-authoritarian rule.', '图季曼之半威权统治。'), g('D', 'War, refugees and expulsions.', '战争、难民与驱逐。')),
        CC(g('C', 'Tourism and recovery; the 2009 recession.', '旅游与复苏；2009年衰退。'), g('C', 'A NATO army from 2009.', '2009年起为北约军队。'), OC, NT,
           g('C', 'Parliamentary democracy with corruption.', '伴有腐败之议会民主。'), g('C', 'Ordinary for the region.', '本区域一般水平。')),
        CC(g('B', 'EU funds, euro and Schengen.', '欧盟资金、欧元与申根。'), g('C', 'A small NATO army.', '北约内之小规模军队。'), OC, EU_T,
           g('B', 'Stable EU democracy.', '稳定之欧盟民主。'), g('C', 'Emigration and ageing.', '外移与老化。'))],
  SLO: [CC(g('B', 'The richest successor; smooth transition.', '最富裕之继承国；平稳转型。'), g('D', 'A small army after the Ten-Day War.', '十日战争后之小规模军队。'), OC, NT,
           g('B', 'Stable democracy and consensus.', '稳定之民主与共识。'), g('B', 'High welfare and low inequality.', '高福利与低不平等。')),
        CC(g('B', 'High income in the euro area.', '欧元区之高收入。'), g('D', 'A small NATO army.', '北约内之小规模军队。'), OC, EU_T,
           g('B', 'Stable EU democracy.', '稳定之欧盟民主。'), g('B', 'High welfare and low inequality.', '高福利与低不平等。'))],
  MKD: [CC(g('D', 'Embargo, sanctions and slow transition.', '禁运、制裁与缓慢转型。'), g('D', 'A small army.', '小规模军队。'), OC, NT,
           g('C', 'Democratic but fragile.', '民主然脆弱。'), g('C', 'Ethnic tension and poverty.', '民族紧张与贫困。')),
        CC(g('C', 'Slow growth and investment zones.', '缓慢增长与投资区。'), g('D', 'A small army.', '小规模军队。'), OC, NT,
           g('C', 'Power-sharing, then capture by one party.', '权力分享，继而一党把持。'), g('C', 'Emigration and division.', '外移与分裂。')),
        CC(g('C', 'Modest growth.', '温和增长。'), g('D', 'A small NATO army.', '北约内之小规模军队。'), OC, NT,
           g('C', 'Democratic alternation.', '民主轮替。'), g('C', 'Emigration and ageing.', '外移与老化。'))],
  BIH: [CC(g('D', 'A siege economy.', '围城经济。'), g('C', 'Held out against a stronger enemy.', '抵御强敌。'), OC, NT,
           g('D', 'A government holding a quarter of the land.', '仅据四分之一国土之政府。'), g('D', 'Genocide, siege and displacement.', '种族灭绝、围城与流离。')),
        CC(g('C', 'Aid-led recovery; low growth.', '援助带动之复苏；低增长。'), g('D', 'Armies merged only in 2006.', '军队至2006年方合并。'), OC, NT,
           g('D', 'Ethnic veto and an international overseer.', '民族否决与国际监督者。'), g('C', 'Emigration and segregated schools.', '外移与隔离学校。'))],
  RS: [CC(g('D', 'War economy and hyperinflation.', '战时经济与恶性通胀。'), g('B', 'Held 70% of Bosnia with the JNA\'s arsenal.', '凭人民军之武库据有波黑70%。'), OC, NT,
          g('D', 'A wartime nationalist leadership.', '战时民族主义领导层。'), g('D', 'Ethnic cleansing and genocide.', '种族清洗与种族灭绝。'))]}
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

# ------------------------------------------------------------------ 14. nominal years asserted (V46); rulers inside spans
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
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| administrations', AD[0], '…', AD[-1], '| records', XS)
