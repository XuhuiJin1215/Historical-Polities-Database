"""S374 — Stage 3 close session C8, calibration II: the top of the scale.

Scope (roadmap "Stage 3 close", C8; S373 worklist rows with session C8): every qualitative S grade (89 cells in 67 phases), the 26
anchors (Aksum and Benin re-fixed; the Inca and Ghana differences), the 33 V16/V28 warnings held on the S line, the United States'
S grades. Rubric v2.3 writes the S test used here into G1 (docs saved with the proposal). Grades follow the rubric as written, not
regional averages (Xuhui, S373).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-02-S374-C8.md):
  D1  Rubric v2.3: 'a' the S test (S row met, reach across civilisations or continents, lasting effect) in G1; anchors no. 16 and
      no. 18 re-fixed at P00152-07 and P00542-07; rows re-graded here record rubric 2.3 | 'b' v2.2 kept; the test only in the report.
  D2  S cells that fail the test: 'a' 28 cells lowered (Econ 2, Military 13, Culture 12, Social welfare 1); 61 S cells kept |
      'b' only the 17 clear cases lowered; the 11 borderline cells (named in the report) kept at S.
  D3  Anchors: 'a' the stored phases follow the anchors (Aksum -06/-07/-08, Benin -06/-07, Inca -01/-02, Ghana -04: 20 cells) |
      'b' the anchors follow the stored grades (rubric lines rewritten; no data change).
  D4  The 20 V16 warnings held on the S line: 'a' accepted by hand, each with the basis of its stored dates | 'b' held to C12.
  D5  The 13 V28 warnings held on the S line: 'a' 12 accepted by hand with an independent figure; the German Reich 1939–1945
      corrected to its own territory (92.2 million, 699 thousand km²; Population S → A) | 'b' all 13 accepted as stored.
  D6  The United States' S grades (13 cells in 6 phases): 'a' all kept | 'b' Economy 1933–1945 lowered to A.
  D7  Non-S cells of the 16 drift-high phases that came to C8 for their S cells: 'a' passed to C9 with the other drift outliers;
      the 3 modern-D overlaps passed to C10 | 'b' re-read here.
Run from the repo root:  python changes/S374_C8_calibration_II.py   then  python scripts/validate.py
"""
import os, sys, re, csv, subprocess, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S374'
RUBRIC = '2.3'          # D1 a
TODAY = '2026-12-02'
d = Data('.', session=SES)

