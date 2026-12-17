"""S551 - F: the S550 fixes (S550 D7 a, D8 a, D9 a; notes/sessions/2026-12-16-S550-R-legacy-rating-compare.md §8-§9).

Area and population (standards §7b: the polity's own territory plus colonies, protectorates, mandates; population over the
same territory at the phase's peak; Area and Population grades follow the figures, V15):
  German Empire P01035 (S550 D7 a): the three imperial phases counted the European territory only (540,858 km²), while
  every other colonial power counts its colonies. 1871-1890: Cliopatria 1890 (empire with the Pacific colonies 849.1 +
  "German Africa" 1,062.5 = 1,911.7 thousand km²) C->B; 1890-1914 and 1914-1918: 3,494,019 km² (1912; enwiki "German
  colonial empire": Germany 540,858 + colonies 2,953,161; Cliopatria 1911-1913 3,488.5) C->A. Population over the same
  territory: 1890 census 49,428,470 + the colonies (rough), 1914 about 67.8 + 11.98 million (1912 count); grades A kept.
  Kingdom of Italy P00870 (S550 D7 a): Eritrea (1882/1890), the Somali protectorates (1889), Libya (1911-1943) were left
  out. Cliopatria "Kingdom of Italy" + "Italian Africa": 1900 862.2 (C kept), 1912 1,745.2, 1922 1,910.7, 1931 2,409.4
  and 1940 2,409.4 (C->B). Ethiopia 1936-1941 and British Somaliland 1940 are wartime annexations or occupations undone by
  the war (standards §7b D4 a), so the 1936-1940 Italian Africa snapshots are not used. S551 D4: the 1940-1943 home area
  leaves out the 1941 annexations (Province of Ljubljana, Governorate of Dalmatia; §7b D4 a, A0613) and Albania (client
  state, A0634): 295.7 (Cliopatria 1938), not 310. Population over the same territory: S551 D3: 1876-1900 at its peak
  year 1900 (ISTAT 32,346,366 on 30 June 1900, plus Eritrea and the Somali protectorates) B->A; the 1881 census was not
  the phase's peak. Other phases A kept (the 1931 colonial census: 2,462,904).
  Canada P01029 (S550 D8 a, S551 D2 a): Statistics Canada's published 9,984,670 km² (land 9,093,507, fresh water 891,163)
  replaces the Cliopatria polygon (10,026.2), method order published > gis (§7b D10): 1949-1982 and 1982- S->A; 1931-1949
  without Newfoundland and Labrador (405,212): 9,579.5 (A kept).
  Fifth Republic P01157 1958-1969 (S550 D8): NOT changed under S551 D1 a (recommended): the French Community's member
  states had their foreign affairs, defence and currency held by the Community until 1960 (I2 T1) and stand as colony
  rows of P01157 to 1960 in administrations.csv, so §7b D2 counts them to France, as it counts the dominions to the UK;
  11,258.1 and Area S stand.  (S551 D1 b would set metropolitan France, Algeria, the overseas departments and territories
  and the trust territories: about 3.6 million km², A.)
  Kingdom of Portugal P00528-09 (S550 D8 check): Cliopatria "(Portuguese Empire)" 1579-1581 (588.67) has the Kingdom with
  Portuguese Africa, Ceylon and the colonies as its components: the colonies are counted; nothing changed.
Re-reads (S550 D9 a: change a grade only where the facts fall short):
  Safavid P00761-07 Tech B->C (S551 D5 a): silk and carpets are Economy (and art), guns Military (G3.1); no advance.
  Northern Wei P00190-10 Tech B kept (S551 D6 a): the Yongning pagoda is already Culture's fact (G3.1); Li Daoyuan's
  Commentary on the Water Classic (c. 515-523; Lycas), science credited nowhere else, carries B (G3.1 v4.1).
  Fourth Republic P01115-03 Mil B kept: the line names the expeditionary corps (up to 190,000, eight years).
  Córdoba P00316-03 Cult B kept (S551 D7 a): the line names the works; the A test 3 reading left to the wider review.
  German Empire P01035-02 and -04 Econ B kept: route 2 named (total output below the world's three largest; Maddison).
Every changed ratings row's note names the session, the decision and the reason (S379). Run from the repo root:
  python changes/S551_area_reasons.py [--dry] [--fifth=cut]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES, TODAY, RUBRIC = 'S551', '2026-12-16', '4.7'
DRY = '--dry' in sys.argv
FIFTH = 'cut' if '--fifth=cut' in sys.argv else 'keep'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
DN = {'econ': ('Econ', '经济'), 'mil': ('Mil', '军事'), 'cult': ('Cult', '文化'), 'tech': ('Tech', '科技'),
      'gov': ('Gov', '治理'), 'soc': ('Soc', '民生'), 'area': ('Area', '面积'), 'pop': ('Pop', '人口')}

# ------------------------------------------------------------------ sources
SOURCES = [
 ('s551_german_colonies', 'English Wikipedia, "German colonial empire" (infobox: area 3,494,019 km² and population 11,979,000, '
  '1912) (read 2026-12-16)', 'https://en.wikipedia.org/wiki/German_colonial_empire', TODAY,
  'The infobox area, 3,494,019 km² (1912), is the Reich\'s European territory, 540,858 km², with the colonies and '
  'protectorates, 2,953,161 km²; the population figure, 11,979,000 (1912), is the colonies\'. Cross-check: Cliopatria v0.2.2 '
  '"German Empire" (with the Pacific colonies) and "German Africa" 1911-1913, 3,488.5 thousand km². Source for S551 (S550 D7).'),
 ('s551_ghdi_census', 'German History in Documents and Images, "Population Distribution by Size of Locality: German Reich, '
  'Prussian Provinces, and Federal States (1871-1910)", from Statistisches Jahrbuch für das Deutsche Reich 1934, p. 11',
  'https://germanhistorydocs.org/en/forging-an-empire-bismarckian-germany-1866-1890/ghdi:document-1738', TODAY,
  'German Reich: 41,058,804 (1871), 49,428,470 (1890), 64,925,993 (1910). Source for S551 (S550 D7).'),
 ('s551_istat_1900', 'ISTAT (Direzione generale della statistica), Movimento dello stato civile, anno 1900, Introduzione, '
  'capo I (population of the Kingdom at 30 June 1900 calculated between the censuses of 1881 and 1901)',
  'https://ebiblio.istat.it/digibib/Demografia/Movimentostatocivile/PUV0115223Mov_stat_civ_1900.pdf', TODAY,
  'The population present in the Kingdom on 30 June 1900 was 32,346,366 (the census of 10 February 1901: 32,475,253; of '
  '1 January 1882: 28,459,628). Source for S551 D3.'),
 ('s551_istat_colonies_1931', 'Istituto centrale di statistica del Regno d\'Italia, Le popolazioni delle Colonie e dei '
  'Possedimenti italiani secondo il censimento del 1931-IX (Rome, 1934)',
  'https://ebiblio.istat.it/digibib/Censimenti%20popolazione/censpop1931/Le_popolazioni_delle_Colonie_e_dei_Possedimenti+OCRottimizz.pdf',
  TODAY, 'All colonies, possessions and concessions in 1931: 2,462,904 (Tripolitania 543,667; Cyrenaica 160,567; Eritrea '
  '599,993; Somalia 1,021,572; the Aegean islands 130,842; Tientsin 6,263). Source for S551 (S550 D7).'),
 ('s551_statcan_area', 'Statistics Canada, Canada Year Book 2010-2012, "Geography" (table 15.7, land and freshwater area by '
  'province and territory)', 'https://www150.statcan.gc.ca/n1/pub/11-402-x/2012000/chap/geo/geo-eng.htm', TODAY,
  'Canada: total area 9,984,670 km², land 9,093,507, fresh water 891,163; Newfoundland and Labrador 405,212. Source for '
  'S551 (S550 D8, S551 D2).'),
 ('s551_maddison', 'Maddison, Historical Statistics of the World Economy, 1-2008 AD (GDP in 1990 international dollars), as '
  'tabulated in English Wikipedia, "List of regions by past GDP (PPP)" (read 2026-12-16)',
  'https://en.wikipedia.org/wiki/List_of_regions_by_past_GDP_(PPP)', TODAY,
  'GDP, million 1990 international dollars, 1870: China 189,740, India 134,882, United Kingdom 100,180, United States 98,374, '
  'former USSR 83,646, Germany 72,149, France 72,100; 1913: United States 517,383, China 241,431, Germany 237,332, former '
  'USSR 232,351, United Kingdom 224,618, India 204,242. Germany sixth in 1870, third (narrowly) in 1913. Source for S551 '
  '(S550 D9: the German Empire\'s Economy B by route 2).'),
 ('s551_cefeo', 'English Wikipedia, "First Indochina War" (strength: French Union main troops about 190,000 at the peak) and '
  '"French Far East Expeditionary Corps"; "Malagasy Uprising" (1947-1949) (read 2026-12-16)',
  'https://en.wikipedia.org/wiki/First_Indochina_War', TODAY,
  'The CEFEO, about 190,000 main troops at its peak with some 55,000 local auxiliaries, fought from December 1946 to the '
  'armistice of July 1954; 488,560 served from 1945 to 1954. Source for S551 (S550 D9: Fourth Republic Military B).'),
 ('s551_shuijingzhu', 'A. Lycas, "Commentaire du Livre des rivières (Le) (Shuijing zhu)" (HAL halshs-02925247, 2020); English '
  'Wikipedia, "Commentary on the Water Classic" (read 2026-12-16)',
  'https://shs.hal.science/halshs-02925247', TODAY,
  'Li Daoyuan (d. 527) is thought to have written his commentary between 515 and 523 (Lycas); forty chapters describing '
  '1,252 rivers with their sources, courses and tributaries, from his own surveys in the north and the older texts. Source '
  'for S551 D6 (Northern Wei 515-528 Technology B).'),
]
for sid, cit, url, acc, note in SOURCES:
    d.add_source(sid, cit, url, acc, note)

# ------------------------------------------------------------------ measures
def measure(scope, reason, **f):
    old = next(r for r in d.t['measures'] if r['scope_id'] == scope)
    src = ';'.join(dict.fromkeys(s for k in ('area_source', 'population_source') for s in (f.get(k) or old[k]).split(';') if s))
    d.set_measure(scope, source=src, reason=reason, **f)

G_A = 'the area now counts the colonies and protectorates, as for every other colonial power (standards §7b D2; S550 D7 a)'
measure('P01035-04', G_A,
    area_kkm2='1911.7', area_year='1890', area_method='derived', area_source='cliopatria', area_certainty='probable',
    population_m='53', population_year='1890', population_method='estimate', population_source='s551_ghdi_census;s551_german_colonies',
    population_certainty='disputed',
    note_en='Area: about 1,911.7 thousand km² in 1890: Cliopatria "German Empire" 1890–1894 (849.1, the European territory '
            'with the Pacific colonies) and "German Africa" 1890–1894 (1,062.5; the colonies as then held, narrower than the '
            'treaty limits of 1890). Population: about 53 million in 1890 (the census of 1 December 1890, 49,428,470, and '
            'perhaps 3–5 million in the colonies, which were not counted); rough estimate.',
    note_zh='面积：1890年约191.17万平方公里：Cliopatria“German Empire”1890—1894年（84.91万，欧洲领土与太平洋殖民地）加'
            '“German Africa”1890—1894年（106.25万；按当时实际控制之殖民地，小于1890年条约所定界线）。人口：1890年约5,300万'
            '（1890年12月1日人口普查49,428,470人，殖民地或三百万至五百万，未经统计）；粗略估计。')
measure('P01035-02', G_A,
    area_kkm2='3494', area_year='1912', area_method='published', area_source='s551_german_colonies;cliopatria',
    area_certainty='probable',
    population_m='79.8', population_year='1914', population_method='estimate',
    population_source='s551_german_colonies;enwiki', population_certainty='disputed',
    note_en='Area: 3,494,019 km² in 1912: the European territory (540,858) and the colonies and protectorates (2,953,161) '
            '(enwiki "German colonial empire"; Cliopatria "German Empire" and "German Africa" 1911–1913, 3,488.5 thousand). '
            'Population: about 79.8 million in 1914 (Germany about 67.8 million and the colonies 11,979,000, counted in 1912); '
            'rough estimate.',
    note_zh='面积：1912年3,494,019平方公里：欧洲领土（540,858）加殖民地与保护地（2,953,161）（英文维基“German colonial '
            'empire”；Cliopatria“German Empire”与“German Africa”1911—1913年合计348.85万）。人口：1914年约7,980万'
            '（德国约6,780万，殖民地11,979,000人，1912年统计）；粗略估计。')
measure('P01035-03', G_A,
    area_kkm2='3494', area_year='1914', area_method='published', area_source='s551_german_colonies;cliopatria',
    area_certainty='probable',
    population_m='79.8', population_year='1914', population_method='estimate',
    population_source='s551_german_colonies;enwiki', population_certainty='disputed',
    note_en='Area: 3,494,019 km² in 1914, as in 1912: the European territory (540,858) and the colonies (2,953,161; enwiki '
            '"German colonial empire"), lost from 1914 (Togo, Samoa, New Guinea, Kiautschou) to 1916 (Kamerun), German East '
            'Africa held to 1918; occupied lands in the east (1915–1918) count to nobody (territories under outside rule). '
            'Population: about 79.8 million in 1914 (Germany about 67.8 million and the colonies 11,979,000, counted in 1912); '
            'rough estimate.',
    note_zh='面积：1914年3,494,019平方公里，与1912年同：欧洲领土（540,858）加殖民地（2,953,161；英文维基“German colonial '
            'empire”），1914年起（多哥、萨摩亚、新几内亚、胶州）至1916年（喀麦隆）相继失去，德属东非守至1918年；东方被占领地区'
            '（1915—1918年）不计入任何政权（列为外部统治下的属地）。人口：1914年约7,980万（德国约6,780万，殖民地11,979,000人，'
            '1912年统计）；粗略估计。')

I_A = ('the area now counts Eritrea, the Somali protectorates and Libya, as for every other colonial power (standards §7b D2; '
       'S550 D7 a); Ethiopia 1936–1941 and other wartime annexations left out (§7b D4 a)')
measure('P00870-10', I_A + '; population at the phase\'s peak year, 1900, not the census of 1881 (S551 D3 a)',
    area_kkm2='862.2', area_year='1900', area_method='derived', area_source='cliopatria', area_certainty='probable',
    population_m='33', population_year='1900', population_method='derived',
    population_source='s551_istat_1900;s551_istat_colonies_1931', population_certainty='probable',
    note_en='Area: about 862.2 thousand km² in 1900: Cliopatria "Kingdom of Italy" 1890–1904 (274.7) and "Italian Africa" '
            '1900–1911 (587.5: Eritrea and the Somali protectorates). Population: about 33 million in 1900 (the Kingdom '
            '32,346,366 on 30 June 1900, by ISTAT between the censuses of 1881 and 1901, and perhaps 0.5–1 million in Eritrea '
            'and Somalia, which counted 0.6 and 1.0 million in 1931).',
    note_zh='面积：1900年约86.22万平方公里：Cliopatria“Kingdom of Italy”1890—1904年（27.47万）加“Italian Africa”1900—1911年'
            '（58.75万：厄立特里亚与索马里保护地）。人口：1900年约3,300万（王国本土1900年6月30日32,346,366人，据意大利国家统计局'
            '按1881年与1901年普查推算，厄立特里亚与索马里或五十万至一百万，1931年分别为60万与102万）。')
measure('P00870-11', I_A,
    area_kkm2='1745.2', area_year='1912', area_method='derived', area_source='cliopatria', area_certainty='probable',
    population_m='36.5', population_year='1912', population_method='estimate',
    population_source='worldstatesmen_italy_b20b;s551_istat_colonies_1931', population_certainty='disputed',
    note_en='Area: about 1,745.2 thousand km² in 1912: Cliopatria "Kingdom of Italy" 1912–1915 (277.6) and "Italian Africa" '
            '1912–1917 (1,467.6: Eritrea, Somalia and Libya). Population: about 36.5 million in 1912 (the census of 1911, '
            '34,671,377, and about 2 million in the colonies, which counted 2.3 million in 1931); rough estimate.',
    note_zh='面积：1912年约174.52万平方公里：Cliopatria“Kingdom of Italy”1912—1915年（27.76万）加“Italian Africa”1912—1917年'
            '（146.76万：厄立特里亚、索马里与利比亚）。人口：1912年约3,650万（1911年人口普查34,671,377人，殖民地约200万，'
            '1931年为230万）；粗略估计。')
measure('P00870-12', I_A,
    area_kkm2='1910.7', area_year='1922', area_method='derived', area_source='cliopatria', area_certainty='probable',
    population_m='40', population_year='1921', population_method='estimate',
    population_source='enwiki;s551_istat_colonies_1931', population_certainty='disputed',
    note_en='Area: about 1,910.7 thousand km² in 1922: Cliopatria "Kingdom of Italy" 1922–1923 (299.4) and "Italian Africa" '
            '1922–1925 (1,611.3: Eritrea, Somalia and Libya). Population: about 40 million in 1921 (the census of 1921, '
            'about 38 million, and about 2 million in the colonies, which counted 2.3 million in 1931); rough estimate.',
    note_zh='面积：1922年约191.07万平方公里：Cliopatria“Kingdom of Italy”1922—1923年（29.94万）加“Italian Africa”1922—1925年'
            '（161.13万：厄立特里亚、索马里与利比亚）。人口：1921年约4,000万（1921年人口普查约3,800万，殖民地约200万，1931年为'
            '230万）；粗略估计。')
measure('P00870-13', I_A,
    area_kkm2='2409.4', area_year='1931', area_method='derived', area_source='cliopatria', area_certainty='probable',
    population_m='44.9', population_year='1936', population_method='estimate',
    population_source='enwiki;s551_istat_colonies_1931', population_certainty='disputed',
    note_en='Area: about 2,409.4 thousand km² in 1931: Cliopatria "Kingdom of Italy" 1926–1931 (295.7) and "Italian Africa" '
            '1930–1931 (2,113.8: Eritrea, Somalia and Libya); Ethiopia, conquered in 1936 and lost in 1941, is left out (an '
            'annexation undone by the war). Population: about 44.9 million in 1936 (the census of 1936, 42.4 million, and the '
            'colonies and possessions, 2,462,904 at the census of 1931); rough estimate.',
    note_zh='面积：1931年约240.94万平方公里：Cliopatria“Kingdom of Italy”1926—1931年（29.57万）加“Italian Africa”1930—1931年'
            '（211.38万：厄立特里亚、索马里与利比亚）；1936年征服、1941年失去之埃塞俄比亚不计入（战时吞并，因战败而撤销）。'
            '人口：1936年约4,490万（1936年人口普查4,240万，加殖民地与属地，1931年普查2,462,904人）；粗略估计。')
measure('P00870-14', I_A + '; the 1941 annexations (Ljubljana, Dalmatia) and Albania left out (S551 D4 a)',
    area_kkm2='2409.4', area_year='1940', area_method='derived', area_source='cliopatria', area_certainty='probable',
    population_m='47', population_year='1940', population_method='estimate',
    population_source='worldstatesmen_italy_b20b;s551_istat_colonies_1931', population_certainty='disputed',
    note_en='Area: about 2,409.4 thousand km² in 1940: the Kingdom within its limits of 1938 (Cliopatria "Kingdom of Italy" '
            '1938, 295.7) and Libya, Eritrea and Somalia within their limits before 1936 (Cliopatria "Italian Africa" '
            '1932–1935, 2,113.7). Left out: Ethiopia and British Somaliland (1940), Albania (a client state, 1939) and the '
            'Province of Ljubljana and the Governorate of Dalmatia annexed in 1941, wartime annexations undone by the war. '
            'Population: about 47 million in 1940 (the Kingdom about 44.4 million, between the census of 1936 and the 1942 '
            'figure, 45,387,000, and the colonies about 2.6 million); rough estimate.',
    note_zh='面积：1940年约240.94万平方公里：王国按1938年疆界（Cliopatria“Kingdom of Italy”1938年，29.57万）加1936年前疆界之'
            '利比亚、厄立特里亚与索马里（Cliopatria“Italian Africa”1932—1935年，211.37万）。不计：埃塞俄比亚与英属索马里兰'
            '（1940年）、阿尔巴尼亚（附庸国，1939年）及1941年吞并之卢布尔雅那省与达尔马提亚总督辖区，皆为战时吞并，因战败而'
            '撤销。人口：1940年约4,700万（王国约4,440万，介于1936年普查与1942年之45,387,000之间，殖民地约260万）；粗略估计。')

C_A = ('Statistics Canada\'s published area replaces the Cliopatria polygon (10,026.2 thousand km²): method order published > '
       'gis (standards §7b D10)')
measure('P01029-02', C_A + '; Newfoundland and Labrador, a separate dominion to 1949, left out',
    area_kkm2='9579.5', area_year='1941', area_method='derived', area_source='s551_statcan_area', area_certainty='certain',
    note_en='Area: about 9,579.5 thousand km² (Statistics Canada\'s 9,984,670 km² of land and fresh water less Newfoundland '
            'and Labrador, 405,212, a separate dominion until 1949). Population: about 11.5067 million (census of 1941, '
            '11,506,655 (Statistics Canada)).',
    note_zh='面积：约957.95万平方公里（加拿大统计局所公布陆地与淡水面积9,984,670平方公里，减去1949年前为独立自治领之纽芬兰与'
            '拉布拉多405,212）。人口：约1,150.67万（1941年人口普查，11,506,655（加拿大统计局））。')
measure('P01029-03', C_A + ' (S551 D2 a)',
    area_kkm2='9984.7', area_year='1971', area_method='published', area_source='s551_statcan_area;cliopatria',
    area_certainty='certain',
    note_en='Area: 9,984,670 km² of land and fresh water, with Newfoundland and Labrador from 1949 (Statistics Canada; the '
            'Cliopatria polygon gives 10,026.2 thousand). Population: about 24.3432 million (census of 1981, 24,343,181 '
            '(Statistics Canada)).',
    note_zh='面积：陆地与淡水9,984,670平方公里，1949年起含纽芬兰与拉布拉多（加拿大统计局；Cliopatria多边形为1,002.62万）。'
            '人口：约2,434.32万（1981年人口普查，24,343,181（加拿大统计局））。')
measure('P01029-04', C_A + ' (S550 D8 a)',
    area_kkm2='9984.7', area_year='2021', area_method='published', area_source='s551_statcan_area;cliopatria',
    area_certainty='certain',
    note_en='Area: 9,984,670 km² of land and fresh water (Statistics Canada; the Cliopatria polygon gives 10,026.2 thousand). '
            'Population: about 36.992 million (census of 2021, 36,991,981 (Statistics Canada)).',
    note_zh='面积：陆地与淡水9,984,670平方公里（加拿大统计局；Cliopatria多边形为1,002.62万）。人口：约3,699.2万（2021年人口普查，'
            '36,991,981（加拿大统计局））。')

if FIFTH == 'cut':
    raise SystemExit('S551 D1 b is not prepared: compute the 1958 territory first (metropolitan France, Algeria, DOM-TOM, trusts)')

# ------------------------------------------------------------------ ratings: measure-driven grades and re-read lines
RS = {
 'area_col': ('the area counts the colonies and protectorates, as for every other colonial power (standards §7b D2); the '
              'measures row re-done, population over the same territory at the phase\'s peak',
              '面积计入殖民地与保护地，与其他殖民国家一致（标准§7b D2）；重做量度，人口按同一领土取本阶段峰值'),
 'pop_peak': ('population at the phase\'s peak year, 1900 (ISTAT, 32.35 million in the Kingdom alone), not the census of 1881',
              '人口取本阶段峰值之年1900年（意大利国家统计局：仅王国本土即3,235万），不取1881年普查'),
 'canada': ('Statistics Canada\'s published 9,984,670 km² replaces the Cliopatria polygon (10,026.2 thousand), method order '
            'published > gis (standards §7b D10): under 10 million',
            '加拿大统计局公布之9,984,670平方公里取代Cliopatria多边形（1,002.62万），依方法次序公布数优先于地理计算（标准§7b D10）：'
            '不足一千万'),
 'safavid': ('one fact, one dimension (G3.1): the silk and carpet workshops are Economy (and art), the guns Military; no '
             'invention or improvement of more than local importance is recorded (Shaykh Bahai\'s arithmetic is a compendium): C',
             '一事一维（G3.1）：丝织与地毯工坊属经济（及艺术），火器属军事；未见超出本地意义之发明或改进（巴哈伊之算术为汇编）：C'),
 'nwei': ('the Yongning pagoda is already credited under Culture (G3.1); Li Daoyuan\'s Commentary on the Water Classic '
          '(c. 515-523), a survey of 1,252 rivers credited nowhere else, is science of more than local importance (G3.1 v4.1): '
          'B; grade unchanged',
          '永宁寺塔已计入文化（G3.1）；郦道元《水经注》（约515—523年）记河流1252条，未计入他处，属超出本地意义之科学'
          '（G3.1 v4.1）：B；等级不变'),
 'fourth': ('the line now names the capability: an expeditionary corps of up to 190,000 fought for eight years 10,000 km away '
            '(§4.2 B: below the era\'s leading powers, above holding its own); grade unchanged',
            '理由今写明其能力：远征军最多约十九万人，于万里之外作战八年（§4.2 B：不及当世最强，高于自保）；等级不变'),
 'cordoba': ('the line names the works; whether their later reception in the Maghreb and Christian Iberia meets A test 3 is '
             'left to the wider rating review (S551 D7 a); grade unchanged',
             '理由写明其作品；其形式后为马格里布与基督教伊比利亚所取法，是否合乎A的检验第3项，留待评级全面复核（S551 D7 a）；'
             '等级不变'),
 'route2': ('route 2 named: total output below the world\'s three largest over the phase (Maddison: sixth in 1870, third only '
            'in 1913); income per head below the top tenth (G6 v4.6): B; grade unchanged',
            '写明第二途径：本阶段总产出未入世界前三（麦迪森：1870年第六，1913年方居第三）；人均收入未入前十分之一'
            '（G6 v4.6）：B；等级不变'),
}
# (scope, dim, new grade or None for measure-driven, en, zh, decision, reason key, sources)
LINES = [
 ('P00761-07', 'tech', 'C', 'The silk and carpet workshops are counted under Economy, the guns under Military; no technique of its own recorded.',
  '丝织与地毯工坊计入经济，火器计入军事；未见自有技术的记载。', 'S550 D9 a, S551 D5 a', 'safavid', 'enwiki'),
 ('P00190-10', 'tech', 'B', "Li Daoyuan's Commentary on the Water Classic (c. 515–523), a survey of 1,252 rivers; the Yongning pagoda is counted under Culture.",
  '郦道元《水经注》（约515—523年），记河流1252条；永宁寺塔计入文化。', 'S550 D9 a, S551 D6 a', 'nwei', 's551_shuijingzhu'),
 ('P01115-03', 'mil', 'B', 'An expeditionary corps of up to 190,000 fought eight years in Indochina until Dien Bien Phu (1954); the Malagasy rising put down (1947).',
  '远征军最多约十九万人，在印度支那苦战八年至奠边府（1954年）；镇压马达加斯加起义（1947年）。', 'S550 D9 a', 'fourth', 's551_cefeo'),
 ('P00316-03', 'cult', 'B', "Madinat al-Zahra, al-Hakam II's ribbed domes in the mosque and his library, reported at 400,000 volumes: a court centre of the Islamic west.",
  '扎赫拉宫城、哈卡姆二世所建清真寺肋拱穹顶及其藏书（据称四十万卷）：伊斯兰西方之宫廷中心。', 'S550 D9 a, S551 D7 a', 'cordoba', 'enwiki;hakam_library'),
 ('P01035-02', 'econ', 'B', "Europe's largest industry by 1913 (chemicals, steel, electricity); total output outside the world's three largest until 1913 (Maddison); income per head 83rd pct (V-Dem).",
  '1913年欧洲工业居首（化工、钢铁、电气）；总产出此前未入世界前三（麦迪森）；人均收入第83百分位。', 'S550 D9 a', 'route2', 's551_maddison;vdem_v16'),
 ('P01035-04', 'econ', 'B', "The second industrial economy of Europe and the mark (1873); total output below the world's three largest (Maddison); income per head 82nd pct (V-Dem).",
  '欧洲第二工业经济与马克（1873年）；总产出未入世界前三（麦迪森）；人均收入第82百分位。', 'S550 D9 a', 'route2', 's551_maddison;vdem_v16'),
]
# measure-driven grade changes: (scope, decision, reason key, sources)
QUANT = {
 'P01035-02': ('S550 D7 a', 'area_col', 's551_german_colonies'), 'P01035-03': ('S550 D7 a', 'area_col', 's551_german_colonies'),
 'P01035-04': ('S550 D7 a', 'area_col', 'cliopatria;s551_ghdi_census'),
 'P00870-10': ('S551 D3 a', 'pop_peak', 's551_istat_1900;s551_istat_colonies_1931'),
 'P00870-11': ('S550 D7 a', 'area_col', 'cliopatria'), 'P00870-12': ('S550 D7 a', 'area_col', 'cliopatria'),
 'P00870-13': ('S550 D7 a', 'area_col', 'cliopatria;s551_istat_colonies_1931'), 'P00870-14': ('S550 D7 a, S551 D4 a', 'area_col', 'cliopatria'),
 'P01029-03': ('S551 D2 a', 'canada', 's551_statcan_area'), 'P01029-04': ('S550 D8 a', 'canada', 's551_statcan_area'),
}

import validate
from edit_ops import grade
def expect(sid):
    m = next(r for r in d.t['measures'] if r['scope_id'] == sid)
    return validate.area_grade(m['area_kkm2']), grade(float(m['population_m']) * 1e6, validate.POP_T)

ratings = {r['scope_id']: dict(r) for r in d.t['ratings']}
scopes = sorted(set(QUANT) | {x[0] for x in LINES})
log = []
for sid in scopes:
    old = ratings[sid]
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    reread = [x for x in LINES if x[0] == sid]
    en = [f'{SES} F, the S550 fixes' + (f' (rubric {RUBRIC}):' if reread else ':')]
    zh = [f'{SES} F，S550之修正' + (f'（评分标准{RUBRIC}）：' if reread else '：')]
    srcs = []
    na, np_ = expect(sid)
    if sid in QUANT:
        dn, rk, src = QUANT[sid]
        r_en, r_zh = RS[rk]
        moved = [(q, old[q], n) for q, n in (('area', na), ('pop', np_)) if old[q] != n]
        assert moved, (sid, 'no measure-driven change')
        for q, a, b in moved:
            en.append(f'Changed {DN[q][0]} {a}->{b} ({dn}): {r_en}.'); zh.append(f'改{DN[q][1]}{a}->{b}（{dn}）：{r_zh}。')
            log.append((sid, q, a, b, dn))
        srcs += src.split(';')
    else:
        assert (old['area'], old['pop']) == (na, np_), sid
    for _, dim, g, l_en, l_zh, dn, rk, src in reread:
        a = old[dim]
        assert old[f'{dim}_why_en'] != l_en
        assert len(l_en.split()) <= 25, (sid, dim, len(l_en.split()))
        assert len(l_zh) <= 50, (sid, dim, len(l_zh), l_zh)
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = g, l_en, l_zh
        r_en, r_zh = RS[rk]
        if a != g:
            en.append(f'Changed {DN[dim][0]} {a}->{g} ({dn}): {r_en}.'); zh.append(f'改{DN[dim][1]}{a}->{g}（{dn}）：{r_zh}。')
        else:
            en.append(f'{DN[dim][0]} {g} kept, line re-worded ({dn}): {r_en}.'); zh.append(f'{DN[dim][1]}{g}维持，理由改写（{dn}）：{r_zh}。')
        log.append((sid, dim, a, g, dn))
        srcs += src.split(';')
    src = ';'.join(dict.fromkeys(srcs))
    en.append(f'Other cells kept. Source: {src}.'); zh.append(f'其余各格维持。来源：{src}。')
    f['note_en'] = (old['note_en'] + ' ' if old['note_en'] else '') + ' '.join(en)
    f['note_zh'] = old['note_zh'] + ''.join(zh)
    d.set_rating(sid, source=src, rubric_version=RUBRIC if reread else old['rubric_version'],
                 prompt_version=old['prompt_version'] or 'rating-v1', method=old['method'],
                 rated_on=TODAY if reread else old['rated_on'], **f)

ch = [x for x in log if x[2] != x[3]]
print(f'{SES}: {len(SOURCES)} sources; 11 measures rows; {len(scopes)} ratings rows rewritten; {len(log)} cells; {len(ch)} grade changes')
for sid, dim, a, b, dn in log:
    print(f'  {sid} {dim}: {a} -> {b}  ({dn})')
if not DRY:
    d.save()
    ap = 'docs/accepted-warnings.csv'
    with open(ap, encoding='utf-8', newline='') as fh:
        lines = fh.read().split('\n')
    old_row = [l for l in lines if l.startswith('V28,P00870-10,population 28.5 within,')]
    assert len(old_row) == 1
    new_row = ('V28,P00870-10,population 33 within,"published figure for the Kingdom alone (ISTAT: 32,346,366 on 30 June 1900) '
               'is over the threshold (30,000,000); the colonies only add to it, so the grade A stands; the total is derived '
               '(S551 D3 a)",S551')
    lines = [new_row if l == old_row[0] else l for l in lines]
    with open(ap, 'w', encoding='utf-8', newline='') as fh:
        fh.write('\n'.join(lines))
    print(f'  {ap}: V28 P00870-10 row replaced (28.5 -> 33 million)')
