"""S279 — S3-G11-B23: Greece and Malta from 1822: the Provisional Administration and Hellenic State (First Hellenic Republic, P00970), the Kingdom
of Greece (P00979), the Second Hellenic Republic (P01090), the Hellenic Republic from 1973 (P01246), the State of Malta (P01199) and the Republic
of Malta (P01248) (standards v1.58; S250 screening, batch plan B23). Every ruler row checked against the English Wikipedia lists ("List of heads
of state of Greece", "List of prime ministers of Greece", "List of presidents of Malta", "List of prime ministers of Malta", "Governor-General of
Malta") and WorldStatesmen "Greece" (Greece.html) and "Malta" (Malta.htm), read in the built-in browser (2026-11-23); spans, re-phasing, dated
attributes, codes, per-phase measures, events, flags, names, administrations (W10), crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings
(rubric v2.1).
PROPOSED 2026-11-23 (S279). Report notes/sessions/2026-11-23-S279-G11-B23.md. Templates: changes/S278_G11_B22.py, changes/S277_G11_B21.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Greece 1941–1944 (S250 §7, the Norwegian reading of S227 R4 a): 'a' the gap kept (the king and government held no populated Greek territory
     after Crete fell; the collaborationist Hellenic State is X1032, i2_t2; the span resumes with the Papandreou government in Athens, October 1944)
     | 'b' the span continued through the government in exile (spans 2 and 3 joined, 1935–1973).
  D2 The start of the kingdom: 'a' 1832 kept (the London Conference chose Otto and the Treaty of London of 7 May 1832 made Greece a kingdom; the
     Administrative Committee governed in the interval) | 'b' 1833 (Otto's landing and the regency, 6 February 1833; P00970 to 1833).

Dates: the enwiki lists give Greek dates before 1923 in the Old Style (Julian) calendar, WorldStatesmen in the New Style; years in the rows follow
the New Style. Run from the repo root:  python changes/S279_G11_B23.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S279')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
G1, GK, G2, G3, MS, MR = 'P00970', 'P00979', 'P01090', 'P01246', 'P01199', 'P01248'
GREICH, ITALY, BULG, UK = 'P01073', 'P00870', 'P01040', 'P00859'
TAG = ('S3-G11-B23 (S279): ', 'S3-G11-B23（S279）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, HOG, HOS, RIV, EFF, GG = 'monarch', 'regent', 'head_of_government', 'head_of_state', 'rival_claimant', 'effective_ruler', 'governor_general'
PM_S, PM_Z, PRES, KING = 'title.prime_minister_shouxiang', 'title.prime_minister', 'title.president', 'title.king'
RGT = 'title.regent_shezheng'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LG=('enwiki_greece_b23', 'English Wikipedia, "List of heads of state of Greece", "List of prime ministers of Greece" (rendered tables), "First Hellenic '
        'Republic", "Kingdom of Greece", "Second Hellenic Republic", "Greece", "Greek junta", "Metapolitefsi", "Demographics of Greece", "Flag of Greece" '
        'and the event articles (read through the API in the built-in browser, S279)', 'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Greece',
        'The presidents of the Executive (1822–1827), the governors (1828–1832), the kings, regents and presidents to Tasoulas (13 March 2025); the '
        'prime ministers from Mavrokordatos (1822) to Mitsotakis (2023), with Old Style dates before 1923; the rival governments of 1916–1917, 1944 '
        'and 1947–1950 and the collaborationist governments of 1941–1944; the population series 1833–2025; the flags of 1822, 1833, 1863, 1914, '
        '1924, 1935, 1970, 1975 and 1978; 131,957 km².'),
    WG=('worldstatesmen_greece_b23', 'WorldStatesmen.org, "Greece" (Greece.html: chronology, heads of state, secretaries of state and prime ministers, '
        'occupations) (read in the built-in browser, S279)', 'https://www.worldstatesmen.org/Greece.html',
        'Greece from the National Assembly (1 January 1822) and its provisional constitution (13 January 1822, New Style 27 January); the Hellenic '
        'State from 15 April 1827; the kingdom from 6 February 1833; the Hellenic Republic 24 May 1924; the kingdom restored 10 October 1935; the '
        'Italian–German occupation 6 April 1941 – 12 October 1944 (the king in exile from 22 May 1941); the kingdom declared restored 13 October 1944; '
        'British occupation 14 October 1944 – 31 March 1947; the Dodecanese incorporated 1947–1948; the monarchy abolished 1 June 1973; the flags of '
        '1822–1970, 1970–1975, 1975–1978 and from 22 December 1978; population 753,400 (1828), 2,187,208 (1889), 5,536,375 (1920), 8,388,553 (1961).'),
    LM=('enwiki_malta_b23', 'English Wikipedia, "List of presidents of Malta", "List of prime ministers of Malta", "Governor-General of Malta" (rendered '
        'tables), "State of Malta", "Malta", "History of Malta", "Demographics of Malta", "Flag of Malta" and the event articles (read through the API '
        'in the built-in browser, S279)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Malta',
        'Elizabeth II as Queen of Malta (21 September 1964 – 13 December 1974), the governors-general Dorman and Mamo, the presidents from Mamo to '
        'Spiteri Debono (4 April 2024) with the acting presidents Hyzler and Xuereb; the prime ministers from Howard (1921) to Abela (2020); the '
        'population series 1960–2025; 316 km².'),
    WM=('worldstatesmen_malta_b23', 'WorldStatesmen.org, "Malta" (Malta.htm: chronology, queen, governors-general, presidents, heads of ministry and prime '
        'ministers) (read in the built-in browser, S279)', 'https://www.worldstatesmen.org/Malta.htm',
        'Self-rule 1921–1933 and from 3 March 1962; independence 21 September 1964 with the Queen as head of state (styled Queen of Malta from 18 '
        'January 1965); the Republic of Malta 13 December 1974; the European Union from 1 May 2004; the flag adopted 21 September 1964.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SG = ';'.join((W, LG, WG))
SM = ';'.join((W, LM, WM))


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
d.set_term('places', 'place.nafplio', lat=g_('37.5658'), lon=g_('22.8'), wikidata='Q202337', source=W,
           reason='coordinates and QID from the enwiki API "Nafplio" (S279)')
d.add_term('titles', id='title.president_of_the_administrative_committee', en='President of the Administrative Committee', zh='行政委员会主席',
           note_en='Head of the Administrative Committee of Greece that governed after Kapodistrias (1831–1833)',
           note_zh='卡波季斯蒂亚斯之后治理希腊之行政委员会首脑（1831—1833年）', gender='n', rank_note='', source=W)
d.add_term('titles', id='title.leader_of_the_revolution', en='Leader of the Revolution', zh='革命领袖',
           note_en='Head of the Revolutionary Committee of the Greek army after the revolution of September 1922 (Plastiras)',
           note_zh='1922年9月革命后希腊军队革命委员会之首脑（普拉斯蒂拉斯）', gender='n', rank_note='', source=W)
d.add_term('titles', id='title.commander_of_the_military_police', en='Commander of the Military Police', zh='宪兵司令',
           note_en='Commander of the Greek Military Police (ESA), the post from which Brigadier Ioannidis held real power in 1973–1974',
           note_zh='希腊宪兵（ESA）司令，约安尼季斯准将于1973—1974年借此职掌实权', gender='n', rank_note='', source=W)

# ------------------------------------------------------------------ 1. polities and spans
d.set_polity(G1, source=SG, enwiki='First Hellenic Republic', wikidata='Q528546', present_day_codes='GRC', founder_en='Alexandros Mavrokordatos',
             founder_zh='亚历山德罗斯·马夫罗科扎托斯')
assert [(s['start'], s['end']) for s in d.spans(G1)] == [('1822', '1832')]
d.set_span(G1, 1, start_precision=X, end_precision=X, certainty=C, source=SG,
           note_en=TAG[0] + 'The Provisional Administration of Greece, set up by the First National Assembly at Epidaurus, whose provisional constitution '
           '(1/13 January 1822, Old Style) and declaration of independence (15/27 January 1822) superseded the regional senates of 1821; it held the '
           'Peloponnese, eastern continental Greece and the islands through the War of Independence (I3; counted from the first government holding territory, '
           'S32 case note). The Third National Assembly at Troezen elected Ioannis Kapodistrias governor (April 1827) and the state took the name Hellenic State; '
           'he arrived in January 1828. Independence was recognised by the London Protocol (3 February 1830). Ends with the London Conference\'s choice of Otto '
           'of Bavaria as king by the Treaty of London (7 May 1832, D2 a); the Administrative Committee governed until the regency landed (6 February 1833).',
           note_zh=TAG[1] + '希腊临时行政当局，由埃皮达鲁斯第一次国民议会设立，其临时宪法（旧历1822年1月1日，新历1月13日）与独立宣言（旧历1月15日，新历1月27日）'
           '取代1821年诸地区元老院；独立战争期间据有伯罗奔尼撒、东部大陆希腊与诸岛（I3；依S32案例注释自首个据有领土之政府起算）。特罗曾第三次国民议会选举约阿尼斯·'
           '卡波季斯蒂亚斯为执政官（1827年4月），国号改称“希腊国”；其于1828年1月抵希。1830年2月3日伦敦议定书承认独立。1832年5月7日伦敦会议以《伦敦条约》选定巴伐利亚'
           '之奥托为国王而止（D2 a）；行政委员会治理至摄政团登陆（1833年2月6日）。')

d.set_polity(GK, source=SG, enwiki='Kingdom of Greece', wikidata='Q209065', present_day_codes='GRC')
assert [(s['start'], s['end']) for s in d.spans(GK)] == [('1832', '1924'), ('1935', '1941'), ('1944', '1973')]
d.set_span(GK, 1, start_precision=X, end_precision=X, certainty=C, source=SG,
           note_en=TAG[0] + 'The Kingdom of Greece, from the Treaty of London (7 May 1832) by which the powers chose Otto of Bavaria as king (D2 a); Otto landed at '
           'Nafplio on 6 February 1833 (New Style) and ruled under a Bavarian regency until 1 June 1835. The revolution of 3 September 1843 forced a constitution. '
           'Otto was deposed (October 1862) and the National Assembly elected George I of the Glücksburg house (1863), not a new polity (§3.2). The Ionian '
           'Islands (1864), Thessaly and Arta (1881), and Crete, Epirus, Macedonia and the Aegean islands (1913) were joined to the kingdom. The army\'s '
           'revolution of September 1922 made Constantine I abdicate. Ends with the proclamation of the Second Hellenic Republic (25 March 1924); George II had '
           'left the country on 19 December 1923.',
           note_zh=TAG[1] + '希腊王国，自列强以《伦敦条约》（1832年5月7日）选定巴伐利亚之奥托为国王起算（D2 a）；奥托于新历1833年2月6日在纳夫普利翁登陆，至1835年6月1日'
           '由巴伐利亚摄政团辅政。1843年9月3日革命迫使颁布宪法。奥托被废（1862年10月），国民议会选举格吕克斯堡家族之乔治一世（1863年），不为新政体（§3.2）。伊奥尼亚'
           '群岛（1864年）、色萨利与阿尔塔（1881年）及克里特、伊庇鲁斯、马其顿与爱琴诸岛（1913年）并入王国。1922年9月军队革命迫使康斯坦丁一世退位。1924年3月25日宣告'
           '第二希腊共和国而止；乔治二世已于1923年12月19日离国。')
d.set_span(GK, 2, start_precision=X, end_precision=X, certainty=C, source=SG,
           note_en='After a gap (1924–1935: the Second Hellenic Republic), Kondylis\'s coup declared the monarchy restored (10 October 1935) and the plebiscite of '
           '3 November 1935 recalled George II, who returned on 25 November (§3.3: the same polity after eleven years). Ioannis Metaxas ruled as dictator from 4 '
           'August 1936. Ends with the Axis conquest: the Germans entered Athens (27 April 1941) and Crete fell (1 June 1941); the king and government left for '
           'Egypt and London (D1 a).',
           note_zh='经中断（1924—1935年：第二希腊共和国）后，孔迪利斯政变宣布恢复君主制（1935年10月10日），1935年11月3日公投召回乔治二世，其于11月25日返国（§3.3：'
           '相隔十一年之同一政体）。扬尼斯·梅塔克萨斯自1936年8月4日起独裁统治。轴心国征服而止：德军进入雅典（1941年4月27日），克里特陷落（1941年6月1日）；国王与政府'
           '前往埃及与伦敦（D1 a）。')
d.set_span(GK, 3, start_precision=X, end_precision=X, certainty=C, source=SG,
           note_en='After a gap (1941–1944: Axis occupation; a government in exile alone does not continue the span, §3.3a, as Norway 1940–1944, S227 R4 a; the '
           'collaborationist Hellenic State is X1032; D1 a), the government of Georgios Papandreou returned to Athens (18 October 1944) as the Germans withdrew, '
           'under the same king and state (§3.3); Archbishop Damaskinos was regent (30 December 1944 – 27 September 1946) and George II returned after the '
           'plebiscite of 1 September 1946. The Dodecanese were joined in 1947–1948. The junta of 21 April 1967 kept the monarchy in name under regents after '
           'Constantine II\'s flight (December 1967). Ends with the junta\'s abolition of the monarchy (1 June 1973), confirmed by its plebiscite (29 July 1973).',
           note_zh='经中断（1941—1944年：轴心国占领；仅有流亡政府不延续存续期，§3.3a，同1940—1944年之挪威，S227 R4 a；合作政权“希腊国”记于X1032；D1 a）后，德军撤退之际'
           '格奥尔基奥斯·帕潘德里欧政府返回雅典（1944年10月18日），国王与国家如旧（§3.3）；达马斯基诺斯大主教摄政（1944年12月30日—1946年9月27日），乔治二世于1946年'
           '9月1日公投后返国。多德卡尼斯群岛于1947—1948年并入。1967年4月21日军政府在康斯坦丁二世出走（1967年12月）后以摄政名义保留君主制。1973年6月1日军政府废除君主制'
           '（1973年7月29日公投确认）而止。')

d.set_polity(G2, source=SG, enwiki='Second Hellenic Republic', wikidata='Q265824', present_day_codes='GRC')
assert [(s['start'], s['end']) for s in d.spans(G2)] == [('1924', '1935')]
d.set_span(G2, 1, start_precision=X, end_precision=X, certainty=C, source=SG,
           note_en=TAG[0] + 'The Second Hellenic Republic, proclaimed by the Fourth National Assembly (25 March 1924) and confirmed by plebiscite (13 April 1924): a '
           'change of state form (R1); Admiral Kountouriotis, regent since December 1923, became provisional governor (14 April) and president (24 May 1924). '
           'Pangalos\'s coup (25 June 1925) and dictatorship until Kondylis overthrew him (22 August 1926), and the constitution of 1927, are phases (v1.9). Ends '
           'when Kondylis\'s coup (10 October 1935) declared the monarchy restored; the plebiscite of 3 November 1935 recalled George II.',
           note_zh=TAG[1] + '希腊第二共和国，由第四届国民议会宣告（1924年3月25日）并经公投确认（1924年4月13日）：国家形态变更（R1）；自1923年12月起摄政之孔图里奥蒂斯上将'
           '任临时国家执政（4月14日）与总统（1924年5月24日）。潘加洛斯政变（1925年6月25日）及其独裁至孔迪利斯推翻之（1926年8月22日），与1927年宪法，均为阶段（v1.9）。'
           '1935年10月10日孔迪利斯政变宣布恢复君主制而止；1935年11月3日公投召回乔治二世。')

d.set_polity(G3, source=SG, enwiki='Greece', wikidata='Q41', present_day_codes='GRC')
assert [(s['start'], s['end']) for s in d.spans(G3)] == [('1973', '')]
d.set_span(G3, 1, start_precision=X, certainty=C, source=SG,
           note_en=TAG[0] + 'The Hellenic Republic, from the junta\'s abolition of the monarchy (1 June 1973), confirmed by its plebiscite of 29 July 1973: a change '
           'of state form (R1). Papadopoulos and, after Ioannidis\'s coup (25 November 1973), Gizikis were presidents. After the Turkish invasion of Cyprus the '
           'junta handed power to Konstantinos Karamanlis (24 July 1974), whose government restored the constitution of 1952 except for the form of state, which '
           'the referendum of 8 December 1974 settled for the republic; the constitution of 1975. The republic continued through this change of regime, with '
           'Gizikis in office until December 1974 (v1.9, as Portugal in 1974); historiography counts the Third Hellenic Republic from 1974 (the Metapolitefsi).',
           note_zh=TAG[1] + '希腊共和国，自军政府废除君主制（1973年6月1日）并经其1973年7月29日公投确认起算：国家形态变更（R1）。帕帕多普洛斯及约安尼季斯政变（1973年11月25日）'
           '后之吉齐基斯先后任总统。土耳其入侵塞浦路斯后，军政府将权力交予康斯坦丁诺斯·卡拉曼利斯（1974年7月24日），其政府恢复1952年宪法（国家形态条款除外），1974年'
           '12月8日公投定为共和；1975年宪法。共和国历此政权更替而延续，吉齐基斯留任至1974年12月（v1.9，同1974年之葡萄牙）；史学自1974年起计希腊第三共和国（政权变革）。')

d.set_polity(MS, source=SM, enwiki='State of Malta', wikidata='Q7603765', present_day_codes='MLT')
assert [(s['start'], s['end']) for s in d.spans(MS)] == [('1964', '1974')]
d.set_span(MS, 1, start_precision=X, end_precision=X, certainty=C, source=SM,
           note_en=TAG[0] + 'Malta, independent from the United Kingdom under the Malta Independence Act (21 September 1964) as a Commonwealth realm with Elizabeth '
           'II as queen (styled Queen of Malta from 18 January 1965), represented by a governor-general; the self-governing constitution of 3 March 1962 had '
           'preceded it (British Malta, A0534). British forces kept their bases under the defence agreement. Ends when Malta became a republic within the '
           'Commonwealth by constitutional amendment (13 December 1974, R1, as the other realms in S37).',
           note_zh=TAG[1] + '马耳他，依《马耳他独立法》于1964年9月21日脱离英国独立，为英联邦王国，伊丽莎白二世为女王（1965年1月18日起称马耳他女王），由总督代表；此前有1962年'
           '3月3日之自治宪法（英国之马耳他，A0534）。英军依防务协定保留基地。1974年12月13日修宪成为英联邦内之共和国而止（R1，同S37之其他王国）。')

d.set_polity(MR, source=SM, enwiki='Malta', wikidata='Q233', present_day_codes='MLT')
assert [(s['start'], s['end']) for s in d.spans(MR)] == [('1974', '')]
d.set_span(MR, 1, start_precision=X, certainty=C, source=SM,
           note_en=TAG[0] + 'The Republic of Malta, from the constitutional amendment of 13 December 1974 (R1) with a president elected by the House of '
           'Representatives; the last British forces left on 31 March 1979 (Freedom Day). The amendments of 1987 entrenched neutrality and non-alignment; a '
           'member of the European Union from 1 May 2004 and of the euro area from 2008.',
           note_zh=TAG[1] + '马耳他共和国，自1974年12月13日修宪起算（R1），总统由众议院选举；最后一批英军于1979年3月31日撤离（自由日）。1987年修宪确立中立与不结盟；'
           '2004年5月1日加入欧盟，2008年加入欧元区。')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[G1] = d.rephase(G1, [
    P(1822, 1828, 'The Provisional Administration', '临时行政当局时期',
      'From the First National Assembly at Epidaurus (1822): the collegial Executive and the Legislative Body, the civil wars of 1823–1825, Ibrahim\'s '
      'Egyptian invasion (1825), the fall of Missolonghi (1826), the Troezen constitution (1827) and Navarino, until Kapodistrias arrived (January 1828).',
      '自埃皮达鲁斯第一次国民议会（1822年）起：合议制行政院与立法院，1823—1825年内战，易卜拉欣之埃及入侵（1825年），迈索隆吉翁陷落（1826年），特罗曾宪法'
      '（1827年）与纳瓦里诺海战，至卡波季斯蒂亚斯抵希（1828年1月）止。',
      short=('the first part of a short span, ended by a change of government type (Ph2 a): the collegial executive replaced by a governor',
             '短时段之前段，以政体更替终（Ph2 a）：合议制行政机构为执政官所取代')),
    P(1828, 1831, 'Kapodistrias\'s governorate', '卡波季斯蒂亚斯执政时期',
      'From the arrival of Kapodistrias (January 1828; Ph2 a): the Panhellenion, the constitution suspended, the phoenix currency and the first schools, '
      'the London Protocol (1830), the revolt of the Maniots and Hydriots, until his assassination (October 1831).',
      '自卡波季斯蒂亚斯抵希（1828年1月；Ph2 a）起：泛希腊委员会，中止宪法，凤凰币与首批学校，伦敦议定书（1830年），马尼人与伊兹拉人之反抗，至其遇刺（1831年10月）止。'),
    P(1831, 1832, 'The Administrative Committees', '行政委员会时期',
      'From the assassination of Kapodistrias (October 1831; Ph2 a): Augustinos Kapodistrias, the rival committees at Nafplio and Argos and the civil strife, '
      'the Administrative Committee of Kountouriotis (April 1832), until the London Conference chose Otto (May 1832).',
      '自卡波季斯蒂亚斯遇刺（1831年10月；Ph2 a）起：奥古斯蒂诺斯·卡波季斯蒂亚斯，纳夫普利翁与阿尔戈斯之对立委员会及内争，孔杜里奥蒂斯之行政委员会（1832年4月），'
      '至伦敦会议选定奥托（1832年5月）止。',
      short=('a mandatory boundary (Ph2 a): provisional committees after the governor\'s death, the end of the span', '强制分界（Ph2 a）：执政官死后之临时委员会，至时段之终'))],
    source=SG, reason='re-phased (§1a)')
PH[GK] = d.rephase(GK, [
    P(1832, 1843, 'Otto\'s absolute monarchy', '奥托之专制君主时期',
      'From the Treaty of London (1832): the Bavarian regency of Armansperg, Maurer and Heideck (1833–1835), Athens the capital (1834), Otto\'s personal rule '
      'without a constitution, until the revolution of 3 September 1843.',
      '自《伦敦条约》（1832年）起：阿曼斯佩格、毛雷尔与海德克之巴伐利亚摄政团（1833—1835年），雅典定为首都（1834年），奥托无宪法之亲政，至1843年9月3日革命止。'),
    P(1843, 1862, 'Otto\'s constitutional monarchy', '奥托之立宪君主时期',
      'From the revolution of 3 September 1843 (Ph2 a): the constitution of 1844, Kolettis and the Megali Idea, the Don Pacifico affair (1850), the '
      'Anglo-French occupation of Piraeus in the Crimean War (1854–1857), until Otto\'s deposition (October 1862).',
      '自1843年9月3日革命（Ph2 a）起：1844年宪法，科莱蒂斯与“伟大理想”，唐·帕西菲科事件（1850年），克里米亚战争中英法占领比雷埃夫斯（1854—1857年），至奥托被废'
      '（1862年10月）止。'),
    P(1862, 1897, 'George I and the parliamentary kingdom', '乔治一世与议会王国',
      'From Otto\'s deposition (October 1862; Ph2 b: the Glücksburg house from 1863): the provisional government, the constitution of 1864 and the Ionian '
      'Islands, Trikoupis\'s principle of the parliamentary majority (1875), Thessaly and Arta (1881), the railways and the Corinth Canal, the bankruptcy of '
      '1893, until the defeat of 1897.',
      '自奥托被废（1862年10月；Ph2 b：1863年起格吕克斯堡家族）起：临时政府，1864年宪法与伊奥尼亚群岛，特里库皮斯之议会多数原则（1875年），色萨利与阿尔塔（1881年），'
      '铁路与科林斯运河，1893年破产，至1897年战败止。'),
    P(1897, 1912, 'Defeat, financial control and Goudi', '战败、财政监管与古迪',
      'From the Greco-Turkish War of 1897 (Ph3: the International Financial Commission over the revenues from 1898): the Cretan State, the Macedonian '
      'Struggle, the Goudi coup of the Military League (1909), Venizelos and the revised constitution of 1911, until the Balkan Wars (1912).',
      '自1897年希土战争（Ph3：1898年起国际财政委员会监管岁入）起：克里特国，马其顿斗争，军人同盟之古迪政变（1909年），韦尼泽洛斯与1911年修宪，至巴尔干战争（1912年）止。'),
    P(1912, 1922, 'The Balkan Wars, the Schism and Asia Minor', '巴尔干战争、民族分裂与小亚细亚',
      'From the Balkan Wars (1912; Ph3: the territory nearly doubled by 1913): Crete, Epirus, Macedonia and the islands, George I\'s assassination, the '
      'National Schism and Venizelos\'s rival government at Thessaloniki (1916–1917), the First World War, Western Thrace and the Smyrna zone, until the '
      'Asia Minor disaster (1922).',
      '自巴尔干战争（1912年；Ph3：至1913年领土近倍）起：克里特、伊庇鲁斯、马其顿与诸岛，乔治一世遇刺，民族分裂与韦尼泽洛斯之塞萨洛尼基对立政府（1916—1917年），'
      '第一次世界大战，西色雷斯与士麦那区，至小亚细亚之灾（1922年）止。'),
    P(1922, 1924, 'The Revolution of 1922', '1922年革命',
      'From the army\'s revolution of 11/24 September 1922 (Ph2 a): Constantine I\'s abdication, the Trial of the Six, the Revolutionary Committee of Plastiras '
      'and Gonatas, the Treaty of Lausanne and the exchange of populations, George II\'s departure, until the republic (March 1924).',
      '自军队1922年9月11日（新历24日）革命（Ph2 a）起：康斯坦丁一世退位，六人审判，普拉斯蒂拉斯与戈纳塔斯之革命委员会，《洛桑条约》与人口交换，乔治二世离国，'
      '至共和（1924年3月）止。',
      short=('a mandatory boundary (Ph2 a): military rule by the Revolutionary Committee, the end of the span', '强制分界（Ph2 a）：革命委员会之军人统治，至时段之终')),
    P(1935, 1941, 'The restored monarchy and the Metaxas regime', '复辟君主制与梅塔克萨斯政权',
      'From the restoration (October 1935; Ph2 c): Kondylis\'s regency and George II\'s return, the regime of 4 August 1936, the war with Italy (1940–1941), '
      'until the German conquest (1941).',
      '自复辟（1935年10月；Ph2 c）起：孔迪利斯摄政与乔治二世返国，1936年8月4日政权，对意大利战争（1940—1941年），至德国征服（1941年）止。',
      short=('the whole span after a gap (Ph2 c)', '中断后之整个时段（Ph2 c）')),
    P(1944, 1949, 'Liberation and civil war', '解放与内战',
      'From the return of the government to Athens (October 1944; Ph2 c): the Dekemvriana, the Varkiza agreement, the regency of Damaskinos, the plebiscite '
      'of 1946, the Dodecanese, the Truman Doctrine and the Civil War, until the Democratic Army\'s defeat (1949).',
      '自政府返回雅典（1944年10月；Ph2 c）起：十二月事件，瓦尔基扎协定，达马斯基诺斯摄政，1946年公投，多德卡尼斯群岛，杜鲁门主义与内战，至民主军战败（1949年）止。',
      short=('a span start (Ph2 c), ended by the end of the civil war (Ph3)', '时段之始（Ph2 c），以内战结束（Ph3）终')),
    P(1949, 1967, 'The postwar parliamentary monarchy', '战后议会君主制',
      'From the end of the Civil War (1949; Ph3): reconstruction with Marshall aid, the constitution of 1952 and NATO, Papagos and Karamanlis, the association '
      'with the EEC (1961), Papandreou and the Iouliana (1965), until the coup of 21 April 1967.',
      '自内战结束（1949年；Ph3）起：马歇尔援助下之重建，1952年宪法与北约，帕帕戈斯与卡拉曼利斯，与欧洲经济共同体联系（1961年），帕潘德里欧与七月事件（1965年），'
      '至1967年4月21日政变止。'),
    P(1967, 1973, 'The Regime of the Colonels', '上校政权',
      'From the coup of 21 April 1967 (Ph2 a): Papadopoulos\'s junta, the king\'s failed counter-coup and flight (December 1967), the regents Zoitakis and '
      'Papadopoulos, the constitution of 1968, until the abolition of the monarchy (June 1973).',
      '自1967年4月21日政变（Ph2 a）起：帕帕多普洛斯之军政府，国王反政变失败与出走（1967年12月），摄政佐伊塔基斯与帕帕多普洛斯，1968年宪法，至废除君主制（1973年6月）止。',
      short=('a mandatory boundary (Ph2 a): military rule under a nominal monarchy, the end of the span', '强制分界（Ph2 a）：名义君主制下之军人统治，至时段之终'))],
    source=SG, reason='re-phased (§1a)')
PH[G2] = d.rephase(G2, [
    P(1924, 1925, 'The first parliamentary republic', '初期议会共和国',
      'From the proclamation (25 March 1924): the plebiscite, Papanastasiou\'s, Sofoulis\'s and Michalakopoulos\'s governments and the settlement of the '
      'refugees, until Pangalos\'s coup (June 1925).',
      '自宣告成立（1924年3月25日）起：公投，帕帕纳斯塔西乌、索福利斯与米哈拉科普洛斯之政府及难民安置，至潘加洛斯政变（1925年6月）止。',
      short=('the first part of the span, ended by a coup (Ph2 a)', '时段之前段，以政变终（Ph2 a）')),
    P(1925, 1926, 'The Pangalos dictatorship', '潘加洛斯独裁',
      'From Pangalos\'s coup (25 June 1925; Ph2 a): the dissolution of parliament, his dictatorship from January 1926 and presidency, the Incident at Petrich '
      '(1925), until Kondylis overthrew him (August 1926).',
      '自潘加洛斯政变（1925年6月25日；Ph2 a）起：解散议会，1926年1月起独裁并任总统，佩特里奇事件（1925年），至孔迪利斯推翻之（1926年8月）止。'),
    P(1926, 1935, 'The constitution of 1927 and Venizelos', '1927年宪法与韦尼泽洛斯',
      'From Kondylis\'s coup (August 1926; Ph2 a): the ecumenical government, the constitution of 1927, Venizelos\'s government (1928–1932) and the treaty with '
      'Turkey (1930), the Depression and default (1932), the People\'s Party, the coup attempts of 1933 and 1935, until the restoration (October 1935).',
      '自孔迪利斯政变（1926年8月；Ph2 a）起：全民政府，1927年宪法，韦尼泽洛斯政府（1928—1932年）与对土耳其条约（1930年），大萧条与违约（1932年），人民党，1933年与'
      '1935年政变未遂，至复辟（1935年10月）止。',
      short=('a mandatory boundary (Ph2 a) at the start, the end of the span', '始于强制分界（Ph2 a），至时段之终'))],
    source=SG, reason='re-phased (§1a)')
PH[G3] = d.rephase(G3, [
    P(1973, 1974, 'The junta\'s republic', '军政府共和国',
      'From the abolition of the monarchy (1 June 1973): Papadopoulos\'s presidency and Markezinis\'s attempted liberalisation, the Polytechnic uprising '
      '(November 1973), Ioannidis\'s coup, the coup in Cyprus and the Turkish invasion, until the junta fell (24 July 1974).',
      '自废除君主制（1973年6月1日）起：帕帕多普洛斯任总统与马克齐尼斯之自由化尝试，理工学院起义（1973年11月），约安尼季斯政变，塞浦路斯政变与土耳其入侵，'
      '至军政府倒台（1974年7月24日）止。',
      short=('a mandatory boundary (Ph2 a): military rule, ended by the return to civilian government', '强制分界（Ph2 a）：军人统治，以恢复文官政府终')),
    P(1974, 1981, 'The Metapolitefsi', '政权变革时期',
      'From Karamanlis\'s government of national unity (24 July 1974; Ph2 a): the legalisation of the Communist Party, the referendum of December 1974, the '
      'constitution of 1975 and the trials of the junta, until accession to the European Communities (1 January 1981).',
      '自卡拉曼利斯之全国团结政府（1974年7月24日；Ph2 a）起：共产党合法化，1974年12月公投，1975年宪法与审判军政府，至加入欧洲共同体（1981年1月1日）止。',
      short=('a period of its own in historiography (the Metapolitefsi) between the fall of the junta and membership of the European Communities',
             '史学上之独立时期（政权变革），介于军政府倒台与加入欧洲共同体之间')),
    P(1981, 2010, 'PASOK, Europe and the euro', '泛希腊社会主义运动、欧洲与欧元',
      'From accession to the European Communities (1981; Ph3): Andreas Papandreou\'s PASOK governments, the alternation with New Democracy, Simitis\'s '
      'convergence and the euro (2001), the Athens Olympics (2004), until the debt crisis and the first bailout (2010).',
      '自加入欧洲共同体（1981年；Ph3）起：安德烈阿斯·帕潘德里欧之泛希腊社会主义运动政府，与新民主党轮替，西米蒂斯之趋同与欧元（2001年），雅典奥运会（2004年），'
      '至债务危机与首次纾困（2010年）止。'),
    P(2010, '', 'The debt crisis and after', '债务危机及其后',
      'From the first bailout (May 2010; Ph3): the memoranda and austerity, Papademos\'s technocratic government, the elections of 2012, Tsipras and the '
      'referendum of 2015, the end of the programmes (2018), Mitsotakis\'s governments.',
      '自首次纾困（2010年5月；Ph3）起：备忘录与紧缩，帕帕季莫斯之技术官僚政府，2012年选举，齐普拉斯与2015年公投，纾困计划结束（2018年），米佐塔基斯政府。')],
    source=SG, reason='re-phased (§1a)')
PH[MS] = d.rephase(MS, [
    P(1964, 1974, 'Independence under the Crown', '王冠下之独立',
      'From independence (21 September 1964): Borg Olivier\'s Nationalist governments, the British bases and the defence agreement, Mintoff\'s Labour '
      'government (1971) and the new agreement of 1972, until the republic (13 December 1974).',
      '自独立（1964年9月21日）起：博尔·奥利维尔之国民党政府，英国基地与防务协定，明托夫之工党政府（1971年）与1972年新协定，至共和（1974年12月13日）止。')],
    source=SM, reason='re-phased (§1a)')
PH[MR] = d.rephase(MR, [
    P(1974, 1987, 'Mintoff\'s republic', '明托夫之共和国',
      'From the republic (13 December 1974): Mintoff\'s Labour governments, the departure of the British forces (31 March 1979), non-alignment and the '
      'agreements with Libya and Italy, the crisis of 1981, Mifsud Bonnici, until the Nationalist victory and the constitutional amendments of 1987.',
      '自共和（1974年12月13日）起：明托夫之工党政府，英军撤离（1979年3月31日），不结盟与对利比亚、意大利之协定，1981年危机，米夫苏德·博尼奇，至国民党胜选与1987年'
      '修宪止。'),
    P(1987, 2004, 'Fenech Adami and the road to Europe', '费内克·阿达米与入欧之路',
      'From the elections and the amendments of 1987 (Ph3): Fenech Adami\'s governments, liberalisation and the application to the European Community (1990), '
      'Sant\'s interlude (1996–1998), the referendum of 2003, until accession to the European Union (2004).',
      '自1987年选举与修宪（Ph3）起：费内克·阿达米政府，自由化与申请加入欧洲共同体（1990年），桑特之插曲（1996—1998年），2003年公投，至加入欧盟（2004年）止。'),
    P(2004, '', 'Malta in the European Union', '欧盟中之马耳他',
      'From accession to the European Union (1 May 2004; Ph3): Gonzi, the euro (2008), Muscat and the growth of gaming and finance, the murder of Daphne '
      'Caruana Galizia (2017), Abela\'s governments.',
      '自加入欧盟（2004年5月1日；Ph3）起：冈齐，欧元（2008年），穆斯卡特与博彩、金融业之增长，达芙妮·卡鲁阿纳·加利齐亚遇害（2017年），阿贝拉政府。')],
    source=SM, reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
OS_EN, OS_ZH = 'the enwiki list gives Old Style dates before 1923', '英文维基列表所列为1923年前之旧历日期'
def chk_id(rid, s, e, wiki, ws='=', xen='', xzh='', src=None, sp=X, ep=X, cert=C, acting=F, wsname='WorldStatesmen', **f):
    global N_SET
    nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.set_ruler(rid, source=src or SG, start=str(s), end=str(e), start_precision=sp, end_precision=ep if e != '' else '', is_acting=acting,
                certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, role, title, en, zh, s, e, wiki, ws='=', xen='', xzh='', src=None, cert=C, sp=X, ep=X, acting=F, wsname='WorldStatesmen', **f):
    global N_ADD
    if wiki == '':
        nen, nzh = f'{wsname}: {D(ws)[0]}' + (f'. {xen}' if xen else ''), f'{wsname}：{D(ws)[1]}' + (f'。{xzh}' if xzh else '')
    else:
        nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.add_ruler(pid_, source=src or SG, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep if e != '' else '', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def dele(rid, why):
    global N_DEL
    d.delete_ruler(rid, reason=why, source=W)
    N_DEL += 1
MAV, KOU = '亚历山德罗斯·马夫罗科扎托斯', '格奥尔基奥斯·孔杜里奥蒂斯'

# --- the First Hellenic Republic: 6 legacy rows, 1 added
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R023903', 1822, 1823, '15.1.1822–26.4.1823', '27.1.1822–7.5.1823', 'President of the Executive under the provisional constitution of Epidaurus; ' + OS_EN,
         '依埃皮达鲁斯临时宪法任行政院主席；' + OS_ZH, {}),
        ('R023904', 1823, 1823, '26.4.1823–5.1.1824', '8.5.1823–31.12.1823', 'The executive split in the civil war of 1823–1824; WorldStatesmen ends his term with '
         'Kountouriotis\'s rival executive (31 December 1823)', '1823—1824年内战中行政院分裂；WorldStatesmen以孔杜里奥蒂斯之对立行政院（1823年12月31日）终其任期', {}),
        ('R023905', 1823, 1826, '6.1.1824–17.4.1826', '31.12.1823–30.4.1826', 'In dissidence until 18 January 1824 (WorldStatesmen)', '至1824年1月18日为对立派（WorldStatesmen）',
         {'name_zh': KOU}),
        ('R023906', 1826, 1827, '18.4.1826–26.3.1827', '30.4.1826–14.4.1827', 'President of the Government Commission (Administrative Committee) after the third '
         'assembly at Epidaurus', '第三次埃皮达鲁斯议会后任政府委员会（行政委员会）主席', {}),
        ('R017365', 1828, 1831, '20.1.1828–27.9.1831', '24.1.1828–9.10.1831', 'Elected governor by the Third National Assembly at Troezen (April 1827); a '
         'vice-gubernatorial commission of three (Georgios Mavromichalis, Milaitis, Nakos) governed in his name until he arrived; assassinated at Nafplio (the '
         'start moved from the election to his taking office)', '特罗曾第三次国民议会选举其为执政官（1827年4月）；其抵希前由三人副执政委员会（格奥尔基奥斯·马夫罗米哈利斯、'
         '米拉伊蒂斯、纳科斯）以其名义治理；于纳夫普利翁遇刺（起年由当选改为就任）', {}),
        ('R017366', 1831, 1832, '27.9.1831–28.3.1832', '9.10.1831–9.4.1832', 'President of the Administrative Committee, of the government (20 December 1831) '
         'and governor (27 March 1832); a rival committee of Kolettis sat at Argos and Perachora (WorldStatesmen)', '任行政委员会主席、政府主席（1831年12月20日）与执政官'
         '（1832年3月27日）；科莱蒂斯之对立委员会驻阿尔戈斯与佩拉霍拉（WorldStatesmen）', {})]:
    chk_id(rid, s, e, wiki, ws, xe, xz, **f)
add(G1, HOS, 'title.president_of_the_administrative_committee', 'Georgios Kountouriotis', KOU, 1832, 1832, '', '14.4.1832–6.2.1833',
    'President of the Administrative Committee of Greece (with Zaimis, Metaxas, Kolettis, Ypsilantis and Plapoutas) until the regency landed; the enwiki list '
    'names the committee (28 March 1832 – 25 January 1833, Old Style) without a president; clipped to the span (D2 a)',
    '希腊行政委员会主席（委员有扎伊米斯、梅塔克萨斯、科莱蒂斯、伊普西兰蒂斯与普拉普塔斯），至摄政团登陆；英文维基列表列此委员会（旧历1832年3月28日—1833年1月25日）'
    '而未列主席；按时段截取（D2 a）')

# --- the Kingdom of Greece: 139 legacy rows (one deleted: a duplicate term joined), 20 added
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R017659', 1832, 1862, '7.5.1832–23.10.1862', '6.2.1833–22.10.1862', 'Chosen by the London Conference (7 May 1832); took power on landing at Nafplio (6 '
         'February 1833) under a regency to 1 June 1835; deposed by the revolution of October 1862 (formally 3 February 1863)', '伦敦会议选定（1832年5月7日）；于纳夫普利翁'
         '登陆后掌权（1833年2月6日），至1835年6月1日由摄政团辅政；为1862年10月革命所废（正式于1863年2月3日）', {}),
        ('R017660', 1833, 1833, '25.1.1833–12.10.1833', '6.2.1833–24.10.1833', 'President of the Ministerial Council (acting to 15 April 1833, WorldStatesmen); '
         + OS_EN, '内阁会议主席（至1833年4月15日为代理，WorldStatesmen）；' + OS_ZH, {}),
        ('R017661', 1833, 1834, '12.10.1833–31.5.1834', '24.10.1833–12.6.1834', '', '', {'name_zh': MAV}),
        ('R017662', 1834, 1835, '31.5.1834–9.5.1835', '12.6.1834–1.6.1835', '', '', {}),
        ('R017663', 1835, 1837, '9.5.1835–2.2.1837', '1.6.1835–14.2.1837', 'Chief Secretary of State; Otto supervised the cabinet himself from December 1837 to '
         'September 1843 except in July–August 1841', '首席国务秘书；1837年12月至1843年9月除1841年7—8月外由奥托亲自主持内阁', {}),
        ('R017664', 1837, 1837, '2.2.1837–8.12.1837', '14.2.1837–20.12.1837', 'Chief Secretary of State', '首席国务秘书', {}),
        ('R017665', 1841, 1841, '24.6.1841–10.8.1841', '6.7.1841–22.8.1841', '', '', {'name_zh': MAV}),
        ('R017666', 1843, 1844, '3.9.1843–12.2.1844', '15.9.1843–28.2.1844', 'Provisional cabinet after the revolution of 3 September 1843', '1843年9月3日革命后之临时内阁', {}),
        ('R017667', 1844, 1844, '12.2.1844–30.3.1844', '28.2.1844–11.4.1844', '', '', {}),
        ('R017668', 1844, 1844, '30.3.1844–4.8.1844', '11.4.1844–18.8.1844', '', '', {'name_zh': MAV}),
        ('R017669', 1844, 1847, '6.8.1844–5.9.1847', '18.8.1844–12.9.1847', 'Died in office', '卒于任上', {}),
        ('R017670', 1847, 1848, '5.9.1847–8.3.1848', '17.9.1847–20.3.1848', '', '', {}),
        ('R017671', 1848, 1848, '8.3.1848–12.10.1848', '20.3.1848–27.10.1848', '', '', {'name_zh': KOU}),
        ('R017672', 1848, 1849, '27.10.1848–14.12.1849', '27.10.1848–24.12.1849', '', '', {}),
        ('R017673', 1849, 1854, '14.12.1849–16.5.1854', '24.12.1849–28.5.1854', 'Resigned under the Anglo-French landing at Piraeus', '因英法登陆比雷埃夫斯而辞职', {}),
        ('R017674', 1854, 1855, '16.5.1854–29.9.1855', '28.5.1854–4.10.1855', 'The "Occupation Ministry"; Kanaris acted for him until he arrived (28 May – 29 August '
         '1854, WorldStatesmen)', '“占领内阁”；其抵任前由卡纳里斯代理（1854年5月28日—8月29日，WorldStatesmen）', {'name_zh': MAV}),
        ('R017675', 1855, 1857, '29.9.1855–13.11.1857', '4.10.1855–25.11.1857', '', '', {}),
        ('R017676', 1857, 1862, '13.11.1857–26.5.1862', '25.11.1857–7.6.1862', '', '', {}),
        ('R017677', 1862, 1862, '26.5.1862–11.10.1862', '7.6.1862–23.10.1862', 'Resigned at Otto\'s deposition', '奥托被废时辞职', {}),
        ('R017678', 1862, 1863, '11.10.1862–9.2.1863', '22.10.1862–21.2.1863', 'Head of the Provisional Government after Otto\'s deposition (WorldStatesmen counts '
         'the presidents of the Provisional Government as heads of state)', '奥托被废后之临时政府首脑（WorldStatesmen将临时政府主席计为国家元首）', {}),
        ('R017679', 1863, 1863, '11.2.1863–25.3.1863', '23.2.1863–8.4.1863', 'Head of the Provisional Government appointed by the National Assembly; Moraitinis '
         'presided for two days before him', '国民议会任命之临时政府首脑；此前莫雷提尼斯主持两日', {}),
        ('R017680', 1863, 1863, '27.3.1863–29.4.1863', '8.4.1863–11.5.1863', 'Head of the Provisional Government', '临时政府首脑', {}),
        ('R017681', 1863, 1863, '29.4.1863–19.6.1863; 21.6.1863–18.10.1863', '11.5.1863–1.7.1863; 3.7.1863–30.10.1863', 'Two terms as head of the Provisional '
         'Government joined in one row (Kyriakos presided over the Assembly for two days between); the duplicate row deleted', '两任临时政府首脑合为一行（其间基里亚科斯'
         '主持议会两日）；重复行已删', {}),
        ('R017683', 1863, 1864, '25.10.1863–5.3.1864', '6.11.1863–17.3.1864', '', '', {}),
        ('R017684', 1863, 1913, '30.3.1863–18.3.1913', '6.6.1863–18.3.1913', 'Elected by the National Assembly (30 March 1863, Old Style); took office on landing at '
         'Piraeus (30 October 1863, WorldStatesmen); assassinated at Thessaloniki', '国民议会选举（旧历1863年3月30日）；于比雷埃夫斯登陆后就任（1863年10月30日，'
         'WorldStatesmen）；于塞萨洛尼基遇刺', {}),
        ('R017685', 1864, 1864, '5.3.1864–16.4.1864', '17.3.1864–28.4.1864', 'The constitution of 1864 adopted', '通过1864年宪法', {}),
        ('R017686', 1864, 1864, '16.4.1864–26.7.1864', '28.4.1864–7.8.1864', '', '', {}),
        ('R017687', 1864, 1865, '26.7.1864–2.3.1865', '7.8.1864–14.3.1865', '', '', {}),
        ('R017688', 1865, 1865, '2.3.1865–20.10.1865', '14.3.1865–1.11.1865', '', '', {}),
        ('R017689', 1865, 1866, '28.11.1865–9.6.1866', '10.12.1865–21.6.1866', '', '', {}),
        ('R017690', 1866, 1866, '9.6.1866–17.12.1866', '21.6.1866–30.12.1866', '', '', {}),
        ('R017691', 1866, 1868, '18.12.1866–20.12.1867', '30.12.1866–1.1.1868', 'The end year follows the New Style', '止年依新历', {}),
        ('R017692', 1868, 1868, '20.12.1867–25.1.1868', '1.1.1868–6.2.1868', 'The start year follows the New Style', '起年依新历', {}),
        ('R017693', 1868, 1869, '25.1.1868–25.1.1869', '6.2.1868–6.2.1869', '', '', {}),
        ('R017694', 1869, 1870, '25.1.1869–9.7.1870', '6.2.1869–21.7.1870', '', '', {}),
        ('R017695', 1870, 1870, '9.7.1870–3.12.1870', '21.7.1870–15.12.1870', '', '', {}),
        ('R017696', 1870, 1871, '3.12.1870–28.10.1871', '15.12.1870–9.11.1871', '', '', {}),
        ('R017697', 1871, 1872, '28.10.1871–25.12.1871', '9.11.1871–6.1.1872', 'The end year follows the New Style', '止年依新历', {}),
        ('R017698', 1872, 1872, '25.12.1871–8.7.1872', '6.1.1872–20.7.1872', 'The start year follows the New Style', '起年依新历', {}),
        ('R017699', 1872, 1874, '8.7.1872–9.2.1874', '20.7.1872–21.2.1874', '', '', {}),
        ('R017700', 1874, 1875, '9.2.1874–27.4.1875', '21.2.1874–9.5.1875', '', '', {}),
        ('R017701', 1875, 1875, '27.4.1875–15.10.1875', '9.5.1875–27.10.1875', 'The principle of the parliamentary majority introduced', '确立议会多数原则', {}),
        ('R017702', 1875, 1876, '15.10.1875–26.11.1876', '27.10.1875–8.12.1876', '', '', {}),
        ('R017703', 1876, 1877, '1.12.1876–26.2.1877', '13.12.1876–10.3.1877', '', '', {}),
        ('R017704', 1877, 1877, '26.2.1877–19.5.1877', '10.3.1877–31.5.1877', '', '', {}),
        ('R017705', 1877, 1877, '26.5.1877–2.9.1877', '7.6.1877–14.9.1877', 'Government of national unity; died in office, after which a council of ministers acted '
         'until January 1878', '全国团结政府；卒于任上，此后由部长会议代理至1878年1月', {}),
        ('R017706', 1878, 1878, '11.1.1878–21.10.1878', '23.1.1878–2.11.1878', '', '', {}),
        ('R017707', 1878, 1880, '26.10.1878–10.3.1880', '7.11.1878–22.3.1880', '', '', {}),
        ('R017708', 1880, 1880, '10.3.1880–13.10.1880', '22.3.1880–25.10.1880', '', '', {}),
        ('R017709', 1880, 1882, '13.10.1880–3.3.1882', '25.10.1880–15.3.1882', '', '', {}),
        ('R017710', 1882, 1885, '3.3.1882–19.4.1885', '15.3.1882–1.5.1885', '', '', {}),
        ('R017711', 1885, 1886, '19.4.1885–30.4.1886', '1.5.1885–12.5.1886', '', '', {}),
        ('R017712', 1886, 1890, '9.5.1886–24.10.1890', '21.5.1886–5.11.1890', '', '', {}),
        ('R017713', 1890, 1892, '24.10.1890–18.2.1892', '5.11.1890–2.3.1892', '', '', {}),
        ('R017714', 1892, 1892, '10.2.1892–10.6.1892', '2.3.1892–22.6.1892', '', '', {}),
        ('R017715', 1892, 1893, '10.6.1892–3.5.1893', '22.6.1892–15.5.1893', 'Public insolvency declared', '宣布国家破产', {}),
        ('R017716', 1893, 1893, '3.5.1893–30.10.1893', '15.5.1893–11.11.1893', '', '', {}),
        ('R017717', 1893, 1895, '30.10.1893–12.1.1895', '11.11.1893–24.1.1895', '', '', {}),
        ('R017718', 1895, 1895, '12.1.1895–31.5.1895', '24.1.1895–12.6.1895', '', '', {}),
        ('R017719', 1895, 1897, '31.5.1895–18.4.1897', '12.6.1895–30.4.1897', '', '', {}),
        ('R017720', 1897, 1897, '18.4.1897–21.9.1897', '30.4.1897–3.10.1897', '', '', {}),
        ('R017721', 1897, 1899, '21.9.1897–2.4.1899', '3.10.1897–14.4.1899', '', '', {}),
        ('R017722', 1899, 1901, '2.4.1899–12.11.1901', '14.4.1899–25.11.1901', '', '', {}),
        ('R017723', 1901, 1902, '12.11.1901–18.11.1902', '25.11.1901–7.12.1902', '', '', {}),
        ('R017724', 1902, 1903, '24.11.1902–14.6.1903', '7.12.1902–27.6.1903', '', '', {}),
        ('R017725', 1903, 1903, '28.6.1903–6.12.1903', '11.7.1903–19.12.1903', '', '', {}),
        ('R017726', 1903, 1904, '6.12.1903–17.12.1904', '19.12.1903–29.12.1904', '', '', {}),
        ('R017727', 1904, 1905, '17.12.1904–9.6.1905', '29.12.1904–14.6.1905', '', '', {}),
        ('R017728', 1905, 1905, '9.6.1905–8.12.1905', '22.6.1905–21.12.1905', '', '', {}),
        ('R017729', 1905, 1909, '8.12.1905–7.7.1909', '21.12.1905–20.7.1909', '', '', {}),
        ('R017730', 1909, 1909, '7.7.1909–15.8.1909', '20.7.1909–28.8.1909', 'Brought down by the Goudi coup of the Military League', '为军人同盟之古迪政变所推翻', {}),
        ('R017731', 1909, 1910, '15.8.1909–18.1.1910', '28.8.1909–31.1.1910', 'Supervised by the Military League', '受军人同盟监督', {}),
        ('R017732', 1910, 1910, '18.1.1910–6.10.1910', '31.1.1910–19.10.1910', '', '', {}),
        ('R017733', 1910, 1915, '6.10.1910–25.2.1915', '19.10.1910–9.3.1915', 'The constitution of 1911; resigned over the war policy', '1911年宪法；因战争政策辞职', {}),
        ('R017734', 1913, 1917, '18.3.1913–11.6.1917', '18.3.1913–12.6.1917', 'Abdicated under the Allied ultimatum', '因协约国最后通牒退位', {}),
        ('R017735', 1915, 1915, '25.2.1915–10.8.1915', '9.3.1915–23.8.1915', '', '', {}),
        ('R017736', 1915, 1915, '10.8.1915–24.9.1915', '23.8.1915–7.10.1915', '', '', {}),
        ('R017737', 1915, 1915, '24.9.1915–25.10.1915', '7.10.1915–7.11.1915', '', '', {}),
        ('R017738', 1915, 1916, '25.10.1915–9.6.1916', '7.11.1915–22.6.1916', '', '', {}),
        ('R017739', 1916, 1916, '9.6.1916–3.9.1916', '22.6.1916–16.9.1916', '', '', {}),
        ('R017740', 1916, 1917, '27.9.1916–21.4.1917', '10.10.1916–5.5.1917', 'The royal government in southern Greece during the Schism', '民族分裂期间南希腊之王室政府', {}),
        ('R017741', 1917, 1917, '21.4.1917–14.6.1917', '5.5.1917–27.6.1917', '', '', {}),
        ('R017742', 1917, 1920, '11.6.1917–25.10.1920', '12.6.1917–25.10.1920', 'Died of a monkey bite', '因猴咬而卒', {}),
        ('R017743', 1917, 1920, '14.6.1917–4.11.1920', '27.6.1917–17.11.1920', 'Controlling the whole country after the king\'s abdication; lost the elections of '
         'November 1920', '国王退位后控制全国；1920年11月大选失利', {}),
        ('R017744', 1920, 1920, '17.11.1920–19.12.1920', '=', 'Queen Olga, widow of George I, regent until Constantine I returned; Kountouriotis had been regent for '
         '20 days before her (not entered)', '乔治一世遗孀奥尔加王后摄政至康斯坦丁一世返国；此前孔图里奥蒂斯摄政20日（未入列）', {}),
        ('R017745', 1920, 1921, '4.11.1920–24.1.1921', '17.11.1920–6.2.1921', '', '', {}),
        ('R017746', 1920, 1922, '19.12.1920–27.9.1922', '17.11.1920–27.9.1922', 'Restored after the referendum of 22 November 1920 and back in Athens 19 December '
         '1920; abdicated after the revolution of September 1922', '1920年11月22日公投后复位，12月19日返抵雅典；1922年9月革命后退位', {}),
        ('R017747', 1921, 1921, '24.1.1921–26.3.1921', '6.2.1921–8.4.1921', '', '', {}),
        ('R017748', 1921, 1922, '26.3.1921–3.5.1922', '8.4.1921–16.5.1922', 'Executed after the Trial of the Six', '六人审判后被处决', {}),
        ('R017749', 1922, 1922, '9.5.1922–28.8.1922', '22.5.1922–10.9.1922', 'Executed after the Trial of the Six', '六人审判后被处决', {}),
        ('R017750', 1922, 1922, '17.9.1922–14.11.1922', '30.9.1922–27.11.1922', 'Head of the interim government under military supervision; Charalambis acted for '
         'one day before him', '军方监督下之过渡政府首脑；此前哈拉兰比斯代理一日', {}),
        ('R017751', 1922, 1924, '27.9.1922–25.3.1924', '=', 'Left Greece on 19 December 1923; Kountouriotis regent; deposed by the proclamation of the republic',
         '1923年12月19日离希；孔图里奥蒂斯摄政；因宣告共和而被废', {}),
        ('R017752', 1922, 1924, '14.11.1922–11.1.1924', '27.11.1922–11.1.1924', 'Colonel; head of the revolutionary government with Plastiras, who handed power '
         'to the National Assembly in January 1924', '上校；与普拉斯蒂拉斯共掌革命政府，后者于1924年1月将权力交予国民议会', {}),
        ('R017753', 1924, 1924, '11.1.1924–6.2.1924', '=', '', '', {}),
        ('R017754', 1924, 1924, '6.2.1924–12.3.1924', '=', '', '', {}),
        ('R020442', 1935, 1935, '10.10.1935–30.11.1935', '=', 'Took power in the coup of 10 October 1935 and was also regent (see the regent row)', '于1935年10月10日'
         '政变中掌权，并兼摄政（见摄政行）', {}),
        ('R020443', 1935, 1936, '30.11.1935–13.4.1936', '=', 'Caretaker government; died in office', '看守政府；卒于任上', {}),
        ('R020444', 1935, 1941, '25.11.1935–31.12.1944', '22.11.1935–22.5.1941', 'Restored by the plebiscite of 3 November 1935; in exile from May 1941 (clipped to '
         'the span, D1 a)', '1935年11月3日公投复位；1941年5月起流亡（按时段截取，D1 a）', {}),
        ('R020445', 1936, 1941, '13.4.1936–29.1.1941', '=', 'Dictator from 4 August 1936 (styled Archigos); died in office', '自1936年8月4日起独裁（称“领袖”）；卒于任上', {}),
        ('R020446', 1941, 1941, '29.1.1941–18.4.1941', '=', 'Suicide as the Germans advanced; the king and Sakellariou acted for a few days', '德军逼近时自杀；国王与萨克拉里乌'
         '代理数日', {}),
        ('R020448', 1941, 1941, '21.4.1941–14.4.1944', '=', 'In exile from 23 May 1941 (clipped to the span, D1 a)', '1941年5月23日起流亡（按时段截取，D1 a）', {}),
        ('R023916', 1944, 1947, '25.11.1935–31.12.1944; 27.9.1946–1.4.1947', '13.10.1944–1.4.1947', 'The kingdom declared restored on 13 October 1944; the king in exile '
         'until 27 September 1946 under the regency of Damaskinos; died in office', '1944年10月13日宣布王国恢复；国王流亡至1946年9月27日，其间由达马斯基诺斯摄政；卒于任上', {}),
        ('R020452', 1944, 1945, '26.4.1944–3.1.1945', '=', 'Head of the government in exile, back in Athens 18 October 1944', '流亡政府首脑，1944年10月18日返抵雅典', {}),
        ('R020453', 1945, 1945, '3.1.1945–8.4.1945', '=', '', '', {}),
        ('R020454', 1945, 1945, '8.4.1945–17.10.1945', '=', 'Two consecutive cabinets', '连续两届内阁', {}),
        ('R020455', 1945, 1945, '1.11.1945–22.11.1945', '=', 'Damaskinos acted as prime minister for 15 days before him (not entered)', '此前达马斯基诺斯代理总理15日'
         '（未入列）', {}),
        ('R020456', 1945, 1946, '22.11.1945–4.4.1946', '=', '', '', {'name_zh': '泰米斯托克利斯·索福利斯'}),
        ('R020457', 1946, 1947, '18.4.1946–24.1.1947', '=', 'Two consecutive cabinets', '连续两届内阁', {}),
        ('R020458', 1947, 1947, '24.1.1947–29.8.1947', '=', '', '', {}),
        ('R020459', 1947, 1947, '29.8.1947–7.9.1947', '29.8.1947–7.11.1947', 'The two lists differ on the end (September or November 1947)', '两表止日不同（1947年9月或11月）', {}),
        ('R020460', 1947, 1949, '7.9.1947–24.6.1949', '7.11.1947–24.6.1949', 'Four coalition cabinets; died in office', '四届联合内阁；卒于任上', {'name_zh': '泰米斯托克利斯·索福利斯'}),
        ('R020461', 1947, 1964, '1.4.1947–6.3.1964', '=', 'Crown Prince Constantine regent for the last two weeks (not entered)', '最后两周由王储康斯坦丁摄政（未入列）', {}),
        ('R020462', 1949, 1950, '30.6.1949–6.1.1950', '24.6.1949–7.1.1950', 'Acting from 24 June 1949 after Sofoulis\'s death', '索福利斯死后自1949年6月24日起代理', {}),
        ('R020463', 1950, 1950, '6.1.1950–23.3.1950', '7.1.1950–23.3.1950', 'Caretaker government', '看守政府', {}),
        ('R020464', 1950, 1950, '23.3.1950–15.4.1950', '=', '', '', {}),
        ('R020465', 1950, 1950, '15.4.1950–21.8.1950', '=', '', '', {}),
        ('R020466', 1950, 1951, '21.8.1950–27.10.1951', '=', 'Three consecutive cabinets', '连续三届内阁', {}),
        ('R020467', 1951, 1952, '27.10.1951–11.10.1952', '=', '', '', {}),
        ('R020468', 1952, 1952, '11.10.1952–19.11.1952', '=', 'Caretaker government', '看守政府', {}),
        ('R020469', 1952, 1955, '19.11.1952–4.10.1955', '=', 'Died in office; Stefanopoulos acted for two days', '卒于任上；斯蒂法诺普洛斯代理两日', {}),
        ('R020470', 1955, 1958, '6.10.1955–5.3.1958', '=', '', '', {}),
        ('R020471', 1958, 1958, '5.3.1958–17.5.1958', '=', 'Caretaker government', '看守政府', {}),
        ('R020472', 1958, 1961, '17.5.1958–20.9.1961', '=', '', '', {}),
        ('R020473', 1961, 1961, '20.9.1961–4.11.1961', '=', 'Caretaker government', '看守政府', {}),
        ('R020474', 1961, 1963, '4.11.1961–18.6.1963', '4.11.1961–19.6.1963', '', '', {}),
        ('R020475', 1963, 1963, '19.6.1963–28.9.1963', '=', '', '', {}),
        ('R020476', 1963, 1963, '28.9.1963–8.11.1963', '=', 'Caretaker government', '看守政府', {}),
        ('R020477', 1963, 1963, '8.11.1963–31.12.1963', '=', '', '', {}),
        ('R020478', 1963, 1964, '31.12.1963–19.2.1964', '=', 'Caretaker government', '看守政府', {}),
        ('R020479', 1964, 1965, '19.2.1964–15.7.1965', '=', 'Dismissed by the king in the Iouliana', '于七月事件中为国王所免', {}),
        ('R020480', 1964, 1973, '6.3.1964–1.6.1973', '=', 'Left Greece after his failed counter-coup (13–14 December 1967); deposed by the junta', '反政变失败后出走'
         '（1967年12月13—14日）；为军政府所废', {}),
        ('R020481', 1965, 1965, '15.7.1965–20.8.1965', '=', 'Failed to win the confidence of parliament', '未获议会信任', {}),
        ('R020482', 1965, 1965, '20.8.1965–17.9.1965', '=', '', '', {}),
        ('R020483', 1965, 1966, '17.9.1965–22.12.1966', '=', '', '', {}),
        ('R020484', 1966, 1967, '22.12.1966–3.4.1967', '=', 'Caretaker government', '看守政府', {}),
        ('R020485', 1967, 1967, '3.4.1967–21.4.1967', '=', 'Overthrown by the coup of 21 April 1967', '为1967年4月21日政变所推翻', {}),
        ('R020486', 1967, 1967, '21.4.1967–13.12.1967', '=', 'A judge appointed by the military regime', '军政府任命之法官', {}),
        ('R020487', 1967, 1973, '13.12.1967–8.10.1973', '=', 'The junta\'s strongman; prime minister until 8 October 1973 (clipped to the span; president of the '
         'republic from 1 June 1973)', '军政府强人；任总理至1973年10月8日（按时段截取；1973年6月1日起任共和国总统）', {'name_zh': '格奥尔基奥斯·帕帕多普洛斯'})]:
    chk_id(rid, s, e, wiki, ws, xe, xz, **f)
dele('R017682', 'duplicate of R017681: Roufos\'s second term as head of the Provisional Government (July–October 1863), joined into one row (enwiki list; '
     'WorldStatesmen "Greece"; S279)')
for s, e, en, zh, wiki, ws in [
        (1865, 1865, 'Epameinondas Deligeorgis', '埃帕米农达斯·德利乔尔吉斯', '20.10.1865–3.11.1865; 13.11.1865–28.11.1865', '1.11.1865–15.11.1865; 25.11.1865–10.12.1865'),
        (1865, 1865, 'Dimitrios Voulgaris', '季米特里奥斯·武尔加里斯', '3.11.1865–6.11.1865', '15.11.1865–18.11.1865'),
        (1865, 1865, 'Alexandros Koumoundouros', '亚历山德罗斯·库蒙杜罗斯', '6.11.1865–13.11.1865', '18.11.1865–25.11.1865'),
        (1876, 1876, 'Epameinondas Deligeorgis', '埃帕米农达斯·德利乔尔吉斯', '26.11.1876–1.12.1876', '8.12.1876–13.12.1876'),
        (1877, 1877, 'Alexandros Koumoundouros', '亚历山德罗斯·库蒙杜罗斯', '19.5.1877–26.5.1877', '31.5.1877–7.6.1877'),
        (1878, 1878, 'Charilaos Trikoupis', '哈里拉奥斯·特里库皮斯', '21.10.1878–26.10.1878', '2.11.1878–7.11.1878'),
        (1886, 1886, 'Dimitrios Valvis', '季米特里奥斯·瓦尔维斯', '30.4.1886–9.5.1886', '12.5.1886–21.5.1886'),
        (1903, 1903, 'Georgios Theotokis', '约尔戈斯·西奥托基斯', '14.6.1903–28.6.1903', '27.6.1903–11.7.1903'),
        (1916, 1916, 'Nikolaos Kalogeropoulos', '尼古拉奥斯·卡洛耶罗普洛斯', '3.9.1916–27.9.1916', '16.9.1916–10.10.1916'),
        (1922, 1922, 'Nikolaos Stratos', '尼古拉奥斯·斯特拉托斯', '3.5.1922–9.5.1922', '16.5.1922–22.5.1922'),
        (1922, 1922, 'Nikolaos Triantafyllakos', '尼古拉奥斯·特里安塔菲拉科斯', '28.8.1922–16.9.1922', '10.9.1922–29.9.1922'),
        (1946, 1946, 'Panagiotis Poulitsas', '帕纳吉奥蒂斯·普利察斯', '4.4.1946–18.4.1946', '=')]:
    add(GK, HOG, PM_S, en, zh, s, e, wiki, ws, 'Short ministry; not a legacy row' if s < 1946 else 'A senior judge heading an interim government',
        '短命内阁；旧数据未列' if s < 1946 else '资深法官主持之过渡政府')
add(GK, HOG, PM_S, 'Konstantinos Kanaris', '康斯坦丁诺斯·卡纳里斯', 1854, 1854, '', '28.5.1854–29.8.1854', 'Acting for the absent Mavrokordatos (not on the enwiki '
    'list)', '代理不在任之马夫罗科扎托斯（英文维基列表未列）', acting=T)
add(GK, RIV, PM_S, 'Eleftherios Venizelos', '埃莱夫塞里奥斯·韦尼泽洛斯', 1916, 1917, '27.9.1916–14.6.1917', '28.9.1916–27.6.1917', 'Head of the Provisional '
    'Government of National Defence (a triumvirate with Danglis and Kountouriotis) in Crete and from 9 October 1916 at Thessaloniki, holding northern Greece '
    'and the islands against the royal government, recognised by the Allies from 19 December 1916; a rival government under a year, entered as a row',
    '国防临时政府首脑（与丹利斯、孔图里奥蒂斯组成三人执政），先在克里特，1916年10月9日起驻塞萨洛尼基，据北希腊与诸岛与王室政府对立，1916年12月19日起获协约国承认；'
    '不足一年之对立政府，记为一行')
add(GK, REG, RGT, 'Josef Ludwig von Armansperg', '约瑟夫·路德维希·冯·阿曼斯佩格', 1833, 1835, '', '18.2.1833–1.6.1835', 'Chairman of the Council of Regency (with '
    'Maurer, later Kobell, and Heideck) for the minor Otto; the enwiki list does not name the regents', '少年奥托之摄政会议主席（委员有毛雷尔，后为科贝尔，及海德克）；'
    '英文维基列表未列摄政')
add(GK, REG, RGT, 'Pavlos Kountouriotis', '帕夫洛斯·孔图里奥蒂斯', 1923, 1924, '', '20.12.1923–14.4.1924', 'Regent for the absent George II (to 25 March 1924, '
    'the end of the span); then provisional governor and president of the republic (P01090)', '代不在国内之乔治二世摄政（至1924年3月25日时段之终）；其后任临时国家执政'
    '与共和国总统（P01090）')
add(GK, EFF, 'title.leader_of_the_revolution', 'Nikolaos Plastiras', '尼科拉奥斯·普拉斯蒂拉斯', 1922, 1924, '', '24.9.1922–15.1.1924', 'Colonel; leader of the '
    'Revolutionary Committee that forced Constantine I to abdicate and governed through Krokidas and Gonatas until it handed power to the Fourth National '
    'Assembly', '上校；革命委员会领袖，迫使康斯坦丁一世退位，经克罗基达斯与戈纳塔斯执政，至将权力交予第四届国民议会', wsname='enwiki list of prime ministers (notes to Triantafyllakos and Gonatas)', cert=PR)
add(GK, REG, RGT, 'Georgios Kondylis', '格奥尔基奥斯·孔迪利斯', 1935, 1935, '10.10.1935–25.11.1935', '10.10.1935–22.11.1935', 'Declared himself regent in the '
    'coup that abolished the republic, until George II returned', '于废除共和之政变中自任摄政，至乔治二世返国')
add(GK, REG, RGT, 'Damaskinos', '达马斯基诺斯', 1944, 1946, '31.12.1944–27.9.1946', '30.12.1944–27.9.1946', 'Archbishop of Athens, regent after the Dekemvriana '
    'until the plebiscite returned the king', '雅典大主教，十二月事件后摄政，至公投使国王返国', alt_name_en='Archbishop Damaskinos', alt_name_zh='达马斯基诺斯大主教')
add(GK, REG, RGT, 'Georgios Zoitakis', '格奥尔基奥斯·佐伊塔基斯', 1967, 1972, '13.12.1967–21.3.1972', '=', 'Lieutenant-general appointed regent by the junta '
    'after the king\'s flight; not recognised by the king', '国王出走后军政府任命之摄政，中将；国王不予承认')
add(GK, REG, RGT, 'Georgios Papadopoulos', '格奥尔基奥斯·帕帕多普洛斯', 1972, 1973, '21.3.1972–31.5.1973', '21.3.1972–1.6.1973', 'The junta\'s strongman, '
    'regent as well as prime minister; not recognised by the king', '军政府强人，兼任摄政与总理；国王不予承认')

# --- the Second Hellenic Republic: 18 legacy rows
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R020186', 1924, 1924, '12.3.1924–24.7.1924', '=', 'His government proclaimed the republic (25 March 1924)', '其政府宣告共和（1924年3月25日）', {}),
        ('R020187', 1924, 1924, '24.7.1924–7.10.1924', '=', '', '', {'name_zh': '泰米斯托克利斯·索福利斯'}),
        ('R020188', 1924, 1925, '7.10.1924–26.6.1925', '=', 'Overthrown by Pangalos\'s coup', '为潘加洛斯政变所推翻', {}),
        ('R020189', 1924, 1926, '25.3.1924–15.3.1926', '14.4.1924–6.4.1926', 'Regent from 20 December 1923, provisional governor of the state from 14 April and '
         'president from 24 May 1924 (WorldStatesmen); resigned', '1923年12月20日起摄政，1924年4月14日起任临时国家执政，5月24日起任总统（WorldStatesmen）；辞职', {}),
        ('R020190', 1925, 1926, '26.6.1925–19.7.1926', '=', 'Lieutenant-general; dictator from January 1926', '中将；1926年1月起独裁', {}),
        ('R020191', 1926, 1926, '15.3.1926–22.8.1926', '6.4.1926–22.8.1926', 'Acting to 18 April 1926; overthrown by Kondylis', '至1926年4月18日为代理；为孔迪利斯所推翻', {}),
        ('R020192', 1926, 1926, '19.7.1926–23.8.1926', '19.7.1926–22.8.1926', 'Under Pangalos\'s dictatorship', '于潘加洛斯独裁下', {}),
        ('R020193', 1926, 1926, '26.8.1926–4.12.1926', '22.8.1926–4.12.1926', 'Overthrew Pangalos; acting from 22 August (WorldStatesmen), also acting president for '
         'two days', '推翻潘加洛斯；自8月22日起代理（WorldStatesmen），并代理总统两日', {'name_zh': '格奥尔基奥斯·孔迪利斯'}),
        ('R020194', 1926, 1928, '4.12.1926–4.7.1928', '=', 'The ecumenical government; three cabinets', '全民政府；三届内阁', {}),
        ('R020195', 1926, 1929, '24.8.1926–10.12.1929', '=', 'Second term; resigned', '第二任；辞职', {}),
        ('R020196', 1928, 1932, '4.7.1928–26.5.1932', '=', 'Three cabinets', '三届内阁', {}),
        ('R020197', 1929, 1935, '10.12.1929–10.10.1935', '=', 'Acting to 14 December 1929; deposed by Kondylis\'s coup', '至1929年12月14日为代理；为孔迪利斯政变所废', {}),
        ('R020198', 1932, 1932, '26.5.1932–5.6.1932', '=', '', '', {}),
        ('R020199', 1932, 1932, '5.6.1932–4.11.1932', '=', '', '', {}),
        ('R020200', 1932, 1933, '4.11.1932–16.1.1933', '=', '', '', {}),
        ('R020201', 1933, 1933, '16.1.1933–6.3.1933', '=', 'Lost the elections of 5 March 1933', '1933年3月5日大选失利', {}),
        ('R020202', 1933, 1933, '6.3.1933–10.3.1933', '=', 'Military emergency government during Plastiras\'s coup attempt', '普拉斯蒂拉斯政变未遂期间之军方紧急政府', {}),
        ('R020203', 1933, 1935, '10.3.1933–10.10.1935', '=', '', '', {})]:
    chk_id(rid, s, e, wiki, ws, xe, xz, **f)

# --- the Hellenic Republic from 1973: 34 legacy rows, 1 added
for rid, s, e, wiki, ws, xe, xz, f in [
        ('R023920', 1973, 1973, '1.6.1973–25.11.1973', '=', 'Provisional to 19 August 1973; also prime minister until 8 October 1973; overthrown by Ioannidis',
         '至1973年8月19日为临时；兼任总理至1973年10月8日；为约安尼季斯所推翻', {'name_zh': '格奥尔基奥斯·帕帕多普洛斯'}),
        ('R023921', 1973, 1974, '25.11.1973–18.12.1974', '25.11.1973–14.12.1974', 'Installed by Brigadier Ioannidis; remained in office pro tempore under Karamanlis '
         'after 24 July 1974', '由约安尼季斯准将扶立；1974年7月24日后于卡拉曼利斯政府下暂留任', {}),
        ('R023922', 1973, 1973, '8.10.1973–25.11.1973', '=', 'Attempted liberalisation; overthrown by Ioannidis', '尝试自由化；为约安尼季斯所推翻', {}),
        ('R023923', 1973, 1974, '25.11.1973–24.7.1974', '=', 'Appointed by Ioannidis', '由约安尼季斯任命', {}),
        ('R022202', 1974, 1975, '18.12.1974–19.7.1975', '18.12.1974–20.6.1975', 'Provisional president elected by parliament; Karamanlis acted for four days before '
         'him', '议会选出之临时总统；此前卡拉曼利斯代理四日', {}),
        ('R022203', 1974, 1980, '24.7.1974–10.5.1980', '=', 'From the government of national unity of 24 July 1974; three cabinets', '自1974年7月24日全国团结政府起；三届内阁', {}),
        ('R022204', 1975, 1980, '19.7.1975–10.5.1980', '20.6.1975–14.5.1980', '', '', {}),
        ('R022205', 1980, 1981, '10.5.1980–21.10.1981', '=', '', '', {}),
        ('R022206', 1980, 1985, '10.5.1980–10.3.1985', '15.5.1980–10.3.1985', 'Resigned; Alevras acted for 20 days (not entered)', '辞职；阿莱夫拉斯代理20日（未入列）', {}),
        ('R022207', 1981, 1989, '21.10.1981–2.7.1989', '=', '', '', {}),
        ('R022208', 1985, 1990, '30.3.1985–5.5.1990', '30.3.1985–4.5.1990', '', '', {}),
        ('R022209', 1989, 1989, '2.7.1989–12.10.1989', '=', 'Coalition with Synaspismos', '与左翼联盟联合', {}),
        ('R022210', 1989, 1989, '12.10.1989–23.11.1989', '=', 'Caretaker government', '看守政府', {}),
        ('R022211', 1989, 1990, '23.11.1989–11.4.1990', '=', 'National unity government', '全国团结政府', {}),
        ('R022212', 1990, 1993, '11.4.1990–13.10.1993', '=', '', '', {}),
        ('R022213', 1990, 1995, '5.5.1990–10.3.1995', '4.5.1990–10.3.1995', '', '', {}),
        ('R022214', 1993, 1996, '13.10.1993–22.1.1996', '13.10.1993–21.1.1996', 'Resigned through ill health', '因病辞职', {}),
        ('R022215', 1995, 2005, '10.3.1995–12.3.2005', '=', '', '', {}),
        ('R022216', 1996, 2004, '22.1.1996–10.3.2004', '21.1.1996–10.3.2004', '', '', {}),
        ('R022217', 2004, 2009, '10.3.2004–6.10.2009', '=', '', '', {}),
        ('R022218', 2005, 2015, '12.3.2005–13.3.2015', '=', '', '', {}),
        ('R022219', 2009, 2011, '6.10.2009–11.11.2011', '7.10.2009–11.11.2011', '', '', {}),
        ('R022220', 2011, 2012, '11.11.2011–16.5.2012', '11.11.2011–17.5.2012', 'National unity government', '全国团结政府', {}),
        ('R022221', 2012, 2012, '16.5.2012–20.6.2012', '17.5.2012–20.6.2012', 'Caretaker government', '看守政府', {}),
        ('R022222', 2012, 2015, '20.6.2012–26.1.2015', '=', '', '', {}),
        ('R022223', 2015, 2015, '26.1.2015–27.8.2015', '=', '', '', {}),
        ('R022224', 2015, 2015, '27.8.2015–21.9.2015', '=', 'Caretaker government', '看守政府', {}),
        ('R022225', 2015, 2019, '21.9.2015–8.7.2019', '=', '', '', {}),
        ('R022226', 2015, 2020, '13.3.2015–13.3.2020', '=', '', '', {}),
        ('R022227', 2019, 2023, '8.7.2019–24.5.2023', '8.7.2019–25.5.2023', '', '', {}),
        ('R022228', 2020, 2025, '13.3.2020–13.3.2025', '=', '', '', {}),
        ('R022229', 2023, 2023, '25.5.2023–26.6.2023', '=', 'Caretaker government', '看守政府', {}),
        ('R022230', 2023, '', '26.6.2023–present', '=', '', '', {}),
        ('R022231', 2025, '', '13.3.2025–present', '=', '', '', {})]:
    chk_id(rid, s, e, wiki, ws, xe, xz, **f)
add(G3, EFF, 'title.commander_of_the_military_police', 'Dimitrios Ioannidis', '季米特里奥斯·约安尼季斯', 1973, 1974, '', '25.11.1973–24.7.1974',
    'Brigadier; overthrew Papadopoulos and held real power behind Gizikis and Androutsopoulos until the junta fell after the coup in Cyprus (the enwiki '
    'lists call Androutsopoulos appointed by the junta strongman Ioannidis and Gizikis installed by him; not a head of state or government on either list)',
    '准将；推翻帕帕多普洛斯，于吉齐基斯与安德鲁措普洛斯之后掌实权，至塞浦路斯政变后军政府倒台（英文维基列表称安德鲁措普洛斯由军政府强人约安尼季斯任命、吉齐基斯由其扶立；'
    '两表均未列为国家或政府首脑）', wsname='enwiki list of prime ministers (notes)', cert=PR)

# --- the State of Malta: 5 legacy rows
for rid, s, e, wiki, ws, xe, xz in [
        ('R021795', 1964, 1971, '21.9.1964–22.6.1971', '=', '', ''),
        ('R021796', 1964, 1971, '5.3.1962–21.6.1971', '3.3.1962–21.6.1971', 'Prime minister from the self-governing constitution of 1962 (clipped to the span)',
         '自1962年自治宪法起任总理（按时段截取）'),
        ('R021797', 1964, 1974, '21.9.1964–13.12.1974', '=', 'Styled Queen of Malta from 18 January 1965 (WorldStatesmen)', '1965年1月18日起称马耳他女王（WorldStatesmen）'),
        ('R021798', 1971, 1974, '22.6.1971–13.12.1974', '=', 'Acting until early July 1971', '至1971年7月初为代理'),
        ('R021799', 1971, 1974, '21.6.1971–22.12.1984', '=', 'Continued as prime minister of the republic (P01248); clipped to the span', '续任共和国总理（P01248）；按时段截取')]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SM)

# --- the Republic of Malta: 19 legacy rows, 2 acting presidents added
for rid, s, e, wiki, ws, xe, xz in [
        ('R022241', 1974, 1976, '13.12.1974–27.12.1976', '13.12.1974–25.12.1976', 'Cremona acted for two days before Buttigieg (not entered)', '布蒂杰就任前克雷莫纳'
         '代理两日（未入列）'),
        ('R022242', 1974, 1984, '21.6.1971–22.12.1984', '=', 'Prime minister since 1971 (P01199); clipped to the span', '1971年起任总理（P01199）；按时段截取'),
        ('R022243', 1976, 1981, '27.12.1976–27.12.1981', '=', '', ''),
        ('R022244', 1982, 1987, '15.2.1982–15.2.1987', '16.2.1982–15.2.1987', '', ''),
        ('R022245', 1984, 1987, '22.12.1984–12.5.1987', '=', '', ''),
        ('R022246', 1987, 1996, '12.5.1987–28.10.1996', '=', '', ''),
        ('R022247', 1989, 1994, '4.4.1989–4.4.1994', '=', '', ''),
        ('R022248', 1994, 1999, '4.4.1994–4.4.1999', '=', '', ''),
        ('R022249', 1996, 1998, '28.10.1996–6.9.1998', '=', '', ''),
        ('R022250', 1998, 2004, '6.9.1998–23.3.2004', '=', '', ''),
        ('R022251', 1999, 2004, '4.4.1999–4.4.2004', '=', '', ''),
        ('R022252', 2004, 2009, '4.4.2004–4.4.2009', '=', '', ''),
        ('R022253', 2004, 2013, '23.3.2004–11.3.2013', '=', '', ''),
        ('R022254', 2009, 2014, '4.4.2009–4.4.2014', '=', '', ''),
        ('R022255', 2013, 2020, '11.3.2013–12.1.2020', '11.3.2013–13.1.2020', '', ''),
        ('R022256', 2014, 2019, '4.4.2014–4.4.2019', '=', '', ''),
        ('R022257', 2019, 2024, '4.4.2019–4.4.2024', '=', '', ''),
        ('R022258', 2020, '', '12.1.2020–present', '13.1.2020–present', 'The enwiki list counts his third cabinet from the election of 2026', '英文维基列表自2026年'
         '选举起计其第三届内阁'),
        ('R022259', 2024, '', '4.4.2024–present', '=', '', '')]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SM)
add(MR, HOS, PRES, 'Albert Hyzler', '阿尔伯特·海兹勒', 1981, 1982, '27.12.1981–15.2.1982', '27.12.1981–16.2.1982', 'Acting president (50 days)', '代理总统（50日）',
    src=SM, acting=T)
add(MR, HOS, PRES, 'Paul Xuereb', '保罗·祖埃雷布', 1987, 1989, '15.2.1987–4.4.1989', '=', 'Acting president (two years)', '代理总统（两年）', src=SM, acting=T)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
ALL = (G1, GK, G2, G3, MS, MR)
SRC = {G1: SG, GK: SG, G2: SG, G3: SG, MS: SM, MR: SM}
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])
SPS = {pid_: [(int(s['start']), int(s['end']) if s['end'] else '') for s in d.spans(pid_)] for pid_ in ALL}

# government types (Ph2 a: each change at a phase start)
for pid_, s, e, val, nen, nzh in [
        (G1, 1822, 1828, 'gov.rep.directorial', 'A collegial Executive of five with a president, beside an elected Legislative Body (constitutions of Epidaurus 1822 and '
         'Astros 1823); the Government Commission of 1826–1827', '五人合议制行政院设主席，另有民选立法院（1822年埃皮达鲁斯与1823年阿斯特罗斯宪法）；1826—1827年为政府委员会'),
        (G1, 1828, 1831, 'gov.auth', 'Kapodistrias governed with the appointed Panhellenion and suspended the Troezen constitution (1828)', '卡波季斯蒂亚斯与任命之泛希腊'
         '委员会共治，中止特罗曾宪法（1828年）'),
        (G1, 1831, 1832, 'gov.provisional', 'The Administrative Committees after Kapodistrias\'s death, with a rival committee at Argos', '卡波季斯蒂亚斯死后之行政委员会，'
         '阿尔戈斯另有对立委员会'),
        (GK, 1832, 1843, 'gov.mon.absolute', 'The Bavarian regency and Otto\'s personal rule without a constitution', '巴伐利亚摄政团与奥托无宪法之亲政'),
        (GK, 1843, 1922, 'gov.mon.constitutional', 'The constitutions of 1844, 1864 and 1911: king and parliament, a parliamentary majority required from 1875; the '
         'provisional government of 1862–1863 lasted under a year', '1844、1864与1911年宪法：国王与议会，1875年起须有议会多数；1862—1863年临时政府不足一年'),
        (GK, 1922, 1924, 'gov.military', 'The Revolutionary Committee of the army (Plastiras and Gonatas) until it handed power to the Fourth National Assembly '
         '(January 1924)', '军队革命委员会（普拉斯蒂拉斯与戈纳塔斯）执政，至将权力交予第四届国民议会（1924年1月）'),
        (GK, 1935, 1941, 'gov.personalist', 'Kondylis\'s regency and, after a parliamentary interval under a year, Metaxas\'s regime of 4 August 1936 under the king',
         '孔迪利斯摄政，经不足一年之议会期后，为国王下梅塔克萨斯之1936年8月4日政权'),
        (GK, 1944, 1967, 'gov.mon.constitutional', 'King and parliament under the constitution of 1911 restored, then that of 1952, with the regency of 1944–1946',
         '恢复之1911年宪法及其后1952年宪法下之国王与议会，1944—1946年有摄政'),
        (GK, 1967, 1973, 'gov.military', 'The junta of the colonels under Papadopoulos, with regents after the king\'s flight', '帕帕多普洛斯领导之上校军政府，国王出走后'
         '设摄政'),
        (G2, 1924, 1925, 'gov.rep.parliamentary', 'A president elected by parliament and governments responsible to it', '议会选举总统，政府对议会负责'),
        (G2, 1925, 1926, 'gov.military', 'Pangalos\'s rule after the coup of June 1925, as dictator from January 1926', '1925年6月政变后潘加洛斯之统治，1926年1月起为独裁'),
        (G2, 1926, 1935, 'gov.rep.parliamentary', 'The constitution of 1927: a parliamentary republic with a senate', '1927年宪法：设参议院之议会共和国'),
        (G3, 1973, 1974, 'gov.military', 'The junta\'s presidential republic, under Ioannidis\'s hard-liners from November 1973', '军政府之总统制共和国，1973年11月起受'
         '约安尼季斯强硬派控制'),
        (G3, 1974, '', 'gov.rep.parliamentary', 'Civilian government from 24 July 1974; the constitution of 1975 (revised 1986, 2001, 2008, 2019)', '1974年7月24日起之'
         '文官政府；1975年宪法（1986、2001、2008、2019年修订）'),
        (MS, 1964, 1974, 'gov.mon.realm', 'A Commonwealth realm with a governor-general and a parliamentary government', '设总督与议会制政府之英联邦王国'),
        (MR, 1974, '', 'gov.rep.parliamentary', 'A president elected by the House of Representatives and a government responsible to it', '众议院选举总统，政府对其负责')]:
    A(pid_, 'government_type', val, '', s, e, nen, nzh)
for pid_ in (G1, GK, G2, G3):
    for a_, b_ in SPS[pid_]:
        A(pid_, 'religion', 'rel.eastern_orthodoxy', 'official', a_, b_, 'Eastern Orthodox Christianity, the "prevailing religion" of every Greek constitution; the '
          'Church of Greece autocephalous from 1833 (recognised 1850)', '东正教，历部希腊宪法所定之“主导宗教”；希腊教会1833年起自主（1850年获承认）')
        A(pid_, 'language', 'lang.greek', 'official', a_, b_, 'Modern Greek: the purist Katharevousa in law and administration until 1976, Demotic thereafter',
          '现代希腊语：1976年前法律与行政用纯正语，其后用通俗语')
A(G1, 'ethnic_group', 'eth.greek', 'predominant', 1822, 1832, 'Greeks, with Arvanites and the Muslims who left the Peloponnese', '希腊人，兼有阿尔瓦尼特人及迁离伯罗奔尼撒之穆斯林', cert=PR)
for a_, b_ in SPS[GK]:
    A(GK, 'ethnic_group', 'eth.greek', 'predominant', a_, b_, 'Greeks; Muslims, Slav-speakers and Jews in the provinces of 1881 and 1913, reduced by the exchange of '
      'populations (1923)', '希腊人；1881与1913年所得诸省有穆斯林、斯拉夫语族与犹太人，经人口交换（1923年）而减少', cert=PR)
A(GK, 'ethnic_group', 'eth.german', 'ruling', 1832, 1862, 'The Bavarian Wittelsbach: Otto, son of Ludwig I of Bavaria', '巴伐利亚维特尔斯巴赫家族：巴伐利亚国王路德维希一世之子奥托')
A(GK, 'ethnic_group', 'eth.dane', 'ruling', 1862, 1924, 'The Glücksburg house: George I, a Danish prince, and his descendants (from 1863; the interregnum of 1862–1863 included)',
  '格吕克斯堡家族：丹麦王子乔治一世及其后裔（自1863年；含1862—1863年空位期）')
A(GK, 'ethnic_group', 'eth.dane', 'ruling', 1935, 1941, 'The Glücksburg house (George II)', '格吕克斯堡家族（乔治二世）')
A(GK, 'ethnic_group', 'eth.dane', 'ruling', 1944, 1973, 'The Glücksburg house (George II, Paul, Constantine II)', '格吕克斯堡家族（乔治二世、保罗、康斯坦丁二世）')
for pid_ in (G2, G3):
    a_, b_ = SPS[pid_][0]
    A(pid_, 'ethnic_group', 'eth.greek', 'predominant', a_, b_, 'Greeks, with the Muslim minority of Western Thrace' + ('' if pid_ == G2 else '; immigrants from Albania '
      'and elsewhere from the 1990s'), '希腊人，兼有西色雷斯之穆斯林少数' + ('' if pid_ == G2 else '；1990年代起有来自阿尔巴尼亚等地之移民'), cert=PR)
for pid_ in (MS, MR):
    a_, b_ = SPS[pid_][0]
    A(pid_, 'religion', 'rel.catholicism', 'official', a_, b_, 'Catholic Christianity, the religion of Malta (constitution, art. 2)', '天主教，马耳他之宗教（宪法第2条）')
    A(pid_, 'language', 'lang.maltese', 'official', a_, b_, 'Maltese, the national language, official with English', '马耳他语，国语，与英语同为官方语言')
    A(pid_, 'language', 'lang.english', 'official', a_, b_, 'English, official with Maltese', '英语，与马耳他语同为官方语言', primary=F)
    A(pid_, 'ethnic_group', 'eth.maltese', 'predominant', a_, b_, 'Maltese' + ('' if pid_ == MS else '; foreign residents about a quarter of the population by the 2020s'),
      '马耳他人' + ('' if pid_ == MS else '；至2020年代外籍居民约占人口四分之一'), cert=PR)
for pid_, s, e, pl, nen, nzh, cert in [
        (G1, 1822, 1832, 'place.nafplio', 'Nafplio (WorldStatesmen: 1822 – 13 December 1834); the assemblies met at Epidaurus, Astros, Argos and Troezen and '
         'Kapodistrias first sat at Aegina (1828–1829)', '纳夫普利翁（WorldStatesmen：1822年—1834年12月13日）；议会先后于埃皮达鲁斯、阿斯特罗斯、阿尔戈斯与特罗曾集会，'
         '卡波季斯蒂亚斯初驻埃伊纳（1828—1829年）', PR),
        (GK, 1832, 1834, 'place.nafplio', 'Nafplio, until 13 December 1834 (WorldStatesmen)', '纳夫普利翁，至1834年12月13日（WorldStatesmen）', C),
        (GK, 1834, 1924, 'place.athens', 'Athens, from 13 December 1834', '雅典，自1834年12月13日', C),
        (GK, 1935, 1941, 'place.athens', 'Athens', '雅典', C), (GK, 1944, 1973, 'place.athens', 'Athens', '雅典', C),
        (G2, 1924, 1935, 'place.athens', 'Athens', '雅典', C), (G3, 1973, '', 'place.athens', 'Athens', '雅典', C),
        (MS, 1964, 1974, 'place.valletta', 'Valletta', '瓦莱塔', C), (MR, 1974, '', 'place.valletta', 'Valletta', '瓦莱塔', C)]:
    A(pid_, 'capital', pl, 'seat', s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (G1, 'official', 'Hellenic State', '希腊国', 1827, 1832, 'Ellinikí Politeía, preferred from 15 April 1827 (WorldStatesmen)', '希腊国，1827年4月15日起通行（WorldStatesmen）'),
        (GK, 'historiographic', 'Regime of the Colonels', '上校政权', 1967, 1973, 'The Greek junta (Dictatorship of the Colonels)', '希腊军政府（上校独裁）'),
        (G2, 'official', 'Hellenic Republic', '希腊共和国', 1924, 1935, 'Ellinikí Dimokratía from 24 May 1924; the Hellenic State from 14 March 1924 (WorldStatesmen)',
         '1924年5月24日起称希腊共和国；1924年3月14日起称希腊国（WorldStatesmen）'),
        (G3, 'official', 'Hellenic Republic', '希腊共和国', 1973, '', 'Ellinikí Dimokratía', '希腊共和国'),
        (G3, 'historiographic', 'Regime of the Colonels', '上校政权', 1973, 1974, 'The junta\'s republic before the Metapolitefsi', '政权变革前之军政府共和国'),
        (MS, 'official', 'Malta', '马耳他', 1964, 1974, 'The name in the independence constitution of 1964; "State of Malta" in historiography', '1964年独立宪法所用国名；'
         '史学称“马耳他国”')]:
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
def DA(a, ay, en, zh, src=W):
    return (a, ay, 'derived', src, PR, en, zh)
def EP_(p, py, en, zh, cert=DI, src=W):
    return (p, py, 'estimate', src, cert, en, zh)
def PP(p, py, en, zh, src=W, m='published', cert=C):
    return (p, py, m, src, cert, en, zh)
def MM(a, p):
    return M(a[0], a[1], a[2], a[3], a[4], a[5], a[6], p[0], p[1], p[2], p[3], p[4], p[5], p[6])
FHR, LG2, LM2 = 'First Hellenic Republic', ';'.join((W, LG)), ';'.join((W, LM))
GR = ('enwiki "Greece": 131,957 km², with the Dodecanese (1947)', '英文维基“希腊”：131,957平方公里，含多德卡尼斯群岛（1947年）')
MT = ('enwiki "Malta": 316 km²', '英文维基“马耳他”：316平方公里')
SER = lambda v, y: (f'enwiki series: {v} (average population, {y})', f'英文维基序列：{v}（年均人口，{y}年）')
def GS(p, y, txt):
    e_, z_ = SER(txt, y)
    return PP(p, y, e_, z_, src=LG2)
def MSR(p, y, txt):
    return PP(p, y, f'enwiki series: {txt} ({y})', f'英文维基序列：{txt}（{y}年）', src=LM2)
MEAS = {
  G1: [MM(GA(41.41, 1828, FHR, '1828–1829', 'the territory of 1828 with the islands', '1828年领土含诸岛'),
          PP(0.7534, 1828, 'WorldStatesmen: 753,400 (1828)', 'WorldStatesmen：753,400人（1828年）', src=WG, m='census')),
       MM(GA(45.13, 1830, FHR, '1830–1833', 'the frontier of the London Protocol', '伦敦议定书之边界'),
          PP(0.7534, 1828, 'WorldStatesmen: 753,400 (1828), the count of Kapodistrias\'s administration', 'WorldStatesmen：753,400人（1828年），卡波季斯蒂亚斯政府之统计', src=WG, m='census')),
       MM(GA(45.13, 1832, FHR, '1830–1833', 'the same layer', '同一图层'),
          EP_(0.75, 1832, 'about the 753,000 of the enwiki series for 1833', '约同英文维基序列1833年之753,000人', src=LG2, cert=PR))],
  GK: [MM(GA(45.13, 1833, FHR, '1830–1833', 'Cliopatria keeps the name of the First Republic for the kingdom', 'Cliopatria沿用第一共和国之名绘王国'), GS(0.899, 1843, '899,000')),
       MM(GA(45.55, 1860, FHR, '1859–1863'), GS(1.286, 1862, '1,286,000')),
       MM(GA(64.33, 1890, FHR, '1885–1907', 'with the Ionian Islands (1864) and Thessaly and Arta (1881)', '含伊奥尼亚群岛（1864年）与色萨利、阿尔塔（1881年）'),
          GS(2.236, 1897, '2,236,000')),
       MM(GA(69.83, 1910, FHR, '1908–1911'), GS(2.761, 1912, '2,761,000')),
       MM(DA(122.2, 1920, 'Cliopatria "First Hellenic Republic" 1913–1915 (113.6) with Western Thrace (about 8.6, 1920); Eastern Thrace and the Smyrna zone (1919–1922) '
             'not counted, a wartime gain undone by the war\'s outcome (§7b D4 a)', 'Cliopatria“First Hellenic Republic”1913—1915年（113.6）加西色雷斯（约8.6，1920年）；'
             '东色雷斯与士麦那区（1919—1922年）不计，属战争结果所撤销之战时所得（§7b D4 a）', src=';'.join((CLIO, W))), GS(5.09, 1922, '5,090,000')),
       MM(GA(121.19, 1924, FHR, '1924–1931', 'after the Treaty of Lausanne', '《洛桑条约》之后'), GS(5.21, 1924, '5,210,000')),
       MM(GA(118.45, 1938, FHR, '1936–1939'), GS(7.37, 1941, '7,370,000')),
       MM(PA(131.96, 1948, GR[0], GR[1], src=LG2), GS(7.48, 1949, '7,480,000')),
       MM(PA(131.96, 1960, GR[0], GR[1], src=LG2), GS(8.652, 1967, '8,651,739')),
       MM(PA(131.96, 1970, GR[0], GR[1], src=LG2), GS(8.92, 1973, '8,920,359'))],
  G2: [MM(GA(121.19, 1925, FHR, '1924–1931'), GS(5.958, 1925, '5,958,000')),
       MM(GA(121.19, 1926, FHR, '1924–1931', 'the same layer', '同一图层'), GS(6.042, 1926, '6,042,000')),
       MM(GA(121.19, 1928, FHR, '1924–1931', 'the same layer; 119.5 in 1932–1935', '同一图层；1932—1935年为119.5'), GS(6.837, 1935, '6,837,000'))],
  G3: [MM(PA(131.96, 1974, GR[0], GR[1], src=LG2), GS(8.938, 1974, '8,937,982')),
       MM(PA(131.96, 1980, GR[0], GR[1], src=LG2), GS(9.701, 1981, '9,700,893')),
       MM(PA(131.96, 2000, GR[0], GR[1], src=LG2), GS(11.119, 2010, '11,119,102')),
       MM(PA(131.96, 2020, GR[0], GR[1], src=LG2), GS(11.123, 2011, '11,123,392, the peak; 10.37 million in 2025'))],
  MS: [MM(PA(0.316, 1970, MT[0], MT[1], src=LM2), MSR(0.3219, 1964, '321,900'))],
  MR: [MM(PA(0.316, 1980, MT[0], MT[1], src=LM2), MSR(0.3433, 1987, '343,334')),
       MM(PA(0.316, 2000, MT[0], MT[1], src=LM2), MSR(0.3999, 2004, '399,867')),
       MM(PA(0.316, 2020, MT[0], MT[1], src=LM2), MSR(0.5883, 2025, '588,254 (the census of 2025)'))]}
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
    # the First Hellenic Republic
    ('Greek War of Independence', '希腊独立战争', 'evt.war', 1821, 1829, [(G1, 'party', '')],
     'The rising against Ottoman rule (from March 1821) in the Peloponnese, continental Greece and the islands, with the Egyptian intervention (1825) and the '
     'powers\' intervention after Navarino, until the Treaty of Adrianople (1829).', '反抗奥斯曼统治之起义（1821年3月起），遍及伯罗奔尼撒、大陆希腊与诸岛，历埃及干预'
     '（1825年）及纳瓦里诺海战后之列强干预，至《阿德里安堡条约》（1829年）。', dict(wikidata='Q182062', source=SG)),
    ('First National Assembly at Epidaurus', '埃皮达鲁斯第一次国民议会', 'evt.congress', 1821, 1822, [(G1, 'party', ST_)],
     'The assembly of the insurgent regions (20 December 1821 – 16 January 1822, Old Style) adopted the provisional constitution and declared independence (15 '
     'January 1822), replacing the regional senates with a central government.', '起义诸地区之议会（旧历1821年12月20日—1822年1月16日）通过临时宪法并宣布独立（1822年'
     '1月15日），以中央政府取代诸地区元老院。', dict(wikidata='Q2867093', source=SG)),
    ('Third National Assembly at Troezen', '特罗曾第三次国民议会', 'evt.congress', 1827, 1827, [(G1, 'party', '')],
     'The assembly elected Ioannis Kapodistrias governor for seven years and adopted the Political Constitution of Greece (May 1827).', '议会选举约阿尼斯·卡波季斯蒂亚斯'
     '为七年任期之执政官，并通过《希腊政治宪法》（1827年5月）。', dict(wikidata='Q3540065', source=SG)),
    ('Battle of Navarino', '纳瓦里诺海战', 'evt.battle', 1827, 1827, [(G1, 'affected', '')],
     'The British, French and Russian fleets destroyed the Ottoman–Egyptian fleet in the bay of Navarino (20 October 1827), saving the Greek revolution.',
     '英法俄舰队于纳瓦里诺湾歼灭奥斯曼—埃及舰队（1827年10月20日），挽救希腊革命。', dict(wikidata='Q238440', source=SG)),
    ('Arrival of Ioannis Kapodistrias', '约阿尼斯·卡波季斯蒂亚斯抵希', 'evt.succession', 1828, 1828, [(G1, 'party', PH_)],
     'The governor landed at Nafplio and took office at Aegina (January 1828, New Style 24 January); he suspended the constitution and set up the Panhellenion.',
     '执政官于纳夫普利翁登陆，在埃伊纳就任（1828年1月，新历24日）；中止宪法并设泛希腊委员会。', dict(source=SG)),
    ('London Protocol (1830)', '1830年伦敦议定书', 'evt.treaty', 1830, 1830, [(G1, 'party', '')],
     'Britain, France and Russia recognised Greece as an independent state under their guarantee (3 February 1830), with a northern frontier later moved to '
     'the Arta–Volos line.', '英法俄承认希腊为受其保证之独立国家（1830年2月3日），北界后移至阿尔塔—沃洛斯一线。', dict(wikidata='Q839396', source=SG)),
    ('Assassination of Ioannis Kapodistrias', '约阿尼斯·卡波季斯蒂亚斯遇刺', 'evt.assassination', 1831, 1831, [(G1, 'party', PH_)],
     'Konstantinos and Georgios Mavromichalis killed the governor at the church door in Nafplio (27 September 1831, Old Style; 9 October New Style).',
     '康斯坦丁诺斯与格奥尔基奥斯·马夫罗米哈利斯于纳夫普利翁教堂门前刺杀执政官（旧历1831年9月27日；新历10月9日）。', dict(source=SG)),
    ('London Conference of 1832', '1832年伦敦会议', 'evt.treaty', 1832, 1832, [(G1, 'affected', EN_), (GK, 'party', ST_)],
     'The Treaty of London (7 May 1832) made Greece a kingdom under the guarantee of the three powers and chose Otto of Bavaria as king.', '《伦敦条约》（1832年5月7日）'
     '使希腊成为三国保证下之王国，并选定巴伐利亚之奥托为国王。', dict(wikidata='Q625717', source=SG)),
    # the Kingdom of Greece
    ('3 September 1843 Revolution', '1843年9月3日革命', 'evt.coup', 1843, 1843, [(GK, 'party', PH_)],
     'The Athens garrison under Kallergis and Makriyannis surrounded the palace and forced Otto to grant a constitution (3 September 1843, Old Style).',
     '卡莱尔吉斯与马克里扬尼斯率雅典驻军包围王宫，迫使奥托颁布宪法（旧历1843年9月3日）。', dict(wikidata='Q2584397', source=SG)),
    ('Greek Constitution of 1844', '1844年希腊宪法', 'evt.constitution', 1844, 1844, [(GK, 'party', '')],
     'The constitution drafted by the National Assembly made Greece a constitutional monarchy with a chamber and an appointed senate (March 1844).',
     '国民议会起草之宪法使希腊成为君主立宪国，设众议院与任命之参议院（1844年3月）。', dict(wikidata='Q5601763', source=SG)),
    ('Expulsion of Otto of Greece', '驱逐希腊国王奥托', 'evt.revolt', 1862, 1862, [(GK, 'party', PH_)],
     'A rising in Athens deposed Otto while he toured the Peloponnese (23 October 1862, Old Style); a provisional government held power until George I arrived.',
     '奥托巡视伯罗奔尼撒期间雅典起事将其废黜（旧历1862年10月23日）；临时政府执政至乔治一世抵达。', dict(wikidata='Q16674517', source=SG)),
    ('Greek Constitution of 1864', '1864年希腊宪法', 'evt.constitution', 1864, 1864, [(GK, 'party', '')],
     'The "crowned democracy": a single chamber elected by universal male suffrage and popular sovereignty (November 1864).', '“加冕之民主”：成年男子普选之一院制议会与'
     '人民主权（1864年11月）。', dict(wikidata='Q2995220', source=SG)),
    ('Union of the Ionian Islands with Greece', '伊奥尼亚群岛并入希腊', 'evt.annexation', 1864, 1864, [(GK, 'party', '')],
     'Britain ceded the United States of the Ionian Islands (X1025) to Greece by the Treaty of London (1864) as a gift to the new king; the union took effect on '
     '1 June 1864 (WorldStatesmen).', '英国依《伦敦条约》（1864年）将伊奥尼亚群岛合众国（X1025）割让希腊，作为对新王之礼；1864年6月1日合并生效（WorldStatesmen）。',
     dict(source=SG)),
    ('Annexation of Thessaly', '色萨利并入希腊', 'evt.annexation', 1881, 1881, [(GK, 'party', '')],
     'The Convention of Constantinople gave Greece Thessaly and the district of Arta (incorporated 2 July 1881, WorldStatesmen).', '《君士坦丁堡协约》将色萨利与阿尔塔'
     '地区交予希腊（1881年7月2日并入，WorldStatesmen）。', dict(source=SG)),
    ('Greek state bankruptcy of 1893', '1893年希腊国家破产', 'evt.economic_crisis', 1893, 1893, [(GK, 'party', '')],
     'Trikoupis declared that the state could not service its foreign debt ("Unfortunately, we are bankrupt"), after the currant crisis and the railway loans.',
     '葡萄干危机与铁路贷款之后，特里库皮斯宣布国家无力偿还外债。', dict(source=SG)),
    ('Greco-Turkish War (1897)', '1897年希土战争', 'evt.war', 1897, 1897, [(GK, 'party', PH_)],
     'The Thirty Days\' War over Crete: the Ottoman army defeated Greece in Thessaly; the peace imposed an indemnity and the International Financial Commission '
     'over Greek revenues (1898).', '因克里特而起之“三十日战争”：奥斯曼军于色萨利击败希腊；和约课以赔款，并设国际财政委员会监管希腊岁入（1898年）。',
     dict(wikidata='Q657055', source=SG)),
    ('Goudi coup', '古迪政变', 'evt.coup', 1909, 1909, [(GK, 'party', '')],
     'The Military League of junior officers assembled at Goudi (15 August 1909, Old Style) and forced reforms on the king and parliament; it called Venizelos '
     'from Crete (1910).', '下级军官之军人同盟集结于古迪（旧历1909年8月15日），迫使国王与议会改革，并自克里特召来韦尼泽洛斯（1910年）。', dict(wikidata='Q760023', source=SG)),
    ('Greek Constitution of 1911', '1911年希腊宪法', 'evt.constitution', 1911, 1911, [(GK, 'party', '')],
     'Venizelos\'s revision of the constitution of 1864: an independent judiciary, free compulsory education and protection of property.', '韦尼泽洛斯对1864年宪法之修订：'
     '司法独立、免费义务教育与财产保护。', dict(wikidata='Q5601761', source=SG)),
    ('Balkan Wars', '巴尔干战争', 'evt.war', 1912, 1913, [(GK, 'party', PH_)],
     'Greece, Serbia, Bulgaria and Montenegro took Macedonia and Thrace from the Ottomans (1912–1913); Greece then fought Bulgaria (1913) and won Thessaloniki, '
     'southern Macedonia, Epirus, Crete and the Aegean islands.', '希腊、塞尔维亚、保加利亚与黑山自奥斯曼夺取马其顿与色雷斯（1912—1913年）；希腊随后对保加利亚作战'
     '（1913年），得塞萨洛尼基、南马其顿、伊庇鲁斯、克里特与爱琴诸岛。', dict(wikidata='Q165725', source=SG)),
    ('Assassination of George I of Greece', '希腊国王乔治一世遇刺', 'evt.assassination', 1913, 1913, [(GK, 'party', '')],
     'The king was shot at Thessaloniki (18 March 1913); Constantine I succeeded.', '国王于塞萨洛尼基遇刺（1913年3月18日）；康斯坦丁一世继位。',
     dict(wikidata='Q124079910', source=SG)),
    ('Treaty of Bucharest (1913)', '1913年布加勒斯特条约', 'evt.treaty', 1913, 1913, [(GK, 'party', '')],
     'The peace after the Second Balkan War (10 August 1913) confirmed Greece in southern Macedonia with Kavala (incorporated 10 August 1913, WorldStatesmen).',
     '第二次巴尔干战争之和约（1913年8月10日）确认希腊据有南马其顿与卡瓦拉（1913年8月10日并入，WorldStatesmen）。', dict(wikidata='Q500067', source=SG)),
    ('National Schism', '民族分裂', 'evt.revolt', 1915, 1917, [(GK, 'party', '')],
     'The conflict between Constantine I and Venizelos over the war: Venizelos\'s Provisional Government of National Defence held northern Greece and the islands '
     'from Thessaloniki (1916–1917) until the Allies forced the king out (June 1917).', '康斯坦丁一世与韦尼泽洛斯就参战之冲突：韦尼泽洛斯之国防临时政府自塞萨洛尼基据有'
     '北希腊与诸岛（1916—1917年），至协约国迫使国王离位（1917年6月）。', dict(wikidata='Q1346487', source=SG)),
    ('Greece during World War I', '第一次世界大战中之希腊', 'evt.war', 1917, 1918, [(GK, 'party', '')],
     'Greece joined the Entente (June 1917) and fought on the Macedonian front, at Skra (1918) and in the breakthrough of September 1918.', '希腊加入协约国（1917年6月），'
     '于马其顿战线、斯克拉（1918年）及1918年9月突破作战。', dict(wikidata='Q910261', source=SG)),
    ('Treaty of Sèvres', '色佛尔条约', 'evt.treaty', 1920, 1920, [(GK, 'party', '')],
     'The peace with the Ottoman Empire (10 August 1920) gave Greece Eastern Thrace and the administration of Smyrna; the Turkish national movement rejected it.',
     '与奥斯曼帝国之和约（1920年8月10日）予希腊东色雷斯及士麦那之管理权；土耳其民族运动拒之。', dict(wikidata='Q182515', source=SG)),
    ('11 September 1922 Revolution', '1922年9月11日革命', 'evt.coup', 1922, 1922, [(GK, 'party', PH_)],
     'After the Asia Minor disaster the army under Plastiras and Gonatas rose (11 September 1922, Old Style), forced Constantine I to abdicate and tried the '
     'Six.', '小亚细亚之灾后，普拉斯蒂拉斯与戈纳塔斯率军起事（旧历1922年9月11日），迫使康斯坦丁一世退位并审判六人。', dict(wikidata='Q2998936', source=SG)),
    ('1924 Greek republic referendum', '1924年希腊共和公投', 'evt.election', 1924, 1924, [(GK, 'affected', EN_), (G2, 'party', ST_)],
     'After the Fourth National Assembly proclaimed the republic (25 March 1924), 70 per cent voted for it (13 April 1924).', '第四届国民议会宣告共和（1924年3月25日）后，'
     '七成选民投票赞成（1924年4月13日）。', dict(wikidata='Q3066847', source=SG)),
    # the Second Republic
    ('1925 Greek coup d\'état', '1925年希腊政变', 'evt.coup', 1925, 1925, [(G2, 'party', PH_)],
     'General Theodoros Pangalos overthrew Michalakopoulos\'s government (25 June 1925) and ruled as dictator from January 1926.', '潘加洛斯将军推翻米哈拉科普洛斯政府'
     '（1925年6月25日），1926年1月起独裁。', dict(wikidata='Q16329701', source=SG)),
    ('1926 Greek coup d\'état', '1926年希腊政变', 'evt.coup', 1926, 1926, [(G2, 'party', PH_)],
     'General Georgios Kondylis overthrew Pangalos (22 August 1926), restored Kountouriotis and held elections.', '孔迪利斯将军推翻潘加洛斯（1926年8月22日），恢复孔图里奥蒂斯'
     '之位并举行选举。', dict(source=SG)),
    ('Greek Constitution of 1927', '1927年希腊宪法', 'evt.constitution', 1927, 1927, [(G2, 'party', '')],
     'The republican constitution with a president elected by parliament and senate (June 1927).', '由议会与参议院选举总统之共和宪法（1927年6月）。',
     dict(wikidata='Q104835311', source=SG)),
    ('1935 Greek coup attempt', '1935年希腊政变未遂', 'evt.coup', 1935, 1935, [(G2, 'affected', '')],
     'Venizelist officers rose in Athens, Macedonia and Crete (1 March 1935) and were defeated by Kondylis; the purge opened the way to the restoration.',
     '韦尼泽洛斯派军官于雅典、马其顿与克里特起事（1935年3月1日），为孔迪利斯所败；清洗为复辟铺路。', dict(wikidata='Q2998933', source=SG)),
    ('1935 Greek monarchy referendum', '1935年希腊君主制公投', 'evt.election', 1935, 1935, [(G2, 'affected', EN_), (GK, 'party', ST_)],
     'After Kondylis\'s coup of 10 October 1935, a managed plebiscite (3 November 1935) recalled George II with a reported 98 per cent.', '孔迪利斯1935年10月10日政变后，'
     '受操控之公投（1935年11月3日）以据称98%召回乔治二世。', dict(wikidata='Q3454881', source=SG)),
    ('Establishment of the 4th of August Regime', '8月4日政权之建立', 'evt.coup', 1936, 1936, [(GK, 'party', '')],
     'With the king\'s consent, Metaxas suspended parliament and articles of the constitution (4 August 1936) and ruled as dictator until his death (1941).',
     '经国王同意，梅塔克萨斯中止议会与宪法条款（1936年8月4日），独裁至其去世（1941年）。', dict(wikidata='Q1358836', source=SG)),
    ('Greco-Italian War', '希意战争', 'evt.war', 1940, 1941, [(GK, 'party', '')],
     'Greece repelled the Italian invasion from Albania (28 October 1940) and pushed into southern Albania, until the German intervention (April 1941).',
     '希腊击退自阿尔巴尼亚入侵之意军（1940年10月28日）并攻入南阿尔巴尼亚，至德国干预（1941年4月）。', dict(wikidata='Q223604', source=SG)),
    ('German invasion of Greece', '德国入侵希腊', 'evt.invasion', 1941, 1941, [(GK, 'affected', EN_)],
     'German forces invaded from Bulgaria and Yugoslavia (6 April 1941), took Athens (27 April) and then Crete (May–June 1941); Greece was divided into German, '
     'Italian and Bulgarian zones.', '德军自保加利亚与南斯拉夫入侵（1941年4月6日），攻占雅典（4月27日）及克里特（1941年5—6月）；希腊分为德、意、保三占领区。',
     dict(wikidata='Q2888837', source=SG)),
    ('Battle of Crete', '克里特战役', 'evt.battle', 1941, 1941, [(GK, 'party', '')],
     'German airborne forces took Crete from the British, Commonwealth and Greek defenders (20 May – 1 June 1941); the king and government left for Egypt.',
     '德国空降部队自英联邦与希腊守军手中夺取克里特（1941年5月20日—6月1日）；国王与政府前往埃及。', dict(wikidata='Q153316', source=SG)),
    ('Liberation of Greece (1944)', '希腊解放（1944年）', 'evt.restoration', 1944, 1944, [(GK, 'party', ST_)],
     'As the Germans withdrew (Athens 12 October 1944), the government of national unity under Papandreou returned to Athens with British troops (18 October '
     '1944); the last Germans left on 3 November (WorldStatesmen).', '德军撤退之际（1944年10月12日撤出雅典），帕潘德里欧之全国团结政府随英军返回雅典（1944年10月18日）；'
     '最后一批德军于11月3日撤离（WorldStatesmen）。', dict(source=SG)),
    ('Dekemvriana', '十二月事件', 'evt.revolt', 1944, 1945, [(GK, 'party', '')],
     'Fighting in Athens between ELAS and the government and British forces (December 1944 – January 1945), ended by the Varkiza agreement (February 1945).',
     '人民解放军与政府及英军于雅典交战（1944年12月—1945年1月），以瓦尔基扎协定（1945年2月）告终。', dict(wikidata='Q1473722', source=SG)),
    ('Greek Civil War', '希腊内战', 'evt.civil_war', 1946, 1949, [(GK, 'party', PH_)],
     'The Communist Democratic Army fought the government, which had British and from 1947 American aid; its Provisional Democratic Government (1947–1949) is '
     'X1035; defeated at Grammos and Vitsi (August 1949).', '共产党之民主军与获英国及1947年起美国援助之政府作战；其临时民主政府（1947—1949年）记于X1035；于格拉莫斯与'
     '维齐被击败（1949年8月）。', dict(wikidata='Q188972', source=SG)),
    ('Accession of Greece and Turkey to NATO', '希腊与土耳其加入北约', 'evt.treaty', 1952, 1952, [(GK, 'party', '')],
     'Greece and Turkey joined the North Atlantic Treaty Organization (18 February 1952).', '希腊与土耳其加入北大西洋公约组织（1952年2月18日）。', dict(source=SG)),
    ('Greek Constitution of 1952', '1952年希腊宪法', 'evt.constitution', 1952, 1952, [(GK, 'party', '')],
     'The postwar constitution of the kingdom (January 1952), with the emergency laws of the civil war kept in force.', '王国之战后宪法（1952年1月），内战紧急法令仍有效。',
     dict(wikidata='Q2995218', source=SG)),
    ('Greek coup d\'état of 1967', '1967年希腊政变', 'evt.coup', 1967, 1967, [(GK, 'party', PH_)],
     'Colonels Papadopoulos, Makarezos and Pattakos seized power (21 April 1967) before the elections; the king\'s counter-coup failed (13 December 1967).',
     '帕帕多普洛斯、马卡雷佐斯与帕塔科斯诸上校于大选前夺权（1967年4月21日）；国王反政变失败（1967年12月13日）。', dict(source=SG)),
    ('1973 Greek republic referendum', '1973年希腊共和公投', 'evt.election', 1973, 1973, [(GK, 'affected', EN_), (G3, 'party', ST_)],
     'The junta abolished the monarchy (1 June 1973) and confirmed it with a plebiscite (29 July 1973) that also made Papadopoulos president.', '军政府废除君主制（1973年6月1日）'
     '并以公投（1973年7月29日）确认，同时使帕帕多普洛斯任总统。', dict(wikidata='Q5602050', source=SG)),
    # the Hellenic Republic
    ('Athens Polytechnic uprising', '雅典理工学院起义', 'evt.revolt', 1973, 1973, [(G3, 'affected', '')],
     'Students occupied the Polytechnic (14–17 November 1973) until tanks broke in; Ioannidis used the crisis to overthrow Papadopoulos (25 November).',
     '学生占领理工学院（1973年11月14—17日），至坦克冲入；约安尼季斯借此危机推翻帕帕多普洛斯（11月25日）。', dict(wikidata='Q2628742', source=SG)),
    ('1974 Greek republic referendum', '1974年希腊共和公投', 'evt.election', 1974, 1974, [(G3, 'party', '')],
     'Under Karamanlis\'s government, 69 per cent voted against the return of the monarchy (8 December 1974).', '卡拉曼利斯政府下，69%选民反对恢复君主制（1974年12月8日）。',
     dict(wikidata='Q5602054', source=SG)),
    ('Greek Constitution of 1975', '1975年希腊宪法', 'evt.constitution', 1975, 1975, [(G3, 'party', '')],
     'The constitution of the Third Hellenic Republic (in force 11 June 1975), a parliamentary republic with a president elected by parliament.', '希腊第三共和国宪法'
     '（1975年6月11日生效），由议会选举总统之议会共和国。', dict(wikidata='Q1573466', source=SG)),
    ('1981 enlargement of the European Communities', '1981年欧洲共同体扩大', 'evt.treaty', 1981, 1981, [(G3, 'party', PH_)],
     'Greece joined the European Communities as the tenth member (1 January 1981).', '希腊成为欧洲共同体第十个成员国（1981年1月1日）。', dict(wikidata='Q2824360', source=SG)),
    ('Greek adoption of the euro', '希腊采用欧元', 'evt.reform', 2001, 2001, [(G3, 'party', '')],
     'Greece entered the euro area (1 January 2001); the notes and coins followed in 2002.', '希腊加入欧元区（2001年1月1日）；纸币与硬币于2002年发行。', dict(source=SG)),
    ('Greek government-debt crisis', '希腊政府债务危机', 'evt.economic_crisis', 2009, 2018, [(G3, 'party', PH_)],
     'The revelation of the true deficit (2009) led to the bailouts of 2010, 2012 and 2015 under memoranda of austerity; GDP fell by about a quarter; the '
     'programmes ended in August 2018.', '真实赤字曝光（2009年）导致2010、2012与2015年在紧缩备忘录下之纾困；国内生产总值约降四分之一；纾困计划于2018年8月结束。',
     dict(wikidata='Q956475', source=SG)),
    ('2015 Greek bailout referendum', '2015年希腊纾困公投', 'evt.election', 2015, 2015, [(G3, 'party', '')],
     '61 per cent rejected the creditors\' terms (5 July 2015); Tsipras accepted a third bailout days later.', '61%选民拒绝债权人条件（2015年7月5日）；数日后齐普拉斯接受第三次纾困。',
     dict(wikidata='Q20354466', source=SG)),
    # Malta
    ('Independence of Malta', '马耳他独立', 'evt.independence', 1964, 1964, [(MS, 'party', ST_)],
     'The Malta Independence Act made Malta a sovereign Commonwealth realm (21 September 1964), with a defence agreement leaving British bases on the islands.',
     '《马耳他独立法》使马耳他成为主权英联邦王国（1964年9月21日），并以防务协定保留英国在岛上之基地。', dict(source=SM)),
    ('Maltese republican constitution of 1974', '1974年马耳他共和宪法修正', 'evt.constitution', 1974, 1974, [(MS, 'affected', EN_), (MR, 'party', ST_)],
     'Parliament amended the constitution to make Malta a republic within the Commonwealth (13 December 1974); Sir Anthony Mamo became the first president.',
     '议会修宪使马耳他成为英联邦内之共和国（1974年12月13日）；安东尼·马莫爵士任首任总统。', dict(source=SM)),
    ('1987 Maltese general election', '1987年马耳他大选', 'evt.election', 1987, 1987, [(MR, 'party', PH_)],
     'The Nationalists under Fenech Adami won (May 1987) after constitutional amendments that guaranteed government to the party with a majority of votes and '
     'entrenched neutrality.', '费内克·阿达米领导之国民党胜选（1987年5月），此前修宪保证得票过半之政党执政并确立中立。', dict(source=SM)),
    ('Maltese adoption of the euro', '马耳他采用欧元', 'evt.reform', 2008, 2008, [(MR, 'party', '')],
     'Malta replaced the lira with the euro (1 January 2008).', '马耳他以欧元取代里拉（2008年1月1日）。', dict(source=SM))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop('source', W), **kw))
LINKS = [('E03516', GK, 'party', '', 'Greece gave up Eastern Thrace and Smyrna; the exchange of populations with Turkey', '希腊放弃东色雷斯与士麦那；与土耳其交换人口'),
         ('E03843', GK, 'affected', '', 'British and French troops occupied Piraeus to keep Greece neutral (May 1854 – February 1857)', '英法军队占领比雷埃夫斯以使希腊中立'
          '（1854年5月—1857年2月）'),
         ('E03520', G3, 'affected', PH_, 'The junta\'s coup against Makarios and the Turkish invasion brought down the Greek junta (24 July 1974)', '军政府针对马卡里奥斯之政变与'
          '土耳其入侵导致希腊军政府倒台（1974年7月24日）'),
         ('E04626', G3, 'party', '', 'A signatory of the treaty on European Union', '欧洲联盟条约签字国'),
         ('E03627', MR, 'party', PH_, 'Malta joined the European Union (1 May 2004)', '马耳他加入欧盟（2004年5月1日）')]
for eid, pid_, role, mk, nen, nzh in LINKS:
    if not any(r['event_id'] == eid and r['polity_id'] == pid_ for r in d.t['event_polities']):
        d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=W)

# ------------------------------------------------------------------ 8. flags (§7c, strict; notes/scripts/s279_flag_check.py)
LAND, STATE, J70, GRF = 'Flag of Greece (1822-1978).svg', 'State Flag of Greece (1863-1924 and 1935-1973).svg', 'Flag of Greece (1970-1975).svg', 'Flag of Greece.svg'
for pid_, s, e, file_, en, zh, src, nen, nzh in [
        (G1, 1822, 1832, LAND, 'Land flag of Greece', '希腊陆上国旗', SG,
         'The white cross on blue, laid down for use on land by the Provisional Government\'s decree no. 540 of 15 March 1822, after the First National Assembly '
         'adopted the colours (enwiki "Flag of Greece"; WorldStatesmen: from 27 March 1822).', '蓝底白十字，临时政府1822年3月15日第540号令定为陆上用旗，此前第一次国民议会'
         '已定国色（英文维基“希腊国旗”；WorldStatesmen：1822年3月27日起）。'),
        (GK, 1832, 1863, LAND, 'Land flag of Greece', '希腊陆上国旗', SG,
         'The plain cross flag on land; Otto added his arms only to the military flags (decree of 4/16 April 1833, enwiki "Flag of Greece").', '陆上用无饰十字旗；奥托仅于'
         '军旗上加其纹章（1833年4月4日/16日令，英文维基“希腊国旗”）。'),
        (GK, 1863, 1924, STATE, 'State flag of Greece', '希腊国家旗', SG,
         'The cross flag with the crown, introduced by the decree of 28 December 1863 and fixed as the state flag of ministries and services by the decree of 31 May '
         '1914 (enwiki "Flag of Greece"; WorldStatesmen: co-national flag 1832 – 16 March 1924); crowns removed 25 March 1924.', '饰王冠之十字旗，1863年12月28日令引入，'
         '1914年5月31日令定为部会与公务机关之国家旗（英文维基“希腊国旗”；WorldStatesmen：1832年—1924年3月16日为并用国旗）；1924年3月25日去除王冠。'),
        (GK, 1935, 1941, STATE, 'State flag of Greece', '希腊国家旗', SG,
         'The crowned cross flag, restored by the decree of 7 November 1935 that revived the decree of 1914 (enwiki "Flag of Greece"; WorldStatesmen: 10 October 1935 – '
         '6 April 1941).', '饰王冠之十字旗，依恢复1914年令之1935年11月7日令重新启用（英文维基“希腊国旗”；WorldStatesmen：1935年10月10日—1941年4月6日）。'),
        (GK, 1944, 1970, STATE, 'State flag of Greece', '希腊国家旗', SG,
         'The crowned cross flag (WorldStatesmen: 13 October 1944 – 18 August 1970), until the junta made the striped flag the sole national flag.', '饰王冠之十字旗'
         '（WorldStatesmen：1944年10月13日—1970年8月18日），至军政府以条纹旗为唯一国旗。'),
        (GK, 1970, 1973, J70, 'Flag of Greece', '希腊国旗', SG,
         'The striped flag in dark blue, the only national flag from 18 August 1970 (WorldStatesmen: 18 August 1970 – 7 June 1975; enwiki "Flag of Greece").',
         '深蓝条纹旗，1970年8月18日起为唯一国旗（WorldStatesmen：1970年8月18日—1975年6月7日；英文维基“希腊国旗”）。'),
        (G2, 1924, 1935, LAND, 'Flag of Greece', '希腊国旗', SG,
         'The cross flag without the crown, for ministries, embassies and all services (25 March 1924; proportions fixed 20 February 1930) (enwiki "Flag of Greece").',
         '无王冠之十字旗，供部会、使馆与一切公务机关使用（1924年3月25日；1930年2月20日定比例）（英文维基“希腊国旗”）。'),
        (G3, 1973, 1975, J70, 'Flag of Greece', '希腊国旗', SG,
         'The striped flag of 1970 in dark blue, kept by the republic until 7 June 1975 (WorldStatesmen).', '1970年深蓝条纹旗，共和国沿用至1975年6月7日（WorldStatesmen）。'),
        (G3, 1975, 1978, LAND, 'Flag of Greece', '希腊国旗', SG,
         'The cross flag restored as the national flag on land (WorldStatesmen: 7 June 1975 – 22 December 1978).', '十字旗恢复为陆上国旗（WorldStatesmen：1975年6月7日—'
         '1978年12月22日）。'),
        (G3, 1978, '', GRF, 'Flag of Greece', '希腊国旗', SG,
         'The striped flag, the sole national flag again from 22 December 1978 (WorldStatesmen; enwiki "Flag of Greece").', '条纹旗，1978年12月22日起再为唯一国旗'
         '（WorldStatesmen；英文维基“希腊国旗”）。'),
        (MS, 1964, 1974, 'Flag of Malta.svg', 'Flag of Malta', '马耳他国旗', SM,
         'White and red with the George Cross in the canton, adopted at independence (21 September 1964, WorldStatesmen; enwiki "Flag of Malta").', '白红二色，旗角饰乔治十字'
         '勋章，独立时采用（1964年9月21日，WorldStatesmen；英文维基“马耳他国旗”）。'),
        (MR, 1974, '', 'Flag of Malta.svg', 'Flag of Malta', '马耳他国旗', SM,
         'The flag of 1964, kept by the republic (enwiki "Flag of Malta").', '1964年国旗，共和国沿用（英文维基“马耳他国旗”）。')]:
    d.add_flag(pid_, start=s, end=e, start_precision=X, end_precision=X if e != '' else '', commons_file=file_, name_en=en, name_zh=zh, evidence='official',
               certainty=C, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 9. administrations (W10): occupations on the polities' land
AD = []
for kw in [
        dict(name_en='German-occupied Greece (1941–1944)', name_zh='德占希腊（1941—1944年）', type='military_occupation', start=1941, end=1944, admin_polity_ids=GREICH,
             native_polity_id=GK, present_day_codes='GRC', certainty=C, source=SG,
             note_en='The German zone (Athens, Piraeus, Thessaloniki and central Macedonia, Crete and islands of the Aegean), under the military commanders of '
             'Salonika-Aegean and Southern Greece, and from 8 September 1943 the former Italian zone; Athens evacuated 12 October 1944 (WorldStatesmen; the gap of D1 a).',
             note_zh='德占区（雅典、比雷埃夫斯、塞萨洛尼基与中马其顿、克里特及爱琴诸岛），由萨洛尼卡—爱琴与南希腊军事司令管辖，1943年9月8日起兼辖原意占区；1944年10月12日'
             '撤出雅典（WorldStatesmen；D1 a之中断）。'),
        dict(name_en='Italian-occupied Greece (1941–1943)', name_zh='意占希腊（1941—1943年）', type='military_occupation', start=1941, end=1943, admin_polity_ids=ITALY,
             native_polity_id=GK, present_day_codes='GRC', certainty=C, source=SG,
             note_en='The Italian zone (most of the mainland, the Peloponnese, the Ionian Islands, the Cyclades and eastern Crete) under the Italian military commander '
             'and plenipotentiary in Athens, until the Italian armistice (9 September 1943) (WorldStatesmen).',
             note_zh='意占区（大部分大陆、伯罗奔尼撒、伊奥尼亚群岛、基克拉泽斯与东克里特），由驻雅典之意大利军事司令与全权代表管辖，至意大利停战（1943年9月9日）（WorldStatesmen）。'),
        dict(name_en='Bulgarian-occupied Greece (1941–1944)', name_zh='保占希腊（1941—1944年）', type='military_occupation', start=1941, end=1944, admin_polity_ids=BULG,
             native_polity_id=GK, present_day_codes='GRC', certainty=C, source=SG,
             note_en='Eastern Macedonia and Western Thrace with Thasos and Samothrace, administered as the Belomorska (White Sea) oblast and treated as annexed, until '
             '15 October 1944 (WorldStatesmen); a wartime annexation undone by the war\'s outcome (§7b D4 a).',
             note_zh='东马其顿与西色雷斯及萨索斯、萨莫色雷斯，作为“白海”州管理并视为已吞并，至1944年10月15日（WorldStatesmen）；属战争结果所撤销之战时吞并（§7b D4 a）。'),
        dict(name_en='Hellenic State (1941–1944)', name_zh='希腊国（1941—1944年）', type='client_state', start=1941, end=1944, admin_polity_ids=';'.join((GREICH, ITALY)),
             native_polity_id=GK, present_day_codes='GRC', certainty=C, source=SG,
             note_en='The collaborationist governments of Tsolakoglou, Logothetopoulos and Ioannis Rallis (29 April 1941 – 12 October 1944) under the German and Italian '
             'plenipotentiaries (X1032, i2_t2).', note_zh='措拉科格卢、洛戈塞托普洛斯与扬尼斯·拉利斯之合作政府（1941年4月29日—1944年10月12日），受德意全权代表节制'
             '（X1032，i2_t2）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (G1, FHR, 'part', 'Q528546', 'Snapshots 1822–1833 (21.2 to 45.1 thousand km²); date_check: the same name is drawn to 1940, over the kingdom and the Second '
         'Republic', '快照1822—1833年（2.12万至4.51万平方公里）；date_check：同名绘至1940年，涵盖王国与第二共和国'),
        (GK, FHR, 'part', 'Q528546', 'Snapshots 1834–1923 and 1936–1940 under the name of the First Republic (44.0 to 206.6 thousand km²; 1920–1921 with Eastern '
         'Thrace and the Smyrna zone)', '以第一共和国之名所绘之快照1834—1923年与1936—1940年（4.40万至20.66万平方公里；1920—1921年含东色雷斯与士麦那区）'),
        (GK, 'Kingdom of Greece', 'part', 'Q209065', 'Snapshots 1945–1966 (99.6 to 122.0 thousand km², below the published 132.0)', '快照1945—1966年（9.96万至12.20万'
         '平方公里，低于公布之13.20万）'),
        (GK, 'Greek junta', 'part', 'Q504081', 'Snapshots 1967–1972 (122.0 thousand km²)', '快照1967—1972年（12.20万平方公里）'),
        (G2, FHR, 'part', 'Q528546', 'Snapshots 1924–1935 under the name of the First Republic (121.2 and 119.5 thousand km²)', '以第一共和国之名所绘之快照1924—1935年'
         '（12.12万与11.95万平方公里）'),
        (G3, 'Greek junta', 'part', 'Q504081', 'Snapshots 1973–1975 (123.7 thousand km²)', '快照1973—1975年（12.37万平方公里）'),
        (G3, 'Third Hellenic Republic', 'part', 'Q41', 'Snapshots 1976–2024 (122.0 and 121.7 thousand km², below the published 132.0)', '快照1976—2024年（12.20万与'
         '12.17万平方公里，低于公布之13.20万）'),
        (MS, 'Malta', 'part', 'Q233', 'Snapshot 1967–2023, shared with the republic (0.47 thousand km², above the published 0.316)', '快照1967—2023年，与共和国共用'
         '（0.47千平方公里，高于公布之0.316千）'),
        (MR, 'Malta', 'part', 'Q233', 'Snapshots 1967–2024, shared with the State of Malta (0.47 thousand km², above the published 0.316)', '快照1967—2024年，与马耳他国'
         '共用（0.47千平方公里，高于公布之0.316千）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the G10 modern states; S278 Spain (Economy A only for the miracle years) and Portugal.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
EUB = g('B', 'Advanced industry and research.', '先进工业与研究。')
SDF = g('D', 'A small defence force.', '小规模国防军。')
RT = {
  G1: [CC(g('D', 'Farms and trade wrecked by the war.', '农田与贸易为战争所毁。'), g('C', 'Guerrilla bands and island fleets; nearly crushed by Ibrahim.', '游击队与岛屿舰队；几为易卜拉欣所灭。'),
          g('C', 'Solomos\'s Hymn to Liberty.', '索洛莫斯之《自由颂》。'), NT, g('D', 'Rival executives and civil wars.', '对立行政院与内战。'), g('D', 'Massacres, famine and refugees.', '屠杀、饥荒与难民。')),
       CC(g('D', 'A ruined economy kept by foreign loans.', '靠外债维持之残破经济。'), g('C', 'A regular army formed; fighting until 1829.', '组建正规军；作战至1829年。'), OC, NT,
          g('C', 'A centralising governor without a constitution.', '无宪法之集权执政官。'), g('C', 'Schools, quarantine and land for veterans.', '学校、检疫与老兵分地。')),
       CC(g('D', 'Bankrupt and disrupted.', '破产而动荡。'), g('D', 'Armed bands and French troops kept order.', '武装团伙与法军维持秩序。'), OC, NT,
          g('D', 'Rival committees and anarchy.', '对立委员会与无政府状态。'), g('D', 'Brigandage and civil strife.', '盗匪与内乱。'))],
  GK: [CC(g('D', 'A poor agrarian state servicing the loan of 1832.', '偿付1832年贷款之贫穷农业国。'), g('C', 'A Bavarian-led army of mercenaries.', '巴伐利亚人统领之雇佣军。'),
          g('C', 'The University of Athens (1837).', '雅典大学（1837年）。'), NT, g('C', 'Absolutist rule by Bavarian officials.', '巴伐利亚官员之专制统治。'), g('C', 'Brigandage and land hunger.', '盗匪与土地渴求。')),
       CC(g('C', 'Shipping and currants on a farming base.', '农业基础上之航运与葡萄干贸易。'), g('C', 'A small army; Piraeus occupied 1854.', '小规模军队；1854年比雷埃夫斯被占。'), OC, NT,
          g('C', 'Constitutional rule bent by the palace.', '为王室所扭曲之宪政。'), ORD),
       CC(g('C', 'Railways, the Corinth Canal, then bankruptcy (1893).', '铁路、科林斯运河，继而破产（1893年）。'), g('C', 'Mobilised but avoided war until 1897.', '曾动员，然至1897年前避战。'),
          g('B', 'Palamas and the Generation of 1880; the Olympics of 1896.', '帕拉马斯与1880年一代；1896年奥运会。'), NT, g('B', 'Parliamentary majorities under Trikoupis.', '特里库皮斯时期之议会多数。'), ORD),
       CC(g('C', 'Under international financial control.', '处于国际财政监管之下。'), g('D', 'Routed by the Ottomans in 1897.', '1897年为奥斯曼所溃败。'),
          g('B', 'Cavafy and Palamas; the language question.', '卡瓦菲斯与帕拉马斯；语言问题。'), NT, g('C', 'Reform forced by the Military League.', '军人同盟迫行改革。'), g('C', 'Mass emigration to America.', '大规模移民美国。')),
       CC(g('C', 'New lands, wartime blockades and inflation.', '新领土、战时封锁与通胀。'), g('B', 'Won the Balkan Wars; routed in Anatolia (1922).', '赢得巴尔干战争；1922年于安纳托利亚溃败。'),
          g('B', 'Kazantzakis and Sikelianos emerging.', '卡赞扎基斯与西凯利阿诺斯崭露头角。'), NT, g('D', 'The National Schism and rival governments.', '民族分裂与对立政府。'),
          g('D', 'War, flight and the refugees of 1922.', '战争、逃亡与1922年难民。')),
       CC(g('D', 'Defeat and 1.2 million refugees to absorb.', '战败与须安置之一百二十万难民。'), g('D', 'A defeated army reorganised on the Evros.', '于埃夫罗斯河整编之败军。'), OC, NT,
          g('C', 'A revolutionary committee restoring order.', '恢复秩序之革命委员会。'), g('D', 'Refugee camps, epidemics and executions.', '难民营、疫病与处决。')),
       CC(g('C', 'Recovery under exchange controls.', '外汇管制下之复苏。'), g('B', 'Threw back the Italian invasion (1940–1941).', '击退意大利入侵（1940—1941年）。'),
          g('B', 'The Generation of the 1930s: Seferis, Elytis, Ritsos.', '1930年代一代：塞弗里斯、埃利蒂斯、里索斯。'), NT, g('C', 'A royal dictatorship under Metaxas.', '梅塔克萨斯之王室独裁。'),
          g('C', 'Social insurance (IKA, 1937) amid repression.', '镇压中之社会保险（1937年社会保险基金）。')),
       CC(g('D', 'Hyperinflation and a wrecked country.', '恶性通胀与满目疮痍之国家。'), g('C', 'Won the civil war with American aid.', '借美国援助赢得内战。'), OC, NT,
          g('D', 'A regency and a state at war with its left.', '摄政与对左翼作战之国家。'), g('D', 'Civil war, camps and displaced villagers.', '内战、营地与流离之村民。')),
       CC(g('A', 'The Greek miracle: growth near 7% a year, shipping and tourism.', '希腊奇迹：年增长近7%、航运与旅游。'), g('C', 'A NATO conscript army.', '北约征兵军队。'),
          g('B', 'Seferis\'s Nobel (1963); Theodorakis and Hadjidakis.', '塞弗里斯获诺贝尔奖（1963年）；提奥多拉基斯与哈奇达基斯。'), NT, g('C', 'A guided democracy under the palace and army.', '王室与军方操控之民主。'),
          g('C', 'Rising incomes and mass emigration.', '收入上升与大规模移民。')),
       CC(g('B', 'Growth continued with foreign investment.', '外资带动增长延续。'), g('C', 'A conscript army running the state.', '执掌国家之征兵军队。'), g('C', 'Censorship and exiled artists.', '审查与流亡艺术家。'),
          NT, g('D', 'A military dictatorship.', '军事独裁。'), g('D', 'Torture, exile and martial law.', '酷刑、流放与戒严。'))],
  G2: [CC(g('C', 'Refugee settlement and land reform.', '难民安置与土地改革。'), g('C', 'A politicised army.', '政治化之军队。'), OC, NT, g('D', 'Short-lived governments and coups.', '短命政府与政变。'),
          g('D', 'Refugees in camps and shanty towns.', '营地与棚户区中之难民。')),
       CC(g('C', 'Refugee settlement and inflation.', '难民安置与通胀。'), g('C', 'The Petrich incident with Bulgaria.', '与保加利亚之佩特里奇事件。'), OC, NT,
          g('D', 'A military dictatorship.', '军事独裁。'), g('C', 'Censorship and press controls.', '审查与新闻管制。')),
       CC(g('C', 'Drainage, roads, then default (1932).', '排水、道路，继而违约（1932年）。'), g('C', 'A politicised army; failed coups.', '政治化之军队；政变失败。'),
          g('B', 'Seferis, Kazantzakis and the Generation of the 1930s.', '塞弗里斯、卡赞扎基斯与1930年代一代。'), NT, g('C', 'A polarised parliamentary republic.', '两极分化之议会共和国。'),
          g('C', 'Refugees settled; the Depression.', '难民安置；大萧条。'))],
  G3: [CC(g('C', 'The oil shock and inflation.', '石油危机与通胀。'), g('D', 'The Cyprus fiasco and mobilisation chaos.', '塞浦路斯惨败与动员混乱。'), OC, NT,
          g('D', 'Hard-line military rule.', '强硬军人统治。'), g('D', 'The Polytechnic crushed; repression.', '镇压理工学院；高压统治。')),
       CC(g('B', 'Steady growth and preparation for Europe.', '稳定增长与入欧准备。'), g('C', 'A conscript army facing Turkey.', '面对土耳其之征兵军队。'),
          g('B', 'Elytis\'s Nobel (1979); a free press and cinema.', '埃利蒂斯获诺贝尔奖（1979年）；新闻与电影自由。'), NT, g('B', 'Democracy restored and the 1975 constitution.', '恢复民主与1975年宪法。'),
          g('B', 'The left legalised; the junta tried.', '左翼合法化；审判军政府。')),
       CC(g('B', 'EU funds, the euro and a credit boom.', '欧盟资金、欧元与信贷繁荣。'), g('C', 'A NATO army with large conscript forces.', '兵员众多之北约军队。'),
          g('B', 'Angelopoulos\'s films; the Athens Olympics (2004).', '安哲罗普洛斯之电影；雅典奥运会（2004年）。'), EUB, g('B', 'Stable alternation of PASOK and New Democracy.', '泛希腊社会主义运动与新民主党稳定轮替。'),
          g('B', 'The national health system (1983) and welfare.', '国民医疗体系（1983年）与福利。')),
       CC(g('C', 'Depression, then slow recovery.', '萧条，其后缓慢复苏。'), g('C', 'A NATO army under budget cuts.', '预算削减下之北约军队。'), g('B', 'Literature, film and heritage of note.', '可观之文学、电影与遗产。'),
          EUB, g('C', 'Memoranda limited fiscal sovereignty.', '备忘录限制财政主权。'), g('C', 'Unemployment and emigration of the young.', '失业与青年外移。'))],
  MS: [CC(g('C', 'Rundown of the dockyard and the bases; early tourism.', '船坞与基地缩减；旅游起步。'), SDF, OC, NT, g('B', 'A stable parliamentary realm.', '稳定之议会王国。'),
          g('B', 'Emigration slowing; schools and welfare.', '移民减缓；学校与福利。'))],
  MR: [CC(g('C', 'State-led industry and the end of the base economy.', '国家主导之工业与基地经济之终。'), SDF, OC, NT, g('C', 'Polarised politics and the 1981 crisis.', '两极分化之政治与1981年危机。'),
          g('B', 'Welfare and free education.', '福利与免费教育。')),
       CC(g('B', 'Liberalisation, tourism and financial services.', '自由化、旅游与金融服务。'), SDF, OC, NT, g('B', 'A stable parliamentary republic.', '稳定之议会共和国。'),
          g('B', 'Rising incomes and life expectancy.', '收入与预期寿命上升。')),
       CC(g('B', 'Gaming, finance and fast growth in the euro area.', '欧元区中之博彩、金融与快速增长。'), SDF, OC, EUB, g('C', 'Rule-of-law concerns after 2017.', '2017年后之法治疑虑。'),
          g('B', 'High life expectancy; mass immigration.', '高预期寿命；大量移民。'))]}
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