# ------------------------------------------------------------------ sources (accessed 2026-12-02; search extracts)
SRC = [
    ('statjb_reich_1940', 'Statistisches Jahrbuch für das Deutsche Reich 1939/40, p. 715, and 1941/42, p. 59 (digitised, Universitätsbibliothek '
     'Mannheim): the Reich with the incorporated eastern territories 680,872 km² and 89,940,185 inhabitants; the Protectorate of Bohemia '
     'and Moravia 48,924 km² and 7.38 million (1 January 1940)', 'https://digi.bib.uni-mannheim.de/fileadmin/statjahrb/514401303_1941/pdf/514401303_0059.pdf',
     'The 823,505 km² and 109,518,183 of enwiki "Nazi Germany" (1940) add the Protectorate and the General Government (about 95,000 km², '
     '11.6 million in 1940, FRUS 1941 vol. I doc. 230), neither of which counts under standards §7b.'),
    ('frus_1941_poland', 'Foreign Relations of the United States 1941, vol. I, doc. 230 (Office of the Historian): areas of Poland annexed '
     'to the Reich (10.6 million in 1940) and the General Government (11.6 million in 1940)', 'https://history.state.gov/historicaldocuments/frus1941v01/d230', ''),
    ('fr_colonial_1936', 'French colonial empire: 110 million inhabitants with the metropole in 1936 (Wikiquote "French Colonial Empire", '
     'after enwiki; French Wikipedia "Empire colonial français": 110,631,000 in 1936, metropole included)',
     'https://en.wikiquote.org/wiki/French_Colonial_Empire', ''),
    ('columbia_afe_song', 'Asia for Educators (Columbia University), "Song Dynasty China: A Population Boom": the population reached '
     '100 million by 1100', 'https://afe.easia.columbia.edu/songdynasty-module/econ-rev-intro-pop.html', ''),
    ('britannica_ming_population', 'Encyclopaedia Britannica, "China: Economic policy and developments" (Ming): growth "well in excess of 100 '
     'million" by the early 17th century; enwiki "Ming dynasty" infobox 125 million (1500)', 'https://www.britannica.com/place/China/Economic-policy-and-developments', ''),
    ('undp_ghana_hdi', 'UNDP Ghana, Human Development Report 2023/24 release: HDI 0.602 (2022), medium human development, 145th of 193; '
     'World Bank data: GDP per capita US$2,238 (2023), lower-middle income', 'https://www.undp.org/node/454181', ''),
    ('met_benin_owo_ijebu', 'The Metropolitan Museum of Art, Heilbrunn Timeline, "Origins and Empire: The Benin, Owo, and Ijebu Kingdoms": '
     'all three trace their founders to Ile-Ife; Benin\'s brass casters learned from an Ife master (c. 1400)',
     'https://www.metmuseum.org/essays/origins-and-empire-the-benin-owo-and-ijebu-kingdoms', ''),
    ('britannica_benin_kingdom', 'Encyclopaedia Britannica, "Benin (historical kingdom, West Africa)" and "Benin Bronzes": Ewuare, Ozolua '
     'and Esigie; by the mid-16th century from the Niger delta to Lagos; Esigie a patron of the palace plaques',
     'https://britannica.com/place/Benin-historical-kingdom-West-Africa', ''),
    ('ebsco_ezana', 'EBSCO Research Starters, "Ezana of Aksum" and "Kingdom of Aksum": conversion c. 333; Ge\'ez literary tradition; coinage '
     'in Greek and Ge\'ez', 'https://www.ebsco.com/research-starters/religion-and-philosophy/ezana-aksum', ''),
    ('who_germany_social_insurance', 'European Observatory on Health Systems, Germany (2020) 2.1 Historical background: the first national '
     'social and health insurance (1883, 1884, 1889); SSA History, "Otto von Bismarck"; Britannica, "Social security: historical evolution"',
     'https://eurohealthobservatory.who.int/monitors/health-systems-monitor/countries-hspm/hspm/germany-2020/organization-and-governance/historical-background', ''),
    ('met_umayyad_dinar', 'The Metropolitan Museum of Art, "Anonymous Aniconic Dinar" (698/699) and "Abd al-Malik ibn Marwan": the reformed '
     'gold and silver coinage of 696/697 became the standard for centuries', 'https://www.metmuseum.org/art/collection/search/479469', ''),
    ('nbim_gpfg', 'Norges Bank Investment Management, "About the fund"; enwiki "Government Pension Fund of Norway": the world\'s largest '
     'sovereign wealth fund', 'https://www.nbim.no/en/the-fund/', ''),
    ('worldhistory_qollqa', 'World History Encyclopedia, "Inca Food & Agriculture" (M. Cartwright): tens of thousands of qollqa storehouses '
     'as insurance against drought and disaster; enwiki "Qullqa"', 'https://www.worldhistory.org/article/792/inca-food--agriculture/', ''),
]
for sid, cit, url, note in SRC:
    d.add_source(sid, cit, url, TODAY, note)

