"""S283 — S3-G11-B26b: Bulgaria from 1879 (the Principality and Tsardom P01040, the People's Republic P01117, the Republic P01299) and
Albania from 1912 (the Principality P01065, the Albanian Republic P01093, the Albanian Kingdom P01097, the People's Socialist Republic
P01118, the Republic P01309), with the G11 close (the warning cleanup of South Europe's residue; the notes side is done at application).
B26 split by country by Xuhui (S282). Standards v1.58; S250 screening (C104, C109, C112 already recorded: X1028, X1030, X1033; S250 §5
"Albania 1912–1914").
Every ruler row checked against the English Wikipedia lists ("List of prime ministers of Bulgaria", "List of heads of state of Bulgaria",
"List of heads of state of Albania", "List of prime ministers of Albania", "High Council of Regency", rendered tables) and WorldStatesmen
("Bulgaria", Bulgaria.html; "Albania", Albania.htm), read in the built-in browser (2026-11-24); the office changes of 2026 checked against
news reports (web search, 2026-11-24). Spans, re-phasing, dated attributes, per-phase measures, events, flags, names, administrations (W10),
crosswalk (Cliopatria v0.21, cloned 2026-11-24) and ratings (rubric v2.1).
PROPOSED 2026-11-24 (S283). Report notes/sessions/2026-11-24-S283-G11-B26b.md. Templates: changes/S282_G11_B26a.py, changes/S249_G10_B9.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decision (see the report):
  D1 Albania 1912–1914 (S250 §5): 'a' P01065 counted from the declaration of independence at Vlorë (28 November 1912): the Provisional
     Government of Ismail Qemali (4 December 1912 – 22 January 1914) and the International Commission of Control (to 7 March 1914) as a first
     phase | 'b' P01065 kept from Wied's arrival (1914) and the Provisional Government recorded as a proclaimed government (I3) with the ICC.
Run from the repo root:  python changes/S283_G11_B26b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S283')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
BK, BP, BR = 'P01040', 'P01117', 'P01299'
AP, AR, AK, AS, AL = 'P01065', 'P01093', 'P01097', 'P01118', 'P01309'
OTT, RUS, GER, AH, IT, SRB, MNE, GRC, FR3, UK, REICH, USSR, YU, ROM = ('P00621', 'P00600', 'P01035', 'P01028', 'P00870', 'P00953', 'P01011',
                                                                    'P00979', 'P01033', 'P00859', 'P01073', 'P01087', 'P01079', 'P01027')
TAG = ('S3-G11-B26b (S283): ', 'S3-G11-B26b（S283）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X = 'exact'
MON, REG, HOG, HOS, EFF, PL = 'monarch', 'regent', 'head_of_government', 'head_of_state', 'effective_ruler', 'party_leader'
PRES, PM, PMK, RGT = 'title.president', 'title.prime_minister', 'title.prime_minister_shouxiang', 'title.regent_shezheng'
CCM_T = 'title.chairman_of_the_council_of_ministers_dachenhuiyizhuxi'      # the principality and tsardom (大臣会议主席)
CCM = 'title.chairman_of_the_council_of_ministers'                         # the people's republics (部长会议主席)
CPG, CIA, CREP = 'title.chairman_of_the_provisional_government', 'title.chairman_of_the_interim_administration', 'title.chairman_of_the_republic'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    LB=('enwiki_bulgaria_b26b', 'English Wikipedia, "List of prime ministers of Bulgaria", "List of heads of state of Bulgaria" (rendered tables), "Principality '
        'of Bulgaria", "Kingdom of Bulgaria", "People\'s Republic of Bulgaria", "Bulgaria", "Eastern Rumelia", "Demographics of Bulgaria", "Flag of Bulgaria" '
        'and the event articles (read through the API in the built-in browser, S283)', 'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Bulgaria',
        'Alexander I 29 April 1879 – 7 September 1886; Ferdinand I prince 7 July 1887, tsar 5 October 1908 – 3 October 1918; Boris III to 28 August 1943; '
        'Simeon II to 15 September 1946 with the regency councils of 1943–1944 and 1944–1946; the heads of state of the People\'s Republic, the general '
        'secretaries of the BCP from 27 December 1948 and the presidents from 1990 (Radev to 23 January 2026, Iotova from 23 January 2026); the chairmen of '
        'the Council of Ministers from Burmov (5 July 1879) and the prime ministers to Radev (from 8 May 2026); dates before 1916 in the Old Style. Censuses '
        'of 1880 (2,007,919), 1887, 1892, 1900, 1905, 1910, 1920, 1926, 1934, 1946, 1956, 1965, 1975, 1985, 1992, 2001, 2011 and 2021 (6,519,789); '
        '110,994 km².'),
    WB=('worldstatesmen_bulgaria_b26b', 'WorldStatesmen.org, "Bulgaria" (Bulgaria.html: the chronology, princes, regents, kings, heads of state, party '
        'leaders and prime ministers, the Allied occupation of 1918–1919 and the Allied (Soviet) occupation of 1944–1947, Eastern Rumelia 1878–1908) (read '
        'in the built-in browser, S283)', 'https://www.worldstatesmen.org/Bulgaria.html',
        'Russian occupation 7 July 1877 – 8 August 1879; Alexander I installed 9 July 1879; the regency of 7 September 1886 – 14 August 1887 (Stambolov, '
        'Mutkurov, Karavelov to 13 November 1886, Zhivkov from 13 November 1886); independence 5 October 1908; Allied occupation 29 September 1918 – 31 '
        'October 1919; Allied (Soviet) occupation 9 September 1944 – 15 September 1947; People\'s Republic 15 September 1946; Republic 15 November 1990. Dates '
        'in the New Style from 1877. Radev president to 23 January 2026, Yotova from 23 January 2026; Radev prime minister from 8 May 2026.'),
    LA=('enwiki_albania_b26b', 'English Wikipedia, "List of heads of state of Albania", "List of prime ministers of Albania", "High Council of Regency" '
        '(rendered tables), "Provisional Government of Albania", "Albanian Declaration of Independence", "Principality of Albania", "Albanian Republic '
        '(1925–1928)", "Albanian Kingdom (1928–1939)", "People\'s Socialist Republic of Albania", "Albania", "Demographics of Albania", "Flag of Albania", the '
        'infoboxes of Enver Hoxha, Ramiz Alia, Mehmet Shehu and Adil Çarçani (read through the API in the built-in browser, S283)',
        'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Albania',
        'Independence proclaimed at Vlorë 28 November 1912; Qemali head of the Provisional Government to 22 January 1914; the International Control Commission to '
        '7 March 1914; Wied 7 March – 3 September 1914; Essad Toptani 5 October 1914 – 24 February 1916; the High Council of Regency 31 January 1920 – 31 '
        'January 1925; Zogu president 31 January 1925 – 1 September 1928, king to 9 April 1939; the communist heads of state, party leaders and prime ministers; '
        'the presidents and prime ministers from 1991 to Begaj and Rama. Censuses of 1923 (803,959), 1930, 1945, 1950, 1955, 1960, 1969, 1979, 1989, 2001, '
        '2011 and 2023 (2,402,113); 28,748 km².'),
    WA=('worldstatesmen_albania_b26b', 'WorldStatesmen.org, "Albania" (Albania.htm: the chronology, the provisional governments, the International Commission '
        'of Control, the prince, the High Council, president, kings, the Austro-Hungarian, Italian and German occupations, heads of state, party leaders and '
        'prime ministers, the French Korçë and Italian Valona zones) (read in the built-in browser, S283)', 'https://www.worldstatesmen.org/Albania.htm',
        'Independence 28 November 1912; the ICC from 22 January 1914; Wied 7 March – 3 September 1914 (formally in exile to 31 January 1925); no national '
        'government 27 February 1916 – 28 December 1918; Austro-Hungarian occupation from January 1916 to November 1918; the provisional government at Durrës '
        '25 December 1918; the High Council 31 January 1920 – 31 January 1925; the republic 31 January 1925; the kingdom 1 September 1928; Italian invasion 8 '
        'April 1939; German occupation 9 September 1943 – 17 November 1944; the Democratic Government 22 October 1944; Republic of Albania 29 April 1991.'),
    BAS=('ikibas_2002_census', 'Economic Thought (Ikonomicheska misal), Institute of Economics of the Bulgarian Academy of Sciences, 2002 no. 7, table 1 '
         '(census totals of Bulgaria 1880–2001) (search extract, S283)', 'https://www.iki.bas.bg/Journals/EconomicThought/2002/2002-7/10.pdf',
         'Censuses 1880 2,007,919; 1884 (Eastern Rumelia) 942,680; 1887 3,154,375; 1892 3,310,713; 1900 3,744,283; 1905 4,035,575; 1910 4,337,513; 1920 '
         '4,846,971; 1985 8,948,649; 1992 8,487,317. Independent source for the census figures.'),
    CSD=('csaplar_degovics_2019', 'Krisztián Csaplár-Degovics, "The Policy of the Provisional Government of Vlora between December 1912 and April 1913", Journal of Balkan '
         'and Black Sea Studies 2 (3), December 2019, pp. 97–128; with enwiki "Independent Albania" and "Royal Albanian Gendarmerie" (search extracts, S283 application)',
         'https://dergipark.org.tr/en/download/article-file/906334',
         'Independent source for D1: the Provisional Government\'s self-organisation of the state at Vlorë; its authority over Vlorë, Berat, Fier and Lushnjë; a Minister of '
         'War (Mehmet Deralla) and three gendarmerie battalions formed in 1913 at Vlorë, Berat and Elbasan.'),
    NW=('news_2026_b26b', 'News reports found by web search, 2026-11-24: BTA, BNR, AP, intellinews, OSW (the Radev cabinet sworn in on 8 May 2026; Radev\'s '
        'resignation from the presidency in January 2026); Albanian government, FrontPages.eu (Rama and Begaj in office in November 2026)',
        'https://www.bta.bg/en/news/1121595-parliament-elects-rumen-radev-as-prime-minister',
        'Independent confirmation of the office changes of 2026 and of the Albanian incumbents.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SB = ';'.join((W, LB, WB))
SBN = ';'.join((W, LB, WB, NW))
SA = ';'.join((W, LA, WA))
SAN = ';'.join((W, LA, WA, NW))
SRC = {BK: SB, BP: SB, BR: SBN, AP: SA, AR: SA, AK: SA, AS: SA, AL: SAN}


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


# ------------------------------------------------------------------ 1. polities, labels and spans
d.set_polity(BK, source=SB, enwiki='Kingdom of Bulgaria', wikidata='Q147909', present_day_codes='BGR')
assert [(s['start'], s['end']) for s in d.spans(BK)] == [('1879', '1946')]
d.set_span(BK, 1, start_precision=X, end_precision=X, certainty=C, source=SB,
           note_en=TAG[0] + 'The Principality of Bulgaria and Tsardom of Bulgaria, created by the Treaty of Berlin (13 July 1878) as an autonomous principality '
           'under Ottoman suzerainty and counted from the Tarnovo Constitution (16/28 April 1879) and the installation of Alexander of Battenberg (9 July 1879, '
           'WorldStatesmen), when the Russian provisional administration (administrations.csv) handed over. It had its own constitution, army, currency and '
           'foreign policy (I5): it took Eastern Rumelia (1885, administrations.csv; X1028) and defeated Serbia (1885). Ferdinand I declared independence and '
           'took the title of tsar (5 October 1908) under the same constitution, a change of title (v1.7). No name holds two-thirds of the 67 years (the '
           'principality 29, the tsardom 38), so the label follows the latest (§8 label rule 2). The Allied occupation of 1918–1919 and the Soviet occupation '
           'of 1944–1947 lay over a functioning Bulgarian government (administrations.csv). Ends with the referendum that abolished the monarchy (8 September '
           '1946) and the proclamation of the People\'s Republic (15 September 1946).',
           note_zh=TAG[1] + '保加利亚公国与保加利亚沙皇国，依《柏林条约》（1878年7月13日）建为奥斯曼宗主下之自治公国，自特尔诺沃宪法（1879年4月16/28日）与亚历山大·巴滕贝格就任'
           '（1879年7月9日，WorldStatesmen）、俄国临时行政当局移交（见属地表）起算。自有宪法、军队、货币与外交（I5）：1885年取得东鲁米利亚（见属地表；X1028）并击败塞尔维亚。'
           '1908年10月5日斐迪南一世宣布独立、改称沙皇，仍依同一宪法，属称号变更（v1.7）。67年中无一名称达三分之二（公国29年，沙皇国38年），故标签从最新名称（§8标签规则2）。'
           '1918—1919年协约国占领与1944—1947年苏联占领期间保加利亚政府照常运作（见属地表）。以废除君主制之公投（1946年9月8日）与宣告人民共和国（1946年9月15日）终。')
d.set_polity(BP, source=SB, enwiki='People\'s Republic of Bulgaria', wikidata='Q121932', present_day_codes='BGR')
assert [(s['start'], s['end']) for s in d.spans(BP)] == [('1946', '1990')]
d.set_span(BP, 1, start_precision=X, end_precision=X, certainty=C, source=SB,
           note_en=TAG[0] + 'The People\'s Republic of Bulgaria, from the proclamation of the republic after the referendum (15 September 1946): a change of state '
           'form (R1). The Fatherland Front government of the coup of 9 September 1944 ruled under the regency, a phase of the tsardom. A one-party state of the '
           'Bulgarian Communist Party under the Dimitrov Constitution (1947) and the Zhivkov Constitution (1971). The party\'s leading role was removed on 15 '
           'January 1990 and multiparty elections were held in June 1990. Ends with the renaming of the state as the Republic of Bulgaria (15 November 1990) '
           '(v1.14).',
           note_zh=TAG[1] + '保加利亚人民共和国，自公投后宣告共和（1946年9月15日）起算：国家形态变更（R1）。1944年9月9日政变后之祖国阵线政府于摄政下执政，属沙皇国之一阶段。'
           '依季米特洛夫宪法（1947年）与日夫科夫宪法（1971年）为保加利亚共产党一党制国家。1990年1月15日取消党的领导地位，1990年6月举行多党选举。以改国名为保加利亚共和国'
           '（1990年11月15日）终（v1.14）。')
d.set_polity(BR, source=SBN, enwiki='Bulgaria', wikidata='Q219', present_day_codes='BGR')
assert [(s['start'], s['end']) for s in d.spans(BR)] == [('1990', '')]
d.set_span(BR, 1, start_precision=X, certainty=C, source=SBN,
           note_en=TAG[0] + 'The Republic of Bulgaria, from the change of name (15 November 1990) that completed the end of the communist party-state (v1.14); the '
           'Grand National Assembly adopted the constitution of 12 July 1991. A member of NATO from 2004, of the European Union from 1 January 2007 and of the '
           'euro area from 1 January 2026. President Radev resigned (23 January 2026) and Iliana Iotova succeeded him; after the election of April 2026 Radev '
           'became prime minister (8 May 2026).',
           note_zh=TAG[1] + '保加利亚共和国，自改国名（1990年11月15日）完成共产党国家之终结起算（v1.14）；大国民议会通过1991年7月12日宪法。2004年起为北约成员，2007年1月1日起为欧盟'
           '成员，2026年1月1日起加入欧元区。拉德夫总统辞职（2026年1月23日），由约托娃继任；2026年4月选举后拉德夫出任总理（2026年5月8日）。')

d.set_polity(AP, source=SA, enwiki='Principality of Albania', wikidata='Q187035', present_day_codes='ALB')
assert [(s['start'], s['end']) for s in d.spans(AP)] == [('1914', '1916'), ('1918', '1925')]
d.set_span(AP, 1, start='1912', start_precision=X, end_precision=X, certainty=C, source=SA + ';' + CSD,
           note_en=TAG[0] + 'Independent Albania and the Principality of Albania, counted from the declaration of independence at Vlorë (28 November 1912) (D1 a): '
           'the All-Albanian Congress formed the Provisional Government of Ismail Qemali (4 December 1912), which governed Vlorë, Berat, Fier and Lushnjë with its own '
           'ministries, a Minister of War and gendarmerie battalions raised in 1913 (Csaplár-Degovics 2019; I3 territorial test met), while Serbian, '
           'Montenegrin and Greek armies held most of the country (administrations.csv). The London Conference of Ambassadors recognised an autonomous (30 May '
           '1913), then independent principality (29 July 1913) under an International Commission of Control (October 1913); Qemali resigned to it (22 January '
           '1914). Essad Pasha\'s rival council at Durrës (October 1913 – February 1914) is recorded (X1030). Wilhelm of Wied reached Durrës on 7 March 1914 and '
           'ruled under the Organic Statute; amid the Peasant Revolt and the Greek-backed Northern Epirote rising he left on 3 September 1914 without '
           'abdicating, and Essad Pasha governed central Albania from Durrës (October 1914) while Italy held Vlorë and Greece the south (administrations.csv). '
           'Ends when Austro-Hungarian forces took Durrës and Essad\'s government went into exile (February 1916).',
           note_zh=TAG[1] + '独立之阿尔巴尼亚与阿尔巴尼亚公国，自发罗拉宣布独立（1912年11月28日）起算（D1 a）：全阿尔巴尼亚大会组成伊斯梅尔·捷马利之临时政府（1912年12月4日），'
           '以自有之各部、陆军大臣及1913年组建之宪兵营治理发罗拉、培拉特、菲耶尔与卢什涅（Csaplár-Degovics 2019；符合I3领土检验），时塞尔维亚、黑山与希腊军队据有大部国土（见属地表）。伦敦大使会议承认自治（1913年5月30日）、继而独立之公国（1913年7月29日），设国际监督委员会'
           '（1913年10月）；捷马利向其辞职（1914年1月22日）。埃萨德帕夏于都拉斯之对立议会（1913年10月—1914年2月）另录（X1030）。维德的威廉于1914年3月7日抵达都拉斯，依《组织法》'
           '统治；农民起义与希腊支持之北伊庇鲁斯起事中，其于1914年9月3日离去而未退位，埃萨德帕夏自都拉斯统治中部（1914年10月），意大利据发罗拉，希腊据南部（见属地表）。'
           '1916年2月奥匈军攻占都拉斯、埃萨德政府流亡而止。')
d.set_span(AP, 2, start_precision=X, end_precision=X, certainty=C, source=SA,
           note_en='After a gap (1916–1918: Austro-Hungarian, Italian, French and Bulgarian occupation; Essad Pasha\'s government in exile only, §3.3a), the Congress '
           'of Durrës formed a national government under Turhan Përmeti (25 December 1918). The Congress of Lushnjë (January 1920) set up the High Council of '
           'Regency to exercise the powers of the absent prince (31 January 1920 – 31 January 1925), the capital moved to Tirana, the Vlora War ended the Italian '
           'occupation (August 1920) and the Conference of Ambassadors confirmed the frontiers of 1913 (9 November 1921). Wied was never deposed, so the '
           'principality continues (§3.3); Fan Noli\'s June Revolution (1924) and Zogu\'s return with Yugoslav help (December 1924) fall inside it. Ends with '
           'the proclamation of the Albanian Republic by the Constituent Assembly (31 January 1925, R1). S3-G11-B26b (S283): span re-checked.',
           note_zh='经中断（1916—1918年：奥匈、意大利、法国与保加利亚占领；埃萨德帕夏政府仅流亡在外，§3.3a）后，都拉斯大会组成以图尔汉·佩尔梅蒂为首之国民政府（1918年12月25日）。'
           '卢什涅大会（1920年1月）设最高摄政委员会代行缺位亲王之职权（1920年1月31日—1925年1月31日），首都迁至地拉那，发罗拉战争结束意大利占领（1920年8月），大使会议确认'
           '1913年边界（1921年11月9日）。威德从未被废，故公国延续（§3.3）；范·诺利之六月革命（1924年）与索古借南斯拉夫之助归来（1924年12月）皆在其内。以制宪议会宣告'
           '阿尔巴尼亚共和国（1925年1月31日，R1）终。S3-G11-B26b（S283）：时段复核。')
d.set_polity(AR, source=SA, enwiki='Albanian Republic (1925–1928)', wikidata='Q1923781', present_day_codes='ALB')
assert [(s['start'], s['end']) for s in d.spans(AR)] == [('1925', '1928')]
d.set_span(AR, 1, start_precision=X, end_precision=X, certainty=C, source=SA,
           note_en=TAG[0] + 'The Albanian Republic, proclaimed by the Constituent Assembly (31 January 1925) after Ahmet Zogu returned to power with Yugoslav help '
           '(December 1924): a change of state form (R1). Zogu was president and head of the government, with very broad powers under the Fundamental Statute of '
           '1925; the Pacts of Tirana (1926–1927) bound Albania to Italy, but it kept its own government and foreign relations. Ends when the assembly '
           'proclaimed him King Zog I (1 September 1928, R1).',
           note_zh=TAG[1] + '阿尔巴尼亚共和国，艾哈迈德·索古借南斯拉夫之助重掌政权（1924年12月）后，由制宪议会宣告（1925年1月31日）：国家形态变更（R1）。依1925年《根本法》，'
           '索古任总统兼政府首脑，权力极广；《地拉那条约》（1926—1927年）使阿尔巴尼亚依附意大利，然仍自有政府与外交。1928年9月1日议会拥立其为国王索古一世而止（R1）。')
d.set_polity(AK, source=SA, enwiki='Albanian Kingdom (1928–1939)', wikidata='Q1048340', present_day_codes='ALB')
assert [(s['start'], s['end']) for s in d.spans(AK)] == [('1928', '1939')]
d.set_span(AK, 1, start_precision=X, end_precision=X, certainty=C, source=SA,
           note_en=TAG[0] + 'The Albanian Kingdom, from the proclamation of Zog I (1 September 1928): a change of state form (R1), a constitutional monarchy under '
           'the statute of 1 December 1928, in practice Zog\'s personal rule. Italian loans and the Pacts of Tirana brought heavy Italian influence, but Albania '
           'kept its own government and foreign relations. Ends with the Italian invasion (7 April 1939); Victor Emmanuel III took the crown (X1033) and the '
           'country was held by Italy (1939–1943) and Germany (1943–1944) (administrations.csv; X1032). Zog went into exile and was deposed in 1946.',
           note_zh=TAG[1] + '阿尔巴尼亚王国，自索古一世称王（1928年9月1日）起算：国家形态变更（R1），依1928年12月1日宪章为君主立宪制，实为索古个人统治。意大利贷款与《地拉那条约》'
           '使意大利影响极大，然阿尔巴尼亚仍自有政府与外交。1939年4月7日意大利入侵而止；维托里奥·埃马努埃莱三世取得王冠（X1033），全国先后为意大利（1939—1943年）与德国'
           '（1943—1944年）所据（见属地表；X1032）。索古流亡，1946年被废黜。')
d.set_polity(AS, source=SA, enwiki='People\'s Socialist Republic of Albania', wikidata='Q467864', present_day_codes='ALB')
assert [(s['start'], s['end']) for s in d.spans(AS)] == [('1944', '1991')]
d.set_span(AS, 1, start_precision=X, end_precision=X, certainty=C, source=SA,
           note_en=TAG[0] + 'The People\'s Republic and People\'s Socialist Republic of Albania, counted from the Democratic Government that the Anti-Fascist National '
           'Liberation Council formed at liberated Berat under Enver Hoxha (20–22 October 1944; Tirana from 28 November): the communist-led regime that founded '
           'the state (v1.14 (3); I3 case note). The People\'s Republic was proclaimed on 11 January 1946; the Party of Labour held a constitutional monopoly; '
           'the regime broke with Yugoslavia (1948), the Soviet Union (1961) and China (1978), and the constitution of 1976 renamed the state the People\'s '
           'Socialist Republic. Ends with the Law on Major Constitutional Provisions (29 April 1991), which created the Republic of Albania with a multiparty '
           'system (v1.14).',
           note_zh=TAG[1] + '阿尔巴尼亚人民共和国与社会主义人民共和国，自反法西斯民族解放委员会于已解放之培拉特组成以恩维尔·霍查为首之民主政府（1944年10月20—22日；11月28日起在'
           '地拉那）起算：共产党领导之建国政权（v1.14（3）；I3案例说明）。1946年1月11日宣告人民共和国；劳动党依宪法垄断政权；先后与南斯拉夫（1948年）、苏联（1961年）与中国'
           '（1978年）决裂，1976年宪法改国名为社会主义人民共和国。以《主要宪法条款法》（1991年4月29日）建立多党制阿尔巴尼亚共和国终（v1.14）。')
d.set_polity(AL, source=SAN, enwiki='Albania', wikidata='Q222', present_day_codes='ALB')
assert [(s['start'], s['end']) for s in d.spans(AL)] == [('1991', '')]
d.set_span(AL, 1, start_precision=X, certainty=C, source=SAN,
           note_en=TAG[0] + 'The Republic of Albania, from the Law on Major Constitutional Provisions (29 April 1991), which ended the Party of Labour\'s monopoly '
           '(v1.14). The collapse of the pyramid schemes brought the unrest of 1997 and a multinational protection force; the constitution of 28 November 1998 '
           'was adopted by referendum. A member of NATO from 2009 and an EU candidate from 2014; Edi Rama\'s Socialist government in office since 2013 (fourth '
           'term 2025) and President Begaj (since 2022) were in office in November 2026 (news reports).',
           note_zh=TAG[1] + '阿尔巴尼亚共和国，自《主要宪法条款法》（1991年4月29日）终结劳动党垄断起算（v1.14）。金字塔骗局崩溃引发1997年动乱与多国保护部队进驻；1998年11月28日'
           '宪法经公投通过。2009年起为北约成员，2014年起为欧盟候选国；埃迪·拉马之社会党政府自2013年执政（2025年第四任），贝盖总统（2022年起），2026年11月仍在任（新闻报道）。')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[BK] = d.rephase(BK, [
    P(1879, 1881, 'The Tarnovo Constitution under Alexander I', '亚历山大一世治下之特尔诺沃宪法',
      'From the Tarnovo Constitution and Alexander I\'s installation (1879): the liberal and conservative ministries, the Russian officers in the army, the '
      'lev (1880), until the prince suspended the constitution (May 1881).',
      '自特尔诺沃宪法与亚历山大一世就任（1879年）起：自由派与保守派内阁，军中之俄国军官，列弗（1880年），至大公中止宪法（1881年5月）止。',
      short=('a mandatory boundary (Ph2 a): the constitutional principality before the regime of full powers', '强制分界（Ph2 a）：全权体制之前之立宪公国')),
    P(1881, 1883, 'Alexander I\'s regime of full powers', '亚历山大一世之全权体制',
      'From the coup of 9 May 1881 and the Grand National Assembly at Svishtov that granted the prince full powers for seven years (Ph2 a): the Russian generals '
      'Ehrnrooth and Sobolev as ministers, until the constitution was restored (September 1883).',
      '自1881年5月9日政变与斯维什托夫大国民议会授大公七年全权（Ph2 a）起：俄国将军埃尔恩鲁特与索博列夫任大臣，至宪法恢复（1883年9月）止。',
      short=('a mandatory boundary (Ph2 a): the suspension of the constitution', '强制分界（Ph2 a）：宪法中止')),
    P(1883, 1885, 'The restored constitution', '恢复之宪制',
      'From the restoration of the Tarnovo Constitution (September 1883; Ph2 a): Tsankov\'s and Karavelov\'s liberal governments and the break with the Russian '
      'officers, until the unification with Eastern Rumelia (September 1885).',
      '自恢复特尔诺沃宪法（1883年9月；Ph2 a）起：察恩科夫与卡拉韦洛夫之自由派政府及与俄国军官决裂，至与东鲁米利亚合并（1885年9月）止。',
      short=('a mandatory boundary (Ph2 a): the restored constitution, ended by the union that half again enlarged the state', '强制分界（Ph2 a）：恢复之宪制，以使国土增半之合并终')),
    P(1885, 1908, 'The united principality under the regency, Stambolov and Ferdinand', '摄政、斯坦博洛夫与斐迪南治下之统一公国',
      'From the unification with Eastern Rumelia (September 1885; Ph3: about 99,700 km² against 63,400) and the victory over Serbia: the Russian-backed coup and '
      'Alexander\'s abdication (1886), the regency, Ferdinand\'s election (1887), Stambolov\'s government (1887–1894), the reconciliation with Russia (1896), the '
      'Ilinden rising in Macedonia (1903), until the declaration of independence (5 October 1908).',
      '自与东鲁米利亚合并（1885年9月；Ph3：约9.97万平方公里，原6.34万）与战胜塞尔维亚起：俄国支持之政变与亚历山大退位（1886年），摄政，斐迪南当选（1887年），斯坦博洛夫政府'
      '（1887—1894年），与俄国和解（1896年），马其顿伊林登起义（1903年），至宣布独立（1908年10月5日）止。'),
    P(1908, 1918, 'The independent tsardom and its wars', '独立之沙皇国及其战争',
      'From the declaration of independence (1908; Ph3: sovereignty): the Balkan League and the First Balkan War (1912), defeat in the Second Balkan War (1913), '
      'entry into the First World War on the side of the Central Powers (October 1915), the occupation of Serbian Macedonia and Dobruja, until the collapse of '
      'the Macedonian front, the Armistice of Salonica and Ferdinand\'s abdication (September–October 1918).',
      '自宣布独立（1908年；Ph3：主权）起：巴尔干同盟与第一次巴尔干战争（1912年），第二次巴尔干战争战败（1913年），加入同盟国参加第一次世界大战（1915年10月），占领塞尔维亚'
      '马其顿与多布罗加，至马其顿战线崩溃、萨洛尼卡停战与斐迪南退位（1918年9—10月）止。'),
    P(1918, 1934, 'The interwar parliamentary kingdom', '两次大战之间之议会王国',
      'From the armistice and Boris III\'s accession (1918; Ph3: defeat and the losses of Neuilly): Stamboliyski\'s agrarian government, the coup of June 1923 and '
      'the September Uprising, the St Nedelya bombing (1925) and the White Terror, the Democratic Alliance and the People\'s Bloc, until the Zveno coup (19 May '
      '1934).',
      '自停战与鲍里斯三世即位（1918年；Ph3：战败与讷伊条约之失地）起：斯坦博利伊斯基之农民政府，1923年6月政变与九月起义，圣内德利娅教堂爆炸（1925年）与白色恐怖，民主联盟'
      '与人民联盟，至兹韦诺政变（1934年5月19日）止。'),
    P(1934, 1944, 'Authoritarian rule and the Second World War', '威权统治与第二次世界大战',
      'From the Zveno coup (May 1934; Ph2 a: parliament dissolved and the parties banned) and Boris III\'s personal regime (from 1935): Southern Dobruja regained '
      '(1940), the Tripartite Pact (March 1941) and the occupation of Greek Thrace and Yugoslav Macedonia, the deportations from the occupied lands and the '
      'protection of Bulgaria\'s own Jews (1943), Boris\'s death and the regency, until the coup of 9 September 1944.',
      '自兹韦诺政变（1934年5月；Ph2 a：解散议会、取缔政党）与鲍里斯三世个人统治（1935年起）起：收复南多布罗加（1940年），加入三国同盟（1941年3月）并占领希腊色雷斯与南斯拉夫'
      '马其顿，自占领区之递解与保护本国犹太人（1943年），鲍里斯逝世与摄政，至1944年9月9日政变止。'),
    P(1944, 1946, 'The Fatherland Front under the regency', '摄政下之祖国阵线',
      'From the coup of 9 September 1944 (Ph2 a: the Fatherland Front government under Soviet occupation): the war against Germany, the People\'s Court and the '
      'executions of 1945, the election of November 1945, until the referendum that abolished the monarchy (8 September 1946).',
      '自1944年9月9日政变（Ph2 a：苏联占领下之祖国阵线政府）起：对德作战，人民法庭与1945年之处决，1945年11月选举，至废除君主制之公投（1946年9月8日）止。',
      short=('a mandatory boundary (Ph2 a): the Fatherland Front under the regency before the republic', '强制分界（Ph2 a）：共和之前摄政下之祖国阵线'))],
    source=SB, reason='re-phased (§1a)')
PH[BP] = d.rephase(BP, [
    P(1946, 1954, 'Dimitrov\'s and Chervenkov\'s Stalinist state', '季米特洛夫与切尔文科夫之斯大林式国家',
      'From the proclamation of the republic (1946): the Dimitrov Constitution (1947), the execution of Petkov and the end of the opposition, nationalisation and '
      'collectivisation, the trial of Kostov (1949), Chervenkov\'s rule, until Zhivkov became party leader (March 1954).',
      '自宣告共和（1946年）起：季米特洛夫宪法（1947年），处决佩特科夫与反对派终结，国有化与集体化，审判科斯托夫（1949年），切尔文科夫统治，至日夫科夫任党的领导人（1954年3月）止。',
      short=('a period of its own: the Stalinist years before Zhivkov', '独立时期：日夫科夫之前之斯大林时期')),
    P(1954, 1971, 'Zhivkov\'s rise and the planned economy', '日夫科夫崛起与计划经济',
      'From Zhivkov\'s election as first secretary (March 1954; Ph3): the April Plenum (1956), Zhivkov\'s premiership (1962), the participation in the invasion of '
      'Czechoslovakia (1968), until the Zhivkov Constitution and the State Council (May–July 1971).',
      '自日夫科夫当选第一书记（1954年3月；Ph3）起：四月全会（1956年），日夫科夫任总理（1962年），参与入侵捷克斯洛伐克（1968年），至日夫科夫宪法与国务委员会（1971年5—7月）止。'),
    P(1971, 1990, 'Developed socialism under the Zhivkov Constitution', '日夫科夫宪法下之发达社会主义',
      'From the Zhivkov Constitution (1971; Ph3: the State Council as collective head of state): Zhivkov as chairman of the State Council, the foreign debt of '
      'the 1980s, the "Revival Process" against the Turkish minority (1984–1989) and the exodus of 1989, Zhivkov\'s fall (10 November 1989), the round table, '
      'until the state was renamed the Republic of Bulgaria (November 1990).',
      '自日夫科夫宪法（1971年；Ph3：国务委员会为集体元首）起：日夫科夫任国务委员会主席，1980年代外债，针对土耳其族之“复兴进程”（1984—1989年）与1989年出走潮，日夫科夫下台'
      '（1989年11月10日），圆桌会议，至改国名为保加利亚共和国（1990年11月）止。')],
    source=SB, reason='re-phased (§1a)')
PH[BR] = d.rephase(BR, [
    P(1990, 1991, 'The Grand National Assembly', '大国民议会',
      'From the renaming of the state (November 1990): Popov\'s government of national consensus and the price liberalisation, until the constitution of 12 '
      'July 1991.',
      '自改国名（1990年11月）起：波波夫之民族共识政府与价格自由化，至1991年7月12日宪法止。',
      short=('a mandatory boundary (Ph2 a): the constituent assembly before the constitution', '强制分界（Ph2 a）：宪法前之制宪议会')),
    P(1991, 2007, 'The parliamentary republic and the road to the West', '议会制共和国与西向之路',
      'From the constitution of 1991 (Ph2 a): the governments of the UDF and BSP, the crisis and hyperinflation of 1996–1997, the currency board (1997), '
      'Kostov\'s reforms, Simeon\'s government, NATO membership (2004), until accession to the European Union (1 January 2007).',
      '自1991年宪法（Ph2 a）起：民主力量联盟与社会党政府，1996—1997年危机与恶性通胀，货币局制度（1997年），科斯托夫改革，西美昂政府，加入北约（2004年），至加入欧盟'
      '（2007年1月1日）止。'),
    P(2007, '', 'Bulgaria in the European Union', '欧盟中之保加利亚',
      'From accession to the European Union (2007; Ph3): Borisov\'s governments, the protests of 2013 and 2020–2021, the eight elections of 2021–2026 with '
      'caretaker cabinets, Schengen (2025) and the euro (2026), Radev\'s resignation as president and premiership (2026).',
      '自加入欧盟（2007年；Ph3）起：鲍里索夫诸政府，2013年与2020—2021年抗议，2021—2026年八次选举与看守内阁，加入申根（2025年）与欧元（2026年），拉德夫辞去总统并出任总理'
      '（2026年）。')],
    source=SBN, reason='re-phased (§1a)')
PH[AP] = d.rephase(AP, [
    P(1912, 1914, 'The Provisional Government of Vlorë', '发罗拉临时政府',
      'From the declaration of independence (28 November 1912; D1 a): Qemali\'s Provisional Government at Vlorë during the Balkan Wars, the London Conference '
      '(1913), the International Commission of Control, until Prince Wilhelm\'s arrival (7 March 1914).',
      '自宣布独立（1912年11月28日；D1 a）起：巴尔干战争期间捷马利之发罗拉临时政府，伦敦会议（1913年），国际监督委员会，至威廉亲王抵达（1914年3月7日）止。',
      short=('a mandatory boundary (Ph2 a): the provisional government before the principality', '强制分界（Ph2 a）：公国之前之临时政府')),
    P(1914, 1916, 'Prince Wilhelm and Essad Pasha', '威廉亲王与埃萨德帕夏',
      'From Wilhelm of Wied\'s arrival and the Organic Statute (1914; Ph2 a): the Peasant Revolt, the Northern Epirote rising, the prince\'s departure (September '
      '1914), Essad Pasha\'s government at Durrës, until the Austro-Hungarian occupation (February 1916).',
      '自维德的威廉抵达与《组织法》（1914年；Ph2 a）起：农民起义，北伊庇鲁斯起事，亲王离去（1914年9月），埃萨德帕夏之都拉斯政府，至奥匈占领（1916年2月）止。',
      short=('a mandatory boundary (Ph2 a): the princely government under the Organic Statute', '强制分界（Ph2 a）：《组织法》下之亲王政府')),
    P(1918, 1925, 'The High Council of Regency and the Tirana governments', '最高摄政委员会与地拉那诸政府',
      'From the Congress of Durrës (December 1918, after the gap): the Congress of Lushnjë and the High Council (1920), Tirana as capital, the Vlora War, admission '
      'to the League of Nations (1920), the confirmation of the frontiers (1921), Zogu\'s government, the June Revolution of Fan Noli (1924), until the '
      'proclamation of the republic (January 1925).',
      '自都拉斯大会（1918年12月，中断之后）起：卢什涅大会与最高委员会（1920年），定都地拉那，发罗拉战争，加入国际联盟（1920年），确认边界（1921年），索古政府，范·诺利之六月革命'
      '（1924年），至宣告共和（1925年1月）止。',
      short=('the whole second span: the regency regime before the republic', '整个第二时段：共和之前之摄政体制'))],
    source=SA, reason='re-phased (§1a)')
PH[AR] = d.rephase(AR, [
    P(1925, 1928, 'Zogu\'s presidential republic', '索古之总统制共和国',
      'From the proclamation of the republic (31 January 1925): the Fundamental Statute, the Pacts of Tirana with Italy (1926–1927), the suppression of the '
      'northern risings, until Zogu was proclaimed king (1 September 1928).',
      '自宣告共和（1925年1月31日）起：《根本法》，与意大利订《地拉那条约》（1926—1927年），镇压北部起事，至索古称王（1928年9月1日）止。',
      short=('the whole span: the republic of 1925–1928', '整个时段：1925—1928年之共和国'))],
    source=SA, reason='re-phased (§1a)')
PH[AK] = d.rephase(AK, [
    P(1928, 1939, 'Zog I\'s kingdom', '索古一世之王国',
      'From the proclamation of the kingdom (1928): the civil code (1929), the Fier revolt (1935), the dependence on Italian loans, until the Italian invasion '
      '(7 April 1939).',
      '自宣告王国（1928年）起：民法典（1929年），菲耶尔起事（1935年），依赖意大利贷款，至意大利入侵（1939年4月7日）止。')],
    source=SA, reason='re-phased (§1a)')
PH[AS] = d.rephase(AS, [
    P(1944, 1948, 'The Democratic Government under Yugoslav tutelage', '南斯拉夫庇护下之民主政府',
      'From the Democratic Government at Berat (October 1944): the land reform, the elections of December 1945, the People\'s Republic (January 1946), the '
      'Corfu Channel incident, until the Tito–Stalin split and the break with Yugoslavia (June 1948).',
      '自培拉特民主政府（1944年10月）起：土地改革，1945年12月选举，人民共和国（1946年1月），科孚海峡事件，至铁托与斯大林决裂及与南斯拉夫断交（1948年6月）止。',
      short=('a mandatory boundary: the Yugoslav tutelage ended by the Tito–Stalin split', '强制分界：以铁托与斯大林决裂告终之南斯拉夫庇护时期')),
    P(1948, 1961, 'The Soviet alliance', '苏联同盟时期',
      'From the break with Yugoslavia (1948; Ph3): the purge of Koçi Xoxe, Comecon (1949) and the Warsaw Pact (1955), Shehu\'s premiership (1954), until the '
      'Soviet–Albanian split (1960–1961).',
      '自与南斯拉夫决裂（1948年；Ph3）起：清洗科奇·佐泽，经互会（1949年）与华沙条约（1955年），谢胡任总理（1954年），至苏阿决裂（1960—1961年）止。'),
    P(1961, 1978, 'The Chinese alliance and the cultural revolution', '中国同盟与文化革命',
      'From the break with the Soviet Union (1961; Ph3): Chinese aid, the withdrawal from the Warsaw Pact (1968), the ban on religion (1967), the purges of '
      '1973–1975, the constitution of 1976, until the Sino-Albanian split (July 1978).',
      '自与苏联决裂（1961年；Ph3）起：中国援助，退出华沙条约（1968年），禁绝宗教（1967年），1973—1975年清洗，1976年宪法，至中阿决裂（1978年7月）止。'),
    P(1978, 1985, 'Autarky under Hoxha', '霍查治下之闭关自守',
      'From the end of Chinese aid (1978; Ph3): self-reliance and isolation, Shehu\'s death (1981) and purge, until Hoxha\'s death (11 April 1985).',
      '自中国援助终止（1978年；Ph3）起：自力更生与孤立，谢胡之死（1981年）与清洗，至霍查逝世（1985年4月11日）止。',
      short=('a period of its own: Hoxha\'s last years after the Chinese split', '独立时期：中阿决裂后霍查之晚年')),
    P(1985, 1991, 'Alia and the end of the regime', '阿利雅与政权终结',
      'From Hoxha\'s death and Alia\'s succession (1985; Ph3): the cautious opening, the embassy refugees of July 1990, the student protests and the legal '
      'opposition (December 1990), the elections of March 1991, until the Law on Major Constitutional Provisions (29 April 1991).',
      '自霍查逝世与阿利雅继位（1985年；Ph3）起：有限开放，1990年7月使馆难民，学生抗议与反对党合法化（1990年12月），1991年3月选举，至《主要宪法条款法》（1991年4月29日）止。',
      short=('a period of its own: the last years of the party-state', '独立时期：党国最后数年'))],
    source=SA, reason='re-phased (§1a)')
PH[AL] = d.rephase(AL, [
    P(1991, 1997, 'The multiparty republic and the pyramid schemes', '多党制共和国与金字塔骗局',
      'From the Law on Major Constitutional Provisions (1991): the mass emigration, Berisha\'s presidency (1992) and the Democratic governments, the failed '
      'constitutional referendum (1994), the pyramid schemes, until their collapse and the unrest of early 1997.',
      '自《主要宪法条款法》（1991年）起：大规模外移，贝里沙任总统（1992年）与民主党政府，宪法公投失败（1994年），金字塔骗局，至其崩溃与1997年初动乱止。',
      short=('a mandatory boundary: the provisional constitutional law before the crisis of 1997', '强制分界：1997年危机之前之临时宪法性法律')),
    P(1997, 2009, 'Reconstruction after the 1997 crisis', '1997年危机后之重建',
      'From the unrest of 1997 (Ph3: the state\'s collapse and the multinational force): the Socialist governments, the constitution of 1998, the Kosovo refugee '
      'crisis (1999), Berisha\'s return as prime minister (2005), until NATO membership (1 April 2009).',
      '自1997年动乱（Ph3：国家崩溃与多国部队）起：社会党政府，1998年宪法，科索沃难民危机（1999年），贝里沙复任总理（2005年），至加入北约（2009年4月1日）止。'),
    P(2009, '', 'Albania in NATO and on the road to the EU', '北约中之阿尔巴尼亚与入欧之路',
      'From NATO membership (2009; Ph3): EU candidate status (2014), Rama\'s governments from 2013, the judicial reform (2016), the earthquake of 2019, the opening '
      'of accession talks (2022), the protests of 2026.',
      '自加入北约（2009年；Ph3）起：欧盟候选国地位（2014年），2013年起拉马诸政府，司法改革（2016年），2019年地震，开启入盟谈判（2022年），2026年抗议。')],
    source=SAN, reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk_id(rid, s, e, wiki, ws='=', xen='', xzh='', src=None, sp=X, ep=X, cert=C, acting=F, wsname='WorldStatesmen', **f):
    global N_SET
    nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.set_ruler(rid, source=src or SB, start=str(s), end=str(e), start_precision=sp, end_precision=ep if e != '' else '', is_acting=acting,
                certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, role, title, en, zh, s, e, wiki, ws='=', xen='', xzh='', src=None, cert=C, sp=X, ep=X, acting=F, wsname='WorldStatesmen', **f):
    global N_ADD
    if wiki == '':
        nen, nzh = f'{wsname}: {D(ws)[0]}' + (f'. {xen}' if xen else ''), f'{wsname}：{D(ws)[1]}' + (f'。{xzh}' if xzh else '')
    else:
        nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep if e != '' else '', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
CLIP_EN, CLIP_ZH = 'clipped to the span', '按时段截取'
OS_EN, OS_ZH = 'enwiki gives Old Style dates before 1916, WorldStatesmen New Style', '英文维基1916年前用旧历，WorldStatesmen用新历'

# --- the Principality and Tsardom of Bulgaria: 37 legacy rows (1 deleted), 19 added
assert len(d.rulers(BK)) == 37, len(d.rulers(BK))
for rid, s, e, wiki, ws, xe, xz in [
        ('R019166', 1879, 1886, '29.4.1879–7.9.1886', '9.7.1879–7.9.1886', 'Elected by the First Grand National Assembly (Old Style date), installed at Tarnovo 9 July '
         '1879 (WorldStatesmen); deposed by the Russian-backed coup of 21 August 1886, restored, then abdicated', '第一届大国民议会选立（旧历），1879年7月9日于特尔诺沃就任'
         '（WorldStatesmen）；1886年8月21日为俄国支持之政变所废，复位后退位'),
        ('R019176', 1887, 1908, '7.7.1887–5.10.1908', '14.8.1887–5.10.1908', 'Elected by the Third Grand National Assembly (7 July 1887); took the oath at Tarnovo '
         '(14 August 1887)', '第三届大国民议会选立（1887年7月7日）；于特尔诺沃宣誓（1887年8月14日）'),
        ('R019595', 1908, 1918, '5.10.1908–3.10.1918', '=', 'Proclaimed himself tsar with the declaration of independence; abdicated after the defeat', '宣布独立时自称沙皇；战败后退位'),
        ('R019601', 1918, 1943, '3.10.1918–28.8.1943', '=', 'Personal regime from 1935; died in office', '1935年起个人统治；在位时逝世'),
        ('R019607', 1943, 1946, '28.8.1943–15.9.1946', '=', 'A child of six under the regency councils; the monarchy was abolished by referendum', '六岁幼主，由摄政委员会辅政；'
         '君主制经公投废除')]:
    chk_id(rid, s, e, wiki, ws, xe, xz)
for en, zh, s, e, ws, xe, xz in [
        ('Stefan Stambolov', '斯特凡·斯坦博洛夫', 1886, 1887, '7.9.1886–14.8.1887', 'Chairman of the regency after Alexander\'s abdication (the enwiki list marks the '
         '"Regency council (1886–1887)")', '亚历山大退位后摄政委员会主席（英文维基列表标“摄政委员会（1886—1887年）”）'),
        ('Sava Mutkurov', '萨瓦·穆特库罗夫', 1886, 1887, '7.9.1886–14.8.1887', 'Regent, the army commander', '摄政，军队司令'),
        ('Petko Karavelov', '佩特科·卡拉韦洛夫', 1886, 1886, '7.9.1886–13.11.1886', 'Regent for two months; resigned', '摄政两个月；辞职'),
        ('Georgi Zhivkov', '格奥尔基·日夫科夫', 1886, 1887, '13.11.1886–14.8.1887', 'Regent in Karavelov\'s place', '接替卡拉韦洛夫任摄政')]:
    add(BK, REG, RGT, en, zh, s, e, '', ws, xe, xz, cert=C)
for en, zh, s, e, wiki, ws, xe, xz in [
        ('Kiril, Prince of Preslav', '普雷斯拉夫亲王基里尔', 1943, 1944, '28.8.1943–9.9.1944', '11.9.1943–9.9.1944', 'Regent for his nephew Simeon II; deposed by the '
         'Fatherland Front and executed (1945)', '为其侄西梅昂二世摄政；为祖国阵线所废，1945年被处决'),
        ('Bogdan Filov', '博格丹·菲洛夫', 1943, 1944, '28.8.1943–9.9.1944', '28.8.1943–8.9.1944', 'Sole acting regent until the council was elected (11 September '
         '1943; WorldStatesmen); executed (1945)', '摄政委员会选出前为唯一代理摄政（至1943年9月11日；WorldStatesmen）；1945年被处决'),
        ('Nikola Mihov', '尼古拉·米霍夫', 1943, 1944, '28.8.1943–9.9.1944', '11.9.1943–9.9.1944', 'Regent, a general; executed (1945)', '摄政，将军；1945年被处决'),
        ('Todor Pavlov', '托多尔·帕夫洛夫', 1944, 1946, '9.9.1944–15.9.1946', '=', 'Regent for the Fatherland Front, a communist', '祖国阵线之摄政，共产党人'),
        ('Venelin Ganev', '韦内林·加涅夫', 1944, 1946, '9.9.1944–15.9.1946', '=', 'Regent for the Fatherland Front', '祖国阵线之摄政'),
        ('Tsvetko Boboshevski', '茨韦特科·博博舍夫斯基', 1944, 1946, '9.9.1944–15.9.1946', '=', 'Regent for the Fatherland Front', '祖国阵线之摄政')]:
    add(BK, REG, RGT, en, zh, s, e, wiki, ws, xe, xz)
r_ = next(r for r in d.rulers(BK) if r['ruler_id'] == 'R019186')
assert r_['name_en'] == 'Aleksandar Malinov' and r_['start'] == '1908'
d.delete_ruler('R019186', reason='duplicate of R019594 (Malinov\'s first government, 16 January 1908 – 16 March 1911, split at independence only by the title); '
               'the row now covers the whole government', source=SB)
N_DEL += 1
BKPM = [
    ('R019164', 1879, 1879, '5.7.1879–24.11.1879', '17.7.1879–6.12.1879', '', ''),
    ('R019165', 1879, 1880, '24.11.1879–26.3.1880', '6.12.1879–7.4.1880', 'Metropolitan of Tarnovo', '特尔诺沃都主教'),
    ('R019167', 1880, 1880, '26.3.1880–28.11.1880', '8.4.1880–10.12.1880', '', ''),
    ('R019168', 1880, 1881, '28.11.1880–27.4.1881', '10.12.1880–9.5.1881', '', ''),
    ('R019169', 1881, 1881, '27.4.1881–1.7.1881', '9.5.1881–13.7.1881', 'A Russian general; the office was then vacant under the prince\'s full powers (13 July 1881 – 5 '
     'July 1882)', '俄国将军；其后在大公全权下职位空缺（1881年7月13日—1882年7月5日）'),
    ('R019170', 1882, 1883, '23.6.1882–7.9.1883', '5.7.1882–19.9.1883', 'A Russian general', '俄国将军'),
    ('R019171', 1883, 1884, '7.9.1883–29.6.1884', '19.9.1883–12.7.1884', 'Two governments (enwiki)', '两届政府（英文维基）'),
    ('R019172', 1884, 1886, '29.6.1884–9.8.1886', '12.7.1884–21.8.1886', 'The coup of August 1886 ended his government; the provisional governments of Metropolitan '
     'Kliment (3 days) and Karavelov (4 days) are not entered', '1886年8月政变终结其政府；克利门特都主教（3日）与卡拉韦洛夫（4日）之临时政府不录'),
    ('R019173', 1886, 1887, '16.8.1886–28.6.1887', '28.8.1886–10.7.1887', 'Under the regency', '摄政时期'),
    ('R019174', 1887, 1887, '28.6.1887–20.8.1887', '10.7.1887–21.8.1887', '', ''),
    ('R019175', 1887, 1894, '20.8.1887–19.5.1894', '1.9.1887–31.5.1894', 'Assassinated in 1895', '1895年遇刺'),
    ('R019177', 1894, 1899, '19.5.1894–18.1.1899', '31.5.1894–30.1.1899', 'Two governments (enwiki)', '两届政府（英文维基）'),
    ('R019178', 1899, 1899, '18.1.1899–1.10.1899', '30.1.1899–13.10.1899', '', ''),
    ('R019179', 1899, 1901, '1.10.1899–12.1.1901', '13.10.1899–25.1.1901', '', ''),
    ('R019180', 1901, 1901, '12.1.1901–20.2.1901', '25.1.1901–5.3.1901', 'A general', '将军'),
    ('R019181', 1901, 1901, '20.2.1901–21.12.1901', '5.3.1901–3.1.1902', 'WorldStatesmen\'s New Style end falls in 1902', 'WorldStatesmen新历之止日在1902年'),
    ('R019182', 1901, 1903, '21.12.1901–6.5.1903', '3.1.1902–19.5.1903', '', ''),
    ('R019183', 1903, 1906, '6.5.1903–23.10.1906', '19.5.1903–5.11.1906', '', ''),
    ('R019184', 1906, 1907, '23.10.1906–26.2.1907', '5.11.1906–11.3.1907', 'Assassinated in office; Stanchov acted four days (not entered)', '在任遇刺；斯坦乔夫代理四日（不录）'),
    ('R019185', 1907, 1908, '3.3.1907–16.1.1908', '16.3.1907–29.1.1908', '', ''),
    ('R019594', 1908, 1911, '16.1.1908–22.9.1908; 22.9.1908–16.3.1911', '29.1.1908–29.3.1911', 'One row for his first government across the declaration of '
     'independence (the duplicate principality row deleted)', '一行涵盖其跨宣布独立之首届政府（删去公国时期之重复行）'),
    ('R019596', 1911, 1913, '16.3.1911–1.6.1913', '29.3.1911–14.6.1913', '', ''),
    ('R019597', 1913, 1913, '1.6.1913–4.7.1913', '14.6.1913–17.7.1913', 'Fell after the defeat in the Second Balkan War', '第二次巴尔干战争战败后下台'),
    ('R019598', 1913, 1918, '4.7.1913–21.6.1918', '17.7.1913–21.6.1918', 'Took Bulgaria into the First World War (1915)', '使保加利亚参加第一次世界大战（1915年）'),
    ('R019599', 1918, 1918, '21.6.1918–28.11.1918', '=', '', ''),
    ('R019600', 1918, 1919, '28.11.1918–6.10.1919', '28.11.1918–7.10.1919', '', ''),
    ('R019602', 1919, 1923, '6.10.1919–9.6.1923', '7.10.1919–9.6.1923', 'Deposed by the coup of 9 June 1923 and killed', '为1923年6月9日政变所废并遇害'),
    ('R019603', 1923, 1926, '9.6.1923–4.1.1926', '=', '', ''),
    ('R019604', 1926, 1931, '4.1.1926–29.6.1931', '=', '', ''),
    ('R019605', 1931, 1931, '29.6.1931–12.10.1931', '=', '', ''),
    ('R019606', 1931, 1934, '12.10.1931–19.5.1934', '=', 'Deposed by the Zveno coup', '为兹韦诺政变所废')]
assert len(BKPM) == 31
for rid, s, e, wiki, ws, xe, xz in BKPM:
    chk_id(rid, s, e, wiki, ws, (xe + '. ' if xe else '') + (OS_EN if s < 1916 else 'Chairman of the Council of Ministers'),
           (xz + '。' if xz else '') + (OS_ZH if s < 1916 else '大臣会议主席'), title_id=CCM_T)
for en, zh, s, e, wiki, ws, xe, xz in [
        ('Kimon Georgiev', '基蒙·格奥尔基耶夫', 1934, 1935, '19.5.1934–22.1.1935', '=', 'Head of the Zveno government after the coup', '政变后兹韦诺政府首脑'),
        ('Pencho Zlatev', '彭乔·兹拉捷夫', 1935, 1935, '22.1.1935–21.4.1935', '=', 'A general (WorldStatesmen: "Petko Ivanov Zlatev")', '将军（WorldStatesmen作“佩特科·伊万诺夫·兹拉捷夫”）'),
        ('Andrey Toshev', '安德烈·托舍夫', 1935, 1935, '21.4.1935–23.11.1935', '21.4.1935–24.11.1935', '', ''),
        ('Georgi Kyoseivanov', '格奥尔基·克谢伊万诺夫', 1935, 1940, '23.11.1935–16.2.1940', '24.11.1935–16.2.1940', 'Four governments under Boris III\'s personal regime',
         '鲍里斯三世个人统治下之四届政府'),
        ('Bogdan Filov', '博格丹·菲洛夫', 1940, 1943, '16.2.1940–9.9.1943', '=', 'Signed the Tripartite Pact (1 March 1941); Gabrovski acted five days after him (not entered)',
         '签署三国同盟条约（1941年3月1日）；其后加布罗夫斯基代理五日（不录）'),
        ('Dobri Bozhilov', '多布里·博日洛夫', 1943, 1944, '14.9.1943–1.6.1944', '=', '', ''),
        ('Ivan Bagryanov', '伊万·巴格里亚诺夫', 1944, 1944, '1.6.1944–2.9.1944', '=', '', ''),
        ('Konstantin Muraviev', '康斯坦丁·穆拉维耶夫', 1944, 1944, '2.9.1944–9.9.1944', '=', 'A full appointment of seven days, ended by the coup of 9 September 1944',
         '正式任命，七日，为1944年9月9日政变所终'),
        ('Kimon Georgiev', '基蒙·格奥尔基耶夫', 1944, 1946, '9.9.1944–15.9.1946', '9.9.1944–23.11.1946', 'Fatherland Front government under the regency; ' + CLIP_EN +
         ' (continued in the People\'s Republic to 23 November 1946)', '摄政下之祖国阵线政府；' + CLIP_ZH + '（人民共和国时期续任至1946年11月23日）')]:
    add(BK, HOG, CCM_T, en, zh, s, e, wiki, ws, xe, xz)

# --- the People's Republic of Bulgaria: 11 legacy rows, 1 moved in, 12 added
assert len(d.rulers(BP)) == 11
d.move_rulers(['R022819'], BP, reason='Mladenov\'s presidency (3 April – 6 July 1990) lies inside the People\'s Republic, which ended on 15 November 1990', source=SB)
for rid, s, e, wiki, ws, xe, xz, kw in [
        ('R020762', 1946, 1947, '15.9.1946–9.12.1947', '=', 'Chairman of the Provisional Presidency', '临时主席团主席', {}),
        ('R020764', 1947, 1950, '9.12.1947–27.5.1950', '=', '', '', {}),
        ('R020766', 1950, 1958, '27.5.1950–27.11.1958', '=', 'Died in office; Kulishev and Georgiev acted three days (not entered)', '在任逝世；库利舍夫与格奥尔基耶夫代理三日（不录）', {}),
        ('R020768', 1958, 1964, '30.11.1958–20.4.1964', '=', 'Died in office', '在任逝世', {}),
        ('R020769', 1964, 1971, '23.4.1964–7.7.1971', '=', 'Of the Agrarian Union, the communists\' ally', '农民联盟成员，共产党之盟党', {}),
        ('R020770', 1971, 1989, '7.7.1971–17.11.1989', '=', 'Chairman of the State Council under the constitution of 1971', '依1971年宪法任国务委员会主席', {}),
        ('R020772', 1989, 1990, '17.11.1989–3.4.1990', '=', 'Chairman of the State Council, then president (the next row)', '国务委员会主席，其后任总统（见下行）', {}),
        ('R022819', 1990, 1990, '3.4.1990–6.7.1990', '3.4.1990–24.7.1990', 'Chairman (President) of the Republic, elected by parliament; resigned after the "tanks" '
         'remark; Stanko Todorov and Nikolai Todorov acted under a month (not entered)', '国会选出之共和国主席（总统）；因“坦克”言论辞职；斯坦科·托多罗夫与尼古拉·托多罗夫代理'
         '不足一月（不录）', {'title_id': CREP}),
        ('R020763', 1946, 1949, '27.12.1948–2.7.1949', '4.1.1948–2.7.1949', 'The party\'s leader from his return to Bulgaria (November 1945), its general secretary from '
         'the rename of December 1948 (enwiki) or January 1948 (WorldStatesmen); Traycho Kostov was formal first secretary to January 1948 (not entered); also '
         'prime minister; died in office', '自归国（1945年11月）起为党的领导人，1948年12月改名（英文维基）或1948年1月（WorldStatesmen）起任总书记；特赖乔·科斯托夫至1948年1月为'
         '名义上之第一书记（不录）；兼任总理；在任逝世', {'cert': PR}),
        ('R020765', 1949, 1954, '2.7.1949–4.3.1954', '2.7.1949–26.1.1954', 'WorldStatesmen: a collective secretariat to 8 November 1950. Led the party from Dimitrov\'s death',
         'WorldStatesmen：至1950年11月8日为集体书记处。季米特洛夫逝世后领导该党', {}),
        ('R020767', 1954, 1989, '4.3.1954–10.11.1989', '=', 'First secretary, general secretary from 1981; removed by the Politburo', '第一书记，1981年起为总书记；为政治局撤换', {}),
        ('R020771', 1989, 1990, '10.11.1989–2.2.1990', '=', 'The party\'s leading role was removed on 15 January 1990', '党的领导地位于1990年1月15日取消', {})]:
    chk_id(rid, s, e, wiki, ws, xe, xz, **kw)
add(BP, HOS, CREP, 'Zhelyu Zhelev', '热柳·热列夫', 1990, 1990, '1.8.1990–15.11.1990', '=', 'Elected chairman of the republic by the Grand National Assembly; ' + CLIP_EN +
    ' (continued in the Republic, the next polity)', '大国民议会选为共和国主席；' + CLIP_ZH + '（于后续之共和国续任）')
for en, zh, s, e, wiki, ws, xe, xz, kw in [
        ('Kimon Georgiev', '基蒙·格奥尔基耶夫', 1946, 1946, '15.9.1946–23.11.1946', '=', CLIP_EN + ' (from the tsardom)', CLIP_ZH + '（承自沙皇国）', {}),
        ('Georgi Dimitrov', '格奥尔基·季米特洛夫', 1946, 1949, '23.11.1946–2.7.1949', '=', 'Died in office', '在任逝世', {}),
        ('Vasil Kolarov', '瓦西尔·科拉罗夫', 1949, 1950, '2.7.1949–23.1.1950', '=', 'Acting to 20 July 1949; died in office', '至1949年7月20日为代理；在任逝世', {}),
        ('Valko Chervenkov', '瓦尔科·切尔文科夫', 1950, 1956, '23.1.1950–17.4.1956', '23.1.1950–18.4.1956', 'Acting to 3 February 1950', '至1950年2月3日为代理', {}),
        ('Anton Yugov', '安东·尤戈夫', 1956, 1962, '17.4.1956–19.11.1962', '18.4.1956–27.11.1962', '', '', {}),
        ('Todor Zhivkov', '托多尔·日夫科夫', 1962, 1971, '19.11.1962–7.7.1971', '5.11.1962–9.7.1971', 'Also party leader', '兼任党的领导人', {}),
        ('Stanko Todorov', '斯坦科·托多罗夫', 1971, 1981, '7.7.1971–16.6.1981', '9.7.1971–18.6.1981', '', '', {}),
        ('Grisha Filipov', '格里沙·菲利波夫', 1981, 1986, '16.6.1981–21.3.1986', '18.6.1981–24.3.1986', '', '', {}),
        ('Georgi Atanasov', '格奥尔基·阿塔纳索夫', 1986, 1990, '21.3.1986–3.2.1990', '24.3.1986–8.2.1990', '', '', {}),
        ('Andrey Lukanov', '安德烈·卢卡诺夫', 1990, 1990, '3.2.1990–15.11.1990', '8.2.1990–15.11.1990', CLIP_EN + ' (continued in the Republic to 7 December 1990)',
         CLIP_ZH + '（于共和国续任至1990年12月7日）', {})]:
    add(BP, HOG, CCM, en, zh, s, e, wiki, ws, xe, xz, **kw)

# --- the Republic of Bulgaria: 32 legacy rows (1 moved out)
assert len(d.rulers(BR)) == 31
for rid, s, e, wiki, ws, xe, xz, kw in [
        ('R022822', 1990, 1997, '15.11.1990–22.1.1997', '1.8.1990–22.1.1997', 'Chairman of the republic to 22 January 1992 (WorldStatesmen: to 13 July 1991), then '
         'directly elected president; ' + CLIP_EN + ' (from 1 August 1990 in the People\'s Republic)', '至1992年1月22日为共和国主席（WorldStatesmen：至1991年7月13日），其后为直选'
         '总统；' + CLIP_ZH + '（1990年8月1日起于人民共和国）', {}),
        ('R022829', 1997, 2002, '22.1.1997–22.1.2002', '=', '', '', {}),
        ('R022831', 2002, 2012, '22.1.2002–22.1.2012', '=', 'Two terms', '两任', {}),
        ('R022834', 2012, 2017, '22.1.2012–22.1.2017', '=', '', '', {}),
        ('R022841', 2017, 2026, '22.1.2017–23.1.2026', '=', 'Resigned before the end of his second term to lead a party into the election of April 2026 (news reports)',
         '于第二任期届满前辞职，率政党参加2026年4月选举（新闻报道）', {'src': SBN}),
        ('R022848', 2026, '', '23.1.2026–present', '=', 'The vice-president, who succeeded on Radev\'s resignation (news reports)', '副总统，于拉德夫辞职后继任（新闻报道）', {'src': SBN}),
        ('R022820', 1990, 1990, '15.11.1990–7.12.1990', '15.11.1990–20.12.1990', CLIP_EN + ' (from 3 February 1990 in the People\'s Republic); prime minister (the style '
         'from 22 September 1990)', CLIP_ZH + '（1990年2月3日起于人民共和国）；总理（1990年9月22日起之称谓）', {}),
        ('R022821', 1990, 1991, '7.12.1990–8.11.1991', '20.12.1990–8.11.1991', 'A non-party government of national consensus', '无党派之民族共识政府', {}),
        ('R022823', 1991, 1992, '8.11.1991–30.12.1992', '8.11.1991–29.12.1992', '', '', {}),
        ('R022824', 1992, 1994, '30.12.1992–17.10.1994', '=', '', '', {}),
        ('R022825', 1994, 1995, '17.10.1994–25.1.1995', '=', 'Caretaker prime minister', '看守总理', {'acting': T}),
        ('R022826', 1995, 1997, '25.1.1995–13.2.1997', '25.1.1995–12.2.1997', 'Resigned in the crisis of 1996–1997', '1996—1997年危机中辞职', {}),
        ('R022827', 1997, 1997, '13.2.1997–21.5.1997', '12.2.1997–21.5.1997', 'Caretaker prime minister', '看守总理', {'acting': T}),
        ('R022828', 1997, 2001, '21.5.1997–24.7.2001', '=', '', '', {}),
        ('R022830', 2001, 2005, '24.7.2001–16.8.2005', '24.7.2001–17.8.2005', 'The former Tsar Simeon II', '前沙皇西梅昂二世', {}),
        ('R022832', 2005, 2009, '16.8.2005–27.7.2009', '17.8.2005–27.7.2009', '', '', {}),
        ('R022833', 2009, 2013, '27.7.2009–13.3.2013', '=', '', '', {}),
        ('R022835', 2013, 2013, '13.3.2013–29.5.2013', '=', 'Caretaker prime minister', '看守总理', {'acting': T}),
        ('R022836', 2013, 2014, '29.5.2013–6.8.2014', '29.5.2013–5.8.2014', '', '', {}),
        ('R022837', 2014, 2014, '6.8.2014–7.11.2014', '5.8.2014–7.11.2014', 'Caretaker prime minister', '看守总理', {'acting': T}),
        ('R022838', 2014, 2017, '7.11.2014–27.1.2017', '=', '', '', {}),
        ('R022839', 2017, 2017, '27.1.2017–4.5.2017', '=', 'Caretaker prime minister', '看守总理', {'acting': T}),
        ('R022840', 2017, 2021, '4.5.2017–12.5.2021', '=', '', '', {}),
        ('R022842', 2021, 2021, '12.5.2021–16.9.2021; 16.9.2021–13.12.2021', '12.5.2021–13.12.2021', 'Caretaker prime minister of two caretaker cabinets', '两届看守内阁之看守总理',
         {'acting': T}),
        ('R022843', 2021, 2022, '13.12.2021–1.8.2022', '13.12.2021–2.8.2022', '', '', {}),
        ('R022844', 2022, 2023, '2.8.2022–2.2.2023; 2.2.2023–6.6.2023', '2.8.2022–6.6.2023', 'Caretaker prime minister of two caretaker cabinets', '两届看守内阁之看守总理',
         {'acting': T}),
        ('R022845', 2023, 2024, '6.6.2023–9.4.2024', '=', '', '', {}),
        ('R022846', 2024, 2025, '9.4.2024–27.8.2024; 27.8.2024–16.1.2025', '9.4.2024–16.1.2025', 'Caretaker prime minister of two caretaker cabinets', '两届看守内阁之看守总理',
         {'acting': T}),
        ('R022847', 2025, 2026, '16.1.2025–19.2.2026', '=', 'Resigned after the anti-corruption protests of December 2025', '2025年12月反腐抗议后辞职', {}),
        ('R022849', 2026, 2026, '19.2.2026–8.5.2026', '=', 'Caretaker prime minister', '看守总理', {'acting': T}),
        ('R022850', 2026, '', '8.5.2026–present', '=', 'Elected by parliament 124–70 and sworn in with his Progressive Bulgaria cabinet on 8 May 2026 (news reports)',
         '国会以124票对70票选出，2026年5月8日与其“进步保加利亚”内阁宣誓就职（新闻报道）', {'src': SBN})]:
    chk_id(rid, s, e, wiki, ws, xe, xz, **kw)

# --- the Principality of Albania: 17 legacy rows, 12 added (D1 a: from 1912)
assert len(d.rulers(AP)) == 17
add(AP, HOS, CPG, 'Ismail Qemali', '伊斯梅尔·捷马利', 1912, 1914, '28.11.1912–22.1.1914', '=', 'Proclaimed independence at Vlorë and headed the Provisional Government '
    '(formed 4 December 1912, as the enwiki list of prime ministers dates it) until he resigned to the International Commission of Control', '于发罗拉宣布独立并主持临时政府'
    '（1912年12月4日组成，英文维基总理列表据此起算），至向国际监督委员会辞职')
add(AP, HOS, CIA, 'Fejzi Alizoti', '费伊齐·阿利佐蒂', 1914, 1914, '22.1.1914–7.3.1914', '22.1.1914–17.3.1914', 'Chairman of the Central Administration under the International '
    'Commission of Control (enwiki); director-general of internal affairs (WorldStatesmen); acting until the prince arrived', '国际监督委员会下之中央行政委员会主席（英文维基）；'
    '内政总长（WorldStatesmen）；代理至亲王抵达', acting=T, cert=PR)
for rid, s, e, wiki, ws, xe, xz, kw in [
        ('R019743', 1914, 1916, '7.3.1914–3.9.1914', '=', 'WorldStatesmen: formally in exile to 31 January 1925. Left on 3 September 1914 and never abdicated; the row runs to '
         'the end of the first span, his reign continuing in exile', 'WorldStatesmen：名义上流亡至1925年1月31日。1914年9月3日离去且始终未退位；本行至第一时段之末，其在流亡中仍在位', {}),
        ('R023919', 1918, 1925, '', '7.3.1914–31.1.1925', 'Not in the enwiki list, where the High Council stands for him; WorldStatesmen gives his formal reign in exile. The absent prince, in whose place the High '
         'Council of Regency acted from 1920, until the republic', '英文维基列表未列，以最高委员会代之；WorldStatesmen记其名义上之流亡在位。缺位之亲王，1920年起由最高摄政委员会代行其职，至共和', {'cert': PR}),
        ('R019741', 1914, 1914, '14.3.1914–3.9.1914', '17.3.1914–3.9.1914', 'Prime minister under the prince', '亲王治下之总理', {}),
        ('R019742', 1914, 1916, '5.10.1914–27.1.1916', '5.10.1914–27.2.1916', 'Chairman of the Provisional Government at Durrës; in exile from 24 February 1916; Ndroqi\'s '
         'council of 23 September – 5 October 1914 not entered (under a month)', '都拉斯临时政府主席；1916年2月24日起流亡；恩德罗奇1914年9月23日—10月5日之议会不录（不足一月）',
         {'title_id': CPG}),
        ('R019744', 1918, 1920, '25.12.1918–29.1.1920', '25.12.1918–20.2.1920', 'Chairman of the Provisional Government formed by the Congress of Durrës',
         '都拉斯大会所组临时政府之主席', {'title_id': CPG}),
        ('R019745', 1920, 1920, '30.1.1920–14.11.1920', '11.2.1920–20.11.1920', 'The government of the Congress of Lushnjë', '卢什涅大会之政府', {}),
        ('R019746', 1920, 1921, '15.11.1920–16.10.1921', '20.11.1920–16.10.1921', '', '', {}),
        ('R019747', 1921, 1921, '16.10.1921–6.12.1921', '=', 'Koculi\'s one-day government that followed is not entered', '其后科丘利一日之政府不录', {}),
        ('R019748', 1921, 1921, '7.12.1921–12.12.1921', '=', 'A full appointment of five days', '正式任命，五日', {}),
        ('R019750', 1921, 1922, '24.12.1921–2.12.1922', '=', 'Then a member of the High Council (next rows)', '其后任最高委员会成员（见摄政行）', {}),
        ('R019751', 1922, 1924, '2.12.1922–25.2.1924', '=', 'Evangjeli\'s interim of February–March 1924 not entered (under a month)', '1924年2—3月埃万杰利之过渡不录（不足一月）', {}),
        ('R019752', 1924, 1924, '3.3.1924–27.5.1924', '5.3.1924–27.5.1924', '', '', {}),
        ('R019753', 1924, 1924, '31.5.1924–10.6.1924', '27.5.1924–10.6.1924', 'A full appointment of under a month, ended by the June Revolution', '正式任命，不足一月，为六月革命所终', {}),
        ('R019754', 1924, 1924, '16.6.1924–24.12.1924', '10.6.1924–24.12.1924', 'Leader of the June Revolution; also acting for the High Council from 2 July 1924 '
         '(enwiki "High Council of Regency"); overthrown by Zogu', '六月革命领袖；1924年7月2日起兼代最高委员会（英文维基“最高摄政委员会”）；为索古推翻', {}),
        ('R019756', 1925, 1925, '6.1.1925–31.1.1925', '=', 'Then president of the republic', '其后任共和国总统', {})]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SA, **kw)
chk_id('R019755', 1924, 1925, '', '24.12.1924–6.1.1925', 'WorldStatesmen only: a thirteen-day government after Zogu retook Tirana (not in the enwiki list)',
       '仅见于WorldStatesmen：索古重夺地拉那后十三日之政府（英文维基列表未列）', src=SA, cert=PR)
chk_id('R019749', 1921, 1922, '22.12.1921–2.12.1922', '25.12.1921–3.10.1922', 'Member of the High Council of Regency (enwiki "High Council of Regency"), not prime '
       'minister as the legacy row had it (Xhafer Ypi was prime minister)', '最高摄政委员会成员（英文维基“最高摄政委员会”），非旧行所记之总理（时任总理为贾费尔·伊皮）', src=SA,
       role=REG, title_id=RGT)
for en, zh, s, e, wiki, ws, xe, xz in [
        ('Aqif Pasha Elbasani', '阿基夫帕夏·爱尔巴桑尼', 1920, 1921, '31.1.1920–22.12.1921', '31.1.1920–25.12.1921', 'Member of the first High Council (WorldStatesmen\'s '
         '"to 22 Dec 1922" read against its own council dates)', '第一届最高委员会成员（WorldStatesmen之“至1922年12月22日”与其本身之委员会日期不合）'),
        ('Luigj Bumçi', '卢伊吉·布姆奇', 1920, 1921, '31.1.1920–22.12.1921', '31.1.1920–25.12.1921', 'Catholic bishop, member of the first High Council', '天主教主教，第一届最高委员会成员'),
        ('Mihal Turtulli', '米哈尔·图尔图利', 1920, 1921, '31.1.1920–22.12.1921', '31.1.1920–25.12.1921', 'Member of the first High Council', '第一届最高委员会成员'),
        ('Abdi Toptani', '阿布迪·托普塔尼', 1920, 1921, '31.1.1920–25.5.1921', '31.1.1920–25.12.1921', 'Member of the first High Council', '第一届最高委员会成员'),
        ('Ndoc Pistulli', '恩多茨·皮斯图利', 1921, 1922, '22.12.1921–2.12.1922', '25.12.1921–3.10.1922', 'Member of the second High Council', '第二届最高委员会成员'),
        ('Refik Toptani', '雷菲克·托普塔尼', 1921, 1925, '22.12.1921–31.1.1925', '25.12.1921–31.1.1925', 'Member of the second High Council (absent June–December 1924)',
         '第二届最高委员会成员（1924年6—12月缺席）'),
        ('Sotir Peci', '索蒂尔·佩奇', 1921, 1925, '22.12.1921–31.1.1925', '25.12.1921–31.1.1925', 'Member of the second High Council (absent July–November 1924)',
         '第二届最高委员会成员（1924年7—11月缺席）'),
        ('Xhafer Ypi', '贾费尔·伊皮', 1922, 1925, '2.12.1922–31.1.1925', '=', 'Member of the High Council after his premiership', '卸任总理后任最高委员会成员'),
        ('Gjon Çoba', '乔恩·乔巴', 1922, 1924, '2.12.1922–24.5.1924', '=', 'Member of the High Council', '最高委员会成员')]:
    add(AP, REG, RGT, en, zh, s, e, wiki, ws, xe, xz)
add(AP, HOG, PMK, 'Idhomen Kosturi', '伊多门·科斯图里', 1921, 1921, '12.12.1921–24.12.1921', '=', 'A full appointment of under a month', '正式任命，不足一月')

# --- the Albanian Republic and Kingdom
assert len(d.rulers(AR)) == 1 and len(d.rulers(AK)) == 5
chk_id('R020256', 1925, 1928, '31.1.1925–1.9.1928', '=', 'President and head of the government (the office of prime minister abolished)', '总统兼政府首脑（总理一职废除）', src=SA)
for rid, s, e, wiki, ws, xe, xz in [
        ('R020314', 1928, 1939, '1.9.1928–9.4.1939', '1.9.1928–8.4.1939', 'King of the Albanians; fled the invasion; deposed in absence (1946)', '阿尔巴尼亚人之王；入侵时出逃；1946年被缺席废黜'),
        ('R020313', 1928, 1930, '5.9.1928–5.3.1930', '5.9.1928–6.3.1930', 'Kostaq Kotta in the enwiki list', '英文维基列表作“科斯塔克·科塔”'),
        ('R020315', 1930, 1935, '6.3.1930–16.10.1935', '6.3.1930–22.10.1935', '', ''),
        ('R020316', 1935, 1936, '21.10.1935–7.11.1936', '22.10.1935–9.11.1936', '', ''),
        ('R020317', 1936, 1939, '9.11.1936–7.4.1939', '9.11.1936–8.4.1939', '', '')]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SA)

# --- the People's Socialist Republic of Albania: 5 legacy rows, 4 added
assert len(d.rulers(AS)) == 5
for rid, s, e, wiki, ws, xe, xz in [
        ('R020773', 1944, 1953, '26.5.1944–1.8.1953', '27.5.1944–1.8.1953', 'Chairman of the Anti-Fascist Council (in dissidence until October 1944), of the Constituent '
         'Assembly (1946) and of the Presidium; ' + CLIP_EN + ' (from October 1944)', '反法西斯委员会主席（1944年10月前为反对派）、制宪议会（1946年）与主席团主席；' + CLIP_ZH + '（自1944年10月）'),
        ('R020775', 1953, 1982, '1.8.1953–22.11.1982', '=', '', ''),
        ('R020776', 1982, 1991, '22.11.1982–29.4.1991', '=', 'Then president of the Republic (next polity)', '其后任共和国总统（下一政体）'),
        ('R020774', 1944, 1985, '8.11.1941–11.4.1985', '=', 'Dates from the enwiki article "Enver Hoxha"; general secretary, first secretary from 1954; ' + CLIP_EN + '; died in office',
         '日期据英文维基“恩维尔·霍查”条目；总书记，1954年起为第一书记；' + CLIP_ZH + '；在任逝世'),
        ('R020777', 1985, 1991, '13.4.1985–13.6.1991', '13.4.1985–4.5.1991', 'Dates from the enwiki article "Ramiz Alia"; ' + CLIP_EN + ' (29 April 1991); the leading role was abolished in December 1990',
         '日期据英文维基“拉米兹·阿利雅”条目；' + CLIP_ZH + '（1991年4月29日）；党的领导地位于1990年12月废除')]:
    chk_id(rid, s, e, wiki, ws, xe, xz, src=SA)
for en, zh, s, e, wiki, ws, xe, xz in [
        ('Enver Hoxha', '恩维尔·霍查', 1944, 1954, '20.10.1944–19.7.1954', '28.5.1944–20.7.1954', 'Chairman of the Anti-Fascist Committee in dissidence before the polity\'s '
         'start, then of the Democratic Government and the Council of Ministers', '本政体起始前为反对派之反法西斯委员会主席，其后为民主政府与部长会议主席'),
        ('Mehmet Shehu', '穆罕默德·谢胡', 1954, 1981, '19.7.1954–17.12.1981', '20.7.1954–18.12.1981', 'Died in office (officially suicide)', '在任身亡（官方称自杀）'),
        ('Adil Çarçani', '阿迪尔·恰尔恰尼', 1981, 1991, '18.12.1981–22.2.1991', '=',
         'The list\'s "18 December 1982" corrected from his article; acting to 15 January 1982 (WorldStatesmen)', '列表之“1982年12月18日”据其本人条目更正；至1982年1月15日为代理（WorldStatesmen）'),
        ('Fatos Nano', '法托斯·纳诺', 1991, 1991, '22.2.1991–29.4.1991', '=', CLIP_EN + ' (continued in the Republic to June 1991)', CLIP_ZH + '（于共和国续任至1991年6月）')]:
    add(AS, HOG, CCM, en, zh, s, e, wiki, ws, xe, xz)

# --- the Republic of Albania: 20 legacy rows
assert len(d.rulers(AL)) == 20
for rid, s, e, wiki, ws, xe, xz, kw in [
        ('R022984', 1991, 1992, '30.4.1991–3.4.1992', '29.4.1991–3.4.1992', 'Islami and Arbnori acted three days each (not entered)', '伊斯拉米与阿尔布诺里各代理三日（不录）', {}),
        ('R022986', 1992, 1997, '9.4.1992–24.7.1997', '9.4.1992–23.7.1997', 'Gjinushi acted for hours (not entered)', '吉努希代理数小时（不录）', {}),
        ('R022990', 1997, 2002, '24.7.1997–24.7.2002', '=', '', '', {}),
        ('R022995', 2002, 2007, '24.7.2002–24.7.2007', '=', '', '', {}),
        ('R022997', 2007, 2012, '24.7.2007–24.7.2012', '=', '', '', {}),
        ('R022998', 2012, 2017, '24.7.2012–24.7.2017', '=', '', '', {}),
        ('R023000', 2017, 2022, '24.7.2017–24.7.2022', '=', '', '', {}),
        ('R023001', 2022, '', '24.7.2022–present', '=', 'In office in November 2026 (news reports)', '2026年11月仍在任（新闻报道）', {'src': SAN}),
        ('R022982', 1991, 1991, '29.4.1991–4.6.1991', '29.4.1991–11.6.1991', CLIP_EN + ' (from 22 February 1991 in the People\'s Socialist Republic)', CLIP_ZH +
         '（1991年2月22日起于社会主义人民共和国）', {}),
        ('R022983', 1991, 1991, '5.6.1991–10.12.1991', '11.6.1991–18.12.1991', 'Government of national stability', '民族稳定政府', {}),
        ('R022985', 1991, 1992, '10.12.1991–4.4.1992', '18.12.1991–13.4.1992', 'A non-party caretaker', '无党派看守', {}),
        ('R022987', 1992, 1997, '13.4.1992–25.3.1997', '13.4.1992–11.3.1997', 'enwiki\'s end overlaps Fino\'s start (13 March 1997)', '英文维基之止日与菲诺之始日（1997年3月13日）重叠', {}),
        ('R022988', 1997, 1997, '13.3.1997–25.7.1997', '11.3.1997–25.7.1997', 'Government of national reconciliation in the crisis', '危机中之民族和解政府', {}),
        ('R022989', 1997, 1998, '25.7.1997–28.9.1998', '25.7.1997–2.10.1998', '', '', {}),
        ('R022991', 1998, 1999, '28.9.1998–29.10.1999', '2.10.1998–29.10.1999', '', '', {}),
        ('R022992', 1999, 2002, '29.10.1999–29.1.2002', '29.10.1999–22.2.2002', '', '', {}),
        ('R022993', 2002, 2002, '7.2.2002–24.7.2002', '22.2.2002–29.7.2002', '', '', {}),
        ('R022994', 2002, 2005, '24.7.2002–8.9.2005', '29.7.2002–10.9.2005', '', '', {}),
        ('R022996', 2005, 2013, '8.9.2005–11.9.2013', '10.9.2005–15.9.2013', '', '', {}),
        ('R022999', 2013, '', '11.9.2013–present', '15.9.2013–present', 'Fourth government from 2025; in office in November 2026 amid protests (news reports)',
         '2025年起第四届政府；2026年11月抗议中仍在任（新闻报道）', {'src': SAN})]:
    kw.setdefault('src', SA)
    chk_id(rid, s, e, wiki, ws, xe, xz, **kw)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
ALL = (BK, BP, BR, AP, AR, AK, AS, AL)
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])

for pid_, s, e, val, nen, nzh, cert in [
        (BK, 1879, 1881, 'gov.mon.constitutional', 'The Tarnovo Constitution (1879): an elected hereditary prince, ministers and a single-chamber National Assembly',
         '特尔诺沃宪法（1879年）：选立之世袭大公、大臣与一院制国民议会', C),
        (BK, 1881, 1883, 'gov.mon.absolute', 'The prince\'s full powers granted by the Grand National Assembly at Svishtov (July 1881), the constitution suspended',
         '斯维什托夫大国民议会授予大公全权（1881年7月），宪法中止', C),
        (BK, 1883, 1934, 'gov.mon.constitutional', 'The restored Tarnovo Constitution (September 1883), amended 1893 and 1911; parliamentary governments, under strong princely '
         'influence before 1918 and the Tsankov and Lyapchev regimes of 1923–1931', '恢复之特尔诺沃宪法（1883年9月），1893与1911年修订；议会制政府，1918年前君主影响甚大，'
         '1923—1931年为曾科夫与利亚普切夫政权', C),
        (BK, 1934, 1944, 'gov.mon.absolute', 'The Zveno coup (May 1934) dissolved parliament and banned the parties; from 1935 Boris III ruled personally through '
         'non-party governments, with a partyless assembly from 1938', '兹韦诺政变（1934年5月）解散议会、取缔政党；1935年起鲍里斯三世透过无党派政府个人统治，1938年起设无政党议会', PR),
        (BK, 1944, 1946, 'gov.mon.constitutional', 'The Tarnovo Constitution under the second regency, with the communist-dominated Fatherland Front government under Soviet '
         'occupation', '第二届摄政下之特尔诺沃宪法，苏联占领下以共产党为主导之祖国阵线政府', PR),
        (BP, 1946, 1990, 'gov.party.communist', 'The Bulgarian Communist Party as the leading force under the constitutions of 1947 and 1971 (Article 1 of 1971); the '
         'leading role was removed on 15 January 1990', '依1947与1971年宪法以保加利亚共产党为领导力量（1971年宪法第1条）；1990年1月15日取消其领导地位', C),
        (BR, 1990, 1991, 'gov.provisional', 'The Grand National Assembly elected in June 1990 sat as a constituent assembly, with a chairman of the republic it elected',
         '1990年6月选出之大国民议会为制宪议会，另选共和国主席', PR),
        (BR, 1991, '', 'gov.rep.parliamentary', 'The constitution of 1991: a parliamentary republic with a directly elected president', '1991年宪法：设直选总统之议会制共和国', C),
        (AP, 1912, 1914, 'gov.provisional', 'The Provisional Government and Council of Elders (Pleqnia) of the Assembly of Vlorë, then the International Commission of '
         'Control', '发罗拉大会之临时政府与长老会，其后为国际监督委员会', C),
        (AP, 1914, 1916, 'gov.mon.constitutional', 'The Organic Statute (10 April 1914): a hereditary prince with ministers; from October 1914 Essad Pasha\'s provisional '
         'government in the prince\'s absence', '《组织法》（1914年4月10日）：世袭亲王与大臣；1914年10月起亲王缺位，埃萨德帕夏之临时政府', PR),
        (AP, 1918, 1925, 'gov.mon.constitutional', 'The Statute of Lushnjë (1920, extended 1922): the High Council of Regency for the absent prince, a Senate and ministers '
         'responsible to it; before 1920 the provisional government of Durrës', '《卢什涅规约》（1920年，1922年扩充）：最高摄政委员会代缺位亲王，设参议院与对其负责之大臣；1920年前'
         '为都拉斯临时政府', PR),
        (AR, 1925, 1928, 'gov.rep.presidential', 'The Fundamental Statute of 1925: a president elected for seven years who headed the government, with broad powers; in '
         'practice Zogu\'s authoritarian rule', '1925年《根本法》：任期七年、兼任政府首脑之总统，权力广泛；实为索古之威权统治', PR),
        (AK, 1928, 1939, 'gov.mon.constitutional', 'The statute of 1 December 1928: a constitutional monarchy with a parliament, in practice Zog\'s personal rule',
         '1928年12月1日宪章：设议会之君主立宪制，实为索古个人统治', PR),
        (AS, 1944, 1991, 'gov.party.communist', 'The Communist Party (the Party of Labour from 1948) as the sole party under the constitutions of 1946 and 1976; the '
         'Democratic Government of 1944–1946 was communist-led; the leading role was abolished in December 1990', '依1946与1976年宪法以共产党（1948年起为劳动党）为唯一政党；'
         '1944—1946年民主政府由共产党领导；党的领导地位于1990年12月废除', C),
        (AL, 1991, '', 'gov.rep.parliamentary', 'The Law on Major Constitutional Provisions (1991) and the constitution of 1998: a parliamentary republic with a president '
         'elected by parliament', '《主要宪法条款法》（1991年）与1998年宪法：总统由议会选出之议会制共和国', C)]:
    A(pid_, 'government_type', val, '', s, e, nen, nzh, cert=cert)
A(BP, 'ideology', 'ideo.marxism_leninism', 'official', 1946, 1990, 'Marxism–Leninism of the Bulgarian Communist Party', '保加利亚共产党之马克思列宁主义')
A(AS, 'ideology', 'ideo.marxism_leninism', 'official', 1944, 1991, 'Marxism–Leninism, in Hoxha\'s anti-revisionist form', '马克思列宁主义，霍查之反修正主义形式')
A(AS, 'ideology', 'ideo.state_atheism', 'official', 1967, 1990, 'The ban on religion (1967) and the constitution of 1976 (Article 37) made Albania an atheist state '
  'until worship was permitted again (November 1990)', '禁绝宗教（1967年）与1976年宪法（第37条）使阿尔巴尼亚成为无神论国家，至1990年11月重新允许宗教活动', cert=C)
for pid_, s, e, val, role, nen, nzh, cert in [
        (BK, 1879, 1946, 'rel.eastern_orthodoxy', 'official', 'The dominant religion of the state under the Tarnovo Constitution (Article 37)', '特尔诺沃宪法（第37条）定为国家主导宗教', C),
        (BK, 1879, 1946, 'rel.eastern_orthodoxy', 'majority', 'Orthodox 69.9% in the census of 1880 and 76.8% with Eastern Rumelia in 1887', '1880年人口普查东正教徒69.9%，'
         '并入东鲁米利亚后1887年为76.8%', PR),
        (BK, 1879, 1946, 'rel.islam', 'minor', 'Muslims 28.7% in the census of 1880 and 21.4% in 1887, declining by emigration', '1880年人口普查穆斯林28.7%，1887年21.4%，因外移而减少', PR),
        (BP, 1946, 1990, 'rel.eastern_orthodoxy', 'predominant', 'No state religion; Orthodox 86.6% in the census of 1992', '无国教；1992年人口普查东正教徒86.6%', PR),
        (BR, 1990, '', 'rel.eastern_orthodoxy', 'majority', 'The "traditional religion" of the constitution of 1991 (Article 13); Christians 64.7% and Muslims 9.8% in the census '
         'of 2021 (20.7% unspecified; WorldStatesmen)', '1991年宪法（第13条）所称之“传统宗教”；2021年人口普查基督徒64.7%、穆斯林9.8%（20.7%未申报；WorldStatesmen）', PR),
        (AP, 1912, 1916, 'rel.sunni_islam', 'majority', 'No state religion; Muslims about 70%, Orthodox about 20% and Catholics about 10% (estimates of the 1920s)', '无国教；'
         '穆斯林约70%、东正教徒约20%、天主教徒约10%（1920年代估计）', PR),
        (AP, 1918, 1925, 'rel.sunni_islam', 'majority', 'No state religion; Muslims about 70%, Orthodox about 20% and Catholics about 10% (estimates of the 1920s)', '无国教；'
         '穆斯林约70%、东正教徒约20%、天主教徒约10%（1920年代估计）', PR),
        (AR, 1925, 1928, 'rel.sunni_islam', 'majority', 'No state religion; Muslims about 70%', '无国教；穆斯林约70%', PR),
        (AK, 1928, 1939, 'rel.sunni_islam', 'majority', 'No state religion under the statute of 1928; Muslims about 70%', '1928年宪章下无国教；穆斯林约70%', PR),
        (AS, 1944, 1967, 'rel.sunni_islam', 'majority', 'Muslims about 70% before religion was banned (1967)', '1967年禁绝宗教前穆斯林约70%', PR),
        (AL, 1991, '', 'rel.sunni_islam', 'majority', 'No state religion; Muslims 56.7% in the census of 2011 (with Catholics 10.0%, Orthodox 6.8%)', '无国教；2011年人口普查穆斯林56.7%'
         '（天主教徒10.0%，东正教徒6.8%）', PR)]:
    A(pid_, 'religion', val, role, s, e, nen, nzh, cert=cert)
for pid_, s, e, val, role, nen, nzh, cert in [
        (BK, 1879, 1946, 'lang.bulgarian', 'official', 'Bulgarian', '保加利亚语', C),
        (BK, 1879, 1946, 'lang.turkish', 'minor', 'Turkish mother tongue 26.2% in the census of 1880 and 19.3% in 1887', '1880年人口普查母语为土耳其语者26.2%，1887年19.3%', PR),
        (BP, 1946, 1990, 'lang.bulgarian', 'official', 'Bulgarian', '保加利亚语', C),
        (BR, 1990, '', 'lang.bulgarian', 'official', 'Bulgarian (constitution of 1991, Article 3)', '保加利亚语（1991年宪法第3条）', C),
        (AP, 1912, 1916, 'lang.albanian', 'official', 'Albanian', '阿尔巴尼亚语', C),
        (AP, 1918, 1925, 'lang.albanian', 'official', 'Albanian', '阿尔巴尼亚语', C),
        (AR, 1925, 1928, 'lang.albanian', 'official', 'Albanian', '阿尔巴尼亚语', C),
        (AK, 1928, 1939, 'lang.albanian', 'official', 'Albanian', '阿尔巴尼亚语', C),
        (AS, 1944, 1991, 'lang.albanian', 'official', 'Albanian (the Tosk-based standard from 1972)', '阿尔巴尼亚语（1972年起以托斯克方言为标准）', C),
        (AL, 1991, '', 'lang.albanian', 'official', 'Albanian', '阿尔巴尼亚语', C)]:
    A(pid_, 'language', val, role, s, e, nen, nzh, cert=cert)
for pid_, s, e, val, role, nen, nzh in [
        (BK, 1879, 1908, 'eth.bulgarian', 'majority', 'Bulgarian mother tongue 67.0% in the census of 1880 and 73.7% in 1887', '1880年人口普查母语为保加利亚语者67.0%，1887年73.7%'),
        (BK, 1908, 1946, 'eth.bulgarian', 'predominant', 'Bulgarians 81.1% in the census of 1910', '1910年人口普查保加利亚人81.1%'),
        (BK, 1879, 1946, 'eth.turkish', 'minor', 'Turkish speakers 26.2% (1880) and 19.3% (1887); Turks 16.9% in the census of 1892', '讲土耳其语者26.2%（1880年）与19.3%（1887年）；'
         '1892年人口普查土耳其人16.9%'),
        (BP, 1946, 1990, 'eth.bulgarian', 'predominant', 'Bulgarians 87.9% in the census of 1965', '1965年人口普查保加利亚人87.9%'),
        (BP, 1946, 1990, 'eth.turkish', 'small', 'Turks 9.5% in the census of 1965', '1965年人口普查土耳其人9.5%'),
        (BR, 1990, '', 'eth.bulgarian', 'predominant', 'Bulgarians 85.7% in the census of 1992; 78.5% of all (86.6% of those declaring) in 2021 (WorldStatesmen)',
         '1992年人口普查保加利亚人85.7%；2021年占总数78.5%（申报者中86.6%）（WorldStatesmen）'),
        (BR, 1990, '', 'eth.turkish', 'small', 'Turks 7.8% of all in the census of 2021 (WorldStatesmen)', '2021年人口普查土耳其人占总数7.8%（WorldStatesmen）'),
        (AP, 1912, 1916, 'eth.albanian', 'predominant', 'Albanians the great majority, with Greek, Aromanian and Slav minorities', '阿尔巴尼亚人占绝大多数，另有希腊、阿罗蒙与斯拉夫少数'),
        (AP, 1918, 1925, 'eth.albanian', 'predominant', 'Albanians the great majority, with Greek, Aromanian and Slav minorities', '阿尔巴尼亚人占绝大多数，另有希腊、阿罗蒙与斯拉夫少数'),
        (AR, 1925, 1928, 'eth.albanian', 'predominant', 'Albanians the great majority', '阿尔巴尼亚人占绝大多数'),
        (AK, 1928, 1939, 'eth.albanian', 'predominant', 'Albanians the great majority', '阿尔巴尼亚人占绝大多数'),
        (AS, 1944, 1991, 'eth.albanian', 'predominant', 'Albanians about 98% in the census of 1989', '1989年人口普查阿尔巴尼亚人约98%'),
        (AL, 1991, '', 'eth.albanian', 'predominant', 'Albanians 82.6% in the census of 2011 (13.9% undeclared)', '2011年人口普查阿尔巴尼亚人82.6%（13.9%未申报）')]:
    A(pid_, 'ethnic_group', val, role, s, e, nen, nzh, cert=PR)
for pid_, s, e, pl, role, nen, nzh, cert in [
        (BK, 1879, 1946, 'place.sofia', 'seat', 'Sofia (the Constituent Assembly met at Tarnovo in 1879)', '索非亚（1879年制宪议会于特尔诺沃召开）', C),
        (BP, 1946, 1990, 'place.sofia', 'seat', 'Sofia', '索非亚', C),
        (BR, 1990, '', 'place.sofia', 'seat', 'Sofia', '索非亚', C),
        (AP, 1912, 1914, 'place.vlore', 'seat', 'Vlorë, seat of the Provisional Government (to 7 March 1914)', '发罗拉，临时政府驻地'
         '（至1914年3月7日）', C),
        (AP, 1914, 1916, 'place.durres', 'seat', 'Durrës, the prince\'s and Essad Pasha\'s seat', '都拉斯，亲王与埃萨德帕夏驻地', C),
        (AP, 1918, 1920, 'place.durres', 'seat', 'Durrës, seat of the provisional government (to 11 February 1920)', '都拉斯，临时政府驻地（至1920年2月11日）', C),
        (AP, 1920, 1925, 'place.tirana', 'seat', 'Tirana from February 1920 (Lushnjë briefly before)', '1920年2月起为地拉那（此前短暂在卢什涅）', C),
        (AR, 1925, 1928, 'place.tirana', 'seat', 'Tirana', '地拉那', C),
        (AK, 1928, 1939, 'place.tirana', 'seat', 'Tirana', '地拉那', C),
        (AS, 1944, 1991, 'place.tirana', 'seat', 'Tirana from 28 November 1944 (Berat for the first weeks)', '1944年11月28日起为地拉那（最初数周在培拉特）', C),
        (AL, 1991, '', 'place.tirana', 'seat', 'Tirana', '地拉那', C)]:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (AP, 'historiographic', 'Independent Albania', '独立之阿尔巴尼亚', 1912, 1914, 'The enwiki list\'s name for the state of the Provisional Government', '英文维基列表对临时政府时期国家之称呼'),
        (BP, 'official', 'People\'s Republic of Bulgaria', '保加利亚人民共和国', 1946, 1990, 'Narodna Republika Bălgariya', '保加利亚人民共和国（正式国名）'),
        (AR, 'official', 'Albanian Republic', '阿尔巴尼亚共和国', 1925, 1928, 'Republika Shqiptare, the name in the constitution of 1925', '1925年宪法所定国名'),
        (AK, 'official', 'Albanian Kingdom', '阿尔巴尼亚王国', 1928, 1939, 'Mbretnia Shqiptare', '正式国名'),
        (AS, 'official', 'People\'s Socialist Republic of Albania', '阿尔巴尼亚社会主义人民共和国', 1976, 1991, 'Republika Popullore Socialiste e Shqipërisë from 28 December 1976',
         '1976年12月28日起之国名')]:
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
def EP_(p, py, en, zh, cert=DI, src=W):
    return (p, py, 'estimate', src, cert, en, zh)
def PP(p, py, en, zh, src=W, m='published', cert=C):
    return (p, py, m, src, cert, en, zh)
def MM(a, p):
    return M(a[0], a[1], a[2], a[3], a[4], a[5], a[6], p[0], p[1], p[2], p[3], p[4], p[5], p[6])
WLB, WLA = ';'.join((W, LB, BAS)), ';'.join((W, LA))
PB_ = 'Principality of Bulgaria'
def CEN(p, y, n, src=WLB):
    return PP(p, y, f'census of {y}, {n}', f'{y}年人口普查{n}人', src=src, m='census')
AREA_BG = PA(110.994, 1990, 'enwiki infobox: 110,994 km²', '英文维基信息框：110,994平方公里', src=';'.join((W, LB)))
MEAS = {
  BK: [MM(GA(63.4, 1880, PB_, '1880–1884', 'without Eastern Rumelia', '不含东鲁米利亚'), CEN(2.008, 1880, '2,007,919')),
       MM(GA(63.4, 1882, PB_, '1880–1884'), EP_(2.1, 1882, 'a little above the census of 1880 (2,007,919)', '略高于1880年人口普查（2,007,919人）', cert=PR, src=WLB)),
       MM(GA(63.4, 1884, PB_, '1880–1884'), EP_(2.2, 1884, 'between the censuses of 1880 (2.01 million) and 1887 (3.15 million with Eastern Rumelia\'s 0.94 million of 1884)',
                                                  '介于1880年人口普查（201万）与1887年人口普查（含东鲁米利亚1884年之94万共315万）之间', cert=PR, src=WLB)),
       MM(GA(99.7, 1900, PB_, '1885–1911', 'with Eastern Rumelia', '含东鲁米利亚'), CEN(3.744, 1900, '3,744,283')),
       MM(GA(111.8, 1914, PB_, '1913–1915', 'with Pirin Macedonia and Western Thrace, without Southern Dobruja (1913)', '含皮林马其顿与西色雷斯，不含南多布罗加（1913年）'),
          CEN(4.338, 1910, '4,337,513')),
       MM(GA(101.6, 1920, PB_, '1920–1923', 'the borders of Neuilly', '讷伊条约所定疆界'), CEN(4.847, 1920, '4,846,971')),
       MM(GA(101.7, 1934, PB_, '1924–1940', 'before Southern Dobruja was regained (1940); the occupied Greek and Yugoslav lands of 1941–1944 are administrations',
             '收复南多布罗加（1940年）之前；1941—1944年所占希腊与南斯拉夫土地为属地'), CEN(6.078, 1934, '6,077,939', src=';'.join((W, LB)))),
       MM(PA(110.994, 1946, 'enwiki: 110,994 km² with Southern Dobruja, the borders confirmed at Paris (1947)', '英文维基：含南多布罗加110,994平方公里，巴黎和约（1947年）确认之疆界',
             src=';'.join((W, LB))), CEN(7.029, 1946, '7,029,349', src=';'.join((W, LB))))],
  BP: [MM(GA(109.6, 1950, 'People\'s Republic of Bulgaria', '1949–1989'), PP(7.251, 1950, 'enwiki: 7,251,000 at mid-1950', '英文维基：1950年年中7,251,000人', src=';'.join((W, LB)))),
       MM(GA(109.6, 1965, 'People\'s Republic of Bulgaria', '1949–1989'), CEN(8.228, 1965, '8,227,966', src=';'.join((W, LB)))),
       MM(AREA_BG, CEN(8.949, 1985, '8,948,649'))],
  BR: [MM(GA(109.6, 1991, 'Republic of Bulgaria', '1991'), PP(8.718, 1990, 'enwiki: 8,718,000 in 1990', '英文维基：1990年8,718,000人', src=';'.join((W, LB)))),
       MM(PA(110.994, 2001, 'enwiki: 110,994 km²', '英文维基：110,994平方公里', src=';'.join((W, LB))), CEN(7.929, 2001, '7,928,901', src=';'.join((W, LB)))),
       MM(PA(110.994, 2021, 'enwiki infobox: 110,993.6 km²', '英文维基信息框：110,993.6平方公里', src=';'.join((W, LB))), CEN(6.52, 2021, '6,519,789', src=';'.join((W, LB))))],
  AP: [MM(GA(17.7, 1912, 'Albania', '1912', 'the land of the Provisional Government; the Balkan armies held the rest', '临时政府所辖之地；其余为巴尔干诸国军队所据'),
          EP_(0.8, 1913, 'a little below the census of 1923 (803,959) in the borders of 1913', '1913年疆界内略低于1923年人口普查（803,959人）', src=WLA)),
       MM(GA(27.7, 1914, 'Albania', '1913–1915', 'the borders set at London (1913)', '伦敦会议所定疆界（1913年）'),
          EP_(0.79, 1914, 'below the census of 1923 (803,959) after war losses', '战乱损失后低于1923年人口普查（803,959人）', src=WLA)),
       MM(GA(27.8, 1923, 'Albania', '1920–1935'), CEN(0.804, 1923, '803,959', src=WLA))],
  AR: [MM(GA(27.8, 1926, 'Albania', '1920–1935'), EP_(0.9, 1926, 'between the censuses of 1923 (803,959) and 1930 (1,003,097)', '介于1923年（803,959人）与1930年'
            '（1,003,097人）人口普查之间', cert=PR, src=WLA))],
  AK: [MM(GA(27.8, 1930, 'Albania', '1920–1935'), CEN(1.003, 1930, '1,003,097', src=WLA))],
  AS: [MM(GA(27.8, 1945, 'Albania', '1945'), CEN(1.122, 1945, '1,122,044', src=WLA)),
       MM(GA(27.8, 1960, 'People\'s Socialist Republic of Albania', '1949–1989'), CEN(1.626, 1960, '1,626,315', src=WLA)),
       MM(PA(28.748, 1969, 'enwiki: 28,748 km²', '英文维基：28,748平方公里', src=WLA), CEN(2.068, 1969, '2,068,200', src=WLA)),
       MM(PA(28.748, 1979, 'enwiki: 28,748 km²', '英文维基：28,748平方公里', src=WLA), CEN(2.591, 1979, '2,590,600', src=WLA)),
       MM(PA(28.748, 1989, 'enwiki: 28,748 km²', '英文维基：28,748平方公里', src=WLA), CEN(3.182, 1989, '3,182,417', src=WLA))],
  AL: [MM(GA(27.8, 1991, 'Republic of Albania', '1991–1999'), PP(3.247, 1991, 'enwiki: 3,247,039 at the start of 1991', '英文维基：1991年初3,247,039人', src=WLA)),
       MM(PA(28.748, 2001, 'enwiki: 28,748 km²', '英文维基：28,748平方公里', src=WLA), CEN(3.069, 2001, '3,069,275', src=WLA)),
       MM(PA(28.748, 2023, 'enwiki infobox: 28,748 km²', '英文维基信息框：28,748平方公里', src=WLA), CEN(2.402, 2023, '2,402,113', src=WLA))]}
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
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer and census in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层与人口普查）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Provisional Russian administration in Bulgaria', '俄国驻保加利亚临时行政当局', 'evt.invasion', 1877, 1879, [(BK, 'affected', ST_), (RUS, 'party', ''), (OTT, 'affected', '')],
     'Russia governed the conquered Bulgarian lands from 1877 and, under Dondukov-Korsakov, prepared the Tarnovo Constitution and handed over to the elected prince '
     '(July 1879).', '俄国自1877年治理所占保加利亚土地，杜东科夫-科尔萨科夫任内筹备特尔诺沃宪法，并向当选大公移交（1879年7月）。', dict(source=SB, wikidata='Q4127086')),
    ('Tarnovo Constitution', '特尔诺沃宪法', 'evt.constitution', 1879, 1879, [(BK, 'party', ST_)],
     'The Constituent Assembly at Tarnovo adopted a liberal constitution (16/28 April 1879) and elected Alexander of Battenberg prince.',
     '特尔诺沃制宪议会通过自由主义宪法（1879年4月16/28日）并选亚历山大·巴滕贝格为大公。', dict(source=SB, wikidata='Q2034138', place_id='place.veliko_tarnovo')),
    ('Alexander I\'s coup of 1881', '1881年亚历山大一世政变', 'evt.coup', 1881, 1881, [(BK, 'party', PH_)],
     'The prince dismissed the liberal government (9 May 1881) and had a Grand National Assembly at Svishtov grant him full powers for seven years.',
     '大公罢免自由派政府（1881年5月9日），使斯维什托夫大国民议会授其七年全权。', dict(source=SB)),
    ('Restoration of the Tarnovo Constitution', '恢复特尔诺沃宪法', 'evt.constitution', 1883, 1883, [(BK, 'party', PH_)],
     'Alexander I gave up his full powers and restored the constitution (September 1883), breaking with the Russian generals.', '亚历山大一世放弃全权并恢复宪法（1883年9月），与俄国将军决裂。',
     dict(source=SB)),
    ('Bulgarian unification', '保加利亚统一', 'evt.unification', 1885, 1885, [(BK, 'party', PH_), (OTT, 'affected', '')],
     'A rising at Plovdiv (6/18 September 1885) united Eastern Rumelia with the principality; the Tophane Agreement (1886) made the prince its governor-general.',
     '普罗夫迪夫起事（1885年9月6/18日）使东鲁米利亚与公国合并；托法内协定（1886年）以大公为其总督。', dict(source=SB, wikidata='Q275683')),
    ('Abdication of Alexander I of Bulgaria', '保加利亚亚历山大一世退位', 'evt.coup', 1886, 1886, [(BK, 'party', '')],
     'Russophile officers deposed the prince (21 August 1886); restored by Stambolov\'s counter-coup, he abdicated on 7 September 1886 and a regency took over.',
     '亲俄军官废黜大公（1886年8月21日）；经斯坦博洛夫反政变复位后，其于1886年9月7日退位，由摄政接管。', dict(source=SB)),
    ('Election of Ferdinand of Bulgaria', '保加利亚斐迪南当选', 'evt.succession', 1887, 1887, [(BK, 'party', '')],
     'The Third Grand National Assembly elected Ferdinand of Saxe-Coburg and Gotha prince (7 July 1887); he took the oath on 14 August.', '第三届大国民议会选萨克森-科堡-哥达之斐迪南为大公'
     '（1887年7月7日）；其于8月14日宣誓。', dict(source=SB)),
    ('Bulgarian Declaration of Independence', '保加利亚独立宣言', 'evt.independence', 1908, 1908, [(BK, 'party', PH_), (OTT, 'affected', '')],
     'Ferdinand proclaimed Bulgaria\'s independence at Tarnovo (5 October 1908) and took the title of tsar.', '斐迪南于特尔诺沃宣布保加利亚独立（1908年10月5日）并改称沙皇。',
     dict(source=SB, wikidata='Q1628090', place_id='place.veliko_tarnovo')),
    ('Bulgaria in the First World War', '第一次世界大战中之保加利亚', 'evt.war', 1915, 1918, [(BK, 'party', '')],
     'Bulgaria joined the Central Powers (October 1915), conquered Serbian Macedonia and Dobruja, and collapsed when the Macedonian front broke (September 1918).',
     '保加利亚加入同盟国（1915年10月），攻占塞尔维亚马其顿与多布罗加，马其顿战线崩溃时溃败（1918年9月）。', dict(source=SB)),
    ('Armistice of Salonica', '萨洛尼卡停战协定', 'evt.treaty', 1918, 1918, [(BK, 'party', PH_)],
     'Bulgaria signed an armistice with the Allies (29 September 1918); Ferdinand abdicated for Boris III (3 October 1918).', '保加利亚与协约国签订停战协定（1918年9月29日）；'
     '斐迪南让位于鲍里斯三世（1918年10月3日）。', dict(source=SB)),
    ('Treaty of Neuilly-sur-Seine', '讷伊条约', 'evt.treaty', 1919, 1919, [(BK, 'party', ''), (GRC, 'party', ''), (YU, 'party', '')],
     'The peace treaty (27 November 1919) took Western Thrace, Southern Dobruja\'s claim and the western border districts from Bulgaria, with reparations and '
     'a small army.', '和约（1919年11月27日）使保加利亚失去西色雷斯与西部边境诸区并确认南多布罗加归罗马尼亚，并须赔款、限制军队。', dict(source=SB, wikidata='Q269267')),
    ('1923 Bulgarian coup d\'état', '1923年保加利亚政变', 'evt.coup', 1923, 1923, [(BK, 'party', '')],
     'Officers and the Military League overthrew Stamboliyski\'s agrarian government (9 June 1923); he was killed and Tsankov took power.', '军官与军人同盟推翻斯坦博利伊斯基之农民政府'
     '（1923年6月9日）；斯氏遇害，曾科夫掌权。', dict(source=SB, wikidata='Q960894')),
    ('September Uprising', '九月起义', 'evt.revolt', 1923, 1923, [(BK, 'party', '')],
     'A communist rising (September 1923) was crushed by the Tsankov government.', '共产党起义（1923年9月）为曾科夫政府镇压。', dict(source=SB, wikidata='Q941932')),
    ('1934 Bulgarian coup d\'état', '1934年保加利亚政变', 'evt.coup', 1934, 1934, [(BK, 'party', PH_)],
     'The Zveno group and the Military League seized power (19 May 1934), dissolved parliament and banned the parties; Boris III took control in 1935.',
     '兹韦诺集团与军人同盟夺权（1934年5月19日），解散议会并取缔政党；鲍里斯三世于1935年掌控大局。', dict(source=SB, wikidata='Q4996248')),
    ('Bulgarian accession to the Tripartite Pact', '保加利亚加入三国同盟', 'evt.treaty', 1941, 1941, [(BK, 'party', ''), (REICH, 'party', '')],
     'Filov signed the pact in Vienna (1 March 1941); German troops entered Bulgaria to attack Greece.', '菲洛夫于维也纳签约（1941年3月1日）；德军进入保加利亚以进攻希腊。', dict(source=SB)),
    ('Death of Boris III', '鲍里斯三世逝世', 'evt.succession', 1943, 1943, [(BK, 'party', '')],
     'Boris III died after a visit to Hitler (28 August 1943); a regency council ruled for Simeon II.', '鲍里斯三世访晤希特勒后逝世（1943年8月28日）；摄政委员会为西梅昂二世理政。', dict(source=SB)),
    ('1944 Bulgarian coup d\'état', '1944年保加利亚政变', 'evt.coup', 1944, 1944, [(BK, 'party', PH_), (USSR, 'party', '')],
     'As the Red Army entered Bulgaria, the Fatherland Front seized power (9 September 1944) and declared war on Germany.', '红军进入保加利亚之际，祖国阵线夺权（1944年9月9日）并对德宣战。',
     dict(source=SB, wikidata='Q618048')),
    ('1946 Bulgarian republic referendum', '1946年保加利亚共和公投', 'evt.election', 1946, 1946, [(BK, 'party', EN_), (BP, 'party', ST_)],
     'The referendum of 8 September 1946 abolished the monarchy; the People\'s Republic was proclaimed on 15 September.', '1946年9月8日公投废除君主制；9月15日宣告人民共和国。',
     dict(source=SB, wikidata='Q866240')),
    ('Dimitrov Constitution', '季米特洛夫宪法', 'evt.constitution', 1947, 1947, [(BP, 'party', '')],
     'The constitution of 4 December 1947 set up a Soviet-model people\'s republic.', '1947年12月4日宪法建立苏式人民共和国。', dict(source=SB, wikidata='Q12283668')),
    ('Zhivkov\'s election as first secretary', '日夫科夫当选第一书记', 'evt.succession', 1954, 1954, [(BP, 'party', PH_)],
     'Todor Zhivkov became first secretary of the Bulgarian Communist Party (4 March 1954); after the April Plenum (1956) he displaced Chervenkov.',
     '托多尔·日夫科夫出任保加利亚共产党第一书记（1954年3月4日）；1956年四月全会后取代切尔文科夫。', dict(source=SB)),
    ('Zhivkov Constitution', '日夫科夫宪法', 'evt.constitution', 1971, 1971, [(BP, 'party', PH_)],
     'The constitution of 1971 named the Communist Party the leading force and created the State Council, chaired by Zhivkov.', '1971年宪法定共产党为领导力量，设立由日夫科夫主持之国务委员会。',
     dict(source=SB, wikidata='Q12283670')),
    ('Revival Process', '复兴进程', 'evt.mass_atrocity', 1984, 1989, [(BP, 'party', '')],
     'The forced renaming of Bulgaria\'s Turks (1984–1985) and the expulsion and exodus of about 360,000 to Turkey (1989).', '强迫保加利亚土耳其族改名（1984—1985年），1989年约36万人被逐或出走土耳其。',
     dict(source=SB)),
    ('Fall of Todor Zhivkov', '托多尔·日夫科夫下台', 'evt.coup', 1989, 1989, [(BP, 'party', '')],
     'The Politburo removed Zhivkov (10 November 1989); the round table and the abolition of the party\'s leading role followed (January 1990).',
     '政治局撤换日夫科夫（1989年11月10日）；随后召开圆桌会议并取消党的领导地位（1990年1月）。', dict(source=SB)),
    ('Renaming of the Republic of Bulgaria', '更名保加利亚共和国', 'evt.constitution', 1990, 1990, [(BP, 'party', EN_), (BR, 'party', ST_)],
     'The Grand National Assembly renamed the state the Republic of Bulgaria (15 November 1990) and removed the communist symbols.', '大国民议会改国名为保加利亚共和国（1990年11月15日）'
     '并去除共产党标志。', dict(source=SB)),
    ('Constitution of Bulgaria (1991)', '保加利亚宪法（1991年）', 'evt.constitution', 1991, 1991, [(BR, 'party', PH_)],
     'The Grand National Assembly adopted the democratic constitution of 12 July 1991.', '大国民议会通过1991年7月12日民主宪法。', dict(source=SB)),
    ('Bulgarian election of April 2026', '2026年4月保加利亚选举', 'evt.election', 2026, 2026, [(BR, 'party', '')],
     'Radev\'s Progressive Bulgaria won a majority (19 April 2026); his single-party cabinet was sworn in on 8 May 2026.', '拉德夫之“进步保加利亚”赢得多数（2026年4月19日）；其一党内阁'
     '于2026年5月8日宣誓就职。', dict(source=SBN)),
    ('Albanian Declaration of Independence', '阿尔巴尼亚独立宣言', 'evt.independence', 1912, 1912, [(AP, 'party', ST_), (OTT, 'affected', '')],
     'The All-Albanian Congress at Vlorë proclaimed independence (28 November 1912) and formed the Provisional Government under Ismail Qemali (4 December).',
     '发罗拉全阿尔巴尼亚大会宣布独立（1912年11月28日），并组成以伊斯梅尔·捷马利为首之临时政府（12月4日）。', dict(source=SA, wikidata='Q281097', place_id='place.vlore')),
    ('Recognition of Albania at the London Conference', '伦敦会议承认阿尔巴尼亚', 'evt.treaty', 1913, 1913, [(AP, 'party', ''), (SRB, 'affected', ''), (MNE, 'affected', ''), (GRC, 'affected', '')],
     'The Conference of Ambassadors recognised an independent Principality of Albania under the Great Powers\' guarantee (29 July 1913) and an International '
     'Commission of Control (October 1913).', '大使会议承认列强保障下之独立阿尔巴尼亚公国（1913年7月29日），并设国际监督委员会（1913年10月）。', dict(source=SA)),
    ('Arrival of Wilhelm of Wied', '维德的威廉抵达', 'evt.succession', 1914, 1914, [(AP, 'party', PH_)],
     'The prince chosen by the Great Powers reached Durrës (7 March 1914); the Organic Statute was promulgated on 10 April.', '列强所选之亲王抵达都拉斯（1914年3月7日）；4月10日颁布《组织法》。',
     dict(source=SA, place_id='place.durres')),
    ('Peasant Revolt in Albania', '阿尔巴尼亚农民起义', 'evt.revolt', 1914, 1915, [(AP, 'party', '')],
     'Muslim peasants of central Albania rose against Wied\'s government (May 1914) and besieged Durrës; the prince left in September.', '阿尔巴尼亚中部穆斯林农民起事反对威德政府'
     '（1914年5月）并围攻都拉斯；亲王于9月离去。', dict(source=SA, wikidata='Q3449178')),
    ('Central Powers\' conquest of Albania', '同盟国征服阿尔巴尼亚', 'evt.invasion', 1916, 1916, [(AP, 'party', EN_), (AH, 'party', '')],
     'Austro-Hungarian troops took Shkodër, Tirana and Durrës (January–February 1916); Essad Pasha\'s government left for exile.', '奥匈军攻取斯库台、地拉那与都拉斯（1916年1—2月）；'
     '埃萨德帕夏政府流亡。', dict(source=SA)),
    ('Congress of Durrës', '都拉斯大会', 'evt.congress', 1918, 1918, [(AP, 'party', ST_)],
     'A national congress at Durrës formed a provisional government under Turhan Përmeti (25 December 1918).', '都拉斯全国大会组成以图尔汉·佩尔梅蒂为首之临时政府（1918年12月25日）。',
     dict(source=SA, wikidata='Q5160866', place_id='place.durres')),
    ('Congress of Lushnjë', '卢什涅大会', 'evt.congress', 1920, 1920, [(AP, 'party', '')],
     'The congress (January 1920) rejected partition, set up the High Council of Regency and a Senate, and moved the capital to Tirana.', '大会（1920年1月）拒绝瓜分，设立最高摄政委员会与'
     '参议院，并迁都地拉那。', dict(source=SA, wikidata='Q122107')),
    ('Vlora War', '发罗拉战争', 'evt.war', 1920, 1920, [(AP, 'party', ''), (IT, 'party', '')],
     'Albanian irregulars besieged the Italian garrison of Vlorë (June–August 1920); Italy recognised Albania\'s independence and withdrew (September 1920).',
     '阿尔巴尼亚非正规军围攻发罗拉之意大利驻军（1920年6—8月）；意大利承认阿尔巴尼亚独立并撤军（1920年9月）。', dict(source=SA, wikidata='Q2720692', place_id='place.vlore')),
    ('June Revolution', '六月革命', 'evt.revolution', 1924, 1924, [(AP, 'party', '')],
     'Fan Noli\'s rising drove Zogu out (June 1924); Zogu returned with Yugoslav support and took Tirana (24 December 1924).', '范·诺利之起事驱逐索古（1924年6月）；索古借南斯拉夫支持归来，'
     '攻取地拉那（1924年12月24日）。', dict(source=SA, wikidata='Q116030246')),
    ('Proclamation of the Albanian Republic', '宣告阿尔巴尼亚共和国', 'evt.constitution', 1925, 1925, [(AP, 'party', EN_), (AR, 'party', ST_)],
     'The Constituent Assembly proclaimed the republic (21/31 January 1925) and elected Zogu president.', '制宪议会宣告共和（1925年1月21/31日）并选索古为总统。', dict(source=SA)),
    ('Pacts of Tirana', '地拉那条约', 'evt.treaty', 1926, 1927, [(AR, 'party', ''), (IT, 'party', '')],
     'The treaties of 27 November 1926 and 22 November 1927 made Albania a de facto Italian protectorate.', '1926年11月27日与1927年11月22日之条约使阿尔巴尼亚实为意大利之保护国。', dict(source=SA)),
    ('Proclamation of Zog I', '宣告索古一世称王', 'evt.constitution', 1928, 1928, [(AR, 'party', EN_), (AK, 'party', ST_)],
     'The assembly proclaimed Zogu King of the Albanians (1 September 1928); the statute of 1 December 1928 followed.', '议会拥立索古为阿尔巴尼亚人之王（1928年9月1日）；其后颁布1928年12月1日宪章。',
     dict(source=SA)),
    ('Italian invasion of Albania', '意大利入侵阿尔巴尼亚', 'evt.invasion', 1939, 1939, [(AK, 'party', EN_), (IT, 'party', '')],
     'Italy invaded (7 April 1939); Zog fled and an assembly offered the crown to Victor Emmanuel III (12 April 1939).', '意大利入侵（1939年4月7日）；索古出逃，议会向维托里奥·埃马努埃莱三世献王冠'
     '（1939年4月12日）。', dict(source=SA)),
    ('Formation of the Democratic Government of Albania', '阿尔巴尼亚民主政府成立', 'evt.revolution', 1944, 1944, [(AS, 'party', ST_), (REICH, 'affected', '')],
     'The Anti-Fascist Council at Berat turned its committee into the Democratic Government under Enver Hoxha (20–22 October 1944); it entered Tirana on 28 November.',
     '培拉特之反法西斯委员会将其委员会改为以恩维尔·霍查为首之民主政府（1944年10月20—22日）；11月28日进入地拉那。', dict(source=SA, place_id='place.berat')),
    ('Proclamation of the People\'s Republic of Albania', '宣告阿尔巴尼亚人民共和国', 'evt.constitution', 1946, 1946, [(AS, 'party', '')],
     'The Constituent Assembly abolished the monarchy and proclaimed the People\'s Republic (11 January 1946); the constitution followed in March.', '制宪议会废除君主制并宣告人民共和国'
     '（1946年1月11日）；3月颁布宪法。', dict(source=SA)),
    ('Soviet–Albanian split', '苏阿决裂', 'evt.congress', 1960, 1961, [(AS, 'party', PH_), (USSR, 'party', '')],
     'Albania sided with China against Khrushchev (1960); the Soviet Union broke off relations (December 1961) and Albania left the Warsaw Pact in 1968.',
     '阿尔巴尼亚站在中国一边反对赫鲁晓夫（1960年）；苏联断绝关系（1961年12月），阿尔巴尼亚于1968年退出华沙条约。', dict(source=SA)),
    ('Albanian constitution of 1976', '阿尔巴尼亚1976年宪法', 'evt.constitution', 1976, 1976, [(AS, 'party', '')],
     'The constitution of 28 December 1976 renamed the state the People\'s Socialist Republic and banned foreign loans and religion.', '1976年12月28日宪法改国名为社会主义人民共和国，'
     '禁止外国贷款与宗教。', dict(source=SA)),
    ('Sino-Albanian split', '中阿决裂', 'evt.congress', 1978, 1978, [(AS, 'party', PH_)],
     'China ended its aid (July 1978) after Albania denounced the Three Worlds Theory; Albania turned to autarky.', '阿尔巴尼亚抨击“三个世界”理论后，中国终止援助（1978年7月）；阿尔巴尼亚转向闭关自守。',
     dict(source=SA)),
    ('Death of Enver Hoxha', '恩维尔·霍查逝世', 'evt.succession', 1985, 1985, [(AS, 'party', PH_)],
     'Hoxha died (11 April 1985); Ramiz Alia succeeded as first secretary (13 April).', '霍查逝世（1985年4月11日）；拉米兹·阿利雅继任第一书记（4月13日）。', dict(source=SA)),
    ('Law on Major Constitutional Provisions', '主要宪法条款法', 'evt.constitution', 1991, 1991, [(AS, 'party', EN_), (AL, 'party', ST_)],
     'The People\'s Assembly elected in March 1991 adopted an interim constitution (29 April 1991) creating the multiparty Republic of Albania.', '1991年3月选出之人民议会通过临时宪法'
     '（1991年4月29日），建立多党制阿尔巴尼亚共和国。', dict(source=SA)),
    ('Albanian civil unrest of 1997', '1997年阿尔巴尼亚动乱', 'evt.revolt', 1997, 1997, [(AL, 'party', PH_)],
     'The collapse of the pyramid schemes set off a rebellion in the south, the looting of the armouries and the deployment of the Multinational Protection Force '
     '(April–August 1997).', '金字塔骗局崩溃引发南部叛乱、军火库被劫与多国保护部队进驻（1997年4—8月）。', dict(source=SA)),
    ('Constitution of Albania (1998)', '阿尔巴尼亚宪法（1998年）', 'evt.constitution', 1998, 1998, [(AL, 'party', '')],
     'The constitution was approved by referendum and promulgated on 28 November 1998.', '宪法经公投通过，于1998年11月28日颁布。', dict(source=SA, wikidata='Q2305078'))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop('source', W), **kw))
LINKS = [  # the Congress of Berlin (E04298, 1878) and the Greco-Italian War (E05772, 1940) fall outside the polities' years (V33): named in the span notes only
         ('E05758', BK, 'party', '', 'Bulgaria fought in the First Balkan War and lost the Second (1912–1913)', '保加利亚参加第一次巴尔干战争，并于第二次战败（1912—1913年）'),
         ('E05758', AP, 'affected', ST_, 'Independence was proclaimed while the Balkan armies occupied Albanian lands (November 1912)', '巴尔干诸国军队占领阿尔巴尼亚土地之际宣布独立（1912年11月）'),
         ('E05760', BK, 'party', '', 'The peace of Bucharest took Southern Dobruja and most of Macedonia from Bulgaria (10 August 1913)', '《布加勒斯特和约》使保加利亚失去南多布罗加与马其顿大部（1913年8月10日）'),
         ('E05905', BK, 'party', '', 'Germany backed Bulgaria\'s claim to Southern Dobruja in the same weeks', '德国同期支持保加利亚对南多布罗加之要求'),
         ('E05839', AS, 'party', PH_, 'Albania broke with Yugoslavia and expelled its advisers (June 1948)', '阿尔巴尼亚与南斯拉夫决裂并驱逐其顾问（1948年6月）'),
         ('E04190', BP, 'party', '', 'Bulgaria was a founding member of the Warsaw Pact (14 May 1955)', '保加利亚为华沙条约组织创始成员国（1955年5月14日）'),
         ('E04190', AS, 'party', '', 'Albania was a founding member (1955); it left in 1968', '阿尔巴尼亚为创始成员国（1955年）；1968年退出'),
         ('E03954', BP, 'party', '', 'Bulgarian troops took part in the invasion (21 August 1968)', '保加利亚军队参与入侵（1968年8月21日）'),
         ('E03939', BR, 'party', '', 'Bulgaria joined NATO (29 March 2004)', '保加利亚加入北约（2004年3月29日）'),
         ('E05870', AL, 'party', PH_, 'Albania joined NATO (1 April 2009)', '阿尔巴尼亚加入北约（2009年4月1日）'),
         ('E05926', BR, 'party', PH_, 'Bulgaria joined the European Union (1 January 2007)', '保加利亚加入欧盟（2007年1月1日）')]
for eid, pid_, role, mk, nen, nzh in LINKS:
    ex_ = next((r for r in d.t['event_polities'] if r['event_id'] == eid and r['polity_id'] == pid_), None)
    if ex_ is None:
        d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=W)
    elif mk and ex_['marks'] != mk:
        d._note('set_event_polity', f'{eid};{pid_}', f'marks {ex_["marks"] or "∅"} -> {mk} (phase boundary, S283)', W); ex_['marks'] = mk; d._touch('event_polities')

# ------------------------------------------------------------------ 8. flags (§7c, strict; notes/scripts/s283_flag_check.py)
for pid_, s, e, file_, en, zh, ev_, nen, nzh in [
        (BK, 1879, 1946, 'Flag of Bulgaria.svg', 'Flag of Bulgaria', '保加利亚国旗', 'official', 'The white, green and red tricolour of the Tarnovo Constitution (WorldStatesmen: 16 '
         'April 1879 – 4 December 1947; Commons, public domain).', '特尔诺沃宪法所定之白绿红三色旗（WorldStatesmen：1879年4月16日—1947年12月4日；维基共享，公有领域）。'),
        (BP, 1946, 1948, 'Flag of Bulgaria (1946–1948).svg', 'Flag of the People\'s Republic of Bulgaria (1946–1948)', '保加利亚人民共和国国旗（1946—1948年）', 'official',
         'The tricolour with the first arms of the People\'s Republic (Commons, public domain; WorldStatesmen dates the arms flag from 4 December 1947).', '饰人民共和国首版国徽之三色旗'
         '（维基共享，公有领域；WorldStatesmen定有徽国旗自1947年12月4日）。'),
        (BP, 1948, 1967, 'Flag of Bulgaria (1948–1967).svg', 'Flag of the People\'s Republic of Bulgaria (1948–1967)', '保加利亚人民共和国国旗（1948—1967年）', 'official',
         'The tricolour with the arms of 1948 (Commons, CC BY-SA 4.0; WorldStatesmen to 5 January 1968).', '饰1948年国徽之三色旗（维基共享，CC BY-SA 4.0；WorldStatesmen至1968年1月5日）。'),
        (BP, 1967, 1971, 'Flag of Bulgaria (1967–1971).svg', 'Flag of the People\'s Republic of Bulgaria (1967–1971)', '保加利亚人民共和国国旗（1967—1971年）', 'official',
         'The tricolour with the arms of 1967 (Commons, CC BY-SA 3.0; WorldStatesmen 1968–1971).', '饰1967年国徽之三色旗（维基共享，CC BY-SA 3.0；WorldStatesmen 1968—1971年）。'),
        (BP, 1971, 1990, 'Flag of Bulgaria (1971–1990).svg', 'Flag of the People\'s Republic of Bulgaria (1971–1990)', '保加利亚人民共和国国旗（1971—1990年）', 'official',
         'The tricolour with the arms of the 1971 constitution (Commons, CC BY-SA 3.0; WorldStatesmen 18 March 1971 – 22 November 1990).', '饰1971年宪法国徽之三色旗'
         '（维基共享，CC BY-SA 3.0；WorldStatesmen 1971年3月18日—1990年11月22日）。'),
        (BR, 1990, '', 'Flag of Bulgaria.svg', 'Flag of Bulgaria', '保加利亚国旗', 'official', 'The plain tricolour, re-adopted on 22 November 1990 (WorldStatesmen; Commons, public '
         'domain).', '无饰三色旗，1990年11月22日恢复（WorldStatesmen；维基共享，公有领域）。'),
        (AP, 1912, 1914, 'Flag of the Provisional Government of Albania (1912–1914).svg', 'Flag of the Provisional Government of Albania', '阿尔巴尼亚临时政府旗', 'official',
         'The black double-headed eagle on red raised at Vlorë (Commons, public domain; enwiki "Flag of Albania").', '发罗拉所升之红底黑色双头鹰旗（维基共享，公有领域；英文维基“阿尔巴尼亚国旗”）。'),
        (AP, 1914, 1916, 'Flag of Albania (1914–1920).svg', 'Flag of the Principality of Albania', '阿尔巴尼亚公国国旗', 'official',
         'The eagle flag of the principality with the star of Wied (Commons, public domain).', '饰威德之星之公国鹰旗（维基共享，公有领域）。'),
        (AP, 1918, 1920, 'Flag of Albania (1914–1920).svg', 'Flag of the Principality of Albania', '阿尔巴尼亚公国国旗', 'official',
         'The principality\'s flag after the gap, to the Congress of Lushnjë (Commons, public domain).', '中断后至卢什涅大会之公国国旗（维基共享，公有领域）。'),
        (AP, 1920, 1925, 'Flag of Albania (1920–1926).svg', 'Flag of Albania (1920–1926)', '阿尔巴尼亚国旗（1920—1926年）', 'official',
         'The plain eagle flag of the High Council period (Commons, public domain).', '最高委员会时期之无饰鹰旗（维基共享，公有领域）。'),
        (AR, 1925, 1928, 'Flag of the Albanian Republic (1925–1928).svg', 'Flag of the Albanian Republic', '阿尔巴尼亚共和国国旗', 'official',
         'The eagle flag of the republic (Commons, public domain).', '共和国之鹰旗（维基共享，公有领域）。'),
        (AK, 1928, 1934, 'Flag of Albania (1928–1934).svg', 'Flag of the Albanian Kingdom (1928–1934)', '阿尔巴尼亚王国国旗（1928—1934年）', 'official',
         'The kingdom\'s flag under the statute of 1928 (Commons, public domain).', '1928年宪章所定之王国国旗（维基共享，公有领域）。'),
        (AK, 1934, 1939, 'Flag of Albania (1934–1939).svg', 'Flag of the Albanian Kingdom (1934–1939)', '阿尔巴尼亚王国国旗（1934—1939年）', 'official',
         'The kingdom\'s flag from 1934 (Commons, public domain; WorldStatesmen 1934 – 3 June 1939).', '1934年起之王国国旗（维基共享，公有领域；WorldStatesmen 1934年—1939年6月3日）。'),
        (AS, 1944, 1946, 'Flag of the Democratic Government of Albania (1944–1946).svg', 'Flag of the Democratic Government of Albania', '阿尔巴尼亚民主政府旗', 'official',
         'The eagle with the red star (Commons, public domain; WorldStatesmen provisional to 14 March 1946).', '饰红星之鹰旗（维基共享，公有领域；WorldStatesmen临时至1946年3月14日）。'),
        (AS, 1946, 1991, 'Flag of Albania (1946–1992).svg', 'Flag of the People\'s (Socialist) Republic of Albania', '阿尔巴尼亚人民（社会主义）共和国国旗', 'official',
         'The eagle with the gold-edged red star (14 March 1946 – 7 April 1992, WorldStatesmen; Commons, public domain).', '饰金边红星之鹰旗（1946年3月14日—1992年4月7日，WorldStatesmen；'
         '维基共享，公有领域）。'),
        (AL, 1991, 1992, 'Flag of Albania (1946–1992).svg', 'Flag of the People\'s (Socialist) Republic of Albania', '阿尔巴尼亚人民（社会主义）共和国国旗', 'official',
         'Still in use until the star was dropped (7 April 1992, WorldStatesmen).', '沿用至去除红星（1992年4月7日，WorldStatesmen）。'),
        (AL, 1992, '', 'Flag of Albania.svg', 'Flag of Albania', '阿尔巴尼亚国旗', 'official', 'The plain black eagle on red, adopted 7 April 1992 (WorldStatesmen; Commons, public domain).',
         '红底无饰黑鹰旗，1992年4月7日采用（WorldStatesmen；维基共享，公有领域）。')]:
    d.add_flag(pid_, start=s, end=e, start_precision=X, end_precision=X if e != '' else '', commons_file=file_, name_en=en, name_zh=zh, evidence=ev_,
               certainty=C, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 9. administrations (W10)
AD = []
for kw in [
        dict(name_en='Provisional Russian administration in Bulgaria (1877–1879)', name_zh='俄国驻保加利亚临时行政当局（1877—1879年）', type='military_occupation', start=1877, end=1879,
             admin_polity_ids=RUS, native_polity_id=BK, present_day_codes='BGR', wikidata='Q4127086', certainty=C, source=SB,
             note_en='Russian civil administration of the conquered Bulgarian lands (WorldStatesmen: 7 July 1877 – 8 August 1879; the commissioner Dondukov-Korsakov from '
             'May 1878), handed over to the prince elected under the Tarnovo Constitution.',
             note_zh='俄国对所占保加利亚土地之民政管理（WorldStatesmen：1877年7月7日—1879年8月8日；1878年5月起由杜东科夫-科尔萨科夫任专员），移交依特尔诺沃宪法当选之大公。'),
        dict(name_en='Eastern Rumelia (1879–1885)', name_zh='东鲁米利亚（1879—1885年）', type='colony', start=1879, end=1885, admin_polity_ids=OTT, native_polity_id='',
             present_day_codes='BGR', wikidata='Q459780', certainty=C, source=SB,
             note_en='An autonomous Ottoman province of the Treaty of Berlin (32,978 km²; 975,030 people in 1884, WorldStatesmen) under Christian governors-general named by the '
             'sultan (X1028, I5 V1), after Russian occupation (1878–1879); united with the principality in September 1885 and incorporated with it in 1908.',
             note_zh='依《柏林条约》设立之奥斯曼自治省（32,978平方公里；1884年975,030人，WorldStatesmen），由苏丹任命之基督徒总督治理（X1028，I5 V1），此前为俄国占领（1878—1879年）；'
             '1885年9月与公国合并，1908年一并独立。'),
        dict(name_en='Allied occupation of Bulgaria (1918–1919)', name_zh='协约国占领保加利亚（1918—1919年）', type='military_occupation', start=1918, end=1919,
             admin_polity_ids=f'{FR3};{UK};{IT};{SRB}', native_polity_id='', present_day_codes='BGR', certainty=C, source=SB,
             note_en='The Allied Armies of the Orient under Franchet d\'Espèrey occupied strategic points after the armistice (WorldStatesmen: 29 September 1918 – 31 October '
             '1919); the tsardom (P01040) kept its government, so no native polity is set.',
             note_zh='停战后弗朗谢·德斯佩雷所率东方协约国军队占据战略要点（WorldStatesmen：1918年9月29日—1919年10月31日）；沙皇国（P01040）自有政府，故不设本土政体。'),
        dict(name_en='Allied (Soviet) occupation of Bulgaria (1944–1947)', name_zh='盟国（苏联）占领保加利亚（1944—1947年）', type='military_occupation', start=1944, end=1947,
             admin_polity_ids=USSR, native_polity_id='', present_day_codes='BGR', certainty=C, source=SB,
             note_en='Soviet occupation with the Allied Control Commission under Tolbukhin (WorldStatesmen: 9 September 1944 – 15 September 1947); the tsardom and then the '
             'People\'s Republic kept their own governments, so no native polity is set.',
             note_zh='苏联占领，盟国管制委员会由托尔布欣主持（WorldStatesmen：1944年9月9日—1947年9月15日）；沙皇国与其后之人民共和国自有政府，故不设本土政体。'),
        dict(name_en='Balkan League occupation of Albania (1912–1913)', name_zh='巴尔干同盟占领阿尔巴尼亚（1912—1913年）', type='military_occupation', start=1912, end=1913,
             admin_polity_ids=f'{SRB};{MNE};{GRC}', native_polity_id='', present_day_codes='ALB', certainty=C, source=SA,
             note_en='Serbia\'s Drač County (Durrës, Elbasan, Lezhë, Tirana; November 1912 – April 1913), Montenegro at Shkodër (April–May 1913, then an international '
             'administration to 1914) and Greece in the south (from March 1913) while the Provisional Government held Vlorë (WorldStatesmen).',
             note_zh='塞尔维亚之德拉奇州（都拉斯、爱尔巴桑、莱什、地拉那；1912年11月—1913年4月），黑山据斯库台（1913年4—5月，其后为国际管理至1914年），希腊据南部（1913年3月起），'
             '时临时政府据发罗拉（WorldStatesmen）。'),
        dict(name_en='Greek Northern Epirus (1914–1916)', name_zh='希腊治下之北伊庇鲁斯（1914—1916年）', type='military_occupation', start=1914, end=1916,
             admin_polity_ids=GRC, native_polity_id='', present_day_codes='ALB', certainty=C, source=SA,
             note_en='The Autonomous Republic of Northern Epirus (March–October 1914, X1030) and the Greek administration of 27 October 1914 – 15 November 1916 (WorldStatesmen).',
             note_zh='北伊庇鲁斯自治共和国（1914年3—10月，X1030）与1914年10月27日—1916年11月15日之希腊管理（WorldStatesmen）。'),
        dict(name_en='Italian Valona (1914–1920)', name_zh='意属发罗拉（1914—1920年）', type='military_occupation', start=1914, end=1920, admin_polity_ids=IT, native_polity_id='',
             present_day_codes='ALB', certainty=C, source=SA,
             note_en='Italy occupied Vlorë and its hinterland (28 December 1914 – 3 September 1920, WorldStatesmen) and proclaimed a protectorate over all Albania (3 June 1917); '
             'the Vlora War ended it.',
             note_zh='意大利占领发罗拉及其腹地（1914年12月28日—1920年9月3日，WorldStatesmen），并宣布对全阿尔巴尼亚之保护（1917年6月3日）；发罗拉战争使之告终。'),
        dict(name_en='Occupation of Albania in the First World War (1916–1918)', name_zh='第一次世界大战中之阿尔巴尼亚占领（1916—1918年）', type='military_occupation', start=1916,
             end=1918, admin_polity_ids=f'{AH};{IT};{FR3};{BK}', native_polity_id=AP, present_day_codes='ALB', certainty=C, source=SA,
             note_en='Austria-Hungary held the north and centre under military commandants and a civil commissioner (January 1916 – October 1918), Italy the south-west, '
             'France Korçë and Bulgaria the east to 1917; no Albanian government sat in the country (the gap of P01065).',
             note_zh='奥匈以军事司令与民政专员治理北部与中部（1916年1月—1918年10月），意大利据西南，法国据科尔察，保加利亚据东部至1917年；国内无阿尔巴尼亚政府（P01065之中断）。'),
        dict(name_en='French Korçë (1916–1920)', name_zh='法属科尔察（1916—1920年）', type='military_occupation', start=1916, end=1920, admin_polity_ids=FR3, native_polity_id='',
             present_day_codes='ALB', certainty=C, source=SA,
             note_en='The Autonomous Albanian Province of Korçë under French protection (10 December 1916 – 16 February 1918, X1030) and then French military rule until the '
             'district passed to Albania (26 May 1920, WorldStatesmen).',
             note_zh='法国保护下之科尔察阿尔巴尼亚自治省（1916年12月10日—1918年2月16日，X1030），其后为法国军事统治，至该区归还阿尔巴尼亚（1920年5月26日，WorldStatesmen）。'),
        dict(name_en='Italian Albania (1939–1943)', name_zh='意属阿尔巴尼亚（1939—1943年）', type='client_state', start=1939, end=1943, admin_polity_ids=IT, native_polity_id=AK,
             present_day_codes='ALB;XKX;MKD;MNE', wikidata='Q1448131', certainty=C, source=SA,
             note_en='The Kingdom of Albania in union with Italy under Victor Emmanuel III and his lieutenants-general (23 April 1939 – 8 September 1943), with its foreign '
             'ministry and army merged into Italy\'s (X1033, I2 T1); Kosovo and western Macedonia were attached in 1941.',
             note_zh='维托里奥·埃马努埃莱三世及其总督治下与意大利联合之阿尔巴尼亚王国（1939年4月23日—1943年9月8日），外交部与军队并入意大利（X1033，I2 T1）；1941年并入科索沃与西马其顿。'),
        dict(name_en='German-occupied Albania (1943–1944)', name_zh='德占阿尔巴尼亚（1943—1944年）', type='client_state', start=1943, end=1944, admin_polity_ids=REICH,
             native_polity_id=AK, present_day_codes='ALB;XKX;MKD;MNE', wikidata='Q131744754', certainty=C, source=SA,
             note_en='Under German occupation (9 September 1943 – 29 November 1944) the Balli Kombëtar regency and governments ruled a nominally independent Albanian state '
             'under the German plenipotentiaries (X1032, I2 T2).',
             note_zh='德国占领下（1943年9月9日—1944年11月29日），国民阵线之摄政与政府于德国全权代表之下统治名义上独立之阿尔巴尼亚国（X1032，I2 T2）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24)
for pid_, name, rel_, q, nen, nzh in [
        (BK, 'Principality of Bulgaria', 'same', 'Q815731', 'Snapshots 1880–1944 (63.4 to 171.2 thousand km²; the layers of 1912, 1916–1918 and 1941–1944 count occupied land)',
         '快照1880—1944年（6.34万至17.12万平方公里；1912、1916—1918与1941—1944年图层计入占领地）'),
        (BK, 'Kingdom of Bulgaria', 'part', 'Q147909', 'Snapshot 1947 (110.0 thousand km²; date_check: ours ends 1946)', '快照1947年（11.00万平方公里；date_check：本数据止于1946年）'),
        (BP, 'People\'s Republic of Bulgaria', 'same', 'Q121932', 'Snapshots 1948–1990 (109.6 thousand km²)', '快照1948—1990年（10.96万平方公里）'),
        (BR, 'Republic of Bulgaria', 'same', 'Q219', 'Snapshots 1991–2024 (109.6–109.7 thousand km²)', '快照1991—2024年（10.96万至10.97万平方公里）'),
        (AP, 'Albania', 'part', 'Q222', 'Snapshots 1912–1925 (17.7 to 27.8 thousand km²; the 1916–1919 layers, 5.3–5.4, are the occupied remnant); the same name continues for '
         'the republic and kingdom', '快照1912—1925年（1.77万至2.78万平方公里；1916—1919年图层0.53至0.54万为占领下之残余）；同名延续至共和国与王国'),
        (AR, 'Albania', 'part', 'Q222', 'Snapshots 1925–1928 (27.8 thousand km²)', '快照1925—1928年（2.78万平方公里）'),
        (AK, 'Albania', 'part', 'Q222', 'Snapshots 1928–1938 (27.8 thousand km²); the 1944–1945 layers belong to P01118', '快照1928—1938年（2.78万平方公里）；1944—1945年图层属P01118'),
        (AS, 'People\'s Socialist Republic of Albania', 'same', 'Q467864', 'Snapshots 1946–1990 (27.8 thousand km²); the "Albania" layers of 1944–1945 also fall in this polity',
         '快照1946—1990年（2.78万平方公里）；“Albania”1944—1945年图层亦属本政体'),
        (AL, 'Republic of Albania', 'same', 'Q222', 'Snapshots 1991–2024 (27.8–27.9 thousand km²)', '快照1991—2024年（2.78万至2.79万平方公里）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# Anchors compared: S282 Romania (the United Principalities and kingdom, the Socialist Republic, Romania since 1989), S279 Greece, S280–S281 Serbia and Yugoslavia.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
LO = g('D', 'Little output in the period.', '期间产出甚少。')
EU_T = g('B', 'Modern European infrastructure and services.', '现代欧洲之基础设施与服务。')
BT = g('D', 'Among the least developed in Europe.', '欧洲最不发达之列。')
RT = {
  BK: [CC(g('D', 'A peasant economy just freed from Ottoman rule.', '刚脱离奥斯曼统治之农民经济。'), g('D', 'A new army under Russian officers.', '俄国军官统领之新建军队。'), OC, NT,
          g('C', 'A liberal constitution and new institutions.', '自由主义宪法与新制度。'), g('C', 'Ordinary for the region.', '本区域一般水平。')),
       CC(g('D', 'A peasant economy.', '农民经济。'), g('D', 'A small army under Russian officers.', '俄国军官统领之小规模军队。'), OC, NT,
          g('D', 'The constitution suspended; Russian generals governed.', '宪法中止；俄国将军执政。'), g('C', 'Ordinary for the region.', '本区域一般水平。')),
       CC(g('D', 'A peasant economy.', '农民经济。'), g('C', 'An army that would defeat Serbia.', '即将击败塞尔维亚之军队。'), OC, NT,
          g('C', 'The restored constitution.', '恢复之宪制。'), g('C', 'Ordinary for the region.', '本区域一般水平。')),
       CC(g('C', 'Railways, grain exports and early industry.', '铁路、谷物出口与早期工业。'), g('C', 'Won at Slivnitsa (1885).', '于斯利夫尼察获胜（1885年）。'),
          g('C', 'Vazov and the national revival literature.', '瓦佐夫与民族复兴文学。'), NT,
          g('C', 'Stambolov\'s strong but repressive government.', '斯坦博洛夫强势而高压之政府。'), g('C', 'Schools spread; rural poverty.', '学校普及；农村贫困。')),
       CC(g('C', 'Growth, then war exhaustion.', '先增长，后为战争耗竭。'), g('B', 'Won in 1912, lost in 1913 and 1918.', '1912年获胜，1913与1918年战败。'), OC, NT,
          g('C', 'A constitutional monarchy at war.', '战争中之君主立宪制。'), g('D', 'War losses and refugees.', '战争损失与难民。')),
       CC(g('C', 'Reparations, land reform and recovery.', '赔款、土地改革与复苏。'), g('D', 'An army limited by Neuilly.', '受讷伊条约限制之军队。'), OC, NT,
          g('D', 'Coups, assassinations and the White Terror.', '政变、暗杀与白色恐怖。'), g('C', 'Agrarian reforms; political violence.', '农业改革；政治暴力。')),
       CC(g('C', 'Trade tied to Germany.', '贸易依附德国。'), g('C', 'Occupied neighbours without fighting the Allies on land.', '占领邻国而未与盟军陆上交战。'), OC, NT,
          g('D', 'A royal dictatorship without parties.', '无政党之王室独裁。'), g('D', 'Deportations from the occupied lands.', '自占领区之递解。')),
       CC(g('D', 'War damage and Soviet requisitions.', '战争破坏与苏联征用。'), g('C', 'Fought Germany in 1944–1945.', '1944—1945年对德作战。'), LO, NT,
          g('D', 'Soviet occupation and the People\'s Court.', '苏联占领与人民法庭。'), g('D', 'Mass executions of 1945.', '1945年大规模处决。'))],
  BP: [CC(g('C', 'Forced industrialisation and collectivisation.', '强制工业化与集体化。'), g('C', 'A Soviet-model army.', '苏式军队。'), OC, NT,
          g('C', 'A Stalinist one-party state.', '斯大林式一党国家。'), g('D', 'Labour camps and purges.', '劳改营与清洗。')),
       CC(g('B', 'Rapid industrial growth.', '快速工业增长。'), g('C', 'A Warsaw Pact army.', '华约军队。'), OC, NT,
          g('C', 'A stable one-party state.', '稳定之一党国家。'), g('C', 'Rising living standards and welfare.', '生活水平与福利提高。')),
       CC(g('C', 'Growth, then debt and stagnation.', '先增长，后债务与停滞。'), g('C', 'A Warsaw Pact army.', '华约军队。'), OC, NT,
          g('C', 'A stable but rigid party-state.', '稳定而僵化之党国。'), g('D', 'The Revival Process against the Turks.', '针对土耳其族之复兴进程。'))],
  BR: [CC(g('D', 'Collapse and price liberalisation.', '崩溃与价格自由化。'), g('C', 'A large conscript army.', '大规模征兵军队。'), OC, NT,
          g('C', 'A peaceful constituent transition.', '和平之制宪转型。'), g('D', 'Shortages and emigration.', '短缺与外移。')),
       CC(g('D', 'Hyperinflation of 1997, slow recovery.', '1997年恶性通胀，缓慢复苏。'), g('C', 'A NATO member from 2004.', '2004年起为北约成员。'), OC, NT,
          g('C', 'A parliamentary democracy with corruption.', '有腐败问题之议会民主。'), g('C', 'Poverty and emigration.', '贫困与外移。')),
       CC(g('C', 'EU convergence, the poorest member.', '向欧盟趋同，最贫穷之成员国。'), g('C', 'A small NATO army.', '北约中之小规模军队。'), OC, EU_T,
          g('C', 'Democratic, with chronic instability.', '民主而长期不稳。'), g('C', 'Rising incomes, shrinking population.', '收入提高，人口减少。'))],
  AP: [CC(g('D', 'A pastoral and farming economy at war.', '战乱中之农牧经济。'), g('D', 'Irregulars only.', '仅有非正规武装。'), LO, BT,
          g('D', 'A provisional government holding one region.', '仅据一地之临时政府。'), g('D', 'War and refugees.', '战乱与难民。')),
       CC(g('D', 'A poor pastoral economy.', '贫穷之农牧经济。'), g('D', 'A Dutch-officered gendarmerie.', '荷兰军官统领之宪兵。'), LO, BT,
          g('D', 'A prince who fled after six months.', '半年后出逃之亲王。'), g('D', 'Revolt and occupation.', '起义与占领。')),
       CC(g('D', 'A poor pastoral economy.', '贫穷之农牧经济。'), g('D', 'Irregulars and a small army.', '非正规武装与小规模军队。'), LO, BT,
          g('D', 'Short governments and a coup.', '短命政府与政变。'), g('D', 'Illiteracy and poverty.', '文盲与贫困。'))],
  AR: [CC(g('D', 'A poor economy on Italian loans.', '依赖意大利贷款之贫穷经济。'), g('D', 'A small army.', '小规模军队。'), LO, BT,
          g('D', 'An authoritarian presidency.', '威权总统制。'), g('D', 'Illiteracy and poverty.', '文盲与贫困。'))],
  AK: [CC(g('D', 'A poor economy on Italian loans.', '依赖意大利贷款之贫穷经济。'), g('D', 'A small army, no resistance in 1939.', '小规模军队，1939年未抵抗。'), LO, BT,
          g('C', 'Zog\'s modest modernisation.', '索古之有限现代化。'), g('D', 'Illiteracy and poverty.', '文盲与贫困。'))],
  AS: [CC(g('D', 'War ruin and land reform.', '战争破坏与土地改革。'), g('D', 'A partisan army.', '游击军队。'), LO, BT,
          g('D', 'Terror and Yugoslav tutelage.', '恐怖统治与南斯拉夫庇护。'), g('D', 'Executions and expropriation.', '处决与没收。')),
       CC(g('C', 'Soviet-aided industrialisation.', '苏联援助下之工业化。'), g('C', 'A Warsaw Pact army.', '华约军队。'), LO, BT,
          g('D', 'A Stalinist police state.', '斯大林式警察国家。'), g('C', 'Literacy and health campaigns.', '扫盲与卫生运动。')),
       CC(g('C', 'Chinese-aided industry.', '中国援助之工业。'), g('D', 'Isolated, bunker-building army.', '孤立而遍修碉堡之军队。'), LO, BT,
          g('D', 'Hoxha\'s cultural revolution and purges.', '霍查之文化革命与清洗。'), g('D', 'The ban on religion and labour camps.', '禁绝宗教与劳改营。')),
       CC(g('D', 'Autarky and stagnation.', '闭关自守与停滞。'), g('D', 'An isolated army.', '孤立之军队。'), LO, BT,
          g('D', 'Total isolation and purges.', '全面孤立与清洗。'), g('D', 'Shortages and repression.', '短缺与镇压。')),
       CC(g('D', 'Economic collapse.', '经济崩溃。'), g('D', 'An isolated army.', '孤立之军队。'), LO, BT,
          g('D', 'A failing party-state.', '濒于崩溃之党国。'), g('D', 'Shortages and mass flight.', '短缺与大规模出逃。'))],
  AL: [CC(g('D', 'Collapse, then the pyramid schemes.', '崩溃，继而金字塔骗局。'), g('D', 'A disintegrating army.', '解体中之军队。'), LO, BT,
          g('D', 'A fragile multiparty state.', '脆弱之多党制国家。'), g('D', 'Mass emigration and poverty.', '大规模外移与贫困。')),
       CC(g('C', 'Recovery and remittances.', '复苏与侨汇。'), g('D', 'A small army rebuilt after 1997.', '1997年后重建之小规模军队。'), LO, NT,
          g('C', 'A new constitution and reconstruction.', '新宪法与重建。'), g('C', 'Ordinary for the region.', '本区域一般水平。')),
       CC(g('C', 'Growth from tourism and remittances.', '旅游与侨汇带动增长。'), g('C', 'A small NATO army.', '北约中之小规模军队。'), OC, NT,
          g('C', 'A dominant-party democracy with corruption.', '有腐败问题之一党独大民主。'), g('C', 'Rising incomes, mass emigration.', '收入提高，大规模外移。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. G11 close: warning cleanup of South Europe's residue (as the G10 close, S249 §6)
# V10: rows across gaps (South Europe only; the Rhodesian relation waits for G16)
def cut_name(pid, start, last, resume):
    n = next(x for x in d.t['polity_names'] if x['polity_id'] == pid and x['start'] == start)
    new = dict(n); new['start'] = str(resume)
    if new['end'] == '':
        new['end'] = max(d.spans(pid), key=lambda x: int(x['start']))['end']
    d._note('set_name', f'{pid};{n["name_en"]}', f'end {n["end"] or "∅"} -> {last}; a second row from {resume} (cut at the gap, V10)', W)
    n['end'] = str(last); d.t['polity_names'].append(new); d._touch('polity_names')
cut_name('P00260', '774', 891, 897)        # Principality of Benevento across the gap 891–897
cut_name('P00533', '1180', 1299, 1322)     # Banate of Bosnia across the gap 1299–1322
rel = next(x for x in d.t['relations'] if x['from_id'] == 'P00729' and x['to_id'] == 'P01424' and x['type'] == 'succeeded_by')
assert rel['start'] == '1501'
d._note('set_relation', 'P00729;P01424', 'start 1501 -> ∅ (across the gap 1501–1503 of X1146, V10)', W); rel['start'] = ''; d._touch('relations')
# V12: vocabulary left unused by closed regions (South Europe's removed Ligurian and Septinsular entries; G09's Valais and Helvetic; G04's Sikkim)
for voc, tid in [('places', 'place.corfu'), ('titles', 'title.doge_duzhu'), ('titles', 'title.grand_bailiff'), ('titles', 'title.president_of_the_directory'),
                 ('titles', 'title.chief_administrative_officer')]:
    d.delete_term(voc, tid, reason='unused after the closed region\'s batches (V12, G11 close cleanup)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (V46); rulers inside spans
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
