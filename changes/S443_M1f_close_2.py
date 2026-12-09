"""S443 - Stage M1f close, part 2: the data questions of the S442 report, section 7, under rubric 4.7.

Scope (roadmap Stage M1, M1f; S442 report section 7): targeted re-reads, not a full scan, of the cells that rubric v4.6
(S442 D1 revised: three routes to Economy A with a micro-state cap; D11 b: no single restriction decides Social welfare)
put in question, with the carried items (Siam 1809-1851, the S385 later-pass items). Figures:
notes/scripts/s443_m1f_close2_figures.py -> notes/review/S443-M1f-close-2-figures.txt (V-Dem v16 medians over each phase:
income and life expectancy percentiles, output rank, population-weighted percentiles).
Decisions (D1-D12 all a, Xuhui 2026-12-05, "All D1 to D12 approved then"; notes/sessions/2026-12-05-S443-M1f-close-2.md):
  D1  Route 2 to Economy A (total output among the world's three largest, with a second leading fact and the A test):
      the USSR 1964-1985 (second output; first in steel from 1971 and in oil from 1974-1975), Japan 1960-1972 (second
      output from 1968; first shipbuilder from 1956) and the PRC from 2012 (largest output by purchasing power from 2014;
      largest manufacturer from 2010 and merchandise trader) B->A. Kept B with reasons in the report: the USSR 1928-1939,
      1939-1945, 1985-1990, the PRC 1992-2012, India from 2014, the Russian Empire 1801-1905, the German Reich 1939-1945
      | b: all B kept.
  D2  Route 2 against the bottom fifth: where output ranks among the world's three largest, income per head in the bottom
      fifth does not by itself make Economy D; C, B on a named fact, D only on a named breakdown: Qing 1861-1895, the
      Republic of China 1912-1916, 1916-1928, 1928-1937 and the PRC 1949-1958 D->C; Qing 1796-1850 B kept, line re-worded;
      Qing 1850-1861 and China 1937-1949 D kept (war, hyperinflation); India 1950-1991 (ranks 5-9) D kept | b: the bottom
      fifth decides (S431 D11): the five D kept and Qing 1796-1850 B->D.
  D3  B by the top ten in output (G6 v4.6): the Russian Empire 1905-1917, Italy 1876-1900 and 1900-1915, Spain 1902-1923
      and Japan 1912-1932 C->B, each on a named leading sector; the short, war, transitional and stagnant phases kept C
      | b: none (the top ten permits B, the era sessions' C stand).
  D4  The micro-state cap (G6 v4.6): Liechtenstein x3, Monaco x2 and Iceland x2 Economy A->B; Luxembourg 1974- A kept by
      route 3 (the world's second fund centre, its funds sold in some 70 countries), line re-worded | b: Luxembourg B.
  D6  No single restriction decides Social welfare (G9.1 v4.6): the USSR 1928-1939 D->C (the famine of 1930-1933 under a
      tenth, the Gulag and the passport law named, mass schooling, life expectancy 50th pct); Egypt 1820-1841 D kept on the
      plague of 1834-1835 (about a seventh, G9.2), line re-worded; Venezuela 2013-2026 D kept on displacement with hunger
      (G9.2 v4.6), line re-worded; South Africa 1939-1948 D kept unchanged (exclusion from land, work and movement together)
      | b: USSR 1928-1939 D kept.
  D7  Siam 1809-1851 Social welfare C->D: debt slaves and war captives a quarter to a third of the people (Pallegoix,
      resident from 1830; Bowring 1855; Feeny), as under Mongkut (S430 D7) | b: C kept.
  D12 France 2007- Military A->B: with Britain (B) the strongest forces of Europe, below the US, China and Russia; the Sahel
      operations ended in withdrawal (Mali 2022, Niger 2023, Burkina Faso, Chad 2025) | b: Technology A->B as well.
  D5, D8-D11 change no row here (the weighted percentile not adopted; the S385 later-pass items closed; China's Culture B
      kept; the ranking review). D9: rows record rubric 4.7; the documents are written after this script by
      notes/scripts/s443_install_docs.py.
Every row's note names the session, each changed or re-worded cell with its decision and reason, and the source keys
(Xuhui's standing instruction, S379). Run from the repo root:  python changes/S443_M1f_close_2.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES, PART, RUBRIC, TODAY = 'S443', 'M1f close', '4.7', '2026-12-05'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
DN = {'econ': ('Econ', '经济'), 'mil': ('Mil', '军事'), 'cult': ('Cult', '文化'), 'tech': ('Tech', '科技'),
      'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}

RS = {
 'route2': ('G6 v4.6 route 2 (S442 D1): total output among the world\'s three largest (V-Dem median rank) with a second leading '
            'fact named and the A test met: A.',
            'G6 v4.6第二途径（S442 D1）：总产出居世界前三（V-Dem中位排名），并写明第二项领先事实，合乎A的检验：A。'),
 'lift': ('G6 v4.7 (S443 D2): where output ranks among the world\'s three largest, income per head in the bottom fifth does not by '
          'itself make D; with no breakdown named in the phase: C.',
          'G6 v4.7（S443 D2）：总产出居世界前三者，人均收入居末五分之一不单独构成D；本阶段无具名崩坏：C。'),
 'liftb': ('G6 v4.7 (S443 D2): the largest output lifts the bottom-fifth bound; B on the named fact (the top-ten route of G6 v4.6); '
           'grade unchanged.',
           'G6 v4.7（S443 D2）：总产出居首，不受末五分之一之限；依具名事实为B（G6 v4.6前十途径）；等级不变。'),
 'top10': ('G6 v4.6 (S442 D1): total output in the world\'s top ten (V-Dem median rank) permits B; the line names a sustained leading '
           'sector and no breakdown fills the phase (S443 D3): B.',
           'G6 v4.6（S442 D1）：总产出居世界前十（V-Dem中位排名）者可评B；理由写明持续之领先部门，且无崩坏充满本阶段（S443 D3）：B。'),
 'micro': ('G6 v4.6 (S442 D1): a state of under about a million people cannot reach A by income per head alone; no reach that sets '
           'terms across regions is named (route 3): B.',
           'G6 v4.6（S442 D1）：人口约一百万以下之国不得仅凭人均收入评A；未见主导跨区域条件之影响（第三途径）：B。'),
 'route3': ('G6 v4.6 route 3 (S442 D1): the micro-state cap is met by reach that sets the terms of finance across regions, now named; '
            'grade unchanged.',
            'G6 v4.6第三途径（S442 D1）：以主导跨区域金融条件之影响满足小国之限，今写明其事；等级不变。'),
 'onefac': ('G9.1 v4.6 (S442 D11): no single restriction decides Social welfare; the famine (under a tenth, G9.2), the Gulag and '
            'the passport law are named and weighed with schooling and the indicators: C.',
            'G9.1 v4.6（S442 D11）：单一限制不单独决定民生；饥荒（不足十分之一，G9.2）、古拉格与护照制度写明，并与教育及指标合计：C。'),
 'plague': ('the D rests on the plague of 1834-1835, about a seventh of the people (G9.2), not on the return of fleeing peasants, '
            'which is named (G9.1 v4.6); grade unchanged.',
            'D之依据为1834—1835年之疫，约七分之一人口（G9.2），非遣返逃亡农民（写明，G9.1 v4.6）；等级不变。'),
 'displ': ('G9.2 v4.6: the displacement of over a quarter of the people with hunger recorded makes D; the shares are now named; '
           'grade unchanged.',
           'G9.2 v4.6：逾四分之一人口流离且有饥饿之记载者为D；今写明其比例；等级不变。'),
 'peer': ('the A test (G1) asks a place with the world\'s leading powers of the phase (the US, China, Russia); France stands with '
          'Britain (B) as the strongest forces of Europe, and its Sahel operations ended in withdrawal: B (§4.2 v4.6).',
          'A的检验（G1）须与本阶段世界领先之强国（美、中、俄）并列；法国与英国（B）同为欧洲最强之军力，萨赫勒用兵以撤军告终：B（§4.2 v4.6）。'),
 'debt': ('G9.1 v4.6: debt bondage counts (S430 D7); debt slaves and war captives were a quarter to a third of the people while the '
          'phase lasted: D, as under Mongkut.',
          'G9.1 v4.6：债务奴役计入（S430 D7）；本阶段债奴与战俘约占人口四分之一至三分之一：D，同蒙固时期。'),
}

SOURCES = [
 ('s443_ussr_output', 'US Bureau of Mines, Minerals Yearbook 1971 and 1975, "The Mineral Industry of the U.S.S.R."; CIA, "A '
  'comparison of the US and Soviet economies" (1972); World Oil 181:3 (1975), "USSR becomes the World\'s leading oil producer" '
  '(read through search extracts, S443)', 'https://www.osti.gov/biblio/7157353',
  'Soviet steel output was 133 million tons in 1971, 13 million above the United States, and the iron and steel industry held '
  'first place in the world in 1975; the USSR overtook the United States as the leading crude oil producer by 1975; the CIA '
  'put its GNP at the world\'s second (about $550 billion, 1972). Source for S443 D1 (USSR 1964-1985 Economy A by route 2).'),
 ('s443_japan_growth', 'Kyoto University Economic Review, K. Echigo on postwar shipbuilding; Willamette University, "Postwar '
  'economic miracle"; Web Japan, "Economy" (Ministry of Foreign Affairs) (read through search extracts, S443)',
  'https://repository.kulib.kyoto-u.ac.jp/dspace/bitstream/2433/125439/1/ecb0282_035.pdf',
  'Japan reached the top of world shipbuilding in 1956, surpassing Great Britain, and became the world\'s second-largest '
  'economy in 1968, overtaking West Germany, with growth near 10 % a year from 1956 to 1973. Source for S443 D1 (Japan '
  '1960-1972 Economy A by route 2).'),
 ('s443_china_output', 'Congressional Research Service, RL33534 "China\'s Economic Rise" (2014-2015) and IF10110 "China as the '
  'World\'s Largest Economy" (2015); Federal Reserve Bank of San Francisco, "China"; MAPI and UN data on manufacturing value '
  'added (read through search extracts, S443)', 'https://www.everycrsreport.com/reports/IF10110.html',
  'China displaced the United States as the largest manufacturing nation in 2010 (23.2 % of world manufacturing in 2013), '
  'became the largest merchandise trader and, on the IMF\'s purchasing-power estimates, the largest economy in 2014; income '
  'per head about a quarter of the US level. Source for S443 D1 (the PRC from 2012 Economy A by route 2).'),
 ('s443_japan_cotton', 'T. Abe, "The Japanese cotton industry" (LSE, GEHN conference 5); Osaka University discussion paper 99-06 '
  'on the Japanese cotton industry (read through search extracts, S443)',
  'https://www.lse.ac.uk/Economic-History/Assets/Documents/Research/GEHN/GEHNConferences/conf5/AbetextGEHN5.pdf',
  'Cotton textiles became Japan\'s leading export in the 1920s, taking Asian markets from Lancashire; in 1933 Japan surpassed '
  'the United Kingdom in the volume of cotton cloth exports. Source for S443 D3 (Japan 1912-1932 Economy B).'),
 ('s443_luxembourg_funds', 'Luxembourg for Finance, "Asset management: the global fund centre in the heart of Europe" (2019, '
  '2021); Chambers, "Investment Funds 2026: Luxembourg"; Funds Europe on ALFI\'s 25 years (2013) (read through search extracts, '
  'S443)', 'https://chambers.com/practice-guides/guides/investment-funds-2026/luxembourg/law-and-practice',
  'Luxembourg was the first state to implement the UCITS directive (1988), became Europe\'s largest fund centre (1999, again '
  'from 2002) and the world\'s second after the United States, the leading centre for cross-border fund distribution, with its '
  'funds sold in 70-80 countries across Europe, Asia, Latin America and the Middle East. Source for S443 D4 (Luxembourg '
  '1974- Economy A by route 3).'),
 ('s443_egypt_plague', 'Encyclopedia.com, "Diseases" (Middle East); D. Hamed-Troyansky, Past and Present 253 (2021), citing '
  'L. Kuhnke, Lives at Risk: Public Health in Nineteenth-Century Egypt (1990), p. 85 (read through search extracts, S443)',
  'https://www.encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/diseases',
  'The plague of 1834-1835 spread up the Nile despite Muhammad Ali\'s cordons; about a seventh of the Egyptian population '
  'perished (Encyclopedia.com); 75,000 died in Cairo (Kuhnke). One source for the national share: certainty probable. Source '
  'for S443 D6 (Egypt 1820-1841 Social welfare D on G9.2).'),
 ('s443_venezuela_encovi', 'ENCOVI 2017 (UCAB, UCV, USB), reported by Caracas Chronicles (21 February 2018), AFP in El '
  'Espectador and Anales Venezolanos de Nutricion 31(1) (2018); OAS, Preliminary report on the Venezuelan migrant and refugee '
  'crisis (2019) (read through search extracts, S443)', 'https://caracaschronicles.com/2018/02/21/encovi-2017',
  'In the 2017 living-conditions survey of 6,168 households, 64 % reported losing about 11 kg in the year for lack of food and '
  '61.2 % lived in extreme poverty; in 2016 32.5 % ate two or fewer meals a day. With some 7.9 million emigrated since 2014 '
  '(UNHCR, stored in S441). Source for S443 D6 (Venezuela 2013-2026 Social welfare D on G9.2).'),
 ('s443_france_sahel', 'English Wikipedia, "Operation Barkhane" and "French military withdrawal from West Africa (2022-2025)"; Al Jazeera, '
  '"Last French troops leave Mali" (16 August 2022); Euronews, "France\'s military forced out of Sahel region" (31 January 2025) '
  '(read through search extracts, S443)',
  'https://en.wikipedia.org/wiki/Operation_Barkhane',
  'Operation Barkhane formally ended on 9 November 2022 after the Malian junta asked French forces to leave (last troops out in '
  'August 2022); France withdrew from Burkina Faso (February 2023), Niger (December 2023) and Chad (January 2025), and from '
  'Senegal and Ivory Coast by July 2025. Source for S443 D12 (France 2007- Military A to B, with Britain B by S441 D1).'),
 ('s443_siam_slaves', 'D. Feeny, "The decline of property rights in man in Thailand, 1800-1913", Journal of Economic History 49 '
  '(1989), citing J.-B. Pallegoix, Description du royaume Thai ou Siam (1854); Bowring, The Kingdom and People of Siam (1857); '
  'Cruikshank, "Slavery in nineteenth-century Siam", Journal of the Siam Society 63 (1975) (read through search extracts, S443)',
  'https://www.cambridge.org/core/product/539D5EAA6E3DD64327CAEBF177266628',
  'Pallegoix, in Siam from 1830, put slaves, mostly debt bondsmen, at a third of the people (Feeny judges this an overestimate); '
  'Bowring (1855) at much more than a third; Grabowsky up to a quarter: above the 15 % line in any estimate. Source for S443 D7 '
  '(Siam 1809-1851 Social welfare D).'),
]
for sid, cit, url, note in SOURCES:
    d.add_source(sid, cit, url, TODAY, note)

# ------------------------------------------------------------------ cells: {phase: {dim: (grade, en, zh, D, reason, src)}}
CELLS = {}
def put(pid, dim, grade, en, zh, dn, rk, src):
    if dim in CELLS.setdefault(pid, {}):
        raise SystemExit(f'two edits for {pid} {dim}')
    CELLS[pid][dim] = (grade, en, zh, dn, rk, src)

E, S = 'econ', 'soc'
# D1 route 2
put('P01087-05', E, 'A', 'The world\'s second output (V-Dem rank 2), first in steel from 1971 and in oil by 1975; the planned model across Comecon.',
    '总产出居世界第二（V-Dem）；1971年起产钢、1975年前产油皆居世界首位；计划模式行于经互会。', 'D1', 'route2', 's443_ussr_output;vdem_v16')
put('P01127-02', E, 'A', 'The world\'s first shipbuilder from 1956 and second output from 1968, growing near 10 % a year; income per head 84th pct.',
    '1956年起造船量居世界首位，1968年起总产出居第二，年增长近10%；人均收入第84百分位。', 'D1', 'route2', 's443_japan_growth;vdem_v16')
put('P01138-04', E, 'A', 'Largest manufacturer (2010), merchandise trader and, by purchasing power, output (2014); Alipay and WeChat Pay taken up across Asia.',
    '2010年起为最大制造国与货物贸易国，按购买力计2014年起总产出居首；支付宝、微信支付行于亚洲。', 'D1', 'route2', 's443_china_output;vdem_v16')
# D2 route 2 against the bottom fifth
put('P00831-11', E, 'C', 'The world\'s second output (V-Dem); arsenals, mines and the China Merchants company; income per head 4th pct, no breakdown named.',
    '总产出居世界第二（V-Dem）；机器局、矿务与招商局；人均收入第4百分位，未见具名崩坏。', 'D2', 'lift', 'vdem_v16')
put('P01062-05', E, 'C', 'The world\'s second output (V-Dem); treaty-port industry and foreign loans; income per head 7th pct, no breakdown named.',
    '总产出居世界第二（V-Dem）；通商口岸之工业与外债；人均收入第7百分位，未见具名崩坏。', 'D2', 'lift', 'vdem_v16')
put('P01062-01', E, 'C', 'The world\'s second output (V-Dem); Shanghai\'s boom of 1914-1922; income per head 9th pct; warlord wars without a measured collapse.',
    '总产出居世界第二（V-Dem）；1914—1922年上海繁荣；人均收入第9百分位；军阀混战而无崩坏。', 'D2', 'lift', 'vdem_v16')
put('P01062-02', E, 'C', 'The world\'s third output (V-Dem); tariff autonomy and the fabi (1935); income per head 9th pct, no breakdown named.',
    '总产出居世界第三（V-Dem）；关税自主与法币（1935年）；人均收入第9百分位，未见具名崩坏。', 'D2', 'lift', 'vdem_v16')
put('P01138-05', E, 'C', 'The world\'s third output (V-Dem); the first Five-Year Plan\'s 156 Soviet-aided projects; income per head 10th pct, no breakdown.',
    '总产出居世界第三（V-Dem）；一五计划之156项苏援工程；人均收入第10百分位，未见崩坏。', 'D2', 'lift', 'vdem_v16')
put('P00831-03', E, 'B', 'The world\'s largest output (V-Dem rank 1) and an integrated market with the Canton trade; the silver outflow hurt from the 1820s.',
    '总产出居世界首位（V-Dem）及整合之大市场与广州贸易；1820年代起白银外流为害。', 'D2', 'liftb', 'vdem_v16')
# D3 top ten by output
put('P00600-17', E, 'B', 'The world\'s second output (V-Dem); the fastest industrial growth in Europe (1908-1913); the war\'s collapse came at the end (G4.1).',
    '总产出居世界第二（V-Dem）；1908—1913年工业增长欧洲最快；战时崩溃在末年（G4.1）。', 'D3', 'top10', 'vdem_v16')
put('P00870-10', E, 'B', 'The world\'s seventh output (V-Dem); tariffs (1887), Terni steel and the first northern industries; income per head 71st pct.',
    '总产出居世界第七（V-Dem）；1887年关税、特尔尼钢铁与北方初兴之工业；人均收入第71百分位。', 'D3', 'top10', 'vdem_v16')
put('P00870-11', E, 'B', 'The world\'s seventh output (V-Dem); the industrial take-off of the north (Fiat, Pirelli, hydroelectric power); income per head 65th pct.',
    '总产出居世界第七（V-Dem）；北方工业起飞（菲亚特、倍耐力、水电）；人均收入第65百分位。', 'D3', 'top10', 'vdem_v16')
put('P01037-02', E, 'B', 'The world\'s ninth output (V-Dem); the neutral wartime boom, Basque steel and Catalan textiles; income per head 68th pct.',
    '总产出居世界第九（V-Dem）；中立之战时繁荣、巴斯克钢铁与加泰罗尼亚纺织；人均收入第68百分位。', 'D3', 'top10', 'vdem_v16')
put('P01032-02', E, 'B', 'The world\'s seventh output (V-Dem); the wartime boom and cotton cloth taking Asian markets from Lancashire; income per head 58th pct.',
    '总产出居世界第七（V-Dem）；战时繁荣，棉布夺兰开夏之亚洲市场；人均收入第58百分位。', 'D3', 'top10', 's443_japan_cotton;vdem_v16')
# D4 micro-states
for pid, en, zh, src in [
 ('P00869-04', 'Precision industry (Hilti, Ivoclar, Balzers) and trust finance made it among the richest per head; under a million people, no reach across regions.',
  '精密工业（喜利得、义获嘉、巴尔查斯）与信托金融，人均居世界前列；人口不足百万，无跨区域之影响。', 'worldstatesmen_liechtenstein'),
 ('P00869-06', 'Hilti tools, dental materials and trust banking: income per head among the first three (no V-Dem series); under a million people, no reach across regions.',
  '喜利得工具、牙科材料与信托银行：人均收入居世界前三（无V-Dem数据）；人口不足百万，无跨区域影响。', 'worldstatesmen_liechtenstein'),
 ('P00869-05', 'Hilti, dental ceramics and private banking: income per head among the three highest (World Bank); under a million people, no reach across regions.',
  '喜利得、牙科陶瓷与私人银行：人均收入居世界前三（世界银行）；人口不足百万，无跨区域之影响。', 'liechtensteinusa_2025'),
 ('P00948-05', 'Banking, tourism and the casino made it one of the richest states per head; under a million people, no reach across regions.',
  '银行、旅游与赌场使之人均居世界最富之列；人口不足百万，无跨区域之影响。', 'gouv_mc_history'),
 ('P00948-06', 'Banking, luxury tourism and property: income per head among the highest (World Bank); under a million people, no reach across regions.',
  '银行、高端旅游与房地产：人均收入居世界前列（世界银行）；人口不足百万，无跨区域之影响。', 'gouv_mc_history'),
 ('P01109-06', 'Fisheries, geothermal aluminium and banking: income per head 93rd pct (V-Dem); under a million people, the banks\' reach collapsed in 2008.',
  '渔业、地热铝业与银行：人均收入第93百分位（V-Dem）；人口不足百万，银行之扩张于2008年崩溃。', 'vdem_v16'),
 ('P01109-07', 'Fishing, tourism and aluminium after the bank collapse of 2008: income per head 93rd pct (V-Dem); under a million people.',
  '2008年银行崩溃后之渔业、旅游与铝业：人均收入第93百分位（V-Dem）；人口不足百万。', 'vdem_v16')]:
    put(pid, E, 'B', en, zh, 'D4', 'micro', src)
put('P00954-08', E, 'A', 'The world\'s second fund centre after the US, its UCITS funds sold in some 70 countries; ArcelorMittal and SES; income per head 99th pct.',
    '世界第二基金中心（次于美国），UCITS基金行销约七十国；安赛乐米塔尔、SES；人均第99百分位。', 'D4', 'route3', 's443_luxembourg_funds;vdem_v16')
# D6 no single restriction
put('P01087-02', S, 'C', 'The famine of 1930-1933 (5.7-8.7 million, under a tenth), the Gulag and farmers without passports; mass schooling; life expectancy 50th pct.',
    '1930—1933年饥荒（死者不足十分之一）、古拉格与庄员无护照；普及教育；预期寿命第50百分位。', 'D6', 'onefac', 'soviet_famine_1932;s442_soviet_kolkhoz;vdem_v16')
put('P00924-05', S, 'D', 'The plague of 1834-1835 killed about a seventh, 75,000 in Cairo (G9.2); conscription, corvée and the return of fleeing peasants.',
    '1834—1835年之疫死约七分之一，开罗七万五千（G9.2）；征兵、徭役与遣返逃亡农民。', 'D6', 'plague', 's443_egypt_plague;fahmy_mehmed_ali')
put('P01342-03', S, 'D', 'About 7.9 million emigrated, over a quarter (UNHCR), and 64 % lost some 11 kg in 2017 for lack of food (ENCOVI) (G9.2).',
    '约七百九十万人移居国外，逾四分之一；2017年64%之人因缺粮减重约11公斤（ENCOVI）。', 'D6', 'displ', 's443_venezuela_encovi')
# D7 Siam
put('P00899-05', S, 'D', 'Debt slaves and war captives were a quarter to a third of the people (Pallegoix, Bowring); corvée; monastic schooling (G9.1).',
    '债奴与战俘约占人口四分之一至三分之一（帕勒古瓦、鲍林）；徭役；寺院教育（G9.1）。', 'D7', 'debt', 's443_siam_slaves;siam_slavery')

# D12 France
put('P01157-07', 'mil', 'B', 'Nuclear power; Libya (2011) and Mali (2013-2022), then withdrawal from Mali, Niger and Chad: with Britain, below the US, China and Russia.',
    '核大国；用兵利比亚与马里（2013—2022），后撤出马里、尼日尔、乍得：与英国同列，次于美中俄。', 'D12', 'peer', 's443_france_sahel')

# ------------------------------------------------------------------ write the rows
def check_len(sid, f):
    for dim in DIMS:
        assert len(f[f'{dim}_why_en'].split()) <= 25, (sid, dim, len(f[f'{dim}_why_en'].split()), f[f'{dim}_why_en'])
        assert len(f[f'{dim}_why_zh']) <= 50, (sid, dim, len(f[f'{dim}_why_zh']), f[f'{dim}_why_zh'])
ratings = {r['scope_id']: dict(r) for r in d.t['ratings']}
log = []
for sid in sorted(CELLS):
    old = ratings[sid]
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    en = [f'{SES} {PART}, part 2 (rubric {RUBRIC}):']
    zh = [f'{SES} M1f收尾第二部分（评分标准{RUBRIC}）：']
    srcs = []
    for dim in DIMS:
        if dim not in CELLS[sid]:
            continue
        g, l_en, l_zh, dn, rk, src = CELLS[sid][dim]
        a = old[dim]
        assert old[f'{dim}_why_en'] != l_en, (sid, dim, 'line unchanged')
        if rk in ('liftb', 'route3', 'plague', 'displ'): assert a == g, (sid, dim, a, g)
        else: assert a != g, (sid, dim, a, g, 'no change')
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = g, l_en, l_zh
        r_en, r_zh = RS[rk]; g_en, g_zh = DN[dim]
        if a != g:
            en.append(f'Changed {g_en} {a}->{g} ({dn} a): {r_en}'); zh.append(f'改{g_zh}{a}->{g}（{dn} a）：{r_zh}')
        else:
            en.append(f'{g_en} {g} kept, line re-worded ({dn} a): {r_en}'); zh.append(f'{g_zh}{g}维持，理由改写（{dn} a）：{r_zh}')
        log.append((sid, dim, a, g, dn))
        for s in src.split(';'):
            if s not in srcs: srcs.append(s)
    src = ';'.join(srcs)
    en.append(f'Other cells kept. Source: {src}.'); zh.append(f'其余各格维持。来源：{src}。')
    check_len(sid, f)
    f['note_en'] = (old['note_en'] + ' ' if old['note_en'] else '') + ' '.join(en)
    f['note_zh'] = old['note_zh'] + ''.join(zh)
    d.set_rating(sid, source=src, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    for q in ('dur', 'area', 'pop'):
        assert new[q] == old[q], (sid, q, old[q], new[q])

ch = [x for x in log if x[2] != x[3]]
print(f'{SES}: {len(CELLS)} rows rewritten; {len(log)} cells re-read or re-worded; {len(ch)} grade changes')
for sid, dim, a, b, dn in log:
    print(f'  {sid} {dim}: {a} -> {b}  ({dn})')
d.save()