# ------------------------------------------------------------------ helper: re-grade some dimensions of a phase
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
changed = []
def regrade(scope, src, why, **cells):
    """cells: dim=(grade, why_en, why_zh) or dim=(None, why_en, why_zh) to keep the grade and change the line."""
    old = next(r for r in d.t['ratings'] if r['scope_id'] == scope)
    f = {k: old[k] for k in DIMS}
    for k in DIMS:
        f[f'{k}_why_en'], f[f'{k}_why_zh'] = old[f'{k}_why_en'], old[f'{k}_why_zh']
    f['note_en'], f['note_zh'] = old['note_en'], old['note_zh']
    for k, (g, en, zh) in cells.items():
        assert k in DIMS, k
        assert len(en.split()) <= 25 and len(zh) <= 50, (scope, k, len(en.split()), len(zh))
        if g:
            changed.append((scope, k, old[k], g, why))
            f[k] = g
        f[f'{k}_why_en'], f[f'{k}_why_zh'] = en, zh
    d.set_rating(scope, source=src, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == scope)
    for q in ('dur', 'area'):
        assert new[q] == old[q], (scope, q, old[q], new[q])
    if scope != 'P01073-05':
        assert new['pop'] == old['pop'], (scope, 'pop', old['pop'], new['pop'])
    return new

# ------------------------------------------------------------------ D2 a: S cells that fail the S test (rubric v2.3 G1)
T = 'S test (C8, S374 D2 a)'
# Economy
regrade('P00286-02', 'enwiki;met_umayyad_dinar', T,
        econ=('A', "Abd al-Malik's aniconic dinar and dirham (696–698) became the Islamic standard; Baghdad's trade system came later.",
              '阿卜杜勒-马利克之无像金银币（696—698年）成为伊斯兰标准货币；巴格达贸易体系尚在其后。'))
regrade('P00947-03', 'enwiki;nbim_gpfg', T,
        econ=('A', "Among the richest economies: North Sea oil and the world's largest sovereign fund, without setting the terms of world trade.",
              '跻身最富经济体：北海石油与全球最大主权基金，但不主导世界贸易规则。'))
# Military
MIL = {
    'P00064-12': ('enwiki', "Hannibal's crossing of the Alps and Cannae; defeated at Zama and stripped of its fleet (201).",
                  '汉尼拔翻越阿尔卑斯山、坎尼大捷；终败于扎马，舰队被夺（前201年）。'),
    'P00210-06': ('enwiki', 'Sacked Rome (455) and destroyed two imperial armadas (460, 468): mastery of the western Mediterranean.',
                  '洗劫罗马（455年），两度摧毁帝国舰队（460、468年），称霸西地中海。'),
    'P00176-17': ('enwiki', 'Nikephoros II, John I and Basil II took Antioch, Cilicia and Bulgaria: dominance of the eastern Mediterranean.',
                  '尼基弗鲁斯二世、约翰一世与巴西尔二世夺取安条克、奇里乞亚与保加利亚，称雄东地中海。'),
    'P00478-02': ('enwiki', 'Sagrajas (1086) and the annexation of the taifas: dominance from the Sahara to the Tagus.',
                  '萨格拉哈斯之战（1086年）并吞泰法诸国，称霸撒哈拉至塔霍河。'),
    'P00590-07': ('enwiki', 'Defeated the Mongols at Ain Jalut (1260) and took Syria: a regional, not a cross-continental, order.',
                  '艾因札鲁特之战（1260年）击败蒙古并取叙利亚；属区域秩序而非跨洲秩序。'),
    'P00715-01': ('enwiki;worldhistory_qollqa', 'Conquered the Andes from Ecuador to central Chile within a lifetime, supplied along the roads.',
                  '一代之内征服自厄瓜多尔至智利中部的安第斯地区，沿道路补给。'),
    'P00766-07': ('enwiki', 'Alcácer Quibir (1578) and the conquest of Songhai across the Sahara (1591).',
                  '三王之战（1578年）获胜，并跨撒哈拉征服桑海（1591年）。'),
    'P00780-10': ('enwiki', "Held off Austria, France and Russia in the Seven Years' War (1756–1763); a European, not a world, order.",
                  '七年战争（1756—1763年）力抗奥、法、俄三强；属欧洲而非世界秩序。'),
    'P00857-06': ('enwiki', 'Absorbed the Fante, reached the coast and defeated the British at Nsamankow (1824).',
                  '吞并芳蒂诸邦直抵海岸，1824年于恩萨曼科击败英军。'),
    'P00922-01': ('enwiki', 'Overthrew the Hausa kingdoms in four years (1804–1808), creating a caliphate across the central Sudan.',
                  '四年内（1804—1808年）推翻豪萨诸国，建立横跨中苏丹的哈里发国。'),
    'P00780-07': ('enwiki', "Won the wars of 1864 and 1866 within Europe; Moltke's general staff and railway mobilisation.",
                  '1864与1866年两战皆胜，限于欧洲；毛奇之总参谋部与铁路动员。'),
    'P01035-01': ('enwiki', 'Defeated France in six months (1870–1871): dominance of continental Europe.',
                  '六个月内击败法国（1870—1871年），称霸欧洲大陆。'),
    'P01041-01': ('enwiki', "Destroyed Hicks's army (1883) and took Khartoum (1885): dominance across the Sudan.",
                  '歼灭希克斯军（1883年）并攻克喀土穆（1885年），称霸苏丹。'),
}
for sc, (src, en, zh) in MIL.items():
    regrade(sc, src, T, mil=('A', en, zh))
