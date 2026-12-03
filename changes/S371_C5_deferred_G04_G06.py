"""S371 — Stage 3 close session C5: the deferred records of G04–G06 (V40) decided, with the Kingdom of Iha (S147).

Scope: the 43 `defer` records of South Asia (10), Central Asia (4) and West Asia (29), and the Kingdom of Iha (Saparua, Maluku;
handed to the close by the G03 screening, S147, with no record). Every record ends with an outcome; nothing stays deferred (W12 at
the close: where the sources read cannot establish a polity, the record says so under I4 or I5).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-02-S371-C5.md):
  D1  Janjira (X0526): 'a' added 1707–1870 (the Siddi state after the Mughal admiralty, R2 a reading; own fleet, wars and the Peshwa
      treaty of 1733; British subordination 1870) | 'b' kept i5_v3 (Mughal admirals, then Maratha and British spheres).
  D2  Afrasiyab Basra (X0744): 'a' added 1596–1668 (hereditary pashas under the v1.68 suzerainty test) | 'b' kept i5_v1 with the Ottomans.
  D3  Kingdom of Kurdistan (X0760): 'a' i3 (Sulaymaniyah held twice for under a year each, 1922–1923 and 1923–1924) | 'b' added 1922–1924.
  D4  Sirohi and Karauli (X0498, X0499): 'a' i5_v3 (Mewar, Malwa, Mughal and Maratha overlordship; no own treaty before the British)
      | 'b' tested again with Rajput chronicles for c. 1405–1452 (Sirohi) and 1708–1817.
  D5  The Himalayan and Ladakhi records (X0513 Lo, X0516 the Simhas of Patan, X0517 Banepa, X0523 Kangra before 1620, X0524 the first
      dynasty of Maryul): 'a' i4 | 'b' earlier spans tested with the Tibetan and hill-state sources (Jackson, Petech, Hutchison and Vogel).
  D6  Ottoman hereditary houses (X0732 Jaqeli pashas, X0734 Ardalan, X0743 Muntafiq, X0747 Bani Khalid 1818–1830): 'a' i5_v1 (the
      suzerain appointed outsiders, rotated holders or installed shaykhs) | 'b' tested again with dated lists.
  D7  The Ibadi imamate of Nizwa 1406–1624 (X0722): 'a' i4 (one official list; who held Nizwa beside the Nabhani not read) | 'b' added.
  D8  The other records and the Kingdom of Iha: outcomes as in the report (§2).
Run from the repo root:  python changes/S371_C5_deferred_G04_G06.py   then  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
from nominal_labels import check as nl_check

d = Data('.', session='S371')
DATE = '2026-12-02'
W = 'enwiki'
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
TAG_EN, TAG_ZH = 'C5 (S371): ', 'C5（S371）：'

S = dict(
    RECW=('enwiki_deferred_g04_g06_c5', 'English Wikipedia, "Kalachuris of Ratnapura", "Sirohi State", "Karauli State", "Upper Mustang", '
          '"Banepa", "Kangra State", "Kingdom of Maryul", "Kholm, Afghanistan", "Maimana Khanate", "Kulob", "Islamic Revolutionary State of '
          'Afghanistan", "Suhum", "Beylik of Dilmaç", "Kish Island", "Imamate of Oman", "Beylik of Tanrıbermiş", "Beylik of Lâdik", '
          '"Kubadoğulları Beylik", "Childir Eyalet", "Principality of Svaneti", "Ardalan", "Qara Bayat Amirdom", "Javad Khanate", '
          '"Hakkâri dynasty", "Al-Muntafiq", "Bani Khalid Emirate", "Uyayna", "Mahra Sultanate", "Banu Ka\'b", "Abu \'Arish", '
          '"Bandar Lengeh", "Kathiri", "Kingdom of Kurdistan", "Mahmud Barzanji", "Kingdom of Iha" (built-in browser, through the API, S371)',
          'https://en.wikipedia.org/wiki/Kingdom_of_Kurdistan', ''),
    JJW=('janjira_wiki_c5', 'English Wikipedia, "Janjira State" (history and list of wazirs and nawabs), "Murud-Janjira", "Siege of Janjira", '
         '"Yakut Khan" (built-in browser, through the API and search extracts, S371)', 'https://en.wikipedia.org/wiki/Janjira_State',
         '"Bajirao\'s forces, however, did not take Janjira fort ... the Peshwa acknowledged Abdul Rehman as the \'legitimate ruler\' of Janjira"; '
         '"Initially the rulers of the state held the title of \'wazir\', but after 1803 the title of \'nawab\' was officially recognized"; list: '
         'Surur Yakut Khan II 1707–1732 … Ibrahim Khan III 31 Aug 1848 – 28 Jan 1879.'),
    JJX=('janjira_eb1911_c5', 'Encyclopaedia Britannica (1911), "Janjira" (Wikisource); C. Buyers, royalark.net, "Janjira: the Sidi dynasty"; '
         'an academia.edu study of the Sidis of Janjira citing the Imperial Gazetteer; read through search extracts, S371',
         'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Janjira',
         'EB 1911: "did not come under direct subordination to the British until 1870". Royalark (Ibrahim Khan III): "Deprived of his '
         'jurisdictional powers in 1869 but had these restored to him in 1870". Study: "Malik Ambar appointed one Sidi Surur as commander of '
         'Janjira in 1618"; "Sidi Sumbul was made the admiral of the Mughal navy in 1671".'),
    BSW=('basra_wiki_c5', 'English Wikipedia, "The Prince of Basra", "Basra Eyalet", "Safavid invasions of Basra", "Safavid occupation of Basra" '
         '(built-in browser, through the API and search extracts, S371)', 'https://en.wikipedia.org/wiki/The_Prince_of_Basra',
         '"In 1596, the Ottoman governor of Basra sold Basra to the merchant Afrasiab ... transforming Basra into a hereditary emirate that lasted '
         'until 1668"; "in 1667, when Husayn Pasha ... refused to acknowledge the suzerainty of the Sultan"; "Afrasiyab died in the summer of 1624".'),
    BSX=('basra_lorimer_c5', 'J. G. Lorimer, Gazetteer of the Persian Gulf I (1915), and the Admiralty handbook "Iraq and the Persian Gulf" '
         '(after Longrigg, Four Centuries of Modern Iraq, 1925), Qatar Digital Library; R. Matthee, "Between Arabs, Turks and Iranians: the town '
         'of Basra, 1600–1700", BSOAS 69 (2006); B. Çağlar, Kadim 4 (2022) on Kara Mustafa Pasha\'s Basra campaigns 1667–1671; read through '
         'search extracts, S371', 'https://www.qdl.qa/archive/81055/vdc_100023575947.0x00008f',
         'Lorimer: Afrasiyab "died apparently about the end of 1624" and "was succeeded by his son \'Ali Pasha"; "the Sultan accepted the '
         'ringleader Afrasiyab and after him his son Ali as Pashas of the ayalat ... keeping the Persians out of their territory (1624—1625)"; '
         '"\'Ali Pasha died about 1646 and was succeeded by Husain Pasha ... His uncles ... with the permission of the Porte attacked him".'),
    KDX=('kurdistan_c5', 'English Wikipedia, "Mahmud Barzanji" and "Kingdom of Kurdistan" (S371); C. J. Edmonds, Kurds, Turks and Arabs (1957) '
         'and S. Eskander\'s LSE thesis (1999) are cited there but were not read', 'https://en.wikipedia.org/wiki/Mahmud_Barzanji', ''),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(x for x in a if x).split(';')))

def check_notes(en, zh):
    bad = nl_check(en, zh)
    if bad:
        raise SystemExit(f'nominal labels: {bad}\n{en}\n{zh}')

G = lambda g, en, zh: (g, en, zh)
def rate_new(scope, gr):
    f = {}
    for dim, (g, en, zh) in gr.items():
        f[dim] = g; f[dim + '_why_en'] = en; f[dim + '_why_zh'] = zh
    d.set_rating(scope, source=W, rated_on=DATE, rubric_version='2.2', **f)

def measures(scope, a, p, year, note_en, note_zh, src, acert=DP):
    d.set_measure(scope, source=src, area_kkm2=str(a), area_year=str(year), area_method='estimate', area_source=src, area_certainty=acert,
                  population_m=str(p), population_year=str(year), population_method='estimate', population_source=src,
                  population_certainty=DP, note_en=note_en, note_zh=note_zh)

SA, CA, WA, SEA = 'reg.south_asia', 'reg.central_asia', 'reg.west_asia', 'reg.southeast_asia'
OTT, MAR, MUG, SAF, UK = 'P00621', 'P00847', 'P00782', 'P00761', 'P00859'

# ------------------------------------------------------------------ vocabulary
d.add_term('places', source=JJW, id='place.janjira', en='Janjira', zh='简吉拉', modern_en='Murud', modern_zh='穆鲁德', country='IND',
           note_en='The island fort of Murud-Janjira, seat of the Siddi rulers', note_zh='穆鲁德—简吉拉岛堡，西迪统治者之驻地')
d.request_wikidata('places', 'place.janjira', 'Murud-Janjira')
d.add_term('places', source=BSW, id='place.basra', en='Basra', zh='巴士拉', modern_en='Basra', modern_zh='巴士拉', country='IRQ',
           note_en='The port city on the Shatt al-Arab', note_zh='阿拉伯河畔之港城')
d.request_wikidata('places', 'place.basra', 'Basra')
d.add_term('ethnic_groups', source=JJW, id='eth.siddi', en='Siddi', zh='西迪人', parent='', level='people',
           note_en='People of East African (Habesha) descent in western India; the ruling house and nobility of Janjira',
           note_zh='印度西部之东非（哈贝沙）后裔；简吉拉之统治家族与贵族')
d.request_wikidata('ethnic_groups', 'eth.siddi', 'Siddi')

# ------------------------------------------------------------------ D1 a: Janjira added
JJ_SRC = X2(W, JJW, JJX)
JJ_EN = ('C5 (S371) D1 a; S172 X0526, S151 C173. The state of the Siddi (Habshi) rulers of the island fort of Janjira on the Konkan coast, with '
         'Murud, Shrivardhan and, from about 1731, Jafarabad in Kathiawar. Siddi commanders held the fort for Ahmadnagar and Bijapur, and from '
         '1671 the Siddis were the Mughal admirals with an imperial subsidy for their fleet: those years fail V3 under the S151 R2 a reading '
         '(war only on imperial orders). From the end of Aurangzeb\'s reign the house held its island, fleet and mainland lands by its own '
         'succession among the Siddi nobles, fought the Marathas and the Angres on its own account and made its own treaty with the Peshwa '
         '(1733: the Peshwa acknowledged its ruler and the Siddis gave up most of their mainland), and the Company dealt with it as a separate '
         'power. Ends 1870: the British deprived the nawab of his jurisdiction (1869) and restored it under their direct subordination (1870; '
         'EB 1911; T2). Nominal start: 1618 (Malik Ambar\'s Siddi commander at Janjira; the fort in Siddi hands from 1621). Nominal end: 1948 '
         '(the state merged with India). Evidence tier A (I4 v1.24): Company and Maratha records. Rulers after the enwiki list (wazirs to 1803, '
         'then nawabs); its date for Abd al-Rahman (1737) differs from the treaty of 1733, which names him.')
JJ_ZH = ('C5（S371）D1 a；S172 X0526，S151 C173。康坎海岸简吉拉岛堡之西迪（哈卜什）统治者之国，领穆鲁德、什里瓦尔丹，约1731年起兼领卡提阿瓦之贾法拉巴德。'
         '西迪将领先后为艾哈迈德讷格尔与比贾布尔守此堡，1671年起西迪人为莫卧儿海军统帅，其舰队受帝国资助：依S151 R2 a之读法，此诸年不合V3（仅奉帝命作战）。'
         '自奥朗则布朝末起，该家族于西迪贵族中自行继承，据有岛堡、舰队与陆上领地，自行与马拉塔及安格雷家族交战，并与佩什瓦自订条约'
         '（1733年：佩什瓦承认其统治者，西迪人让出大部分陆地），东印度公司亦以独立势力待之。1870年终：英国剥夺纳瓦卜之司法权（1869年），'
         '复于其直接从属下恢复之（1870年；1911年《不列颠百科全书》；T2）。名义起始：1618年（马利克·安巴尔所任简吉拉之西迪将领；1621年起堡为西迪人所据）。'
         '名义终止：1948年（该邦并入印度）。证据等级A（I4 v1.24）：东印度公司与马拉塔记录。统治者依英文维基列表（1803年前称维齐尔，其后称纳瓦卜）；'
         '其所载阿卜杜勒·拉赫曼之年代（1737年）与提及其名之1733年条约不合。')
check_notes(JJ_EN, JJ_ZH)
JANJ = d.add_polity(
    fields={'name_en': 'Janjira State', 'name_zh': '简吉拉邦', 'region_id': SA, 'present_day_codes': 'IND', 'founder_en': 'Surur Yaqut Khan II',
            'founder_zh': '苏鲁尔·亚古特汗二世', 'evidence_tier': 'A', 'wikidata': 'Q18126222', 'enwiki': 'Janjira State'},
    spans=[{'start': 1707, 'end': 1870, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': PB, 'source': JJ_SRC,
            'note_en': JJ_EN, 'note_zh': JJ_ZH}],
    phases=[{'start': 1707, 'end': 1733, 'name_en': 'The Siddi fleet against the Marathas', 'name_zh': '西迪舰队抗马拉塔',
             'note_en': 'From the end of the Mughal admiralty (1707) under Surur Yaqut Khan, with the Siddis\' mainland forts from Rajapuri to '
                        'Raigad, to the Peshwa\'s campaign and treaty (1733).',
             'note_zh': '自莫卧儿海军统帅之职告终（1707年），苏鲁尔·亚古特汗时西迪人据有自拉贾普里至赖加德之陆上诸堡，至佩什瓦之征伐与条约（1733年）止。'},
            {'start': 1733, 'end': 1870, 'name_en': 'The island state of the wazirs and nawabs', 'name_zh': '维齐尔与纳瓦卜之岛国',
             'note_en': 'From the treaty of 1733, which left the Siddis Janjira with Anjanvel and Gowalkot, through the disputed successions of '
                        'the later 18th century and the nawabs recognised from 1803, to the British subordination of 1870. Long phase: one '
                        'small island state under the same house and order throughout (V25).',
             'note_zh': '自1733年条约留予西迪人简吉拉及安詹韦尔与戈瓦尔科特起，历18世纪后期之继承争端与1803年起获承认之纳瓦卜，至1870年英国之从属止。'
                        '长阶段：同一家族与体制下之小岛国，始终如一（V25）。'}],
    ratings={}, source=JJ_SRC, reason_en='C5 (S371) D1 a: X0526 decided; Janjira passes I1 and I5 from 1707 to 1870')
for attr_, val, role, prim, nen, nzh, cert, s, e in [
        ('ethnic_group', 'eth.siddi', 'ruling', T, 'The Siddi ruling house and nobles', '西迪统治家族与贵族', CT, 1707, 1870),
        ('ethnic_group', 'eth.marathi', 'majority', F, 'Marathi-speaking Konkani population', '讲马拉地语之康坎居民', PB, 1707, 1870),
        ('language', 'lang.persian', 'official', T, 'Persian in the court and in dealings with the Mughals and the Company', '宫廷及与莫卧儿、东印度公司往来所用之波斯语', PB, 1707, 1870),
        ('language', 'lang.marathi', 'predominant', F, 'Marathi, the language of the land', '马拉地语，当地之语言', PB, 1707, 1870),
        ('religion', 'rel.sunni_islam', 'official', T, 'Sunni Islam of the ruling house', '统治家族之逊尼伊斯兰教', CT, 1707, 1870),
        ('religion', 'rel.hinduism', 'majority', F, 'The Hindu majority of the population', '人口之印度教多数', PB, 1707, 1870),
        ('capital', 'place.janjira', 'seat', T, 'The island fort of Janjira off Murud', '穆鲁德外海之简吉拉岛堡', CT, 1707, 1870),
        ('government_type', 'gov.mon.elective', '', T, 'Wazirs, from 1803 nawabs, chosen within the house by the Siddi nobles', '由西迪贵族于家族中推选之维齐尔，1803年起称纳瓦卜', PB, 1707, 1870)]:
    d.add_attribute(JANJ, attr_, val, role, source=JJ_SRC, start=s, end=e, is_primary=prim, certainty=cert, note_en=nen, note_zh=nzh)
for en, zh, s, e, title, cert, nen, nzh in [
        ('Surur Yaqut Khan II', '苏鲁尔·亚古特汗二世', 1707, 1732, 'title.wazir', PB, 'enwiki list 1707–1732', '英文维基列表1707—1732年'),
        ('Hasan Khan', '哈桑汗', 1732, 1734, 'title.wazir', DP, 'First time; enwiki list 1732–1734', '第一次；英文维基列表1732—1734年'),
        ('Sumbul Khan', '松布勒汗', 1734, 1737, 'title.wazir', DP, 'enwiki list 1734–1737', '英文维基列表1734—1737年'),
        ('Abd al-Rahman Khan', '阿卜杜勒·拉赫曼汗', 1737, 1740, 'title.wazir', DP, 'enwiki list 1737–1740; the Peshwa\'s treaty of 1733 already names him the legitimate ruler',
         '英文维基列表1737—1740年；1733年佩什瓦条约已称其为合法统治者'),
        ('Hasan Khan', '哈桑汗', 1740, 1745, 'title.wazir', DP, 'Second time; enwiki list 1740–1745', '第二次；英文维基列表1740—1745年'),
        ('Ibrahim Khan I', '易卜拉欣汗一世', 1745, 1757, 'title.wazir', PB, 'First time; enwiki list 1745–1757', '第一次；英文维基列表1745—1757年'),
        ('Muhammad Khan I', '穆罕默德汗一世', 1757, 1757, 'title.wazir', DP, 'enwiki list 1757; died 1757', '英文维基列表1757年；同年卒'),
        ('Ibrahim Khan I', '易卜拉欣汗一世', 1757, 1761, 'title.wazir', PB, 'Second time; enwiki list 1757–1761', '第二次；英文维基列表1757—1761年'),
        ('Yaqut Khan', '亚古特汗', 1761, 1772, 'title.wazir', PB, 'enwiki list: usurper, to 6 June 1772', '英文维基列表：篡位者，至1772年6月6日'),
        ('Abd al-Rahim Khan', '阿卜杜勒·拉希姆汗', 1772, 1784, 'title.wazir', PB, 'enwiki list 1772–1784', '英文维基列表1772—1784年'),
        ('Jauhar Khan', '焦哈尔汗', 1784, 1789, 'title.wazir', DP, 'enwiki list 1784–1789, in dispute with Abd al-Karim Yaqut Khan', '英文维基列表1784—1789年，与阿卜杜勒·卡里姆·亚古特汗相争'),
        ('Abd al-Karim Yaqut Khan', '阿卜杜勒·卡里姆·亚古特汗', 1784, 1789, 'title.wazir:rival', DP, 'enwiki list: rival claimant 1784–1789', '英文维基列表：1784—1789年之对立继承人'),
        ('Ibrahim Khan II', '易卜拉欣汗二世', 1789, 1794, 'title.wazir', PB, 'First time; enwiki list 1789–1794', '第一次；英文维基列表1789—1794年'),
        ('Jumrud Khan', '朱姆鲁德汗', 1794, 1803, 'title.wazir', PB, 'enwiki list 1794–1803', '英文维基列表1794—1803年'),
        ('Ibrahim Khan II', '易卜拉欣汗二世', 1803, 1826, 'title.nawab', PB, 'Second time, as nawab; enwiki list 1803–1826', '第二次，称纳瓦卜；英文维基列表1803—1826年'),
        ('Muhammad Khan', '穆罕默德汗', 1826, 1848, 'title.nawab', PB, 'enwiki list 1826 – 31 August 1848', '英文维基列表1826年—1848年8月31日'),
        ('Ibrahim Khan III', '易卜拉欣汗三世', 1848, 1870, 'title.nawab', CT, 'enwiki list and royalark: 31 August 1848 – 28 January 1879; clipped to 1870 (A.7)',
         '英文维基列表与royalark：1848年8月31日—1879年1月28日；截至1870年（A.7）')]:
    src = X2(W, JJW, JJX) if s == 1848 else X2(W, JJW)
    role = 'rival_claimant' if title.endswith(':rival') else 'monarch'; title = title.split(':')[0]
    d.add_ruler(JANJ, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, source=src, certainty=cert,
                note_en=nen, note_zh=nzh, reason='C5 (S371) D1 a: Janjira added')
measures(JANJ + '-01', 2.5, 0.1, 1720, 'Area: about 2.5 thousand km² (Janjira with the mainland forts and districts before 1733; no Cliopatria layer). '
         'Population: about 100 thousand (no count survives; order of magnitude).',
         '面积：约2.5千平方公里（1733年前之简吉拉及陆上诸堡与地区；无Cliopatria图层）。人口：约10万（无统计存世；数量级）。', JJ_SRC)
measures(JANJ + '-02', 1, 0.08, 1800, 'Area: about 1 thousand km² (Janjira 839 km² in 1931 with Jafarabad; Anjanvel and Gowalkot to 1745). '
         'Population: about 80 thousand (110 thousand in 1931; order of magnitude).',
         '面积：约1千平方公里（1931年简吉拉839平方公里，另有贾法拉巴德；安詹韦尔与戈瓦尔科特至1745年）。人口：约8万（1931年11万；数量级）。', JJ_SRC)
rate_new(JANJ + '-01', {'econ': G('C', 'Coastal trade, fisheries and the revenue of the mainland districts.', '沿海贸易、渔业与陆上诸区之岁入。'),
                        'mil': G('B', 'A sea power that held its island fort against every Maratha attack: notable for its era.', '海上力量，岛堡屡挫马拉塔之进攻：同时代中显著。'),
                        'cult': G('C', 'A small Muslim court.', '小型穆斯林宫廷。'),
                        'tech': G('C', 'The great sea fort and an ocean-going fleet of the period.', '大型海上堡垒与当时之远洋舰队。'),
                        'gov': G('C', 'Rulers chosen within the house by the Siddi nobles.', '由西迪贵族于家族中推选之统治者。'),
                        'soc': G('C', 'Ordinary for its era.', '同时代一般水平。')})
rate_new(JANJ + '-02', {'econ': G('C', 'Coastal trade and fisheries.', '沿海贸易与渔业。'),
                        'mil': G('C', 'Held the island; a small force after 1733.', '保有岛堡；1733年后兵力甚少。'),
                        'cult': G('C', 'A small Muslim court.', '小型穆斯林宫廷。'),
                        'tech': G('C', 'The sea fort of Janjira.', '简吉拉海堡。'),
                        'gov': G('C', 'Rulers chosen within the house; disputed successions.', '于家族中推选之统治者；继承多争。'),
                        'soc': G('C', 'Ordinary for its era.', '同时代一般水平。')})
d.delete_rating(JANJ, reason='C5 (S371): every phase graded (v1.35 §9)', source=JJ_SRC)
d.add_event(name_en='Peshwa\'s treaty with Janjira', name_zh='佩什瓦与简吉拉之条约', type='evt.treaty', start=1733, certainty=PB,
            place_id='place.janjira', source=JJ_SRC,
            note_en='After Bajirao\'s campaign failed to take the island fort, the Peshwa acknowledged Abd al-Rahman as the legitimate ruler of '
                    'Janjira, and the Siddis kept Janjira, Anjanvel and Gowalkot and gave up Raigad, Rewas, Thal, Chaul and their other mainland lands.',
            note_zh='巴吉·拉奥之征伐未能攻下岛堡，佩什瓦遂承认阿卜杜勒·拉赫曼为简吉拉之合法统治者，西迪人保有简吉拉、安詹韦尔与戈瓦尔科特，让出赖加德、雷瓦斯、塔尔、焦尔及其他陆上领地。',
            links=[(JANJ, 'party', ''), (MAR, 'party', '')])
d.add_administration(name_en='Janjira under British paramountcy', name_zh='英国最高权力下之简吉拉', type='protectorate', start=1870, end=1947,
                     admin_polity_ids=UK, native_polity_id=JANJ, present_day_codes='IND', certainty=PB, source=JJ_SRC,
                     note_en='The native state\'s nominal continuation (native polity ' + JANJ + '): under direct British subordination from 1870, '
                             'in the Deccan States Agency, until independence (1947; merged with India in 1948).',
                     note_zh='土邦之名义延续（本土政权' + JANJ + '）：1870年起直接从属英国，属德干诸邦代理处，至独立（1947年；1948年并入印度）。')
d.delete_exclusion('X0526', reason=f'C5 (S371) D1 a: Janjira passes I1 and I5 from 1707 and is added ({JANJ})', source=JJ_SRC)

# ------------------------------------------------------------------ D2 a: Afrasiyab Basra added
BS_SRC = X2(W, BSW, BSX)
BS_EN = ('C5 (S371) D2 a; S210 X0744, S184 C211. The principality of Basra under the house of Afrasiyab, who bought the governorship from the '
         'Ottoman pasha (1596) and held it with his own troops; the sultan accepted him and then his son Ali as pashas (Longrigg), and the '
         'house ruled Basra and the lower delta by its own succession for three generations, keeping the revenue (the lands "all rented by the '
         'governor"), making its own alliance with the Portuguese against Shah Abbas (1624–1625) and its own wars with the Musha\'sha and the '
         'pashas of Baghdad. It passes the v1.68 suzerainty test: the Porte confirmed the house\'s choice and did not rotate or move its '
         'holders; the Porte\'s support for Husayn\'s uncles (c. 1654) did not replace the house. Ends 1668, when Husayn Pasha, having refused '
         'the sultan\'s suzerainty (1667), fled before Kara Mustafa Pasha\'s army and the governor of Baghdad took Basra into direct rule. The '
         'start is the sale of 1596 (some Ottoman studies date the house\'s governorship from 1612); the house did not hold Basra after 1668. '
         'Evidence tier A (I4 v1.24): Ottoman, Portuguese and Carmelite records. Rulers after Lorimer and Matthee (another Lorimer entry '
         'dates Afrasiyab\'s death about 1601).')
BS_ZH = ('C5（S371）D2 a；S210 X0744，S184 C211。阿夫拉西亚卜家族之巴士拉公国：阿夫拉西亚卜自奥斯曼帕夏手中购得总督之职（1596年），以自有军队据之；'
         '苏丹先后承认其本人及其子阿里为帕夏（朗格里格），该家族三代依自身继承统治巴士拉与下游三角洲，自留岁入（土地“皆由总督出租”），'
         '自与葡萄牙人结盟抗阿拔斯沙（1624—1625年），并自与穆沙沙及巴格达帕夏交战。合于v1.68之宗主权检验：奥斯曼朝廷确认该家族之选择，未轮换或调任其持有者；'
         '朝廷支持侯赛因诸叔（约1654年）亦未取代该家族。1668年终：侯赛因帕夏拒奉苏丹宗主权（1667年）后，于卡拉·穆斯塔法帕夏大军前出逃，巴格达总督将巴士拉收归直辖。'
         '起点为1596年之售职（部分奥斯曼研究作1612年起）；1668年后该家族不复据有巴士拉。证据等级A（I4 v1.24）：奥斯曼、葡萄牙与加尔默罗会记录。'
         '统治者依洛里默与马蒂（洛里默另一条目谓阿夫拉西亚卜约卒于1601年）。')
check_notes(BS_EN, BS_ZH)
BASRA = d.add_polity(
    fields={'name_en': 'Principality of Basra', 'name_zh': '巴士拉公国', 'region_id': WA, 'present_day_codes': 'IRQ', 'founder_en': 'Afrasiyab',
            'founder_zh': '阿夫拉西亚卜', 'evidence_tier': 'A', 'wikidata': 'Q115861937', 'enwiki': 'The Prince of Basra'},
    spans=[{'start': 1596, 'end': 1668, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': PB, 'source': BS_SRC,
            'note_en': BS_EN, 'note_zh': BS_ZH}],
    phases=[{'start': 1596, 'end': 1624, 'name_en': 'Afrasiyab', 'name_zh': '阿夫拉西亚卜',
             'note_en': 'From the purchase of the governorship (1596) to Afrasiyab\'s death (1624), as the Safavids took Baghdad and turned on Basra.',
             'note_zh': '自购得总督之职（1596年）至阿夫拉西亚卜去世（1624年），其时萨法维取巴格达并转攻巴士拉。'},
            {'start': 1624, 'end': 1668, 'name_en': 'Ali Pasha and Husayn Pasha', 'name_zh': '阿里帕夏与侯赛因帕夏',
             'note_en': 'From Ali Pasha\'s accession (1624) and the repulse of the Safavids with Portuguese help, through Basra\'s height as an '
                        'entrepôt and Husayn Pasha\'s quarrels with his uncles and Baghdad, to the Ottoman conquest (1668).',
             'note_zh': '自阿里帕夏即位（1624年）并借葡萄牙之助击退萨法维起，历巴士拉作为转口港之鼎盛及侯赛因帕夏与诸叔、巴格达之争，至奥斯曼征服（1668年）止。'}],
    ratings={}, source=BS_SRC, reason_en='C5 (S371) D2 a: X0744 decided; the Afrasiyab house passes the v1.68 suzerainty test, 1596–1668')
for attr_, val, role, prim, nen, nzh, cert in [
        ('ethnic_group', 'eth.arab', 'majority', T, 'Arab townsmen and tribes of the lower delta', '下游三角洲之阿拉伯市民与部落', CT),
        ('language', 'lang.arabic', 'predominant', T, 'Arabic', '阿拉伯语', CT),
        ('language', 'lang.ottoman_turkish', 'official', F, 'Ottoman Turkish in the pashas\' chancery', '帕夏衙署之奥斯曼土耳其语', PB),
        ('religion', 'rel.sunni_islam', 'official', T, 'Sunni Islam of the ruling house', '统治家族之逊尼伊斯兰教', CT),
        ('religion', 'rel.shia_islam', 'major', F, 'Shia Muslims of the town and marshes', '城中与沼泽地区之什叶派穆斯林', PB),
        ('capital', 'place.basra', 'seat', T, 'Basra', '巴士拉', CT),
        ('government_type', 'gov.mon', '', T, 'Hereditary pashas under the sultan\'s confirmation', '经苏丹确认之世袭帕夏', PB)]:
    d.add_attribute(BASRA, attr_, val, role, source=BS_SRC, start=1596, end=1668, is_primary=prim, certainty=cert, note_en=nen, note_zh=nzh)
for en, zh, s, e, cert, nen, nzh in [
        ('Afrasiyab', '阿夫拉西亚卜', 1596, 1624, PB, 'Bought the governorship 1596; died 1624 (Lorimer, Matthee)', '1596年购得总督之职；1624年卒（洛里默、马蒂）'),
        ('Ali Pasha', '阿里帕夏', 1624, 1646, DP, 'Lorimer: succeeded 1624, died about 1646 (some accounts 1650)', '洛里默：1624年继位，约1646年卒（一说1650年）'),
        ('Husayn Pasha', '侯赛因帕夏', 1646, 1668, DP, 'Lorimer: from about 1646; briefly driven out by his uncles with Baghdad\'s army (c. 1654); fled 1668',
         '洛里默：约1646年起；约1654年一度为其诸叔借巴格达之军逐出；1668年出逃')]:
    d.add_ruler(BASRA, role='monarch', title_id='title.pasha', name_en=en, name_zh=zh, start=s, end=e, source=BS_SRC, certainty=cert,
                note_en=nen, note_zh=nzh, reason='C5 (S371) D2 a: Basra added')
d.add_relation(BASRA, OTT, 'vassal_of', start=1596, end=1667, certainty=PB, source=BS_SRC,
               note_en='Pashas confirmed by the sultan; tribute and the khutba', note_zh='经苏丹确认之帕夏；纳贡并以其名诵呼图白')
for scope, y in ((BASRA + '-01', 1610), (BASRA + '-02', 1650)):
    measures(scope, 25, 0.15, y, 'Area: about 25 thousand km² (the Basra eyalet, 25.6 thousand km² in the 19th century; no Cliopatria layer for the '
             'house). Population: about 150 thousand (the town about 50 thousand by 1650, Matthee; order of magnitude).',
             '面积：约25千平方公里（巴士拉行省，19世纪2.56万平方公里；Cliopatria无该家族之图层）。人口：约15万（马蒂谓1650年城中约5万；数量级）。', BS_SRC)
BSG = {'econ': G('B', 'A leading entrepôt of the Gulf between India, Persia and the Ottoman lands: notable for its era.', '印度、波斯与奥斯曼之间海湾首要之转口港：同时代中显著。'),
       'mil': G('C', 'Held Basra against the Safavids with Portuguese help.', '借葡萄牙之助守巴士拉抗萨法维。'),
       'cult': G('C', 'A provincial Ottoman court.', '奥斯曼行省宫廷。'),
       'tech': G('C', 'Ordinary for its era.', '同时代一般水平。'),
       'gov': G('C', 'A hereditary pashalik.', '世袭帕夏领地。'),
       'soc': G('C', 'Ordinary for its era.', '同时代一般水平。')}
rate_new(BASRA + '-01', BSG)
rate_new(BASRA + '-02', BSG)
d.delete_rating(BASRA, reason='C5 (S371): every phase graded (v1.35 §9)', source=BS_SRC)
d.add_event(name_en='Safavid attacks on Basra', name_zh='萨法维进攻巴士拉', type='evt.war', start=1624, end=1629, certainty=PB, place_id='place.basra',
            source=BS_SRC,
            note_en='After taking Baghdad (1623) Shah Abbas demanded Afrasiyab\'s allegiance and sent Imam Quli Khan against Basra (1624, 1625, '
                    '1628–1629); a Portuguese armada and the pasha\'s forces held the city, and the attempts ended with Abbas\'s death.',
            note_zh='阿拔斯沙取巴格达（1623年）后要求阿夫拉西亚卜臣服，并遣伊玛目·库里汗攻巴士拉（1624、1625、1628—1629年）；葡萄牙舰队与帕夏之军守住该城，阿拔斯死后攻势遂止。',
            links=[(BASRA, 'party', ''), (SAF, 'party', ''), ('P00528', 'party', '')])
d.add_event(name_en='Ottoman reconquest of Basra', name_zh='奥斯曼收复巴士拉', type='evt.annexation', start=1668, certainty=PB, place_id='place.basra',
            source=BS_SRC,
            note_en='Husayn Pasha refused the sultan\'s suzerainty (1667); Kara Mustafa Pasha\'s expedition took Basra, Husayn fled to Persia and India, '
                    'and Basra became an ordinary province under governors from Baghdad.',
            note_zh='侯赛因帕夏拒奉苏丹宗主权（1667年）；卡拉·穆斯塔法帕夏之远征取巴士拉，侯赛因逃往波斯与印度，巴士拉成为受巴格达所派总督治理之普通行省。',
            links=[(BASRA, 'affected', 'end'), (OTT, 'party', '')])
d.delete_exclusion('X0744', reason=f'C5 (S371) D2 a: the Afrasiyab house passes the v1.68 test and is added ({BASRA})', source=BS_SRC)

# ------------------------------------------------------------------ the records decided (D3–D8)
def rec(xid, outcome, related, en, zh, src, **kw):
    d.set_exclusion(xid, source=src, outcome=outcome, related_polity_id=related, reason_en=en, reason_zh=zh,
                    reason='C5 (S371): deferred record decided', **kw)

REC = X2(W, RECW)
# G04 South Asia
rec('X0497', 'i4', 'P01712',
    TAG_EN + 'The later Haihaya kings of Ratanpur are attested by inscriptions of Vahara (1494, 1513), but no ruler between 1513 and the late '
    '17th century is recorded in a contemporary source, and the line to the Maratha conquest (1741) rests on the 19th-century genealogy of '
    '55 kings and the deshbahi records (enwiki; EB 1911): I4 not met for a dated succession.',
    TAG_ZH + '拉坦布尔之后期海哈亚诸王有瓦哈拉之铭文（1494、1513年）为证，然1513年至17世纪末无同时代记录之统治者，至马拉塔征服（1741年）之世系依19世纪所考五十五王之谱牒与地方档册（英文维基；1911年《不列颠百科全书》）：有年代之继承不合I4。',
    X2(REC, 'eb1911_gondwana'))
rec('X0498', 'i5_v3', 'P00255',
    TAG_EN + 'S371 D4 a. Sirohi has a dated list of raos (enwiki), but its periods of its own war and treaty are not shown: Kumbha of Mewar '
    'attacked it (1452) and its raos were his vassals, Surtan resisted Akbar\'s generals (1583) before Sirohi became a Mughal tributary, and '
    'in the 18th century Jodhpur claimed it as a dependency until the British disallowed the claim (1817) and made the treaty of 1823 (EB 1911): '
    'i5_v3 with Mewar (then the Mughals and Jodhpur). (b: c. 1405–1452 and 1708–1817 tested again with the Rajput chronicles.)',
    TAG_ZH + 'S371 D4 a。锡罗希有可定年之拉奥世系（英文维基），然未见其自行战和之时期：梅瓦尔之贡巴攻之（1452年），其拉奥为其附庸；苏尔坦抵御阿克巴诸将（1583年），其后锡罗希为莫卧儿之纳贡者；'
    '18世纪焦特布尔称之为附属，至英国否认其主张（1817年）并订1823年条约（1911年《不列颠百科全书》）：i5_v3，属梅瓦尔（后属莫卧儿与焦特布尔）。（b：约1405—1452年与1708—1817年依拉杰普特编年史重验。）',
    X2(REC, 'eb1911_rajputana'))
rec('X0499', 'i5_v3', 'P00467',
    TAG_EN + 'S371 D4 a. Karauli lost its capital to Mahmud Khilji of Malwa (1454) and ruled a small territory from Untgarh until Gopaldas '
    'recovered Karauli under Akbar as a Mughal mansabdar; in the 18th century it paid tribute to the Marathas until its subsidiary treaty '
    'with the Company (9 November 1817). Its rulers are listed without dates (enwiki), and no war or treaty of its own is dated: i5_v3 with Amber '
    '(the Mughal and Maratha order of eastern Rajputana). (b: tested again with the Rajput chronicles.)',
    TAG_ZH + 'S371 D4 a。卡劳利之都城为马尔瓦之马哈茂德·基尔吉所夺（1454年），此后自温特加尔统治小块领地，至戈帕尔达斯于阿克巴时以莫卧儿曼萨布达尔身份收复卡劳利；'
    '18世纪向马拉塔纳贡，至与东印度公司订附属条约（1817年11月9日）。其统治者仅有无年代之名单（英文维基），亦无可定年之自主战和：i5_v3，属安伯（拉贾斯坦东部之莫卧儿与马拉塔秩序）。（b：依拉杰普特编年史重验。）',
    X2(REC, 'eb1911_rajputana'))
rec('X0513', 'i4', 'P01743',
    TAG_EN + 'S371 D5 a. The kingdom of Lo was founded by Ame Pal (c. 1380) and held the neighbouring Tibetan-speaking valleys until Jumla reduced '
    'it (c. 1544–1560); its kings before Jumla are known from Tibetan histories and later genealogies that were not read, with no dated list in '
    'enwiki ("Upper Mustang") or WorldStatesmen before the 18th century: I4 not met for the independent period; a vassal of Jumla (P01743) and '
    'from 1795 of Nepal. (b: tested with Jackson\'s and the Tibetan sources.)',
    TAG_ZH + 'S371 D5 a。洛王国由阿梅·帕尔所建（约1380年），据有邻近之藏语诸谷，至久姆拉降服之（约1544—1560年）；久姆拉之前诸王见于未读之藏文史籍与后出谱系，'
    '英文维基（“上木斯塘”）与WorldStatesmen于18世纪前皆无可定年之世系：独立时期不合I4；其后为久姆拉（P01743）之附庸，1795年起为尼泊尔之附庸。（b：依杰克逊与藏文资料检验。）',
    X2(REC, 'worldstatesmen_nepal'))
rec('X0516', 'i4', 'P01388',
    TAG_EN + 'S371 D5 a. Vishnu Simha\'s house ruled Patan from about 1519 until Shivasimha of Kantipur took it (1597), but enwiki notes that '
    '"the nature of the sovereignty of Patan is still a topic of discussion among scholars", the Simhas are dated only in the LOC country study, '
    'and no independent account of their wars or treaties was read: I4 not met for a polity of its own beside the Malla kings.',
    TAG_ZH + 'S371 D5 a。毗湿奴·辛哈家族约自1519年统治帕坦，至加德满都之希瓦辛哈取之（1597年），然英文维基指出“帕坦主权之性质至今仍为学者所争论”，'
    '辛哈家族仅于美国国会图书馆国别研究中有年代，亦未读到其战和之独立记述：作为马拉诸王之外之独立政权不合I4。', X2(REC, 'loc_nepal_malla'))
rec('X0517', 'i4', 'P01387',
    TAG_EN + 'S371 D5 a. Banepa, the fourth share of the division of 1482, has one raja in EB 1911 (who died without issue); enwiki has it annexed '
    'by or submitted to Bhaktapur soon after, and the LOC study has it break away until reincorporated into Bhaktapur in 1649. The sources '
    'conflict and no two successive rulers are attested: I4 not met (as the Oirat, X0169).',
    TAG_ZH + 'S371 D5 a。巴内帕为1482年分国之第四份，1911年《不列颠百科全书》仅载一位拉惹（无嗣而卒）；英文维基谓其不久即为巴克塔普尔所并或臣服，'
    '美国国会图书馆研究则谓其自立，至1649年复并入巴克塔普尔。诸说相左，且无两位相继之统治者可证：不合I4（同斡亦剌，X0169）。', X2(REC, 'eb1911_himalaya;loc_nepal_malla'))
rec('X0523', 'i4', 'P01748',
    TAG_EN + 'S371 D5 a. The Katoch rajas held Nagarkot (Kangra) through the attacks of Mahmud (1009), Firuz Shah (1360) and Akbar\'s siege until '
    'Jahangir took the fort (1620); Prithvi Chand defeated a Tughluq army (1333). No dated list of the medieval rajas could be read (Hutchison and '
    'Vogel not reachable; enwiki names only single rulers): I4 not met for an earlier span of the Kingdom of Kangra (P01748, from 1751).',
    TAG_ZH + 'S371 D5 a。卡托奇诸拉惹据纳加尔科特（康格拉），历马哈茂德（1009年）、菲鲁兹沙（1360年）之进攻与阿克巴之围，至贾汉吉尔取堡（1620年）；普里特维·昌德曾败图格鲁克之军（1333年）。'
    '无可读之中世纪拉惹定年世系（哈奇森与福格尔未能取得；英文维基仅提及个别统治者）：作为康格拉王国（P01748，1751年起）之较早区间不合I4。', X2(REC, 'eb1911_west_himalaya'))
rec('X0524', 'i4', 'P01384',
    TAG_EN + 'S371 D5 a. The kingdom of Maryul founded by Lhachen Palgyigon (c. 930), with its capital at Shey, overlordship of Guge under Lhachen '
    'Utpala and the later division between Leh and Basgo, is known from the Ladakh chronicle, whose kings before the Namgyal (1460) are not dated '
    'in the sources read (enwiki "Kingdom of Maryul" gives no regnal years): I4 not met for an earlier span of the Kingdom of Ladakh (P01384).',
    TAG_ZH + 'S371 D5 a。拉钦·贝吉衮所建之玛域王国（约930年），都谢伊，拉钦·乌特帕拉时宗主古格，后分为列城与巴斯郭两支，见于拉达克编年史，'
    '然所读资料中南杰王朝（1460年）以前诸王均无年代（英文维基“玛域王国”无在位年）：作为拉达克王国（P01384）之较早区间不合I4。', REC)
rec('X0528', 'i5_v3', MAR,
    TAG_EN + 'Muhammad Khan Bangash founded Farrukhabad (1714) as a Mughal noble and served as governor of Malwa and Allahabad on imperial '
    'orders; after his death (1743) Safdar Jang of Oudh seized the state and executed his sons (1749–1750), Ahmad Khan recovered it and fought '
    'Oudh (1750), and the Marathas defeated him (1751) and took tribute; from the 1770s the nawabs were under Oudh until the cession to the '
    'Company (1801–1802). Its one period of its own war (1750–1751) falls far short of the about 25 years the hereditary-governor test asks '
    '(v1.68): i5_v3 with the Maratha Empire (then Oudh).',
    TAG_ZH + '穆罕默德汗·班加什以莫卧儿贵族身份建法鲁卡巴德（1714年），并奉帝命任马尔瓦与安拉阿巴德总督；其卒（1743年）后，奥德之萨夫达尔·忠格夺其国并处死其诸子（1749—1750年），'
    '艾哈迈德汗收复之并与奥德交战（1750年），马拉塔败之（1751年）并收其贡；1770年代起诸纳瓦卜从属奥德，至割予东印度公司（1801—1802年）。其唯一之自主战争时期（1750—1751年）'
    '远不及世袭总督检验（v1.68）所需之约25年：i5_v3，属马拉塔帝国（后属奥德）。', REC)
# G05 Central Asia
rec('X0574', 'i4', 'P01801',
    TAG_EN + 'Kilich Ali Beg made Khulm the strongest of the eastern khanates (c. 1786–1817, holding Balkh and Aibak), but he is the only dated '
    'ruler: his sons held Khulm as dependants of Murad Beg of Kunduz in the 1820s–1830s, and Mir Wali\'s years to the Afghan conquest (1850) are '
    'not dated in the sources read (Lee 1996 not read): I4 not met for two successive dated rulers.',
    TAG_ZH + '基里奇·阿里伯克使胡勒姆成为东部诸汗国中最强者（约1786—1817年，兼领巴尔赫与艾巴克），然仅其一人有年代：其诸子于1820—1830年代作为昆都士穆拉德伯克之附属据胡勒姆，'
    '米尔·瓦里至阿富汗征服（1850年）之年代于所读资料中不详（李1996年未读）：不合I4（须两位相继且有年代之统治者）。', X2(REC, 'ruwiki'))
rec('X0576', 'i4', 'P00884',
    TAG_EN + 'Andkhoy, Shibirghan and Sar-i Pul fought their own wars between Bukhara, Herat and Kabul (1844–1845; enwiki "Maimana Khanate"), but '
    'only Ghazanfar Khan and Sufi Khan of Andkhoy and Rustam Khan of Shibirghan are named, without a continuous dated list: I4 not met.',
    TAG_ZH + '安德胡伊、希比尔甘与萨尔普勒于布哈拉、赫拉特与喀布尔之间自行交战（1844—1845年；英文维基“迈马纳汗国”），然仅载安德胡伊之加赞法尔汗与苏菲汗及希比尔甘之鲁斯塔姆汗，无连续定年之世系：不合I4。', REC)
rec('X0579', 'i4', 'P00901',
    TAG_EN + 'The Uzbek begs of Hisar, Kulob and Ura-Tyube were often independent of Bukhara and Kokand, but Kulob was taken by Murad Beg of '
    'Kunduz (1832) and Kulob and Hisar paid tribute to Darvaz (ruwiki); enwiki ("Kulob") has the region usually aligned with Bukhara. No dated '
    'list of the begs could be read: I4 not met.',
    TAG_ZH + '希萨尔、库洛布与乌拉秋别之乌兹别克伯克常不受布哈拉与浩罕节制，然库洛布为昆都士之穆拉德伯克所取（1832年），库洛布与希萨尔向达尔瓦兹纳贡（俄文维基）；'
    '英文维基（“库洛布”）谓该地区通常依附布哈拉。无可读之伯克定年世系：不合I4。', X2(REC, 'ruwiki'))
rec('X0581', 'i4', 'P01327',
    TAG_EN + 'Mawlawi Afzal\'s Islamic Revolutionary State in the upper Bashgal valley had consulates in Saudi Arabia and Pakistan and was absorbed '
    'by the Taliban emirate, but the enwiki stub (after van der Schriek 2006) gives no year of foundation or end and no second leader, so neither '
    'the span nor I3 can be dated: I4 not met.',
    TAG_ZH + '毛拉维·阿夫扎勒于巴什加勒河谷上游所建之伊斯兰革命国在沙特阿拉伯与巴基斯坦设有领事馆，后并入塔利班酋长国，然英文维基小条目（据范德施里克2006年）无建立与终止年份，'
    '亦无第二位领导人，区间与I3均无从定年：不合I4。', REC)
# G06 West Asia
rec('X0649', 'i1', 'P01837',
    TAG_EN + 'Shamash-resha-usur and his son Ninurta-kudurri-usur governed Suhu and Mari in the 8th century BCE by their own succession, fought the '
    'Arameans and left their own inscriptions, but they styled themselves governors and dated by the king of Babylon, whose subjects they '
    'professed to be (enwiki "Suhum"; Cavigneaux and Ismail not read): i1 with Babylonia (P01837), as a governorship of the realm.',
    TAG_ZH + '沙马什—雷沙—乌苏尔及其子尼努尔塔—库杜里—乌苏尔于公元前8世纪依自身继承治理苏胡与马里，与阿拉米人交战，并自留铭文，'
    '然自称总督，以巴比伦王纪年，自认其臣属（英文维基“苏胡姆”；卡维尼奥与伊斯梅尔未读）：i1，属巴比伦尼亚（P01837），作为该国之一总督辖区。', REC)
rec('X0713', 'i4', 'P00471',
    TAG_EN + 'Mehmed son of Dilmaç held Bitlis as a Seljuk iqta\' (1085–1104) and his son Togan Arslan (1104–c. 1134) acted on his own (Ager '
    'Sanguinis, 1119); his successors fought Georgia and the Danishmendids but are not dated, and the beylik lived on under the Ayyubids, '
    'Khwarazmians, Ilkhans and Timur until the Aq Qoyunlu (c. 1410; enwiki after Mallett, EI3). One independent ruler is dated: I4 not met.',
    TAG_ZH + '迪勒马奇之子穆罕默德以塞尔柱伊克塔据比特利斯（1085—1104年），其子托甘·阿尔斯兰（1104—约1134年）自主行事（血地之战，1119年）；'
    '其后继者与格鲁吉亚及达尼什曼德交战，然无年代，该贝伊国于阿尤布、花剌子模、伊儿汗与帖木儿之下延续，至白羊王朝（约1410年；英文维基据马利特，《伊斯兰百科全书》第三版）。'
    '仅一位独立统治者有年代：不合I4。', REC)
rec('X0721', 'i4', 'P00480',
    TAG_EN + 'The Banu Qaysar of Kish kept a fleet (the attack on Aden, 1135) until Hormuz took the island (1229), but only the malik Jamshid, '
    'Neyn and Malik Sultan (killed 1229) are named, without a dated succession (Iranica "Kish", "Hormuz"; Khalifeh not read): I4 not met.',
    TAG_ZH + '基什之盖萨尔家族拥有舰队（1135年攻亚丁），至霍尔木兹取该岛（1229年），然仅载贾姆希德、奈因与马利克·苏丹（1229年被杀），无定年之继承（《伊朗百科全书》“基什”“霍尔木兹”；哈利菲未读）：不合I4。',
    X2(REC, 'iranica_kish'))
rec('X0722', 'i4', 'P00534',
    TAG_EN + 'S371 D7 a. The Omani ministry\'s list (enwiki) names seven imams 1406–1624 from Muhammad al-Fallah to Abdullah bin Muhammad, and '
    '"Imamate of Oman" counts a fifth imamate 1406–1556; but the list is the one source read, the imams\' hold on Nizwa and the interior beside '
    'the Nabhani kings is not described, and whether the Jabrids appointed imams (V1) is unread (Wilkinson, Ibn Ruzayq): I4 not met for a '
    'polity of its own. (b: added 1406–1624.)',
    TAG_ZH + 'S371 D7 a。阿曼部委之名单（英文维基）列1406—1624年七位伊玛目，自穆罕默德·法拉赫至阿卜杜拉·本·穆罕默德，“阿曼伊玛目国”条目计为1406—1556年之第五伊玛目国；'
    '然此名单为所读之唯一来源，伊玛目于纳卜哈尼诸王之旁对尼兹瓦与内陆之控制未见描述，贾卜尔家族是否委任伊玛目（V1）亦未读（威尔金森、伊本·鲁宰格）：作为独立政权不合I4。（b：1406—1624年列入。）',
    X2(REC, 'arwiki'))
rec('X0726', 'i4', 'P00493',
    TAG_EN + 'Tanrıbermiş held Philadelphia and Ephesus until John Doukas recovered them (1097–1098); one ruler, his start (1074) unsourced in the '
    'enwiki stub, and his tie to Çaka and the sultan of Nicaea unclear (Alexiad XI.5 not read): I4 not met (two successive rulers are needed).',
    TAG_ZH + '坦勒贝尔米什据费拉德尔菲亚与以弗所，至约翰·杜卡斯收复之（1097—1098年）；仅一位统治者，其起始（1074年）于英文维基小条目中无出处，与查卡及尼西亚苏丹之关系不明（《阿莱克修斯传》XI.5未读）：不合I4（须两位相继统治者）。', REC)
rec('X0727', 'i5_v3', 'P00493',
    TAG_EN + 'The Turkmen lords Muhammad Beg (1261–1262) and Ali Beg (to 1278) held Ladik as frontier lords of the Seljuk sultanate under the '
    'Mongols, and the Sahib Ata and Germiyan houses occupied it (1277); no war or treaty of their own is read, and Inanj\'s beylik (P01953) '
    'begins only in 1305–1314: i5_v3 with the Sultanate of Rum.',
    TAG_ZH + '土库曼领主穆罕默德伯克（1261—1262年）与阿里伯克（至1278年）以蒙古治下塞尔柱苏丹国之边地领主身份据拉迪克，萨希卜·阿塔与格尔米扬两家占之（1277年）；'
    '未见其自行战和，伊南奇之贝伊国（P01953）迟至1305—1314年始：i5_v3，属罗姆苏丹国。', X2(REC, 'bosworth_nid_inanj'))
rec('X0728', 'i4', 'P00621',
    TAG_EN + 'Taceddin Altunbaş, a grandson of Kaykaus II, ruled Ladik, Kavak and Samsun on his own after 1318, but his death is dated only to '
    'the 1340s–1350s and his successors Keykubad and Ali are undated (Ali subject to the emirs of Amasya); Cüneyd held Samsun as an Ottoman '
    'vassal and after Ankara (1398–c. 1419) (enwiki, ruwiki; TDV not read): I4 not met for a dated succession.',
    TAG_ZH + '凯考斯二世之孙塔杰丁·阿尔顿巴什1318年后自据拉迪克、卡瓦克与萨姆松，然其卒年仅能定于1340—1350年代，其后继者凯库巴德与阿里皆无年代（阿里臣属阿马西亚之埃米尔）；'
    '居内伊德以奥斯曼附庸身份并于安卡拉之战后据萨姆松（1398—约1419年）（英文维基、俄文维基；土耳其宗教基金会百科未读）：有年代之继承不合I4。', X2(REC, 'ruwiki'))
rec('X0729', 'i4', 'P00614',
    TAG_EN + 'Bafra had a local house of emirs (Murad Bey in al-Umari, the tomb of Emirza Bey of 1381) under the Candarids after 1322, submitting '
    'to Bayezid I (1393) and passing to the Ottomans about 1419/20, but no ruler list or dates can be read (ruwiki; enwiki gives 1460): I4 not met.',
    TAG_ZH + '巴夫拉有本地埃米尔家族（乌马里所载之穆拉德贝伊，1381年之埃米尔扎贝伊墓），1322年后属詹达尔，1393年臣服巴耶济德一世，约1419/20年归奥斯曼，然无可读之统治者世系或年代（俄文维基；英文维基作1460年）：不合I4。',
    X2(REC, 'ruwiki'))
rec('X0730', 'i4', 'P01958',
    TAG_EN + 'Ustandars ruling Ruyan are known from 10th-century coins (al-Ostandariya), but they are not in the pedigree of the later Baduspanids '
    '(P01958) and no dated succession was read; the line back to Baduspan is "entirely fictitious" in its earlier part (Madelung, Iranica; Stern '
    '1967 not read): I4 not met.',
    TAG_ZH + '统治鲁扬之乌斯坦达尔见于10世纪钱币（奥斯坦达里耶），然不在后期巴杜斯潘家族（P01958）之谱系中，亦无可读之定年继承；溯至巴杜斯潘之世系前段“全属虚构”（马德隆，《伊朗百科全书》；斯特恩1967年未读）：不合I4。',
    X2(REC, 'iranica_baduspanids;bosworth_nid_baduspanid'))
rec('X0731', 'i4', 'P01959',
    TAG_EN + 'The Ja\'un-i Qurban under Arghun Shah (d. 1345/46) held Nishapur and Tus as Togha Temür\'s strongest supporters (P01959), Muhammad Beg '
    'allied with the Sarbadars, and the tribe submitted to Timur (c. 1381); no ruler after Arghun Shah is dated in the sources read (Iranica '
    '"Jāʾūn-e Qorbān" not read): I4 not met.',
    TAG_ZH + '阿尔浑沙（卒于1345/46年）治下之贾温—古尔班部据内沙布尔与图斯，为脱合帖木儿（P01959）最强之支持者，穆罕默德伯克与萨尔巴达尔结盟，该部约1381年臣服帖木儿；'
    '所读资料中阿尔浑沙之后无有年代之统治者（《伊朗百科全书》该条未读）：不合I4。', REC)
rec('X0732', 'i5_v1', OTT,
    TAG_EN + 'S371 D6 a. From 1625 the Muslim Jaqeli held the Childir eyalet as hereditary pashas "with some exceptions" (enwiki), and the dated '
    'tenures show the Porte replacing and restoring them (Ishak Pasha 1701–1722, 1725–1732, 1744–1748, with other pashas between): mark (2) of '
    'the v1.68 suzerainty test (the suzerain deposed or rotated holders) fails, and their wars against Imereti were the Porte\'s charge: i5_v1 '
    'with the Ottoman Empire.',
    TAG_ZH + 'S371 D6 a。自1625年起，改信伊斯兰之贾克利家族“除若干例外”世袭为奇尔德尔行省帕夏（英文维基），而有年代之任期显示奥斯曼朝廷屡次更换又复任之'
    '（伊斯哈克帕夏1701—1722、1725—1732、1744—1748年，其间另有他人）：不合v1.68宗主权检验之第二项（宗主罢黜或轮换持有者），其对伊梅列季之战亦为朝廷所委：i5_v1，属奥斯曼帝国。', REC)
rec('X0733', 'i4', 'P01969',
    TAG_EN + 'The Gelovani princes of Svaneti (from the 1460s) are known only by name, and the Dadeshkeliani who held Upper Svaneti from the 1720s '
    'to the Russian annexation (1858) have no dated ruler before Constantine (1826–1857) (enwiki; Toumanoff 1990 not read): I4 not met for two '
    'successive dated rulers in any independent period.',
    TAG_ZH + '斯瓦涅季之格洛瓦尼诸公（1460年代起）仅知其名，1720年代至俄国吞并（1858年）据上斯瓦涅季之达德什克利阿尼家族于康斯坦丁（1826—1857年）前无有年代之统治者（英文维基；图马诺夫1990年未读）：任何独立时期均无两位相继且有年代之统治者，不合I4。', REC)
rec('X0734', 'i5_v1', SAF,
    TAG_EN + 'S371 D6 a. The Ardalan walis held the Safavid province of Kurdistan only most of the time: the shahs appointed outsiders in 1540, 1568, '
    '1576, 1682–1688 and 1702–1711 (after Floor 2008), and Karim Khan and the Qajars confirmed or set aside the heirs until 1867–68 (Iranica '
    '"Banī Ardalān"); enwiki\'s "completely independent until 1617" has no dated ruler behind it (the house before 1508 is undated). Mark (1) of '
    'the v1.68 test fails: i5_v1 with the Safavid state (then the Zands and the Qajars).',
    TAG_ZH + 'S371 D6 a。阿尔达兰家族之瓦里仅于多数时期掌萨法维之库尔德斯坦省：沙阿于1540、1568、1576、1682—1688与1702—1711年委任外人（据弗洛尔2008年），'
    '卡里姆汗与恺加王朝亦或确认或搁置其继承人，至1867—68年（《伊朗百科全书》“阿尔达兰家族”）；英文维基所谓“1617年前完全独立”无有年代之统治者为据（1508年前之家族无年代）。'
    '不合v1.68检验之第一项：i5_v1，属萨法维国家（后属赞德与恺加）。', X2(REC, 'iranica_bani_ardalan;snuac_ardalan_sharafnama'))
rec('X0735', 'i4', 'P00883',
    TAG_EN + 'The Bayat khans of Nishapur (Ahmad Khan 1747–c. 1750, Abbas Qoli Khan, Ali Qoli Khan, Jafar Qoli Khan) withstood Ahmad Shah Durrani '
    '(1751) and submitted to him (1755), Abbas Qoli marrying into his house, until the Qajar conquest (1800); after Ahmad Khan no reign is dated '
    'in the sources read (enwiki "Qara Bayat Amirdom"; Iranica "Bayat" not read): I4 not met (A.2); after 1755 a Durrani dependant (P00883).',
    TAG_ZH + '内沙布尔之巴亚特诸汗（艾哈迈德汗1747—约1750年、阿巴斯·古里汗、阿里·古里汗、贾法尔·古里汗）抵御艾哈迈德沙·杜兰尼（1751年）后臣服之（1755年），阿巴斯·古里与其家族联姻，'
    '至恺加征服（1800年）；所读资料中艾哈迈德汗之后无有年代之在位（英文维基“卡拉巴亚特埃米尔国”；《伊朗百科全书》“巴亚特”未读）：不合I4（A.2）；1755年后为杜兰尼（P00883）之附属。', REC)
rec('X0737', 'i5_v3', 'P01976',
    TAG_EN + 'Hasan Khan Shahseven of Javad accepted the suzerainty of Quba (1768), keeping the khan\'s power at home, and Quba took Salyan (1755); '
    'Tsutsiev\'s maps put Javad in Shirvan by 1791–1801 (enwiki "Javad Khanate"). No war or treaty of their own is read after the 1760s and no '
    'dated list of khans or sultans: i5_v3 with the Quba Khanate.',
    TAG_ZH + '贾瓦德之哈桑汗·沙赫塞文接受古巴之宗主权（1768年），本地仍由汗掌权；古巴取萨利扬（1755年）；楚采夫之地图将1791—1801年之贾瓦德置于希尔万（英文维基“贾瓦德汗国”）。'
    '1760年代后未见其自行战和，亦无汗或苏丹之定年世系：i5_v3，属古巴汗国。', REC)
rec('X0738', 'i5_v3', 'P00890',
    TAG_EN + 'The Turkic sultanates of Kazakh, Shamshadil and Borchaly lay in the Georgian kings\' sphere after 1747, served in Erekle II\'s wars and '
    'passed to Russia with Kartli-Kakheti (1801); no war or treaty of their own and no dated list of their sultans is read (no enwiki article on '
    'any of them): i5_v3 with Kartli-Kakheti.',
    TAG_ZH + '哈萨克、沙姆沙迪勒与博尔恰雷诸突厥苏丹国1747年后处于格鲁吉亚诸王之势力范围，随埃雷克莱二世作战，1801年随卡特利—卡赫季归俄国；'
    '未见其自行战和，亦无苏丹之定年世系（三者均无英文维基条目）：i5_v3，属卡特利—卡赫季。', REC)
rec('X0739', 'i4', OTT,
    TAG_EN + 'The Şenbo emirs of Hakkari are dated only for Izz al-Din Shir (by 1384–1423) and Izz al-Din Shir II (killed 1491); in the 16th–18th '
    'centuries the emirate broke into rival fiefs and "thirteen emirs were crowned within a century" (enwiki "Hakkâri dynasty"), and no dated '
    'list was read (the Yüzüncü Yıl study and the Van registers not read): I4 not met.',
    TAG_ZH + '哈卡里之申博家族埃米尔仅伊兹丁·希尔（至迟1384—1423年）与伊兹丁·希尔二世（1491年被杀）有年代；16—18世纪该埃米尔国分裂为相争之封地，'
    '“一个世纪内加冕了十三位埃米尔”（英文维基“哈卡里王朝”），未读到定年世系（凡城大学之研究与凡省簿册未读）：不合I4。', X2(REC, 'zcks_aykac_kurdish_status'))
rec('X0740', 'i4', OTT,
    TAG_EN + 'The Azizan mirs of Jazira (Cizre) held the city from 1336/37 and are dated to 1469, then only Bedirkhan Beg (1821–1847); from 1514 '
    'Bohtan was an Ottoman hükümet sanjak. No dated list covers 1469–1821 (TDV "Cizre" and the ruus registers not read): I4 not met for a '
    'dated succession in any period of its own.',
    TAG_ZH + '吉兹雷之阿齐赞家族米尔自1336/37年据该城，年代可考至1469年，其后仅贝迪尔汗伯克（1821—1847年）；1514年起博赫坦为奥斯曼之自治桑贾克。'
    '1469—1821年无定年世系（土耳其宗教基金会百科“吉兹雷”及任命簿册未读）：任何自主时期均无有年代之继承，不合I4。', X2(REC, 'zcks_aykac_kurdish_status'))
rec('X0743', 'i5_v1', OTT,
    TAG_EN + 'S371 D6 a. The Al Sa\'dun shaykhs led the Muntafiq and fought the pashas of Baghdad and Basra, but the pashas installed and removed '
    'shaykhs of the house (investiture by choice among candidates) until Midhat Pasha made the Muntafiq a sanjak (1871): mark (1) of the v1.68 '
    'test fails: i5_v1 with the Ottoman Empire (Mamluk Iraq, P01985, from 1749).',
    TAG_ZH + 'S371 D6 a。萨顿家族之谢赫统领蒙塔菲克，与巴格达及巴士拉帕夏交战，然帕夏于该家族候选人中立废谢赫，至米德哈特帕夏将蒙塔菲克改为桑贾克（1871年）：'
    '不合v1.68检验之第一项：i5_v1，属奥斯曼帝国（1749年起为马穆鲁克伊拉克，P01985）。', REC)
rec('X0746', 'i5_v3', OTT,
    TAG_EN + 'After the Kingdom of Khaza\'il (P00818, 1604–1641) the Khaza\'il shaykhs rose again (Qurna 1653, 1657; Salman\'s war of 1700–1702, '
    'crushed at Diyab in December 1701) but otherwise held the Middle Euphrates marshes as tribal chiefs and tax farmers of the pashas of '
    'Baghdad; the legacy rows (Salman 1700–1721, Sharmahi 1850–1921) are not a continuous list: i5_v3 with the Ottoman Empire.',
    TAG_ZH + '哈扎伊勒王国（P00818，1604—1641年）之后，哈扎伊勒诸谢赫复起（1653、1657年之古尔纳；萨勒曼1700—1702年之战，1701年12月败于迪亚卜），'
    '此外则作为巴格达帕夏之部落首领与包税人据幼发拉底河中游沼泽；遗留之记录（萨勒曼1700—1721年、沙尔马希1850—1921年）并非连续世系：i5_v3，属奥斯曼帝国。', X2(REC, 'longrigg_1925'))
rec('X0747', 'i5_v1', 'P00924',
    TAG_EN + 'S371 D6 a. After the Ottoman-Egyptian army destroyed Diriyah (1818), members of the Al Uray\'ir were reinstated in al-Hasa and al-Qatif '
    'under Ibrahim Pasha\'s garrisons, until the Mutayr, the Ajman and the Saudis defeated them (1823, 1830): chiefs put back by the conqueror '
    'fail V1, so this is no restoration of the Bani Khalid Emirate (P00846): i5_v1 with Muhammad Ali\'s Egypt (P00924).',
    TAG_ZH + 'S371 D6 a。奥斯曼—埃及军摧毁德拉伊耶（1818年）后，乌赖伊尔家族成员于易卜拉欣帕夏驻军下复位于哈萨与卡提夫，至穆泰尔、阿吉曼与沙特人败之（1823、1830年）：'
    '由征服者复立之首领不合V1，故非巴尼哈立德埃米尔国（P00846）之复国：i5_v1，属穆罕默德·阿里之埃及（P00924）。', REC)
rec('X0748', 'filter', 'P00721',
    TAG_EN + 'The Al Mu\'ammar\'s Uyaynah was the leading town of Najd by the 18th century (enwiki "Uyayna"), but no dated account shows it holding '
    'other towns as dependants for about 25 years (F3 under the S184 R7 reading for the Najd towns), and no dated list of its emirs was read '
    '(Ibn Bishr, al-Juhany not read): filter.',
    TAG_ZH + '穆阿迈尔家族之乌延奈至18世纪为纳季德首要之城（英文维基“乌延奈”），然无有年代之记述显示其以他城为附属约25年（依S184 R7对纳季德诸城之读法，F3），亦无可读之埃米尔定年世系（伊本·比什尔、朱哈尼未读）：未达筛选。', REC)
rec('X0752', 'i4', 'P00686',
    TAG_EN + 'The Afrar sultans ruled the Mahra coast and Socotra from the 16th century until the British protection treaty (1886), but enwiki\'s '
    'list of sultans begins with Ali bin Abdullah (19th century – 1907), and no earlier sultan is dated in the sources read (the Aden treaties '
    'and Serjeant not read): I4 not met before 1886.',
    TAG_ZH + '阿弗拉尔家族之苏丹自16世纪统治马赫拉海岸与索科特拉，至英国保护条约（1886年），然英文维基之苏丹列表始于阿里·本·阿卜杜拉（19世纪—1907年），所读资料中更早之苏丹皆无年代（亚丁诸条约与瑟金特未读）：1886年前不合I4。', REC)
rec('X0753', 'i4', SAF,
    TAG_EN + 'The Ka\'b shaykhs of Dawraq had a strong navy and fought the Ottomans, the Zands and the Company in the 18th century under Persian and '
    'Ottoman suzerainty, and the emirate of Mohammerah emerged in 1812 (enwiki "Banu Ka\'b"), but no dated list of the shaykhs and no account '
    'of their appointment (V1) was read (Iranica "Kaʿb, Banu", Perry not read): I4 not met.',
    TAG_ZH + '道拉格之卡阿卜部谢赫拥有强大海军，18世纪于波斯与奥斯曼宗主权下与奥斯曼、赞德及东印度公司交战，1812年出现穆哈迈拉埃米尔国（英文维基“卡阿卜部”），'
    '然未读到谢赫之定年世系及其任命情形（V1）（《伊朗百科全书》“卡阿卜部”、佩里未读）：不合I4。', REC)
rec('X0754', 'i4', 'P00813',
    TAG_EN + 'The Al Khayrat sharifs of Abu Arish broke from the Qasimid imams (Hamud Abu Mismar, 1801–1818, held the coast to Mocha), and the '
    'Makrami da\'is held Najran and raided Yemen and Najd; neither house has a dated list in the sources read (enwiki "Abu \'Arish" has none), '
    'and the Saudi, Ottoman and Egyptian investitures are unread: I4 not met.',
    TAG_ZH + '阿布阿里什之海拉特家族谢里夫脱离卡西姆伊玛目（哈穆德·阿布·米斯马尔，1801—1818年，据海岸至穆哈），马克拉米派之达伊据纳季兰并劫掠也门与纳季德；'
    '所读资料中两家均无定年世系（英文维基“阿布阿里什”无之），沙特、奥斯曼与埃及之册封亦未读：不合I4。', REC)
rec('X0755', 'i4', 'P01990',
    TAG_EN + 'A branch of the Qawasim held Bandar Lengeh under Persian suzerainty from the later 18th century until Persia took the port (1887), but '
    'enwiki ("Bandar Lengeh") gives no dated list of its shaykhs or account of their appointment by the governors of Fars (V1) (Lorimer and Floor '
    'not read for it): I4 not met.',
    TAG_ZH + '卡西米家族一支自18世纪后期于波斯宗主权下据林格港，至波斯收回该港（1887年），然英文维基（“林格港”）无其谢赫之定年世系，亦无法尔斯总督任命之记述（V1）（洛里默与弗洛尔未就此读）：不合I4。', REC)
rec('X0757', 'i4', 'P01987',
    TAG_EN + 'The arwiki list gives a second Kathiri state of the Al Umar bin Ja\'far and the Al Isa bin Badr (1803–1858), ending when the Qu\'aiti '
    'killed Sultan Mansur bin Umar at Shibam; its towns, dependants and relation to the Yafa\'i chiefs are not described in the sources read '
    '(Freitag, Boxberger not read), and enwiki ("Kathiri") does not separate it: I4 not met.',
    TAG_ZH + '阿拉伯文维基之名单载奥马尔·本·贾法尔家族与伊萨·本·巴德尔家族之第二卡西里国（1803—1858年），至古阿伊提于希巴姆杀苏丹曼苏尔·本·奥马尔止；'
    '所读资料未述其城镇、附属及与亚法伊首领之关系（弗赖塔格、博克斯伯格未读），英文维基（“卡西里”）亦未将其分出：不合I4。', X2(REC, 'arwiki'))
rec('X0760', 'i3', 'P01100',
    TAG_EN + 'S371 D3 a. Shaykh Mahmud Barzanji, reappointed governor of Sulaymaniyah by the British (September 1922), proclaimed himself king '
    '(November 1922; enwiki gives October 1921 for a first declaration) with a cabinet and army; the British drove him from the town in 1923 and '
    'he returned after they withdrew, until the Assyrian Levies took it (July 1924). Neither hold reached about a year without a break, and his '
    'forces held the hills as guerrilla zones in between (the v1.57 note): i3. (b: added 1922–1924.)',
    TAG_ZH + 'S371 D3 a。马哈茂德·巴尔赞吉谢赫为英国重新任命为苏莱曼尼亚总督（1922年9月），自立为王（1922年11月；英文维基谓1921年10月有首次宣告），设内阁与军队；'
    '1923年英国将其逐出该城，英军撤离后其复返，至亚述军团取之（1924年7月）。两次据有均未不间断达约一年，其间其部众仅于山区游击（v1.57说明）：i3。（b：1922—1924年列入。）', X2(REC, KDX))
# Kingdom of Iha (S147, carried with G02)
d.add_exclusion(name_en='Kingdom of Iha', name_zh='伊哈王国', start=1600, end=1651, region_id=SEA, outcome='i4', related_polity_id='P00747',
                start_precision='circa', end_precision='exact', source=REC,
                reason_en=TAG_EN + 'S147 (G03 screening), carried to the close with the G02 records. The Islamic kingdom of Iha on the northern '
                'peninsula of Saparua, one of the two kingdoms of the island beside Honimoa, fought the VOC in the Iha War (1632–1651) and lost '
                'land and people. The enwiki stub names no ruler and gives no date before the war, and no second source was read: I4 not met '
                '(related to Ternate, P00747, whose sphere reached the Lease islands).',
                reason_zh=TAG_ZH + 'S147（G03筛选）转入，随G02记录交至收尾。萨帕鲁阿岛北半岛之伊斯兰伊哈王国，与霍尼莫阿并为该岛二国，于伊哈战争（1632—1651年）中与荷兰东印度公司交战，'
                '失去土地与人民。英文维基小条目未列任何统治者，战前亦无年代，未读到第二来源：不合I4（与特尔纳特相关，P00747，其势力及于利阿塞群岛）。')

# retired exclusion IDs: Chinese reasons and replacements
for x in d.t['retired_ids']:
    if x['id'] == 'X0526':
        x['replaced_by'] = JANJ; x['reason_zh'] = f'C5（S371）D1 a：简吉拉1707年起合I1与I5，增列（{JANJ}）'
    if x['id'] == 'X0744':
        x['replaced_by'] = BASRA; x['reason_zh'] = f'C5（S371）D2 a：阿夫拉西亚卜家族合v1.68检验，增列（{BASRA}）'
d._touch('retired_ids')

d.save()
print('S371 done', JANJ, BASRA)
