"""S238 — S3-G09-B6: Central Europe from 1918 except Poland, and the G09 close. Re-phases the German Reich (P01073), the First
Czechoslovak Republic (P01074), the First Austrian Republic (P01082), the Kingdom of Hungary 1920–1946 (P01083), the Third
Czechoslovak Republic (P01110), the Second Hungarian Republic (P01114), communist Czechoslovakia (P01130), the Hungarian People's
Republic (P01135), the German Democratic Republic (P01136), the Second Austrian Republic (P01113), the Federal Republic of Germany
(P01137), the Third Hungarian Republic (P01294), the Czech and Slovak Federative Republic (P01297), the Czech Republic (P01336) and
Slovakia (P01338); checks every legacy ruler row against the enwiki lists and WorldStatesmen, adds the heads of government from the
formal offices (the Weimar chancellors, the communist prime ministers and chairmen of the councils of ministers) and the acting heads
of state of a month or more; tests Hungary 1918–1920 (D1) and records the Slovak Republic of 1939–1945 (S230); dated attributes,
per-phase measures, events, flags, administrations (W10, with the G09 close items Danzig and the Saar), crosswalk and ratings.
PROPOSED 2026-11-19 (S238). Report notes/sessions/2026-11-19-S238-G09-B6.md. Template: changes/S237_G09_B5.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Hungary 1918–1920 (S230 C108): 'a' recorded i3 (three regimes, each under a year: the Hungarian People's Republic
     16 November 1918 – 21 March 1919, the Soviet Republic 21 March – 1 August 1919, and the restored republic and Hungarian State
     to 1 March 1920, with Budapest under Romanian occupation August–November 1919) | 'b' one polity "Hungarian Republic"
     1918–1920 with a gap for the Soviet Republic (1919), the Soviet Republic recorded i3.

Run from the repo root:  python changes/S238_G09_B6.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S238')
DATE = '2026-11-19'
W = 'enwiki'
CE = 'reg.central_europe'
CLIO = 'cliopatria'
GR, CS1, AT1, HU1, CS3, HU2, CSS, HPR, GDR, AT2, FRG, HU3, CSF, CZ, SK = (
    'P01073', 'P01074', 'P01082', 'P01083', 'P01110', 'P01114', 'P01130', 'P01135', 'P01136', 'P01113', 'P01137', 'P01294', 'P01297',
    'P01336', 'P01338')
GE, AH, USA, UK, FR3, FR4, USSR, POL2, POL3, HU0 = ('P01035', 'P01028', 'P00895', 'P00859', 'P01033', 'P01115', 'P01087', 'P01075',
                                                  'P01125', 'P00367')
TAG = ('S3-G09-B6 (S238): ', 'S3-G09-B6（S238）：')

# ------------------------------------------------------------------ sources
WSD, WSA, WSH, WSC, WSS, AVA = ('worldstatesmen_germany', 'worldstatesmen_austria', 'worldstatesmen_hungary', 'worldstatesmen_czech',
                                'worldstatesmen_slovakia', 'avalon_1439ps')
for args in [
        (WSD, 'B. Cahoon, WorldStatesmen.org, "Germany" (read in the built-in browser, S238)', 'https://www.worldstatesmen.org/Germany.html', DATE,
         'Heads of state and government of the German Reich 1918–1945 (with the acting presidents of 1925 and the Flensburg government), of the GDR (presidents, chairmen of the Council of State, minister-presidents and chairmen of the Council of Ministers, SED leaders, with acting terms) and of the Federal Republic, with exact dates.'),
        (WSC, 'B. Cahoon, WorldStatesmen.org, "Czech Republic" (read in the built-in browser, S238)', 'https://www.worldstatesmen.org/Czech_Republic.html', DATE,
         'Presidents, prime ministers and party leaders of Czechoslovakia 1918–1992 and of the Czech Republic from 1993 with exact dates; Babiš\'s second government from 15 December 2025.'),
        (WSS, 'B. Cahoon, WorldStatesmen.org, "Slovakia" (read in the built-in browser, S238)', 'https://www.worldstatesmen.org/Slovakia.html', DATE,
         'Presidents and prime ministers of Slovakia from 1993 with the acting presidents (Mečiar 1993 and 1998, Dzurinda with Migaš 1998–1999); Tiso\'s Slovak State 1939–1945.'),
        (AVA, 'Treaty of Protection between the German Reich and the State of Slovakia, 23 March 1939 (Nazi Conspiracy and Aggression vol. IV, document 1439-PS; Avalon Project, Yale Law School)', 'https://avalon.law.yale.edu/imt/1439-ps.asp', DATE,
         'Art. 2: a German military zone under German military sovereignty; art. 3: Slovakia organises its army in close agreement with the German armed forces; art. 4: Slovakia conducts its foreign affairs in close agreement with the German government.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
def _de(x, yr=True):
    y, m, dd = x.split('-')
    return f'{int(dd)} {MONTHS[int(m) - 1]}' + (f' {y}' if yr else '')
def _dz(x, yr=True):
    y, m, dd = x.split('-')
    return (f'{y}年' if yr else '') + f'{int(m)}月{int(dd)}日'
def dn(a, b):
    """Bilingual date range from ISO dates ('' = to the present)."""
    if not b:
        return f'from {_de(a)}', f'{_dz(a)}起'
    if a == b:
        return _de(a), _dz(a)
    if a[:4] == b[:4]:
        return f'{_de(a, False)} – {_de(b)}', f'{_dz(a)}—{_dz(b, False)}'
    return f'{_de(a)} – {_de(b)}', f'{_dz(a)}—{_dz(b)}'

# ------------------------------------------------------------------ 0. vocabulary (titles)
for tid, en, zh, nen, nzh in [
        ('title.leading_minister', 'Leading Minister', '首席部长',
         'Leitender Minister: head of the Flensburg government of the German Reich under President Dönitz (2–23 May 1945)', '德国弗伦斯堡政府首脑（Leitender Minister），在邓尼茨总统之下（1945年5月2—23日）'),
        ('title.reich_minister_president', 'Reich Minister-President', '帝国总理（部长总理）',
         'Reichsministerpräsident: head of the Reich government before the Weimar constitution took effect (13 February – 14 August 1919)', '魏玛宪法生效前德国政府首脑之称（1919年2月13日—8月14日）'),
        ('title.state_chancellor', 'State Chancellor', '国务总理',
         'Staatskanzler: head of the government of German-Austria and of the Republic of Austria until the federal constitution (30 October 1918 – 10 November 1920)', '德意志奥地利及联邦宪法前奥地利共和国之政府首脑（1918年10月30日—1920年11月10日）'),
        ('title.first_secretary_of_mszmp', 'First Secretary of MSZMP', '匈牙利社会主义工人党第一书记', '', ''),
        ('title.general_secretary_of_mszmp', 'General Secretary of MSZMP', '匈牙利社会主义工人党总书记', '', ''),
        ('title.president_of_mszmp', 'President of MSZMP', '匈牙利社会主义工人党主席',
         'Chairman of the presidium of the Hungarian Socialist Workers\' Party (June–October 1989)', '匈牙利社会主义工人党主席团主席（1989年6—10月）'),
        ('title.first_secretary_of_mdp', 'First Secretary of MDP', '匈牙利劳动人民党第一书记', '', '')]:
    d.add_term('titles', id=tid, en=en, zh=zh, gender='n', source=W, note_en=nen, note_zh=nzh)
CH, PM, PRES, CCM, CSC, HOS, MP = ('title.chancellor', 'title.prime_minister', 'title.president', 'title.chairman_of_the_council_of_ministers',
                                   'title.chairman_of_the_state_council', 'title.head_of_state', 'title.minister_president')

# ------------------------------------------------------------------ 1. polity fields and spans (QIDs and titles from the English Wikipedia API, 2026-11-19)
for pid, art, qid in [(GR, 'Weimar Republic', 'Q41304'), (CS1, 'First Czechoslovak Republic', 'Q140359'), (AT1, 'First Austrian Republic', 'Q518101'),
                      (HU1, 'Kingdom of Hungary (1920–1946)', 'Q600018'), (CS3, 'Third Czechoslovak Republic', 'Q2454585'),
                      (HU2, 'Second Hungarian Republic', 'Q940741'), (CSS, 'Czechoslovak Socialist Republic', 'Q853348'),
                      (HPR, 'Hungarian People\'s Republic', 'Q16410'), (GDR, 'East Germany', 'Q16957'), (AT2, 'Austria', 'Q40'),
                      (FRG, 'Germany', 'Q183'), (HU3, 'Hungary', 'Q28'), (CSF, 'Czech and Slovak Federative Republic', 'Q1998866'),
                      (CZ, 'Czech Republic', 'Q213'), (SK, 'Slovakia', 'Q214')]:
    d.set_polity(pid, source=W, enwiki=art, wikidata=qid)
SRC_SP = {GR: W + ';' + WSD, CS1: W + ';' + WSC, AT1: W + ';' + WSA, HU1: W + ';' + WSH, CS3: W + ';' + WSC, HU2: W + ';' + WSH, CSS: W + ';' + WSC,
          HPR: W + ';' + WSH, GDR: W + ';' + WSD, AT2: W + ';' + WSA, FRG: W + ';' + WSD, HU3: W + ';' + WSH, CSF: W + ';' + WSC, CZ: W + ';' + WSC,
          SK: W + ';' + WSS}
ALL = [GR, CS1, AT1, HU1, CS3, HU2, CSS, HPR, GDR, AT2, FRG, HU3, CSF, CZ, SK]
for pid in ALL:
    d.set_span(pid, 1, certainty='probable', source=SRC_SP[pid], start_precision='exact', end_precision='exact' if d.spans(pid)[0]['end'] else '')
d.set_span(HU1, 1, source=SRC_SP[HU1], note_en=(
    'Kingdom of Hungary restored by Act I of 1920 (1 March 1920), with Miklós Horthy as regent and the throne left vacant (the Habsburgs were '
    'dethroned in 1921). A new polity, not P00367 (ended 1849): §3.3 fails (no returning house; 71 years). The regimes of 1918–1920 (the '
    'Hungarian People\'s Republic, the Soviet Republic and the restored republic) each lasted under a year and are recorded (S238 D1 a). German '
    'occupation from 19 March 1944; after Horthy was deposed (16 October 1944) Szálasi\'s Arrow Cross government, installed by Germany, held a '
    'shrinking western part, while the Provisional National Government (Debrecen, 22 December 1944) continued the kingdom\'s institutions under '
    'Soviet occupation; no gap of a year. Ends 1946: republic proclaimed by Act I of 1946 (1 February 1946, R1).'), note_zh=(
    '1920年第1号法律（1920年3月1日）恢复匈牙利王国，霍尔蒂·米克洛什任摄政，王位虚悬（哈布斯堡家族于1921年被废黜）。为新政权，非P00367（止于1849年）：不合§3.3（无回归之王室；相隔71年）。'
    '1918—1920年诸政权（匈牙利人民共和国、苏维埃共和国与恢复之共和国）各存续不足一年，予以记录（S238 D1 a）。1944年3月19日起德国占领；霍尔蒂被废（1944年10月16日）后，德国扶植之萨拉希箭十字党政府控制日益缩小之西部，'
    '而临时国民政府（德布勒森，1944年12月22日）在苏联占领下延续王国体制；无一年之中断。止于1946年：1946年第1号法律宣布共和（1946年2月1日，R1）。'))
d.set_span(SK, 1, source=SRC_SP[SK] + ';' + AVA, note_en=(
    'Slovak Republic, independent from 1 January 1993 (constitution of 1 September 1992), one of the two successor states of Czechoslovakia. The '
    'Slovak Republic of 1939–1945 fails I2 T1 under the Treaty of Protection with Germany (23 March 1939) and is recorded (S230, S238).'), note_zh=(
    '斯洛伐克共和国，1993年1月1日独立（1992年9月1日宪法），为捷克斯洛伐克两个继承国之一。1939—1945年之斯洛伐克共和国依与德国之《保护条约》（1939年3月23日）不合I2 T1，予以记录（S230、S238）。'))
for pid, typ, en, zh, s, e, nen, nzh in [
        (GDR, 'historiographic', 'East Germany', '东德', '', '', '', ''),
        (FRG, 'historiographic', 'West Germany', '西德', '1955', '1990', 'Before the accession of the GDR (3 October 1990)', '民主德国加入（1990年10月3日）之前'),
        (CS1, 'official', 'Czechoslovak Republic', '捷克斯洛伐克共和国', '1920', '1938', 'Constitution of 29 February 1920 (Republika Československá before it)', '1920年2月29日宪法（此前称Republika Československá）')]:
    if not any(n['polity_id'] == pid and n['name_en'] == en and n['name_type'] == typ for n in d.t['polity_names']):
        d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. re-phasing (§1a; Ph7 names without evaluative words)
rp(GR, [P(1918, 1933, 'Weimar Republic', '魏玛共和国',
          'From the November Revolution (1918) and the Weimar constitution (1919): parliamentary government, the inflation of 1923, Locarno and the League, the Depression and the presidential cabinets from 1930, until Hitler\'s appointment (1933).',
          '自十一月革命（1918年）与魏玛宪法（1919年）起：议会政府、1923年通货膨胀、洛迦诺与国际联盟、大萧条及1930年起之总统内阁，至希特勒受任总理（1933年）止。'),
        P(1933, 1939, 'Nazi Germany before the war', '战前之纳粹德国',
          'Short phase: the established period of the Nazi dictatorship in peacetime (Ph5), from Hitler\'s appointment (30 January 1933) and the Enabling Act: one-party rule, rearmament, the annexation of Austria and the Sudetenland (1938), until the invasion of Poland (1939).',
          '短阶段：纳粹和平时期专政之公认时期（Ph5），自希特勒受任总理（1933年1月30日）与《授权法》起：一党统治、重整军备、吞并奥地利与苏台德（1938年），至入侵波兰（1939年）止。'),
        P(1939, 1945, 'Second World War', '第二次世界大战',
          'Short phase: the war years (Ph5), from the invasion of Poland (1 September 1939): conquest and occupation of most of Europe, the Holocaust, defeat and unconditional surrender (8 May 1945).',
          '短阶段：战争年代（Ph5），自入侵波兰（1939年9月1日）起：征服并占领欧洲大部、大屠杀，至战败与无条件投降（1945年5月8日）止。')], SRC_SP[GR])
rp(CS1, [P(1918, 1938, 'First Czechoslovak Republic', '捷克斯洛伐克第一共和国',
           'From the declaration of independence (28 October 1918) and the constitution of 1920: a parliamentary democracy under Masaryk and Beneš with coalition governments of the Pětka, until the Munich Agreement (1938).',
           '自独立宣言（1918年10月28日）与1920年宪法起：马萨里克与贝奈斯之下之议会民主制，“五党联盟”联合政府，至慕尼黑协定（1938年）止。'),
         P(1938, 1939, 'Second Czechoslovak Republic', '捷克斯洛伐克第二共和国',
           'From the Munich Agreement (30 September 1938): the loss of the Sudetenland and border districts, Slovak and Ruthenian autonomy and a narrowed party system, until the German occupation (15 March 1939).',
           '自慕尼黑协定（1938年9月30日）起：丧失苏台德与边境诸县，斯洛伐克与鲁塞尼亚自治，政党体制收窄，至德国占领（1939年3月15日）止。')], SRC_SP[CS1])
rp(AT1, [P(1918, 1933, 'First Republic', '第一共和国',
           'From the Republic of German-Austria (1918), the Treaty of Saint-Germain (1919) and the federal constitution (1920): coalition and Christian Social governments, the crisis of 1927 and the constitutional reform of 1929, until Dollfuss suspended parliament (March 1933).',
           '自德意志奥地利共和国（1918年）、圣日耳曼条约（1919年）与联邦宪法（1920年）起：联合与基督教社会党政府、1927年危机与1929年修宪，至陶尔斐斯中止议会（1933年3月）止。'),
         P(1933, 1938, 'Federal State of Austria', '奥地利联邦国',
           'From Dollfuss\'s rule without parliament (4 March 1933): the civil war of February 1934, the corporatist constitution of 1 May 1934 and Schuschnigg\'s government, until the Anschluss (13 March 1938).',
           '自陶尔斐斯无议会统治（1933年3月4日）起：1934年2月内战、1934年5月1日职团宪法与许士尼格政府，至德奥合并（1938年3月13日）止。')], SRC_SP[AT1])
rp(HU1, [P(1920, 1938, 'Horthy\'s regency to the Vienna Award', '霍尔蒂摄政至维也纳仲裁',
           'From the restoration of the kingdom (1 March 1920) and the Treaty of Trianon: the Bethlen consolidation, the Depression and Gömbös\'s government, until the First Vienna Award (2 November 1938).',
           '自恢复王国（1920年3月1日）与特里亚农条约起：贝特伦之稳定、大萧条与贡博什政府，至第一次维也纳仲裁（1938年11月2日）止。'),
         P(1938, 1944, 'Territorial revision and war', '领土修正与战争',
           'Short phase: from the First Vienna Award (1938), which with the gains of 1939–1941 almost doubled the territory (Ph3): the anti-Jewish laws and the war against Yugoslavia and the Soviet Union, until the German occupation (19 March 1944).',
           '短阶段：自第一次维也纳仲裁（1938年）起，连同1939—1941年所得，领土几近倍增（Ph3）：反犹法律与对南斯拉夫、苏联之战争，至德国占领（1944年3月19日）止。'),
         P(1944, 1946, 'German and Soviet occupation', '德国与苏联占领',
           'Short phase: from the German occupation (19 March 1944), which suspended normal government (Ph3): the deportation of the Jews, the Arrow Cross coup (October 1944), the Soviet conquest and the Provisional National Government, until the republic (1 February 1946).',
           '短阶段：自德国占领（1944年3月19日）起，常态政府中止（Ph3）：驱逐犹太人、箭十字党政变（1944年10月）、苏联攻占与临时国民政府，至共和（1946年2月1日）止。')], SRC_SP[HU1])
rp(CS3, [P(1945, 1948, 'Third Czechoslovak Republic', '捷克斯洛伐克第三共和国',
           'From the Košice programme and the liberation (1945): the National Front government, the expulsion of the Germans, nationalisation and the elections of 1946, until the communist coup (25 February 1948).',
           '自科希策纲领与解放（1945年）起：民族阵线政府、驱逐德意志人、国有化与1946年选举，至共产党政变（1948年2月25日）止。')], SRC_SP[CS3])
rp(HU2, [P(1946, 1949, 'Second Hungarian Republic', '匈牙利第二共和国',
           'From the republic (1 February 1946): coalition governments under Smallholder prime ministers, the communists\' "salami tactics" and the forced union of the workers\' parties (1948), until the constitution of 20 August 1949.',
           '自共和（1946年2月1日）起：小农党总理领导之联合政府、共产党之“香肠战术”与工人政党之强制合并（1948年），至1949年8月20日宪法止。')], SRC_SP[HU2])
rp(CSS, [P(1948, 1960, 'Stalinist Czechoslovakia', '斯大林主义时期之捷克斯洛伐克',
           'From the communist coup (25 February 1948) and the Ninth-of-May Constitution: collectivisation, the show trials (Slánský, 1952) and the first five-year plans, until the constitution of 1960.',
           '自共产党政变（1948年2月25日）与“五九宪法”起：集体化、公审（斯兰斯基，1952年）与最初诸五年计划，至1960年宪法止。'),
         P(1960, 1968, 'Czechoslovak Socialist Republic to the Prague Spring', '捷克斯洛伐克社会主义共和国至布拉格之春',
           'Short phase: from the constitution of 11 July 1960, which renamed the state and wrote the party\'s leading role into Article 4: the economic slowdown, the reform debates and Novotný\'s fall (January 1968).',
           '短阶段：自1960年7月11日宪法起，改国名并将党之领导地位写入第4条：经济放缓、改革辩论与诺沃特尼下台（1968年1月）。'),
         P(1968, 1969, 'Prague Spring and invasion', '布拉格之春与入侵',
           'Short phase: the established period of Dubček\'s reforms from January 1968, the Warsaw Pact invasion (21 August 1968) and the federation (1 January 1969), until Husák replaced Dubček (17 April 1969).',
           '短阶段：杜布切克改革之公认时期，自1968年1月起，经华约入侵（1968年8月21日）与联邦化（1969年1月1日），至胡萨克取代杜布切克（1969年4月17日）止。'),
         P(1969, 1989, 'Normalisation', '正常化',
           'From Husák\'s accession as party leader (17 April 1969): the purges, Soviet troops stationed by treaty, Charter 77 and the stagnation of the 1980s, until the Velvet Revolution (November 1989).',
           '自胡萨克出任党首（1969年4月17日）起：清洗、依条约驻扎苏军、七七宪章与1980年代之停滞，至天鹅绒革命（1989年11月）止。')], SRC_SP[CSS])
rp(HPR, [P(1949, 1956, 'Rákosi era', '拉科西时代',
           'Short phase: the established period from the constitution of 20 August 1949: Rákosi\'s Stalinist dictatorship, collectivisation and the show trials (Rajk, 1949), Nagy\'s "New Course" (1953–1955), until the revolution of October 1956.',
           '短阶段：自1949年8月20日宪法起之公认时期：拉科西之斯大林式专政、集体化与公审（拉伊克，1949年），纳吉之“新方针”（1953—1955年），至1956年10月革命止。'),
         P(1956, 1989, 'Kádár era', '卡达尔时代',
           'From the Soviet suppression of the revolution and Kádár\'s government (4 November 1956): reprisals, then the New Economic Mechanism (1968) and "goulash communism", until the end of the party\'s leading role (23 October 1989).',
           '自苏联镇压革命与卡达尔政府（1956年11月4日）起：报复，继以新经济机制（1968年）与“土豆烧牛肉共产主义”，至党之领导地位终结（1989年10月23日）止。')], SRC_SP[HPR])
rp(GDR, [P(1954, 1961, 'Ulbricht era to the Berlin Wall', '乌布利希时代至柏林墙',
           'Short phase: from the Soviet declaration of sovereignty (25 March 1954): the Warsaw Pact and the National People\'s Army (1956), collectivisation and mass flight to the West, until the Berlin Wall (13 August 1961).',
           '短阶段：自苏联宣布其主权（1954年3月25日）起：华约与国家人民军（1956年）、集体化与大批逃往西方，至柏林墙（1961年8月13日）止。'),
         P(1961, 1971, 'Ulbricht era after the Berlin Wall', '柏林墙后之乌布利希时代',
           'From the Berlin Wall (1961): the New Economic System (1963), the constitution of 1968 with the SED\'s leading role, until Ulbricht\'s replacement by Honecker (3 May 1971).',
           '自柏林墙（1961年）起：新经济体制（1963年）、写入统一社会党领导地位之1968年宪法，至昂纳克取代乌布利希（1971年5月3日）止。'),
         P(1971, 1989, 'Honecker era', '昂纳克时代',
           'From Honecker\'s accession (3 May 1971): the Basic Treaty with the Federal Republic (1972), UN membership (1973), consumer socialism and growing debt, until the Peaceful Revolution and the deletion of the leading role (1 December 1989).',
           '自昂纳克上台（1971年5月3日）起：与联邦德国之《基础条约》（1972年）、加入联合国（1973年）、消费社会主义与债务增长，至和平革命与删除领导地位（1989年12月1日）止。'),
         P(1989, 1990, 'Peaceful Revolution and unification', '和平革命与统一',
           'Short phase: the final phase (v1.20, Ph2 e), from the deletion of the SED\'s leading role (1 December 1989): the Round Table, the free election of 18 March 1990, monetary union (1 July) and accession to the Federal Republic (3 October 1990).',
           '短阶段：末阶段（v1.20，Ph2 e），自删除统一社会党领导地位（1989年12月1日）起：圆桌会议、1990年3月18日自由选举、货币联盟（7月1日），至加入联邦德国（1990年10月3日）止。')], SRC_SP[GDR])
rp(AT2, [P(1955, 1970, 'Grand coalition and the Klaus government', '大联合政府与克劳斯政府',
           'From the State Treaty (1955) and the declaration of permanent neutrality: the ÖVP–SPÖ grand coalition with the Proporz, then Klaus\'s single-party ÖVP government (1966–1970).',
           '自国家条约（1955年）与永久中立宣言起：人民党与社民党之大联合政府及比例分配制，继以克劳斯之人民党一党政府（1966—1970年）。'),
         P(1970, 1995, 'Kreisky era and its successors', '克莱斯基时代及其后',
           'From Kreisky\'s SPÖ government (21 April 1970): social and legal reforms, active neutrality, the Waldheim affair (1986) and the grand coalition from 1987, until accession to the European Union (1995).',
           '自克莱斯基之社民党政府（1970年4月21日）起：社会与法律改革、积极中立、瓦尔德海姆事件（1986年）与1987年起之大联合政府，至加入欧洲联盟（1995年）止。'),
         P(1995, '', 'Austria in the European Union', '欧洲联盟中之奥地利',
           'From accession to the European Union (1 January 1995): the euro (1999), the ÖVP–FPÖ governments (2000, 2017) and later coalitions, to the present.',
           '自加入欧洲联盟（1995年1月1日）起：欧元（1999年）、人民党—自由党政府（2000年、2017年）及其后诸联合政府，至今。')], SRC_SP[AT2])
rp(FRG, [P(1955, 1969, 'Adenauer era and the grand coalition', '阿登纳时代与大联合政府',
           'From the Paris Agreements (5 May 1955): NATO membership and the Bundeswehr, the Treaties of Rome (1957), the economic miracle, Erhard and the grand coalition (1966), until the social-liberal government (1969).',
           '自巴黎协定（1955年5月5日）起：加入北约与组建联邦国防军、罗马条约（1957年）、经济奇迹、艾哈德与大联合政府（1966年），至社会—自由联合政府（1969年）止。'),
         P(1969, 1990, 'From Ostpolitik to reunification', '自新东方政策至统一',
           'From Brandt\'s social-liberal government (21 October 1969): Ostpolitik and the Basic Treaty (1972), terrorism and the oil crises, Kohl\'s governments from 1982, until reunification (3 October 1990).',
           '自勃兰特之社会—自由联合政府（1969年10月21日）起：新东方政策与《基础条约》（1972年）、恐怖主义与石油危机、1982年起之科尔政府，至统一（1990年10月3日）止。'),
         P(1990, '', 'Reunified Germany', '统一后之德国',
           'From the accession of the GDR (3 October 1990), which added about a third of the territory and a fifth of the people (Ph3): the Maastricht Treaty, the euro, the Schröder, Merkel, Scholz and Merz governments, to the present.',
           '自民主德国加入（1990年10月3日）起，领土增约三分之一、人口增约五分之一（Ph3）：马斯特里赫特条约、欧元，施罗德、默克尔、朔尔茨与默茨诸政府，至今。')], SRC_SP[FRG])
rp(HU3, [P(1989, 2012, 'Republic of Hungary', '匈牙利共和国',
           'From the proclamation of the republic under the amended constitution (23 October 1989): the free elections of 1990, NATO (1999) and EU (2004) membership and alternating governments, until the Fundamental Law (2012).',
           '自依修订宪法宣布共和（1989年10月23日）起：1990年自由选举、加入北约（1999年）与欧盟（2004年），政府轮替，至《基本法》（2012年）止。'),
         P(2012, '', 'Fundamental Law', '《基本法》时期',
           'From the Fundamental Law (in force 1 January 2012), which renamed the state Hungary: Orbán\'s governments to 2026, then Péter Magyar\'s government (from May 2026), to the present.',
           '自《基本法》（2012年1月1日生效）起，国名改为匈牙利：欧尔班诸政府至2026年，继以马扎尔·彼得政府（2026年5月起），至今。')], SRC_SP[HU3])
rp(CSF, [P(1989, 1992, 'Czech and Slovak Federative Republic', '捷克和斯洛伐克联邦共和国',
           'From the repeal of the party\'s leading role (29 November 1989): Havel\'s presidency, the free elections of 1990, economic reform and the negotiations between the republics, until the dissolution (31 December 1992).',
           '自废除党之领导地位（1989年11月29日）起：哈维尔任总统、1990年自由选举、经济改革与两共和国间谈判，至解体（1992年12月31日）止。')], SRC_SP[CSF])
rp(CZ, [P(1993, 2004, 'Czech Republic before EU accession', '加入欧盟前之捷克共和国',
          'From independence (1 January 1993): Klaus\'s governments and voucher privatisation, the crisis of 1997, the Social Democratic governments and NATO membership (1999), until accession to the European Union (2004).',
          '自独立（1993年1月1日）起：克劳斯诸政府与凭证私有化、1997年危机、社会民主党诸政府与加入北约（1999年），至加入欧洲联盟（2004年）止。'),
        P(2004, '', 'Czech Republic in the European Union', '欧洲联盟中之捷克共和国',
          'From accession to the European Union (1 May 2004): Schengen (2007), the first direct presidential election (2013) and alternating governments, to the present.',
          '自加入欧洲联盟（2004年5月1日）起：申根区（2007年）、首次总统直选（2013年）与政府轮替，至今。')], SRC_SP[CZ])
rp(SK, [P(1993, 2004, 'Slovakia before EU accession', '加入欧盟前之斯洛伐克',
          'From independence (1 January 1993): Mečiar\'s governments and the conflict with President Kováč, Dzurinda\'s reform governments from 1998 and the first direct presidential election (1999), until accession to NATO and the European Union (2004).',
          '自独立（1993年1月1日）起：梅恰尔诸政府与同科瓦奇总统之冲突、1998年起祖林达之改革政府与首次总统直选（1999年），至加入北约与欧洲联盟（2004年）止。'),
        P(2004, '', 'Slovakia in the European Union', '欧洲联盟中之斯洛伐克',
          'From accession to the European Union (1 May 2004): the euro (2009) and the Fico, Radičová, Matovič, Heger and Ódor governments, to the present.',
          '自加入欧洲联盟（2004年5月1日）起：欧元（2009年），菲佐、拉迪乔娃、马托维奇、黑格尔与奥多尔诸政府，至今。')], SRC_SP[SK])

# ------------------------------------------------------------------ 3. RULERS (every legacy row checked against the enwiki lists and WorldStatesmen)
USED = set()
LEG_RIDS = {r['ruler_id'] for pid in ALL for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, a, b, title, role, xe='', xz='', *, act=False, lst, src, clip=False, cert='probable', alt=None):
    de, dz = dn(a, b)
    if rid:
        en = en or row(rid)['name_en']; zh = zh or row(rid)['name_zh']
    s = int(a[:4]); e = b[:4] if b else ''
    if clip:
        sp0 = int(d.spans(pid)[0]['start'])
        if s < sp0:
            xe, xz = (f'counted from the polity\'s start ({sp0})' + (f'; {xe}' if xe else ''),
                      f'自本政权起始（{sp0}年）起算' + (f'；{xz}' if xz else ''))
            s = sp0
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision='exact',
             end_precision='exact' if b else '', is_acting='true' if act else 'false', alt_name_en=alt[0] if alt else '', alt_name_zh=alt[1] if alt else '',
             note_en=f'{lst[0]}: {de}' + (f'; {xe}' if xe else ''), note_zh=f'{lst[1]}：{dz}' + (f'；{xz}' if xz else ''))
    if rid:
        assert rid not in USED and rid in LEG_RIDS and row(rid)['polity_id'] == pid, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
HS, HG, PL, RG = 'head_of_state', 'head_of_government', 'party_leader', 'regent'
def RUN(pid, rows, lst, src):
    for x in rows:
        rid, en, zh, a, b, ti, ro, *rest = x
        xe, xz = (rest[0], rest[1]) if len(rest) >= 2 and isinstance(rest[0], str) else ('', '')
        kw = next((y for y in rest if isinstance(y, dict)), {})
        R(pid, rid, en, zh, a, b, ti, ro, xe, xz, lst=lst, src=src, **kw)
A_ = {'act': True}
C_ = {'clip': True}

# German Reich
RUN(GR, [
    ('R019862', None, None, '1918-11-10', '1919-02-11', 'title.chairman_of_the_council_of_peoples_deputies', HS, 'chancellor 9–10 November 1918; co-chairman with Haase to 29 December 1918', '1918年11月9—10日任总理；至1918年12月29日与哈泽共同主席'),
    ('R019863', None, None, '1919-02-11', '1925-02-28', PRES, HS, 'elected by the National Assembly; died in office', '国民议会选出；卒于任上'),
    ('R019864', None, None, '1925-03-12', '1925-05-12', PRES, HS, 'acting, as president of the Supreme Court; Luther\'s two weeks before him left out (under a month)', '以最高法院院长代理；其前路德之两周代理不列（不足一月）', A_),
    ('R019865', None, None, '1925-05-12', '1934-08-02', PRES, HS, 'died in office', '卒于任上'),
    ('R020438', None, None, '1934-08-02', '1945-04-30', 'title.fuhrer', HS, 'Führer und Reichskanzler after the presidency was merged with the chancellorship; suicide 30 April 1945', '总统职与总理职合并后称元首兼帝国总理；1945年4月30日自杀'),
    ('', 'Karl Dönitz', '卡尔·邓尼茨', '1945-04-30', '1945-05-23', PRES, HS, 'named in Hitler\'s testament; his Flensburg government was arrested on 23 May', '希特勒遗嘱所指定；其弗伦斯堡政府于5月23日被捕'),
    ('', 'Philipp Scheidemann', '菲利普·沙伊德曼', '1919-02-13', '1919-06-20', 'title.reich_minister_president', HG, 'resigned rather than sign the Treaty of Versailles', '拒签凡尔赛条约而辞职'),
    ('', 'Gustav Bauer', '古斯塔夫·鲍尔', '1919-06-21', '1920-03-26', CH, HG, 'Reich Minister-President until the constitution took effect (14 August 1919); resigned after the Kapp Putsch', '宪法生效（1919年8月14日）前称帝国部长总理；卡普政变后辞职'),
    ('', 'Hermann Müller', '赫尔曼·穆勒', '1920-03-27', '1920-06-21', CH, HG, 'first term', '第一任'),
    ('', 'Constantin Fehrenbach', '康斯坦丁·费伦巴赫', '1920-06-25', '1921-05-10', CH, HG),
    ('', 'Joseph Wirth', '约瑟夫·维尔特', '1921-05-10', '1922-11-22', CH, HG),
    ('', 'Wilhelm Cuno', '威廉·古诺', '1922-11-22', '1923-08-12', CH, HG),
    ('', 'Gustav Stresemann', '古斯塔夫·施特雷泽曼', '1923-08-13', '1923-11-30', CH, HG),
    ('', 'Wilhelm Marx', '威廉·马克思', '1923-11-30', '1925-01-15', CH, HG, 'first term', '第一任'),
    ('', 'Hans Luther', '汉斯·路德', '1925-01-15', '1926-05-12', CH, HG, 'Gessler\'s five days as acting chancellor after him left out', '其后格斯勒代理五日不列'),
    ('', 'Wilhelm Marx', '威廉·马克思', '1926-05-17', '1928-06-28', CH, HG, 'second term', '第二任'),
    ('', 'Hermann Müller', '赫尔曼·穆勒', '1928-06-28', '1930-03-27', CH, HG, 'second term', '第二任'),
    ('', 'Heinrich Brüning', '海因里希·布吕宁', '1930-03-30', '1932-06-01', CH, HG, 'the first presidential cabinet, governing by emergency decree', '首届总统内阁，以紧急命令施政'),
    ('', 'Franz von Papen', '弗朗茨·冯·帕彭', '1932-06-01', '1932-12-03', CH, HG),
    ('', 'Kurt von Schleicher', '库尔特·冯·施莱谢尔', '1932-12-03', '1933-01-28', CH, HG, 'resigned 28 January, in office until 30 January 1933', '1月28日辞职，留任至1933年1月30日'),
    ('R020436', None, None, '1933-01-30', '1934-08-02', CH, HG, 'from 2 August 1934 the head-of-state row (Führer und Reichskanzler) covers him', '1934年8月2日起由元首兼帝国总理之国家元首行涵盖'),
    ('', 'Joseph Goebbels', '约瑟夫·戈培尔', '1945-04-30', '1945-05-01', CH, HG, 'named in Hitler\'s testament; suicide 1 May 1945', '希特勒遗嘱所指定；1945年5月1日自杀'),
    ('', 'Lutz Graf Schwerin von Krosigk', '卢茨·格拉夫·什未林·冯·克罗西克', '1945-05-02', '1945-05-23', 'title.leading_minister', HG, 'head of the Flensburg government; arrested with it on 23 May', '弗伦斯堡政府首脑；5月23日与之同被逮捕')],
    ('enwiki "List of chancellors of Germany", "President of Germany (1919–1945)"', '英文维基“德国总理列表”“德国总统（1919—1945年）”'), W + ';' + WSD)

# First Czechoslovak Republic
RUN(CS1, [
    ('R019867', None, None, '1918-11-14', '1935-12-14', PRES, HS, 'elected by the Revolutionary National Assembly; resigned', '革命国民议会选出；辞职'),
    ('R019876', None, None, '1935-12-18', '1938-10-05', PRES, HS, 'resigned after Munich', '慕尼黑协定后辞职'),
    ('', 'Jan Syrový', '扬·瑟洛维', '1938-10-05', '1938-11-30', PRES, HS, 'acting, as prime minister, after Beneš resigned', '贝奈斯辞职后以总理代理', A_),
    ('R024014', None, None, '1938-11-30', '1939-03-15', PRES, HS, 'signed the protectorate agreement in Berlin; afterwards State President of the Protectorate (not a ruler of a polity)', '于柏林签署保护国协定；其后为保护国国务总统（非政权统治者）'),
    ('R019866', None, None, '1918-11-14', '1919-07-08', PM, HG, 'chairman of the National Committee from 28 October 1918', '1918年10月28日起任民族委员会主席'),
    ('R019868', None, None, '1919-07-08', '1920-09-15', PM, HG),
    ('R019869', None, None, '1920-09-15', '1921-09-26', PM, HG, 'first term, a caretaker government of officials', '第一任，官员看守政府'),
    ('R019870', None, None, '1921-09-26', '1922-10-07', PM, HG),
    ('R019871', None, None, '1922-10-07', '1926-03-18', PM, HG, 'first term', '第一任'),
    ('R019872', None, None, '1926-03-18', '1926-10-12', PM, HG, 'second term', '第二任'),
    ('R019873', None, None, '1926-10-12', '1929-02-01', PM, HG, 'second term', '第二任'),
    ('R019874', None, None, '1929-02-01', '1932-10-24', PM, HG),
    ('R019875', None, None, '1932-10-24', '1935-11-05', PM, HG),
    ('R019877', None, None, '1935-11-05', '1938-09-22', PM, HG),
    ('R024013', None, None, '1938-09-22', '1938-12-01', PM, HG, 'also acting president 5 October – 30 November 1938 (head-of-state row)', '1938年10月5日—11月30日兼代理总统（见国家元首行）'),
    ('R024015', None, None, '1938-12-01', '1939-03-15', PM, HG)],
    ('enwiki "List of presidents of Czechoslovakia", "List of prime ministers of Czechoslovakia"', '英文维基“捷克斯洛伐克总统列表”“捷克斯洛伐克总理列表”'), W + ';' + WSC)

# First Austrian Republic
RUN(AT1, [
    ('R024012', None, None, '1919-03-05', '1920-12-09', 'title.president_of_parliament', HS, 'President of the Constituent National Assembly, acting as head of state; before him the three presidents of the State Council (30 October 1918 – 5 March 1919)', '制宪国民议会议长，代行国家元首；其前为国务会议三主席（1918年10月30日—1919年3月5日）'),
    ('R020002', None, None, '1920-12-09', '1928-12-10', PRES, HS),
    ('R020008', None, None, '1928-12-10', '1938-03-13', PRES, HS, 'resigned rather than sign the Anschluss law', '拒签合并法而辞职'),
    ('R020000', None, None, '1918-10-30', '1920-07-07', 'title.state_chancellor', HG, 'State Chancellor of German-Austria and the Republic of Austria', '德意志奥地利及奥地利共和国国务总理'),
    ('R020001', None, None, '1920-07-07', '1921-06-21', CH, HG, 'State Chancellor until the federal constitution (10 November 1920), then Federal Chancellor', '联邦宪法（1920年11月10日）前称国务总理，其后为联邦总理'),
    ('R020003', None, None, '1921-06-21', '1922-01-26', CH, HG, 'first term', '第一任'),
    ('', 'Walter Breisky', '瓦尔特·布赖斯基', '1922-01-26', '1922-01-27', CH, HG, 'one day, between Schober\'s two governments', '于肖贝尔两届政府之间任职一日'),
    ('R020004', None, None, '1922-01-27', '1922-05-31', CH, HG, 'second term', '第二任'),
    ('R020005', None, None, '1922-05-31', '1924-11-20', CH, HG, 'first term', '第一任'),
    ('R020006', None, None, '1924-11-20', '1926-10-20', CH, HG),
    ('R020007', None, None, '1926-10-20', '1929-05-04', CH, HG, 'second term', '第二任'),
    ('R020009', None, None, '1929-05-04', '1929-09-26', CH, HG),
    ('R020010', None, None, '1929-09-26', '1930-09-30', CH, HG, 'third term', '第三任'),
    ('R020011', None, None, '1930-09-30', '1930-12-04', CH, HG),
    ('R020012', None, None, '1930-12-04', '1931-06-20', CH, HG),
    ('R020013', None, None, '1931-06-20', '1932-05-20', CH, HG),
    ('R020014', None, None, '1932-05-20', '1934-07-25', CH, HG, 'governed without parliament from March 1933; murdered in the Nazi July Putsch; Starhemberg\'s four days as acting chancellor after him left out', '1933年3月起无议会统治；于纳粹七月政变中遇刺；其后施塔尔亨贝格代理四日不列'),
    ('R020441', None, None, '1934-07-29', '1938-03-11', CH, HG, 'resigned under German ultimatum', '于德国最后通牒下辞职'),
    ('', 'Arthur Seyss-Inquart', '阿图尔·赛斯-英夸特', '1938-03-11', '1938-03-13', CH, HG, 'appointed under German pressure; signed the Anschluss law', '于德国压力下受任；签署合并法')],
    ('enwiki "List of chancellors of Austria", "List of presidents of Austria"', '英文维基“奥地利总理列表”“奥地利总统列表”'), W + ';' + WSA)

# Kingdom of Hungary 1920–1946
RUN(HU1, [
    ('R020018', None, None, '1920-03-01', '1944-10-16', 'title.regent_shezheng', RG, 'Regent of the kingless kingdom, elected by the National Assembly; deposed by the Germans (Operation Panzerfaust)', '国民议会选出之无王王国摄政；为德国所废（铁拳行动）'),
    ('R020029', None, None, '1944-11-04', '1945-05-07', 'title.leader_of_the_nation', HS, 'installed by Germany; outside Hungary from late March 1945; the High National Council at Debrecen acted as head of state from 26 January 1945 (a collegial body, not entered)', '德国所扶植；1945年3月下旬起离开匈牙利；1945年1月26日起德布勒森之最高国民委员会代行国家元首（合议机构，不列）'),
    ('R020015', None, None, '1919-11-24', '1920-03-15', PM, HG, '', '', C_),
    ('R020016', None, None, '1920-03-15', '1920-07-19', PM, HG),
    ('R020017', None, None, '1920-07-19', '1921-04-14', PM, HG, 'first term', '第一任'),
    ('R020019', None, None, '1921-04-14', '1931-08-24', PM, HG),
    ('R020020', None, None, '1931-08-24', '1932-10-01', PM, HG),
    ('R020021', None, None, '1932-10-01', '1936-10-06', PM, HG, 'died in office', '卒于任上'),
    ('R020022', None, None, '1936-10-12', '1938-05-14', PM, HG, 'acting from 6 October 1936', '1936年10月6日起代理'),
    ('R020023', None, None, '1938-05-14', '1939-02-16', PM, HG),
    ('R020024', None, None, '1939-02-16', '1941-04-03', PM, HG, 'second term; suicide', '第二任；自杀'),
    ('R020025', None, None, '1941-04-03', '1942-03-07', PM, HG),
    ('R020026', None, None, '1942-03-09', '1944-03-22', PM, HG),
    ('R020027', None, None, '1944-03-22', '1944-08-29', PM, HG, 'appointed under German occupation', '于德国占领下受任'),
    ('R020028', None, None, '1944-08-29', '1944-10-16', PM, HG),
    ('R020030', None, None, '1944-10-16', '1945-05-07', PM, HG, 'installed by Germany after Horthy was deposed; outside Hungary from late March 1945', '霍尔蒂被废后为德国扶植；1945年3月下旬起离开匈牙利'),
    ('R020031', None, None, '1944-12-22', '1945-11-15', PM, HG, 'Provisional National Government at Debrecen, formed under Soviet occupation', '苏联占领下组成之德布勒森临时国民政府'),
    ('R020032', None, None, '1945-11-15', '1946-02-01', PM, HG, 'then president of the republic', '其后任共和国总统')],
    ('enwiki "List of prime ministers of Hungary", "List of heads of state of Hungary"', '英文维基“匈牙利总理列表”“匈牙利国家元首列表”'), W + ';' + WSH)

# Third Czechoslovak Republic
RUN(CS3, [
    ('R020630', None, None, '1945-04-02', '1948-06-07', PRES, HS, 'returned from exile; resigned after the communist coup (row in the communist polity from 25 February 1948)', '自流亡返国；共产党政变后辞职（1948年2月25日起见共产党政权之行）'),
    ('R020629', None, None, '1945-04-05', '1946-07-02', PM, HG, 'in Košice to 11 May 1945', '至1945年5月11日在科希策'),
    ('R020631', None, None, '1946-07-02', '1948-06-15', PM, HG, 'led the coup of February 1948 (row in the communist polity from 25 February 1948)', '领导1948年2月政变（1948年2月25日起见共产党政权之行）')],
    ('enwiki "List of presidents of Czechoslovakia", "List of prime ministers of Czechoslovakia"', '英文维基“捷克斯洛伐克总统列表”“捷克斯洛伐克总理列表”'), W + ';' + WSC)

# Second Hungarian Republic
RUN(HU2, [
    ('R020701', None, None, '1946-02-01', '1948-08-03', PRES, HS, 'forced to resign', '被迫辞职'),
    ('R020703', None, None, '1948-08-03', '1949-08-23', PRES, HS, 'then chairman of the Presidential Council', '其后任主席团主席'),
    ('R020700', None, None, '1946-02-04', '1947-05-31', PM, HG, 'forced to resign while abroad; Rákosi\'s three days as acting prime minister before him left out', '于国外时被迫辞职；其前拉科西代理三日不列'),
    ('R020702', None, None, '1947-05-31', '1948-12-10', PM, HG),
    ('R020704', None, None, '1948-12-10', '1949-08-20', PM, HG, 'continued under the constitution of 1949 (People\'s Republic)', '1949年宪法后续任（人民共和国）')],
    ('enwiki "List of heads of state of Hungary", "List of prime ministers of Hungary"', '英文维基“匈牙利国家元首列表”“匈牙利总理列表”'), W + ';' + WSH)

# Communist Czechoslovakia
RUN(CSS, [
    ('', 'Edvard Beneš', '爱德华·贝奈斯', '1948-02-25', '1948-06-07', PRES, HS, 'continued from the Third Republic; resigned rather than sign the Ninth-of-May Constitution', '自第三共和国续任；拒签“五九宪法”而辞职'),
    ('R021036', None, None, '1948-06-14', '1953-03-14', PRES, HS, 'died in office', '卒于任上'),
    ('R021037', None, None, '1953-03-21', '1957-11-13', PRES, HS, 'died in office', '卒于任上'),
    ('R021039', None, None, '1957-11-19', '1968-03-22', PRES, HS),
    ('R021041', None, None, '1968-03-30', '1975-05-29', PRES, HS),
    ('R021043', None, None, '1975-05-29', '1989-12-10', PRES, HS, 'resigned during the Velvet Revolution (the last days in the federative republic)', '于天鹅绒革命中辞职（最后数日属联邦共和国）'),
    ('R021035', None, None, '1948-02-25', '1953-03-14', 'title.chairman_of_ksc', PL, 'party chairman from 1945', '1945年起任党主席', C_),
    ('R021038', None, None, '1953-03-14', '1968-01-05', 'title.first_secretary_of_ksc', PL),
    ('R021040', None, None, '1968-01-05', '1969-04-17', 'title.first_secretary_of_ksc', PL),
    ('R021042', None, None, '1969-04-17', '1987-12-17', 'title.general_secretary_of_ksc', PL, 'first secretary until 1971', '至1971年称第一书记'),
    ('R021044', None, None, '1987-12-17', '1989-11-24', 'title.general_secretary_of_ksc', PL),
    ('', 'Karel Urbánek', '卡雷尔·乌尔班内克', '1989-11-24', '1989-12-20', 'title.general_secretary_of_ksc', PL, 'the party\'s leading role was repealed on 29 November 1989', '党之领导地位于1989年11月29日废除'),
    ('', 'Klement Gottwald', '克莱门特·哥特瓦尔德', '1948-02-25', '1948-06-15', PM, HG, 'prime minister from 2 July 1946, continuing after the coup; then president', '1946年7月2日起任总理，政变后续任；其后任总统'),
    ('', 'Antonín Zápotocký', '安东宁·扎波托茨基', '1948-06-15', '1953-03-14', PM, HG, 'then president', '其后任总统'),
    ('', 'Viliam Široký', '威廉·西罗基', '1953-03-14', '1963-09-20', PM, HG),
    ('', 'Jozef Lenárt', '约瑟夫·列纳尔特', '1963-09-20', '1968-04-08', PM, HG),
    ('', 'Oldřich Černík', '奥尔德日赫·切尔尼克', '1968-04-08', '1970-01-28', PM, HG, 'federal prime minister from 1 January 1969', '1969年1月1日起任联邦总理'),
    ('', 'Lubomír Štrougal', '卢博米尔·什特劳加尔', '1970-01-28', '1988-10-12', PM, HG),
    ('', 'Ladislav Adamec', '拉迪斯拉夫·阿达梅茨', '1988-10-12', '1989-12-10', PM, HG, 'resigned during the Velvet Revolution (the last days in the federative republic)', '于天鹅绒革命中辞职（最后数日属联邦共和国）')],
    ('enwiki "List of presidents of Czechoslovakia", "List of prime ministers of Czechoslovakia"', '英文维基“捷克斯洛伐克总统列表”“捷克斯洛伐克总理列表”'), W + ';' + WSC)

# Hungarian People's Republic
RUN(HPR, [
    ('R021120', None, None, '1949-08-23', '1950-04-26', 'title.chairman_of_the_presidential_council_zhuxituanzhuxi', HS),
    ('R021122', None, None, '1950-04-26', '1952-08-14', 'title.chairman_of_the_presidential_council_zhuxituanzhuxi', HS),
    ('R021123', None, None, '1952-08-14', '1967-04-14', 'title.chairman_of_the_presidential_council_zhuxituanzhuxi', HS),
    ('R021126', None, None, '1967-04-14', '1987-06-25', 'title.chairman_of_the_presidential_council_zhuxituanzhuxi', HS),
    ('R021127', None, None, '1987-06-25', '1988-06-29', 'title.chairman_of_the_presidential_council_zhuxituanzhuxi', HS),
    ('R021129', None, None, '1988-06-29', '1989-10-23', 'title.chairman_of_the_presidential_council_zhuxituanzhuxi', HS),
    ('R021121', None, None, '1949-08-20', '1956-07-18', 'title.general_secretary_of_mdp', PL, 'general secretary from 12 June 1948, first secretary from 1953', '1948年6月12日起任总书记，1953年起称第一书记', C_),
    ('R021124', None, None, '1956-07-18', '1956-10-25', 'title.first_secretary_of_mdp', PL),
    ('R021125', None, None, '1956-10-25', '1988-05-22', 'title.first_secretary_of_mszmp', PL, 'first secretary of the MDP, then of the MSZMP from 31 October 1956; general secretary from 28 March 1985', '先任劳动人民党第一书记，1956年10月31日起任社会主义工人党第一书记；1985年3月28日起称总书记'),
    ('R021128', None, None, '1988-05-22', '1989-10-07', 'title.general_secretary_of_mszmp', PL),
    ('R021130', None, None, '1989-06-26', '1989-10-07', 'title.president_of_mszmp', PL, 'chairman of the four-member party presidium above Grósz', '居格罗斯之上之四人党主席团主席'),
    ('', 'István Dobi', '伊什特万·多比', '1949-08-20', '1952-08-14', CCM, HG, 'prime minister from 10 December 1948; then head of state', '1948年12月10日起任总理；其后任国家元首'),
    ('', 'Mátyás Rákosi', '马加什·拉科西', '1952-08-14', '1953-07-04', CCM, HG),
    ('', 'Imre Nagy', '伊姆雷·纳吉', '1953-07-04', '1955-04-18', CCM, HG, 'first term, the "New Course"', '第一任，“新方针”'),
    ('', 'András Hegedüs', '安德拉什·赫格居什', '1955-04-18', '1956-10-24', CCM, HG),
    ('', 'Imre Nagy', '伊姆雷·纳吉', '1956-10-24', '1956-11-04', CCM, HG, 'second term, the revolutionary government; executed 1958', '第二任，革命政府；1958年被处决'),
    ('', 'János Kádár', '亚诺什·卡达尔', '1956-11-04', '1958-01-28', CCM, HG, 'first term, installed with the Soviet intervention', '第一任，随苏联干预就任'),
    ('', 'Ferenc Münnich', '费伦茨·明尼希', '1958-01-28', '1961-09-13', CCM, HG),
    ('', 'János Kádár', '亚诺什·卡达尔', '1961-09-13', '1965-06-30', CCM, HG, 'second term', '第二任'),
    ('', 'Gyula Kállai', '久拉·卡莱', '1965-06-30', '1967-04-14', CCM, HG),
    ('', 'Jenő Fock', '耶诺·福克', '1967-04-14', '1975-05-15', CCM, HG),
    ('', 'György Lázár', '捷尔吉·拉扎尔', '1975-05-15', '1987-06-25', CCM, HG),
    ('', 'Károly Grósz', '卡罗伊·格罗斯', '1987-06-25', '1988-11-24', CCM, HG),
    ('', 'Miklós Németh', '米克洛什·内梅特', '1988-11-24', '1989-10-23', CCM, HG, 'continued as prime minister of the republic', '共和国成立后续任总理')],
    ('enwiki "List of heads of state of Hungary", "List of prime ministers of Hungary"', '英文维基“匈牙利国家元首列表”“匈牙利总理列表”'), W + ';' + WSH)

# German Democratic Republic
RUN(GDR, [
    ('R021132', None, None, '1949-10-11', '1960-09-07', PRES, HS, 'died in office; Dieckmann\'s five days as acting president after him left out', '卒于任上；其后狄克曼代理五日不列', C_),
    ('R021134', None, None, '1960-09-12', '1973-08-01', CSC, HS, 'died in office', '卒于任上'),
    ('R021136', None, None, '1973-08-01', '1973-10-03', CSC, HS, 'acting, as senior deputy chairman', '以首席副主席代理', A_),
    ('R021137', None, None, '1973-10-03', '1976-10-29', CSC, HS),
    ('R021138', None, None, '1976-10-29', '1989-10-24', CSC, HS),
    ('R021140', None, None, '1989-10-24', '1989-12-06', CSC, HS),
    ('R021141', None, None, '1989-12-06', '1990-04-05', CSC, HS, 'acting', '代理', A_),
    ('R021142', None, None, '1990-04-05', '1990-10-02', 'title.president_of_parliament', HS, 'President of the People\'s Chamber, head of state ex officio after the Council of State was abolished', '人民议院议长，国务委员会废除后依职权为国家元首'),
    ('R021133', None, None, '1950-07-25', '1971-05-03', 'title.first_secretary_of_sed', PL, 'general secretary from 25 July 1950, first secretary from 1953', '1950年7月25日起任总书记，1953年起称第一书记', C_),
    ('R021135', None, None, '1971-05-03', '1989-10-18', 'title.general_secretary_of_sed', PL, 'first secretary until 1976', '至1976年称第一书记'),
    ('R021139', None, None, '1989-10-18', '1989-12-03', 'title.general_secretary_of_sed', PL, 'the leading role was deleted on 1 December; the politburo resigned on 3 December 1989', '领导地位于12月1日删除；政治局于1989年12月3日辞职'),
    ('', 'Otto Grotewohl', '奥托·格罗提渥', '1949-10-12', '1964-09-21', CCM, HG, 'minister-president until 8 December 1958; Stoph acted for him from 1960; died in office', '至1958年12月8日称部长会议主席（总理）；1960年起斯多夫代其视事；卒于任上', C_),
    ('', 'Willi Stoph', '维利·斯多夫', '1964-09-21', '1973-10-03', CCM, HG, 'first term', '第一任'),
    ('', 'Horst Sindermann', '霍斯特·辛德曼', '1973-10-03', '1976-10-29', CCM, HG),
    ('', 'Willi Stoph', '维利·斯多夫', '1976-10-29', '1989-11-13', CCM, HG, 'second term', '第二任'),
    ('R024020', None, None, '1989-11-13', '1990-04-12', CCM, HG, 'de facto leader after the SED lost its leading role', '统一社会党失去领导地位后之实际领导人'),
    ('R024021', None, None, '1990-04-12', '1990-10-02', MP, HG, 'the only freely elected head of government; Minister-President', '唯一自由选出之政府首脑；称部长总理')],
    ('enwiki "List of heads of state of East Germany", "Chairman of the Council of Ministers of East Germany"', '英文维基“东德国家元首列表”“东德部长会议主席”'), W + ';' + WSD)

# Second Austrian Republic
RUN(AT2, [
    ('R020668', None, None, '1951-06-21', '1957-01-04', PRES, HS, 'first directly elected president; died in office', '首位直选总统；卒于任上', C_),
    ('R020670', None, None, '1957-01-04', '1957-05-22', PRES, HS, 'acting, as chancellor', '以总理代理', A_),
    ('R020671', None, None, '1957-05-22', '1965-02-28', PRES, HS, 'died in office', '卒于任上'),
    ('R020674', None, None, '1965-02-28', '1965-06-09', PRES, HS, 'acting, as chancellor', '以总理代理', A_),
    ('R020675', None, None, '1965-06-09', '1974-04-24', PRES, HS, 'died in office', '卒于任上'),
    ('R020677', None, None, '1974-04-24', '1974-07-08', PRES, HS, 'acting, as chancellor', '以总理代理', A_),
    ('R020678', None, None, '1974-07-08', '1986-07-08', PRES, HS),
    ('R020680', None, None, '1986-07-08', '1992-07-08', PRES, HS),
    ('R020682', None, None, '1992-07-08', '2004-07-06', PRES, HS, 'died in office two days before the end of his term', '任期届满前两日卒于任上'),
    ('R020685', None, None, '2004-07-08', '2016-07-08', PRES, HS),
    ('R020688', None, None, '2016-07-08', '2017-01-26', PRES, HS, 'acting jointly with Kopf and Hofer as the presidium of the National Council, while the presidential election was annulled and rerun', '与科普夫、霍费尔以国民议会主席团共同代理，时总统选举被宣告无效并重选', A_),
    ('R020689', None, None, '2016-07-08', '2017-01-26', PRES, HS, 'acting jointly with Bures and Hofer (presidium of the National Council)', '与布雷斯、霍费尔共同代理（国民议会主席团）', A_),
    ('R020690', None, None, '2016-07-08', '2017-01-26', PRES, HS, 'acting jointly with Bures and Kopf (presidium of the National Council)', '与布雷斯、科普夫共同代理（国民议会主席团）', A_),
    ('R020693', None, None, '2017-01-26', '', PRES, HS, 're-elected 2022', '2022年连任'),
    ('R020669', None, None, '1953-04-02', '1961-04-11', CH, HG, '', '', C_),
    ('R020672', None, None, '1961-04-11', '1964-04-02', CH, HG),
    ('R020673', None, None, '1964-04-02', '1970-04-21', CH, HG, 'single-party ÖVP government from 1966', '1966年起人民党一党政府'),
    ('R020676', None, None, '1970-04-21', '1983-05-24', CH, HG),
    ('R020679', None, None, '1983-05-24', '1986-06-16', CH, HG),
    ('R020681', None, None, '1986-06-16', '1997-01-28', CH, HG),
    ('R020683', None, None, '1997-01-28', '2000-02-04', CH, HG),
    ('R020684', None, None, '2000-02-04', '2007-01-11', CH, HG),
    ('R020686', None, None, '2007-01-11', '2008-12-02', CH, HG),
    ('R020687', None, None, '2008-12-02', '2016-05-09', CH, HG, 'Mitterlehner\'s eight days as acting chancellor after him left out', '其后米特雷纳代理八日不列'),
    ('R020691', None, None, '2016-05-17', '2017-12-18', CH, HG),
    ('R020692', None, None, '2017-12-18', '2019-05-28', CH, HG, 'first term, removed by a vote of no confidence; Löger\'s six days as acting chancellor after him left out', '第一任，因不信任投票去职；其后勒格尔代理六日不列'),
    ('R020694', None, None, '2019-06-03', '2020-01-07', CH, HG, 'caretaker government of experts', '专家看守政府'),
    ('R020695', None, None, '2020-01-07', '2021-10-11', CH, HG, 'second term', '第二任'),
    ('R020696', None, None, '2021-10-11', '2021-12-06', CH, HG, 'first term', '第一任'),
    ('R020697', None, None, '2021-12-06', '2025-01-10', CH, HG),
    ('R020698', None, None, '2025-01-10', '2025-03-03', CH, HG, 'second term, acting', '第二任，代理', A_),
    ('R020699', None, None, '2025-03-03', '', CH, HG, 'ÖVP–SPÖ–NEOS coalition', '人民党—社民党—新奥地利联合政府')],
    ('enwiki "List of presidents of Austria", "List of chancellors of Austria"', '英文维基“奥地利总统列表”“奥地利总理列表”'), W + ';' + WSA)

# Federal Republic of Germany
RUN(FRG, [
    ('R021143', None, None, '1949-09-12', '1959-09-12', PRES, HS, '', '', C_),
    ('R021145', None, None, '1959-09-13', '1969-06-30', PRES, HS),
    ('R021148', None, None, '1969-07-01', '1974-06-30', PRES, HS),
    ('R021150', None, None, '1974-07-01', '1979-06-30', PRES, HS),
    ('R021152', None, None, '1979-07-01', '1984-06-30', PRES, HS),
    ('R021154', None, None, '1984-07-01', '1994-06-30', PRES, HS),
    ('R021155', None, None, '1994-07-01', '1999-06-30', PRES, HS),
    ('R021157', None, None, '1999-07-01', '2004-06-30', PRES, HS),
    ('R021158', None, None, '2004-07-01', '2010-05-31', PRES, HS, 'resigned', '辞职'),
    ('R021160', None, None, '2010-05-31', '2010-06-30', PRES, HS, 'acting, as President of the Bundesrat', '以联邦参议院议长代理', A_),
    ('R021161', None, None, '2010-06-30', '2012-02-17', PRES, HS, 'resigned', '辞职'),
    ('R021162', None, None, '2012-02-17', '2012-03-18', PRES, HS, 'acting, as President of the Bundesrat', '以联邦参议院议长代理', A_),
    ('R021163', None, None, '2012-03-18', '2017-03-18', PRES, HS),
    ('R021164', None, None, '2017-03-19', '', PRES, HS, 're-elected 2022', '2022年连任'),
    ('R021144', None, None, '1949-09-15', '1963-10-16', CH, HG, '', '', C_),
    ('R021146', None, None, '1963-10-16', '1966-12-01', CH, HG),
    ('R021147', None, None, '1966-12-01', '1969-10-21', CH, HG, 'grand coalition', '大联合政府'),
    ('R021149', None, None, '1969-10-21', '1974-05-07', CH, HG, 'resigned (Guillaume affair); Scheel\'s nine days as acting chancellor after him left out', '辞职（纪尧姆事件）；其后谢尔代理九日不列'),
    ('R021151', None, None, '1974-05-16', '1982-10-01', CH, HG, 'removed by a constructive vote of no confidence', '因建设性不信任投票去职'),
    ('R021153', None, None, '1982-10-01', '1998-10-27', CH, HG),
    ('R021156', None, None, '1998-10-27', '2005-11-22', CH, HG),
    ('R021159', None, None, '2005-11-22', '2021-12-08', CH, HG),
    ('R021165', None, None, '2021-12-08', '2025-05-06', CH, HG),
    ('R021166', None, None, '2025-05-06', '', CH, HG)],
    ('enwiki "President of Germany", "List of chancellors of Germany"', '英文维基“德国总统”“德国总理列表”'), W + ';' + WSD)

# Third Hungarian Republic
RUN(HU3, [
    ('R022761', None, None, '1989-10-23', '1990-05-02', PRES, HS, 'acting, as Speaker of the National Assembly; proclaimed the republic', '以国会议长代理；宣布共和', A_),
    ('R022764', None, None, '1990-05-02', '2000-08-04', PRES, HS, 'acting as Speaker until his election (3 August 1990)', '当选（1990年8月3日）前以议长代理'),
    ('R022768', None, None, '2000-08-04', '2005-08-04', PRES, HS),
    ('R022771', None, None, '2005-08-05', '2010-08-05', PRES, HS),
    ('R022773', None, None, '2010-08-06', '2012-04-02', PRES, HS, 'resigned', '辞职'),
    ('R022775', None, None, '2012-04-02', '2012-05-10', PRES, HS, 'acting, as Speaker; his week in 2024 left out (under a month)', '以议长代理；其2024年之一周代理不列（不足一月）', A_),
    ('R022776', None, None, '2012-05-10', '2022-05-10', PRES, HS),
    ('R022777', None, None, '2022-05-10', '2024-02-26', PRES, HS, 'resigned', '辞职'),
    ('R022778', None, None, '2024-03-05', '2026-07-19', PRES, HS, 'resigned', '辞职'),
    ('R024026', None, None, '2026-07-20', '2026-08-19', PRES, HS, 'acting, as Speaker', '以议长代理', A_),
    ('R024027', None, None, '2026-08-19', '', PRES, HS, 'former president of the Supreme Court (2009–2011)', '前最高法院院长（2009—2011年）'),
    ('R022762', None, None, '1989-10-23', '1990-05-23', PM, HG, 'prime minister since 24 November 1988 (People\'s Republic)', '1988年11月24日起任总理（人民共和国）'),
    ('R022763', None, None, '1990-05-23', '1993-12-12', PM, HG, 'died in office', '卒于任上'),
    ('R022765', None, None, '1993-12-12', '1994-07-15', PM, HG, 'acting to 21 December 1993', '至1993年12月21日为代理'),
    ('R022766', None, None, '1994-07-15', '1998-07-06', PM, HG),
    ('R022767', None, None, '1998-07-06', '2002-05-27', PM, HG, 'first term', '第一任'),
    ('R022769', None, None, '2002-05-27', '2004-09-29', PM, HG),
    ('R022770', None, None, '2004-09-29', '2009-04-14', PM, HG),
    ('R022772', None, None, '2009-04-14', '2010-05-29', PM, HG),
    ('R022774', None, None, '2010-05-29', '2026-05-09', PM, HG, 'second term', '第二任'),
    ('R022779', None, None, '2026-05-09', '', PM, HG, 'Tisza government after the election of April 2026', '2026年4月选举后之蒂萨党政府')],
    ('enwiki "List of heads of state of Hungary", "List of prime ministers of Hungary"', '英文维基“匈牙利国家元首列表”“匈牙利总理列表”'), W + ';' + WSH)

# Czech and Slovak Federative Republic
RUN(CSF, [
    ('', 'Gustáv Husák', '古斯塔夫·胡萨克', '1989-11-29', '1989-12-10', PRES, HS, 'president from 29 May 1975, after the repeal of the leading role until his resignation', '1975年5月29日起任总统，领导地位废除后至其辞职'),
    ('R021046', None, None, '1989-12-29', '1992-07-20', PRES, HS, 'elected by the Federal Assembly; resigned after the Slovak declaration of sovereignty; Čalfa\'s acting days before him left out', '联邦议会选出；斯洛伐克宣布主权后辞职；其前恰尔法代理数日不列'),
    ('', 'Jan Stráský', '扬·斯特拉斯基', '1992-07-20', '1992-12-31', PRES, HS, 'the presidential powers exercised by the federal government under him as prime minister', '总统职权由其以总理领导之联邦政府行使', A_),
    ('', 'Ladislav Adamec', '拉迪斯拉夫·阿达梅茨', '1989-11-29', '1989-12-10', PM, HG, 'prime minister from 12 October 1988, after the repeal of the leading role until his resignation', '1988年10月12日起任总理，领导地位废除后至其辞职'),
    ('R022812', None, None, '1989-12-10', '1992-07-02', PM, HG, 'Government of National Understanding, then after the elections of 1990', '民族谅解政府，1990年选举后续任'),
    ('R022813', None, None, '1992-07-02', '1992-12-31', PM, HG, 'the last federal government', '末届联邦政府')],
    ('enwiki "List of presidents of Czechoslovakia", "List of prime ministers of Czechoslovakia"', '英文维基“捷克斯洛伐克总统列表”“捷克斯洛伐克总理列表”'), W + ';' + WSC)

# Czech Republic
RUN(CZ, [
    ('R023264', None, None, '1993-02-02', '2003-02-02', PRES, HS, 'elected by Parliament (26 January 1993)', '议会选出（1993年1月26日）'),
    ('R023268', None, None, '2003-03-07', '2013-03-07', PRES, HS, 'the office vacant for a month before him', '其前总统职空缺一月'),
    ('R023275', None, None, '2013-03-08', '2023-03-08', PRES, HS, 'the first directly elected president', '首位直选总统'),
    ('R023279', None, None, '2023-03-09', '', PRES, HS),
    ('R023263', None, None, '1993-01-01', '1998-01-02', PM, HG),
    ('R023265', None, None, '1998-01-02', '1998-07-22', PM, HG, 'caretaker government', '看守政府'),
    ('R023266', None, None, '1998-07-22', '2002-07-15', PM, HG),
    ('R023267', None, None, '2002-07-15', '2004-08-04', PM, HG),
    ('R023269', None, None, '2004-08-04', '2005-04-25', PM, HG),
    ('R023270', None, '伊日·帕鲁贝克', '2005-04-25', '2006-09-04', PM, HG, 'Chinese name corrected (Jiří = 伊日)', '中文名更正（Jiří作伊日）'),
    ('R023271', None, None, '2006-09-04', '2009-05-08', PM, HG),
    ('R023272', None, None, '2009-05-08', '2010-07-13', PM, HG, 'caretaker government', '看守政府'),
    ('R023273', None, None, '2010-07-13', '2013-07-10', PM, HG),
    ('R023274', None, '伊日·鲁斯诺克', '2013-07-10', '2014-01-29', PM, HG, 'caretaker government; Chinese name corrected (Jiří = 伊日)', '看守政府；中文名更正（Jiří作伊日）'),
    ('R023276', None, None, '2014-01-29', '2017-12-13', PM, HG),
    ('R023277', None, None, '2017-12-13', '2021-12-17', PM, HG, 'first term', '第一任'),
    ('R023278', None, None, '2021-12-17', '2025-12-15', PM, HG),
    ('R023280', None, None, '2025-12-15', '', PM, HG, 'second term', '第二任')],
    ('enwiki "List of presidents of the Czech Republic", "List of prime ministers of the Czech Republic"', '英文维基“捷克总统列表”“捷克总理列表”'), W + ';' + WSC)

# Slovak Republic
RUN(SK, [
    ('', 'Vladimír Mečiar', '弗拉基米尔·梅恰尔', '1993-01-01', '1993-03-02', PRES, HS, 'acting, as prime minister, until the first president took office', '首任总统就职前以总理代理', A_),
    ('R023288', None, None, '1993-03-02', '1998-03-02', PRES, HS, 'elected by the National Council', '国民议会选出'),
    ('', 'Vladimír Mečiar', '弗拉基米尔·梅恰尔', '1998-03-02', '1998-10-30', PRES, HS, 'acting, as prime minister, after the National Council failed to elect a president; jointly with Speaker Gašparovič from 5 August 1998', '国民议会未能选出总统后以总理代理；1998年8月5日起与议长加什帕罗维奇共同代理', A_),
    ('', 'Mikuláš Dzurinda', '米库拉什·久林达', '1998-10-30', '1999-06-15', PRES, HS, 'acting, as prime minister, jointly with Speaker Migaš, until the first directly elected president took office', '以总理与议长米加什共同代理，至首位直选总统就职', A_),
    ('R023292', None, None, '1999-06-15', '2004-06-15', PRES, HS, 'the first directly elected president', '首位直选总统'),
    ('R023293', None, None, '2004-06-15', '2014-06-15', PRES, HS),
    ('R023297', None, None, '2014-06-15', '2019-06-15', PRES, HS),
    ('R023299', None, None, '2019-06-15', '2024-06-15', PRES, HS),
    ('R023304', None, None, '2024-06-15', '', PRES, HS),
    ('R023287', None, None, '1993-01-01', '1994-03-15', PM, HG, 'first term in independent Slovakia', '独立斯洛伐克之第一任'),
    ('R023289', None, None, '1994-03-15', '1994-12-13', PM, HG),
    ('R023290', None, None, '1994-12-13', '1998-10-30', PM, HG, 'third term', '第三任'),
    ('R023291', None, None, '1998-10-30', '2006-07-04', PM, HG),
    ('R023294', None, None, '2006-07-04', '2010-07-08', PM, HG, 'first term', '第一任'),
    ('R023295', None, None, '2010-07-08', '2012-04-04', PM, HG),
    ('R023296', None, None, '2012-04-04', '2018-03-22', PM, HG, 'second term', '第二任'),
    ('R023298', None, None, '2018-03-22', '2020-03-21', PM, HG),
    ('R023300', None, None, '2020-03-21', '2021-04-01', PM, HG),
    ('R023301', None, None, '2021-04-01', '2023-05-15', PM, HG),
    ('R023302', None, None, '2023-05-15', '2023-10-25', PM, HG, 'caretaker government', '看守政府'),
    ('R023303', None, None, '2023-10-25', '', PM, HG, 'third term', '第三任')],
    ('enwiki "List of presidents of Slovakia", "List of prime ministers of Slovakia"', '英文维基“斯洛伐克总统列表”“斯洛伐克总理列表”'), W + ';' + WSS)
LEFT = LEG_RIDS - USED
assert not LEFT, sorted(LEFT)
if not any(r['title_id'] == 'title.president_of_mdp' for r in d.t['rulers']):
    d.delete_term('titles', 'title.president_of_mdp', reason='unused after Nyers\'s title was corrected to President of MSZMP (S238; V12)', source=W)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows
for pid in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W, share=None):
    sp_ = d.spans(pid)[0]
    lo = s if s is not None else int(sp_['start'])
    hi = e if e is not None else (int(sp_['end']) if sp_['end'] else '')
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    if share:
        kw.update(share_pct=str(share[0]), share_year=str(share[1]))
    d.add_attribute(pid, attr, val, role, start=lo, end=hi, is_primary=primary, source=src, **kw)
GTY, REL, LANG, ETH, CAP, IDEO = 'government_type', 'religion', 'language', 'ethnic_group', 'capital', 'ideology'
CATH, PROT = 'rel.catholicism', 'rel.protestantism'
PARL, COMM = 'gov.rep.parliamentary', 'gov.party.communist'
def CAPR(pid, place, en, zh, s=N_, e=N_, primary=T, role='seat'):
    A(pid, CAP, place, role, s, e, primary, en, zh)
# German Reich
A(GR, GTY, 'gov.rep.semi_presidential', '', N_, 1933, T, 'Republic under the Weimar constitution (1919): a directly elected president with emergency powers (art. 48) beside a parliamentary government; presidential cabinets from 1930', '魏玛宪法（1919年）下之共和国：直选总统握有紧急权力（第48条），与议会政府并立；1930年起为总统内阁')
A(GR, GTY, 'gov.party', '', 1933, N_, F, 'One-party dictatorship of the NSDAP (Law against the Formation of Parties, 14 July 1933); Hitler as Führer from 1934', '纳粹党一党专政（1933年7月14日《禁止组建政党法》）；1934年起希特勒为元首')
A(GR, IDEO, 'ideo.national_socialism', 'official', 1933, N_, T, 'National Socialism, the state doctrine of the NSDAP regime', '国家社会主义，纳粹党政权之国家学说')
A(GR, ETH, 'eth.german', 'ruling', 1935, N_, T, 'Reich citizenship reserved to persons "of German or kindred blood" by the Nuremberg Laws (1935)', '纽伦堡法（1935年）将帝国公民身份限于“德意志或同类血统”者')
A(GR, ETH, 'eth.german', 'predominant', N_, N_, F, 'Germans, over nine-tenths; Poles, Jews (under 1 per cent in 1933) and Danes', '德意志人，逾九成；另有波兰人、犹太人（1933年不足1%）与丹麦人')
A(GR, LANG, 'lang.german', 'official', N_, N_, T, 'German', '德语')
A(GR, REL, PROT, 'majority', N_, N_, T, 'Protestants, about 63 per cent (census of 1925); no state church under the Weimar constitution (art. 137)', '新教徒，约63%（1925年普查）；魏玛宪法下无国家教会（第137条）', share=(63, 1925))
A(GR, REL, CATH, 'major', N_, N_, F, 'Catholics, about 32 per cent (1925); the Reich Concordat (1933)', '天主教徒，约32%（1925年）；帝国宗教协定（1933年）', share=(32, 1925))
CAPR(GR, 'place.berlin', 'Berlin (the National Assembly met at Weimar in 1919)', '柏林（1919年国民议会于魏玛开会）')
# First Czechoslovak Republic
A(CS1, GTY, PARL, '', N_, 1938, T, 'Parliamentary republic under the constitution of 29 February 1920, with a president elected by the National Assembly', '1920年2月29日宪法下之议会共和国，总统由国民议会选出')
A(CS1, GTY, 'gov.auth', '', 1938, N_, F, 'Authoritarian Second Republic: two permitted parties, government by enabling act (December 1938) and autonomous Slovak and Ruthenian governments', '威权之第二共和国：仅准两党，以授权法施政（1938年12月），斯洛伐克与鲁塞尼亚自治政府')
A(CS1, LANG, 'lang.czech', 'official', N_, N_, T, 'The "Czechoslovak language" (Czech and Slovak) under the language law of 1920; minority languages in districts over 20 per cent', '1920年语言法下之“捷克斯洛伐克语”（捷克语与斯洛伐克语）；少数民族逾20%之县可用其语言')
A(CS1, LANG, 'lang.slovak', 'official', N_, N_, F, 'Slovak, as a form of the "Czechoslovak language", in Slovakia', '斯洛伐克语，作为“捷克斯洛伐克语”之一种用于斯洛伐克')
A(CS1, ETH, 'eth.czech', 'majority', N_, 1938, T, '"Czechoslovaks" 65.5 per cent in the census of 1921 (Czechs about 51, Slovaks about 15)', '1921年普查“捷克斯洛伐克人”占65.5%（捷克人约51%，斯洛伐克人约15%）', share=(51, 1921))
A(CS1, ETH, 'eth.german', 'major', N_, 1938, F, 'Germans, 23.4 per cent (1921), mostly in the Sudetenland ceded in 1938', '德意志人，占23.4%（1921年），多居于1938年割让之苏台德', share=(23, 1921))
A(CS1, ETH, 'eth.slovak', 'minor', N_, N_, F, 'Slovaks, about 15 per cent (1921)', '斯洛伐克人，约15%（1921年）', share=(15, 1921))
A(CS1, REL, CATH, 'majority', N_, N_, T, 'Catholics, about three-quarters (1921); the Czechoslovak Hussite Church founded 1920', '天主教徒，约四分之三（1921年）；1920年成立捷克斯洛伐克胡斯会')
CAPR(CS1, 'place.prague', 'Prague', '布拉格')
# First Austrian Republic
A(AT1, GTY, PARL, '', N_, 1933, T, 'Parliamentary federal republic under the constitution of 1920, revised in 1929 with a stronger president', '1920年宪法下之议会制联邦共和国，1929年修宪加强总统权力')
A(AT1, GTY, 'gov.auth', '', 1933, N_, F, 'Authoritarian corporative state of the Fatherland Front: rule without parliament from March 1933, the constitution of 1 May 1934', '祖国阵线之威权职团国家：1933年3月起无议会统治，1934年5月1日宪法')
A(AT1, LANG, 'lang.german', 'official', N_, N_, T, 'German (constitution of 1920, art. 8)', '德语（1920年宪法第8条）')
A(AT1, ETH, 'eth.austrian_german', 'predominant', N_, N_, T, 'German-speaking Austrians, about 95 per cent', '讲德语之奥地利人，约95%')
A(AT1, REL, CATH, 'predominant', N_, N_, T, 'Catholics, about 90 per cent (census of 1934); the Concordat of 1933', '天主教徒，约90%（1934年普查）；1933年宗教协定', share=(90, 1934))
CAPR(AT1, 'place.vienna', 'Vienna', '维也纳')
# Kingdom of Hungary 1920–1946
A(HU1, GTY, 'gov.mon.constitutional', '', N_, 1944, T, 'Kingless constitutional monarchy under a regent, with a parliament elected on a restricted (to 1938 open) franchise', '摄政下之无王君主立宪制，议会以受限（至1938年为公开投票）选举产生')
A(HU1, GTY, 'gov.provisional', '', 1944, N_, F, 'The Provisional National Assembly and Government at Debrecen (December 1944) under the Allied Control Commission; beside them Szálasi\'s Arrow Cross dictatorship in the west until 1945', '盟国管制委员会下之德布勒森临时国民议会与政府（1944年12月）；与之并存者为西部萨拉希之箭十字党专政，至1945年')
A(HU1, LANG, 'lang.hungarian', 'official', N_, N_, T, 'Hungarian', '匈牙利语')
A(HU1, ETH, 'eth.magyar', 'predominant', N_, 1938, T, 'Magyars, about 90 per cent within the Trianon borders (1920)', '马扎尔人，特里亚农边界内约90%（1920年）', share=(90, 1920))
A(HU1, ETH, 'eth.magyar', 'majority', 1938, 1944, F, 'Magyars, about 78 per cent of the enlarged kingdom (1941)', '马扎尔人，扩大后王国之约78%（1941年）', share=(78, 1941))
A(HU1, REL, CATH, 'majority', N_, N_, T, 'Catholics, about 65 per cent (1930); Calvinists about 21 per cent', '天主教徒，约65%（1930年）；归正宗约21%', share=(65, 1930))
A(HU1, REL, PROT, 'major', N_, N_, F, 'Calvinists and Lutherans, about 27 per cent (1930)', '归正宗与路德宗，约27%（1930年）', share=(27, 1930))
CAPR(HU1, 'place.budapest', 'Budapest (the provisional government at Debrecen, December 1944 – April 1945)', '布达佩斯（1944年12月—1945年4月临时政府驻德布勒森）')
# Third Czechoslovak Republic
A(CS3, GTY, PARL, '', N_, N_, T, 'Parliamentary republic under the 1920 constitution with the National Front of permitted parties', '1920年宪法下之议会共和国，仅准民族阵线诸党')
A(CS3, LANG, 'lang.czech', 'official', N_, N_, T, 'Czech and Slovak', '捷克语与斯洛伐克语')
A(CS3, ETH, 'eth.czech', 'majority', N_, N_, T, 'Czechs about two-thirds after the expulsion of the Germans (1945–1946); Slovaks about a quarter', '驱逐德意志人（1945—1946年）后捷克人约三分之二；斯洛伐克人约四分之一')
A(CS3, ETH, 'eth.slovak', 'major', N_, N_, F, 'Slovaks, about a quarter', '斯洛伐克人，约四分之一')
A(CS3, REL, CATH, 'majority', N_, N_, T, 'Catholics, about three-quarters', '天主教徒，约四分之三')
CAPR(CS3, 'place.prague', 'Prague (the government at Košice, April–May 1945)', '布拉格（1945年4—5月政府驻科希策）')
# Second Hungarian Republic
A(HU2, GTY, PARL, '', N_, N_, T, 'Parliamentary republic under Act I of 1946, with a president elected by the National Assembly', '1946年第1号法律下之议会共和国，总统由国会选出')
A(HU2, LANG, 'lang.hungarian', 'official', N_, N_, T, 'Hungarian', '匈牙利语')
A(HU2, ETH, 'eth.magyar', 'predominant', N_, N_, T, 'Magyars, over nine-tenths after the expulsion of most Germans (1946–1948)', '驱逐多数德意志人（1946—1948年）后马扎尔人逾九成')
A(HU2, REL, CATH, 'majority', N_, N_, T, 'Catholics, about two-thirds', '天主教徒，约三分之二')
CAPR(HU2, 'place.budapest', 'Budapest', '布达佩斯')
# communist Czechoslovakia
A(CSS, GTY, COMM, '', N_, N_, T, 'Communist rule of the KSČ within the National Front; the party\'s leading role in art. 4 of the constitution of 1960; a federation from 1969', '捷共于民族阵线内之共产党统治；1960年宪法第4条规定党之领导地位；1969年起为联邦')
A(CSS, IDEO, 'ideo.marxism_leninism', 'official', N_, N_, T, 'Marxism–Leninism', '马克思列宁主义')
A(CSS, LANG, 'lang.czech', 'official', N_, N_, T, 'Czech and Slovak', '捷克语与斯洛伐克语')
A(CSS, LANG, 'lang.slovak', 'official', N_, N_, F, 'Slovak, co-equal (constitutions of 1948 and 1960; the Slovak Socialist Republic from 1969)', '斯洛伐克语，地位平等（1948年与1960年宪法；1969年起斯洛伐克社会主义共和国）')
A(CSS, ETH, 'eth.czech', 'majority', N_, N_, T, 'Czechs, about 64 per cent (census of 1980); Slovaks about 31 per cent', '捷克人，约64%（1980年普查）；斯洛伐克人约31%', share=(64, 1980))
A(CSS, ETH, 'eth.slovak', 'major', N_, N_, F, 'Slovaks, about 31 per cent (1980)', '斯洛伐克人，约31%（1980年）', share=(31, 1980))
A(CSS, REL, CATH, 'majority', N_, N_, T, 'Catholics by affiliation, about three-quarters in 1950, under state control of the churches (1949)', '按归属计天主教徒，1950年约四分之三；国家管控教会（1949年）')
CAPR(CSS, 'place.prague', 'Prague', '布拉格')
# Hungarian People's Republic
A(HPR, GTY, COMM, '', N_, N_, T, 'Communist rule of the MDP, from 1956 the MSZMP; the party\'s leading role written into the constitution in 1972', '劳动人民党、1956年起社会主义工人党之共产党统治；1972年将党之领导地位写入宪法')
A(HPR, IDEO, 'ideo.marxism_leninism', 'official', N_, N_, T, 'Marxism–Leninism', '马克思列宁主义')
A(HPR, LANG, 'lang.hungarian', 'official', N_, N_, T, 'Hungarian', '匈牙利语')
A(HPR, ETH, 'eth.magyar', 'predominant', N_, N_, T, 'Magyars, about 98 per cent by mother tongue (1970)', '按母语计马扎尔人约98%（1970年）')
A(HPR, REL, CATH, 'majority', N_, N_, T, 'Catholics by affiliation, about two-thirds; the churches under the State Office for Church Affairs (1951)', '按归属计天主教徒约三分之二；教会受国家宗教事务局管辖（1951年）')
CAPR(HPR, 'place.budapest', 'Budapest', '布达佩斯')
# German Democratic Republic
A(GDR, GTY, COMM, '', N_, 1989, T, 'Communist rule of the SED within the National Front; the leading role in art. 1 of the constitution of 1968, deleted on 1 December 1989', '统一社会党于民族阵线内之共产党统治；1968年宪法第1条规定领导地位，1989年12月1日删除')
A(GDR, GTY, PARL, '', 1989, N_, F, 'Parliamentary government after the deletion of the leading role: the Round Table and the freely elected People\'s Chamber (18 March 1990)', '删除领导地位后之议会政府：圆桌会议与自由选出之人民议院（1990年3月18日）')
A(GDR, IDEO, 'ideo.marxism_leninism', 'official', N_, 1989, T, 'Marxism–Leninism', '马克思列宁主义')
A(GDR, LANG, 'lang.german', 'official', N_, N_, T, 'German; Sorbian protected in Lusatia', '德语；卢萨蒂亚之索布语受保护')
A(GDR, ETH, 'eth.german', 'predominant', N_, N_, T, 'Germans; Sorbs about 0.6 per cent', '德意志人；索布人约0.6%')
A(GDR, REL, PROT, 'majority', N_, 1971, T, 'Protestants, about 80 per cent in 1950, falling with official atheist policy', '新教徒，1950年约80%，随官方无神论政策下降')
A(GDR, REL, PROT, 'major', 1971, N_, F, 'Protestants, about 47 per cent (1964) and fewer than a third by 1989', '新教徒，约47%（1964年），至1989年不足三分之一')
A(GDR, CAP, 'place.berlin', 'seat', N_, N_, T, 'East Berlin (its status as capital disputed under the four-power agreements)', '东柏林（其首都地位依四国协定存有争议）')
# Second Austrian Republic
A(AT2, GTY, PARL, '', N_, N_, T, 'Parliamentary federal republic under the constitution of 1920 as revised in 1929, with a directly elected president; permanent neutrality (1955)', '1920年宪法（1929年修订）下之议会制联邦共和国，总统直选；永久中立（1955年）')
A(AT2, LANG, 'lang.german', 'official', N_, N_, T, 'German; Slovene, Croatian and Hungarian regional (State Treaty art. 7)', '德语；斯洛文尼亚语、克罗地亚语与匈牙利语为地区语言（国家条约第7条）')
A(AT2, ETH, 'eth.austrian_german', 'predominant', N_, N_, T, 'German-speaking Austrians; immigrant communities grew from the 1960s', '讲德语之奥地利人；1960年代起移民社群增长')
A(AT2, REL, CATH, 'predominant', N_, 1999, T, 'Catholics, 89 per cent (1961), 78 per cent (1991)', '天主教徒，89%（1961年），78%（1991年）', share=(89, 1961))
A(AT2, REL, CATH, 'majority', 1999, N_, F, 'Catholics, 74 per cent (2001) and about 52 per cent (2023)', '天主教徒，74%（2001年），约52%（2023年）', share=(74, 2001))
CAPR(AT2, 'place.vienna', 'Vienna', '维也纳')
# Federal Republic of Germany
A(FRG, GTY, PARL, '', N_, N_, T, 'Parliamentary federal republic under the Basic Law (1949): a chancellor responsible to the Bundestag, a president elected by the Federal Convention', '基本法（1949年）下之议会制联邦共和国：总理对联邦议院负责，总统由联邦大会选出')
A(FRG, LANG, 'lang.german', 'official', N_, N_, T, 'German', '德语')
A(FRG, ETH, 'eth.german', 'predominant', N_, N_, T, 'Germans; foreign residents about 15 per cent by 2023', '德意志人；至2023年外国居民约15%')
A(FRG, REL, CATH, 'major', N_, 1990, T, 'Catholics, about 45 per cent of West Germany (1970); Protestants about 49 per cent', '天主教徒，约占西德45%（1970年）；新教徒约49%', share=(45, 1970))
A(FRG, REL, PROT, 'major', N_, N_, F, 'Protestants, about 49 per cent (1970), 23 per cent (2022)', '新教徒，约49%（1970年），23%（2022年）', share=(49, 1970))
A(FRG, REL, CATH, 'major', 1990, N_, F, 'Catholics, about 35 per cent of reunified Germany (1990), 24 per cent (2022)', '天主教徒，约占统一后德国35%（1990年），24%（2022年）', share=(35, 1990))
A(FRG, CAP, 'place.bonn', 'seat', N_, 1990, T, 'Bonn, the provisional seat of government', '波恩，临时政府驻地')
A(FRG, CAP, 'place.berlin', 'seat', 1990, N_, F, 'Berlin, the capital from reunification (seat of government from 1999)', '柏林，统一后之首都（1999年起为政府驻地）')
# Third Hungarian Republic
A(HU3, GTY, PARL, '', N_, N_, T, 'Parliamentary republic under the amended constitution of 1989 and the Fundamental Law (2012), with a president elected by the National Assembly', '1989年修订宪法与《基本法》（2012年）下之议会共和国，总统由国会选出')
A(HU3, LANG, 'lang.hungarian', 'official', N_, N_, T, 'Hungarian', '匈牙利语')
A(HU3, ETH, 'eth.magyar', 'predominant', N_, N_, T, 'Magyars, about 85 per cent by stated ethnicity (2011); Roma the largest minority', '按自报民族计马扎尔人约85%（2011年）；罗姆人为最大少数民族')
A(HU3, REL, CATH, 'majority', N_, 2011, T, 'Catholics, about 52 per cent (census of 2001)', '天主教徒，约52%（2001年普查）', share=(52, 2001))
A(HU3, REL, CATH, 'major', 2011, N_, F, 'Catholics, 39 per cent (2011) and 27.5 per cent (2022)', '天主教徒，39%（2011年），27.5%（2022年）', share=(39, 2011))
CAPR(HU3, 'place.budapest', 'Budapest', '布达佩斯')
# Czech and Slovak Federative Republic
A(CSF, GTY, PARL, '', N_, N_, T, 'Parliamentary federal republic of the Czech and Slovak republics under the amended constitution of 1960', '1960年宪法（经修订）下捷克与斯洛伐克两共和国之议会制联邦')
A(CSF, LANG, 'lang.czech', 'official', N_, N_, T, 'Czech and Slovak', '捷克语与斯洛伐克语')
A(CSF, LANG, 'lang.slovak', 'official', N_, N_, F, 'Slovak', '斯洛伐克语')
A(CSF, ETH, 'eth.czech', 'majority', N_, N_, T, 'Czechs about 62 per cent and Slovaks about 31 per cent (census of 1991, with Moravians counted apart)', '捷克人约62%，斯洛伐克人约31%（1991年普查，摩拉维亚人另计）')
A(CSF, ETH, 'eth.slovak', 'major', N_, N_, F, 'Slovaks, about 31 per cent (1991)', '斯洛伐克人，约31%（1991年）', share=(31, 1991))
CAPR(CSF, 'place.prague', 'Prague', '布拉格')
# Czech Republic
A(CZ, GTY, PARL, '', N_, N_, T, 'Parliamentary republic under the constitution of 16 December 1992; the president elected by Parliament, directly from 2013', '1992年12月16日宪法下之议会共和国；总统由议会选出，2013年起直选')
A(CZ, LANG, 'lang.czech', 'official', N_, N_, T, 'Czech', '捷克语')
A(CZ, ETH, 'eth.czech', 'predominant', N_, N_, T, 'Czechs (with Moravians) about 90 per cent (1991)', '捷克人（含摩拉维亚人）约90%（1991年）')
CAPR(CZ, 'place.prague', 'Prague', '布拉格')
# Slovak Republic
A(SK, GTY, PARL, '', N_, N_, T, 'Parliamentary republic under the constitution of 1992; the president elected by the National Council, directly from 1999', '1992年宪法下之议会共和国；总统由国民议会选出，1999年起直选')
A(SK, LANG, 'lang.slovak', 'official', N_, N_, T, 'Slovak (State Language Act, 1995); Hungarian in minority districts', '斯洛伐克语（1995年《国语法》）；少数民族地区可用匈牙利语')
A(SK, ETH, 'eth.slovak', 'predominant', N_, N_, T, 'Slovaks, 86 per cent (census of 1991); Hungarians about 11 per cent', '斯洛伐克人，86%（1991年普查）；匈牙利人约11%', share=(86, 1991))
A(SK, ETH, 'eth.magyar', 'minor', N_, N_, F, 'Hungarians, 10.8 per cent (1991), 8.5 per cent (2011)', '匈牙利人，10.8%（1991年），8.5%（2011年）', share=(11, 1991))
A(SK, REL, CATH, 'majority', N_, N_, T, 'Catholics, 60 per cent (1991), 56 per cent (2021)', '天主教徒，60%（1991年），56%（2021年）', share=(60, 1991))
CAPR(SK, 'place.bratislava', 'Bratislava', '布拉迪斯拉发')

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def M(a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh):
    return (a, ay, am, W, ac, p, py, pm, W, pc, aen + ' ' + pen, azh + pzh)
def AP(v, y, what='published, enwiki infobox'):
    return (f'Area: {v:,} km² in {y} ({what}).', f'面积：{y}年{v:,}平方公里（{"公布数，英文维基信息框" if what.startswith("published") else what}）。')
def PC(v, y, kind='census'):
    m = f'{v:,}'
    return ((f'Population: census of {y}, {m} (enwiki).', f'人口：{y}年普查，{m}人（英文维基）。') if kind == 'census' else
            (f'Population: {m} in {y} (enwiki infobox).', f'人口：{y}年{m}人（英文维基信息框）。'))
def PE(v, y, why_en='rough estimate', why_zh='粗略估计'):
    return (f'Population: estimate for {y}, about {v} million ({why_en}).', f'人口：{y}年估计，约{v}百万（{why_zh}）。')
AUS_A, CZ_A, CS_A, HU_A, GDR_A, SK_A = AP(83879, 1934), AP(78871, 2000), AP(127900, 1986), AP(93030, 1990), AP(108333, 1990), AP(49035, 2000)
MEAS = {
    GR: [M(468.787, 1925, 'published', 'probable', *AP(468787, 1925), 62.411, 1925, 'census', 'probable', *PC(62411000, 1925, 'pub')),
         M(633.786, 1939, 'published', 'probable', *AP(633786, 1939), 79.375, 1939, 'census', 'probable', *PC(79375281, 1939)),
         M(823.505, 1940, 'published', 'disputed', 'Area: 823,505 km² in 1940 with the annexed lands (enwiki "Nazi Germany", after the Soldaten-Atlas of 1941); it includes the Protectorate, which counts to nobody under §7b, so it is an upper bound.',
           '面积：1940年连同被吞并之地823,505平方公里（英文维基“纳粹德国”，据1941年《士兵地图集》）；含按§7b不计入任何政权之保护国，故为上限。',
           109.518, 1940, 'published', 'disputed', 'Population: 109,518,183 in 1940 on the same territory (enwiki).', '人口：1940年同一领土109,518,183人（英文维基）。')],
    CS1: [M(140.8, 1921, 'published', 'probable', *AP(140800, 1921), 13.411, 1921, 'census', 'probable', *PC(13410750, 1921)),
          M(99.8, 1939, 'derived', 'disputed', 'Area: derived, 140,800 km² less about 29,000 ceded to Germany, 1,000 to Poland and 11,900 to Hungary (1938).', '面积：推算，140,800平方公里减去割让德国约29,000、波兰1,000、匈牙利11,900平方公里（1938年）。',
            10.0, 1939, 'estimate', 'disputed', *PE(10.0, 1939, 'after the cessions of about 4.9 million people', '割让约490万人之后'))],
    AT1: [M(83.879, 1923, 'published', 'probable', *AP(83879, 1923), 6.535, 1923, 'census', 'probable', *PC(6534481, 1923)),
          M(83.879, 1934, 'published', 'probable', *AP(83879, 1934), 6.760, 1934, 'census', 'probable', *PC(6760233, 1934))],
    HU1: [M(93.073, 1930, 'published', 'probable', *AP(93073, 1930), 8.688, 1930, 'census', 'probable', *PC(8688319, 1930)),
          M(172.149, 1941, 'published', 'probable', *AP(172149, 1941), 14.669, 1941, 'census', 'probable', *PC(14669100, 1941)),
          M(93.0, 1945, 'published', 'probable', 'Area: about 93,000 km² within the borders of 1937, restored by the armistice of 20 January 1945.', '面积：约93,000平方公里，即1945年1月20日停战协定恢复之1937年边界。',
            9.0, 1945, 'estimate', 'disputed', *PE(9.0, 1945, 'after the war losses and the Holocaust', '战争损失与大屠杀之后'))],
    CS3: [M(127.9, 1946, 'published', 'probable', *AP(127900, 1946), 12.164, 1947, 'census', 'probable', *PC(12164095, 1947))],
    HU2: [M(93.011, 1947, 'published', 'probable', *AP(93011, 1947), 9.205, 1949, 'census', 'probable', *PC(9204799, 1949))],
    CSS: [M(127.9, 1950, 'published', 'probable', *CS_A, 12.4, 1950, 'estimate', 'probable', *PE(12.4, 1950, 'between the censuses of 1947 and 1961', '介于1947年与1961年普查之间')),
          M(127.9, 1961, 'published', 'probable', *CS_A, 13.746, 1961, 'census', 'probable', *PC(13745577, 1961)),
          M(127.9, 1968, 'published', 'probable', *CS_A, 14.36, 1968, 'estimate', 'probable', *PE(14.36, 1968, 'official mid-year estimate', '官方年中估计')),
          M(127.9, 1980, 'published', 'probable', *CS_A, 15.283, 1980, 'census', 'probable', *PC(15283095, 1980))],
    HPR: [M(93.011, 1955, 'published', 'probable', *AP(93011, 1955), 9.8, 1955, 'estimate', 'probable', *PE(9.8, 1955, 'between the censuses of 1949 and 1960', '介于1949年与1960年普查之间')),
          M(93.011, 1970, 'published', 'probable', *AP(93011, 1970), 10.322, 1970, 'census', 'probable', *PC(10322099, 1970))],
    GDR: [M(108.333, 1960, 'published', 'probable', *GDR_A, 17.2, 1960, 'estimate', 'probable', *PE(17.2, 1960, 'between the 1950 and 1970 figures of the Statistisches Bundesamt', '介于联邦统计局1950年与1970年数字之间')),
          M(108.333, 1970, 'published', 'probable', *GDR_A, 17.068, 1970, 'published', 'probable', *PC(17068000, 1970, 'pub')),
          M(108.333, 1980, 'published', 'probable', *GDR_A, 16.74, 1980, 'estimate', 'probable', *PE(16.74, 1980, 'between the 1970 and 1990 figures', '介于1970年与1990年数字之间')),
          M(108.333, 1990, 'published', 'probable', *GDR_A, 16.111, 1990, 'published', 'probable', *PC(16111000, 1990, 'pub'))],
    AT2: [M(83.879, 1961, 'published', 'probable', *AP(83879, 1961), 7.074, 1961, 'census', 'probable', *PC(7073807, 1961)),
          M(83.879, 1981, 'published', 'probable', *AP(83879, 1981), 7.555, 1981, 'census', 'probable', *PC(7555338, 1981)),
          M(83.879, 2025, 'published', 'probable', *AP(83879, 2025), 9.2, 2025, 'estimate', 'probable', *PE(9.2, 2025, 'Statistik Austria, 1 January 2025, rounded', '奥地利统计局2025年1月1日数，取整'))],
    FRG: [M(248.6, 1960, 'published', 'probable', 'Area: about 248,600 km² with West Berlin (enwiki "West Germany").', '面积：约248,600平方公里，含西柏林（英文维基“西德”）。',
            55.43, 1960, 'estimate', 'probable', *PE(55.43, 1960, 'Statistisches Bundesamt, with West Berlin', '联邦统计局，含西柏林')),
          M(248.7, 1970, 'published', 'probable', 'Area: about 248,700 km² with West Berlin (enwiki "West Germany").', '面积：约248,700平方公里，含西柏林（英文维基“西德”）。',
            61.0, 1970, 'census', 'probable', *PE(61.0, 1970, 'census of 1970, rounded', '1970年普查，取整')),
          M(357.588, 2024, 'published', 'probable', *AP(357588, 2024), 83.6, 2024, 'estimate', 'probable', *PE(83.6, 2024, 'Destatis, rounded', '联邦统计局，取整'))],
    HU3: [M(93.03, 1990, 'published', 'probable', *HU_A, 10.375, 1990, 'census', 'probable', *PC(10375323, 1990)),
          M(93.03, 2022, 'published', 'probable', *AP(93030, 2022), 9.604, 2022, 'census', 'probable', *PC(9603634, 2022))],
    CSF: [M(127.9, 1991, 'published', 'probable', *AP(127900, 1991), 15.6, 1991, 'census', 'probable', *PE(15.6, 1991, 'census of 1991, rounded', '1991年普查，取整'))],
    CZ: [M(78.871, 2000, 'published', 'probable', *CZ_A, 10.33, 1993, 'estimate', 'probable', *PE(10.33, 1993, 'Czech Statistical Office, rounded', '捷克统计局，取整')),
         M(78.871, 2024, 'published', 'probable', *AP(78871, 2024), 10.9, 2024, 'estimate', 'probable', *PE(10.9, 2024, 'Czech Statistical Office, rounded', '捷克统计局，取整'))],
    SK: [M(49.035, 2000, 'published', 'probable', *SK_A, 5.34, 1993, 'estimate', 'probable', *PE(5.34, 1993, 'Statistical Office of the Slovak Republic, rounded', '斯洛伐克统计局，取整')),
         M(49.035, 2024, 'published', 'probable', *AP(49035, 2024), 5.42, 2024, 'estimate', 'probable', *PE(5.42, 2024, 'Statistical Office of the Slovak Republic, rounded', '斯洛伐克统计局，取整'))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= (e if e < 9000 else 2026), (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 6. events (§4a): phase boundaries explained (V35); existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def mark(eid, pid, marks, role='party'):
    rows = [x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid]
    if rows:
        for x in rows:
            if x['marks'] != marks:
                d._note('set_event_link', f'{eid};{pid}', f'marks {x["marks"] or "∅"} -> {marks}', W); x['marks'] = marks; d._touch('event_polities')
    else:
        d.link_event(eid, pid, role, marks, source=W)
PH_ = 'phase'
mark('E04297', GR, 'start')                  # German Revolution of 1918
mark('E04186', GR, PH_)                      # German invasion of Poland (1939)
mark('E03952', HPR, PH_)                     # Hungarian Revolution of 1956
mark('E03954', CSS, '')                      # Warsaw Pact invasion of Czechoslovakia (1968), inside the Prague Spring phase
mark('E04064', AT2, PH_)                     # 1995 enlargement of the European Union
mark('E03627', CZ, PH_); mark('E03627', SK, PH_); mark('E03627', HU3, '')   # 2004 enlargement of the European Union
mark('E03939', SK, '')                                                       # 2004 enlargement of NATO (Slovakia)
mark('E04190', GDR, ''); mark('E04190', HPR, ''); mark('E04190', CSS, '')    # Warsaw Pact (1955)
EVS = [
    ('Czechoslovak declaration of independence', '捷克斯洛伐克独立宣言', 'evt.independence', 1918, 1918, [(CS1, 'party', 'start'), (AH, 'affected', '')],
     'The National Committee in Prague proclaimed the independent Czechoslovak state (28 October 1918); the Slovak National Council joined it at Martin (30 October).',
     '布拉格民族委员会宣布独立之捷克斯洛伐克国家（1918年10月28日）；斯洛伐克民族委员会于马丁加入（10月30日）。'),
    ('Proclamation of the Republic of German-Austria', '德意志奥地利共和国之宣告', 'evt.independence', 1918, 1918, [(AT1, 'party', 'start'), (AH, 'affected', '')],
     'The Provisional National Assembly proclaimed German-Austria a democratic republic and part of the German republic (12 November 1918), the day after Charles I withdrew from affairs of state.',
     '临时国民议会宣布德意志奥地利为民主共和国及德意志共和国之一部分（1918年11月12日），时卡尔一世放弃国务之次日。'),
    ('Treaty of Trianon', '特里亚农条约', 'evt.treaty', 1920, 1920, [(HU1, 'party', ''), (CS1, 'party', ''), (FR3, 'party', ''), (UK, 'party', '')],
     'The Allied peace with Hungary (4 June 1920) left it about 28 per cent of the kingdom\'s former territory; about 3.3 million Magyars lived in the neighbouring states.',
     '协约国与匈牙利之和约（1920年6月4日）使之仅保留原王国领土约28%；约330万马扎尔人留居邻国。'),
    ('Self-elimination of the Austrian Parliament', '奥地利议会之“自我取消”', 'evt.coup', 1933, 1933, [(AT1, 'party', PH_)],
     'After all three presidents of the National Council resigned in a procedural dispute (4 March 1933), Dollfuss declared that parliament had eliminated itself and governed by emergency decree; police prevented it from reconvening (15 March).',
     '国民议会三位议长于程序争议中全部辞职（1933年3月4日）后，陶尔斐斯宣称议会已自我取消，以紧急命令施政；警察阻止其复会（3月15日）。'),
    ('Nazi seizure of power and the Enabling Act', '纳粹夺权与《授权法》', 'evt.constitution', 1933, 1933, [(GR, 'party', PH_)],
     'Hitler was appointed chancellor (30 January 1933); after the Reichstag fire decree the Reichstag passed the Enabling Act (23 March, in force 24 March), giving the government power to make laws without it.',
     '希特勒受任总理（1933年1月30日）；国会纵火案法令后，国会通过《授权法》（3月23日通过，24日生效），授予政府无需国会即可立法之权。'),
    ('Anschluss', '德奥合并', 'evt.annexation', 1938, 1938, [(AT1, 'party', 'end'), (GR, 'party', '')],
     'German troops entered Austria (12 March 1938) and the law on the reunification of Austria with the German Reich was promulgated (13 March), confirmed by a plebiscite (10 April).',
     '德军开入奥地利（1938年3月12日），颁布《奥地利与德国重新统一法》（3月13日），经公投确认（4月10日）。'),
    ('Munich Agreement', '慕尼黑协定', 'evt.treaty', 1938, 1938, [(CS1, 'affected', PH_), (GR, 'party', ''), (UK, 'party', ''), (FR3, 'party', '')],
     'Germany, the United Kingdom, France and Italy agreed (30 September 1938) that Czechoslovakia should cede the Sudetenland to Germany by 10 October; Czechoslovakia was not a party.',
     '德、英、法、意议定（1938年9月30日）捷克斯洛伐克须于10月10日前将苏台德割予德国；捷克斯洛伐克未参与。'),
    ('First Vienna Award', '第一次维也纳仲裁', 'evt.treaty', 1938, 1938, [(HU1, 'party', PH_), (CS1, 'affected', ''), (GR, 'party', '')],
     'German and Italian arbitration (2 November 1938) gave Hungary southern Slovakia and southern Carpathian Ruthenia, about 11,900 km² with about a million people.',
     '德意仲裁（1938年11月2日）将斯洛伐克南部与喀尔巴阡鲁塞尼亚南部划归匈牙利，约11,900平方公里，人口约百万。'),
    ('German occupation of Czechoslovakia', '德国占领捷克斯洛伐克', 'evt.invasion', 1939, 1939, [(CS1, 'affected', 'end'), (GR, 'party', '')],
     'After Slovakia declared independence (14 March 1939) and Hácha was pressed to sign in Berlin, German troops occupied Bohemia and Moravia (15 March), proclaimed a protectorate the next day.',
     '斯洛伐克宣布独立（1939年3月14日）、哈查于柏林被迫签字后，德军占领波希米亚与摩拉维亚（3月15日），次日宣布为保护国。'),
    ('German occupation of Hungary', '德国占领匈牙利', 'evt.invasion', 1944, 1944, [(HU1, 'affected', PH_), (GR, 'party', '')],
     'Operation Margarethe (19 March 1944): German troops occupied Hungary to stop it leaving the war; Horthy stayed regent but appointed Sztójay\'s pro-German government.',
     '玛格丽特行动（1944年3月19日）：德军占领匈牙利以阻其退出战争；霍尔蒂留任摄政，但任命亲德之斯托亚伊政府。'),
    ('German Instrument of Surrender', '德国投降书', 'evt.treaty', 1945, 1945, [(GR, 'party', 'end'), (USA, 'party', ''), (UK, 'party', ''), (USSR, 'party', '')],
     'The German armed forces surrendered unconditionally at Reims (7 May) and Berlin-Karlshorst (8 May 1945); the Allies assumed supreme authority by the Berlin Declaration (5 June 1945).',
     '德国武装部队于兰斯（5月7日）与柏林卡尔斯霍斯特（1945年5月8日）无条件投降；盟国以柏林宣言（1945年6月5日）接掌最高权力。'),
    ('1948 Czechoslovak coup d\'état', '1948年捷克斯洛伐克政变', 'evt.coup', 1948, 1948, [(CS3, 'party', 'end'), (CSS, 'party', 'start')],
     'After twelve non-communist ministers resigned, President Beneš accepted Gottwald\'s new government (25 February 1948) under pressure of the action committees and the workers\' militia.',
     '十二名非共产党部长辞职后，贝奈斯总统于行动委员会与工人民兵之压力下接受哥特瓦尔德之新政府（1948年2月25日）。'),
    ('Hungarian Constitution of 1949', '1949年匈牙利宪法', 'evt.constitution', 1949, 1949, [(HU2, 'party', 'end'), (HPR, 'party', 'start')],
     'The constitution of 20 August 1949, modelled on the Soviet constitution of 1936, made Hungary a People\'s Republic, a "state of workers and working peasants".',
     '1949年8月20日宪法仿1936年苏联宪法，定匈牙利为人民共和国、“工人与劳动农民之国家”。'),
    ('Austrian State Treaty', '奥地利国家条约', 'evt.treaty', 1955, 1955, [(AT2, 'party', 'start'), (USA, 'party', ''), (UK, 'party', ''), (FR4, 'party', ''), (USSR, 'party', '')],
     'Signed at the Belvedere (15 May 1955) and in force on 27 July, it ended the four-power occupation; the last troops left on 25 October and parliament declared permanent neutrality (26 October 1955).',
     '于美景宫签署（1955年5月15日），7月27日生效，结束四国占领；末批军队于10月25日撤离，国会宣布永久中立（1955年10月26日）。'),
    ('Paris Agreements (1954)', '巴黎协定（1954年）', 'evt.treaty', 1954, 1955, [(FRG, 'party', 'start'), (USA, 'party', ''), (UK, 'party', ''), (FR4, 'party', '')],
     'Signed on 23 October 1954 and in force on 5 May 1955, they ended the Occupation Statute and the Allied High Commission and admitted the Federal Republic to NATO.',
     '1954年10月23日签署、1955年5月5日生效，结束占领法规与盟国高级委员会，接纳联邦德国加入北约。'),
    ('Czechoslovak Constitution of 1960', '1960年捷克斯洛伐克宪法', 'evt.constitution', 1960, 1960, [(CSS, 'party', PH_)],
     'The constitution of 11 July 1960 declared that socialism had been achieved, renamed the state the Czechoslovak Socialist Republic and wrote the leading role of the KSČ into Article 4.',
     '1960年7月11日宪法宣布社会主义已建成，改国名为捷克斯洛伐克社会主义共和国，并将捷共之领导地位写入第4条。'),
    ('Prague Spring', '布拉格之春', 'evt.reform', 1968, 1968, [(CSS, 'party', PH_)],
     'From Dubček\'s election as first secretary (5 January 1968) the party\'s Action Programme relaxed censorship and promised "socialism with a human face", until the Warsaw Pact invasion (21 August 1968).',
     '自杜布切克当选第一书记（1968年1月5日）起，党之行动纲领放松审查，许诺“人性面孔之社会主义”，至华约入侵（1968年8月21日）止。'),
    ('Construction of the Berlin Wall', '修建柏林墙', 'evt.partition', 1961, 1961, [(GDR, 'party', PH_), (FRG, 'affected', '')],
     'Border troops sealed the sector boundary in Berlin (13 August 1961) and built a wall and fortified border that stopped the mass flight to the West.',
     '边防部队封锁柏林区界（1961年8月13日），筑墙并设防，阻止大批逃往西方。'),
    ('Peaceful Revolution', '和平革命', 'evt.revolution', 1989, 1990, [(GDR, 'party', PH_), (FRG, 'affected', '')],
     'Mass demonstrations (Leipzig, 9 October 1989), Honecker\'s fall and the opening of the Wall (9 November) led the People\'s Chamber to delete the SED\'s leading role (1 December 1989) and to free elections (18 March 1990).',
     '大规模示威（莱比锡，1989年10月9日）、昂纳克下台与柏林墙开放（11月9日），促使人民议院删除统一社会党之领导地位（1989年12月1日）并举行自由选举（1990年3月18日）。'),
    ('Velvet Revolution', '天鹅绒革命', 'evt.revolution', 1989, 1989, [(CSS, 'party', 'end'), (CSF, 'party', 'start')],
     'After the police broke up a student march (17 November 1989), mass demonstrations and a general strike (27 November) forced the Federal Assembly to repeal the party\'s leading role (29 November); Havel was elected president (29 December).',
     '警察驱散学生游行（1989年11月17日）后，大规模示威与总罢工（11月27日）迫使联邦议会废除党之领导地位（11月29日）；哈维尔当选总统（12月29日）。'),
    ('Proclamation of the Hungarian Republic (1989)', '匈牙利共和国之宣告（1989年）', 'evt.constitution', 1989, 1989, [(HPR, 'party', 'end'), (HU3, 'party', 'start')],
     'After the Round Table talks, the amended constitution (Act XXXI of 1989) removed the party\'s leading role and acting president Szűrös proclaimed the Republic of Hungary (23 October 1989).',
     '圆桌谈判后，修订宪法（1989年第31号法律）删除党之领导地位，代理总统苏罗什宣布成立匈牙利共和国（1989年10月23日）。'),
    ('German reunification', '两德统一', 'evt.unification', 1990, 1990, [(GDR, 'party', 'end'), (FRG, 'party', PH_)],
     'Under the Unification Treaty and the Two Plus Four Treaty, the GDR acceded to the Federal Republic under article 23 of the Basic Law (3 October 1990).',
     '依《统一条约》与《二加四条约》，民主德国依基本法第23条加入联邦德国（1990年10月3日）。'),
    ('Dissolution of Czechoslovakia', '捷克斯洛伐克解体', 'evt.partition', 1992, 1993, [(CSF, 'party', 'end'), (CZ, 'party', 'start'), (SK, 'party', 'start')],
     'The Federal Assembly\'s constitutional act of 25 November 1992 dissolved the federation at midnight on 31 December 1992; the Czech Republic and Slovakia became independent on 1 January 1993.',
     '联邦议会1992年11月25日之宪法法律使联邦于1992年12月31日午夜解体；捷克共和国与斯洛伐克于1993年1月1日独立。'),
    ('Fundamental Law of Hungary', '匈牙利基本法', 'evt.constitution', 2011, 2012, [(HU3, 'party', PH_)],
     'Adopted by the National Assembly (18 April 2011) and in force on 1 January 2012, it replaced the constitution of 1949/1989 and renamed the state Hungary.',
     '国会通过（2011年4月18日），2012年1月1日生效，取代1949/1989年宪法，并改国名为匈牙利。'),
    ('1969 West German federal election', '1969年西德联邦选举', 'evt.election', 1969, 1969, [(FRG, 'party', PH_)],
     'The election of 28 September 1969 allowed the SPD and FDP to form the first government without the CDU/CSU, with Brandt elected chancellor on 21 October.',
     '1969年9月28日选举使社民党与自民党首次组成不含联盟党之政府，勃兰特于10月21日当选总理。'),
    ('1970 Austrian legislative election', '1970年奥地利国民议会选举', 'evt.election', 1970, 1970, [(AT2, 'party', PH_)],
     'The SPÖ became the largest party (1 March 1970) and Kreisky formed a minority government (21 April), followed by absolute majorities in 1971, 1975 and 1979.',
     '社民党成为第一大党（1970年3月1日），克莱斯基组成少数政府（4月21日），继而于1971、1975、1979年获绝对多数。')]
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    links = [(p, r or 'affected', m) for p, r, m in links]
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 7. administrations (W10; with the G09 close items: Danzig, the Saar)
ALLIES = ';'.join([USA, UK, FR4, USSR])
for kw in [
        dict(name_en='Free City of Danzig (1920–1939)', name_zh='但泽自由市（1920—1939年）', type='protectorate', start=1920, end=1939, admin_polity_ids=POL2, native_polity_id='',
             present_day_codes='POL', wikidata='Q216173', source=W,
             note_en='A city-state under the protection of the League of Nations, with its own constitution and senate, whose foreign relations Poland conducted (recorded i2_t1, S230 X0917); annexed by Germany on 1 September 1939.',
             note_zh='受国际联盟保护之城邦，自有宪法与参议院，外交由波兰主导（记为i2_t1，S230 X0917）；1939年9月1日为德国吞并。'),
        dict(name_en='Territory of the Saar Basin (1920–1935)', name_zh='萨尔盆地地区（1920—1935年）', type='international_administration', start=1920, end=1935, admin_polity_ids='', native_polity_id='',
             present_day_codes='DEU', wikidata='Q170361', source=W,
             note_en='Governed by a League of Nations commission under the Treaty of Versailles, with the coal mines owned by France (recorded with Danzig, S230 X0917); returned to Germany after the plebiscite of 13 January 1935 (1 March 1935).',
             note_zh='依凡尔赛条约由国际联盟委员会治理，煤矿归法国所有（与但泽同记，S230 X0917）；1935年1月13日公投后归还德国（1935年3月1日）。'),
        dict(name_en='Protectorate of Bohemia and Moravia (1939–1945)', name_zh='波希米亚和摩拉维亚保护国（1939—1945年）', type='protectorate', start=1939, end=1945, admin_polity_ids=GR, native_polity_id=CS1,
             present_day_codes='CZE', wikidata='Q152750', source=W,
             note_en='Proclaimed by Hitler on 16 March 1939: a Czech president and government under the Reich Protector, who held supreme authority (recorded i2_t2, S230 X0919); liberated in May 1945.',
             note_zh='希特勒于1939年3月16日宣布成立：捷克总统与政府在握有最高权力之帝国保护长官之下（记为i2_t2，S230 X0919）；1945年5月解放。'),
        dict(name_en='Slovak Republic (1939–1945)', name_zh='斯洛伐克共和国（1939—1945年）', type='client_state', start=1939, end=1945, admin_polity_ids=GR, native_polity_id='',
             present_day_codes='SVK', wikidata='Q154401', source=W + ';' + AVA,
             note_en='Tiso\'s Slovak State, proclaimed on 14 March 1939, which under the Treaty of Protection conducted its foreign affairs in close agreement with Germany (recorded i2_t1, S238); Germany occupied it after the Slovak National Uprising (1944); taken by the Red Army (April 1945).',
             note_zh='蒂索之斯洛伐克国，1939年3月14日宣布成立，依《保护条约》须与德国密切协商处理外交（记为i2_t1，S238）；斯洛伐克民族起义（1944年）后为德国占领；1945年4月为红军攻占。'),
        dict(name_en='Allied-occupied Germany (1945–1955)', name_zh='盟国占领下之德国（1945—1955年）', type='occupation_zone', start=1945, end=1955, admin_polity_ids=ALLIES, native_polity_id=GR,
             present_day_codes='DEU', wikidata='Q2415901', source=W,
             note_en='Four zones under the Allied Control Council from the Berlin Declaration (5 June 1945) (recorded i2_t2, S230 X0921); from 1949 the Allied High Commission over the Federal Republic (to 5 May 1955) and the Soviet Control Commission over the GDR (to 25 March 1954).',
             note_zh='自柏林宣言（1945年6月5日）起由盟国管制委员会治理之四个占领区（记为i2_t2，S230 X0921）；1949年起盟国高级委员会监管联邦德国（至1955年5月5日），苏联管制委员会监管民主德国（至1954年3月25日）。'),
        dict(name_en='Allied-occupied Austria (1945–1955)', name_zh='盟国占领下之奥地利（1945—1955年）', type='occupation_zone', start=1945, end=1955, admin_polity_ids=ALLIES, native_polity_id=AT1,
             present_day_codes='AUT', wikidata='Q596239', source=W,
             note_en='Four zones and a four-power Vienna under the Allied Council, which could block the Austrian government\'s laws (recorded i2_t2, S230 X0921), until the State Treaty took effect (27 July 1955).',
             note_zh='四个占领区与四国共管之维也纳，受可阻止奥地利政府立法之盟国理事会管辖（记为i2_t2，S230 X0921），至国家条约生效（1955年7月27日）。'),
        dict(name_en='Saar Protectorate (1947–1956)', name_zh='萨尔保护国（1947—1956年）', type='protectorate', start=1947, end=1956, admin_polity_ids=FR4, native_polity_id=GR,
             present_day_codes='DEU', wikidata='Q310293', source=W,
             note_en='A state with its own constitution in economic union with France, whose High Commissioner held supervisory powers and which France represented abroad (recorded i2_t1, S230 X0922); joined the Federal Republic on 1 January 1957 after the referendum of 1955.',
             note_zh='自有宪法、与法国结成经济联盟之国家，法国高级专员握有监督权并代表其对外（记为i2_t1，S230 X0922）；1955年公投后于1957年1月1日加入联邦德国。')]:
    d.add_administration(certainty='probable', **kw)

# ------------------------------------------------------------------ 8. Cliopatria crosswalk (v0.21, cloned 2026-11-19)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(GR, 'Weimar Republic', 'part', 'Q41304', 'Snapshots 1920–1935 (453.5 to 481.7 thousand km²) (date_check: the layer runs to 1935, two years past the Nazi seizure of power)', '快照1920—1935年（453.5至481.7千平方公里）（date_check：该层延至1935年，较纳粹夺权晚两年）')
CW(GR, 'Nazi Germany', 'part', 'Q7318', 'Snapshots 1936–1944 (498.0 to 3,309.3 thousand km²; from 1940 with the occupied countries) (date_check: starts 1936)', '快照1936—1944年（498.0至3309.3千平方公里；1940年起含被占领诸国）（date_check：始于1936年）')
CW(CS1, 'Czechoslovakia', 'part', 'Q33946', 'Snapshots 1919–1938 (120.9 to 145.0 thousand km²; 85.9 in 1938 after Munich)', '快照1919—1938年（120.9至145.0千平方公里；慕尼黑协定后1938年为85.9）')
CW(CS3, 'Czechoslovakia', 'part', 'Q33946', 'Snapshots 1947–1948 (129.6 thousand km²)', '快照1947—1948年（129.6千平方公里）')
CW(CSS, 'Czechoslovakia', 'part', 'Q33946', 'Snapshots 1949–1968 (129.2 to 129.6 thousand km²) (date_check: no layer for 1969–1990)', '快照1949—1968年（129.2至129.6千平方公里）（date_check：1969—1990年无图层）')
CW(CSF, 'Czechoslovakia', 'part', 'Q33946', 'Snapshot 1991 (129.2 thousand km²)', '快照1991年（129.2千平方公里）')
CW(AT1, 'Republic of Austria', 'same', 'Q40', 'Snapshots 1919–1937 (85.3 to 87.2 thousand km²)', '快照1919—1937年（85.3至87.2千平方公里）')
CW(AT2, 'Second Republic of Austria', 'same', 'Q187830', 'Snapshots 1946–2024 (59.8 thousand km² in 1946, then 85.1 to 85.3); the Wikidata item is "History of Austria" (date_check: ours starts 1955)', '快照1946—2024年（1946年59.8千平方公里，其后85.1至85.3）；维基数据项为“奥地利历史”（date_check：本库自1955年起算）')
CW(HU1, 'Hungarian Republic', 'same', 'Q28', 'Snapshots 1920–1943 (92.1 to 174.0 thousand km²) under a republican name; the 1919 snapshot (119.6) belongs to the recorded regimes of 1918–1920 (date_check: no layer for 1944–1946)', '快照1920—1943年（92.1至174.0千平方公里），以共和国之名；1919年快照（119.6）属已记录之1918—1920年诸政权（date_check：1944—1946年无图层）')
CW(HU2, 'Hungary', 'part', 'Q28513', 'Snapshots 1947–1949 (92.0 thousand km²); the Wikidata item is Austria-Hungary\'s', '快照1947—1949年（92.0千平方公里）；维基数据项为奥匈帝国者')
CW(HU3, 'Hungary', 'part', 'Q28513', 'Snapshots 1990–2024 (91.9 to 92.1 thousand km²); the Wikidata item is Austria-Hungary\'s', '快照1990—2024年（91.9至92.1千平方公里）；维基数据项为奥匈帝国者')
CW(HPR, 'Hungarian People\'s Republic', 'same', 'Q16410', 'Snapshots 1950–1955 and 1958–1989 (92.0 to 92.1 thousand km²)', '快照1950—1955年与1958—1989年（92.0至92.1千平方公里）')
CW(HPR, 'Hungarian Nationalists', 'part', 'Q28513', 'Snapshot 1956–1957 (92.0 thousand km²): the revolution of 1956, part of this polity; the Wikidata item is Austria-Hungary\'s', '快照1956—1957年（92.0千平方公里）：1956年革命，属本政权；维基数据项为奥匈帝国者')
CW(GDR, 'German Democratic Republic', 'same', 'Q16957', 'Snapshots 1949–1990 (112.4 to 113.2 thousand km²) (date_check: ours starts 1954)', '快照1949—1990年（112.4至113.2千平方公里）（date_check：本库自1954年起算）')
CW(FRG, 'Federal Republic of Germany', 'same', 'Q713750', 'Snapshots 1950–1990 (244.2 to 247.3 thousand km²) (date_check: ours starts 1955)', '快照1950—1990年（244.2至247.3千平方公里）（date_check：本库自1955年起算）')
CW(FRG, 'Federated Republic of Germany', 'same', 'Q183', 'Snapshots 1991–2024 (360.6 thousand km²), reunified Germany', '快照1991—2024年（360.6千平方公里），统一后之德国')
CW(CZ, 'Czech Republic', 'same', 'Q213', 'Snapshots 1992–2024 (80.3 thousand km²) (date_check: the 1992 snapshot is before independence)', '快照1992—2024年（80.3千平方公里）（date_check：1992年快照早于独立）')
CW(SK, 'Slovakia', 'same', 'Q33946', 'Snapshots 1992–2024 (49.2 thousand km²); the Wikidata item is Czechoslovakia\'s (date_check: the 1992 snapshot is before independence)', '快照1992—2024年（49.2千平方公里）；维基数据项为捷克斯洛伐克者（date_check：1992年快照早于独立）')

# ------------------------------------------------------------------ 9. flags (§7c; Commons files checked through the enwiki API, 2026-11-19)
CSFLAG = ('Flag of the Czech Republic.svg', 'Flag of Czechoslovakia', '捷克斯洛伐克国旗',
          'The white-red flag with the blue wedge, adopted on 30 March 1920 and kept by the Czech Republic (enwiki "Flag of the Czech Republic").',
          '1920年3月30日采用之白红旗加蓝色三角，捷克共和国沿用（英文维基“捷克国旗”）。')
for pid, s, e, f, ev_, en, zh, cert, nen, nzh in [
        (GR, 1919, 1933, 'Flag of Germany (1919–1933).svg', 'official', 'Black-red-gold flag of the Weimar Republic', '魏玛共和国黑红金旗', 'probable',
         'The black-red-gold tricolour of the Weimar constitution (art. 3, 1919) (enwiki "Flag of Germany").', '魏玛宪法（第3条，1919年）之黑红金三色旗（英文维基“德国国旗”）。'),
        (GR, 1933, 1935, 'Flag of Germany (1867–1918).svg', 'official', 'Black-white-red flag (1933)', '黑白红旗（1933年）', 'probable',
         'The imperial black-white-red flag restored by decree (12 March 1933), flown together with the swastika flag (enwiki "Flag of Germany").', '以命令恢复之帝国黑白红旗（1933年3月12日），与卐字旗并挂（英文维基“德国国旗”）。'),
        (GR, 1935, 1945, 'Flag of Germany (1935–1945).svg', 'official', 'Swastika flag', '卐字旗', 'probable',
         'The NSDAP flag made the sole national flag by the Reich Flag Law, one of the Nuremberg Laws (15 September 1935) (enwiki "Flag of Germany").', '依纽伦堡法之一《帝国国旗法》（1935年9月15日）定为唯一国旗之纳粹党旗（英文维基“德国国旗”）。'),
        (CS1, 1918, 1920, 'Flag of Bohemia.svg', 'attested', 'White-red flag', '白红旗', 'probable',
         'The white-red Bohemian colours used until the state flag was adopted (enwiki "Flag of the Czech Republic").', '国旗采用前所用之波希米亚白红色（英文维基“捷克国旗”）。'),
        (CS1, 1920, 1939, *CSFLAG[:1], 'official', *CSFLAG[1:3], 'probable', *CSFLAG[3:]),
        (CS3, 1945, 1948, *CSFLAG[:1], 'official', *CSFLAG[1:3], 'probable', *CSFLAG[3:]),
        (CSS, 1948, 1989, *CSFLAG[:1], 'official', *CSFLAG[1:3], 'probable', *CSFLAG[3:]),
        (CSF, 1989, 1992, *CSFLAG[:1], 'official', *CSFLAG[1:3], 'probable', *CSFLAG[3:]),
        (CZ, 1993, '', *CSFLAG[:1], 'official', 'Flag of the Czech Republic', '捷克国旗', 'probable',
         'The Czechoslovak flag kept by the Czech Republic in breach of the dissolution act (enwiki "Flag of the Czech Republic").', '捷克共和国违反解体法而沿用之捷克斯洛伐克国旗（英文维基“捷克国旗”）。'),
        (AT1, 1918, 1938, 'Flag of Austria.svg', 'official', 'Red-white-red flag', '红白红旗', 'probable',
         'The red-white-red flag adopted by the Provisional National Assembly (31 October 1918) (enwiki "Flag of Austria").', '临时国民议会采用之红白红旗（1918年10月31日）（英文维基“奥地利国旗”）。'),
        (AT2, 1955, '', 'Flag of Austria.svg', 'official', 'Red-white-red flag', '红白红旗', 'probable',
         'The red-white-red flag restored in 1945 (enwiki "Flag of Austria").', '1945年恢复之红白红旗（英文维基“奥地利国旗”）。'),
        (HU1, 1920, 1946, 'Flag of Hungary (1915-1918, 1919-1946).svg', 'official', 'Hungarian tricolour with the crowned arms', '饰冠冕国徽之匈牙利三色旗', 'probable',
         'The red-white-green tricolour with the arms under the Holy Crown (enwiki "Flag of Hungary").', '红白绿三色旗，饰圣冠下之国徽（英文维基“匈牙利国旗”）。'),
        (HU2, 1946, 1949, 'Flag of Hungary (1946-1949, 1956-1957).svg', 'official', 'Hungarian tricolour with the Kossuth arms', '饰科苏特国徽之匈牙利三色旗', 'probable',
         'The tricolour with the crownless Kossuth arms of the republic (enwiki "Flag of Hungary").', '饰共和国无冠科苏特国徽之三色旗（英文维基“匈牙利国旗”）。'),
        (HPR, 1949, 1956, 'Flag of Hungary (1949-1956).svg', 'official', 'Flag with the Rákosi arms', '饰拉科西国徽之国旗', 'probable',
         'The tricolour with the communist arms of 1949; the revolutionaries cut the arms out in October 1956 (enwiki "Flag of Hungary").', '饰1949年共产主义国徽之三色旗；1956年10月革命者将国徽剪去（英文维基“匈牙利国旗”）。'),
        (HPR, 1957, 1989, 'Flag of Hungary.svg', 'official', 'Plain Hungarian tricolour', '无饰匈牙利三色旗', 'probable',
         'The plain tricolour fixed by the constitutional amendment of 1957 (enwiki "Flag of Hungary").', '1957年修宪确定之无饰三色旗（英文维基“匈牙利国旗”）。'),
        (HU3, 1989, '', 'Flag of Hungary.svg', 'official', 'Flag of Hungary', '匈牙利国旗', 'probable',
         'The plain red-white-green tricolour (enwiki "Flag of Hungary").', '红白绿无饰三色旗（英文维基“匈牙利国旗”）。'),
        (GDR, 1954, 1959, 'Flag of Germany.svg', 'official', 'Black-red-gold flag', '黑红金旗', 'probable',
         'The plain black-red-gold tricolour, the same as the Federal Republic\'s, until the arms were added (enwiki "Flag of East Germany").', '加饰国徽前与联邦德国相同之黑红金三色旗（英文维基“东德国旗”）。'),
        (GDR, 1959, 1990, 'Flag of East Germany.svg', 'official', 'Flag of the GDR', '民主德国国旗', 'probable',
         'The tricolour with the hammer, compass and wreath of rye (law of 1 October 1959) (enwiki "Flag of East Germany").', '饰锤子、圆规与黑麦穗环之三色旗（1959年10月1日法律）（英文维基“东德国旗”）。'),
        (FRG, 1955, '', 'Flag of Germany.svg', 'official', 'Flag of Germany', '德国国旗', 'probable',
         'The black-red-gold tricolour of the Basic Law (art. 22) (enwiki "Flag of Germany").', '基本法（第22条）之黑红金三色旗（英文维基“德国国旗”）。'),
        (SK, 1993, '', 'Flag of Slovakia.svg', 'official', 'Flag of Slovakia', '斯洛伐克国旗', 'probable',
         'The white-blue-red tricolour with the arms (constitution of 1992) (enwiki "Flag of Slovakia").', '饰国徽之白蓝红三色旗（1992年宪法）（英文维基“斯洛伐克国旗”）。')]:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=ev_, source=W, name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=CE, **kw))
X(name_en='Hungarian People\'s Republic, Hungarian Soviet Republic and the restored republic, 1918–1920', name_zh='匈牙利人民共和国、匈牙利苏维埃共和国与恢复之共和国，1918—1920年',
  start=1918, end=1920, start_precision='exact', end_precision='exact', outcome='i3', related_polity_id=HU1, source=W + ';' + WSH,
  reason_en='Tested (S230 C108; D1 a): three regimes each held Hungary for under a year (I3): Károlyi\'s People\'s Republic (16 November 1918 – 21 March 1919), the Soviet Republic of the Revolutionary Governing Council (21 March – 1 August 1919; a communist state form, R1, v1.14), and the restored People\'s Republic and the "Hungary" of Friedrich and Huszár (from 7 August 1919, with Budapest under Romanian occupation to 14 November) until the kingdom was restored (1 March 1920). As the Russian Provisional Government (S55 D3, X0786). Under D1 b the two republics would be one polity with a gap.',
  reason_zh='经检验（S230 C108；D1 a）：三个政权各控制匈牙利不足一年（I3）：卡罗伊之人民共和国（1918年11月16日—1919年3月21日）、革命执政委员会之苏维埃共和国（1919年3月21日—8月1日；共产主义国家形态，R1，v1.14），以及恢复之人民共和国与弗里德里希、胡萨尔之“匈牙利”（1919年8月7日起，布达佩斯为罗马尼亚占领至11月14日），至恢复王国（1920年3月1日）。同俄国临时政府（S55 D3，X0786）。若取D1 b则两共和国为一个有中断之政权。')
X(name_en='Slovak Republic (1939–1945)', name_zh='斯洛伐克共和国（1939—1945年）', start=1939, end=1945, start_precision='exact', end_precision='exact', outcome='i2_t1',
  related_polity_id=GR, source=W + ';' + AVA,
  reason_en='S230 (settled by the text): Tiso\'s Slovak State, proclaimed on 14 March 1939, had its own constitution (21 July 1939), army and diplomatic recognition, but by the Treaty of Protection (23 March 1939) it conducted its foreign affairs in close agreement with the German government (art. 4) and organised its army in close agreement with the Wehrmacht (art. 3), with a German military zone (art. 2): I2 T1. Germany occupied it after the Slovak National Uprising (August 1944); the Red Army took Bratislava (4 April 1945). Administrations: client state (S238).',
  reason_zh='S230（以条约文本定之）：蒂索之斯洛伐克国于1939年3月14日宣布成立，自有宪法（1939年7月21日）、军队与外交承认，惟依《保护条约》（1939年3月23日）须与德国政府密切协商处理外交（第4条），并与德国国防军密切协商组建军队（第3条），另设德国军事区（第2条）：I2 T1。斯洛伐克民族起义（1944年8月）后为德国占领；红军攻占布拉迪斯拉发（1945年4月4日）。属地表：附庸国（S238）。')
assert len(XR) == 2, XR

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the German Empire and Austria-Hungary (S237), Poland 1918– (S233); rubric §5: the United Kingdom 1816–1870, the USSR.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of Central Europe.', '中欧通行之技术。')
NATO_C = g('C', 'Small conscript army within NATO.', '北约内之小规模征兵军队。')
NEUT = g('C', 'Small army of a permanently neutral state.', '永久中立国之小规模军队。')
RT = {}
RT[GR] = [
    CC(g('B', 'Second industrial economy of Europe, wrecked by the inflation of 1923 and the Depression (six million unemployed).', '欧洲第二大工业经济，为1923年通胀与大萧条（六百万失业）重创。'),
       g('C', 'Versailles limited the Reichswehr to 100,000 men without tanks or aircraft.', '凡尔赛条约限国防军十万人，无坦克与飞机。'),
       g('A', 'Weimar culture: the Bauhaus, Brecht, Thomas Mann, expressionist film.', '魏玛文化：包豪斯、布莱希特、托马斯·曼、表现主义电影。'),
       g('A', 'Quantum mechanics at Göttingen (Heisenberg, Born); a leading share of science Nobel prizes.', '哥廷根之量子力学（海森堡、玻恩）；科学诺贝尔奖居前列。'),
       g('C', 'Twenty cabinets in fourteen years; presidential rule by decree under article 48 from 1930.', '十四年间二十届内阁；1930年起依第48条以总统命令施政。'),
       g('B', 'Unemployment insurance (1927) and the eight-hour day; mass unemployment after 1929.', '失业保险（1927年）与八小时工作制；1929年后大规模失业。')),
    CC(g('B', 'Recovery through rearmament and public works under autarky and exchange controls.', '在自给自足与外汇管制下以重整军备与公共工程复苏。'),
       g('A', 'Rearmament and conscription (1935) built the strongest army in Europe by 1939.', '重整军备与征兵（1935年）至1939年建成欧洲最强陆军。'),
       g('D', 'Book burnings and the expulsion of Jewish and dissident artists and scholars.', '焚书，驱逐犹太及异见艺术家与学者。'),
       g('A', 'Nuclear fission discovered in Berlin (Hahn and Strassmann, 1938); jet and rocket research.', '柏林发现核裂变（哈恩与施特拉斯曼，1938年）；喷气与火箭研究。'),
       g('D', 'One-party dictatorship: Gleichschaltung, the Gestapo, concentration camps, rule outside the law.', '一党专政：一体化、盖世太保、集中营，法外统治。'),
       g('D', 'The Nuremberg Laws (1935) and the November pogrom (1938) against the Jews.', '针对犹太人之纽伦堡法（1935年）与十一月大屠杀（1938年）。')),
    CC(g('C', 'War economy run on plunder and the forced labour of millions.', '依靠掠夺与数百万强迫劳工之战争经济。'),
       g('A', 'Conquered most of continental Europe (1939–1942); defeated by the Allied coalition.', '征服欧洲大陆大部（1939—1942年）；为盟国联盟击败。'),
       g('D', 'Censorship and propaganda; culture plundered across occupied Europe.', '审查与宣传；掠夺被占领欧洲之文化。'),
       g('A', 'First jet fighter (Me 262) and ballistic missile (V-2).', '首款喷气战斗机（Me 262）与弹道导弹（V-2）。'),
       g('D', 'Genocidal occupation regimes; the state collapsed in total defeat.', '实行种族灭绝之占领统治；国家于彻底战败中崩溃。'),
       g('D', 'The Holocaust: six million Jews murdered; Germany itself destroyed by bombing.', '大屠杀：六百万犹太人遇害；德国本土为轰炸所毁。'))]
RT[CS1] = [
    CC(g('A', 'Inherited about 70 per cent of Austria-Hungary\'s industry: Škoda, Baťa, among the ten largest industrial producers.', '继承奥匈约70%之工业：斯柯达、巴塔，跻身十大工业生产国。'),
       g('B', 'A well-armed army and border fortifications; a leading arms exporter (Škoda, Zbrojovka Brno).', '装备精良之军队与边境要塞；主要军火出口国（斯柯达、布尔诺兵工厂）。'),
       g('B', 'Čapek, Hašek, Janáček and Kafka\'s Prague.', '恰佩克、哈谢克、雅那切克与卡夫卡之布拉格。'),
       g('B', 'Škoda engineering and Baťa\'s mass shoe production; Čapek coined "robot".', '斯柯达机械与巴塔制鞋大规模生产；恰佩克创“机器人”一词。'),
       g('A', 'The only lasting parliamentary democracy in Central Europe between the wars.', '两次大战间中欧唯一持久之议会民主国家。'),
       g('B', 'Social insurance (1924) and near-universal literacy in the Czech lands.', '社会保险（1924年）；捷克诸地识字率近乎普及。')),
    CC(g('C', 'Lost the industrial Sudetenland and its border regions.', '丧失工业化之苏台德与边境地区。'),
       g('D', 'Gave up its fortifications without a fight (1938) and was occupied unresisting (1939).', '未战而放弃要塞（1938年），未抵抗即被占领（1939年）。'),
       g('C', 'Censorship tightened; Čapek died in December 1938.', '审查收紧；恰佩克于1938年12月去世。'),
       g('C', 'Industry cut off from the ceded areas.', '工业与割让地区分离。'),
       g('D', 'Rule by enabling act with two permitted parties; the state dismembered in March 1939.', '以授权法统治，仅准两党；1939年3月国家被肢解。'),
       g('C', 'Refugees from the ceded areas; anti-Jewish measures began.', '割让地区之难民；开始实行反犹措施。'))]
RT[AT1] = [
    CC(g('C', 'Hyperinflation (1922), the League of Nations loan and the Creditanstalt collapse (1931).', '恶性通胀（1922年）、国联贷款与联合信贷银行倒闭（1931年）。'),
       g('D', 'Saint-Germain limited the army to 30,000; party militias rivalled it.', '圣日耳曼条约限军队三万人；政党民兵与之抗衡。'),
       g('A', 'The Vienna Circle, Freud, Schoenberg\'s twelve-tone school.', '维也纳学派、弗洛伊德、勋伯格之十二音学派。'),
       g('B', 'Vienna medicine and physics (Pauli, Schrödinger trained there).', '维也纳医学与物理学（泡利、薛定谔于此受训）。'),
       g('C', 'Polarised coalitions; the Palace of Justice fire (1927) and armed party militias.', '两极化之联合政府；司法宫纵火案（1927年）与武装政党民兵。'),
       g('B', 'Red Vienna\'s council housing for over 60,000 flats.', '红色维也纳为逾六万户提供之市政住房。')),
    CC(g('D', 'Unemployment about a quarter of the workforce.', '失业约占劳动力四分之一。'),
       g('D', 'Annexed in 1938 without resistance.', '1938年未抵抗即被吞并。'),
       g('B', 'Vienna\'s musical and literary life continued under censorship.', '维也纳音乐与文学生活于审查下延续。'),
       TC,
       g('D', 'Dictatorship without parliament; civil war (February 1934) and the Nazi putsch (July 1934).', '无议会之专政；内战（1934年2月）与纳粹政变（1934年7月）。'),
       g('C', 'Social democratic housing and unions dissolved.', '社会民主党之住房计划与工会被解散。'))]
RT[HU1] = [
    CC(g('C', 'An agrarian economy that lost two-thirds of its territory at Trianon.', '于特里亚农丧失三分之二领土之农业经济。'),
       g('C', 'Trianon limited the army to 35,000; secret rearmament after 1938.', '特里亚农限军队三万五千人；1938年后秘密重整军备。'),
       g('B', 'Bartók and Kodály.', '巴托克与柯达伊。'),
       g('B', 'Szent-Györgyi\'s vitamin C (Nobel prize, 1937).', '圣捷尔吉之维生素C（诺贝尔奖，1937年）。'),
       g('C', 'Bethlen\'s consolidation with a restricted, open-ballot franchise.', '贝特伦之稳定，选举权受限且公开投票。'),
       g('C', 'The numerus clausus (1920) and rural poverty.', '大学名额限制法（1920年）与农村贫困。')),
    CC(g('C', 'War production and food exports to Germany.', '战争生产与向德国出口粮食。'),
       g('C', 'Joined the invasions of Yugoslavia and the Soviet Union; the Second Army destroyed on the Don (1943).', '参与入侵南斯拉夫与苏联；第二集团军于顿河覆灭（1943年）。'),
       g('C', 'Cultural life under anti-Jewish laws.', '反犹法律下之文化生活。'), TC,
       g('D', 'Three anti-Jewish laws (1938–1941) and alliance with the Axis.', '三部反犹法（1938—1941年）与轴心同盟。'),
       g('D', 'Jewish labour service and the Kamianets-Podilskyi massacre (1941).', '犹太人劳动服役与卡缅涅茨-波多利斯基大屠杀（1941年）。')),
    CC(g('D', 'War destruction and the worst hyperinflation ever recorded (pengő, 1946).', '战争破坏与有记录以来最严重之恶性通胀（彭戈，1946年）。'),
       g('D', 'Overrun by the Red Army; Budapest besieged and taken (February 1945).', '为红军攻占；布达佩斯被围并陷落（1945年2月）。'),
       g('C', 'Limited evidence; cultural life disrupted by war.', '证据有限；文化生活为战争打断。'), TC,
       g('D', 'German occupation, the Arrow Cross coup and two rival governments.', '德国占领、箭十字党政变与两个对立政府。'),
       g('D', 'About 437,000 Jews deported to Auschwitz (1944); the siege of Budapest.', '约43.7万犹太人被驱往奥斯维辛（1944年）；布达佩斯之围。'))]
RT[CS3] = [
    CC(g('C', 'Reconstruction and nationalisation of key industries (1945); the two-year plan.', '重建与主要工业国有化（1945年）；两年计划。'),
       g('C', 'Army rebuilt with Soviet equipment.', '以苏联装备重建军队。'),
       g('C', 'Cultural life revived in a National Front framework.', '于民族阵线框架内复兴之文化生活。'), TC,
       g('C', 'Limited pluralism of the National Front; communist control of the police.', '民族阵线之有限多元；共产党控制警察。'),
       g('C', 'Expulsion of about three million Germans; land reform.', '驱逐约三百万德意志人；土地改革。'))]
RT[HU2] = [
    CC(g('C', 'Stabilisation with the forint (August 1946) after record hyperinflation.', '于创纪录恶性通胀后以福林稳定币值（1946年8月）。'),
       g('D', 'Small army under the Allied Control Commission.', '盟国管制委员会下之小规模军队。'),
       g('C', 'Limited evidence; cultural life revived.', '证据有限；文化生活复兴。'), TC,
       g('D', 'The communists\' salami tactics and the rigged election of 1947.', '共产党之“香肠战术”与1947年舞弊选举。'),
       g('C', 'Land reform (1945) distributed the great estates.', '土地改革（1945年）分配大地产。'))]
RT[CSS] = [
    CC(g('C', 'Collectivisation and heavy industry under Soviet-style plans.', '集体化与苏式计划下之重工业。'),
       g('B', 'A large Warsaw Pact army and a major arms exporter.', '华约内之大规模军队与主要军火出口国。'),
       g('C', 'Socialist realism under censorship.', '审查下之社会主义现实主义。'),
       g('B', 'Wichterle\'s soft contact lens (1959) and engineering industry.', '威克特勒之软性隐形眼镜（1959年）与机械工业。'),
       g('D', 'Show trials (Slánský, 1952) and labour camps.', '公审（斯兰斯基，1952年）与劳改营。'),
       g('C', 'Full employment and universal health care amid repression.', '镇压之下之充分就业与全民医疗。')),
    CC(g('C', 'Recession of 1962–1963 and Šik\'s reform proposals.', '1962—1963年衰退与希克之改革方案。'),
       g('B', 'A large Warsaw Pact army.', '华约内之大规模军队。'),
       g('A', 'The Czechoslovak New Wave in film (Forman, Menzel); Kundera and Havel.', '捷克斯洛伐克电影新浪潮（福尔曼、门策尔）；昆德拉与哈维尔。'),
       g('B', 'Contact lenses in mass production; machine-building.', '隐形眼镜量产；机械制造。'),
       g('C', 'A party-state loosening after de-Stalinisation.', '去斯大林化后渐松动之党国。'),
       g('B', 'Rising living standards and social services.', '生活水平与社会服务提高。')),
    CC(g('C', 'Reform plans for a market element, cut short.', '引入市场成分之改革计划，旋即中止。'),
       g('D', 'Occupied by Warsaw Pact armies without resistance (August 1968).', '未抵抗即为华约军队占领（1968年8月）。'),
       g('A', 'The Prague Spring: free press and the "Two Thousand Words".', '布拉格之春：新闻自由与《两千字宣言》。'),
       g('B', 'Continued industrial engineering.', '工业机械延续发展。'),
       g('C', 'Censorship abolished, then reversed by invasion; federation (1969).', '废除审查，后为入侵逆转；联邦化（1969年）。'),
       g('B', 'Rising living standards and social services.', '生活水平与社会服务提高。')),
    CC(g('C', 'Stagnation in the 1980s with ageing heavy industry.', '1980年代重工业老化而停滞。'),
       g('B', 'A large Warsaw Pact army.', '华约内之大规模军队。'),
       g('C', 'Purges of writers; Charter 77 dissidents.', '清洗作家；七七宪章异见者。'),
       g('C', 'Technology falling behind the West.', '技术落后于西方。'),
       g('D', 'Normalisation: purges of half a million party members and secret police control.', '正常化：清洗五十万党员，秘密警察控制。'),
       g('B', 'Among the highest living standards in the Eastern bloc.', '东方集团中生活水平最高者之一。'))]
RT[HPR] = [
    CC(g('C', 'Forced industrialisation and collectivisation.', '强制工业化与集体化。'),
       g('C', 'A Soviet-equipped army in the Warsaw Pact (1955).', '苏式装备之军队，加入华约（1955年）。'),
       g('C', 'Socialist realism under censorship.', '审查下之社会主义现实主义。'), TC,
       g('D', 'Rákosi\'s terror: show trials (Rajk, 1949) and the ÁVH secret police.', '拉科西之恐怖：公审（拉伊克，1949年）与国家保卫局秘密警察。'),
       g('D', 'Deportations from Budapest (1951) and food shortages.', '自布达佩斯之驱逐（1951年）与食品短缺。')),
    CC(g('B', 'The New Economic Mechanism (1968): "goulash communism".', '新经济机制（1968年）：“土豆烧牛肉共产主义”。'),
       g('C', 'A Warsaw Pact army with Soviet troops stationed.', '驻有苏军之华约军队。'),
       g('B', 'Jancsó\'s films and a relatively open cultural policy.', '扬乔之电影与较宽松之文化政策。'),
       g('B', 'Rubik\'s Cube (1974); Ikarus buses and pharmaceuticals.', '魔方（1974年）；伊卡鲁斯客车与制药。'),
       g('C', 'Kádár\'s stable party rule after the reprisals of 1956–1961.', '1956—1961年报复后卡达尔之稳定党治。'),
       g('B', 'Rising consumption and social services; high foreign debt.', '消费与社会服务增长；外债高企。'))]
RT[GDR] = [
    CC(g('C', 'Reparations and collectivisation; mass flight of skilled workers.', '赔偿与集体化；技术工人大批外逃。'),
       g('B', 'The National People\'s Army (1956) within the Warsaw Pact.', '国家人民军（1956年），属华约。'),
       g('B', 'Brecht\'s Berliner Ensemble.', '布莱希特之柏林剧团。'),
       g('B', 'Carl Zeiss Jena optics and chemical industry.', '卡尔·蔡司耶拿光学与化学工业。'),
       g('D', 'The Stasi and the suppressed rising of 17 June 1953\'s aftermath.', '斯塔西与1953年6月17日起义被镇压之余波。'),
       g('C', 'Food rationing to 1958 and mass emigration.', '食品配给至1958年与大批移民。')),
    CC(g('B', 'The most productive economy of Comecon; the New Economic System (1963).', '经互会中生产率最高之经济；新经济体制（1963年）。'),
       g('B', 'The National People\'s Army within the Warsaw Pact.', '华约内之国家人民军。'),
       g('B', 'DEFA films and the writers Christa Wolf and Uwe Johnson.', 'DEFA电影与作家克里斯塔·沃尔夫、乌韦·约翰逊。'),
       g('B', 'Optics, chemicals and microelectronics.', '光学、化学与微电子。'),
       g('D', 'The Berlin Wall and the order to shoot at the border.', '柏林墙与边境射杀令。'),
       g('B', 'Full employment, child care and housing.', '充分就业、托幼与住房。')),
    CC(g('B', 'Comecon\'s leading industrial economy, with mounting Western debt.', '经互会领先之工业经济，西方债务累积。'),
       g('B', 'The National People\'s Army within the Warsaw Pact.', '华约内之国家人民军。'),
       g('B', 'Sport: second in the medal table at the 1976 and 1988 Olympics.', '体育：1976年与1988年奥运奖牌榜第二。'),
       g('B', 'The one-megabit memory chip (1988).', '一兆位存储芯片（1988年）。'),
       g('D', 'Stasi surveillance of the population; no free elections.', '斯塔西监控民众；无自由选举。'),
       g('B', 'The housing programme and universal child care.', '住房计划与普及托幼。')),
    CC(g('C', 'Economic collapse and monetary union (July 1990).', '经济崩溃与货币联盟（1990年7月）。'),
       g('C', 'The National People\'s Army run down before unification.', '国家人民军于统一前裁撤。'),
       g('C', 'Limited evidence; the end of censorship.', '证据有限；审查终结。'), TC,
       g('B', 'The Round Table and the free election of 18 March 1990.', '圆桌会议与1990年3月18日自由选举。'),
       g('C', 'Mass emigration and rising unemployment.', '大批移民与失业上升。'))]
RT[AT2] = [
    CC(g('B', 'Rapid post-war growth with Marshall aid and social partnership.', '依靠马歇尔援助与社会伙伴关系之战后快速增长。'), NEUT,
       g('A', 'The Vienna State Opera and the Salzburg Festival under Karajan.', '卡拉扬领导下之维也纳国家歌剧院与萨尔茨堡音乐节。'),
       g('B', 'The LD steel process (Linz, 1952) in world use.', 'LD炼钢法（林茨，1952年）通行世界。'),
       g('A', 'Stable grand coalitions and social partnership; permanent neutrality.', '稳定之大联合政府与社会伙伴关系；永久中立。'),
       g('A', 'A comprehensive welfare state and the general social insurance act (1955).', '全面福利国家与《一般社会保险法》（1955年）。')),
    CC(g('A', 'One of the richest economies per head; the hard schilling.', '人均最富经济体之一；坚挺之先令。'), NEUT,
       g('A', 'Vienna a UN seat (1979); Thomas Bernhard and Peter Handke.', '维也纳为联合国驻地（1979年）；托马斯·伯恩哈德与彼得·汉德克。'),
       g('B', 'Precision engineering and Vienna\'s medical research.', '精密工程与维也纳医学研究。'),
       g('A', 'Stable governments and active neutrality under Kreisky.', '克莱斯基之下政府稳定与积极中立。'),
       g('A', 'Free university education and a broad welfare state.', '免费大学教育与广泛之福利国家。')),
    CC(g('A', 'High income in the euro area.', '欧元区之高收入经济。'), NEUT,
       g('A', 'Vienna\'s music and Handke\'s Nobel prize (2019); Jelinek\'s (2004).', '维也纳之音乐；汉德克（2019年）与耶利内克（2004年）获诺贝尔奖。'),
       g('B', 'Quantum physics (Zeilinger, Nobel prize 2022).', '量子物理（蔡林格，2022年诺贝尔奖）。'),
       g('A', 'High rule-of-law and government-effectiveness indicators.', '法治与政府效能指标居高。'),
       g('A', 'Human Development Index above 0.9.', '人类发展指数逾0.9。'))]
RT[FRG] = [
    CC(g('A', 'The economic miracle: the world\'s third-largest economy by the 1960s.', '经济奇迹：至1960年代为世界第三大经济体。'),
       g('B', 'The Bundeswehr (1955), NATO\'s largest conventional army in Central Europe.', '联邦国防军（1955年），北约在中欧最大之常规陆军。'),
       g('A', 'Böll, Grass and Gruppe 47; Adorno\'s Frankfurt School.', '伯尔、格拉斯与四七社；阿多诺之法兰克福学派。'),
       g('A', 'Leading chemical, automotive and machine industries.', '领先之化学、汽车与机械工业。'),
       g('A', 'The Basic Law and the Federal Constitutional Court.', '基本法与联邦宪法法院。'),
       g('A', 'The social market economy and dynamic pensions (1957).', '社会市场经济与动态养老金（1957年）。')),
    CC(g('A', 'The world\'s leading exporter in the 1980s; the Deutsche Mark the anchor of the EMS.', '1980年代世界首要出口国；德国马克为欧洲货币体系之锚。'),
       g('B', 'A NATO front-line army of about 495,000.', '北约前线军队约49.5万人。'),
       g('A', 'Neuer Deutscher Film (Fassbinder, Herzog); Böll\'s Nobel prize (1972).', '新德国电影（法斯宾德、赫尔佐格）；伯尔获诺贝尔奖（1972年）。'),
       g('A', 'Leading engineering and chemistry.', '领先之工程与化学。'),
       g('A', 'Stable coalitions and constructive no-confidence (1982).', '稳定之联合政府与建设性不信任投票（1982年）。'),
       g('A', 'Co-determination and a comprehensive welfare state.', '共同决策制与全面福利国家。')),
    CC(g('A', 'Largest economy in Europe; a founder of the euro (1999).', '欧洲最大经济体；欧元创始国（1999年）。'),
       g('B', 'The Bundeswehr in NATO and EU missions.', '联邦国防军参与北约与欧盟任务。'),
       g('A', 'A leading world centre of publishing, music and film.', '世界出版、音乐与电影之重要中心。'),
       g('A', 'Leading automotive, chemical and renewable-energy industries.', '领先之汽车、化学与可再生能源工业。'),
       g('A', 'High rule-of-law and government-effectiveness indicators.', '法治与政府效能指标居高。'),
       g('A', 'Human Development Index above 0.9.', '人类发展指数逾0.9。'))]
RT[HU3] = [
    CC(g('B', 'Transition to a market economy; EU membership (2004); IMF loan (2008).', '向市场经济转型；加入欧盟（2004年）；国际货币基金组织贷款（2008年）。'), NATO_C,
       g('B', 'Imre Kertész\'s Nobel prize (2002).', '凯尔泰斯·伊姆雷获诺贝尔奖（2002年）。'),
       g('B', 'Pharmaceutical and automotive industries.', '制药与汽车工业。'),
       g('B', 'Free elections with alternation of governments from 1990.', '1990年起自由选举，政府轮替。'),
       g('B', 'Human Development Index about 0.83 (2010).', '人类发展指数约0.83（2010年）。')),
    CC(g('B', 'Automotive investment (Audi, Mercedes, BMW) in an EU economy.', '欧盟经济内之汽车投资（奥迪、梅赛德斯、宝马）。'), NATO_C,
       g('B', 'László Krasznahorkai\'s Nobel prize (2025).', '克拉斯诺霍尔卡伊·拉斯洛获诺贝尔奖（2025年）。'),
       g('B', 'Karikó\'s and Krausz\'s Nobel prizes (2023).', '考里科与克劳斯获诺贝尔奖（2023年）。'),
       g('C', 'The lowest EU score in the WJP Rule of Law Index; an EU article 7 procedure (2018).', '世界正义工程法治指数欧盟最低；欧盟第7条程序（2018年）。'),
       g('B', 'Human Development Index about 0.85.', '人类发展指数约0.85。'))]
RT[CSF] = [
    CC(g('C', 'Price liberalisation and the transition recession of 1991.', '价格放开与1991年转型衰退。'),
       g('C', 'Soviet troops withdrawn (1991); a reduced army.', '苏军撤出（1991年）；军队缩减。'),
       g('B', 'Havel\'s presidency; censorship abolished.', '哈维尔任总统；废除审查。'), TC,
       g('B', 'Free elections (June 1990) and a peaceful dissolution.', '自由选举（1990年6月）与和平解体。'),
       g('B', 'High literacy and health care through the transition.', '转型期间识字率与医疗保持高水平。'))]
RT[CZ] = [
    CC(g('B', 'Voucher privatisation and growth; the currency crisis of 1997.', '凭证私有化与增长；1997年货币危机。'), NATO_C,
       g('B', 'Prague\'s theatre and literature; Havel.', '布拉格之戏剧与文学；哈维尔。'),
       g('B', 'Škoda revived under Volkswagen (1991).', '斯柯达于大众旗下复兴（1991年）。'),
       g('B', 'Stable parliamentary democracy and NATO membership (1999).', '稳定之议会民主与加入北约（1999年）。'),
       g('B', 'Human Development Index about 0.85 (2000).', '人类发展指数约0.85（2000年）。')),
    CC(g('A', 'High-income economy with the EU\'s lowest unemployment.', '欧盟失业率最低之高收入经济。'), NATO_C,
       g('B', 'Film and literature with international reach.', '具国际影响之电影与文学。'),
       g('B', 'Automotive and engineering industries; the ELI laser centre.', '汽车与机械工业；ELI激光中心。'),
       g('A', 'High government-effectiveness and rule-of-law indicators within the EU.', '欧盟内政府效能与法治指标居高。'),
       g('A', 'Human Development Index above 0.9.', '人类发展指数逾0.9。'))]
RT[SK] = [
    CC(g('C', 'Insider privatisation under Mečiar, then reforms after 1998.', '梅恰尔治下之内部私有化，1998年后改革。'), NATO_C,
       g('C', 'Limited evidence; national cultural institutions rebuilt.', '证据有限；重建国家文化机构。'), TC,
       g('C', 'Left out of the first wave of EU accession talks (1997) for democratic shortcomings.', '因民主缺陷未入首批欧盟入盟谈判（1997年）。'),
       g('B', 'Human Development Index about 0.8 (2000).', '人类发展指数约0.8（2000年）。')),
    CC(g('B', 'The euro (2009) and the world\'s highest car output per head.', '欧元（2009年）与人均汽车产量居世界之首。'), NATO_C,
       g('C', 'Limited evidence of wide cultural reach.', '证据有限，缺乏广泛文化影响。'),
       g('B', 'Automotive manufacturing (Volkswagen, Kia, Jaguar Land Rover).', '汽车制造（大众、起亚、捷豹路虎）。'),
       g('B', 'EU and NATO membership with alternating governments.', '加入欧盟与北约，政府轮替。'),
       g('B', 'Human Development Index about 0.85.', '人类发展指数约0.85。'))]
RSRC = SRC_SP
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('phases:', {p: PH.get(p) for p in ALL})
print('records:', XR)