# Culture
CULT = {
    'P00108-01': ('A', 'enwiki', 'The Museum and Library, Euclid and the Septuagint made Alexandria the centre of Hellenistic learning.',
                  '博物馆与图书馆、欧几里得与七十士译本，使亚历山大城成为希腊化学术中心。'),
    'P02438-02': ('B', 'enwiki', "Pakal's tomb and the Cross Group texts: celebrated Classic Maya art with limited diffusion.",
                  '巴加尔墓与十字神庙群铭文：古典玛雅名作，扩散有限。'),
    'P00242-07': ('A', 'enwiki', "Bede's History and AD dating, the Lindisfarne Gospels and the Codex Amiatinus shaped Latin Christendom.",
                  '比德《英吉利教会史》与公元纪年、林迪斯法恩福音书与阿米亚提努斯抄本影响拉丁基督教世界。'),
    'P00513-02': ('A', 'enwiki', 'Ibn Rushd and Ibn Tufayl, read in Latin Europe; the Giralda and the Kutubiyya shaped Maghrebi art.',
                  '伊本·鲁世德与伊本·图斐利为拉丁欧洲所读；吉拉尔达塔与库图比亚清真寺影响马格里布艺术。'),
    'P00503-02': ('A', 'enwiki;met_benin_owo_ijebu', 'Naturalistic brass and terracotta heads; Benin, Owo and Ijebu took their kingship and brass casting from Ife.',
                  '写实铜首与陶首；贝宁、奥沃与伊杰布之王权与铜铸皆溯源于伊费。'),
    'P00355-10': ('A', 'enwiki', "Charles University (1348), Parler's Prague Gothic and Hus's preaching shaped Central Europe.",
                  '查理大学（1348年）、帕尔勒之布拉格哥特式与胡斯布道影响中欧。'),
    'P00579-05': ('A', 'enwiki', 'Cervantes, Lope, Calderón and Velázquez: the Golden Age shaped European letters and Spanish America.',
                  '塞万提斯、洛佩、卡尔德隆与委拉斯开兹：黄金时代影响欧洲文学与西属美洲。'),
    'P00338-16': ('A', 'enwiki', 'Weimar classicism (Goethe, Schiller) and the German Aufklärung shaped European Romanticism.',
                  '魏玛古典主义（歌德、席勒）与德意志启蒙运动影响欧洲浪漫主义。'),
    'P00726-13': ('A', 'enwiki', 'Mozart and Haydn at Vienna created the classical style that shaped Western music.',
                  '莫扎特与海顿在维也纳创立古典风格，深刻影响西方音乐。'),
    'P00922-04': ('A', 'enwiki', "Bello's histories and the jihad scholars' writings shaped Islamic learning across the central Sudan.",
                  '贝洛史著与圣战学者著述影响整个中苏丹之伊斯兰学术。'),
    'P01028-05': ('A', 'enwiki', 'Vienna 1900: Freud, Mahler, Klimt and the Secession shaped modern European culture.',
                  '维也纳1900：弗洛伊德、马勒、克里姆特与分离派影响现代欧洲文化。'),
}
for sc, (g, src, en, zh) in CULT.items():
    regrade(sc, src, T, cult=(g, en, zh))
