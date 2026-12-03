"""S102 — S3-G01-B13: the present-day states of East Asia: Democratic People's Republic of Korea, Republic of Korea,
People's Republic of China, Republic of China (Taiwan), Japan (from 1952), Mongolia (from 1990).
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S102-G01-B13.md. Template: changes/S101_G01_B12.py.

Polities (6): DPRK P01131, ROK P01132, PRC P01138, ROC (Taiwan) P01139, Japan P01127, Mongolia P01329. No new polities,
no span dates changed (all six starts confirmed: 1948, 1948, 1949, 1949, 1952, 1990). No rubric anchors.

Switches (recommendation first; see the report for the tests):
  D1 Area of the present-day states:
      'a' (DECIDED by Xuhui, 2026-11-10) published areas (Japan GSI less the Northern Territories, a paper claim; DPRK and Mongolia
          official figures; Taiwan MOI; ROK 99,720 km², CIA World Factbook, for every phase, since reclamation and resurveys do
          not change the controlled territory), Cliopatria only where the territory changed (PRC). Standards v1.38 §7b D14 (graded
          to the whole thousand km²: 99,720 -> 100 thousand -> C) and D15 (constant control, constant area).
    | 'b' Cliopatria polygons (gis) as in the earlier batches (Taiwan excepted: Cliopatria's 81,057 km² is more than twice the
          official 36,197): ROK 102,800–104,800 km², Area C throughout.
  D2 End of one-party rule in Taiwan:
      'a' 1987: martial law lifted (15 July 1987); the DPP (founded 1986) tolerated and new parties legal from 1989.
    | 'b' 1992: after the forced retirement of the 1947–1948 mainland legislators (1991) and the first full Legislative Yuan
          election (December 1992).
  D3 Government type of Mongolia and its ruler rows (Appendix B role rule):
      'a' semi-presidential republic 1990–2020 (president only), parliamentary republic from 2020 (the 2019 amendments in force,
          25 May 2020): +1 phase (2020–), prime ministers recorded from 2020.
    | 'b' semi-presidential throughout (president only).
    | 'c' parliamentary throughout (president + every prime minister since 1990).

Run from the repo root:  python changes/S102_G01_B13.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S102_{k}', 'a') for k in ('D1', 'D2', 'D3')}
OFF = SW['D1'] == 'a'                       # official areas
TW1 = {'a': 1987, 'b': 1992}[SW['D2']]       # end of one-party rule in Taiwan
MGOV = SW['D3']
d = Data('.', session='S102')
W = 'enwiki'
WS = 'enwiki;worldstatesmen'
PRK, KOR, PRC, ROCT, JPN, MNG = ('P01131', 'P01132', 'P01138', 'P01139', 'P01127', 'P01329')
EMPJ, ROC, MPR, TIB = ('P01032', 'P01062', 'P01092', 'P01063')
ALL = (PRK, KOR, PRC, ROCT, JPN, MNG)
T_A = ('Evidence tier A (I4 v1.24): contemporary records throughout.', '证据等级A（I4 v1.24）：全期有同时代记载。')

for args in [
        ('worldstatesmen', 'Ben Cahoon, WorldStatesmen.org: pages "China", "Taiwan", "Japan", "Korea (North)", "Korea (South)" and "Mongolia" (heads of state, party leaders, heads of government, chronologies)',
         'https://www.worldstatesmen.org/', '2026-11-10', 'Read through WebFetch extracts of the pages'),
        ('gsi_japan', 'Geospatial Information Authority of Japan, national land area survey (377,974.92 km² on 1 July 2019); Ministry of Foreign Affairs of Japan, area of the Northern Territories (5,003 km², 2022 survey)',
         'https://www.gsi.go.jp/kihonjohochousa/kihonjohochousa61012.html', '2026-11-10', 'Read through the search extracts of the GSI and MOFA pages'),
        ('molit_cadastral', 'Ministry of Land, Infrastructure and Transport of the Republic of Korea, Cadastral Statistics: 98,031 km² when first compiled (1970, derived from the 2020 report: 100,413 km², +2,382 since 1970), over 100,000 km² from July 2008, 99,617 km² (2004), 100,266 km² (2013), 100,459.9 km² (end of 2024)',
         'https://www.asiae.co.kr/en/article/2025033111005073814', '2026-11-10', 'Read through Asia Business Daily reports (2020, 2021, 2025), the Korea Times (2008) and Korea.net (2014)'),
        ('stat_japan', 'Statistics Bureau of Japan, Population Census (1960, 1970, 1990, 2010, 2015; the figures to 1970 exclude Okinawa)',
         'https://www.stat.go.jp/english/data/kokusei/2015/poj/pdf/2015ch01.pdf', '2026-11-10', 'Read through the census report extract and the enwiki census table'),
        ('worldbank_wdi', 'World Bank, World Development Indicators: Population, total (Republic of Korea, Mongolia)',
         'https://data.worldbank.org/indicator/SP.POP.TOTL', '2026-11-10', 'Read through FRED and other republications of the series'),
        ('dprk_census', 'Central Bureau of Statistics of the DPRK, censuses of 1993 (21,213,478) and 2008 (24,052,231; with the UNFPA); earlier figures from N. Eberstadt and J. Banister, The Population of North Korea (1992)',
         'https://en.wikipedia.org/wiki/2008_North_Korea_Census', '2026-11-10', 'Read through enwiki and UNFPA/PRB summaries'),
        ('cia_wfb', 'Central Intelligence Agency, The World Factbook, "Korea, South": area total 99,720 sq km (land 96,920, water 2,800)',
         'https://www.cia.gov/the-world-factbook/countries/korea-south/summaries', '2026-11-10', 'Read through the CIA page and its 2021–2023 archive copies'),
        ('dgbas', 'Directorate-General of Budget, Accounting and Statistics (Executive Yuan, Republic of China), year-end population: an all-time high of 23.6 million in December 2019',
         'https://www.ceicdata.com/en/indicator/taiwan/population', '2026-11-10', 'Read through the CEIC republication of the series'),
        ('nbs_china', 'National Bureau of Statistics of China, year-end population series (China Statistical Yearbook): 1,412.60 million in 2021 (the peak)',
         'https://www.stats.gov.cn/', '2026-11-10', 'Only the 2021 figure was checked in this session (through an NBS-sourced table); the other years are the NBS figures as given in enwiki')]:
    d.add_source(*args)

# ------------------------------------------------------------------ 1. enwiki titles, names
for pid, t in [(PRK, 'North Korea'), (KOR, 'South Korea'), (PRC, 'China'), (ROCT, 'Taiwan'), (JPN, 'Japan'), (MNG, 'Mongolia')]:
    d.set_polity(pid, enwiki=t, source=W)
NAMES = [(PRK, 'alternative', 'North Korea', '北朝鲜', '', '', 'Common English name', '英文通称'),
         (KOR, 'alternative', 'South Korea', '韩国', '', '', 'Common English name', '英文通称'),
         (PRC, 'alternative', 'China', '中国', '', '', 'Common name', '通称'),
         (ROCT, 'alternative', 'Taiwan', '台湾', '', '', 'Common name; the island and the polity', '通称；兼指岛屿与政权'),
         (ROCT, 'historiographic', 'Nationalist China', '国民党中国', 1949, 1971, 'Western usage while the ROC held China\'s UN seat', '中华民国据有中国联合国席位期间之西方用语'),
         (JPN, 'official', 'Japan', '日本国', '', '', 'Nihon-koku / Nippon-koku under the Constitution of Japan (1947)', '《日本国宪法》（1947年）所称之日本国')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans (dates confirmed; notes written, nominal years labelled)
d.set_span(PRK, 1, source=WS,
           note_en='From the proclamation of the Democratic People\'s Republic of Korea at Pyongyang (9 September 1948), after the Soviet occupation of northern Korea (1945–1948), whose Civil Administration and the Provisional People\'s Committee (1946) governed under Soviet authority (I2 T2). Chinese People\'s Volunteers stayed in the country 1950–1958. The state claims the whole peninsula; only the territory it governs is counted (§7b). ' + T_A[0],
           note_zh='自朝鲜民主主义人民共和国于平壤宣告成立（1948年9月9日）起；此前为苏军占领朝鲜北部（1945—1948年），其民政局与临时人民委员会（1946年）在苏联权力下施政（I2 T2）。中国人民志愿军1950—1958年驻朝。该国主张全半岛；仅计其实际统治之领土（§7b）。' + T_A[1])
d.set_span(KOR, 1, source=WS,
           note_en='From the proclamation of the Republic of Korea at Seoul (15 August 1948), after the United States Army Military Government in Korea (1945–1948, I2 T2); recognised by UN General Assembly Resolution 195 (December 1948). The constitution claims the legitimacy of the Provisional Government of the Republic of Korea (1919, in exile; not a polity here). One republic through the coups and constitutions of 1960, 1961, 1972, 1980 and 1987 (v1.9), which are phases. The state claims the whole peninsula; only the territory it governs is counted (§7b). ' + T_A[0],
           note_zh='自大韩民国于首尔宣告成立（1948年8月15日）起；此前为驻朝鲜美国陆军司令部军政厅（1945—1948年，I2 T2）；联合国大会第195号决议（1948年12月）予以承认。宪法自称承继大韩民国临时政府（1919年，流亡；此处不作政权）。1960、1961、1972、1980、1987年之政变与宪法均在同一共和国之内（v1.9），作为阶段。该国主张全半岛；仅计其实际统治之领土（§7b）。' + T_A[1])
d.set_span(PRC, 1, source=WS,
           note_en='From the proclamation of the People\'s Republic of China at Beijing (1 October 1949), after the Communist victory in the civil war; Hainan (1950) and Tibet (1951) brought under its rule. The Chinese Soviet Republic (1931–1937) and the Communist base areas before 1949 are not this polity (screening, G5). Hong Kong (1997) and Macau (1999) joined as special administrative regions. Taiwan, Penghu, Kinmen and Matsu remained under the Republic of China (P01139); the claim to them is not counted (§7b). ' + T_A[0],
           note_zh='自中华人民共和国于北京宣告成立（1949年10月1日）起，此前共产党赢得内战；海南（1950年）与西藏（1951年）纳入统治。中华苏维埃共和国（1931—1937年）与1949年前之根据地不属本政权（筛选，G5）。香港（1997年）与澳门（1999年）设特别行政区。台湾、澎湖、金门、马祖仍由中华民国（P01139）统治；对其之主张不计（§7b）。' + T_A[1])
d.set_span(ROCT, 1, source=WS,
           note_en='From the move of the government of the Republic of China to Taipei (7 December 1949; WorldStatesmen: Taiwan the seat from 8 December), after the loss of the mainland; the Republic on Taiwan is a polity of its own (Stage 2, lineage L0014). Holds Taiwan, Penghu, Kinmen, Matsu and some outlying islands (the Zhoushan and Dachen islands given up in 1950 and 1955); Taiwan had been taken over from Japan on 25 October 1945. Lost the Chinese seat at the United Nations in 1971 (Resolution 2758). Nominal start: 1912 (the Republic of China founded; the state claims continuity with P01062). ' + T_A[0],
           note_zh='自中华民国政府迁至台北（1949年12月7日；WorldStatesmen：12月8日起台湾为政府所在地）起，此前失去大陆；台湾之中华民国自成一政权（第2阶段，谱系L0014）。辖台湾、澎湖、金门、马祖及若干外岛（1950年弃舟山、1955年弃大陈）；台湾于1945年10月25日自日本接收。1971年失去联合国中国席位（第2758号决议）。名义起始：1912年（中华民国建立；该国自称与P01062一脉相承）。' + T_A[1])
d.set_span(JPN, 1, source=WS + ';gsi_japan',
           note_en='From the entry into force of the Treaty of San Francisco (28 April 1952), which ended the Allied occupation (1945–1952; I2 T2, standards I2); the Constitution of Japan had been in force since 3 May 1947. The Amami Islands (1953), the Bonin Islands (1968) and Okinawa (15 May 1972) returned from US administration; the Northern Territories (the southern Kurils, held by the Soviet Union and Russia since 1945) are a paper claim and not counted (§7b). Nominal start: 1947 (the Constitution of Japan, under the occupation). The Empire of Japan is P01032. ' + T_A[0],
           note_zh='自《旧金山和约》生效（1952年4月28日）起，盟军占领（1945—1952年；I2 T2，标准I2）结束；《日本国宪法》自1947年5月3日施行。奄美群岛（1953年）、小笠原群岛（1968年）与冲绳（1972年5月15日）自美国管治归还；北方领土（南千岛，1945年起为苏联及俄罗斯所据）为纸面主张，不计（§7b）。名义起始：1947年（占领下施行《日本国宪法》）。日本帝国为P01032。' + T_A[1])
d.set_span(MNG, 1, source=WS,
           note_en='From the constitutional amendments of May 1990, which deleted the leading role of the Mongolian People\'s Revolutionary Party and created the presidency and the State Little Khural (re-founded state, v1.20/v1.21, S60); first multiparty elections (July 1990); Punsalmaagiin Ochirbat elected president by the People\'s Great Khural (3 September 1990). The Constitution of Mongolia (in force 12 February 1992) renamed the state Mongolia, with a directly elected president and the unicameral State Great Khural: a new constitution of the same republic, a phase (v1.9). Nominal start: 1911 (the state dates its independence from the declaration of 29 December 1911; the Bogd Khanate is P01061). ' + T_A[0],
           note_zh='自1990年5月宪法修正（删除蒙古人民革命党之领导地位，设总统与国家小呼拉尔；依v1.20/v1.21为重建之国，S60）起；首次多党选举（1990年7月）；人民大呼拉尔选举彭萨勒玛·奥其尔巴特为总统（1990年9月3日）。《蒙古国宪法》（1992年2月12日施行）改国号为蒙古国，设直选总统与一院制国家大呼拉尔：同一共和国之新宪法，作为阶段（v1.9）。名义起始：1911年（该国以1911年12月29日宣布独立为独立之始；博克多汗国为P01061）。' + T_A[1])

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases):
    PH[pid] = d.rephase(pid, phases, source=W)

rp(PRK, [P(1948, 1953, 'Founding and the Korean War', '建国与朝鲜战争', 'Short phase: from the founding (1948) to the Korean Armistice Agreement (1953), a mandatory-length exception kept because the war years cannot share grades with the reconstruction: land reform, the invasion of the South (June 1950), the UN counter-offensive, the Chinese intervention and the bombing of the North.',
              '短阶段：自建国（1948年）至《朝鲜停战协定》（1953年），战争年份无法与重建时期共用一组评分：土地改革，进攻南方（1950年6月），联合国军反攻，中国参战与北方遭轰炸。'),
         P(1953, 1972, 'Reconstruction and Chollima', '重建与千里马运动', 'From the Korean Armistice Agreement (1953): Soviet and Chinese aid for reconstruction, the purge of the August faction (1956), collectivisation, the Chollima Movement (1958) and Juche, the withdrawal of the Chinese troops (1958) and the military build-up of the 1960s.',
              '自《朝鲜停战协定》（1953年）起：苏中援助重建，清洗“八月宗派”（1956年），农业集体化，千里马运动（1958年）与主体思想，中国军队撤离（1958年），1960年代军事建设。'),
         P(1972, 1994, 'Kim Il Sung\'s presidency', '金日成任国家主席时期', 'From the Socialist Constitution (1972), which made Kim Il Sung President: Juche as the state ideology, the debt default of the 1970s, Kim Jong Il named successor (1980), the Rangoon bombing (1983) and the loss of Soviet aid (1990–1991).',
              '自《社会主义宪法》（1972年）立金日成为国家主席起：主体思想为国家指导思想，1970年代债务违约，金正日确立为接班人（1980年），仰光爆炸事件（1983年），失去苏联援助（1990—1991年）。'),
         P(1994, 2011, 'Kim Jong Il and the Arduous March', '金正日与苦难的行军', 'From the death of Kim Il Sung (1994): the famine of 1994–1998, Kim Jong Il\'s rule through the National Defence Commission and Songun, the inter-Korean summit (2000) and the first nuclear test (2006).',
              '自金日成去世（1994年）起：1994—1998年饥荒，金正日经国防委员会与先军政治统治，朝韩首脑会晤（2000年），首次核试验（2006年）。'),
         P(2011, '', 'Kim Jong Un', '金正恩时期', 'From the death of Kim Jong Il (December 2011): Kim Jong Un\'s succession, the thermonuclear and ICBM tests (2017), the summits with South Korea and the United States (2018–2019) and the alliance with Russia (2024).',
              '自金正日去世（2011年12月）起：金正恩接班，氢弹与洲际导弹试验（2017年），与韩国、美国之首脑会晤（2018—2019年），与俄罗斯结盟（2024年）。')])

rp(KOR, [P(1948, 1960, 'First Republic', '第一共和国', 'From the founding (1948): Syngman Rhee\'s presidency, land reform (1950), the Korean War (1950–1953) and the US alliance, until the April Revolution (1960).',
              '自建国（1948年）起：李承晚任总统，土地改革（1950年），朝鲜战争（1950—1953年）与韩美同盟，至四一九革命（1960年）止。'),
         P(1960, 1961, 'Second Republic', '第二共和国', 'Short phase: a mandatory boundary (a change of government type). The parliamentary constitution of June 1960 under Prime Minister Chang Myon, from the April Revolution (1960) to the May 16 coup (1961).',
              '短阶段：强制分界（政体改变）。自四一九革命（1960年）至五一六军事政变（1961年），张勉总理之1960年6月议会制宪法。'),
         P(1961, 1963, 'Military junta', '军政时期', 'Short phase: a mandatory boundary (a change of government type). The Supreme Council for National Reconstruction under Park Chung Hee, from the May 16 coup (1961) to the Third Republic (December 1963); the first Five-Year Plan (1962).',
              '短阶段：强制分界（政体改变）。自五一六军事政变（1961年）至第三共和国（1963年12月），朴正熙领导国家再建最高会议；第一个五年计划（1962年）。'),
         P(1963, 1979, 'Park Chung Hee\'s Third and Fourth Republics', '朴正熙之第三、第四共和国', 'From the Third Republic (December 1963): export-led industrialisation, the normalisation treaty with Japan (1965), troops in Vietnam, the Yushin Constitution (1972) and the heavy and chemical industry drive, until Park\'s assassination (1979).',
              '自第三共和国（1963年12月）起：出口导向工业化，《韩日基本条约》（1965年），出兵越南，维新宪法（1972年）与重化工业推进，至朴正熙遇刺（1979年）止。'),
         P(1979, 1988, 'Chun Doo-hwan and the Fifth Republic', '全斗焕与第五共和国', 'From the assassination of Park Chung Hee and Chun Doo-hwan\'s coup (1979): the Gwangju Uprising (1980), the Fifth Republic (1981), growth and the June Democratic Struggle (1987), until the new constitution took effect (1988).',
              '自朴正熙遇刺与全斗焕政变（1979年）起：光州事件（1980年），第五共和国（1981年），经济增长与六月民主运动（1987年），至新宪法生效（1988年）止。'),
         P(1988, 1998, 'Democratic transition', '民主转型', 'From the Sixth Republic\'s constitution (1988): Roh Tae-woo and Kim Young-sam, the Seoul Olympics (1988), UN membership (1991), the OECD (1996) and the Asian financial crisis (1997).',
              '自第六共和国宪法（1988年）起：卢泰愚、金泳三执政，汉城奥运会（1988年），加入联合国（1991年）与经合组织（1996年），亚洲金融危机（1997年）。'),
         P(1998, '', 'Alternation of power and the high-technology economy', '政党轮替与高科技经济', 'From the first transfer of power to the opposition (Kim Dae-jung, 1998): the Sunshine Policy and the summit of 2000, recovery under the IMF programme, the Korean Wave, two presidential impeachments (2017, 2025) and the martial law crisis of December 2024.',
              '自政权首次和平转移至反对党（金大中，1998年）起：阳光政策与2000年首脑会晤，在国际货币基金组织方案下复苏，韩流，两位总统遭弹劾（2017、2025年），2024年12月戒严危机。')])

rp(PRC, [P(1949, 1958, 'Founding and the first Five-Year Plan', '建国与第一个五年计划', 'From the founding (1949): land reform, the Korean War, the first Five-Year Plan with Soviet aid (1953–1957), the constitution of 1954 and the socialist transformation of industry and agriculture (1956).',
              '自建国（1949年）起：土地改革，抗美援朝，苏援下之第一个五年计划（1953—1957年），1954年宪法，工商业与农业社会主义改造（1956年）。'),
         P(1958, 1966, 'Great Leap Forward and readjustment', '大跃进与调整', 'Short phase: a rare short phase (§1a Ph5 v1.37); the Great Leap, the famine and the readjustment form a period of their own between the first Five-Year Plan and the Cultural Revolution. From the Great Leap Forward (1958): the people\'s communes, the Great Chinese Famine (1959–1961), the Sino-Soviet split, the Sino-Indian War (1962) and the first atomic bomb (1964).',
              '短阶段：罕见短阶段（§1a Ph5 v1.37）；大跃进、饥荒与调整自成一期，介于第一个五年计划与文化大革命之间。自大跃进（1958年）起：人民公社，三年大饥荒（1959—1961年），中苏分裂，中印战争（1962年），首颗原子弹（1964年）。'),
         P(1966, 1976, 'Cultural Revolution', '文化大革命', 'From the Cultural Revolution (1966): the Red Guards and the purges, the clash with the Soviet Union (1969), the UN seat (1971) and Nixon\'s visit (1972), until Mao\'s death and the arrest of the Gang of Four (1976).',
              '自文化大革命（1966年）起：红卫兵与清洗，中苏边界冲突（1969年），恢复联合国席位（1971年）与尼克松访华（1972年），至毛泽东去世与逮捕“四人帮”（1976年）止。'),
         P(1976, 1992, 'Reform and opening', '改革开放', 'From Hua Guofeng\'s succession and the arrest of the Gang of Four (1976): the Third Plenum (1978) and Deng Xiaoping\'s leadership, decollectivisation and the special economic zones, the constitution of 1982 and the Tiananmen Square protests (1989).',
              '自华国锋接任与逮捕“四人帮”（1976年）起：十一届三中全会（1978年）与邓小平主政，包产到户与经济特区，1982年宪法，1989年天安门事件。'),
         P(1992, 2012, 'Socialist market economy', '社会主义市场经济', 'From Deng Xiaoping\'s southern tour (1992): the socialist market economy, Hong Kong (1997) and Macau (1999), WTO accession (2001), the Beijing Olympics (2008) and China as the second-largest economy (2010).',
              '自邓小平南方谈话（1992年）起：社会主义市场经济，香港（1997年）与澳门（1999年）回归，加入世界贸易组织（2001年），北京奥运会（2008年），成为第二大经济体（2010年）。'),
         P(2012, '', 'Xi Jinping era', '习近平时期', 'From Xi Jinping\'s election as General Secretary (2012): the anti-corruption campaign, the Belt and Road Initiative (2013), the end of presidential term limits (2018), COVID-19 (2019–2022) and the declining population (from 2022).',
              '自习近平当选总书记（2012年）起：反腐运动，“一带一路”倡议（2013年），取消国家主席任期限制（2018年），新冠疫情（2019—2022年），人口开始减少（2022年起）。')])

TWP = [P(1949, 1972, 'Chiang Kai-shek on Taiwan', '蒋介石治台时期', 'From the move of the government to Taipei (1949): martial law (from May 1949), land reform, US aid and the mutual defence treaty (1954), the Taiwan Strait crises (1954–1955, 1958), export processing zones (1966), until the loss of the UN seat (1971) and Chiang Ching-kuo\'s premiership (1972).',
        '自政府迁台（1949年）起：戒严（1949年5月起），土地改革，美援与《中美共同防御条约》（1954年），台海危机（1954—1955年、1958年），加工出口区（1966年），至失去联合国席位（1971年）与蒋经国任行政院长（1972年）止。')]
if TW1 == 1987:
    TWP += [P(1972, 1987, 'Chiang Ching-kuo and industrial upgrading', '蒋经国与产业升级', 'From Chiang Ching-kuo\'s premiership (1972): the Ten Major Construction Projects, the end of US recognition (1979), the Kaohsiung Incident (1979), the Hsinchu Science Park (1980) and the founding of the DPP (1986), until martial law was lifted (1987).',
                '自蒋经国任行政院长（1972年）起：十大建设，美国断交（1979年），美丽岛事件（1979年），新竹科学园区（1980年），民进党成立（1986年），至解除戒严（1987年）止。'),
            P(1987, 2000, 'Democratisation under Lee Teng-hui', '李登辉时期之民主化', 'From the lifting of martial law (1987): Lee Teng-hui\'s presidency (1988), the Additional Articles of the Constitution (1991), the full Legislative Yuan election (1992), national health insurance (1995) and the first direct presidential election (1996).',
                '自解除戒严（1987年）起：李登辉任总统（1988年），《宪法增修条文》（1991年），立法院全面改选（1992年），全民健康保险（1995年），首次总统直选（1996年）。')]
else:
    TWP += [P(1972, 1992, 'Chiang Ching-kuo and the end of martial law', '蒋经国与解除戒严', 'From Chiang Ching-kuo\'s premiership (1972): the Ten Major Construction Projects, the end of US recognition (1979), the Kaohsiung Incident (1979), the Hsinchu Science Park (1980), the DPP (1986), the lifting of martial law (1987) and Lee Teng-hui\'s presidency (1988), until the first full Legislative Yuan election (1992).',
                '自蒋经国任行政院长（1972年）起：十大建设，美国断交（1979年），美丽岛事件（1979年），新竹科学园区（1980年），民进党（1986年），解除戒严（1987年），李登辉任总统（1988年），至立法院全面改选（1992年）止。'),
            P(1992, 2000, 'Democratisation under Lee Teng-hui', '李登辉时期之民主化', 'Short phase: a mandatory boundary (a change of government type). From the first full Legislative Yuan election (1992): national health insurance (1995) and the first direct presidential election (1996).',
                '短阶段：强制分界（政体改变）。自立法院全面改选（1992年）起：全民健康保险（1995年），首次总统直选（1996年）。')]
TWP += [P(2000, '', 'Alternation of parties', '政党轮替', 'From the first transfer of power to the opposition (Chen Shui-bian, 2000): the DPP and KMT presidencies, the semiconductor industry led by TSMC, the Sunflower Movement (2014) and rising pressure from the People\'s Republic.',
            '自政权首次转移至反对党（陈水扁，2000年）起：民进党与国民党轮流执政，以台积电为首之半导体产业，太阳花学运（2014年），来自中华人民共和国之压力上升。')]
rp(ROCT, TWP)

rp(JPN, [P(1952, 1960, 'Restored sovereignty and the 1955 System', '恢复主权与五五年体制', 'Short phase: a rare short phase (§1a Ph5 v1.37), the years of restored sovereignty and recovery that historiography closes with the security-treaty crisis of 1960. From the end of the occupation (1952): the Self-Defence Forces (1954), the Liberal Democratic Party and the 1955 System, UN membership (1956) and recovery to pre-war output, until the revised security treaty (1960).',
              '短阶段：罕见短阶段（§1a Ph5 v1.37），恢复主权与复兴之年代，史学以1960年安保危机为其终点。自占领结束（1952年）起：自卫队（1954年），自民党与五五年体制，加入联合国（1956年），经济恢复至战前水平，至新日美安保条约（1960年）止。'),
         P(1960, 1972, 'High economic growth', '经济高速增长期', 'From the revised security treaty and the Anpo protests (1960): the Income Doubling Plan, the Tokyo Olympics and the Shinkansen (1964), the treaty with South Korea (1965) and Japan as the second-largest economy (1968), until the reversion of Okinawa (1972).',
              '自新日美安保条约与安保斗争（1960年）起：国民收入倍增计划，东京奥运会与新干线（1964年），《日韩基本条约》（1965年），成为第二大经济体（1968年），至冲绳归还（1972年）止。'),
         P(1972, 1989, 'Stable growth and the bubble economy', '稳定增长与泡沫经济', 'From the reversion of Okinawa and normalisation with China (1972): the oil shocks, export leadership in cars and electronics, the Plaza Accord (1985) and the asset bubble, until the end of the Shōwa era (1989).',
              '自冲绳归还与中日邦交正常化（1972年）起：石油危机，汽车与电子产品出口领先，《广场协议》（1985年）与资产泡沫，至昭和时代结束（1989年）止。'),
         P(1989, 2012, 'Heisei recession and political realignment', '平成萧条与政治重组', 'From the start of the Heisei era (1989): the collapse of the bubble (1991), the end of the 1955 System (1993), the Great Hanshin earthquake (1995), Koizumi\'s reforms, the DPJ governments (2009–2012) and the Tōhoku earthquake and tsunami (2011).',
              '自平成时代开始（1989年）起：泡沫破裂（1991年），五五年体制终结（1993年），阪神大地震（1995年），小泉改革，民主党政府（2009—2012年），东日本大地震（2011年）。'),
         P(2012, '', 'Abenomics and after', '安倍经济学及其后', 'From Abe Shinzō\'s return and Abenomics (2012): collective self-defence legislation (2015), the abdication of Akihito and the Reiwa era (2019), the Tokyo Olympics (2021) and the defence build-up from 2022.',
              '自安倍晋三再度执政与安倍经济学（2012年）起：集体自卫权立法（2015年），明仁退位与令和时代（2019年），东京奥运会（2021年），2022年起扩充防卫。')])

MP = [P(1990, 1992, 'Democratic transition', '民主转型', 'Short phase: a rare short phase (§1a Ph5 v1.37). The transitional order of the May 1990 amendments, with the State Little Khural and the first coalition governments, from the democratic revolution (1990) to the Constitution of Mongolia (1992); historiography treats 1990–1992 as the transition.',
      '短阶段：罕见短阶段（§1a Ph5 v1.37）。1990年5月修正案之过渡体制，国家小呼拉尔与首届联合政府，自民主革命（1990年）至《蒙古国宪法》（1992年）；史学以1990—1992年为转型期。'),
      P(1992, 2009, 'Constitution of 1992 and market reform', '1992年宪法与市场改革', 'From the Constitution of Mongolia (1992): privatisation and the collapse of Soviet aid, the Democratic Union governments (1996–2000), alternating MPRP and Democratic coalitions and the 2008 riots.',
          '自《蒙古国宪法》（1992年）起：私有化与苏联援助中断，民主联盟执政（1996—2000年），人民革命党与民主党联盟交替，2008年骚乱。')]
if MGOV == 'a':
    MP += [P(2009, 2020, 'Mining boom', '矿业繁荣', 'From Elbegdorj\'s presidency and the Oyu Tolgoi investment agreement (2009): the mining boom (growth of 17% in 2011), the debt crisis and IMF programme (2017) and the constitutional amendments of 2019, until they took effect (2020).',
               '自额勒贝格道尔吉任总统与奥尤陶勒盖投资协议（2009年）起：矿业繁荣（2011年增长17%），债务危机与国际货币基金组织方案（2017年），2019年宪法修正，至其生效（2020年）止。'),
           P(2020, '', 'Parliamentary government', '议会制政府', 'Short phase: a mandatory boundary (a change of government type). From the 2019 amendments in force (May 2020), which strengthened the prime minister and limited the president to one six-year term: COVID-19, the enlarged State Great Khural (2024) and the change of prime ministers in 2025–2026.',
               '短阶段：强制分界（政体改变）。自2019年修正案生效（2020年5月）起，加强总理权力、总统限一届六年：新冠疫情，扩大国家大呼拉尔（2024年），2025—2026年总理更迭。')]
else:
    MP += [P(2009, '', 'Mining boom and after', '矿业繁荣及其后', 'From Elbegdorj\'s presidency and the Oyu Tolgoi investment agreement (2009): the mining boom (growth of 17% in 2011), the debt crisis and IMF programme (2017), the constitutional amendments of 2019 and COVID-19.',
               '自额勒贝格道尔吉任总统与奥尤陶勒盖投资协议（2009年）起：矿业繁荣（2011年增长17%），债务危机与国际货币基金组织方案（2017年），2019年宪法修正，新冠疫情。')]
rp(MNG, MP)

# ------------------------------------------------------------------ 4. RULERS (enwiki ruler lists; WorldStatesmen for every date; about 55 minutes)
def R(rid, **f):
    d.set_ruler(rid, source=f.pop('source', WS), **f)
def add(pid, en, zh, s='', e='', title='title.president', role='head_of_state', cert='', alt_en='', alt_zh='', nen='', nzh='', src=WS, acting=False):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, certainty=cert,
                       alt_name_en=alt_en, alt_name_zh=alt_zh or (zh if alt_en else ''), note_en=nen, note_zh=nzh, source=src,
                       is_acting='true' if acting else 'false')
def ok(rid):
    R(rid, reason='checked against the enwiki list and WorldStatesmen')
def rows_of(pid):
    return [r['ruler_id'] for r in sorted(d.rulers(pid), key=lambda r: (int(r['start'] or 0), r['ruler_id']))]
for tid, en, zh, nen, nzh in [
        ('title.chairman_of_the_central_peoples_government', 'Chairman of the Central People\'s Government', '中央人民政府主席', 'Head of state of the People\'s Republic of China 1949–1954', '中华人民共和国1949—1954年之国家元首'),
        ('title.paramount_leader', 'Paramount leader', '最高领导人', 'Informal title of the leader of the People\'s Republic who held power above the formal offices (Deng Xiaoping)', '凌驾于正式职务之上之中华人民共和国领导人之非正式称谓（邓小平）'),
        ('title.chairman_of_wpk', 'Chairman of the WPK', '劳动党委员长', 'Chairman of the Central Committee of the Workers\' Party of (North) Korea (1946–1966) and Chairman of the WPK (2016–2021)', '（北）朝鲜劳动党中央委员会委员长（1946—1966年）及劳动党委员长（2016—2021年）'),
        ('title.first_secretary_of_wpk', 'First Secretary of the WPK', '劳动党第一书记', 'Kim Jong Un\'s party title 2012–2016', '金正恩2012—2016年之党内职务'),
        ('title.president_of_the_presidium_of_the_spa', 'President of the Presidium of the SPA', '最高人民会议常任委员会委员长', 'Nominal head of state of North Korea 1998–2019 (receives foreign envoys)', '朝鲜1998—2019年之名义国家元首（接受外国使节国书）'),
        ('title.chairman_of_the_kuomintang', 'Chairman of the Kuomintang', '中国国民党主席', 'Party leader of the KMT from 1975', '1975年起国民党之党魁'),
        ('title.president_of_the_executive_yuan', 'President of the Executive Yuan', '行政院院长', 'Head of government (premier) of the Republic of China', '中华民国政府首脑（阁揆）'),
        ('title.chairman_of_the_scnr', 'Chairman of the SCNR', '国家再建最高会议议长', 'Chairman of the Supreme Council for National Reconstruction, South Korea\'s military junta (1961–1963)', '韩国军政府国家再建最高会议之议长（1961—1963年）')]:
    d.add_term('titles', id=tid, en=en, zh=zh, gender='n', note_en=nen, note_zh=nzh, source=W)

# --- Democratic People's Republic of Korea (enwiki "List of leaders of North Korea", "Premier of North Korea"; WorldStatesmen)
ok('R021047'); ok('R021049'); ok('R021050'); ok('R021051'); ok('R021054')
R('R021047', note_en='Chairman of the Standing Committee of the Supreme People\'s Assembly, the formal head of state, 9 September 1948 – 20 September 1957', note_zh='最高人民会议常任委员会委员长，名义国家元首，1948年9月9日至1957年9月20日', reason='WorldStatesmen dates')
R('R021048', title_id='title.chairman_of_wpk', start=1949, end=1966, note_en='Chairman of the Central Committee of the Workers\' Party of Korea from the merger of the northern and southern parties (30 June 1949) to 11 October 1966; premier 1948–1972', note_zh='南北劳动党合并（1949年6月30日）起任朝鲜劳动党中央委员会委员长，至1966年10月11日；1948—1972年任内阁首相', reason='title and dates: WPK chairman 1949–1966 (WorldStatesmen; enwiki), not General Secretary of the Communist Party of Korea')
add(PRK, 'Kim Tu-bong', '金枓奉', 1948, 1949, 'title.chairman_of_wpk', 'party_leader', nen='Chairman of the Workers\' Party of North Korea (28 August 1946 – 30 June 1949), with Kim Il Sung as vice-chairman and the real leader', nzh='北朝鲜劳动党委员长（1946年8月28日至1949年6月30日），金日成为副委员长与实际领导人')
R('R021052', role='effective_ruler', start=1994, end=2011, note_en='Supreme leader after Kim Il Sung\'s death (8 July 1994) until his own (17 December 2011); Chairman of the National Defence Commission from 9 April 1993, "the highest post of the state" under the 1998 constitution; the presidency left vacant 1994–1998', note_zh='金日成去世（1994年7月8日）后为最高领导人，至其去世（2011年12月17日）；1993年4月9日起任国防委员会委员长，1998年宪法称之为“国家最高职务”；1994—1998年国家主席空缺', reason='one effective-ruler row for 1994–2011 (WorldStatesmen: de facto ruler; NDC chairman from 1993)')
d.delete_ruler('R021056', reason='merged into R021052 (Kim Jong Il effective ruler 1994–2011)', source=WS)
d.delete_ruler('R021053', reason='Yang Hyong-sop chaired the SPA Standing Committee; the presidency was vacant 1994–1998 (WorldStatesmen; enwiki "List of heads of state of North Korea")', source=WS)
R('R021055', title_id='title.president_of_the_presidium_of_the_spa', end=2019, note_en='President of the Presidium of the Supreme People\'s Assembly, 5 September 1998 – 11 April 2019: the nominal head of state who received foreign envoys', note_zh='最高人民会议常任委员会委员长，1998年9月5日至2019年4月11日：接受外国使节国书之名义国家元首', reason='WorldStatesmen dates; one row to 2019')
d.delete_ruler('R021057', reason='duplicate of R021055 (Kim Yong-nam 1998–2019)', source=WS)
R('R021058', title_id='title.first_secretary_of_wpk', start=2012, end=2016, note_en='First Secretary of the WPK, 11 April 2012 – 9 May 2016', note_zh='劳动党第一书记，2012年4月11日至2016年5月9日', reason='WorldStatesmen: first secretary, chairman from 2016, general secretary from 2021')
add(PRK, 'Kim Jong Un', '金正恩', 2016, 2021, 'title.chairman_of_wpk', 'party_leader', nen='Chairman of the WPK, 9 May 2016 – 10 January 2021', nzh='劳动党委员长，2016年5月9日至2021年1月10日')
add(PRK, 'Kim Jong Un', '金正恩', 2021, '', 'title.general_secretary_of_wpk', 'party_leader', nen='General Secretary of the WPK from 10 January 2021', nzh='2021年1月10日起任劳动党总书记')
R('R021059', start=2019, note_en='Chairman (from 2021 in English "President") of the State Affairs Commission from 29 June 2016; head of state under the amendment of 29 August 2019, which made him the representative of the state (WorldStatesmen)', note_zh='2016年6月29日起任国务委员长；2019年8月29日修宪使其代表国家，成为国家元首（WorldStatesmen）', reason='head of state from 2019 (WorldStatesmen); his rule from 2011 is the effective-ruler row')
add(PRK, 'Kim Jong Un', '金正恩', 2011, '', 'title.supreme_leader', 'effective_ruler', nen='Supreme leader from his father\'s death (17 December 2011); Supreme Commander of the Korean People\'s Army from 30 December 2011, First Chairman of the National Defence Commission 2012–2016', nzh='其父去世（2011年12月17日）起为最高领导人；2011年12月30日起任朝鲜人民军最高司令官，2012—2016年任国防委员会第一委员长')
PREM = 'title.premier'
for en, zh, s, e, nen, nzh in [('Kim Il Sung', '金日成', 1948, 1972, 'Premier of the Cabinet, 9 September 1948 – 28 December 1972', '内阁首相，1948年9月9日至1972年12月28日'),
                               ('Kim Il', '金一', 1972, 1976, '', ''), ('Pak Song-chol', '朴成哲', 1976, 1977, '', ''), ('Ri Jong-ok', '李钟玉', 1977, 1984, '', ''),
                               ('Kang Song-san', '姜成山', 1984, 1986, '', ''), ('Ri Kun-mo', '李根模', 1986, 1988, '', ''), ('Yon Hyong-muk', '延亨默', 1988, 1992, '', ''),
                               ('Kang Song-san', '姜成山', 1992, 1997, '', ''), ('Hong Song-nam', '洪成南', 1997, 2003, 'Acting until 5 September 1998', '至1998年9月5日为代理'),
                               ('Pak Pong-ju', '朴凤柱', 2003, 2007, '', ''), ('Kim Yong-il', '金英逸', 2007, 2010, '', ''), ('Choe Yong-rim', '崔永林', 2010, 2013, '', ''),
                               ('Pak Pong-ju', '朴凤柱', 2013, 2019, '', ''), ('Kim Jae-ryong', '金才龙', 2019, 2020, '', ''), ('Kim Tok-hun', '金德训', 2020, 2024, '', ''),
                               ('Pak Thae-song', '朴泰成', 2024, '', '', '')]:
    add(PRK, en, zh, s, e, PREM, 'head_of_government', nen=nen, nzh=nzh)

# --- Republic of Korea (enwiki "List of presidents of South Korea"; WorldStatesmen)
for rid in rows_of(KOR):
    ok(rid)
R('R021060', alt_name_en='Syngman Rhee', alt_name_zh='李承晚', note_en='President 24 July 1948 – resignation 26 April 1960 (left office 3 May)', note_zh='1948年7月24日就任总统，1960年4月26日辞职（5月3日离任）', reason='enwiki order of names kept (family name first); WorldStatesmen dates')
R('R021061', is_acting='true', note_en='Acting president April–June and June–August 1960 (and prime minister June–August); Kwak Sang-hoon (15–23 June) and Baek Nak-jun (8–13 August) also acted briefly', note_zh='1960年4—6月及6—8月代理总统（6—8月兼任国务总理）；郭尚勋（6月15—23日）与白乐濬（8月8—13日）亦曾短暂代理', reason='acting (WorldStatesmen)')
R('R021063', note_en='Acting president from 24 March 1962, elected December 1963; assassinated 26 October 1979', note_zh='1962年3月24日起代理总统，1963年12月当选；1979年10月26日遇刺', reason='WorldStatesmen')
R('R021064', note_en='Acting president from 26 October 1979, elected 6 December 1979; resigned 16 August 1980 under the military; Park Choong-hoon acted until 1 September', note_zh='1979年10月26日起代理总统，12月6日当选；1980年8月16日在军方压力下辞职；朴忠勋代理至9月1日', reason='WorldStatesmen')
for rid in ('R021070', 'R021073', 'R021076', 'R021077', 'R021078'):
    R(rid, is_acting='true', reason='acting president (WorldStatesmen)')
R('R021077', start=2025, end=2025, note_en='Acting president 24 March – 1 May 2025 (second time; his first term, 14–27 December 2024, was under a month and has no row, A.3)', note_zh='2025年3月24日至5月1日第二次代理总统（首次为2024年12月14—27日，不足一个月，不另立行，A.3）', reason='WorldStatesmen')
# Han Duck-soo's first acting term (14–27 December 2024) is under a month: omitted (A.3), named in the note of R021077.
add(KOR, 'Park Chung Hee', '朴正熙', 1961, 1963, 'title.chairman_of_the_scnr', 'effective_ruler', nen='Leader of the May 16 coup (1961); vice-chairman and from 3 July 1961 chairman of the Supreme Council for National Reconstruction, until the Third Republic (17 December 1963)', nzh='五一六政变（1961年）领导者；国家再建最高会议副议长，1961年7月3日起任议长，至第三共和国（1963年12月17日）')
add(KOR, 'Chun Doo-hwan', '全斗焕', 1979, 1980, 'title.military_leader', 'effective_ruler', nen='Took control of the army in the coup of 12 December 1979 and of the state after the coup of 17 May 1980 (chairman of the standing committee of the Special Committee for National Security Measures), until he became president (1 September 1980)', nzh='以1979年12月12日政变掌控军队，1980年5月17日政变后掌控国家（国家保卫非常对策委员会常任委员长），至就任总统（1980年9月1日）')
add(KOR, 'Chang Myon', '张勉', 1960, 1961, 'title.prime_minister', 'head_of_government', alt_en='John Chang', nen='Prime minister of the Second Republic, 18 August 1960 – 18 May 1961, the head of the parliamentary government', nzh='第二共和国国务总理，1960年8月18日至1961年5月18日，议会制政府首脑')

# --- People's Republic of China (enwiki "List of state representatives of the PRC", "Premier of China", "Leader of the CCP"; WorldStatesmen)
for rid in rows_of(PRC):
    ok(rid)
R('R021167', title_id='title.chairman_of_the_central_peoples_government', end=1954, note_en='Chairman of the Central People\'s Government, 1 October 1949 – 27 September 1954', note_zh='中央人民政府主席，1949年10月1日至1954年9月27日', reason='title at the time (WorldStatesmen)')
add(PRC, 'Mao Zedong', '毛泽东', 1954, 1959, 'title.president_guojiazhuxi', nen='Chairman of the People\'s Republic of China, 27 September 1954 – 27 April 1959', nzh='中华人民共和国主席，1954年9月27日至1959年4月27日')
R('R021168', note_en='Chairman of the Central Committee from 1943 to his death (9 September 1976)', note_zh='1943年起任中央委员会主席，至去世（1976年9月9日）', reason='WorldStatesmen')
R('R021169', note_en='Chairman of the People\'s Republic, 27 April 1959 – removed 31 October 1968', note_zh='国家主席，1959年4月27日至1968年10月31日被撤职', reason='WorldStatesmen')
R('R021170', start=1968, is_acting='true', note_en='Acting chairman from 31 October 1968 (jointly with Soong Ching-ling until 24 February 1972) to 17 January 1975, when the office was abolished', note_zh='1968年10月31日起代理国家主席（至1972年2月24日与宋庆龄共同代理），至1975年1月17日该职废除', reason='acting (WorldStatesmen; enwiki)')
R('R021172', is_acting='true', note_en='Acting chairwoman of the NPC Standing Committee as first vice-chairwoman, 6 July 1976 – 5 March 1978 (enwiki); WorldStatesmen lists the office as vacant, with the vice-chairmen acting together', note_zh='以第一副委员长身份代理全国人大常委会委员长，1976年7月6日至1978年3月5日（英文维基）；WorldStatesmen作空缺，诸副委员长共同代行', reason='acting')
R('R021175', title_id='title.chairman_of_ccp', end=1982, note_en='Chairman of the Central Committee, 29 June 1981 – 12 September 1982, when the office was abolished; General Secretary from 1980 (top post from 1982)', note_zh='中央委员会主席，1981年6月29日至1982年9月12日该职废除；1980年起任总书记（1982年起为最高职务）', reason='title at the time (WorldStatesmen)')
add(PRC, 'Hu Yaobang', '胡耀邦', 1982, 1987, 'title.general_secretary_of_ccp', 'party_leader', nen='General Secretary as the top party post, 12 September 1982 – 16 January 1987', nzh='总书记为党内最高职务，1982年9月12日至1987年1月16日')
R('R021176', title_id='title.paramount_leader', start=1978, end=1989, note_en='Paramount leader from the Third Plenum (December 1978); Chairman of the Central Military Commission 1981–1989 (state commission to 1990); held no top post after 1989 and kept great influence until about 1992', note_zh='十一届三中全会（1978年12月）起为最高领导人；1981—1989年任中央军委主席（国家军委至1990年）；1989年后无最高职务，影响力延至约1992年', reason='enwiki "Paramount leader"; WorldStatesmen: paramount leader from 1978')
R('R021173', note_en='Acting chairman from Mao\'s death (9 September 1976), confirmed 9 October 1976; replaced 29 June 1981', note_zh='毛泽东去世（1976年9月9日）起代理主席，1976年10月9日正式就任；1981年6月29日被取代', reason='WorldStatesmen')
add(PRC, 'Soong Ching-ling', '宋庆龄', 1968, 1972, 'title.president_guojiazhuxi', acting=True, nen='Acting chairwoman with Dong Biwu, 31 October 1968 – 24 February 1972', nzh='与董必武共同代理国家主席，1968年10月31日至1972年2月24日')
for en, zh, s, e, nen, nzh in [('Zhou Enlai', '周恩来', 1949, 1976, 'Premier of the Government Administration Council, then (from 1954) of the State Council, to his death (8 January 1976)', '政务院总理，1954年起国务院总理，至去世（1976年1月8日）'),
                               ('Hua Guofeng', '华国锋', 1976, 1980, 'Acting from 2 February 1976, confirmed 7 April 1976', '1976年2月2日起代理，4月7日正式就任'),
                               ('Zhao Ziyang', '赵紫阳', 1980, 1987, '', ''), ('Li Peng', '李鹏', 1987, 1998, 'Acting until 9 April 1988', '至1988年4月9日为代理'),
                               ('Zhu Rongji', '朱镕基', 1998, 2003, '', ''), ('Wen Jiabao', '温家宝', 2003, 2013, '', ''), ('Li Keqiang', '李克强', 2013, 2023, '', ''),
                               ('Li Qiang', '李强', 2023, '', '', '')]:
    add(PRC, en, zh, s, e, PREM, 'head_of_government', nen=nen, nzh=nzh)

# --- Republic of China (Taiwan) (enwiki "President of the Republic of China", "Premier of the Republic of China"; WorldStatesmen)
for rid in rows_of(ROCT):
    ok(rid)
R('R021186', start=1950, note_en='President from 20 May 1948; retired 21 January 1949 and resumed office in Taipei on 1 March 1950, to his death (5 April 1975)', note_zh='1948年5月20日就任总统；1949年1月21日引退，1950年3月1日于台北复职，至去世（1975年4月5日）', reason='WorldStatesmen: Li Zongren acting 1949–1950')
add(ROCT, 'Li Zongren', '李宗仁', 1949, 1950, acting=True, nen='Acting president from 21 January 1949 to 1 March 1950; in the United States from 20 November 1949, so he never governed from Taiwan', nzh='1949年1月21日至1950年3月1日代理总统；1949年11月20日起身在美国，未曾在台湾执政')
add(ROCT, 'Chiang Kai-shek', '蒋介石', 1949, 1975, 'title.director_general_of_the_kuomintang', 'party_leader', nen='Director-General of the Kuomintang from 1938 to his death (1975); the party leader of the one-party state on Taiwan', nzh='1938年起任国民党总裁，至去世（1975年）；台湾一党体制下之党魁')
add(ROCT, 'Chiang Ching-kuo', '蒋经国', 1975, 1988, 'title.chairman_of_the_kuomintang', 'party_leader', nen='Chairman of the Kuomintang from April 1975 to his death (13 January 1988)', nzh='1975年4月起任国民党主席，至去世（1988年1月13日）')
add(ROCT, 'Chiang Ching-kuo', '蒋经国', 1972, 1978, 'title.president_of_the_executive_yuan', 'effective_ruler', nen='Effective ruler as premier (from 1 June 1972) while his father was ill and under President Yen Chia-kan (1975–1978), until he became president (20 May 1978)', nzh='以行政院长身份（1972年6月1日起）主政，时其父病重，严家淦任总统期间（1975—1978年）亦然，至其就任总统（1978年5月20日）')
for en, zh, s, e, alt in [('Yen Hsi-shan', '阎锡山', 1949, 1950, 'Yan Xishan'), ('Chen Cheng', '陈诚', 1950, 1954, ''), ('Yu Hung-chun', '俞鸿钧', 1954, 1958, ''),
                          ('Chen Cheng', '陈诚', 1958, 1963, ''), ('Yen Chia-kan', '严家淦', 1963, 1972, 'C. K. Yen'), ('Chiang Ching-kuo', '蒋经国', 1972, 1978, ''),
                          ('Sun Yun-suan', '孙运璿', 1978, 1984, ''), ('Yu Kuo-hwa', '俞国华', 1984, 1989, '')] + ([('Lee Huan', '李焕', 1989, 1990, ''), ('Hau Pei-tsun', '郝柏村', 1990, 1993, '')] if TW1 == 1992 else []):
    if e <= TW1 or s < TW1:
        add(ROCT, en, zh, s, e, 'title.president_of_the_executive_yuan', 'head_of_government', alt_en=alt)

# --- Japan (enwiki "List of prime ministers of Japan"; WorldStatesmen; names in family-name order as for the Empire of Japan, S101)
for rid in rows_of(JPN):
    ok(rid)
JN = {'R020975': 'Yoshida Shigeru', 'R020976': 'Hatoyama Ichirō', 'R020977': 'Ishibashi Tanzan', 'R020978': 'Kishi Nobusuke', 'R020979': 'Ikeda Hayato',
      'R020980': 'Satō Eisaku', 'R020981': 'Tanaka Kakuei', 'R020982': 'Miki Takeo', 'R020983': 'Fukuda Takeo', 'R020984': 'Ōhira Masayoshi',
      'R020985': 'Itō Masayoshi', 'R020986': 'Suzuki Zenkō', 'R020987': 'Nakasone Yasuhiro', 'R020988': 'Takeshita Noboru', 'R020989': 'Uno Sōsuke',
      'R020990': 'Kaifu Toshiki', 'R020992': 'Miyazawa Kiichi', 'R020993': 'Hosokawa Morihiro', 'R020994': 'Hata Tsutomu', 'R020995': 'Murayama Tomiichi',
      'R020996': 'Hashimoto Ryūtarō', 'R020997': 'Obuchi Keizō', 'R020998': 'Mori Yoshirō', 'R020999': 'Koizumi Jun\'ichirō', 'R021000': 'Abe Shinzō',
      'R021001': 'Fukuda Yasuo', 'R021002': 'Asō Tarō', 'R021003': 'Hatoyama Yukio', 'R021004': 'Kan Naoto', 'R021005': 'Noda Yoshihiko', 'R021006': 'Abe Shinzō',
      'R021008': 'Suga Yoshihide', 'R021009': 'Kishida Fumio', 'R021010': 'Ishiba Shigeru', 'R021011': 'Takaichi Sanae'}
for rid, en in JN.items():
    old = next(r for r in d.t['rulers'] if r['ruler_id'] == rid)['name_en']
    zh_ = next(r for r in d.t['rulers'] if r['ruler_id'] == rid)['name_zh']
    R(rid, name_en=en, alt_name_en=old, alt_name_zh=zh_, reason='family-name order as for the Empire of Japan (S101); the enwiki form kept as the alternative name')
R('R020975', note_en='Prime minister since 15 October 1948 (second time), to 10 December 1954', note_zh='1948年10月15日起（第二次）任首相，至1954年12月10日', reason='WorldStatesmen')
R('R020985', is_acting='true', note_en='Acting prime minister after Ōhira\'s death, 12 June – 17 July 1980', note_zh='大平去世后代理首相，1980年6月12日至7月17日', reason='acting (WorldStatesmen)')
R('R021011', note_en='Prime minister from 21 October 2025, the first woman in the office', note_zh='2025年10月21日起任首相，首位女性首相', reason='WorldStatesmen')
R('R020991', note_en='Emperor 7 January 1989 – abdication 30 April 2019 (Heisei era); emperor emeritus', note_zh='1989年1月7日即位，2019年4月30日退位（平成时代）；上皇', reason='WorldStatesmen')
R('R020973', note_en='Emperor from 25 December 1926 (the Empire of Japan, P01032); the symbol of the state under the Constitution of Japan; died 7 January 1989', note_zh='1926年12月25日即位（日本帝国，P01032）；《日本国宪法》下为国家象征；1989年1月7日崩', reason='WorldStatesmen')
# Aoki Mikio acted for Obuchi for two days (3–5 April 2000): under a month, omitted (A.3).

# --- Mongolia (enwiki "President of Mongolia", "Prime Minister of Mongolia"; WorldStatesmen)
for rid in rows_of(MNG):
    ok(rid)
R('R023208', note_en='Chairman of the Presidium of the People\'s Great Khural from 21 March 1990; elected president 3 September 1990; to 20 June 1997', note_zh='1990年3月21日起任人民大呼拉尔主席团主席；1990年9月3日当选总统；至1997年6月20日', reason='WorldStatesmen')
add(MNG, 'Punsalmaagiin Ochirbat', '彭萨勒玛·奥其尔巴特', 1990, 1990, 'title.chairman_of_the_presidium_of_the_peoples_great_khural', nen='Chairman of the Presidium of the People\'s Great Khural, 21 March – 3 September 1990', nzh='人民大呼拉尔主席团主席，1990年3月21日至9月3日')
R('R023208', start=1990, reason='the presidency from 3 September 1990')
MPM = [('Sharavyn Gungaadorj', '沙拉布·贡嘎道尔吉', 1990, 1990, 'title.chairman_of_the_council_of_ministers', ''), ('Dashiin Byambasüren', '达希·宾巴苏伦', 1990, 1992, 'title.prime_minister', ''),
       ('Puntsagiin Jasrai', '彭措格·贾斯莱', 1992, 1996, 'title.prime_minister', ''), ('Mendsaikhany Enkhsaikhan', '门德赛汗·恩赫赛汗', 1996, 1998, 'title.prime_minister', ''),
       ('Tsakhiagiin Elbegdorj', '查希亚·额勒贝格道尔吉', 1998, 1998, 'title.prime_minister', ''), ('Janlavyn Narantsatsralt', '詹拉温·纳兰查茨拉勒特', 1998, 1999, 'title.prime_minister', ''),
       ('Rinchinnyamyn Amarjargal', '仁钦尼亚姆·阿玛尔扎尔格勒', 1999, 2000, 'title.prime_minister', ''), ('Nambaryn Enkhbayar', '那木巴尔·恩赫巴亚尔', 2000, 2004, 'title.prime_minister', ''),
       ('Tsakhiagiin Elbegdorj', '查希亚·额勒贝格道尔吉', 2004, 2006, 'title.prime_minister', ''), ('Miyeegombyn Enkhbold', '米耶贡布·恩赫包勒德', 2006, 2007, 'title.prime_minister', ''),
       ('Sanjaagiin Bayar', '桑加·巴亚尔', 2007, 2009, 'title.prime_minister', ''), ('Sükhbaataryn Batbold', '苏赫巴特尔·巴特包勒德', 2009, 2012, 'title.prime_minister', ''),
       ('Norovyn Altankhuyag', '诺罗布·阿勒坦呼亚格', 2012, 2014, 'title.prime_minister', ''), ('Chimediin Saikhanbileg', '其米德·赛汗比勒格', 2014, 2016, 'title.prime_minister', ''),
       ('Jargaltulgyn Erdenebat', '扎尔格勒图勒嘎·额尔登巴特', 2016, 2017, 'title.prime_minister', ''), ('Ukhnaagiin Khürelsükh', '乌赫那·呼日勒苏赫', 2017, 2021, 'title.prime_minister', ''),
       ('Luvsannamsrain Oyun-Erdene', '鲁布桑那木斯来·奥云额尔登', 2021, 2025, 'title.prime_minister', ''), ('Gombojavyn Zandanshatar', '贡布扎布·赞丹沙塔尔', 2025, 2026, 'title.prime_minister', ''),
       ('Nyam-Osoryn Uchral', '尼亚姆奥索尔·乌其拉尔', 2026, '', 'title.prime_minister', 'Prime minister from 4 April 2026 (WorldStatesmen; only that source was read for this change)')]
PM0 = {'a': 2020, 'b': 9999, 'c': 1990}[MGOV]
for en, zh, s, e, title, nen in MPM:
    if (e == '' or e >= PM0) and PM0 < 9999:
        add(MNG, en, zh, s, e, title, 'head_of_government', nen=nen, nzh=('2026年4月4日起任总理（WorldStatesmen；此项仅据该来源）' if nen else ''),
            cert='probable' if s == 2026 else '')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, ideology, religion, languages, ethnic groups; codes
def term(pid_, en, zh, modern_en, modern_zh, req, country, nen='', nzh=''):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
term('place.busan', 'Busan', '釜山', 'Busan', '釜山', 'Busan', 'KOR', 'Temporary capital of the Republic of Korea during the Korean War', '朝鲜战争期间大韩民国之临时首都')
term('place.sejong', 'Sejong', '世宗', 'Sejong City', '世宗市', 'Sejong City', 'KOR', 'Administrative capital where most ministries moved from 2012', '2012年起多数部会迁入之行政中心城市')
for pid_, req in [('place.seoul', 'Seoul'), ('place.pyongyang', 'Pyongyang'), ('place.taipei', 'Taipei')]:
    t_ = next((t for t in d.t['vocab/places'] if t['id'] == pid_), {})
    if not (t_.get('wikidata') or t_.get('lat')):
        d.request_wikidata('places', pid_, req)
def cap(pid, place, s, e, primary='false', role='seat', nen='', nzh='', src=W):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert='', src=W):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=src)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src=W, **kw):
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src, **kw)
for pid in ALL:
    for r in list(d.attributes(pid)):
        if r['attribute'] in ('capital', 'language', 'religion', 'ethnic_group', 'ideology') and (not r['start'] or not r['source']):
            d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy row replaced by dated rows checked in the batch (§7)', source=W)
# capitals
cap(PRK, 'place.pyongyang', 1948, '', 'true', nen='Seat of government; the 1948 constitution named Seoul the capital until the 1972 constitution named Pyongyang', nzh='政府所在地；1948年宪法以首尔为首都，至1972年宪法改定平壤')
cap(KOR, 'place.seoul', 1948, '', 'true')
cap(KOR, 'place.busan', 1950, 1953, nen='Temporary capital (August 1950 – August 1953, with interruptions); Daejeon and Daegu briefly in 1950', nzh='临时首都（1950年8月至1953年8月，中有间断）；1950年曾短暂设于大田、大邱')
cap(KOR, 'place.sejong', 2012, '', role='secondary', nen='Administrative capital: most ministries moved from 2012', nzh='行政首都：2012年起多数部会迁入')
cap(PRC, 'place.beijing', 1949, '', 'true')
cap(ROCT, 'place.taipei', 1949, '', 'true', nen='Seat of the central government from 7 December 1949 (the "provisional capital"); Nanjing remained the capital in law until about 1991', nzh='1949年12月7日起为中央政府所在地（“临时首都”）；南京在法律上仍为首都，直至约1991年')
cap(JPN, 'place.tokyo', 1952, '', 'true')
cap(MNG, 'place.ulaanbaatar', 1990, '', 'true')
# government type (de facto tests, Appendix B)
gov(PRK, 'gov.party.communist', 1948, '', 'true', 'Single-party state of the Workers\' Party of Korea, with hereditary leadership in the Kim family from 1994; the National Defence Commission ("military-first") the highest organ 1998–2016', '朝鲜劳动党一党执政之国家，1994年起金氏家族世袭领导；1998—2016年国防委员会（“先军”）为最高机关')
gov(KOR, 'gov.rep.presidential', 1948, 1960, 'false', 'Presidential republic under Syngman Rhee, increasingly autocratic (the 1952 and 1954 amendments, the rigged election of March 1960); opposition parties legal', '李承晚之总统制共和国，日益专断（1952、1954年修宪，1960年3月舞弊选举）；反对党合法')
gov(KOR, 'gov.rep.parliamentary', 1960, 1961, 'false', 'Parliamentary constitution of the Second Republic (June 1960)', '第二共和国议会制宪法（1960年6月）')
gov(KOR, 'gov.military', 1961, 1963, 'false', 'Supreme Council for National Reconstruction (military junta)', '国家再建最高会议（军政府）')
gov(KOR, 'gov.auth', 1963, 1988, 'false', 'Military-backed authoritarian presidency: Park\'s Third Republic, the Yushin system (1972–1979) and Chun\'s Fifth Republic (indirect elections); opposition parties legal but restricted', '军方支持之威权总统制：朴正熙第三共和国，维新体制（1972—1979年），全斗焕第五共和国（间接选举）；反对党合法但受限', cert='probable')
gov(KOR, 'gov.rep.presidential', 1988, '', 'true', 'Constitution of the Sixth Republic (in force 25 February 1988): direct presidential elections, a single five-year term', '第六共和国宪法（1988年2月25日生效）：总统直选，单任五年')
gov(PRC, 'gov.party.communist', 1949, '', 'true', 'Single-party state of the Chinese Communist Party (eight minor parties under its leadership in the united front)', '中国共产党一党执政之国家（八个民主党派在统一战线中接受其领导）')
gov(ROCT, 'gov.party', 1949, TW1, 'false', 'Kuomintang one-party rule under martial law (1949–1987) and the Temporary Provisions; the Young China and Democratic Socialist parties tolerated, new parties banned until 1989' + (' (S102 D2 a: ends with martial law, 1987)' if TW1 == 1987 else ' (S102 D2 b: ends with the first full Legislative Yuan election, 1992)'),
    '戒严（1949—1987年）与《动员戡乱时期临时条款》下之国民党一党统治；青年党、民社党获容许，新政党至1989年方得成立' + ('（S102 D2 a：以1987年解严为止）' if TW1 == 1987 else '（S102 D2 b：以1992年立法院全面改选为止）'))
gov(ROCT, 'gov.rep.semi_presidential', TW1, '', 'true', 'Democratic republic; the president directly elected from 1996 and appointing the premier without the Legislative Yuan\'s consent from 1997 (semi-presidential)', '民主共和国；1996年起总统直选，1997年起总统任命行政院长无须立法院同意（半总统制）')
gov(JPN, 'gov.mon.constitutional', 1952, '', 'true', 'Parliamentary constitutional monarchy under the Constitution of Japan (1947): the emperor the symbol of the state, the cabinet responsible to the Diet; LDP dominance 1955–1993', '《日本国宪法》（1947年）下之议会制君主立宪：天皇为国家象征，内阁对国会负责；1955—1993年自民党一党独大')
if MGOV == 'a':
    gov(MNG, 'gov.rep.semi_presidential', 1990, 2020, 'false', 'Directly elected president with a veto and a say in appointing the prime minister and ministers, beside a government responsible to the State Great Khural (1992 constitution)', '直选总统享有否决权并参与任命总理与阁员，政府对国家大呼拉尔负责（1992年宪法）')
    gov(MNG, 'gov.rep.parliamentary', 2020, '', 'true', 'The 2019 amendments (in force 25 May 2020): the State Great Khural appoints the prime minister, who forms the government; the president limited to one six-year term (enwiki "Constitution of Mongolia": parliamentary republic)', '2019年修正案（2020年5月25日生效）：国家大呼拉尔任命总理并由其组阁；总统限一届六年（英文维基“蒙古国宪法”：议会共和制）')
elif MGOV == 'b':
    gov(MNG, 'gov.rep.semi_presidential', 1990, '', 'true', 'Directly elected president with a veto beside a government responsible to the State Great Khural (1992 constitution); the 2019 amendments strengthened the prime minister', '直选总统享有否决权，政府对国家大呼拉尔负责（1992年宪法）；2019年修正案加强总理权力')
else:
    gov(MNG, 'gov.rep.parliamentary', 1990, '', 'true', 'The government responsible to the State Little Khural (1990–1992) and the State Great Khural (from 1992), with a directly elected president (from 1993)', '政府对国家小呼拉尔（1990—1992年）与国家大呼拉尔（1992年起）负责，总统1993年起直选')
# ideology and religion
for pid, val, prim, en, zh, s, e in [
        (PRK, 'ideo.marxism_leninism', 'false', 'Marxism–Leninism, removed from the constitution in 1992', '马克思列宁主义，1992年自宪法删除', 1948, 1992),
        (PRK, 'ideo.juche', 'true', 'Juche, the state ideology from the 1972 constitution; with Songun (1990s–2016) and, from 2012, "Kimilsungism–Kimjongilism"', '主体思想，1972年宪法起为国家指导思想；并有先军思想（1990年代—2016年），2012年起称“金日成—金正日主义”', 1972, ''),
        (PRC, 'ideo.marxism_leninism', 'true', 'Marxism–Leninism in the party constitution and the state constitutions', '马克思列宁主义，载于党章与历部宪法', 1949, ''),
        (PRC, 'ideo.maoism', 'false', 'Mao Zedong Thought; Deng Xiaoping Theory (1997) and Xi Jinping Thought (2017) added to the party constitution', '毛泽东思想；邓小平理论（1997年）与习近平新时代中国特色社会主义思想（2017年）载入党章', 1949, ''),
        (ROCT, 'ideo.three_principles', 'true', 'The Three Principles of the People in Article 1 of the constitution', '宪法第一条所载之三民主义', 1949, '')]:
    att(pid, 'ideology', val, 'official', s, e, prim, en, zh)
att(MNG, 'religion', 'rel.vajrayana_buddhism', 'majority', 1990, '', 'true', 'Buddhist 51.7% at the 2020 census (40.6% no religion); the 1992 constitution separates state and religion', '2020年普查佛教徒占51.7%（无宗教40.6%）；1992年宪法规定政教分离', share_pct='52', share_year='2020', src=W)
# languages
for pid, lang, en, zh, s in [(PRK, 'lang.korean', 'Korean (Munhwaŏ standard, Chosŏn\'gŭl script)', '朝鲜语（文化语，朝鲜字）', 1948), (KOR, 'lang.korean', 'Korean (Pyojuneo standard, Hangul script)', '韩国语（标准语，韩文）', 1948),
                             (PRC, 'lang.mandarin', 'Standard Chinese (Putonghua) with simplified characters (1956) and Pinyin (1958)', '普通话，简化字（1956年）与汉语拼音（1958年）', 1949),
                             (ROCT, 'lang.mandarin', 'Standard Chinese (Guoyu) with traditional characters; Taiwanese Hokkien, Hakka and the indigenous languages recognised as national languages (2017–2019)', '国语与正体字；台湾闽南语、客家语与原住民族语言获承认为国家语言（2017—2019年）', 1949),
                             (JPN, 'lang.japanese', 'Japanese (de facto official)', '日语（事实上之官方语言）', 1952), (MNG, 'lang.mongolian', 'Khalkha Mongolian in Cyrillic; the traditional script taught from the 1990s and used in official documents beside Cyrillic from 2025', '西里尔字母之喀尔喀蒙古语；1990年代起教授传统蒙古文，2025年起官方文件与西里尔文并用', 1990)]:
    att(pid, 'language', lang, 'official', s, '', 'true', en, zh)
# ethnic groups (ruling)
for pid, eth, en, zh, s in [(PRK, 'eth.korean', 'The Kim family and the Workers\' Party of Korea', '金氏家族与朝鲜劳动党', 1948), (KOR, 'eth.korean', 'Korean governments', '韩国历届政府', 1948),
                            (PRC, 'eth.han', 'Han-dominated party leadership; 55 recognised minorities (8.9% in 2020)', '以汉族为主之党的领导层；55个少数民族（2020年占8.9%）', 1949),
                            (ROCT, 'eth.han', 'Mainland-born Kuomintang leaders to 1988, then native Taiwanese majorities', '1988年前以外省籍国民党领袖为主，其后以本省籍为多数', 1949),
                            (JPN, 'eth.yamato', 'Japanese governments', '日本历届政府', 1952), (MNG, 'eth.mongol', 'Mongolian (mainly Khalkha) governments', '蒙古（主要为喀尔喀）历届政府', 1990)]:
    att(pid, 'ethnic_group', eth, 'ruling', s, '', 'true', en, zh)
# present-day codes: unchanged (each polity's own state only; v1.30 §8). Hong Kong and Macau have no separate code in vocab/countries.

# ------------------------------------------------------------------ 6. relations
# The Empire of Japan -> Japan succession (no year: the occupation 1945–1952 lies between, V10) and MPR -> Mongolia (1990) are kept as recorded.

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    pe = int(ph['end']) if ph['end'] else 2026
    assert int(ph['start']) <= int(ay) <= pe and int(ph['start']) <= int(py) <= pe, (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
def rows(ids, spec):
    assert len(ids) == len(spec), (ids, len(spec))
    for sid, x in zip(ids, spec):
        M(sid, *x)
CL = 'Cliopatria (gis)'
G = ('gis', 'cliopatria', 'probable')
PUB = lambda src, cert='certain': ('published', src, cert)

# DPRK
if OFF:
    PA = [(124.4, 'derived', 'enwiki', 'probable'), (120.5, *PUB('dprk_census;enwiki', 'probable'))]
    AN = ('Area: the DPRK\'s official 120,538 km²; before the armistice line (1953) about 3,900 km² more north of the 38th parallel (net change, enwiki "Korean War"). Cliopatria draws 129,479 and 126,815.', '面积：朝鲜官方数字120,538平方公里；停战线（1953年）前三八线以北约多3,900平方公里（净变化，英文维基“朝鲜战争”）。Cliopatria绘为129,479与126,815。')
else:
    PA = [(129.5, *G), (126.8, *G)]
    AN = (f'Area: {CL}, 1948–1952 and 1953–2024 snapshots (official figure 120,538 km²).', '面积：Cliopatria（gis）1948—1952年与1953—2024年快照（官方数字120,538平方公里）。')
PY = [1950, 1960, 1980, 2000, 2020]
rows(PH[PRK], [(PA[0][0], PY[0], *PA[0][1:], 9.62, 1949, 'estimate', 'dprk_census', 'disputed', AN[0] + ' Population: Eberstadt and Banister\'s estimate for 1949 (9.62 million; 9.36 million in 1953 after the war).', AN[1] + '人口：Eberstadt与Banister之1949年估计（962万；战后1953年为936万）。'),
               (PA[1][0], PY[1], *PA[1][1:], 15.0, 1970, 'estimate', 'enwiki', 'disputed', AN[0] + ' Population: almost 15 million in 1970 (UN estimate as given by Statista; 11.57 million in 1963, Eberstadt).', AN[1] + '人口：1970年近1500万（Statista所引联合国估计；1963年1157万，Eberstadt）。'),
               (PA[1][0], PY[2], *PA[1][1:], 21.21, 1993, 'published', 'dprk_census', 'probable', AN[0] + ' Population: the census of 1993 (21,213,478; enumerated early 1994).', AN[1] + '人口：1993年普查（21,213,478；实于1994年初登记）。'),
               (PA[1][0], PY[3], *PA[1][1:], 24.05, 2008, 'published', 'dprk_census', 'certain', AN[0] + ' Population: the census of 2008 (24,052,231, with the UNFPA).', AN[1] + '人口：2008年普查（24,052,231，与联合国人口基金合作）。'),
               (PA[1][0], PY[4], *PA[1][1:], 25.97, 2021, 'estimate', 'enwiki', 'probable', AN[0] + ' Population: 25.97 million in 2021 (UN estimate in enwiki; no census since 2008).', AN[1] + '人口：2021年2597万（英文维基所引联合国估计；2008年后无普查）。')])
# ROK
if OFF:
    KN = ('Area: 99,720 km² (CIA World Factbook: land 96,920, water 2,800), for every phase (standards v1.38 §7b D15): the controlled territory has not changed since the armistice (1953; about 3,900 km² more than before it). The cadastral total rose from 98,031 km² (1970) to 100,460 (2024) through reclamation and resurveys of the same territory. Graded to the whole thousand km², 99,720 counts as 100 thousand, so Area C (D14).',
          '面积：99,720平方公里（CIA《世界概况》：陆地96,920，水域2,800），适用于各阶段（标准 v1.38 §7b D15）：停战（1953年，较战前多约3,900平方公里）以来所控领土未变。地籍总数自98,031平方公里（1970年）增至100,460（2024年），系同一领土之填海与重测所致。按整千平方公里评定，99,720计为10万，故面积C（D14）。')
    KA = [(99.72, y, 'published', 'cia_wfb;molit_cadastral', 'certain', KN[0], KN[1]) for y in (1955, 1961, 1963, 1970, 1988, 1998, 2024)]
else:
    KA = [(104.8, 1955, *G, f'Area: {CL}, 1953–2024 snapshot (1948–1952: 102,811).', '面积：Cliopatria（gis）1953—2024年快照（1948—1952年：102,811）。')] + \
         [(104.8, y, *G, f'Area: {CL}, 1953–2024 snapshot (official cadastral total 98,031–100,460 km², 1970–2024).', '面积：Cliopatria（gis）1953—2024年快照（官方地籍总数98,031—100,460平方公里，1970—2024年）。') for y in (1961, 1963, 1970, 1988, 1998, 2024)]
KP = [(25.01, 1960, 'published', 'worldbank_wdi', 'certain', 'Population: 25.01 million (1960, World Bank; census of 1949: 20.19 million).', '人口：2501万（1960年，世界银行；1949年普查2019万）。'),
      (25.77, 1961, 'published', 'worldbank_wdi', 'certain', 'Population: 25.77 million (1961, World Bank).', '人口：2577万（1961年，世界银行）。'),
      (27.26, 1963, 'published', 'worldbank_wdi', 'certain', 'Population: 27.26 million (1963, World Bank).', '人口：2726万（1963年，世界银行）。'),
      (37.53, 1979, 'published', 'worldbank_wdi', 'certain', 'Population: 37.53 million (1979, World Bank).', '人口：3753万（1979年，世界银行）。'),
      (42.03, 1988, 'published', 'worldbank_wdi', 'certain', 'Population: 42.03 million (1988, World Bank; census of 1985: 40.47 million).', '人口：4203万（1988年，世界银行；1985年普查4047万）。'),
      (45.95, 1997, 'published', 'worldbank_wdi', 'certain', 'Population: 45.95 million (1997, World Bank).', '人口：4595万（1997年，世界银行）。'),
      (51.84, 2020, 'published', 'worldbank_wdi', 'certain', 'Population: 51.84 million at the peak (2020, World Bank).', '人口：峰值5184万（2020年，世界银行）。')]
spec = []
for (a, ay, am, asrc, acert, an_en, an_zh), (p, py, pm, psrc, pcert, pn_en, pn_zh) in zip(KA, KP):
    spec.append((a, ay, am, asrc, acert, p, py, pm, psrc, pcert, an_en + ' ' + pn_en, an_zh + pn_zh))
rows(PH[KOR], spec)
# PRC (Cliopatria in both options: the territory changed in 1951 and 1962–1963; the official "9.6 million km²" includes claimed areas)
CN = 'Area: Cliopatria (gis)'
rows(PH[PRC], [(9360.8, 1955, *G, 646.53, 1957, 'published', 'nbs_china', 'probable', f'{CN}, 1953–1955 snapshot, with Tibet (1950–1952: 8,412). Population: 646.53 million at the end of 1957 (NBS; census of 1953: 582.6 million on the mainland).', 'Cliopatria（gis）1953—1955年快照，含西藏（1950—1952年：841.2万）。人口：1957年底6.4653亿（国家统计局；1953年普查大陆5.826亿）。'),
               (9395.8, 1963, *G, 745.42, 1966, 'published', 'nbs_china', 'probable', f'{CN}, 1963–1986 snapshot (after the boundary agreements and the Sino-Indian War). Population: 745.42 million at the end of 1966 (NBS); the famine of 1959–1961 cut it in 1960–1961.', 'Cliopatria（gis）1963—1986年快照（边界协定与中印战争后）。人口：1966年底7.4542亿（国家统计局）；1959—1961年饥荒使1960—1961年人口下降。'),
               (9395.8, 1970, *G, 937.17, 1976, 'published', 'nbs_china', 'probable', f'{CN}, 1963–1986 snapshot. Population: 937.17 million at the end of 1976 (NBS).', 'Cliopatria（gis）1963—1986年快照。人口：1976年底9.3717亿（国家统计局）。'),
               (9395.8, 1980, *G, 1171.71, 1992, 'published', 'nbs_china', 'probable', f'{CN}, 1963–1986 snapshot (1987–1991: 9,395.5). Population: 1,171.71 million at the end of 1992 (NBS).', 'Cliopatria（gis）1963—1986年快照（1987—1991年：939.55万）。人口：1992年底11.7171亿（国家统计局）。'),
               (9399.4, 2000, *G, 1354.04, 2012, 'published', 'nbs_china', 'probable', f'{CN}, 2000–2023 snapshot, with Hong Kong and Macau. Population: 1,354.04 million at the end of 2012 (NBS, before the post-2020 revision).', 'Cliopatria（gis）2000—2023年快照，含香港、澳门。人口：2012年底13.5404亿（国家统计局，2020年后修订前）。'),
               (9399.4, 2024, *G, 1412.60, 2021, 'published', 'nbs_china', 'certain', f'{CN}, 2024 snapshot. Population: 1,412.60 million at the end of 2021, the peak (NBS); 1,408.28 million at the end of 2024.', 'Cliopatria（gis）2024年快照。人口：2021年底14.126亿，为峰值（国家统计局）；2024年底14.0828亿。')])
# ROC (Taiwan): MOI area in both options (Cliopatria's 81,057 km² is more than twice the official figure)
TWA = (36.2, 'published', 'enwiki', 'certain')
TWN_N = ('Area: 36,197 km² (Ministry of the Interior; Taiwan, Penghu, Kinmen, Matsu and outlying islands); Cliopatria draws 81,057 km² for 1950–2023, more than twice the official figure, and is not used.', '面积：36,197平方公里（内政部；台湾、澎湖、金门、马祖及外岛）；Cliopatria 1950—2023年绘为81,057平方公里，逾官方数字两倍，不用。')
TWPOP = [(11.03, 1961, 'estimate', 'enwiki', 'probable', 'Population: 11.03 million in 1961 (UN estimate); 7.55 million at the 1950 count; about 15 million by 1972.', '人口：1961年1103万（联合国估计）；1950年统计755万；至1972年约1500万。'),
         (19.7, 1987, 'estimate', 'enwiki', 'probable', 'Population: about 19.7 million in 1987 (household registration; 20.39 million in 1990).', '人口：1987年约1970万（户籍；1990年2039万）。'),
         (22.3, 2000, 'published', 'enwiki', 'certain', 'Population: 22.30 million in 2000 (household registration).', '人口：2000年2230万（户籍）。'),
         (23.6, 2019, 'published', 'enwiki;dgbas', 'certain', 'Population: 23,603,121 at the peak (2019, household registration; DGBAS year-end series).', '人口：峰值23,603,121（2019年，户籍）。')]
if TW1 == 1992:
    TWPOP[1] = (20.75, 1992, 'estimate', 'enwiki', 'probable', 'Population: about 20.75 million in 1992 (household registration; 20.39 million in 1990).', '人口：1992年约2075万（户籍；1990年2039万）。')
TWY = [1960, 1980, 1995, 2019]
rows(PH[ROCT], [(TWA[0], y, *TWA[1:], p, py, pm, ps, pc, TWN_N[0] + ' ' + pe, TWN_N[1] + pz) for y, (p, py, pm, ps, pc, pe, pz) in zip(TWY, TWPOP)])
# Japan
if OFF:
    JA = [(370.6, 1955, 'derived', 'gsi_japan', 'probable', 'Area: the GSI national area (377,975 km²) less the Northern Territories (5,003 km², a paper claim), Okinawa (2,281) and the Bonin Islands (104), returned in 1972 and 1968.'),
          (373.0, 1972, *PUB('gsi_japan'), 'Area: the GSI national area (377,975 km²) less the Northern Territories (5,003 km², a paper claim), from the reversion of Okinawa (1972).')] + \
         [(373.0, y, *PUB('gsi_japan'), 'Area: the GSI national area (377,975 km²) less the Northern Territories (5,003 km², a paper claim).') for y in (1980, 2000, 2024)]
    JZ = ['面积：国土地理院国土面积（377,975平方公里）减北方领土（5,003平方公里，纸面主张）、冲绳（2,281）与小笠原群岛（104），后二者于1972、1968年归还。',
          '面积：国土地理院国土面积（377,975平方公里）减北方领土（5,003平方公里，纸面主张），自冲绳归还（1972年）起。'] + ['面积：国土地理院国土面积（377,975平方公里）减北方领土（5,003平方公里，纸面主张）。'] * 3
else:
    JA = [(411.0, 1955, *G, f'Area: {CL}, 1953–1972 snapshot (GSI: 377,975 km² with the Northern Territories).'), (411.0, 1970, *G, f'Area: {CL}, 1953–1972 snapshot (Okinawa, returned in 1972, first drawn in the 1973 snapshot).')] + \
         [(413.2, y, *G, f'Area: {CL}, 1973–2024 snapshots, with Okinawa.') for y in (1980, 2000, 2024)]
    JZ = ['面积：Cliopatria（gis）1953—1972年快照（国土地理院：含北方领土377,975平方公里）。', '面积：Cliopatria（gis）1953—1972年快照（1972年归还之冲绳始见于1973年快照）。'] + ['面积：Cliopatria（gis）1973—2024年快照，含冲绳。'] * 3
JP = [(93.42, 1960, 'published', 'stat_japan', 'certain', 'Population: 93.42 million at the census of 1960 (without Okinawa).', '人口：1960年普查9342万（不含冲绳）。'),
      (103.72, 1970, 'published', 'stat_japan', 'certain', 'Population: 103.72 million at the census of 1970 (without Okinawa).', '人口：1970年普查1.0372亿（不含冲绳）。'),
      (121.05, 1985, 'published', 'stat_japan', 'certain', 'Population: 121.05 million at the census of 1985 (123.61 million in 1990).', '人口：1985年普查1.2105亿（1990年1.2361亿）。'),
      (128.06, 2010, 'published', 'stat_japan', 'certain', 'Population: 128.06 million at the census of 2010, the peak.', '人口：2010年普查1.2806亿，为峰值。'),
      (127.09, 2015, 'published', 'stat_japan', 'certain', 'Population: 127.09 million at the census of 2015 (126.15 million in 2020).', '人口：2015年普查1.2709亿（2020年1.2615亿）。')]
rows(PH[JPN], [(a, ay, am, asrc, acert, p, py, pm, ps, pc, an + ' ' + pe, az + pz) for (a, ay, am, asrc, acert, an), az, (p, py, pm, ps, pc, pe, pz) in zip(JA, JZ, JP)])
# Mongolia
MA = (1564.1, 'published', 'enwiki', 'certain', 'Area: 1,564,116 km² (official); Cliopatria draws 1,569,528.', '面积：1,564,116平方公里（官方）；Cliopatria绘为1,569,528。') if OFF else \
     (1569.5, *G, f'Area: {CL}, 1991 and 1992–2024 snapshots (official 1,564,116 km²).', '面积：Cliopatria（gis）1991年及1992—2024年快照（官方1,564,116平方公里）。')
MPOP = [(2.17, 1992, 'published', 'worldbank_wdi', 'certain', 'Population: 2.17 million (1992, World Bank).', '人口：217万（1992年，世界银行）。'),
        (2.69, 2009, 'estimate', 'worldbank_wdi', 'probable', 'Population: about 2.69 million (2009; World Bank series, 2.57 million in 2006).', '人口：约269万（2009年；世界银行序列，2006年257万）。')]
if MGOV == 'a':
    MPOP += [(3.33, 2020, 'published', 'worldbank_wdi', 'certain', 'Population: 3.33 million (2020, World Bank); 3 million passed in 2015.', '人口：333万（2020年，世界银行）；2015年突破300万。'),
             (3.52, 2024, 'published', 'worldbank_wdi', 'certain', 'Population: 3.52 million (2024, World Bank).', '人口：352万（2024年，世界银行）。')]
else:
    MPOP += [(3.52, 2024, 'published', 'worldbank_wdi', 'certain', 'Population: 3.52 million (2024, World Bank); 3 million passed in 2015.', '人口：352万（2024年，世界银行）；2015年突破300万。')]
MY = [1991, 2000] + ([2015, 2024] if MGOV == 'a' else [2024])
rows(PH[MNG], [(MA[0], ay, *MA[1:4], p, py, pm, ps, pc, MA[4] + ' ' + pe, MA[5] + pz) for ay, (p, py, pm, ps, pc, pe, pz) in zip(MY, MPOP)])
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='polity-level legacy row replaced by phase rows (§7b, S102)', source=W)

# ------------------------------------------------------------------ 8. events (§4a)
def alive(pid, s, e):
    sp = [(int(x['start']), int(x['end']) if x['end'] else 9999) for x in d.spans(pid)]
    return any(not (e < a or s > b) for a, b in sp)
def can_mark(pid, mk, s, e):
    sp = [(int(x['start']), int(x['end']) if x['end'] else 9999) for x in d.spans(pid)]
    if mk == 'start':
        return any(s <= a <= e for a, _ in sp)
    if mk == 'end':
        return any(s <= b <= e for _, b in sp)
    if mk == 'phase':
        return any(s <= int(p['start']) <= e and int(p['start']) != min(a for a, _ in sp) for p in d.phases(pid))
    return True
def ev(en, zh, typ, s, e, links, nen, nzh, src=W):
    ok_ = []
    for ln in links:
        pid, role, mk = (ln + ('',))[:3] if len(ln) == 2 else ln
        if not any(p['polity_id'] == pid for p in d.t['polities']) or not alive(pid, s, e):
            continue
        ok_.append((pid, role, mk if (mk and can_mark(pid, mk, s, e)) else ''))
    if not any(p in ALL for p, _, _ in ok_):
        return None
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=ok_)
d.link_event('E00744', PRC, 'party', 'start', source=W)          # Chinese Civil War -> start of the PRC (1949)
d.link_event('E00744', ROCT, 'party', 'start', source=W)         # ... and of the ROC on Taiwan
d.link_event('E00751', PRC, 'party', '', source=W)               # Battle of Chamdo
d.link_event('E00752', PRC, 'party', '', source=W)               # Seventeen Point Agreement
d.link_event('E00758', MNG, 'party', 'start', source=W)          # Mongolian Revolution of 1990 -> start of Mongolia
# Korea
ev('Korean War', '朝鲜战争', 'evt.war', 1950, 1953, [(PRK, 'party'), (KOR, 'party'), (PRC, 'party')], 'North Korea invaded the South (25 June 1950); the UN forces under the United States and the Chinese People\'s Volunteers intervened; about three million died.', '朝鲜进攻南方（1950年6月25日）；美国领导之联合国军与中国人民志愿军参战；死亡约三百万人。')
ev('Korean Armistice Agreement', '朝鲜停战协定', 'evt.treaty', 1953, 1953, [(PRK, 'party', 'phase'), (PRC, 'party'), (KOR, 'affected')], 'Signed at Panmunjom (27 July 1953) by the UN Command, the Korean People\'s Army and the Chinese Volunteers; South Korea did not sign. The demarcation line and DMZ replaced the 38th parallel.', '联合国军司令部、朝鲜人民军与中国人民志愿军于板门店签署（1953年7月27日）；韩国未签字。军事分界线与非军事区取代三八线。')
ev('Chollima Movement', '千里马运动', 'evt.reform', 1958, 1961, [(PRK, 'party')], 'Mass mobilisation campaign for rapid industrial growth, on the model of the Great Leap Forward.', '仿大跃进之群众动员运动，以求工业高速增长。')
ev('Socialist Constitution of North Korea', '朝鲜社会主义宪法', 'evt.constitution', 1972, 1972, [(PRK, 'party', 'phase')], 'Created the office of President for Kim Il Sung and made Juche the state ideology; Pyongyang named the capital.', '为金日成设国家主席，确立主体思想为国家指导思想；定平壤为首都。')
ev('Rangoon bombing', '仰光爆炸事件', 'evt.assassination', 1983, 1983, [(PRK, 'party'), (KOR, 'affected')], 'North Korean agents bombed the Martyrs\' Mausoleum in Rangoon (9 October 1983), killing 21 people including four South Korean ministers; President Chun escaped.', '朝鲜特工于仰光烈士陵园引爆炸弹（1983年10月9日），炸死21人，含韩国四位部长；全斗焕总统幸免。')
ev('North Korean famine', '朝鲜饥荒', 'evt.famine', 1994, 1998, [(PRK, 'party')], 'The "Arduous March": floods and the loss of Soviet aid led to famine; estimates of the deaths range from about 240,000 to over a million.', '“苦难的行军”：水灾与失去苏联援助导致饥荒；死亡人数估计自约24万至百万以上。')
ev('2000 inter-Korean summit', '2000年朝韩首脑会晤', 'evt.congress', 2000, 2000, [(KOR, 'party'), (PRK, 'party')], 'Kim Dae-jung and Kim Jong Il met at Pyongyang (13–15 June 2000), the high point of the Sunshine Policy.', '金大中与金正日于平壤会晤（2000年6月13—15日），阳光政策之高峰。')
ev('2018–2019 Korea–United States summits', '2018—2019年朝美首脑会晤', 'evt.congress', 2018, 2019, [(PRK, 'party'), (KOR, 'party')], 'Kim Jong Un met Moon Jae-in at Panmunjom and Pyongyang and Donald Trump at Singapore (June 2018), Hanoi and Panmunjom (2019); no denuclearisation agreement followed.', '金正恩与文在寅于板门店、平壤会晤，与特朗普于新加坡（2018年6月）、河内与板门店（2019年）会晤；未达成无核化协议。')
ev('April Revolution', '四一九革命', 'evt.revolution', 1960, 1960, [(KOR, 'party', 'phase')], 'Student-led protests against the rigged election of March 1960 forced Syngman Rhee to resign (26 April 1960).', '学生领导之抗议反对1960年3月舞弊选举，迫使李承晚辞职（1960年4月26日）。')
ev('May 16 coup', '五一六军事政变', 'evt.coup', 1961, 1961, [(KOR, 'party', 'phase')], 'Major General Park Chung Hee and army officers overthrew the Second Republic (16 May 1961) and set up the Supreme Council for National Reconstruction.', '朴正熙少将与军官推翻第二共和国（1961年5月16日），成立国家再建最高会议。')
ev('Constitution of the Third Republic of Korea', '大韩民国第三共和国宪法', 'evt.constitution', 1962, 1963, [(KOR, 'party', 'phase')], 'Approved by referendum (December 1962) and in force with Park Chung Hee\'s inauguration (17 December 1963): a presidential system ending the junta.', '经公投通过（1962年12月），随朴正熙就职（1963年12月17日）生效：总统制，结束军政。')
ev('Treaty on Basic Relations between Japan and the Republic of Korea', '日韩基本条约', 'evt.treaty', 1965, 1965, [(KOR, 'party'), (JPN, 'party')], 'Normalised relations (22 June 1965); Japan paid 800 million dollars in grants and loans, which financed South Korean industry.', '两国关系正常化（1965年6月22日）；日本提供8亿美元赠款与贷款，资助韩国工业。')
ev('October Restoration', '十月维新', 'evt.constitution', 1972, 1972, [(KOR, 'party')], 'Park Chung Hee declared martial law and imposed the Yushin Constitution (November 1972): indirect, unlimited presidential terms.', '朴正熙宣布戒严并推行维新宪法（1972年11月）：总统间接选举，连任不限。')
ev('Assassination of Park Chung Hee', '朴正熙遇刺事件', 'evt.assassination', 1979, 1979, [(KOR, 'party', 'phase')], 'Shot by the KCIA director Kim Jae-gyu (26 October 1979); Chun Doo-hwan took control of the army in the coup of 12 December.', '为中央情报部部长金载圭枪杀（1979年10月26日）；全斗焕以12月12日政变掌控军队。')
ev('Gwangju Uprising', '光州事件', 'evt.revolt', 1980, 1980, [(KOR, 'party')], 'Citizens of Gwangju rose against Chun Doo-hwan\'s martial law (18–27 May 1980) and were crushed by paratroopers; hundreds were killed.', '光州市民反抗全斗焕之戒严（1980年5月18—27日），遭空降部队镇压；数百人遇难。')
ev('Constitution of the Sixth Republic of Korea', '大韩民国第六共和国宪法', 'evt.constitution', 1987, 1988, [(KOR, 'party', 'phase')], 'After the June Democratic Struggle (1987), approved by referendum (October 1987) and in force on 25 February 1988: direct presidential elections.', '六月民主运动（1987年）后经公投通过（1987年10月），1988年2月25日生效：总统直选。')
ev('2024 South Korean martial law crisis', '2024年韩国戒严事件', 'evt.coup', 2024, 2025, [(KOR, 'party')], 'President Yoon Suk Yeol declared martial law (3 December 2024); the National Assembly voted it down within hours, impeached him, and the Constitutional Court removed him (4 April 2025).', '尹锡悦总统宣布戒严（2024年12月3日）；国会数小时内表决解除并弹劾之，宪法法院将其罢免（2025年4月4日）。')
# China
ev('Land Reform Movement', '土地改革运动', 'evt.reform', 1950, 1953, [(PRC, 'party')], 'Land redistributed from landlords to peasants; between several hundred thousand and two million landlords were killed.', '没收地主土地分给农民；数十万至二百万地主被杀。')
ev('1954 Constitution of the People\'s Republic of China', '1954年中华人民共和国宪法', 'evt.constitution', 1954, 1954, [(PRC, 'party')], 'First constitution, adopted by the first National People\'s Congress (20 September 1954), replacing the Common Programme.', '第一届全国人民代表大会通过之首部宪法（1954年9月20日），取代《共同纲领》。')
ev('Great Leap Forward', '大跃进', 'evt.reform', 1958, 1962, [(PRC, 'party', 'phase')], 'Campaign to overtake Britain through people\'s communes and backyard furnaces; it ended in collapse and famine.', '欲以人民公社与土法炼钢超英赶美之运动，以崩溃与饥荒告终。')
ev('Great Chinese Famine', '三年大饥荒', 'evt.famine', 1959, 1961, [(PRC, 'party')], 'Famine caused by the Great Leap policies and grain requisitions; estimates of the excess deaths range from 15 to 45 million.', '大跃进政策与粮食征购所致之饥荒；非正常死亡估计1500万至4500万人。')
ev('Sino-Indian War', '中印战争', 'evt.war', 1962, 1962, [(PRC, 'party')], 'The PLA defeated India in Aksai Chin and the eastern sector (October–November 1962) and kept Aksai Chin.', '解放军于阿克赛钦与东段击败印度（1962年10—11月），保有阿克赛钦。')
ev('Cultural Revolution', '文化大革命', 'evt.revolution', 1966, 1976, [(PRC, 'party', 'phase')], 'Mao\'s campaign against "capitalist roaders": the Red Guards, purges of the party, the destruction of cultural heritage and hundreds of thousands to millions of deaths.', '毛泽东发动之反对“走资派”运动：红卫兵，党内清洗，文化遗产遭破坏，死亡数十万至数百万人。')
ev('United Nations General Assembly Resolution 2758', '联合国大会第2758号决议', 'evt.congress', 1971, 1971, [(PRC, 'party'), (ROCT, 'affected')], 'The General Assembly gave China\'s seat to the People\'s Republic (25 October 1971); the Republic of China withdrew.', '联合国大会将中国席位给予中华人民共和国（1971年10月25日）；中华民国退出。')
ev('1972 visit by Richard Nixon to China', '尼克松访华', 'evt.congress', 1972, 1972, [(PRC, 'party')], 'Nixon met Mao in Beijing (February 1972); the Shanghai Communiqué opened Sino-American rapprochement.', '尼克松于北京会见毛泽东（1972年2月）；《上海公报》开启中美和解。')
ev('Japan–China Joint Communiqué', '中日联合声明', 'evt.treaty', 1972, 1972, [(JPN, 'party'), (PRC, 'party'), (ROCT, 'affected')], 'Japan recognised the People\'s Republic (29 September 1972) and broke relations with the Republic of China.', '日本承认中华人民共和国（1972年9月29日），与中华民国断交。')
ev('Gang of Four', '粉碎“四人帮”', 'evt.coup', 1976, 1976, [(PRC, 'party', 'phase')], 'Hua Guofeng and Ye Jianying had Jiang Qing and her three allies arrested (6 October 1976), ending the Cultural Revolution.', '华国锋、叶剑英逮捕江青等四人（1976年10月6日），文化大革命结束。')
ev('Third Plenary Session of the 11th Central Committee of the Chinese Communist Party', '中共十一届三中全会', 'evt.congress', 1978, 1978, [(PRC, 'party')], 'The plenum (December 1978) launched reform and opening and confirmed Deng Xiaoping\'s leadership.', '全会（1978年12月）开启改革开放，确立邓小平之领导地位。')
ev('Sino-Vietnamese War', '中越战争', 'evt.war', 1979, 1979, [(PRC, 'party')], 'China invaded northern Vietnam (February–March 1979) to punish its invasion of Cambodia, with heavy losses on both sides.', '中国进攻越南北部（1979年2—3月），以惩罚其入侵柬埔寨，双方伤亡惨重。')
ev('1982 Constitution of the People\'s Republic of China', '1982年中华人民共和国宪法', 'evt.constitution', 1982, 1982, [(PRC, 'party')], 'Restored the state presidency and term limits; the constitution still in force.', '恢复国家主席与任期限制；为现行宪法。')
ev('1989 Tiananmen Square protests and massacre', '六四事件', 'evt.revolt', 1989, 1989, [(PRC, 'party')], 'Student-led protests for reform were crushed by the army in Beijing (3–4 June 1989); Zhao Ziyang was removed.', '学生领导之改革诉求抗议在北京遭军队镇压（1989年6月3—4日）；赵紫阳被撤职。')
ev('Deng Xiaoping\'s southern tour', '邓小平南方谈话', 'evt.reform', 1992, 1992, [(PRC, 'party', 'phase')], 'Deng\'s speeches in Shenzhen and elsewhere (January–February 1992) relaunched market reform; the 14th Congress adopted the "socialist market economy".', '邓小平于深圳等地之讲话（1992年1—2月）重启市场化改革；十四大确立“社会主义市场经济”。')
ev('Sino-British Joint Declaration', '中英联合声明', 'evt.treaty', 1984, 1997, [(PRC, 'party')], 'Signed 1984; Hong Kong returned to China on 1 July 1997 as a special administrative region ("one country, two systems").', '1984年签署；香港于1997年7月1日回归中国，设特别行政区（“一国两制”）。')
ev('Accession of China to the World Trade Organization', '中国加入世界贸易组织', 'evt.treaty', 2001, 2001, [(PRC, 'party')], 'China joined the WTO (11 December 2001), opening the way to its export boom.', '中国加入世界贸易组织（2001年12月11日），开启出口繁荣。')
ev('2008 Sichuan earthquake', '汶川地震', 'evt.natural_disaster', 2008, 2008, [(PRC, 'party')], 'Magnitude 7.9 earthquake (12 May 2008); about 87,000 dead or missing.', '8.0级地震（2008年5月12日）；约8.7万人死亡或失踪。')
ev('COVID-19 pandemic in mainland China', '新冠疫情（中国大陆）', 'evt.epidemic', 2019, 2022, [(PRC, 'party')], 'First identified in Wuhan (December 2019); the zero-COVID lockdowns ended in December 2022.', '2019年12月首先在武汉发现；清零封控于2022年12月结束。')
# Taiwan
ev('Land reform in Taiwan', '台湾土地改革', 'evt.reform', 1949, 1953, [(ROCT, 'party')], 'Rent reduction (1949), sale of public land and Land-to-the-Tiller (1953) turned tenants into owners.', '三七五减租（1949年）、公地放领与耕者有其田（1953年）使佃农成为自耕农。')
ev('Sino-American Mutual Defense Treaty', '中美共同防御条约', 'evt.treaty', 1954, 1980, [(ROCT, 'party')], 'Signed 2 December 1954; terminated 1 January 1980 after the United States recognised the People\'s Republic.', '1954年12月2日签署；美国承认中华人民共和国后于1980年1月1日终止。')
ev('Second Taiwan Strait Crisis', '八二三炮战', 'evt.war', 1958, 1958, [(ROCT, 'party'), (PRC, 'party')], 'The PLA shelled Kinmen and Matsu (from 23 August 1958); the ROC held the islands with US support.', '解放军炮击金门、马祖（1958年8月23日起）；中华民国在美国支持下守住诸岛。')
ev('Kaohsiung Incident', '美丽岛事件', 'evt.revolt', 1979, 1979, [(ROCT, 'party')], 'A human-rights rally by the Formosa magazine group was suppressed (10 December 1979); its leaders were tried and later led the DPP.', '《美丽岛》杂志社之人权集会遭镇压（1979年12月10日）；其领袖受审，后成为民进党骨干。')
ev('Lifting of martial law in Taiwan', '台湾解除戒严', 'evt.reform', 1987, 1987, [(ROCT, 'party', 'phase' if TW1 == 1987 else '')], 'Martial law in force since 1949 was lifted (15 July 1987); bans on new parties and newspapers ended in 1988–1989.', '1949年起实施之戒严于1987年7月15日解除；党禁与报禁于1988—1989年解除。')
ev('Additional Articles of the Constitution of the Republic of China', '中华民国宪法增修条文', 'evt.constitution', 1991, 2005, [(ROCT, 'party', 'phase' if TW1 == 1992 else '')], 'From 1991 the Temporary Provisions were abolished and the constitution amended: full legislative elections (1991–1992), direct presidential election (1996).', '1991年起废止临时条款并修宪：全面改选国会（1991—1992年），总统直选（1996年）。')
ev('1999 Jiji earthquake', '九二一大地震', 'evt.natural_disaster', 1999, 1999, [(ROCT, 'party')], 'Magnitude 7.7 earthquake in central Taiwan (21 September 1999); about 2,400 dead.', '台湾中部7.7级地震（1999年9月21日）；约2400人死亡。')
ev('Sunflower Student Movement', '太阳花学运', 'evt.revolt', 2014, 2014, [(ROCT, 'party')], 'Students occupied the Legislative Yuan (March–April 2014) against a services trade agreement with the People\'s Republic.', '学生占领立法院（2014年3—4月），反对与中华人民共和国之服务贸易协议。')
# Japan
ev('Treaty of San Francisco', '旧金山和约', 'evt.treaty', 1951, 1952, [(JPN, 'party', 'start')], 'Signed 8 September 1951 by Japan and 48 states; in force 28 April 1952, ending the occupation. The People\'s Republic, the Republic of China and the two Koreas did not sign.', '1951年9月8日日本与48国签署；1952年4月28日生效，占领结束。中华人民共和国、中华民国与南北朝鲜均未签字。')
ev('Treaty of Mutual Cooperation and Security between the United States and Japan', '日美安全保障条约（1960年）', 'evt.treaty', 1960, 1960, [(JPN, 'party', 'phase')], 'The revised alliance treaty, forced through the Diet amid the Anpo protests (May–June 1960); Kishi resigned and Ikeda turned policy to income doubling.', '修订后之同盟条约在安保斗争中强行于国会通过（1960年5—6月）；岸信介辞职，池田勇人转向收入倍增。')
ev('Okinawa Reversion Agreement', '冲绳返还协定', 'evt.treaty', 1971, 1972, [(JPN, 'party', 'phase')], 'Signed 17 June 1971; Okinawa returned to Japan on 15 May 1972, with the US bases kept.', '1971年6月17日签署；冲绳于1972年5月15日归还日本，美军基地保留。')
ev('Plaza Accord', '广场协议', 'evt.treaty', 1985, 1985, [(JPN, 'party')], 'The G5 agreed to depreciate the dollar (22 September 1985); the strong yen and easy money fed the asset bubble.', '五国集团同意令美元贬值（1985年9月22日）；日元升值与宽松货币助长资产泡沫。')
ev('Great Hanshin earthquake', '阪神大地震', 'evt.natural_disaster', 1995, 1995, [(JPN, 'party')], 'Earthquake at Kobe (17 January 1995); about 6,400 dead.', '神户地震（1995年1月17日）；约6400人死亡。')
ev('2011 Tōhoku earthquake and tsunami', '东日本大地震', 'evt.natural_disaster', 2011, 2011, [(JPN, 'party')], 'Magnitude 9.0 earthquake and tsunami (11 March 2011); about 18,500 dead or missing and the Fukushima nuclear disaster.', '9.0级地震与海啸（2011年3月11日）；约1.85万人死亡或失踪，福岛核事故。')
ev('Abenomics', '安倍经济学', 'evt.reform', 2012, 2020, [(JPN, 'party', 'phase')], 'Abe Shinzō\'s programme of monetary easing, fiscal stimulus and structural reform after his return (December 2012).', '安倍晋三再度执政（2012年12月）后之货币宽松、财政刺激与结构改革方案。')
# Mongolia
ev('Constitution of Mongolia', '蒙古国宪法', 'evt.constitution', 1992, 1992, [(MNG, 'party', 'phase')], 'Adopted 13 January 1992, in force 12 February 1992: the state renamed Mongolia, a directly elected president and the State Great Khural.', '1992年1月13日通过，2月12日生效：国号改为蒙古国，设直选总统与国家大呼拉尔。')
ev('2008 riot in Mongolia', '2008年蒙古骚乱', 'evt.revolt', 2008, 2008, [(MNG, 'party')], 'Protests against the election results turned into a riot in Ulaanbaatar (1 July 2008); five people died and a state of emergency followed.', '抗议选举结果之示威于乌兰巴托演变为骚乱（2008年7月1日）；五人死亡，随后实施紧急状态。')
ev('2009–2010 Mongolian dzud', '2009—2010年蒙古白灾', 'evt.natural_disaster', 2009, 2010, [(MNG, 'party')], 'Extreme winter that killed about 8–10 million head of livestock, a fifth of the national herd.', '严冬致死约800万至1000万头牲畜，占全国畜群五分之一。')
ev('2019 amendments to the Constitution of Mongolia', '2019年蒙古国宪法修正', 'evt.constitution', 2019, 2020, [(MNG, 'party', 'phase' if MGOV == 'a' else '')], 'Adopted 14 November 2019 and in force 25 May 2020: the prime minister strengthened and the president limited to a single six-year term.', '2019年11月14日通过，2020年5月25日生效：加强总理权力，总统限一届六年。')

# ------------------------------------------------------------------ 9. flags (§7c, strict)
FL = [(PRK, 1948, 1992, 'Flag of North Korea (1948–1992).svg', 'Flag of the Democratic People\'s Republic of Korea (Ramhongsaek Konghwagukgi)', '朝鲜民主主义人民共和国国旗（蓝红色共和国旗）', 'official', 'certain',
       'Introduced 10 July 1948 and adopted with the first constitution on 8 September 1948 (enwiki "Flag of North Korea"), replacing the Taegukgi used in the North until July 1948.', '1948年7月10日启用，1948年9月8日随首部宪法正式采用（英文维基“朝鲜国旗”），取代至1948年7月仍用于北方之太极旗。'),
      (PRK, 1992, '', 'Flag of North Korea.svg', 'Flag of the Democratic People\'s Republic of Korea (Ramhongsaek Konghwagukgi)', '朝鲜民主主义人民共和国国旗（蓝红色共和国旗）', 'official', 'certain',
       'Standardised by the national flag law of 22 October 1992, which changed the sizes of the star and the disc (enwiki); the proportions changed again on 23 March 2026 (1:2 to 20:33), a change of proportion only, so no new row. The current Commons file may show the 2026 proportions.', '1992年10月22日国旗法规范图样，改变五角星与圆盘大小（英文维基）；2026年3月23日比例再改（1:2改为20:33），仅比例变化，不另立一行。维基共享资源之现行图可能为2026年比例。'),
      (KOR, 1948, 1949, 'Flag of South Korea (1948–1949).svg', 'Taegukgi', '太极旗', 'official', 'probable',
       'Adopted by the Constituent National Assembly (12 July 1948) and used from the founding (15 August 1948) until the standard of 15 October 1949, with a different arrangement of the trigrams (enwiki "Flag of South Korea", "List of South Korean flags").', '制宪国会通过（1948年7月12日），自建国（1948年8月15日）使用至1949年10月15日之规范，卦象排列不同（英文维基“韩国国旗”“韩国旗帜列表”）。'),
      (KOR, 1949, 1984, 'Flag of South Korea (1949–1984).svg', 'Taegukgi', '太极旗', 'official', 'certain',
       'Construction sheet announced by the Ministry of Education on 15 October 1949, the current geometry; used until the exact dimensions were fixed in 1984 (enwiki).', '文教部1949年10月15日公布之制作规范，即现行几何图样；沿用至1984年确定精确尺寸（英文维基）。'),
      (KOR, 1984, '', 'Flag of South Korea.svg', 'Taegukgi', '太极旗', 'official', 'certain',
       'Dimensions specified in 1984 and colours by presidential decree in October 1997 and again in 2011 (National Flag Act 2007); refinements of the 1949 design, recorded as one row (enwiki). The Commons file shows the 2011 colours.', '1984年规定尺寸，1997年10月与2011年以总统令规定颜色（2007年《国旗法》）；属1949年图样之细化，记为一行（英文维基）。维基共享资源之图为2011年颜色。'),
      (PRC, 1949, '', 'Flag of the People\'s Republic of China.svg', 'Five-starred Red Flag', '五星红旗', 'official', 'certain',
       'Adopted by the Chinese People\'s Political Consultative Conference (27 September 1949) and raised on 1 October 1949 (enwiki "Flag of China").', '中国人民政治协商会议通过（1949年9月27日），1949年10月1日升起（英文维基“中华人民共和国国旗”）。'),
      (ROCT, 1949, '', 'Flag of the Republic of China.svg', 'Blue Sky, White Sun, and a Wholly Red Earth', '青天白日满地红旗', 'official', 'certain',
       'National flag of the Republic of China since 1928, kept on Taiwan (Article 6 of the constitution); the Chinese Taipei flag of international sport is not the state flag.', '1928年起为中华民国国旗，迁台后沿用（宪法第六条）；国际体育赛事之中华台北旗非国旗。'),
      (JPN, 1952, 1999, 'Flag of Japan (1870–1999).svg', 'Hinomaru', '日之丸', 'official', 'probable',
       'Proclamation No. 57 of 1870 (merchant ships) remained the legal basis; the de facto national flag on land, whose use was restricted during the occupation until 1949 (enwiki "Flag of Japan"; S101 for the 1870 proclamation).', '1870年太政官布告第57号（商船）仍为法律依据；在陆上为事实国旗，占领期间受限至1949年（英文维基“日本国旗”；1870年布告见S101）。'),
      (JPN, 1999, '', 'Flag of Japan.svg', 'Nisshōki (Hinomaru)', '日章旗（日之丸）', 'official', 'certain',
       'Made the national flag by the Act on National Flag and Anthem (13 August 1999), with proportions 2:3 and the disc centred (enwiki).', '依《国旗及国歌法》（1999年8月13日）定为国旗，比例2:3，红日居中（英文维基）。'),
      (MNG, 1990, 1992, 'Flag of the Mongolian People\'s Republic (1945–1992).svg', 'Flag of the Mongolian People\'s Republic', '蒙古人民共和国国旗', 'official', 'certain',
       'The flag of 1945 with the star above the Soyombo stayed in use until the 1992 constitution (enwiki "Flag of Mongolia").', '1945年之国旗（索永布上有五角星）沿用至1992年宪法（英文维基“蒙古国国旗”）。'),
      (MNG, 1992, '', 'Flag of Mongolia.svg', 'Flag of Mongolia', '蒙古国国旗', 'official', 'certain',
       'The star removed with the constitution of 1992 (adopted 12 January 1992); the colours fixed by law in 2011 (enwiki "Flag of Mongolia", "List of sovereign states by date of current flag adoption").', '随1992年宪法去掉五角星（1992年1月12日采用）；2011年依法规定颜色（英文维基“蒙古国国旗”“各国现行国旗采用日期列表”）。')]
for pid, s, e, f, en, zh, evd, cert, nen, nzh in FL:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source='enwiki' + (';webjapan_flag' if (pid, s) == (JPN, 1952) else ''),
               name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
XW = [(PRK, 'Democratic People\'s Republic of Korea', 'Q423', 'same', 'Snapshots 1948–2024', '快照为1948—2024年'),
      (KOR, 'Republic of Korea', 'Q884', 'same', 'Snapshots 1948–2024', '快照为1948—2024年'),
      (PRC, 'People\'s Republic of China', 'Q148', 'same', 'Snapshots 1950–2024 (the Communist Party areas of 1938–1949 are a separate entity, "Communist Party of China")', '快照为1950—2024年（1938—1949年之共产党区域另为“中国共产党”实体）'),
      (ROCT, 'Republic of China', 'Q148', 'part', 'Cliopatria\'s "Republic of China" (1912–2024) covers the mainland and Taiwan periods; the snapshots 1950–2024 are this polity (their 81,057 km² polygon is more than twice the official area)', 'Cliopatria之“中华民国”（1912—2024年）涵盖大陆与台湾时期；1950—2024年快照即本政权（其81,057平方公里之多边形逾官方面积两倍）'),
      (JPN, 'Japan', 'Q17', 'same', 'Snapshots 1953–2024 (none for 1952)', '快照为1953—2024年（1952年无）'),
      (MNG, 'Mongolia', 'Q711', 'same', 'Snapshots 1992–2024; the 1991 snapshot is drawn under "Mongolian People\'s Republic"', '快照为1992—2024年；1991年快照绘于“蒙古人民共和国”名下')]
for pid, name, qid, rel, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')


# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #23 United Kingdom 1816–1870,
#     #24 USSR 1946–1964, #26 Ghana 1993–, #4 Joseon; G6 indicators (HDI, life expectancy, literacy); S90a Military yardstick;
#     Xuhui's S97 guidance: A and S sparingly, candidates flagged for Stage 3C; no judgement of current controversies (G6))
def G_(g, en, zh):
    return (g, en, zh)
RAT, CAL = {}, {}
def flag(key, en, zh):
    CAL[key] = ('Calibration flag (Stage 3C): ' + en, '校准标记（第3C阶段）：' + zh)

RAT[PRK] = [
    dict(econ=G_('C', 'Inherited colonial heavy industry and hydropower; land reform (1946); war destroyed most factories.', '承接殖民时期重工业与水电；土地改革（1946年）；战争毁坏多数工厂。'),
         mil=G_('C', 'Korean People\'s Army overran most of the South in 1950 but was saved only by Chinese intervention.', '朝鲜人民军1950年几乎占领南方，终赖中国参战得以保全。'),
         cult=G_('C', 'Hangul-only writing and mass literacy campaigns; Soviet-model arts.', '全用朝鲜文与扫盲运动；苏式文艺。'),
         tech=G_('C', 'Japanese-built industry run with Soviet advisers.', '日本所建工业在苏联顾问下运转。'),
         gov=G_('C', 'Soviet-installed party-state; Kim Il Sung still sharing power with rival factions.', '苏联扶植之党国；金日成仍与对立派系分享权力。'),
         soc=G_('D', 'War dead and US bombing of the cities; over a million North Koreans killed or missing.', '战争死亡与美军轰炸城市；逾百万北方人死亡或失踪。')),
    dict(econ=G_('C', 'Fast reconstruction with Soviet and Chinese aid; output per head above the South\'s into the 1960s.', '苏中援助下快速重建；1960年代人均产出仍高于南方。'),
         mil=G_('C', 'Large army fortified the DMZ and seized USS Pueblo (1968), without regaining the offensive.', '大军构筑非军事区工事，扣押“普韦布洛”号（1968年），未能再度进攻。'),
         cult=G_('C', 'Juche ideology formulated; socialist-realist film and mass performances.', '提出主体思想；社会主义现实主义电影与大型团体表演。'),
         tech=G_('C', 'Heavy industry and machine-building with Soviet-bloc technology.', '以苏东技术发展重工业与机械制造。'),
         gov=G_('B', 'Centralised planning and a mass party; Kim\'s personal rule after the purge of 1956.', '中央计划与群众性政党；1956年清洗后金日成个人统治。'),
         soc=G_('C', 'Free health care and compulsory schooling; collectivised farms and the songbun caste system.', '免费医疗与义务教育；农业集体化与出身成分制度。')),
    dict(econ=G_('C', 'Stagnation from the late 1970s; default on Western loans (1974–) and dependence on Soviet trade.', '1970年代末起停滞；拖欠西方贷款（1974年起），依赖对苏贸易。'),
         mil=G_('C', 'One of the largest armies in the world; tunnels under the DMZ and terror attacks abroad.', '世界最大军队之一；非军事区地道与境外恐怖袭击。'),
         cult=G_('C', 'Juche state ideology and the personality cult; the Arirang-style mass games.', '主体思想为国家指导思想与个人崇拜；大型团体操。'),
         tech=G_('C', 'Ballistic missile work begins from Soviet Scuds (1980s); civil technology lagging.', '以苏制飞毛腿起步研制弹道导弹（1980年代）；民用技术落后。'),
         gov=G_('C', 'Personal dictatorship with a hereditary successor named (1980); no institutional limits.', '个人独裁并指定世袭接班人（1980年）；无制度约束。'),
         soc=G_('C', 'Universal rationing and schooling; 1993 census life expectancy 70.7; political prison camps.', '普遍配给与教育；1993年普查预期寿命70.7岁；政治犯集中营。')),
    dict(econ=G_('D', 'Industrial collapse after Soviet aid ended; the public distribution system broke down.', '苏联援助终止后工业崩溃；公共配给体系瓦解。'),
         mil=G_('C', 'Songun priority for the army; first nuclear test (2006) and missile launches.', '先军优先；首次核试验（2006年）与导弹发射。'),
         cult=G_('C', 'State culture confined to the Kim cult and military-first propaganda.', '国家文化局限于金氏崇拜与先军宣传。'),
         tech=G_('C', 'Plutonium nuclear device (2006) amid general technological decline.', '钚核装置（2006年），整体技术衰退。'),
         gov=G_('C', 'Rule through the National Defence Commission; markets tolerated outside the plan.', '经国防委员会统治；计划外市场受默许。'),
         soc=G_('D', 'Famine of 1994–1998 with hundreds of thousands of deaths; chronic malnutrition.', '1994—1998年饥荒致数十万人死亡；长期营养不良。')),
    dict(econ=G_('D', 'Under UN sanctions; GDP per head among the lowest in Asia despite tolerated markets.', '受联合国制裁；虽默许市场，人均产值居亚洲末列。'),
         mil=G_('B', 'Thermonuclear test and ICBMs able to reach the United States (2017); troops sent to Russia (2024).', '热核试验与可达美国之洲际导弹（2017年）；向俄罗斯派兵（2024年）。'),
         cult=G_('C', 'Closed state culture; foreign media criminalised (2020 law).', '封闭之国家文化；外国媒体入罪（2020年法律）。'),
         tech=G_('C', 'Solid-fuel ICBMs and satellite launches (2023) under sanctions.', '受制裁下研制固体燃料洲际导弹并发射卫星（2023年）。'),
         gov=G_('C', 'Hereditary third-generation rule; the Presidium and the cabinet subordinate to the leader.', '第三代世袭统治；常任委员会与内阁从属于领导人。'),
         soc=G_('C', 'About 40% of people food-insecure (UN); free but poor health care and schooling.', '约40%人口粮食不安全（联合国）；医疗与教育免费但简陋。'))]

flag((PRK, 1), 'Economy C, possible B (fast reconstruction; output per head above the South into the 1960s); not raised, as B would be two steps above the legacy envelope (D) without an independent source read.', '经济C，可议B（快速重建；1960年代人均产出高于南方）；未上调，因B较旧总评（D）高两级而未读到独立来源。')

RAT[KOR] = [
    dict(econ=G_('D', 'Among the poorest states of Asia, dependent on US aid; the war destroyed much of the South.', '亚洲最贫穷国家之一，依赖美援；战争摧毁南方大部。'),
         mil=G_('D', 'Overrun to the Pusan Perimeter in 1950; survived only through the UN forces.', '1950年被压缩至釜山防御圈；仅赖联合国军得以存续。'),
         cult=G_('C', 'Hangul and Korean-language schooling restored after colonial rule.', '殖民统治后恢复韩文与韩语教育。'),
         tech=G_('C', 'Light industry rebuilt with US aid.', '以美援重建轻工业。'),
         gov=G_('C', 'Rhee\'s personal rule through police and rigged elections.', '李承晚依靠警察与舞弊选举之个人统治。'),
         soc=G_('D', 'War deaths, refugees and hunger; land reform (1950) the main gain.', '战争死亡、难民与饥荒；土地改革（1950年）为主要成果。')),
    dict(econ=G_('D', 'Aid-dependent economy with high unemployment and inflation.', '依赖援助之经济，失业与通胀高企。'),
         mil=G_('C', 'Army of some 600,000 under the UN Command.', '约60万军队归联合国军司令部指挥。'),
         cult=G_('C', 'Free press and student activism after the April Revolution.', '四一九革命后新闻自由与学生运动。'),
         tech=G_('C', 'Standard technology of a poor agrarian state.', '贫穷农业国之一般技术。'),
         gov=G_('D', 'Weak parliamentary cabinet unable to control protests or the army.', '议会内阁软弱，无力控制抗议与军队。'),
         soc=G_('C', 'Rural poverty and spring hunger; rising school enrolment.', '农村贫困与春荒；入学率上升。')),
    dict(econ=G_('C', 'First Five-Year Plan (1962) and currency reform under the junta.', '军政府推行第一个五年计划（1962年）与币制改革。'),
         mil=G_('C', 'Junta officers in power; deterrence under the US alliance.', '军官掌权；依托韩美同盟威慑。'),
         cult=G_('C', 'Press curbed by the junta.', '军政府限制新闻。'),
         tech=G_('C', 'Standard technology; planning of export industries.', '一般技术；规划出口产业。'),
         gov=G_('C', 'Military junta ruling by decree through the Supreme Council.', '军政府经最高会议以法令统治。'),
         soc=G_('C', 'Widespread poverty; mass schooling continued.', '贫困普遍；普及教育继续推进。')),
    dict(econ=G_('B', 'Export-led growth near 10% a year; steel (POSCO 1973), shipbuilding and the chaebol.', '出口导向增长年近10%；钢铁（浦项1973年）、造船与财阀。'),
         mil=G_('C', 'Sent 320,000 troops to Vietnam (1964–1973) within the US coalition; held the DMZ.', '在美国联盟内派32万人赴越（1964—1973年）；守住非军事区。'),
         cult=G_('C', 'Expanding schools and universities under censorship.', '审查下学校与大学扩张。'),
         tech=G_('C', 'Imported technology for heavy and chemical industries.', '引进技术发展重化工业。'),
         gov=G_('B', 'Effective developmental bureaucracy (Economic Planning Board) under Park\'s strongman rule.', '朴正熙强人统治下高效之发展型官僚（经济企划院）。'),
         soc=G_('B', 'Saemaul Undong (1970), near-universal primary schooling, life expectancy past 60.', '新村运动（1970年），小学近乎普及，预期寿命逾60岁。')),
    dict(econ=G_('B', 'Growth with the first trade surpluses (1986–1988); electronics and cars for export.', '经济增长并首次出现贸易顺差（1986—1988年）；电子与汽车出口。'),
         mil=G_('C', 'Large conscript army deterring the North with US forces.', '庞大征兵军队与美军共同威慑北方。'),
         cult=G_('C', 'Censorship and the minjung counter-culture.', '审查与民众文化运动。'),
         tech=G_('B', 'Samsung entered DRAM production (1983) and closed the gap with Japan.', '三星进入动态存储器生产（1983年），追赶日本。'),
         gov=G_('B', 'Military-backed rule after Gwangju; orderly economic administration.', '光州事件后军方支持之统治；经济管理有序。'),
         soc=G_('B', 'National pension law (1986); mass secondary schooling; labour repression.', '国民年金法（1986年）；中等教育普及；压制劳工。')),
    dict(econ=G_('B', 'OECD member (1996), then the 1997 crisis and an IMF bailout.', '加入经合组织（1996年），继以1997年危机与国际货币基金组织救助。'),
         mil=G_('C', 'Modern conscript army under the US alliance.', '韩美同盟下之现代化征兵军队。'),
         cult=G_('B', 'Seoul Olympics (1988); the start of the Korean Wave in film and pop music.', '汉城奥运会（1988年）；韩流于电影与流行音乐兴起。'),
         tech=G_('B', 'Samsung the largest memory-chip maker from 1992; CDMA networks (1996).', '三星1992年起为最大存储芯片厂商；码分多址网络（1996年）。'),
         gov=G_('A', 'First peaceful transfer between elected civilians (1993); civilian control of the army.', '首次民选文人间和平移交（1993年）；文官控制军队。'),
         soc=G_('B', 'Universal health insurance (1989); mass higher education.', '全民医疗保险（1989年）；高等教育大众化。')),
    dict(econ=G_('A', 'High-income industrial economy: memory chips, shipbuilding, cars and batteries among the world leaders.', '高收入工业经济：存储芯片、造船、汽车与电池居世界前列。'),
         mil=G_('B', 'Modern forces and a major arms exporter (K9 howitzers, K2 tanks) facing the North.', '面对北方之现代化军队，主要军火出口国（K9自行火炮、K2坦克）。'),
         cult=G_('A', 'Korean Wave: K-pop and drama across Asia, Parasite (2020 Oscar), Han Kang\'s Nobel (2024).', '韩流：K-pop与韩剧风靡亚洲，《寄生虫》（2020年奥斯卡），韩江获诺贝尔奖（2024年）。'),
         tech=G_('A', 'World frontier in memory chips and displays; first nationwide 5G (2019).', '存储芯片与显示器处世界前沿；首个全国5G网络（2019年）。'),
         gov=G_('A', 'Regular alternation; two impeachments and a martial-law attempt resolved by constitutional bodies.', '定期政党轮替；两次弹劾与戒严企图由宪制机关解决。'),
         soc=G_('A', 'HDI very high (0.93); life expectancy about 83; top PISA results; lowest fertility in the world.', '人类发展指数极高（0.93）；预期寿命约83岁；PISA名列前茅；生育率世界最低。'))]
flag((KOR, 6), 'Culture A for the Korean Wave (possible S if its spread across civilisations is judged lasting).', '韩流评文化A（若其跨文明传播被认为持久，可议S）。')

RAT[PRC] = [
    dict(econ=G_('C', 'Recovery from war and the first Five-Year Plan: 156 Soviet-aided projects from a low base.', '战后恢复与第一个五年计划：低基础上之156项苏援工程。'),
         mil=G_('B', 'Fought the UN forces to a standstill in Korea (1950–1953) and took Tibet (1950–1951).', '在朝鲜与联合国军打成僵局（1950—1953年），取得西藏（1950—1951年）。'),
         cult=G_('C', 'Simplified characters (1956) and Pinyin (1958); intellectuals purged in 1957.', '简化字（1956年）与拼音（1958年）；1957年反右整肃知识分子。'),
         tech=G_('C', 'Soviet technology transfer for heavy industry.', '苏联技术转让发展重工业。'),
         gov=G_('B', 'Unified the mainland under a disciplined party-state after decades of division.', '经数十年分裂后，以纪律严明之党国统一大陆。'),
         soc=G_('C', 'Land reform and literacy campaigns; executions of landlords and "counter-revolutionaries".', '土地改革与扫盲运动；处决地主与“反革命”。')),
    dict(econ=G_('D', 'The Great Leap collapsed output; grain production fell by about a quarter.', '大跃进使产出崩溃；粮食产量下降约四分之一。'),
         mil=G_('B', 'Won the Sino-Indian War (1962); first atomic bomb (1964).', '赢得中印战争（1962年）；首颗原子弹（1964年）。'),
         cult=G_('C', 'Party-controlled culture; Maoism spreading among radical movements abroad.', '党控文化；毛主义在海外激进运动中传播。'),
         tech=G_('B', 'First atomic bomb (1964) after the Soviet experts left (1960).', '苏联专家撤离（1960年）后研制成首颗原子弹（1964年）。'),
         gov=G_('C', 'The Great Leap ran through mass campaigns that overrode the planning apparatus.', '大跃进以群众运动凌驾计划机构。'),
         soc=G_('D', 'Great Chinese Famine (1959–1961): 15–45 million excess deaths.', '三年大饥荒（1959—1961年）：非正常死亡1500万至4500万。')),
    dict(econ=G_('C', 'Growth continued in heavy industry despite the disorder; living standards stagnant.', '动乱中重工业仍有增长；生活水平停滞。'),
         mil=G_('B', 'Hydrogen bomb (1967) and the clash with the Soviet Union at Zhenbao (1969).', '氢弹（1967年）与珍宝岛中苏冲突（1969年）。'),
         cult=G_('D', 'Red Guards destroyed temples, books and art; schools and universities closed.', '红卫兵毁坏寺庙、书籍与艺术；学校与大学停办。'),
         tech=G_('B', 'Hydrogen bomb (1967) and first satellite (1970); synthetic insulin (1965).', '氢弹（1967年）与首颗卫星（1970年）；人工合成胰岛素（1965年）。'),
         gov=G_('D', 'Party and state organs paralysed by factional violence and purges.', '派系暴力与清洗使党政机关瘫痪。'),
         soc=G_('C', 'Barefoot doctors raised life expectancy; millions persecuted and sent down to the countryside.', '赤脚医生提高预期寿命；数百万人遭迫害并下放农村。')),
    dict(econ=G_('B', 'Decollectivisation and the special economic zones; growth near 10% a year.', '包产到户与经济特区；增长年近10%。'),
         mil=G_('C', 'Costly war with Vietnam (1979); a million troops demobilised (1985).', '代价高昂之对越战争（1979年）；裁军百万（1985年）。'),
         cult=G_('C', 'Cultural revival: the "scar literature" and the Fifth Generation film-makers.', '文化复苏：伤痕文学与第五代导演。'),
         tech=G_('C', 'Technology imported for light industry; the 863 Programme (1986).', '引进技术发展轻工业；八六三计划（1986年）。'),
         gov=G_('B', 'Institutions rebuilt and the 1982 constitution; power still with Deng above the formal offices.', '重建制度与1982年宪法；权力仍在正式职务之上之邓小平手中。'),
         soc=G_('B', 'Rural incomes doubled in the early 1980s; the one-child policy (1980).', '1980年代初农民收入翻番；独生子女政策（1980年）。')),
    dict(econ=G_('A', 'The workshop of the world: WTO accession (2001), largest exporter (2009) and second-largest economy (2010).', '世界工厂：加入世贸（2001年），最大出口国（2009年），第二大经济体（2010年）。'),
         mil=G_('B', 'Rapid modernisation of the PLA; first aircraft carrier commissioned (2012).', '解放军快速现代化；首艘航母服役（2012年）。'),
         cult=G_('B', 'Beijing Olympics (2008), Confucius Institutes and Mo Yan\'s Nobel (2012).', '北京奥运会（2008年），孔子学院，莫言获诺贝尔奖（2012年）。'),
         tech=G_('B', 'Crewed spaceflight (2003) and the high-speed rail network (from 2008).', '载人航天（2003年）与高速铁路网（2008年起）。'),
         gov=G_('A', 'Rule-bound transfers of power (2002, 2012) with term limits; high state capacity.', '有章可循之权力交接（2002、2012年）与任期限制；国家能力强。'),
         soc=G_('B', 'Hundreds of millions lifted from poverty; life expectancy about 75; rural health insurance (2003).', '数亿人脱贫；预期寿命约75岁；新农合（2003年）。')),
    dict(econ=G_('A', 'Largest economy by purchasing power and largest manufacturer and trader; Belt and Road lending.', '按购买力为最大经济体，最大制造与贸易国；“一带一路”贷款。'),
         mil=G_('A', 'Largest navy by ship numbers and the second defence budget; bases in the South China Sea.', '舰艇数量最多之海军，国防预算第二；南海岛礁基地。'),
         cult=G_('B', 'Global platforms such as TikTok and a large film and games industry.', '抖音等全球平台与庞大之影视游戏产业。'),
         tech=G_('A', 'World frontier in electric vehicles, batteries, solar power and 5G; lunar far-side landing (2019).', '电动车、电池、光伏与5G处世界前沿；月背着陆（2019年）。'),
         gov=G_('A', 'High state capacity (World Bank government effectiveness about the 70th percentile); term limits ended (2018).', '国家能力强（世界银行政府效能约第70百分位）；取消任期限制（2018年）。'),
         soc=G_('B', 'Extreme poverty declared eliminated (2020); life expectancy about 78; HDI 0.79.', '宣布消除绝对贫困（2020年）；预期寿命约78岁；人类发展指数0.79。'))]
flag((PRC, 5), 'Economy A, possible S (largest manufacturer and trader, sets terms of trade and lending for many states).', '经济A，可议S（最大制造与贸易国，为多国设定贸易与贷款条件）。')
flag((PRC, 4), 'Economy A for 1992–2012 (fastest sustained growth recorded; possible S for the phase as a whole).', '1992—2012年经济A（有记录以来最快之持续增长；整体可议S）。')

RAT[ROCT] = [
    dict(econ=G_('B', 'Land reform and US aid, then export processing zones (1966) and growth near 9% a year.', '土地改革与美援，继以加工出口区（1966年），年增长近9%。'),
         mil=G_('C', 'Held Kinmen and Matsu in the Strait crises with US support.', '在美国支持下于台海危机中守住金门、马祖。'),
         cult=G_('C', 'Chinese Cultural Renaissance Movement; the National Palace Museum (1965).', '中华文化复兴运动；台北故宫博物院（1965年）。'),
         tech=G_('C', 'Light industry and agricultural extension (JCRR).', '轻工业与农业推广（农复会）。'),
         gov=G_('B', 'Effective technocracy under martial law and one-party rule.', '戒严与一党统治下之高效技术官僚体制。'),
         soc=G_('B', 'Land-to-the-Tiller, nine-year schooling (1968) and life expectancy near 70.', '耕者有其田，九年义务教育（1968年），预期寿命近70岁。')),
    dict(econ=G_('B', 'One of the Four Asian Tigers: the Ten Major Construction Projects and electronics exports.', '亚洲四小龙之一：十大建设与电子出口。'),
         mil=G_('C', 'Defensive forces after the end of the US treaty (1980).', '美台条约终止（1980年）后之防御性军队。'),
         cult=G_('C', 'Nativist literature and the Taiwan New Cinema (1980s).', '乡土文学与台湾新电影（1980年代）。'),
         tech=G_('B', 'ITRI (1973) and the Hsinchu Science Park (1980) created the chip industry.', '工研院（1973年）与新竹科学园区（1980年）催生芯片产业。'),
         gov=G_('B', 'Technocratic one-party rule easing after the Kaohsiung Incident.', '美丽岛事件后逐步松动之技术官僚一党统治。'),
         soc=G_('B', 'Low inequality and rising incomes; rapid expansion of secondary schooling.', '不平等程度低、收入上升；中等教育迅速扩张。')),
    dict(econ=G_('B', 'High-income economy with TSMC (1987) and the electronics supply chain.', '高收入经济，有台积电（1987年）与电子供应链。'),
         mil=G_('C', 'Defensive posture in the Third Taiwan Strait Crisis (1995–1996).', '第三次台海危机（1995—1996年）中采取守势。'),
         cult=G_('B', 'Taiwanese cinema and Mandopop across the Chinese-speaking world.', '台湾电影与华语流行音乐风行华语世界。'),
         tech=G_('B', 'Foundry model of chip-making pioneered by TSMC.', '台积电开创芯片代工模式。'),
         gov=G_('A', 'Peaceful democratisation: full elections (1991–1992) and the first direct presidential vote (1996).', '和平民主化：国会全面改选（1991—1992年）与首次总统直选（1996年）。'),
         soc=G_('A', 'National health insurance (1995) covering everyone; HDI very high.', '全民健康保险（1995年）全覆盖；人类发展指数极高。')),
    dict(econ=G_('A', 'Centre of the world semiconductor supply chain; TSMC makes most of the world\'s advanced chips.', '世界半导体供应链中心；台积电制造世界多数先进芯片。'),
         mil=G_('C', 'Defensive forces under growing pressure from the PLA.', '在解放军日增压力下之防御性军队。'),
         cult=G_('B', 'Ang Lee and Taiwanese pop culture; first in Asia to legalise same-sex marriage (2019).', '李安与台湾流行文化；亚洲首个同性婚姻合法化（2019年）。'),
         tech=G_('A', 'World frontier in advanced chip fabrication (3 nm and below).', '先进芯片制程（3纳米以下）处世界前沿。'),
         gov=G_('A', 'Three peaceful transfers of power (2000, 2008, 2016); high rule-of-law indicators.', '三次和平政党轮替（2000、2008、2016年）；法治指标高。'),
         soc=G_('A', 'Universal health care, life expectancy about 80, HDI about 0.93.', '全民医疗，预期寿命约80岁，人类发展指数约0.93。'))]

RAT[JPN] = [
    dict(econ=G_('B', 'Recovery to pre-war output by the mid-1950s with the Korean War procurement boom.', '借朝鲜战争特需，1950年代中期恢复至战前产出。'),
         mil=G_('C', 'Self-Defence Forces (1954) under the US alliance and Article 9.', '美日同盟与宪法第九条下之自卫队（1954年）。'),
         cult=G_('A', 'Kurosawa\'s Rashomon (1950) and Seven Samurai, Ozu, and Tezuka\'s manga.', '黑泽明《罗生门》（1950年）与《七武士》、小津、手冢治虫之漫画。'),
         tech=G_('B', 'Sony\'s transistor radio (1955) and the revival of shipbuilding.', '索尼晶体管收音机（1955年）与造船业复兴。'),
         gov=G_('A', 'Parliamentary democracy with a professional bureaucracy (MITI) and the 1955 System.', '议会民主与专业官僚（通产省），五五年体制。'),
         soc=G_('B', 'Land reform, universal schooling and rising life expectancy (65 by 1955).', '土地改革、普及教育，预期寿命上升（1955年达65岁）。')),
    dict(econ=G_('A', 'Growth near 10% a year; the second-largest economy in the world from 1968.', '年增长近10%；1968年起为世界第二大经济体。'),
         mil=G_('C', 'Small Self-Defence Forces; security left to the US alliance.', '自卫队规模小；安全依赖美日同盟。'),
         cult=G_('A', 'Kawabata\'s Nobel (1968), anime from Astro Boy (1963) and world-famous film-makers.', '川端康成获诺贝尔奖（1968年），自《铁臂阿童木》（1963年）起之动画与世界知名导演。'),
         tech=G_('A', 'The Shinkansen (1964), the first high-speed railway; leading in steel, ships and electronics.', '新干线（1964年），首条高速铁路；钢铁、造船与电子领先。'),
         gov=G_('A', 'Stable LDP governments and an effective economic bureaucracy.', '稳定之自民党政府与高效经济官僚。'),
         soc=G_('A', 'Universal health insurance and pensions (1961); life expectancy among the highest.', '全民医疗保险与年金（1961年）；预期寿命居世界前列。')),
    dict(econ=G_('A', 'Leading exporter of cars and electronics, largest creditor nation (1985) and the asset bubble.', '汽车与电子出口领先，最大债权国（1985年），资产泡沫。'),
         mil=G_('C', 'Defence spending held near 1% of GDP.', '国防开支维持约国内生产总值1%。'),
         cult=G_('A', 'Manga, anime and video games (Nintendo\'s Famicom, 1983) spread worldwide; the Walkman (1979).', '漫画、动画与电子游戏（任天堂红白机，1983年）风行全球；随身听（1979年）。'),
         tech=G_('A', 'Toyota Production System, industrial robots and half the world\'s memory chips (1980s).', '丰田生产方式、工业机器人，1980年代占世界存储芯片之半。'),
         gov=G_('A', 'Mature parliamentary state despite the Lockheed and Recruit scandals.', '虽有洛克希德与利库路特丑闻，仍为成熟议会制国家。'),
         soc=G_('A', 'Longest life expectancy in the world from the 1980s; low inequality.', '1980年代起预期寿命世界最长；不平等程度低。')),
    dict(econ=G_('A', 'Still the second-largest economy to 2010 despite deflation after the bubble burst.', '泡沫破裂后虽陷通缩，至2010年仍为第二大经济体。'),
         mil=G_('C', 'Self-Defence Forces in UN peacekeeping (1992) and Iraq (2004).', '自卫队参与联合国维和（1992年）与伊拉克（2004年）。'),
         cult=G_('A', 'Pokémon (1996) and Studio Ghibli (Spirited Away, 2003 Oscar) worldwide.', '宝可梦（1996年）与吉卜力（《千与千寻》，2003年奥斯卡）风行世界。'),
         tech=G_('A', 'Hybrid cars (Prius, 1997), robotics and materials at the world frontier.', '混合动力车（普锐斯，1997年）、机器人与材料处世界前沿。'),
         gov=G_('A', 'Electoral reform (1994) and alternation (1993, 2009); frequent changes of prime minister.', '选举改革（1994年）与政党轮替（1993、2009年）；首相更迭频繁。'),
         soc=G_('A', 'Highest life expectancy in the world; universal health care; ageing population.', '世界最高预期寿命；全民医疗；人口老龄化。')),
    dict(econ=G_('A', 'Fourth-largest economy and largest net creditor; a leader in machinery and materials.', '第四大经济体与最大净债权国；机械与材料领先。'),
         mil=G_('B', 'Collective self-defence (2015) and the defence build-up from 2022 toward 2% of GDP.', '集体自卫权（2015年）与2022年起向国内生产总值2%扩充防卫。'),
         cult=G_('A', 'Anime and games remain a global culture industry.', '动画与游戏仍为全球文化产业。'),
         tech=G_('A', 'World frontier in materials, robotics and semiconductor equipment.', '材料、机器人与半导体设备处世界前沿。'),
         gov=G_('A', 'Stable parliamentary government; high government-effectiveness indicators.', '稳定之议会制政府；政府效能指标高。'),
         soc=G_('A', 'Life expectancy about 84 and HDI about 0.92; fast-shrinking population.', '预期寿命约84岁，人类发展指数约0.92；人口快速减少。'))]
flag((JPN, 2), 'Technology A, possible S (the Toyota Production System transformed manufacturing worldwide).', '科技A，可议S（丰田生产方式改变全球制造业）。')
flag((JPN, 1), 'Economy and Technology A (high growth and the Shinkansen); Culture A for the whole period is a candidate for review.', '经济、科技A（高速增长与新干线）；整个时期之文化A待复核。')

MR = [dict(econ=G_('D', 'Collapse after Soviet aid ended: output fell by about a fifth and rationing returned.', '苏联援助终止后经济崩溃：产出下降约五分之一，恢复配给。'),
           mil=G_('C', 'Small army; Soviet troops withdrawn (1992).', '军队规模小；苏军撤离（1992年）。'),
           cult=G_('C', 'Revival of Buddhism, Chinggis Khan and the traditional script.', '佛教、成吉思汗与传统蒙古文复兴。'),
           tech=G_('C', 'Soviet-era industry and pastoral techniques.', '苏联时期工业与游牧技术。'),
           gov=G_('B', 'Peaceful transition to multiparty democracy by agreement (1990).', '经协商和平过渡至多党民主（1990年）。'),
           soc=G_('C', 'Shortages and rising poverty after the end of subsidies; literacy kept.', '补贴终止后物资短缺、贫困上升；识字率维持。')),
      dict(econ=G_('C', 'Privatisation of herds and firms; recovery from the late 1990s with copper and gold.', '牲畜与企业私有化；1990年代末起靠铜金复苏。'),
           mil=G_('C', 'Small forces; UN peacekeeping from 2002.', '军队规模小；2002年起参与联合国维和。'),
           cult=G_('C', 'Free press and the revival of national traditions.', '新闻自由与民族传统复兴。'),
           tech=G_('C', 'Standard technology; mobile telephony from the late 1990s.', '一般技术；1990年代末起移动通信。'),
           gov=G_('B', 'Alternation of governments by elections (1996, 2000, 2004); the 2008 riot.', '选举实现政府更替（1996、2000、2004年）；2008年骚乱。'),
           soc=G_('C', 'Poverty around a third; migration to Ulaanbaatar\'s ger districts.', '贫困率约三分之一；向乌兰巴托蒙古包区迁移。')),
      dict(econ=G_('C', 'Mining boom (Oyu Tolgoi; 17% growth in 2011), then debt crisis and an IMF programme (2017).', '矿业繁荣（奥尤陶勒盖；2011年增长17%），继以债务危机与国际货币基金组织方案（2017年）。'),
           mil=G_('C', 'Small forces and UN peacekeeping contingents.', '军队规模小，派遣联合国维和部队。'),
           cult=G_('C', 'National culture and the traditional script promoted.', '弘扬民族文化与传统蒙古文。'),
           tech=G_('C', 'Mining technology imported with foreign investors.', '随外国投资者引进采矿技术。'),
           gov=G_('B', 'Competitive elections and peaceful alternation amid frequent government changes.', '竞争性选举与和平轮替，政府更迭频繁。'),
           soc=G_('B', 'HDI high (about 0.74); life expectancy about 70; poverty about a quarter.', '人类发展指数高（约0.74）；预期寿命约70岁；贫困率约四分之一。'))]
if MGOV == 'a':
    MR[2] = dict(MR[2]); MR.append(dict(
           econ=G_('C', 'Coal and copper exports to China; recovery after COVID-19.', '对华煤铜出口；新冠疫情后复苏。'),
           mil=G_('C', 'Small forces and UN peacekeeping contingents.', '军队规模小，派遣联合国维和部队。'),
           cult=G_('C', 'Traditional script in official use beside Cyrillic (2025).', '传统蒙古文与西里尔文并用于官方（2025年）。'),
           tech=G_('C', 'Standard technology; digital public services (E-Mongolia, 2020).', '一般技术；数字政务（E-Mongolia，2020年）。'),
           gov=G_('B', 'Parliamentary government with an enlarged State Great Khural (2024); frequent changes of prime minister.', '议会制政府，国家大呼拉尔扩大（2024年）；总理更迭频繁。'),
           soc=G_('B', 'HDI high (about 0.74); life expectancy about 72.', '人类发展指数高（约0.74）；预期寿命约72岁。')))
RAT[MNG] = MR

SRC = 'enwiki;worldstatesmen'
for pid in ALL:
    ids, rows_ = PH[pid], RAT[pid]
    assert len(ids) == len(rows_), (pid, len(ids), len(rows_))
    for i, (sid, g) in enumerate(zip(ids, rows_)):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        if (pid, i) in CAL:
            f['note_en'], f['note_zh'] = CAL[(pid, i)]
        d.set_rating(sid, source=SRC, rated_on='2026-11-10', **f)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source=W)

d.save()
print('S102: switches', SW, 'phases', {k: v for k, v in PH.items()})
