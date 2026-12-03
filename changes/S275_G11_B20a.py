"""S275 — S3-G11-B20a: the Italian states 1530–1816 (B20 split by era by Xuhui, 2026-11-23): the Grand Duchy of Tuscany (to 1859), the Duchy of
Parma and Piacenza (1545–1802), Savoyard Sicily (1713–1720), Bourbon Naples and Sicily (to 1816) with the 1734–1735 question, the Gozitan Nation;
the tests of Milan 1499–1796 (screening C092: the Sforza restorations, French Milan, Spanish and Austrian Milan) and of the lesser states after
1530 (C093, with the Gonzaga cadet states carried from S267) (standards v1.58; S250 screening, batch plan B20). Every ruler row checked against
the English Wikipedia lists ("List of grand dukes of Tuscany", "List of heads of state of Florence", "Duke of Parma", "List of dukes of Milan",
"List of Neapolitan monarchs", "List of Sicilian monarchs") and WorldStatesmen "Italian States" A–N and P–V, read in the built-in browser
(2026-11-23); re-phasing, dated attributes, codes, per-phase measures, events, the flag check, relations, unions, administrations (W10), records,
crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S275). Report notes/sessions/2026-11-23-S275-G11-B20a.md. Templates: changes/S274_G11_B19b.py, changes/S273_G11_B19a.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Bourbon Naples' start: 'a' 1734 (Charles took Naples, 10 May, and was proclaimed king; P01424 ends the same year) | 'b' 1735 (the legacy
     start: the Sicilian coronation and the preliminaries of Vienna), the year 1734 left empty.
  D2 Tuscany's end: 'a' 1859 (Leopold II left Florence on 27 April 1859; a provisional government under Sardinian administration until the
     annexation; nominal end 1860) | 'b' 1860 (the legacy end, the annexation after the plebiscite).
  D3 Parma's gaps: 'a' three spans 1545–1548, 1550–1736, 1749–1802 (papal rule 1548–1550; Habsburg rule 1736–1749, when the dukes of Milan
     governed the duchies, recorded) | 'b' one span 1545–1802 with phases (the legacy reading: changes of house by great-power settlement).
  D4 Milan 1499–1535 (C092): 'a' the Sforza restorations are spans of P00685 (1512–1515, 1521–1535) and French Milan (1499–1512, 1515–1521)
     is a polity in personal union with France | 'b' French Milan recorded as gaps (`i1`, governed by the French king's lieutenants).
  D5 Spanish and Austrian Milan (C092): 'a' a polity 1535–1733, 1736–1796 (a separate duchy with its own Senate under governors, in personal
     union with the Spanish crowns and then the Habsburg Monarchy, v1.15; as P01424) | 'b' recorded `i1` (a province of the composite monarchies).
  D6 The lesser states after 1530 (C093): 'a' all recorded (Massa and Carrara, Mirandola, Guastalla and the Gonzaga cadet states `i5_v3`;
     Piombino `i2_t1`; Castro `i1`; Cospaia `non_polity`) | 'b' Mirandola added 1533–1559 (its own war with the papacy under French protection).
  D7 The Gozitan Nation (P00909): 'a' removed (a district of the Maltese insurrection governed in Ferdinand III's name; no state proclaimed;
     the reason kept in retired_ids.csv) | 'b' kept (the legacy polity, 1798–1801).

Run from the repo root:  python changes/S275_G11_B20a.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S275')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
SE = 'reg.south_europe'
TUS, PAR, SSIC, BNAP, BSIC, GOZ, MIL = 'P00788', 'P00793', 'P00867', 'P00877', 'P00878', 'P00909', 'P00685'
FRA, AUS, HRE, CAS, ARA, PAP, SAV, VEN, GEN, ITA_K, NAPS, SIA, SIENA, FLOR, MOD, MAN, FREP, FEMP, TSIC, PARR, UK = (
    'P00339', 'P00726', 'P00338', 'P00579', 'P00539', 'P00317', 'P00702', 'P00297', 'P00502', 'P00870', 'P01424', 'P02215', 'P00517',
    'P00509', 'P00725', 'P02183', 'P00904', 'P00920', 'P00956', 'P00943', 'P00859')
TAG = ('S3-G11-B20a (S275): ', 'S3-G11-B20a（S275）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, RIV, HOG = 'monarch', 'regent', 'rival_claimant', 'head_of_government'
KING, GD, DUKE, DUCH, RGT, PM = 'title.king', 'title.grand_duke', 'title.duke_gongjue', 'title.duchess', 'title.regent_shezheng', 'title.prime_minister'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LS=('enwiki_italy_b20a', 'English Wikipedia, "List of grand dukes of Tuscany", "List of heads of state of Florence", "Grand Duchy of Tuscany", "Duchy of '
        'Florence", "Duke of Parma", "Duchy of Parma and Piacenza", "List of dukes of Milan", "Duchy of Milan", "List of Neapolitan monarchs", "List of '
        'Sicilian monarchs", "Kingdom of Naples", "Kingdom of Sicily under Savoy", "Gozo (1798–1800)", "Duchy of Massa and Carrara", "Duchy of Mirandola", '
        '"Duchy of Guastalla", "Principality of Piombino", "Duchy of Castro", "Republic of Cospaia", "County of Novellara and Bagnolo" and the event '
        'articles (read through the API in the built-in browser, S275)',
        'https://en.wikipedia.org/wiki/List_of_grand_dukes_of_Tuscany',
        'The Medici dukes (from 1 May 1532) and grand dukes (from 1569), the Lorraine grand dukes from 1737, Leopold II driven out 21 February – 12 April '
        '1849 and on 27 April 1859; the Farnese, Bourbon and Habsburg dukes of Parma (Charles VI 1735–1740, Maria Theresa 1740–1748); the dukes of Milan '
        'with Louis XII 1499–1512, Massimiliano Sforza 1512–1515, Francis I 1515–1521, Francesco II Sforza 1522–1535, Philip from 1540, the Spanish and '
        'Austrian dukes; Charles VII of Naples from 2 June 1734, Ferdinand IV; Charles V and Ferdinand III of Sicily; the lesser states as imperial or papal '
        'fiefs; Gozo governed by Saverio Cassar in the name of Ferdinand III of Sicily (1798–1801).'),
    WA=('worldstatesmen_italy_b20a', 'WorldStatesmen.org, "Italian States A–N" (Italy_states.htm: Lombardy (Milan), Castiglione, Castro, Correggio, Guastalla, '
        'Massa and Carrara, Mirandola and Concordia, Novellara) (read in the built-in browser, S275)', 'https://www.worldstatesmen.org/Italy_states.htm',
        'Milan: French occupation 6 September 1499 – 6 February 1500 and 9 April 1500 – 20 June 1512, Sforza 29 December 1512 – 5 October 1515, French '
        '5 October 1515 – 19 November 1521, Francesco II Sforza from 19 November 1521 (in Cremona during the Spanish occupation of Milan 1525–1529) to '
        '1 November 1535, imperial rule 2 November 1535 – 11 October 1540, the kings of Spain to 26 September 1706, the archdukes of Austria to 11 December '
        '1733, a provisional junta under the Franco-Sardinian occupation 1734 – 7 September 1736, the Spanish interim junta 16 December 1745 – 20 March '
        '1746, French occupation 9 May 1796; the lesser states with their chronologies and lists.'),
    WB=('worldstatesmen_italy2_b20a', 'WorldStatesmen.org, "Italian States P–V" (Italy_states2.htm: Parma, Piombino, Tuscany, Two Sicilies with Naples and '
        'Sicily) (read in the built-in browser, S275)', 'https://www.worldstatesmen.org/Italy_states2.htm',
        'Parma: annexed by the Papal State and Piacenza by Milan 10 September 1547 – 25 February 1550 (Ottavio to January 1548, Camillo Orsini papal '
        'governor), Austrian occupation 25 January – 29 December 1731, Charles of Bourbon to 28 April 1736, "the dukes of Milan" 28 April 1736 – 3 February '
        '1749, French administration from 1 November 1802; Tuscany: the duke from 1 May 1532, French occupation 25 March – 7 July 1799 and from 15 October '
        '1800, the grand duke deposed by treaty 9 February 1801, Leopold II exiled 27 April 1859, administered by Sardinia from 11 May 1859, deposed 16 August '
        '1859, the presidents of the council of ministers 1848–1860; Naples: Charles from 2 June 1734, Ferdinand IV with the regency to 12 January 1767, '
        'the Neapolitan Republic 23 January – 23 June 1799, the French from 1806, Ferdinand IV again 22 May 1815; Sicily: Ferdinand III to 8 December 1816, '
        'the vicars-general (Francis, Duke of Calabria) 1812–1814 and 1815–1816.'),
    BR=('britannica_b20a', 'Encyclopaedia Britannica, "Italy: The duchy of Milan", "Italy: Spanish Italy", "Italy: The era of Enlightenment reform", "Milan: '
        'Evolution of the modern city"; encyclopedia.com "Milan"; heraldica.org "The Succession Laws of Parma" (read through search extracts, S275)',
        'https://www.britannica.com/place/Italy/The-duchy-of-Milan',
        'On Francesco II Sforza\'s death (1535) Milan devolved to Charles V and was administered by a Spanish governor who kept the traditional institutions, '
        'the Senate above all; Naples, Sicily, Sardinia and Milan owed allegiance to the king according to their own laws, coordinated by the Council of Italy; '
        'Charles V invested Philip in 1540; Prince Eugene entered Milan in September 1706; Parma and Piacenza were ceded to Austria (1736) and to the Infante '
        'Philip by Aix-la-Chapelle (1748).'),
    MT=('um_malta_gozo_b20a', 'University of Malta OAR: A. Bonnici, "Letters by Archpriest Cassar to his village commanders during the French occupation of '
        'Gozo" (JMPS 28 and 29) and "A window onto the day-to-day running of Gozo" (read through search extracts, S275)',
        'https://www.um.edu.mt/library/oar/bitstream/123456789/76490/1/JMPS28%283%29A1.pdf',
        'Cassar was appointed by the Maltese Congress as governor and inspector general of the provisional government of Gozo (September 1798), wrote to '
        'Ferdinand IV for orders, food and arms in the name of the people, and was removed by the British civil commissioner Charles Cameron (20 August 1801).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SWA = ';'.join((W, LS, WA))
SWB = ';'.join((W, LS, WB))
SWAB = ';'.join((W, LS, WA, WB))
SWBR = ';'.join((W, LS, WA, WB, BR))


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2 b): a change of ruling house', '强制分界（Ph2 b）：统治家族更替')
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
    if ws is None:
        se, sz = 'listed only as "the kings of Spain" or "the archdukes of Austria"', '仅列为“西班牙诸王”或“奥地利大公”'
    else:
        se, sz = (we, wz) if ws == '=' else D(ws)
    en = f'enwiki list: {we}; WorldStatesmen: {se}' + (f'. {xen}' if xen else '')
    zh = f'英文维基列表：{wz}；WorldStatesmen：{sz}' + (f'。{xzh}' if xzh else '')
    return en, zh


# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-23)
def g_(x):
    return f'{float(x):g}'
d.set_term('places', 'place.parma', lat=g_('44.80147222'), lon=g_('10.328'), wikidata='Q2683', source=W,
           reason='coordinates and QID from the enwiki API "Parma" (S275)')
d.add_term('languages', id='lang.emilian', en='Emilian', zh='艾米利亚语', parent='lang.romance',
           note_en='The Gallo-Italic Romance language of Emilia (Parma, Piacenza, Modena, Reggio)', note_zh='艾米利亚之加洛—意大利罗曼语（帕尔马、皮亚琴察、摩德纳、雷焦）',
           level='language', iso639_3='egl', glottocode='emil1241', wikidata='Q1057898', source=W)

# ------------------------------------------------------------------ 1. polities and spans
d.set_polity(TUS, source=SWB, enwiki='Grand Duchy of Tuscany', wikidata='Q154849', present_day_codes='ITA')
assert [(s['start'], s['end']) for s in d.spans(TUS)] == [('1532', '1801'), ('1814', '1860')]
d.set_span(TUS, 1, start_precision=X, end_precision=X, certainty=C, source=SWB,
           note_en=TAG[0] + 'The Duchy of Florence, from the constitution of 27 April 1532, which made Alessandro de\' Medici hereditary duke of the Florentine '
           'Republic (effective 1 May 1532; R1). Cosimo I won Siena (1555–1559, enfeoffed by Philip II in 1557) and was made grand duke by Pius V (1569, '
           'crowned 1570), an elevation of title (v1.19), so the duchy and the grand duchy are one polity. On the extinction of the Medici (9 July 1737) the '
           'great powers gave it to Francis Stephen of Lorraine (Preliminaries of Vienna 1735, Treaty of Vienna 1738), who ruled through a regency council: a '
           'change of house by settlement, not by force, a phase (§3.1 R2; S12). The French occupation of March–July 1799 lasted under a year. Ends when the '
           'Treaty of Lunéville deposed Ferdinand III (9 February 1801) and Tuscany became the Kingdom of Etruria (August 1801; T3, recorded in X1024).',
           note_zh=TAG[1] + '佛罗伦萨公国，自1532年4月27日宪章以亚历山德罗·德·美第奇为佛罗伦萨共和国世袭公爵（1532年5月1日生效；R1）起算。科西莫一世取锡耶纳（1555—1559年，'
           '1557年腓力二世封授），庇护五世立为大公（1569年，1570年加冕），为晋封（v1.19），故公国与大公国为同一政体。美第奇家族绝嗣（1737年7月9日）后，列强以之予洛林'
           '的弗朗索瓦·艾蒂安（1735年维也纳预备条约，1738年维也纳条约），其经摄政会议施政：依议定而非武力之家族更替，为阶段（§3.1 R2；S12）。1799年3—7月法国占领不足一年。'
           '吕内维尔条约废黜斐迪南三世（1801年2月9日），托斯卡纳成为伊特鲁里亚王国（1801年8月；T3，记于X1024）而止。')
d.set_span(TUS, 2, end=1859, start_precision=X, end_precision=X, certainty=C, source=SWBR,
           note_en='After a gap (1801–1814: the Kingdom of Etruria, then French annexation), Ferdinand III was restored (27 April 1814; returned 27 September; '
           '§3.3: the same house, title and order, thirteen years); the Congress of Vienna added Piombino, Elba and the Presidi, and Lucca followed (1847). '
           'Leopold II granted a constitution (15 February 1848) and left for Gaeta (February 1849); the provisional government and its republic lasted until '
           'the restoration of 12 April 1849, under a year. Ends when Leopold II left Florence (27 April 1859): a provisional government under Sardinian '
           'administration (from 11 May 1859) deposed the house (16 August 1859) and joined the United Provinces of Central Italy (recorded in X1029; D2 a). '
           'Nominal end: 1860 (the annexation to Sardinia after the plebiscite of March 1860).',
           note_zh='经中断（1801—1814年：伊特鲁里亚王国，继为法国兼并）后，斐迪南三世复位（1814年4月27日；9月27日返回；§3.3：同一家族、称号与秩序，十三年）；维也纳会议'
           '增予皮翁比诺、厄尔巴与驻军国，卢卡继之（1847年）。利奥波德二世颁布宪法（1848年2月15日），后避往加埃塔（1849年2月）；临时政府及其共和国至1849年4月12日复辟，'
           '不足一年。利奥波德二世离开佛罗伦萨（1859年4月27日）而止：撒丁治理下（1859年5月11日起）之临时政府废黜该家族（1859年8月16日）并加入中意大利联合省（记于X1029；'
           'D2 a）。名义终止：1860年（1860年3月公投后并入撒丁）。')

d.set_polity(PAR, source=SWB, enwiki='Duchy of Parma and Piacenza', wikidata='Q165040', present_day_codes='ITA')
assert [(s['start'], s['end']) for s in d.spans(PAR)] == [('1545', '1802')]
d.add_gap(PAR, last_year=1548, resume_year=1550, source=SWB, reason_en='papal and imperial rule after the murder of Pier Luigi Farnese (D3 a)')
d.add_gap(PAR, last_year=1736, resume_year=1749, source=SWBR, reason_en='Habsburg rule under the dukes of Milan (D3 a)')
d.set_span(PAR, 1, start_precision=X, end_precision=X, certainty=C, source=SWB,
           note_en=TAG[0] + 'The Duchy of Parma and Piacenza, created by Paul III\'s bull for his son Pier Luigi Farnese out of the lands the papacy had taken '
           'from Milan (16 September 1545; R1). The span breaks when Pier Luigi was murdered at Piacenza (10 September 1547): Ferrante Gonzaga occupied '
           'Piacenza for Charles V, and Paul III, after leaving Parma to Ottavio for a few months, put it under his own governor Camillo Orsini (January 1548; '
           'WorldStatesmen; D3 a).',
           note_zh=TAG[1] + '帕尔马与皮亚琴察公国，由保罗三世以教廷取自米兰之地，以诏书封其子皮耶尔·路易吉·法尔内塞而立（1545年9月16日；R1）。皮耶尔·路易吉于皮亚琴察'
           '遇刺（1547年9月10日）时中断：费兰特·贡扎加为查理五世占皮亚琴察，保罗三世将帕尔马暂交奥塔维奥数月后，置于其总督卡米洛·奥尔西尼治下（1548年1月；WorldStatesmen；'
           'D3 a）。')
d.set_span(PAR, 2, start_precision=X, end_precision=X, certainty=C, source=SWB,
           note_en='After a gap (1548–1550: papal rule in Parma, imperial in Piacenza), Julius III restored Parma to Ottavio Farnese (25 February 1550; §3.3: '
           'the founder\'s son, the same title and order, two years); Piacenza returned in 1556. The Farnese line died out with Antonio (20 January 1731); '
           'an Austrian occupation and a regency held the duchy until the Bourbon heir, Charles, son of Elisabeth Farnese, took it (29 December 1731): a '
           'succession by inheritance, a phase. The span breaks when Charles, now king of Naples, handed the duchies to the Habsburgs under the Preliminaries '
           'of Vienna (1735), effective 28 April 1736 (D3 a). Castro, the Farnese fief in the Papal States (1537–1649), is recorded.',
           note_zh='经中断（1548—1550年：帕尔马为教廷所治，皮亚琴察为帝国所治）后，尤利乌斯三世将帕尔马归还奥塔维奥·法尔内塞（1550年2月25日；§3.3：创立者之子，同一称号与秩序，'
           '二年）；皮亚琴察于1556年归还。法尔内塞家族于安东尼奥（1731年1月20日）绝嗣；奥地利占领与摄政据公国至波旁继承人、伊丽莎白·法尔内塞之子卡洛斯接管'
           '（1731年12月29日）：以继承之更替，为阶段。卡洛斯为那不勒斯国王后，依维也纳预备条约（1735年）将两公国交予哈布斯堡家族，1736年4月28日生效，时段中断（D3 a）。'
           '法尔内塞家族于教宗国之采邑卡斯特罗（1537—1649年）另行记录。')
d.set_span(PAR, 3, start_precision=X, end_precision=X, certainty=C, source=SWBR,
           note_en='After a gap (1736–1749: Habsburg rule; the dukes of Milan governed Parma and Piacenza, recorded), the Treaty of Aix-la-Chapelle (18 October '
           '1748) gave Parma, Piacenza and Guastalla to the Infante Philip, Charles\'s brother and Elisabeth Farnese\'s son, who took possession in February '
           'and March 1749 (§3.3: the Farnese heirs of the house of Bourbon, the same title and order, thirteen years). The French occupied the duchy in 1796 '
           'and Duke Ferdinand reigned under French military governors; the Treaty of Aranjuez (1801) ceded it to France. Ends on Ferdinand\'s death and the '
           'French takeover (9 October 1802). Nominal end: 1808 (the annexation to the French Empire as the department of Taro).',
           note_zh='经中断（1736—1749年：哈布斯堡统治；米兰公爵治理帕尔马与皮亚琴察，另行记录）后，亚琛条约（1748年10月18日）以帕尔马、皮亚琴察与瓜斯塔拉予卡洛斯之弟、'
           '伊丽莎白·法尔内塞之子腓力王子，其于1749年2—3月接管（§3.3：波旁家族之法尔内塞继承人，同一称号与秩序，十三年）。1796年法军占领公国，斐迪南公爵在法国军事'
           '总督治下在位；阿兰胡埃斯条约（1801年）将之割予法国。斐迪南卒、法国接管（1802年10月9日）而止。名义终止：1808年（并入法兰西帝国为塔罗省）。')

d.set_polity(SSIC, source=SWB, enwiki='Kingdom of Sicily under Savoy', wikidata='Q1094422', present_day_codes='ITA')
d.set_span(SSIC, 1, start_precision=X, end_precision=X, certainty=C, source=SWB,
           note_en=TAG[0] + 'The Kingdom of Sicily under Victor Amadeus II of Savoy, a house from outside the kingdom installed by the Treaty of Utrecht (11 April '
           '1713; handed over 10 June; crowned at Palermo, 24 December 1713; R2 external): a separate realm with its parliament in personal union with the '
           'Savoyard states (v1.15). The treaty barred him from exchanging or ceding it. Spain invaded in July 1718; Austrian troops fought the Spanish army on '
           'the island while the Savoyard garrisons held out, and the Treaty of London (August 1718) bound Victor Amadeus to exchange Sicily for Sardinia. Ends '
           'with the handover to Austria under the Treaty of The Hague (1720).',
           note_zh=TAG[1] + '萨伏依之维托里奥·阿梅迪奥二世治下之西西里王国，乌得勒支和约（1713年4月11日；6月10日交接；1713年12月24日于巴勒莫加冕；R2外部）所立之外来家族：'
           '设议会之独立王国，与萨伏依诸邦共主（v1.15）。和约禁其交换或割让该岛。1718年7月西班牙入侵；奥军于岛上与西军交战，萨伏依驻军坚守，伦敦条约（1718年8月）使'
           '维托里奥·阿梅迪奥以西西里换撒丁。依海牙条约交予奥地利（1720年）而止。')

d.set_polity(BNAP, source=SWB, enwiki='Kingdom of Naples', present_day_codes='ITA')
assert [(s['start'], s['end']) for s in d.spans(BNAP)] == [('1735', '1806'), ('1815', '1816')]
d.set_span(BNAP, 1, start=1734, start_precision=X, end_precision=X, certainty=C, source=SWB,
           note_en=TAG[0] + 'The Kingdom of Naples under Charles of Bourbon (Charles VII), son of Philip V and Elisabeth Farnese, who conquered it from Austria '
           'in the War of the Polish Succession (entered Naples 10 May 1734; king from 2 June 1734, enwiki list and WorldStatesmen; Bitonto, 25 May 1734; '
           'R2 external; D1 a) and was confirmed by the Treaty of Vienna (1738); his son Ferdinand IV followed (1759) when Charles became king of Spain. '
           'In personal union with Sicily (v1.15). The Neapolitan (Parthenopean) Republic held Naples from January to June 1799 while the king, at Palermo, '
           'kept Calabria through Cardinal Ruffo\'s army: capital lost, territory held (§3.3a). Ends with the French conquest (Ferdinand left for Palermo on '
           '23 January 1806; Joseph Bonaparte recognised king of Naples, 30 March 1806; R2, T3 recorded in X1024).',
           note_zh=TAG[1] + '波旁之卡洛斯（查理七世）治下之那不勒斯王国；其为腓力五世与伊丽莎白·法尔内塞之子，于波兰王位继承战争中自奥地利征服（1734年5月10日入那不勒斯；'
           '英文维基列表与WorldStatesmen作1734年6月2日为王；比通托之战，1734年5月25日；R2外部；D1 a），维也纳条约（1738年）确认；查理为西班牙国王后其子斐迪南四世继位'
           '（1759年）。与西西里共主（v1.15）。那不勒斯（帕尔泰诺佩）共和国于1799年1—6月据那不勒斯，国王驻巴勒莫，经鲁福枢机之军保有卡拉布里亚：失首都而保有领土'
           '（§3.3a）。法军征服而止（斐迪南于1806年1月23日赴巴勒莫；约瑟夫·波拿巴于1806年3月30日获承认为那不勒斯国王；R2，T3记于X1024）。')
d.set_span(BNAP, 2, start_precision=X, end_precision=X, certainty=C, source=SWB,
           note_en='After a gap (1806–1815: the Napoleonic Kingdom of Naples of Joseph Bonaparte and Joachim Murat, recorded), Ferdinand IV was restored after '
           'Murat\'s defeat (Casalanza, 20 May 1815; restoration proclaimed 22 May; §3.3: the same king), again in personal union with Sicily (v1.15). Ends '
           'when he united the two kingdoms as the Kingdom of the Two Sicilies (8 December 1816; R1).',
           note_zh='经中断（1806—1815年：约瑟夫·波拿巴与若阿基姆·缪拉之拿破仑那不勒斯王国，另行记录）后，缪拉败后斐迪南四世复位（卡萨兰扎，1815年5月20日；5月22日宣告复辟；'
           '§3.3：同一国王），再度与西西里共主（v1.15）。其合两国为两西西里王国（1816年12月8日；R1）而止。')

d.set_polity(BSIC, source=SWB, enwiki='Kingdom of Sicily', present_day_codes='ITA')
d.set_span(BSIC, 1, start_precision=X, end_precision=X, certainty=C, source=SWB,
           note_en=TAG[0] + 'The Kingdom of Sicily under Charles of Bourbon (Charles V of Sicily), whose Spanish army took the island from Austria (Palermo '
           'entered in 1734; Syracuse and Trapani fell in 1735; crowned at Palermo, 3 July 1735; R2 external; the Austrian kingdom is P02215), in personal union '
           'with Naples (v1.15). Ferdinand III ruled it from Palermo, where the court lived in December 1798 – 1802 and 1806–1815, with British '
           'subsidies and troops present by treaty (1808); under British pressure he made his son Francis vicar-general and accepted the constitution of 1812. '
           'Ends when he united the two kingdoms as the Kingdom of the Two Sicilies (8 December 1816; R1).',
           note_zh=TAG[1] + '波旁之卡洛斯（西西里之查理五世）治下之西西里王国，其西班牙军自奥地利取岛（1734年入巴勒莫；1735年锡拉库萨与特拉帕尼陷落；1735年7月3日于巴勒莫'
           '加冕；R2外部；奥地利王国为P02215），与那不勒斯共主（v1.15）。斐迪南三世驻巴勒莫治之（宫廷居此于1798年12月—1802年及1806—1815年），受英国津贴，'
           '英军依条约（1808年）驻扎；在英国压力下立其子弗朗切斯科为代理总督并接受1812年宪法。其合两国为两西西里王国（1816年12月8日；R1）而止。')

# --- the Gozitan Nation removed (D7 a)
d.remove_polity(GOZ, source=';'.join((W, LS, MT)),
                reason_en='S275 (D7 a): Gozo under Saverio Cassar (1798–1801) was a district of the Maltese insurrection: the Maltese Congress appointed Cassar governor '
                'of its provisional government for Gozo, which acted in the name of Ferdinand III of Sicily and sought his orders; no state was proclaimed (I3) and it '
                'held no foreign relations of its own (I1).',
                reason_zh='S275（D7 a）：萨韦里奥·卡萨尔治下之戈佐（1798—1801年）为马耳他起义之一区：马耳他议会任命卡萨尔为其戈佐临时政府总督，以西西里国王斐迪南三世之名'
                '行事并请其谕令；未宣告建国（I3），亦无自身对外关系（I1）。')

d.delete_term('places', 'place.rabat_victoria', reason='unused after the removal of P00909 (V12)', source=W)

# --- Milan: the Sforza restorations as spans of P00685 (D4 a)
assert [(s['start'], s['end']) for s in d.spans(MIL)] == [('1111', '1162'), ('1167', '1327'), ('1329', '1499')]
d.add_span(MIL, start=1512, end=1515, start_precision=X, end_precision=X, certainty=C, source=SWAB,
           note_en='After a gap (1499–1512: French Milan under Louis XII, a polity in personal union with France, D4 a), the Swiss and the Holy League drove out '
           'the French (June 1512) and installed Massimiliano Sforza, son of Ludovico il Moro (entered Milan 29 December 1512; §3.3: the legal heir of the house, '
           'the same title, thirteen years; foreign backing of a prince of the house is investiture). The Swiss cantons held the Ticino valleys and a strong '
           'hand in the duchy (enwiki "Duchy of Milan": a Swiss protectorate, a call). Ends with Francis I\'s victory at Marignano (13–14 September 1515; '
           'Massimiliano surrendered 5 October 1515).',
           note_zh='经中断（1499—1512年：路易十二之法属米兰，与法国共主之政体，D4 a）后，瑞士人与神圣同盟逐法军（1512年6月），立“摩尔人”卢多维科之子马西米利亚诺·'
           '斯福尔扎（1512年12月29日入米兰；§3.3：家族之合法继承人，同一称号，十三年；外国支持本家族之王子为册封）。瑞士诸州据提契诺诸谷并对公国有重大影响（英文维基'
           '“米兰公国”：瑞士保护国，判定）。弗朗索瓦一世胜于马里尼亚诺（1515年9月13—14日；马西米利亚诺于1515年10月5日投降）而止。',
           phase=P(1512, 1515, 'Massimiliano Sforza', '马西米利亚诺·斯福尔扎',
                   'After the gap, from the Holy League\'s expulsion of the French (1512; Ph2 c): the Swiss garrisons and subsidies, Novara (1513), until Marignano (1515).',
                   '中断之后，自神圣同盟逐法军（1512年；Ph2 c）起：瑞士驻军与津贴，诺瓦拉之战（1513年），至马里尼亚诺之战（1515年）止。',
                   short=('the start of a span after a gap (Ph2 c), the whole span', '中断后时段之始（Ph2 c），即全时段')))
d.add_span(MIL, start=1521, end=1535, start_precision=X, end_precision=X, certainty=C, source=SWAB,
           note_en='After a gap (1515–1521: French Milan under Francis I, D4 a), the imperial and papal army took Milan for Francesco II Sforza, Massimiliano\'s '
           'brother (19 November 1521, WorldStatesmen; the enwiki list counts him from his entry, 4 April 1522; §3.3). The French retook the city for four '
           'months (October 1524 – February 1525); after Pavia the imperial army besieged the duke in the castle (to July 1526), but he held Cremona and the '
           'east of the duchy with the League of Cognac until Charles V reinstated him (Bologna, 23 December 1529): capital lost, territory held (§3.3a). Ends '
           'with his death without heirs (1 November 1535), when the emperor took the duchy as a vacant imperial fief (P02217).',
           note_zh='经中断（1515—1521年：弗朗索瓦一世之法属米兰，D4 a）后，帝国与教廷之军为马西米利亚诺之弟弗朗切斯科二世·斯福尔扎攻取米兰（1521年11月19日，WorldStatesmen；'
           '英文维基列表自其入城之1522年4月4日起算；§3.3）。法军复取米兰四个月（1524年10月—1525年2月）；帕维亚之战后帝国军围公爵于城堡（至1526年7月），然其与科涅克同盟据'
           '克雷莫纳及公国东部，至查理五世复立之（博洛尼亚，1529年12月23日）：失首都而保有领土（§3.3a）。其无嗣而卒（1535年11月1日），皇帝以空缺之帝国采邑收取公国'
           '（P02217）而止。',
           phase=P(1521, 1535, 'Francesco II Sforza', '弗朗切斯科二世·斯福尔扎',
                   'After the gap, from the imperial capture of Milan (1521; Ph2 c): Bicocca (1522), Pavia (1525), the war of the League of Cognac and the imperial '
                   'occupation of the capital, the Peace of Cambrai and the reinstatement (1529), until the duke\'s death (1535).',
                   '中断之后，自帝国军取米兰（1521年；Ph2 c）起：比科卡之战（1522年），帕维亚之战（1525年），科涅克同盟战争与帝国军占领首都，康布雷和约与复立（1529年），'
                   '至公爵卒（1535年）止。'))

# ------------------------------------------------------------------ 2. the two adds (D4 a, D5 a)
FMIL = d.add_polity(fields=dict(region_id=SE, evidence_tier='A', name_en='Duchy of Milan', name_zh='米兰公国', qualifier_en='French', qualifier_zh='法国',
                                present_day_codes='ITA;CHE', founder_en='Louis XII', founder_zh='路易十二', enwiki='Duchy of Milan'),
                    spans=[dict(start=1499, end=1512, start_precision=X, end_precision=X, certainty=C, source=SWBR,
                                note_en=TAG[0] + 'Added (screening C092, D4 a): the Duchy of Milan under the kings of France. Louis XII claimed it as heir of Valentina '
                                'Visconti under Gian Galeazzo\'s marriage contract and took it from Ludovico il Moro (Milan entered 6 September 1499; the enwiki list '
                                'counts him from 6 October 1499); Ludovico\'s return lasted two months (February–April 1500). A house from outside the duchy by conquest '
                                '(R2 external), Louis XII ruled it as duke through lieutenants and the Senate of Milan he created (1499), a separate duchy in personal '
                                'union with France (v1.15; as Spanish Naples, P01424). Ends when the Swiss and the Holy League expelled the French (June 1512). '
                                'Evidence tier A (I4 v1.24).',
                                note_zh=TAG[1] + '新增（筛选C092，D4 a）：法国诸王治下之米兰公国。路易十二依吉安·加莱亚佐之婚约以瓦伦蒂娜·维斯孔蒂继承人自居，自“摩尔人”卢多维科手中'
                                '取之（1499年9月6日入米兰；英文维基列表自1499年10月6日起算）；卢多维科之复归仅两个月（1500年2—4月）。以征服入主之外来家族（R2外部），路易十二以公爵身份'
                                '经其副将与其所设之米兰元老院（1499年）治理，为与法国共主之独立公国（v1.15；同西属那不勒斯P01424）。瑞士人与神圣同盟逐法军（1512年6月）而止。'
                                '证据等级A（I4 v1.24）。'),
                           dict(start=1515, end=1521, start_precision=X, end_precision=X, certainty=C, source=SWBR,
                                note_en='After a gap (1512–1515: the Sforza restoration, P00685), Francis I, Louis XII\'s heir, won Marignano and took the duchy again '
                                '(5 October 1515; §3.3: the same claim and house, three years), confirmed by the Treaty of Noyon (1516). Ends when the imperial and '
                                'papal army took Milan for Francesco II Sforza (19 November 1521).',
                                note_zh='经中断（1512—1515年：斯福尔扎复位，P00685）后，路易十二之继承人弗朗索瓦一世胜于马里尼亚诺，再取公国（1515年10月5日；§3.3：同一主张与家族，'
                                '三年），努瓦永条约（1516年）确认。帝国与教廷之军为弗朗切斯科二世·斯福尔扎攻取米兰（1521年11月19日）而止。')],
                    phases=[P(1499, 1512, 'Louis XII', '路易十二',
                              'From the conquest (1499): Ludovico\'s return and capture at Novara (1500), the Senate of Milan, Leonardo da Vinci\'s second Milanese period, '
                              'the League of Cambrai and Agnadello (1509), until the expulsion of the French (1512).',
                              '自征服（1499年）起：卢多维科之复归与诺瓦拉被俘（1500年），米兰元老院，达·芬奇第二次居米兰，康布雷同盟与阿尼亚德洛之战（1509年），至法军被逐（1512年）止。'),
                            P(1515, 1521, 'Francis I', '弗朗索瓦一世',
                              'After the gap, from Marignano (1515; Ph2 c): the Treaty of Noyon (1516) and Lautrec\'s governorship, until the imperial and papal capture of '
                              'Milan (1521).',
                              '中断之后，自马里尼亚诺之战（1515年；Ph2 c）起：努瓦永条约（1516年）与洛特雷克之总督任，至帝国与教廷之军攻取米兰（1521年）止。',
                              short=('the start of a span after a gap (Ph2 c), the whole span', '中断后时段之始（Ph2 c），即全时段'))],
                    ratings={}, source=SWBR, reason_en='S275: French Milan (1499–1512, 1515–1521), screening C092, D4 a')
SMIL = d.add_polity(fields=dict(region_id=SE, evidence_tier='A', name_en='Duchy of Milan', name_zh='米兰公国', qualifier_en='Spanish and Austrian',
                                qualifier_zh='西班牙与奥地利', present_day_codes='ITA', founder_en='Charles V', founder_zh='查理五世', enwiki='Duchy of Milan'),
                    spans=[dict(start=1535, end=1733, start_precision=X, end_precision=X, certainty=C, source=SWBR,
                                note_en=TAG[0] + 'Added (screening C092, D5 a): the Duchy of Milan under the Habsburgs. On Francesco II Sforza\'s death (1 November 1535) '
                                'Charles V took the duchy as a vacant imperial fief (WorldStatesmen: imperial rule from 2 November 1535) and invested his son Philip '
                                '(11 October 1540, published 1554); Philip and his successors, kings of Spain from 1556, ruled it through governors under the Council '
                                'of Italy, with its own Senate (from 1499), secret council, magistrates and laws (Britannica: the governor "maintained traditional '
                                'institutions"): a separate duchy in personal union with the Spanish crowns (v1.15), as Spanish Naples (P01424). A house from outside '
                                'the Sforza by escheat and the emperor\'s grant (R2 external). Philip V of Bourbon succeeded by inheritance (1700, a phase); Prince '
                                'Eugene took Milan for the Habsburg claimant Charles "III" (26 September 1706), who kept it as emperor (Rastatt, 1714): the war of two '
                                'claimants of one succession, a phase (S217 R3 a, as Naples in S274). The span breaks when the Franco-Sardinian army of the War of the '
                                'Polish Succession occupied the duchy (Milan entered November 1733; a junta under Charles Emmanuel III from January 1734). Evidence tier A '
                                '(I4 v1.24).',
                                note_zh=TAG[1] + '新增（筛选C092，D5 a）：哈布斯堡家族治下之米兰公国。弗朗切斯科二世·斯福尔扎卒（1535年11月1日），查理五世以空缺之帝国采邑收取公国'
                                '（WorldStatesmen：1535年11月2日起为帝国统治），并册封其子腓力（1540年10月11日，1554年公布）；腓力及其继承者自1556年为西班牙国王，经总督在意大利御前会议'
                                '之下治理，公国保有自身元老院（1499年起）、枢密会议、司法官与法律（不列颠百科：总督“维持传统机构”）：与西班牙诸王冠共主之独立公国（v1.15），同西属那不勒斯'
                                '（P01424）。以归还与皇帝之封授入主之斯福尔扎以外家族（R2外部）。波旁之腓力五世以继承即位（1700年，一阶段）；欧根亲王为哈布斯堡王位主张者“卡洛斯三世”攻取米兰'
                                '（1706年9月26日），其以皇帝身份保有之（拉施塔特条约，1714年）：同一继承之两主张者之战，为一阶段（S217 R3 a，同S274之那不勒斯）。波兰王位继承战争中法国—撒丁'
                                '联军占领公国（1733年11月入米兰；1734年1月起为卡洛·埃马努埃莱三世治下之委员会）时中断。证据等级A（I4 v1.24）。'),
                           dict(start=1736, end=1796, start_precision=X, end_precision=X, certainty=C, source=SWBR,
                                note_en='After a gap (1733–1736: the Franco-Sardinian occupation, an administration), the duchy returned to Charles VI under the '
                                'Preliminaries of Vienna (7 September 1736; §3.3: the same house, three years), with Parma and Piacenza governed by the dukes of Milan '
                                'until 1749 (recorded). Maria Theresa succeeded under the Pragmatic Sanction (1740); the Spanish occupation of December 1745 – March '
                                '1746 lasted under a year; Mantua was joined to the duchy (1745, 1786). Joseph II replaced the Senate and the old councils with a '
                                'government council (1786), Leopold II partly restored them (1791). Ends with Bonaparte\'s conquest (Lodi, 10 May 1796; Milan entered '
                                '15 May 1796); the Lombard, Transpadane and Cisalpine republics are recorded (X1024). Nominal end: 1797 (the cession to France by the '
                                'Treaty of Campo Formio).',
                                note_zh='经中断（1733—1736年：法国—撒丁占领，列为行政区）后，依维也纳预备条约公国归还查理六世（1736年9月7日；§3.3：同一家族，三年），帕尔马与皮亚琴察至1749年'
                                '由米兰公爵治理（另行记录）。玛丽亚·特蕾莎依国事诏书继位（1740年）；1745年12月—1746年3月西班牙占领不足一年；曼托瓦并入公国（1745年、1786年）。约瑟夫二世以'
                                '政府会议取代元老院与旧会议（1786年），利奥波德二世部分恢复之（1791年）。波拿巴征服（洛迪之战，1796年5月10日；5月15日入米兰）而止；伦巴第、波河以北与'
                                '内阿尔卑斯诸共和国另行记录（X1024）。名义终止：1797年（坎波福尔米奥条约割予法国）。')],
                    phases=[P(1535, 1556, 'Charles V and Prince Philip', '查理五世与腓力王子',
                              'From the devolution to Charles V (1535): imperial rule and the governors del Vasto and Ferrante Gonzaga, Philip\'s investiture (1540), the '
                              'Italian War of 1551–1559, until Philip became king of Spain (1556).',
                              '自公国归查理五世（1535年）起：帝国统治与总督德尔瓦斯托及费兰特·贡扎加，腓力受封（1540年），1551—1559年意大利战争，至腓力为西班牙国王（1556年）止。'),
                            P(1556, 1598, 'Philip I (Philip II of Spain)', '腓力一世（西班牙腓力二世）',
                              'From the union with the Spanish crowns (1556): Cateau-Cambrésis (1559), Carlo Borromeo\'s archbishopric and the Counter-Reformation, the '
                              'plague of 1576, until Philip\'s death (1598).',
                              '自与西班牙诸王冠合（1556年）起：卡托—康布雷齐和约（1559年），卡洛·博罗梅奥任大主教与反宗教改革，1576年瘟疫，至腓力卒（1598年）止。'),
                            P(1598, 1630, 'Philip II and Philip III to the plague', '腓力二世与腓力三世至瘟疫',
                              'From Philip II\'s accession (1598): Federico Borromeo and the Ambrosiana (1609), the Valtellina and the War of the Mantuan Succession, until '
                              'the plague of 1630.',
                              '自腓力二世即位（1598年）起：费德里科·博罗梅奥与安布罗齐亚纳图书馆（1609年），瓦尔泰利纳与曼托瓦继承战争，至1630年瘟疫止。'),
                            P(1630, 1700, 'From the plague to Charles I', '自瘟疫至查理一世',
                              'From the plague of 1630, which killed about half of Milan: the war taxes and levies of the Franco-Spanish war (1635–1659), the French sieges, '
                              'until Charles I\'s death (1700).',
                              '自1630年瘟疫（米兰约半数人口死亡）起：法西战争（1635—1659年）之战税与征兵，法军之围攻，至查理一世卒（1700年）止。'),
                            P(1700, 1706, 'Philip V', '腓力五世',
                              'From Philip of Bourbon\'s accession (1700; Ph2 b): the duchy a base of the Bourbon armies in the War of the Spanish Succession, until Prince '
                              'Eugene\'s victory at Turin and entry into Milan (1706).',
                              '自波旁的腓力即位（1700年；Ph2 b）起：西班牙王位继承战争中公国为波旁军队之基地，至欧根亲王胜于都灵并入米兰（1706年）止。'),
                            P(1706, 1733, 'Austrian Milan under Charles VI', '查理六世治下之奥属米兰',
                              'From Prince Eugene\'s entry (1706; Ph2 b: the Habsburg claimant, S217 R3 a): the cessions of Alessandria and the Lomellina to Savoy (1707), '
                              'Rastatt (1714), until the Franco-Sardinian invasion (1733).',
                              '自欧根亲王入城（1706年；Ph2 b：哈布斯堡王位主张者，S217 R3 a）起：割亚历山德里亚与洛梅利纳予萨伏依（1707年），拉施塔特条约（1714年），至法国—撒丁入侵'
                              '（1733年）止。'),
                            P(1736, 1780, 'Charles VI and Maria Theresa', '查理六世与玛丽亚·特蕾莎',
                              'After the gap, from the return to Austria (1736; Ph2 c): the Spanish occupation of 1745–1746, the Theresian cadastre (1760) and the reforms '
                              'of Pietro Verri and Beccaria\'s circle, until Maria Theresa\'s death (1780).',
                              '中断之后，自归还奥地利（1736年；Ph2 c）起：1745—1746年西班牙占领，特蕾莎地籍（1760年），彼得罗·韦里与贝卡里亚一派之改革，至玛丽亚·特蕾莎卒（1780年）止。'),
                            P(1780, 1796, 'Joseph II, Leopold II and Francis II', '约瑟夫二世、利奥波德二世与弗朗茨二世',
                              'From Joseph II\'s accession (1780): the abolition of the Senate and the government council (1786), Leopold II\'s partial restoration (1791), '
                              'until Bonaparte\'s conquest (1796).',
                              '自约瑟夫二世即位（1780年）起：废元老院，设政府会议（1786年），利奥波德二世部分恢复（1791年），至波拿巴征服（1796年）止。')],
                    ratings={}, source=SWBR, reason_en='S275: Spanish and Austrian Milan (1535–1733, 1736–1796), screening C092, D5 a')
assert (FMIL, SMIL) == ('P02216', 'P02217'), (FMIL, SMIL)

# ------------------------------------------------------------------ 3. re-phasing (§1a)
PH = {}
PH[TUS] = d.rephase(TUS, [
    P(1532, 1559, 'Duchy of Florence', '佛罗伦萨公国',
      'From the constitution of 1532: Alessandro\'s murder (1537), Cosimo I\'s victory at Montemurlo over the exiles (1537), the withdrawal of the imperial garrison '
      '(1543), the conquest of Siena (1555) and its enfeoffment (1557), until Montalcino\'s surrender under Cateau-Cambrésis (1559).',
      '自1532年宪章起：亚历山德罗遇刺（1537年），科西莫一世于蒙泰穆尔洛击败流亡者（1537年），帝国驻军撤离（1543年），征服锡耶纳（1555年）及受封（1557年），至卡托—'
      '康布雷齐和约下蒙塔尔奇诺交出（1559年）止。'),
    P(1559, 1621, 'Cosimo I and his sons', '科西莫一世及其诸子',
      'From the union with Siena (1559): the grand-ducal title (1569), the Order of Saint Stephen and Lepanto, Francesco I, Ferdinando I\'s free port of Livorno, '
      'the Florentine Camerata and the first operas (1600), Galileo at court under Cosimo II, until his death (1621).',
      '自并锡耶纳（1559年）起：大公称号（1569年），圣斯德望骑士团与勒班陀，弗朗切斯科一世，斐迪南多一世之利沃诺自由港，佛罗伦萨同好会与最早之歌剧（1600年），'
      '科西莫二世时伽利略在宫廷，至其卒（1621年）止。'),
    P(1621, 1670, 'Ferdinando II', '斐迪南多二世',
      'From Ferdinando II\'s accession (1621): the regency of the grand duchesses (to 1628), the plague of 1630–1631, Tuscan troops in the Thirty Years\' War, the '
      'Wars of Castro (1641–1649), the Accademia del Cimento (1657), until his death (1670).',
      '自斐迪南多二世即位（1621年）起：两位大公夫人之摄政（至1628年），1630—1631年瘟疫，托斯卡纳军参与三十年战争，卡斯特罗战争（1641—1649年），西芒托学院'
      '（1657年），至其卒（1670年）止。'),
    P(1670, 1737, 'Cosimo III and Gian Gastone', '科西莫三世与吉安·加斯托内',
      'From Cosimo III\'s accession (1670): the long reign of fiscal strain and religious rigour, the succession question settled by the powers (1718–1735), Gian '
      'Gastone, until the extinction of the Medici (1737).',
      '自科西莫三世即位（1670年）起：财政紧绌、宗教严苛之长期统治，列强议定继承问题（1718—1735年），吉安·加斯托内，至美第奇家族绝嗣（1737年）止。'),
    P(1737, 1765, 'Regency of Francis Stephen', '弗朗索瓦·艾蒂安之摄政',
      'From the Lorraine succession (1737; Ph2 b): the grand duke absent in Vienna and the regency council of Craon, Richecourt and Botta-Adorno, Tuscan troops in '
      'the Seven Years\' War, until Francis\'s death (1765).',
      '自洛林家族继位（1737年；Ph2 b）起：大公居维也纳，克拉翁、里舍库尔与博塔—阿多尔诺之摄政会议，托斯卡纳军参与七年战争，至弗朗索瓦卒（1765年）止。'),
    P(1765, 1790, 'Reign of Peter Leopold', '彼得·利奥波德之治',
      'From Leopold\'s accession as a resident grand duke (1765): free trade in grain, the reform of the communes, the Leopoldine penal code abolishing the death '
      'penalty (1786), the draft constitution, until he left to become emperor (1790).',
      '自利奥波德以常驻大公即位（1765年）起：谷物自由贸易，市镇改革，废死刑之利奥波德刑法典（1786年），宪法草案，至其离任为皇帝（1790年）止。'),
    P(1790, 1801, 'Ferdinand III and the French wars', '斐迪南三世与法国战争',
      'From Ferdinand III\'s accession (1790): neutrality and the war with France, the French occupation and the Viva Maria rising (1799), the second occupation '
      '(1800), until the Treaty of Lunéville (1801).',
      '自斐迪南三世即位（1790年）起：中立与对法战争，法国占领与“万福玛利亚”起义（1799年），第二次占领（1800年），至吕内维尔条约（1801年）止。'),
    P(1814, 1848, 'Restoration grand duchy', '复辟后之大公国',
      'After the gap, from Ferdinand III\'s restoration (1814; Ph2 c): Fossombroni\'s government, Leopold II\'s drainage of the Maremma, the Vieusseux circle, '
      'the annexation of Lucca (1847), until the constitution of 1848.',
      '中断之后，自斐迪南三世复位（1814年；Ph2 c）起：福松布罗尼之政府，利奥波德二世排干马雷玛沼泽，维厄瑟学社，并吞卢卡（1847年），至1848年宪法止。'),
    P(1848, 1852, 'Constitutional grand duchy', '立宪大公国',
      'From the statute of 15 February 1848 (Ph2 a): the war with Austria, the Montanelli–Guerrazzi government and the republic of 1849, the restoration under '
      'Austrian occupation, until the statute was revoked (1852).',
      '自1848年2月15日宪章（Ph2 a）起：对奥战争，蒙塔内利—圭拉齐政府与1849年共和国，奥军占领下之复辟，至宪章废除（1852年）止。',
      short=('a mandatory boundary (Ph2 a): a change of government type', '强制分界（Ph2 a）：政体更替')),
    P(1852, 1859, 'Last years of Leopold II', '利奥波德二世之末年',
      'From the revocation of the statute (1852; Ph2 a): Baldasseroni\'s government, the end of the Austrian occupation (1855), until Leopold II left Florence '
      'in the Second Italian War of Independence (1859).',
      '自宪章废除（1852年；Ph2 a）起：巴尔达塞罗尼之政府，奥军占领结束（1855年），至第二次意大利独立战争中利奥波德二世离开佛罗伦萨（1859年）止。',
      short=('a mandatory boundary (Ph2 a) and the end of the span', '强制分界（Ph2 a）与时段之终'))],
    source=SWB, reason='re-phased (§1a)')

PH[PAR] = d.rephase(PAR, [
    P(1545, 1548, 'Pier Luigi Farnese', '皮耶尔·路易吉·法尔内塞',
      'From Paul III\'s bull (1545): Pier Luigi\'s quarrel with the nobility of Piacenza, his murder (1547) and the loss of both cities (1547–1548).',
      '自保罗三世之诏书（1545年）起：皮耶尔·路易吉与皮亚琴察贵族之争，其遇刺（1547年），两城之失（1547—1548年）。',
      short=('the whole first span', '即第一时段全部')),
    P(1550, 1592, 'Ottavio and Alessandro Farnese', '奥塔维奥与亚历山德罗·法尔内塞',
      'After the gap, from the restoration of Parma (1550; Ph2 c): the War of Parma (1551–1552), the return of Piacenza (1556), Ottavio\'s consolidation, Alessandro '
      'governing the Spanish Netherlands, until his death (1592).',
      '中断之后，自帕尔马复归（1550年；Ph2 c）起：帕尔马战争（1551—1552年），皮亚琴察归还（1556年），奥塔维奥之巩固，亚历山德罗治西属尼德兰，至其卒（1592年）止。'),
    P(1592, 1646, 'Ranuccio I and Odoardo', '拉努乔一世与奥多阿尔多',
      'From Ranuccio I\'s accession (1592): the Pilotta and the Teatro Farnese, the execution of the conspirators (1612), Odoardo\'s regencies and his war against '
      'Spain (1635–1637), the plague of 1630, the first War of Castro, until his death (1646).',
      '自拉努乔一世即位（1592年）起：皮洛塔宫与法尔内塞剧院，处决密谋者（1612年），奥多阿尔多之摄政与其对西班牙之战（1635—1637年），1630年瘟疫，第一次卡斯特罗战争，'
      '至其卒（1646年）止。'),
    P(1646, 1694, 'Ranuccio II', '拉努乔二世',
      'From Ranuccio II\'s accession (1646): the regency, the second War of Castro and the loss of Castro to the papacy (1649), the imperial billeting of 1691, '
      'until his death (1694).',
      '自拉努乔二世即位（1646年）起：摄政，第二次卡斯特罗战争及卡斯特罗归教廷（1649年），1691年帝国军驻扎，至其卒（1694年）止。'),
    P(1694, 1731, 'Francesco and Antonio Farnese', '弗朗切斯科与安东尼奥·法尔内塞',
      'From Francesco\'s accession (1694): the retrenchment of the court, Elisabeth Farnese\'s marriage to Philip V (1714) and Alberoni, until the extinction of the '
      'Farnese (1731).',
      '自弗朗切斯科即位（1694年）起：宫廷开支之裁减，伊丽莎白·法尔内塞嫁腓力五世（1714年）与阿尔贝罗尼，至法尔内塞家族绝嗣（1731年）止。'),
    P(1731, 1736, 'Charles of Bourbon', '波旁的卡洛斯',
      'From the Bourbon heir\'s succession (1731; Ph2 b): the Austrian occupation and the regency, Charles\'s arrival (1732), his conquest of Naples (1734), until '
      'the handover to the Habsburgs (1736).',
      '自波旁继承人继位（1731年；Ph2 b）起：奥地利占领与摄政，卡洛斯抵达（1732年），其征服那不勒斯（1734年），至交予哈布斯堡家族（1736年）止。',
      short=('a mandatory boundary (Ph2 b) and the end of the span', '强制分界（Ph2 b）与时段之终')),
    P(1749, 1765, 'Philip of Bourbon', '波旁的腓力',
      'After the gap, from Philip\'s arrival (1749; Ph2 c): Guastalla added, Du Tillot\'s ministry and the French court culture, until Philip\'s death (1765).',
      '中断之后，自腓力抵达（1749年；Ph2 c）起：增瓜斯塔拉，迪蒂约之执政与法国宫廷文化，至腓力卒（1765年）止。'),
    P(1765, 1796, 'Reign of Ferdinand', '斐迪南之治',
      'From Ferdinand\'s accession (1765): Du Tillot\'s reforms and the conflict with Rome (1768), his fall (1771), Bodoni\'s press and the Palatine Library, until '
      'the French occupation (1796).',
      '自斐迪南即位（1765年）起：迪蒂约之改革与对罗马之冲突（1768年），其失势（1771年），博多尼印刷所与帕拉蒂纳图书馆，至法国占领（1796年）止。'),
    P(1796, 1802, 'French occupation', '法国占领',
      'From the French occupation (May 1796; Ph3: foreign occupation): the duke under French military governors, the Treaty of Aranjuez (1801), until his death '
      'and the French takeover (1802).',
      '自法国占领（1796年5月；Ph3：外国占领）起：公爵在法国军事总督治下，阿兰胡埃斯条约（1801年），至其卒与法国接管（1802年）止。',
      short=('a foreign occupation that suspended normal government (Ph3) and the end of the span', '中止常规政府之外国占领（Ph3）与时段之终'))],
    source=SWB, reason='re-phased (§1a)')

PH[SSIC] = d.rephase(SSIC, [
    P(1713, 1720, 'Reign of Victor Amadeus II', '维托里奥·阿梅迪奥二世之治',
      'From the Treaty of Utrecht (1713): the coronation at Palermo, the dispute with Rome over the Apostolic Legateship, the Spanish invasion (1718) and the war '
      'of the Quadruple Alliance, until the handover to Austria (1720).',
      '自乌得勒支和约（1713年）起：巴勒莫加冕，与罗马之教廷特使权之争，西班牙入侵（1718年）与四国同盟战争，至交予奥地利（1720年）止。',
      short=('the whole polity', '即政体全部'))],
    source=SWB, reason='re-phased (§1a)')

PH[BNAP] = d.rephase(BNAP, [
    P(1734, 1759, 'Reign of Charles VII', '查理七世之治',
      'From the conquest (1734): the Treaty of Vienna (1738), Velletri (1744), the Teatro di San Carlo, Herculaneum and Pompeii, the palaces of Caserta and '
      'Capodimonte, until Charles left for Spain (1759).',
      '自征服（1734年）起：维也纳条约（1738年），韦莱特里之战（1744年），圣卡洛剧院，赫库兰尼姆与庞贝，卡塞塔与卡波迪蒙特宫，至查理赴西班牙（1759年）止。'),
    P(1759, 1799, 'Ferdinand IV and Tanucci', '斐迪南四世与塔努奇',
      'From Ferdinand IV\'s accession (1759): Tanucci\'s regency and ministry, the expulsion of the Jesuits (1767), Maria Carolina and Acton, the Neapolitan '
      'Enlightenment, the war of the First Coalition, until the French invasion and the court\'s flight to Palermo (1798–1799).',
      '自斐迪南四世即位（1759年）起：塔努奇之摄政与执政，驱逐耶稣会（1767年），玛丽亚·卡罗琳娜与阿克顿，那不勒斯启蒙运动，第一次反法同盟战争，至法军入侵与宫廷'
      '避往巴勒莫（1798—1799年）止。'),
    P(1799, 1806, 'The republic and the second reign', '共和国与第二次在位',
      'From the French conquest of Naples and the Parthenopean Republic (1799; Ph3: foreign occupation and civil war): Ruffo\'s Sanfedisti and the reprisals, '
      'the restored king in Palermo and Naples, until the French invasion of 1806.',
      '自法军征服那不勒斯与帕尔泰诺佩共和国（1799年；Ph3：外国占领与内战）起：鲁福之圣信军与报复，复位之国王居巴勒莫与那不勒斯，至1806年法军入侵止。',
      short=('a foreign occupation and civil war that suspended normal government (Ph3)', '中止常规政府之外国占领与内战（Ph3）')),
    P(1815, 1816, 'Second Bourbon restoration in Naples', '那不勒斯之第二次波旁复辟',
      'After the gap, from Murat\'s defeat in the Neapolitan War (1815; Ph2 c): Ferdinand IV\'s return and the amalgamation of the Murattian administration, '
      'until the union of the two kingdoms (1816).',
      '中断之后，自缪拉于那不勒斯战争中战败（1815年；Ph2 c）起：斐迪南四世返回与缪拉行政体系之吸纳，至两国合并（1816年）止。',
      short=('the start of a span after a gap (Ph2 c), the whole span', '中断后时段之始（Ph2 c），即全时段'))],
    source=SWB, reason='re-phased (§1a)')

PH[BSIC] = d.rephase(BSIC, [
    P(1735, 1759, 'Reign of Charles V', '查理五世之治',
      'From the conquest and coronation at Palermo (1735): the kingdom governed from Naples through viceroys, the plague of Messina (1743), until Charles left for '
      'Spain (1759).',
      '自征服与巴勒莫加冕（1735年）起：王国自那不勒斯经总督治理，墨西拿瘟疫（1743年），至查理赴西班牙（1759年）止。'),
    P(1759, 1798, 'Ferdinand III and the viceroys', '斐迪南三世与诸总督',
      'From Ferdinand III\'s accession (1759): the reforming viceroy Domenico Caracciolo (1781–1786) and the abolition of the Inquisition (1782), the Messina '
      'earthquake (1783), until the court\'s flight to Palermo (December 1798).',
      '自斐迪南三世即位（1759年）起：改革派总督多梅尼科·卡拉乔洛（1781—1786年）与废除宗教裁判所（1782年），墨西拿地震（1783年），至宫廷避往巴勒莫（1798年12月）止。'),
    P(1798, 1812, 'The court at Palermo', '巴勒莫宫廷',
      'From the court\'s arrival at Palermo (1798; Ph3: a capital move under foreign occupation of the mainland): the return to Naples (1802), the second flight '
      '(1806), the British subsidy treaty and garrison (1808), the conflict with the barons, until Bentinck\'s intervention and the constitution (1812).',
      '自宫廷抵达巴勒莫（1798年；Ph3：大陆遭外国占领之迁都）起：返回那不勒斯（1802年），第二次避难（1806年），英国津贴条约与驻军（1808年），与贵族之冲突，至本廷克'
      '干预与宪法（1812年）止。'),
    P(1812, 1816, 'Sicilian constitution', '西西里宪法',
      'From the constitution of 1812 (Ph2 a): Francis as vicar-general, the two-chamber parliament on the British model, Ferdinand\'s return to power (1814), '
      'until the union with Naples (1816).',
      '自1812年宪法（Ph2 a）起：弗朗切斯科任代理总督，仿英国之两院议会，斐迪南复掌权（1814年），至与那不勒斯合并（1816年）止。',
      short=('a mandatory boundary (Ph2 a) and the end of the span', '强制分界（Ph2 a）与时段之终'))],
    source=SWB, reason='re-phased (§1a)')
PH[MIL] = [x['phase_id'] for x in sorted(d.phases(MIL), key=lambda p: int(p['start'])) if int(x['start']) >= 1512]
PH[FMIL] = [x['phase_id'] for x in sorted(d.phases(FMIL), key=lambda p: int(p['start']))]
PH[SMIL] = [x['phase_id'] for x in sorted(d.phases(SMIL), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_REN = N_DEL = 0
def find(pid_, name, s, role=None):
    rs = [r for r in d.t['rulers'] if r['polity_id'] == pid_ and r['name_en'] == name and r['start'] == str(s) and (role is None or r['role'] == role)]
    assert len(rs) == 1, (pid_, name, s, role, len(rs))
    return rs[0]
def chk(pid_, name, old, s, e, wiki, ws='=', xen='', xzh='', src=None, sp=X, ep=X, cert=C, role=None, new_name=None, new_zh=None, **f):
    global N_SET, N_REN
    r = find(pid_, name, old, role)
    nen, nzh = N(wiki, ws, xen, xzh)
    d.set_ruler(r['ruler_id'], source=src or SWB, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert,
                note_en=nen, note_zh=nzh, **f)
    if new_name:
        d.rename_ruler(r['ruler_id'], source=src or SWB, reason='one name form for the same ruler in both spans (enwiki list)', name_en=new_name,
                       **({'name_zh': new_zh} if new_zh else {}))
        N_REN += 1
    N_SET += 1
def add(pid_, role, title, en, zh, s, e, wiki, ws='=', xen='', xzh='', src=None, cert=C, sp=X, ep=X):
    global N_ADD
    nen, nzh = N(wiki, ws, xen, xzh)
    if src is None:
        src = SWB
        if wiki == '':
            src = ';'.join((W, WB))
    d.add_ruler(pid_, source=src, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                is_acting=F, certainty=cert, note_en=nen, note_zh=nzh)
    N_ADD += 1
def dele(pid_, name, s, reason):
    global N_DEL
    r = find(pid_, name, s)
    d.delete_ruler(r['ruler_id'], reason=reason, source=SWB)
    N_DEL += 1

# --- Tuscany: 15 legacy rows (enwiki "List of heads of state of Florence", "List of grand dukes of Tuscany"; WorldStatesmen "Italian States P–V": Tuscany)
for name, old, s, e, wiki, ws, xe, xz, kw in [
        ('Alessandro de\' Medici', 1532, 1532, 1537, '1.5.1532–6.1.1537', '6.7.1531–6.1.1537', 'WorldStatesmen counts him as "supreme ruler" from 1531 and duke from the constitution of 27 April 1532',
         'WorldStatesmen自1531年计其为“最高统治者”，自1532年4月27日宪章计为公爵', {}),
        ('Cosimo I de\' Medici', 1537, 1537, 1569, '6.1.1537–21.8.1569', '9.1.1537–18.2.1570', 'Duke; WorldStatesmen: supreme ruler from 9 January, duke from 20 September 1537, '
         'grand duke from his coronation (18 February 1570)', '公爵；WorldStatesmen：1月9日起为最高统治者，1537年9月20日起为公爵，加冕（1570年2月18日）起为大公', {}),
        ('Cosimo I de\' Medici', 1569, 1569, 1574, '21.8.1569–21.4.1574', '18.2.1570–21.4.1574', 'Grand duke from Pius V\'s bull; his son Francesco governed as regent from 1564',
         '自庇护五世诏书起为大公；其子弗朗切斯科自1564年摄政', {}),
        ('Francesco I de\' Medici', 1574, 1574, 1587, '21.4.1574–17.10.1587', '21.4.1574–20.10.1587', '', '', {}),
        ('Ferdinando I de\' Medici', 1587, 1587, 1609, '19.10.1587–7.2.1609', '20.10.1587–7.2.1609', '', '', {}),
        ('Cosimo II de\' Medici', 1609, 1609, 1621, '17.2.1609–28.2.1621', '7.2.1609–28.2.1621', '', '', {}),
        ('Ferdinando II de\' Medici', 1621, 1621, 1670, '28.2.1621–23.5.1670', '28.2.1621–24.5.1670', 'Under the regency of his grandmother and mother to 1628',
         '至1628年由祖母与母亲摄政', {}),
        ('Cosimo III de\' Medici', 1670, 1670, 1723, '23.5.1670–31.10.1723', '24.5.1670–31.10.1723', '', '', {}),
        ('Gian Gastone de\' Medici', 1723, 1723, 1737, '31.10.1723–9.7.1737', '=', '', '', {}),
        ('Francis Stephen of Lorraine', 1737, 1737, 1765, '12.7.1737–18.8.1765', '9.7.1737–18.8.1765', 'Francis I as Holy Roman Emperor from 1745; he governed through a regency '
         'council at Florence', '1745年起为神圣罗马皇帝弗朗茨一世；经佛罗伦萨之摄政会议施政', {}),
        ('Leopold I', 1765, 1765, 1790, '18.8.1765–22.7.1790', '18.8.1765–27.7.1790', 'Emperor Leopold II from 1790', '1790年起为皇帝利奥波德二世', {}),
        ('Ferdinando III', 1790, 1790, 1801, '22.7.1790–3.8.1801', '27.7.1790–27.3.1799; 7.7.1799–15.10.1800', 'Deposed by the Treaty of Lunéville (9 February 1801); '
         'the French occupations of 1799 and 1800 are inside the reign', '吕内维尔条约废黜（1801年2月9日）；1799与1800年之法国占领在其在位期内', dict(new_name='Ferdinand III', new_zh='斐迪南三世')),
        ('Ferdinand III', 1814, 1814, 1824, '27.4.1814–18.6.1824', '=', 'Returned to Florence on 27 September 1814', '1814年9月27日返回佛罗伦萨', {}),
        ('Leopold II', 1824, 1824, 1859, '18.6.1824–21.7.1859', '18.6.1824–8.2.1849; 12.4.1849–21.7.1859', 'Left Tuscany 7 February – 12 April 1849 and on 27 April 1859; '
         'abdicated 21 July 1859', '1849年2月7日—4月12日及1859年4月27日离开托斯卡纳；1859年7月21日退位', {})]:
    chk(TUS, name, old, s, e, wiki, ws, xe, xz, **kw)
dele(TUS, 'Ferdinand IV', 1859, 'after the span\'s end: Leopold II left Florence on 27 April 1859 (D2 a); Ferdinand IV, never recognised by the provisional government '
     'and deposed with the house on 16 August 1859, is named in the span note')
for role, title, en, zh, s, e, wiki, ws, xe, xz, src, cert in [
        (REG, RGT, 'Francesco de\' Medici', '弗朗切斯科·德·美第奇', 1564, 1574, '', '11.6.1564–21.4.1574', 'Governed for his father Cosimo I, who withdrew from affairs in 1564 '
         '(enwiki "Grand Duchy of Tuscany": an unofficial abdication)', '为其父科西莫一世理政，科西莫于1564年退出政务（英文维基“托斯卡纳大公国”：非正式退位）', SWB, C),
        (REG, RGT, 'Christina of Lorraine', '洛林的克里斯蒂娜', 1621, 1628, '', '28.2.1621–14.7.1628', 'Regent with Maria Maddalena for her grandson Ferdinando II (enwiki '
         '"Grand Duchy of Tuscany")', '与玛丽亚·马达莱娜共为其孙斐迪南多二世摄政（英文维基“托斯卡纳大公国”）', SWB, C),
        (REG, RGT, 'Maria Maddalena of Austria', '奥地利的玛丽亚·马达莱娜', 1621, 1628, '', '28.2.1621–14.7.1628', 'Regent with Christina for her son Ferdinando II',
         '与克里斯蒂娜共为其子斐迪南多二世摄政', SWB, C),
        (HOG, PM, 'Cosimo Ridolfi', '科西莫·里多尔菲', 1848, 1848, '', '4.6.1848–30.7.1848', 'President of the council of ministers under the statute',
         '宪章下之部长会议主席', ';'.join((W, WB)), PR),
        (HOG, PM, 'Gino Capponi', '吉诺·卡波尼', 1848, 1848, '', '17.8.1848–27.10.1848', 'President of the council of ministers', '部长会议主席', ';'.join((W, WB)), PR),
        (HOG, PM, 'Giuseppe Montanelli', '朱塞佩·蒙塔内利', 1848, 1849, '', '27.10.1848–8.2.1849', 'President of the council of ministers until the grand duke\'s flight; then '
         'in the provisional government with Guerrazzi (recorded in X1029)', '部长会议主席至大公出走；其后与圭拉齐同在临时政府（记于X1029）', ';'.join((W, WB)), PR),
        (HOG, PM, 'Giovanni Baldasseroni', '乔万尼·巴尔达塞罗尼', 1849, 1859, '', '27.7.1849–26.4.1859', 'President of the council of ministers after the restoration; in '
         'office after the statute was revoked (1852)', '复辟后之部长会议主席；宪章废除（1852年）后仍在任', ';'.join((W, WB)), PR)]:
    add(TUS, role, title, en, zh, s, e, wiki, ws, xe, xz, src=src, cert=cert)

# --- Parma: 13 legacy rows (enwiki "Duke of Parma"; WorldStatesmen "Italian States P–V": Parma)
for name, old, s, e, wiki, ws, xe, xz, kw in [
        ('Pier Luigi Farnese', 1545, 1545, 1547, '16.9.1545–10.9.1547', '=', 'Murdered at Piacenza', '于皮亚琴察遇刺', {}),
        ('Ottavio Farnese', 1547, 1550, 1586, '9.11.1549–18.9.1586', '25.2.1550–18.9.1586', 'Restored by Julius III (25 February 1550); duke of Parma only until Piacenza '
         'was returned (15 September 1556); his first months in 1547–1548 are a separate row', '尤利乌斯三世复立（1550年2月25日）；至皮亚琴察归还（1556年9月15日）前仅为帕尔马公爵；'
         '其1547—1548年之数月另列一行', {}),
        ('Alessandro Farnese', 1586, 1586, 1592, '18.9.1586–3.12.1592', '=', 'Governor of the Spanish Netherlands; his son Ranuccio governed Parma as regent',
         '西属尼德兰总督；其子拉努乔摄政帕尔马', {}),
        ('Ranuccio I Farnese', 1592, 1592, 1622, '3.12.1592–5.3.1622', '=', '', '', {}),
        ('Odoardo Farnese', 1622, 1622, 1646, '5.3.1622–11.9.1646', '=', 'Under regents to 1629', '至1629年由摄政辅政', {}),
        ('Ranuccio II Farnese', 1646, 1646, 1694, '11.9.1646–11.12.1694', '=', 'Under regents to 1648', '至1648年由摄政辅政', {}),
        ('Francesco Farnese', 1694, 1694, 1727, '11.12.1694–26.2.1727', '=', '', '', {}),
        ('Antonio Farnese', 1727, 1727, 1731, '26.2.1727–20.1.1731', '=', 'The last Farnese duke', '法尔内塞家族末代公爵', {}),
        ('Charles I', 1731, 1731, 1736, '26.2.1731–3.10.1735', '29.12.1731–28.4.1736', 'Charles of Bourbon, son of Elisabeth Farnese; king of Naples from 1734 (Charles VII); '
         'the regency and the Austrian occupation held the duchy from Antonio\'s death to 29 December 1731', '波旁的卡洛斯，伊丽莎白·法尔内塞之子；1734年起为那不勒斯国王（查理七世）；'
         '自安东尼奥卒至1731年12月29日由摄政与奥地利占领据有公国', {}),
        ('Philip', 1748, 1749, 1765, '18.10.1748–18.7.1765', '3.2.1749–18.7.1765', 'Granted the duchies by the Treaty of Aix-la-Chapelle (18 October 1748); arrived 9 March 1749',
         '亚琛条约（1748年10月18日）授以两公国；1749年3月9日抵达', {}),
        ('Ferdinand I', 1765, 1765, 1802, '18.7.1765–9.10.1802', '=', 'Under French military governors from 1796', '1796年起在法国军事总督治下', {})]:
    chk(PAR, name, old, s, e, wiki, ws, xe, xz, **kw)
for name, s in (('Charles VI', 1735), ('Maria Theresa', 1740)):
    dele(PAR, name, s, 'inside the gap 1736–1749 (D3 a): the Habsburgs governed Parma and Piacenza as dukes of Milan (WorldStatesmen); listed on P02217 and recorded')
for role, title, en, zh, s, e, wiki, ws, xe, xz, cert in [
        (MON, DUKE, 'Ottavio Farnese', '奥塔维奥·法尔内塞', 1547, 1548, '', '10.9.1547–1.1548', 'Held Parma for a few months after his father\'s murder before Paul III '
         'installed a papal governor', '其父遇刺后据帕尔马数月，保罗三世遂置教廷总督', PR),
        (REG, RGT, 'Ranuccio Farnese', '拉努乔·法尔内塞', 1586, 1592, '', '18.9.1586–3.12.1592', 'Governed for his absent father Alessandro, captain-general in the Netherlands '
         '(enwiki "Duchy of Parma and Piacenza")', '为远在尼德兰任总司令之父亚历山德罗理政（英文维基“帕尔马与皮亚琴察公国”）', C),
        (REG, RGT, 'Cardinal Odoardo Farnese', '枢机奥多阿尔多·法尔内塞', 1622, 1626, '', '5.3.1622–21.2.1626', 'Regent for his nephew Duke Odoardo',
         '为其侄奥多阿尔多公爵摄政', PR),
        (REG, RGT, 'Margherita Aldobrandini', '玛格丽塔·阿尔多布兰迪尼', 1626, 1629, '', '21.2.1626–8.1629', 'Regent for her son Odoardo', '为其子奥多阿尔多摄政', PR),
        (REG, RGT, 'Margherita de\' Medici', '玛格丽塔·德·美第奇', 1646, 1648, '', '11.9.1646–1648', 'Regent for her son Ranuccio II with Cardinal Francesco Maria Farnese '
         '(enwiki "Duchy of Parma and Piacenza": two years)', '与枢机弗朗切斯科·马里亚·法尔内塞共为其子拉努乔二世摄政（英文维基“帕尔马与皮亚琴察公国”：两年）', C),
        (REG, RGT, 'Dorothea Sophie of Neuburg', '诺伊堡的多罗特娅·索菲', 1731, 1732, '', '29.12.1731–9.10.1732', 'Regent for her grandson Charles until his arrival',
         '至其孙卡洛斯抵达前为之摄政', PR),
        (REG, RGT, 'Guillaume du Tillot', '纪尧姆·迪蒂约', 1765, 1771, '', '18.7.1765–7.9.1771', 'First minister, regent for the young Ferdinand (WorldStatesmen); dismissed in 1771',
         '首席大臣，为年幼之斐迪南摄政（WorldStatesmen）；1771年免职', PR)]:
    add(PAR, role, title, en, zh, s, e, wiki, ws, xe, xz, cert=cert)

# --- Savoyard Sicily: 1 legacy row
chk(SSIC, 'Victor Amadeus II', 1713, 1713, 1720, '1713–1720', '21.12.1713–2.8.1718', 'WorldStatesmen ends his rule at the Spanish invasion and the Treaty of London '
    '(1718); he kept the title and the garrisons until the handover (1720)', 'WorldStatesmen以西班牙入侵与伦敦条约（1718年）为其统治之终；其保有称号与驻军至交接（1720年）')

# --- Bourbon Naples: 3 legacy rows; Bourbon Sicily: 2 legacy rows (enwiki "List of Neapolitan monarchs", "List of Sicilian monarchs"; WorldStatesmen: Two Sicilies)
chk(BNAP, 'Charles VII', 1735, 1734, 1759, '2.6.1734–6.10.1759', '=', 'Charles III of Spain from 1759; under the regency of Montemar and Salas to 1738 (WorldStatesmen)',
    '1759年起为西班牙查理三世；至1738年由蒙特马尔与萨拉斯摄政（WorldStatesmen）')
chk(BNAP, 'Ferdinand IV', 1759, 1759, 1806, '6.10.1759–23.1.1799; 13.6.1799–30.3.1806', '6.10.1759–23.1.1799; 23.6.1799–1.3.1806', 'The Neapolitan Republic held '
    'Naples January–June 1799 while he reigned from Palermo (inside the span)', '1799年1—6月那不勒斯共和国据那不勒斯，其自巴勒莫在位（在时段内）')
chk(BNAP, 'Ferdinand IV', 1815, 1815, 1816, '22.5.1815–8.12.1816', '=', 'Ferdinand I of the Two Sicilies from 8 December 1816', '1816年12月8日起为两西西里之斐迪南一世')
add(BNAP, REG, RGT, 'Bernardo Tanucci', '贝尔纳多·塔努奇', 1759, 1767, '', '6.10.1759–12.1.1767', 'Head of the regency council for the minor Ferdinand IV, then his chief '
    'minister to 1776 (enwiki "Bernardo Tanucci")', '年幼之斐迪南四世之摄政会议首脑，后任首席大臣至1776年（英文维基“贝尔纳多·塔努奇”）')
chk(BSIC, 'Charles V', 1735, 1735, 1759, '1735–1759', '15.5.1734–5.10.1759', 'WorldStatesmen counts him from his claim in 1734; crowned at Palermo 3 July 1735',
    'WorldStatesmen自其1734年主张起算；1735年7月3日于巴勒莫加冕')
chk(BSIC, 'Ferdinand III', 1759, 1759, 1816, '1759–1816', '5.10.1759–8.12.1816', 'Ferdinand IV of Naples; vicars-general 1812–1814 and 1815–1816',
    '即那不勒斯之斐迪南四世；1812—1814年与1815—1816年有代理总督')
for s, e, ws in ((1812, 1814, '16.1.1812–4.7.1814'), (1815, 1816, '15.5.1815–24.3.1816')):
    add(BSIC, REG, RGT, 'Francis, Duke of Calabria', '卡拉布里亚公爵弗朗切斯科', s, e, '', ws, 'Vicar-general with the royal powers, appointed under British pressure; later '
        'Francis I of the Two Sicilies', '受英国压力受命、握有王权之代理总督；后为两西西里之弗朗切斯科一世')

# --- Milan: P00685 restored (D4 a), French Milan (D4 a), Spanish and Austrian Milan (D5 a) (enwiki "List of dukes of Milan"; WorldStatesmen: Lombardy (Milan))
add(MIL, MON, DUKE, 'Massimiliano Sforza', '马西米利亚诺·斯福尔扎', 1512, 1515, '16.6.1512–5.10.1515', '29.12.1512–5.10.1515', 'The Holy League\'s lieutenants governed Milan from '
    '20 June to 29 December 1512 in his name', '1512年6月20日至12月29日神圣同盟之副将以其名义治理米兰', src=SWA)
add(MIL, MON, DUKE, 'Francesco II Sforza', '弗朗切斯科二世·斯福尔扎', 1521, 1535, '4.4.1522–24.10.1535', '19.11.1521–1.11.1535', 'Girolamo Morone acted for him until his '
    'entry (April 1522); in Cremona during the imperial occupation of Milan (1526–1529)', '至其入城（1522年4月）由吉罗拉莫·莫罗内代行；帝国军占领米兰期间（1526—1529年）居克雷莫纳', src=SWA)
add(FMIL, MON, DUKE, 'Louis XII', '路易十二', 1499, 1512, '6.10.1499–20.6.1512', '6.9.1499–6.2.1500; 17.4.1500–16.6.1512', 'King of France; Ludovico Sforza held Milan again '
    'February–April 1500', '法国国王；1500年2—4月卢多维科·斯福尔扎复据米兰', src=SWA)
add(FMIL, MON, DUKE, 'Francis I', '弗朗索瓦一世', 1515, 1521, '11.10.1515–20.11.1521', '5.10.1515–19.11.1521', 'King of France', '法国国王', src=SWA)
for title, en, zh, s, e, wiki, ws, xe, xz, cert in [
        (DUKE, 'Charles V', '查理五世', 1535, 1540, '', '2.11.1535–11.10.1540', 'The emperor held the duchy as a vacant imperial fief and governed it through governors (WorldStatesmen: '
         'imperial rule)', '皇帝以空缺之帝国采邑据有公国，经总督治理（WorldStatesmen：帝国统治）', PR),
        (DUKE, 'Philip I', '腓力一世', 1540, 1598, '11.10.1540–13.9.1598', '11.10.1540–16.1.1556', 'Philip II of Spain from 1556; WorldStatesmen lists "the kings of Spain" from 1556',
         '1556年起为西班牙腓力二世；WorldStatesmen自1556年列为“西班牙诸王”', C),
        (DUKE, 'Philip II', '腓力二世', 1598, 1621, '13.9.1598–31.3.1621', '', 'Philip III of Spain', '即西班牙腓力三世', C),
        (DUKE, 'Philip III', '腓力三世', 1621, 1665, '31.3.1621–17.9.1665', '', 'Philip IV of Spain', '即西班牙腓力四世', C),
        (DUKE, 'Charles I', '查理一世', 1665, 1700, '17.9.1665–1.11.1700', '', 'Charles II of Spain', '即西班牙查理二世', C),
        (DUKE, 'Philip V', '腓力五世', 1700, 1706, '1.11.1700–7.3.1714', '1.11.1700–26.9.1706', 'Philip V of Spain; the enwiki list runs him to Rastatt (1714), but the Austrians '
         'held Milan from 26 September 1706', '即西班牙腓力五世；英文维基列表计至拉施塔特条约（1714年），然奥军自1706年9月26日据米兰', C),
        (DUKE, 'Charles II', '查理二世', 1706, 1733, '7.3.1714–20.10.1740', '26.9.1706–11.12.1733', 'Emperor Charles VI; the Habsburg claimant held Milan from 1706, confirmed at '
         'Rastatt (1714)', '即皇帝查理六世；哈布斯堡王位主张者自1706年据米兰，拉施塔特条约（1714年）确认', C),
        (DUKE, 'Charles II', '查理二世', 1736, 1740, '7.3.1714–20.10.1740', '7.9.1736–20.10.1740', 'Emperor Charles VI, after the Franco-Sardinian occupation',
         '即皇帝查理六世，法国—撒丁占领之后', C),
        (DUCH, 'Maria Theresa', '玛丽亚·特蕾莎', 1740, 1780, '20.10.1740–29.11.1780', '20.10.1740–16.12.1745; 20.3.1746–29.11.1780', 'The Spanish interim junta held Milan '
         'December 1745 – March 1746', '1745年12月—1746年3月西班牙临时委员会据米兰', C),
        (DUKE, 'Joseph I', '约瑟夫一世', 1780, 1790, '29.11.1780–20.2.1790', '', 'Emperor Joseph II', '即皇帝约瑟夫二世', C),
        (DUKE, 'Leopold I', '利奥波德一世', 1790, 1792, '20.2.1790–1.3.1792', '', 'Emperor Leopold II', '即皇帝利奥波德二世', C),
        (DUKE, 'Francis II', '弗朗茨二世', 1792, 1796, '1.3.1792–15.5.1796', '1.3.1792–9.5.1796', 'Emperor Francis II', '即皇帝弗朗茨二世', C)]:
    if ws == '':
        add(SMIL, MON, title, en, zh, s, e, wiki, None, xe, xz, src=SWBR, cert=cert)
    else:
        add(SMIL, MON, title, en, zh, s, e, wiki, ws, xe, xz, src=SWBR if wiki else ';'.join((W, WA, BR)), cert=cert)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows over every span; legacy rows replaced
OLD = (TUS, PAR, SSIC, BNAP, BSIC)
ALL = (TUS, PAR, SSIC, BNAP, BSIC, FMIL, SMIL)
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
SRC = {TUS: SWB, PAR: SWB, SSIC: SWB, BNAP: SWB, BSIC: SWB, FMIL: SWBR, SMIL: SWBR, MIL: SWAB}
SPANS = {pid_: [(int(s['start']), int(s['end'])) for s in d.spans(pid_)] for pid_ in ALL}
SPANS[MIL] = [(1512, 1515), (1521, 1535)]
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])

# government type (V24: changes at phase starts)
for pid_, val, s, e, nen, nzh in [
        (TUS, 'gov.mon.absolute', 1532, 1801, 'Hereditary duke and grand duke; the Senate of Forty-Eight and the Council of Two Hundred of 1532 kept in form only',
         '世袭公爵与大公；1532年之四十八人元老院与二百人议会徒具形式'),
        (TUS, 'gov.mon.absolute', 1814, 1848, 'The restored grand duke ruling through his ministers', '复辟之大公经其大臣施政'),
        (TUS, 'gov.mon.constitutional', 1848, 1852, 'The statute of 15 February 1848: a senate and an elected general council, ministers responsible to them',
         '1848年2月15日宪章：参议院与民选总议会，大臣对其负责'),
        (TUS, 'gov.mon.absolute', 1852, 1859, 'The statute revoked (6 May 1852)', '宪章废除（1852年5月6日）'),
        (PAR, 'gov.mon.absolute', 1545, 1548, 'Hereditary duke under papal investiture', '教廷册封之世袭公爵'),
        (PAR, 'gov.mon.absolute', 1550, 1736, 'Hereditary Farnese dukes, then Charles of Bourbon', '世袭之法尔内塞诸公爵，继为波旁的卡洛斯'),
        (PAR, 'gov.mon.absolute', 1749, 1802, 'The Bourbon dukes with their first ministers', '波旁诸公爵及其首席大臣'),
        (SSIC, 'gov.mon', 1713, 1720, 'A king with a viceroy and the Sicilian parliament', '设总督与西西里议会之国王'),
        (BNAP, 'gov.mon.absolute', 1734, 1806, 'The Bourbon king with his secretaries of state; the parliament no longer summoned', '波旁国王及其国务秘书；议会不再召集'),
        (BNAP, 'gov.mon.absolute', 1815, 1816, 'The restored king', '复辟之国王'),
        (BSIC, 'gov.mon', 1735, 1812, 'A king at Naples (to 1798) with a viceroy and the Sicilian parliament', '驻那不勒斯（至1798年）之国王，设总督与西西里议会'),
        (BSIC, 'gov.mon.constitutional', 1812, 1816, 'The constitution of 1812: a two-chamber parliament, ministers responsible to it', '1812年宪法：两院议会，大臣对其负责'),
        (FMIL, 'gov.mon', 1499, 1512, 'The king of France as duke, ruling through a lieutenant and the Senate of Milan', '法王以公爵身份经副将与米兰元老院施政'),
        (FMIL, 'gov.mon', 1515, 1521, 'The king of France as duke, ruling through a lieutenant and the Senate', '法王以公爵身份经副将与元老院施政'),
        (SMIL, 'gov.mon', 1535, 1733, 'The duke ruling through a governor, the Senate and the secret council', '公爵经总督、元老院与枢密会议施政'),
        (SMIL, 'gov.mon', 1736, 1796, 'The duke ruling through a governor or plenipotentiary; the Senate to 1786', '公爵经总督或全权大臣施政；元老院至1786年'),
        (MIL, 'gov.mon', 1512, 1515, 'The Sforza duke under Swiss protection', '瑞士保护下之斯福尔扎公爵'),
        (MIL, 'gov.mon', 1521, 1535, 'The Sforza duke under imperial protection', '帝国保护下之斯福尔扎公爵')]:
    A(pid_, 'government_type', val, '', s, e, nen, nzh)

# religion
for pid_ in ALL + (MIL,):
    for a_, b_ in SPANS[pid_]:
        A(pid_, 'religion', 'rel.catholicism', 'official', a_, b_, 'Catholic Christianity', '天主教')
A(TUS, 'religion', 'rel.judaism', 'minor', 1532, 1801, 'Jewish communities, above all at Livorno under the Livornine charters (1591–1593)', '犹太社群，尤以利沃诺依利沃诺特许状（1591—1593年）者为著', cert=PR)
A(TUS, 'religion', 'rel.judaism', 'minor', 1814, 1859, 'Jewish communities of Livorno, Florence and Pisa', '利沃诺、佛罗伦萨与比萨之犹太社群', cert=PR)
A(SMIL, 'religion', 'rel.judaism', 'minor', 1535, 1597, 'Jewish communities of Cremona, Lodi and Pavia until the expulsion of 1597', '克雷莫纳、洛迪与帕维亚之犹太社群，至1597年驱逐', cert=PR)

# ethnic groups
for pid_, val, role, s, e, nen, nzh, cert in [
        (TUS, 'eth.italian', 'ruling', 1532, 1737, 'The Medici and the Florentine patriciate', '美第奇家族与佛罗伦萨贵族', C),
        (TUS, 'eth.french', 'ruling', 1737, 1765, 'Francis Stephen\'s Lorrainer regents (Craon, Richecourt) beside the Tuscan magistracies', '弗朗索瓦·艾蒂安之洛林摄政（克拉翁、里舍库尔），兼托斯卡纳官署', PR),
        (TUS, 'eth.austrian_german', 'ruling', 1765, 1801, 'The Habsburg-Lorraine grand dukes with Tuscan ministers', '哈布斯堡—洛林诸大公及托斯卡纳大臣', PR),
        (TUS, 'eth.austrian_german', 'ruling', 1814, 1859, 'The Habsburg-Lorraine grand dukes with Tuscan ministers', '哈布斯堡—洛林诸大公及托斯卡纳大臣', PR),
        (TUS, 'eth.italian', 'majority', 1532, 1801, 'Tuscans', '托斯卡纳人', C), (TUS, 'eth.italian', 'majority', 1814, 1859, 'Tuscans', '托斯卡纳人', C),
        (PAR, 'eth.italian', 'ruling', 1545, 1548, 'The Farnese', '法尔内塞家族', C), (PAR, 'eth.italian', 'ruling', 1550, 1731, 'The Farnese', '法尔内塞家族', C),
        (PAR, 'eth.spaniard', 'ruling', 1731, 1736, 'Charles of Bourbon\'s Spanish court', '波旁的卡洛斯之西班牙宫廷', PR),
        (PAR, 'eth.spaniard', 'ruling', 1749, 1802, 'The Bourbon infantes with French ministers (Du Tillot)', '波旁诸王子及法国籍大臣（迪蒂约）', PR),
        (PAR, 'eth.italian', 'majority', 1545, 1548, 'Emilians', '艾米利亚人', C), (PAR, 'eth.italian', 'majority', 1550, 1736, 'Emilians', '艾米利亚人', C),
        (PAR, 'eth.italian', 'majority', 1749, 1802, 'Emilians', '艾米利亚人', C),
        (SSIC, 'eth.italian', 'ruling', 1713, 1720, 'The Savoyard king and his Piedmontese officials', '萨伏依国王及其皮埃蒙特官员', C),
        (SSIC, 'eth.italian', 'majority', 1713, 1720, 'Sicilians', '西西里人', PR),
        (BNAP, 'eth.spaniard', 'ruling', 1734, 1759, 'Charles of Bourbon\'s Spanish court and ministers (Montealegre), with Tanucci', '波旁的卡洛斯之西班牙宫廷与大臣（蒙特阿莱格雷），兼塔努奇', C),
        (BNAP, 'eth.italian', 'ruling', 1759, 1806, 'The Neapolitan-born king and his ministers', '那不勒斯出生之国王及其大臣', PR),
        (BNAP, 'eth.italian', 'ruling', 1815, 1816, 'The Neapolitan Bourbons', '那不勒斯波旁家族', PR),
        (BNAP, 'eth.italian', 'majority', 1734, 1806, 'Neapolitans and the peoples of the southern provinces', '那不勒斯人与南部诸省之民', C),
        (BNAP, 'eth.italian', 'majority', 1815, 1816, 'Neapolitans and the peoples of the southern provinces', '那不勒斯人与南部诸省之民', C),
        (BSIC, 'eth.spaniard', 'ruling', 1735, 1759, 'Charles of Bourbon\'s Spanish court', '波旁的卡洛斯之西班牙宫廷', PR),
        (BSIC, 'eth.italian', 'ruling', 1759, 1816, 'The Neapolitan Bourbons with Sicilian and Neapolitan officials', '那不勒斯波旁家族及西西里与那不勒斯官员', PR),
        (BSIC, 'eth.italian', 'majority', 1735, 1816, 'Sicilians', '西西里人', PR),
        (FMIL, 'eth.french', 'ruling', 1499, 1512, 'The French king, his lieutenants and garrisons, with Milanese senators', '法国国王及其副将与驻军，兼米兰元老', C),
        (FMIL, 'eth.french', 'ruling', 1515, 1521, 'The French king, his lieutenants and garrisons, with Milanese senators', '法国国王及其副将与驻军，兼米兰元老', C),
        (FMIL, 'eth.italian', 'majority', 1499, 1512, 'Lombards', '伦巴第人', C), (FMIL, 'eth.italian', 'majority', 1515, 1521, 'Lombards', '伦巴第人', C),
        (SMIL, 'eth.spaniard', 'ruling', 1535, 1706, 'The Spanish kings, governors and garrison, with the Milanese patriciate in the Senate', '西班牙诸王、总督与驻军，兼元老院之米兰贵族', C),
        (SMIL, 'eth.austrian_german', 'ruling', 1706, 1733, 'The Habsburg emperor and his governors', '哈布斯堡皇帝及其总督', C),
        (SMIL, 'eth.austrian_german', 'ruling', 1736, 1796, 'The Habsburg rulers and their governors and plenipotentiaries', '哈布斯堡统治者及其总督与全权大臣', C),
        (SMIL, 'eth.italian', 'majority', 1535, 1733, 'Lombards', '伦巴第人', C), (SMIL, 'eth.italian', 'majority', 1736, 1796, 'Lombards', '伦巴第人', C),
        (MIL, 'eth.italian', 'ruling', 1512, 1515, 'The Sforza and the Milanese nobility', '斯福尔扎家族与米兰贵族', C),
        (MIL, 'eth.italian', 'ruling', 1521, 1535, 'The Sforza and the Milanese nobility', '斯福尔扎家族与米兰贵族', C)]:
    A(pid_, 'ethnic_group', val, role, s, e, nen, nzh, cert=cert)

# languages
for pid_, val, role, s, e, nen, nzh, cert in [
        (TUS, 'lang.italian', 'official', 1532, 1801, 'Tuscan Italian of the government and the Accademia della Crusca', '政府与秕糠学会之托斯卡纳意大利语', C),
        (TUS, 'lang.latin', 'official', 1532, 1801, 'Latin of the courts and the Church', '法庭与教会之拉丁语', C),
        (TUS, 'lang.italian', 'official', 1814, 1859, 'Italian', '意大利语', C),
        (TUS, 'lang.italian', 'predominant', 1532, 1801, 'Tuscan', '托斯卡纳语', C), (TUS, 'lang.italian', 'predominant', 1814, 1859, 'Tuscan', '托斯卡纳语', C),
        (PAR, 'lang.italian', 'official', 1545, 1548, 'Italian', '意大利语', C), (PAR, 'lang.italian', 'official', 1550, 1736, 'Italian', '意大利语', C),
        (PAR, 'lang.italian', 'official', 1749, 1802, 'Italian, with French at the court', '意大利语，宫廷兼用法语', C),
        (PAR, 'lang.emilian', 'predominant', 1545, 1548, 'Emilian (Parmigiano, Piacentino)', '艾米利亚语（帕尔马方言、皮亚琴察方言）', PR),
        (PAR, 'lang.emilian', 'predominant', 1550, 1736, 'Emilian (Parmigiano, Piacentino)', '艾米利亚语（帕尔马方言、皮亚琴察方言）', PR),
        (PAR, 'lang.emilian', 'predominant', 1749, 1802, 'Emilian (Parmigiano, Piacentino)', '艾米利亚语（帕尔马方言、皮亚琴察方言）', PR),
        (SSIC, 'lang.italian', 'official', 1713, 1720, 'Italian and Latin of the administration', '行政所用之意大利语与拉丁语', PR),
        (SSIC, 'lang.sicilian', 'predominant', 1713, 1720, 'Sicilian', '西西里语', PR),
        (BNAP, 'lang.italian', 'official', 1734, 1806, 'Italian of the government and the courts', '政府与法庭之意大利语', C),
        (BNAP, 'lang.italian', 'official', 1815, 1816, 'Italian', '意大利语', C),
        (BNAP, 'lang.neapolitan', 'predominant', 1734, 1806, 'Neapolitan and the southern dialects', '那不勒斯语及南方诸方言', PR),
        (BNAP, 'lang.neapolitan', 'predominant', 1815, 1816, 'Neapolitan and the southern dialects', '那不勒斯语及南方诸方言', PR),
        (BSIC, 'lang.italian', 'official', 1735, 1816, 'Italian and Latin of the administration', '行政所用之意大利语与拉丁语', PR),
        (BSIC, 'lang.sicilian', 'predominant', 1735, 1816, 'Sicilian', '西西里语', PR),
        (FMIL, 'lang.latin', 'official', 1499, 1512, 'Latin of the Senate and the courts', '元老院与法庭之拉丁语', C),
        (FMIL, 'lang.french', 'official', 1499, 1512, 'French of the king\'s lieutenants', '国王副将之法语', PR),
        (FMIL, 'lang.latin', 'official', 1515, 1521, 'Latin of the Senate and the courts', '元老院与法庭之拉丁语', C),
        (FMIL, 'lang.lombard', 'predominant', 1499, 1512, 'Lombard (Milanese)', '伦巴第语（米兰方言）', PR), (FMIL, 'lang.lombard', 'predominant', 1515, 1521, 'Lombard (Milanese)', '伦巴第语（米兰方言）', PR),
        (SMIL, 'lang.latin', 'official', 1535, 1733, 'Latin of the Senate and the courts', '元老院与法庭之拉丁语', C),
        (SMIL, 'lang.spanish', 'official', 1535, 1706, 'Spanish of the governors and the army', '总督与军队之西班牙语', PR),
        (SMIL, 'lang.italian', 'official', 1535, 1733, 'Italian of the magistracies', '各官署之意大利语', C),
        (SMIL, 'lang.italian', 'official', 1736, 1796, 'Italian of the government', '政府之意大利语', C),
        (SMIL, 'lang.lombard', 'predominant', 1535, 1733, 'Lombard (Milanese)', '伦巴第语（米兰方言）', PR), (SMIL, 'lang.lombard', 'predominant', 1736, 1796, 'Lombard (Milanese)', '伦巴第语（米兰方言）', PR),
        (MIL, 'lang.latin', 'official', 1512, 1515, 'Latin of the Senate and the courts', '元老院与法庭之拉丁语', C), (MIL, 'lang.latin', 'official', 1521, 1535, 'Latin of the Senate and the courts', '元老院与法庭之拉丁语', C),
        (MIL, 'lang.lombard', 'majority', 1512, 1515, 'Lombard (Milanese)', '伦巴第语（米兰方言）', PR), (MIL, 'lang.lombard', 'majority', 1521, 1535, 'Lombard (Milanese)', '伦巴第语（米兰方言）', PR)]:
    A(pid_, 'language', val, role, s, e, nen, nzh, cert=cert)

# capitals (seats of the court or the governor)
for pid_, pl, s, e, nen, nzh in [
        (TUS, 'place.florence', 1532, 1801, 'Florence (Palazzo Vecchio, then the Pitti from 1560)', '佛罗伦萨（旧宫，1560年起为皮蒂宫）'),
        (TUS, 'place.florence', 1814, 1859, 'Florence (Palazzo Pitti)', '佛罗伦萨（皮蒂宫）'),
        (PAR, 'place.parma', 1545, 1548, 'Piacenza was Pier Luigi\'s residence; Parma the capital of the duchy', '皮耶尔·路易吉驻皮亚琴察；帕尔马为公国首府'),
        (PAR, 'place.parma', 1550, 1736, 'Parma; the court also resided at Piacenza', '帕尔马；宫廷亦驻皮亚琴察'),
        (PAR, 'place.parma', 1749, 1802, 'Parma (and Colorno)', '帕尔马（及科洛尔诺）'),
        (SSIC, 'place.palermo', 1713, 1720, 'Palermo, seat of the viceroy; the king resided at Turin after 1714', '巴勒莫，总督驻地；1714年后国王居都灵'),
        (BNAP, 'place.naples', 1734, 1806, 'Naples (the royal palace; Caserta and Portici as residences)', '那不勒斯（王宫；卡塞塔与波尔蒂奇为行宫）'),
        (BNAP, 'place.naples', 1815, 1816, 'Naples', '那不勒斯'),
        (BSIC, 'place.palermo', 1735, 1816, 'Palermo, seat of the viceroy and in 1799–1802 and 1806–1815 of the court', '巴勒莫，总督驻地，1799—1802与1806—1815年为宫廷所在'),
        (FMIL, 'place.milan', 1499, 1512, 'Milan', '米兰'), (FMIL, 'place.milan', 1515, 1521, 'Milan', '米兰'),
        (SMIL, 'place.milan', 1535, 1733, 'Milan, seat of the governor (the Castello and the Palazzo Ducale)', '米兰，总督驻地（城堡与公爵宫）'),
        (SMIL, 'place.milan', 1736, 1796, 'Milan, seat of the governor', '米兰，总督驻地'),
        (MIL, 'place.milan', 1512, 1515, 'Milan', '米兰'), (MIL, 'place.milan', 1521, 1535, 'Milan; Cremona in 1526–1529', '米兰；1526—1529年为克雷莫纳')]:
    A(pid_, 'capital', pl, 'seat', s, e, nen, nzh)

# ------------------------------------------------------------------ 6. names, relations, unions
for pid_, typ, en, zh, s, e, nen, nzh in [
        (TUS, 'official', 'Grand Duchy of Tuscany', '托斯卡纳大公国', 1569, 1801, 'Magnus Ducatus Etruriae (Granducato di Toscana) from Pius V\'s bull', '庇护五世诏书起称托斯卡纳大公国'),
        (PAR, 'official', 'Duchy of Parma, Piacenza and Guastalla', '帕尔马、皮亚琴察与瓜斯塔拉公国', 1749, 1802, 'With Guastalla from the Treaty of Aix-la-Chapelle', '亚琛条约后兼有瓜斯塔拉'),
        (SMIL, 'alternative', 'State of Milan', '米兰邦', 1535, 1733, 'Stato di Milano, the usual name of the Spanish and Austrian duchy', '米兰邦，西属与奥属公国之常称'),
        (SMIL, 'alternative', 'State of Milan', '米兰邦', 1736, 1796, 'Stato di Milano', '米兰邦'),
        (SMIL, 'historiographic', 'Austrian Lombardy', '奥属伦巴第', 1706, 1733, 'The duchy under the Austrian Habsburgs', '奥地利哈布斯堡家族治下之公国'),
        (SMIL, 'historiographic', 'Austrian Lombardy', '奥属伦巴第', 1736, 1796, 'The duchy (with Mantua from 1745) under the Austrian Habsburgs', '奥地利哈布斯堡家族治下之公国（1745年起兼曼托瓦）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

d.delete_relation(MIL, FRA, 'merged_into', '1499', reason='French Milan is a polity (D4 a)', source=SWA)
d.delete_relation(NAPS, BNAP, 'succeeded_by', '', reason='the year set: P00877 starts in 1734 (D1 a)', source=SWB)
d.delete_relation(TUS, ITA_K, 'merged_into', '1860', reason='the year left empty: Tuscany ends in 1859 (D2 a), annexed in 1860 (V10)', source=SWB)
REL = [((MIL, FMIL, 'succeeded_by'), dict(start='1499', certainty=C, source=SWA, note_en='Louis XII\'s conquest (September 1499)', note_zh='路易十二征服（1499年9月）')),
       ((MIL, FMIL, 'succeeded_by'), dict(start='1515', certainty=C, source=SWA, note_en='Marignano (1515)', note_zh='马里尼亚诺之战（1515年）')),
       ((MIL, SMIL, 'succeeded_by'), dict(start='1535', certainty=C, source=SWBR, note_en='The duchy devolved to Charles V on Francesco II Sforza\'s death', note_zh='弗朗切斯科二世·斯福尔扎卒，公国归查理五世')),
       ((NAPS, BNAP, 'succeeded_by'), dict(start='1734', certainty=C, source=SWB, note_en='Charles of Bourbon\'s conquest (R2; D1 a)', note_zh='波旁之卡洛斯征服（R2；D1 a）')),
       ((TUS, ITA_K, 'merged_into'), dict(certainty=C, source=SWB, note_en='Annexed after the plebiscite of March 1860; the polity ends in 1859 (D2 a), so the year is left empty (V10)',
                                          note_zh='1860年3月公投后并入；本政体止于1859年（D2 a），故年份留空（V10）')),
       ((PAR, PAP, 'split_from'), dict(start='1545', certainty=C, source=SWB, note_en='Created by Paul III from lands of the Papal States (taken from Milan in 1512)',
                                       note_zh='保罗三世以教宗国之地（1512年取自米兰）所立')),
       ((PAR, FREP, 'merged_into'), dict(start='1802', certainty=C, source=SWB, note_en='French administration from 1802, annexed to the Empire in 1808 (nominal end)',
                                         note_zh='1802年起为法国治理，1808年并入帝国（名义终止）'))]
for args, kw in REL:
    d.add_relation(*args, **kw)

U1 = d.add_union('France and Milan (Louis XII and Francis I)', '法兰西—米兰联合（路易十二与弗朗索瓦一世）',
                 [(FMIL, 1499, 1512, 'Louis XII, duke of Milan', '米兰公爵路易十二'), (FRA, 1499, 1512, 'Louis XII', '路易十二'),
                  (FMIL, 1515, 1521, 'Francis I, duke of Milan', '米兰公爵弗朗索瓦一世'), (FRA, 1515, 1521, 'Francis I', '弗朗索瓦一世')],
                 source=SWA, note_en='The kings of France were dukes of Milan, ruling it through lieutenants and the Senate of Milan.',
                 note_zh='法国诸王兼米兰公爵，经副将与米兰元老院治理。')
U2 = d.add_union('Milan under the Spanish crowns', '西班牙诸王冠治下之米兰',
                 [(SMIL, 1535, 1540, 'Charles V held the duchy as emperor and king', '查理五世以皇帝兼国王据有公国'), (CAS, 1535, 1540, 'Charles V', '查理五世'),
                  (ARA, 1535, 1540, 'Charles V', '查理五世'),
                  (SMIL, 1556, 1706, 'The kings of Spain, dukes of Milan', '西班牙诸王兼米兰公爵'), (CAS, 1556, 1706, 'The kings of Spain', '西班牙诸王'),
                  (ARA, 1556, 1706, 'The kings of Spain, kings of Aragon', '西班牙诸王兼阿拉贡国王')],
                 source=SWBR, note_en='Milan shared its duke with the Spanish crowns from Charles V (1535–1540) and from Philip\'s accession in Spain (1556) until the Austrian '
                 'conquest (1706), administered through the Council of Italy.', note_zh='米兰自查理五世（1535—1540年）及腓力于西班牙即位（1556年）起与西班牙诸王冠共主，至奥地利征服（1706年），'
                 '由意大利御前会议管辖。')
U3 = d.add_union('Parma and Naples (Charles of Bourbon)', '帕尔马—那不勒斯联合（波旁的卡洛斯）',
                 [(PAR, 1734, 1736, 'Charles I of Parma', '帕尔马之查理一世'), (BNAP, 1734, 1736, 'Charles VII of Naples', '那不勒斯之查理七世')],
                 source=SWB, note_en='Charles of Bourbon kept Parma after conquering Naples until he handed the duchies to the Habsburgs (1736).',
                 note_zh='波旁的卡洛斯征服那不勒斯后仍据帕尔马，至将两公国交予哈布斯堡家族（1736年）。')
U4 = d.add_union('Tuscany and the Empire (Francis I)', '托斯卡纳—帝国联合（弗朗茨一世）',
                 [(TUS, 1745, 1765, 'Francis Stephen, grand duke', '大公弗朗索瓦·艾蒂安'), (HRE, 1745, 1765, 'Emperor Francis I', '皇帝弗朗茨一世')],
                 source=SWB, note_en='The grand duke was elected emperor in 1745 and ruled Tuscany through a regency council until his death.',
                 note_zh='大公于1745年当选皇帝，经摄政会议治理托斯卡纳至其卒。')
assert (U1, U2, U3, U4) == ('U0107', 'U0108', 'U0109', 'U0110'), (U1, U2, U3, U4)
for uid, pid_, s, e, nen, nzh in [
        ('U0028', SMIL, 1706, 1733, 'Milan under Charles VI (the Habsburg claimant, then emperor)', '查理六世治下之米兰（哈布斯堡王位主张者，继为皇帝）'),
        ('U0028', SMIL, 1736, 1796, 'Milan under the Austrian Habsburgs', '奥地利哈布斯堡家族治下之米兰')]:
    d.add_union_member(uid, pid_, s, e, nen, nzh, source=SWBR)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs_, p, py, pen, pzh, **kw):
    return M(a, ay, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, pen, pzh, **{**G, **kw})
RF = 'Republic of Florence'
TUSE = ('the grand duchy without Lucca, Massa, Piombino and the Presidi; estimate', '大公国，不含卢卡、马萨、皮翁比诺与驻军国；估计')
PARE = ('Parma and Piacenza; estimate', '帕尔马与皮亚琴察；估计')
PARG = ('Parma, Piacenza and Guastalla; estimate', '帕尔马、皮亚琴察与瓜斯塔拉；估计')
NAPE = ('the mainland kingdom with the Presidi to 1801; estimate (Cliopatria "Kingdom of Naples (Napoleonic)" draws Naples and Sicily together, 92.4 for 1762–1798)',
        '大陆王国，1801年前兼驻军国；估计（Cliopatria“Kingdom of Naples (Napoleonic)”将那不勒斯与西西里合绘，1762—1798年为9.24万）')
ISL = ('the island with Pantelleria and the small islands; estimate', '本岛及潘泰莱里亚与诸小岛；估计')
MILE = ('the state of Milan; estimate', '米兰邦；估计')
MEAS = {
  TUS: [MG(12.04, 1540, RF, '1507–1546', 0.6, 1551, 'the census of 1551 in the Florentine state', '1551年佛罗伦萨国家户口统计'),
        MG(20.11, 1580, RF, '1556–1599', 0.75, 1600, 'about 1600, with Siena', '约1600年，含锡耶纳'),
        MG(19.73, 1650, RF, '1600–1708', 0.7, 1650, 'after the plague of 1630–1631', '1630—1631年瘟疫之后'),
        MG(19.61, 1720, RF, '1709–1733', 0.85, 1720, 'about 1720', '约1720年'),
        MG(19.85, 1737, RF, '1734–1737', 0.9, 1745, 'about 1745', '约1745年'),
        M(20, 1780, *TUSE, 1.0, 1780, 'about 1780', '约1780年'),
        M(20, 1795, *TUSE, 1.1, 1795, 'about 1795', '约1795年'),
        M(22, 1830, 'with Piombino, Elba and the Presidi from 1815; estimate', '1815年起含皮翁比诺、厄尔巴与驻军国；估计', 1.4, 1830, 'about 1830', '约1830年'),
        MG(24.63, 1848, 'Grand Duchy of Tuscany', '1848', 1.75, 1850, 'about 1850, with Lucca', '约1850年，含卢卡'),
        M(24.6, 1855, 'with Lucca from 1847; estimate', '1847年起含卢卡；估计', 1.8, 1857, 'about 1857 (enwiki: about 1,815,000 in the 19th century)', '约1857年（英文维基：19世纪约181.5万）')],
  PAR: [M(5.9, 1546, *PARE, 0.25, 1546, 'about 1546', '约1546年'),
        M(5.9, 1580, *PARE, 0.28, 1580, 'about 1580', '约1580年'),
        M(5.9, 1620, *PARE, 0.31, 1620, 'about 1620, before the plague of 1630', '约1620年，1630年瘟疫之前'),
        M(5.9, 1670, *PARE, 0.27, 1660, 'after the plague and the wars', '瘟疫与战争之后'),
        M(5.9, 1720, *PARE, 0.3, 1720, 'about 1720', '约1720年'),
        M(5.9, 1733, *PARE, 0.32, 1733, 'about 1733', '约1733年'),
        M(6.2, 1760, *PARG, 0.33, 1760, 'about 1760', '约1760年'),
        M(6.2, 1785, *PARG, 0.37, 1795, 'WorldStatesmen: 370,000 in 1795', 'WorldStatesmen：1795年37万'),
        M(6.2, 1800, *PARG, 0.38, 1800, 'about 1800', '约1800年')],
  SSIC: [M(25.6, 1715, *ISL, 1.14, 1714, 'the count of 1714', '1714年计数')],
  BNAP: [M(69.3, 1745, *NAPE, 3.3, 1740, 'about 1740', '约1740年'),
         M(69.3, 1780, *NAPE, 4.5, 1780, 'about 1780', '约1780年'),
         M(69, 1800, *NAPE, 4.9, 1800, 'about 1800', '约1800年'),
         M(69, 1815, 'the mainland kingdom; estimate', '大陆王国；估计', 5.0, 1815, 'about 1815', '约1815年')],
  BSIC: [M(25.6, 1745, *ISL, 1.25, 1747, 'about 1747', '约1747年'),
         M(25.6, 1780, *ISL, 1.45, 1780, 'about 1780', '约1780年'),
         M(25.6, 1805, *ISL, 1.66, 1798, 'the census of 1798', '1798年户口统计'),
         M(25.6, 1814, *ISL, 1.7, 1814, 'about 1814', '约1814年')],
  FMIL: [MG(33.69, 1500, 'Duchy of Milan', '1497–1501', 1.2, 1500, 'about 1500', '约1500年'),
         M(22, 1518, 'without the Ticino valleys, Parma and Piacenza; estimate', '不含提契诺诸谷、帕尔马与皮亚琴察；估计', 1.0, 1518, 'about 1518', '约1518年')],
  SMIL: [MG(17.55, 1536, 'Duchy of Milan', '1534–1539', 0.9, 1545, 'after the wars and plagues of the 1520s', '1520年代战争与瘟疫之后'),
         M(16.5, 1580, *MILE, 1.2, 1580, 'about 1580', '约1580年'),
         M(16.5, 1615, *MILE, 1.25, 1620, 'about 1620', '约1620年'),
         M(16.5, 1660, *MILE, 0.9, 1640, 'after the plague of 1630', '1630年瘟疫之后'),
         M(16.5, 1703, *MILE, 1.1, 1700, 'about 1700', '约1700年'),
         M(13, 1720, 'after the cessions to Savoy (1707); estimate', '割让萨伏依（1707年）之后；估计', 1.0, 1720, 'about 1720', '约1720年'),
         M(14.5, 1760, 'after the cessions of 1738 and 1743, with Mantua from 1745; estimate', '1738与1743年割让之后，1745年起含曼托瓦；估计', 1.1, 1760, 'about 1760', '约1760年'),
         M(14.5, 1790, 'with Mantua; estimate', '含曼托瓦；估计', 1.15, 1790, 'WorldStatesmen: 1,154,000 in 1790 (Duchy of Milan)', 'WorldStatesmen：1790年115.4万（米兰公国）')],
  MIL: [M(20, 1513, 'without the Ticino valleys, Parma and Piacenza; estimate', '不含提契诺诸谷、帕尔马与皮亚琴察；估计', 0.9, 1513, 'about 1513', '约1513年'),
        MG(17.55, 1530, 'Duchy of Milan', '1529–1533', 0.85, 1530, 'after the wars and the plague of 1524', '战争与1524年瘟疫之后')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    rows_ = [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
    return [r for r in rows_ if r[0] in PH[MIL]] if pid == MIL else rows_
OURS = set()
for pid_ in ALL + (MIL,):
    if pid_ != MIL and any(r['scope_id'] == pid_ for r in d.t['measures']):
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

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Battle of Novara (1500)', '诺瓦拉之战（1500年）', 'evt.battle', 1500, 1500, [(FMIL, 'party', ''), (FRA, 'party', '')],
     'Ludovico Sforza, back in Milan since February, was betrayed by his Swiss mercenaries and captured by the French (April 1500).', '二月复入米兰之卢多维科·斯福尔扎为其瑞士雇佣兵所卖，被法军俘获（1500年4月）。',
     dict(source=SWA, wikidata='Q4871919')),
    ('War of the League of Cambrai', '康布雷同盟战争', 'evt.war', 1508, 1516, [(FMIL, 'party', EN_), (MIL, 'party', ST_), (VEN, 'party', ''), (PAP, 'party', ''), (FRA, 'party', ''), (ARA, 'party', '')],
     'The league against Venice (1508) turned into the Holy League against France (1511), which drove the French from Milan (1512); the French returned after Marignano (1515).',
     '对威尼斯之同盟（1508年）转为对法国之神圣同盟（1511年），逐法军出米兰（1512年）；马里尼亚诺之战后法军复返（1515年）。', dict(source=SWA, wikidata='Q636365')),
    ('Battle of Novara (1513)', '诺瓦拉之战（1513年）', 'evt.battle', 1513, 1513, [(MIL, 'party', ''), (FRA, 'party', '')],
     'The Swiss defending Massimiliano Sforza routed the French army sent to recover Milan (6 June 1513).', '保卫马西米利亚诺·斯福尔扎之瑞士军击溃来复米兰之法军（1513年6月6日）。',
     dict(source=SWA, wikidata='Q661940')),
    ('Battle of Marignano', '马里尼亚诺之战', 'evt.battle', 1515, 1515, [(FMIL, 'party', ST_), (MIL, 'affected', EN_), (FRA, 'party', '')],
     'Francis I defeated the Swiss defending Milan (13–14 September 1515); Massimiliano Sforza surrendered the castle on 5 October.', '弗朗索瓦一世击败保卫米兰之瑞士军（1515年9月13—14日）；马西米利亚诺·斯福尔扎于10月5日交出城堡。',
     dict(source=SWA, wikidata='Q330')),
    ('Italian War of 1521–1526', '1521—1526年意大利战争', 'evt.war', 1521, 1526, [(FMIL, 'affected', EN_), (MIL, 'party', ST_), (FRA, 'party', ''), (HRE, 'party', ''), (CAS, 'party', ''), (PAP, 'party', '')],
     'Charles V and Leo X drove the French from Milan for Francesco II Sforza (November 1521); Bicocca (1522) and Pavia (1525) followed.', '查理五世与利奥十世为弗朗切斯科二世·斯福尔扎逐法军出米兰（1521年11月）；继有比科卡（1522年）与帕维亚（1525年）之战。',
     dict(source=SWA, wikidata='Q698281')),
    ('Battle of Bicocca', '比科卡之战', 'evt.battle', 1522, 1522, [(MIL, 'party', ''), (FRA, 'party', '')],
     'The imperial and Milanese army under Prospero Colonna defeated the French and the Swiss north of Milan (27 April 1522).', '普罗斯佩罗·科隆纳率帝国与米兰军于米兰北击败法军与瑞士军（1522年4月27日）。',
     dict(source=SWA, wikidata='Q683341')),
    ('Battle of Pavia', '帕维亚之战', 'evt.battle', 1525, 1525, [(MIL, 'party', ''), (FRA, 'party', ''), (CAS, 'party', '')],
     'The imperial army destroyed the French army besieging Pavia and captured Francis I (24 February 1525).', '帝国军歼灭围帕维亚之法军并俘弗朗索瓦一世（1525年2月24日）。',
     dict(source=SWA, wikidata='Q63468')),
    ('War of the League of Cognac', '科涅克同盟战争', 'evt.war', 1526, 1530, [(MIL, 'party', ''), (FRA, 'party', ''), (VEN, 'party', ''), (PAP, 'party', ''), (FLOR, 'party', ''), (CAS, 'party', '')],
     'Francesco II Sforza joined France, Venice, Florence and Clement VII against Charles V; the imperial army took the castle of Milan (1526) and sacked Rome (1527).',
     '弗朗切斯科二世·斯福尔扎联合法国、威尼斯、佛罗伦萨与克雷芒七世对抗查理五世；帝国军取米兰城堡（1526年）并劫掠罗马（1527年）。', dict(source=SWA, wikidata='Q1429256')),
    ('Treaty of Cambrai (1529)', '康布雷和约（1529年）', 'evt.treaty', 1529, 1529, [(MIL, 'affected', ''), (FRA, 'party', ''), (CAS, 'party', '')],
     'The Ladies\' Peace (3 August 1529): Francis I gave up his claims to Milan and Naples; Charles V reinstated Francesco II Sforza at Bologna (December 1529).',
     '贵妇和约（1529年8月3日）：弗朗索瓦一世放弃对米兰与那不勒斯之主张；查理五世于博洛尼亚复立弗朗切斯科二世·斯福尔扎（1529年12月）。', dict(source=SWA, wikidata='Q14043328')),
    ('Devolution of Milan to Charles V', '米兰归于查理五世', 'evt.annexation', 1535, 1535, [(MIL, 'affected', EN_), (SMIL, 'party', ST_), (HRE, 'party', '')],
     'Francesco II Sforza died without heirs (1 November 1535) and Charles V took the duchy as a vacant imperial fief, governed by Antonio de Leyva.', '弗朗切斯科二世·斯福尔扎无嗣而卒（1535年11月1日），查理五世以空缺之帝国采邑收取公国，由安东尼奥·德莱瓦治理。',
     dict(source=SWBR)),
    ('Battle of Montemurlo', '蒙泰穆尔洛之战', 'evt.battle', 1537, 1537, [(TUS, 'party', '')],
     'Cosimo I\'s troops defeated the Florentine exiles under Filippo Strozzi (1 August 1537), securing the new duke.', '科西莫一世之军击败菲利波·斯特罗齐率领之佛罗伦萨流亡者（1537年8月1日），新公爵地位遂稳。',
     dict(source=SWB, wikidata='Q2889368')),
    ('Assassination of Pier Luigi Farnese', '皮耶尔·路易吉·法尔内塞遇刺', 'evt.assassination', 1547, 1547, [(PAR, 'affected', '')],
     'Nobles of Piacenza in league with Ferrante Gonzaga, governor of Milan, murdered the duke (10 September 1547); imperial troops occupied Piacenza.',
     '皮亚琴察贵族与米兰总督费兰特·贡扎加勾结，刺杀公爵（1547年9月10日）；帝国军占皮亚琴察。', dict(source=SWB)),
    ('Italian War of 1551–1559', '1551—1559年意大利战争', 'evt.war', 1551, 1559, [(TUS, 'party', ''), (SMIL, 'party', ''), (PAR, 'party', ''), (FRA, 'party', ''), (SIENA, 'party', '')],
     'Henry II fought Charles V and Philip II in Italy: the War of Parma (1551–1552), the war of Siena (1552–1559) won by Cosimo I, ended at Cateau-Cambrésis.',
     '亨利二世于意大利对查理五世与腓力二世作战：帕尔马战争（1551—1552年），科西莫一世取胜之锡耶纳战争（1552—1559年），止于卡托—康布雷齐和约。', dict(source=SWB, wikidata='Q2524228')),
    ('Battle of Marciano', '马尔恰诺之战', 'evt.battle', 1554, 1554, [(TUS, 'party', ''), (SIENA, 'affected', '')],
     'The Florentine-imperial army defeated Piero Strozzi\'s French and Sienese army (2 August 1554), opening the way to the siege of Siena.', '佛罗伦萨—帝国联军击败皮耶罗·斯特罗齐之法国与锡耶纳军（1554年8月2日），遂围锡耶纳。',
     dict(source=SWB, wikidata='Q2628768')),
    ('Italian plague of 1629–1631', '1629—1631年意大利鼠疫', 'evt.epidemic', 1629, 1631, [(SMIL, 'affected', PH_), (TUS, 'affected', ''), (PAR, 'affected', ''), (VEN, 'affected', ''), (MAN, 'affected', '')],
     'Brought by the armies of the Mantuan war, the plague killed about half of Milan\'s people and a quarter or more of northern Italy\'s.', '随曼托瓦战争之军队而来，米兰人口约半数、北意大利人口四分之一以上死于此疫。',
     dict(source=SWBR, wikidata='Q3307987')),
    ('Wars of Castro', '卡斯特罗战争', 'evt.war', 1641, 1649, [(PAR, 'party', ''), (PAP, 'party', ''), (TUS, 'party', ''), (VEN, 'party', ''), (MOD, 'party', '')],
     'Urban VIII seized the Farnese duchy of Castro; Parma with Venice, Tuscany and Modena fought the papacy (1641–1644); in the second war Innocent X razed Castro (1649).',
     '乌尔班八世夺取法尔内塞家族之卡斯特罗公国；帕尔马与威尼斯、托斯卡纳、摩德纳对教廷作战（1641—1644年）；第二次战争中英诺森十世夷平卡斯特罗（1649年）。', dict(source=SWB, wikidata='Q7970865')),
    ('Treaty of Vienna (1738)', '维也纳条约（1738年）', 'evt.treaty', 1738, 1738, [(BNAP, 'party', ''), (BSIC, 'party', ''), (TUS, 'affected', ''), (SMIL, 'affected', ''), (AUS, 'party', ''), (FRA, 'party', ''), (SAV, 'party', '')],
     'The peace ending the War of the Polish Succession (18 November 1738): Naples and Sicily to Charles of Bourbon, Parma to Austria, Tuscany to Francis Stephen, Novara and Tortona to Savoy.',
     '结束波兰王位继承战争之和约（1738年11月18日）：那不勒斯与西西里归波旁的卡洛斯，帕尔马归奥地利，托斯卡纳归弗朗索瓦·艾蒂安，诺瓦拉与托尔托纳归萨伏依。', dict(source=SWBR, wikidata='Q699271')),
    ('Battle of Velletri', '韦莱特里之战', 'evt.battle', 1744, 1744, [(BNAP, 'party', ''), (AUS, 'party', '')],
     'Charles of Bourbon\'s Neapolitan and Spanish army repulsed the Austrian attempt on Naples (August 1744).', '波旁的卡洛斯之那不勒斯与西班牙军击退奥地利进攻那不勒斯之图（1744年8月）。',
     dict(source=SWB, wikidata='Q2280582')),
    ('Treaty of Aix-la-Chapelle (1748)', '亚琛条约（1748年）', 'evt.treaty', 1748, 1748, [(SMIL, 'party', ''), (AUS, 'party', ''), (FRA, 'party', ''), (CAS, 'party', ''), (SAV, 'party', '')],
     'The peace ending the War of the Austrian Succession (18 October 1748) left Milan to Austria and gave Parma, Piacenza and Guastalla to the Infante Philip.',
     '结束奥地利王位继承战争之和约（1748年10月18日）：米兰仍归奥地利，帕尔马、皮亚琴察与瓜斯塔拉予腓力王子。', dict(source=SWBR, wikidata='Q156086')),
    ('Leopoldine Code', '利奥波德法典', 'evt.reform', 1786, 1786, [(TUS, 'party', '')],
     'Peter Leopold\'s penal reform (30 November 1786) abolished the death penalty and torture in Tuscany, the first state to do so.', '彼得·利奥波德之刑法改革（1786年11月30日）于托斯卡纳废除死刑与酷刑，为首个如此之国。',
     dict(source=SWB, wikidata='Q3682158')),
    ('French occupation of Parma (1796)', '法国占领帕尔马（1796年）', 'evt.invasion', 1796, 1796, [(PAR, 'affected', PH_), (FREP, 'party', '')],
     'Bonaparte\'s army entered the duchy (May 1796); Duke Ferdinand bought an armistice and kept his throne under French military governors.', '波拿巴之军入公国（1796年5月）；斐迪南公爵以赔款换取停战，在法国军事总督治下保有王位。',
     dict(source=SWB)),
    ('Battle of Lodi', '洛迪之战', 'evt.battle', 1796, 1796, [(SMIL, 'affected', EN_), (FREP, 'party', ''), (AUS, 'party', '')],
     'Bonaparte forced the bridge at Lodi (10 May 1796); the Austrians abandoned Lombardy and the French entered Milan on 15 May.', '波拿巴强攻洛迪桥（1796年5月10日）；奥军弃伦巴第，法军5月15日入米兰。',
     dict(source=SWA, wikidata='Q900945')),
    ('French conquest of Naples (1798–1799)', '法国征服那不勒斯（1798—1799年）', 'evt.invasion', 1798, 1799, [(BNAP, 'affected', PH_), (BSIC, 'affected', PH_), (FREP, 'party', '')],
     'Ferdinand IV\'s march on Rome failed; Championnet\'s army invaded the kingdom, the court fled to Palermo (December 1798) and the French took Naples (January 1799).',
     '斐迪南四世进军罗马失败；尚皮奥内之军入侵王国，宫廷避往巴勒莫（1798年12月），法军取那不勒斯（1799年1月）。', dict(source=SWB)),
    ('Neapolitan Republic (1799)', '那不勒斯共和国（1799年）', 'evt.revolution', 1799, 1799, [(BNAP, 'affected', '')],
     'The Neapolitan (Parthenopean) Republic, proclaimed under French protection (23 January 1799), fell to Cardinal Ruffo\'s Sanfedisti in June; under a year (I3, X1024).',
     '法国保护下宣告之那不勒斯（帕尔泰诺佩）共和国（1799年1月23日），六月为鲁福枢机之圣信军所灭；不足一年（I3，X1024）。', dict(source=SWB)),
    ('Treaty of Lunéville', '吕内维尔条约', 'evt.treaty', 1801, 1801, [(TUS, 'affected', EN_), (FREP, 'party', ''), (AUS, 'party', ''), (HRE, 'party', '')],
     'The peace between France and the emperor (9 February 1801) deposed Ferdinand III of Tuscany in favour of the Bourbon-Parma line (the Kingdom of Etruria).',
     '法国与皇帝之和约（1801年2月9日）废黜托斯卡纳之斐迪南三世，改予波旁—帕尔马一系（伊特鲁里亚王国）。', dict(source=SWB, wikidata='Q156447')),
    ('Treaty of Aranjuez (1801)', '阿兰胡埃斯条约（1801年）', 'evt.treaty', 1801, 1801, [(PAR, 'affected', ''), (TUS, 'affected', ''), (FREP, 'party', ''), (CAS, 'party', '')],
     'France and Spain agreed (21 March 1801) that Parma would pass to France on Duke Ferdinand\'s death and that his son Louis would be king of Etruria.',
     '法国与西班牙议定（1801年3月21日）：斐迪南公爵卒后帕尔马归法国，其子路易为伊特鲁里亚国王。', dict(source=SWB, wikidata='Q3179531')),
    ('Invasion of Naples (1806)', '入侵那不勒斯（1806年）', 'evt.invasion', 1806, 1806, [(BNAP, 'affected', EN_), (FEMP, 'party', '')],
     'Masséna\'s army conquered the mainland kingdom for Joseph Bonaparte; the court fled to Palermo again (January–February 1806) and Gaeta fell in July.',
     '马塞纳之军为约瑟夫·波拿巴征服大陆王国；宫廷再避巴勒莫（1806年1—2月），加埃塔七月陷落。', dict(source=SWB, wikidata='Q16931955')),
    ('Sicilian Constitution of 1812', '1812年西西里宪法', 'evt.constitution', 1812, 1812, [(BSIC, 'party', PH_), (UK, 'party', '')],
     'Under Lord William Bentinck\'s pressure Ferdinand III made his son vicar-general (January 1812) and the parliament adopted a constitution on the British model (July 1812).',
     '在威廉·本廷克勋爵压力下，斐迪南三世立其子为代理总督（1812年1月），议会通过仿英国之宪法（1812年7月）。', dict(source=SWB)),
    ('Neapolitan War', '那不勒斯战争', 'evt.war', 1815, 1815, [(BNAP, 'party', ST_), (AUS, 'party', '')],
     'Murat\'s war on Austria ended at Tolentino (2–3 May 1815) and the Convention of Casalanza (20 May), which restored Ferdinand IV.', '缪拉对奥地利之战止于托伦蒂诺（1815年5月2—3日）与卡萨兰扎协定（5月20日），斐迪南四世复位。',
     dict(source=SWB, wikidata='Q298864')),
    ('Revolutions of 1848 in the Italian states', '1848年意大利诸邦革命', 'evt.revolution', 1848, 1849, [(TUS, 'party', PH_), (PAP, 'party', ''), (TSIC, 'party', ''), (ITA_K, 'party', ''), (MOD, 'party', '')],
     'Risings from Palermo (January 1848) forced constitutions in Naples, Tuscany, Piedmont and the Papal States; Sardinia\'s war with Austria and the republics of Rome and Venice followed.',
     '巴勒莫起义（1848年1月）后，那不勒斯、托斯卡纳、皮埃蒙特与教宗国被迫立宪；继有撒丁对奥战争与罗马、威尼斯之共和国。', dict(source=SWB, wikidata='Q1400365')),
    ('Second Italian War of Independence', '第二次意大利独立战争', 'evt.war', 1859, 1859, [(TUS, 'affected', EN_), (ITA_K, 'party', ''), (AUS, 'party', ''), (MOD, 'affected', '')],
     'France and Sardinia fought Austria (April–July 1859); the rulers of Tuscany, Modena and Parma left their states, whose provisional governments sought union with Sardinia.',
     '法国与撒丁对奥地利作战（1859年4—7月）；托斯卡纳、摩德纳与帕尔马之统治者出走，其临时政府寻求并入撒丁。', dict(source=SWB, wikidata='Q540978'))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop('source', W), **kw))
LINKS = [('E04543', TUS, 'affected', PH_, 'Francis Stephen received Tuscany', '弗朗索瓦·艾蒂安得托斯卡纳'),
         ('E05198', SMIL, 'party', '', 'Philip II kept Milan', '腓力二世保有米兰'),
         ('E03445', TUS, 'party', '', 'The galleys of the Order of Saint Stephen in the Holy League fleet', '神圣同盟舰队中之圣斯德望骑士团桨帆船'),
         ('E04047', TUS, 'party', '', 'Tuscan troops on the imperial side from 1631', '1631年起托斯卡纳军站在帝国一方'),
         ('E04047', SMIL, 'party', '', 'Milan the base of the Spanish Road and the Valtellina wars', '米兰为西班牙之路与瓦尔泰利纳战争之基地'),
         ('E04047', PAR, 'party', '', 'Odoardo Farnese\'s war against Spain (1635–1637)', '奥多阿尔多·法尔内塞对西班牙之战（1635—1637年）'),
         ('E05201', SMIL, 'party', '', 'Spanish Milan besieged Casale', '西属米兰围卡萨莱'),
         ('E05146', MIL, 'party', '', 'Francesco II Sforza reinstated', '弗朗切斯科二世·斯福尔扎复立'),
         ('E04249', SMIL, 'party', PH_, 'Milan held for Philip V until Prince Eugene took it for the Habsburg claimant (1706)', '米兰为腓力五世而守，至欧根亲王为哈布斯堡王位主张者取之（1706年）'),
         ('E05204', SMIL, 'affected', PH_, 'The victory opened Milan to Prince Eugene', '此胜为欧根亲王打开米兰'),
         ('E04558', SMIL, 'affected', '', 'Milan confirmed to Charles VI', '米兰确认归查理六世'),
         ('E04557', SSIC, 'party', ST_, 'Sicily given to Victor Amadeus II', '西西里予维托里奥·阿梅迪奥二世'),
         ('E05575', SSIC, 'party', '', 'The Spanish invasion of Sicily (1718)', '西班牙入侵西西里（1718年）'),
         ('E05205', SSIC, 'affected', EN_, 'Sicily exchanged for Sardinia', '以西西里换撒丁'),
         ('E05577', SMIL, 'affected', EN_, 'The Franco-Sardinian occupation of Milan (1733)', '法国—撒丁占领米兰（1733年）'),
         ('E05577', BNAP, 'party', ST_, 'Charles of Bourbon\'s conquest of Naples', '波旁的卡洛斯征服那不勒斯'),
         ('E05577', BSIC, 'party', ST_, 'Charles of Bourbon\'s conquest of Sicily', '波旁的卡洛斯征服西西里'),
         ('E05577', PAR, 'affected', '', 'Parma assigned to the Habsburgs by the preliminaries (1735)', '预备条约以帕尔马归哈布斯堡家族（1735年）'),
         ('E05579', BNAP, 'party', ST_, 'The kingdom of Charles VII', '查理七世之王国'),
         ('E05579', BSIC, 'party', ST_, 'The kingdom of Charles V of Sicily', '西西里查理五世之王国'),
         ('E05578', BNAP, 'party', '', 'Montemar\'s victory for Charles of Bourbon', '蒙特马尔为波旁的卡洛斯之胜'),
         ('E04127', SMIL, 'party', '', 'Milan occupied by the Spanish (1745–1746) and recovered', '米兰为西班牙所占（1745—1746年）后收复'),
         ('E04127', BNAP, 'party', '', 'Naples on the Spanish side (Velletri, 1744)', '那不勒斯站在西班牙一方（韦莱特里，1744年）'),
         ('E04225', TUS, 'affected', '', 'Piombino, Elba and the Presidi added to Tuscany', '皮翁比诺、厄尔巴与驻军国增予托斯卡纳'),
         ('E04225', BNAP, 'affected', '', 'Ferdinand IV confirmed in Naples', '斐迪南四世于那不勒斯获确认'),
         ('E04225', BSIC, 'affected', '', 'Ferdinand III confirmed', '斐迪南三世获确认'),
         ('E04595', TUS, 'affected', ST_, 'The fall of Napoleon restored the grand duke', '拿破仑倒台，大公复位')]
for eid, pid_, role, mk, nen, nzh in LINKS:
    d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=W)

# ------------------------------------------------------------------ 9. flags (§7c, strict): none recorded; see notes/scripts/s275_flag_check.py

# ------------------------------------------------------------------ 10. administrations (W10): occupations and client states on the polities' land
AD = []
for kw in [
        dict(name_en='Papal Parma and imperial Piacenza (1548–1550)', name_zh='教廷之帕尔马与帝国之皮亚琴察（1548—1550年）', type='colony', start=1548, end=1550,
             admin_polity_ids=f'{PAP};{SMIL}', native_polity_id=PAR, present_day_codes='ITA', certainty=C, source=SWB,
             note_en='After Pier Luigi Farnese\'s murder Paul III governed Parma through Camillo Orsini (January 1548 – February 1550) and Ferrante Gonzaga held Piacenza for '
             'Charles V until 1556 (recorded; D3 a).',
             note_zh='皮耶尔·路易吉·法尔内塞遇刺后，保罗三世经卡米洛·奥尔西尼治理帕尔马（1548年1月—1550年2月），费兰特·贡扎加为查理五世据皮亚琴察至1556年（另行记录；D3 a）。'),
        dict(name_en='Franco-Sardinian Milan (1733–1736)', name_zh='法国—撒丁之米兰（1733—1736年）', type='military_occupation', start=1733, end=1736,
             admin_polity_ids=f'{SAV};{FRA}', native_polity_id=SMIL, present_day_codes='ITA', certainty=C, source=SWA,
             note_en='Charles Emmanuel III, promised Milan by France (Treaty of Turin, 1733), occupied the duchy and governed it through a provisional junta (January 1734 – '
             '7 September 1736) until the preliminaries of Vienna returned it to Charles VI.',
             note_zh='法国许以米兰（都灵条约，1733年）之卡洛·埃马努埃莱三世占领公国，经临时委员会治理（1734年1月—1736年9月7日），至维也纳预备条约归还查理六世。'),
        dict(name_en='Habsburg Parma and Piacenza (1736–1749)', name_zh='哈布斯堡之帕尔马与皮亚琴察（1736—1749年）', type='colony', start=1736, end=1749,
             admin_polity_ids=SMIL, native_polity_id=PAR, present_day_codes='ITA', certainty=C, source=SWBR,
             note_en='Charles VI and Maria Theresa held the duchies as dukes of Milan (WorldStatesmen: "the dukes of Milan", 28 April 1736 – 3 February 1749), with a Spanish '
             'occupation in 1745–1746, until the Infante Philip took possession under the Treaty of Aix-la-Chapelle (recorded; D3 a).',
             note_zh='查理六世与玛丽亚·特蕾莎以米兰公爵身份据有两公国（WorldStatesmen：“米兰诸公爵”，1736年4月28日—1749年2月3日），1745—1746年为西班牙所占，至腓力王子依亚琛条约'
             '接管（另行记录；D3 a）。'),
        dict(name_en='Spanish Sicily (1718–1720)', name_zh='西班牙之西西里（1718—1720年）', type='military_occupation', start=1718, end=1720,
             admin_polity_ids=CAS, present_day_codes='ITA', certainty=C, source=SWB,
             note_en='Philip V\'s army landed in July 1718 and held Palermo and most of the island against the Savoyard garrisons and the Austrian army until the Treaty of '
             'The Hague (1720).',
             note_zh='腓力五世之军于1718年7月登陆，据巴勒莫及全岛大部，与萨伏依驻军及奥军相持，至海牙条约（1720年）。'),
        dict(name_en='Kingdom of Etruria (1801–1807)', name_zh='伊特鲁里亚王国（1801—1807年）', type='client_state', start=1801, end=1807,
             admin_polity_ids=f'{FREP};{FEMP}', native_polity_id=TUS, present_day_codes='ITA', wikidata='Q223793', certainty=C, source=SWB,
             note_en='Tuscany as the kingdom Bonaparte created for Louis of Bourbon-Parma and his son under the regency of Maria Luisa (T3, recorded in X1024); annexed to France '
             'in 1807–1808.',
             note_zh='托斯卡纳为波拿巴为波旁—帕尔马的路易及其子（玛丽亚·路易莎摄政）所立之王国（T3，记于X1024）；1807—1808年并入法国。'),
        dict(name_en='French administration of Parma and Piacenza (1802–1808)', name_zh='法国之帕尔马与皮亚琴察管理（1802—1808年）', type='military_occupation', start=1802,
             end=1808, admin_polity_ids=f'{FREP};{FEMP}', native_polity_id=PAR, present_day_codes='ITA', certainty=C, source=SWB,
             note_en='The general administrator Moreau de Saint-Méry governed the duchies after Duke Ferdinand\'s death until their annexation as the department of Taro (1808).',
             note_zh='斐迪南公爵卒后由总管莫罗·德圣梅里治理两公国，至其并为塔罗省（1808年）。'),
        dict(name_en='Napoleonic Kingdom of Naples (1806–1815)', name_zh='拿破仑之那不勒斯王国（1806—1815年）', type='client_state', start=1806, end=1815,
             admin_polity_ids=FEMP, native_polity_id=BNAP, present_day_codes='ITA', certainty=C, source=SWB,
             note_en='Joseph Bonaparte (1806–1808) and Joachim Murat (1808–1815), installed by Napoleon (T3, recorded in X1024), held the mainland while the Bourbons kept Sicily.',
             note_zh='拿破仑所立之约瑟夫·波拿巴（1806—1808年）与若阿基姆·缪拉（1808—1815年）据大陆，波旁家族保有西西里（T3，记于X1024）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 11. records (exclusions.csv)
XS = []
for name_en, name_zh, s, e, outcome, rel, src, ren, rzh in [
        ('Papal and Habsburg rule in Parma and Piacenza', '帕尔马与皮亚琴察之教廷与哈布斯堡统治', 1548, 1749, 'i1', PAR, SWBR,
         'Tested (S275, D3 a): the gaps in P00793 — Paul III\'s governor ruled Parma and the emperor\'s governor of Milan Piacenza after Pier Luigi\'s murder (January 1548 – '
         'February 1550), and the Habsburgs governed both duchies as dukes of Milan (28 April 1736 – 3 February 1749, WorldStatesmen), with a Spanish occupation in 1745–1746 (I1). '
         'The land is an administration.',
         '已检验（S275，D3 a）：P00793之中断——皮耶尔·路易吉遇刺后，保罗三世之总督治帕尔马，皇帝之米兰总督治皮亚琴察（1548年1月—1550年2月）；哈布斯堡家族以米兰公爵身份'
         '治理两公国（1736年4月28日—1749年2月3日，WorldStatesmen），1745—1746年为西班牙所占（I1）。其地列为行政区。'),
        ('Duchy of Massa and Carrara (after 1530)', '马萨与卡拉拉公国（1530年后）', 1530, 1829, 'i5_v3', HRE, SWA,
         'Tested (S275, screening C093, D6 a): the Malaspina and Cybo-Malaspina marquisate, principality (1568) and duchy (1664) of Massa and Carrara, an imperial fief whose '
         'rulers held their investiture from the emperor and aligned with the Empire and Spain; it made no war or treaties of its own after 1530 (I5 V3). Inherited by the Este '
         'of Modena (1829).',
         '已检验（S275，筛选C093，D6 a）：马拉斯皮纳与奇博—马拉斯皮纳家族之马萨与卡拉拉侯国、亲王国（1568年）与公国（1664年），为帝国采邑，其统治者受皇帝册封，追随帝国与西班牙；'
         '1530年后无自身之战争与条约（I5 V3）。1829年由摩德纳之埃斯特家族继承。'),
        ('Duchy of Mirandola (after 1530)', '米兰多拉公国（1530年后）', 1530, 1708, 'i5_v3', HRE, SWA,
         'Tested (S275, C093, D6 a): the Pico lordship, principality (1596) and duchy (1619) of Mirandola and Concordia, an imperial fief. Galeotto II held it with French '
         'garrisons and subsidies and withstood Julius III\'s siege (1551–1552) as France\'s client in the war of Parma, then returned to the imperial side; its wars were '
         'its protectors\' (I5 V3; D6 b would add 1533–1559). Confiscated by the emperor (1708) and sold to Modena (1711).',
         '已检验（S275，C093，D6 a）：皮科家族之米兰多拉与孔科尔迪亚领地、亲王国（1596年）与公国（1619年），为帝国采邑。加莱奥托二世以法国驻军与津贴据之，于帕尔马战争中作为'
         '法国之附庸抵御尤利乌斯三世之围（1551—1552年），后复归帝国一方；其战争皆为保护者之战争（I5 V3；D6 b将增1533—1559年）。1708年为皇帝没收，1711年售予摩德纳。'),
        ('Guastalla and the Gonzaga cadet states (Sabbioneta, Bozzolo, Novellara, Castiglione) and Correggio', '瓜斯塔拉与贡扎加家族诸支系领地（萨比奥内塔、博佐洛、诺韦拉拉、'
         '卡斯蒂廖内）及科雷焦', 1530, 1773, 'i5_v3', HRE, SWA,
         'Tested (S275, C093, carried from S267; D6 a): the imperial fiefs of the Gonzaga branches — the county and duchy (1621) of Guastalla (to 1746), Vespasiano Gonzaga\'s '
         'Sabbioneta (duchy 1577, to 1591), Bozzolo, the county of Novellara (to 1728), the marquisate and principality of Castiglione (to 1773) — and the counts and princes of '
         'Correggio (to 1634): their lords served the Empire and Spain (Ferrante Gonzaga was governor of Milan) and made no war or treaties of their own after 1530 (I5 V3).',
         '已检验（S275，C093，自S267转来；D6 a）：贡扎加诸支系之帝国采邑——瓜斯塔拉伯国与公国（1621年，至1746年），韦斯帕夏诺·贡扎加之萨比奥内塔（1577年为公国，至1591年），'
         '博佐洛，诺韦拉拉伯国（至1728年），卡斯蒂廖内侯国与亲王国（至1773年）——及科雷焦诸伯爵与亲王（至1634年）：其领主效力于帝国与西班牙（费兰特·贡扎加任米兰总督），'
         '1530年后无自身之战争与条约（I5 V3）。'),
        ('Principality of Piombino (after 1530)', '皮翁比诺亲王国（1530年后）', 1530, 1801, 'i2_t1', CAS, SWB,
         'Tested (S275, C093, D6 a): the Appiani lordship and principality (1594) of Piombino, an imperial fief under Spanish suzerainty (WorldStatesmen: from 1509); Spain '
         'occupied it (1548–1552, 1603–1611, 1628–1634), reserved garrisons at Piombino and Scarlino and the fortification of Elba by the Treaty of London (1557), and from 1735 '
         'Naples held the suzerainty: its defence and external relations were Spain\'s (I2 T1). Ceded by Naples (1801) and annexed by France (1803).',
         '已检验（S275，C093，D6 a）：阿皮亚尼家族之皮翁比诺领地与亲王国（1594年），为西班牙宗主权下之帝国采邑（WorldStatesmen：1509年起）；西班牙曾占领之（1548—1552、1603—1611、'
         '1628—1634年），依伦敦条约（1557年）保留皮翁比诺与斯卡尔利诺驻军及厄尔巴设防权，1735年起宗主权归那不勒斯：其防务与对外关系属西班牙（I2 T1）。1801年那不勒斯放弃，1803年'
         '并入法国。'),
        ('Duchy of Castro', '卡斯特罗公国', 1537, 1649, 'i1', PAR, SWA,
         'Tested (S275, C093, D6 a): Paul III\'s duchy for Pier Luigi Farnese in the Papal States (31 October 1537), held by the dukes of Parma from 1545 as a papal fief and '
         'governed with their state; the Wars of Castro were fought by Parma; razed and re-annexed by the papacy (1649) (I1: part of the Farnese state).',
         '已检验（S275，C093，D6 a）：保罗三世于教宗国内为皮耶尔·路易吉·法尔内塞所立之公国（1537年10月31日），1545年起由帕尔马公爵作为教廷采邑据有，与其国家一并治理；卡斯特罗'
         '战争由帕尔马进行；1649年为教廷夷平并收回（I1：法尔内塞国家之一部）。'),
        ('Republic of Cospaia', '科斯帕亚共和国', 1440, 1826, 'non_polity', None, ';'.join((W, LS)),
         'Tested (S275, C093, D6 a): a strip of about 3.3 km² left out of the Florentine-papal border treaty (1440), whose 250 or so inhabitants recognised no authority; it had '
         'no government, army or legal system beyond a council of family heads (enwiki), so it was not a state; divided between Tuscany and the Papal States (1826).',
         '已检验（S275，C093，D6 a）：佛罗伦萨与教廷边界条约（1440年）遗漏之约3.3平方公里狭长地带，约250居民不承认任何权威；除家长会议外无政府、军队或法律体系（英文维基），'
         '故非国家；1826年由托斯卡纳与教宗国瓜分。')]:
    kw = dict(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), region_id=SE, outcome=outcome, source=src, reason_en=ren, reason_zh=rzh)
    if rel:
        kw['related_polity_id'] = rel
    XS.append(d.add_exclusion(**kw))

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (TUS, 'Republic of Florence', 'part', 'Q148540', 'Snapshots 1532–1737 (12.0 to 20.1 thousand km²): Cliopatria keeps the republic\'s name for the Medici duchy and grand duchy, '
         'shared with P00509 (to 1532)', '快照1532—1737年（1.20万至2.01万平方公里）：Cliopatria沿用共和国之名绘美第奇公国与大公国，与P00509（至1532年）共用'),
        (TUS, 'Grand Duchy of Tuscany', 'part', 'Q154849', 'Snapshots 1797–1847 drawn at about 1 thousand km² (an artefact), 1848 at 24.6; no layer for 1738–1796 or after 1848',
         '快照1797—1847年约绘为1千平方公里（图层误差），1848年为2.46万；1738—1796年及1848年后无图层'),
        (FMIL, 'Duchy of Milan', 'part', 'Q153529', 'Snapshot 1497–1501 (33.7 thousand km²), shared with P00685; no layer for 1502–1525', '快照1497—1501年（3.37万平方公里），与P00685共用；1502—1525年无图层'),
        (SMIL, 'Duchy of Milan', 'part', 'Q153529', 'Snapshot 1534–1539 (17.6 thousand km²), shared with P00685; later drawn in the "(Spanish Empire)" and "(Habsburg Monarchy)" composites',
         '快照1534—1539年（1.76万平方公里），与P00685共用；其后绘入“(Spanish Empire)”与“(Habsburg Monarchy)”复合图层'),
        (BNAP, 'Kingdom of Naples (Napoleonic)', 'part', '', 'Snapshots 1762–1805 (91.3–92.4 thousand km²) draw the Bourbon Naples and Sicily together under this name, then the '
         'Napoleonic kingdom', '快照1762—1805年（9.13万至9.24万平方公里）以此名合绘波旁那不勒斯与西西里，其后为拿破仑王国'),
        (BSIC, 'Kingdom of Naples (Napoleonic)', 'part', '', 'Snapshots 1762–1805 draw Sicily with Naples under this name', '快照1762—1805年以此名将西西里与那不勒斯合绘'),
        (SSIC, 'House of Savoy', 'part', 'Q200229', 'Snapshots 1713–1717 draw Sicily within the Savoyard composite (67.3 thousand km²)', '快照1713—1717年将西西里绘入萨伏依复合图层（6.73万平方公里）')]:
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
SMW = g('C', 'Wars without decisive result.', '战事无决定性结果。')
NOW = g('D', 'No army of weight; neutral or occupied.', '无足轻重之军力；中立或被占领。')
GOV = g('C', 'Governors and a senate under a distant duke.', '远方公爵之总督与元老院。')
ABS = g('C', 'A small absolute court.', '小型专制宫廷。')
OCC = g('D', 'Government under foreign occupation.', '外国占领下之政府。')
WARD = g('D', 'War, plague and lost revenue.', '战争、瘟疫与财政流失。')
RT = {
  TUS: [CC(g('B', 'Florentine banking and wool, the new port of Livorno.', '佛罗伦萨之银行与毛纺，新港利沃诺。'), g('B', 'Won Montemurlo and conquered Siena.', '胜于蒙泰穆尔洛，征服锡耶纳。'),
           g('A', 'Bronzino, Cellini, Vasari\'s Uffizi and Lives.', '布龙齐诺、切利尼、瓦萨里之乌菲兹与《艺苑名人传》。'), NT,
           g('B', 'Cosimo I built a centralised ducal bureaucracy.', '科西莫一世建立中央集权之公国官僚。'), ORD),
        CC(g('B', 'Livorno a free port; silk and banking.', '利沃诺为自由港；丝绸与银行。'), g('C', 'Galleys of Saint Stephen at Lepanto.', '圣斯德望桨帆船参与勒班陀。'),
           g('A', 'Galileo, the Camerata and the first operas.', '伽利略、同好会与最早之歌剧。'), g('B', 'Galileo\'s telescope and mechanics at court.', '宫廷中伽利略之望远镜与力学。'),
           g('B', 'A stable grand-ducal administration.', '稳定之大公行政。'), ORD),
        CC(g('C', 'Decline of the wool trade; state bankruptcy.', '毛纺衰落；国家破产。'), SMW, g('B', 'The Accademia del Cimento.', '西芒托学院。'),
           g('B', 'Experimental science of the Cimento.', '西芒托学院之实验科学。'), g('C', 'Regencies and clerical influence.', '摄政与教士影响。'), g('D', 'The plague of 1630.', '1630年瘟疫。')),
        CC(g('D', 'Heavy taxes and economic decline.', '重税与经济衰退。'), NOW, OC, NT, g('C', 'A long reign of strict but weak rule.', '严苛而虚弱之长期统治。'),
           g('D', 'Population fell; beggars filled Florence.', '人口下降；佛罗伦萨满是乞丐。')),
        CC(AGR, NOW, OC, NT, g('C', 'A regency council for an absent grand duke.', '为远方大公设之摄政会议。'), ORD),
        CC(g('B', 'Free trade in grain and land reform.', '谷物自由贸易与土地改革。'), NOW, g('B', 'Enlightenment reformers and Florence\'s museums.', '启蒙改革者与佛罗伦萨博物馆。'), NT,
           g('A', 'The Leopoldine reforms abolished torture and the death penalty.', '利奥波德改革废除酷刑与死刑。'), g('B', 'Reformed communes and hospitals.', '改革之市镇与医院。')),
        CC(AGR, NOW, OC, NT, g('D', 'Twice occupied by the French.', '两度为法军所占。'), g('C', 'The Viva Maria risings.', '“万福玛利亚”起义。')),
        CC(AGR, NOW, g('B', 'The Vieusseux circle and the Antologia.', '维厄瑟学社与《文选》。'), NT, g('B', 'A mild, efficient restoration government.', '温和而有效之复辟政府。'), ORD),
        CC(AGR, g('D', 'Defeated with Sardinia; Austrian occupation.', '随撒丁战败；奥军占领。'), OC, NT, g('D', 'Revolution, flight and restoration.', '革命、出走与复辟。'), ORD),
        CC(AGR, NOW, OC, NT, ABS, ORD)],
  PAR: [CC(AGR, NOW, OC, NT, g('D', 'The duke murdered, the duchy lost.', '公爵遇刺，公国沦失。'), ORD),
        CC(AGR, SMW, g('B', 'Farnese palaces and patronage.', '法尔内塞家族之宫殿与赞助。'), NT, ABS, ORD),
        CC(AGR, g('C', 'Odoardo\'s war against Spain.', '奥多阿尔多对西班牙之战。'), g('B', 'The Pilotta and the Teatro Farnese.', '皮洛塔宫与法尔内塞剧院。'), NT, ABS,
           g('D', 'The plague of 1630.', '1630年瘟疫。')),
        CC(AGR, g('D', 'Lost Castro to the papacy.', '失卡斯特罗于教廷。'), OC, NT, ABS, ORD),
        CC(AGR, NOW, OC, NT, ABS, ORD),
        CC(AGR, NOW, OC, NT, g('C', 'Regency and occupation, then an absent duke.', '摄政与占领，继为远方之公爵。'), ORD),
        CC(AGR, NOW, g('B', 'Du Tillot\'s Enlightenment court.', '迪蒂约之启蒙宫廷。'), NT, g('B', 'Du Tillot\'s reforms.', '迪蒂约之改革。'), ORD),
        CC(AGR, NOW, g('B', 'Bodoni\'s press and the Palatine Library.', '博多尼印刷所与帕拉蒂纳图书馆。'), NT, ABS, ORD),
        CC(AGR, NOW, OC, NT, OCC, ORD)],
  SSIC: [CC(AGR, g('D', 'Lost the island to the Spanish invasion.', '岛为西班牙入侵所失。'), OC, NT, g('C', 'A foreign king rarely present.', '甚少在场之外来国王。'), ORD)],
  BNAP: [CC(AGR, g('B', 'Won the kingdom and held it at Velletri.', '夺得王国并于韦莱特里守住。'), g('B', 'San Carlo, Herculaneum and Caserta.', '圣卡洛剧院、赫库兰尼姆与卡塞塔。'), NT,
            g('B', 'Tanucci\'s reforms of a restored kingdom.', '塔努奇对复建王国之改革。'), ORD),
         CC(AGR, SMW, g('B', 'Genovesi, Filangieri and the Neapolitan Enlightenment.', '杰诺韦西、菲兰杰里与那不勒斯启蒙。'), NT, g('C', 'Ministers ruled for a weak king.', '大臣为弱主执政。'), ORD),
         CC(WARD, g('D', 'The kingdom overrun twice.', '王国两度被攻占。'), OC, NT, OCC, g('D', 'Civil war and the reprisals of 1799.', '内战与1799年之报复。')),
         CC(AGR, ORD, OC, NT, ABS, ORD)],
  BSIC: [CC(AGR, ORD, OC, NT, g('C', 'Viceroys under a king at Naples.', '那不勒斯国王之下之总督。'), ORD),
         CC(AGR, ORD, OC, NT, g('C', 'Caracciolo\'s reforms against the barons.', '卡拉乔洛抑制贵族之改革。'), ORD),
         CC(AGR, g('C', 'Defended by British troops.', '由英军防守。'), OC, NT, g('C', 'An exiled court at odds with the barons.', '与贵族不和之流亡宫廷。'), ORD),
         CC(AGR, NOW, OC, NT, g('B', 'A parliament on the British model.', '仿英国之议会。'), ORD)],
  FMIL: [CC(g('B', 'Lombard trade, silk and arms.', '伦巴第贸易、丝绸与兵器。'), g('B', 'The French royal army held the duchy.', '法国王军据有公国。'),
            g('B', 'Leonardo\'s second Milanese period.', '达·芬奇第二次居米兰。'), NT, g('B', 'The new Senate of Milan.', '新设之米兰元老院。'), ORD),
         CC(g('B', 'Lombard trade and manufactures.', '伦巴第贸易与制造。'), SMW, OC, NT, GOV, ORD)],
  SMIL: [CC(g('B', 'Lombardy\'s manufactures and trade.', '伦巴第之制造与贸易。'), SMW, OC, NT, GOV, WARD),
         CC(g('B', 'Silk, wool and arms for Spain.', '为西班牙供丝、毛与兵器。'), g('C', 'An armoury of the Spanish monarchy.', '西班牙君主国之军械库。'),
            g('B', 'Borromeo\'s Counter-Reformation Milan.', '博罗梅奥之反宗教改革米兰。'), NT, GOV, ORD),
         CC(g('B', 'Manufactures and the Spanish Road.', '制造业与西班牙之路。'), g('C', 'Wars of the Valtellina and Mantua.', '瓦尔泰利纳与曼托瓦之战。'),
            g('B', 'Federico Borromeo\'s Ambrosiana.', '费德里科·博罗梅奥之安布罗齐亚纳。'), NT, GOV, ORD),
         CC(g('D', 'Plague, war taxes and industrial decline.', '瘟疫、战税与工业衰退。'), SMW, OC, NT, GOV, g('D', 'The plague of 1630 killed half of Milan.', '1630年瘟疫杀死米兰半数人口。')),
         CC(AGR, SMW, OC, NT, GOV, ORD),
         CC(AGR, NOW, OC, NT, GOV, ORD),
         CC(g('B', 'The cadastre and agricultural improvement.', '地籍与农业改良。'), NOW, g('B', 'Verri, Beccaria and Parini.', '韦里、贝卡里亚与帕里尼。'), NT,
            g('B', 'Theresian administrative reform.', '特蕾莎行政改革。'), ORD),
         CC(g('B', 'Lombard agriculture and silk.', '伦巴第之农业与丝绸。'), NOW, OC, NT, g('B', 'Joseph II\'s centralising reforms.', '约瑟夫二世之集权改革。'), ORD)],
  MIL: [CC(AGR, g('C', 'Swiss pikemen defended the duke.', '瑞士长枪兵保卫公爵。'), OC, NT, g('D', 'A duke dependent on Swiss arms.', '依赖瑞士兵力之公爵。'), ORD),
        CC(WARD, g('D', 'Besieged and occupied by imperial armies.', '为帝国军所围并占领。'), OC, NT, g('D', 'A duke in exile for years.', '公爵流亡多年。'), g('D', 'War, plague and famine.', '战争、瘟疫与饥荒。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL + (MIL,):
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if pid_ != MIL and any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid_ in ALL + (MIL,):
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL + (MIL,):
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'renamed', N_REN, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL + (MIL,)})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD[0], '…', AD[-1], '| unions', U1, U2, U3, U4)