# Social welfare
regrade('P01035-04', 'enwiki;who_germany_social_insurance', T,
        soc=('A', 'First national health, accident and old-age insurance (1883–1889); welfare among the best of its time, not of all history.',
             '首创全国性疾病、工伤与养老保险（1883—1889年）；民生居同时代前列，未达全史典范。'))

# ------------------------------------------------------------------ D3 a: the stored phases follow the anchors (rubric §5)
A = 'anchor (C8, S374 D3 a)'
AKS_SOC = ('B', 'Prosperous urban core around Aksum; limited evidence elsewhere.', '阿克苏姆城区繁荣；其他地区证据有限。')
regrade('P00152-06', 'enwiki_aksum_g15b1;ebsco_ezana', A, soc=AKS_SOC)
regrade('P00152-07', 'enwiki_aksum_g15b1;ebsco_ezana', A, soc=AKS_SOC)                               # anchor no. 16 (v2.3)
regrade('P00152-08', 'enwiki_aksum_g15b1;ebsco_ezana', A, soc=AKS_SOC,
        mil=('B', "Regional hegemony, including Kaleb's seaborne invasion of Himyar (c. 525) and its tributary viceroys.",
             '区域霸权，包括卡莱布约525年跨海征服希木叶尔及其纳贡总督。'))
BEN_SOC = ('B', 'Planned walled capital with organised craft guilds; limited evidence beyond it.', '都城规划有序、行会组织完善；城外证据有限。')
regrade('P00542-06', 'enwiki_benin_g13b11b;britannica_benin_kingdom', A, soc=BEN_SOC,
        mil=('B', "Ewuare's and Ozolua's conquests made Benin the regional hegemon of the Edo lands.", '埃瓦雷与奥祖瓦之征伐，使贝宁成为埃多地区霸主。'),
        cult=('B', 'Royal brass heads and the court art of Edo: distinctive and famous, with limited diffusion.', '王室铜首与埃多宫廷艺术：独特而著名，扩散有限。'),
        tech=('B', 'The inner rampart and moat, among the largest earthworks; lost-wax casting.', '内城墙与壕沟为最大土方工程之一；失蜡法铸造。'))
regrade('P00542-07', 'enwiki_benin_g13b11b;britannica_benin_kingdom;met_benin_owo_ijebu', A,                 # anchor no. 18 (v2.3)
        econ=('B', 'Prosperous regional economy: pepper, ivory and cloth sold to the Portuguese; Rhineland manillas cast into bronzes.',
              '区域经济繁荣：胡椒、象牙与布匹售予葡萄牙人；莱茵兰铜环熔铸为青铜器。'),
        mil=('B', 'Regional hegemony: defeated Igala and ruled from the Niger delta to the Lagos lagoon.', '区域霸权：击败伊加拉，统治自尼日尔三角洲至拉各斯泻湖。'),
        cult=('B', "The Benin Bronzes, the plaques and the Idia mask are world-famous, but Benin's culture did not deeply shape its neighbours.",
              '贝宁青铜器、铜饰板与伊迪亚面具举世闻名，但未深刻影响周边民族。'),
        tech=('B', 'Lost-wax brass casting and ivory carving at their height; the earthwork walls.', '失蜡法铜铸与象牙雕刻臻于极盛；土墙工程。'))
