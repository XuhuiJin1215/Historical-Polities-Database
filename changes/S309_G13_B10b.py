"""S309 — S3-G13-B10b: the modern states of the interior Sahel — the Republic of Mali (P01175), Burkina Faso (P01167, the Republic of
Upper Volta to 1984) and the Republic of Niger (P01176); administrations (W10) of French Sudan, French Upper Volta (1919–1932, 1947–1960)
and the Colony of Niger; the Azawad and insurgent records re-read (X1267, X1268) and the Alliance of Sahel States tested. Second part of
B10 as split by Xuhui (S308, 2026-11-25). Standards v1.60.
Every ruler row checked against English Wikipedia ("List of heads of state of Mali", "List of heads of state of Burkina Faso", "List of heads
of state of Niger", "List of prime ministers of Mali", "List of prime ministers of Niger"; read in the built-in browser through the API,
2026-11-25) and against WorldStatesmen ("Mali", "Burkina Faso", "Niger"; built-in browser). Office changes after June 2026 checked by web
search (no change of head of state or prime minister in the three states; Mali: Goïta defence minister from May 2026, the FLA and JNIM
offensive of April 2026 and the FLA's withdrawal from Kidal in October 2026; Burkina Faso: parties dissolved 29 January 2026).
Spans, re-phasing, rulers, dated attributes, per-phase measures, events, names, records, administrations (W10), crosswalk (Cliopatria
v0.21, cloned 2026-11-25), flags (§7c) and ratings (rubric v2.1).
PROPOSED 2026-11-25 (S309). Report notes/sessions/2026-11-25-S309-G13-B10b.md. Template: changes/S308_G13_B10a.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Semi-presidential subtypes (A.3): 'a' by the constitution's test, as Ukraine and Cabo Verde: Mali (1992–2012, 2013–2020) and Niger (the
     Third, Fifth and Seventh Republics) premier-presidential (the president cannot dismiss the prime minister; president + prime ministers),
     Burkina Faso (1978–1980, 1991–2014, 2015–2022) president-parliamentary (the president may end the prime minister's functions; president
     only) | 'b' Mali president-parliamentary by practice (a presidential majority throughout, as France under v1.45): its 15 prime
     ministers of 1992–2020 not entered.
  D2 The Alliance of Sahel States (Liptako-Gourma Charter 16 September 2023, confederation treaty 6 July 2024): 'a' recorded non_polity
     (I5 v1.12, as the Senegambia Confederation X1359: rotating presidency, a joint force, passports and planned bodies, but each member
     keeps its UN seat, its own foreign relations and its government) | 'b' added as a confederation from 2024 with the three members
     `member_of`.
  D3 Upper Volta 1966–1978: 'a' one military phase (Lamizana's army rule; the Second Republic of 1970–1974 was a diarchy with the general as
     president under a transitional clause, ended by the army in February 1974) | 'b' three phases: military 1966–1970, the Second Republic
     1970–1974 (semi-presidential, Gérard Kango Ouédraogo as prime minister added), military 1974–1978.
Run from the repo root:  python changes/S309_G13_B10b.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S309')
DATE = '2026-11-25'
W, CLIO = 'enwiki', 'cliopatria'
MLI, BFA, NER = 'P01175', 'P01167', 'P01176'
ALL = [MLI, BFA, NER]
FRA5 = 'P01157'
FR = {'P00949': (1814, 1830), 'P00972': (1830, 1848), 'P01001': (1848, 1852), 'P01008': (1852, 1870), 'P01033': (1870, 1940),
      'P02099': (1940, 1942), 'P01115': (1940, 1958), 'P01157': (1958, 2026)}
TAG = ('S3-G13-B10b (S309): ', 'S3-G13-B10b（S309）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'

# ------------------------------------------------------------------ sources (2026-11-25)
S = dict(
    ML=('enwiki_mali_g13b10b', 'English Wikipedia, "List of heads of state of Mali", "List of prime ministers of Mali", "Mali", "Demographics of '
        'Mali", "French Sudan", "Mali War", the coups of 1968, 1991, 2012, 2020 and 2021, "2023 Malian constitutional referendum", "Flag of Mali" '
        '(read through the API in the built-in browser, S309)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Mali',
        'Modibo Keïta 20 June 1960–19 November 1968; Moussa Traoré to 26 March 1991; Amadou Toumani Touré (acting) to 8 June 1992; Konaré to 8 June '
        '2002; Touré to 22 March 2012; Sanogo 21 days; Dioncounda Traoré (acting) to 4 September 2013; Ibrahim Boubacar Keïta to 18 August 2020; '
        'Goïta (acting) to 25 September 2020; Bah Ndaw to 24 May 2021; Goïta (transition) to 8 July 2025, president from 8 July 2025. Prime '
        'ministers: Dembelé 6 June 1986–6 June 1988; Younoussi Touré 9 June 1992 … Boubou Cissé to 18 August 2020. UN population estimates '
        '5.35 million (1960) … 23.42 (2023).'),
    WML=('worldstatesmen_mali_g13b10b', 'WorldStatesmen, "Mali" (B. Cahoon; Mali.htm, read in the built-in browser, S309)',
         'https://www.worldstatesmen.org/Mali.htm',
         'Independent list: Keïta president of the government 22 September 1960–19 November 1968 (provisional to 20 January 1961); Traoré president '
         'of the Military Committee of National Liberation to 30 June 1979, president to 26 March 1991; Touré president of the Transitional Committee '
         'for the Salvation of the People 31 March 1991–8 June 1992; the same later presidents; Goïta president of the National Committee for the '
         'Salvation of the People 19 August–25 September 2020, president of the transition from 24 May 2021. Prime ministers as enwiki within days. '
         'US-RDA the sole party 1965–1968; UDPM the only legal party 1979–1990; parties suspended 10 April 2024 and banned 13 May 2025. Upper '
         'Senegal 6 September 1880, French Sudan 18 August 1890, Upper Senegal and Niger 1904, French Sudan 4 December 1920, autonomy 24 November '
         '1958. Flags 4 April 1959–1 March 1961, adopted 1 March 1961. Constitution of 22 July 2023; FLA forces occupied Kidal 26 April 2026.'),
    BF=('enwiki_burkina_faso_g13b10b', 'English Wikipedia, "List of heads of state of Burkina Faso", "Burkina Faso", "Republic of Upper Volta", '
        '"Demographics of Burkina Faso", "French Upper Volta", the coups of 1966, 1980, 1982, 1983, 1987, 2015 and 2022, "2014 Burkina Faso '
        'uprising", "Agacher Strip War", "Flag of Burkina Faso" (read through the API in the built-in browser, S309)',
        'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Burkina_Faso',
        'Yaméogo 5 August 1960–3 January 1966; Lamizana to 25 November 1980; Zerbo to 7 November 1982; Jean-Baptiste Ouédraogo 8 November 1982–4 '
        'August 1983; Sankara to 15 October 1987 (Burkina Faso from 4 August 1984); Compaoré to 31 October 2014; Zida 17 days; Kafando 18 November '
        '2014–17 September 2015 and 23 September–29 December 2015 (Diendéré 6 days); Kaboré to 24 January 2022; Damiba to 30 September 2022; '
        'Ibrahim Traoré. UN population estimates 4.78 million (1960) … 23.03 (2023).'),
    WBF=('worldstatesmen_burkina_faso_g13b10b', 'WorldStatesmen, "Burkina Faso" (B. Cahoon; Burkina_Faso.html, read in the built-in browser, S309)',
         'https://www.worldstatesmen.org/Burkina_Faso.html',
         'Independent list: Yaméogo president 11 December 1959–4 January 1966; Lamizana 4 January 1966–25 November 1980 (prime minister himself 8 '
         'February 1974–7 July 1978; Gérard Kango Ouédraogo prime minister 13 February 1971–8 February 1974; Conombo 7 July 1978–25 November 1980); '
         'Zerbo president of the Military Committee of Recovery for National Progress; Ouédraogo president of the Council of Popular Salvation; '
         'Sankara president of the National Council of the Revolution; Compaoré president of the Popular Front to 24 December 1991, then president; '
         'Damiba and Traoré presidents of the Patriotic Movement for Safeguard and Restoration (Traoré transitional president from 21 October 2022). '
         'UDV-RDA the only legal party 1960–1966; parties dissolved 29 January 2026. Colony 1 March 1919, partitioned 1 January 1933–27 September '
         '1947, autonomy 11 December 1958. Flags 9 December 1959–4 August 1984, adopted 4 August 1984.'),
    NE=('enwiki_niger_g13b10b', 'English Wikipedia, "List of heads of state of Niger", "List of prime ministers of Niger", "Niger", "Demographics '
        'of Niger", "Colony of Niger", the coups of 1974, 1996, 1999, 2010 and 2023, "2009 Nigerien constitutional referendum", "Tuareg rebellion '
        '(1990–1995)", "Flag of Niger" (read through the API in the built-in browser, S309)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Niger',
        'Diori 10 November 1960–15 April 1974; Kountché to 10 November 1987; Saibou to 16 April 1993; Ousmane to 27 January 1996; Baré to 9 April '
        '1999; Wanké to 22 December 1999; Tandja to 18 February 2010; Djibo to 7 April 2011; Issoufou to 2 April 2021; Bazoum to 26 July 2023; '
        'Tiani from 28 July 2023. Prime ministers Oumarou, Algabid, Oumarou, Mahamidou, Cheiffou 27 October 1991–17 April 1993, Issoufou, '
        'Abdoulaye, Cissé, Hama Amadou, Adji, Cissé, Mayaki to 1 January 2000, Hama Amadou to 7 June 2007, Seyni Oumarou to 23 September 2009, '
        'Gamatié, Danda, Rafini to 2 April 2021, Ouhoumoudou Mahamadou to 26 July 2023, Zeine. UN estimates 3.50 million (1960) … 26.16 (2023).'),
    WNE=('worldstatesmen_niger_g13b10b', 'WorldStatesmen, "Niger" (B. Cahoon; Niger.htm, read in the built-in browser, S309)',
         'https://www.worldstatesmen.org/Niger.htm',
         'Independent list: Diori president 3 August 1960–15 April 1974; Kountché and Saibou presidents of the Supreme Military Council; Saibou '
         'president of the Superior Council of National Orientation 17 May 1989, president 18 December 1989–16 April 1993; Baré president of the '
         'National Salvation Council 27 January–7 August 1996, president to 9 April 1999; Wanké president of the National Reconciliation Council; '
         'Djibo president of the Supreme Council for the Restoration of Democracy; Tiani president of the National Council for the Safeguarding of '
         'the Fatherland 28 July 2023–26 March 2025, president from 26 March 2025. PPN-RDA the de facto state party 1960–1974; MNSD the only legal '
         'party 1989–1990. Zinder military territory 23 July 1900, colony 26 December 1922, autonomy 18 December 1958. Flag adopted 23 November 1959.'),
    NW=('news_sahel_2026_g13b10b', 'Web search, November 2026: AFP, Al Jazeera, allAfrica, BBC and Rio Times on Mali (the FLA and JNIM offensive '
        'of 25–26 April 2026, Kidal held by the FLA until October 2026, Goïta defence minister from May 2026); AIP and CIA World Leaders on Burkina '
        'Faso; APA and allAfrica on Niger (Zeine prime minister, the Charter of Refoundation of 26 March 2025)', 'https://www.aljazeera.com/',
        'Goïta, president of the transition, given a renewable five-year mandate by the revised charter of 8 July 2025, in office in November 2026; '
        'Abdoulaye Maïga prime minister from 21 November 2024. Ibrahim Traoré in office; Rimtalba Jean Emmanuel Ouédraogo prime minister. Tiani '
        'president under the Charter of Refoundation (26 March 2025: Hausa the national language, French and English working languages); Zeine prime '
        'minister. Burkina Faso\'s constitutional revision of 30 December 2023 made the national languages official and French a working language.'),
    AD=('enwiki_sahel_admin_g13b10b', 'English Wikipedia, "French Sudan", "French Upper Volta", "Colony of Niger", "Upper Senegal and Niger", '
        '"Alliance of Sahel States" (read through the API in the built-in browser, S309); WorldStatesmen chronologies of the three countries',
        'https://en.wikipedia.org/wiki/French_Sudan',
        'French Sudan from about 1880 (Upper Senegal) to 1960; Upper Volta a colony 1919, dissolved 5 September 1932, revived 4 September 1947; the '
        'Colony of Niger in various forms 1900–1960, a colony 1922. The Alliance of Sahel States a mutual-defence pact (2023) and a confederation '
        'treaty (July 2024) with a rotating presidency; the three left ECOWAS on 29 January 2025.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC = {MLI: ';'.join((W, ML, WML)), BFA: ';'.join((W, BF, WBF)), NER: ';'.join((W, NE, WNE))}
SRCN = {p: SRC[p] + ';' + NW for p in ALL}
SRCX = ';'.join((W, AD))

# ------------------------------------------------------------------ vocabulary: junta and transition titles
for tid, en, zh, nen, nzh, src in [
        ('title.chairman_of_the_cmln', 'Chairman of the Military Committee of National Liberation', '全国解放军事委员会主席',
         'Head of state of Mali under the junta of 1968–1979 (CMLN)', '1968—1979年军政府下之马里国家元首（CMLN）', ML),
        ('title.chairman_of_the_ctsp', 'Chairman of the Transitional Committee for the Salvation of the People', '人民救国过渡委员会主席',
         'Head of state of Mali in the transition of 1991–1992 (CTSP)', '1991—1992年过渡期之马里国家元首（CTSP）', ML),
        ('title.chairman_of_the_cnsp_mali', 'Chairman of the National Committee for the Salvation of the People', '全国人民救国委员会主席',
         'Head of the Malian junta of August–September 2020 (CNSP)', '2020年8—9月马里军政府首脑（CNSP）', ML),
        ('title.vice_president_of_the_transition', 'Vice-President of the Transition', '过渡期副总统',
         'Office held by the Malian junta leader beside the civilian transitional president (2020–2021)', '马里军政府首领于文职过渡总统旁所任之职（2020—2021年）', ML),
        ('title.chairman_of_the_cmrpn', 'Chairman of the Military Committee of Recovery for National Progress', '争取民族进步复兴军事委员会主席',
         'Head of state of Upper Volta under the junta of 1980–1982 (CMRPN)', '1980—1982年军政府下之上沃尔特国家元首（CMRPN）', BF),
        ('title.chairman_of_the_csp_upper_volta', 'Chairman of the Council of Popular Salvation', '人民救国委员会主席',
         'Head of state of Upper Volta under the junta of 1982–1983 (CSP)', '1982—1983年军政府下之上沃尔特国家元首（CSP）', BF),
        ('title.chairman_of_the_cnr_burkina', 'Chairman of the National Council of the Revolution', '全国革命委员会主席',
         'Head of state of Upper Volta and Burkina Faso under Sankara\'s revolution (1983–1987; President of Faso from 1984)', '桑卡拉革命时期上沃尔特与布基纳法索之国家元首（1983—1987年；1984年起称法索总统）', BF),
        ('title.chairman_of_the_popular_front', 'Chairman of the Popular Front', '人民阵线主席',
         'Head of state of Burkina Faso under Compaoré\'s Popular Front (1987–1991)', '孔波雷人民阵线时期之布基纳法索国家元首（1987—1991年）', BF),
        ('title.chairman_of_the_mpsr', 'Chairman of the Patriotic Movement for Safeguard and Restoration', '保卫与恢复爱国运动主席',
         'Head of the Burkinabé junta from January 2022 (MPSR)', '2022年1月起布基纳法索军政府首脑（MPSR）', BF),
        ('title.chairman_of_the_supreme_military_council_niger', 'Chairman of the Supreme Military Council', '最高军事委员会主席',
         'Head of state of Niger under the junta of 1974–1989', '1974—1989年军政府下之尼日尔国家元首', NE),
        ('title.chairman_of_the_csn_niger', 'Chairman of the National Salvation Council', '全国救国委员会主席',
         'Head of the Nigerien junta of January–August 1996', '1996年1—8月尼日尔军政府首脑', NE),
        ('title.chairman_of_the_crn_niger', 'Chairman of the National Reconciliation Council', '全国和解委员会主席',
         'Head of the Nigerien junta of April–December 1999', '1999年4—12月尼日尔军政府首脑', NE),
        ('title.chairman_of_the_csrd', 'Chairman of the Supreme Council for the Restoration of Democracy', '恢复民主最高委员会主席',
         'Head of the Nigerien junta of 2010–2011', '2010—2011年尼日尔军政府首脑', NE),
        ('title.chairman_of_the_cnsp_niger', 'Chairman of the National Council for the Safeguard of the Homeland', '保卫祖国全国委员会主席',
         'Head of the Nigerien junta of July 2023–March 2025', '2023年7月—2025年3月尼日尔军政府首脑', NE)]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='n', source=src)


def P(s, e, en, zh, nen, nzh, short=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10 and short:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    assert n >= 10 or short, (en, s, e)
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
MAND2 = ('mandatory boundaries (Ph2 a) at both ends: changes of government type', '两端均为强制分界（Ph2 a）：政体变更')
MANDS = ('a mandatory boundary (Ph2 a) at its start: a change of government type', '始于强制分界（Ph2 a）：政体变更')
MANDE = ('a mandatory boundary (Ph2 a) at its end: a change of government type', '止于强制分界（Ph2 a）：政体变更')
MANDC = ('a mandatory boundary (Ph2 a) at its start: a change of government type; the current period', '始于强制分界（Ph2 a）：政体变更；当前时期')

# ------------------------------------------------------------------ 1. fields and spans (legacy polities; spans confirmed)
EXP = {MLI: [('1960', '')], BFA: [('1960', '')], NER: [('1960', '')]}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == se, (p_, d.spans(p_))
SPAN = {
    MLI: ('Mali', 'Q912',
          'The Republic of Mali. The Sudanese Republic, autonomous in the French Community from 24 November 1958, formed the Mali Federation with '
          'Senegal (4 April 1959; independent 20 June 1960, X1358); after Senegal\'s withdrawal (20 August 1960) it proclaimed itself the Republic '
          'of Mali on 22 September 1960. Modibo Keïta\'s US-RDA ruled alone (the sole party in law from 1965) until the coup of 1968; Moussa '
          'Traoré\'s military committee (1968–1979) and UDPM party-state (1979–1991) ended in the revolution of March 1991; the Third Republic '
          '(1992) was broken by the coup of 2012, the loss of the north (Azawad, X1267) and its recovery (2013), and ended by the coups of 2020 and '
          '2021. Goïta\'s military transition (president from 2025, parties banned) is the current phase. Evidence tier A (I4 v1.24).',
          '马里共和国。1958年11月24日起于法兰西共同体内自治之苏丹共和国与塞内加尔组成马里联邦（1959年4月4日；1960年6月20日独立，X1358）；塞内加尔退出（1960年8月20日）后，'
          '于1960年9月22日宣布为马里共和国。莫迪博·凯塔之苏丹联盟—非洲民主联盟独掌政权（1965年起依法为唯一政党），至1968年政变；穆萨·特拉奥雷之军事委员会（1968—1979年）与'
          '马里人民民主联盟党国（1979—1991年）终于1991年3月革命；第三共和国（1992年）为2012年政变、北部丧失（阿扎瓦德，X1267）与收复（2013年）所打断，终于2020与2021年政变。'
          '戈伊塔之军人过渡（2025年起任总统，政党遭禁）为当前阶段。证据等级A（I4 v1.24）。'),
    BFA: ('Burkina Faso', 'Q965',
          'Independence from France as the Republic of Upper Volta (5 August 1960; autonomous in the French Community from 11 December 1958). '
          'Yaméogo\'s UDV-RDA was the only legal party until the coup of January 1966; Lamizana\'s army rule (the Second Republic of 1970–1974 '
          'inside it, S309 D3 a), the Third Republic (1978–1980), the juntas of 1980 and 1982, Sankara\'s revolution (1983–1987; renamed Burkina '
          'Faso on 4 August 1984 by the same regime, v1.7, not a communist party-state) and Compaoré\'s Popular Front (1987–1991) are phases, '
          'followed by the Fourth Republic (1991–2014), the transition after the uprising of 2014, Kaboré\'s presidency (2015–2022) and the '
          'juntas of 2022 (v1.9). Evidence tier A (I4 v1.24).',
          '以上沃尔特共和国之名脱离法国独立（1960年8月5日；1958年12月11日起于法兰西共同体内自治）。亚梅奥果之沃尔特民主联盟—非洲民主联盟为唯一合法政党，至1966年1月政变；'
          '拉米扎纳之军人统治（其间含1970—1974年第二共和国，S309 D3 a）、第三共和国（1978—1980年）、1980与1982年军政府、桑卡拉之革命（1983—1987年；1984年8月4日由同一政权'
          '改名布基纳法索，v1.7，非共产党党国）与孔波雷之人民阵线（1987—1991年）为阶段，继以第四共和国（1991—2014年）、2014年起义后之过渡、卡博雷总统任期（2015—2022年）'
          '与2022年军政府（v1.9）。证据等级A（I4 v1.24）。'),
    NER: ('Niger', 'Q1032',
          'Independence from France (3 August 1960; autonomous in the French Community from 18 December 1958). Diori\'s PPN-RDA ruled alone until '
          'the coup of 1974; Kountché\'s Supreme Military Council (1974–1989), Saibou\'s MNSD state of the Second Republic (1989), the National '
          'Conference and its transition (1991–1993) and the numbered republics with the coups of 1996, 1999, 2010 and 2023 are phases (v1.9). '
          'Tiani has ruled as president under the Charter of Refoundation since 26 March 2025. Evidence tier A (I4 v1.24).',
          '脱离法国独立（1960年8月3日；1958年12月18日起于法兰西共同体内自治）。迪奥里之尼日尔进步党—非洲民主联盟独掌政权，至1974年政变；孔切之最高军事委员会（1974—1989年）、'
          '赛义布之第二共和国全国发展社会运动国家（1989年）、全国会议及其过渡（1991—1993年）与历次编号共和国及1996、1999、2010、2023年政变为阶段（v1.9）。2025年3月26日起'
          '奇亚尼依《重建宪章》任总统。证据等级A（I4 v1.24）。')}
for p_, (wk, q, nen, nzh) in SPAN.items():
    d.set_polity(p_, source=SRC[p_], enwiki=wk, wikidata=q)
    d.set_span(p_, 1, start_precision='', end_precision='', certainty=C, source=SRC[p_], note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[MLI] = d.rephase(MLI, [
    P(1960, 1968, 'Modibo Keïta and the US-RDA', '莫迪博·凯塔与苏丹联盟',
      'From the proclamation of the republic (September 1960): Keïta\'s socialist party-state, the break with Senegal, the Mali franc (1962), the Union '
      'of African States with Ghana and Guinea, the Tuareg revolt of 1963–1964 and the cultural revolution of 1967, until the coup of November 1968.',
      '自宣布共和国（1960年9月）起：凯塔之社会主义党国，与塞内加尔决裂，马里法郎（1962年），与加纳、几内亚之非洲国家联盟，1963—1964年图阿雷格起事与1967年文化革命，'
      '至1968年11月政变止。', short=MANDE),
    P(1968, 1979, 'The Military Committee of National Liberation', '全国解放军事委员会',
      'From the coup of 19 November 1968: Moussa Traoré\'s military committee, the Sahel drought and famine (1968–1974), the constitution of 1974, '
      'until the UDPM party-state took over (June 1979).',
      '自1968年11月19日政变起：穆萨·特拉奥雷之军事委员会，萨赫勒旱灾与饥荒（1968—1974年），1974年宪法，至马里人民民主联盟党国接掌（1979年6月）止。'),
    P(1979, 1991, 'Traoré and the UDPM', '特拉奥雷与马里人民民主联盟',
      'From the UDPM\'s state (1979): Traoré\'s presidency under the single party, the Agacher Strip War with Burkina Faso (1985), the return to the CFA '
      'franc (1984) and the Tuareg rebellion of 1990, until the revolution and coup of March 1991.',
      '自马里人民民主联盟国家（1979年）起：一党制下之特拉奥雷总统任期，与布基纳法索之阿加切尔地带战争（1985年），重返非洲法郎（1984年）与1990年图阿雷格叛乱，至1991年3月革命与政变止。'),
    P(1991, 1992, 'The CTSP transition', '人民救国过渡委员会过渡期',
      'From the coup of 26 March 1991: Amadou Toumani Touré\'s Transitional Committee, the National Conference, the constitution of January 1992 and '
      'the elections, until Konaré\'s inauguration (June 1992).',
      '自1991年3月26日政变起：阿马杜·图马尼·图雷之过渡委员会，全国会议，1992年1月宪法与选举，至科纳雷就职（1992年6月）止。', short=MAND2),
    P(1992, 2012, 'The Third Republic', '第三共和国',
      'From Konaré\'s inauguration (June 1992): a multiparty semi-presidential republic, the National Pact with the Tuareg (1992), decentralisation, '
      'Touré\'s presidency from 2002 and the rebellion of 2007–2009, until the coup of March 2012.',
      '自科纳雷就职（1992年6月）起：多党半总统共和制，与图阿雷格之国民协定（1992年），地方分权，2002年起图雷之总统任期与2007—2009年叛乱，至2012年3月政变止。'),
    P(2012, 2013, 'The coup and the loss of the north', '政变与北部丧失',
      'From the coup of 22 March 2012: the MNLA\'s and the Islamists\' seizure of the north (Azawad, X1267), Dioncounda Traoré\'s interim, Operation '
      'Serval (January 2013), until Ibrahim Boubacar Keïta\'s inauguration (September 2013).',
      '自2012年3月22日政变起：阿扎瓦德民族解放运动与伊斯兰武装夺取北部（阿扎瓦德，X1267），迪翁孔达·特拉奥雷之临时任期，薮猫行动（2013年1月），至易卜拉欣·布巴卡尔·凯塔就职（2013年9月）止。', short=MAND2),
    P(2013, 2020, 'Ibrahim Boubacar Keïta', '易卜拉欣·布巴卡尔·凯塔',
      'From Keïta\'s inauguration (September 2013): MINUSMA and Barkhane, the Algiers Accord (2015), the spread of jihadist war to the centre, until '
      'the coup of August 2020.',
      '自凯塔就职（2013年9月）起：联合国马里稳定团与新月形沙丘行动，阿尔及尔协议（2015年），圣战战争蔓延至中部，至2020年8月政变止。', short=MAND2),
    P(2020, '', 'The military transition', '军人过渡期',
      'From the coup of 18 August 2020: the CNSP, Bah Ndaw\'s transition, Goïta\'s second coup (May 2021), the expulsion of French forces and MINUSMA, '
      'Russian forces, the constitution of 2023, the Alliance of Sahel States and the exit from ECOWAS (2025), Goïta\'s five-year mandate (July '
      '2025) and the offensive of April 2026.',
      '自2020年8月18日政变起：全国人民救国委员会，巴·恩达乌之过渡，戈伊塔第二次政变（2021年5月），驱逐法军与联合国马里稳定团，俄罗斯部队，2023年宪法，萨赫勒国家联盟与退出西共体'
      '（2025年），戈伊塔之五年任期（2025年7月）与2026年4月攻势。', short=MANDC)],
    source=SRC[MLI], reason='re-phased (§1a)')
PHS[BFA] = d.rephase(BFA, [
    P(1960, 1966, 'Yaméogo and the UDV-RDA', '亚梅奥果与沃尔特民主联盟',
      'From independence (August 1960): Yaméogo\'s presidency and the UDV-RDA as the only legal party, until the general strike and the army\'s '
      'takeover of 3 January 1966.',
      '自独立（1960年8月）起：亚梅奥果任总统，沃尔特民主联盟—非洲民主联盟为唯一合法政党，至1966年1月3日总罢工与军队接管止。', short=MANDE),
    P(1966, 1978, 'Lamizana\'s army rule', '拉米扎纳之军人统治',
      'From the takeover of January 1966: Lamizana\'s military government, the Second Republic\'s diarchy with Gérard Kango Ouédraogo\'s government '
      '(1970–1974), the army\'s return to direct rule (February 1974), the Sahel drought and the first Agacher clashes (1974), until the elections '
      'of 1978.',
      '自1966年1月接管起：拉米扎纳之军政府，第二共和国时期与热拉尔·康戈·韦德拉奥果政府之二元共治（1970—1974年），军队于1974年2月重新直接执政，萨赫勒旱灾与首次阿加切尔冲突'
      '（1974年），至1978年选举止。'),
    P(1978, 1980, 'The Third Republic', '第三共和国',
      'From the constitution of 1977 and Lamizana\'s election (May 1978): a multiparty republic with Conombo\'s government, strikes and economic '
      'crisis, until the coup of November 1980.',
      '自1977年宪法与拉米扎纳当选（1978年5月）起：多党共和制，科农博政府，罢工与经济危机，至1980年11月政变止。', short=MAND2),
    P(1980, 1983, 'The juntas of Zerbo and Ouédraogo', '泽博与韦德拉奥果之军政府',
      'From the coup of 25 November 1980: Zerbo\'s Military Committee of Recovery for National Progress, the coup of November 1982 and Jean-Baptiste '
      'Ouédraogo\'s Council of Popular Salvation, until Sankara\'s coup of 4 August 1983.',
      '自1980年11月25日政变起：泽博之争取民族进步复兴军事委员会，1982年11月政变与让-巴蒂斯特·韦德拉奥果之人民救国委员会，至1983年8月4日桑卡拉政变止。', short=MANDS),
    P(1983, 1987, 'Sankara\'s revolution', '桑卡拉革命',
      'From the coup of 4 August 1983: the National Council of the Revolution, the renaming as Burkina Faso (1984), the vaccination, literacy and '
      'reforestation campaigns, the Agacher Strip War (1985), until Sankara\'s murder in Compaoré\'s coup (15 October 1987).',
      '自1983年8月4日政变起：全国革命委员会，改名布基纳法索（1984年），疫苗接种、扫盲与植树运动，阿加切尔地带战争（1985年），至孔波雷政变中桑卡拉遇害（1987年10月15日）止。',
      short=('the revolutionary years under Sankara, an era of their own in historiography between two military phases (Ph5 rare short phase); '
             'the coup of 1983 starts it', '桑卡拉革命时期，史学上自成一时代，介于两个军政阶段之间（Ph5罕见短阶段）；始于1983年政变')),
    P(1987, 1991, 'The Popular Front', '人民阵线',
      'From the coup of 15 October 1987: Compaoré\'s Popular Front, the "rectification" of the revolution and the execution of rivals (1989), until '
      'the constitution of June 1991 and his election (December 1991).',
      '自1987年10月15日政变起：孔波雷之人民阵线，革命之“纠正”与处决对手（1989年），至1991年6月宪法与其当选（1991年12月）止。', short=MANDE),
    P(1991, 2014, 'Compaoré\'s Fourth Republic', '孔波雷之第四共和国',
      'From the constitution of 1991: Compaoré\'s elected presidency with the CDP dominant, the murder of Norbert Zongo (1998), the mutinies of 2011 '
      'and the mediations in the region, until the uprising against his attempt at another term (October 2014).',
      '自1991年宪法起：孔波雷之民选总统任期，争取民主与进步大会居主导，诺贝尔·宗戈遇害（1998年），2011年兵变与区域斡旋，至反对其再谋连任之起义（2014年10月）止。'),
    P(2014, 2015, 'The transition of 2014–2015', '2014—2015年过渡期',
      'From the uprising of 30–31 October 2014: Kafando\'s civilian transition with Zida as prime minister, the failed coup of the presidential guard '
      '(September 2015), until Kaboré\'s inauguration (29 December 2015).',
      '自2014年10月30—31日起义起：卡凡多之文职过渡，齐达任总理，总统卫队政变未遂（2015年9月），至卡博雷就职（2015年12月29日）止。', short=MAND2),
    P(2015, 2022, 'Kaboré\'s presidency', '卡博雷之总统任期',
      'From Kaboré\'s inauguration (December 2015): the jihadist insurgency from 2015, the attacks on Ouagadougou (2016, 2018) and the mass '
      'displacement, until the coup of 24 January 2022.',
      '自卡博雷就职（2015年12月）起：2015年起之圣战叛乱，瓦加杜古遇袭（2016、2018年）与大规模流离失所，至2022年1月24日政变止。', short=MAND2),
    P(2022, '', 'The MPSR juntas', '保卫与恢复爱国运动军政府',
      'From the coup of 24 January 2022: Damiba\'s and, from 30 September 2022, Ibrahim Traoré\'s Patriotic Movement for Safeguard and Restoration, '
      'the expulsion of French forces, the Alliance of Sahel States, French made a working language (2023), the exit from ECOWAS (2025) and the '
      'dissolution of parties (2026).',
      '自2022年1月24日政变起：达米巴及2022年9月30日起易卜拉欣·特拉奥雷之保卫与恢复爱国运动，驱逐法军，萨赫勒国家联盟，法语降为工作语言（2023年），退出西共体（2025年）与解散政党'
      '（2026年）。', short=MANDC)],
    source=SRC[BFA], reason='re-phased (§1a)')
PHS[NER] = d.rephase(NER, [
    P(1960, 1974, 'Diori and the PPN-RDA', '迪奥里与尼日尔进步党',
      'From independence (August 1960): Diori\'s presidency, the PPN-RDA as the only party (the Sawaba banned), uranium at Arlit (1971) and the Sahel '
      'drought, until the coup of 15 April 1974.',
      '自独立（1960年8月）起：迪奥里任总统，尼日尔进步党—非洲民主联盟为唯一政党（萨瓦巴党遭禁），阿尔利特铀矿（1971年）与萨赫勒旱灾，至1974年4月15日政变止。'),
    P(1974, 1989, 'The Supreme Military Council', '最高军事委员会',
      'From the coup of 15 April 1974: Kountché\'s Supreme Military Council, the uranium boom and its end (1980s), the "development society", and '
      'Saibou\'s succession (1987), until the MNSD state of 1989.',
      '自1974年4月15日政变起：孔切之最高军事委员会，铀矿繁荣及其终结（1980年代），“发展社会”，赛义布继任（1987年），至1989年全国发展社会运动国家止。'),
    P(1989, 1991, 'The MNSD state', '全国发展社会运动国家',
      'From the founding of the MNSD and the constitution of the Second Republic (1989): Saibou\'s single-party presidency, the Niamey student '
      'killings (February 1990), multipartism (November 1990) and the Tuareg rebellion, until the National Conference took power (1991).',
      '自全国发展社会运动成立与第二共和国宪法（1989年）起：赛义布之一党制总统任期，尼亚美学生遇害（1990年2月），多党制（1990年11月）与图阿雷格叛乱，至全国会议掌权（1991年）止。', short=MAND2),
    P(1991, 1993, 'The National Conference transition', '全国会议过渡期',
      'From the sovereign National Conference (July–November 1991): Cheiffou\'s transitional government beside Saibou, the constitution of December '
      '1992, until Ousmane\'s inauguration (April 1993).',
      '自拥有主权之全国会议（1991年7—11月）起：谢福之过渡政府与赛义布并存，1992年12月宪法，至奥斯曼就职（1993年4月）止。', short=MAND2),
    P(1993, 1996, 'The Third Republic', '第三共和国',
      'From Ousmane\'s inauguration (April 1993): coalition governments, the cohabitation with Hama Amadou (1995) and the peace with the Tuareg (1995), '
      'until the coup of 27 January 1996.',
      '自奥斯曼就职（1993年4月）起：联合政府，与哈马·阿马杜之共治（1995年），与图阿雷格之和平（1995年），至1996年1月27日政变止。', short=MAND2),
    P(1996, 1999, 'Baré and the Reconciliation Council', '巴雷与和解委员会',
      'From the coup of 27 January 1996: Baré\'s National Salvation Council, his election under army control (July 1996), his murder (9 April 1999) '
      'and Wanké\'s National Reconciliation Council, until Tandja\'s inauguration (December 1999).',
      '自1996年1月27日政变起：巴雷之全国救国委员会，军方操控下之当选（1996年7月），其遇刺（1999年4月9日）与万凯之全国和解委员会，至坦贾就职（1999年12月）止。', short=MAND2),
    P(1999, 2009, 'Tandja\'s Fifth Republic', '坦贾之第五共和国',
      'From Tandja\'s inauguration under the constitution of 1999: the MNSD governments of Hama Amadou, the food crisis of 2005 and the Tuareg '
      'rebellion of 2007–2009, until the referendum of August 2009.',
      '自坦贾依1999年宪法就职起：哈马·阿马杜之全国发展社会运动政府，2005年粮食危机与2007—2009年图阿雷格叛乱，至2009年8月公投止。'),
    P(2009, 2010, 'The Sixth Republic', '第六共和国',
      'From the referendum of 4 August 2009: Tandja\'s presidential constitution and the extension of his term, the dissolved assembly and court, '
      'until the coup of 18 February 2010.',
      '自2009年8月4日公投起：坦贾之总统制宪法与延长任期，解散议会与法院，至2010年2月18日政变止。', short=MAND2),
    P(2010, 2011, 'The CSRD transition', '恢复民主最高委员会过渡期',
      'From the coup of 18 February 2010: Djibo\'s Supreme Council for the Restoration of Democracy, the constitution of 2010 and the elections, '
      'until Issoufou\'s inauguration (April 2011).',
      '自2010年2月18日政变起：吉博之恢复民主最高委员会，2010年宪法与选举，至伊素福就职（2011年4月）止。', short=MAND2),
    P(2011, 2023, 'The Seventh Republic', '第七共和国',
      'From Issoufou\'s inauguration (April 2011): the PNDS governments of Rafini, the war against Boko Haram and the Islamic State, Western bases, '
      'the first transfer of power between elected presidents (2021), until the coup of 26 July 2023.',
      '自伊素福就职（2011年4月）起：拉菲尼之尼日尔民主社会党政府，对博科圣地与伊斯兰国之战，西方基地，民选总统间首次权力交接（2021年），至2023年7月26日政变止。'),
    P(2023, '', 'The CNSP regime', '保卫祖国全国委员会政权',
      'From the coup of 26 July 2023: Tiani\'s National Council for the Safeguard of the Homeland, the ECOWAS crisis, the expulsion of French and '
      'American forces, the Alliance of Sahel States, the exit from ECOWAS and the Charter of Refoundation (March 2025).',
      '自2023年7月26日政变起：奇亚尼之保卫祖国全国委员会，西共体危机，驱逐法美部队，萨赫勒国家联盟，退出西共体与《重建宪章》（2025年3月）。', short=MANDC)],
    source=SRC[NER], reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
RUL = {r['ruler_id']: r for r in d.t['rulers']}
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
PHR = [('the same dates', '日期同'), ('not listed', '未列'), (' (president of the government)', '（任政府主席）'), (' (one row)', '（一行）'),
       ('one row from ', '一行，自'), ('one row to ', '一行，至'), (' (acting)', '（代理）'), (' (interim)', '（临时）'), (' (transition)', '（过渡）'),
       (', president ', '，总统'), ('president from ', '总统，自'), ('CMLN to ', '全国解放军事委员会主席，至'), ('CTSP from ', '人民救国过渡委员会主席，自'),
       (' (National Reconciliation Council from 26 March)', '（3月26日起任全国和解委员会主席）'), ('CNSP of Niger ', '保卫祖国全国委员会主席'), ('CNSP ', '全国人民救国委员会主席'),
       ('vice-president of the transition ', '过渡期副总统'), (' (prevented from 24 May 2021)', '（2021年5月24日起被阻止行使职权）'),
       (' (acting to 28 May 2021)', '（至2021年5月28日为代理）'), ('Popular Front to ', '人民阵线主席，至'), ('MPSR to ', '保卫与恢复爱国运动主席，至'),
       (', then transitional president', '，继任过渡总统'), (', head of state from ', '，国家元首自'), ('Supreme Military Council ', '最高军事委员会主席'),
       ('Superior Council of National Orientation from ', '国家指导最高委员会主席，自'), (' (interim to 14 November 1987)', '（至1987年11月14日为临时）'),
       ('National Salvation Council ', '全国救国委员会主席'), ('CSRD ', '恢复民主最高委员会主席'),
       (' (CNR president and head of state, President of Faso from 10 August 1984)', '（全国革命委员会主席兼国家元首，1984年8月10日起称法索总统）'),
       (' (president of the transition)', '（过渡总统）'), (' (restored)', '（复位）'),
       ('prime minister ', '总理'), (' from ', '自'), (' to ', '至'), ('; ', '；'), (' and ', '与'), ('acting', '代理'), ('interim', '临时'), (', ', '，')]
def zhd(t):
    for a, b in PHR:
        t = t.replace(a, b)
    M_ = '|'.join(MON)
    t = re.sub(r'(?<!\d)(\d{1,2}) (%s)–(\d{1,2}) (%s) (\d{4})' % (M_, M_), lambda m: f'{m[5]}年{MON[m[2]]}月{m[1]}日—{MON[m[4]]}月{m[3]}日', t)
    t = re.sub(r'(?<!\d)(\d{1,2})–(\d{1,2}) (%s) (\d{4})' % M_, lambda m: f'{m[4]}年{MON[m[3]]}月{m[1]}—{m[2]}日', t)
    t = re.sub(r'(\d{1,2}) (%s) (\d{4})' % M_, lambda m: f'{m[3]}年{MON[m[2]]}月{m[1]}日', t)
    t = re.sub(r'(%s) (\d{4})' % M_, lambda m: f'{m[2]}年{MON[m[1]]}月', t)
    t = re.sub(r'(\d{1,2}) (%s)' % M_, lambda m: f'{MON[m[2]]}月{m[1]}日', t)
    t = re.sub(r'(\d{4})(?![\d年月])', lambda m: m[0] + '年', t)
    return t.replace('–', '—').replace(' (', '（').replace('(', '（').replace(')', '）')
def R(pid_, rid, name, zh, s, e, cert, le, we, x=('', ''), title='title.president', role='head_of_state', acting=F, src=None):
    """rid None = add. le, we: list dates (enwiki, WorldStatesmen), converted to Chinese; x: (en, zh) remark."""
    global N_SET, N_ADD
    nen = f'enwiki: {le}; WorldStatesmen: {we}' + (f'. {x[0]}' if x[0] else '')
    nzh = f'英文维基：{zhd(le)}；WorldStatesmen：{zhd(we)}' + (f'。{x[1]}' if x[1] else '')
    f = dict(start=str(s), end='' if e is None else str(e), start_precision='', end_precision='', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh)
    if rid:
        assert RUL[rid]['polity_id'] == pid_, (rid, pid_)
        if name is not None:
            f.update(name_en=name, name_zh=zh)
        d.set_ruler(rid, source=src or SRC[pid_], title_id=title, role=role, **f)
        N_SET += 1
    else:
        d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=name, name_zh=zh, alt_name_en='', alt_name_zh='', **f)
        N_ADD += 1
SAME = 'the same dates'
HS, HG, ER = 'head_of_state', 'head_of_government', 'effective_ruler'
PRS, PM, IP, TP = 'title.president', 'title.prime_minister', 'title.interim_president', 'title.transitional_president'
def PMS(pid_, rows):
    for nm, zh, s, e, le, we, xe, xz in rows:
        R(pid_, None, nm, zh, s, e, C, le, we, x=(xe, xz), title=PM, role=HG)

# --- Mali: 10 rows checked; Traoré's presidency, Goïta's vice-presidency and presidency added; prime ministers (D1 a)
assert len(d.rulers(MLI)) == 10
R(MLI, 'R021537', None, None, 1960, 1968, C, '20 June 1960–19 November 1968', '22 September 1960–19 November 1968 (president of the government)',
  x=('Head of the federal government of Mali from 1959; secretary-general of the US-RDA, the only party (no separate party-leader row); deposed',
     '1959年起任马里联邦政府首脑；苏丹联盟—非洲民主联盟（唯一政党）总书记（不另列党领导人）；被推翻'))
R(MLI, 'R021538', None, None, 1968, 1979, C, 'one row from 19 November 1968 to 26 March 1991', '19 November 1968–30 June 1979',
  x=('Chairman of the Military Committee of National Liberation and head of state', '全国解放军事委员会主席兼国家元首'), title='title.chairman_of_the_cmln')
R(MLI, None, 'Moussa Traoré', '穆萨·特拉奥雷', 1979, 1991, C, 'one row from 19 November 1968 to 26 March 1991', '30 June 1979–26 March 1991',
  x=('President and secretary-general of the UDPM, the only party (no separate party-leader row); deposed in the revolution of March 1991',
     '总统兼马里人民民主联盟（唯一政党）总书记（不另列党领导人）；于1991年3月革命中被推翻'))
R(MLI, 'R021539', None, None, 1991, 1992, C, '26 March 1991–8 June 1992 (acting)', '31 March 1991–8 June 1992 (National Reconciliation Council from 26 March)',
  x=('Chairman of the Transitional Committee for the Salvation of the People; handed over to the elected president', '人民救国过渡委员会主席；交权于民选总统'),
  title='title.chairman_of_the_ctsp')
R(MLI, 'R021540', None, '阿尔法·乌马尔·科纳雷', 1992, 2002, C, '8 June 1992–8 June 2002', SAME, x=('Elected 1992 and 1997', '1992与1997年当选'))
R(MLI, 'R021541', None, None, 2002, 2012, C, '8 June 2002–22 March 2012', SAME,
  x=('Elected 2002 and 2007; deposed (Amadou Sanogo\'s committee, 21 days, not entered)', '2002与2007年当选；被推翻（阿马杜·萨诺戈之委员会，21日，未录）'))
R(MLI, 'R021542', None, None, 2012, 2013, C, '12 April 2012–4 September 2013 (acting)', '12 April 2012–4 September 2013 (interim)',
  x=('Interim president as speaker of the assembly under the ECOWAS framework agreement', '依西共体框架协议以议长身份任临时总统'), title=IP)
R(MLI, 'R021543', None, None, 2013, 2020, C, '4 September 2013–18 August 2020', SAME, x=('Elected 2013 and 2018; deposed', '2013与2018年当选；被推翻'))
R(MLI, 'R021544', None, None, 2020, 2020, C, '18 August–25 September 2020 (acting)', 'CNSP 19 August–25 September 2020',
  x=('Chairman of the junta (the committee acted collectively on 18–19 August)', '军政府首脑（8月18—19日委员会集体行事）'), title='title.chairman_of_the_cnsp_mali')
R(MLI, None, 'Assimi Goïta', '阿西米·戈伊塔', 2020, 2021, C, 'not listed', 'vice-president of the transition 25 September 2020–24 May 2021',
  x=('The junta leader as vice-president in charge of defence and security beside the civilian president (A.3: junta chief)', '军政府首领任过渡期副总统，主管国防与安全，与文职总统并列（A.3：军政府首脑）'),
  title='title.vice_president_of_the_transition', role=ER)
R(MLI, 'R021545', None, '巴·恩多', 2020, 2021, C, '25 September 2020–24 May 2021', '25 September 2020–26 May 2021 (prevented from 24 May 2021)',
  x=('President of the Transition; deposed by Goïta', '过渡总统；为戈伊塔所废'), title=TP)
R(MLI, 'R021546', None, None, 2021, 2025, C, '24 May 2021–8 July 2025', '24 May 2021– (acting to 28 May 2021)',
  x=('President of the Transition', '过渡总统'), title=TP)
R(MLI, None, 'Assimi Goïta', '阿西米·戈伊塔', 2025, None, C, '8 July 2025–', '24 May 2021– (one row)',
  x=('A renewable five-year presidential mandate under the revised transition charter (8 July 2025), without election; in office in November 2026 '
     '(news reports)', '依修订之过渡宪章获可续期五年总统任期（2025年7月8日），未经选举；2026年11月在任（新闻报道）'), src=SRCN[MLI])
PMS(MLI, [
    ('Mamadou Dembélé', '马马杜·登贝莱', 1986, 1988, '6 June 1986–6 June 1988', SAME, 'Prime minister of the UDPM party-state', '马里人民民主联盟党国之总理'),
    ('Younoussi Touré', '尤努西·图雷', 1992, 1993, '9 June 1992–12 April 1993', SAME, '', ''),
    ('Abdoulaye Sékou Sow', '阿卜杜拉耶·塞库·索', 1993, 1994, '12 April 1993–4 February 1994', SAME, '', ''),
    ('Ibrahim Boubacar Keïta', '易卜拉欣·布巴卡尔·凯塔', 1994, 2000, '4 February 1994–15 February 2000', SAME, '', ''),
    ('Mandé Sidibé', '曼德·西迪贝', 2000, 2002, '15 February 2000–18 March 2002', SAME, '', ''),
    ('Modibo Keita', '莫迪博·凯塔', 2002, 2002, '18 March–9 June 2002', SAME, 'Born 1942; not the president of 1960–1968', '生于1942年；非1960—1968年之总统'),
    ('Ahmed Mohamed ag Hamani', '艾哈迈德·穆罕默德·阿格·哈马尼', 2002, 2004, '9 June 2002–29 April 2004', '9 June 2002–30 April 2004', '', ''),
    ('Ousmane Issoufi Maïga', '乌斯曼·伊苏菲·迈加', 2004, 2007, '29 April 2004–28 September 2007', '30 April 2004–28 September 2007', '', ''),
    ('Modibo Sidibé', '莫迪博·西迪贝', 2007, 2011, '28 September 2007–3 April 2011', SAME, '', ''),
    ('Cissé Mariam Kaïdama Sidibé', '西塞·玛丽亚姆·凯达马·西迪贝', 2011, 2012, '3 April 2011–22 March 2012', SAME, 'The first woman prime minister of Mali; deposed with Touré', '马里首位女总理；与图雷一同被推翻'),
    ('Oumar Tatam Ly', '乌马尔·塔塔姆·利', 2013, 2014, '5 September 2013–5 April 2014', '5 September 2013–9 April 2014', '', ''),
    ('Moussa Mara', '穆萨·马拉', 2014, 2015, '5 April 2014–9 January 2015', '9 April 2014–9 January 2015', '', ''),
    ('Modibo Keita', '莫迪博·凯塔', 2015, 2017, '9 January 2015–10 April 2017', SAME, 'Second time', '第二次'),
    ('Abdoulaye Idrissa Maïga', '阿卜杜拉耶·伊德里萨·迈加', 2017, 2017, '10 April–31 December 2017', '10 April–30 December 2017', '', ''),
    ('Soumeylou Boubèye Maïga', '苏梅卢·布贝耶·迈加', 2017, 2019, '31 December 2017–18 April 2019', '30 December 2017–23 April 2019', '', ''),
    ('Boubou Cissé', '布布·西塞', 2019, 2020, '23 April 2019–18 August 2020', SAME, 'Deposed with Keïta', '与凯塔一同被推翻')])

# --- Burkina Faso: 11 rows checked; Compaoré's elected presidency added (titles changed)
assert len(d.rulers(BFA)) == 11
R(BFA, 'R021478', None, None, 1960, 1966, C, '5 August 1960–3 January 1966', '11 December 1959–4 January 1966',
  x=('Leader of the UDV-RDA, the only legal party (no separate party-leader row); resigned to the army after the general strike',
     '沃尔特民主联盟—非洲民主联盟（唯一合法政党）领袖（不另列党领导人）；总罢工后交权于军队'))
R(BFA, 'R021479', None, '桑古莱·拉米扎纳', 1966, 1980, C, '3 January 1966–25 November 1980', '4 January 1966–25 November 1980',
  x=('Head of the military government, president under the Second Republic (1970–1974) and elected in 1978; deposed', '军政府首脑，第二共和国（1970—1974年）下任总统，1978年当选；被推翻'))
R(BFA, 'R021480', None, None, 1980, 1982, C, '25 November 1980–7 November 1982', SAME,
  x=('Chairman of the Military Committee of Recovery for National Progress, head of state from 7 December 1980 (WorldStatesmen); deposed', '争取民族进步复兴军事委员会主席，1980年12月7日起任国家元首（WorldStatesmen）；被推翻'),
  title='title.chairman_of_the_cmrpn')
R(BFA, 'R021481', None, None, 1982, 1983, C, '8 November 1982–4 August 1983', '7 November 1982–4 August 1983',
  x=('Chairman of the Council of Popular Salvation, head of state from 26 November 1982; deposed by Sankara', '人民救国委员会主席，1982年11月26日起任国家元首；为桑卡拉所废'),
  title='title.chairman_of_the_csp_upper_volta')
R(BFA, 'R021482', None, None, 1983, 1987, C, '4 August 1983–15 October 1987', '4 August 1983–15 October 1987 (CNR president and head of state, President of Faso from 10 August 1984)',
  x=('Killed in Compaoré\'s coup', '于孔波雷政变中遇害'), title='title.chairman_of_the_cnr_burkina')
R(BFA, 'R022711', None, '布莱斯·孔波雷', 1987, 1991, C, 'one row from 15 October 1987 to 31 October 2014', 'Popular Front to 24 December 1991, head of state from 31 October 1987',
  x=('Chairman of the Popular Front and head of state until the constitution of 1991 took effect', '人民阵线主席兼国家元首，至1991年宪法生效'), title='title.chairman_of_the_popular_front')
R(BFA, None, 'Blaise Compaoré', '布莱斯·孔波雷', 1991, 2014, C, 'one row from 15 October 1987 to 31 October 2014', '24 December 1991–31 October 2014',
  x=('Elected 1991, 1998, 2005, 2010; resigned and fled in the uprising (Honoré Traoré\'s claim of one day and Zida\'s 17 days not entered)',
     '1991、1998、2005、2010年当选；于起义中辞职出逃（奥诺雷·特拉奥雷一日之主张与齐达17日未录）'))
R(BFA, 'R022712', None, None, 2014, 2015, C, '18 November 2014–17 September 2015', '18 November 2014–17 September 2015 (president of the transition)',
  x=('President of the Transition, with Zida as prime minister; detained in the coup of the presidential guard (Diendéré, 6 days, not entered)',
     '过渡总统，齐达任总理；于总统卫队政变中被扣押（迪昂德雷，6日，未录）'), title=TP)
R(BFA, 'R022713', None, None, 2015, 2015, C, '23 September–29 December 2015', '23 September–29 December 2015 (restored)',
  x=('Restored after the coup failed; handed over to the elected president', '政变失败后复位；交权于民选总统'), title=TP)
R(BFA, 'R022714', None, '罗克·马克·克里斯蒂安·卡博雷', 2015, 2022, C, '29 December 2015–24 January 2022', SAME, x=('Elected 2015 and 2020; deposed', '2015与2020年当选；被推翻'))
R(BFA, 'R022715', None, None, 2022, 2022, C, '24 January–30 September 2022', 'MPSR to 30 September 2022, head of state from 16 February 2022',
  x=('Chairman of the Patriotic Movement for Safeguard and Restoration; deposed', '保卫与恢复爱国运动主席；被推翻'), title='title.chairman_of_the_mpsr')
R(BFA, 'R022716', None, None, 2022, None, C, '30 September 2022–', 'MPSR to 21 October 2022, then transitional president',
  x=('Transitional president, his term extended to 2029 by the charter of May 2024; in office in November 2026 (news reports)', '过渡总统，2024年5月宪章延长其任期至2029年；2026年11月在任（新闻报道）'),
  title=TP, src=SRCN[BFA])

# --- Niger: 11 rows checked; Saibou's, Baré's and Tiani's presidencies added (titles changed); prime ministers (D1 a)
assert len(d.rulers(NER)) == 11
R(NER, 'R021547', None, None, 1960, 1974, C, '10 November 1960–15 April 1974', '3 August 1960–15 April 1974',
  x=('President of the council to 9 November 1960; leader of the PPN-RDA, the de facto single party (no separate party-leader row); deposed',
     '至1960年11月9日为部长会议主席；尼日尔进步党—非洲民主联盟（事实上之唯一政党）领袖（不另列党领导人）；被推翻'))
R(NER, 'R021548', None, '赛义尼·孔切', 1974, 1987, C, '15 April 1974–10 November 1987', SAME,
  x=('Chairman of the Supreme Military Council; died in office', '最高军事委员会主席；卒于任上'), title='title.chairman_of_the_supreme_military_council_niger')
R(NER, 'R021549', None, None, 1987, 1989, C, 'one row from 10 November 1987 to 16 April 1993', 'Supreme Military Council 10 November 1987–17 May 1989 (interim to 14 November 1987)',
  x=('Chairman of the Supreme Military Council', '最高军事委员会主席'), title='title.chairman_of_the_supreme_military_council_niger')
R(NER, None, 'Ali Saibou', '阿里·赛义布', 1989, 1993, C, 'one row from 10 November 1987 to 16 April 1993', 'Superior Council of National Orientation from 17 May 1989, president 18 December 1989–16 April 1993',
  x=('Chairman of the MNSD, the only party to 1990 (no separate party-leader row); kept as head of state without powers by the National Conference (1991–1993)',
     '全国发展社会运动（至1990年为唯一政党）主席（不另列党领导人）；全国会议后保留为无实权之国家元首（1991—1993年）'))
R(NER, 'R021550', None, None, 1993, 1996, C, '16 April 1993–27 January 1996', SAME, x=('Elected 1993; deposed', '1993年当选；被推翻'))
R(NER, 'R021551', None, None, 1996, 1996, C, 'one row from 27 January 1996 to 9 April 1999', 'National Salvation Council 27 January–7 August 1996',
  x=('Chairman of the junta', '军政府首脑'), title='title.chairman_of_the_csn_niger')
R(NER, None, 'Ibrahim Baré Maïnassara', '易卜拉欣·巴雷·迈纳萨拉', 1996, 1999, C, 'one row from 27 January 1996 to 9 April 1999', '7 August 1996–9 April 1999',
  x=('Elected in July 1996 under army control; killed by his guard (Mayaki acting two days, not entered)', '1996年7月于军方操控下当选；为卫队所杀（马亚基代理两日，未录）'))
R(NER, 'R021552', None, None, 1999, 1999, C, '9 April–22 December 1999', '11 April–22 December 1999',
  x=('Chairman of the National Reconciliation Council; handed over to the elected president', '全国和解委员会主席；交权于民选总统'), title='title.chairman_of_the_crn_niger')
R(NER, 'R021553', None, None, 1999, 2010, C, '22 December 1999–18 February 2010', SAME, x=('Elected 1999 and 2004; extended his term by the referendum of 2009; deposed', '1999与2004年当选；借2009年公投延长任期；被推翻'))
R(NER, 'R021554', None, None, 2010, 2011, C, '18 February 2010–7 April 2011', 'CSRD 18 February 2010–7 April 2011, head of state from 22 February 2010',
  x=('Chairman of the junta; handed over to the elected president', '军政府首脑；交权于民选总统'), title='title.chairman_of_the_csrd')
R(NER, 'R021555', None, '穆罕默杜·伊素福', 2011, 2021, C, '7 April 2011–2 April 2021', SAME, x=('Elected 2011 and 2016', '2011与2016年当选'))
R(NER, 'R021556', None, None, 2021, 2023, C, '2 April 2021–26 July 2023', SAME, x=('Elected 2021; deposed and detained (the CNSP ruled collectively 26–28 July 2023)', '2021年当选；被推翻并遭拘押（2023年7月26—28日保卫祖国全国委员会集体执政）'))
R(NER, 'R021557', 'Abdourahamane Tiani', '阿卜杜拉赫曼·奇亚尼', 2023, 2025, C, '28 July 2023–', 'CNSP of Niger 28 July 2023–26 March 2025',
  x=('Chairman of the National Council for the Safeguard of the Homeland', '保卫祖国全国委员会主席'), title='title.chairman_of_the_cnsp_niger')
d.rename_ruler('R021557', source=SRC[NER], reason='alternative name', alt_name_en='Abdourahamane Tchiani', alt_name_zh='阿卜杜拉哈马内·奇亚尼')
R(NER, None, 'Abdourahamane Tiani', '阿卜杜拉赫曼·奇亚尼', 2025, None, C, '28 July 2023– (one row)', '26 March 2025–',
  x=('President for a renewable five-year term under the Charter of Refoundation (26 March 2025); in office in November 2026 (news reports)',
     '依《重建宪章》任可续期五年之总统（2025年3月26日）；2026年11月在任（新闻报道）'), src=SRCN[NER])
PMS(NER, [
    ('Mamane Oumarou', '马马内·乌马鲁', 1989, 1989, '15 July 1988–20 December 1989', SAME, 'The row starts with the MNSD state (May 1989); prime minister under the junta before', '本行始于全国发展社会运动国家（1989年5月）；此前为军政府下之总理'),
    ('Aliou Mahamidou', '阿利乌·马哈米杜', 1990, 1991, '2 March 1990–27 October 1991', SAME, 'Prime minister of the MNSD state until the National Conference', '全国发展社会运动国家之总理，至全国会议止'),
    ('Amadou Cheiffou', '阿马杜·谢福', 1991, 1993, '27 October 1991–17 April 1993', SAME, 'Head of the transitional government elected by the National Conference (A.3: head of the provisional government)', '全国会议选出之过渡政府首脑（A.3：临时政府首脑）'),
    ('Mahamadou Issoufou', '穆罕默杜·伊素福', 1993, 1994, '17 April 1993–28 September 1994', SAME, 'Resigned when the PNDS left the coalition', '尼日尔民主社会党退出联合政府时辞职'),
    ('Souley Abdoulaye', '苏莱·阿卜杜拉耶', 1994, 1995, '28 September 1994–8 February 1995', SAME, '', ''),
    ('Amadou Cissé', '阿马杜·西塞', 1995, 1995, '8–21 February 1995', SAME, 'Appointed by Ousmane, rejected by the new majority (a full appointment, entered however short)', '奥斯曼所任，为新多数派否决（正式任命，虽短亦录）'),
    ('Hama Amadou', '哈马·阿马杜', 1995, 1996, '21 February 1995–27 January 1996', SAME, 'The cohabitation with Ousmane; deposed by the coup', '与奥斯曼共治；为政变推翻'),
    ('Ibrahim Hassane Mayaki', '易卜拉欣·哈萨内·马亚基', 1999, 2000, '27 November 1997–1 January 2000', '27 November 1997–3 January 2000', 'The row starts with the Fifth Republic (22 December 1999)', '本行始于第五共和国（1999年12月22日）'),
    ('Hama Amadou', '哈马·阿马杜', 2000, 2007, '1 January 2000–7 June 2007', '3 January 2000–7 June 2007', 'Second time; fell to a motion of censure', '第二次；因不信任案下台'),
    ('Seyni Oumarou', '塞尼·乌马鲁', 2007, 2009, '7 June 2007–23 September 2009', SAME, 'The row ends with his resignation after the referendum (Abouba acting nine days, not entered)', '本行止于公投后其辞职（阿布巴代理九日，未录）'),
    ('Brigi Rafini', '布里吉·拉菲尼', 2011, 2021, '7 April 2011–2 April 2021', '7 April 2011–3 April 2021', '', ''),
    ('Ouhoumoudou Mahamadou', '乌胡穆杜·马哈马杜', 2021, 2023, '3 April 2021–26 July 2023', SAME, 'Deposed with Bazoum', '与巴祖姆一同被推翻')])

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, src=None):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision='', end_precision='', is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src or SRC[pid_])
GT = 'government_type'
MIL = ('A military committee rules as an institution', '军事委员会作为机构执政')
PREM = ('Premier-presidential: an elected president who cannot dismiss the prime minister; the government responsible to the assembly (president and head of government, A.3; S309 D1 a)',
        '总理—总统制：民选总统不能罢免总理；政府对议会负责（列总统与政府首脑，A.3；S309 D1 a）')
PRPA = ('President-parliamentary: an elected president who may end the prime minister\'s functions (president only, A.3; S309 D1 a)',
        '总统—议会制：民选总统可终止总理职务（仅列总统，A.3；S309 D1 a）')
GOV = {
    MLI: [('gov.party', 1960, 1968, 'Keïta\'s US-RDA, alone in power from 1960 and the sole party in law from 1965', '凯塔之苏丹联盟—非洲民主联盟，1960年起独掌政权，1965年起依法为唯一政党'),
          ('gov.military', 1968, 1979, 'The Military Committee of National Liberation', '全国解放军事委员会'),
          ('gov.party', 1979, 1991, 'The UDPM, the only legal party (constitution of 1974 in force from 1979)', '马里人民民主联盟为唯一合法政党（1974年宪法1979年起生效）'),
          ('gov.provisional', 1991, 1992, 'The Transitional Committee for the Salvation of the People, pending the constitution of 1992', '人民救国过渡委员会，以待1992年宪法'),
          ('gov.rep.semi_presidential', 1992, 2012, *PREM),
          ('gov.provisional', 2012, 2013, 'Dioncounda Traoré\'s interim under the ECOWAS framework agreement after the coup', '政变后依西共体框架协议之迪翁孔达·特拉奥雷临时任期'),
          ('gov.rep.semi_presidential', 2013, 2020, *PREM),
          ('gov.military', 2020, '', 'The CNSP and the military-led transition; parties banned from 2025', '全国人民救国委员会与军人主导之过渡；2025年起禁止政党')],
    BFA: [('gov.party', 1960, 1966, 'Yaméogo\'s UDV-RDA, the only legal party', '亚梅奥果之沃尔特民主联盟—非洲民主联盟，唯一合法政党'),
          ('gov.military', 1966, 1978, 'Lamizana\'s army rule; the Second Republic (1970–1974) a diarchy under a general as president (S309 D3 a)', '拉米扎纳之军人统治；第二共和国（1970—1974年）为将军任总统之二元共治（S309 D3 a）'),
          ('gov.rep.semi_presidential', 1978, 1980, *PRPA),
          ('gov.military', 1980, 1983, 'The CMRPN and the Council of Popular Salvation', '争取民族进步复兴军事委员会与人民救国委员会'),
          ('gov.military', 1983, 1987, 'The National Council of the Revolution, led by officers (not a communist party-state)', '由军官领导之全国革命委员会（非共产党党国）'),
          ('gov.military', 1987, 1991, 'The Popular Front under Compaoré', '孔波雷之人民阵线'),
          ('gov.rep.semi_presidential', 1991, 2014, *PRPA),
          ('gov.provisional', 2014, 2015, 'The transition charter of November 2014: a civilian president and a military prime minister', '2014年11月过渡宪章：文职总统与军人总理'),
          ('gov.rep.semi_presidential', 2015, 2022, *PRPA),
          ('gov.military', 2022, '', 'The Patriotic Movement for Safeguard and Restoration; parties dissolved in 2026', '保卫与恢复爱国运动；2026年解散政党')],
    NER: [('gov.party', 1960, 1974, 'Diori\'s PPN-RDA, the de facto single party (the Sawaba banned)', '迪奥里之尼日尔进步党—非洲民主联盟，事实上之唯一政党（萨瓦巴党遭禁）'),
          ('gov.military', 1974, 1989, 'The Supreme Military Council', '最高军事委员会'),
          ('gov.party', 1989, 1991, 'The MNSD, the only party under the constitution of 1989 until the multiparty law of November 1990', '依1989年宪法全国发展社会运动为唯一政党，至1990年11月多党法'),
          ('gov.provisional', 1991, 1993, 'The National Conference and its transitional government', '全国会议及其过渡政府'),
          ('gov.rep.semi_presidential', 1993, 1996, *PREM),
          ('gov.military', 1996, 1999, 'The National Salvation Council, Baré\'s presidency under army control and the National Reconciliation Council', '全国救国委员会、军方操控下之巴雷总统任期与全国和解委员会'),
          ('gov.rep.semi_presidential', 1999, 2009, *PREM),
          ('gov.rep.presidential', 2009, 2010, 'Tandja\'s constitution of 2009: a presidential system', '坦贾之2009年宪法：总统制'),
          ('gov.military', 2010, 2011, 'The Supreme Council for the Restoration of Democracy', '恢复民主最高委员会'),
          ('gov.rep.semi_presidential', 2011, 2023, *PREM),
          ('gov.military', 2023, '', 'The CNSP and the Charter of Refoundation; party activity suspended', '保卫祖国全国委员会与《重建宪章》；政党活动暂停')]}
for pid_, rows in GOV.items():
    for v, s, e, nen, nzh in rows:
        A(pid_, GT, v, '', s, e, nen, nzh)
ATT = [
    (MLI, 'language', 'lang.french', 'official', 1960, 2023, 'French, official until the constitution of 22 July 2023 (then a working language)', '法语，官方语言，至2023年7月22日宪法（此后为工作语言）', C),
    (MLI, 'language', 'lang.bambara', 'majority', 1960, 2023, 'Bambara, the lingua franca spoken by most Malians', '班巴拉语，多数马里人所操之通用语', PR),
    (MLI, 'language', 'lang.bambara', 'official', 2023, '', 'Bambara (Bamanankan) and twelve other national languages official under the constitution of 2023', '班巴拉语与其他十二种民族语言依2023年宪法为官方语言', C),
    (MLI, 'religion', 'rel.sunni_islam', 'predominant', 1960, '', 'Sunni Islam, 93.9% (2018)', '逊尼派伊斯兰教，93.9%（2018年）', C),
    (MLI, 'ethnic_group', 'eth.bambara', 'major', 1960, '', 'Bambara 33.3% (2018)', '班巴拉人33.3%（2018年）', C),
    (MLI, 'ethnic_group', 'eth.fula', 'minor', 1960, '', 'Fula (Peul) 13.3% (2018)', '富拉人（颇尔人）13.3%（2018年）', C),
    (BFA, 'language', 'lang.french', 'official', 1960, 2023, 'French, official until the constitutional revision of 30 December 2023 (then a working language with English)', '法语，官方语言，至2023年12月30日修宪（此后与英语同为工作语言）', C),
    (BFA, 'language', 'lang.moore', 'majority', 1960, '', 'Mooré, the language of the Mossi and the main lingua franca; official status for the national languages to be fixed by law (2023)', '莫西语，莫西人之语言与主要通用语；民族语言之官方地位依2023年修宪由法律确定', PR),
    (BFA, 'religion', 'rel.sunni_islam', 'majority', 1960, '', 'Islam 63.8% (2019)', '伊斯兰教63.8%（2019年）', C),
    (BFA, 'religion', 'rel.catholicism', 'major', 1960, '', 'Catholic Christianity 20.1% (2019)', '天主教20.1%（2019年）', C),
    (BFA, 'ethnic_group', 'eth.mossi', 'majority', 1960, '', 'Mossi 53.7% (2021)', '莫西人53.7%（2021年）', C),
    (NER, 'language', 'lang.french', 'official', 1960, 2025, 'French, official until the Charter of Refoundation (26 March 2025), then a working language with English', '法语，官方语言，至《重建宪章》（2025年3月26日），此后与英语同为工作语言', C),
    (NER, 'language', 'lang.hausa', 'majority', 1960, '', 'Hausa, spoken by most; the national language under the charter of 2025', '豪萨语，多数人所操；依2025年宪章为国家语言', C),
    (NER, 'religion', 'rel.sunni_islam', 'predominant', 1960, '', 'Sunni Islam, 95.5% (2020)', '逊尼派伊斯兰教，95.5%（2020年）', C),
    (NER, 'ethnic_group', 'eth.hausa', 'majority', 1960, '', 'Hausa 53.1% (2006)', '豪萨人53.1%（2006年）', C),
    (NER, 'ethnic_group', 'eth.songhai', 'major', 1960, '', 'Zarma and Songhai 21.2% (2006); Diori, Kountché and Saibou were Zarma or Songhai', '哲尔马与桑海人21.2%（2006年）；迪奥里、孔切与赛义布为哲尔马或桑海人', C),
    (NER, 'ethnic_group', 'eth.tuareg', 'minor', 1960, '', 'Tuareg 11% (2006)', '图阿雷格人11%（2006年）', C)]
for row in ATT:
    A(*row)
for pid_, pl, role, s, e, nen, nzh in [
        (MLI, 'place.bamako', 'official', 1960, '', 'Bamako (the government at Koulouba)', '巴马科（政府驻库卢巴）'),
        (BFA, 'place.ouagadougou', 'official', 1960, '', 'Ouagadougou', '瓦加杜古'),
        (NER, 'place.niamey', 'official', 1960, '', 'Niamey', '尼亚美')]:
    A(pid_, 'capital', pl, role, s, e, nen, nzh)

# ------------------------------------------------------------------ 5. names (Burkina Faso's two official names exist since Stage 2)
for pid_, typ, en, zh, s, e, nen, nzh in [
        (MLI, 'official', 'Republic of Mali', '马里共和国', 1960, '', 'République du Mali, proclaimed 22 September 1960', '马里共和国，1960年9月22日宣布'),
        (NER, 'official', 'Republic of Niger', '尼日尔共和国', 1960, '', 'République du Niger', '法语国名')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
SM = {MLI: ML, BFA: BF, NER: NE}
def AR(a, nm, pid_):
    s_ = ';'.join((W, SM[pid_]))
    return lambda y: (a, y, 'published', s_, C, f'enwiki "{nm}": {a:g} thousand km²', f'英文维基“{nm}”：{a:g}千平方公里')
def UN(pid_):
    s_ = ';'.join((W, SM[pid_]))
    return lambda p, y: (p, y, 'estimate', s_, PR, f'UN estimate for {y} (enwiki "Demographics")', f'联合国{y}年估计（英文维基“人口”）')
MA, BA, NA = AR(1240.2, 'Mali', MLI), AR(274.2, 'Burkina Faso', BFA), AR(1267.0, 'Niger', NER)
MU, BU, NU = UN(MLI), UN(BFA), UN(NER)
MEAS = {
    MLI: [(*MA(1968), *MU(5.97, 1968)), (*MA(1979), *MU(7.22, 1979)), (*MA(1990), *MU(8.95, 1990)), (*MA(1992), *MU(9.31, 1992)),
          (*MA(2011), *MU(16.04, 2011)), (*MA(2013), *MU(17.0, 2013)), (*MA(2019), *MU(20.57, 2019)), (*MA(2023), *MU(23.42, 2023))],
    BFA: [(*BA(1965), *BU(5.16, 1965)), (*BA(1977), *BU(6.42, 1977)), (*BA(1980), *BU(6.93, 1980)), (*BA(1983), *BU(7.53, 1983)),
          (*BA(1987), *BU(8.44, 1987)), (*BA(1991), *BU(9.37, 1991)), (*BA(2014), *BU(18.17, 2014)), (*BA(2015), *BU(18.72, 2015)),
          (*BA(2021), *BU(22.0, 2021)), (*BA(2023), *BU(23.03, 2023))],
    NER: [(*NA(1974), *NU(5.2, 1974)), (*NA(1988), *NU(7.87, 1988)), (*NA(1990), *NU(8.37, 1990)), (*NA(1992), *NU(8.91, 1992)),
          (*NA(1995), *NU(9.81, 1995)), (*NA(1998), *NU(10.86, 1998)), (*NA(2009), *NU(16.04, 2009)), (*NA(2010), *NU(16.65, 2010)),
          (*NA(2011), *NU(17.28, 2011)), (*NA(2022), *NU(25.31, 2022)), (*NA(2023), *NU(26.16, 2023))]}
for pid_ in ALL:
    for m_ in [r for r in d.t['measures'] if r['scope_id'] == pid_]:
        d.delete_measure(m_['scope_id'], reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v)

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision='', end_precision='',
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
GIN, GHA = 'P01158', 'P01174'
d.link_event('E06675', MLI, 'party', ST_, source=SRC[MLI])     # Break-up of the Mali Federation (1960)
# Mali
ev('Proclamation of the Republic of Mali', '马里共和国宣布成立', 'evt.independence', 1960, 1960, [(MLI, 'party', ''), (FRA5, 'party', '')],
   'After Senegal\'s withdrawal from the Mali Federation, the Sudanese Republic\'s congress proclaimed the independent Republic of Mali on 22 September 1960 and left the French Community.',
   '塞内加尔退出马里联邦后，苏丹共和国之大会于1960年9月22日宣布独立之马里共和国，并退出法兰西共同体。', SRC[MLI])
ev('Union of African States', '非洲国家联盟', 'evt.treaty', 1961, 1963, [(MLI, 'party', ''), (GHA, 'party', ''), (GIN, 'party', '')],
   'A loose union of Ghana, Guinea and Mali (charter of 1 July 1961) with summit meetings but no common government; it lapsed when the OAU was founded (May 1963).',
   '加纳、几内亚与马里之松散联盟（1961年7月1日宪章），有首脑会议而无共同政府；1963年5月非洲统一组织成立后消亡。', SRC[MLI], wikidata='Q633609')
ev('1968 Malian coup d\'état', '1968年马里政变', 'evt.coup', 1968, 1968, [(MLI, 'party', PH_)],
   'Lieutenant Moussa Traoré and young officers deposed Modibo Keïta (19 November 1968) after his dissolution of the assembly and the excesses of the popular militia.',
   '穆萨·特拉奥雷中尉与青年军官于1968年11月19日推翻莫迪博·凯塔，时值其解散议会与人民民兵之暴行。', SRC[MLI], wikidata='Q4146911')
ev('Sahel drought of 1968–1974', '1968—1974年萨赫勒旱灾', 'evt.famine', 1968, 1974, [(MLI, 'affected', ''), (BFA, 'affected', ''), (NER, 'affected', ''), ('P01168', 'affected', ''), ('P01177', 'affected', '')],
   'Years of failed rains across the Sahel killed herds and crops and caused famine, with perhaps 100,000 deaths; it weakened the governments of Niger and Upper Volta.',
   '萨赫勒全境连年无雨，畜群与庄稼尽毁，酿成饥荒，死者或达十万；削弱了尼日尔与上沃尔特之政府。', SRC[NER])
ev('UDPM state of Mali', '马里人民民主联盟国家', 'evt.constitution', 1979, 1979, [(MLI, 'party', PH_)],
   'The constitution of 1974 took effect with the UDPM\'s founding congress (March 1979) and Traoré\'s election as president (June 1979): the junta became a single-party state.',
   '1974年宪法随马里人民民主联盟成立大会（1979年3月）与特拉奥雷当选总统（1979年6月）而生效：军政府转为一党制国家。', SRC[MLI])
ev('Agacher Strip War', '阿加切尔地带战争', 'evt.war', 1985, 1985, [(MLI, 'party', ''), (BFA, 'party', '')],
   'A five-day border war (25–30 December 1985) over the Agacher strip; the International Court of Justice divided the strip in 1986.',
   '1985年12月25—30日因阿加切尔地带爆发之五日边界战争；国际法院于1986年分割该地带。', SRC[BFA], wikidata='Q580961')
ev('Tuareg rebellion (1990–1995)', '图阿雷格叛乱（1990—1995年）', 'evt.revolt', 1990, 1995, [(MLI, 'party', ''), (NER, 'party', '')],
   'Tuareg fronts rose in northern Mali and Niger (1990); the National Pact in Mali (1992) and the Ouagadougou accords in Niger (1995) ended it.',
   '图阿雷格诸阵线于马里北部与尼日尔起事（1990年）；马里之国民协定（1992年）与尼日尔之瓦加杜古协议（1995年）结束之。', SRC[NER], wikidata='Q2110928')
ev('1991 Malian coup d\'état', '1991年马里政变', 'evt.coup', 1991, 1991, [(MLI, 'party', PH_)],
   'After the army killed demonstrators in Bamako (22–26 March 1991), Lieutenant-Colonel Amadou Toumani Touré arrested Moussa Traoré and set up the Transitional Committee.',
   '军队于巴马科屠杀示威者（1991年3月22—26日）后，阿马杜·图马尼·图雷中校逮捕穆萨·特拉奥雷，设立过渡委员会。', SRC[MLI], wikidata='Q19955933')
ev('1992 Malian presidential election', '1992年马里总统选举', 'evt.election', 1992, 1992, [(MLI, 'party', PH_)],
   'Under the constitution approved in January 1992, Alpha Oumar Konaré won the run-off (26 April 1992) and took office on 8 June, ending the transition.',
   '依1992年1月通过之宪法，阿尔法·乌马尔·科纳雷于1992年4月26日第二轮胜选，6月8日就职，过渡结束。', SRC[MLI])
ev('2012 Malian coup d\'état', '2012年马里政变', 'evt.coup', 2012, 2012, [(MLI, 'party', PH_)],
   'Soldiers angry at the conduct of the war in the north deposed Amadou Toumani Touré (22 March 2012); under ECOWAS pressure Captain Sanogo handed over to Dioncounda Traoré (12 April).',
   '因不满北部战事之士兵于2012年3月22日推翻阿马杜·图马尼·图雷；迫于西共体压力，萨诺戈上尉于4月12日交权于迪翁孔达·特拉奥雷。', SRC[MLI], wikidata='Q875912')
ev('Mali War', '马里战争', 'evt.war', 2012, '', [(MLI, 'party', ''), (FRA5, 'party', ''), (NER, 'affected', ''), (BFA, 'affected', '')],
   'The war in the north from January 2012: the MNLA and the Islamists took Azawad (X1267), France\'s Operation Serval (January 2013) retook the towns, and jihadist war spread to the centre and to Burkina Faso and Niger.',
   '2012年1月起之北部战争：阿扎瓦德民族解放运动与伊斯兰武装夺取阿扎瓦德（X1267），法国薮猫行动（2013年1月）收复诸城，圣战战争蔓延至中部及布基纳法索与尼日尔。', SRC[MLI], wikidata='Q2946372')
ev('2013 Malian presidential election', '2013年马里总统选举', 'evt.election', 2013, 2013, [(MLI, 'party', PH_)],
   'Ibrahim Boubacar Keïta won the run-off (11 August 2013) and took office on 4 September, ending the interim.',
   '易卜拉欣·布巴卡尔·凯塔于2013年8月11日第二轮胜选，9月4日就职，临时期结束。', SRC[MLI])
ev('Algiers Accord (2015)', '阿尔及尔协议（2015年）', 'evt.treaty', 2015, 2015, [(MLI, 'party', '')],
   'The peace agreement between the government and the Coordination of Azawad Movements (signed 15 May and 20 June 2015); the junta declared it ended in January 2024.',
   '政府与阿扎瓦德运动协调组织之和平协议（2015年5月15日与6月20日签署）；军政府于2024年1月宣布终止。', SRC[MLI], wikidata='Q21028650')
ev('2020 Malian coup d\'état', '2020年马里政变', 'evt.coup', 2020, 2020, [(MLI, 'party', PH_)],
   'After months of protests, officers of the CNSP led by Assimi Goïta arrested Ibrahim Boubacar Keïta (18 August 2020), who resigned the same night.',
   '数月抗议后，阿西米·戈伊塔领导之全国人民救国委员会军官于2020年8月18日逮捕易卜拉欣·布巴卡尔·凯塔，其当夜辞职。', SRC[MLI], wikidata='Q98457371')
ev('2021 Malian coup d\'état', '2021年马里政变', 'evt.coup', 2021, 2021, [(MLI, 'party', '')],
   'Goïta arrested the transitional president Bah Ndaw and prime minister Moctar Ouane (24 May 2021) and became president of the transition.',
   '戈伊塔于2021年5月24日逮捕过渡总统巴·恩多与总理莫克塔尔·瓦内，自任过渡总统。', SRC[MLI], wikidata='Q106975429')
ev('2023 Malian constitutional referendum', '2023年马里宪法公投', 'evt.constitution', 2023, 2023, [(MLI, 'party', '')],
   'A new constitution (approved 18 June, promulgated 22 July 2023) strengthened the presidency and made the national languages official, French a working language.',
   '新宪法（6月18日通过，2023年7月22日颁布）强化总统权力，定民族语言为官方语言，法语为工作语言。', SRC[MLI], wikidata='Q31805871')
ev('Alliance of Sahel States', '萨赫勒国家联盟', 'evt.treaty', 2023, '', [(MLI, 'party', ''), (BFA, 'party', ''), (NER, 'party', '')],
   'The juntas\' mutual-defence pact (Liptako-Gourma Charter, 16 September 2023) became a confederation by the treaty of Niamey (6 July 2024); its members left ECOWAS on 29 January 2025 (X1360).',
   '三国军政府之共同防御条约（利普塔科—古尔马宪章，2023年9月16日）经尼亚美条约（2024年7月6日）升为邦联；其成员于2025年1月29日退出西共体（X1360）。', SRCX, wikidata='Q122624387')
ev('JNIM and FLA offensive in Mali (2026)', '伊斯兰与穆斯林支持组织与阿扎瓦德解放阵线之马里攻势（2026年）', 'evt.war', 2026, 2026, [(MLI, 'party', '')],
   'Coordinated attacks by JNIM and the Azawad Liberation Front (25–26 April 2026) struck Kati and other towns, killed the defence minister Sadio Camara and took Kidal, held by the FLA until October 2026.',
   '伊斯兰与穆斯林支持组织与阿扎瓦德解放阵线之协同攻击（2026年4月25—26日）袭击卡蒂等城，击毙国防部长萨迪奥·卡马拉，夺取基达尔，阿扎瓦德解放阵线据之至2026年10月。', SRCN[MLI])
# Burkina Faso
ev('Independence of Upper Volta', '上沃尔特独立', 'evt.independence', 1960, 1960, [(BFA, 'party', ST_), (FRA5, 'party', '')],
   'Upper Volta, autonomous since December 1958, became independent from France on 5 August 1960 with Maurice Yaméogo as president.',
   '1958年12月起自治之上沃尔特于1960年8月5日脱离法国独立，莫里斯·亚梅奥果任总统。', SRC[BFA])
ev('1966 Upper Voltan coup d\'état', '1966年上沃尔特政变', 'evt.coup', 1966, 1966, [(BFA, 'party', PH_)],
   'A general strike against austerity forced Yaméogo to hand power to the army chief Sangoulé Lamizana (3 January 1966).',
   '反紧缩之总罢工迫使亚梅奥果于1966年1月3日交权于陆军参谋长桑古莱·拉米扎纳。', SRC[BFA], wikidata='Q18609298')
ev('1978 Upper Voltan presidential election', '1978年上沃尔特总统选举', 'evt.election', 1978, 1978, [(BFA, 'party', PH_)],
   'Under the constitution of November 1977, Lamizana won the first contested presidential run-off in French-speaking Africa (28 May 1978).',
   '依1977年11月宪法，拉米扎纳于1978年5月28日赢得法语非洲首次竞争性总统第二轮选举。', SRC[BFA])
ev('1980 Upper Voltan coup d\'état', '1980年上沃尔特政变', 'evt.coup', 1980, 1980, [(BFA, 'party', PH_)],
   'Colonel Saye Zerbo deposed Lamizana amid strikes (25 November 1980) and formed the Military Committee of Recovery for National Progress.',
   '赛耶·泽博上校趁罢工之际于1980年11月25日推翻拉米扎纳，成立争取民族进步复兴军事委员会。', SRC[BFA], wikidata='Q18604615')
ev('1982 Upper Voltan coup d\'état', '1982年上沃尔特政变', 'evt.coup', 1982, 1982, [(BFA, 'party', '')],
   'Junior officers deposed Zerbo (7 November 1982) and made Major Jean-Baptiste Ouédraogo head of the Council of Popular Salvation, with Sankara as prime minister from January 1983.',
   '下级军官于1982年11月7日推翻泽博，以让-巴蒂斯特·韦德拉奥果少校为人民救国委员会首脑，桑卡拉自1983年1月任总理。', SRC[BFA], wikidata='Q18604542')
ev('1983 Upper Voltan coup d\'état', '1983年上沃尔特政变', 'evt.coup', 1983, 1983, [(BFA, 'party', PH_)],
   'Blaise Compaoré\'s commandos freed Sankara and seized Ouagadougou (4 August 1983); Sankara proclaimed the National Council of the Revolution.',
   '布莱斯·孔波雷之突击队解救桑卡拉并夺取瓦加杜古（1983年8月4日）；桑卡拉宣布成立全国革命委员会。', SRC[BFA], wikidata='Q108570220')
ev('Renaming of Upper Volta as Burkina Faso', '上沃尔特改名布基纳法索', 'evt.reform', 1984, 1984, [(BFA, 'party', '')],
   'On the first anniversary of the revolution (4 August 1984) the state took the name Burkina Faso, a new flag and anthem.',
   '于革命一周年（1984年8月4日）国家改名布基纳法索，并启用新国旗与国歌。', SRC[BFA])
ev('1987 Burkinabé coup d\'état', '1987年布基纳法索政变', 'evt.coup', 1987, 1987, [(BFA, 'party', PH_)],
   'Soldiers loyal to Blaise Compaoré killed Thomas Sankara and twelve aides at the Conseil de l\'Entente (15 October 1987); Compaoré formed the Popular Front.',
   '效忠布莱斯·孔波雷之士兵于1987年10月15日在协约委员会会址杀害托马斯·桑卡拉及其十二名随员；孔波雷组建人民阵线。', SRC[BFA], wikidata='Q60764387')
ev('Burkinabé constitutional referendum of 1991', '1991年布基纳法索宪法公投', 'evt.constitution', 1991, 1991, [(BFA, 'party', PH_)],
   'The constitution of the Fourth Republic was approved on 2 June 1991; Compaoré, unopposed after a boycott, was elected president in December 1991.',
   '第四共和国宪法于1991年6月2日获通过；反对派抵制下孔波雷于1991年12月无对手当选总统。', SRC[BFA])
ev('2014 Burkina Faso uprising', '2014年布基纳法索起义', 'evt.revolution', 2014, 2014, [(BFA, 'party', PH_)],
   'Crowds burned the assembly as it was to vote Compaoré another term (30 October 2014); he resigned and fled on 31 October, and a civilian transition under Michel Kafando followed.',
   '议会将表决允许孔波雷再连任时民众焚烧议会大楼（2014年10月30日）；其于10月31日辞职出逃，继之以米歇尔·卡凡多之文职过渡。', SRC[BFA], wikidata='Q18380506')
ev('2015 Burkina Faso coup attempt', '2015年布基纳法索政变未遂', 'evt.coup', 2015, 2015, [(BFA, 'party', '')],
   'The presidential guard under Gilbert Diendéré seized the transitional leaders (16–17 September 2015); the army and protesters forced its surrender within a week.',
   '吉尔贝·迪昂德雷之总统卫队于2015年9月16—17日扣押过渡领导人；军队与抗议者迫其于一周内投降。', SRC[BFA], wikidata='Q20977821')
ev('2015 Burkinabé presidential election', '2015年布基纳法索总统选举', 'evt.election', 2015, 2015, [(BFA, 'party', PH_)],
   'Roch Marc Christian Kaboré won in the first round (29 November 2015) and took office on 29 December, ending the transition.',
   '罗克·马克·克里斯蒂安·卡博雷于2015年11月29日首轮胜选，12月29日就职，过渡结束。', SRC[BFA])
ev('Jihadist insurgency in Burkina Faso', '布基纳法索圣战叛乱', 'evt.civil_war', 2015, '', [(BFA, 'party', '')],
   'Ansarul Islam, JNIM and the Islamic State in the Sahel spread from Mali from 2015; by the 2020s armed groups held or contested much of the country and millions were displaced.',
   '2015年起伊斯兰卫士、伊斯兰与穆斯林支持组织及萨赫勒伊斯兰国自马里蔓延；至2020年代武装团体控制或争夺国土大部，数百万人流离失所。', SRC[BFA], wikidata='Q89035147')
ev('January 2022 Burkina Faso coup d\'état', '2022年1月布基纳法索政变', 'evt.coup', 2022, 2022, [(BFA, 'party', PH_)],
   'Lieutenant-Colonel Paul-Henri Sandaogo Damiba\'s MPSR deposed Kaboré (24 January 2022) over the failing war against the jihadists.',
   '保罗-亨利·桑达奥戈·达米巴中校之保卫与恢复爱国运动以对圣战分子作战失利为由，于2022年1月24日推翻卡博雷。', SRC[BFA], wikidata='Q110663445')
ev('September 2022 Burkina Faso coup d\'état', '2022年9月布基纳法索政变', 'evt.coup', 2022, 2022, [(BFA, 'party', '')],
   'Captain Ibrahim Traoré deposed Damiba (30 September 2022) and was named president of the transition on 21 October.',
   '易卜拉欣·特拉奥雷上尉于2022年9月30日推翻达米巴，10月21日被任命为过渡总统。', SRC[BFA], wikidata='Q114341504')
# Niger
ev('Independence of Niger', '尼日尔独立', 'evt.independence', 1960, 1960, [(NER, 'party', ST_), (FRA5, 'party', '')],
   'Niger, autonomous since December 1958, became independent from France on 3 August 1960 under Hamani Diori.',
   '1958年12月起自治之尼日尔于1960年8月3日脱离法国独立，哈马尼·迪奥里执政。', SRC[NER])
ev('1974 Nigerien coup d\'état', '1974年尼日尔政变', 'evt.coup', 1974, 1974, [(NER, 'party', PH_)],
   'Lieutenant-Colonel Seyni Kountché deposed Diori amid the famine and corruption charges (15 April 1974) and formed the Supreme Military Council.',
   '赛义尼·孔切中校趁饥荒与贪腐指控于1974年4月15日推翻迪奥里，成立最高军事委员会。', SRC[NER], wikidata='Q4114547')
ev('Nigerien constitutional referendum of 1989', '1989年尼日尔宪法公投', 'evt.constitution', 1989, 1989, [(NER, 'party', PH_)],
   'The constitution of the Second Republic (approved 24 September 1989) made the MNSD, founded by Saibou in May, the only party; Saibou was elected president in December.',
   '第二共和国宪法（1989年9月24日通过）定赛义布5月所创之全国发展社会运动为唯一政党；赛义布于12月当选总统。', SRC[NER])
ev('Nigerien National Conference', '尼日尔全国会议', 'evt.reform', 1991, 1991, [(NER, 'party', PH_)],
   'The National Conference (29 July–3 November 1991) declared itself sovereign, stripped Saibou of his powers and elected Amadou Cheiffou to head a transitional government.',
   '全国会议（1991年7月29日—11月3日）宣布自身拥有主权，剥夺赛义布之权力，选举阿马杜·谢福领导过渡政府。', SRC[NER])
ev('1993 Nigerien presidential election', '1993年尼日尔总统选举', 'evt.election', 1993, 1993, [(NER, 'party', PH_)],
   'Under the constitution of December 1992, Mahamane Ousmane won the run-off (27 March 1993) and took office on 16 April.',
   '依1992年12月宪法，马哈马内·奥斯曼于1993年3月27日第二轮胜选，4月16日就职。', SRC[NER])
ev('1996 Nigerien coup d\'état', '1996年尼日尔政变', 'evt.coup', 1996, 1996, [(NER, 'party', PH_)],
   'Colonel Ibrahim Baré Maïnassara deposed Ousmane during the deadlock of the cohabitation (27 January 1996) and set up the National Salvation Council.',
   '易卜拉欣·巴雷·迈纳萨拉上校于共治僵局中在1996年1月27日推翻奥斯曼，成立全国救国委员会。', SRC[NER], wikidata='Q4114548')
ev('1999 Nigerien coup d\'état', '1999年尼日尔政变', 'evt.coup', 1999, 1999, [(NER, 'party', '')],
   'Baré was shot dead by his guard at Niamey airport (9 April 1999); Major Daouda Malam Wanké\'s National Reconciliation Council promised elections within the year.',
   '巴雷于1999年4月9日在尼亚美机场为其卫队射杀；达乌达·马拉姆·万凯少校之全国和解委员会承诺年内选举。', SRC[NER], wikidata='Q16266489')
ev('1999 Nigerien presidential election', '1999年尼日尔总统选举', 'evt.election', 1999, 1999, [(NER, 'party', PH_)],
   'Under the constitution of the Fifth Republic (July 1999), Mamadou Tandja won the run-off (24 November 1999) and took office on 22 December.',
   '依第五共和国宪法（1999年7月），马马杜·坦贾于1999年11月24日第二轮胜选，12月22日就职。', SRC[NER])
ev('2009 Nigerien constitutional referendum', '2009年尼日尔宪法公投', 'evt.constitution', 2009, 2009, [(NER, 'party', PH_)],
   'After dissolving the assembly and the Constitutional Court, Tandja won approval (4 August 2009) for a presidential constitution extending his term by three years ("Tazartché").',
   '坦贾解散议会与宪法法院后，于2009年8月4日获准实行总统制宪法，任期延长三年（“继续”）。', SRC[NER], wikidata='Q7033100')
ev('2010 Nigerien coup d\'état', '2010年尼日尔政变', 'evt.coup', 2010, 2010, [(NER, 'party', PH_)],
   'Major Salou Djibo\'s Supreme Council for the Restoration of Democracy deposed Tandja (18 February 2010) and restored a constitutional order.',
   '萨卢·吉博少校之恢复民主最高委员会于2010年2月18日推翻坦贾，恢复宪政秩序。', SRC[NER], wikidata='Q924625')
ev('2011 Nigerien presidential election', '2011年尼日尔总统选举', 'evt.election', 2011, 2011, [(NER, 'party', PH_)],
   'Under the constitution of 2010, Mahamadou Issoufou won the run-off (12 March 2011) and took office on 7 April, ending the transition.',
   '依2010年宪法，穆罕默杜·伊素福于2011年3月12日第二轮胜选，4月7日就职，过渡结束。', SRC[NER])
ev('Jihadist insurgency in Niger', '尼日尔圣战叛乱', 'evt.civil_war', 2015, '', [(NER, 'party', '')],
   'Boko Haram in the south-east (Diffa) from 2015 and the Islamic State in the Sahel and JNIM in the west (Tillabéri) waged war on the state and its partners.',
   '2015年起博科圣地于东南部（迪法），萨赫勒伊斯兰国与伊斯兰与穆斯林支持组织于西部（蒂拉贝里）对国家及其伙伴作战。', SRC[NER], wikidata='Q122960965')
ev('2023 Nigerien coup d\'état', '2023年尼日尔政变', 'evt.coup', 2023, 2023, [(NER, 'party', PH_)],
   'The presidential guard under General Abdourahamane Tiani detained Mohamed Bazoum (26 July 2023); ECOWAS threatened intervention and imposed sanctions until February 2024.',
   '阿卜杜拉赫曼·奇亚尼将军之总统卫队于2023年7月26日扣押穆罕默德·巴祖姆；西共体威胁干预并施加制裁至2024年2月。', SRC[NER], wikidata='Q117100709')
ev('Charter of Refoundation of Niger', '尼日尔《重建宪章》', 'evt.constitution', 2025, 2025, [(NER, 'party', '')],
   'Promulgated on 26 March 2025 after the national conference, the charter made Tiani president for five renewable years, Hausa the national language and French and English working languages.',
   '全国会议后于2025年3月26日颁布，宪章定奇亚尼任可续期五年之总统，豪萨语为国家语言，法语与英语为工作语言。', SRCN[NER])

# ------------------------------------------------------------------ 8. records (exclusions.csv): the AES tested (D2 a); X1268 re-read; X1267 unchanged
X_NEW = []
def X(**kw):
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    X_NEW.append(d.add_exclusion(region_id='reg.west_africa', **kw))
X(name_en='Alliance of Sahel States (from 2023)', name_zh='萨赫勒国家联盟（2023年起）', start=2023, end='', outcome='non_polity', related_polity_id=MLI, source=SRCX,
  reason_en='Tested (S309 D2 a) under I5 v1.12, as the Senegambia Confederation (X1359): the mutual-defence pact of Mali, Burkina Faso and Niger (Liptako-Gourma '
  'Charter, 16 September 2023) became a confederation by the treaty of Niamey (6 July 2024) with a one-year rotating presidency (Goïta first), a joint force, '
  'common passports and planned parliament, bank and investment fund, but each member keeps its own government, UN seat and foreign relations, and no common '
  'organ governs the territory. The three left ECOWAS together on 29 January 2025. Recorded as an event (the three members take part)',
  reason_zh='依I5 v1.12检验（S309 D2 a），同塞内冈比亚邦联（X1359）：马里、布基纳法索与尼日尔之共同防御条约（利普塔科—古尔马宪章，2023年9月16日）经尼亚美条约'
  '（2024年7月6日）升为邦联，设一年轮值主席（首任戈伊塔）、联合部队、共同护照及拟议之议会、银行与投资基金，然各成员保留自身政府、联合国席位与对外关系，无共同机构'
  '治理领土。三国于2025年1月29日一同退出西共体。记为事件（三成员均为参与方）')
x68 = d.exclusion('X1268')
d.set_exclusion('X1268', source=';'.join(dict.fromkeys(x68['source'].split(';') + [W, NW])), reason='re-read in S3-G13-B10b (S309)',
                reason_en=x68['reason_en'] + '. Re-read in S309: the Azawad Liberation Front (founded November 2024) took Kidal with JNIM on 25–26 April 2026 and '
                'held it until its withdrawal in October 2026 without proclaiming a state or an administration of its own (I3: stays i3)',
                reason_zh=x68['reason_zh'] + '。S309复核：阿扎瓦德解放阵线（2024年11月成立）于2026年4月25—26日与伊斯兰与穆斯林支持组织夺取基达尔，据之至2026年10月撤出，'
                '未宣布国家或自身行政（I3：维持i3）')

# ------------------------------------------------------------------ 9. administrations (W10): the colonies before independence
FRS = lambda a, b: ';'.join(p for p, (s, e) in FR.items() if s < b and e > a)
ADM = []
for nm, nz, typ, s_, e_, ids, cc, cert, nen, nzh, q in [
        ('French Sudan (1880–1960)', '法属苏丹（1880—1960年）', 'colony', 1880, 1960, FRS(1880, 1960), 'MLI', C,
         'From the territory of Upper Senegal (6 September 1880) under military commandants: French Sudan (1890), a separate colony (1892) that took '
         'Ségou, the Tukulor state and Samori\'s lands, Upper Senegal and Niger (1904), French Sudan again (1920), part of French West Africa, an '
         'overseas territory (1946) and the autonomous Sudanese Republic (1958) in the Mali Federation (1959–1960, X1358), until the Republic of Mali '
         '(22 September 1960).', '自上塞内加尔领地（1880年9月6日）起，由军事司令官治理：法属苏丹（1890年），1892年为单独殖民地，取塞古、图库勒尔国与萨摩里之地，1904年'
         '为上塞内加尔—尼日尔，1920年复称法属苏丹，属法属西非，1946年为海外领地，1958年为马里联邦（1959—1960年，X1358）内之自治苏丹共和国，至马里共和国'
         '（1960年9月22日）止。', 'Q508014'),
        ('French Upper Volta (1919–1932)', '法属上沃尔特（1919—1932年）', 'colony', 1919, 1932, FRS(1919, 1932), 'BFA', C,
         'A colony of French West Africa (1 March 1919) carved from Upper Senegal and Niger and the Ivory Coast around the Mossi kingdoms, dissolved '
         'on 5 September 1932 (in force 1 January 1933) and divided among the Ivory Coast, French Sudan and Niger.',
         '法属西非之殖民地（1919年3月1日），由上塞内加尔—尼日尔与科特迪瓦围绕莫西诸王国划出，1932年9月5日撤销（1933年1月1日生效），分属科特迪瓦、法属苏丹与尼日尔。', 'Q797440'),
        ('French Upper Volta (1947–1960)', '法属上沃尔特（1947—1960年）', 'colony', 1947, 1960, FRS(1947, 1960), 'BFA', C,
         'Restored within its old borders as an overseas territory (4 September 1947), the autonomous Republic of Upper Volta in the French Community '
         '(11 December 1958), until independence (5 August 1960).',
         '按原疆界恢复为海外领地（1947年9月4日），1958年12月11日为法兰西共同体内自治之上沃尔特共和国，至独立（1960年8月5日）止。', 'Q797440'),
        ('Colony of Niger (1900–1960)', '尼日尔殖民地（1900—1960年）', 'colony', 1900, 1960, FRS(1900, 1960), 'NER', C,
         'The Military Territory of Zinder (23 July 1900), the Military Territory of Niger (1910), the Niger Territory (1920) and the Colony of Niger '
         '(1922), governed from Niamey (from 1926), an overseas territory (1946) and the autonomous Republic of Niger (18 December 1958), until '
         'independence (3 August 1960).',
         '津德尔军事领地（1900年7月23日），尼日尔军事领地（1910年），尼日尔领地（1920年）与尼日尔殖民地（1922年），1926年起由尼亚美治理，1946年为海外领地，'
         '1958年12月18日为自治之尼日尔共和国，至独立（1960年8月3日）止。', 'Q5148520')]:
    kw = dict(name_zh=nz, end=e_, start_precision='', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh, wikidata=q)
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=SRCX, **kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-25)
for pid_, name, rel_, q, nen, nzh in [
        (MLI, 'Republic of Mali', 'same', 'Q912', 'Snapshots 1961 to 2024 (1246.9); the data starts in 1960 (date_check); the layer "Mali Federation" (1960, 1446.0) is X1358',
         '快照1961—2024年（1246.9）；本数据始于1960年（date_check）；图层“Mali Federation”（1960年，1446.0）为X1358'),
        (BFA, 'Burkina Faso', 'same', 'Q965', 'Snapshots 1961 to 2024 (274.0), also covering the Upper Volta years; the data starts in 1960 (date_check)',
         '快照1961—2024年（274.0），亦涵盖上沃尔特时期；本数据始于1960年（date_check）'),
        (NER, 'Republic of the Niger', 'same', 'Q1032', 'Snapshots 1961 to 2024 (1178.8); the data starts in 1960 (date_check)', '快照1961—2024年（1178.8）；本数据始于1960年（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10b. flags (§7c): the national flags, adopted by law
FLG = [
    (MLI, 1960, 1961, 'Flag of Mali (1959–1961).svg', 'Flag of Mali', '马里国旗', 'The Mali Federation\'s green, yellow and red tricolour with a black kanaga figure, kept by the republic until 1 March 1961 (WorldStatesmen).',
     '马里联邦之绿黄红三色旗，中有黑色卡纳加人像，共和国沿用至1961年3月1日（WorldStatesmen）。'),
    (MLI, 1961, '', 'Flag of Mali.svg', 'Flag of Mali', '马里国旗', 'The plain green, yellow and red tricolour adopted on 1 March 1961.', '1961年3月1日采用之纯绿黄红三色旗。'),
    (BFA, 1960, 1984, 'Flag of Upper Volta.svg', 'Flag of Upper Volta', '上沃尔特国旗', 'The black, white and red stripes for the three Voltas, adopted on 9 December 1959.',
     '黑白红三条代表三条沃尔特河，1959年12月9日采用。'),
    (BFA, 1984, '', 'Flag of Burkina Faso.svg', 'Flag of Burkina Faso', '布基纳法索国旗', 'Red and green with a yellow star, adopted with the new name on 4 August 1984.',
     '红绿二色中有黄星，1984年8月4日随新国名采用。'),
    (NER, 1960, '', 'Flag of Niger.svg', 'Flag of Niger', '尼日尔国旗', 'Orange, white and green with an orange disc, adopted on 23 November 1959.', '橙白绿三色中有橙色圆盘，1959年11月23日采用。')]
for pid_, s_, e_, fn, nen_, nzh_, nen, nzh in FLG:
    d.add_flag(pid_, start=s_, end=e_, commons_file=fn, evidence='official', source=SRC[pid_], name_en=nen_, name_zh=nzh_, certainty=C, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the modern states of S308 (Mauritania, Senegal, Guinea) and S296 (the Sudan).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
JUN = g('D', 'Junta rule after a coup.', '政变后之军政府统治。')
RT = {
  MLI: [CC(g('D', 'State socialism and a failing Mali franc.', '国家社会主义与失败之马里法郎。'), OR, g('B', 'Griot culture promoted; national ensembles.', '扶持格里奥文化；国家艺术团。'), OR,
           g('C', 'A disciplined party-state, then militia excesses.', '纪律严明之党国，后有民兵暴行。'), OR),
        CC(g('D', 'Drought and famine ruined the herds.', '旱灾与饥荒毁灭畜群。'), OR, OR, OR, JUN, g('D', 'Famine of 1973–1974.', '1973—1974年饥荒。')),
        CC(g('D', 'Debt, adjustment and stagnation.', '债务、结构调整与停滞。'), g('C', 'Held its own in the Agacher war.', '于阿加切尔战争中不落下风。'), OR, OR,
           g('D', 'A personal single-party regime.', '个人化之一党政权。'), g('D', 'Massacre of protesters in 1991.', '1991年屠杀抗议者。')),
        CC(OR, OR, OR, OR, g('B', 'A model transition to democracy.', '民主过渡之典范。'), OR),
        CC(g('C', 'Gold and cotton growth, deep poverty.', '黄金与棉花增长，贫困深重。'), g('D', 'Lost control of the north.', '丧失北部控制。'), g('B', 'Malian music\'s world fame.', '马里音乐享誉世界。'), OR,
           g('B', 'Two decades of elected government.', '二十年民选政府。'), OR),
        CC(g('D', 'Sanctions and war.', '制裁与战争。'), g('D', 'The north lost to rebels.', '北部沦于叛军。'), g('D', 'Timbuktu\'s shrines destroyed.', '廷巴克图圣陵遭毁。'), OR,
           g('D', 'A coup and a fragile interim.', '政变与脆弱之临时政府。'), g('D', 'Mass displacement in the north.', '北部大规模流离失所。')),
        CC(OR, g('D', 'Dependent on French and UN forces.', '依赖法军与联合国部队。'), OR, OR, g('C', 'An elected but weak government.', '民选然孱弱之政府。'),
           g('D', 'Massacres in the centre.', '中部屠杀。')),
        CC(g('C', 'Gold revenue; sanctions and blockades.', '黄金收入；制裁与封锁。'), g('D', 'Lost Kidal again in 2026.', '2026年再失基达尔。'), OR, OR, JUN,
           g('D', 'Massacres such as Moura (2022).', '穆拉（2022年）等屠杀。'))],
  BFA: [CC(g('D', 'A poor cotton and labour-export economy.', '贫穷之棉花与劳工输出经济。'), g('D', 'A minimal army.', '军力微弱。'), OR, OR,
           g('C', 'Single-party rule ended by strikes.', '一党统治终于罢工。'), OR),
        CC(g('D', 'Drought and dependence on aid.', '旱灾与依赖援助。'), OR, OR, OR, g('C', 'Mild army rule with a civilian interlude.', '温和军人统治，间有文官时期。'), g('D', 'Famine of the drought years.', '旱年饥荒。')),
        CC(g('D', 'Economic crisis and strikes.', '经济危机与罢工。'), OR, OR, OR, g('B', 'A rare contested election in the region.', '地区罕见之竞争性选举。'), OR),
        CC(OR, OR, OR, OR, JUN, OR),
        CC(g('C', 'Self-reliance drives and land reform.', '自力更生运动与土地改革。'), g('D', 'Defeated in the Agacher war.', '阿加切尔战争中失利。'), g('B', 'FESPACO and a new national identity.', '泛非电影节与新国家认同。'), OR,
           g('C', 'Mobilising but repressive revolutionary rule.', '动员有力然具压制之革命统治。'), g('B', 'Vaccination, literacy and women\'s rights.', '疫苗接种、扫盲与妇女权利。')),
        CC(OR, OR, OR, OR, g('D', 'Rule by purge and execution.', '以清洗与处决统治。'), OR),
        CC(g('C', 'Cotton and gold growth.', '棉花与黄金增长。'), OR, g('B', 'FESPACO, Africa\'s film capital.', '泛非电影节，非洲电影之都。'), OR,
           g('C', 'Stable but entrenched dominant-party rule.', '稳定然固化之一党独大统治。'), OR),
        CC(OR, OR, OR, OR, g('B', 'A civilian transition that resisted a coup.', '顶住政变之文职过渡。'), OR),
        CC(g('C', 'Gold exports amid insecurity.', '不安全中之黄金出口。'), g('D', 'Lost much territory to jihadists.', '大片国土落入圣战分子之手。'), OR, OR,
           g('C', 'Elected but overwhelmed by war.', '民选然为战争所困。'), g('D', 'Two million displaced.', '两百万人流离失所。')),
        CC(g('D', 'Blockaded towns and sanctions.', '城镇遭封锁与制裁。'), g('D', 'Half the country outside state control.', '半数国土不在国家控制之下。'), OR, OR, JUN,
           g('D', 'Massacres such as Barsalogho (2024).', '巴尔萨洛戈（2024年）等屠杀。'))],
  NER: [CC(g('C', 'Groundnuts, then uranium from 1971.', '花生，1971年起铀矿。'), g('D', 'A small army.', '军力薄弱。'), OR, OR, g('C', 'Single-party rule ended by famine.', '一党统治终于饥荒。'),
           g('D', 'Famine of 1973–1974.', '1973—1974年饥荒。')),
        CC(g('C', 'Uranium boom then bust.', '铀矿繁荣而后萧条。'), OR, OR, OR, JUN, OR),
        CC(g('D', 'Debt and adjustment.', '债务与结构调整。'), OR, OR, OR, g('D', 'Students shot; rebellion in the north.', '学生遭枪击；北部叛乱。'), OR),
        CC(g('D', 'Unpaid salaries and arrears.', '欠薪与拖欠。'), OR, OR, OR, g('C', 'A sovereign national conference.', '拥有主权之全国会议。'), OR),
        CC(g('D', 'Fiscal crisis and the CFA devaluation.', '财政危机与非洲法郎贬值。'), OR, OR, OR, g('D', 'Deadlock ending in a coup.', '僵局以政变告终。'), OR),
        CC(g('D', 'Aid cut after the coup.', '政变后援助被削减。'), OR, OR, OR, JUN, OR),
        CC(g('D', 'Food crisis of 2005.', '2005年粮食危机。'), OR, OR, OR, g('C', 'Elected governments under the MNSD.', '全国发展社会运动下之民选政府。'), OR),
        CC(OR, OR, OR, OR, g('D', 'A term extended by referendum.', '借公投延长任期。'), OR),
        CC(OR, OR, OR, OR, g('C', 'A junta that restored elections.', '恢复选举之军政府。'), OR),
        CC(g('C', 'Oil from 2011; uranium decline.', '2011年起产油；铀矿衰退。'), g('C', 'Held off Boko Haram with partners.', '与伙伴共同遏制博科圣地。'), OR, OR,
           g('C', 'Elected PNDS rule and a peaceful handover.', '民选之民主社会党统治与和平交权。'), OR),
        CC(g('C', 'Oil exports through Benin; sanctions.', '经贝宁之石油出口；制裁。'), g('D', 'Rising jihadist attacks.', '圣战袭击上升。'), OR, OR, JUN, OR)]}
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
BAD_ZH = [(r['ruler_id'], r['note_zh']) for r in d.t['rulers'] if r['polity_id'] in ALL and re.search(r'[A-Za-z]{4,}', re.sub(r'WorldStatesmen|enwiki|Cliopatria|AH', '', r['note_zh']))]
assert not BAD_ZH, BAD_ZH
for r in d.t['rulers']:
    if r['polity_id'] in ALL:
        assert not re.search(r'[A-Za-z]{4,}', re.sub(r'WorldStatesmen|enwiki|Cliopatria|AH', '', r['note_zh'])), (r['ruler_id'], r['note_zh'])
d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW, '| administrations', ADM)
