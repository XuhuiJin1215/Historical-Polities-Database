"""S282 — S3-G11-B26a: Romania from 1859: the United Principalities and the Kingdom of Romania (P01027), the Romanian People's Republic and
Socialist Republic (P01126) and Romania since the revolution of 1989 (P01296). B26 split by country by Xuhui (S282: ~310 rows to research and
~45 phases for the whole batch); Bulgaria, Albania and the G11 close follow in B26b (standards v1.58; S250 screening, batch plan B26).
Every ruler row checked against the English Wikipedia lists ("List of prime ministers of Romania", "List of heads of state of Romania", rendered
tables) and WorldStatesmen ("Romania", Romania.htm, with the lists of Wallachia and Moldavia to 1862), read in the built-in browser (2026-11-23);
the office changes after June 2026 checked against news reports (web search, 2026-11-23). Spans, re-phasing, dated attributes, per-phase
measures, events, flags, names, administrations (W10), crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S282). Report notes/sessions/2026-11-23-S282-G11-B26a.md. Templates: changes/S281_G11_B25.py, changes/S279_G11_B23.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decision (see the report):
  D1 The United Principalities 1859–1862: 'a' P01027 counted from Cuza's double election (24 January 1859), the Paris Convention's "United
     Principalities of Moldavia and Wallachia" under one elected prince with joint institutions (the Central Commission at Focșani, the Court of
     Cassation), the two governments listed as rows to 22 January 1862 | 'b' P01027 kept from 1862 (the first common government) and the two
     principalities of 1859–1862 added as two short polities in personal union under Cuza (a union row; the 15 prime-ministerial rows move to them).
Run from the repo root:  python changes/S282_G11_B26a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S282')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
RK, RS_, RO = 'P01027', 'P01126', 'P01296'
OTT, RUS, GER, AH, BG, HU, USSR, BGR = 'P00621', 'P00600', 'P01035', 'P01028', 'P01040', 'P01083', 'P01087', 'P01299'
REICH, HU46 = 'P01073', 'P01114'
TAG = ('S3-G11-B26a (S282): ', 'S3-G11-B26a（S282）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X = 'exact'
MON, REG, HOG, HOS, EFF, PL = 'monarch', 'regent', 'head_of_government', 'head_of_state', 'effective_ruler', 'party_leader'
PRES, PM, PMK, RGT = 'title.president', 'title.prime_minister', 'title.prime_minister_shouxiang', 'title.regent_shezheng'
PCM, CONDUC = 'title.president_of_the_council_of_ministers', 'title.conducator'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LR=('enwiki_romania_b26a', 'English Wikipedia, "List of prime ministers of Romania", "List of heads of state of Romania" (rendered tables), "United '
        'Principalities", "Kingdom of Romania", "Socialist Republic of Romania", "Romania", "Demographic history of Romania", "Flag of Romania" and the '
        'event articles (read through the API in the built-in browser, S282)', 'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Romania',
        'Cuza 24 January 1859 – 22 February 1866 with the Princely Lieutenancy to 20 April 1866; Carol I prince 1866–1881 and king 15 March 1881 – 10 '
        'October 1914; Ferdinand I, Michael I (1927–1930, with the Regency Council), Carol II (8 June 1930 – 6 September 1940), Michael I to 30 December '
        '1947 with Antonescu as Conducător; the heads of state of the People\'s and Socialist Republic, the party leaders and the presidents from 1989 '
        'with the interim presidents of 2007, 2012 and 2025; the presidents of the Council of Ministers from Barbu Catargiu (22 January 1862) to '
        'Dăscălescu (22 December 1989) and the prime ministers from Roman (26 December 1989) to Bolojan (to 20 October 2026) and Niculescu (from 20 '
        'October 2026); dates before 1919 in the Old Style. Censuses of 1859–1860 (4,424,961), 1899, 1912, 1930, 1941, 1948, 1956, 1966, 1977, 1992, 2002, '
        '2011 and 2021 (19,053,815); 137,903 km² (1915) and 295,049 km² (interwar), 238,397 km².'),
    WR=('worldstatesmen_romania_b26a', 'WorldStatesmen.org, "Romania" (Romania.htm: the chronologies of Wallachia, Moldavia and Romania, princes and '
        'prime ministers of Wallachia and Moldavia to 1862, princes, kings, heads of state, party leaders and prime ministers of Romania, the occupations '
        'of 1916–1918 and 1944–1947) (read in the built-in browser, S282)', 'https://www.worldstatesmen.org/Romania.htm',
        'Cuza prince of Moldavia from 5 January and of Wallachia from 24 January 1859 (Old Style); separate prime ministers in Bucharest and Iași to 22 '
        'January 1862; the United Romanian Principalities 23 December 1861 (fully effected 22 January/3 February 1862); Romania 12 July 1866; independence '
        'proclaimed 21 May 1877, recognised 13 July 1878; kingdom 26 March 1881; occupation by the Central Powers 2 September 1916 – 29 November 1918; '
        'Allied (Soviet) occupation 31 August 1944 – 15 September 1947; People\'s Republic 30 December 1947; Socialist Republic 21 August 1965; Romania '
        '29 December 1989. Dates in the New Style from 1861. Bolojan prime minister to 20 October 2026, Niculescu from 20 October 2026.'),
    NW=('news_2026_b26a', 'News reports found by web search, 2026-11-23: Reuters, Euronews, Romania Insider, Brussels Signal and AP (the Bolojan cabinet '
        'ousted by the PSD–AUR motion of no confidence of 5 May 2026; Bolojan acting until Niculescu\'s cabinet was confirmed 280–58 and sworn in on 20 '
        'October 2026)', 'https://www.romania-insider.com/luca-niculescu-confirmed-romanias-new-prime-minister-ending',
        'Independent confirmation of the office change of 2026.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SR = ';'.join((W, LR, WR))
SRN = ';'.join((W, LR, WR, NW))
SRC = {RK: SR, RS_: SR, RO: SR}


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
d.add_term('titles', id=CONDUC, en='Conducător', zh='国家领袖',
           note_en='"Leader of the State" (Conducătorul Statului): Ion Antonescu\'s style from 14 September 1940, with full powers under King Michael I',
           note_zh='“国家领袖”：扬·安东内斯库自1940年9月14日起之称号，于米哈伊一世国王在位时握有全权', gender='n', rank_note='', source=SR)

# ------------------------------------------------------------------ 1. polities, labels and spans
d.set_polity(RK, source=SR, enwiki='Kingdom of Romania', wikidata='Q203493', present_day_codes='ROU;MDA;UKR;BGR')
assert [(s['start'], s['end']) for s in d.spans(RK)] == [('1862', '1947')]
d.set_span(RK, 1, start='1859', start_precision=X, end_precision=X, certainty=C, source=SR,
           note_en=TAG[0] + 'The United Principalities and the Kingdom of Romania, counted from the double election of Alexandru Ioan Cuza as prince of '
           'Moldavia (5/17 January 1859) and of Wallachia (24 January/5 February 1859) (D1 a): the Paris Convention (19 August 1858) had made the two '
           'principalities the "United Principalities of Moldavia and Wallachia" under the Ottoman suzerain, with a joint Central Commission at Focșani for '
           'common laws and a joint Court of Cassation, and the elected native prince ended the Phanariot and Ottoman-appointed regimes (administrations.csv '
           'A0562, A0563). The two governments and assemblies merged at Bucharest on 22 January/3 February 1862 (WorldStatesmen). Under Ottoman suzerainty '
           'with its own succession, army and wars (I5); Cuza was deposed (1866) and the assembly chose Carol of Hohenzollern-Sigmaringen under the '
           'constitution of 1866 (§3.2), which named the state Romania. Independence was proclaimed on 9/21 May 1877 and recognised at Berlin (1878); Carol '
           'I was proclaimed king (14/26 March 1881) under the same constitution and dynasty, a change of title (v1.7). The label follows the kingdom, '
           'which covers 66 of the 88 years (§8 label rule 2). Bucharest was occupied by the Central Powers (December 1916 – November 1918) while the king '
           'and government held Moldavia from Iași (administrations.csv); Bessarabia, Bukovina and Transylvania joined in 1918. Ends with the forced '
           'abdication of Michael I and the proclamation of the People\'s Republic (30 December 1947).',
           note_zh=TAG[1] + '联合公国与罗马尼亚王国，自亚历山德鲁·伊万·库扎先后当选摩尔达维亚大公（1859年1月5/17日）与瓦拉几亚大公（1859年1月24日/2月5日）起算（D1 a）：《巴黎公约》'
           '（1858年8月19日）使两公国在奥斯曼宗主权下成为“摩尔达维亚和瓦拉几亚联合公国”，设立制定共同法律之福克沙尼中央委员会与共同之最高上诉法院；当选之本土大公终结法纳尔人与奥斯曼'
           '委派之政权（见属地表A0562、A0563）。两政府与议会于1862年1月22日/2月3日在布加勒斯特合并（WorldStatesmen）。处奥斯曼宗主权下而自有继承、军队与战争（I5）；库扎被废黜'
           '（1866年），议会依1866年宪法选立霍亨索伦-西格马林根之卡罗尔（§3.2），宪法定国名为罗马尼亚。1877年5月9/21日宣布独立，柏林会议（1878年）予以承认；卡罗尔一世于同一宪法与王朝下'
           '称王（1881年3月14/26日），属称号变更（v1.7）。标签从王国，其占88年中之66年（§8标签规则2）。1916年12月至1918年11月布加勒斯特为同盟国占领，国王与政府自雅西据守摩尔达维亚'
           '（见属地表）；1918年比萨拉比亚、布科维纳与特兰西瓦尼亚并入。以米哈伊一世被迫退位、宣告成立人民共和国（1947年12月30日）终。')
d.set_polity(RS_, source=SR, enwiki='Socialist Republic of Romania', wikidata='Q842794', present_day_codes='ROU')
assert [(s['start'], s['end']) for s in d.spans(RS_)] == [('1947', '1989')]
d.set_span(RS_, 1, start_precision=X, end_precision=X, certainty=C, source=SR,
           note_en=TAG[0] + 'The Romanian People\'s Republic and Socialist Republic of Romania, from the forced abdication of Michael I and the proclamation '
           'of the republic (30 December 1947): a change of state form (R1). The communist-led Groza government (from March 1945) ruled under the monarchy, '
           'a phase of the kingdom. A one-party state under the Romanian Workers\' Party (the Communist Party from 1965); Soviet troops stayed until 1958, '
           'and from the declaration of April 1964 the regime followed a course independent of Moscow. Constitutions of 1948, 1952 and 1965 (renamed the '
           'Socialist Republic, 21 August 1965, v1.7). Ends with the revolution of December 1989: the National Salvation Front took power on 22 December, '
           'renamed the state Romania and ended the party\'s leading role (v1.14).',
           note_zh=TAG[1] + '罗马尼亚人民共和国与罗马尼亚社会主义共和国，自米哈伊一世被迫退位、宣告成立共和国（1947年12月30日）起算：国家形态变更（R1）。共产党主导之格罗查政府'
           '（1945年3月起）于君主制下执政，属王国之一阶段。罗马尼亚工人党（1965年起为共产党）一党制国家；苏军驻至1958年，1964年4月宣言后奉行独立于莫斯科之路线。1948、1952与1965年'
           '宪法（1965年8月21日改称社会主义共和国，v1.7）。以1989年12月革命终：救国阵线于12月22日掌权，改国名为罗马尼亚并终止党之领导地位（v1.14）。')
d.set_polity(RO, source=SRN, enwiki='Romania', wikidata='Q218', present_day_codes='ROU')
assert [(s['start'], s['end']) for s in d.spans(RO)] == [('1989', '')]
d.set_span(RO, 1, start_precision=X, certainty=C, source=SRN,
           note_en=TAG[0] + 'Romania, from the revolution of December 1989 (v1.14): the Council of the National Salvation Front took power on 22 December '
           '1989 and the Provisional Council of National Unity governed until the constitution of 8 December 1991 (adopted by referendum) set up a '
           'semi-presidential republic. A member of NATO from 2004 and of the European Union from 1 January 2007. The Constitutional Court annulled the '
           'presidential election of November 2024 (6 December 2024); Nicușor Dan was elected in May 2025. The Bolojan cabinet fell to a motion of no '
           'confidence (5 May 2026) and Luca Niculescu\'s cabinet took office on 20 October 2026.',
           note_zh=TAG[1] + '罗马尼亚，自1989年12月革命起算（v1.14）：救国阵线委员会于1989年12月22日掌权，临时民族团结委员会执政，至1991年12月8日宪法（经公投通过）建立半总统制共和国。'
           '2004年起为北约成员，2007年1月1日起为欧盟成员。宪法法院撤销2024年11月总统选举（2024年12月6日）；尼库舒尔·丹于2025年5月当选。博洛让内阁遭不信任案推翻（2026年5月5日），'
           '卢卡·尼库列斯库内阁于2026年10月20日就职。')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[RK] = d.rephase(RK, [
    P(1859, 1864, 'The United Principalities under Cuza', '库扎治下之联合公国',
      'From Cuza\'s double election (1859): two governments and assemblies under one prince, the Porte\'s recognition of the union (1861), the first '
      'common government at Bucharest (January 1862), the secularisation of the monastery estates (1863), until Cuza\'s coup (May 1864).',
      '自库扎两度当选（1859年）起：一位大公治下之两政府与两议会，奥斯曼政府承认合并（1861年），布加勒斯特首届共同政府（1862年1月），修道院地产世俗化（1863年），至库扎政变（1864年5月）止。',
      short=('a mandatory boundary (Ph2 a): the elective principality under the Paris Convention, ended by Cuza\'s coup', '强制分界（Ph2 a）：《巴黎公约》下之选立公国，以库扎政变终')),
    P(1864, 1866, 'Cuza\'s personal regime', '库扎之个人统治',
      'From the coup of 2/14 May 1864 (Ph2 a: the Statute and rule by decree): the plebiscite, the agrarian law emancipating the peasants (August 1864), '
      'the civil code, until Cuza\'s overthrow by the "monstrous coalition" (11/23 February 1866).',
      '自1864年5月2/14日政变（Ph2 a：《规约》与以政令统治）起：公民投票，解放农民之土地法（1864年8月），民法典，至库扎为“怪物联盟”推翻（1866年2月11/23日）止。',
      short=('a mandatory boundary (Ph2 a): Cuza\'s authoritarian statute', '强制分界（Ph2 a）：库扎之威权规约')),
    P(1866, 1878, 'Carol I\'s principality to independence', '卡罗尔一世之公国至独立',
      'From the Princely Lieutenancy and Carol I\'s accession (1866; Ph2 a: the constitution of 1866): the Strousberg affair (1871), the liberal and '
      'conservative governments, the War of Independence (1877–1878), until the Congress of Berlin (July 1878).',
      '自摄政委员会与卡罗尔一世即位（1866年；Ph2 a：1866年宪法）起：施特鲁斯贝格事件（1871年），自由派与保守派政府，独立战争（1877—1878年），至柏林会议（1878年7月）止。'),
    P(1878, 1916, 'The independent kingdom under Carol I and Ferdinand', '卡罗尔一世与斐迪南治下之独立王国',
      'From the recognition of independence at Berlin (1878; Ph3: sovereignty, Northern Dobruja for southern Bessarabia): the kingdom (1881), the '
      'alliance with the Triple Alliance (1883), the peasants\' revolt (1907), Southern Dobruja in the Second Balkan War (1913), Ferdinand\'s accession '
      '(1914) and neutrality, until the entry into the First World War (August 1916).',
      '自柏林会议承认独立（1878年；Ph3：主权，以北多布罗加易南比萨拉比亚）起：建立王国（1881年），加入三国同盟（1883年），农民起义（1907年），第二次巴尔干战争取得南多布罗加（1913年），'
      '斐迪南即位（1914年）与中立，至参加第一次世界大战（1916年8月）止。'),
    P(1916, 1918, 'Romania in the First World War', '第一次世界大战中之罗马尼亚',
      'From the declaration of war on Austria-Hungary (27 August 1916; Ph3): the Central Powers\' conquest of Wallachia and the occupation of Bucharest, '
      'the government at Iași, Mărășești (1917), the separate Treaty of Bucharest (May 1918), the union of Bessarabia (April 1918), until the re-entry '
      'into the war and the Great Union (November–December 1918).',
      '自对奥匈帝国宣战（1916年8月27日；Ph3）起：同盟国征服瓦拉几亚并占领布加勒斯特，政府迁雅西，马拉谢什蒂之战（1917年），单独之《布加勒斯特条约》（1918年5月），比萨拉比亚并入'
      '（1918年4月），至重新参战与大统一（1918年11—12月）止。',
      short=('a rare short war phase: the war of 1916–1918 and the occupation of two-thirds of the country', '罕见之战争短阶段：1916—1918年战争与三分之二国土被占')),
    P(1918, 1938, 'Greater Romania', '大罗马尼亚',
      'From the Great Union (1918; Ph3: the state doubled in area and population): universal male suffrage (1918), the land reform (1921), the '
      'constitution of 1923, the Little Entente, Carol II\'s restoration (1930), the Depression and the rise of the Iron Guard, until the royal '
      'dictatorship (February 1938).',
      '自大统一（1918年；Ph3：国家面积与人口倍增）起：男性普选（1918年），土地改革（1921年），1923年宪法，小协约国，卡罗尔二世复位（1930年），大萧条与铁卫团崛起，至王室独裁（1938年2月）止。'),
    P(1938, 1940, 'Carol II\'s royal dictatorship', '卡罗尔二世之王室独裁',
      'From the suspension of the constitution of 1923 (10 February 1938; Ph2 a: the constitution of 1938 and the single party, the National Renaissance '
      'Front): the suppression of the Iron Guard, Călinescu\'s assassination (1939), the loss of Bessarabia and Northern Bukovina, Northern '
      'Transylvania and Southern Dobruja (1940), until Carol II\'s abdication (6 September 1940).',
      '自中止1923年宪法（1938年2月10日；Ph2 a：1938年宪法与单一政党民族复兴阵线）起：镇压铁卫团，克林内斯库遇刺（1939年），失去比萨拉比亚与北布科维纳、北特兰西瓦尼亚与南多布罗加'
      '（1940年），至卡罗尔二世退位（1940年9月6日）止。'),
    P(1940, 1944, 'Antonescu\'s dictatorship', '安东内斯库独裁',
      'From Antonescu\'s full powers (September 1940; Ph2 a: the National Legionary State, then military dictatorship after the Legionnaires\' rebellion of '
      'January 1941): the alliance with Germany, the war against the Soviet Union (June 1941), Transnistria, the Holocaust in Romania, Stalingrad, until '
      'King Michael\'s coup (23 August 1944).',
      '自安东内斯库获全权（1940年9月；Ph2 a：民族军团国家，1941年1月军团叛乱后为军事独裁）起：与德国结盟，对苏联作战（1941年6月），德涅斯特河沿岸，罗马尼亚之大屠杀，斯大林格勒，'
      '至米哈伊国王政变（1944年8月23日）止。'),
    P(1944, 1947, 'Restored constitution under Soviet occupation', '苏联占领下恢复之宪制',
      'From King Michael\'s coup (23 August 1944; Ph2 a: the constitution of 1923 restored): the armistice and the Allied Control Commission, the war '
      'against Germany and the recovery of Northern Transylvania, the Groza government imposed by Vyshinsky (6 March 1945), the falsified election of '
      '1946, the Paris peace treaty (February 1947), until the king\'s forced abdication (30 December 1947).',
      '自米哈伊国王政变（1944年8月23日；Ph2 a：恢复1923年宪法）起：停战与盟国管制委员会，对德作战并收复北特兰西瓦尼亚，维辛斯基扶立之格罗查政府（1945年3月6日），1946年舞弊选举，'
      '《巴黎和约》（1947年2月），至国王被迫退位（1947年12月30日）止。')],
    source=SR, reason='re-phased (§1a)')
PH[RS_] = d.rephase(RS_, [
    P(1947, 1965, 'Gheorghiu-Dej\'s People\'s Republic', '乔治乌-德治之人民共和国',
      'From the proclamation of the republic (1947): the constitutions of 1948 and 1952, nationalisation and collectivisation, the Danube–Black Sea '
      'Canal and the prisons, the purge of Pauker (1952), the withdrawal of Soviet troops (1958), the declaration of April 1964, until Gheorghiu-Dej\'s '
      'death (19 March 1965).',
      '自宣告共和（1947年）起：1948与1952年宪法，国有化与集体化，多瑙河—黑海运河与监狱，清洗帕乌克尔（1952年），苏军撤出（1958年），1964年4月宣言，至乔治乌-德治逝世（1965年3月19日）止。'),
    P(1965, 1974, 'Ceaușescu\'s early rule and the opening to the West', '齐奥塞斯库早期统治与对西方开放',
      'From Ceaușescu\'s election as party leader (March 1965; Ph3) and the constitution of the Socialist Republic (August 1965): relations with West '
      'Germany (1967), the refusal to join the invasion of Czechoslovakia (August 1968), Nixon\'s visit (1969), the July Theses (1971), until Ceaușescu '
      'became president of the republic (28 March 1974).',
      '自齐奥塞斯库当选党的领导人（1965年3月；Ph3）与社会主义共和国宪法（1965年8月）起：与西德建交（1967年），拒绝参与入侵捷克斯洛伐克（1968年8月），尼克松来访（1969年），七月提纲'
      '（1971年），至齐奥塞斯库出任共和国总统（1974年3月28日）止。',
      short=('a period of its own: Ceaușescu\'s rule before the presidency and the cult of personality', '独立时期：设总统职与个人崇拜之前之齐奥塞斯库统治')),
    P(1974, 1989, 'Ceaușescu\'s presidency and austerity', '齐奥塞斯库任总统与紧缩',
      'From the creation of the presidency (1974; Ph3): the cult of personality, the earthquake of 1977, the repayment of the foreign debt and rationing '
      '(1981–1989), systematisation and the House of the People, the Brașov revolt (1987), until the revolution (December 1989).',
      '自设立总统职（1974年；Ph3）起：个人崇拜，1977年地震，偿还外债与配给（1981—1989年），农村系统化与人民宫，布拉索夫起义（1987年），至革命（1989年12月）止。')],
    source=SR, reason='re-phased (§1a)')
PH[RO] = d.rephase(RO, [
    P(1989, 1991, 'The revolution and the National Salvation Front', '革命与救国阵线',
      'From the revolution (December 1989): the Council of the National Salvation Front and the Provisional Council of National Unity, the elections of '
      'May 1990, the miners\' raids (June 1990, September 1991), until the constitution of 8 December 1991.',
      '自革命（1989年12月）起：救国阵线委员会与临时民族团结委员会，1990年5月选举，矿工进城事件（1990年6月、1991年9月），至1991年12月8日宪法止。',
      short=('a mandatory boundary (Ph2 a): the provisional government before the constitution', '强制分界（Ph2 a）：宪法前之临时政府')),
    P(1991, 2007, 'The semi-presidential republic and the road to the West', '半总统制共和国与西向之路',
      'From the constitution of 1991 (Ph2 a): Iliescu\'s and Constantinescu\'s presidencies, the crisis of 1997–1999, Năstase\'s government, NATO '
      'membership (2004), Băsescu\'s presidency, until accession to the European Union (1 January 2007).',
      '自1991年宪法（Ph2 a）起：伊利埃斯库与康斯坦丁内斯库任总统，1997—1999年危机，讷斯塔塞政府，加入北约（2004年），伯塞斯库任总统，至加入欧盟（2007年1月1日）止。'),
    P(2007, '', 'Romania in the European Union', '欧盟中之罗马尼亚',
      'From accession to the European Union (2007; Ph3): Băsescu\'s suspensions (2007, 2012), the austerity of 2010, Iohannis\'s presidencies, the '
      'protests of 2017–2018, the annulled election of 2024 and Dan\'s election (2025), the deficit crisis and the fall of the Bolojan cabinet (2026).',
      '自加入欧盟（2007年；Ph3）起：伯塞斯库两度被停职（2007、2012年），2010年紧缩，约翰尼斯任总统，2017—2018年抗议，2024年选举被撤销与丹当选（2025年），赤字危机与博洛让内阁倒台'
      '（2026年）。')],
    source=SRN, reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk_id(rid, s, e, wiki, ws='=', xen='', xzh='', src=None, sp=X, ep=X, cert=C, acting=F, wsname='WorldStatesmen', **f):
    global N_SET
    nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.set_ruler(rid, source=src or SR, start=str(s), end=str(e), start_precision=sp, end_precision=ep if e != '' else '', is_acting=acting,
                certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, role, title, en, zh, s, e, wiki, ws='=', xen='', xzh='', src=None, cert=C, sp=X, ep=X, acting=F, wsname='WorldStatesmen', **f):
    global N_ADD
    if wiki == '':
        nen, nzh = f'{wsname}: {D(ws)[0]}' + (f'. {xen}' if xen else ''), f'{wsname}：{D(ws)[1]}' + (f'。{xzh}' if xzh else '')
    else:
        nen, nzh = N(wiki, ws, xen, xzh, wsname)
    d.add_ruler(pid_, source=src or SR, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep if e != '' else '', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
CLIP_EN, CLIP_ZH = 'clipped to the span', '按时段截取'
OS_EN, OS_ZH = 'enwiki gives Old Style dates before 1919, WorldStatesmen New Style from 1861', '英文维基1919年前用旧历，WorldStatesmen自1861年起用新历'

# --- the United Principalities and the Kingdom: 82 legacy rows (1 deleted), 21 added
before = len(d.rulers(RK))
assert before == 82, before
for rid, s, e, wiki, ws, xe, xz in [
        ('R023907', 1859, 1866, '24.1.1859–22.2.1866', '5.1.1859–23.2.1866', 'Elected prince of Moldavia (5/17 January 1859) and of Wallachia (24 January/5 '
         'February 1859), prince of the United Principalities from 1862; deposed by the "monstrous coalition". WorldStatesmen\'s first date is the Moldavian '
         'election (Old Style)', '先后当选摩尔达维亚大公（1859年1月5/17日）与瓦拉几亚大公（1859年1月24日/2月5日），1862年起为联合公国大公；为“怪物联盟”所废。WorldStatesmen之首日为摩尔达维亚'
         '选举（旧历）'),
        ('R023913', 1866, 1866, '22.2.1866–20.4.1866', '23.2.1866–22.5.1866', 'Member of the Princely Lieutenancy after Cuza\'s overthrow', '库扎被推翻后之摄政委员会成员'),
        ('R023914', 1866, 1866, '22.2.1866–20.4.1866', '23.2.1866–22.5.1866', 'Member of the Princely Lieutenancy', '摄政委员会成员'),
        ('R023915', 1866, 1866, '22.2.1866–20.4.1866', '23.2.1866–22.5.1866', 'Member of the Princely Lieutenancy', '摄政委员会成员'),
        ('R018837', 1866, 1881, '20.4.1866–15.3.1881', '22.5.1866–26.3.1881', 'Domnitor, confirmed by the plebiscite of April 1866; took the oath on 10/22 May '
         '1866', '大公，经1866年4月公民投票确认；1866年5月10/22日宣誓'),
        ('R019192', 1881, 1914, '15.3.1881–10.10.1914', '26.3.1881–10.10.1914', 'King from the proclamation of the kingdom (14/26 March 1881; crowned 10 May '
         '1881); died in office', '自宣告建立王国（1881年3月14/26日；1881年5月10日加冕）起为国王；在位时逝世'),
        ('R019210', 1914, 1927, '10.10.1914–20.7.1927', '11.10.1914–20.7.1927', 'At Iași while the Central Powers held Bucharest (December 1916 – December 1918); '
         'crowned king of Greater Romania at Alba Iulia (1922)', '同盟国占据布加勒斯特期间驻雅西（1916年12月—1918年12月）；于阿尔巴尤利亚加冕为大罗马尼亚国王（1922年）'),
        ('R019224', 1927, 1930, '20.7.1927–8.6.1930', '=', 'A child of five under the Regency Council; displaced by his father Carol II', '五岁幼主，由摄政委员会辅政；为其父卡罗尔二世取代'),
        ('R019229', 1930, 1940, '8.6.1930–6.9.1940', '=', 'Returned from exile and proclaimed king; royal dictatorship from 1938; forced to abdicate', '自流亡归国称王；1938年起王室独裁；被迫退位'),
        ('R019244', 1940, 1947, '6.9.1940–30.12.1947', '=', 'Second reign; Antonescu held full powers until the king\'s coup of 23 August 1944; forced to abdicate '
         'by the communists', '第二次在位；安东内斯库握有全权至1944年8月23日国王政变；为共产党人逼迫退位')]:
    chk_id(rid, s, e, wiki, ws, xe, xz)
PMS = [
    ('R023908', 1862, 1862, '22.1.1862–8.6.1862', '3.2.1862–20.6.1862', 'The first prime minister of the united government; assassinated. Arsache acted 15 days '
     '(not entered)', '统一政府首任总理；遇刺身亡。阿尔萨凯代理15日（不录）'),
    ('R023909', 1862, 1863, '24.6.1862–11.10.1863', '6.7.1862–24.10.1863', '', ''),
    ('R023910', 1863, 1865, '11.10.1863–26.1.1865', '24.10.1863–7.2.1865', 'Carried out the secularisation of the monastery estates and the agrarian law of 1864',
     '推行修道院地产世俗化与1864年土地法'),
    ('R023911', 1865, 1865, '26.1.1865–14.6.1865', '7.2.1865–26.6.1865', '', ''),
    ('R023912', 1865, 1866, '14.6.1865–11.2.1866', '26.6.1865–23.2.1866', '', ''),
    ('R018834', 1866, 1866, '11.2.1866–10.5.1866', '23.2.1866–23.5.1866', '', ''),
    ('R018835', 1866, 1866, '11.5.1866–13.7.1866', '23.5.1866–28.7.1866', '', ''),
    ('R018836', 1866, 1867, '15.7.1866–21.2.1867', '28.7.1866–13.3.1867', '', ''),
    ('R018838', 1867, 1867, '1.3.1867–5.8.1867', '13.3.1867–29.8.1867', '', ''),
    ('R018839', 1867, 1868, '17.8.1867–29.4.1868', '29.8.1867–13.5.1868', '', ''),
    ('R018840', 1868, 1868, '1.5.1868–15.11.1868', '13.5.1868–29.11.1868', '', ''),
    ('R018841', 1868, 1870, '16.11.1868–27.1.1870', '29.11.1868–14.2.1870', '', ''),
    ('R018842', 1870, 1870, '2.2.1870–18.4.1870', '14.2.1870–2.5.1870', '', ''),
    ('R018843', 1870, 1870, '20.4.1870–14.12.1870', '2.5.1870–30.12.1870', '', ''),
    ('R018844', 1870, 1871, '18.12.1870–11.3.1871', '30.12.1870–24.3.1871', '', ''),
    ('R018845', 1871, 1876, '11.3.1871–31.3.1876', '24.3.1871–17.4.1876', 'The first government to last a full parliament', '首个任满一届议会之政府'),
    ('R018846', 1876, 1876, '27.4.1876–23.7.1876', '10.5.1876–6.8.1876', '', ''),
    ('R018847', 1876, 1881, '24.7.1876–9.4.1881', '6.8.1876–22.4.1881', 'One continuous term across the proclamation of the kingdom (enwiki splits it between its '
     'two tables at 13 March 1881; the second legacy row, R019189, is deleted)', '跨越宣告建立王国之连续任期（英文维基两表于1881年3月13日分割；第二条旧行R019189删除）'),
    ('R019190', 1881, 1881, '10.4.1881–8.6.1881', '22.4.1881–21.6.1881', '', ''),
    ('R019191', 1881, 1888, '9.6.1881–20.3.1888', '21.6.1881–3.4.1888', '', ''),
    ('R019193', 1888, 1889, '23.3.1888–22.3.1889', '3.4.1888–10.4.1889', '', ''),
    ('R019194', 1889, 1889, '29.3.1889–3.11.1889', '10.4.1889–16.11.1889', '', ''),
    ('R019195', 1889, 1891, '5.11.1889–15.2.1891', '16.11.1889–6.3.1891', '', ''),
    ('R019196', 1891, 1891, '21.2.1891–26.11.1891', '6.3.1891–9.12.1891', '', ''),
    ('R019197', 1891, 1895, '27.11.1891–3.10.1895', '9.12.1891–16.10.1895', '', ''),
    ('R019198', 1895, 1896, '4.10.1895–21.11.1896', '16.10.1895–3.12.1896', '', ''),
    ('R019199', 1896, 1897, '21.11.1896–26.3.1897', '3.12.1896–12.4.1897', '', ''),
    ('R019200', 1897, 1899, '31.3.1897–30.3.1899', '12.4.1897–23.4.1899', '', ''),
    ('R019201', 1899, 1900, '11.4.1899–7.7.1900', '23.4.1899–19.7.1900', '', ''),
    ('R019202', 1900, 1901, '7.7.1900–13.2.1901', '19.7.1900–26.2.1901', '', ''),
    ('R019203', 1901, 1904, '14.2.1901–20.12.1904', '26.2.1901–4.1.1905', 'The years follow enwiki\'s Old Style dates', '年份从英文维基之旧历日期'),
    ('R019204', 1904, 1907, '22.12.1904–12.3.1907', '4.1.1905–24.3.1907', 'The years follow enwiki\'s Old Style dates', '年份从英文维基之旧历日期'),
    ('R019205', 1907, 1908, '12.3.1907–27.12.1908', '24.3.1907–9.1.1909', 'Took office during the peasants\' revolt; the years follow enwiki\'s Old Style dates',
     '于农民起义期间就任；年份从英文维基之旧历日期'),
    ('R019206', 1908, 1910, '27.12.1908–28.12.1910', '9.1.1909–11.1.1911', 'The years follow enwiki\'s Old Style dates', '年份从英文维基之旧历日期'),
    ('R019207', 1910, 1912, '29.12.1910–27.3.1912', '11.1.1911–10.4.1912', 'The years follow enwiki\'s Old Style dates', '年份从英文维基之旧历日期'),
    ('R019208', 1912, 1913, '28.3.1912–31.12.1913', '10.4.1912–16.1.1914', 'Led Romania in the Second Balkan War; the years follow enwiki\'s Old Style dates',
     '领导罗马尼亚参加第二次巴尔干战争；年份从英文维基之旧历日期'),
    ('R019209', 1914, 1918, '4.1.1914–26.1.1918', '16.1.1914–11.2.1918', 'Brought Romania into the war (1916); at Iași from December 1916', '使罗马尼亚参战（1916年）；'
     '1916年12月起驻雅西'),
    ('R019211', 1918, 1918, '29.1.1918–4.3.1918', '11.2.1918–19.3.1918', '', ''),
    ('R019212', 1918, 1918, '5.3.1918–23.10.1918', '19.3.1918–5.11.1918', 'Concluded the Treaty of Bucharest with the Central Powers', '与同盟国缔结《布加勒斯特条约》'),
    ('R019213', 1918, 1918, '24.10.1918–29.11.1918', '5.11.1918–11.12.1918', '', ''),
    ('R019214', 1918, 1919, '29.11.1918–27.9.1919', '11.12.1918–9.10.1919', '', ''),
    ('R019215', 1919, 1919, '27.9.1919–30.11.1919', '9.10.1919–13.12.1919', '', ''),
    ('R019216', 1919, 1920, '1.12.1919–13.3.1920', '13.12.1919–16.3.1920', 'Cicio Pop acted for him in Paris\'s absence (WorldStatesmen; not entered)', '奇乔·波普曾代行'
     '（WorldStatesmen；不录）'),
    ('R019217', 1920, 1921, '13.3.1920–16.12.1921', '16.3.1920–17.12.1921', '', ''),
    ('R019218', 1921, 1922, '17.12.1921–17.1.1922', '17.12.1921–19.1.1922', '', ''),
    ('R019219', 1922, 1926, '19.1.1922–27.3.1926', '19.1.1922–30.3.1926', 'Government of the constitution of 1923', '制定1923年宪法之政府'),
    ('R019220', 1926, 1927, '30.3.1926–4.6.1927', '30.3.1926–5.6.1927', '', ''),
    ('R019221', 1927, 1927, '4.6.1927–20.6.1927', '5.6.1927–21.6.1927', '', ''),
    ('R019222', 1927, 1927, '21.6.1927–24.11.1927', '22.6.1927–24.11.1927', 'Died in office', '在任内逝世'),
    ('R019223', 1927, 1928, '24.11.1927–9.11.1928', '24.11.1927–11.11.1928', '', ''),
    ('R019225', 1928, 1930, '10.11.1928–6.6.1930', '11.11.1928–7.6.1930', '', ''),
    ('R019226', 1930, 1930, '7.6.1930–12.6.1930', '7.6.1930–13.6.1930', '', ''),
    ('R019227', 1930, 1930, '13.6.1930–9.10.1930', '13.6.1930–10.10.1930', '', ''),
    ('R019228', 1930, 1931, '10.10.1930–17.4.1931', '10.10.1930–18.4.1931', '', ''),
    ('R019230', 1931, 1932, '19.4.1931–6.6.1932', '18.4.1931–6.6.1932', '', ''),
    ('R019231', 1932, 1932, '6.6.1932–19.10.1932', '6.6.1932–20.10.1932', '', ''),
    ('R019232', 1932, 1933, '20.10.1932–13.1.1933', '20.10.1932–14.1.1933', '', ''),
    ('R019233', 1933, 1933, '14.1.1933–13.11.1933', '14.1.1933–14.11.1933', '', ''),
    ('R019234', 1933, 1933, '14.11.1933–30.12.1933', '14.11.1933–29.12.1933', 'Assassinated by the Iron Guard; Angelescu acted four days (not entered)', '遭铁卫团刺杀；'
     '安格列斯库代理四日（不录）'),
    ('R019235', 1934, 1937, '3.1.1934–28.12.1937', '5.1.1934–28.12.1937', '', ''),
    ('R019236', 1937, 1938, '28.12.1937–10.2.1938', '=', '', ''),
    ('R019237', 1938, 1939, '11.2.1938–6.3.1939', '10.2.1938–6.3.1939', 'Patriarch of the Romanian Orthodox Church, head of the royal dictatorship\'s government; died '
     'in office', '罗马尼亚东正教会牧首，王室独裁政府首脑；在任内逝世'),
    ('R019238', 1939, 1939, '7.3.1939–21.9.1939', '6.3.1939–21.9.1939', 'Assassinated by the Iron Guard', '遭铁卫团刺杀'),
    ('R019239', 1939, 1939, '21.9.1939–28.9.1939', '=', '', ''),
    ('R019240', 1939, 1939, '28.9.1939–23.11.1939', '28.9.1939–24.11.1939', '', ''),
    ('R019241', 1939, 1940, '25.11.1939–4.7.1940', '24.11.1939–4.7.1940', '', ''),
    ('R019242', 1940, 1940, '4.7.1940–5.9.1940', '4.7.1940–4.9.1940', '', ''),
    ('R019243', 1940, 1944, '5.9.1940–23.8.1944', '4.9.1940–23.8.1944', 'Also Conducător from 14 September 1940 (effective-ruler row); deposed and arrested in King '
     'Michael\'s coup. Horia Sima\'s government in German exile (August 1944 – April 1945) not entered', '1940年9月14日起兼任国家领袖（实际统治者行）；于米哈伊国王政变中被废黜逮捕。'
     '霍里亚·西马在德国之流亡政府（1944年8月—1945年4月）不录'),
    ('R019245', 1944, 1944, '23.8.1944–5.12.1944', '23.8.1944–6.12.1944', '', ''),
    ('R019246', 1944, 1945, '7.12.1944–1.3.1945', '6.12.1944–6.3.1945', 'Forced out by Soviet pressure (Vyshinsky\'s ultimatum)', '因苏联施压（维辛斯基之最后通牒）去职'),
    ('R019247', 1945, 1947, '6.3.1945–30.12.1947', '6.3.1945–2.6.1952', 'Imposed by the Soviet Union; ' + CLIP_EN + ' (the continuation is a row of P01126)',
     '苏联所扶立；' + CLIP_ZH + '（其后之任期见P01126）')]
for rid, s, e, wiki, ws, xe, xz in PMS:
    chk_id(rid, s, e, wiki, ws, (xe + '. ' if xe else '') + OS_EN if int(s) < 1920 else xe, (xz + '。' if xz else '') + OS_ZH if int(s) < 1920 else xz)
d.delete_ruler('R019189', reason='Ion Brătianu 1881 duplicates R018847: enwiki\'s list splits one continuous term (24 July 1876 – 9 April 1881) between its tables '
               'at the proclamation of the kingdom', source=SR)
N_DEL += 1
add(RK, HOG, PMK, 'Ion Emanoil Florescu', '扬·埃马努伊尔·弗洛雷斯库', 1876, 1876, '4.4.1876–26.4.1876', '17.4.1876–10.5.1876', 'His first government (22 days), '
    'missing from the legacy list; ' + OS_EN, '其首届政府（22日），旧列表缺；' + OS_ZH)
add(RK, EFF, CONDUC, 'Ion Antonescu', '扬·安东内斯库', 1940, 1944, '6.9.1940–23.8.1944', '14.9.1940–23.8.1944', 'Conducător with full powers under Michael I '
    '(enwiki lists him with the head of state); also prime minister', '于米哈伊一世在位时握有全权之国家领袖（英文维基列于国家元首表）；兼任总理')
for en, zh, s, e, wiki, xe, xz in [
        ('Prince Nicholas of Romania', '罗马尼亚亲王尼古拉', 1927, 1930, '20.7.1927–8.6.1930', 'Member of the Regency Council for Michael I; resigned on Carol II\'s return',
         '米哈伊一世之摄政委员会成员；卡罗尔二世归国时辞职'),
        ('Miron Cristea', '米龙·克里斯泰亚', 1927, 1930, '20.7.1927–8.6.1930', 'Patriarch; member of the Regency Council', '牧首；摄政委员会成员'),
        ('Gheorghe Buzdugan', '格奥尔基·布兹杜甘', 1927, 1929, '20.7.1927–7.10.1929', 'President of the Court of Cassation; member of the Regency Council; died in office',
         '最高上诉法院院长；摄政委员会成员；在任内逝世'),
        ('Constantin Sărățeanu', '康斯坦丁·萨勒采亚努', 1929, 1930, '9.10.1929–8.6.1930', 'Member of the Regency Council after Buzdugan\'s death', '布兹杜甘逝世后之摄政委员会成员')]:
    add(RK, REG, RGT, en, zh, s, e, wiki, '=', xe, xz)
# the two governments of 1859–1862 (D1 a): WorldStatesmen only, Old Style before 1861
for en, zh, s, e, ws, land_en, land_zh in [
        ('Ioan Alexandru Filipescu', '扬·亚历山德鲁·菲利佩斯库', 1859, 1859, '25.1.1859–27.3.1859', 'Wallachia', '瓦拉几亚'),
        ('Constantin A. Kretzulescu', '康斯坦丁·A·克雷楚列斯库', 1859, 1859, '27.3.1859–6.9.1859', 'Wallachia', '瓦拉几亚'),
        ('Nicolae Kretzulescu', '尼古拉·克雷楚列斯库', 1859, 1859, '6.9.1859–11.10.1859', 'Wallachia', '瓦拉几亚'),
        ('Ion Ghica', '扬·吉卡', 1859, 1860, '11.10.1859–28.5.1860', 'Wallachia', '瓦拉几亚'),
        ('Nicolae Golescu', '尼古拉·戈列斯库', 1860, 1860, '28.5.1860–13.7.1860', 'Wallachia', '瓦拉几亚'),
        ('Manolache Costache Epureanu', '马诺拉凯·科斯塔凯·埃普雷亚努', 1860, 1861, '13.7.1860–17.4.1861', 'Wallachia', '瓦拉几亚'),
        ('Barbu Catargiu', '巴尔布·卡塔尔久', 1861, 1861, '30.4.1861–12.5.1861', 'Wallachia', '瓦拉几亚'),
        ('Ștefan Golescu', '斯特凡·戈列斯库', 1861, 1861, '12.5.1861–11.7.1861', 'Wallachia', '瓦拉几亚'),
        ('Dimitrie Ghica', '迪米特里·吉卡', 1861, 1862, '19.7.1861–22.1.1862', 'Wallachia', '瓦拉几亚'),
        ('Vasile Sturdza', '瓦西里·斯图尔扎', 1859, 1859, '17.1.1859–8.3.1859', 'Moldavia', '摩尔达维亚'),
        ('Ion Ghica', '扬·吉卡', 1859, 1859, '8.3.1859–27.4.1859', 'Moldavia', '摩尔达维亚'),
        ('Manolache Costache Epureanu', '马诺拉凯·科斯塔凯·埃普雷亚努', 1859, 1860, '27.4.1859–30.4.1860', 'Moldavia', '摩尔达维亚'),
        ('Mihail Kogălniceanu', '米哈伊尔·科格尔尼恰努', 1860, 1861, '30.4.1860–17.1.1861', 'Moldavia', '摩尔达维亚'),
        ('Anastasie Panu', '阿纳斯塔西·帕努', 1861, 1861, '17.1.1861–23.9.1861', 'Moldavia', '摩尔达维亚'),
        ('Alexandru Moruzi', '亚历山德鲁·莫鲁兹', 1861, 1862, '5.10.1861–22.1.1862', 'Moldavia', '摩尔达维亚')]:
    add(RK, HOG, PMK, en, zh, s, e, '', ws, f'Prime minister of {land_en} under Cuza before the governments merged (22 January/3 February 1862; D1 a); dates in the '
        'Old Style to 1861; not on the enwiki list, which starts in 1862. Acting ministers under a month not entered', f'库扎治下两政府合并（1862年1月22日/2月3日；D1 a）前之'
        f'{land_zh}总理；1861年前为旧历；英文维基列表始于1862年，未列。不足一月之代理不录', cert=PR)

# --- the People's and Socialist Republic: 12 legacy rows, 7 added
for rid, s, e, wiki, ws, xe, xz in [
        ('R020960', 1947, 1948, '30.12.1947–13.4.1948', '=', 'President of the Provisional Presidium (a collective of five, acting, to 9 January 1948 in WorldStatesmen)',
         '临时主席团主席（WorldStatesmen：至1948年1月9日为五人集体代理）'),
        ('R020962', 1948, 1952, '13.4.1948–12.6.1952', '13.4.1948–2.6.1952', 'President of the Presidium of the Great National Assembly', '大国民议会主席团主席'),
        ('R020963', 1952, 1958, '12.6.1952–7.1.1958', '2.6.1952–7.1.1958', 'Died in office; Sadoveanu and Moisescu acted four days (not entered)', '在任内逝世；萨多维亚努与'
         '莫伊塞斯库代理四日（不录）'),
        ('R020966', 1958, 1961, '11.1.1958–21.3.1961', '=', '', ''),
        ('R020967', 1961, 1965, '21.3.1961–19.3.1965', '=', 'President of the State Council; died in office', '国务委员会主席；在任内逝世'),
        ('R020968', 1965, 1967, '24.3.1965–9.12.1967', '=', '', ''),
        ('R020970', 1967, 1974, '9.12.1967–28.3.1974', '=', 'President of the State Council until he became president of the republic (the legacy end 1973 corrected)',
         '任国务委员会主席至出任共和国总统（旧行止年1973年改正）'),
        ('R020971', 1974, 1989, '28.3.1974–22.12.1989', '=', 'Fled on 22 December 1989; executed with his wife on 25 December 1989', '1989年12月22日出逃；12月25日与其妻被处决'),
        ('R020961', 1947, 1954, '16.10.1945–19.4.1954', '10.1945–20.4.1954', 'General secretary of the Communist Party (the Workers\' Party from February 1948); '
         + CLIP_EN, '共产党（1948年2月起为工人党）总书记；' + CLIP_ZH),
        ('R020964', 1954, 1955, '19.4.1954–30.9.1955', '20.4.1954–2.10.1955', 'First secretary', '第一书记'),
        ('R020965', 1955, 1965, '30.9.1955–19.3.1965', '2.10.1955–19.3.1965', 'Died in office', '在任内逝世'),
        ('R020969', 1965, 1989, '22.3.1965–22.12.1989', '=', 'First secretary, general secretary of the Communist Party from 24 July 1965', '第一书记，1965年7月24日起为共产党总书记')]:
    chk_id(rid, s, e, wiki, ws, xe, xz)
for en, zh, s, e, wiki, ws, xe, xz in [
        ('Petru Groza', '彼得鲁·格罗查', 1947, 1952, '30.12.1947–2.6.1952', '6.3.1945–2.6.1952', 'Continued from the kingdom (R019247)', '自王国时期续任（R019247）'),
        ('Gheorghe Gheorghiu-Dej', '格奥尔基·乔治乌-德治', 1952, 1955, '2.6.1952–4.10.1955', '2.6.1952–3.10.1955', '', ''),
        ('Chivu Stoica', '基武·斯托伊卡', 1955, 1961, '4.10.1955–20.3.1961', '3.10.1955–21.3.1961', '', ''),
        ('Ion Gheorghe Maurer', '扬·格奥尔基·毛雷尔', 1961, 1974, '21.3.1961–28.3.1974', '21.3.1961–18.3.1975', 'WorldStatesmen\'s end (March 1975) contradicts its own start '
         'for Mănescu (28 March 1974); the enwiki date is kept', 'WorldStatesmen之止日（1975年3月）与其所列默内斯库之始日（1974年3月28日）矛盾；取英文维基日期'),
        ('Manea Mănescu', '马内亚·默内斯库', 1974, 1979, '28.3.1974–30.3.1979', '28.3.1974–29.3.1979', '', ''),
        ('Ilie Verdeț', '伊利耶·韦尔德茨', 1979, 1982, '30.3.1979–20.5.1982', '29.3.1979–21.5.1982', '', ''),
        ('Constantin Dăscălescu', '康斯坦丁·德斯克列斯库', 1982, 1989, '21.5.1982–22.12.1989', '=', 'Deposed in the revolution', '于革命中被推翻')]:
    add(RS_, HOG, PCM, en, zh, s, e, wiki, ws, xe, xz)

# --- Romania since 1989: 6 legacy rows, 24 added
for rid, s, e, wiki, ws, xe, xz in [
        ('R022805', 1989, 1996, '22.12.1989–29.11.1996', '26.12.1989–29.11.1996', 'Spokesman, then president of the Council of the National Salvation Front (to 13 '
         'February 1990) and of the Provisional Council of National Unity (to 20 June 1990); elected president in May 1990 and 1992', '救国阵线委员会发言人、主席（至1990年2月13日）'
         '及临时民族团结委员会主席（至1990年6月20日）；1990年5月与1992年当选总统'),
        ('R022806', 1996, 2000, '29.11.1996–20.12.2000', '=', '', ''),
        ('R022807', 2000, 2004, '20.12.2000–20.12.2004', '=', 'Second presidency', '第二次任总统'),
        ('R022808', 2004, 2014, '20.12.2004–21.12.2014', '=', 'Suspended by parliament twice (20 April – 23 May 2007, 9 July – 27 August 2012) and restored after the '
         'referendums', '两度为议会停职（2007年4月20日—5月23日，2012年7月9日—8月27日），公投后复职'),
        ('R022809', 2014, 2025, '21.12.2014–12.2.2025', '=', 'Resigned after the annulled election of 2024', '于2024年选举被撤销后辞职'),
        ('R022810', 2025, '', '26.5.2025–present', '=', '', '')]:
    chk_id(rid, s, e, wiki, ws, xe, xz)
for en, zh, s, e, wiki, xe, xz in [
        ('Nicolae Văcăroiu', '尼古拉·沃克罗尤', 2007, 2007, '20.4.2007–23.5.2007', 'Interim president as president of the Senate while Băsescu was suspended', '伯塞斯库停职期间以参议院议长身份代理总统'),
        ('Crin Antonescu', '克林·安东内斯库', 2012, 2012, '10.7.2012–27.8.2012', 'Interim president as president of the Senate while Băsescu was suspended', '伯塞斯库停职期间以参议院议长身份代理总统'),
        ('Ilie Bolojan', '伊列·博洛让', 2025, 2025, '12.2.2025–26.5.2025', 'Interim president as president of the Senate after Iohannis\'s resignation', '约翰尼斯辞职后以参议院议长身份代理总统')]:
    add(RO, HOS, PRES, en, zh, s, e, wiki, '=', xe, xz, acting=T)
for en, zh, s, e, wiki, ws, xe, xz, kw in [
        ('Petre Roman', '彼得雷·罗曼', 1989, 1991, '26.12.1989–16.10.1991', '26.12.1989–1.10.1991', 'Resigned after the miners\' raid of September 1991', '1991年9月矿工进城后辞职', {}),
        ('Theodor Stolojan', '特奥多尔·斯托洛扬', 1991, 1992, '16.10.1991–19.11.1992', '1.10.1991–20.11.1992', '', '', {}),
        ('Nicolae Văcăroiu', '尼古拉·沃克罗尤', 1992, 1996, '19.11.1992–11.12.1996', '20.11.1992–12.12.1996', '', '', {}),
        ('Victor Ciorbea', '维克多·乔尔贝亚', 1996, 1998, '12.12.1996–30.3.1998', '=', 'Dejeu acted 18 days (not entered)', '德茹代理18日（不录）', {}),
        ('Radu Vasile', '拉杜·瓦西里', 1998, 1999, '17.4.1998–13.12.1999', '=', 'Dismissed by the president; Athanasiu acted nine days (not entered)', '为总统解职；阿塔纳修代理九日（不录）', {}),
        ('Mugur Isărescu', '穆古尔·伊瑟雷斯库', 1999, 2000, '22.12.1999–28.12.2000', '=', 'Governor of the National Bank, on leave', '国家银行行长，停职出任', {}),
        ('Adrian Năstase', '阿德里安·讷斯塔塞', 2000, 2004, '28.12.2000–21.12.2004', '=', 'Bejinariu acted seven days (not entered)', '贝日纳留代理七日（不录）', {}),
        ('Călin Popescu-Tăriceanu', '克林·波佩斯库-特里恰努', 2004, 2008, '29.12.2004–22.12.2008', '=', '', '', {}),
        ('Emil Boc', '埃米尔·博克', 2008, 2012, '22.12.2008–6.2.2012', '=', 'Predoiu acted three days (not entered)', '普雷多尤代理三日（不录）', {}),
        ('Mihai Răzvan Ungureanu', '米哈伊·勒兹万·温古雷亚努', 2012, 2012, '9.2.2012–7.5.2012', '=', 'Fell to a motion of no confidence', '遭不信任案推翻', {}),
        ('Victor Ponta', '维克托·蓬塔', 2012, 2015, '7.5.2012–22.6.2015; 9.7.2015–29.7.2015; 10.8.2015–5.11.2015', '7.5.2012–5.11.2015', 'One row: Oprea acted for him '
         'twice (17 and 12 days, not entered) while he was abroad for surgery; resigned after the Colectiv fire', '一行：其出国手术期间奥普雷亚两度代理（17日与12日，不录）；'
         '科莱克蒂夫夜总会火灾后辞职', {}),
        ('Dacian Cioloș', '达契安·乔洛什', 2015, 2017, '17.11.2015–4.1.2017', '=', 'A technocratic government; Cîmpeanu acted 12 days before it (not entered)', '技术官僚政府；'
         '此前钦佩亚努代理12日（不录）', {}),
        ('Sorin Grindeanu', '索林·格林代亚努', 2017, 2017, '4.1.2017–29.6.2017', '=', 'Fell to his own party\'s motion of no confidence', '遭本党之不信任案推翻', {}),
        ('Mihai Tudose', '米哈伊·图多塞', 2017, 2018, '29.6.2017–16.1.2018', '=', 'Fifor acted 13 days (not entered)', '菲福尔代理13日（不录）', {}),
        ('Viorica Dăncilă', '维奥丽卡·登奇勒', 2018, 2019, '29.1.2018–4.11.2019', '=', 'The first woman to head the government', '首位女性政府首脑', {}),
        ('Ludovic Orban', '卢多维克·奥班', 2019, 2020, '4.11.2019–7.12.2020', '=', 'Ciucă acted 16 days (not entered)', '丘克代理16日（不录）', {}),
        ('Florin Cîțu', '弗洛林·克楚', 2020, 2021, '23.12.2020–25.11.2021', '23.12.2020–24.11.2021', '', '', {}),
        ('Nicolae Ciucă', '尼古拉·丘克', 2021, 2023, '25.11.2021–12.6.2023', '24.11.2021–12.6.2023', 'Predoiu acted three days (not entered)', '普雷多尤代理三日（不录）', {}),
        ('Marcel Ciolacu', '马塞尔·乔拉库', 2023, 2025, '15.6.2023–6.5.2025', '=', 'Resigned after the first round of the presidential election of 2025', '2025年总统选举首轮后辞职', {}),
        ('Cătălin Predoiu', '克特林·普雷多尤', 2025, 2025, '6.5.2025–23.6.2025', '=', 'Acting prime minister (48 days)', '代理总理（48日）', {'acting': T}),
        ('Ilie Bolojan', '伊列·博洛让', 2025, 2026, '23.6.2025–20.10.2026', '=', 'Ousted by the PSD–AUR motion of no confidence of 5 May 2026; acting until his '
         'successor took office (news reports)', '遭社会民主党与罗马尼亚人团结联盟之不信任案推翻（2026年5月5日）；代理至继任者就职（新闻报道）', {'src': SRN}),
        ('Luca Niculescu', '卢卡·尼库列斯库', 2026, '', '20.10.2026–present', '=', 'An independent diplomat; his cabinet was confirmed 280–58 and sworn in on 20 October '
         '2026 (news reports)', '独立人士、外交官；其内阁以280票对58票获信任，2026年10月20日宣誓就职（新闻报道）', {'src': SRN})]:
    add(RO, HOG, PM, en, zh, s, e, wiki, ws, xe, xz, **kw)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
ALL = (RK, RS_, RO)
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])

for pid_, s, e, val, nen, nzh, cert in [
        (RK, 1859, 1864, 'gov.mon.constitutional', 'An elective principality under the Paris Convention (1858): a prince elected for life by the assemblies, with '
         'responsible ministers and elected assemblies of each principality', '《巴黎公约》（1858年）下之选立公国：议会选出之终身大公，设对议会负责之大臣与两公国各自之民选议会', PR),
        (RK, 1864, 1866, 'gov.auth', 'Cuza\'s Statute (approved by plebiscite, May 1864): the prince ruled by decree with a nominated senate and a weakened assembly',
         '库扎之《规约》（1864年5月经公民投票通过）：大公以政令统治，设任命之参议院，议会权力削弱', PR),
        (RK, 1866, 1938, 'gov.mon.constitutional', 'The constitutions of 1866 and 1923: a hereditary constitutional monarchy with ministers responsible to parliament',
         '1866与1923年宪法：大臣对议会负责之世袭君主立宪制', C),
        (RK, 1938, 1940, 'gov.mon.absolute', 'Carol II\'s royal dictatorship under the constitution of 27 February 1938, with a single party from December 1938',
         '依1938年2月27日宪法之卡罗尔二世王室独裁，1938年12月起实行单一政党', PR),
        (RK, 1940, 1944, 'gov.military', 'Antonescu as Conducător with full powers: the National Legionary State with the Iron Guard (to January 1941), then a military '
         'dictatorship; the king without power', '安东内斯库以国家领袖握有全权：与铁卫团共治之民族军团国家（至1941年1月），其后为军事独裁；国王无实权', PR),
        (RK, 1944, 1947, 'gov.mon.constitutional', 'The constitution of 1923 restored (31 August 1944) under Soviet occupation and the Allied Control Commission; the '
         'communist-dominated Groza government from March 1945', '苏联占领与盟国管制委员会下恢复之1923年宪法（1944年8月31日）；1945年3月起为共产党主导之格罗查政府', PR),
        (RS_, 1947, 1989, 'gov.party.communist', 'The Romanian Workers\' Party (the Communist Party from 1965) as the leading party under the constitutions of 1948, 1952 '
         'and 1965; Ceaușescu\'s personal rule from the 1970s', '依1948、1952与1965年宪法以罗马尼亚工人党（1965年起为共产党）为领导党；1970年代起齐奥塞斯库个人统治', C),
        (RO, 1989, 1991, 'gov.provisional', 'The Council of the National Salvation Front and the Provisional Council of National Unity, then the Constituent Assembly '
         'elected in May 1990', '救国阵线委员会与临时民族团结委员会，其后为1990年5月选出之制宪议会', C),
        (RO, 1991, '', 'gov.rep.semi_presidential', 'The constitution of 1991 (revised 2003): a directly elected president and a government responsible to parliament',
         '1991年宪法（2003年修订）：直选总统与对议会负责之政府', C)]:
    A(pid_, 'government_type', val, '', s, e, nen, nzh, cert=cert)
A(RK, 'ideology', 'ideo.fascism', 'official', 1940, 1941, 'The Iron Guard\'s legionary ideology in the National Legionary State (14 September 1940 – 14 February 1941)',
  '民族军团国家时期铁卫团之军团主义（1940年9月14日—1941年2月14日）', cert=PR)
A(RS_, 'ideology', 'ideo.marxism_leninism', 'official', 1947, 1989, 'Marxism–Leninism, in Ceaușescu\'s national-communist form from the 1960s', '马克思列宁主义，1960年代起为'
  '齐奥塞斯库之民族共产主义形式')
for pid_, s, e, val, role, nen, nzh, cert in [
        (RK, 1859, 1947, 'rel.eastern_orthodoxy', 'official', 'The dominant religion of the state under the constitutions of 1866 and 1923; Orthodox 94.9% in the census '
         'of 1859–1860 and 72.6% in 1930', '1866与1923年宪法定为国家主导宗教；1859—1860年人口普查东正教徒94.9%，1930年72.6%', C),
        (RK, 1859, 1947, 'rel.eastern_orthodoxy', 'majority', 'Orthodox 72.6% in the census of 1930, in Greater Romania (94.9% before 1918)', '1930年人口普查东正教徒72.6%，'
         '大罗马尼亚时期（1918年前94.9%）', PR),
        (RK, 1918, 1947, 'rel.catholicism', 'minor', 'Greek and Roman Catholics 14.7% in the census of 1930, mostly in Transylvania', '1930年人口普查希腊礼与罗马礼天主教徒14.7%，'
         '多居特兰西瓦尼亚', PR),
        (RS_, 1947, 1989, 'rel.eastern_orthodoxy', 'predominant', 'Orthodox 86.8% in the census of 1992 (the Greek Catholic Church was suppressed in 1948); no state religion',
         '1992年人口普查东正教徒86.8%（希腊礼天主教会1948年被取缔）；无国教', PR),
        (RO, 1989, '', 'rel.eastern_orthodoxy', 'predominant', 'Orthodox 86.5% in the census of 2002 (73.4% of the whole population in 2021, with many undeclared); no '
         'state religion', '2002年人口普查东正教徒86.5%（2021年占总人口73.4%，未申报者众）；无国教', C)]:
    A(pid_, 'religion', val, role, s, e, nen, nzh, cert=cert)
for pid_, s, e, val, role, nen, nzh, cert in [
        (RK, 1859, 1947, 'lang.romanian', 'official', 'Romanian (in the Latin alphabet from 1860–1862)', '罗马尼亚语（1860—1862年起用拉丁字母）', C),
        (RK, 1918, 1947, 'lang.hungarian', 'small', 'Hungarian mother tongue about 9% in the census of 1930', '1930年人口普查母语为匈牙利语者约9%', PR),
        (RS_, 1947, 1989, 'lang.romanian', 'official', 'Romanian; Hungarian and German in minority schools and the Hungarian Autonomous Region (1952–1968)', '罗马尼亚语；'
         '匈牙利语与德语用于少数民族学校及匈牙利自治州（1952—1968年）', C),
        (RO, 1989, '', 'lang.romanian', 'official', 'Romanian; minority languages in local administration where a minority is over 20%', '罗马尼亚语；少数民族超过20%之地方行政可用其语言', C)]:
    A(pid_, 'language', val, role, s, e, nen, nzh, cert=cert)
for pid_, s, e, val, role, nen, nzh in [
        (RK, 1859, 1918, 'eth.romanian', 'predominant', 'Romanians 92.2% in the census of 1899', '1899年人口普查罗马尼亚人92.2%'),
        (RK, 1918, 1947, 'eth.romanian', 'majority', 'Romanians 71.9% in the census of 1930', '1930年人口普查罗马尼亚人71.9%'),
        (RK, 1918, 1947, 'eth.magyar', 'small', 'Hungarians 7.9% in the census of 1930', '1930年人口普查匈牙利人7.9%'),
        (RS_, 1947, 1989, 'eth.romanian', 'predominant', 'Romanians 85.7% in the census of 1956 (89.5% in 1992)', '1956年人口普查罗马尼亚人85.7%（1992年89.5%）'),
        (RS_, 1947, 1989, 'eth.magyar', 'small', 'Hungarians 9.1% in the census of 1956', '1956年人口普查匈牙利人9.1%'),
        (RO, 1989, '', 'eth.romanian', 'predominant', 'Romanians 89.3% in the census of 2021 (of those declaring)', '2021年人口普查罗马尼亚人89.3%（申报者中）'),
        (RO, 1989, '', 'eth.magyar', 'small', 'Hungarians 6.0% in the census of 2021', '2021年人口普查匈牙利人6.0%')]:
    A(pid_, 'ethnic_group', val, role, s, e, nen, nzh, cert=PR)
for pid_, s, e, pl, role, nen, nzh, cert in [
        (RK, 1859, 1862, 'place.bucharest', 'seat', 'Bucharest, seat of the Wallachian government and assembly (Iași for Moldavia\'s) until the union of 1862', '布加勒斯特，'
         '瓦拉几亚政府与议会驻地（摩尔达维亚者在雅西），至1862年合并', C),
        (RK, 1859, 1862, 'place.iasi', 'secondary', 'Iași, seat of the Moldavian government and assembly until the union of 1862', '雅西，摩尔达维亚政府与议会驻地，至1862年合并', C),
        (RK, 1862, 1947, 'place.bucharest', 'seat', 'Bucharest; the king and government at Iași while the Central Powers held Bucharest (6 December 1916 – December 1918)',
         '布加勒斯特；同盟国占据布加勒斯特期间（1916年12月6日—1918年12月）国王与政府驻雅西', C),
        (RS_, 1947, 1989, 'place.bucharest', 'seat', 'Bucharest', '布加勒斯特', C),
        (RO, 1989, '', 'place.bucharest', 'seat', 'Bucharest', '布加勒斯特', C)]:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (RK, 'official', 'United Principalities of Moldavia and Wallachia', '摩尔达维亚和瓦拉几亚联合公国', 1859, 1862, 'Principatele Unite ale Moldovei și Țării Românești, '
         'the name under the Paris Convention (1858)', '《巴黎公约》（1858年）所定之国名'),
        (RK, 'conventional', 'United Principalities', '联合公国', 1859, 1866, 'The enwiki article\'s name for the state before the constitution of 1866', '英文维基条目对1866年宪法前国家之称呼'),
        (RS_, 'official', 'Socialist Republic of Romania', '罗马尼亚社会主义共和国', 1965, 1989, 'Republica Socialistă România from 21 August 1965', '1965年8月21日起之国名')]:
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
WL = ';'.join((W, LR))
UP = 'United Principalities of Moldavia and Wallachia'
C1860 = PP(4.42, 1860, 'enwiki: census of 1859–1860, 4,424,961 (WorldStatesmen: Wallachia 2,400,921 and Moldavia 1,463,927 in 1859)', '英文维基：1859—1860年人口普查4,424,961人'
           '（WorldStatesmen：1859年瓦拉几亚2,400,921人、摩尔达维亚1,463,927人）', src=SR, m='census')
MEAS = {
  RK: [MM(GA(128.5, 1860, UP, '1859–1879', 'with southern Bessarabia (1856–1878)', '含南比萨拉比亚（1856—1878年）'), C1860),
       MM(GA(128.5, 1865, UP, '1859–1879'), EP_(4.5, 1865, 'a little above the census of 1859–1860 (4,424,961)', '略高于1859—1860年人口普查（4,424,961人）', cert=PR, src=SR)),
       MM(GA(128.5, 1875, UP, '1859–1879'), EP_(4.9, 1875, 'between the census of 1859–1860 (4.42 million) and the estimate of 1887 (5.5 million in the larger borders '
                                                 'with Northern Dobruja)', '介于1859—1860年人口普查（442万）与1887年估计（含北多布罗加之较大疆域550万）之间', src=WL)),
       MM(GA(130.3, 1899, UP, '1880–1899', 'with Northern Dobruja, without southern Bessarabia', '含北多布罗加，不含南比萨拉比亚'),
          PP(5.957, 1899, 'enwiki: census of December 1899, 5,956,690', '英文维基：1899年12月人口普查5,956,690人', src=WL, m='census')),
       MM(PA(137.903, 1916, 'enwiki infobox: 137,903 km² with Southern Dobruja (1913)', '英文维基信息框：含南多布罗加（1913年）137,903平方公里', src=WL),
          PP(7.9, 1916, 'enwiki infobox: 7,900,000 in the borders of 1913', '英文维基信息框：1913年疆域内7,900,000人', src=WL)),
       MM(PA(295.049, 1930, 'enwiki infobox: 295,049 km² (Greater Romania)', '英文维基信息框：大罗马尼亚295,049平方公里', src=WL),
          PP(18.057, 1930, 'enwiki: census of 29 December 1930, 18,057,028', '英文维基：1930年12月29日人口普查18,057,028人', src=WL, m='census')),
       MM(GA(301.0, 1939, 'Kingdom of Romania', '1938–1939'), PP(20.058, 1939, 'enwiki infobox: 20,058,378 (1939)', '英文维基信息框：20,058,378人（1939年）', src=WL, cert=PR)),
       MM(GA(198.3, 1941, 'Kingdom of Romania', '1941', 'after the losses of 1940, before Bessarabia and Northern Bukovina were retaken (July 1941); Transnistria an '
             'administration (A0394)', '1940年失地后、1941年7月收复比萨拉比亚与北布科维纳之前；德涅斯特河沿岸为属地（A0394）'),
          PP(13.536, 1941, 'enwiki: census of 6 April 1941, 13,535,757', '英文维基：1941年4月6日人口普查13,535,757人', src=WL, m='census')),
       MM(GA(238.2, 1947, 'Kingdom of Romania', '1947', 'the borders of the Paris peace treaty', '《巴黎和约》所定疆界'),
          PP(15.8, 1947, 'derived from the census of 25 January 1948 (15,872,624)', '据1948年1月25日人口普查（15,872,624人）推算', src=WL, m='derived', cert=PR))],
  RS_: [MM(GA(238.2, 1956, 'Socialist Republic of Romania', '1948–1986'), PP(17.489, 1956, 'enwiki: census of 21 February 1956, 17,489,450', '英文维基：1956年2月21日人口普查'
            '17,489,450人', src=WL, m='census')),
        MM(PA(238.391, 1966, 'enwiki: 238,391 km²', '英文维基：238,391平方公里', src=WL), PP(19.103, 1966, 'enwiki: census of 15 March 1966, 19,103,163', '英文维基：1966年3月15日'
            '人口普查19,103,163人', src=WL, m='census')),
        MM(PA(238.391, 1977, 'enwiki: 238,391 km²', '英文维基：238,391平方公里', src=WL), PP(21.56, 1977, 'enwiki: census of 5 January 1977, 21,559,910', '英文维基：1977年1月5日'
            '人口普查21,559,910人', src=WL, m='census'))],
  RO: [MM(GA(238.2, 1990, 'Romania', '1990–1991'), EP_(23.2, 1990, 'before the emigration of the early 1990s, above the census of 1992 (22,810,035)', '1990年代初外移之前，'
           '高于1992年人口普查（22,810,035人）', cert=PR, src=WL)),
       MM(PA(238.391, 2002, 'enwiki: 238,391 km²', '英文维基：238,391平方公里', src=WL), PP(21.681, 2002, 'enwiki: census of 18 March 2002, 21,680,974', '英文维基：2002年3月18日'
           '人口普查21,680,974人', src=WL, m='census')),
       MM(PA(238.397, 2021, 'enwiki infobox: 238,397 km²', '英文维基信息框：238,397平方公里', src=WL), PP(19.054, 2021, 'enwiki: census of 2021, 19,053,815', '英文维基：2021年'
           '人口普查19,053,815人', src=WL, m='census'))]}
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
    ('Double election of Alexandru Ioan Cuza', '亚历山德鲁·伊万·库扎两度当选', 'evt.unification', 1859, 1859, [(RK, 'party', ST_), (OTT, 'affected', '')],
     'The Moldavian (5/17 January) and Wallachian (24 January/5 February 1859) assemblies elected the same prince, uniting the principalities in his person.',
     '摩尔达维亚（1月5/17日）与瓦拉几亚（1859年1月24日/2月5日）议会选出同一位大公，使两公国合于其一身。', dict(source=SR, place_id='place.bucharest')),
    ('Union of the governments of Moldavia and Wallachia', '摩尔达维亚与瓦拉几亚政府合并', 'evt.unification', 1862, 1862, [(RK, 'party', '')],
     'After the Porte accepted the union for Cuza\'s lifetime (December 1861), the first common government and assembly met at Bucharest (22 January/3 February 1862).',
     '奥斯曼政府接受于库扎在世期间合并（1861年12月）后，首届共同政府与议会于布加勒斯特召开（1862年1月22日/2月3日）。', dict(source=SR, place_id='place.bucharest')),
    ('Cuza\'s coup of 1864', '1864年库扎政变', 'evt.coup', 1864, 1864, [(RK, 'party', PH_)],
     'Cuza dissolved the assembly (2/14 May 1864) and had his Statute, with a nominated senate and stronger princely powers, approved by plebiscite; the agrarian law '
     'followed in August.', '库扎解散议会（1864年5月2/14日），以公民投票通过其设任命之参议院并扩大大公权力之《规约》；8月颁布土地法。', dict(source=SR)),
    ('Overthrow of Alexandru Ioan Cuza', '亚历山德鲁·伊万·库扎被推翻', 'evt.coup', 1866, 1866, [(RK, 'party', PH_)],
     'Officers of the "monstrous coalition" forced Cuza to abdicate (11/23 February 1866); a Princely Lieutenancy ruled until Carol of Hohenzollern-Sigmaringen arrived '
     '(May 1866).', '“怪物联盟”之军官逼迫库扎退位（1866年2月11/23日）；摄政委员会执政至霍亨索伦-西格马林根之卡罗尔抵达（1866年5月）。', dict(source=SR)),
    ('1866 Constitution of Romania', '1866年罗马尼亚宪法', 'evt.constitution', 1866, 1866, [(RK, 'party', '')],
     'A liberal constitution on the Belgian model (1/13 July 1866), with a hereditary prince and ministers responsible to parliament; it named the state Romania.',
     '仿比利时之自由主义宪法（1866年7月1/13日），设世袭大公与对议会负责之大臣；定国名为罗马尼亚。', dict(source=SR, wikidata='Q739225')),
    ('Romanian War of Independence', '罗马尼亚独立战争', 'evt.war', 1877, 1878, [(RK, 'party', ''), (OTT, 'party', ''), (RUS, 'party', '')],
     'Romania proclaimed its independence (9/21 May 1877) and fought beside Russia against the Ottoman Empire at Plevna; recognised at Berlin (1878).',
     '罗马尼亚宣布独立（1877年5月9/21日），与俄国并肩于普列文对奥斯曼帝国作战；柏林会议（1878年）予以承认。', dict(source=SR, wikidata='Q3778687')),
    ('Proclamation of the Kingdom of Romania', '罗马尼亚王国宣告成立', 'evt.constitution', 1881, 1881, [(RK, 'party', '')],
     'Parliament amended the constitution to make Romania a kingdom (14/26 March 1881); Carol I was crowned on 10 May 1881.', '议会修宪使罗马尼亚成为王国（1881年3月14/26日）；'
     '卡罗尔一世于1881年5月10日加冕。', dict(source=SR)),
    ('1907 Romanian peasants\' revolt', '1907年罗马尼亚农民起义', 'evt.revolt', 1907, 1907, [(RK, 'party', '')],
     'A peasant rising against the leaseholders spread from Moldavia to Wallachia (February–April 1907) and was crushed by the army with thousands killed.',
     '反对租地人之农民起义自摩尔达维亚蔓延至瓦拉几亚（1907年2—4月），为军队镇压，死者数千。', dict(source=SR, wikidata='Q811241')),
    ('Romania in the First World War', '第一次世界大战中之罗马尼亚', 'evt.war', 1916, 1918, [(RK, 'party', PH_), (AH, 'party', ''), (GER, 'party', ''), (BG, 'party', ''),
                                                                     (OTT, 'party', '')],
     'Romania declared war on Austria-Hungary (27 August 1916), lost Wallachia and Bucharest (December 1916), held the line at Mărășești (1917), signed a separate '
     'peace (May 1918) and re-entered the war on 10 November 1918.', '罗马尼亚对奥匈帝国宣战（1916年8月27日），失去瓦拉几亚与布加勒斯特（1916年12月），于马拉谢什蒂守住防线（1917年），'
     '单独媾和（1918年5月），1918年11月10日重新参战。', dict(source=SR)),
    ('Treaty of Bucharest (1918)', '1918年布加勒斯特条约', 'evt.treaty', 1918, 1918, [(RK, 'party', ''), (GER, 'party', ''), (AH, 'party', ''), (BG, 'party', '')],
     'The separate peace with the Central Powers (7 May 1918): Dobruja ceded and an economic subjection; the king never ratified it, and it was annulled in November 1918.',
     '与同盟国之单独和约（1918年5月7日）：割让多布罗加并受经济控制；国王未批准，1918年11月作废。', dict(source=SR, wikidata='Q165755')),
    ('Union of Bessarabia with Romania', '比萨拉比亚并入罗马尼亚', 'evt.unification', 1918, 1918, [(RK, 'party', '')],
     'The Sfatul Țării of the Moldavian Democratic Republic voted for union with Romania (27 March/9 April 1918).', '摩尔达维亚民主共和国之国家议会投票与罗马尼亚合并（1918年3月27日/4月9日）。',
     dict(source=SR, wikidata='Q2377743')),
    ('Great Union of 1918', '1918年大统一', 'evt.unification', 1918, 1918, [(RK, 'party', PH_), (AH, 'affected', '')],
     'Bukovina (28 November) and Transylvania with the Banat, Crișana and Maramureș (Alba Iulia, 1 December 1918) proclaimed union with Romania.', '布科维纳（11月28日）及特兰西瓦尼亚'
     '连同巴纳特、克里沙纳与马拉穆列什（阿尔巴尤利亚，1918年12月1日）宣告与罗马尼亚合并。', dict(source=SR, wikidata='Q1989779')),
    ('Hungarian–Romanian War', '匈罗战争', 'evt.war', 1918, 1920, [(RK, 'party', '')],
     'Romania fought the Hungarian Soviet Republic, occupied Budapest (August–November 1919) and withdrew in 1920 after Trianon.', '罗马尼亚与匈牙利苏维埃共和国作战，占领布达佩斯'
     '（1919年8—11月），《特里亚农条约》后于1920年撤出。', dict(source=SR, wikidata='Q252298')),
    ('1923 Constitution of Romania', '1923年罗马尼亚宪法', 'evt.constitution', 1923, 1923, [(RK, 'party', '')],
     'The constitution of Greater Romania (28 March 1923): a unitary national state, universal male suffrage and civil rights for all citizens.', '大罗马尼亚宪法（1923年3月28日）：'
     '单一民族国家，男性普选，全体公民享有公民权利。', dict(source=SR, wikidata='Q2995243')),
    ('Restoration of Carol II', '卡罗尔二世复位', 'evt.restoration', 1930, 1930, [(RK, 'party', '')],
     'Carol, who had renounced the throne (1925), flew back from exile and was proclaimed king in place of his son Michael (8 June 1930).', '曾放弃王位（1925年）之卡罗尔自流亡乘机归国，'
     '取代其子米哈伊被宣告为国王（1930年6月8日）。', dict(source=SR)),
    ('Royal dictatorship of Carol II', '卡罗尔二世王室独裁', 'evt.coup', 1938, 1938, [(RK, 'party', PH_)],
     'Carol II dismissed Goga, suspended the constitution of 1923 (10 February 1938), had a new constitution approved by plebiscite (27 February) and banned the parties.',
     '卡罗尔二世解除戈加职务，中止1923年宪法（1938年2月10日），以公民投票通过新宪法（2月27日）并取缔政党。', dict(source=SR, wikidata='Q4564250')),
    ('Soviet occupation of Bessarabia and Northern Bukovina', '苏联占领比萨拉比亚与北布科维纳', 'evt.annexation', 1940, 1940, [(RK, 'affected', ''), (USSR, 'party', '')],
     'After a Soviet ultimatum Romania evacuated Bessarabia, Northern Bukovina and the Hertsa region (28 June – 3 July 1940).', '苏联发出最后通牒后，罗马尼亚撤出比萨拉比亚、北布科维纳'
     '与赫尔察地区（1940年6月28日—7月3日）。', dict(source=SR, wikidata='Q2266004')),
    ('Second Vienna Award', '第二次维也纳仲裁', 'evt.treaty', 1940, 1940, [(RK, 'affected', ''), (HU, 'party', ''), (REICH, 'party', '')],
     'Germany and Italy awarded Northern Transylvania to Hungary (30 August 1940).', '德国与意大利将北特兰西瓦尼亚判归匈牙利（1940年8月30日）。', dict(source=SR, wikidata='Q243618')),
    ('Treaty of Craiova', '克拉约瓦条约', 'evt.treaty', 1940, 1940, [(RK, 'party', ''), (BG, 'party', '')],
     'Romania returned Southern Dobruja to Bulgaria (7 September 1940).', '罗马尼亚将南多布罗加归还保加利亚（1940年9月7日）。', dict(source=SR, wikidata='Q2292449')),
    ('Abdication of Carol II and the National Legionary State', '卡罗尔二世退位与民族军团国家', 'evt.coup', 1940, 1940, [(RK, 'party', PH_)],
     'Carol II gave Antonescu full powers (5 September) and abdicated in favour of Michael (6 September 1940); Antonescu and the Iron Guard proclaimed the National '
     'Legionary State (14 September 1940).', '卡罗尔二世授予安东内斯库全权（9月5日）并让位于米哈伊（1940年9月6日）；安东内斯库与铁卫团宣告成立民族军团国家（1940年9月14日）。',
     dict(source=SR, wikidata='Q2507497')),
    ('Legionnaires\' rebellion and Bucharest pogrom', '军团叛乱与布加勒斯特屠杀', 'evt.revolt', 1941, 1941, [(RK, 'party', '')],
     'The Iron Guard rose against Antonescu (21–23 January 1941) and murdered Jews in Bucharest; the army crushed it and the Guard was removed from power.', '铁卫团反抗安东内斯库'
     '（1941年1月21—23日）并于布加勒斯特杀害犹太人；军队镇压之，铁卫团失去权力。', dict(source=SR, wikidata='Q18545517')),
    ('Romanian war against the Soviet Union (1941–1944)', '罗马尼亚对苏战争（1941—1944年）', 'evt.war', 1941, 1944, [(RK, 'party', ''), (USSR, 'party', '')],
     'Romania joined the German invasion of the Soviet Union (22 June 1941), retook Bessarabia and Northern Bukovina, took Odessa and Transnistria, and lost two armies at '
     'Stalingrad (1942–1943).', '罗马尼亚参与德国入侵苏联（1941年6月22日），收复比萨拉比亚与北布科维纳，攻占敖德萨与德涅斯特河沿岸，于斯大林格勒失去两个集团军（1942—1943年）。', dict(source=SR)),
    ('1944 Romanian coup d\'état', '1944年罗马尼亚政变', 'evt.coup', 1944, 1944, [(RK, 'party', PH_), (USSR, 'party', '')],
     'King Michael had Antonescu arrested (23 August 1944), restored the constitution of 1923 and changed sides; the armistice with the Allies followed (12 September 1944).',
     '米哈伊国王下令逮捕安东内斯库（1944年8月23日），恢复1923年宪法并倒戈；随后与盟国签订停战协定（1944年9月12日）。', dict(source=SR, wikidata='Q575347')),
    ('Imposition of the Groza government', '格罗查政府之扶立', 'evt.coup', 1945, 1945, [(RK, 'party', ''), (USSR, 'party', '')],
     'Under Vyshinsky\'s ultimatum and Soviet troops King Michael dismissed Rădescu and appointed the communist-led government of Petru Groza (6 March 1945).', '在维辛斯基之最后通牒'
     '与苏军压力下，米哈伊国王解除勒代斯库职务，任命共产党主导之彼得鲁·格罗查政府（1945年3月6日）。', dict(source=SR)),
    ('1946 Romanian general election', '1946年罗马尼亚大选', 'evt.election', 1946, 1946, [(RK, 'party', '')],
     'The government bloc claimed about 70% of the vote (19 November 1946) in an election widely held to have been falsified.', '政府集团宣称获约70%选票（1946年11月19日），普遍认为选举舞弊。',
     dict(source=SR, wikidata='Q3827067')),
    ('Paris Peace Treaty with Romania', '对罗马尼亚之巴黎和约', 'evt.treaty', 1947, 1947, [(RK, 'party', ''), (USSR, 'party', ''), (HU46, 'party', '')],
     'The treaty (10 February 1947) confirmed Northern Transylvania to Romania and Bessarabia, Northern Bukovina and Southern Dobruja to the Soviet Union and Bulgaria.',
     '和约（1947年2月10日）确认北特兰西瓦尼亚归罗马尼亚，比萨拉比亚、北布科维纳与南多布罗加分归苏联与保加利亚。', dict(source=SR, wikidata='Q322943')),
    ('Abdication of Michael I of Romania', '罗马尼亚米哈伊一世退位', 'evt.coup', 1947, 1947, [(RK, 'party', EN_), (RS_, 'party', ST_)],
     'Groza and Gheorghiu-Dej forced the king to abdicate (30 December 1947) and parliament proclaimed the Romanian People\'s Republic the same day.', '格罗查与乔治乌-德治逼迫国王退位'
     '（1947年12月30日），议会于同日宣告成立罗马尼亚人民共和国。', dict(source=SR)),
    ('1948 Constitution of Romania', '1948年罗马尼亚宪法', 'evt.constitution', 1948, 1948, [(RS_, 'party', '')],
     'The first constitution of the People\'s Republic (13 April 1948), on the Soviet model.', '人民共和国首部宪法（1948年4月13日），仿苏联模式。', dict(source=SR, wikidata='Q4566241')),
    ('Withdrawal of Soviet troops from Romania', '苏军撤出罗马尼亚', 'evt.treaty', 1958, 1958, [(RS_, 'party', ''), (USSR, 'party', '')],
     'Under an agreement announced in May 1958 the Soviet army left Romania (completed in July 1958).', '依1958年5月宣布之协议，苏军撤出罗马尼亚（1958年7月完成）。', dict(source=SR)),
    ('April 1964 Declaration', '1964年4月宣言', 'evt.congress', 1964, 1964, [(RS_, 'party', '')],
     'The Workers\' Party\'s statement on the international communist movement (22 April 1964) asserted each party\'s right to its own course against Soviet integration plans.',
     '工人党关于国际共产主义运动之声明（1964年4月22日）主张各党有权自主其路线，反对苏联之一体化计划。', dict(source=SR)),
    ('1965 Constitution of Romania', '1965年罗马尼亚宪法', 'evt.constitution', 1965, 1965, [(RS_, 'party', PH_)],
     'The constitution of the Socialist Republic of Romania (21 August 1965), adopted months after Ceaușescu became party leader.', '罗马尼亚社会主义共和国宪法（1965年8月21日），'
     '于齐奥塞斯库出任党的领导人数月后通过。', dict(source=SR, wikidata='Q2995240')),
    ('July Theses', '七月提纲', 'evt.reform', 1971, 1971, [(RS_, 'party', '')],
     'Ceaușescu\'s speech of 6 July 1971 launched a "mini cultural revolution" on the North Korean and Chinese models.', '齐奥塞斯库1971年7月6日之讲话发起仿朝鲜与中国之“小文化革命”。',
     dict(source=SR, wikidata='Q6310680')),
    ('Creation of the presidency of Romania', '罗马尼亚总统职之设立', 'evt.reform', 1974, 1974, [(RS_, 'party', PH_)],
     'A constitutional amendment created the office of President of the Republic, to which the Grand National Assembly elected Ceaușescu (28 March 1974).', '修宪设立共和国总统职，'
     '大国民议会选举齐奥塞斯库担任（1974年3月28日）。', dict(source=SR)),
    ('1977 Vrancea earthquake', '1977年弗朗恰地震', 'evt.natural_disaster', 1977, 1977, [(RS_, 'affected', '')],
     'A magnitude 7.4 earthquake (4 March 1977) killed about 1,600 people, most of them in Bucharest.', '7.4级地震（1977年3月4日）致约1,600人死亡，多在布加勒斯特。',
     dict(source=SR, wikidata='Q751139')),
    ('Brașov rebellion', '布拉索夫起义', 'evt.revolt', 1987, 1987, [(RS_, 'party', '')],
     'Workers of the Steagul Roșu truck plant marched on the party headquarters in Brașov (15 November 1987) against wage cuts and shortages.', '红旗卡车厂工人为反对减薪与短缺向'
     '布拉索夫党部游行（1987年11月15日）。', dict(source=SR, wikidata='Q283397')),
    ('Romanian revolution', '罗马尼亚革命', 'evt.revolution', 1989, 1989, [(RS_, 'party', EN_), (RO, 'party', ST_)],
     'From Timișoara (16 December) the revolt reached Bucharest; Ceaușescu fled (22 December), the National Salvation Front took power, and the Ceaușescus were executed '
     '(25 December 1989); about 1,100 people died.', '起义自蒂米什瓦拉（12月16日）蔓延至布加勒斯特；齐奥塞斯库出逃（12月22日），救国阵线掌权，齐奥塞斯库夫妇被处决（1989年12月25日）；'
     '约1,100人死亡。', dict(source=SR, wikidata='Q204213')),
    ('June 1990 Mineriad', '1990年6月矿工进城事件', 'evt.revolt', 1990, 1990, [(RO, 'party', '')],
     'Miners from the Jiu Valley, called in by Iliescu, attacked the protesters of University Square and the opposition in Bucharest (13–15 June 1990).', '伊利埃斯库召来之日乌河谷矿工'
     '袭击布加勒斯特大学广场之抗议者与反对派（1990年6月13—15日）。', dict(source=SR, wikidata='Q584178')),
    ('1991 Constitution of Romania', '1991年罗马尼亚宪法', 'evt.constitution', 1991, 1991, [(RO, 'party', PH_)],
     'The constitution of the semi-presidential republic, adopted by referendum (8 December 1991) and revised in 2003.', '半总统制共和国宪法，经公投通过（1991年12月8日），2003年修订。',
     dict(source=SR, wikidata='Q2291330')),
    ('2007 enlargement of the European Union', '2007年欧盟扩大', 'evt.treaty', 2007, 2007, [(RO, 'party', PH_), (BGR, 'party', '')],
     'Romania and Bulgaria joined the European Union (1 January 2007).', '罗马尼亚与保加利亚加入欧盟（2007年1月1日）。', dict(source=SR, wikidata='Q23609046')),
    ('2024 Romanian presidential election', '2024年罗马尼亚总统选举', 'evt.election', 2024, 2024, [(RO, 'party', '')],
     'The Constitutional Court annulled the election (6 December 2024) after Călin Georgescu led the first round amid evidence of a foreign-backed campaign.',
     '卡林·乔治斯库于首轮领先后，因有外国支持之竞选活动证据，宪法法院撤销选举（2024年12月6日）。', dict(source=SR, wikidata='Q84029141')),
    ('2025 Romanian presidential election', '2025年罗马尼亚总统选举', 'evt.election', 2025, 2025, [(RO, 'party', '')],
     'The rerun election was won by Nicușor Dan against George Simion in the second round (18 May 2025).', '重新举行之选举中尼库舒尔·丹于第二轮（2025年5月18日）击败乔治·西米恩。',
     dict(source=SR, wikidata='Q131398188'))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop('source', W), **kw))
LINKS = [('E04298', RK, 'party', PH_, 'The Congress recognised Romania\'s independence and gave it Northern Dobruja for southern Bessarabia (13 July 1878)', '会议承认罗马尼亚独立，'
          '以北多布罗加换取南比萨拉比亚（1878年7月13日）'),
         ('E05758', RK, 'party', '', 'Romania entered the Second Balkan War against Bulgaria (July 1913)', '罗马尼亚参加对保加利亚之第二次巴尔干战争（1913年7月）'),
         ('E05760', RK, 'party', '', 'The peace of Bucharest gave Romania Southern Dobruja (10 August 1913)', '《布加勒斯特和约》使罗马尼亚取得南多布罗加（1913年8月10日）'),
         ('E04309', RK, 'party', '', 'Trianon confirmed Transylvania and the eastern Banat to Romania (4 June 1920)', '《特里亚农条约》确认特兰西瓦尼亚与巴纳特东部归罗马尼亚（1920年6月4日）'),
         ('E03928', RK, 'affected', '', 'The secret protocol assigned Bessarabia to the Soviet sphere', '秘密议定书将比萨拉比亚划入苏联势力范围'),
         ('E04190', RS_, 'party', '', 'Romania was a founding member of the Warsaw Pact (14 May 1955)', '罗马尼亚为华沙条约组织创始成员国（1955年5月14日）'),
         ('E03954', RS_, 'affected', '', 'Ceaușescu refused to take part and condemned the invasion (21 August 1968)', '齐奥塞斯库拒绝参与并谴责入侵（1968年8月21日）'),
         ('E03939', RO, 'party', '', 'Romania joined NATO (29 March 2004)', '罗马尼亚加入北约（2004年3月29日）')]
for eid, pid_, role, mk, nen, nzh in LINKS:
    if not any(r['event_id'] == eid and r['polity_id'] == pid_ for r in d.t['event_polities']):
        d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=W)

# ------------------------------------------------------------------ 8. flags (§7c, strict; notes/scripts/s282_flag_check.py)
for pid_, s, e, file_, en, zh, ev_, nen, nzh in [
        (RK, 1859, 1862, 'Flag of the United Principalities of Wallachia and Moldavia (1859 - 1862).svg', 'Flag of the United Principalities (1859–1862)', '联合公国旗'
         '（1859—1862年）', 'attested', 'The flag used under Cuza\'s double rule (Commons, public domain; WorldStatesmen: February 1859 – December 1861).', '库扎兼治时期所用之旗'
         '（维基共享，公有领域；WorldStatesmen：1859年2月—1861年12月）。'),
        (RK, 1862, 1866, 'Flag of the United Principalities of Romania (1862–1866).svg', 'Flag of the United Principalities of Romania', '罗马尼亚联合公国国旗', 'official',
         'The horizontal red, yellow and blue tricolour of the united government (Commons, public domain; enwiki "Flag of Romania").', '统一政府之红黄蓝横三色旗（维基共享，公有领域；'
         '英文维基“罗马尼亚国旗”）。'),
        (RK, 1866, 1947, 'Flag of Romania.svg', 'Flag of Romania', '罗马尼亚国旗', 'official',
         'The vertical blue, yellow and red tricolour of the constitution of 1866 (Article 124; Commons dates the design from 1867); the state flag bore the royal arms.',
         '1866年宪法所定之蓝黄红竖三色旗（第124条；维基共享定其图式自1867年）；国家旗另饰王室纹章。'),
        (RS_, 1948, 1952, 'Flag of Romania (1948-1952).svg', 'Flag of the Romanian People\'s Republic (1948–1952)', '罗马尼亚人民共和国国旗（1948—1952年）', 'official',
         'The tricolour with the arms of the People\'s Republic (decree of 8 January 1948, arms changed 28 March 1948; Commons). From 30 December 1947 to 8 January 1948 '
         'the plain tricolour flew (not entered).', '饰人民共和国国徽之三色旗（1948年1月8日法令，1948年3月28日改徽；维基共享）。1947年12月30日至1948年1月8日用无饰三色旗（不录）。'),
        (RS_, 1952, 1965, 'Flag of Romania (1952-1965).svg', 'Flag of the Romanian People\'s Republic (1952–1965)', '罗马尼亚人民共和国国旗（1952—1965年）', 'official',
         'The tricolour with the arms of the constitution of 1952, which added a red star (24 September 1952 – 21 August 1965; Commons).', '饰1952年宪法国徽（增红星）之三色旗'
         '（1952年9月24日—1965年8月21日；维基共享）。'),
        (RS_, 1965, 1989, 'Flag of Romania (1965-1989).svg', 'Flag of the Socialist Republic of Romania', '罗马尼亚社会主义共和国国旗', 'official',
         'The tricolour with the arms of the Socialist Republic (21 August 1965 – 22 December 1989; Commons). The revolutionaries cut the arms out (1989).', '饰社会主义共和国国徽之三色旗'
         '（1965年8月21日—1989年12月22日；维基共享）。革命者剪去国徽（1989年）。'),
        (RO, 1989, '', 'Flag of Romania.svg', 'Flag of Romania', '罗马尼亚国旗', 'official',
         'The plain vertical tricolour, restored by decree on 27 December 1989 and laid down in the constitution of 1991 (Commons).', '无饰竖三色旗，1989年12月27日以法令恢复，1991年宪法所定'
         '（维基共享）。')]:
    d.add_flag(pid_, start=s, end=e, start_precision=X, end_precision=X if e != '' else '', commons_file=file_, name_en=en, name_zh=zh, evidence=ev_,
               certainty=C, source=SR, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 9. administrations (W10)
AD = []
for kw in [
        dict(name_en='Central Powers\' occupation of Romania (1916–1918)', name_zh='同盟国占领罗马尼亚（1916—1918年）', type='military_occupation', start=1916, end=1918,
             admin_polity_ids=f'{GER};{AH};{BG};{OTT}', native_polity_id='', present_day_codes='ROU', certainty=C, source=SR,
             note_en='Wallachia and Dobruja under the Military Administration in Romania of Mackensen\'s army group (Bucharest from 6 December 1916; WorldStatesmen to 29 '
             'November 1918), Dobruja partly under Bulgaria; the kingdom (P01027) continued at Iași, so no native polity is set.',
             note_zh='瓦拉几亚与多布罗加由马肯森集团军之驻罗马尼亚军政府管理（1916年12月6日起据布加勒斯特；WorldStatesmen至1918年11月29日），多布罗加部分归保加利亚；王国（P01027）'
             '于雅西延续，故不设本土政体。'),
        dict(name_en='Allied (Soviet) occupation of Romania (1944–1947)', name_zh='盟国（苏联）占领罗马尼亚（1944—1947年）', type='military_occupation', start=1944, end=1947,
             admin_polity_ids=USSR, native_polity_id='', present_day_codes='ROU', certainty=C, source=SR,
             note_en='Soviet occupation from the armistice, with the Allied Control Commission under Soviet chairmen (WorldStatesmen: 31 August 1944 – 15 September 1947, '
             'when the peace treaty took effect); the kingdom (P01027) continued with its own government, so no native polity is set. Soviet troops stayed until 1958 '
             'under the treaty.', note_zh='停战后之苏联占领，盟国管制委员会由苏方主持（WorldStatesmen：1944年8月31日—1947年9月15日和约生效）；王国（P01027）自有政府延续，'
             '故不设本土政体。依和约苏军驻至1958年。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (RK, UP, 'part', 'Q958291', 'Snapshots 1859–1916 (128.5 to 155.6 thousand km²; the 1916 layer counts conquered Transylvanian land)', '快照1859—1916年（12.85万至15.56万'
         '平方公里；1916年图层计入攻占之特兰西瓦尼亚土地）'),
        (RK, 'Kingdom of Romania', 'part', 'Q203493', 'Snapshots 1919–1947 (302.8 to 194.4 thousand km²); the 1942–1943 layer (277.1) includes Transnistria (A0394)',
         '快照1919—1947年（30.28万至19.44万平方公里）；1942—1943年图层（27.71万）含德涅斯特河沿岸（A0394）'),
        (RS_, 'Socialist Republic of Romania', 'same', 'Q842794', 'Snapshots 1948–1989 (238.2 thousand km²)', '快照1948—1989年（23.82万平方公里）'),
        (RO, 'Romania', 'same', 'Q218', 'Snapshots 1990–2024 (238.2 thousand km²)', '快照1990—2024年（23.82万平方公里）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# Anchors compared: S279 Greece (the kingdom and the Hellenic Republic), S280 the Kingdom of Serbia and Yugoslavia, S281 socialist Yugoslavia.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
EU_T = g('B', 'Modern European infrastructure and services.', '现代欧洲之基础设施与服务。')
RT = {
  RK: [CC(g('D', 'An agrarian economy of serf-like peasants.', '以近乎农奴之农民为主之农业经济。'), g('D', 'A small new militia army.', '新建之小规模民兵。'), OC, NT,
          g('C', 'Union and new institutions under Cuza.', '库扎治下之统一与新制度。'), g('D', 'Peasants bound by labour dues.', '农民受劳役束缚。')),
       CC(g('D', 'Agrarian; the first land reform.', '农业经济；首次土地改革。'), g('D', 'A small army.', '小规模军队。'), OC, NT,
          g('C', 'Effective but personal rule by decree.', '有效然属个人之政令统治。'), g('C', 'Emancipation of the peasants (1864).', '解放农民（1864年）。')),
       CC(g('C', 'Grain exports and the first railways.', '谷物出口与首批铁路。'), g('C', 'Won independence at Plevna.', '于普列文赢得独立。'), OC, NT,
          g('C', 'A stable constitutional monarchy.', '稳定之君主立宪制。'), g('C', 'Ordinary for the region.', '本区域一般水平。')),
       CC(g('C', 'Oil and grain exports, Ploiești.', '石油与谷物出口，普洛耶什蒂。'), g('C', 'A Balkan army that won in 1913.', '1913年获胜之巴尔干军队。'),
          g('B', 'Eminescu, Caragiale and Enescu.', '爱明内斯库、卡拉迦列与埃内斯库。'), NT,
          g('C', 'Rotating oligarchic parties.', '寡头政党轮流执政。'), g('D', 'Rural misery; the revolt of 1907.', '农村贫困；1907年起义。')),
       CC(g('D', 'Two-thirds occupied and requisitioned.', '三分之二国土被占并遭征用。'), g('C', 'Defeated, then held Mărășești.', '先败，后守住马拉谢什蒂。'), OC, NT,
          g('C', 'Government in exile at Iași.', '雅西之流亡政府。'), g('D', 'Famine and typhus at Iași.', '雅西之饥荒与斑疹伤寒。')),
       CC(g('C', 'Land reform and oil wealth.', '土地改革与石油财富。'), g('C', 'A large army in the Little Entente.', '小协约国中之大规模军队。'),
          g('B', 'Brâncuși, Enescu and Eliade.', '布朗库西、埃内斯库与伊利亚德。'), NT,
          g('C', 'Parliamentary, but manipulated elections.', '议会制，然选举受操纵。'), g('C', 'Universal suffrage; poor peasants.', '普选；农民贫困。')),
       CC(g('C', 'Rearmament and German trade.', '重整军备与对德贸易。'), g('D', 'Gave up land without a fight.', '不战而失地。'), OC, NT,
          g('D', 'A royal dictatorship.', '王室独裁。'), g('D', 'Persecution and assassinations.', '迫害与暗杀。')),
       CC(g('D', 'War economy for Germany.', '为德国服务之战争经济。'), g('C', 'A large army destroyed at Stalingrad.', '于斯大林格勒覆没之大军。'), OC, NT,
          g('D', 'A military dictatorship.', '军事独裁。'), g('D', 'The Holocaust in Romania and Transnistria.', '罗马尼亚与德涅斯特河沿岸之大屠杀。')),
       CC(g('D', 'Reparations and Soviet requisitions.', '赔款与苏联征用。'), g('D', 'An army under Soviet command.', '受苏军指挥之军队。'), OC, NT,
          g('D', 'Soviet-imposed government; rigged election.', '苏联扶立之政府；选举舞弊。'), g('D', 'Famine of 1946–1947 and repression.', '1946—1947年饥荒与镇压。'))],
  RS_: [CC(g('C', 'Forced industrialisation and collectivisation.', '强制工业化与集体化。'), g('C', 'A Soviet-model army.', '苏式军队。'), OC, NT,
           g('C', 'A Stalinist one-party state.', '斯大林式一党国家。'), g('D', 'Mass imprisonment and forced labour.', '大规模监禁与强迫劳动。')),
        CC(g('B', 'Rapid industrial growth.', '快速工业增长。'), g('C', 'A large army outside Soviet command.', '不受苏军指挥之大规模军队。'), OC, NT,
           g('C', 'A stable one-party state.', '稳定之一党国家。'), g('C', 'Rising living standards.', '生活水平提高。')),
        CC(g('D', 'Debt repayment and rationing.', '偿还外债与配给。'), g('C', 'A large conscript army.', '大规模征兵军队。'), OC, NT,
           g('D', 'A personality cult and secret police.', '个人崇拜与秘密警察。'), g('D', 'Hunger, cold and the abortion ban.', '饥寒与堕胎禁令。'))],
  RO: [CC(g('D', 'Collapse of the planned economy.', '计划经济崩溃。'), g('C', 'A large conscript army.', '大规模征兵军队。'), OC, NT,
          g('D', 'Provisional rule and the Mineriads.', '临时统治与矿工进城。'), g('C', 'New freedoms amid unrest.', '动荡中之新自由。')),
       CC(g('C', 'Painful transition, growth after 2000.', '艰难转型，2000年后增长。'), g('C', 'A NATO member from 2004.', '2004年起为北约成员。'), OC, NT,
          g('C', 'A semi-presidential democracy with corruption.', '有腐败问题之半总统制民主。'), g('C', 'Emigration and poverty.', '外移与贫困。')),
       CC(g('B', 'EU convergence and fast growth.', '向欧盟趋同与快速增长。'), g('C', 'A NATO frontline member.', '北约前线成员。'), OC, EU_T,
          g('C', 'Democratic, with recurring crises.', '民主而危机频仍。'), g('C', 'Rising incomes, mass emigration.', '收入提高，大规模外移。'))]}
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

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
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