regrade('P00715-01', 'enwiki;worldhistory_qollqa', A,
        tech=('B', 'Roads, khipus and terracing of regional importance; no iron tools or wheel.', '道路、结绳与梯田具区域意义；无铁器与车轮。'))
regrade('P00715-02', 'enwiki;worldhistory_qollqa', A,                                                         # anchor no. 25
        tech=('B', 'Earthquake-resistant masonry, terracing, rope bridges and khipu records.', '抗震石砌、梯田、索桥与结绳记事。'),
        soc=('A', 'Qullqa storehouses supplied famine relief and support for the elderly and sick.', '仓储（库尔卡）用于赈灾，并供养老弱病残。'))
regrade('P01174-04', 'enwiki_ghana_g13b11a;undp_ghana_hdi;worldbank_wdi', A,                                  # anchor no. 26
        econ=('C', 'Gold, cocoa and oil exports; lower-middle income (GDP per head about $2,200 in 2023); debt default in 2022.',
              '依赖黄金、可可与石油出口；中低收入（2023年人均约2200美元）；2022年债务违约。'),
        gov=('B', 'Peaceful transfers of power under the 1992 constitution (2000, 2008, 2016, 2024); state-capacity indicators middling.',
             '依1992年宪法和平交接政权（2000、2008、2016、2024年）；国家能力指标中等。'),
        soc=('C', 'Medium human development: HDI 0.602 in 2022, 145th of 193.', '人类发展中等：2022年人类发展指数0.602，居193国第145位。'))

# ------------------------------------------------------------------ D5 a: the German Reich 1939–1945 on its own territory (§7b)
m = next(r for r in d.t['measures'] if r['scope_id'] == 'P01073-05')
assert m['population_m'] == '109.518' and m['area_kkm2'] == '823.505', 'P01073-05 measures changed'
d.set_measure('P01073-05', source='statjb_reich_1940;frus_1941_poland',
              reason='§7b: the stored figures included the Protectorate and the General Government (C8, S374 D5 a)',
              area_kkm2='699', area_year='1940', area_method='derived', area_source='statjb_reich_1940', area_certainty='probable',
              population_m='92.2', population_year='1940', population_method='derived', population_source='statjb_reich_1940',
              population_certainty='probable',
              note_en='Area and population: the Reich with the incorporated eastern territories, 680,872 km² and 89.94 million (Statistisches '
                      'Jahrbuch 1941/42), with Alsace, Moselle, Luxembourg and Eupen-Malmedy, annexed de facto in 1940 (about 18,000 km² and '
                      '2.3 million): about 699 thousand km² and 92.2 million. The Protectorate (48,924 km², 7.4 million) and the General '
                      'Government (about 95,000 km², 11.6 million in 1940) count to nobody under §7b; with them enwiki "Nazi Germany" gives '
                      '823,505 km² and 109,518,183 (C8, S374).',
              note_zh='面积与人口：帝国连同并入之东部领土，680,872平方公里、8994万人（《德意志帝国统计年鉴》1941/42），加1940年事实吞并之'
                      '阿尔萨斯、摩泽尔、卢森堡与欧本-马尔梅迪（约1.8万平方公里、230万人），约69.9万平方公里、9220万人。保护国（48,924'
                      '平方公里、740万人）与总督府（约9.5万平方公里、1940年1160万人）按§7b不计入任何政权；计入二者，英文维基“纳粹德国”作'
                      '823,505平方公里、109,518,183人（C8，S374）。')
regrade('P01073-05', 'statjb_reich_1940', 'population on own territory (C8, S374 D5 a)')
r = next(x for x in d.t['ratings'] if x['scope_id'] == 'P01073-05')
assert r['pop'] == 'A' and r['area'] == 'C', (r['pop'], r['area'])
changed.append(('P01073-05', 'pop', 'S', 'A', 'population on own territory (C8, S374 D5 a)'))
d.save()
print(f'{len(changed)} grade changes in {len({c[0] for c in changed})} phases')

