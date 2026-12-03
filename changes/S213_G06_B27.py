"""S213 — S3-G06-B27: Lebanon, Syria, Israel and Palestine after 1943; the Islamic State.
Legacy polities checked, re-phased and sourced: the Lebanese Republic (P01108), the Syrian Arab Republic 1944–2024 (P01116), the Syrian Arab Republic
from 2024 (P01360), the State of Israel (P01133) and the State of Palestine (P01293). Added: the Islamic State 2014–2019 (S184 R8 a; standards v1.51 case note).
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S213-G06-B27.md. Template: changes/S212_G06_B26.py.

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 Start of Lebanon and Syria: 'a' both from 1 January 1944, when the Catroux agreement of 22 December 1943 handed the mandate's remaining powers and the
     right to legislate to the two governments (FRUS 1943 IV); Lebanon's nominal start 1943 (22 November), Syria's 1943 (Quwatli's election; independence
     proclaimed 1941) | 'b' both from the French evacuation (Syria 17 April 1946, Lebanon 31 December 1946) | 'c' as legacy (Lebanon 1943, Syria 1946).
  D2 Lebanon under Syrian forces 1976–2005 (P01108): 'a' no gap (troops present by agreement: the Arab League's Deterrent Force, Taif 1989, the Treaty of
     Brotherhood 1991; the Lebanese state kept its own government, parliament, army and foreign relations; Syria's hold on the choice of presidents was
     informal) | 'b' a dependency gap 1990–2005 (T2 in practice: Syria chose the presidents and extended Lahoud's term in 2004).
  D3 Syria after the fall of the Assad government (P01360): 'a' kept as a new polity (a revolution that overthrew the state order: army, security services,
     Ba'ath Party, parliament and constitution dissolved; v1.9) | 'b' merged into P01116 as a phase (same state name, UN seat and treaties).

Run from the repo root:  python changes/S213_G06_B27.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S213')
LEB, SYR, SYN, ISR, PSE = 'P01108', 'P01116', 'P01360', 'P01133', 'P01293'
LEGA = [LEB, SYR, SYN, ISR, PSE]
DATE = '2026-11-18'
W = 'enwiki'
WA = 'reg.west_asia'
UK, FR3, FR4, EGK, EGR, EGA, IRQ2, JOR, IRN_R, TUR = ('P00859', 'P01033', 'P01115', 'P01086', 'P01144', 'P01156', 'P01349', 'P01119', 'P01275', 'P01089')
TAG = ('S3-G06-B27 (S213): ', 'S3-G06-B27（S213）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

FRUS, BRO, ALJ, JVL, ARCH, PMO, IHS, WIL, BBC, AP26 = (
    'frus_1943_levant_transfer', 'peaceagreements_lebanon_syria_1991', 'aljazeera_syria_in_lebanon', 'jvl_rulers_of_lebanon', 'archontology_syria_heads',
    'pmo_israel_governments', 'ihs_conflict_monitor_islamic_state', 'wilson_center_islamic_state', 'bbc_islamic_state_maps', 'ap_syria_sdf_2026')
for args in [
        (FRUS, 'Foreign Relations of the United States, 1943, vol. IV (The Near East and Africa), "Syria and Lebanon": telegram 890E.00/329 from Algiers, 27 December 1943, and the 1944 '
         'volume, telegram 890E.01/9-2044 (Office of the Historian, U.S. Department of State; read through search extracts)', 'https://history.state.gov/historicaldocuments/frus1943v04/d1112', DATE,
         'Search extracts: under the agreement signed at Damascus on 22 December 1943 by General Catroux and the Syrian and Lebanese governments, "the jointly administered services with their '
         'personnel will be handed over to the two states Syrian and Lebanese with the right to make laws and legislate, beginning January 1, 1944"; in 1944 the Syrian government held that '
         '"under December 22 accord all powers then remaining in French hands have been transferred"; the Troupes Spéciales were still to be transferred.'),
        (BRO, 'PA-X Peace Agreements Database (University of Edinburgh), "Treaty for Brotherhood, Cooperation and Coordination", Lebanon–Syria, 22 May 1991 (read through a search extract)',
         'https://www.peaceagreements.org/agreements/1018/', DATE,
         'Search extract: the agreement lays out provisions for the withdrawal of Syrian troops and creates joint Syrian-Lebanese councils on defence and security, economy and foreign affairs, '
         'and a Supreme Council as the forum of the two executives.'),
        (ALJ, 'Al Jazeera, "Timeline: Syria in Lebanon" (12 July 2008; read through search extracts)', 'https://www.aljazeera.com/news/2008/7/12/timeline-syria-in-lebanon', DATE,
         'Search extracts: about 6,000 Syrian troops entered Lebanon on 6 June 1976 at the request of Christian groups; in October the Arab Deterrent Force of almost 30,000 deployed, mostly '
         'Syrian; the Taif agreement called for a Syrian pullback to the Bekaa without a date for full withdrawal; the last Syrian soldiers left in April 2005.'),
        (JVL, 'Jewish Virtual Library, "Rulers of Lebanon (1926–present)" (read through search extracts)', 'https://jewishvirtuallibrary.org/rulers-of-lebanon-1926-present', DATE,
         'Search extracts: presidents and prime ministers with exact dates, among them Hrawi 24 November 1989 – 24 November 1998, Lahoud to 24 November 2007, Suleiman 25 May 2008 – 25 May 2014, '
         'Michel Aoun 31 October 2016 – 30 October 2022, Joseph Aoun from 9 January 2025 and Nawaf Salam from 8 February 2025; the Council of Ministers acting for the presidency in the vacancies.'),
        (ARCH, 'Archontology.org, "Syria: Heads of State 1949–1958" (read through a search extract)', 'https://archontology.org/nations/syria/00_1949_1958_s.php', DATE,
         'Search extract: Husni al-Za\'im, Commander-in-Chief of the Army and Armed Forces, 30 March – 26 June 1949 (head of state after the coup).'),
        (PMO, 'Prime Minister\'s Office of Israel, "Past Governments", and Israel Ministry of Foreign Affairs, "The Governments of Israel – Coalitions 1949 to the present" (read through search extracts)',
         'https://www.gov.il/apps/pmo/history/historygovernmentsen.html', DATE,
         'Search extracts: the provisional government (14 May 1948) and the governments from 10 March 1949 with their prime ministers: Ben-Gurion to the fifth government of Sharett (26 January 1954), '
         'Ben-Gurion again from 3 November 1955, Eshkol from 26 June 1963.'),
        (IHS, 'IHS Conflict Monitor reports on the Islamic State\'s territory, as reported by Reuters (Jerusalem Post, 10 July 2016) and Asia Times (December 2015) (read through search extracts)',
         'https://jpost.com/breaking-news/islamic-state-lost-quarter-of-its-iraq-syria-territory-in-18-mths-ihs-459975', DATE,
         'Search extracts: the territory controlled by the group shrank from 90,800 km² in January 2015, six months after it declared a caliphate, to 78,000 km² in December 2015 and 68,300 km² in July 2016.'),
        (WIL, 'Wilson Center, "Timeline: the Rise, Spread, and Fall of the Islamic State" (30 April 2019; read through search extracts)', 'https://www.wilsoncenter.org/article/timeline-the-rise-spread-and-fall-the-islamic-state', DATE,
         'Search extracts: on 29 June 2014 Abu Bakr al-Baghdadi announced the formation of a caliphate stretching from Aleppo to Diyala and renamed the group the Islamic State; at its height it held '
         'about a third of Syria and 40 percent of Iraq; Baghouz fell on 23 March 2019, formally ending the caliphate\'s claim to any territory.'),
        (BBC, 'BBC News, "Islamic State and the crisis in Iraq and Syria in maps" (2017; read through a search extract)', 'https://www.bbc.com/news/world-middle-east-27838034', DATE,
         'Search extract: at its peak some 10 million people were living in territory under IS control; by June 2017 it had lost more than 60% of the territory it held in January 2015.'),
        (AP26, 'Associated Press, "Syrian government announces a ceasefire with the Kurdish-led Syrian Democratic Forces" (18 January 2026), and Enab Baladi, "Comprehensive ceasefire agreement" '
         '(30 January 2026) (read through search extracts)', 'https://365.military.com/daily-news/2026/01/18/syrian-government-announces-ceasefire-kurdish-led-syrian-democratic-forces.html', DATE,
         'Search extracts: the government took almost full control of the country, dismantling the Kurdish-led forces that had controlled the northeast for over a decade; the agreement of 30 January 2026 '
         'provided a phased integration of the SDF\'s military and administrative structures.')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='exact', ep='exact', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': ((TAG[0] if tag else '') + en).strip(), 'note_zh': ((TAG[1] if tag else '') + zh).strip()}
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEGA:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='polity-level legacy row; every phase graded under rubric v2.1', source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 1. Lebanese Republic (P01108; D1 a: from 1944; D2 a: no gap 1976–2005)
LSRC = 'enwiki;' + FRUS
LE1 = ('The Lebanese Republic. The chamber elected in 1943 deleted the mandate articles from the constitution (8 November); the French Delegate-General arrested President Khoury '
       'and his ministers and installed Émile Eddé (11 November), but under British and American pressure France released them and restored the government (22 November 1943, '
       'Independence Day). Counted from 1 January 1944 (D1 a): by the Catroux agreement of 22 December 1943 the "common interests" services and the right to legislate passed from the '
       'French authorities to the Syrian and Lebanese governments on that day (FRUS 1943 IV), which ended the mandate\'s supreme authority over the government (§2 I2 T2); the Troupes '
       'Spéciales passed in 1945 and the last French troops left on 31 December 1946. Nominal start: 1943 (22 November, the restoration of the independent government). A parliamentary '
       'republic under the National Pact (1943), with the offices shared among the confessions. The civil war (1975–1990), the rival governments of 1988–1990 and the Syrian (1976–2005) '
       'and Israeli (1978–2000) military presence are phases (D2 a): the Syrian troops came as the Arab League\'s Deterrent Force (1976) and stayed under the Taif Agreement (1989) and the '
       'Treaty of Brotherhood (1991), and Lebanon kept its own government, parliament, army, courts and foreign relations although Syria shaped the choice of presidents (the extension of '
       'Lahoud\'s term in 2004); Israel\'s security zone in the south (X0614) never held the government (§3.3a). Presidential vacancies (1988–1989, 2007–2008, 2014–2016, 2022–2025) were '
       'filled by the Council of Ministers. ' + T_A[0] + '1944 (the constitution and the government\'s acts).')
LE1z = ('黎巴嫩共和国。1943年选出之议会删除宪法中之委任统治条款（11月8日）；法国总代表逮捕胡里总统及诸部长，扶埃米尔·埃德（11月11日），惟在英美压力下法国释放之并复其政府（1943年11月22日，独立日）。'
        '自1944年1月1日起算（D1 a）：依1943年12月22日卡特鲁协定，“共同利益”诸机构与立法权于是日由法国当局移交叙利亚与黎巴嫩政府（《美国对外关系文件》1943年第四卷），委任统治对政府之最高权力随之终止（§2 I2 T2）；'
        '特种部队于1945年移交，最后之法军于1946年12月31日撤离。名义起始：1943年（11月22日，独立政府恢复）。依《国民公约》（1943年）之议会共和国，诸职位按教派分配。'
        '内战（1975—1990年）、1988—1990年之对立政府及叙利亚（1976—2005年）与以色列（1978—2000年）之驻军皆为阶段（D2 a）：叙军以阿拉伯联盟威慑部队名义入境（1976年），依《塔伊夫协议》（1989年）与《兄弟条约》（1991年）驻留，'
        '黎巴嫩保有自身政府、议会、军队、法院与外交，惟叙利亚左右总统人选（2004年延长拉胡德任期）；以色列在南部之安全区（X0614）从未掌握政府（§3.3a）。总统空缺期（1988—1989、2007—2008、2014—2016、2022—2025年）由内阁代行。'
        + T_A[1] + '1944年（宪法与政府文书）。')
SPN(LEB, 1, LSRC, LE1, LE1z, start=1944, end='', start_precision='exact', end_precision='')
d.set_polity(LEB, enwiki='Lebanon', wikidata='Q822', source=W)
rp(LEB, [P(1944, 1958, 'From independence to the crisis of 1958', '自独立至1958年危机',
           'From the transfer of powers (1944): the National Pact governments of Khoury and Riad Solh, the war of 1948, the Rose Water Revolution (1952), Chamoun\'s presidency, until the crisis of 1958.',
           '自权力移交（1944年）起：胡里与里亚德·苏尔赫之《国民公约》政府，1948年战争，玫瑰水革命（1952年），夏蒙之总统任期，至1958年危机止。'),
         P(1958, 1975, 'Chehabism and its aftermath', '谢哈布主义及其后',
           'From Fouad Chehab\'s election (1958): the reform of the administration, the Deuxième Bureau, Beirut\'s banking boom, the Intra crash (1966), the Cairo Agreement (1969), until the outbreak of the civil war (1975).',
           '自福阿德·谢哈布当选（1958年）起：行政改革，第二局，贝鲁特银行业繁荣，因特拉银行倒闭（1966年），《开罗协议》（1969年），至内战爆发（1975年）止。'),
         P(1975, 1990, 'The Lebanese Civil War', '黎巴嫩内战',
           'From the outbreak of the civil war (13 April 1975): the Syrian intervention (1976), the Israeli invasions (1978, 1982), the rival governments of Hoss and Aoun (1988–1990), until the defeat of Aoun (13 October 1990).',
           '自内战爆发（1975年4月13日）起：叙利亚干预（1976年），以色列入侵（1978、1982年），胡斯与奥恩之对立政府（1988—1990年），至奥恩败北（1990年10月13日）止。'),
         P(1990, 2005, 'The Second Republic under Syrian tutelage', '叙利亚监护下之第二共和国',
           'From the end of the War of Liberation (1990): the Taif constitution, Hariri\'s reconstruction, the Syrian garrison, Israel\'s withdrawal from the south (2000), until the Cedar Revolution and the Syrian withdrawal (2005).',
           '自“解放战争”结束（1990年）起：塔伊夫宪法，哈里里之重建，叙利亚驻军，以色列撤出南部（2000年），至雪松革命与叙军撤离（2005年）止。'),
         P(2005, 2019, 'From the Cedar Revolution to the 2019 crisis', '自雪松革命至2019年危机',
           'From the assassination of Rafic Hariri and the Cedar Revolution (2005): the 2006 war, the Doha agreement (2008), the refugees of the Syrian war, until the protests and the financial collapse of October 2019.',
           '自拉菲克·哈里里遇刺与雪松革命（2005年）起：2006年战争，多哈协议（2008年），叙利亚战争难民，至2019年10月之抗议与金融崩溃止。'),
         P(2019, '', 'From the protests of 2019', '自2019年抗议起',
           'From the protests of 17 October 2019, a period of its own in historiography: the banking collapse and default (2020), the Beirut port explosion (2020), the war of 2024, Joseph Aoun\'s election (2025), to the present.',
           '自2019年10月17日抗议起，史学视为独立时期：银行崩溃与违约（2020年），贝鲁特港口爆炸（2020年），2024年战争，约瑟夫·奥恩当选（2025年），至今。')], src=LSRC)

# ------------------------------------------------------------------ 1b. Syrian Arab Republic 1944–2024 (P01116; D1 a: from 1944)
SSRC = 'enwiki;' + FRUS
SY1 = ('The Syrian Republic. The National Bloc won the elections of 1943 and the chamber elected Shukri al-Quwatli president (17 August 1943); France had proclaimed Syria\'s independence in '
       '1941. Counted from 1 January 1944 (D1 a): by the Catroux agreement of 22 December 1943 the "common interests" services and the right to legislate passed to the Syrian government on '
       'that day (FRUS 1943 IV), ending the mandate\'s supreme authority over it (§2 I2 T2); the Soviet Union and the United States recognised it in 1944, it joined the Arab League and the '
       'United Nations in 1945, received the Troupes Spéciales after the French bombardment of Damascus (May 1945) and saw the last French troops leave on 17 April 1946 (Evacuation Day). '
       'Nominal start: 1943 (Quwatli\'s election). The coups of 1949 (Za\'im, Hinnawi, Shishakli), the military rule to 1954 and the constitution of 1950 (the Second Syrian Republic) are phases '
       '(v1.9). Ends with the union with Egypt in the United Arab Republic (22 February 1958). ' + T_A[0] + '1944 (the government\'s acts and the 1930 constitution as amended).')
SY1z = ('叙利亚共和国。民族联盟赢得1943年选举，议会选舒克里·库瓦特利为总统（1943年8月17日）；法国已于1941年宣布叙利亚独立。自1944年1月1日起算（D1 a）：依1943年12月22日卡特鲁协定，'
        '“共同利益”诸机构与立法权于是日移交叙利亚政府（《美国对外关系文件》1943年第四卷），委任统治对其之最高权力随之终止（§2 I2 T2）；苏联与美国于1944年承认之，1945年加入阿拉伯联盟与联合国，'
        '法军炮击大马士革（1945年5月）后接收特种部队，最后之法军于1946年4月17日撤离（撤军日）。名义起始：1943年（库瓦特利当选）。1949年诸政变（扎伊姆、欣纳维、希沙克利）、至1954年之军政与1950年宪法（叙利亚第二共和国）皆为阶段（v1.9）。'
        '1958年2月22日与埃及合并为阿拉伯联合共和国而止。' + T_A[1] + '1944年（政府文书与修订之1930年宪法）。')
SY2 = ('After a gap (1958–1961: union with Egypt in the United Arab Republic), the army coup of 28 September 1961 restored the Syrian Republic as the Syrian Arab Republic; the 1950 constitution '
       'returned and the former premier Nazim al-Qudsi was elected president (§3.3; the added "Arab" is a renaming, v1.7). The Ba\'athist coup of 8 March 1963 made the Arab Socialist Ba\'ath '
       'Party the ruling party; the coups of 1966 and 1970 (the Corrective Movement) and the constitutions of 1964, 1969, 1973 and 2012 are phases of the same republic (v1.9). Hafez al-Assad '
       '(1971–2000) and his son Bashar (2000–2024) ruled through the party, the army and the security services. The uprising of 2011 became a civil war in which the government lost much of the '
       'north and east to rebels, the Kurdish-led administration and the Islamic State and survived with Russian and Iranian help; the opposition governments (X0618) claimed the same state. '
       'Ends with the fall of the Assad government (8 December 2024) (S3-G06-B27 (S213)).')
SY2z = ('经中断（1958—1961年：与埃及合并为阿拉伯联合共和国）后，1961年9月28日军事政变恢复叙利亚共和国，称阿拉伯叙利亚共和国；1950年宪法复行，前总理纳齐姆·库德西当选总统（§3.3；增“阿拉伯”为更名，v1.7）。'
        '1963年3月8日复兴党政变使阿拉伯复兴社会党成为执政党；1966年与1970年（纠正运动）政变及1964、1969、1973、2012年宪法皆为同一共和国之阶段（v1.9）。哈菲兹·阿萨德（1971—2000年）及其子巴沙尔（2000—2024年）经由党、军队与安全机构统治。'
        '2011年起义演为内战，政府失北部与东部于叛军、库尔德人主导之行政当局与伊斯兰国，赖俄罗斯与伊朗之助得以存续；反对派政府（X0618）宣称代表同一国家。2024年12月8日阿萨德政府倒台而止（S3-G06-B27（S213））。')
SPN(SYR, 1, SSRC, SY1, SY1z, start=1944, end=1958, start_precision='exact', end_precision='exact')
SPN(SYR, 2, W, SY2, SY2z, tag=False, start=1961, end=2024, start_precision='exact', end_precision='exact')
d.set_polity(SYR, enwiki='Ba\'athist Syria', wikidata='Q131404661', qualifier_en='1944–2024', qualifier_zh='1944—2024年', founder_en='Shukri al-Quwatli', founder_zh='舒克里·库瓦特利', source=W)
rp(SYR, [P(1944, 1949, 'The parliamentary republic of independence', '独立之议会共和国',
           'From the transfer of powers (1944): Quwatli\'s National Bloc governments, the French evacuation (1946), the war of 1948, until Husni al-Za\'im\'s coup (30 March 1949).',
           '自权力移交（1944年）起：库瓦特利之民族联盟政府，法军撤离（1946年），1948年战争，至胡斯尼·扎伊姆政变（1949年3月30日）止。'),
         P(1949, 1954, 'The coups of 1949 and Shishakli', '1949年诸政变与希沙克利',
           'From Za\'im\'s coup (1949): Hinnawi\'s and Shishakli\'s coups (1949), the constitution of 1950, Shishakli\'s rule through Selu and as president (1953), until his overthrow (February 1954).',
           '自扎伊姆政变（1949年）起：欣纳维与希沙克利之政变（1949年），1950年宪法，希沙克利经塞卢统治及自任总统（1953年），至其被推翻（1954年2月）止。'),
         P(1954, 1958, 'The restored parliamentary republic', '恢复之议会共和国',
           'From the fall of Shishakli (1954): the elections of 1954, Quwatli\'s return (1955), the Soviet arms deal and the crisis of 1957, until the union with Egypt (1958).',
           '自希沙克利倒台（1954年）起：1954年选举，库瓦特利复任（1955年），苏联军火交易与1957年危机，至与埃及合并（1958年）止。'),
         P(1961, 1963, 'The secessionist republic', '分离后之共和国',
           'From the coup of 28 September 1961: the restored constitution, Qudsi\'s presidency, al-Nahlawi\'s coup attempts (1962), until the Ba\'athist coup (8 March 1963).',
           '自1961年9月28日政变起：宪法复行，库德西任总统，纳赫拉维之政变（1962年），至复兴党政变（1963年3月8日）止。'),
         P(1963, 1970, 'Early Ba\'athist Syria', '早期复兴党叙利亚',
           'From the Ba\'athist coup (1963), a period of its own in historiography: Amin al-Hafiz, the neo-Ba\'athist coup of 1966 under Salah Jadid, the loss of the Golan (1967), until the Corrective Movement (November 1970).',
           '自复兴党政变（1963年）起，史学视为独立时期：阿明·哈菲兹，1966年萨拉赫·贾迪德之新复兴党政变，失戈兰高地（1967年），至纠正运动（1970年11月）止。'),
         P(1970, 2000, 'Hafez al-Assad', '哈菲兹·阿萨德',
           'From the Corrective Movement (1970): the constitution of 1973, the October War, the intervention in Lebanon (1976), the Hama massacre (1982), the Gulf War coalition (1991), until Hafez al-Assad\'s death (2000).',
           '自纠正运动（1970年）起：1973年宪法，十月战争，干预黎巴嫩（1976年），哈马屠杀（1982年），加入海湾战争联军（1991年），至哈菲兹·阿萨德卒（2000年）止。'),
         P(2000, 2011, 'Bashar al-Assad before the war', '战前之巴沙尔·阿萨德',
           'From Bashar al-Assad\'s accession (2000): the Damascus Spring, economic liberalisation, the withdrawal from Lebanon (2005), until the uprising of March 2011.',
           '自巴沙尔·阿萨德继位（2000年）起：大马士革之春，经济自由化，撤出黎巴嫩（2005年），至2011年3月起义止。'),
         P(2011, 2024, 'The Syrian civil war', '叙利亚内战',
           'From the uprising of March 2011: the civil war, the Islamic State and the Kurdish-led administration in the east, the Russian intervention (2015), the constitution of 2012, until the fall of Damascus (8 December 2024).',
           '自2011年3月起义起：内战，东部之伊斯兰国与库尔德人主导之行政当局，俄罗斯干预（2015年），2012年宪法，至大马士革陷落（2024年12月8日）止。')], src=SSRC)

# ------------------------------------------------------------------ 1c. Syrian Arab Republic from 2024 (P01360; D3 a: a new polity)
NSRC = 'enwiki;' + AP26
SN1 = ('The Syrian state after the fall of the Assad government (8 December 2024; D3 a). The Military Operations Command led by Hay\'at Tahrir al-Sham took Damascus; the new authorities '
       'dissolved the army, the security services, the Ba\'ath Party, parliament and the constitution of 2012, and named Ahmed al-Sharaa president for the transition (29 January 2025). '
       'A revolution that overthrew the state order: a new polity (v1.9; cf. Afghanistan 1992, S21), although the state name, the UN seat and the treaties continue (D3 b would make it a '
       'phase of P01116). The Constitutional Declaration of 13 March 2025 set a five-year transition with the president as head of the executive; an indirectly chosen People\'s Assembly '
       'followed (October 2025). In January 2026 the government took Raqqa and Deir ez-Zor from the Kurdish-led SDF and agreed their integration (AP). ' + T_A[0] + '2024 (the new '
       'government\'s decrees).')
SN1z = ('阿萨德政府倒台（2024年12月8日）后之叙利亚国家（D3 a）。沙姆解放组织领导之军事行动指挥部攻取大马士革；新当局解散军队、安全机构、复兴党、议会与2012年宪法，推艾哈迈德·沙拉为过渡总统（2025年1月29日）。'
        '推翻国家秩序之革命：新政体（v1.9；参阿富汗1992年，S21），虽国号、联合国席位与条约延续（D3 b则为P01116之一阶段）。2025年3月13日《宪法宣言》定五年过渡期，以总统为行政首脑；其后间接产生人民议会（2025年10月）。'
        '2026年1月政府自库尔德人主导之叙利亚民主军取拉卡与代尔祖尔，并议定其整编（美联社）。' + T_A[1] + '2024年（新政府之法令）。')
SPN(SYN, 1, NSRC, SN1, SN1z, start=2024, end='', start_precision='exact', end_precision='')
d.set_polity(SYN, enwiki='Syria', wikidata='Q858', qualifier_en='2024–', qualifier_zh='2024年—', source=W)
rp(SYN, [P(2024, '', 'The transitional government', '过渡政府',
           'From the fall of the Assad government (2024): the caretaker cabinet, al-Sharaa\'s presidency and the Constitutional Declaration (2025), the coastal and Suwayda violence, the agreements with the SDF (2026), to the present.',
           '自阿萨德政府倒台（2024年）起：看守内阁，沙拉任总统与《宪法宣言》（2025年），沿海与苏韦达之暴力，与叙利亚民主军之协议（2026年），至今。')], src=NSRC)

# ------------------------------------------------------------------ 1d. State of Israel (P01133)
ISRC = 'enwiki;' + PMO
IS1 = ('The State of Israel, declared by the Jewish People\'s Council at Tel Aviv on 14 May 1948, the day the British Mandate for Palestine ended. A parliamentary republic: the Provisional '
       'State Council and government until the first Knesset (1949), then the governments responsible to the Knesset, with a president as head of state (direct election of the prime '
       'minister 1996–2001). The armistice lines of 1949 bounded the state until the Six-Day War (1967); East Jerusalem (1967/1980) and the Golan Heights (1981) were annexed, while the '
       'West Bank, the Gaza Strip and Sinai stayed under military government, outside the state\'s measures (§7b; administration A-row 1967–1994). Sinai was returned under the peace '
       'treaty with Egypt (1979–1982) and the Gaza settlements were evacuated in 2005. The wars of 1948, 1956, 1967, 1973, 1982, 2006 and 2023–2025 are phases or events. After the '
       'Knesset election of 27 October 2026 Netanyahu\'s government continues pending the formation of a new one. ' + T_A[0] + '1948 (the Declaration of Independence and the '
       'Provisional Government\'s acts).')
IS1z = ('以色列国，1948年5月14日英国巴勒斯坦委任统治结束之日由犹太人民委员会于特拉维夫宣布成立。议会共和国：临时国务委员会与临时政府至第一届议会（1949年），此后政府对议会负责，总统为国家元首（1996—2001年总理直选）。'
        '1949年停战线为国界至六日战争（1967年）；东耶路撒冷（1967/1980年）与戈兰高地（1981年）被吞并，约旦河西岸、加沙地带与西奈则处军事管制之下，不计入本国度量（§7b；1967—1994年之管辖地行）。'
        '西奈依对埃及和约归还（1979—1982年），加沙定居点于2005年撤离。1948、1956、1967、1973、1982、2006与2023—2025年诸战争为阶段或事件。2026年10月27日议会选举后，内塔尼亚胡政府在新政府组成前继续执政。'
        + T_A[1] + '1948年（《独立宣言》与临时政府文书）。')
SPN(ISR, 1, ISRC, IS1, IS1z, start=1948, end='', start_precision='exact', end_precision='')
d.set_polity(ISR, enwiki='Israel', wikidata='Q801', source=W)
rp(ISR, [P(1948, 1967, 'The Mapai state', '以色列工人党时期之国家',
           'From the Declaration of Independence (1948): the war of 1948 and the armistices, mass immigration and austerity, the Suez war (1956), Mapai governments under Ben-Gurion and Eshkol, until the Six-Day War (1967).',
           '自《独立宣言》（1948年）起：1948年战争与停战，大规模移民与紧缩，苏伊士战争（1956年），本-古里安与艾希科尔之以色列工人党政府，至六日战争（1967年）止。'),
         P(1967, 1977, 'From the Six-Day War to the Mahapakh', '自六日战争至政权更迭',
           'From the Six-Day War (1967): the occupied territories, the War of Attrition, the Yom Kippur War (1973), the Agranat inquiry, until the Likud\'s victory in the election of May 1977.',
           '自六日战争（1967年）起：被占领土，消耗战，赎罪日战争（1973年），阿格拉纳特调查，至1977年5月选举利库德集团获胜止。'),
         P(1977, 1993, 'The Likud era', '利库德集团时代',
           'From the election of 1977: Begin\'s governments, the peace treaty with Egypt (1979), the Lebanon war (1982), the national unity governments, the first intifada (1987), the Soviet immigration, until the Oslo Accord (1993).',
           '自1977年选举起：贝京政府，对埃及和约（1979年），黎巴嫩战争（1982年），民族团结政府，第一次大起义（1987年），苏联移民潮，至奥斯陆协议（1993年）止。'),
         P(1993, 2009, 'Oslo, the second intifada and disengagement', '奥斯陆、第二次大起义与脱离接触',
           'From the Oslo Accord (1993): the peace with Jordan (1994), Rabin\'s assassination (1995), the second intifada (2000), the barrier, the disengagement from Gaza (2005), the Lebanon war (2006), until Netanyahu\'s return (2009).',
           '自奥斯陆协议（1993年）起：对约旦和约（1994年），拉宾遇刺（1995年），第二次大起义（2000年），隔离墙，撤离加沙（2005年），黎巴嫩战争（2006年），至内塔尼亚胡复任（2009年）止。'),
         P(2009, 2023, 'The Netanyahu years', '内塔尼亚胡时期',
           'From Netanyahu\'s second government (2009): the Gaza wars, the gas fields, the Abraham Accords (2020), the elections of 2019–2022 and the judicial overhaul (2023), until the attack of 7 October 2023.',
           '自内塔尼亚胡第二届政府（2009年）起：历次加沙战争，天然气田，《亚伯拉罕协议》（2020年），2019—2022年诸选举与司法改革（2023年），至2023年10月7日遇袭止。'),
         P(2023, '', 'The war from 7 October 2023', '2023年10月7日以来之战争',
           'From the attack of 7 October 2023, a period of its own in historiography: the Gaza war, the war with Hezbollah (2024), the Twelve-Day War with Iran (2025), the ceasefire of October 2025, the election of 2026, to the present.',
           '自2023年10月7日遇袭起，史学视为独立时期：加沙战争，与真主党之战（2024年），与伊朗之十二日战争（2025年），2025年10月停火，2026年选举，至今。')], src=ISRC)

# ------------------------------------------------------------------ 1e. State of Palestine (P01293)
PSRC = 'enwiki'
PS1 = ('The Palestinian state of the Palestinian National Authority. The Palestine National Council proclaimed the State of Palestine at Algiers (15 November 1988) while the PLO held no '
       'territory. Counted from May 1994 under the S32 case note (standards §2 I3): the Gaza–Jericho Agreement (4 May 1994) set up the Palestinian Authority, the first Palestinian government '
       'holding territory, in Gaza and Jericho, extended by the Oslo II Accord (1995) to Areas A and B of the West Bank; Israel kept control of the borders, airspace and Area C (I1 only partly '
       'met, as the S32 note states; Oslo II also barred the Authority from foreign relations, which the PLO conducts). Nominal start: 1988 (the Declaration of Independence at Algiers). '
       'The Authority renamed itself the State of Palestine in 2013 after the UN General Assembly made Palestine a non-member observer state (2012). Hamas won the election of 2006 and took '
       'the Gaza Strip in June 2007; its government in Gaza (to July 2026) claimed the same state and is a phase, not a polity (S184 §5). After the war of 2023–2025, the UN-mandated '
       'National Committee for the Administration of Gaza (January 2026) was to take over the Strip\'s civil administration, much of which Israel occupies. ' + T_A[0] + '1994 (the '
       'Authority\'s decrees and the Oslo agreements).')
PS1z = ('巴勒斯坦民族权力机构之巴勒斯坦国。巴勒斯坦全国委员会于阿尔及尔宣布成立巴勒斯坦国（1988年11月15日），时巴解组织未据有领土。依S32案例说明（标准§2 I3）自1994年5月起算：'
        '《加沙—杰里科协议》（1994年5月4日）于加沙与杰里科设立巴勒斯坦权力机构，为首个据有领土之巴勒斯坦政府，《奥斯陆第二协议》（1995年）扩及约旦河西岸A、B区；边界、领空与C区仍由以色列控制'
        '（I1仅部分满足，如S32说明所述；《奥斯陆第二协议》亦禁止权力机构从事外交，外交由巴解组织进行）。名义起始：1988年（阿尔及尔《独立宣言》）。'
        '2012年联合国大会给予巴勒斯坦非会员观察员国地位后，权力机构于2013年改称巴勒斯坦国。哈马斯赢得2006年选举并于2007年6月夺取加沙地带；其在加沙之政府（至2026年7月）宣称代表同一国家，为阶段而非政体（S184 §5）。'
        '2023—2025年战争后，联合国授权之加沙管理国家委员会（2026年1月）拟接管加沙民政，该地带大部为以色列所占。' + T_A[1] + '1994年（权力机构法令与奥斯陆协议）。')
SPN(PSE, 1, PSRC, PS1, PS1z, start=1994, end='', start_precision='exact', end_precision='')
d.set_polity(PSE, enwiki='Palestine', wikidata='Q219060', source=W)
rp(PSE, [P(1994, 2007, 'The Oslo interim period and the second intifada', '奥斯陆过渡期与第二次大起义',
           'From the Gaza–Jericho Agreement (1994): Arafat\'s return, Oslo II (1995), the election of 1996, Camp David and the second intifada (2000), Arafat\'s death (2004), the Hamas victory (2006), until the battle of Gaza (June 2007).',
           '自《加沙—杰里科协议》（1994年）起：阿拉法特归来，奥斯陆第二协议（1995年），1996年选举，戴维营会谈与第二次大起义（2000年），阿拉法特卒（2004年），哈马斯胜选（2006年），至加沙之战（2007年6月）止。'),
         P(2007, 2023, 'The divided Authority', '分裂之权力机构',
           'From the battle of Gaza (2007): the Authority in the West Bank under Fayyad and his successors, Hamas in Gaza under blockade, the observer state (2012), the Gaza wars, until the attack of 7 October 2023.',
           '自加沙之战（2007年）起：法耶兹及其后继者治下约旦河西岸之权力机构，被封锁之加沙之哈马斯，观察员国（2012年），历次加沙战争，至2023年10月7日袭击止。'),
         P(2023, '', 'The Gaza war and after', '加沙战争及其后',
           'From the attack of 7 October 2023, a period of its own in historiography: the Gaza war and the destruction of the Strip, Mustafa\'s government (2024), the ceasefire (2025), the Gaza administration committee (2026), to the present.',
           '自2023年10月7日袭击起，史学视为独立时期：加沙战争与加沙地带之毁坏，穆斯塔法政府（2024年），停火（2025年），加沙管理委员会（2026年），至今。')], src=PSRC)

# ------------------------------------------------------------------ 2. add: the Islamic State 2014–2019 (S184 R8 a)
ISSRC = 'enwiki;' + WIL + ';' + IHS
IL1 = ('S184 R8 a (standards v1.51, case note "proclaimed states without recognition"). The Islamic State, formerly the Islamic State of Iraq and the Levant, which held Raqqa from '
       'January 2014 and took Mosul and Tikrit in June 2014. Starts on 29 June 2014, when Abu Bakr al-Baghdadi proclaimed the caliphate (Wilson Center): it governed about a third of Syria and '
       '40 percent of Iraq through its own provinces (wilayat), courts, police (hisba), taxes, oil revenue and army, with Raqqa as its de facto capital. Recognised by none and at war with '
       'all its neighbours and a US-led coalition; it committed the genocide of the Yazidis (2014). The coalition and local forces retook Mosul (July 2017) and Raqqa (October 2017); ends '
       'with the fall of its last territory at Baghuz (23 March 2019). Its provinces elsewhere (Libya, Sinai, Afghanistan, West Africa) were affiliates, not its territory here. '
       + T_A[0] + '2014 (its own proclamations, coins and documents).')
IL1z = ('S184 R8 a（标准v1.51，“未获承认之宣告国家”案例说明）。伊斯兰国，前称伊拉克和黎凡特伊斯兰国，2014年1月起据拉卡，2014年6月取摩苏尔与提克里特。2014年6月29日阿布·贝克尔·巴格达迪宣布建立哈里发国为始'
        '（威尔逊中心）：经由自身之诸省、法庭、宗教警察、税收、石油收入与军队统治叙利亚约三分之一与伊拉克百分之四十之地，以拉卡为实际首都。无任何国家承认，与所有邻国及美国领导之联军交战；'
        '对雅兹迪人实施种族灭绝（2014年）。联军与当地武装收复摩苏尔（2017年7月）与拉卡（2017年10月）；2019年3月23日失其最后领土巴古兹而止。其在他处之“诸省”（利比亚、西奈、阿富汗、西非）为附属组织，不计入此处领土。'
        + T_A[1] + '2014年（其自身之宣告、钱币与文书）。')
ISL = d.add_polity(fields={'name_en': 'Islamic State', 'name_zh': '伊斯兰国', 'qualifier_en': '2014–2019', 'qualifier_zh': '2014—2019年', 'region_id': WA, 'evidence_tier': 'A',
                           'present_day_codes': 'SYR;IRQ', 'enwiki': 'Islamic State', 'wikidata': 'Q2429253', 'founder_en': 'Abu Bakr al-Baghdadi', 'founder_zh': '阿布·贝克尔·巴格达迪'},
                   spans=[SP(2014, 2019, ISSRC, IL1, IL1z)],
                   phases=[P(2014, 2019, 'The territorial caliphate', '领土哈里发国',
                             'From the proclamation of the caliphate (2014): Sinjar, the coalition air war, the loss of Kobani (2015), Mosul (2017) and Raqqa (2017), until the fall of Baghuz (2019).',
                             '自宣布哈里发国（2014年）起：辛贾尔，联军空袭，失科巴尼（2015年）、摩苏尔（2017年）与拉卡（2017年），至巴古兹陷落（2019年）止。')],
                   ratings={}, source=ISSRC, reason_en=TAG[0] + 'S184 R8 a')
ADDS = [ISL]

# ------------------------------------------------------------------ 2b. names
for r in d.t['polity_names']:
    if r['polity_id'] == SYR and r['name_type'] == 'official' and r['name_en'] == 'Syrian Republic' and r['start'] == '1946':
        d._note('set_name', SYR, 'Syrian Republic: 1946–1958 -> 1944–1958 (D1 a)', W)
        r['start'] = '1944'; r['source'] = W
d._touch('polity_names')
NAMES = [(SYR, 'historiographic', 'First Syrian Republic', '叙利亚第一共和国', '1944', '1950', 'Historiography\'s name for the republic before the constitution of 1950 (enwiki "Syrian Republics")', '1950年宪法前共和国之史学名称（英文维基“叙利亚共和国”）'),
         (LEB, 'official', 'Lebanese Republic', '黎巴嫩共和国', '', '', 'The official name (enwiki)', '正式名称（英文维基）'),
         (ISR, 'official', 'State of Israel', '以色列国', '', '', 'The official name (enwiki)', '正式名称（英文维基）'),
         (PSE, 'official', 'Palestinian National Authority', '巴勒斯坦民族权力机构', '1994', '2013', 'The name of the governing authority until the decree of January 2013 (enwiki "Palestinian Authority")', '2013年1月法令前之管治当局名称（英文维基“巴勒斯坦权力机构”）'),
         (PSE, 'official', 'State of Palestine', '巴勒斯坦国', '2013', '', 'Used by the Authority from January 2013 (enwiki)', '2013年1月起权力机构所用（英文维基）'),
         (ISL, 'alternative', 'Islamic State of Iraq and the Levant', '伊拉克和黎凡特伊斯兰国', '', '', 'The name until June 2014; also ISIS, Daesh (enwiki)', '2014年6月前之名称；亦称ISIS、达伊沙（英文维基）'),
         (SYN, 'alternative', 'Syrian transitional government', '叙利亚过渡政府', '', '', 'Descriptive name for the authorities after December 2024', '2024年12月后当局之描述性名称')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role, *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', src=W, lst=('enwiki', '英文维基'), acting='false'):
    if rid and en is None:
        en, zh = row(rid)['name_en'], row(rid)['name_zh']
    ae = az = ''
    m = re.match(r'^(.*?) \((.*)\)$', en)
    if m:
        en, ae = m.group(1), m.group(2)
        mz = re.match(r'^(.*?)（(.*)）$', zh)
        assert mz, (en, zh)
        zh, az = mz.group(1), mz.group(2)
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=(ep if e != '' else ''),
             is_acting=acting, alt_name_en=ae, alt_name_zh=az,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def RR(pid, lst, rows, src, cert='probable', title='title.prime_minister'):
    """rows: (rid, en, zh, s, e, role, sp, ep, x_en, x_zh[, cert[, title[, acting]]]); en None = keep the legacy names"""
    for r in rows:
        rid, en, zh, s, e, ro, sp, ep, xe, xz = r[:10]
        R(pid, rid, en, zh, s, e, (r[11] if len(r) > 11 and r[11] else title), ro, sp=sp, ep=ep, cert=(r[10] if len(r) > 10 and r[10] else cert), lst=lst, x_en=xe, x_zh=xz,
          src=src, acting=(r[12] if len(r) > 12 else 'false'))
MO, HG, HS, ER, PL = 'monarch', 'head_of_government', 'head_of_state', 'effective_ruler', 'party_leader'
X = 'exact'
PM, PRES, CAL, MIL = 'title.prime_minister', 'title.president', 'title.caliph', 'title.military_leader'
N = None

# --- Lebanon (presidents and prime ministers)
LLB = ('enwiki "List of presidents of Lebanon" and "List of prime ministers of Lebanon" (tables)', '英文维基“黎巴嫩总统列表”与“黎巴嫩总理列表”（表）')
LBS = W + ';' + JVL
RR(LEB, LLB, [
    ('R020527', N, N, 1944, 1952, HS, X, X, 'president from 21 September 1943, restored 22 November 1943 after his arrest by the French; resigned 18 September 1952 (Rose Water Revolution)', '1943年9月21日任总统，遭法方逮捕后于1943年11月22日复职；1952年9月18日辞职（玫瑰水革命）', '', PRES),
    ('R020538', N, N, 1952, 1958, HS, X, X, '23 September 1952 – 22 September 1958 (after Fouad Chehab\'s four days as acting president)', '1952年9月23日—1958年9月22日（福阿德·谢哈布代理四日之后）', '', PRES),
    ('R020546', N, N, 1958, 1964, HS, X, X, '23 September 1958 – 22 September 1964', '1958年9月23日—1964年9月22日', '', PRES),
    ('R020551', N, N, 1964, 1970, HS, X, X, '23 September 1964 – 22 September 1970', '1964年9月23日—1970年9月22日', '', PRES),
    ('R020558', N, N, 1970, 1976, HS, X, X, '23 September 1970 – 22 September 1976', '1970年9月23日—1976年9月22日', '', PRES),
    ('R020565', N, N, 1976, 1982, HS, X, X, '23 September 1976 – 22 September 1982', '1976年9月23日—1982年9月22日', '', PRES),
    ('R020568', N, N, 1982, 1982, HS, X, X, 'president-elect from 23 August 1982; assassinated 14 September 1982 before taking office', '1982年8月23日当选；1982年9月14日就职前遇刺', '', PRES),
    ('R020569', N, N, 1982, 1988, HS, X, X, '23 September 1982 – 22 September 1988; appointed Michel Aoun to head a military cabinet', '1982年9月23日—1988年9月22日；任命米歇尔·奥恩组织军政府内阁', '', PRES),
    ('R020572', N, N, 1989, 1989, HS, X, X, 'elected 5 November 1989 under the Taif Agreement; assassinated 22 November 1989', '1989年11月5日依《塔伊夫协议》当选；1989年11月22日遇刺', '', PRES),
    ('R020573', N, N, 1989, 1998, HS, X, X, '24 November 1989 – 24 November 1998 (term extended by three years in 1995)', '1989年11月24日—1998年11月24日（1995年任期延长三年）', '', PRES),
    ('R020578', N, N, 1998, 2007, HS, X, X, '24 November 1998 – 24 November 2007 (term extended by three years in 2004)', '1998年11月24日—2007年11月24日（2004年任期延长三年）', '', PRES),
    ('R020583', N, N, 2008, 2014, HS, X, X, '25 May 2008 – 25 May 2014, after the Doha agreement', '2008年5月25日—2014年5月25日，多哈协议之后', '', PRES),
    ('R020588', N, N, 2016, 2022, HS, X, X, '31 October 2016 – 30 October 2022', '2016年10月31日—2022年10月30日', '', PRES),
    ('R020591', N, N, 2025, '', HS, X, '', 'from 9 January 2025', '2025年1月9日起', '', PRES),
    ('R020526', N, N, 1944, 1945, HG, X, X, 'prime minister from 25 September 1943; to 10 January 1945', '1943年9月25日任总理；至1945年1月10日'),
    ('R020528', N, N, 1945, 1945, HG, X, X, '10 January – 20 August 1945', '1945年1月10日—8月20日'),
    ('R020529', N, N, 1945, 1946, HG, X, X, '23 August 1945 – 22 May 1946', '1945年8月23日—1946年5月22日'),
    ('R020530', N, N, 1946, 1946, HG, X, X, '22 May – 14 December 1946', '1946年5月22日—12月14日'),
    ('R020531', N, N, 1946, 1951, HG, X, X, '14 December 1946 – 14 February 1951', '1946年12月14日—1951年2月14日'),
    ('R020532', N, N, 1951, 1951, HG, X, X, '14 February – 7 April 1951', '1951年2月14日—4月7日'),
    ('R020533', N, N, 1951, 1952, HG, X, X, '7 April 1951 – 11 February 1952', '1951年4月7日—1952年2月11日'),
    ('R020534', N, N, 1952, 1952, HG, X, X, '11 February – 9 September 1952', '1952年2月11日—9月9日'),
    ('R020535', N, N, 1952, 1952, HG, X, X, '10–14 September 1952', '1952年9月10日—14日'),
    ('R020536', N, N, 1952, 1952, HG, X, X, '14–18 September 1952', '1952年9月14日—18日'),
    ('R020537', N, N, 1952, 1953, HG, X, X, '1 October 1952 – 1 May 1953 (after Fouad Chehab\'s military cabinet of 13 days)', '1952年10月1日—1953年5月1日（福阿德·谢哈布十三日之军人内阁之后）'),
    ('R020539', N, N, 1953, 1953, HG, X, X, '1 May – 16 August 1953', '1953年5月1日—8月16日'),
    ('R020540', N, N, 1953, 1954, HG, X, X, '16 August 1953 – 16 September 1954', '1953年8月16日—1954年9月16日'),
    ('R020541', N, N, 1954, 1955, HG, X, X, '16 September 1954 – 19 September 1955', '1954年9月16日—1955年9月19日'),
    ('R020542', N, N, 1955, 1956, HG, X, X, '19 September 1955 – 20 March 1956', '1955年9月19日—1956年3月20日'),
    ('R020543', N, N, 1956, 1956, HG, X, X, '20 March – 18 November 1956', '1956年3月20日—11月18日'),
    ('R020544', N, N, 1956, 1958, HG, X, X, '18 November 1956 – 20 September 1958', '1956年11月18日—1958年9月20日'),
    ('R020545', N, N, 1958, 1960, HG, X, X, '24 September 1958 – 14 May 1960', '1958年9月24日—1960年5月14日'),
    ('R020547', N, N, 1960, 1960, HG, X, X, '14 May – 1 August 1960', '1960年5月14日—8月1日'),
    ('R020548', N, N, 1960, 1961, HG, X, X, '2 August 1960 – 31 October 1961', '1960年8月2日—1961年10月31日'),
    ('R020549', N, N, 1961, 1964, HG, X, X, '31 October 1961 – 20 February 1964', '1961年10月31日—1964年2月20日'),
    ('R020550', N, N, 1964, 1965, HG, X, X, '20 February 1964 – 25 July 1965', '1964年2月20日—1965年7月25日'),
    ('R020552', N, N, 1965, 1966, HG, X, X, '25 July 1965 – 9 April 1966', '1965年7月25日—1966年4月9日'),
    ('R020553', N, N, 1966, 1966, HG, X, X, '9 April – 2 December 1966', '1966年4月9日—12月2日'),
    ('R020554', N, N, 1966, 1968, HG, X, X, '7 December 1966 – 8 February 1968', '1966年12月7日—1968年2月8日'),
    ('R020555', N, N, 1968, 1969, HG, X, X, '8 February 1968 – 15 January 1969', '1968年2月8日—1969年1月15日'),
    ('R020556', N, N, 1969, 1970, HG, X, X, '15 January 1969 – 13 October 1970', '1969年1月15日—1970年10月13日'),
    ('R020557', N, N, 1970, 1973, HG, X, X, '13 October 1970 – 25 April 1973', '1970年10月13日—1973年4月25日'),
    ('R020559', N, N, 1973, 1973, HG, X, X, '25 April – 21 June 1973', '1973年4月25日—6月21日'),
    ('R020560', N, N, 1973, 1974, HG, X, X, '21 June 1973 – 31 October 1974', '1973年6月21日—1974年10月31日'),
    ('R020561', N, N, 1974, 1975, HG, X, X, '31 October 1974 – 24 May 1975', '1974年10月31日—1975年5月24日'),
    ('R020562', N, N, 1975, 1975, HG, X, X, 'military cabinet, 24–27 May 1975', '军人内阁，1975年5月24日—27日'),
    ('R020563', N, N, 1975, 1976, HG, X, X, '1 July 1975 – 8 December 1976', '1975年7月1日—1976年12月8日'),
    ('R020564', N, N, 1976, 1980, HG, X, X, '8 December 1976 – 20 July 1980', '1976年12月8日—1980年7月20日'),
    ('R020566', N, N, 1980, 1980, HG, X, X, 'designated 20 July 1980, formed no government; to 25 October 1980', '1980年7月20日受命，未能组阁；至1980年10月25日'),
    ('R020567', N, N, 1980, 1984, HG, X, X, '25 October 1980 – 30 April 1984', '1980年10月25日—1984年4月30日'),
    ('R020570', N, N, 1984, 1987, HG, X, X, '30 April 1984 – 1 June 1987 (assassinated)', '1984年4月30日—1987年6月1日（遇刺）'),
    ('R020571', N, N, 1987, 1990, HG, X, X, 'acting from 2 June 1987; disputed with Aoun\'s military cabinet from 22 September 1988; to 24 December 1990', '1987年6月2日起代理；1988年9月22日起与奥恩之军政府内阁对立；至1990年12月24日', 'disputed'),
    (None, 'Michel Aoun', '米歇尔·奥恩', 1988, 1990, HG, X, X, 'head of the military cabinet appointed by Amine Gemayel, 22 September 1988 – 13 October 1990 (disputed; ousted by the Syrian army)', '阿明·杰马耶勒任命之军政府内阁首脑，1988年9月22日—1990年10月13日（有争议；为叙军所逐）', 'disputed'),
    ('R020574', N, N, 1990, 1992, HG, X, X, '24 December 1990 – 16 May 1992', '1990年12月24日—1992年5月16日'),
    ('R020575', N, N, 1992, 1992, HG, X, X, '16 May – 31 October 1992', '1992年5月16日—10月31日'),
    ('R020576', N, N, 1992, 1998, HG, X, X, '31 October 1992 – 4 December 1998', '1992年10月31日—1998年12月4日'),
    ('R020577', N, N, 1998, 2000, HG, X, X, '4 December 1998 – 26 October 2000', '1998年12月4日—2000年10月26日'),
    ('R020579', N, N, 2000, 2004, HG, X, X, '26 October 2000 – 26 October 2004; assassinated 14 February 2005', '2000年10月26日—2004年10月26日；2005年2月14日遇刺'),
    ('R020580', N, N, 2004, 2005, HG, X, X, '26 October 2004 – 19 April 2005', '2004年10月26日—2005年4月19日'),
    ('R020581', N, N, 2005, 2005, HG, X, X, '19 April – 19 July 2005', '2005年4月19日—7月19日'),
    ('R020582', N, N, 2005, 2009, HG, X, X, '19 July 2005 – 9 November 2009; his cabinet exercised the presidency 2007–2008', '2005年7月19日—2009年11月9日；其内阁于2007—2008年代行总统职权'),
    ('R020584', N, N, 2009, 2011, HG, X, X, '9 November 2009 – 13 June 2011', '2009年11月9日—2011年6月13日'),
    ('R020585', N, N, 2011, 2014, HG, X, X, '13 June 2011 – 15 February 2014', '2011年6月13日—2014年2月15日'),
    ('R020586', N, N, 2014, 2016, HG, X, X, '15 February 2014 – 18 December 2016; his cabinet exercised the presidency 2014–2016', '2014年2月15日—2016年12月18日；其内阁于2014—2016年代行总统职权'),
    ('R020587', N, N, 2016, 2020, HG, X, X, '18 December 2016 – 21 January 2020', '2016年12月18日—2020年1月21日'),
    ('R020589', N, N, 2020, 2021, HG, X, X, '21 January 2020 – 10 September 2021', '2020年1月21日—2021年9月10日'),
    ('R020590', N, N, 2021, 2025, HG, X, X, '10 September 2021 – 8 February 2025; his cabinet exercised the presidency 2022–2025', '2021年9月10日—2025年2月8日；其内阁于2022—2025年代行总统职权'),
    ('R020592', N, N, 2025, '', HG, X, '', 'from 8 February 2025', '2025年2月8日起')], LBS)

# --- Syria 1944–2024
LSY = ('enwiki "List of presidents of Syria" and "List of prime ministers of Syria" (tables)', '英文维基“叙利亚总统列表”与“叙利亚总理列表”（表）')
SYS = W + ';' + ARCH
RR(SYR, LSY, [
    ('R020728', N, N, 1944, 1949, HS, X, X, 'president from 17 August 1943; deposed by the coup of 30 March 1949', '1943年8月17日任总统；1949年3月30日政变被废', '', PRES),
    ('R020730', N, N, 1949, 1949, HS, X, X, 'head of state as commander-in-chief from the coup of 30 March 1949, president 26 June – 14 August 1949 (executed)', '1949年3月30日政变起以总司令为国家元首，1949年6月26日—8月14日为总统（被处决）', '', PRES),
    (None, 'Adib Shishakli', '阿迪卜·施舍克里', 1949, 1953, ER, X, X, 'chief of staff and effective ruler from his coup of 19 December 1949; ruled through Fawzi Selu after his second coup (December 1951)', '1949年12月19日政变起任参谋长并为实际统治者；1951年12月第二次政变后经福兹·塞卢统治', '', MIL),
    ('R020736', N, N, 1949, 1951, HS, X, X, '19 December 1949 – 2 December 1951 (resigned after Shishakli\'s second coup)', '1949年12月19日—1951年12月2日（希沙克利第二次政变后辞职）', '', PRES),
    ('R020741', N, N, 1951, 1953, HS, X, X, 'head of state 3 December 1951 – 11 July 1953 under Shishakli', '1951年12月3日—1953年7月11日在希沙克利之下为国家元首', '', PRES),
    ('R020743', N, N, 1953, 1954, HS, X, X, 'president 11 July 1953 – 25 February 1954 (overthrown)', '1953年7月11日—1954年2月25日任总统（被推翻）', '', PRES),
    ('R020746', N, N, 1954, 1955, HS, X, X, 'restored 28 February 1954 – 6 September 1955', '1954年2月28日复任—1955年9月6日', '', PRES),
    ('R020750', N, N, 1955, 1958, HS, X, X, '6 September 1955 – 22 February 1958 (union with Egypt)', '1955年9月6日—1958年2月22日（与埃及合并）', '', PRES),
    ('R020752', N, N, 1961, 1961, HS, X, X, 'acting head of state 29 September – 20 November 1961', '1961年9月29日—11月20日代理国家元首', '', PRES, 'true'),
    ('R020756', N, N, 1961, 1963, HS, X, X, '14 December 1961 – 8 March 1963 (briefly deposed by the army 28 March – 2 April 1962)', '1961年12月14日—1963年3月8日（1962年3月28日—4月2日一度为军方所废）', '', PRES),
    ('R020759', N, N, 1963, 1963, HS, X, X, 'chairman of the National Council of the Revolutionary Command, 9 March – 27 July 1963', '革命指挥全国委员会主席，1963年3月9日—7月27日', '', PRES),
    ('R021735', N, N, 1963, 1966, HS, X, X, '27 July 1963 – 23 February 1966 (overthrown)', '1963年7月27日—1966年2月23日（被推翻）', '', PRES),
    ('R021736', N, N, 1966, 1970, HS, X, X, '25 February 1966 – 18 November 1970', '1966年2月25日—1970年11月18日', '', PRES),
    ('R021737', N, N, 1966, 1970, PL, X, X, 'assistant regional secretary of the Ba\'ath Party and the strongman of the regime from the coup of 23 February 1966 to the Corrective Movement (13 November 1970)', '1966年2月23日政变起任复兴党地区副书记、政权之实际强人，至纠正运动（1970年11月13日）', '', 'title.assistant_regional_secretary_of_srb'),
    ('R021738', N, N, 1970, 1971, HS, X, X, 'acting head of state 18 November 1970 – 12 March 1971', '1970年11月18日—1971年3月12日代理国家元首', '', PRES, 'true'),
    ('R021739', N, N, 1971, 2000, HS, X, X, 'president 12 March 1971 – 10 June 2000 (d.); effective ruler from the Corrective Movement (November 1970) and regional secretary of the Ba\'ath Party', '1971年3月12日—2000年6月10日任总统（卒）；纠正运动（1970年11月）起为实际统治者并任复兴党地区书记', '', PRES),
    ('R021740', N, N, 2000, 2000, HS, X, X, 'acting 10 June – 17 July 2000', '2000年6月10日—7月17日代理', '', PRES, 'true'),
    ('R021741', N, N, 2000, 2024, HS, X, X, '17 July 2000 – 8 December 2024 (fled to Moscow)', '2000年7月17日—2024年12月8日（出逃莫斯科）', '', PRES),
    ('R020726', N, N, 1944, 1944, HG, X, X, 'prime minister from 19 August 1943; to 14 October 1944', '1943年8月19日任总理；至1944年10月14日'),
    (None, 'Fares al-Khoury', '法里斯·胡里', 1944, 1945, HG, X, X, '14 October 1944 – 1 October 1945', '1944年10月14日—1945年10月1日'),
    (None, 'Saadallah al-Jabiri', '萨阿达拉·贾比里', 1945, 1946, HG, X, X, '1 October 1945 – 16 December 1946', '1945年10月1日—1946年12月16日'),
    ('R020727', N, N, 1946, 1948, HG, X, X, '29 December 1946 – 17 December 1948', '1946年12月29日—1948年12月17日'),
    ('R020729', N, N, 1948, 1949, HG, X, X, '17 December 1948 – 30 March 1949 (deposed with Quwatli)', '1948年12月17日—1949年3月30日（与库瓦特利同被废）'),
    ('R020731', N, N, 1949, 1949, HG, X, X, '30 March – 26 June 1949', '1949年3月30日—6月26日'),
    ('R020732', N, N, 1949, 1949, HG, X, X, '26 June – 14 August 1949 (executed with Za\'im)', '1949年6月26日—8月14日（与扎伊姆同被处决）'),
    ('R020733', N, N, 1949, 1949, HG, X, X, '14 August – 24 December 1949', '1949年8月14日—12月24日'),
    ('R020734', N, N, 1949, 1949, HG, X, X, '24–27 December 1949', '1949年12月24日—27日'),
    ('R020735', N, N, 1949, 1950, HG, X, X, '27 December 1949 – 4 June 1950', '1949年12月27日—1950年6月4日'),
    ('R020737', N, N, 1950, 1951, HG, X, X, '4 June 1950 – 27 March 1951', '1950年6月4日—1951年3月27日'),
    ('R020738', N, N, 1951, 1951, HG, X, X, '27 March – 9 August 1951', '1951年3月27日—8月9日'),
    ('R020739', N, N, 1951, 1951, HG, X, X, '9 August – 13 November 1951', '1951年8月9日—11月13日'),
    ('R020740', N, N, 1951, 1951, HG, X, X, '28–29 November 1951 (arrested in Shishakli\'s coup)', '1951年11月28日—29日（希沙克利政变中被捕）'),
    ('R020742', N, N, 1951, 1953, HG, X, X, '3 December 1951 – 19 July 1953; the office then lapsed until March 1954', '1951年12月3日—1953年7月19日；此后该职空缺至1954年3月'),
    ('R020744', N, N, 1954, 1954, HG, X, X, '1 March – 19 June 1954', '1954年3月1日—6月19日'),
    ('R020745', N, N, 1954, 1954, HG, X, X, '19 June – 3 November 1954', '1954年6月19日—11月3日'),
    ('R020747', N, N, 1954, 1955, HG, X, X, '3 November 1954 – 13 February 1955', '1954年11月3日—1955年2月13日'),
    ('R020748', N, N, 1955, 1955, HG, X, X, '13 February – 13 September 1955', '1955年2月13日—9月13日'),
    ('R020749', N, N, 1955, 1956, HG, X, X, '13 September 1955 – 14 June 1956', '1955年9月13日—1956年6月14日'),
    ('R020751', N, N, 1956, 1958, HG, X, X, '14 June 1956 – 1 February 1958', '1956年6月14日—1958年2月1日'),
    ('R020753', N, N, 1961, 1961, HG, X, X, '29 September – 20 November 1961', '1961年9月29日—11月20日'),
    ('R020754', N, N, 1961, 1961, HG, X, X, '20 November – 14 December 1961', '1961年11月20日—12月14日'),
    ('R020755', N, N, 1961, 1962, HG, X, X, '22 December 1961 – 27 March 1962', '1961年12月22日—1962年3月27日'),
    ('R020757', N, N, 1962, 1962, HG, X, X, '16 April – 17 September 1962', '1962年4月16日—9月17日'),
    ('R020758', N, N, 1962, 1963, HG, X, X, '17 September 1962 – 9 March 1963 (overthrown by the Ba\'athist coup)', '1962年9月17日—1963年3月9日（复兴党政变推翻）'),
    ('R020761', N, N, 1963, 1963, HG, X, X, '9 March – 11 November 1963', '1963年3月9日—11月11日'),
    (None, 'Amin al-Hafiz', '阿明·哈菲兹', 1963, 1964, HG, X, X, '12 November 1963 – 13 May 1964 (also head of state)', '1963年11月12日—1964年5月13日（兼国家元首）'),
    (None, 'Salah al-Din al-Bitar', '萨拉丁·比塔尔', 1964, 1964, HG, X, X, '14 May – 3 October 1964', '1964年5月14日—10月3日'),
    (None, 'Amin al-Hafiz', '阿明·哈菲兹', 1964, 1965, HG, X, X, '4 October 1964 – 22 September 1965', '1964年10月4日—1965年9月22日'),
    (None, 'Yusuf Zuayyin', '尤素福·祖阿因', 1965, 1965, HG, X, X, '22 September – 21 December 1965', '1965年9月22日—12月21日'),
    (None, 'Salah al-Din al-Bitar', '萨拉丁·比塔尔', 1966, 1966, HG, X, X, '1 January – 23 February 1966 (overthrown)', '1966年1月1日—2月23日（被推翻）'),
    (None, 'Yusuf Zuayyin', '尤素福·祖阿因', 1966, 1968, HG, X, X, '1 March 1966 – 29 October 1968', '1966年3月1日—1968年10月29日'),
    (None, 'Nureddin al-Atassi', '努尔丁·阿塔西', 1968, 1970, HG, X, X, '29 October 1968 – 18 November 1970 (also head of state)', '1968年10月29日—1970年11月18日（兼国家元首）'),
    (None, 'Hafez al-Assad', '哈菲兹·阿萨德', 1970, 1971, HG, X, X, '21 November 1970 – 3 April 1971', '1970年11月21日—1971年4月3日'),
    (None, 'Abdul Rahman Khleifawi', '阿卜杜勒·拉赫曼·赫莱法维', 1971, 1972, HG, X, X, '3 April 1971 – 21 December 1972', '1971年4月3日—1972年12月21日'),
    (None, 'Mahmoud al-Ayyubi', '马哈茂德·阿尤比', 1972, 1976, HG, X, X, '21 December 1972 – 7 August 1976', '1972年12月21日—1976年8月7日'),
    (None, 'Abdul Rahman Khleifawi', '阿卜杜勒·拉赫曼·赫莱法维', 1976, 1978, HG, X, X, '7 August 1976 – 27 March 1978', '1976年8月7日—1978年3月27日'),
    (None, 'Muhammad Ali al-Halabi', '穆罕默德·阿里·哈拉比', 1978, 1980, HG, X, X, '27 March 1978 – 9 January 1980', '1978年3月27日—1980年1月9日'),
    (None, 'Abdul Rauf al-Kasm', '阿卜杜勒·拉乌夫·卡斯姆', 1980, 1987, HG, X, X, '9 January 1980 – 1 November 1987', '1980年1月9日—1987年11月1日'),
    (None, 'Mahmoud Al-Zoubi', '马哈茂德·祖阿比', 1987, 2000, HG, X, X, '1 November 1987 – 7 March 2000', '1987年11月1日—2000年3月7日'),
    (None, 'Muhammad Mustafa Mero', '穆罕默德·穆斯塔法·米鲁', 2000, 2003, HG, X, X, '7 March 2000 – 10 September 2003', '2000年3月7日—2003年9月10日'),
    (None, 'Muhammad Naji al-Otari', '穆罕默德·纳吉·奥特里', 2003, 2011, HG, X, X, '10 September 2003 – 14 April 2011', '2003年9月10日—2011年4月14日'),
    (None, 'Adel Safar', '阿德尔·萨法尔', 2011, 2012, HG, X, X, '14 April 2011 – 23 June 2012', '2011年4月14日—2012年6月23日'),
    (None, 'Riyad Farid Hijab', '里亚德·法里德·希贾卜', 2012, 2012, HG, X, X, '23 June – 6 August 2012 (defected)', '2012年6月23日—8月6日（叛逃）'),
    (None, 'Wael Nader al-Halqi', '瓦埃勒·纳迪尔·哈勒吉', 2012, 2016, HG, X, X, '9 August 2012 – 3 July 2016', '2012年8月9日—2016年7月3日'),
    (None, 'Imad Khamis', '伊马德·哈米斯', 2016, 2020, HG, X, X, '3 July 2016 – 11 June 2020', '2016年7月3日—2020年6月11日'),
    (None, 'Hussein Arnous', '侯赛因·阿尔努斯', 2020, 2024, HG, X, X, '11 June 2020 – 14 September 2024', '2020年6月11日—2024年9月14日'),
    (None, 'Mohammad Ghazi al-Jalali', '穆罕默德·加齐·贾拉利', 2024, 2024, HG, X, X, '14 September – 8 December 2024; handed over to the new authorities on 10 December', '2024年9月14日—12月8日；12月10日移交新当局')], SYS)
d.delete_ruler('R020760', reason='Khalid al-Azm\'s one day as prime minister under the Ba\'athist coup (8–9 March 1963) is the end of his row R020758 (enwiki table)', source=W)

# --- Syria from 2024
LSN = ('enwiki "List of presidents of Syria" and "List of prime ministers of Syria" (tables)', '英文维基“叙利亚总统列表”与“叙利亚总理列表”（表）')
RR(SYN, LSN, [
    ('R023497', N, N, 2024, '', HS, X, '', 'leader of the Military Operations Command and de facto leader from 8 December 2024; president for the transition from 29 January 2025', '2024年12月8日起任军事行动指挥部领导人并为实际领导人；2025年1月29日起任过渡总统', '', PRES),
    (None, 'Mohammed al-Bashir', '穆罕默德·巴希尔', 2024, 2025, HG, X, X, 'caretaker prime minister 10 December 2024 – 29 March 2025, when the office was abolished', '看守总理，2024年12月10日—2025年3月29日，是日该职废除')], NSRC)

# --- Israel
LIL = ('enwiki "List of prime ministers of Israel" and "List of presidents of Israel" (tables)', '英文维基“以色列总理列表”与“以色列总统列表”（表）')
ILS = W + ';' + PMO
RR(ISR, LIL, [
    ('R021080', N, N, 1948, 1952, HS, X, X, 'president of the Provisional State Council from 16 May 1948, president from 17 February 1949; d. 9 November 1952', '1948年5月16日任临时国务委员会主席，1949年2月17日任总统；1952年11月9日卒', '', PRES),
    ('R021082', N, N, 1952, 1952, HS, X, X, 'acting 9 November – 16 December 1952 (speaker of the Knesset)', '1952年11月9日—12月16日代理（议会议长）', '', PRES, 'true'),
    ('R021083', N, N, 1952, 1963, HS, X, X, '16 December 1952 – 23 April 1963 (d.)', '1952年12月16日—1963年4月23日（卒）', '', PRES),
    ('R021087', N, N, 1963, 1973, HS, X, X, '21 May 1963 – 24 May 1973', '1963年5月21日—1973年5月24日', '', PRES),
    ('R021089', N, N, 1973, 1978, HS, X, X, '24 May 1973 – 29 May 1978', '1973年5月24日—1978年5月29日', '', PRES),
    ('R021092', N, N, 1978, 1983, HS, X, X, '29 May 1978 – 5 May 1983', '1978年5月29日—1983年5月5日', '', PRES),
    ('R021094', N, N, 1983, 1993, HS, X, X, '5 May 1983 – 13 May 1993', '1983年5月5日—1993年5月13日', '', PRES),
    ('R021098', N, N, 1993, 2000, HS, X, X, '13 May 1993 – 13 July 2000 (resigned)', '1993年5月13日—2000年7月13日（辞职）', '', PRES),
    ('R021102', N, N, 2000, 2007, HS, X, X, '1 August 2000 – 1 July 2007 (resigned)', '2000年8月1日—2007年7月1日（辞职）', '', PRES),
    ('R021105', N, N, 2007, 2014, HS, X, X, '15 July 2007 – 24 July 2014', '2007年7月15日—2014年7月24日', '', PRES),
    ('R021107', N, N, 2014, 2021, HS, X, X, '24 July 2014 – 7 July 2021', '2014年7月24日—2021年7月7日', '', PRES),
    ('R021109', N, N, 2021, '', HS, X, '', 'from 7 July 2021', '2021年7月7日起', '', PRES),
    ('R021081', N, N, 1948, 1953, HG, X, X, '14 May 1948 – 7 December 1953 (resigned)', '1948年5月14日—1953年12月7日（辞职）'),
    ('R021084', N, N, 1953, 1955, HG, X, X, 'acting from 7 December 1953, prime minister 26 January 1954 – 3 November 1955', '1953年12月7日起代理，1954年1月26日—1955年11月3日任总理'),
    ('R021085', N, N, 1955, 1963, HG, X, X, '3 November 1955 – 26 June 1963', '1955年11月3日—1963年6月26日'),
    ('R021086', N, N, 1963, 1969, HG, X, X, '26 June 1963 – 26 February 1969 (d.); Yigal Allon was interim prime minister for 19 days', '1963年6月26日—1969年2月26日（卒）；伊加尔·阿隆临时任总理十九日'),
    ('R021088', N, N, 1969, 1974, HG, X, X, '17 March 1969 – 3 June 1974', '1969年3月17日—1974年6月3日'),
    ('R021090', N, N, 1974, 1977, HG, X, X, '3 June 1974 – 21 June 1977', '1974年6月3日—1977年6月21日'),
    ('R021091', N, N, 1977, 1983, HG, X, X, '21 June 1977 – 10 October 1983', '1977年6月21日—1983年10月10日'),
    ('R021093', N, N, 1983, 1984, HG, X, X, '10 October 1983 – 13 September 1984', '1983年10月10日—1984年9月13日'),
    ('R021095', N, N, 1984, 1986, HG, X, X, '13 September 1984 – 20 October 1986 (rotation agreement)', '1984年9月13日—1986年10月20日（轮替协议）'),
    ('R021096', N, N, 1986, 1992, HG, X, X, '20 October 1986 – 13 July 1992', '1986年10月20日—1992年7月13日'),
    ('R021097', N, N, 1992, 1995, HG, X, X, '13 July 1992 – 4 November 1995 (assassinated)', '1992年7月13日—1995年11月4日（遇刺）'),
    ('R021099', N, N, 1995, 1996, HG, X, X, 'acting from 4 November 1995, prime minister 22 November 1995 – 18 June 1996', '1995年11月4日起代理，1995年11月22日—1996年6月18日任总理'),
    ('R021100', N, N, 1996, 1999, HG, X, X, '18 June 1996 – 6 July 1999 (directly elected)', '1996年6月18日—1999年7月6日（直选）'),
    ('R021101', N, N, 1999, 2001, HG, X, X, '6 July 1999 – 7 March 2001', '1999年7月6日—2001年3月7日'),
    ('R021103', N, N, 2001, 2006, HG, X, X, '7 March 2001 – 4 January 2006 (incapacitated by a stroke; formally to 14 April 2006)', '2001年3月7日—2006年1月4日（中风失能；名义上至2006年4月14日）'),
    ('R021104', N, N, 2006, 2009, HG, X, X, 'acting from 4 January 2006, interim from 14 April, prime minister 4 May 2006 – 31 March 2009', '2006年1月4日起代理，4月14日起临时，2006年5月4日—2009年3月31日任总理'),
    ('R021106', N, N, 2009, 2021, HG, X, X, '31 March 2009 – 13 June 2021 (caretaker 2019–2020)', '2009年3月31日—2021年6月13日（2019—2020年看守）'),
    ('R021108', N, N, 2021, 2022, HG, X, X, '13 June 2021 – 30 June 2022 (rotation agreement)', '2021年6月13日—2022年6月30日（轮替协议）'),
    ('R021110', N, N, 2022, 2022, HG, X, X, '1 July – 29 December 2022', '2022年7月1日—12月29日'),
    ('R021111', N, N, 2022, '', HG, X, '', 'from 29 December 2022; continues after the election of 27 October 2026 pending a new government', '2022年12月29日起；2026年10月27日选举后在新政府组成前继续执政')], ILS)

# --- Palestine
LPS = ('enwiki "President of the State of Palestine", "Prime Minister of the Palestinian National Authority" and "Prime Minister of the State of Palestine" (tables)',
       '英文维基“巴勒斯坦国总统”“巴勒斯坦民族权力机构总理”与“巴勒斯坦国总理”（表）')
RR(PSE, LPS, [
    ('R022758', N, N, 1994, 2004, HS, X, X, 'President of the State of Palestine (PLO) from 2 April 1989; chairman of the Palestinian Authority from its establishment (1994), elected 1996; d. 11 November 2004', '1989年4月2日任巴勒斯坦国（巴解组织）总统；1994年起任权力机构主席，1996年当选；2004年11月11日卒', '', PRES),
    ('R022759', N, N, 2004, 2005, HS, X, X, 'acting 11 November 2004 – 15 January 2005 (speaker of the Legislative Council)', '2004年11月11日—2005年1月15日代理（立法委员会主席）', '', PRES, 'true'),
    ('R022760', N, N, 2005, '', HS, X, '', 'from 15 January 2005 (elected 9 January 2005)', '2005年1月15日起（2005年1月9日当选）', '', PRES),
    (None, 'Mahmoud Abbas', '马哈茂德·阿巴斯', 2003, 2003, HG, X, X, 'first prime minister, 19 March – 6 September 2003', '首任总理，2003年3月19日—9月6日'),
    (None, 'Ahmed Qurei', '艾哈迈德·库赖', 2003, 2006, HG, X, X, '7 October 2003 – 29 March 2006 (Nabil Shaath acting for nine days in December 2005)', '2003年10月7日—2006年3月29日（2005年12月纳比勒·沙阿斯代理九日）'),
    (None, 'Ismail Haniyeh', '伊斯梅尔·哈尼亚', 2006, 2007, HG, X, X, '29 March 2006 – 14 June 2007 (dismissed; headed the unrecognised Hamas government in Gaza to 2 June 2014)', '2006年3月29日—2007年6月14日（被解职；至2014年6月2日领导未获承认之加沙哈马斯政府）'),
    (None, 'Salam Fayyad', '萨拉姆·法耶兹', 2007, 2013, HG, X, X, '15 June 2007 – 6 June 2013', '2007年6月15日—2013年6月6日'),
    (None, 'Rami Hamdallah', '拉米·哈姆达拉', 2013, 2019, HG, X, X, '6 June 2013 – 14 April 2019', '2013年6月6日—2019年4月14日'),
    (None, 'Mohammad Shtayyeh', '穆罕默德·什塔耶', 2019, 2024, HG, X, X, '14 April 2019 – 31 March 2024', '2019年4月14日—2024年3月31日'),
    (None, 'Mohammad Mustafa', '穆罕默德·穆斯塔法', 2024, '', HG, X, '', 'from 31 March 2024', '2024年3月31日起')], PSRC)

# --- Islamic State
RR(ISL, ('enwiki "Islamic State" and "Abu Bakr al-Baghdadi"', '英文维基“伊斯兰国”与“阿布·贝克尔·巴格达迪”'), [
    (None, 'Abu Bakr al-Baghdadi', '阿布·贝克尔·巴格达迪', 2014, 2019, MO, X, X, 'emir of the group from 2010, proclaimed caliph 29 June 2014; the territory ended at Baghuz (23 March 2019); killed 27 October 2019', '2010年起为该组织埃米尔，2014年6月29日称哈里发；领土于巴古兹终结（2019年3月23日）；2019年10月27日被击毙')],
   ISSRC, title=CAL)

# ------------------------------------------------------------------ 4. attributes (§7)
for pid in LEGA:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'] or 2026)) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='exact', ep='exact'):
    open_end = (e == 2026 and not d.spans(pid)[-1]['end'])
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=('' if open_end else ep)).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=('' if open_end else e), is_primary=primary, source=src, **kw)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
def whole(pid):
    sp = spans_of(pid); return sp[0][0], sp[-1][1]
PARL, PRESR, MIL_, PARTY, PROV, THEO = ('gov.rep.parliamentary', 'gov.rep.presidential', 'gov.military', 'gov.party', 'gov.provisional', 'gov.theocracy')
def S(pid, govs, caps, rel, lang, eth, ideo=()):
    """rel/lang/eth/ideo rows: (value, en, zh[, cert[, start, end[, role]]])"""
    s_, e_ = whole(pid)
    for i, g_ in enumerate(govs):
        att_rng(pid, 'government_type', g_[0], '', g_[3] or s_, g_[4] or e_, 'true' if i == 0 else 'false', g_[1], g_[2])
    for i, c in enumerate(caps):
        p_, a, b = c[0], c[1] or s_, c[2] or e_
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', c[3], c[4], c[6] if len(c) > 6 else 'probable')
    for attr, rows, role0 in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling'), ('ideology', ideo, 'official')):
        for i, r in enumerate(rows):
            v, en, zh = r[:3]
            a, b = (r[4] or s_, r[5] or e_) if len(r) > 5 else (s_, e_)
            att_rng(pid, attr, v, r[6] if len(r) > 6 else role0, a, b, 'true' if i == 0 else 'false', en, zh, (r[3] if len(r) > 3 and r[3] else 'probable'))
AR_L = [('lang.arabic', 'Arabic', '阿拉伯语')]
d.add_term('places', id='place.tel_aviv', en='Tel Aviv', zh='特拉维夫', modern_en='Tel Aviv', modern_zh='特拉维夫', country='ISR', lat='32.08', lon='34.78', wikidata='Q33935', source=W,
           note_en='Seat of Israel\'s provisional government 1948–1949', note_zh='1948—1949年以色列临时政府驻地')
for pid_, lat, lon, q in (('place.beirut', '33.898', '35.506', 'Q3820'), ('place.ramallah', '31.9', '35.2', 'Q158119')):
    t_ = next(x for x in d.t['vocab/places'] if x['id'] == pid_)
    if not t_['lat']:
        d.set_term('places', pid_, lat=lat, lon=lon, wikidata=q, source=W, reason='coordinates and QID from the enwiki API (S213)')
S(LEB, [(PARL, 'Confessional parliamentary republic under the constitution of 1926 as amended and the National Pact; the Taif amendments (1990) moved powers to the Council of Ministers',
         '依修订之1926年宪法与《国民公约》之教派议会共和国；塔伊夫修宪（1990年）将权力移至内阁', 0, 0)],
  [('place.beirut', 0, 0, 'Beirut', '贝鲁特')],
  [('rel.islam', 'No state religion; the offices are shared among the recognised confessions (Maronite president, Sunni prime minister, Shia speaker)', '无国教；诸职位于公认教派间分配（马龙派总统、逊尼派总理、什叶派议长）', '', 0, 0, 'major'),
   ('rel.christianity', 'Christian confessions, led by the Maronites, about half of the people at independence', '以马龙派为首之基督教诸派，独立时约占人口之半', '', 0, 0, 'major')],
  AR_L + [('lang.french', 'French, recognised by law for official uses (Constitution, art. 11)', '法语，依法用于若干官方用途（宪法第11条）', '', 0, 0, 'official')],
  [('eth.arab', 'Arabs of all the confessions', '各教派之阿拉伯人')])
S(SYR, [(PARL, 'Parliamentary republic under the constitution of 1930 (from 1950 that of 1950)', '依1930年宪法（1950年起依1950年宪法）之议会共和国', 1944, 1949),
        (MIL_, 'Military rule through the coups of Za\'im, Hinnawi and Shishakli, with civilian cabinets under army control', '扎伊姆、欣纳维与希沙克利诸政变下之军政，文官内阁受军方控制', 1949, 1954),
        (PARL, 'Parliamentary republic (constitution of 1950)', '议会共和国（1950年宪法）', 1954, 1958),
        (PARL, 'Parliamentary republic (constitution of 1950 restored) under army tutelage', '军方监护下之议会共和国（复行1950年宪法）', 1961, 1963),
        (PARTY, 'Ba\'athist one-party state: the party "leading the state and society" (constitution of 1973, art. 8) with the National Progressive Front; power concentrated in the Assads and the security services from 1970',
         '复兴党一党制国家：党为“国家与社会之领导者”（1973年宪法第8条），另有全国进步阵线；1970年起权力集中于阿萨德家族与安全机构', 1963, 2024)],
  [('place.damascus', 0, 0, 'Damascus', '大马士革')],
  [('rel.islam', 'Islam the religion of the head of state (constitutions of 1950 and 1973) and Islamic jurisprudence a main source of law; no state religion', '伊斯兰教为国家元首之宗教（1950与1973年宪法），伊斯兰法学为主要法源；无国教', '', 0, 0, 'major')],
  AR_L, [('eth.arab', 'Arabs (the Alawite officers and the Assad family in power from 1970)', '阿拉伯人（1970年起阿拉维派军官与阿萨德家族掌权）')],
  [('ideo.baathism', 'Ba\'athism, the state doctrine from 1963', '复兴党主义，1963年起为国家学说', '', 1963, 2024), ('ideo.arab_socialism', 'Arab socialism: nationalisations and land reform from 1963', '阿拉伯社会主义：1963年起国有化与土地改革', '', 1963, 2024)])
S(SYN, [(PROV, 'Transitional government under the Constitutional Declaration of 13 March 2025, with the president as head of the executive', '依2025年3月13日《宪法宣言》之过渡政府，以总统为行政首脑', 0, 0)],
  [('place.damascus', 0, 0, 'Damascus', '大马士革')],
  [('rel.islam', 'Islam the religion of the president and Islamic jurisprudence the main source of legislation (Constitutional Declaration, art. 3)', '伊斯兰教为总统之宗教，伊斯兰法学为立法之主要来源（《宪法宣言》第3条）', '', 0, 0, 'major')],
  AR_L, [('eth.arab', 'Arabs (Sunni leadership from Idlib)', '阿拉伯人（出自伊德利卜之逊尼派领导层）')])
S(ISR, [(PARL, 'Parliamentary republic: governments responsible to the Knesset under the Basic Laws; direct election of the prime minister 1996–2001', '议会共和国：依诸基本法对议会负责之政府；1996—2001年总理直选', 0, 0)],
  [('place.tel_aviv', 1948, 1949, 'Tel Aviv, seat of the provisional government until December 1949', '特拉维夫，临时政府驻地至1949年12月'),
   ('place.jerusalem', 1949, 0, 'Jerusalem, declared the capital (December 1949; Basic Law 1980); most embassies stayed in Tel Aviv', '耶路撒冷，宣布为首都（1949年12月；1980年基本法）；多数使馆仍在特拉维夫', 'seat', 'disputed')],
  [('rel.judaism', 'A Jewish state by its Declaration of Independence, with Orthodox control of personal status; no established church', '依《独立宣言》为犹太国家，个人身份由正统派掌管；无国教', '', 0, 0, 'major')],
  [('lang.hebrew', 'Hebrew (with Arabic official until the Nation-State Law of 2018, then of special status)', '希伯来语（阿拉伯语为官方语言至2018年《民族国家法》，此后具特殊地位）'),
   ('lang.arabic', 'Arabic, official until 2018, then of special status', '阿拉伯语，至2018年为官方语言，此后具特殊地位', '', 1948, 2018)],
  [('eth.jew', 'Jews', '犹太人')])
S(PSE, [(PARL, 'Semi-presidential authority under the Basic Law (1994–2003, amended 2003 with a prime minister); no elections since 2006 and the Legislative Council dissolved (2018)', '依基本法之半总统制权力机构（1994—2003年，2003年修订设总理）；2006年后无选举，立法委员会于2018年解散', 0, 0)],
  [('place.ramallah', 0, 0, 'Ramallah, seat of the Authority (Gaza City also in 1994–2007); East Jerusalem is the claimed capital', '拉姆安拉，权力机构驻地（1994—2007年亦驻加沙城）；东耶路撒冷为主张之首都', 'seat', 'probable')],
  [('rel.sunni_islam', 'Islam the official religion (Basic Law, art. 4), Sunni majority', '伊斯兰教为官方宗教（基本法第4条），逊尼派居多')], AR_L, [('eth.arab', 'Palestinian Arabs', '巴勒斯坦阿拉伯人')])
S(ISL, [(THEO, 'Caliphate of Abu Bakr al-Baghdadi with a shura council, provinces (wilayat) and diwans (ministries)', '阿布·贝克尔·巴格达迪之哈里发国，设协商会议、诸省与诸部', 0, 0)],
  [('place.raqqa', 0, 0, 'Raqqa, the de facto capital (to October 2017)', '拉卡，实际首都（至2017年10月）')],
  [('rel.sunni_islam', 'Sunni Islam in its Salafi-jihadist reading', '萨拉菲圣战派解读之逊尼派伊斯兰教')], AR_L, [('eth.arab', 'Arabs, with many foreign fighters', '阿拉伯人，另有大量外国战斗人员')],
  [('ideo.islamism', 'Islamic government under its reading of the sharia', '依其所解释之沙里亚之伊斯兰政府')])

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
def M(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, (aen + ' ' + pen).strip(), azh + pzh)
def GA(name, yrs, a, ay, extra=('', ''), cert='probable'):
    return (a, ay, 'gis', CLIO, cert, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + extra[0] if extra[0] else ''),
            f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + extra[1])
def PA(a, ay, src, en, zh, cert='probable'):
    return (a, ay, 'published', src, cert, f'Area: {en}', f'面积：{zh}')
def EA(a, ay, en, zh):
    return (a, ay, 'estimate', W, 'disputed', f'Area: estimate (order of magnitude): {en}', f'面积：估计（数量级）：{zh}')
def EP(p, py, en, zh):
    return (p, py, 'estimate', W, 'disputed', f'Population: estimate (order of magnitude): {en}', f'人口：估计（数量级）：{zh}')
def UP(p, py, page):
    return (p, py, 'published', W, 'probable', f'Population: UN estimate {py}, {p:g} million (enwiki "{page}").', f'人口：{py}年联合国估计，{p:g}百万（英文维基“{page}”）。')
def PP(p, py, src, en, zh, cert='probable'):
    return (p, py, 'published', src, cert, f'Population: {en}', f'人口：{zh}')
def MM(a, p):
    return M(a[0], a[1], a[2], a[3], a[4], a[5], a[6], p[0], p[1], p[2], p[3], p[4], p[5], p[6])
NOP = ('(no Cliopatria polygon)', '（Cliopatria无多边形）')
DL, DS, DI, DP = 'Demographics of Lebanon', 'Demographics of Syria', 'Demographics of Israel', 'Demographics of the State of Palestine'
IA = ('Israel within the Green Line with East Jerusalem and, from 1981, the Golan Heights (the CBS definition, 22,072 km², enwiki "' + DI + '"); the West Bank, Gaza and Sinai under military government count to no polity (§7b).',
      '绿线内以色列连同东耶路撒冷及1981年起之戈兰高地（中央统计局口径，22,072平方公里，英文维基“以色列人口”）；军事管制下之约旦河西岸、加沙与西奈不计入任何政体（§7b）。')
PA_ = ('Areas A and B of the West Bank (2,808 km²) and the Gaza Strip (365 km²) under Palestinian civil administration (enwiki "' + DP + '").',
       '巴勒斯坦民政管辖下之约旦河西岸A、B区（2,808平方公里）与加沙地带（365平方公里）（英文维基“巴勒斯坦国人口”）。')
MEAS = {
    LEB: [MM(GA('Lebanon', '1946–1947', 9.886, 1946), UP(1.35, 1950, DL)), MM(GA('Lebanon', '1949–1966', 9.835, 1960), UP(1.798, 1960, DL)),
          MM(GA('Lebanon', '1976–1982', 9.81, 1980, ('Includes the areas held by militias and foreign armies.', '含民兵与外国军队所据之地。')), UP(3.594, 1990, DL)),
          MM(GA('Lebanon', '1987–2005', 9.81, 2000), UP(4.321, 2000, DL)),
          MM(GA('Lebanon', '2014–2023', 9.684, 2015), (6.399, 2015, 'published', W, 'probable', 'Population: UN estimate 2015, 6.399 million, including about 1.5 million Syrian refugees (enwiki "' + DL + '").',
                                                     '人口：2015年联合国估计，6.399百万，含约150万叙利亚难民（英文维基“黎巴嫩人口”）。')),
          MM(GA('Lebanon', '2024', 9.684, 2024), UP(5.593, 2021, DL))],
    SYR: [MM(GA('Second Syrian Republic', '1947–1948', 186.623, 1947), EP(3.3, 1947, 'below the UN estimate of 1950 (3.544 million, enwiki "' + DS + '").', '低于1950年联合国估计（3.544百万，英文维基“叙利亚人口”）。')),
          MM(GA('Second Syrian Republic', '1949–1955', 187.923, 1950), UP(3.544, 1950, DS)),
          MM(GA('Second Syrian Republic', '1956–1957', 187.923, 1956), UP(3.989, 1955, DS)),
          MM(GA('Republic of Syria', '1961–1962', 187.923, 1962), UP(4.895, 1962, DS)),
          MM(GA('Ba\'athist Syria', '1963–1966', 187.923, 1965, ('The Golan (about 1.2 thousand km²) was lost in 1967.', '戈兰（约1.2千平方公里）于1967年失去。')), UP(5.368, 1965, DS)),
          MM(GA('Syria', '1987–2005', 186.623, 1990), UP(12.409, 1990, DS)),
          MM(GA('Syria', '2006–2013', 186.752, 2010), UP(22.338, 2010, DS)),
          MM(GA('Syria', '2006–2013', 186.752, 2011, ('The government held only about 119 thousand km² in the polygon of 2014–2023.', '2014—2023年多边形中政府仅据约11.9万平方公里。')), UP(22.731, 2011, DS))],
    SYN: [MM(EA(180, 2026, 'the whole country except the Golan and the Israeli-held zone in the south, after the government took the northeast (January 2026, AP) ' + NOP[0] + '.',
                '政府取东北部（2026年1月，美联社）后之全国，不含戈兰与南部以色列所据地带' + NOP[1] + '。'), UP(23.5, 2025, DS))],
    ISR: [MM(GA('State of Israel', '1949–1952', 21.902, 1950), UP(2.598, 1965, DI)),
          MM(PA(21.0, 1970, W, IA[0], IA[1]), UP(3.653, 1977, DI)),
          MM(PA(22.072, 1990, W, IA[0], IA[1]), UP(4.822, 1990, DI)),
          MM(PA(22.072, 2005, W, IA[0], IA[1]), UP(6.991, 2005, DI)),
          MM(PA(22.072, 2020, W, IA[0], IA[1]), UP(9.915, 2023, DI)),
          MM(PA(22.072, 2025, W, IA[0], IA[1]), UP(10.177, 2025, DI))],
    PSE: [MM(PA(3.173, 2000, W, PA_[0], PA_[1]), PP(4.0, 2006, W, 'PCBS estimate for the West Bank and Gaza 2006, 4.0 million (enwiki "' + DP + '").', '巴勒斯坦中央统计局2006年约旦河西岸与加沙估计，4.0百万（英文维基“巴勒斯坦国人口”）。')),
          MM(PA(3.173, 2010, W, PA_[0], PA_[1]), PP(4.12, 2010, W, 'US Census Bureau estimate 2010, 4.12 million (enwiki "' + DP + '").', '美国人口普查局2010年估计，4.12百万（英文维基“巴勒斯坦国人口”）。')),
          MM(EA(2.9, 2025, 'Areas A and B and the part of Gaza outside the Israeli-held zone after the ceasefire of October 2025 ' + NOP[0] + '.', 'A、B区与2025年10月停火后以色列所据地带以外之加沙部分' + NOP[1] + '。'),
             PP(5.483, 2023, W, 'PCBS estimate mid-2023 for the West Bank and Gaza, 5.48 million (enwiki "' + DP + '").', '巴勒斯坦中央统计局2023年年中约旦河西岸与加沙估计，5.48百万（英文维基“巴勒斯坦国人口”）。'))],
    ISL: [MM(PA(90.8, 2015, IHS, 'IHS Conflict Monitor, January 2015, 90,800 km² in Iraq and Syria (Reuters).', 'IHS冲突监测，2015年1月，伊拉克与叙利亚境内90,800平方公里（路透社）。'),
             PP(10, 2015, BBC, 'about 10 million at its peak (BBC); enwiki "Territory of the Islamic State" gives 8–12 million in 2015.', '高峰约10百万（英国广播公司）；英文维基“伊斯兰国领土”作2015年8—12百万。', 'disputed'))]}
GRADED = LEGA + ADDS
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('1948 Arab–Israeli War', '1948年阿拉伯—以色列战争', 'evt.war', 1948, 1949, [(ISR, 'party', ''), (SYR, 'party', ''), (LEB, 'party', ''), (EGK, 'party', ''), (JOR, 'party', '')],
     'The Arab states invaded after the declaration of Israel (15 May 1948); the armistices of 1949 left Israel with about 78 percent of Mandatory Palestine and some 700,000 Palestinians displaced (the Nakba).',
     '以色列宣布建国后阿拉伯诸国入侵（1948年5月15日）；1949年停战使以色列得委任统治巴勒斯坦约78%之地，约70万巴勒斯坦人流离（“灾难日”）。', dict(wikidata='Q49092')),
    ('March 1949 Syrian coup d\'état', '1949年3月叙利亚政变', 'evt.coup', 1949, 1949, [(SYR, 'party', '')],
     'The chief of staff Husni al-Za\'im deposed President Quwatli (30 March 1949), the first of three coups that year.', '参谋长胡斯尼·扎伊姆废黜库瓦特利总统（1949年3月30日），为是年三次政变之首。', dict(wikidata='Q643510')),
    ('1954 Syrian coup d\'état', '1954年叙利亚政变', 'evt.coup', 1954, 1954, [(SYR, 'party', '')],
     'Officers rising from Aleppo and the Druze mountain forced Shishakli to resign and leave the country (25 February 1954); parliamentary rule returned.', '起自阿勒颇与德鲁兹山之军官迫希沙克利辞职出国（1954年2月25日）；议会统治恢复。', dict(wikidata='Q3604457')),
    ('1958 Lebanon crisis', '1958年黎巴嫩危机', 'evt.civil_war', 1958, 1958, [(LEB, 'party', '')],
     'Fighting between Chamoun\'s supporters and the Nasserist opposition and the landing of US Marines (July) ended with Fouad Chehab\'s election.', '夏蒙支持者与纳赛尔派反对派交战，美国海军陆战队登陆（7月），以福阿德·谢哈布当选告终。', dict(wikidata='Q1542222')),
    ('Suez Crisis', '苏伊士运河危机', 'evt.war', 1956, 1957, [(ISR, 'party', ''), (EGR, 'party', ''), (UK, 'party', ''), (FR4, 'party', '')],
     'Israel took Sinai and Gaza in concert with Britain and France (October–November 1956) and withdrew under US and Soviet pressure (March 1957).', '以色列与英法协同攻取西奈与加沙（1956年10—11月），在美苏压力下撤出（1957年3月）。', dict(wikidata='Q49101')),
    ('1963 Syrian coup d\'état', '1963年叙利亚政变', 'evt.coup', 1963, 1963, [(SYR, 'party', '')],
     'The Ba\'athist and Nasserist officers of the Military Committee overthrew the secessionist government (8 March 1963) and set up the National Council of the Revolutionary Command.', '军事委员会之复兴党与纳赛尔派军官推翻分离政府（1963年3月8日），设革命指挥全国委员会。', dict(wikidata='Q2475925')),
    ('1966 Syrian coup d\'état', '1966年叙利亚政变', 'evt.coup', 1966, 1966, [(SYR, 'party', '')],
     'The neo-Ba\'athists of Salah Jadid overthrew Amin al-Hafiz and the party\'s founders (23 February 1966).', '萨拉赫·贾迪德之新复兴党人推翻阿明·哈菲兹与党之创始人（1966年2月23日）。', dict(wikidata='Q3560385')),
    ('Six-Day War', '六日战争', 'evt.war', 1967, 1967, [(ISR, 'party', 'phase'), (SYR, 'party', ''), (EGA, 'party', ''), (JOR, 'party', '')],
     'Israel defeated Egypt, Jordan and Syria (5–10 June 1967) and took Sinai, Gaza, the West Bank, East Jerusalem and the Golan Heights.', '以色列击败埃及、约旦与叙利亚（1967年6月5—10日），取西奈、加沙、约旦河西岸、东耶路撒冷与戈兰高地。', dict(wikidata='Q49077')),
    ('Cairo Agreement (1969)', '开罗协议（1969年）', 'evt.treaty', 1969, 1969, [(LEB, 'party', '')],
     'Nasser brokered the agreement by which the Lebanese army allowed the PLO\'s armed presence and operations from the south (3 November 1969).', '纳赛尔斡旋之协议，黎巴嫩军允许巴解组织于南部驻武装并行动（1969年11月3日）。', dict(wikidata='Q15140616')),
    ('Corrective Movement (Syria)', '纠正运动（叙利亚）', 'evt.coup', 1970, 1970, [(SYR, 'party', 'phase')],
     'Defence minister Hafez al-Assad arrested Salah Jadid and President al-Atassi and took power (13 November 1970).', '国防部长哈菲兹·阿萨德逮捕萨拉赫·贾迪德与阿塔西总统并掌权（1970年11月13日）。', dict(wikidata='Q136386746')),
    ('Yom Kippur War', '赎罪日战争', 'evt.war', 1973, 1973, [(ISR, 'party', ''), (SYR, 'party', ''), (EGA, 'party', '')],
     'Egypt and Syria attacked Israel on Yom Kippur (6 October 1973); Israel recovered the Golan and crossed the Suez Canal before the ceasefire (25 October).', '埃及与叙利亚于赎罪日进攻以色列（1973年10月6日）；停火（10月25日）前以色列收复戈兰并渡过苏伊士运河。', dict(wikidata='Q49100')),
    ('Lebanese Civil War', '黎巴嫩内战', 'evt.civil_war', 1975, 1990, [(LEB, 'party', 'phase'), (SYR, 'party', ''), (ISR, 'party', '')],
     'The war among the Lebanese militias, the PLO and the Syrian and Israeli armies (13 April 1975 – 1990) killed about 150,000 people; the Taif Agreement (1989) ended it.', '黎巴嫩诸民兵、巴解组织与叙以军队间之战争（1975年4月13日—1990年），死约15万人；《塔伊夫协议》（1989年）终之。', dict(wikidata='Q208484')),
    ('1977 Israeli legislative election', '1977年以色列议会选举', 'evt.election', 1977, 1977, [(ISR, 'party', 'phase')],
     'The Likud of Menachem Begin won (17 May 1977), ending the Labour movement\'s rule since independence (the Mahapakh).', '梅纳赫姆·贝京之利库德集团获胜（1977年5月17日），终结工党运动自独立以来之执政（政权更迭）。', dict(wikidata='Q2917062')),
    ('Egypt–Israel peace treaty', '埃及—以色列和约', 'evt.treaty', 1979, 1979, [(ISR, 'party', ''), (EGA, 'party', '')],
     'Signed at Washington after the Camp David Accords (26 March 1979): Israel returned Sinai by 1982 and Egypt recognised Israel.', '戴维营协议后于华盛顿签订（1979年3月26日）：以色列于1982年前归还西奈，埃及承认以色列。', dict(wikidata='Q1129412')),
    ('1982 Hama massacre', '1982年哈马屠杀', 'evt.mass_atrocity', 1982, 1982, [(SYR, 'party', '')],
     'The army crushed the Muslim Brotherhood\'s rising at Hama (February 1982), killing thousands of people.', '军队镇压穆斯林兄弟会于哈马之起事（1982年2月），杀数千人。', dict(wikidata='Q730878')),
    ('1982 Lebanon War', '1982年黎巴嫩战争', 'evt.invasion', 1982, 1985, [(ISR, 'party', ''), (LEB, 'affected', ''), (SYR, 'party', '')],
     'Israel invaded Lebanon (6 June 1982), besieged Beirut and forced the PLO out; it withdrew to a security zone in the south in 1985.', '以色列入侵黎巴嫩（1982年6月6日），围贝鲁特，迫巴解组织撤出；1985年撤至南部安全区。', dict(wikidata='Q49103')),
    ('First Intifada', '第一次巴勒斯坦大起义', 'evt.revolt', 1987, 1993, [(ISR, 'affected', '')],
     'The Palestinian uprising in the West Bank and Gaza against Israeli occupation (December 1987 – 1993).', '约旦河西岸与加沙巴勒斯坦人反抗以色列占领之起义（1987年12月—1993年）。', dict(wikidata='Q49105')),
    ('War of Liberation (1989–1990)', '解放战争（1989—1990年）', 'evt.war', 1989, 1990, [(LEB, 'party', 'phase'), (SYR, 'party', '')],
     'Michel Aoun\'s war against the Syrian army (from March 1989) ended when Syrian forces stormed the presidential palace at Baabda (13 October 1990).', '米歇尔·奥恩对叙军之战（1989年3月起）以叙军攻入巴卜达总统府告终（1990年10月13日）。', dict(wikidata='Q7076868')),
    ('Oslo I Accord', '奥斯陆第一协议', 'evt.treaty', 1993, 1993, [(ISR, 'party', 'phase')],
     'Israel and the PLO recognised each other and agreed a Declaration of Principles on interim self-government (13 September 1993).', '以色列与巴解组织相互承认，订立临时自治原则宣言（1993年9月13日）。', dict(wikidata='Q49107')),
    ('Gaza–Jericho Agreement', '加沙—杰里科协议', 'evt.treaty', 1994, 1994, [(PSE, 'party', 'start'), (ISR, 'party', '')],
     'Signed at Cairo (4 May 1994): Israel withdrew from most of Gaza and from Jericho and the Palestinian Authority took over.', '于开罗签订（1994年5月4日）：以色列撤出加沙大部与杰里科，巴勒斯坦权力机构接管。', dict(wikidata='Q1496605')),
    ('Israel–Jordan peace treaty', '以色列—约旦和约', 'evt.treaty', 1994, 1994, [(ISR, 'party', ''), (JOR, 'party', '')],
     'Signed at the Arava crossing (26 October 1994), settling the border and water shares.', '于阿拉瓦口岸签订（1994年10月26日），确定边界与水份额。', dict(wikidata='Q620988')),
    ('Oslo II Accord', '奥斯陆第二协议', 'evt.treaty', 1995, 1995, [(PSE, 'party', ''), (ISR, 'party', '')],
     'The Interim Agreement (28 September 1995) divided the West Bank into Areas A, B and C and provided for the election of the Palestinian Council.', '临时协议（1995年9月28日）将约旦河西岸分为A、B、C区，并规定选举巴勒斯坦委员会。', dict(wikidata='Q371247')),
    ('Assassination of Yitzhak Rabin', '伊扎克·拉宾遇刺', 'evt.assassination', 1995, 1995, [(ISR, 'party', '')],
     'A Jewish extremist opposed to the Oslo Accords shot Prime Minister Rabin at a peace rally in Tel Aviv (4 November 1995).', '一名反对奥斯陆协议之犹太极端分子于特拉维夫和平集会上枪杀拉宾总理（1995年11月4日）。', dict(wikidata='Q2608162', place_id='place.tel_aviv')),
    ('Second Intifada', '第二次巴勒斯坦大起义', 'evt.revolt', 2000, 2005, [(PSE, 'party', ''), (ISR, 'party', '')],
     'The uprising after the failure of Camp David (from September 2000), with suicide bombings and Israel\'s reoccupation of the West Bank cities (2002).', '戴维营会谈失败后之起义（2000年9月起），伴有自杀式爆炸与以色列重占约旦河西岸诸城（2002年）。', dict(wikidata='Q49106')),
    ('Assassination of Rafic Hariri', '拉菲克·哈里里遇刺', 'evt.assassination', 2005, 2005, [(LEB, 'party', 'phase'), (SYR, 'affected', '')],
     'A truck bomb killed the former prime minister in Beirut (14 February 2005); the Cedar Revolution protests forced the Syrian army out (30 April 2005).', '卡车炸弹于贝鲁特炸死前总理（2005年2月14日）；雪松革命抗议迫使叙军撤离（2005年4月30日）。', dict(wikidata='Q757965', place_id='place.beirut')),
    ('2006 Lebanon War', '2006年黎巴嫩战争', 'evt.war', 2006, 2006, [(ISR, 'party', ''), (LEB, 'affected', '')],
     'Israel fought Hezbollah in Lebanon after a cross-border raid (12 July – 14 August 2006); UN Resolution 1701 ended it.', '真主党越境袭击后以色列于黎巴嫩与之交战（2006年7月12日—8月14日）；联合国第1701号决议终之。', dict(wikidata='Q49104')),
    ('2006 Palestinian legislative election', '2006年巴勒斯坦立法选举', 'evt.election', 2006, 2006, [(PSE, 'party', '')],
     'Hamas won 74 of the 132 seats (25 January 2006) and formed Haniyeh\'s government.', '哈马斯赢得132席中74席（2006年1月25日），组成哈尼亚政府。', dict(wikidata='Q977390')),
    ('Battle of Gaza (2007)', '加沙之战（2007年）', 'evt.civil_war', 2007, 2007, [(PSE, 'party', 'phase')],
     'Hamas defeated Fatah\'s forces and took the Gaza Strip (10–15 June 2007); Abbas dismissed Haniyeh and appointed Fayyad in Ramallah.', '哈马斯击败法塔赫部队并夺取加沙地带（2007年6月10—15日）；阿巴斯解除哈尼亚职务，于拉姆安拉任命法耶兹。', dict(wikidata='Q373655', place_id='place.gaza')),
    ('2009 Israeli legislative election', '2009年以色列议会选举', 'evt.election', 2009, 2009, [(ISR, 'party', 'phase')],
     'Kadima won most seats but Netanyahu formed a right-wing coalition (10 February 2009; government sworn in 31 March).', '前进党得票最多，惟内塔尼亚胡组成右翼联合政府（2009年2月10日；政府3月31日就职）。', dict(wikidata='Q911180')),
    ('Syrian civil war', '叙利亚内战', 'evt.civil_war', 2011, 2024, [(SYR, 'party', 'phase'), (ISL, 'party', ''), (TUR, 'party', '')],
     'The uprising of March 2011 became a war among the government, the rebels, the Islamic State and the Kurdish-led forces, with foreign interventions; over 500,000 dead and half the people displaced.',
     '2011年3月之起义演为政府、叛军、伊斯兰国与库尔德人主导之武装之战争，并有外国干预；逾50万人死亡，半数人口流离。', dict(wikidata='Q178810')),
    ('United Nations General Assembly resolution 67/19', '联合国大会第67/19号决议', 'evt.congress', 2012, 2012, [(PSE, 'party', '')],
     'The General Assembly accorded Palestine non-member observer state status (29 November 2012).', '联合国大会给予巴勒斯坦非会员观察员国地位（2012年11月29日）。', dict(wikidata='Q213030')),
    ('Fall of Mosul', '摩苏尔陷落', 'evt.battle', 2014, 2014, [(ISL, 'party', 'start')],
     'The Islamic State of Iraq and the Levant took Mosul from the Iraqi army (4–10 June 2014) and advanced to Tikrit; the caliphate was proclaimed on 29 June.', '伊拉克和黎凡特伊斯兰国自伊拉克军夺取摩苏尔（2014年6月4—10日）并进抵提克里特；6月29日宣布哈里发国。', dict(wikidata='Q18701760', place_id='place.mosul')),
    ('Yezidi genocide', '雅兹迪人种族灭绝', 'evt.mass_atrocity', 2014, 2014, [(ISL, 'party', '')],
     'The Islamic State killed thousands of Yazidi men in and around Sinjar and enslaved thousands of women and children (from August 2014).', '伊斯兰国于辛贾尔及其周边杀数千雅兹迪男子，奴役数千妇孺（2014年8月起）。', dict(wikidata='Q21190910')),
    ('Battle of Mosul (2016–2017)', '摩苏尔战役（2016—2017年）', 'evt.battle', 2016, 2017, [(ISL, 'affected', '')],
     'Iraqi and Kurdish forces with coalition air support retook Mosul (October 2016 – July 2017).', '伊拉克与库尔德部队在联军空中支援下收复摩苏尔（2016年10月—2017年7月）。', dict(wikidata='Q27429856', place_id='place.mosul')),
    ('Battle of Raqqa (2017)', '拉卡之战（2017年）', 'evt.battle', 2017, 2017, [(ISL, 'affected', '')],
     'The Syrian Democratic Forces took Raqqa, the Islamic State\'s capital (June – 17 October 2017).', '叙利亚民主军攻取伊斯兰国首都拉卡（2017年6月—10月17日）。', dict(wikidata='Q30140821', place_id='place.raqqa')),
    ('Battle of Baghuz Fawqani', '巴古斯村战役', 'evt.battle', 2019, 2019, [(ISL, 'affected', 'end')],
     'The Syrian Democratic Forces took the Islamic State\'s last enclave at Baghuz on the Euphrates (February – 23 March 2019).', '叙利亚民主军攻取伊斯兰国于幼发拉底河畔巴古兹之最后据点（2019年2月—3月23日）。', dict(wikidata='Q61843818')),
    ('17 October Revolution', '十月十七日革命', 'evt.revolt', 2019, 2020, [(LEB, 'party', 'phase')],
     'Nationwide protests against taxes, corruption and the sectarian elite (from 17 October 2019) brought down Hariri\'s government as the banking system collapsed.', '反对税收、腐败与教派精英之全国抗议（2019年10月17日起）推倒哈里里政府，银行体系同时崩溃。', dict(wikidata='Q71443275')),
    ('October 7 attacks', '十月七日袭击', 'evt.mass_atrocity', 2023, 2023, [(ISR, 'affected', 'phase'), (PSE, 'party', 'phase')],
     'Hamas-led fighters from Gaza killed about 1,200 people in southern Israel and took 251 hostages (7 October 2023).', '哈马斯领导之加沙武装于以色列南部杀约1,200人，劫持251名人质（2023年10月7日）。', dict(wikidata='Q122976243')),
    ('Gaza war', '加沙战争', 'evt.war', 2023, 2025, [(ISR, 'party', ''), (PSE, 'affected', '')],
     'Israel\'s war in the Gaza Strip after 7 October 2023 killed tens of thousands and destroyed most of the Strip, until the ceasefire of 10 October 2025.', '2023年10月7日后以色列于加沙地带之战争致数万人死亡，地带大部被毁，至2025年10月10日停火。', dict(wikidata='Q122962941')),
    ('2024 Lebanon war', '2024年黎巴嫩战争', 'evt.war', 2024, 2024, [(ISR, 'party', ''), (LEB, 'affected', '')],
     'Israel\'s offensive against Hezbollah, with the killing of Hassan Nasrallah and a ground invasion of the south (September – 27 November 2024 ceasefire).', '以色列对真主党之攻势，击毙哈桑·纳斯鲁拉并地面入侵南部（2024年9月—11月27日停火）。', dict(wikidata='Q130388076')),
    ('Fall of the Assad regime', '阿萨德政权垮台', 'evt.revolution', 2024, 2024, [(SYR, 'affected', 'end'), (SYN, 'party', 'start')],
     'A rebel offensive led by Hay\'at Tahrir al-Sham took Aleppo, Hama and Homs and entered Damascus as Bashar al-Assad fled (27 November – 8 December 2024).', '沙姆解放组织领导之叛军攻势取阿勒颇、哈马与霍姆斯，巴沙尔·阿萨德出逃之际进入大马士革（2024年11月27日—12月8日）。', dict(wikidata='Q131404510', place_id='place.damascus')),
    ('Twelve-Day War', '十二日战争', 'evt.war', 2025, 2025, [(ISR, 'party', ''), (IRN_R, 'party', '')],
     'Israel struck Iran\'s nuclear and military sites and Iran fired missiles at Israel (13–24 June 2025), with US strikes on 22 June.', '以色列打击伊朗核与军事设施，伊朗向以色列发射导弹（2025年6月13—24日），美国于6月22日空袭。', dict(wikidata='Q134900605'))]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    ev(en, zh, typ, s, e, links, nen, nzh, **kw)

# ------------------------------------------------------------------ 7. records
d.set_exclusion('X0619', end='2026', end_precision='exact', source='enwiki;' + AP26,
                reason='the government took Raqqa and Deir ez-Zor and agreed the integration of the SDF and its administration (18 and 30 January 2026, AP; S213)')

# ------------------------------------------------------------------ 8. administrations (W10)
ADM = [
    ('Mandate for Syria and the Lebanon', '叙利亚与黎巴嫩委任统治地', 'mandate', 1920, 1944, FR3, '', 'SYR;LBN', 'Q139708',
     'From the San Remo award and the French occupation of Damascus (1920), with the mandatory states of Syria and Greater Lebanon, until the transfer of powers of 1 January 1944 (D1 a); Vichy France held it until the Allied campaign of 1941, then Free France.',
     '自圣雷莫会议所授与法军占领大马士革（1920年）起，有叙利亚与大黎巴嫩诸委任统治国，至1944年1月1日权力移交（D1 a）止；1941年盟军战役前由维希法国掌握，此后为自由法国。'),
    ('Mandatory Palestine', '巴勒斯坦委任统治地', 'mandate', 1920, 1948, UK, ISR, 'ISR;PSE', 'Q193714',
     'British civil administration from 1920 under the League of Nations mandate (1922), until its end on 14 May 1948.', '1920年起之英国民政，依国际联盟委任统治（1922年），至1948年5月14日结束。'),
    ('Egyptian administration of the Gaza Strip', '埃及管治下之加沙地带', 'military_occupation', 1948, 1967, EGK + ';' + EGR + ';' + EGA, PSE, 'PSE', 'Q7075778',
     'The Gaza Strip held by Egypt after the war of 1948 (the All-Palestine Government nominally until 1959), occupied by Israel in 1956–1957, until the Six-Day War.',
     '1948年战争后埃及所据之加沙地带（全巴勒斯坦政府名义上存至1959年），1956—1957年为以色列所占，至六日战争止。'),
    ('Israeli military government of the West Bank and the Gaza Strip', '以色列对约旦河西岸与加沙地带之军事管制', 'military_occupation', 1967, 1994, ISR, PSE, 'PSE', 'Q575187',
     'From the Six-Day War (the Civil Administration from 1981) until the Palestinian Authority took over Gaza and Jericho (May 1994); Area C and much of Gaza stayed under Israeli control.',
     '自六日战争起（1981年起为民政局），至巴勒斯坦权力机构接管加沙与杰里科（1994年5月）止；C区与加沙大部仍受以色列控制。')]
for en, zh, typ, s, e, adm, nat, cc, q, nen, nzh in ADM:
    d.add_administration(name_en=en, name_zh=zh, type=typ, start=s, end=e, admin_polity_ids=adm, source=W, start_precision='exact', end_precision='exact',
                         present_day_codes=cc, certainty='probable', note_en=nen, note_zh=nzh, native_polity_id=nat, wikidata=q)

# ------------------------------------------------------------------ 9. relations
REL = [(ISL, IRQ2, 'split_from', 2014, '', 'The Islamic State took Mosul and much of northern and western Iraq (2014).', '伊斯兰国取摩苏尔与伊拉克北部、西部大片地区（2014年）。', 'probable'),
       (ISL, SYR, 'split_from', 2014, '', 'The Islamic State held Raqqa and the Euphrates valley in Syria (2014).', '伊斯兰国据叙利亚之拉卡与幼发拉底河谷（2014年）。', 'probable')]
for a, b, t, s, e, nen, nzh, cert in REL:
    d.add_relation(a, b, t, start=s, end=e, certainty=cert, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. flags (§7c strict)
FLG = [(LEB, 1944, '', 'Flag of Lebanon.svg', 'official', 'Flag of Lebanon', '黎巴嫩国旗',
        'Red, white and red with the green cedar, set in the constitution on 7 December 1943 (art. 5; enwiki "Flag of Lebanon").', '红白红三色饰绿色雪松，1943年12月7日载入宪法（第5条；英文维基“黎巴嫩国旗”）。'),
       (SYR, 1944, 1958, 'Flag of Syria (1932–1958, 1961–1963).svg', 'official', 'Flag of the Syrian Republic', '叙利亚共和国国旗',
        'Green, white and black with three red stars, defined by the constitution of 1930 and kept at independence (enwiki "Flag of Syria").', '绿白黑三色饰三颗红星，1930年宪法所定，独立后沿用（英文维基“叙利亚国旗”）。'),
       (SYR, 1961, 1963, 'Flag of Syria (1932–1958, 1961–1963).svg', 'official', 'Flag of the Syrian Republic', '叙利亚共和国国旗',
        'The independence flag restored on 28 September 1961 (enwiki "Flag of Syria").', '1961年9月28日恢复之独立国旗（英文维基“叙利亚国旗”）。'),
       (SYR, 1963, 1972, 'Flag of Syria (1963–1972).svg', 'official', 'Flag of Syria (1963)', '叙利亚国旗（1963年）',
        'Red, white and black with three green stars, adopted by the Revolutionary Command Council on 1 May 1963 (enwiki "Flag of Syria").', '红白黑三色饰三颗绿星，1963年5月1日革命指挥委员会通过（英文维基“叙利亚国旗”）。'),
       (SYR, 1972, 1980, 'Flag of Syria (1972–1980).svg', 'official', 'Flag of Syria (1972)', '叙利亚国旗（1972年）',
        'The flag of the Federation of Arab Republics with the hawk of Quraish, from 1 January 1972 (enwiki "Flag of Syria").', '阿拉伯共和国联邦旗，饰古莱什之鹰，1972年1月1日起（英文维基“叙利亚国旗”）。'),
       (SYR, 1980, 2024, 'Flag of Syria (1980–2024).svg', 'official', 'Flag of Syria (1980)', '叙利亚国旗（1980年）',
        'Red, white and black with two green stars, the flag of the United Arab Republic readopted in 1980 (enwiki "Flag of Syria").', '红白黑三色饰两颗绿星，1980年重新采用之阿拉伯联合共和国旗（英文维基“叙利亚国旗”）。'),
       (SYN, 2024, '', 'Flag of Syria.svg', 'official', 'Flag of Syria', '叙利亚国旗',
        'The independence flag of the revolution, used by the new authorities from December 2024 and fixed by the Constitutional Declaration (art. 6, March 2025; enwiki "Flag of Syria").', '革命所用之独立国旗，新当局自2024年12月使用，由《宪法宣言》确定（第6条，2025年3月；英文维基“叙利亚国旗”）。'),
       (ISR, 1948, '', 'Flag of Israel.svg', 'official', 'Flag of Israel', '以色列国旗',
        'White with two blue stripes and the Star of David, the Zionist flag adopted on 28 October 1948 (enwiki "Flag of Israel").', '白底两条蓝纹饰大卫之星，1948年10月28日采用之锡安主义旗（英文维基“以色列国旗”）。'),
       (PSE, 1994, '', 'Flag of Palestine.svg', 'official', 'Flag of Palestine', '巴勒斯坦国旗',
        'Black, white and green with a red triangle, the PLO flag of 1964 adopted for the State of Palestine (1988) and used by the Authority from 1994 (enwiki "Flag of Palestine").', '黑白绿三色饰红色三角，1964年巴解组织旗，1988年定为巴勒斯坦国旗，1994年起权力机构使用（英文维基“巴勒斯坦国旗”）。'),
       (ISL, 2014, 2019, 'Flag of the Islamic State of Iraq and the Levant.svg', 'attested', 'Black standard of the Islamic State', '伊斯兰国黑旗',
        'Black with the shahada and the seal of the Prophet, the group\'s flag since 2007 (enwiki "Islamic State").', '黑底饰清真言与先知之印，该组织2007年以来之旗（英文维基“伊斯兰国”）。')]
for pid, s, e, f, evd, en, zh, nen, nzh in FLG:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W, name_en=en, name_zh=zh, certainty='probable', start_precision='exact', end_precision=('exact' if e != '' else ''),
               note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10b. Cliopatria crosswalk (v0.21, checked 2026-11-18)
CW = [(LEB, 'Lebanon', 'same', 'Q822', 'Snapshots 1944–2024 (9.7–9.9 thousand km²; 6.6 in 1983–1986 and 8.2 in 2006–2013)', '快照1944—2024年（9,700至9,900平方公里；1983—1986年6,600，2006—2013年8,200）'),
      (SYR, 'Second Syrian Republic', 'part', 'Q3456489', 'Snapshots 1946–1957 (date_check: the data starts in 1944; Cliopatria has the mandate to 1945)', '快照1946—1957年（date_check：本数据始于1944年；Cliopatria以委任统治延至1945年）'),
      (SYR, 'Republic of Syria', 'part', 'Q858', 'Snapshot 1961–1962', '快照1961—1962年'),
      (SYR, 'Ba\'athist Syria', 'part', 'Q858', 'Snapshot 1963–1966 (no Syrian polygon for 1967–1972)', '快照1963—1966年（1967—1972年无叙利亚多边形）'),
      (SYR, 'Syria', 'part', 'Q858', 'Snapshots 1973–2023 (2014–2023: the government-held area, 118.7 thousand km²)', '快照1973—2023年（2014—2023年：政府控制区，11.87万平方公里）'),
      (SYN, 'Syria', 'part', 'Q858', 'The 2024 snapshot (a copy of the government-held area of 2014–2023)', '2024年快照（沿用2014—2023年政府控制区）'),
      (ISR, 'State of Israel', 'same', 'Q801', 'Snapshots 1948–2024 (they include Sinai 1956–1957 and 1967–1982 and the occupied territories, which the data leaves out, §7b)', '快照1948—2024年（含1956—1957与1967—1982年之西奈及被占领土，本数据不计入，§7b）'),
      (PSE, 'Gaza/Hamas', 'part', 'Q219060', 'Snapshots 2014–2024 of the Gaza Strip under Hamas (155 km² as drawn; a phase of the polity, S184 §5)', '快照2014—2024年，哈马斯治下之加沙地带（所绘155平方公里；本政体之阶段，S184 §5）')]
for pid, nm, rel, q, nen, nzh in CW:
    d.set_crosswalk(pid, nm, relation=rel, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #24 USSR 1946–1964, #26 Republic of Ghana 1993– (typical
#     current state), #6 Western Qin (typical small state), #15 Seventh–Eighth Dynasty of Egypt (collapse); for the region Türkiye, Pahlavi Iran and the Kingdom of Iraq (S212).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
SC = g('C', 'Ordinary for its region and time.', '本地区与时代之一般水平。')
CU = g('C', 'Ordinary output of press, schools and arts.', '报刊、学校与艺术之一般成就。')
RT = {}
RT[LEB] = [CC(g('B', 'Beirut the banking and trade hub of the Arab East.', '贝鲁特为阿拉伯东部之银行与贸易枢纽。'), g('C', 'A small army that stayed out of most wars.', '小型军队，多数战争未参与。'),
              g('B', 'Beirut\'s press, universities and publishing.', '贝鲁特之报刊、大学与出版。'), TC, g('B', 'Parliamentary government under the confessional pact.', '教派公约下之议会政府。'), g('B', 'Good schools and services in the towns.', '城镇学校与服务良好。')),
           CC(g('B', 'Banking boom and bank secrecy (1956).', '银行业繁荣与银行保密法（1956年）。'), g('C', 'Kept out of the wars of 1967 and 1973.', '未卷入1967与1973年战争。'),
              g('B', 'The Arab world\'s publishing and art centre.', '阿拉伯世界之出版与艺术中心。'), TC, g('B', 'Chehab\'s reformed administration and civil service.', '谢哈布改革之行政与文官制度。'), g('B', 'Literacy and health well above the region.', '识字率与卫生远高于本地区。')),
           CC(g('D', 'War economy; militias and destruction.', '战时经济；民兵与破坏。'), g('D', 'The army split; foreign armies held the country.', '军队分裂；外国军队据有国土。'), CU, TC,
              g('D', 'Rival governments and militia rule.', '对立政府与民兵统治。'), g('D', 'About 150,000 dead and mass displacement.', '约15万人死亡，大规模流离。')),
           CC(g('C', 'Reconstruction financed by public debt.', '以公债支撑之重建。'), g('D', 'Syrian garrison; Hezbollah held the south.', '叙利亚驻军；真主党据南部。'), CU, TC,
              g('C', 'Confessional government under Syrian tutelage.', '叙利亚监护下之教派政府。'), g('C', 'Services recovered unevenly.', '公共服务恢复不均。')),
           CC(g('C', 'Banking and remittances; growing debt.', '银行与侨汇；债务增长。'), g('D', 'Hezbollah, not the army, fought Israel (2006).', '与以色列作战者为真主党而非军队（2006年）。'), CU, TC,
              g('C', 'Long vacancies and deadlocked cabinets.', '长期空缺与内阁僵局。'), g('C', 'Strained by over a million refugees.', '逾百万难民之压力。')),
           CC(g('D', 'Banking collapse and sovereign default (2020).', '银行崩溃与主权违约（2020年）。'), g('D', 'Could not stop the Israeli invasion (2024).', '无力阻止以色列入侵（2024年）。'), CU, TC,
              g('D', 'Caretaker governments and a vacant presidency 2022–2025.', '看守政府与2022—2025年总统空缺。'), g('D', 'Most of the people fell into poverty.', '多数人口陷入贫困。'))]
RT[SYR] = [CC(g('C', 'Farming and trade; little industry.', '农业与贸易；工业甚少。'), g('C', 'Lost the war of 1948.', '1948年战争失利。'), CU, TC, g('C', 'Weak parliamentary governments under the notables.', '显贵主导之薄弱议会政府。'), SC),
           CC(g('C', 'Farming and trade; little industry.', '农业与贸易；工业甚少。'), g('C', 'An army busy with coups.', '忙于政变之军队。'), CU, TC, g('C', 'Rule by coup leaders and the army.', '政变首领与军队之统治。'), SC),
           CC(g('C', 'Cotton and grain expansion in the Jazira.', '杰济拉棉花与谷物扩张。'), g('C', 'Holds its borders with Soviet arms.', '以苏联武器守边。'), CU, TC, g('C', 'Unstable cabinets and army factions.', '不稳之内阁与军中派系。'), SC),
           CC(g('C', 'Farming; nationalisations partly reversed.', '农业；国有化部分撤回。'), g('C', 'An army that made and unmade cabinets.', '左右内阁之军队。'), CU, TC, g('D', 'Coups and counter-coups in two years.', '两年内政变迭起。'), SC),
           CC(g('C', 'Land reform and nationalisations.', '土地改革与国有化。'), g('D', 'Lost the Golan in six days (1967).', '六日内失戈兰（1967年）。'), CU, TC, g('C', 'Party and army factions; two coups.', '党与军中派系；两次政变。'), SC),
           CC(g('C', 'State-led economy with oil and Gulf aid.', '国家主导经济，赖石油与海湾援助。'), g('B', 'Regional power: dominated Lebanon for 29 years.', '区域强权：主导黎巴嫩29年。'), CU, TC,
              g('B', 'A centralised security state with a large bureaucracy.', '庞大官僚之集权安全国家。'), g('C', 'Free schooling and health, low incomes.', '免费教育与医疗，收入低。')),
           CC(g('C', 'Limited liberalisation; oil and farming.', '有限之自由化；石油与农业。'), g('C', 'Withdrew from Lebanon under pressure (2005).', '在压力下撤出黎巴嫩（2005年）。'), CU, TC,
              g('B', 'The security state under Bashar al-Assad.', '巴沙尔·阿萨德治下之安全国家。'), g('C', 'Literacy and health near the regional average.', '识字率与卫生接近地区平均。')),
           CC(g('D', 'War economy; output fell by over half.', '战时经济；产出下降逾半。'), g('D', 'Survived only with Russian and Iranian forces.', '仅赖俄罗斯与伊朗部队存续。'), CU, TC,
              g('D', 'Lost control of half the country.', '失去半数国土之控制。'), g('D', 'Over 500,000 dead and half the people displaced.', '逾50万人死亡，半数人口流离。'))]
RT[SYN] = [CC(g('D', 'Ruined economy; sanctions lifted only in 2025.', '残破之经济；制裁至2025年方解除。'), g('D', 'A new army; Israeli strikes and occupation in the south.', '新建军队；以色列于南部之空袭与占领。'), CU, TC,
              g('C', 'Provisional rule by decree; regional autonomies.', '以法令进行之临时统治；地方自治。'), g('D', 'Mass poverty and millions displaced.', '普遍贫困，数百万人流离。'))]
RT[ISR] = [CC(g('B', 'Rapid growth with immigration and aid.', '移民与援助下之快速增长。'), g('B', 'Won the wars of 1948 and 1956.', '赢得1948与1956年战争。'), g('B', 'Revived Hebrew; the Hebrew University and literature.', '复兴希伯来语；希伯来大学与文学。'),
              g('B', 'Agricultural science, the Weizmann Institute, the reactor at Dimona.', '农业科学、魏茨曼研究所与迪莫纳反应堆。'), g('A', 'Professional bureaucracy and rule-bound government changes.', '专业官僚与有章可循之政权更替。'), g('B', 'Austerity and transit camps, but universal schooling.', '紧缩与过渡营，惟普及教育。')),
           CC(g('B', 'Growth until the crisis after 1973.', '1973年后危机前之增长。'), g('B', 'Defeated three Arab armies (1967, 1973).', '击败三国阿拉伯军队（1967、1973年）。'), g('B', 'A lively literature and press.', '活跃之文学与报刊。'),
              g('B', 'Its own arms and aircraft industry.', '自有军火与航空工业。'), g('A', 'Stable parliamentary government.', '稳定之议会政府。'), g('A', 'Universal health insurance and schooling.', '全民医保与教育。')),
           CC(g('B', 'Hyperinflation tamed by the plan of 1985.', '1985年计划遏制恶性通胀。'), g('B', 'Regional hegemony; invaded Lebanon (1982).', '区域霸权；入侵黎巴嫩（1982年）。'), g('B', 'Literature, film and music of note.', '可观之文学、电影与音乐。'),
              g('B', 'Satellites (1988) and arms exports.', '卫星（1988年）与军火出口。'), g('A', 'Stable parliamentary government.', '稳定之议会政府。'), g('A', 'High life expectancy and literacy.', '高预期寿命与识字率。')),
           CC(g('A', 'A leading high-technology economy.', '领先之高科技经济体。'), g('B', 'Dominant against Palestinian and Lebanese foes.', '对巴勒斯坦与黎巴嫩对手占优。'), g('B', 'Literature, film and music of note.', '可观之文学、电影与音乐。'),
              g('A', 'At the frontier in software, chips and missile defence.', '软件、芯片与导弹防御处前沿。'), g('A', 'Stable parliamentary government.', '稳定之议会政府。'), g('A', 'Very high HDI.', '人类发展指数极高。')),
           CC(g('A', 'A leading high-technology economy.', '领先之高科技经济体。'), g('B', 'Regional military supremacy.', '区域军事优势。'), g('B', 'Literature, film and television exported abroad.', '文学、电影与电视剧外销。'),
              g('A', 'At the frontier in cyber, drones and missile defence.', '网络、无人机与导弹防御处前沿。'), g('A', 'Professional institutions despite five elections in 2019–2022.', '虽有2019—2022年五次选举，机构仍专业。'), g('A', 'Very high HDI.', '人类发展指数极高。')),
           CC(g('A', 'A leading high-technology economy despite the war.', '战时仍为领先之高科技经济体。'), g('B', 'Wars in Gaza and Lebanon and strikes on Iran.', '加沙与黎巴嫩之战及打击伊朗。'), g('B', 'Literature, film and television exported abroad.', '文学、电影与电视剧外销。'),
              g('A', 'At the frontier in missile defence and drones.', '导弹防御与无人机处前沿。'), g('A', 'Professional institutions and regular elections.', '专业机构与定期选举。'), g('A', 'Very high HDI.', '人类发展指数极高。'))]
RT[PSE] = [CC(g('D', 'Dependent on Israel and on aid; closures.', '依赖以色列与援助；封锁。'), g('D', 'Police forces only; Israel reoccupied the cities (2002).', '仅有警察部队；以色列重占诸城（2002年）。'),
              g('B', 'Palestinian poetry and literature (Darwish) widely read.', '巴勒斯坦诗歌与文学（达尔维什）广为传诵。'), TC, g('C', 'Arafat\'s personal rule over a new bureaucracy.', '阿拉法特对新官僚之个人统治。'), g('C', 'Schools and clinics with UN help.', '在联合国协助下之学校与诊所。')),
           CC(g('D', 'Aid dependence; Gaza under blockade.', '依赖援助；加沙遭封锁。'), g('D', 'No army; Gaza ruled by a rival armed movement.', '无军队；加沙由对立武装运动统治。'), g('C', 'Literature and art of the diaspora and at home.', '海外与本土之文学艺术。'), TC,
              g('C', 'A divided Authority without elections.', '分裂且无选举之权力机构。'), g('C', 'Literacy high; services strained.', '识字率高；公共服务吃紧。')),
           CC(g('D', 'Gaza\'s economy destroyed; West Bank in recession.', '加沙经济被毁；约旦河西岸衰退。'), g('D', 'No army; Gaza laid waste.', '无军队；加沙沦为废墟。'), CU, TC,
              g('D', 'Gaza without effective government.', '加沙无有效政府。'), g('D', 'Famine and mass death in Gaza.', '加沙饥荒与大规模死亡。'))]
RT[ISL] = [CC(g('D', 'Oil smuggling, taxes and plunder in a war economy.', '战时经济中之石油走私、税收与掠夺。'), g('C', 'Won in 2014, then lost to a coalition.', '2014年获胜，后败于联军。'),
              g('D', 'Destroyed heritage sites; propaganda only.', '毁坏古迹；唯有宣传。'), TC, g('C', 'Provinces and diwans run by a militant movement.', '武装运动经营之诸省与诸部。'), g('D', 'Genocide, enslavement and siege.', '种族灭绝、奴役与围困。'))]
RSRC = {LEB: LSRC, SYR: SSRC, SYN: NSRC, ISR: ISRC, PSE: PSRC, ISL: ISSRC}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
for pid in GRADED:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
for pid in GRADED:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
