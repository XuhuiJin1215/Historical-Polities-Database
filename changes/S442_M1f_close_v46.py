"""S442 - Stage M1f close, part 1: rubric v4.6. The seven modern rubric anchors (nos. 23, 24, 26-30) re-fixed against
the A test, the S test and the readings of M1f (S427-S441).

Scope (roadmap Stage M1, M1f; S427 D1, D2). The era sessions of M1f left the anchors untouched because their grades and
lines are fixed in the rubric (section 5) and change only by a rubric amendment. This script rewrites their seven rating
rows under rubric 4.6, all six qualitative cells each, the Governance line in the five-test form:
  no. 23 P00859-04 United Kingdom, Waterloo to the Second Reform Act (1815-1867)     era E09
  no. 24 P01087-04 USSR, Postwar reconstruction and the early Cold War (1945-1964)     era E11
  no. 26 P01174-04 Ghana, the Fourth Republic (1993-)                                  era E12
  no. 27 P01207-04 Singapore, Lee Kuan Yew's Singapore (1965-1991)                     era E11
  no. 28 P01175-03 Mali, the Third Republic (1992-2012)                                era E12
  no. 29 P01163-09 Zaire, the Shaba wars and the debt crisis (1977-1990)               era E11
  no. 30 P01343-01 Somalia, the Transitional National Government (2000-2004)           era E12
The documents of the amendment (docs/rating-rubric.md v4.6: the readings carried from S427-S441 written into G1, G6, G8,
G9 and section 4, section 5 anchors, section 6 note; docs/rating-ladder.md v4.6: eras E09-E12 closed; docs/prompts/
rating-v1.md; RUBRIC_VERSION in scripts/build.py; the default in scripts/edit_ops.py) are written after it by
notes/scripts/s442_install_docs.py. The ladder amendments of E09-E12 are documents only (the data carry those grades from
S428-S441 and, for the anchors, from this script).

Calls (decided by Xuhui in S442: D1 revised to three routes to Economy A with a micro-state cap, D11 b, the rest a; see notes/sessions/2026-12-05-S442-M1f-close-1.md):
  D10 Anchor 23, UK 1815-1867: Economy, Military, Technology and Governance S kept with the reach named (the S test, cell
      by cell, S427 D2); Culture S->A (with Paris and the German lands a centre of the age, as the phases either side,
      S428 and S432); Social welfare B kept, the Irish and Indian famines inside the stored empire named (G9.2 reading 4)
      | b1: Culture S kept; b2: Governance A (the Westminster model's reach came later).
  D11 Anchor 24, USSR 1945-1964 (decided b, with D1 revised): grades kept, lines rewritten. Economy A by route 2 of G6
      v4.6 (the world's second output, about 12 %; the planned heavy-industry model taken up across Comecon and China);
      Social welfare B on schooling, health care, food supply and housing (life expectancy 76th pct); the passport law is
      named but no single restriction decides Social welfare (G9.1 v4.6).
  D12 Anchor 26, Ghana 1993-: grades kept; Culture B on hiplife and azonto, made in the phase (highlife and kente credited
      earlier, G4.2); the 2022 default named late in the phase (G4.1) | b: Culture C.
  D13 Anchor 27, Singapore 1965-1991: Economy A->B (income 74th pct; the Asian Dollar Market of 1968 as the innovation),
      Technology B->C (received techniques; the port is Economy, G3.1), Social welfare A->B (life expectancy 78th pct,
      below the top tenth; HDB and CPF named); Governance A, Military C, Culture C kept | b1: Economy A; b2: Technology B;
      b3: Social welfare A.
  D14 Anchor 28, Mali 1992-2012: Economy C->D (income 9th pct, D11 reading); Military D->C (the Tuareg risings are civil
      war read under Governance; the north fell in 2012, at the phase's end, G4.1); Culture B, Technology C, Governance C,
      Social welfare D kept | b: Military D.
  D15 Anchor 29, Zaire 1977-1990: grades kept, lines rewritten (income 15th pct and a fall of a quarter; the French,
      Moroccan and Belgian troops of Shaba named; life expectancy 16th pct).
  D16 Anchor 30, Somalia 2000-2004: grades kept, lines rewritten (income 20th pct; Ethiopian forces in Gedo and Bay named
      for Military D; life expectancy 8th pct) | b: Military C (the factions were Somali; Ethiopia's raids not an
      occupation of the TNG's own lands).
  D17 Rows record rubric 4.6; the 7,941 rows of M1c-M1f stay on 4.0-4.5.
Every row's note names the session, each changed or re-worded cell with its decision and reason, and the source keys
(Xuhui's standing instruction, S379). Run from the repo root:  python changes/S442_M1f_close_v46.py
then  python ../notes/scripts/s442_install_docs.py .
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES, PART, RUBRIC, TODAY = 'S442', 'M1f close', '4.6', '2026-12-05'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
DN = {'econ': ('Econ', '经济'), 'mil': ('Mil', '军事'), 'cult': ('Cult', '文化'), 'tech': ('Tech', '科技'),
      'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}
ZT = {'O': '秩', 'A': '行', 'L': '法', 'S': '更', 'I': '整'}

# ---------------------------------------------------------------- reasons
RS = {
 'reach': ('the S test read cell by cell (S427 D2): the S row met, reach across continents and a lasting effect; the line names the reach (G1).',
           'S的检验逐格判读（S427 D2）：合乎S档，影响跨越大洲且持久；理由写明其影响范围（G1）。'),
 'cmp': ('A test met; the line names the comparison (G7).', '合乎A的检验；理由写明所比较之对象（G7）。'),
 'u_cult': ('the S test asks for a defining case of all history; Britain\'s letters and thought of 1815-1867 stood with Paris and the '
            'German lands as one of the age\'s centres, as in the phases before and after (S428, S432): A.',
            'S的检验须为全史典范；1815—1867年英国之文学与思想与巴黎、德意志诸邦并为当世中心之一，同前后阶段（S428、S432）：A。'),
 'u_soc': ('Factory Acts and public health are named livelihood facts (G9.3); the Irish famine and the Indian famines of 1837-1838, '
           '1860-1861 and 1866, inside the stored empire, killed about 2 % (G9.2 reading 4): B at most.',
           '工厂法与公共卫生为具名生计事实（G9.3）；爱尔兰饥荒与1837—1838、1860—1861、1866年印度诸饥荒在所存帝国之内，死者约百分之二（G9.2读法四）：至多B。'),
 'top10': ('from 1800 Economy A needs income per head in about the top tenth (S427 D4 a; G6 v4.6); the V-Dem median over the '
           'phase is lower, and the B row holds on the named fact.',
           '1800年后经济评A须人均收入约居前十分之一（S427 D4 a；G6 v4.6）；本阶段V-Dem中位数较低，具名事实足当B档。'),
 'top10s': ('from 1800 Social welfare A needs the indicator in about the top tenth (S427 D4 a; G6 v4.6); life expectancy (V-Dem) is '
            'lower: B on the named livelihood facts (G9.3).',
            '1800年后民生评A须指标约居前十分之一（S427 D4 a；G6 v4.6）；V-Dem预期寿命较低：依具名生计事实为B（G9.3）。'),
 'u_soc24': ('Social welfare weighs schooling, health care, food supply and housing together; a restriction on movement is named but does '
             'not decide alone (G9.1 v4.6, S442 D11 b): life expectancy 76th pct, universal schooling and health care: B (G9.3).',
             '民生合计教育、医疗、粮食供应与住房；迁徙限制写明而不单独定级（G9.1 v4.6，S442 D11 b）：预期寿命第76百分位，普及教育与医疗：B（G9.3）。'),
 'route2': ('G6 v4.6 (S442 D1): A by route 2, total output among the world\'s three largest, with a second leading fact named.',
            'G6 v4.6（S442 D1）：依第二途径为A，总产出居世界前三，并写明第二项领先事实。'),
 'pass': ('collective farmers, 31.4 % of the people at the census of 1959, had no internal passports and were bound to their farms '
          'until the law of 1974: bondage of over a fifth from 1800 (G9.1), as read for 1928-1939 (S433 D7).',
          '集体农庄庄员占1959年普查人口31.4%，无国内护照，至1974年之法前皆被束缚于农庄：1800年后五分之一以上之人身依附（G9.1），同1928—1939年之读法（S433 D7）。'),
 'recv': ('techniques received from abroad and used as others used them are the ordinary toolkit (G3.1, v4.1); the port and the '
          'refinery are Economy facts.',
          '自外传入而沿用如常之技术为通行技术（G3.1，v4.1）；港口与炼油属经济事实。'),
 'bot': ('income per head in the world\'s bottom fifth (V-Dem, at or below the 20th pct): D (G6 v4.6; S430-S441 D11).',
         '人均收入居世界末五分之一（V-Dem，第20百分位以下）：D（G6 v4.6；S430—S441 D11）。'),
 'civ': ('Military D needs an invader, occupier or patron named (§4.2 v4.6); the Tuareg risings are civil war, read under Governance, '
         'and the loss of the north in 2012 fell at the phase\'s end (G4.1).',
         '军事评D须写明入侵者、占领者或庇护者（§4.2 v4.6）；图阿雷格起事属内战，于治理中判读；2012年失北部在阶段末（G4.1）。'),
 'g42': ('the line names forms made in the phase (G4.2, credit once where made): hiplife (1997) and azonto (2011), taken up in '
         'neighbouring states; highlife and kente are earlier.',
         '理由改举本阶段所创之形式（G4.2，一事计于其产生之地）：希普莱夫（1997年）与阿宗托（2011年）为邻国所取；海莱夫与肯特布属更早。'),
 'named': ('the line names the deciding fact and the measure (G7; G6 v4.6); grade unchanged.',
           '理由写明决定等级之事实与尺度（G7；G6 v4.6）；等级不变。'),
 'pat': ('the invader or patron is named (§4.2 v4.6); grade unchanged.', '写明入侵者或庇护者（§4.2 v4.6）；等级不变。'),
 'tests': ('the line names the deciding tests in the five-test form (G7, G8); grade unchanged.',
           '理由按五项检验之格式写明决定性检验（G7、G8）；等级不变。'),
 'lab': ('the stored line was a label or a regional yardstick (G10, G1); the line now names the dimension\'s own facts.',
         '原理由为标签或区域标尺（G10、G1）；改写为本维度自身之事实。'),
}
SOURCES = [
 ('s442_soviet_kolkhoz', 'CIA FOIA, "The 1959 census of the USSR" (distribution by social class); Cambridge, Ageing and Society, '
  '"Income maintenance for the Soviet aged" (n. 8, citing Narodnoe khozyaistvo SSSR 1979); English Wikipedia, "Passport system in '
  'the Soviet Union"; Cambridge review of A. Baiburin, The Soviet Passport (read through search extracts, S442)',
  'https://en.wikipedia.org/wiki/Passport_system_in_the_Soviet_Union',
  'At the census of January 1959 the population of 208.8 million was 68.3 % workers and employees and 31.4 % kolkhoz peasantry; '
  'kolkhozniks and individual peasants had no internal passports from the decree of 27 December 1932, and passports were issued '
  'to the rural population only under the statute of 28 August 1974. Source for S442 D11 (anchor 24 Social welfare: the passport law named, B on the indicators).'),
 ('s442_asian_dollar', 'NBER chapter c8569 (Singapore as a financial centre); Federal Reserve Bank of San Francisco Economic Review '
  '1983/1, "The Asian dollar market"; C. R. Schenk, "The origins of the Asia dollar market 1968-1986", Financial History Review 27 '
  '(2020); MAS, speech of PM Lee Hsien Loong, 7 October 2021 (read through search extracts, S442)',
  'https://www.mas.gov.sg/news/speeches/2021/speech-by-prime-minister-lee-hsien-loong-at-the-mas50-partners-appreciation-evening-on-7-october-2021',
  'Singapore was the first in Asia to let a foreign bank run an offshore unit (the Asian Currency Unit, Bank of America, 1968), '
  'created by removing the withholding tax on non-residents\' foreign-currency deposits; the market grew from $30.5 million to '
  '$85 billion by 1981. Source for S442 D13 (anchor 27 Economy B).'),
 ('s442_somalia_ethiopia', 'GlobalSecurity.org, "2nd War with Somalia - 1998-1999" and "Somalia south"; The New Humanitarian, '
  '"Ethiopia denies military personnel in Somalia" (2 January 2002); English Wikipedia, "War in Somalia (2006-2009)" (read '
  'through search extracts, S442)', 'https://www.globalsecurity.org/military/world/war/ethiopia3.htm',
  'Ethiopia did not at first recognise the Transitional National Government (2000), went on raiding in Gedo and backed warlord '
  'factions opposed to it (the SRRC, based at Baidoa); reports of January 2002 put Ethiopian troops in Garowe and the Bay region '
  'around Baidoa. Source for S442 D16 (anchor 30 Military D).'),
 ('s442_hiplife', 'English Wikipedia, "Hiplife" and "Makaa Maka"; Music in Africa, "Hiplife in Ghana"; Recording Academy, "10 '
  'Ghanaian hiplife artists to know"; Graphic Showbiz, "Hiplife and Azonto" (read through search extracts, S442)',
  'https://en.wikipedia.org/wiki/Hiplife',
  'Hiplife, a Ghanaian fusion of hip hop and highlife in Akan, grew from the 1990s (Reggie Rockstone\'s Makaa Maka, 1997) and '
  'spread through West Africa and abroad; it gave rise to azonto and asakaa. Source for S442 D12 (anchor 26 Culture B).'),
 ('s442_india_famines', 'English Wikipedia, "Timeline of major famines in India during British rule" and "Agra famine of 1837-1838" '
  '(read through search extracts, S442)', 'https://en.wikipedia.org/wiki/Timeline_of_major_famines_in_India_during_British_rule',
  'Agra famine of 1837-1838, about 800,000 dead; Upper Doab famine of 1860-1861, about 2 million; Orissa famine of 1866, about '
  '1 million. Source for S442 D10 (anchor 23 Social welfare B, with the Irish famine of 1845-1852, inside the stored empire of '
  'about 270 million).'),
 ('s442_mali_2012', 'English Wikipedia, "Tuareg rebellion (2012)" and "2012 Malian coup d\'etat"; Encyclopaedia Britannica, "Mali: '
  '2012 coup and warfare in the north"; IRIN, "Mali: a timeline of northern conflict" (5 April 2012) (read through search extracts, S442)',
  'https://en.wikipedia.org/wiki/Tuareg_rebellion_(2012)',
  'The rebellion began on 16-17 January 2012; President Touré was overthrown on 22 March 2012; Kidal, Gao and Timbuktu fell on '
  'three consecutive days and the MNLA declared Azawad on 6 April 2012; earlier Tuareg rebellions 1990-1996 and 2007-2009. Source '
  'for S442 D14 (anchor 28 Military C).'),
 ('s442_ghana_default', 'IMF, "Ghana: Transforming a Crisis into a Journey Toward Prosperity" (29 January 2024) and Country Report '
  '23/168; Al Jazeera, "Ghana suspends payment of most external debts" (20 December 2022) (read through search extracts, S442)',
  'https://www.imf.org/en/News/Articles/2024/01/29/cf-ghana-transforming-a-crisis-into-a-journey-toward-prosperity',
  'Ghana suspended payments on most external debt on 19 December 2022; inflation reached 54 % in December 2022 and fell to 23 % '
  'in December 2023 under an IMF programme. Source for S442 D12 (anchor 26 Economy C).'),
]

# anchor: (number, era, phase, tests, {dim: (grade, line_en, line_zh, D-number, reason key)}, source keys)
A = [
 (23, 'E09', 'P00859-04', '+ + + + 0', {
  'econ': ('S', 'The gold standard (1821) and the City of London financed and priced the world\'s trade; income per head 100th pct (V-Dem): terms set across continents.',
           '金本位（1821年）与伦敦城为世界贸易融资定价；人均收入第100百分位（V-Dem）：主导各洲。', 'D10', 'reach'),
  'mil': ('S', 'The Royal Navy held every ocean, from the Opium War (1839-1842) to the Crimea and the Indian rising (1857): a military order across continents.',
          '皇家海军称雄各洋，自鸦片战争（1839—1842年）至克里米亚与印度起义：跨洲之军事秩序。', 'D10', 'reach'),
  'cult': ('A', 'Scott, Byron and Dickens, read and translated across Europe and America, and Mill\'s liberalism: with Paris and the German lands a centre (A test).',
           '司各特、拜伦与狄更斯之作译行欧美，及密尔之自由主义：与巴黎、德意志诸邦并为中心（A的检验）。', 'D10', 'u_cult'),
  'tech': ('S', 'Stephenson\'s Rocket (1829), the electric telegraph (1837) and the Bessemer process (1856) spread worldwide and transformed productivity over the long term.',
           '“火箭号”机车（1829年）、电报（1837年）与贝塞麦法（1856年）传遍世界，长期改变生产力。', 'D10', 'reach'),
  'gov': ('S', 'Order, Administration (census; civil registration, 1837; the 1854 civil-service reform), Law and Succession strong; Ireland ordinary; the Westminster model taken up across continents.',
          '秩序、行政（普查、民事登记、1854年文官改革）、法令、更替皆强；整合一般；议会模式为各洲所采。', 'D10', 'reach'),
  'soc': ('B', 'Factory Acts (1833, 1847) and the Public Health Act (1848); the Irish and Indian famines killed about 2 % of the stored empire (G9.2).',
          '工厂法（1833、1847年）与公共卫生法（1848年）；爱尔兰与印度饥荒死者约占帝国2%。', 'D10', 'u_soc'),
 }, ('vdem_v16', 's442_india_famines')),
 (24, 'E11', 'P01087-04', '+ + 0 0 +', {
  'econ': ('A', 'The world\'s second output (about 12 %, V-Dem), rebuilt by 1950; its planned heavy-industry model taken up across Comecon and China.',
           '总产出居世界第二（约12%，V-Dem），1950年前重建；计划重工业模式为经互会与中国所取法。', 'D11', 'route2'),
  'mil': ('S', 'Second nuclear power (1949), first ICBM (1957), the Warsaw Pact from Berlin to the Pacific: with the US the world\'s military order.',
          '第二个核国家（1949年）、首枚洲际导弹（1957年），华约自柏林至太平洋：与美国共为世界军事秩序。', 'D11', 'reach'),
  'cult': ('A', 'Socialist realism, the Bolshoi\'s tours and Soviet film (The Cranes Are Flying, 1957) were taken up from Berlin to Beijing: with the US and France.',
           '社会主义现实主义、大剧院巡演与苏联电影（《雁南飞》，1957年）自柏林至北京皆取法：与美、法并列。', 'D11', 'cmp'),
  'tech': ('A', 'Sputnik (1957), Gagarin\'s flight (1961) and the first nuclear power station (Obninsk, 1954): with the US at the frontier, to lasting military advantage.',
           '人造卫星（1957年）、载人航天（1961年）与首座核电站（1954年）：与美国同居前沿。', 'D11', 'cmp'),
  'gov': ('B', 'Order, Administration (Gosplan, the ministries) and Integration strong; Law ordinary: late-Stalin purges, then rehabilitation (1956); Succession ordinary: the 1953 struggle.',
          '秩序、行政（计委与各部）、整合皆强；法令一般：晚期清洗，1956年平反；更替一般：1953年之争。', 'D11', 'tests'),
  'soc': ('B', 'Universal schooling and health care, rationing ended (1947), mass housing from 1956; life expectancy 76th pct (V-Dem); farmers without passports.',
          '普及教育与医疗，1947年废配给，1956年起大建住房；预期寿命第76百分位；庄员无护照。', 'D11', 'u_soc24'),
 }, ('vdem_v16', 's442_soviet_kolkhoz')),
 (26, 'E12', 'P01174-04', '+ 0 0 + 0', {
  'econ': ('C', 'Gold, cocoa and oil (from 2010); income per head 26th pct (V-Dem), above the bottom fifth; the 2022 default came late (G4.1).',
           '黄金、可可与石油；人均收入第26百分位（V-Dem），高于末五分之一；2022年违约在阶段末。', 'D12', 'named'),
  'mil': ('C', 'No war and no invader; its battalions served in UN missions under UN command (Lebanon, Liberia): holding its own.',
          '无战事亦无入侵者；其营队在联合国指挥下参与维和（黎巴嫩、利比里亚）：自保有余。', 'D12', 'named'),
  'cult': ('B', 'Hiplife, made in Accra from Reggie Rockstone\'s Makaa Maka (1997), and azonto (2011) were taken up across West Africa; highlife and kente are earlier.',
           '希普莱夫（1997年起）与阿宗托舞（2011年）行于西非诸国；海莱夫与肯特布属更早阶段。', 'D12', 'g42'),
  'tech': ('C', 'Mobile money and cocoa processing on techniques received from abroad (G3.1); no invention named: the ordinary toolkit of its era.',
           '移动支付与可可加工循外来技术（G3.1）；未见发明：当世通行技术。', 'D12', 'lab'),
  'gov': ('B', 'Succession strong (transfers by election in 2001, 2009, 2017, 2025); Order strong: no civil war, local Bawku and Dagbon clashes; the rest ordinary.',
          '更替强（2001、2009、2017、2025年依选举交接）；秩序强：无内战；余项一般。', 'D12', 'tests'),
  'soc': ('C', 'Health insurance (2003) and free senior high schooling (2017); life expectancy 22nd pct (V-Dem), just above the bottom fifth.',
          '健康保险（2003年）与免费高中（2017年）；预期寿命第22百分位（V-Dem），略高于末位。', 'D12', 'named'),
 }, ('vdem_v16', 's442_hiplife', 's442_ghana_default')),
 (27, 'E11', 'P01207-04', '+ + + + +', {
  'econ': ('B', 'The Asian Dollar Market (1968), a refinery and container port of the first rank; income per head 74th pct (V-Dem), below the top tenth.',
           '亚洲美元市场（1968年）及一流炼油与集装箱港；人均收入第74百分位（V-Dem），未及前十分之一。', 'D13', 'top10'),
  'mil': ('C', 'National service from 1967 and a deterrent force; no war, and the British forces left in 1971: holding its own.',
          '1967年起国民服役，建立威慑力量；无战事，英军1971年撤离：自保有余。', 'D13', 'named'),
  'cult': ('C', 'A multiracial national culture of ordinary reach; no form taken up abroad (G1).',
           '多元种族之国家文化，影响一般；无为他国所取法之形式（G1）。', 'D13', 'lab'),
  'tech': ('C', 'Electronics assembly and refining on techniques received from abroad (G3.1); the container port is Economy: the ordinary toolkit.',
           '电子组装与炼油循外来技术（G3.1）；集装箱港属经济：当世通行技术。', 'D13', 'recv'),
  'gov': ('A', 'Order, Administration (merit service; V-Dem 99th pct), Law (CPIB), Succession (Goh, 1990) and Integration strong: with the ladder\'s Japan and West Germany.',
          '秩序、行政（择优文官）、法令（贪污调查局）、更替（1990年）、整合皆强：与日本、西德并列。', 'D13', 'cmp'),
  'soc': ('B', 'Public housing for most citizens (HDB) and the Central Provident Fund; life expectancy 78th pct (V-Dem), below the top tenth.',
          '多数国民住组屋（建屋局）及中央公积金；预期寿命第78百分位（V-Dem），未及前十分之一。', 'D13', 'top10s'),
 }, ('vdem_v16', 's442_asian_dollar')),
 (28, 'E12', 'P01175-03', '0 - 0 + -', {
  'econ': ('D', 'Gold and cotton exports; income per head 9th pct (V-Dem), in the world\'s bottom fifth (G6).',
           '黄金与棉花出口；人均收入第9百分位（V-Dem），居世界末五分之一（G6）。', 'D14', 'bot'),
  'mil': ('C', 'The Tuareg risings (1990-1996, 2007-2009) were civil wars read under Governance; the north fell in 2012, at the phase\'s end (G4.1).',
          '图阿雷格起事属内战，归治理；北部2012年失陷，在阶段末（G4.1）；无外敌入侵。', 'D14', 'civ'),
  'cult': ('B', 'Ali Farka Touré\'s and Toumani Diabaté\'s Grammy-winning records and the Festival in the Desert (2001): Malian music heard worldwide.',
           '阿里·法尔卡·图雷与图马尼·贾巴特之格莱美获奖唱片及沙漠音乐节（2001年）：马里音乐闻于世界。', 'D14', 'named'),
  'tech': ('C', 'Cotton ginning and gold mining on techniques received from abroad (G3.1); no invention named: the ordinary toolkit.',
           '轧棉与金矿循外来技术（G3.1）；未见发明：当世通行技术。', 'D14', 'lab'),
  'gov': ('C', 'Succession strong (Konaré to Touré by election, 2002); Administration weak (fiscal capacity 18th pct, V-Dem); Integration weak: Tuareg risings, the north loosely held.',
          '更替强（2002年依选举交接）；行政弱（财政能力第18百分位）；整合弱：图阿雷格起事。', 'D14', 'tests'),
  'soc': ('D', 'Life expectancy 12th pct and schooling 2nd pct (V-Dem), in the world\'s bottom fifth; the droughts of 2005 and 2010.',
          '预期寿命第12、受教育年限第2百分位（V-Dem），居世界末五分之一；2005与2010年旱灾。', 'D14', 'named'),
 }, ('vdem_v16', 's442_mali_2012')),
 (29, 'E11', 'P01163-09', '0 - - 0 0', {
  'econ': ('D', 'Copper revenue diverted and debt rescheduled (1976-1990); income per head 15th pct (V-Dem), falling by a quarter: the bottom fifth.',
           '铜业收入被侵吞，债务屡次重组；人均收入第15百分位（V-Dem），降四分之一：居末五分之一。', 'D15', 'named'),
  'mil': ('D', 'French Legionnaires, Moroccan and Belgian troops drove back the Shaba invasions (1977, 1978): the patrons named (§4.2 D).',
          '法国外籍军团、摩洛哥与比利时军队击退沙巴入侵（1977、1978年）：庇护者写明（§4.2 D）。', 'D15', 'pat'),
  'cult': ('B', 'Congolese rumba and soukous (Franco, Papa Wemba), heard across Africa and in Paris: a distinctive form, below the era\'s centres.',
           '刚果伦巴与苏库斯（佛朗哥、帕帕·文巴）传遍非洲及巴黎：形式独特，不及当世中心。', 'D15', 'named'),
  'tech': ('C', 'Copper and cobalt mining on techniques received from abroad (G3.1); the Inga dams\' power is Economy: the ordinary toolkit.',
           '铜钴采矿循外来技术（G3.1）；英加水坝之电力属经济：当世通行技术。', 'D15', 'lab'),
  'gov': ('C', 'Administration and Law weak: unpaid officials extorting, revenue diverted to Mobutu; Order ordinary: Shaba repelled with foreign troops; Succession untested.',
          '行政与法令弱：官员欠薪勒索，财政流入蒙博托；秩序一般：沙巴之役赖外军击退；更替未经检验。', 'D15', 'tests'),
  'soc': ('D', 'Food shortages and failing services; life expectancy 16th pct (V-Dem), in the world\'s bottom fifth; civil servants\' pay fell to pittances.',
          '粮食短缺、公共服务衰败；预期寿命第16百分位（V-Dem），居世界末五分之一；公务员薪俸微薄。', 'D15', 'named'),
 }, ('vdem_v16',)),
 (30, 'E12', 'P01343-01', '- - - 0 -', {
  'econ': ('D', 'No central bank or national budget; remittances and livestock; income per head 20th pct (V-Dem), at the line of the bottom fifth.',
           '无中央银行与国家预算；侨汇与牲畜；人均收入第20百分位（V-Dem），在末五分之一线上。', 'D16', 'named'),
  'mil': ('D', 'Ethiopian forces raided Gedo and backed the rival SRRC factions at Baidoa (2000-2002): an invader named; the TNG had only militias.',
          '埃塞俄比亚军队袭击盖多并扶持拜多阿之对立派系（2000—2002年）：入侵者写明；过渡政府仅有民兵。', 'D16', 'pat'),
  'cult': ('C', 'Limited evidence; oral poetry and the Somali language carried on, with no new form taken up abroad (G5).',
           '证据有限；口头诗歌与索马里语延续，无为他国所取法之新形式（G5）。', 'D16', 'lab'),
  'tech': ('C', 'Mobile telephony and hawala transfers on techniques received from abroad (G3.1); collapse is not a missing technique: the ordinary toolkit.',
           '移动电话与哈瓦拉汇款循外来技术（G3.1）；国家崩溃非技术缺失：当世通行技术。', 'D16', 'lab'),
  'gov': ('D', 'Order, Administration, Law and Integration weak: warlords held most of Mogadishu, no revenue, Puntland apart; territory under control 35 % (V-Dem).',
          '秩序、行政、法令、整合皆弱：军阀据首都大部，无财政收入，邦特兰自立；控制领土35%（V-Dem）。', 'D16', 'tests'),
  'soc': ('D', 'Life expectancy 8th pct (V-Dem) and nearly a quarter of children dead before five: the world\'s bottom fifth.',
          '预期寿命第8百分位（V-Dem），近四分之一儿童五岁前夭折：居世界末五分之一。', 'D16', 'named'),
 }, ('vdem_v16', 's442_somalia_ethiopia')),
]

def rule(tests):
    t = tests.split(); tot = sum({'+': 1, '0': 0, '-': -1}[c] for c in t); weak = t.count('-')
    if tot >= 4 and weak == 0: return 'A', tot
    if tot >= 2 and t[0] != '-': return 'B', tot
    if t[0] == '-' and tot <= -2: return 'D', tot
    return 'C', tot

def tests_line(tests, tot, grade):
    t = tests.split()
    return ('Governance tests ' + ' '.join(f'{k}{v}' for k, v in zip('OALSI', t)) +
            f' (+ strong, 0 ordinary, - weak; total {tot:+d}) -> {grade} by G8.3.'.replace('total +0', 'total 0'),
            '治理五项 ' + ' '.join(f'{ZT[k]}{v}' for k, v in zip('OALSI', t)) +
            f'（+强、0一般、-弱；合计{tot:+d}），按G8.3为{grade}。'.replace('合计+0', '合计0'))

def check_len(sid, f):
    for dim in DIMS:
        assert len(f[f'{dim}_why_en'].split()) <= 25, (sid, dim, len(f[f'{dim}_why_en'].split()), f[f'{dim}_why_en'])
        assert len(f[f'{dim}_why_zh']) <= 50, (sid, dim, len(f[f'{dim}_why_zh']), f[f'{dim}_why_zh'])

for sid, cit, url, note in SOURCES:
    d.add_source(sid, cit, url, TODAY, note)

ratings = {r['scope_id']: dict(r) for r in d.t['ratings']}
log = []
assert len(A) == 7
for num, era, sid, tests, cells, srcs in A:
    old = ratings[sid]
    assert old['rubric_version'] == '3.1' and old['note_en'].startswith(f'Rubric anchor no. {num} '), (sid, old['rubric_version'])
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    grade, tot = rule(tests)
    gg = cells['gov'][0]
    # S = A by the tests plus the S test (G8.3)
    assert grade == gg or (gg == 'S' and grade == 'A'), (sid, grade, gg)
    en = [f'{SES} {PART}, part 1 (rubric {RUBRIC}): anchor no. {num} re-fixed against the A test, the S test and the M1f readings '
          f'(era {era}); grades and lines as in docs/rating-rubric.md section 5, v4.6.']
    zh = [f'{SES} M1f收尾第一部分（评分标准{RUBRIC}）：锚定政权第{num}号依A的检验、S的检验与M1f之读法（{era}时代）重定；等级与理由见docs/rating-rubric.md第5节（v4.6）。']
    for dim in DIMS:
        g, l_en, l_zh, dn, rkey = cells[dim]
        r_en, r_zh = RS[rkey]
        a = old[dim]
        assert old[f'{dim}_why_en'] != l_en, (sid, dim, 'line unchanged')
        if rkey in ('named', 'pat', 'tests', 'lab', 'reach', 'cmp', 'g42', 'route2', 'u_soc24'):
            assert a == g, (sid, dim, a, g, rkey)
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = g, l_en, l_zh
        g_en, g_zh = DN[dim]
        if a != g:
            en.append(f'Changed {g_en} {a}->{g} ({dn} a): {r_en}'); zh.append(f'改{g_zh}{a}->{g}（{dn} a）：{r_zh}')
        else:
            en.append(f'{g_en} {g} kept, line re-worded ({dn} a): {r_en}'); zh.append(f'{g_zh}{g}维持，理由改写（{dn} a）：{r_zh}')
        log.append((sid, dim, a, g, dn))
    t_en, t_zh = tests_line(tests, tot, grade)
    if gg == 'S':
        t_en += ' S by the S test (G8.3).'; t_zh += '依S的检验为S（G8.3）。'
    en.append(t_en); zh.append(t_zh)
    src = 'enwiki' + ''.join(';' + s for s in srcs)
    en.append(f'Source: {src}.'); zh.append(f'来源：{src}。')
    check_len(sid, f)
    f['note_en'] = old['note_en'] + ' ' + ' '.join(en)
    f['note_zh'] = old['note_zh'] + ''.join(zh)
    d.set_rating(sid, source=src, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    for q in ('dur', 'area', 'pop'):
        if new[q] != old[q]:
            print(f'  {sid} {q}: {old[q]} -> {new[q]} (recomputed from the stored measure)')

ch = [x for x in log if x[2] != x[3]]
print(f'{SES}: {len(A)} anchor rows rewritten; {len(log)} cells re-read or re-worded; {len(ch)} grade changes')
for sid, dim, a, b, dn in ch:
    print(f'  {sid} {dim}: {a} -> {b}  ({dn})')
d.save()