# ------------------------------------------------------------------ D4 a, D5 a: the held V16 and V28 warnings accepted by hand
V16_BASIS = {
    'P00064': 'start c. 814 BCE, the traditional foundation kept under the S49 case note, which names Carthage',
    'P00166': 'start in the 8th century from al-Fazari (788–793), the first record; end by 1203, the Sosso conquest',
    'P00197': 'the kingdom phase from c. 300 (radiocarbon, Pyu cremations) to the decline after the Nanzhao raids (832); the chronicle founding of 484 BCE is not used',
    'P00214': 'start c. 560 from Tewdrig and Meurig in the Book of Llandaff; the pedigree start c. 450 is only noted',
    'P00215': "start c. 450 from Cunedda in the Historia Brittonum, the S49 case note's own example",
    'P00235': "start c. 519 from Cerdic in the Anglo-Saxon Chronicle (S49 rule 1); Dumville's 538 gives the same grade",
    'P00281': "start in the 9th century from al-Khwarizmi and al-Ya'qubi; absorbed by Mali towards 1300",
    'P00283': 'start in the 5th century with the court at Dongola; end c. 1500',
    'P00301': "start in the 9th century from al-Ya'qubi (872); the girgam's earlier mais are not entered",
    'P00451': 'start 1010 from the regnal list of the Chronicle of Zaria (traditional; no dates before 1505)',
    'P00684': 'start c. 1394, the founding by Nchare Yen in tradition (reconstructed reign dates)',
    'P01532': 'start c. 912 (Kyide Nyimagon; Jahoda and Kalantari: most probably 906), less the dependency gap 1277–1363',
    'P01592': 'start in the 7th century from the Tang embassies and the coins; end with the Khmer conquest (11th century)',
    'P01666': 'c. 150 BCE to c. 350 from the coin series and the Allahabad pillar',
    'P01667': 'c. 150 BCE to c. 350 from the coin series, the Nasik inscription and the Allahabad pillar',
    'P02226': 'start c. 2000 BCE with Middle Kerma and the first Egyptian records of Kush',
}
V28_BASIS = {
    'P00426-02': 'about 100 million by 1100 (Mote via Seshat; Columbia Asia for Educators); enwiki 80–110 million in the 1120s',
    'P00426-04': '80–110 million in the 1120s (Chaffee via enwiki); about 100 million by 1100 (Columbia Asia for Educators)',
    'P00664-06': '110 million in 1500 (enwiki "Population history of China"); 125 million in the Ming infobox; Britannica: well over 100 million later',
    'P01032-03': 'the sum of the 1940 censuses of Japan, Korea, Taiwan and Karafuto',
    'P01033-02': 'France 39.6 million and the colonies and protectorates about 55 million (1911)',
    'P01033-03': 'the census of 1931 and the empire; 110.6 million with the metropole in 1936',
    'P01033-06': 'France 39.8 million and the colonies and protectorates about 55 million (1914)',
    'P01073-05': 'the Reich on its own territory (Statistisches Jahrbuch 1941/42 and the 1940 annexations in the west), corrected in C8',
    'P01115-02': 'the census of 1954 and the territories after Indochina',
    'P01115-03': 'France and the French Union in 1947; the empire had about 110 million in 1936',
    'P01115-06': 'the census of 1946 and the empire; about 110 million in 1936',
    'P01275-09': 'the 2025 estimate of 92.4 million with a year of growth',
    'P02099-01': 'July 1940, before the rallies to Free France: the empire of 1936 (110.6 million) less Alsace-Moselle',
}
DUR_T = (500, 200, 100, 50)
def grade(v, t):
    for g, x in zip('SABC', t):
        if v >= x:
            return g
    return 'D'
