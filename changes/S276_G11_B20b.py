"""S276 — S3-G11-B20b: Italy 1796–1946 (B20 split by era by Xuhui, 2026-11-23): Sardinia–Italy (P00870, its label, phases 1720–1946, the
prime ministers of Sardinia and Italy), the Napoleonic Italian Republic (P00907) and Kingdom of Italy (P00923), the restored Duchy of Parma
(P00943), the Duchy of Lucca (P00951), the Kingdom of the Two Sicilies (P00956); the 1848 regimes tested (screening C105: the Sicilian
kingdom of 1848–1849 and the Republic of San Marco) (standards v1.58; S250 screening, batch plan B20). Every ruler row checked against the
English Wikipedia lists ("List of prime ministers of Sardinia", "List of prime ministers of Italy", "List of Sardinian monarchs", "King of
Italy", "Duke of Parma", "Duchy of Lucca", "Kingdom of the Two Sicilies", "Republic of San Marco") and WorldStatesmen "Italy", "Italian States
A–N" and "P–V", read in the built-in browser (2026-11-23); re-phasing, dated attributes, codes, per-phase measures, events, flags, relations,
unions, administrations (W10), crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S276). Report notes/sessions/2026-11-23-S276-G11-B20b.md. Templates: changes/S275_G11_B20a.py, changes/S273_G11_B19a.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The label of P00870: 'a' keep "Kingdom of Italy" (§8 label rule 2: Sardinia 1720–1861 covers 141 of 226 years, under two-thirds, so the
     latest name), with "Kingdom of Sardinia" as the official and conventional name 1720–1861 | 'b' relabel "Kingdom of Sardinia".
  D2 Restored Parma 1848–1849: 'a' a gap (the duke left in April 1848; provisional government, Sardinian annexation and Austrian military
     governors until Charles III entered Parma, 25 August 1849: about 16 months) | 'b' one span 1814–1859 (the legacy reading).
  D3 Lucca's start: 'a' 1817 (Maria Luisa took possession on 22 November 1817; Austrian governors 1814–1817; nominal start 1815) | 'b' 1815.
  D4 The Sicilian kingdom of 1848–1849 (C105): 'a' added (I3: parliament, government and army held the island except Messina's citadel
     for 16 months) | 'b' recorded `i3`.
  D5 The Republic of San Marco (C105): 'a' added (I3: 17 months, Venice and at first most of Venetia) | 'b' recorded `i3`.

Run from the repo root:  python changes/S276_G11_B20b.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S276')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
SE = 'reg.south_europe'
ITA, IREP, IKIN, PARR, LUC, TSIC = 'P00870', 'P00907', 'P00923', 'P00943', 'P00951', 'P00956'
SAV, AUS, FREP, FEMP, PAP, TUS, MOD, BNAP, BSIC, PAR, REPI, GER, UK, USA, FR2, FR3 = (
    'P00702', 'P00726', 'P00904', 'P00920', 'P00317', 'P00788', 'P00725', 'P00877', 'P00878', 'P00793', 'P01120', 'P01073', 'P00859', 'P00895',
    'P01008', 'P01033')
TAG = ('S3-G11-B20b (S276): ', 'S3-G11-B20b（S276）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, HOG, HOS = 'monarch', 'regent', 'head_of_government', 'head_of_state'
KING, DUKE, DUCH, RGT, PM, PCM = 'title.king', 'title.duke_gongjue', 'title.duchess', 'title.regent_shezheng', 'title.prime_minister', \
    'title.president_of_the_council_of_ministers'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LS=('enwiki_italy_b20b', 'English Wikipedia, "List of prime ministers of Sardinia", "List of prime ministers of Italy", "List of Sardinian monarchs", '
        '"King of Italy", "Duke of Parma", "Duchy of Lucca", "Kingdom of the Two Sicilies", "Republic of San Marco", "Sicilian revolution of 1848", '
        '"Italian Republic (Napoleonic)", "Kingdom of Italy (Napoleonic)", "Duchy of Parma and Piacenza", "Flag of Italy" and the event articles (read through '
        'the API in the built-in browser, S276)', 'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Italy',
        'The kings of Sardinia from 17 February 1720 and of Italy from 17 March 1861 to 12 June 1946; the prime ministers of Sardinia from Balbo (18 March 1848) '
        'and of Italy from Cavour (23 March 1861) to De Gasperi; Marie Louise duchess of Parma from 11 April 1814, Charles II, Charles III, Robert I; Maria '
        'Luisa of Lucca invested in 1815 but in possession only from 1817; the kings of the Two Sicilies from 12 December 1816 to 20 March 1861; the Sicilian '
        'state of 12 January 1848 – 15 May 1849 under Ruggero Settimo; the Republic of San Marco, 22 March 1848 – 28 August 1849, under Manin; the flags.'),
    WI=('worldstatesmen_italy_b20b', 'WorldStatesmen.org, "Italy" (Italy.htm: chronology, kings, the Lieutenant General of the Realm, prime ministers) (read in '
        'the built-in browser, S276)', 'https://www.worldstatesmen.org/Italy.htm',
        'The Kingdom of Italy from 18 March 1861; Rome annexed 20 September 1870; the government at Brindisi 10 September 1943 – 11 February 1944 and Salerno to '
        '17 July 1944; Umberto Lieutenant General of the Realm 5 July 1944 – 9 May 1946; Umberto II to 18 June 1946; the prime ministers with days, Mussolini '
        '"Head of Government" from 3 January 1926.'),
    WA=('worldstatesmen_italy_a_b20b', 'WorldStatesmen.org, "Italian States A–N" (Italy_states.htm: Lombardy, Lucca) (read in the built-in browser, S276)',
        'https://www.worldstatesmen.org/Italy_states.htm',
        'The President of the Italian Republic (26 January 1802 – 18 March 1805) and Vice-President Melzi; Napoleon King of Italy (18 March 1805 – 11 April '
        '1814) and the viceroy Eugène (8 June 1805 – 23 April 1814); Lucca under Austrian governors 11 May 1814 – 22 November 1817, Maria Luisa from 22 '
        'November 1817, Carlo Lodovico 13 March 1824 – 5 October 1847.'),
    WB=('worldstatesmen_italy2_b20b', 'WorldStatesmen.org, "Italian States P–V" (Italy_states2.htm: Sardinia, Parma, Two Sicilies with Sicily, Venice) (read in '
        'the built-in browser, S276)', 'https://www.worldstatesmen.org/Italy_states2.htm',
        'Sardinia: the kings, Charles Albert regent 12 March – 25 April 1821, the ministers and the prime ministers from 8 March 1848, Cagliari the capital '
        '1798–1814; Parma: Maria Luigia from 6 April 1814 (in Parma from 20 April 1816), Carlo II to 11 April 1848, the provisional government, the Sardinian '
        'annexation 30 June – 17 August 1848, Austrian military governors to 25 August 1849, Carlo III, Roberto I and the regent Luisa to 9 June 1859; the '
        'Two Sicilies: the kings, the presidents of the council of ministers, the constitutions of 1820, 1848 and 1860, the Austrian occupation 1821–1827; '
        'Sicily: Settimo president of the general committee and of the provisional government (14 January 1848 – 22 April 1849), Neapolitan rule restored 5 '
        'May 1849; Venice: Manin 23 March – 5 July 1848, Castelli to 7 August, the Sardinian commissioners 7–11 August, Manin 11 August 1848 – 24 August 1849.'),
    OH=('ohio_1848_b20b', 'Ohio University, Encyclopedia of 1848 Revolutions (ed. J. Chastain): "Two Sicilies, Kingdom of, 1848–49", "Venice and the Revolution '
        'of 1848–1849", "Lombardy Venetia 1848–1849", "Manin, Daniele", "Parma" (read through search extracts, S276)', 'https://sites.ohio.edu/chastain/rz/twosicil.htm',
        'Settimo, elected president of the kingdom by the Sicilian parliament (March 1848), appointed a provisional government; Manin proclaimed the Republic of '
        'St Mark, the assembly voted fusion with Piedmont and re-proclaimed the republic (13 August 1848), and Venice surrendered on 22–27 August 1849; '
        'provisional governments in Parma and Piacenza voted for union with Piedmont (May 1848).'),
    LU=('lucca_1817_b20b', 'Palazzo Ducale di Lucca, "The Palace: the Bourbons"; Catholic Encyclopedia "Lucca" (read through search extracts, S276)',
        'https://palazzoducale.lucca.it/en/node/374',
        'Maria Luisa of Bourbon arrived in Lucca in 1817 and installed herself in the duchy given as compensation until Parma fell vacant, ruling as an absolute '
        'sovereign; "in 1817 it was given to Maria Luisa … whose son Carlo Ludovico ceded it to Tuscany in 1847".'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SI = ';'.join((W, LS, WI))
SB = ';'.join((W, LS, WB))
SIB = ';'.join((W, LS, WI, WB))
SA = ';'.join((W, LS, WA))
SBO = ';'.join((W, LS, WB, OH))
SAL = ';'.join((W, LS, WA, LU))


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2 a): a change of government type', '强制分界（Ph2 a）：政体更替')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ date notes (S272 mini-format): 'D.M.Y', 'M.Y', 'Y', ranges with '–', terms with '; '
MON_EN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
def _tok(t, fill=()):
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
def N(wiki, ws='=', xen='', xzh=''):
    we, wz = D(wiki)
    se, sz = (we, wz) if ws == '=' else D(ws)
    en = f'enwiki list: {we}; WorldStatesmen: {se}' + (f'. {xen}' if xen else '')
    zh = f'英文维基列表：{wz}；WorldStatesmen：{sz}' + (f'。{xzh}' if xzh else '')
    return en, zh


# ------------------------------------------------------------------ 0. vocabulary
def g_(x):
    return f'{float(x):g}'
d.set_term('places', 'place.venice', lat=g_('45.4375'), lon=g_('12.335833'), wikidata='Q641', source=W,
           reason='coordinates and QID from the enwiki API "Venice" (S276)')
d.add_term('titles', id='title.president_of_the_provisional_government_linshizhengfuzhuxi', en='President of the Provisional Government', zh='临时政府主席',
           note_en='Head of a provisional revolutionary government (Sicily and Venice, 1848–1849)', note_zh='临时革命政府之首脑（西西里与威尼斯，1848—1849年）',
           gender='n', rank_note='', source=W)
d.add_term('titles', id='title.lieutenant_general_of_the_realm', en='Lieutenant General of the Realm', zh='王国中将',
           note_en='The Italian heir exercising the royal prerogatives for the king (Luogotenente generale del Regno, 1944–1946)',
           note_zh='代国王行使王权之意大利王储（王国中将，1944—1946年）', gender='n', rank_note='', source=W)

# ------------------------------------------------------------------ 1. polities and spans
d.set_polity(ITA, source=SIB, enwiki='Kingdom of Italy', wikidata='Q172579', present_day_codes='ITA;FRA;SVN;VAT')
assert [(s['start'], s['end']) for s in d.spans(ITA)] == [('1720', '1946')]
d.set_span(ITA, 1, start_precision=X, end_precision=X, certainty=C, source=SIB,
           note_en=TAG[0] + 'The Kingdom of Sardinia, from the handover of the island to Victor Amadeus II under the Treaty of The Hague (17 February 1720, taken '
           'over in August; P02214 before): a separate realm in personal union with the Savoyard states (P00702, v1.15), governed from Turin through viceroys '
           'at Cagliari. When the French took the mainland the court lived on the island (Charles Emmanuel IV in 1799, Victor Emmanuel I in 1806–1814; '
           'WorldStatesmen: Cagliari the capital 1798–1814). The Perfect Fusion (29 November 1847) merged the mainland states into the kingdom; Charles '
           'Albert granted the Statuto (4 March 1848, v1.4). After annexing Lombardy (1859), central Italy (1860) and the Two Sicilies (1860–1861) it took '
           'the name Kingdom of Italy (law of 17 March 1861) under the same king, regnal number, constitution and parliament: a change of name and title by '
           'the same state (v1.7). Venetia (1866), Rome (1870) and Trento and Trieste (1919–1920) followed. Mussolini\'s dictatorship (1925–1943) kept the '
           'monarchy. After the armistice of September 1943 the king\'s government held the south while Germany occupied the north and set up the Italian '
           'Social Republic (recorded in X1034): capital lost, territory held (§3.3a). Ends with the institutional referendum (2 June 1946) and the '
           'republic (P01120; Umberto II left on 13 June 1946).',
           note_zh=TAG[1] + '撒丁王国，自依海牙条约将该岛交予维托里奥·阿梅迪奥二世（1720年2月17日，8月接管；此前为P02214）起：与萨伏依诸邦共主之独立王国（P00702，'
           'v1.15），自都灵经卡利亚里总督治理。法军据大陆时宫廷居于岛上（1799年卡洛·埃马努埃莱四世，1806—1814年维托里奥·埃马努埃莱一世；WorldStatesmen：'
           '1798—1814年以卡利亚里为首都）。“完全合并”（1847年11月29日）将大陆诸邦并入王国；卡洛·阿尔贝托颁布《宪章》（1848年3月4日，v1.4）。并吞伦巴第（1859年）、'
           '中意大利（1860年）与两西西里（1860—1861年）后，依1861年3月17日法律改称意大利王国，国王、君号序数、宪法与议会如故：同一国家更改国名与称号（v1.7）。'
           '继得威尼西亚（1866年）、罗马（1870年）与特伦托、的里雅斯特（1919—1920年）。墨索里尼独裁（1925—1943年）保留君主制。1943年9月停战后，国王政府据南方，'
           '德国占领北方并设意大利社会共和国（记于X1034）：失首都而保有领土（§3.3a）。1946年6月2日国体公投与共和国（P01120；翁贝托二世于1946年6月13日离境）而止。')

d.set_polity(IREP, source=SA, enwiki='Italian Republic (Napoleonic)', wikidata='Q723118', present_day_codes='ITA')
d.set_span(IREP, 1, start_precision=X, end_precision=X, certainty=C, source=SA,
           note_en=TAG[0] + 'The Italian Republic, created when the Consulta of Lyon gave the Cisalpine Republic a new constitution and elected Napoleon president '
           'and Francesco Melzi d\'Eril vice-president (26 January 1802; Melzi installed at Milan, 14 February): a head of state shared with France over the '
           'republic\'s own government, army and laws (personal union, v1.15; I2 v1.22 T3 tested in S62). Nominal start: 1797 (the Cisalpine Republic, whose '
           'councils and directors the French appointed and purged, recorded in X1024). Ends when Napoleon took the title King of Italy (17–18 March 1805; '
           'R1).',
           note_zh=TAG[1] + '意大利共和国，里昂协商会议授奇萨尔皮纳共和国新宪法，推拿破仑为总统、弗朗切斯科·梅尔齐·戴里尔为副总统（1802年1月26日；梅尔齐于2月14日'
           '在米兰就任）而成立：元首与法国共有，共和国保有本国政府、军队与法律（共主，v1.15；I2 v1.22 T3，S62已检验）。名义起始：1797年（奇萨尔皮纳共和国，其议会与'
           '督政官由法国任命并清洗，记于X1024）。拿破仑称意大利国王（1805年3月17—18日；R1）而止。')

d.set_polity(IKIN, source=SA, enwiki='Kingdom of Italy (Napoleonic)', wikidata='Q223936', present_day_codes='ITA')
d.set_span(IKIN, 1, start_precision=X, end_precision=X, certainty=C, source=SA,
           note_en=TAG[0] + 'The Kingdom of Italy, proclaimed when the Italian Republic\'s council offered Napoleon the crown (17 March 1805; crowned at Milan, 26 '
           'May): a change of state form (R1). Governed by the viceroy Eugène de Beauharnais (from 8 June 1805) in personal union with the French Empire '
           '(v1.15; kept under I2 T3, S62); it gained Venetia (1806), the Marche (1808) and Trentino (1810). Ends with Napoleon\'s abdication (11 April 1814), '
           'the rising in Milan (20 April) and the Allied occupation (23 April 1814); Lombardy and Venetia passed to Austria (recorded in X1026).',
           note_zh=TAG[1] + '意大利王国，意大利共和国议会向拿破仑献王冠（1805年3月17日；5月26日于米兰加冕）而宣告成立：国家形态变更（R1）。由总督欧仁·德·博阿尔内（1805年'
           '6月8日起）治理，与法兰西帝国共主（v1.15；依I2 T3保留，S62）；先后得威尼西亚（1806年）、马尔凯（1808年）与特伦蒂诺（1810年）。拿破仑退位（1814年4月11日）、'
           '米兰起事（4月20日）与盟军占领（1814年4月23日）而止；伦巴第与威尼西亚归奥地利（记于X1026）。')

# --- restored Parma: a gap 1848–1849 (D2 a); the touching spans through set_span(end) + add_span (S264)
d.set_polity(PARR, source=SB, enwiki='Duchy of Parma and Piacenza', present_day_codes='ITA')
assert [(s['start'], s['end']) for s in d.spans(PARR)] == [('1814', '1859')]
d.set_span(PARR, 1, end=1848, start_precision=X, end_precision=X, certainty=C, source=SB,
           note_en=TAG[0] + 'The Duchy of Parma, Piacenza and Guastalla, given for life to Napoleon\'s wife Marie Louise by the Treaty of Fontainebleau (11 April '
           '1814) and the Congress of Vienna rather than to the Bourbon-Parma heir, so it is not a continuation of the old duchy (§3.4; P00793 ended in 1802). '
           'Her council of state governed in her name until she arrived (20 April 1816). The rising of February–August 1831 lasted under a year. On her death '
           'the Bourbon-Parma line succeeded under Charles II, formerly Duke of Lucca (17 December 1847; Guastalla passed to Modena). The span breaks when the '
           'revolution of 1848 drove Charles II out (18 April 1848; D2 a).',
           note_zh=TAG[1] + '帕尔马、皮亚琴察与瓜斯塔拉公国，依枫丹白露条约（1814年4月11日）与维也纳会议授予拿破仑之妻玛丽·路易丝终身领有，而非波旁—帕尔马继承人，故不延续'
           '旧公国（§3.4；P00793止于1802年）。其抵达（1816年4月20日）前由国务会议以其名义施政。1831年2—8月起事不足一年。其卒后由原卢卡公爵查理二世继承，波旁—帕尔马一系'
           '复位（1847年12月17日；瓜斯塔拉归摩德纳）。1848年革命逐查理二世（1848年4月18日；D2 a）时中断。')
PH = {}
d.add_span(PARR, start=1849, end=1859, start_precision=X, end_precision=X, certainty=C, source=SBO,
           note_en='After a gap (1848–1849: the provisional government, the annexation to Sardinia of 30 June – 17 August 1848, then Austrian military governors '
           'until 25 August 1849; recorded as an administration; D2 a), Charles III, in whose favour Charles II had abdicated (14 March 1849), entered Parma '
           '(25 August 1849; §3.3: the same house and title, about 16 months). After his assassination (1854) the duchess Louise ruled as regent for Robert I. '
           'Ends when she left Parma in the Second Italian War of Independence (9 June 1859); a Sardinian commissioner governed from 17 June and the assembly '
           'deposed the house (11 September 1859). Nominal end: 1860 (the annexation to Sardinia after the plebiscite of March 1860).',
           note_zh='经中断（1848—1849年：临时政府，1848年6月30日至8月17日并入撒丁，继由奥地利军事总督治理至1849年8月25日；另记为行政区；D2 a）后，查理二世已让位予查理三世'
           '（1849年3月14日），后者入帕尔马（1849年8月25日；§3.3：同一家族与称号，约十六个月）。其遇刺（1854年）后，公爵夫人路易丝为罗贝托一世摄政。第二次意大利独立'
           '战争中其离开帕尔马（1859年6月9日）而止；撒丁专员自6月17日治理，议会废黜该家族（1859年9月11日）。名义终止：1860年（1860年3月公投后并入撒丁）。',
           phase=P(1849, 1859, 'Charles III and Robert I', '查理三世与罗贝托一世',
                   'After the gap, from Charles III\'s entry into Parma (1849; Ph2 c): his authoritarian rule and assassination (1854), Louise\'s regency for Robert I, '
                   'until she left in the Second Italian War of Independence (1859).',
                   '中断之后，自查理三世入帕尔马（1849年；Ph2 c）起：其专断统治与遇刺（1854年），路易丝为罗贝托一世摄政，至第二次意大利独立战争中其出走（1859年）止。'))

# --- Lucca from 1817 (D3 a)
d.set_polity(LUC, source=SAL, enwiki='Duchy of Lucca', wikidata='Q158290', present_day_codes='ITA')
d.set_span(LUC, 1, start=1817, start_precision=X, end_precision=X, certainty=C, source=SAL,
           note_en=TAG[0] + 'The Duchy of Lucca of the Bourbon-Parma line, from Maria Luisa\'s taking possession through the Spanish envoy (22 November 1817; her '
           'entry 7 December 1817; D3 a). Nominal start: 1815 (the Congress of Vienna assigned Lucca to her on 9 June 1815, but she refused the settlement '
           'until the powers granted her house the reversion of Parma in 1817; Austrian governors held Lucca from May 1814, recorded as an administration). '
           'Her son Charles Louis (Charles I) ceded the duchy to Tuscany in advance (treaty of October 1847; abdication 5 October), shortly before he '
           'succeeded to Parma as Charles II. Elisa Bonaparte\'s Principality of Lucca and Piombino (1805–1814) is recorded in X1024.',
           note_zh=TAG[1] + '波旁—帕尔马一系之卢卡公国，自玛丽亚·路易莎经西班牙使节接管（1817年11月22日；12月7日入城；D3 a）起。名义起始：1815年（维也纳会议于1815年6月9日'
           '以卢卡予之，然其拒绝此安排，至1817年列强许其家族对帕尔马之归复权；1814年5月起奥地利总督据卢卡，另记为行政区）。其子卡洛·路易吉（查理一世）预先将公国让予'
           '托斯卡纳（1847年10月条约；10月5日退位），旋即继承帕尔马为查理二世。埃莉萨·波拿巴之卢卡和皮翁比诺亲王国（1805—1814年）记于X1024。')

d.set_polity(TSIC, source=SB, enwiki='Kingdom of the Two Sicilies', wikidata='Q180393', present_day_codes='ITA')
d.set_span(TSIC, 1, start_precision=X, end_precision=X, certainty=C, source=SBO,
           note_en=TAG[0] + 'The Kingdom of the Two Sicilies, formed when Ferdinand IV of Naples and III of Sicily united his kingdoms by the law of 8 December 1816 '
           'as Ferdinand I (from 12 December, enwiki list) and abolished Sicily\'s separate institutions: a union creating a new state, with a new title and '
           'regnal number (R1). The Carbonari constitution of July 1820 – March 1821 lasted under a year and was ended by an Austrian army, which stayed to '
           '1827. In 1848–1849 the Sicilian revolution held the island for 16 months as a state of its own (D4 a) while the king held Naples, so the span '
           'continues. Ends with Garibaldi\'s conquest (Sicily from May, Naples from 7 September 1860), the plebiscite of 21 October 1860 and the fall of '
           'Gaeta (13 February 1861; Francis II reigned in name to 20 March 1861); annexed by Sardinia, which took the name Kingdom of Italy.',
           note_zh=TAG[1] + '两西西里王国，那不勒斯之斐迪南四世（西西里之斐迪南三世）依1816年12月8日法律合并两王国而称斐迪南一世（英文维基列表作12月12日起），并废除西西里'
           '之独立体制：以新国号与新君号建立新国家之联合（R1）。1820年7月至1821年3月烧炭党宪法不足一年，为奥军所终结，奥军驻至1827年。1848—1849年西西里革命以独立国家'
           '据岛十六个月（D4 a），国王仍据那不勒斯，故时段延续。加里波第征服（西西里自5月，那不勒斯自1860年9月7日）、1860年10月21日公投、加埃塔陷落（1861年2月13日；'
           '弗朗切斯科二世名义在位至1861年3月20日）而止；并入撒丁，撒丁改称意大利王国。')

# ------------------------------------------------------------------ 2. adds: the Sicilian kingdom of 1848–1849 (D4 a), the Republic of San Marco (D5 a)
SIC48 = d.add_polity(fields=dict(region_id=SE, evidence_tier='A', name_en='Kingdom of Sicily', name_zh='西西里王国', qualifier_en='1848–1849', qualifier_zh='1848—1849年',
                                 present_day_codes='ITA', founder_en='Ruggero Settimo', founder_zh='鲁杰罗·塞蒂莫',
                                 note_en='Screening C105 (S250), D4 a (S276)', note_zh='筛选C105（S250），D4 a（S276）'),
                     spans=[dict(start=1848, end=1849, start_precision=X, end_precision=X, certainty=C, source=SBO,
                                 note_en=TAG[0] + 'The Sicilian state of the revolution of 1848, from the rising in Palermo (12 January 1848), whose general committee under '
                                 'Ruggero Settimo took authority over the island; the parliament (from 25 March) declared Ferdinand II and his house deposed (13 April '
                                 '1848), proclaimed Sicily an independent kingdom within a future Italian federation, adopted the Fundamental Statute (10 July) and '
                                 'elected the Duke of Genoa king (11 July), who never accepted; Settimo governed as president of the kingdom with his ministries. It '
                                 'held the island with its own army and administration except the citadel of Messina (the city fell to the Neapolitans in September '
                                 '1848): I3 for 16 months (D4 a; v1.57 note: a frontier, not a patchwork). Recognised by no state. Ends with the Neapolitan '
                                 'reconquest (Catania, April; Palermo surrendered 15 May 1849).',
                                 note_zh=TAG[1] + '1848年革命之西西里国家，自巴勒莫起义（1848年1月12日）起，鲁杰罗·塞蒂莫领导之总委员会接管全岛权力；议会（3月25日起）宣布废黜斐迪南二世及其'
                                 '家族（1848年4月13日），宣告西西里为未来意大利联邦中之独立王国，通过《根本法》（7月10日），并选热那亚公爵为王（7月11日），其未接受；塞蒂莫以王国主席之名'
                                 '偕其内阁施政。除墨西拿要塞外以本国军队与行政据全岛（墨西拿城于1848年9月为那不勒斯所陷）：符合I3，十六个月（D4 a；v1.57注：连续边界而非零散区域）。'
                                 '未获任何国家承认。那不勒斯收复而止（4月卡塔尼亚；1849年5月15日巴勒莫投降）。')],
                     phases=[P(1848, 1849, 'Sicilian revolution', '西西里革命',
                               'From the Palermo rising (1848): the general committee, the parliament and the deposition of the Bourbons, the Fundamental Statute, the loss '
                               'of Messina (September 1848), until the Neapolitan reconquest (1849).',
                               '自巴勒莫起义（1848年）起：总委员会，议会与废黜波旁家族，《根本法》，失墨西拿（1848年9月），至那不勒斯收复（1849年）止。',
                               short=('the whole polity', '即政体全部'))],
                     ratings={}, source=SBO, reason_en='S276: the Sicilian kingdom of 1848–1849, screening C105, D4 a')
SMAR = d.add_polity(fields=dict(region_id=SE, evidence_tier='A', name_en='Republic of San Marco', name_zh='圣马可共和国', present_day_codes='ITA',
                                founder_en='Daniele Manin', founder_zh='达尼埃莱·马宁', enwiki='Republic of San Marco', wikidata='Q2037576',
                                note_en='Screening C105 (S250), D5 a (S276)', note_zh='筛选C105（S250），D5 a（S276）'),
                    spans=[dict(start=1848, end=1849, start_precision=X, end_precision=X, certainty=C, source=SBO,
                                note_en=TAG[0] + 'The Venetian Republic of 1848, proclaimed by Daniele Manin after the Austrians left Venice (22 March 1848); the cities of '
                                'Venetia except Verona joined it, and the Austrians retook the mainland by June 1848. The assembly voted fusion with Sardinia (4 July); '
                                'Sardinian commissioners governed only 7–11 August, when the Salasco armistice ended the fusion and Manin took power, confirmed as '
                                'president by the assembly (13 August 1848). Its own assembly, government, army and navy held Venice and the lagoon through the siege: '
                                'I3 for 17 months (D5 a). Ends with the capitulation (22–24 August 1849) and Radetzky\'s entry (27–28 August 1849).',
                                note_zh=TAG[1] + '1848年之威尼斯共和国，奥军撤出威尼斯后达尼埃莱·马宁宣告成立（1848年3月22日）；除维罗纳外威尼西亚诸城加入，至1848年6月奥军复取大陆。议会表决'
                                '与撒丁合并（7月4日）；撒丁专员仅于8月7—11日治理，萨拉斯科停战终结合并，马宁掌权，议会确认其为主席（1848年8月13日）。本国议会、政府、陆军与海军于围城中'
                                '据威尼斯与潟湖：符合I3，十七个月（D5 a）。投降（1849年8月22—24日）与拉德茨基入城（1849年8月27—28日）而止。')],
                    phases=[P(1848, 1849, 'Manin\'s republic', '马宁之共和国',
                              'From the rising in Venice (1848): the mainland cities lost by June, the fusion with Sardinia and its collapse (August 1848), the siege, '
                              'cholera and the bombardment, until the capitulation (1849).',
                              '自威尼斯起义（1848年）起：6月前失大陆诸城，与撒丁合并及其瓦解（1848年8月），围城、霍乱与炮击，至投降（1849年）止。',
                              short=('the whole polity', '即政体全部'))],
                    ratings={}, source=SBO, reason_en='S276: the Republic of San Marco, screening C105, D5 a')
assert (SIC48, SMAR) == ('P02218', 'P02219'), (SIC48, SMAR)

# ------------------------------------------------------------------ 3. re-phasing (§1a)
PH[ITA] = d.rephase(ITA, [
    P(1720, 1798, 'Savoyard Sardinia under the viceroys', '总督治下之萨伏依撒丁',
      'From the handover of the island (1720): the viceroys at Cagliari, Italian made the official language (1760–1764), Bogino\'s reforms and the '
      'refounded universities, the Sardinian revolt of 1793–1796 against Piedmontese officials, until the loss of the mainland (1798).',
      '自交接该岛（1720年）起：卡利亚里总督，意大利语定为官方语言（1760—1764年），博吉诺之改革与重建之大学，1793—1796年反皮埃蒙特官员之撒丁起事，至失大陆（1798年）止。'),
    P(1798, 1814, 'The court at Cagliari', '卡利亚里宫廷',
      'From Charles Emmanuel IV\'s surrender of the mainland (1798; Ph3: a capital move under the French occupation of the mainland): the king on the island '
      '(1799), Charles Felix as viceroy, Victor Emmanuel I resident from 1806 with British subsidies, until the return to Turin (1814).',
      '自卡洛·埃马努埃莱四世交出大陆（1798年；Ph3：大陆遭法国占领之迁都）起：国王驻岛（1799年），卡洛·费利切任总督，1806年起维托里奥·埃马努埃莱一世驻岛并受英国津贴，'
      '至返回都灵（1814年）止。'),
    P(1814, 1847, 'Restoration under the viceroys', '复辟后之总督治理',
      'From the return of the court to Turin (1814): the island again under viceroys, Charles Felix\'s code (1827), the enclosure edict (1820) and Charles '
      'Albert\'s abolition of feudalism (1836–1839), until the Perfect Fusion (1847).',
      '自宫廷返回都灵（1814年）起：岛再由总督治理，卡洛·费利切法典（1827年），圈地敕令（1820年）与卡洛·阿尔贝托废除封建制（1836—1839年），至“完全合并”（1847年）止。'),
    P(1847, 1848, 'The Perfect Fusion', '“完全合并”',
      'From the Perfect Fusion (1847; Ph3: the mainland states merged into the kingdom): Charles Albert\'s reforms of 1847, until the Statuto (1848).',
      '自“完全合并”（1847年；Ph3：大陆诸邦并入王国）起：卡洛·阿尔贝托1847年之改革，至《宪章》（1848年）止。',
      short=('a gain of more than a third of the territory (Ph3) and a change of government type (Ph2 a) at its end', '领土增加三分之一以上（Ph3），其终为政体更替（Ph2 a）')),
    P(1848, 1861, 'The Statuto and unification', '《宪章》与统一',
      'From the Statuto (1848; Ph2 a): the First Italian War of Independence and Novara (1849), d\'Azeglio and Cavour, the Crimean War, the Second War of '
      'Independence and the annexations of 1859–1860, the Expedition of the Thousand, until the proclamation of the Kingdom of Italy (1861).',
      '自《宪章》（1848年；Ph2 a）起：第一次意大利独立战争与诺瓦拉之战（1849年），达泽格利奥与加富尔，克里米亚战争，第二次独立战争与1859—1860年之并吞，千人远征，'
      '至宣告意大利王国（1861年）止。'),
    P(1861, 1876, 'The Historical Right', '历史右派时期',
      'From the proclamation of the Kingdom of Italy (1861; Ph4): the brigandage war in the south, the capital at Florence (1865), Venetia (1866), the capture '
      'of Rome (1870), the balanced budget, until the fall of the Right (1876).',
      '自宣告意大利王国（1861年；Ph4）起：南方剿匪战争，迁都佛罗伦萨（1865年），得威尼西亚（1866年），攻取罗马（1870年），预算平衡，至右派下台（1876年）止。'),
    P(1876, 1900, 'The Historical Left', '历史左派时期',
      'From the parliamentary revolution of 1876 (Ph4): Depretis and trasformismo, the Triple Alliance (1882), Eritrea and Adwa (1896), Crispi, the crisis of '
      'the end of the century, until Umberto I\'s assassination (1900).',
      '自1876年议会革命（Ph4）起：德普雷蒂斯与“转型主义”，三国同盟（1882年），厄立特里亚与阿杜瓦之战（1896年），克里斯皮，世纪末危机，至翁贝托一世遇刺（1900年）止。'),
    P(1900, 1915, 'The Giolittian era', '乔利蒂时代',
      'From Victor Emmanuel III\'s accession (1900): Giolitti\'s governments, industrial growth in the north, emigration, the Libyan war (1911–1912) and manhood '
      'suffrage (1912), until Italy entered the First World War (1915).',
      '自维托里奥·埃马努埃莱三世即位（1900年）起：乔利蒂诸内阁，北方工业增长，移民，利比亚战争（1911—1912年）与男子普选（1912年），至意大利加入第一次世界大战（1915年）止。'),
    P(1915, 1925, 'War and the rise of Fascism', '大战与法西斯之兴起',
      'From Italy\'s entry into the First World War (1915; Ph3): Caporetto and Vittorio Veneto, Trento and Trieste, the two red years (1919–1920), the March on '
      'Rome and Mussolini\'s coalition government (1922), the Matteotti crisis, until the dictatorship (1925).',
      '自意大利加入第一次世界大战（1915年；Ph3）起：卡波雷托与维托里奥韦内托，特伦托与的里雅斯特，“红色两年”（1919—1920年），进军罗马与墨索里尼之联合政府（1922年），'
      '马泰奥蒂危机，至独裁（1925年）止。'),
    P(1925, 1940, 'Fascist Italy', '法西斯意大利',
      'From Mussolini\'s speech of 3 January 1925 and the laws of 1925–1926 (Ph2 a): the one-party state, the Lateran Pacts (1929), the conquest of Ethiopia and '
      'the empire (1936), the Axis, Albania (1939), until Italy entered the Second World War (1940).',
      '自墨索里尼1925年1月3日演说与1925—1926年诸法（Ph2 a）起：一党制国家，拉特朗条约（1929年），征服埃塞俄比亚与帝国（1936年），轴心，阿尔巴尼亚（1939年），'
      '至意大利加入第二次世界大战（1940年）止。'),
    P(1940, 1943, 'Second World War', '第二次世界大战',
      'From Italy\'s entry into the war (10 June 1940): Greece, North Africa and the Soviet Union, the loss of the empire in East Africa (1941), the annexations '
      'in Yugoslavia, until the Allied landing in Sicily and Mussolini\'s fall (1943).',
      '自意大利参战（1940年6月10日）起：希腊、北非与苏联，失东非帝国（1941年），在南斯拉夫之并吞，至盟军登陆西西里与墨索里尼下台（1943年）止。',
      short=('the war years (Ph5, as the German Reich 1939–1945): a period with a character of its own in historiography', '战争年代（Ph5，同1939—1945年之德国）：史学上自成一期')),
    P(1943, 1946, 'From the armistice to the republic', '自停战至共和国',
      'From Mussolini\'s fall (25 July 1943; Ph2 a): the armistice of Cassibile, the Kingdom of the South at Brindisi and Salerno, the German occupation and the '
      'Resistance, the Lieutenancy of Umberto (1944) and the CLN governments, until the referendum (1946).',
      '自墨索里尼下台（1943年7月25日；Ph2 a）起：卡西比莱停战，布林迪西与萨莱诺之“南方王国”，德国占领与抵抗运动，翁贝托之摄政（1944年）与民族解放委员会诸政府，'
      '至公投（1946年）止。',
      short=('a mandatory boundary (Ph2 a), a foreign occupation and civil war (Ph3), and the end of the polity', '强制分界（Ph2 a），外国占领与内战（Ph3），并为政体之终'))],
    source=SIB, reason='re-phased (§1a)')

PH[IREP] = d.rephase(IREP, [
    P(1802, 1805, 'Presidency of Napoleon', '拿破仑任总统时期',
      'From the Consulta of Lyon (1802): Melzi\'s government, the concordat (1803), conscription and the national guard, until the proclamation of the kingdom '
      '(1805).', '自里昂协商会议（1802年）起：梅尔齐之政府，政教协定（1803年），征兵与国民卫队，至宣告王国（1805年）止。',
      short=('the whole polity', '即政体全部'))], source=SA, reason='re-phased (§1a)')
PH[IKIN] = d.rephase(IKIN, [
    P(1805, 1814, 'Viceroyalty of Eugène de Beauharnais', '欧仁·德·博阿尔内总督时期',
      'From Napoleon\'s coronation at Milan (1805): Venetia (1806), the Napoleonic codes, Italian troops in Spain and Russia (1812), until the abdication and '
      'the Allied occupation (1814).', '自拿破仑于米兰加冕（1805年）起：得威尼西亚（1806年），拿破仑法典，意大利军参与西班牙与俄国之役（1812年），至退位与盟军占领（1814年）止。',
      short=('the whole polity', '即政体全部'))], source=SA, reason='re-phased (§1a)')
PH[PARR] = d.rephase(PARR, [
    P(1814, 1847, 'Reign of Marie Louise', '玛丽·路易丝之治',
      'From the Treaty of Fontainebleau (1814): her council of state, Neipperg\'s ministry, the rising of 1831, the Teatro Regio and the Parma bridges, until '
      'her death (1847).', '自枫丹白露条约（1814年）起：其国务会议，奈佩格之执政，1831年起事，皇家剧院与帕尔马诸桥，至其卒（1847年）止。'),
    P(1847, 1848, 'Charles II', '查理二世',
      'From Charles II\'s succession (1847; Ph2 b): the loss of Guastalla, the Austrian garrison, the regency of March 1848, until he was driven out (1848).',
      '自查理二世继位（1847年；Ph2 b）起：失瓜斯塔拉，奥地利驻军，1848年3月之摄政，至其被逐（1848年）止。',
      short=('a mandatory boundary (Ph2 b) and the end of the span', '强制分界（Ph2 b）与时段之终')),
    P(1849, 1859, 'Charles III and Robert I', '查理三世与罗贝托一世',
      'After the gap, from Charles III\'s entry into Parma (1849; Ph2 c): his authoritarian rule and assassination (1854), Louise\'s regency for Robert I, '
      'until she left in the Second Italian War of Independence (1859).',
      '中断之后，自查理三世入帕尔马（1849年；Ph2 c）起：其专断统治与遇刺（1854年），路易丝为罗贝托一世摄政，至第二次意大利独立战争中其出走（1859年）止。')],
    source=SB, reason='re-phased (§1a)')
PH[LUC] = d.rephase(LUC, [
    P(1817, 1847, 'Maria Luisa and Charles Louis', '玛丽亚·路易莎与卡洛·路易吉',
      'From Maria Luisa\'s taking possession (1817): Ascanio Mansi\'s ministry, the Palazzo Ducale and the theatre of Lucca, Charles Louis\'s reign from 1824, '
      'until the cession to Tuscany (1847).', '自玛丽亚·路易莎接管（1817年）起：阿斯卡尼奥·曼西之执政，公爵宫与卢卡剧院，1824年起卡洛·路易吉之治，至让予托斯卡纳（1847年）止。')],
    source=SAL, reason='re-phased (§1a)')
PH[TSIC] = d.rephase(TSIC, [
    P(1816, 1830, 'Ferdinand I and Francis I', '斐迪南一世与弗朗切斯科一世',
      'From the union of the kingdoms (1816): the Carbonari revolution and the constitution of 1820–1821, the Austrian occupation (1821–1827), Medici\'s '
      'ministries, until Ferdinand II\'s accession (1830).',
      '自两国合并（1816年）起：烧炭党革命与1820—1821年宪法，奥地利占领（1821—1827年），梅迪奇诸内阁，至斐迪南二世即位（1830年）止。'),
    P(1830, 1848, 'Ferdinand II before 1848', '1848年前之斐迪南二世',
      'From Ferdinand II\'s accession (1830): army and fleet building, the Naples–Portici railway (1839), the cholera of 1837 and the Sicilian unrest, the sulphur '
      'crisis with Britain (1840), until the revolution of 1848.',
      '自斐迪南二世即位（1830年）起：建军与建舰，那不勒斯—波尔蒂奇铁路（1839年），1837年霍乱与西西里动荡，与英国之硫磺危机（1840年），至1848年革命止。'),
    P(1848, 1849, 'Constitution of 1848', '1848年宪法',
      'From the constitution of 10 February 1848 (Ph2 a): the Sicilian revolution, the events of 15 May 1848, the troops recalled from the north, until the '
      'parliament was dissolved and Sicily retaken (1849).',
      '自1848年2月10日宪法（Ph2 a）起：西西里革命，1848年5月15日事件，召回北方之军队，至解散议会与收复西西里（1849年）止。'),
    P(1849, 1860, 'The reaction after 1849', '1849年后之反动',
      'From the end of constitutional rule (1849; Ph2 a): the political trials, Gladstone\'s letters (1851), isolation from Britain and France, Francis II\'s '
      'accession (1859), until the constitution was restored under the pressure of Garibaldi\'s expedition (1860).',
      '自立宪统治结束（1849年；Ph2 a）起：政治审判，格莱斯顿书信（1851年），与英法隔绝，弗朗切斯科二世即位（1859年），至加里波第远征压力下恢复宪法（1860年）止。'),
    P(1860, 1861, 'Constitution of 1860 and the fall of the kingdom', '1860年宪法与王国覆亡',
      'From Francis II\'s restoration of the constitution (25 June 1860; Ph2 a): the loss of Naples, the Volturno, the siege of Gaeta, until its fall (1861).',
      '自弗朗切斯科二世恢复宪法（1860年6月25日；Ph2 a）起：失那不勒斯，沃尔图诺之战，加埃塔之围，至其陷落（1861年）止。',
      short=('a mandatory boundary (Ph2 a) and the end of the polity', '强制分界（Ph2 a）与政体之终'))],
    source=SB, reason='re-phased (§1a)')
PH[SIC48] = [x['phase_id'] for x in d.phases(SIC48)]
PH[SMAR] = [x['phase_id'] for x in d.phases(SMAR)]

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def find(pid_, name, s, role=None):
    rs = [r for r in d.t['rulers'] if r['polity_id'] == pid_ and r['name_en'] == name and r['start'] == str(s) and (role is None or r['role'] == role)]
    assert len(rs) == 1, (pid_, name, s, role, len(rs))
    return rs[0]
def chk(pid_, name, old, s, e, wiki, ws='=', xen='', xzh='', src=None, sp=X, ep=X, cert=C, role=None, **f):
    global N_SET
    r = find(pid_, name, old, role)
    nen, nzh = N(wiki, ws, xen, xzh)
    d.set_ruler(r['ruler_id'], source=src or SIB, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, role, title, en, zh, s, e, wiki, ws='=', xen='', xzh='', src=None, cert=C, sp=X, ep=X, **f):
    global N_ADD
    if wiki == '':
        nen, nzh = f'WorldStatesmen: {D(ws)[0]}' + (f'. {xen}' if xen else ''), f'WorldStatesmen：{D(ws)[1]}' + (f'。{xzh}' if xzh else '')
    else:
        nen, nzh = N(wiki, ws, xen, xzh)
    d.add_ruler(pid_, source=src or SIB, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1

# --- Sardinia–Italy: 12 monarch rows (enwiki "List of Sardinian monarchs", "King of Italy"; WorldStatesmen "Italian States P–V": Sardinia, "Italy")
for name, old, s, e, wiki, ws, xe, xz in [
        ('Victor Amadeus II', 1720, 1720, 1730, '17.2.1720–3.9.1730', '=', 'Abdicated', '退位'),
        ('Charles Emmanuel III', 1730, 1730, 1773, '3.9.1730–20.2.1773', '=', '', ''),
        ('Victor Amadeus III', 1773, 1773, 1796, '20.2.1773–16.10.1796', '=', '', ''),
        ('Charles Emmanuel IV', 1796, 1796, 1802, '16.10.1796–4.6.1802', '=', 'Surrendered the mainland in December 1798; on the island March – September 1799, then in '
         'exile in Florence, Rome and Naples; abdicated', '1798年12月交出大陆；1799年3—9月居岛上，后流亡佛罗伦萨、罗马与那不勒斯；退位'),
        ('Victor Emmanuel I', 1802, 1802, 1821, '4.6.1802–12.3.1821', '=', 'In exile in Rome and Naples to February 1806, then on the island to April 1814; abdicated in the '
         'revolution of 1821', '至1806年2月流亡罗马与那不勒斯，继居岛上至1814年4月；1821年革命中退位'),
        ('Charles Felix', 1821, 1821, 1831, '12.3.1821–27.4.1831', '25.4.1821–27.4.1831', 'At Modena when his brother abdicated; Charles Albert was regent until his return',
         '其兄退位时在摩德纳；其返回前由卡洛·阿尔贝托摄政'),
        ('Charles Albert', 1831, 1831, 1849, '27.4.1831–23.3.1849', '=', 'Abdicated after Novara', '诺瓦拉之战后退位'),
        ('Victor Emmanuel II', 1849, 1849, 1878, '23.3.1849–9.1.1878', '23.3.1849–9.1.1878', 'King of Sardinia; King of Italy from 17 March 1861 (WorldStatesmen: 18 March, the '
         'law\'s publication), keeping his regnal number', '撒丁国王；1861年3月17日起为意大利国王（WorldStatesmen：3月18日，法律公布日），保留君号序数'),
        ('Umberto I', 1878, 1878, 1900, '9.1.1878–29.7.1900', '=', 'Assassinated at Monza', '于蒙扎遇刺'),
        ('Victor Emmanuel III', 1900, 1900, 1946, '29.7.1900–9.5.1946', '=', 'Transferred his prerogatives to his son as Lieutenant General of the Realm (1944); abdicated',
         '将王权移交其子为王国中将（1944年）；退位'),
        ('Umberto II', 1946, 1946, 1946, '9.5.1946–12.6.1946', '9.5.1946–18.6.1946', 'Left Italy on 13 June 1946 after the referendum', '公投后于1946年6月13日离开意大利')]:
    chk(ITA, name, old, s, e, wiki, ws, xe, xz, src=SIB, role=MON)
add(ITA, REG, RGT, 'Charles Albert', '卡洛·阿尔贝托', 1821, 1821, '', '12.3.1821–25.4.1821', 'Prince of Carignano, regent for the absent Charles Felix after Victor Emmanuel I\'s '
    'abdication; granted the Spanish constitution, which the new king revoked', '卡里尼亚诺亲王，维托里奥·埃马努埃莱一世退位后为远方之卡洛·费利切摄政；颁布西班牙宪法，新王废之',
    src=';'.join((W, WB)), cert=PR)
add(ITA, REG, 'title.lieutenant_general_of_the_realm', 'Umberto', '翁贝托', 1944, 1946, '5.6.1944–9.5.1946', '5.7.1944–9.5.1946', 'Prince of Piedmont, exercising the '
    'royal prerogatives for Victor Emmanuel III after the liberation of Rome; King Umberto II from 9 May 1946 (enwiki "King of Italy", "Umberto II of Italy")',
    '皮埃蒙特亲王，罗马解放后代维托里奥·埃马努埃莱三世行使王权；1946年5月9日起为国王翁贝托二世（英文维基“意大利国王”“意大利的翁贝托二世”）', src=SIB, cert=C)

# --- the prime ministers: 42 legacy rows (1861–1946) checked, 11 Sardinian rows added (1848–1861); all titled Prime Minister (D-free; zhwiki 意大利总理)
HOG_SAR = [  # (en, zh, enwiki list, WorldStatesmen, note_en, note_zh)
    ('Cesare Balbo', '切萨雷·巴尔博', '18.3.1848–27.7.1848', '8.3.1848–27.7.1848', 'First President of the Council of Ministers under the Statuto', '《宪章》下首任部长会议主席'),
    ('Gabrio Casati', '加布里奥·卡萨蒂', '27.7.1848–15.8.1848', '=', 'The Milanese leader, in office during the fusion with Lombardy', '米兰领袖，在任于与伦巴第合并期间'),
    ('Cesare Alfieri di Sostegno', '切萨雷·阿尔菲耶里·迪索斯泰尼奥', '15.8.1848–11.10.1848', '=', '', ''),
    ('Ettore Perrone di San Martino', '埃托雷·佩罗内·迪圣马蒂诺', '11.10.1848–16.12.1848', '=', '', ''),
    ('Vincenzo Gioberti', '文琴佐·焦贝尔蒂', '16.12.1848–21.2.1849', '=', '', ''),
    ('Agostino Chiodo', '阿戈斯蒂诺·基奥多', '21.2.1849–27.3.1849', '=', '', ''),
    ('Claudio Gabriele de Launay', '克劳迪奥·加布里埃莱·德洛奈', '27.3.1849–7.5.1849', '=', '', ''),
    ('Massimo d\'Azeglio', '马西莫·达泽格利奥', '7.5.1849–22.10.1852', '7.5.1849–4.11.1852', '', ''),
    ('Camillo Benso', '卡米洛·班索', '22.10.1852–19.7.1859', '4.11.1852–19.7.1859', 'Count of Cavour; first time', '加富尔伯爵；第一次'),
    ('Alfonso La Marmora', '阿方索·拉·马尔莫拉', '19.7.1859–21.1.1860', '=', 'First time', '第一次')]
for en, zh, wiki, ws, xe, xz in HOG_SAR:
    kw = dict(alt_name_en='Count of Cavour', alt_name_zh='加富尔伯爵') if en == 'Camillo Benso' else {}
    add(ITA, HOG, PM, en, zh, int(wiki.split('–')[0].split('.')[-1]), int(wiki.split('–')[1].split('.')[-1]), wiki, ws, xe, xz, src=SB, **kw)
HOG_IT = [  # (key, legacy start, enwiki list, WorldStatesmen, note_en, note_zh); Tittoni (12–28 March 1905) left out: under a month (A.3)
    ('Camillo Benso', 1861, '21.1.1860–6.6.1861', '21.1.1860–6.6.1861', 'Count of Cavour; second time: prime minister of Sardinia, then of Italy from 23 March 1861; died in office',
     '加富尔伯爵；第二次：撒丁首相，1861年3月23日起为意大利首相；卒于任上'),
    ('Bettino Ricasoli', 1861, '12.6.1861–3.3.1862', '=', 'Minghetti acted for six days after Cavour\'s death (under a month, A.3)', '加富尔卒后明盖蒂代理六日（不足一月，A.3）'),
    ('Urbano Rattazzi', 1862, '3.3.1862–8.12.1862', '=', '', ''),
    ('Luigi Carlo Farini', 1862, '8.12.1862–24.3.1863', '=', '', ''),
    ('Marco Minghetti', 1863, '24.3.1863–28.9.1864', '=', '', ''),
    ('Alfonso La Marmora', 1864, '28.9.1864–20.6.1866', '28.9.1864–17.6.1866', 'Second time', '第二次'),
    ('Bettino Ricasoli', 1866, '20.6.1866–10.4.1867', '17.6.1866–10.4.1867', '', ''),
    ('Urbano Rattazzi', 1867, '10.4.1867–27.10.1867', '=', '', ''),
    ('Federico Menabrea', 1867, '27.10.1867–14.12.1869', '=', 'Luigi Federico Menabrea', '路易吉·费德里科·梅纳布雷亚'),
    ('Giovanni Lanza', 1869, '14.12.1869–10.7.1873', '14.12.1869–10.8.1873', '', ''),
    ('Marco Minghetti', 1873, '10.7.1873–25.3.1876', '10.8.1873–25.3.1876', '', ''),
    ('Agostino Depretis', 1876, '25.3.1876–24.3.1878', '=', '', ''),
    ('Benedetto Cairoli', 1878, '24.3.1878–19.12.1878', '=', '', ''),
    ('Agostino Depretis', 1878, '19.12.1878–14.7.1879', '=', '', ''),
    ('Benedetto Cairoli', 1879, '14.7.1879–29.5.1881', '=', '', ''),
    ('Agostino Depretis', 1881, '29.5.1881–29.7.1887', '28.5.1881–29.7.1887', 'Died in office', '卒于任上'),
    ('Francesco Crispi', 1887, '29.7.1887–6.2.1891', '29.7.1887–9.2.1891', '', ''),
    ('Antonio di Rudinì', 1891, '6.2.1891–15.5.1892', '9.2.1891–15.5.1892', 'Antonio Starabba, Marquess of Rudinì', '安东尼奥·斯塔拉巴，鲁迪尼侯爵'),
    ('Giovanni Giolitti', 1892, '15.5.1892–15.12.1893', '=', '', ''),
    ('Francesco Crispi', 1893, '15.12.1893–10.3.1896', '=', 'Resigned after Adwa', '阿杜瓦之战后辞职'),
    ('Antonio di Rudinì', 1896, '10.3.1896–29.6.1898', '10.3.1896–30.6.1898', '', ''),
    ('Luigi Pelloux', 1898, '29.6.1898–24.6.1900', '30.6.1898–25.6.1900', '', ''),
    ('Giuseppe Saracco', 1900, '24.6.1900–15.2.1901', '25.6.1900–15.2.1901', '', ''),
    ('Giuseppe Zanardelli', 1901, '15.2.1901–3.11.1903', '=', '', ''),
    ('Giovanni Giolitti', 1903, '3.11.1903–12.3.1905', '3.11.1903–16.3.1905', 'Tommaso Tittoni followed for 16 days (under a month, A.3)', '其后托马索·蒂托尼任十六日（不足一月，A.3）'),
    ('Alessandro Fortis', 1905, '28.3.1905–8.2.1906', '=', '', ''),
    ('Sidney Sonnino', 1906, '8.2.1906–29.5.1906', '8.2.1906–30.5.1906', '', ''),
    ('Giovanni Giolitti', 1906, '29.5.1906–11.12.1909', '30.5.1906–11.12.1909', '', ''),
    ('Sidney Sonnino', 1909, '11.12.1909–31.3.1910', '=', '', ''),
    ('Luigi Luzzatti', 1910, '31.3.1910–30.3.1911', '=', '', ''),
    ('Giovanni Giolitti', 1911, '30.3.1911–21.3.1914', '=', '', ''),
    ('Antonio Salandra', 1914, '21.3.1914–18.6.1916', '21.3.1914–19.6.1916', '', ''),
    ('Paolo Boselli', 1916, '18.6.1916–30.10.1917', '19.6.1916–30.10.1917', '', ''),
    ('Vittorio Emanuele Orlando', 1917, '30.10.1917–23.6.1919', '30.10.1917–24.6.1919', '', ''),
    ('Francesco Saverio Nitti', 1919, '23.6.1919–15.6.1920', '24.6.1919–16.6.1920', '', ''),
    ('Giovanni Giolitti', 1920, '15.6.1920–4.7.1921', '16.6.1920–4.7.1921', '', ''),
    ('Ivanoe Bonomi', 1921, '4.7.1921–26.2.1922', '=', '', ''),
    ('Luigi Facta', 1922, '26.2.1922–31.10.1922', '26.2.1922–30.10.1922', '', ''),
    ('Benito Mussolini', 1922, '31.10.1922–25.7.1943', '30.10.1922–25.7.1943', 'Il Duce; "Head of Government, Prime Minister Secretary of State" by the law of 24 December '
     '1925 (WorldStatesmen: from 3 January 1926); dismissed by the king after the Grand Council\'s vote', '“领袖”；依1925年12月24日法律为“政府首脑、首相兼国务秘书”（WorldStatesmen：'
     '1926年1月3日起）；法西斯大委员会表决后为国王免职'),
    ('Pietro Badoglio', 1943, '25.7.1943–18.6.1944', '25.7.1943–22.6.1944', 'At Brindisi and Salerno from September 1943', '1943年9月起驻布林迪西与萨莱诺'),
    ('Ivanoe Bonomi', 1944, '18.6.1944–21.6.1945', '22.6.1944–21.6.1945', '', ''),
    ('Ferruccio Parri', 1945, '21.6.1945–10.12.1945', '=', '', ''),
    ('Alcide De Gasperi', 1945, '10.12.1945–13.7.1946', '10.12.1945–17.8.1953', 'Acting head of state from 13 June 1946; prime minister of the republic after the polity\'s end',
     '1946年6月13日起代行国家元首；本政体终止后为共和国总理')]
for key, old, wiki, ws, xe, xz in HOG_IT:
    a_, b_ = wiki.split('–')
    s, e = int(a_.split('.')[-1]), min(int(b_.split('.')[-1]), 1946)
    chk(ITA, key, old, s, e, wiki, ws, xe, xz, src=SIB, role=HOG, title_id=PM)

# --- the Napoleonic Italian Republic and Kingdom: 4 legacy rows (enwiki articles; WorldStatesmen "Italian States A–N": Lombardy)
chk(IREP, 'Napoleon Bonaparte', 1802, 1802, 1805, '26.1.1802–17.3.1805', '26.1.1802–18.3.1805', 'President; First Consul and from 1804 Emperor of the French',
    '总统；法国第一执政，1804年起为法国皇帝', src=SA)
chk(IREP, 'Francesco Melzi d\'Eril', 1802, 1802, 1805, '26.1.1802–17.3.1805', '26.1.1802–17.3.1805', 'Vice-President, governing at Milan (installed 14 February 1802)',
    '副总统，驻米兰施政（1802年2月14日就任）', src=SA)
chk(IKIN, 'Napoleon Bonaparte', 1805, 1805, 1814, '17.3.1805–11.4.1814', '18.3.1805–11.4.1814', 'King of Italy; crowned at Milan 26 May 1805; abdicated at Fontainebleau',
    '意大利国王；1805年5月26日于米兰加冕；于枫丹白露退位', src=SA)
chk(IKIN, 'Eugène de Beauharnais', 1805, 1805, 1814, '7.6.1805–23.4.1814', '8.6.1805–23.4.1814', 'Viceroy of Italy, Napoleon\'s stepson', '意大利总督，拿破仑之继子', src=SA)

# --- restored Parma: 5 legacy rows (enwiki "Duke of Parma"; WorldStatesmen: Parma)
chk(PARR, 'Marie Louise', 1814, 1814, 1847, '11.4.1814–17.12.1847', '6.4.1814–17.12.1847', 'In Parma from 20 April 1816; at Piacenza during the rising of February – '
    'August 1831', '1816年4月20日起居帕尔马；1831年2—8月起事期间居皮亚琴察', src=SB)
chk(PARR, 'Charles II', 1847, 1847, 1848, '17.12.1847–17.5.1849', '17.12.1847–11.4.1848', 'Left Parma in April 1848; abdicated in exile (14 March 1849) inside the gap (D2 a)',
    '1848年4月离开帕尔马；于流亡中退位（1849年3月14日），在中断期内（D2 a）', src=SB)
chk(PARR, 'Charles III', 1849, 1849, 1854, '17.5.1849–27.3.1854', '25.8.1849–26.3.1854', 'Entered Parma on 25 August 1849; assassinated', '1849年8月25日入帕尔马；遇刺', src=SB)
chk(PARR, 'Robert I', 1854, 1854, 1859, '27.3.1854–9.6.1859', '26.3.1854–9.6.1859', 'A minor under his mother\'s regency; the provisional government held Parma for '
    'three days in May 1859', '年幼，由其母摄政；1859年5月临时政府据帕尔马三日', src=SB)
chk(PARR, 'Louise d\'Artois', 1854, 1854, 1859, '', '27.3.1854–9.6.1859', 'Regent for her son Robert I (enwiki "Duke of Parma": the regency)', '为其子罗贝托一世摄政（英文维基“帕尔马公爵”：摄政）', src=SB)
add(PARR, REG, RGT, 'Filippo Magawly Cerati', '菲利波·马加乌利·切拉蒂', 1814, 1816, '', '4.8.1814–20.4.1816', 'President of the council of state, governing for the absent '
    'Marie Louise until her arrival', '国务会议主席，于玛丽·路易丝抵达前代其施政', src=';'.join((W, WB)), cert=PR)

# --- Lucca: 2 legacy rows (enwiki "Duchy of Lucca"; WorldStatesmen: Lucca)
chk(LUC, 'Maria Luisa', 1815, 1817, 1824, '9.6.1815–13.3.1824', '22.11.1817–13.3.1824', 'Assigned Lucca by the Congress of Vienna; took possession only in November 1817 (D3 a); '
    'with the rank of a queen', '维也纳会议以卢卡授之；1817年11月始接管（D3 a）；享王后之礼', src=SAL)
chk(LUC, 'Charles I', 1824, 1824, 1847, '13.3.1824–5.10.1847', '=', 'Charles Louis; Charles II of Parma from December 1847', '即卡洛·路易吉；1847年12月起为帕尔马之查理二世', src=SAL)

# --- the Two Sicilies: 4 legacy rows (enwiki "Kingdom of the Two Sicilies"; WorldStatesmen: Two Sicilies) and heads of government under the constitutions
chk(TSIC, 'Ferdinand I', 1816, 1816, 1825, '12.12.1816–4.1.1825', '8.12.1816–4.1.1825', 'Ferdinand IV of Naples and III of Sicily', '即那不勒斯之斐迪南四世与西西里之斐迪南三世', src=SB)
chk(TSIC, 'Francis I', 1825, 1825, 1830, '4.1.1825–8.11.1830', '=', '', '', src=SB)
chk(TSIC, 'Ferdinand II', 1830, 1830, 1859, '8.11.1830–22.5.1859', '=', '', '', src=SB)
chk(TSIC, 'Francis II', 1859, 1859, 1861, '22.5.1859–20.3.1861', '22.5.1859–7.9.1860', 'At Gaeta from 6 September 1860 until its fall (13 February 1861)', '1860年9月6日起驻加埃塔，至其陷落（1861年2月13日）', src=SB)
for en, zh, ws, xe, xz in [
        ('Nicola Maresca Donnorso', '尼古拉·马雷斯卡·东诺尔索', '28.1.1848–3.4.1848', 'Duke of Serracapriola; in office when the constitution was granted (10 February 1848)', '塞拉卡普里奥拉公爵；颁布宪法（1848年2月10日）时在任'),
        ('Carlo Troya', '卡洛·特罗亚', '3.4.1848–15.5.1848', 'The liberal ministry, ended by the events of 15 May 1848', '自由派内阁，止于1848年5月15日事件'),
        ('Gennaro Spinelli', '真纳罗·斯皮内利', '16.5.1848–7.8.1849', 'Prince of Cariati', '卡里亚蒂亲王'),
        ('Antonio Spinelli', '安东尼奥·斯皮内利', '25.6.1860–9.1860', 'The constitutional ministry of 1860', '1860年立宪内阁'),
        ('Francesco Casella', '弗朗切斯科·卡塞拉', '9.1860–2.1861', 'With the king at Gaeta', '随国王驻加埃塔')]:
    a_, b_ = ws.split('–')
    add(TSIC, HOG, PCM, en, zh, int(a_.split('.')[-1]), int(b_.split('.')[-1]), '', ws, xe, xz, src=';'.join((W, WB)), cert=PR)

# --- the Sicilian kingdom of 1848–1849 and the Republic of San Marco (WorldStatesmen; enwiki articles)
PPG = 'title.president_of_the_provisional_government_linshizhengfuzhuxi'
add(SIC48, HOS, PPG, 'Ruggero Settimo', '鲁杰罗·塞蒂莫', 1848, 1849, '12.1.1848–15.5.1849', '14.1.1848–22.4.1849', 'President of the general committee, then (13 April 1848) of the '
    'provisional government, elected president of the kingdom by the parliament; the effective head of state (enwiki); left for Malta', '总委员会主席，继（1848年4月13日）任临时政府主席，'
    '议会选为王国主席；实际国家元首（英文维基）；后赴马耳他', src=SBO)
add(SMAR, HOS, PPG, 'Daniele Manin', '达尼埃莱·马宁', 1848, 1848, '3.1848–7.1848', '23.3.1848–5.7.1848', 'President of the provisional government of the Republic of Venice',
    '威尼斯共和国临时政府主席', src=SBO)
add(SMAR, HOS, PPG, 'Jacopo Castelli', '雅各布·卡斯泰利', 1848, 1848, '7.1848–8.1848', '5.7.1848–7.8.1848', 'President of the provisional government after the vote for fusion '
    'with Sardinia', '表决与撒丁合并后之临时政府主席', src=SBO)
add(SMAR, HOS, PPG, 'Daniele Manin', '达尼埃莱·马宁', 1848, 1849, '8.1848–8.1849', '11.8.1848–24.8.1849', 'Dictator (11–13 August 1848), president of the provisional '
    'government with Graziani and Cavedalis, then (7 March 1849) of the executive power with full powers', '独裁官（1848年8月11—13日），与格拉齐亚尼、卡韦达利斯共任临时政府主席，'
    '继（1849年3月7日）为握有全权之行政首脑', src=SBO)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows; legacy rows replaced
OLD = (ITA, IREP, IKIN, PARR, LUC, TSIC)
ALL = OLD + (SIC48, SMAR)
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
SRC = {ITA: SIB, IREP: SA, IKIN: SA, PARR: SB, LUC: SAL, TSIC: SB, SIC48: SBO, SMAR: SBO}
SPANS = {pid_: [(int(s['start']), int(s['end'])) for s in d.spans(pid_)] for pid_ in ALL}
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])

for pid_, val, s, e, nen, nzh in [
        (ITA, 'gov.mon.absolute', 1720, 1848, 'The king at Turin with his ministers; the island under a viceroy, its Stamenti rarely summoned (1793)', '国王驻都灵偕其大臣；岛由总督治理，等级议会罕召集（1793年）'),
        (ITA, 'gov.mon.constitutional', 1848, 1925, 'The Statuto Albertino: an elected Chamber, an appointed Senate, ministers responsible in practice to the Chamber',
         '《阿尔贝托宪章》：民选众议院，任命之参议院，大臣实际对众议院负责'),
        (ITA, 'gov.party', 1925, 1943, 'The Fascist one-party state under the monarchy: the laws of 1925–1926, opposition parties dissolved (November 1926), the Grand Council of '
         'Fascism a state organ (1928)', '君主制下之法西斯一党制国家：1925—1926年诸法，解散反对党（1926年11月），法西斯大委员会成为国家机关（1928年）'),
        (ITA, 'gov.mon.constitutional', 1943, 1946, 'The Statuto restored in form: royal governments, from 1944 those of the National Liberation Committee under the Lieutenancy and the '
         'provisional constitutional decree of 25 June 1944', '形式上恢复《宪章》：王室政府，1944年起为摄政下之民族解放委员会政府与1944年6月25日临时宪制法令'),
        (IREP, 'gov.rep', 1802, 1805, 'The constitution of Lyon: a president, vice-president and councils, with colleges of electors', '里昂宪法：总统、副总统与诸会议，另设选举团'),
        (IKIN, 'gov.mon', 1805, 1814, 'The king of Italy (Napoleon) ruling through a viceroy, a council of state and ministers', '意大利国王（拿破仑）经总督、国务会议与大臣施政'),
        (PARR, 'gov.mon.absolute', 1814, 1848, 'The duchess with her council of state and ministers', '女公爵偕其国务会议与大臣'),
        (PARR, 'gov.mon.absolute', 1849, 1859, 'The restored dukes, under martial law to 1854', '复辟之公爵，至1854年行戒严'),
        (LUC, 'gov.mon.absolute', 1817, 1847, 'The duchess and the duke ruling absolutely, the constitution of the Congress of Vienna disregarded', '女公爵与公爵专制，置维也纳会议所定宪法于不顾'),
        (TSIC, 'gov.mon.absolute', 1816, 1848, 'The king with his ministers; the constitution of July 1820 – March 1821 lasted under a year', '国王偕其大臣；1820年7月至1821年3月之宪法不足一年'),
        (TSIC, 'gov.mon.constitutional', 1848, 1849, 'The constitution of 10 February 1848: a parliament and a responsible ministry', '1848年2月10日宪法：议会与责任内阁'),
        (TSIC, 'gov.mon.absolute', 1849, 1860, 'The parliament dissolved (March 1849); the constitution suspended in practice', '解散议会（1849年3月）；宪法实际中止'),
        (TSIC, 'gov.mon.constitutional', 1860, 1861, 'The constitution restored by the sovereign act of 25 June 1860', '1860年6月25日君主令恢复宪法'),
        (SIC48, 'gov.provisional', 1848, 1849, 'The general parliament and a provisional government under a president, pending a king who never came', '总议会与主席领导之临时政府，以待始终未至之国王'),
        (SMAR, 'gov.provisional', 1848, 1849, 'The provisional government and the elected assembly of Venice', '临时政府与威尼斯民选议会')]:
    A(pid_, 'government_type', val, '', s, e, nen, nzh)

for pid_ in ALL:
    for a_, b_ in SPANS[pid_]:
        A(pid_, 'religion', 'rel.catholicism', 'official', a_, b_, 'Catholic Christianity, the state religion (Statuto art. 1; Lateran Pacts 1929); the Waldensians and the Jews, emancipated in 1848, '
          'under 5% without a status of their own' if pid_ == ITA else 'Catholic Christianity',
          '天主教，国教（《宪章》第1条；1929年拉特朗条约）；瓦勒度派与犹太人于1848年获解放，不足5%且无专门地位' if pid_ == ITA else '天主教')

for pid_, val, role, s, e, nen, nzh, cert in [
        (ITA, 'eth.italian', 'ruling', 1720, 1946, 'The house of Savoy with Piedmontese, then Italian, ministers and officials', '萨伏依家族及皮埃蒙特人、继为意大利人之大臣与官员', C),
        (ITA, 'eth.sardinian', 'predominant', 1720, 1847, 'Sardinians', '撒丁人', C),
        (ITA, 'eth.italian', 'majority', 1848, 1861, 'Piedmontese, Ligurians and from 1859 Lombards', '皮埃蒙特人、利古里亚人，1859年起兼伦巴第人', PR),
        (ITA, 'eth.french', 'small', 1848, 1860, 'Savoyards and the French-speaking people of Nice', '萨伏依人与尼斯之法语居民', PR),
        (ITA, 'eth.italian', 'predominant', 1861, 1946, 'Italians', '意大利人', C),
        (IREP, 'eth.italian', 'ruling', 1802, 1805, 'Melzi\'s government of Lombard and Emilian notables under the French president', '法国总统之下梅尔齐之伦巴第与艾米利亚名流政府', C),
        (IREP, 'eth.french', 'ruling', 1802, 1805, 'Napoleon as president and the French army', '拿破仑任总统与法军', C),
        (IREP, 'eth.italian', 'predominant', 1802, 1805, 'Lombards and Emilians', '伦巴第人与艾米利亚人', C),
        (IKIN, 'eth.french', 'ruling', 1805, 1814, 'Napoleon and the viceroy Eugène with French advisers', '拿破仑与总督欧仁及法国顾问', C),
        (IKIN, 'eth.italian', 'ruling', 1805, 1814, 'Italian ministers and the council of state', '意大利籍大臣与国务会议', C),
        (IKIN, 'eth.italian', 'predominant', 1805, 1814, 'Lombards, Venetians, Emilians and the people of the Marche', '伦巴第人、威尼斯人、艾米利亚人与马尔凯之民', C),
        (PARR, 'eth.austrian_german', 'ruling', 1814, 1847, 'Marie Louise of Austria with Austrian ministers (Neipperg, Werklein, Bombelles)', '奥地利之玛丽·路易丝及奥地利籍大臣（奈佩格、韦克莱因、邦贝勒）', C),
        (PARR, 'eth.italian', 'ruling', 1847, 1848, 'The Bourbon-Parma duke with Parmesan ministers', '波旁—帕尔马公爵及帕尔马籍大臣', PR),
        (PARR, 'eth.italian', 'ruling', 1849, 1859, 'The Bourbon-Parma dukes with Parmesan ministers', '波旁—帕尔马诸公爵及帕尔马籍大臣', PR),
        (PARR, 'eth.italian', 'predominant', 1814, 1848, 'Emilians', '艾米利亚人', C), (PARR, 'eth.italian', 'predominant', 1849, 1859, 'Emilians', '艾米利亚人', C),
        (LUC, 'eth.spaniard', 'ruling', 1817, 1824, 'Maria Luisa, infanta of Spain, with Lucchese ministers', '西班牙公主玛丽亚·路易莎及卢卡籍大臣', PR),
        (LUC, 'eth.italian', 'ruling', 1824, 1847, 'Charles Louis with Lucchese ministers (Mansi, Marchiò, Giorgini)', '卡洛·路易吉及卢卡籍大臣（曼西、马尔基奥、焦尔吉尼）', PR),
        (LUC, 'eth.italian', 'predominant', 1817, 1847, 'Lucchesi', '卢卡人', C),
        (TSIC, 'eth.italian', 'ruling', 1816, 1861, 'The Neapolitan Bourbons and their ministers', '那不勒斯波旁家族及其大臣', C),
        (TSIC, 'eth.italian', 'predominant', 1816, 1861, 'Neapolitans, Sicilians and the peoples of the southern provinces', '那不勒斯人、西西里人与南部诸省之民', C),
        (SIC48, 'eth.italian', 'ruling', 1848, 1849, 'The Sicilian nobility and liberals of Palermo', '巴勒莫之西西里贵族与自由派', C),
        (SIC48, 'eth.italian', 'predominant', 1848, 1849, 'Sicilians', '西西里人', C),
        (SMAR, 'eth.italian', 'ruling', 1848, 1849, 'Venetian liberals and lawyers under Manin', '马宁领导之威尼斯自由派与律师', C),
        (SMAR, 'eth.italian', 'predominant', 1848, 1849, 'Venetians', '威尼斯人', C)]:
    A(pid_, 'ethnic_group', val, role, s, e, nen, nzh, cert=cert)

for pid_, val, role, s, e, nen, nzh, cert in [
        (ITA, 'lang.spanish', 'official', 1720, 1764, 'Spanish of the Sardinian administration and courts, replaced by Italian (1760–1764)', '撒丁行政与法庭之西班牙语，为意大利语取代（1760—1764年）', C),
        (ITA, 'lang.italian', 'official', 1720, 1946, 'Italian, made the language of Sardinia\'s administration and schools in 1760–1764', '意大利语，1760—1764年定为撒丁行政与学校之语言', C),
        (ITA, 'lang.french', 'official', 1847, 1860, 'French of Savoy and Nice, usable in parliament under the Statuto (art. 62)', '萨伏依与尼斯之法语，依《宪章》（第62条）可用于议会', C),
        (ITA, 'lang.sardinian', 'predominant', 1720, 1847, 'Sardinian, with Sassarese, Gallurese and Catalan at Alghero', '撒丁语，另有萨萨里方言、加卢拉方言与阿尔盖罗之加泰罗尼亚语', C),
        (ITA, 'lang.piedmontese', 'major', 1847, 1861, 'Piedmontese', '皮埃蒙特语', PR),
        (ITA, 'lang.italian', 'predominant', 1861, 1946, 'Italian and the regional languages of Italy', '意大利语及意大利诸地方语言', C),
        (IREP, 'lang.italian', 'official', 1802, 1805, 'Italian', '意大利语', C), (IREP, 'lang.lombard', 'majority', 1802, 1805, 'Lombard and Emilian', '伦巴第语与艾米利亚语', PR),
        (IKIN, 'lang.italian', 'official', 1805, 1814, 'Italian, with French in the viceroy\'s administration', '意大利语，总督行政兼用法语', C),
        (IKIN, 'lang.lombard', 'major', 1805, 1814, 'Lombard', '伦巴第语', PR), (IKIN, 'lang.venetian', 'major', 1806, 1814, 'Venetian', '威尼斯语', PR),
        (PARR, 'lang.italian', 'official', 1814, 1848, 'Italian', '意大利语', C), (PARR, 'lang.italian', 'official', 1849, 1859, 'Italian', '意大利语', C),
        (PARR, 'lang.emilian', 'predominant', 1814, 1848, 'Emilian (Parmigiano, Piacentino)', '艾米利亚语（帕尔马方言、皮亚琴察方言）', PR),
        (PARR, 'lang.emilian', 'predominant', 1849, 1859, 'Emilian (Parmigiano, Piacentino)', '艾米利亚语（帕尔马方言、皮亚琴察方言）', PR),
        (LUC, 'lang.italian', 'official', 1817, 1847, 'Italian', '意大利语', C), (LUC, 'lang.italian', 'predominant', 1817, 1847, 'Tuscan (Lucchese)', '托斯卡纳语（卢卡方言）', C),
        (TSIC, 'lang.italian', 'official', 1816, 1861, 'Italian', '意大利语', C),
        (TSIC, 'lang.neapolitan', 'majority', 1816, 1861, 'Neapolitan and the southern dialects', '那不勒斯语及南方诸方言', PR),
        (TSIC, 'lang.sicilian', 'major', 1816, 1861, 'Sicilian', '西西里语', PR),
        (SIC48, 'lang.italian', 'official', 1848, 1849, 'Italian', '意大利语', C), (SIC48, 'lang.sicilian', 'predominant', 1848, 1849, 'Sicilian', '西西里语', C),
        (SMAR, 'lang.italian', 'official', 1848, 1849, 'Italian', '意大利语', C), (SMAR, 'lang.venetian', 'predominant', 1848, 1849, 'Venetian', '威尼斯语', C)]:
    A(pid_, 'language', val, role, s, e, nen, nzh, cert=cert)

for pid_, pl, s, e, nen, nzh in [
        (ITA, 'place.cagliari', 1720, 1847, 'Cagliari, seat of the viceroy and in 1799 and 1806–1814 of the court; the king resided at Turin', '卡利亚里，总督驻地，1799年与1806—1814年为宫廷所在；国王居都灵'),
        (ITA, 'place.turin', 1847, 1865, 'Turin', '都灵'), (ITA, 'place.florence', 1865, 1871, 'Florence (from 1865)', '佛罗伦萨（1865年起）'),
        (ITA, 'place.rome', 1871, 1946, 'Rome (from 1 July 1871); the government at Brindisi and Salerno from September 1943 to July 1944', '罗马（1871年7月1日起）；1943年9月至1944年7月政府驻布林迪西与萨莱诺'),
        (IREP, 'place.milan', 1802, 1805, 'Milan', '米兰'), (IKIN, 'place.milan', 1805, 1814, 'Milan, seat of the viceroy', '米兰，总督驻地'),
        (PARR, 'place.parma', 1814, 1848, 'Parma', '帕尔马'), (PARR, 'place.parma', 1849, 1859, 'Parma', '帕尔马'),
        (LUC, 'place.lucca', 1817, 1847, 'Lucca', '卢卡'),
        (TSIC, 'place.naples', 1816, 1860, 'Naples', '那不勒斯'), (TSIC, 'place.gaeta', 1860, 1861, 'Gaeta, the king\'s last fortress (September 1860 – February 1861)', '加埃塔，国王最后之要塞（1860年9月—1861年2月）'),
        (SIC48, 'place.palermo', 1848, 1849, 'Palermo', '巴勒莫'), (SMAR, 'place.venice', 1848, 1849, 'Venice', '威尼斯')]:
    A(pid_, 'capital', pl, 'seat', s, e, nen, nzh)

# ------------------------------------------------------------------ 6. names, relations, unions, lineage
for pid_, typ, en, zh, s, e, nen, nzh in [
        (ITA, 'official', 'Kingdom of Italy', '意大利王国', 1861, 1946, 'Regno d\'Italia, by the law of 17 March 1861 (D1 a: the label)', '依1861年3月17日法律称意大利王国（D1 a：标签）'),
        (ITA, 'conventional', 'Kingdom of Sardinia', '撒丁王国', 1720, 1861, 'The usual name before 1861 (enwiki "Kingdom of Sardinia")', '1861年前之常称（英文维基“撒丁王国”）'),
        (ITA, 'historiographic', 'Fascist Italy', '法西斯意大利', 1922, 1943, 'The Ventennio from the March on Rome to Mussolini\'s fall', '自进军罗马至墨索里尼下台之“二十年”'),
        (ITA, 'historiographic', 'Kingdom of the South', '南方王国', 1943, 1944, 'The king\'s government at Brindisi and Salerno', '国王政府驻布林迪西与萨莱诺'),
        (IREP, 'official', 'Italian Republic', '意大利共和国', 1802, 1805, 'Repubblica Italiana', '意大利共和国'),
        (IKIN, 'official', 'Kingdom of Italy', '意大利王国', 1805, 1814, 'Regno d\'Italia', '意大利王国'),
        (PARR, 'official', 'Duchy of Parma and Piacenza', '帕尔马与皮亚琴察公国', 1849, 1859, 'Without Guastalla, ceded to Modena in 1847', '不含1847年割予摩德纳之瓜斯塔拉'),
        (LUC, 'official', 'Duchy of Lucca', '卢卡公国', 1817, 1847, 'Ducato di Lucca', '卢卡公国'),
        (TSIC, 'official', 'Kingdom of the Two Sicilies', '两西西里王国', 1816, 1861, 'Regno delle Due Sicilie', '两西西里王国'),
        (SIC48, 'official', 'Kingdom of Sicily', '西西里王国', 1848, 1849, 'Regno di Sicilia, under the Fundamental Statute of 10 July 1848', '1848年7月10日《根本法》下之西西里王国'),
        (SMAR, 'official', 'Republic of Venice', '威尼斯共和国', 1848, 1849, 'Repubblica Veneta; from August 1848 "Venezia" in legislation (WorldStatesmen)', '威尼斯共和国；1848年8月起立法称“威尼斯”（WorldStatesmen）'),
        (SMAR, 'alternative', 'Republic of Saint Mark', '圣马可共和国', 1848, 1849, 'The informal name from the cry "Viva San Marco!"', '源于“圣马可万岁！”口号之非正式名称')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

for args, kw in [((IKIN, AUS, 'merged_into'), dict(start='1814', certainty=C, source=SA, note_en='Lombardy and Venetia passed to Austria (the Kingdom of Lombardy–Venetia, recorded in X1026)',
                                                     note_zh='伦巴第与威尼西亚归奥地利（伦巴第—威尼西亚王国，记于X1026）')),
                 ((SIC48, TSIC, 'split_from'), dict(start='1848', certainty=C, source=SBO, note_en='The Palermo rising and the deposition of the Bourbons', note_zh='巴勒莫起义与废黜波旁家族')),
                 ((SIC48, TSIC, 'merged_into'), dict(start='1849', certainty=C, source=SBO, note_en='The Neapolitan reconquest', note_zh='那不勒斯收复')),
                 ((SMAR, AUS, 'split_from'), dict(start='1848', certainty=C, source=SBO, note_en='The rising in Venice against Austrian rule', note_zh='威尼斯反奥地利统治之起义')),
                 ((SMAR, AUS, 'merged_into'), dict(start='1849', certainty=C, source=SBO, note_en='The capitulation of Venice', note_zh='威尼斯投降'))]:
    d.add_relation(*args, **kw)

# U0012 Savoy and Sardinia: P00870's member row re-cut at the Savoyard gap (1798–1814), as S266 did by hand
um = [r for r in d.t['union_members'] if r['union_id'] == 'U0012' and r['polity_id'] == ITA]
assert len(um) == 1 and (um[0]['start'], um[0]['end']) == ('1720', '1847'), um
um[0]['end'] = '1798'; um[0]['source'] = SB
um[0]['note_en'], um[0]['note_zh'] = 'To the surrender of the mainland (December 1798)', '至交出大陆（1798年12月）'
d._touch('union_members'); d._note('set_union_member', f'U0012;{ITA}', 'end 1847 -> 1798 (the Savoyard gap 1798–1814)', SB)
d.add_union_member('U0012', ITA, 1814, 1847, 'From the restoration on the mainland (May 1814) to the Perfect Fusion', '自大陆复辟（1814年5月）至“完全合并”', source=SB)
# U0017 France and Italy (Napoleon): the Italian Republic added
for pid_, s, e, nen, nzh in [(IREP, 1802, 1805, 'Napoleon president of the Italian Republic', '拿破仑任意大利共和国总统'),
                             (FREP, 1802, 1804, 'Napoleon First Consul', '拿破仑任第一执政'),
                             (FEMP, 1804, 1805, 'Napoleon Emperor of the French', '拿破仑任法国皇帝')]:
    d.add_union_member('U0017', pid_, s, e, nen, nzh, source=SA)
u = next(r for r in d.t['unions'] if r['union_id'] == 'U0017')
u['note_en'] = ('Napoleon was President of the Italian Republic (1802–1805) as First Consul and then Emperor of the French, and King of Italy (1805–1814), '
                'governing through the vice-president Melzi and the viceroy Eugène de Beauharnais.')
u['note_zh'] = '拿破仑以法国第一执政、继以法国皇帝身份兼任意大利共和国总统（1802—1805年）与意大利国王（1805—1814年），经副总统梅尔齐与总督欧仁·德·博阿尔内治理。'
d._touch('unions'); d._note('set_union', 'U0017', 'note: the Italian Republic added (S276)', SA)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def M(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    pe = '' if pm != 'estimate' else '; rough estimate'
    pz = '' if pm != 'estimate' else '；粗略估计'
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{pe}).',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{pz}）。')
def GA(a, ay, name, yrs_, en_x='', zh_x=''):
    return (a, ay, 'gis', CLIO, PR, f'Cliopatria "{name}" {yrs_}' + (f'; {en_x}' if en_x else ''), f'Cliopatria“{name}”{yrs_}年' + (f'；{zh_x}' if zh_x else ''))
def EA(a, ay, en, zh, cert=DI):
    return (a, ay, 'estimate', W, cert, en, zh)
def EP(p, py, en, zh, cert=DI, src=W):
    return (p, py, 'estimate', src, cert, en, zh)
def CP(p, py, en, zh, src=W):
    return (p, py, 'census', src, PR, en, zh)
def MM(a, p):
    return M(a[0], a[1], a[2], a[3], a[4], a[5], a[6], p[0], p[1], p[2], p[3], p[4], p[5], p[6])
ISL = ('the island of Sardinia with the small islands; estimate', '撒丁岛及诸小岛；估计')
KS = 'Kingdom of Sardinia'
KI = 'Kingdom of Italy'
MEAS = {
  ITA: [MM(EA(24.1, 1750, *ISL, cert=PR), CP(0.36, 1751, 'the count of 1751', '1751年计数')),
        MM(EA(24.1, 1806, *ISL, cert=PR), EP(0.45, 1800, 'about 1800', '约1800年')),
        MM(EA(24.1, 1830, *ISL, cert=PR), CP(0.52, 1838, 'the census of 1838', '1838年户口统计')),
        MM(GA(78.01, 1847, KS, '1815–1847', 'the mainland states with the island', '大陆诸邦连同本岛'), EP(4.9, 1848, 'about 1848', '约1848年')),
        MM(GA(78.06, 1855, KS, '1853–1858'), EP(5.17, 1857, 'WorldStatesmen: 5,168,000 in 1857', 'WorldStatesmen：1857年516.8万', cert=PR, src=WB)),
        MM(GA(274.77, 1871, KI, '1871–1884'), CP(26.8, 1871, 'the census of 1871', '1871年人口普查')),
        MM(GA(277.74, 1890, KI, '1885–1904'), CP(28.5, 1881, 'the census of 1881', '1881年人口普查')),
        MM(GA(277.57, 1912, KI, '1912–1915'), CP(34.67, 1911, 'WorldStatesmen: 34,671,377 in 1911', 'WorldStatesmen：1911年34,671,377', src=WI)),
        MM(GA(299.48, 1921, KI, '1920–1931'), CP(38.0, 1921, 'the census of 1921', '1921年人口普查')),
        MM(GA(295.59, 1935, KI, '1932–1935'), CP(42.4, 1936, 'the census of 1936', '1936年人口普查')),
        MM(EA(310, 1942, 'with the Province of Ljubljana and the Governorate of Dalmatia annexed in 1941; estimate (Cliopatria "Kingdom of Italy" 1942, 427.9, draws the '
              'occupied lands as well)', '含1941年并吞之卢布尔雅那省与达尔马提亚总督辖区；估计（Cliopatria“Kingdom of Italy”1942年之42.79万兼绘占领地）'),
           EP(45.4, 1942, 'WorldStatesmen: 45,387,000 in 1942', 'WorldStatesmen：1942年4538.7万', cert=PR, src=WI)),
        MM(GA(289.2, 1945, KI, '1945'), EP(45.0, 1945, 'about 1945', '约1945年'))],
  IREP: [MM(GA(45.75, 1803, 'Italian Republic', '1803–1804'), EP(3.6, 1803, 'about 1803', '约1803年'))],
  IKIN: [MM(GA(84.88, 1812, 'Italian Republic', '1812–1813', 'the layer keeps the republic\'s name; enwiki: 84,000 km² at its peak', '图层沿用共和国之名；英文维基：极盛时8.4万平方公里'),
            EP(6.5, 1812, 'enwiki: 6.5 million at its peak', '英文维基：极盛时650万', cert=PR))],
  PARR: [MM(GA(7.46, 1830, 'Duchy of Parma and Piacenza', '1815–1847'), EP(0.44, 1832, 'about 1832', '约1832年')),
         MM(GA(7.46, 1847, 'Duchy of Parma and Piacenza', '1815–1847'), EP(0.47, 1847, 'about 1847', '约1847年')),
         MM(GA(7.46, 1855, 'Duchy of Parma and Piacenza', '1849–1858'), EP(0.5, 1857, 'about 1857', '约1857年'))],
  LUC: [MM(EA(1.1, 1830, 'the duchy without Massa and Carrara; estimate', '公国，不含马萨与卡拉拉；估计'), EP(0.16, 1830, 'about 1830', '约1830年'))],
  TSIC: [MM(GA(91.43, 1825, 'Kingdom of the Two Sicilies', '1820–1847'), EP(7.42, 1827, 'enwiki: about 7,420,000 in 1827', '英文维基：1827年约742万', cert=PR)),
         MM(GA(91.43, 1840, 'Kingdom of the Two Sicilies', '1820–1847'), EP(7.9, 1840, 'enwiki: about 7,900,000 in 1840', '英文维基：1840年约790万', cert=PR)),
         MM(GA(69.25, 1848, 'Kingdom of the Two Sicilies', '1848', 'the mainland, Sicily being held by the revolution', '大陆，西西里为革命政权所据'),
            CP(6.38, 1848, 'enwiki: 6,382,706 on the mainland in 1848', '英文维基：1848年大陆6,382,706')),
         MM(GA(91.43, 1855, 'Kingdom of the Two Sicilies', '1849–1859'), CP(9.12, 1856, 'enwiki: 9,117,050 in 1856', '英文维基：1856年9,117,050')),
         MM(GA(56.55, 1860, 'Kingdom of the Two Sicilies', '1860', 'the mainland left to the king', '国王所余之大陆'), EP(6.99, 1860, 'enwiki: 6,986,906 on the mainland in 1859/60',
            '英文维基：1859/60年大陆6,986,906', cert=PR))],
  SIC48: [MM(EA(25.7, 1848, 'the island; estimate', '本岛；估计', cert=PR), CP(2.05, 1848, 'enwiki: 2,046,610 in Sicily in 1848', '英文维基：1848年西西里2,046,610'))],
  SMAR: [MM(GA(21.79, 1848, 'Italian Nationalists', '1848', 'the layer draws Venetia, held only in March–June 1848; afterwards Venice and the lagoon', '图层绘威尼西亚，仅于1848年3—6月据有；其后仅威尼斯与潟湖'),
            EP(2.2, 1848, 'Venetia in 1848', '1848年之威尼西亚'))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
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
    ('Consulta of Lyon', '里昂协商会议', 'evt.congress', 1802, 1802, [(IREP, 'party', ST_)],
     'The Cisalpine deputies summoned to Lyon adopted a new constitution, renamed the state the Italian Republic and elected Napoleon president (26 January 1802).',
     '应召赴里昂之奇萨尔皮纳代表通过新宪法，改国名为意大利共和国，并选拿破仑为总统（1802年1月26日）。', dict(source=SA)),
    ('Proclamation of the Napoleonic Kingdom of Italy', '宣告拿破仑意大利王国', 'evt.constitution', 1805, 1805, [(IREP, 'affected', EN_), (IKIN, 'party', ST_), (FEMP, 'party', '')],
     'The council of the Italian Republic offered Napoleon the crown (17 March 1805); he was crowned with the Iron Crown at Milan (26 May 1805).',
     '意大利共和国议会向拿破仑献王冠（1805年3月17日）；其于米兰戴铁王冠加冕（1805年5月26日）。', dict(source=SA)),
    ('Peace of Pressburg (1805)', '普雷斯堡和约（1805年）', 'evt.treaty', 1805, 1805, [(IKIN, 'affected', ''), (FEMP, 'party', ''), (AUS, 'party', '')],
     'After Austerlitz Austria ceded Venetia, Istria and Dalmatia to the Kingdom of Italy (26 December 1805).', '奥斯特利茨之战后奥地利将威尼西亚、伊斯特里亚与达尔马提亚割予意大利王国（1805年12月26日）。',
     dict(source=SA, wikidata='Q154102')),
    ('Treaty of Fontainebleau (1814)', '枫丹白露条约（1814年）', 'evt.treaty', 1814, 1814, [(PARR, 'party', ST_), (IKIN, 'affected', EN_), (FEMP, 'party', '')],
     'Napoleon abdicated (11 April 1814); the treaty gave Parma, Piacenza and Guastalla to Marie Louise for life.', '拿破仑退位（1814年4月11日）；条约以帕尔马、皮亚琴察与瓜斯塔拉授予玛丽·路易丝终身领有。',
     dict(source=SB, wikidata='Q690989')),
    ('Union of the kingdoms of Naples and Sicily (1816)', '那不勒斯与西西里两王国之合并（1816年）', 'evt.unification', 1816, 1816,
     [(TSIC, 'party', ST_), (BNAP, 'affected', EN_), (BSIC, 'affected', EN_)],
     'The law of 8 December 1816 united the two kingdoms as the Kingdom of the Two Sicilies and abolished Sicily\'s constitution and institutions.',
     '1816年12月8日法律合两国为两西西里王国，废西西里之宪法与制度。', dict(source=SB)),
    ('Treaty of Paris (1817)', '巴黎条约（1817年）', 'evt.treaty', 1817, 1817, [(LUC, 'party', ST_)],
     'Spain acceded to the settlement of Vienna once the powers granted the Bourbon-Parma line the reversion of Parma; Maria Luisa took possession of Lucca (22 November 1817).',
     '列强许波旁—帕尔马一系对帕尔马之归复权后，西班牙接受维也纳安排；玛丽亚·路易莎接管卢卡（1817年11月22日）。', dict(source=SAL)),
    ('Neapolitan revolution of 1820', '1820年那不勒斯革命', 'evt.revolution', 1820, 1821, [(TSIC, 'affected', ''), (AUS, 'party', '')],
     'The Carbonari and General Pepe forced Ferdinand I to grant a constitution (July 1820); Austria, mandated at Laibach, crushed it at Rieti (March 1821) and occupied the kingdom to 1827.',
     '烧炭党与佩佩将军迫使斐迪南一世颁布宪法（1820年7月）；奥地利受莱巴赫会议之托，于列蒂击溃之（1821年3月），并占领王国至1827年。', dict(source=SB)),
    ('Revolution of 1821 in Piedmont', '1821年皮埃蒙特革命', 'evt.revolution', 1821, 1821, [(ITA, 'affected', '')],
     'Officers demanded the Spanish constitution; Victor Emmanuel I abdicated, the regent Charles Albert granted it, and Charles Felix revoked it with Austrian help (Novara, April 1821).',
     '军官要求实行西班牙宪法；维托里奥·埃马努埃莱一世退位，摄政卡洛·阿尔贝托颁之，卡洛·费利切借奥地利之助废之（诺瓦拉，1821年4月）。', dict(source=SB)),
    ('Sicilian revolution of 1848', '1848年西西里革命', 'evt.revolution', 1848, 1849, [(SIC48, 'party', ST_), (TSIC, 'party', '')],
     'The Palermo rising of 12 January 1848 opened the revolutions of 1848; the Sicilian parliament deposed the Bourbons (13 April 1848) and held the island until May 1849.',
     '1848年1月12日巴勒莫起义揭开1848年革命序幕；西西里议会废黜波旁家族（1848年4月13日），据岛至1849年5月。', dict(source=SBO, wikidata='Q2708273')),
    ('Neapolitan constitution of 1848', '1848年那不勒斯宪法', 'evt.constitution', 1848, 1848, [(TSIC, 'party', PH_)],
     'Ferdinand II granted a constitution (10 February 1848) after the Sicilian rising; the parliament was dissolved in March 1849.', '西西里起义后斐迪南二世颁布宪法（1848年2月10日）；议会于1849年3月被解散。',
     dict(source=SB)),
    ('Statuto Albertino', '《阿尔贝托宪章》', 'evt.constitution', 1848, 1848, [(ITA, 'party', PH_)],
     'Charles Albert\'s constitution (4 March 1848), the fundamental law of Sardinia and then of Italy until 1946.', '卡洛·阿尔贝托之宪章（1848年3月4日），撒丁继为意大利之根本法，至1946年。',
     dict(source=SIB, wikidata='Q598854')),
    ('First Italian War of Independence', '第一次意大利独立战争', 'evt.war', 1848, 1849, [(ITA, 'party', ''), (AUS, 'party', ''), (SMAR, 'party', ''), (TSIC, 'party', ''), (TUS, 'party', '')],
     'Sardinia and the Italian states fought Austria (March 1848 – March 1849): Custoza (July 1848), the Salasco armistice, Novara (23 March 1849) and Charles Albert\'s abdication.',
     '撒丁与意大利诸邦对奥地利作战（1848年3月—1849年3月）：库斯托扎之战（1848年7月），萨拉斯科停战，诺瓦拉之战（1849年3月23日）与卡洛·阿尔贝托退位。',
     dict(source=SIB, wikidata='Q920894')),
    ('Siege of Venice (1848–1849)', '威尼斯之围（1848—1849年）', 'evt.siege', 1848, 1849, [(SMAR, 'party', EN_), (AUS, 'party', '')],
     'The Austrian blockade and bombardment of Venice (from August 1848) ended with the capitulation, after famine and cholera (22–24 August 1849).',
     '奥地利对威尼斯之封锁与炮击（1848年8月起），经饥荒与霍乱，以投降告终（1849年8月22—24日）。', dict(source=SBO)),
    ('Neapolitan reconquest of Sicily (1849)', '那不勒斯收复西西里（1849年）', 'evt.invasion', 1849, 1849, [(SIC48, 'affected', EN_), (TSIC, 'party', '')],
     'Filangieri\'s army, based at Messina, took Taormina and Catania (April 1849); Palermo surrendered (15 May 1849).', '菲兰杰里之军以墨西拿为基地取陶尔米纳与卡塔尼亚（1849年4月）；巴勒莫投降（1849年5月15日）。',
     dict(source=SBO)),
    ('Revolution of 1848 in Parma', '1848年帕尔马革命', 'evt.revolution', 1848, 1848, [(PARR, 'affected', EN_)],
     'Charles II granted a regency and then fled (April 1848); provisional governments in Parma and Piacenza voted for union with Sardinia.', '查理二世设摄政后出走（1848年4月）；帕尔马与皮亚琴察临时政府表决并入撒丁。',
     dict(source=SBO)),
    ('Cession of Lucca to Tuscany (1847)', '卢卡让予托斯卡纳（1847年）', 'evt.annexation', 1847, 1847, [(LUC, 'affected', EN_), (TUS, 'party', '')],
     'Charles Louis renounced Lucca to Leopold II of Tuscany in advance of the reversion (treaty of October 1847; abdication 5 October 1847).',
     '卡洛·路易吉于归复前将卢卡让予托斯卡纳之利奥波德二世（1847年10月条约；1847年10月5日退位）。', dict(source=SAL)),
    ('Expedition of the Thousand', '千人远征', 'evt.invasion', 1860, 1861, [(TSIC, 'affected', PH_), (ITA, 'party', '')],
     'Garibaldi landed at Marsala (11 May 1860), took Sicily and Naples (7 September) and won at the Volturno; Francis II restored the constitution (25 June 1860) in vain.',
     '加里波第于马尔萨拉登陆（1860年5月11日），取西西里与那不勒斯（9月7日），胜于沃尔图诺；弗朗切斯科二世恢复宪法（1860年6月25日）无济于事。',
     dict(source=SIB, wikidata='Q228284')),
    ('Siege of Gaeta (1860–1861)', '加埃塔之围（1860—1861年）', 'evt.siege', 1860, 1861, [(TSIC, 'affected', EN_), (ITA, 'party', '')],
     'The Sardinian army besieged Francis II in Gaeta (November 1860 – 13 February 1861); Messina\'s citadel and Civitella del Tronto fell in March 1861.',
     '撒丁军围弗朗切斯科二世于加埃塔（1860年11月—1861年2月13日）；墨西拿要塞与奇维泰拉德尔特龙托于1861年3月陷落。', dict(source=SB, wikidata='Q1091654')),
    ('Proclamation of the Kingdom of Italy', '宣告意大利王国', 'evt.constitution', 1861, 1861, [(ITA, 'party', PH_)],
     'The law of 17 March 1861 gave Victor Emmanuel II and his successors the title King of Italy.', '1861年3月17日法律授维托里奥·埃马努埃莱二世及其继承者意大利国王称号。',
     dict(source=SIB, wikidata='Q3922436')),
    ('Third Italian War of Independence', '第三次意大利独立战争', 'evt.war', 1866, 1866, [(ITA, 'party', ''), (AUS, 'party', '')],
     'Italy, allied with Prussia, fought Austria (June–August 1866): Custoza and Lissa were lost, but Venetia was ceded through France.', '意大利与普鲁士结盟对奥地利作战（1866年6—8月）：失利于库斯托扎与利萨，然经法国得威尼西亚。',
     dict(source=SIB, wikidata='Q1248722')),
    ('Capture of Rome', '攻取罗马', 'evt.annexation', 1870, 1870, [(ITA, 'party', ''), (PAP, 'affected', '')],
     'Italian troops entered Rome through the breach of Porta Pia (20 September 1870); Rome became the capital (1871).', '意大利军经庇亚门缺口入罗马（1870年9月20日）；罗马成为首都（1871年）。',
     dict(source=SIB, wikidata='Q2604547')),
    ('Parliamentary revolution of 1876', '1876年议会革命', 'evt.election', 1876, 1876, [(ITA, 'party', PH_)],
     'The Chamber defeated Minghetti over the nationalisation of the railways (18 March 1876) and the king called Depretis; the elections of November 1876 confirmed the Historical Left.',
     '众议院因铁路国有化问题击败明盖蒂（1876年3月18日），国王召德普雷蒂斯组阁；1876年11月选举确认历史左派执政。', dict(source=SIB)),
    ('First Italo-Ethiopian War', '第一次意大利—埃塞俄比亚战争', 'evt.war', 1895, 1896, [(ITA, 'party', '')],
     'Italy\'s attempt to impose a protectorate on Ethiopia ended at Adwa (1 March 1896), which brought down Crispi.', '意大利对埃塞俄比亚强加保护之企图止于阿杜瓦之战（1896年3月1日），克里斯皮因之下台。',
     dict(source=SIB, wikidata='Q989115')),
    ('Assassination of Umberto I', '翁贝托一世遇刺', 'evt.assassination', 1900, 1900, [(ITA, 'affected', PH_)],
     'The anarchist Gaetano Bresci shot the king at Monza (29 July 1900); Victor Emmanuel III succeeded.', '无政府主义者加埃塔诺·布雷西于蒙扎枪杀国王（1900年7月29日）；维托里奥·埃马努埃莱三世继位。',
     dict(source=SIB, wikidata='Q63522033')),
    ('Italo-Turkish War', '意土战争', 'evt.war', 1911, 1912, [(ITA, 'party', '')],
     'Italy took Tripolitania, Cyrenaica and the Dodecanese from the Ottoman Empire (Treaty of Ouchy, October 1912).', '意大利自奥斯曼帝国夺取的黎波里塔尼亚、昔兰尼加与多德卡尼斯（1912年10月乌希条约）。',
     dict(source=SIB, wikidata='Q203824')),
    ('Italy in the First World War', '第一次世界大战中之意大利', 'evt.war', 1915, 1918, [(ITA, 'party', PH_)],
     'Italy entered the war on the Allied side (24 May 1915): the Isonzo battles, Caporetto (1917) and Vittorio Veneto (1918); Trento, South Tyrol and Trieste followed.',
     '意大利加入协约国一方参战（1915年5月24日）：伊松佐河诸战，卡波雷托（1917年）与维托里奥韦内托（1918年）；继得特伦托、南蒂罗尔与的里雅斯特。',
     dict(source=SIB, wikidata='Q3136905')),
    ('March on Rome', '进军罗马', 'evt.coup', 1922, 1922, [(ITA, 'party', '')],
     'The Fascist squads converged on Rome (28 October 1922); the king refused martial law and appointed Mussolini prime minister (31 October).',
     '法西斯行动队向罗马集结（1922年10月28日）；国王拒绝戒严，任命墨索里尼为首相（10月31日）。', dict(source=SIB, wikidata='Q468823')),
    ('Establishment of the Fascist dictatorship', '法西斯独裁之确立', 'evt.constitution', 1925, 1926, [(ITA, 'party', PH_)],
     'After the Matteotti murder Mussolini claimed responsibility before the Chamber (3 January 1925); the laws of 1925–1926 made him Head of Government and dissolved the other parties.',
     '马泰奥蒂遇害后墨索里尼于众议院承担责任（1925年1月3日）；1925—1926年诸法使其为政府首脑并解散其他政党。', dict(source=SIB)),
    ('Lateran Treaty', '拉特朗条约', 'evt.treaty', 1929, 1929, [(ITA, 'party', '')],
     'Italy and the Holy See recognised each other and created the Vatican City State (11 February 1929); Catholicism confirmed as the state religion.',
     '意大利与圣座互相承认并设梵蒂冈城国（1929年2月11日）；确认天主教为国教。', dict(source=SIB, wikidata='Q193270')),
    ('Second Italo-Ethiopian War', '第二次意大利—埃塞俄比亚战争', 'evt.war', 1935, 1937, [(ITA, 'party', '')],
     'Italy invaded Ethiopia (October 1935), took Addis Ababa (May 1936) and proclaimed Victor Emmanuel III emperor.', '意大利入侵埃塞俄比亚（1935年10月），取亚的斯亚贝巴（1936年5月），宣维托里奥·埃马努埃莱三世为皇帝。',
     dict(source=SIB, wikidata='Q94916')),
    ('Italy in the Second World War', '第二次世界大战中之意大利', 'evt.war', 1940, 1945, [(ITA, 'party', PH_)],
     'Italy declared war on France and Britain (10 June 1940); after defeats in Greece, Africa and Russia and the Allied landing in Sicily it signed the armistice (September 1943).',
     '意大利对法英宣战（1940年6月10日）；在希腊、非洲与俄国失利及盟军登陆西西里后签署停战（1943年9月）。', dict(source=SIB, wikidata='Q2550755')),
    ('Fall of the Fascist regime in Italy', '意大利法西斯政权倒台', 'evt.coup', 1943, 1943, [(ITA, 'party', PH_)],
     'The Grand Council of Fascism voted against Mussolini and the king dismissed and arrested him (24–25 July 1943), appointing Badoglio.',
     '法西斯大委员会表决反对墨索里尼，国王将其免职并逮捕（1943年7月24—25日），任命巴多利奥。', dict(source=SIB, wikidata='Q3885257')),
    ('Armistice of Cassibile', '卡西比莱停战协定', 'evt.treaty', 1943, 1943, [(ITA, 'party', '')],
     'Signed on 3 September and announced on 8 September 1943; the king and government fled to Brindisi as Germany occupied the north and centre.',
     '1943年9月3日签署，9月8日宣布；德国占领北部与中部，国王与政府逃往布林迪西。', dict(source=SIB, wikidata='Q196502')),
    ('1946 Italian institutional referendum', '1946年意大利国体公投', 'evt.election', 1946, 1946, [(ITA, 'party', EN_), (REPI, 'party', ST_)],
     'The referendum of 2 June 1946 chose a republic by about 54 per cent; the monarchy ended and Umberto II left Italy (13 June 1946).', '1946年6月2日公投以约54%选择共和；君主制终结，翁贝托二世离开意大利（1946年6月13日）。',
     dict(source=SIB, wikidata='Q2260521'))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop('source', W), **kw))
LINKS = [('E04225', PARR, 'party', '', 'Parma confirmed to Marie Louise', '确认帕尔马归玛丽·路易丝'),
         ('E04225', ITA, 'party', '', 'Genoa added to the Kingdom of Sardinia', '热那亚并入撒丁王国'),
         ('E04594', IKIN, 'party', '', 'Venetia gained after Austerlitz', '奥斯特利茨之战后得威尼西亚'),
         ('E05211', ITA, 'party', PH_, 'The court returned from Cagliari to Turin', '宫廷自卡利亚里返回都灵'),
         ('E05212', ITA, 'party', PH_, 'The mainland states merged into the kingdom', '大陆诸邦并入王国'),
         ('E05609', SMAR, 'party', ST_, 'The Venetian rising (March 1848)', '威尼斯起义（1848年3月）'),
         ('E05609', PARR, 'affected', '', 'The revolution in Parma', '帕尔马之革命'),
         ('E05610', PARR, 'affected', EN_, 'The regent left Parma (June 1859)', '摄政离开帕尔马（1859年6月）'),
         ('E05610', ITA, 'party', '', 'Lombardy gained (1859)', '得伦巴第（1859年）'),
         ('E03843', ITA, 'party', '', 'The Sardinian expeditionary corps in the Crimea (1855–1856)', '撒丁远征军参与克里米亚之役（1855—1856年）'),
         ('E04602', ITA, 'party', '', 'Savoy and Nice ceded to France (1860)', '萨伏依与尼斯割予法国（1860年）'),
         ('E04609', ITA, 'party', '', 'Italy among the victors (1919)', '意大利为战胜国之一（1919年）'),
         ('E04313', ITA, 'party', '', 'Mussolini a signatory', '墨索里尼为签字方之一'),
         ('E04612', ITA, 'party', '', 'The Italian armistice with France followed (24 June 1940)', '意法停战随之（1940年6月24日）')]
for eid, pid_, role, mk, nen, nzh in LINKS:
    d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=W)

# ------------------------------------------------------------------ 9. flags (§7c, strict; notes/scripts/s276_flag_check.py)
SRCF = ';'.join((W, LS))
for pid_, s, e, sp, file_, en, zh, evid, cert, nen, nzh in [
        (ITA, 1848, 1851, X, 'Flag of Italy (1861–1946).svg', 'Tricolour with the Savoy shield', '饰萨伏依盾徽之三色旗', 'official', C,
         'The green, white and red tricolour with the Savoy shield on the white, proclaimed by Charles Albert for his troops (23 March 1848) (enwiki "Flag of Italy").',
         '白条饰萨伏依盾徽之绿白红三色旗，卡洛·阿尔贝托为其军队宣告（1848年3月23日）（英文维基“意大利国旗”）。'),
        (ITA, 1851, 1946, X, 'Flag of Italy (1861-1946) crowned.svg', 'Crowned tricolour of the Savoy kingdom', '萨伏依王国之饰冠三色旗', 'official', C,
         'The state flag with the crowned Savoy shield (1851), the flag of the Kingdom of Italy from 15 April 1861, confirmed by the decree of 1923 and the law of 24 December 1925 '
         '(enwiki "Flag of Italy", "Kingdom of Italy" infobox).',
         '饰冠萨伏依盾徽之国家旗（1851年），1861年4月15日起为意大利王国国旗，经1923年敕令与1925年12月24日法律确认（英文维基“意大利国旗”、“意大利王国”信息框）。'),
        (IREP, 1802, 1805, X, 'Flag of the Italian Republic (1802).svg', 'Flag of the Italian Republic', '意大利共和国旗', 'official', C,
         'A red field with a white lozenge enclosing a green square, adopted in 1802 (enwiki "Flag of Italy").', '红底，白色菱形内置绿色方块，1802年采用（英文维基“意大利国旗”）。'),
        (IKIN, 1805, 1814, X, 'Flag of the Napoleonic Kingdom of Italy.svg', 'Flag of the Kingdom of Italy', '意大利王国旗', 'official', C,
         'The republic\'s flag in rectangular form charged with the golden Napoleonic eagle (enwiki "Flag of Italy").', '共和国旗之长方形版本，饰金色拿破仑鹰（英文维基“意大利国旗”）。'),
        (TSIC, 1816, 1848, X, 'Flag of the Kingdom of the Two Sicilies (1816) (Sodacan style).svg', 'White flag with the royal arms', '饰王室纹章之白旗', 'attested', PR,
         'A white field charged with the arms of Castile, León, Aragon, the Two Sicilies and Granada (enwiki "Flag of Italy"); modified with a red and green border in 1848 and replaced '
         'by a tricolour with the Bourbon arms in June 1860 (not recorded: no file checked).', '白底饰卡斯蒂利亚、莱昂、阿拉贡、两西西里与格拉纳达纹章（英文维基“意大利国旗”）；1848年加红绿边，'
         '1860年6月代以饰波旁纹章之三色旗（未记录：未核对文件）。'),
        (SIC48, 1848, 1849, X, 'Flag of Sicilian Kingdom 1848.svg', 'Tricolour with the trinacria', '饰三曲腿之三色旗', 'attested', C,
         'The provisional government adopted the Italian tricolour defaced with the trinacria (enwiki "Flag of Italy", "Sicilian revolution of 1848").',
         '临时政府采用饰三曲腿图案之意大利三色旗（英文维基“意大利国旗”“1848年西西里革命”）。'),
        (SMAR, 1848, 1849, X, 'Flag of the Republic of Saint Mark.svg', 'Tricolour with the lion of Saint Mark', '饰圣马可狮之三色旗', 'attested', PR,
         'The republic adopted the tricolour (enwiki "Flag of Italy"); the lion of Saint Mark in the canton follows the infobox drawing of "Republic of San Marco".',
         '共和国采用三色旗（英文维基“意大利国旗”）；左上角之圣马可狮依“圣马可共和国”信息框图样。')]:
    d.add_flag(pid_, start=s, end=e, start_precision=sp, end_precision=X, commons_file=file_, name_en=en, name_zh=zh, evidence=evid, certainty=cert, source=SRCF,
               note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. administrations (W10): occupations and client states on the polities' land
AD = []
for kw in [
        dict(name_en='Austrian administration of Lucca (1814–1817)', name_zh='奥地利之卢卡管理（1814—1817年）', type='military_occupation', start=1814, end=1817,
             admin_polity_ids=AUS, native_polity_id=LUC, present_day_codes='ITA', certainty=C, source=SA,
             note_en='Austrian governors (Starhemberg, then Werklein) held Lucca after Elisa Bonaparte\'s fall until Maria Luisa took possession (22 November 1817; D3 a).',
             note_zh='埃莉萨·波拿巴倒台后奥地利总督（施塔亨贝格，继为韦克莱因）据卢卡，至玛丽亚·路易莎接管（1817年11月22日；D3 a）。'),
        dict(name_en='Austrian occupation of the Two Sicilies (1821–1827)', name_zh='奥地利占领两西西里（1821—1827年）', type='military_occupation', start=1821, end=1827,
             admin_polity_ids=AUS, present_day_codes='ITA', certainty=C, source=SB,
             note_en='The army that ended the constitution of 1820 occupied Naples (from March 1821) and Sicily (from June 1821) at the kingdom\'s expense until 1827, while Ferdinand I '
             'governed (inside the span).',
             note_zh='终结1820年宪法之奥军占领那不勒斯（1821年3月起）与西西里（1821年6月起），费用由王国承担，至1827年；其间斐迪南一世仍施政（在时段内）。'),
        dict(name_en='Sardinian and Austrian Parma (1848–1849)', name_zh='撒丁与奥地利之帕尔马（1848—1849年）', type='military_occupation', start=1848, end=1849,
             admin_polity_ids=f'{AUS};{ITA}', native_polity_id=PARR, present_day_codes='ITA', certainty=C, source=SBO,
             note_en='After Charles II fled: the provisional government (April 1848), the annexation to Sardinia (30 June – 17 August 1848), then Austrian military governors until '
             'Charles III entered Parma (25 August 1849; D2 a).',
             note_zh='查理二世出走后：临时政府（1848年4月），并入撒丁（1848年6月30日—8月17日），继为奥地利军事总督，至查理三世入帕尔马（1849年8月25日；D2 a）。'),
        dict(name_en='German-occupied Italy and the Italian Social Republic (1943–1945)', name_zh='德占意大利与意大利社会共和国（1943—1945年）', type='client_state', start=1943,
             end=1945, admin_polity_ids=GER, present_day_codes='ITA;SVN', certainty=C, source=SIB,
             note_en='Germany occupied the centre and north (10 September 1943 – 2 May 1945), annexed the Alpine and Adriatic zones de facto and set up Mussolini\'s Italian Social '
             'Republic (T3, recorded in X1034) while the king held the south (inside P00870\'s span).',
             note_zh='德国占领中部与北部（1943年9月10日—1945年5月2日），事实上吞并阿尔卑斯与亚得里亚地区，并设墨索里尼之意大利社会共和国（T3，记于X1034），国王据南方'
             '（在P00870时段内）。'),
        dict(name_en='Allied Military Government of occupied Italy (1943–1945)', name_zh='盟军占领意大利军政府（1943—1945年）', type='military_occupation', start=1943, end=1945,
             admin_polity_ids=f'{USA};{UK}', present_day_codes='ITA', certainty=C, source=SIB,
             note_en='AMGOT governed Sicily and the liberated provinces behind the front, handing them to the Italian government as the front moved north (from February 1944); the '
             'Allied Commission supervised the kingdom (WorldStatesmen: to 1947).',
             note_zh='盟军军政府治理西西里与前线后方之解放诸省，随前线北移移交意大利政府（1944年2月起）；盟国委员会监督王国（WorldStatesmen：至1947年）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 11. records: none new (C105 added as P02218 and P02219)

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (ITA, 'Kingdom of Sardinia', 'part', 'Q165154', 'Snapshots 1748–1861 (50.9 to 235.5 thousand km²): before 1847 the layer draws the Savoyard mainland (P00702) with the island; '
         '1848 and 1859 include the war conquests', '快照1748—1861年（5.09万至23.55万平方公里）：1847年前图层将萨伏依大陆（P00702）与本岛合绘；1848与1859年含战时所得'),
        (ITA, 'Kingdom of Italy', 'same', 'Q172579', 'Snapshots 1862–1946 (235.5 to 455.5 thousand km²; 1941–1943 with occupied and annexed lands; 1944 and 1946 drawn at a few hundred km², '
         'an artefact); the same layer name also covers 587–774 (P00257)', '快照1862—1946年（23.55万至45.55万平方公里；1941—1943年含占领与吞并之地；1944与1946年仅绘数百平方公里，'
         '图层误差）；同名图层亦涵盖587—774年（P00257）'),
        (IREP, 'Italian Republic', 'same', 'Q723118', 'Snapshots 1803–1804 (45.8 thousand km²)', '快照1803—1804年（4.58万平方公里）'),
        (IKIN, 'Italian Republic', 'same', 'Q223936', 'Snapshots 1805–1813 (45.8 to 84.9 thousand km²) under the republic\'s name', '快照1805—1813年（4.58万至8.49万平方公里），沿用共和国之名'),
        (PARR, 'Duchy of Parma and Piacenza', 'same', 'Q165040', 'Snapshots 1815–1859 (7.3–7.5 thousand km²); the gap of 1848–1849 not drawn', '快照1815—1859年（7.3千至7.5千平方公里）；'
         '未绘1848—1849年之中断'),
        (TSIC, 'Kingdom of the Two Sicilies', 'same', 'Q180393', 'Snapshots 1815–1860 (91.4 thousand km²; 1848 and 1860 without Sicily)', '快照1815—1860年（9.14万平方公里；1848与1860年不含西西里）'),
        (SMAR, 'Italian Nationalists', 'part', '', 'Snapshot 1848 (21.8 thousand km²): a layer of the revolutionary regimes of 1848 drawn over Venetia', '快照1848年（2.18万平方公里）：绘于威尼西亚之1848年革命政权图层')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Republic of Venice 1205–1508 (no. 21: A B A B A B), Ottoman Empire 1451–1683 (no. 11: A S A B A B), Western Qin (no. 6: C C C C C C).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
AGR = g('C', 'Agriculture and regional trade.', '农业与区域贸易。')
NOW = g('D', 'No army of weight; neutral or occupied.', '无足轻重之军力；中立或被占领。')
ABS = g('C', 'A small absolute court.', '小型专制宫廷。')
POOR = g('D', 'A poor island of pastoralism and feudal estates.', '牧业与封建庄园之贫瘠海岛。')
RT = {
  ITA: [CC(POOR, g('C', 'Garrisons of the Savoyard army.', '萨伏依军队之驻军。'), OC, NT, g('C', 'Viceroys and Bogino\'s reforms.', '总督与博吉诺之改革。'),
           g('D', 'Feudal dues and the revolt of 1793–1796.', '封建租役与1793—1796年起事。')),
        CC(POOR, g('D', 'The court under British naval protection.', '英国海军保护下之宫廷。'), OC, NT, g('C', 'An exiled court ruling the island.', '统治海岛之流亡宫廷。'), g('D', 'Famine and banditry.', '饥荒与盗匪。')),
        CC(POOR, NOW, OC, NT, g('C', 'Codification and the end of feudalism.', '法典化与废除封建制。'), ORD),
        CC(g('B', 'Piedmontese agriculture, Genoa\'s port.', '皮埃蒙特农业，热那亚港。'), g('C', 'A small but efficient army.', '规模小而有效之军队。'), OC, NT,
           g('B', 'Charles Albert\'s administrative reforms.', '卡洛·阿尔贝托之行政改革。'), ORD),
        CC(g('B', 'Cavour\'s railways, treaties and banks.', '加富尔之铁路、条约与银行。'), g('B', 'Lost in 1849, won in 1859–1860.', '1849年败，1859—1860年胜。'),
           g('B', 'Verdi, Manzoni and the Risorgimento press.', '威尔第、曼佐尼与复兴运动报刊。'), NT, g('A', 'Cavour\'s parliamentary state unified Italy.', '加富尔之议会国家统一意大利。'),
           g('B', 'Civil liberties under the Statuto.', '《宪章》下之公民自由。')),
        CC(g('C', 'Railways built, but a poor agrarian south.', '修筑铁路，然南方农业贫困。'), g('C', 'Defeats at Custoza and Lissa; brigandage war.', '库斯托扎与利萨之败；剿匪战争。'),
           g('B', 'Verdi, Manzoni and Carducci.', '威尔第、曼佐尼与卡尔杜奇。'), NT, g('B', 'A centralised state built on the Piedmontese model.', '依皮埃蒙特模式建成之中央集权国家。'),
           g('C', 'Narrow suffrage, the macinato tax and southern unrest.', '选举权狭窄、磨粉税与南方动荡。')),
        CC(g('B', 'Tariffs, steel at Terni and the first industries.', '关税、特尔尼钢铁与初期工业。'), g('C', 'Colonial wars and defeat at Adwa.', '殖民战争与阿杜瓦之败。'),
           g('B', 'Verdi\'s late operas, Verga and Puccini.', '威尔第晚期歌剧、维尔加与普契尼。'), NT, g('C', 'Trasformismo and banking scandals.', '“转型主义”与银行丑闻。'),
           g('C', 'Mass emigration and the Fasci Siciliani.', '大规模移民与西西里农民同盟。')),
        CC(g('B', 'The industrial take-off of the north.', '北方工业起飞。'), g('B', 'Won Libya and the Dodecanese.', '夺得利比亚与多德卡尼斯。'),
           g('A', 'Puccini, D\'Annunzio, Futurism and Montessori.', '普契尼、邓南遮、未来主义与蒙台梭利。'), g('A', 'Marconi\'s radio (Nobel 1909) and electrification.', '马可尼之无线电（1909年诺贝尔奖）与电气化。'),
           g('B', 'Giolitti\'s liberal reforms and manhood suffrage.', '乔利蒂之自由改革与男子普选。'), g('C', 'Emigration and social conflict.', '移民与社会冲突。')),
        CC(g('C', 'War industry, then inflation and strikes.', '战争工业，继以通胀与罢工。'), g('B', 'Held after Caporetto and won at Vittorio Veneto.', '卡波雷托后坚守，胜于维托里奥韦内托。'),
           g('B', 'Pirandello, De Chirico and the avant-garde.', '皮兰德娄、德基里科与先锋派。'), NT, g('D', 'Parliamentary breakdown and the March on Rome.', '议会瓦解与进军罗马。'),
           g('D', 'The red years and squad violence.', '“红色两年”与行动队暴力。')),
        CC(g('C', 'Corporatism, autarky and the IRI.', '社团主义、自给自足与工业复兴公司。'), g('B', 'Conquered Ethiopia and intervened in Spain.', '征服埃塞俄比亚并干涉西班牙。'),
           g('B', 'Rationalist architecture, cinema and Fermi\'s physics.', '理性主义建筑、电影与费米之物理。'), g('B', 'Fermi\'s Rome group and aviation records.', '费米之罗马小组与飞行纪录。'),
           g('C', 'A one-party police state.', '一党制警察国家。'), g('D', 'Repression and the racial laws of 1938.', '镇压与1938年种族法。')),
        CC(g('D', 'War shortages and bombing.', '战时短缺与轰炸。'), g('D', 'Defeated in Greece, Africa and Russia.', '败于希腊、非洲与俄国。'), OC, NT,
           g('C', 'A dictatorship at war.', '战时独裁。'), g('D', 'Rationing, deportations and the loss of the empire.', '配给、驱逐与失去帝国。')),
        CC(g('D', 'A divided, devastated country.', '分裂而残破之国家。'), g('D', 'A co-belligerent army beside the Allies.', '随盟军作战之共同交战军。'), OC, NT,
           g('D', 'A government under Allied supervision.', '盟国监督下之政府。'), g('D', 'Civil war, occupation and reprisals.', '内战、占领与报复。'))],
  IREP: [CC(g('B', 'Lombard agriculture and silk.', '伦巴第农业与丝绸。'), g('C', 'A conscript army in Napoleon\'s wars.', '参与拿破仑战争之征兵军队。'), OC, NT,
            g('B', 'Melzi\'s efficient administration.', '梅尔齐之高效行政。'), ORD)],
  IKIN: [CC(g('B', 'Lombard and Venetian trade under the blockade.', '封锁下之伦巴第与威尼斯贸易。'), g('B', 'Italian corps in Spain and Russia.', '意大利军团转战西班牙与俄国。'),
            g('B', 'Foscolo, Canova and the Brera academy.', '福斯科洛、卡诺瓦与布雷拉学院。'), NT, g('B', 'The Napoleonic codes and prefects.', '拿破仑法典与省长制。'),
            g('C', 'Conscription and taxes provoked risings (1809).', '征兵与赋税引发起事（1809年）。'))],
  PARR: [CC(AGR, NOW, g('B', 'The Teatro Regio and Paganini at court.', '皇家剧院与宫廷中之帕格尼尼。'), NT, g('C', 'A mild government of Austrian ministers.', '奥地利大臣之温和政府。'), ORD),
         CC(AGR, NOW, OC, NT, g('D', 'A duke soon driven out.', '旋即被逐之公爵。'), ORD),
         CC(AGR, NOW, OC, NT, g('C', 'Martial law under Charles III.', '查理三世治下之戒严。'), ORD)],
  LUC: [CC(AGR, NOW, OC, NT, ABS, ORD)],
  TSIC: [CC(AGR, g('D', 'Defeated by Austria at Rieti.', '于列蒂败于奥地利。'), OC, NT, g('C', 'Absolutism under Austrian occupation.', '奥地利占领下之专制。'), ORD),
         CC(g('C', 'The first Italian railway and steamships.', '意大利首条铁路与汽船。'), g('C', 'The largest army in Italy.', '意大利最大之军队。'), OC,
            g('B', 'The Naples–Portici railway and the Pietrarsa works.', '那不勒斯—波尔蒂奇铁路与皮耶特拉尔萨工厂。'), g('C', 'A centralised absolute monarchy.', '中央集权之专制君主国。'),
            g('C', 'Rural poverty and cholera.', '农村贫困与霍乱。')),
         CC(AGR, g('C', 'Lost Sicily, kept Messina.', '失西西里，保墨西拿。'), OC, NT, g('D', 'Revolution and counter-revolution.', '革命与反革命。'), g('D', 'Civil war in Sicily.', '西西里内战。')),
         CC(AGR, g('C', 'A large conscript army.', '庞大之征兵军队。'), OC, NT, g('D', 'Political trials and repression.', '政治审判与镇压。'), g('D', 'Repression and isolation.', '镇压与孤立。')),
         CC(AGR, g('D', 'Collapsed before Garibaldi.', '在加里波第面前崩溃。'), OC, NT, g('D', 'The kingdom overrun.', '王国沦陷。'), g('D', 'War and the collapse of order.', '战争与秩序崩溃。'))],
  SIC48: [CC(AGR, g('D', 'Could not take Messina; lost to Filangieri.', '未能取墨西拿；败于菲兰杰里。'), OC, NT, g('C', 'A parliament and a liberal statute.', '议会与自由派《根本法》。'),
             g('C', 'Popular rising and class tension.', '民众起义与阶级紧张。'))],
  SMAR: [CC(g('D', 'Blockade, famine and cholera.', '封锁、饥荒与霍乱。'), g('C', 'Held Venice through a long siege.', '久经围城坚守威尼斯。'), OC, NT,
            g('C', 'An elected assembly and Manin\'s government.', '民选议会与马宁政府。'), g('D', 'Famine and cholera.', '饥荒与霍乱。'))]}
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| administrations', AD[0], '…', AD[-1])