out = subprocess.run([sys.executable, os.path.join('scripts', 'validate.py'), '--max', '100000'], capture_output=True, text=True).stdout
msgs, cur = collections.defaultdict(list), None
for line in out.splitlines():
    mm = re.match(r'\s*(V\d+) ', line)
    if mm:
        cur = mm.group(1)
        continue
    if cur in ('V16', 'V28') and line.startswith('       - '):
        msgs[cur].append(line[9:])
acc = []
for msg in msgs['V16']:
    sid, age, w = re.match(r'(P\d{5}-\d{2}): duration (-?\d+) ± (\d+) years', msg).groups()
    basis = V16_BASIS[sid[:6]]
    acc.append({'check': 'V16', 'id': sid, 'match': f'duration {age} ± {w} years',
                'reason': f'hand review (C8): {basis}; the stored dates are the best single estimate (standards §6.1) and Duration '
                          f'{grade(int(age), DUR_T)} at {age} years stands (S374 D4 a)', 'session': SES})
for msg in msgs['V28']:
    sid, name, val, thr = re.match(r'(P\d{5}-\d{2}): (area|population) ([\d.]+) within 10% of the threshold ([\d,]+)', msg).groups()
    acc.append({'check': 'V28', 'id': sid, 'match': f'{name} {val} within',
                'reason': f'hand review (C8): {V28_BASIS[sid]}; the stored {val} million decides the grade (threshold {thr}; S374 D5 a)',
                'session': SES})
got = {r['id'] for r in acc}
assert got == {s for s in got if s[:6] in V16_BASIS or s in V28_BASIS}, got
assert len([r for r in acc if r['check'] == 'V16']) == 20 and len([r for r in acc if r['check'] == 'V28']) == 13, \
    (len(msgs['V16']), len(msgs['V28']))
path = os.path.join('docs', 'accepted-warnings.csv')
with open(path, encoding='utf-8', newline='') as f:
    old = [r for r in csv.DictReader(f) if r['session'] != SES]
with open(path, 'w', encoding='utf-8', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=['check', 'id', 'match', 'reason', 'session'], lineterminator='\n')
    wr.writeheader()
    wr.writerows(old)
    wr.writerows(sorted(acc, key=lambda r: (int(r['check'][1:]), r['id'])))
print(f'wrote {path}: {len(old)} earlier rows + {len(acc)} accepted by hand (V16 20, V28 13)')

# ------------------------------------------------------------------ D7 a: carried list and the change list (notes/review)
CARRY_C9 = ['P00002-01', 'P00041-02', 'P00078-08', 'P00108-01', 'P00089-02', 'P00064-12', 'P00142-01', 'P00210-06', 'P00283-08',
            'P00478-02', 'P00513-02', 'P00503-02', 'P00582-02', 'P00812-04', 'P00812-02', 'P00859-02']
CARRY_C10 = ['P01073-05', 'P02099-01', 'P01275-09']
rp = os.path.join('..', 'notes', 'review')
os.makedirs(rp, exist_ok=True)
with open(os.path.join(rp, 'S374-C8-carried.csv'), 'w', encoding='utf-8', newline='') as f:
    wr = csv.writer(f, lineterminator='\n')
    wr.writerow(['phase_id', 'to_session', 'what'])
    for p in CARRY_C9:
        wr.writerow([p, 'C9', 'non-S cells re-read with the drift outliers (S cells and anchors settled in C8; S374 D7 a)'])
    for p in CARRY_C10:
        wr.writerow([p, 'C10', 'D cells in economy, governance and social welfare (the V28 warning settled in C8; S374 D7 a)'])
with open(os.path.join(rp, 'S374-C8-changes.csv'), 'w', encoding='utf-8', newline='') as f:
    wr = csv.writer(f, lineterminator='\n')
    wr.writerow(['phase_id', 'dimension', 'old', 'new', 'why'])
    wr.writerows(changed)
print(f'wrote notes/review/S374-C8-carried.csv ({len(CARRY_C9)} to C9, {len(CARRY_C10)} to C10) and S374-C8-changes.csv')
