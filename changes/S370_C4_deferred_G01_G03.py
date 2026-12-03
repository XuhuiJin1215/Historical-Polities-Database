"""S370 — Stage 3 close session C4: the deferred records of G01–G03 (V40) decided, with Chiang Hung (S146) and X0033.

Scope: the 30 `defer` records of East Asia (8), Southeast Asia (21) and Melanesia (1), Chiang Hung (S128 C064, carried in S146)
and the G01 filter record X0033 without a related polity. Every record ends with an outcome; nothing stays deferred (W12 at the
close: where the sources read cannot establish a polity, the record says so under I4 or I5).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-02-S370-C4.md):
  D1  Giri Kedaton (X0342): 'a' added c. 1487–1636, two phases, six rulers | 'b' kept i1 with Demak and Mataram.
  D2  Sultanate of Buton (X0362): 'a' added c. 1491–1667 (the 1613 alliance is a defence arrangement, not I2 T1; the VOC contract of
      June 1667 under the Bungaya settlement ends it, R7) | 'b' ends 1613 (the first VOC contract, read as R7).
  D3  Sultanate of Bulungan (from X0370): 'a' added 1789–1834 (free of Berau after Sulu's raid; Sulu tribute; the Dutch treaty of 1834
      ends it, R7) | 'b' kept in the record with Berau, Paser and Sambaliung.
  D4  The east Sumatran states, Deli 1814–1854 (X0364) and Serdang, Langkat, Asahan (X0365): 'a' i5_v3 with Siak, then Aceh (Siak's
      protection and certificate, Aceh's return in 1854; no ruler list for Langkat) | 'b' Deli, Serdang and Asahan added c. 1814–1854.
  D5  Upper Jambi under Sultan Taha (X0367): 'a' i3 (a resistance zone of the deposed sultan; no bounded territory or own
      administration shown under the v1.57 note) | 'b' a second span of Jambi (P00819) 1858–1901.
  D6  Chiang Hung: 'a' two records: 1180–1292 i4 (the Tai Lü chronicle only) and 1292–1950 i5_v1 (Yuan, Ming and Qing native
      office; Burmese installation from 1558) | 'b' added c. 1180–1292 (tier B).
  D7  Fijian matanitu (X0419): 'a' i4 (Macuata, Bua and Nadroga rest on WorldStatesmen alone; the Tui Nayau's Lau was a nominal
      overlordship before Maʻafu) | 'b' Lau under the Tui Nayau tested again with Lakeba's chiefs in a later session.
  D8  The other 23 records: outcomes as listed in the report (§2); X0033 accepted as a filter without an overlord.
Run from the repo root:  python changes/S370_C4_deferred_G01_G03.py   then  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
from nominal_labels import check as nl_check

d = Data('.', session='S370')
DATE = '2026-12-02'
W = 'enwiki'
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
TAG_EN, TAG_ZH = 'C4 (S370): ', 'C4（S370）：'

S = dict(
    RECW=('enwiki_deferred_g01_g03_c4', 'English Wikipedia, "Chiang Hung", "Sultanate of Deli", "Sultanate of Serdang", "Sultanate of Langkat", '
          '"Asahan Sultanate", "Confederate States of Lanao", "Tanjungpura Kingdom", "Mempawah Kingdom", "Blambangan Kingdom", "Tuban", '
          '"Pasuruan", "Payangan", "Kingdom of Siau", "Kingdom of Bolaang Mongondow", "Soppeng Regency", "Balanipa", "Ongud", "Oirats", '
          '"Lau Islands", "Tui Nayau", "Bua Province", "Macuata Province", "John Anderson (diplomatic writer)" (built-in browser, through the '
          'API, S370)', 'https://en.wikipedia.org/wiki/Chiang_Hung', ''),
    GIW=('giri_wiki_c4', 'English Wikipedia, "Giri Kedaton", and Indonesian Wikipedia, "Giri Kedaton" (list of rulers after Mukarrom 2014; '
         'built-in browser, through the API, S370)', 'https://en.wikipedia.org/wiki/Giri_Kedaton',
         'enwiki: "founded by Sunan Giri, a member of Walisongo, in 1481"; "a golden age under the leadership of Sunan Prapen in 1548–1605"; '
         '"In 1630 Giri Kedaton under the leadership of Sunan Kawis Guwa rejected Mataram\'s rule"; "Mataram finally won the war over the '
         'conquest of Giri around 1636". idwiki: Sunan Giri I 1487–1506, Sunan Dalem 1506–1546, Sunan Seda ing Margi 1546–1548, Sunan '
         'Prapen 1548–1605, Panembahan Kawis Guwa 1605–1616, Panembahan Ageng Giri 1616–1636, then Mas Witana 1638–1660 and Pangeran Puspa '
         'Ita 1660–1680.'),
    GIX=('giri_degraaf_c4', 'H. J. de Graaf and Th. G. Th. Pigeaud, De eerste moslimse vorstendommen op Java (1974) and the summary by '
         'M. C. Ricklefs (Chinese Muslims in Java / Islamic states in Java 1500–1700, 1976); read through search extracts (Scribd summary; '
         'UBC thesis; jatimtimes, 26 May 2024), S370', 'https://library.oapen.org/bitstream/20.500.12657/32199/1/613411.pdf',
         '"reached the pinnacle of his fame in 1581, when a great number of Javanese princes were convened in Giri at his suggestion to '
         'acknowledge the king of Pajang as Sultan. Sunan Prapèn died at a very advanced age in 1605"; "Dutch contemporaries during the first '
         'quarter of the seventeenth century referred to the Sunans of Giri as the Moorish Popes"; the fall of the Kedatuan of Giri "dimulai '
         'pada tahun 1636" under Sultan Agung.'),
    BTW=('buton_wiki_c4', 'English Wikipedia, "Sultanate of Buton", and Indonesian Wikipedia, "Kesultanan Buton" (list of rajas and '
         'sultans; built-in browser, through the API, S370)', 'https://en.wikipedia.org/wiki/Sultanate_of_Buton',
         'enwiki: "a constitutional monarchy with its own written constitution"; Murtabat Tujuh "formalized by Sultan La Elangi". idwiki: '
         '"1491-1537: Sultan Murhum; 1545-1552: La Tumparasi; 1566-1570: La Sangaji; 1578-1615: La Elangi; 1617-1619: La Balawo; 1632-1645: '
         'La Buke; 1645-1646: La Saparagau; 1647-1654: La Cila; 1654-1664: La Awu; 1664-1669: La Simbata".'),
    BTX=('buton_voc_c4', 'Buton and the VOC: S. Zuhdi, Sejarah Buton yang terabaikan (2010), as cited in Jurnal Pendidikan Sejarah 15 (2), '
         '2026, and in a Leiden thesis on Buton\'s VOC letters; Encyclopedia.com, "Butonese"; DBNL, Onze Zendingsvelden (on the contract of '
         '5 January 1613); a Leiden thesis on the 1667 treaties (Corpus Diplomaticum 2); read through search extracts, S370',
         'https://doi.org/10.21009/JPS.152.10',
         '"Sultan Buton ke-4 Dayanu Ikhsanuddin atau La Elangi (1578 – 1615) mengikrarkan persekutuan abadi dengan VOC pada 5 Januari 1613. '
         'Inti perjanjian itu adalah bahawa VOC akan membantu Buton apabila diserang"; "In 1613 Buton entered into the first contract with '
         'the VOC ... With this contract Buton sought support for its independence from Makassar and Ternate"; "wij zouden het land '
         'beschermen tegen andere natiën (Portugeezen en Spanjaarden vooral)"; "the June 25 [1667] treaty with Buton".'),
    BLW=('bulungan_wiki_c4', 'English Wikipedia, "Sultanate of Bulungan" (history and table of sultans; built-in browser, through the API, '
         'S370)', 'https://en.wikipedia.org/wiki/Sultanate_of_Bulungan',
         '"After the civil war in Berau, Sulu sacked both Berau and Tarakan in 1789. Bulungan declared independence from Berau"; "placing '
         'Bulungan loosely under the sphere of influence of Sulu"; Aji Muhammad (1817–1861): "Bulungan signed a treaty with the Dutch '
         'recognizing the Netherlands as its sovereign in the same year [1834]"; Aji Ali, Sultan Alimuddin, 1777–1817.'),
    BLX=('bulungan_unhas_c4', 'Jurnal Ilmu Budaya (Universitas Hasanuddin), article on the Sulu claim and the Tidung and Bulungan lands, '
         'read through a search extract, S370', 'https://journal.unhas.ac.id/index.php/jib/article/view/2391',
         '"Cakupan klaim Belanda kemudian diperluas dengan ditandatanganinya Perjanjian Sobat antara Sultan Bulungan dengan Pemerintah '
         'Kolonial Belanda pada tahun 1834".'),
    ESX=('east_sumatra_c4', 'East Sumatra, 1814–1863: John Anderson, Mission to the East Coast of Sumatra in 1823 (1826), as summarised in '
         'enwiki "John Anderson (diplomatic writer)"; royalark.net, "Langkat" and "Asahan" (J. D. McMeekin); "Letter from Sumatra 1863" '
         '(Pinang Gazette, via storiesfromdeli.com); read through search extracts, S370', 'https://royalark.net/Indonesia/langkat.htm',
         'Anderson "acted as agent to the governor of Pulo Penang for procuring engagements from native potentates in Sumatra, the sultans of '
         'Delly and Siack, and the Rajah of Langkat" (1823); Langkat: "accepted the protection of the Sultans of Siak ... However, the '
         'Acehnese returned during the 1850\'s"; 1863: the Dutch persuaded "the Rajah of Deli to remove from his seal the words acknowledging '
         'his independence from the King of Aceh".'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(x for x in a if x).split(';')))
CLIO = 'cliopatria'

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

def split_alt(en, zh):
    """'Name (Alt)' -> name and alt_name fields (V20: no brackets in names)."""
    if '(' in en:
        a, b = en.split(' (', 1); za, zb = zh.split('（', 1)
        return a, za, {'alt_name_en': b.rstrip(')'), 'alt_name_zh': zb.rstrip('）')}
    return en, zh, {}

SEA = 'reg.southeast_asia'
MAT, DEM, SUL, TER, GOW, SIAK, ACEH = 'P00810', 'P00741', 'P00728', 'P00747', 'P01629', 'P00873', 'P00755'
NL_ADM = 'P00812;P00905;P00950'

# ------------------------------------------------------------------ vocabulary
d.add_term('titles', source=GIW, id='title.sunan', en='Sunan', zh='苏南', gender='m',
           note_en='Javanese title of the Wali Sanga and of the priest-kings of Giri', note_zh='爪哇九贤及吉利祭司王之称号')
d.add_term('places', source=GIW, id='place.giri', en='Giri', zh='吉利', modern_en='Gresik', modern_zh='锦石', country='IDN',
           note_en='The kedaton of the sunans on the hill of Giri above Gresik', note_zh='锦石上方吉利山之苏南宫城')
d.request_wikidata('places', 'place.giri', '~Gresik Regency')
d.add_term('places', source=BTW, id='place.wolio', en='Wolio', zh='沃利奥', modern_en='Baubau', modern_zh='包包', country='IDN',
           note_en='The kraton of the rajas and sultans of Buton (the Buton Palace Fortress)', note_zh='布顿诸王与苏丹之王城（布顿宫堡）')
d.request_wikidata('places', 'place.wolio', 'Buton Palace Fortress')
d.add_term('places', source=BLW, id='place.tanjung_palas', en='Tanjung Palas', zh='丹戎巴拉斯', modern_en='Tanjung Palas',
           modern_zh='丹戎巴拉斯', country='IDN', note_en='Seat of the sultans of Bulungan from Alimuddin', note_zh='自阿利慕丁起布隆安苏丹之驻地')
d.request_wikidata('places', 'place.tanjung_palas', '~Bulungan Regency')
d.add_term('ethnic_groups', source=BTW, id='eth.butonese', en='Butonese', zh='布顿人', parent='eth.austronesian', level='people')
d.request_wikidata('ethnic_groups', 'eth.butonese', 'Butonese people')
d.add_term('ethnic_groups', source=BLW, id='eth.tidung', en='Tidung', zh='提东人', parent='eth.austronesian', level='people')
d.request_wikidata('ethnic_groups', 'eth.tidung', 'Tidung people')
d.add_term('languages', source=BTW, id='lang.wolio', en='Wolio', zh='沃利奥语', parent='lang.austronesian', level='language',
           iso639_3='wlo', glottocode='woli1241', note_en='The court language of Buton', note_zh='布顿之宫廷语言')
d.request_wikidata('languages', 'lang.wolio', 'Wolio language')

# ------------------------------------------------------------------ D1 a: Giri Kedaton added
GI_SRC = X2(W, GIW, GIX)
GI_EN = ('C4 (S370) D1 a; S136 X0342, found in enwiki\'s "List of monarchs of Java" (Truhart). The priest-kings (sunan, later panembahan) '
         'of Giri above Gresik, from Sunan Giri (Raden Paku, Prabu Satmata), who founded the kedaton about 1487, to the conquest by Sultan '
         'Agung of Mataram about 1636. Giri held its own lands and people, raised troops and resisted Mataram from 1630 to 1636; its sunans '
         'were the arbiters of the Javanese princes (the recognition of Pajang\'s sultan at Giri, c. 1581, de Graaf and Pigeaud) and sent '
         'missions to Lombok and Maluku, and Dutch contemporaries called them the "Moorish popes". It passes I1 as a principality ruled by '
         'its own succession, with no overlord choosing its heads before 1636 (Demak and Pajang sought its legitimation, not the reverse). '
         'Traditional (nominal) start: 1487 (Sunan Giri\'s kedaton; the pesantren from 1481 in enwiki). Nominal end: 1680 (the house ruled '
         'Giri under Mataram until Pangeran Giri was executed after the Trunajaya war). Evidence tier B (I4 v1.24): the rulers before 1600 '
         'rest on Javanese babad and later lists; the Dutch records begin after the midpoint. The ruler list follows idwiki (after Mukarrom '
         '2014); enwiki names the leader of 1630 Sunan Kawis Guwa.')
GI_ZH = ('C4（S370）D1 a；S136 X0342，见英文维基“爪哇君主列表”（Truhart）。锦石上方吉利之祭司王（苏南，后称帕能巴汉），自约1487年建宫之苏南·吉利（拉登·帕古，普拉布·萨特马塔）'
         '至约1636年马打兰苏丹阿贡征服止。吉利自有土地与人民，能聚兵，1630—1636年抗拒马打兰；其苏南为爪哇诸王之仲裁者（约1581年于吉利承认巴章苏丹，德格拉夫与皮若），'
         '遣使至龙目与马鲁古，同时代荷兰人称之为“摩尔人之教皇”。作为依自身继承统治之公国合于I1，1636年前无宗主择立其首领（淡目与巴章求其认可，而非相反）。'
         '传统（名义）起始：1487年（苏南·吉利之宫城；英文维基作1481年创经学院）。名义终止：1680年（该家族于马打兰治下统治吉利，至特鲁纳贾亚战争后吉利亲王被处死）。'
         '证据等级B（I4 v1.24）：1600年前之统治者依爪哇编年史与后出世系；荷兰记录始于中点之后。统治者世系依印尼文维基（据Mukarrom 2014）；英文维基称1630年之领袖为苏南·卡威斯·古瓦。')
check_notes(GI_EN, GI_ZH)
GIRI = d.add_polity(
    fields={'name_en': 'Giri Kedaton', 'name_zh': '吉利宫', 'region_id': SEA, 'present_day_codes': 'IDN', 'founder_en': 'Sunan Giri',
            'founder_zh': '苏南·吉利', 'evidence_tier': 'B', 'wikidata': 'Q16178404', 'enwiki': 'Giri Kedaton'},
    spans=[{'start': 1487, 'end': 1636, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': PB, 'source': GI_SRC,
            'note_en': GI_EN, 'note_zh': GI_ZH}],
    phases=[{'start': 1487, 'end': 1548, 'name_en': 'Sunan Giri and his sons', 'name_zh': '苏南·吉利及其诸子',
             'note_en': 'From the founding of the kedaton (c. 1487) under Sunan Giri, through Sunan Dalem and Sunan Seda ing Margi, while Demak '
                        'rose and fell, to Sunan Prapen\'s accession (1548).',
             'note_zh': '自苏南·吉利建宫（约1487年）起，历苏南·达勒姆与苏南·塞达英马尔吉，淡目兴衰之际，至苏南·普拉彭即位（1548年）止。'},
            {'start': 1548, 'end': 1636, 'name_en': 'Sunan Prapen and the panembahans', 'name_zh': '苏南·普拉彭与诸帕能巴汉',
             'note_en': 'From Sunan Prapen\'s accession (1548): the recognition of Pajang\'s sultan at Giri (c. 1581), the mediation between '
                        'Mataram and Surabaya (1588), the panembahans after 1605, and the war with Mataram from 1630 to the conquest (c. 1636).',
             'note_zh': '自苏南·普拉彭即位（1548年）起：于吉利承认巴章苏丹（约1581年），调停马打兰与泗水（1588年），1605年后之诸帕能巴汉，1630年起与马打兰交战至被征服（约1636年）止。'}],
    ratings={}, source=GI_SRC, reason_en='C4 (S370) D1 a: X0342 decided; Giri passes I1')
for attr_, val, role, prim, nen, nzh, cert in [
        ('ethnic_group', 'eth.javanese', 'ruling', T, 'Javanese', '爪哇人', CT),
        ('language', 'lang.javanese', 'official', T, 'Javanese', '爪哇语', CT),
        ('religion', 'rel.sunni_islam', 'official', T, 'Sunni Islam; Giri a centre of learning for the archipelago', '逊尼伊斯兰教；吉利为群岛之学术中心', CT),
        ('capital', 'place.giri', 'seat', T, 'The kedaton on the hill of Giri above Gresik', '锦石上方吉利山之宫城', CT),
        ('government_type', 'gov.theocracy', '', T, 'Priest-kings (sunan, panembahan) succeeding in one house', '同一家族世袭之祭司王（苏南、帕能巴汉）', PB)]:
    d.add_attribute(GIRI, attr_, val, role, source=GI_SRC, start=1487, end=1636, start_precision='circa', end_precision='circa',
                    is_primary=prim, certainty=cert, note_en=nen, note_zh=nzh)
for en, zh, s, e, title, cert, nen, nzh in [
        ('Sunan Giri (Raden Paku)', '苏南·吉利（拉登·帕古）', 1487, 1506, 'title.sunan', PB, 'idwiki: Sunan Giri I, 1487–1506; founder', '印尼文维基：苏南·吉利一世，1487—1506年；创立者'),
        ('Sunan Dalem', '苏南·达勒姆', 1506, 1546, 'title.sunan', PB, 'idwiki: Sunan Giri II, 1506–1546', '印尼文维基：苏南·吉利二世，1506—1546年'),
        ('Sunan Seda ing Margi', '苏南·塞达英马尔吉', 1546, 1548, 'title.sunan', PB, 'idwiki: Sunan Giri III, 1546–1548', '印尼文维基：苏南·吉利三世，1546—1548年'),
        ('Sunan Prapen', '苏南·普拉彭', 1548, 1605, 'title.sunan', CT, 'idwiki: Sunan Giri IV, 1548–1605; de Graaf and Pigeaud: died 1605',
         '印尼文维基：苏南·吉利四世，1548—1605年；德格拉夫与皮若：卒于1605年'),
        ('Panembahan Kawis Guwa', '帕能巴汉·卡威斯·古瓦', 1605, 1616, 'title.panembahan', DP, 'idwiki: 1605–1616; enwiki has Sunan Kawis Guwa lead Giri in 1630',
         '印尼文维基：1605—1616年；英文维基谓1630年由苏南·卡威斯·古瓦领导吉利'),
        ('Panembahan Ageng Giri', '帕能巴汉·阿根·吉利', 1616, 1636, 'title.panembahan', DP, 'idwiki: 1616–1636; the war with Mataram',
         '印尼文维基：1616—1636年；与马打兰之战')]:
    en, zh, alt = split_alt(en, zh)
    d.add_ruler(GIRI, role='monarch', title_id=title, name_en=en, name_zh=zh, **alt, start=s, end=e, source=GI_SRC, start_precision='circa' if s == 1487 else '',
                end_precision='circa' if e == 1636 else '', certainty=cert, note_en=nen, note_zh=nzh, reason='C4 (S370) D1 a: Giri added')
d.add_relation(GIRI, MAT, 'merged_into', start=1636, certainty=PB, source=GI_SRC,
               note_en='Sultan Agung\'s conquest; the house ruled Giri as Mataram\'s vassal to 1680', note_zh='苏丹阿贡之征服；该家族作为马打兰附庸统治吉利至1680年')
for scope, a, p, y, half in ((GIRI + '-01', 1, 0.1, 1520, 'first'), (GIRI + '-02', 1.5, 0.15, 1590, 'second')):
    measures(scope, a, p, y, f'Area: about {a} thousand km² (the Giri lands round Gresik; no Cliopatria layer). Population: about {int(p * 1000)} '
             'thousand (no count survives; order of magnitude; V29: checked).',
             f'面积：约{a}千平方公里（锦石周围之吉利领地；无Cliopatria图层）。人口：约{int(p * 1000)}千（无统计存世；数量级；V29：已核）。', GI_SRC)
GIG = {'econ': G('C', 'The lands and port trade of Gresik; pilgrims and students.', '锦石之土地与港口贸易；朝圣者与学生。'),
       'mil': G('D', 'Few troops of its own; it held out against Mataram for six years.', '自有兵力甚少；抗马打兰六年。'),
       'cult': G('B', 'The leading Islamic school and court of legitimation in Java and the eastern archipelago.', '爪哇与东部群岛首要之伊斯兰学府与认可王权之所。'),
       'tech': G('C', 'Javanese building and crafts of the period.', '当时爪哇之营建与工艺。'),
       'gov': G('C', 'A priestly principality ruled by one house.', '一家族世袭之祭司公国。'),
       'soc': G('C', 'Ordinary for its era.', '同时代一般水平。')}
rate_new(GIRI + '-01', GIG)
rate_new(GIRI + '-02', GIG)
d.delete_rating(GIRI, reason='C4 (S370): every phase graded (v1.35 §9)', source=GI_SRC)
ev = d.add_event(name_en='Mataram\'s conquest of Giri', name_zh='马打兰征服吉利', type='evt.annexation', start=1636, start_precision='circa',
                 certainty=PB, place_id='place.giri', source=GI_SRC,
                 note_en='Giri refused submission to Sultan Agung (1630); Pangeran Pekik of Surabaya led Mataram\'s army, and Giri fell about 1636. '
                         'The house was left in Giri as Mataram\'s vassal under the lower title panembahan.',
                 note_zh='吉利拒绝臣服苏丹阿贡（1630年）；泗水之佩基克亲王率马打兰军，吉利约于1636年陷落。该家族以较低之帕能巴汉称号留守吉利，为马打兰附庸。',
                 links=[(GIRI, 'affected', 'end'), (MAT, 'party', '')])
d.link_event('E01353', GIRI, 'party', '', source=GI_SRC)
d.delete_exclusion('X0342', reason=f'C4 (S370) D1 a: Giri passes I1 and is added ({GIRI})', source=GI_SRC)

# ------------------------------------------------------------------ D2 a: Sultanate of Buton added
BT_SRC = X2(W, BTW, BTX)
BT_EN = ('C4 (S370) D2 a; S140 X0362, S128 C094. The kingdom of Buton (Wolio), on Buton island and the islands round it, under rajas and from '
         'Murhum\'s conversion (c. 1538–1541) sultans, with its written constitution (Martabat Tujuh, under La Elangi) and its councils '
         '(Sarana Wolio, Siolimbona). It held its own between Ternate and Gowa: La Elangi made an "eternal alliance" with the VOC on 5 January '
         '1613, by which the Company would help Buton when attacked and arm two forts against other Europeans; under I2 this is an alliance '
         'and defence arrangement accepted by treaty (a limit, not T1), and Buton kept its own wars and dealings (Gowa\'s attacks of the '
         '1630s and 1660s). Ends 1667 (R7): the VOC contract of 25 June 1667, in the settlement of the Makassar War, made Buton a Company ally '
         'under its hegemony with its trade and dealings bound to it. Traditional (nominal) start: 1332 (Wa Kaa Kaa, the first ruler in the '
         'tradition). Nominal end: 1960 (the last sultan; Dutch administration from the Asyikin–Brugman treaty of 1906). Evidence tier B '
         '(I4 v1.24): the rajas and the first sultans rest on Butonese tradition and later lists; the VOC records begin after the midpoint. '
         'Sultans after Zuhdi\'s chronology (idwiki; La Elangi 1578–1615, enwiki 1597–1631); the list has gaps (1537–1545, 1552–1566, '
         '1570–1578, 1619–1632) left as they are (A.2).')
BT_ZH = ('C4（S370）D2 a；S140 X0362，S128 C094。布顿（沃利奥）王国，据布顿岛及周边诸岛，先为拉惹，自穆尔胡姆改宗（约1538—1541年）起为苏丹，'
         '有成文宪法（《七阶》，拉埃兰吉时定）与议会（沃利奥会议、九区长会议）。周旋于特尔纳特与戈瓦之间：拉埃兰吉于1613年1月5日与荷兰东印度公司订“永久同盟”，'
         '公司于布顿受攻时援助之，并为两座防备其他欧洲人之堡垒配置武器；依I2，此为条约接受之同盟与防务安排（限制，而非T1），布顿仍自行征战与交涉（1630年代与1660年代戈瓦之进攻）。'
         '1667年终（R7）：望加锡战争善后中1667年6月25日之公司契约使布顿成为公司霸权下之盟邦，其贸易与对外往来受其约束。'
         '传统（名义）起始：1332年（传说中首位统治者瓦卡卡）。名义终止：1960年（末代苏丹；1906年阿西金—布鲁格曼条约起由荷兰管治）。'
         '证据等级B（I4 v1.24）：诸拉惹与早期苏丹依布顿传统与后出世系；公司记录始于中点之后。苏丹依祖赫迪之年表（印尼文维基；拉埃兰吉1578—1615年，英文维基作1597—1631年）；'
         '世系有缺（1537—1545、1552—1566、1570—1578、1619—1632年），照录不补（A.2）。')
check_notes(BT_EN, BT_ZH)
BUTON = d.add_polity(
    fields={'name_en': 'Sultanate of Buton', 'name_zh': '布顿苏丹国', 'region_id': SEA, 'present_day_codes': 'IDN', 'founder_en': 'Murhum',
            'founder_zh': '穆尔胡姆', 'evidence_tier': 'B', 'wikidata': 'Q12491396', 'enwiki': 'Sultanate of Buton'},
    spans=[{'start': 1491, 'end': 1667, 'start_precision': 'circa', 'end_precision': 'exact', 'certainty': PB, 'source': BT_SRC,
            'note_en': BT_EN, 'note_zh': BT_ZH}],
    phases=[{'start': 1491, 'end': 1578, 'name_en': 'Murhum and the first sultans', 'name_zh': '穆尔胡姆与早期苏丹',
             'note_en': 'From Murhum\'s accession as raja (c. 1491) and his conversion and title of sultan (c. 1538–1541) through La Tumparasi '
                        'and La Sangaji, to La Elangi\'s accession (1578).',
             'note_zh': '自穆尔胡姆即拉惹位（约1491年）及其改宗称苏丹（约1538—1541年），历拉通帕拉西与拉桑阿吉，至拉埃兰吉即位（1578年）止。'},
            {'start': 1578, 'end': 1667, 'name_en': 'The Martabat Tujuh and the VOC alliance', 'name_zh': '《七阶》与荷兰东印度公司同盟',
             'note_en': 'From La Elangi\'s accession (1578): the written constitution, the alliance with the VOC (1613), Gowa\'s attacks, until '
                        'the contract of 1667 under the Makassar War settlement.',
             'note_zh': '自拉埃兰吉即位（1578年）起：成文宪法，与公司结盟（1613年），戈瓦之进攻，至望加锡战争善后之1667年契约止。'}],
    ratings={}, source=BT_SRC, reason_en='C4 (S370) D2 a: X0362 decided; Buton passes I1 and I2 to 1667')
for attr_, val, role, prim, nen, nzh, cert in [
        ('ethnic_group', 'eth.butonese', 'ruling', T, 'Butonese (Wolio nobility, kaomu and walaka)', '布顿人（沃利奥贵族，考穆与瓦拉卡）', CT),
        ('language', 'lang.wolio', 'official', T, 'Wolio, the court language', '沃利奥语，宫廷语言', PB),
        ('capital', 'place.wolio', 'seat', T, 'The kraton of Wolio (Baubau)', '沃利奥王城（包包）', CT)]:
    d.add_attribute(BUTON, attr_, val, role, source=BT_SRC, start=1491, end=1667, start_precision='circa', is_primary=prim, certainty=cert,
                    note_en=nen, note_zh=nzh)
d.add_attribute(BUTON, 'religion', 'rel.hinduism', 'official', source=BT_SRC, start=1491, end=1540, start_precision='circa', end_precision='circa',
                is_primary=F, certainty=DP, note_en='The pre-Islamic court religion (Majapahit links)', note_zh='伊斯兰化前之宫廷宗教（与满者伯夷之联系）')
d.add_attribute(BUTON, 'religion', 'rel.sunni_islam', 'official', source=BT_SRC, start=1540, end=1667, start_precision='circa', is_primary=T,
                certainty=CT, note_en='Sunni Islam from Murhum\'s conversion (Sheikh Abdul Wahid, 1541 in idwiki)', note_zh='自穆尔胡姆改宗起之逊尼伊斯兰教（谢赫阿卜杜勒·瓦希德，印尼文维基作1541年）')
d.add_attribute(BUTON, 'government_type', 'gov.mon', '', source=BT_SRC, start=1491, end=1578, start_precision='circa', is_primary=F, certainty=PB,
                note_en='Rajas, then sultans, chosen within the royal clans by the councils', note_zh='由议会于王族诸支中推选之拉惹，后为苏丹')
d.add_attribute(BUTON, 'government_type', 'gov.mon.constitutional', '', source=BT_SRC, start=1578, end=1667, is_primary=T, certainty=PB,
                note_en='Sultans under the written Martabat Tujuh with the Sarana Wolio and Siolimbona councils', note_zh='成文《七阶》下之苏丹，有沃利奥会议与九区长会议')
for en, zh, s, e, sp_, ep_, cert, nen, nzh in [
        ('Murhum (La Kilaponto)', '穆尔胡姆（拉基拉蓬托）', 1491, 1537, 'circa', '', PB, 'idwiki 1491–1537: raja, sultan after his conversion', '印尼文维基1491—1537年：拉惹，改宗后为苏丹'),
        ('La Tumparasi', '拉通帕拉西', 1545, 1552, '', '', DP, 'idwiki 1545–1552', '印尼文维基1545—1552年'),
        ('La Sangaji', '拉桑阿吉', 1566, 1570, '', '', DP, 'idwiki 1566–1570', '印尼文维基1566—1570年'),
        ('La Elangi (Dayanu Ikhsanuddin)', '拉埃兰吉（达亚努·伊赫萨努丁）', 1578, 1615, '', '', PB, 'idwiki and Zuhdi 1578–1615 (enwiki 1597–1631); the alliance of 1613',
         '印尼文维基与祖赫迪1578—1615年（英文维基作1597—1631年）；1613年同盟'),
        ('La Balawo', '拉巴拉沃', 1617, 1619, '', '', DP, 'idwiki 1617–1619', '印尼文维基1617—1619年'),
        ('La Buke', '拉布克', 1632, 1645, '', '', DP, 'idwiki 1632–1645', '印尼文维基1632—1645年'),
        ('La Saparagau', '拉萨帕拉高', 1645, 1646, '', '', DP, 'idwiki 1645–1646', '印尼文维基1645—1646年'),
        ('La Cila (Mardan Ali)', '拉奇拉（马尔丹·阿里）', 1647, 1654, '', '', DP, 'idwiki 1647–1654', '印尼文维基1647—1654年'),
        ('La Awu', '拉阿乌', 1654, 1664, '', '', DP, 'idwiki 1654–1664', '印尼文维基1654—1664年'),
        ('La Simbata', '拉辛巴塔', 1664, 1667, '', '', DP, 'idwiki 1664–1669; clipped to 1667 (A.7)', '印尼文维基1664—1669年；截至1667年（A.7）')]:
    en, zh, alt = split_alt(en, zh)
    d.add_ruler(BUTON, role='monarch', title_id='title.sultan', name_en=en, name_zh=zh, **alt, start=s, end=e, source=X2(W, BTW), start_precision=sp_,
                end_precision=ep_, certainty=cert, note_en=nen, note_zh=nzh, reason='C4 (S370) D2 a: Buton added')
for scope, a, p, y in ((BUTON + '-01', 8, 0.08, 1530), (BUTON + '-02', 10, 0.1, 1620)):
    measures(scope, a, p, y, f'Area: about {a} thousand km² (Buton island with Muna, Kabaena and the Tukang Besi islands at most; no Cliopatria '
             f'layer). Population: about {int(p * 1000)} thousand (no count survives; order of magnitude; V29: checked).',
             f'面积：约{a}千平方公里（布顿岛，至多连同穆纳、卡巴埃纳与图康贝西群岛；无Cliopatria图层）。人口：约{int(p * 1000)}千（无统计存世；数量级；V29：已核）。', BT_SRC)
rate_new(BUTON + '-01', {'econ': G('C', 'A sea-lane station between Java and Maluku.', '爪哇与马鲁古间航路之停泊站。'),
                         'mil': G('C', 'Held its islands between Ternate and Gowa.', '于特尔纳特与戈瓦之间保有其岛屿。'),
                         'cult': G('C', 'A regional Islamic court.', '地区性之伊斯兰宫廷。'),
                         'tech': G('C', 'The fortified kraton of Wolio; archipelago shipbuilding.', '设防之沃利奥王城；群岛造船。'),
                         'gov': G('C', 'Rajas and sultans chosen by councils of the clans.', '由诸族议会推选之拉惹与苏丹。'),
                         'soc': G('C', 'Ordinary for its era.', '同时代一般水平。')})
rate_new(BUTON + '-02', {'econ': G('C', 'A sea-lane station and VOC ally.', '航路停泊站与公司盟邦。'),
                         'mil': G('C', 'Withstood Gowa\'s attacks with VOC help.', '借公司之助抵御戈瓦进攻。'),
                         'cult': G('C', 'A regional Islamic court with its own written law.', '有成文法之地区性伊斯兰宫廷。'),
                         'tech': G('C', 'The great fortress of Wolio; archipelago shipbuilding.', '沃利奥大堡；群岛造船。'),
                         'gov': G('B', 'A written constitution (Martabat Tujuh) with councils and offices: notable for its era.', '有议会与职官之成文宪法（《七阶》）：同时代中显著。'),
                         'soc': G('C', 'Ordinary for its era.', '同时代一般水平。')})
d.delete_rating(BUTON, reason='C4 (S370): every phase graded (v1.35 §9)', source=BT_SRC)
d.add_event(name_en='Buton\'s alliance with the VOC', name_zh='布顿与荷兰东印度公司结盟', type='evt.treaty', start=1613, start_month=1, start_day=5,
            certainty=CT, place_id='place.wolio', source=BT_SRC,
            note_en='La Elangi and Apollonius Schotte agreed an "eternal alliance": the VOC would help Buton when attacked and arm two forts against '
                    'other Europeans; renewed many times, it bound Buton to the Company until the contract of 1667.',
            note_zh='拉埃兰吉与阿波洛尼乌斯·斯霍特订“永久同盟”：公司于布顿受攻时援助之，并为两座防备其他欧洲人之堡垒配置武器；屡次续订，至1667年契约前使布顿与公司相连。',
            links=[(BUTON, 'party', '')])
d.link_event('E01408', BUTON, 'party', 'end', source=BT_SRC)
d.add_administration(name_en='Sultanate of Buton under the Dutch', name_zh='荷兰治下之布顿苏丹国', type='protectorate', start=1667, end=1949,
                     admin_polity_ids=NL_ADM, native_polity_id=BUTON, present_day_codes='IDN', certainty=PB, source=BT_SRC,
                     note_en='The native state\'s nominal continuation (native polity ' + BUTON + '): a Company ally bound by the contract of 1667, '
                             'under Dutch administration from the Asyikin–Brugman treaty (1906), until the transfer of sovereignty (1949; the '
                             'sultanate ended in 1960).',
                     note_zh='土邦之名义延续（本土政权' + BUTON + '）：受1667年契约约束之公司盟邦，1906年阿西金—布鲁格曼条约起受荷兰管治，至主权移交（1949年；苏丹国于1960年终结）。')
d.delete_exclusion('X0362', reason=f'C4 (S370) D2 a: Buton passes I1 and I2 to 1667 and is added ({BUTON})', source=BT_SRC)

# ------------------------------------------------------------------ D3 a: Sultanate of Bulungan added (from X0370)
BL_SRC = X2(W, BLW, BLX)
BL_EN = ('C4 (S370) D3 a; S142 X0370, S128 C124. The sultanate of the Kayan river in north-eastern Borneo, under a house of Kayan and '
         'Bruneian descent (Islamic from Wira Amir, 1731). Bulungan was a vassal of Berau, itself a vassal of Kutai, until Sulu sacked Berau '
         'and Tarakan (1789); it then broke from Berau and stood in Sulu\'s loose sphere, paying tribute (allowed under V2) while its sultans '
         'succeeded in their own house and made their own wars on the Tidung coast. Ends 1834 (R7): after the Dutch conquest of Berau, '
         'Bulungan signed a treaty (the "Perjanjian Sobat") recognising the Netherlands as sovereign; the political contract of 1850 and the '
         'incorporation of 1878 followed. Nominal start: 1731 (Wira Amir\'s sultanate under Berau). Nominal end: 1959 (the sultanate '
         'abolished). Evidence tier B (I4 v1.24): the house before 1834 is known from its traditions and later Dutch accounts.')
BL_ZH = ('C4（S370）D3 a；S142 X0370，S128 C124。婆罗洲东北卡扬河之苏丹国，王室为卡扬与文莱血统（1731年维拉·阿米尔起奉伊斯兰教）。布隆安原为贝劳之附庸，贝劳又附于古戴，'
         '至苏禄劫掠贝劳与打拉根（1789年）；其后脱离贝劳，处于苏禄松散之势力范围，纳贡（依V2许可），而苏丹于本家族内相继，并于提东海岸自行征战。'
         '1834年终（R7）：荷兰征服贝劳后，布隆安签约（“友好条约”）承认荷兰为宗主；其后有1850年政治契约与1878年并入。名义起始：1731年（维拉·阿米尔作为贝劳附庸之苏丹国）。'
         '名义终止：1959年（苏丹国废除）。证据等级B（I4 v1.24）：1834年前之王室见于其传统与后出荷兰记述。')
check_notes(BL_EN, BL_ZH)
BULU = d.add_polity(
    fields={'name_en': 'Sultanate of Bulungan', 'name_zh': '布隆安苏丹国', 'region_id': SEA, 'present_day_codes': 'IDN', 'founder_en': 'Wira Amir',
            'founder_zh': '维拉·阿米尔', 'evidence_tier': 'B', 'wikidata': 'Q3503548', 'enwiki': 'Sultanate of Bulungan'},
    spans=[{'start': 1789, 'end': 1834, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': PB, 'source': BL_SRC,
            'note_en': BL_EN, 'note_zh': BL_ZH}],
    phases=[{'start': 1789, 'end': 1834, 'name_en': 'Free of Berau', 'name_zh': '脱离贝劳',
             'note_en': 'From the break with Berau after Sulu\'s raid (1789), under Alimuddin and Muhammad Amiril Kaharuddin, to the Dutch treaty '
                        'of 1834.', 'note_zh': '自苏禄劫掠后脱离贝劳（1789年）起，历阿利慕丁与穆罕默德·阿米里勒·卡哈鲁丁，至1834年荷兰条约止。'}],
    ratings={}, source=BL_SRC, reason_en='C4 (S370) D3 a: from X0370; Bulungan passes I1 and V1–V3 against Sulu, 1789–1834')
for attr_, val, role, prim, nen, nzh, cert in [
        ('ethnic_group', 'eth.malay', 'ruling', T, 'The Bulungan house, Malay in court culture, of Kayan and Bruneian descent', '布隆安王室，宫廷文化为马来，出自卡扬与文莱', PB),
        ('ethnic_group', 'eth.tidung', 'major', F, 'The Tidung of the coast and rivers', '沿海与河流之提东人', PB),
        ('language', 'lang.malay', 'official', T, 'Malay (Bulungan Malay)', '马来语（布隆安马来语）', PB),
        ('religion', 'rel.sunni_islam', 'official', T, 'Sunni Islam', '逊尼伊斯兰教', CT),
        ('capital', 'place.tanjung_palas', 'seat', T, 'Tanjung Palas', '丹戎巴拉斯', CT),
        ('government_type', 'gov.mon', '', T, 'Hereditary sultans paying tribute to Sulu', '向苏禄纳贡之世袭苏丹', PB)]:
    d.add_attribute(BULU, attr_, val, role, source=BL_SRC, start=1789, end=1834, is_primary=prim, certainty=cert, note_en=nen, note_zh=nzh)
for en, zh, s, e, nen, nzh in [
        ('Alimuddin (Aji Ali)', '阿利慕丁（阿吉·阿里）', 1789, 1817, 'enwiki: 1777–1817; clipped to 1789 (A.7)', '英文维基：1777—1817年；截自1789年（A.7）'),
        ('Muhammad Amiril Kaharuddin (Aji Muhammad)', '穆罕默德·阿米里勒·卡哈鲁丁（阿吉·穆罕默德）', 1817, 1834,
         'enwiki: 1817–1861 and 1866–1873; clipped to 1834 (A.7)', '英文维基：1817—1861年与1866—1873年；截至1834年（A.7）')]:
    en, zh, alt = split_alt(en, zh)
    d.add_ruler(BULU, role='monarch', title_id='title.sultan', name_en=en, name_zh=zh, **alt, start=s, end=e, source=X2(W, BLW), certainty=PB,
                note_en=nen, note_zh=nzh, reason='C4 (S370) D3 a: Bulungan added')
d.add_relation(BULU, SUL, 'vassal_of', start=1789, end=1834, certainty=PB, source=BL_SRC,
               note_en='In Sulu\'s loose sphere; tribute until 1855', note_zh='处于苏禄松散之势力范围；纳贡至1855年')
measures(BULU + '-01', 20, 0.02, 1810, 'Area: about 20 thousand km² (the Kayan and Sesayap basins and the Tidung coast; Cliopatria\'s Kingdom of '
         'Bulungan, 1734–1747: 20.3 thousand km²). Population: about 20 thousand (no count survives; order of magnitude).',
         '面积：约20千平方公里（卡扬与塞萨亚普流域及提东海岸；Cliopatria之布隆安王国，1734—1747年：2.03万平方公里）。人口：约2万（无统计存世；数量级）。',
         X2(BL_SRC, CLIO), acert=PB)
rate_new(BULU + '-01', {'econ': G('C', 'Forest and sea products traded through Sulu and Tarakan.', '经苏禄与打拉根贸易之林产与海产。'),
                        'mil': G('C', 'Held the Tidung coast against raiders.', '守提东海岸抵御劫掠者。'),
                        'cult': G('C', 'A small Malay court.', '小型马来宫廷。'),
                        'tech': G('C', 'Riverine building and boats of the period.', '当时河岸营建与舟船。'),
                        'gov': G('C', 'A hereditary sultanate.', '世袭苏丹国。'),
                        'soc': G('C', 'Ordinary for its era.', '同时代一般水平。')})
d.delete_rating(BULU, reason='C4 (S370): every phase graded (v1.35 §9)', source=BL_SRC)
d.add_event(name_en='Bulungan\'s break with Berau', name_zh='布隆安脱离贝劳', type='evt.independence', start=1789, certainty=PB, source=BL_SRC,
            note_en='After the civil war in Berau, Sulu sacked Berau and Tarakan (1789), and Bulungan declared itself free of Berau, coming into '
                    'Sulu\'s loose sphere.', note_zh='贝劳内战后，苏禄劫掠贝劳与打拉根（1789年），布隆安宣布脱离贝劳，转入苏禄松散之势力范围。',
            links=[(BULU, 'party', 'start')])
d.add_administration(name_en='Sultanate of Bulungan under the Dutch', name_zh='荷兰治下之布隆安苏丹国', type='protectorate', start=1834, end=1949,
                     admin_polity_ids='P00950', native_polity_id=BULU, present_day_codes='IDN', certainty=PB, source=BL_SRC,
                     note_en='The native state\'s nominal continuation (native polity ' + BULU + '): bound to the Netherlands by the treaty of 1834 and '
                             'the political contract of 1850, incorporated in 1878, self-governing from 1928, until the transfer of sovereignty '
                             '(1949; the sultanate abolished in 1959).',
                     note_zh='土邦之名义延续（本土政权' + BULU + '）：受1834年条约与1850年政治契约约束，1878年并入，1928年起自治，至主权移交（1949年；苏丹国于1959年废除）。')
d.set_crosswalk(BULU, 'Kingdom of Bulungan', relation='same', wikidata='Q3503548',
                note_en='Layer 1734–1747 (20.3 thousand km²), before the data\'s span (date_check: no overlap; Cliopatria draws the years under Berau)',
                note_zh='图层1734—1747年（2.03万平方公里），在本数据区间之前（date_check：无重叠；Cliopatria所绘为附属贝劳之年）', source=BL_SRC)

# ------------------------------------------------------------------ the records decided (D4–D8)
def rec(xid, outcome, related, en, zh, src, **kw):
    d.set_exclusion(xid, source=src, outcome=outcome, related_polity_id=related, reason_en=en, reason_zh=zh,
                    reason='C4 (S370): deferred record decided', **kw)

REC = X2(W, RECW)
# G01
rec('X0157', 'i1', 'P01526',
    TAG_EN + 'Peng Da and Zhao Junyong took royal titles inside the Haozhou coalition of Red Turban commanders (1353), whose city they shared with '
    'Guo Zixing; Peng died in 1354 and Zhao served Han Lin\'er\'s Song (P01526) as a commander in the Huai and Shandong until he was killed '
    '(1359). No territory of their own beside the coalition or the Song is shown in the sources read (Ming shi ch. 122): i1 with the Song.',
    TAG_ZH + '彭大与赵均用于濠州红巾诸帅联合中称王（1353年），与郭子兴共据其城；彭卒于1354年，赵此后为韩林儿之宋（P01526）将领转战淮北与山东，至被杀（1359年）。'
    '所读资料（《明史》卷一二二）未见其于联合或宋之外另有自领土地：i1，属宋。', 'mingshi122_ws;zhwiki')
rec('X0159', 'i4', 'P00519',
    TAG_EN + 'Luodian is named as a Wuman state with a Tang-granted royal title (842) and a Song-era king at Puli, but no ruler list, dates or '
    'continuity between the Tang and Song states can be read (zhwiki only, no enwiki article): I4 not met (one record each era).',
    TAG_ZH + '罗甸为乌蛮之国，唐封其主为王（842年），宋代有王居普里，然无可读之统治者世系、年代，亦不能确定唐宋两国之延续（仅中文维基，无英文维基条目）：不合I4（各代仅一条记录）。', 'zhwiki')
rec('X0160', 'i4', 'P00519',
    TAG_EN + 'The Luo clan\'s Ghost State is known from zhwiki only, without rulers or dates for the Song era, and whether it was one state with '
    'Luodian is disputed (Wang Yanyu 1984): I4 not met.',
    TAG_ZH + '罗氏鬼国仅见于中文维基，宋代无统治者与年代，其是否与罗甸为一国亦有争议（王燕玉1984）：不合I4。', 'zhwiki')
rec('X0161', 'i1', 'P01531',
    TAG_EN + 'Mucheng held Hezhou as one of the appanages of Gusiluo\'s sons and acted on his own after 1065 until he submitted to Song (1074); '
    'a single holder of a branch of Tsongkha, with no succession of his own (the own-succession reading, v1.68 I1 case note): i1 with Tsongkha, '
    'described in its span note.',
    TAG_ZH + '木征以唃厮啰诸子封地之一据河州，1065年后自行其是，至降宋（1074年）；为青唐一支之单一持有者，无自身继承（自主继承之读法，v1.68 I1案例说明）：i1，属青唐，见其区间说明。',
    'songshi492_ws;enwiki')
rec('X0162', 'i4', 'P01532',
    TAG_EN + 'Purang after 1088 had its own king for a time and was contested between Guge and Mustang until Guge took it (1378), but no ruler list '
    'or dates could be read (enwiki after Petech and Vitali; nothing in the G03 or G04 sources): I4 not met.',
    TAG_ZH + '1088年后普兰一度自有国王，后为古格与木斯塘所争，至古格取之（1378年），然无可读之统治者世系或年代（英文维基据伯戴克与维塔利；G03、G04资料亦无）：不合I4。', 'enwiki')
rec('X0168', 'i5_v3', 'P00507',
    TAG_EN + 'The Ongud of the Yinshan guarded the Jin frontier wall for the Jin as a frontier people; their only external act of their own in the '
    'sources read is Alaqush\'s turn to Temüjin (1203–1204), after which they were his in-laws and vassals. V3 fails before 1203, and there is '
    'no ruler before Alaqush (enwiki "Ongud"): i5_v3 with the Jin.',
    TAG_ZH + '阴山之汪古为金守边墙之边地部族；所读资料中其唯一自主对外之举为阿剌兀思投铁木真（1203—1204年），其后为其姻亲与附庸。1203年前不合V3，阿剌兀思前亦无首领可考（英文维基“汪古”）：i5_v3，属金。',
    X2(REC, 'zhwiki;yuanshi1_ws'))
rec('X0169', 'i4', 'P00689',
    TAG_EN + 'The forest Oirat are named under one chief, Quduqa Beki, in the wars of 1201–1207; nothing of earlier chiefs or a standing '
    'organisation is recorded (I4: two successive rulers are needed, as for the Kerait and Naiman, P01536, P01537): i4.',
    TAG_ZH + '林中斡亦剌仅于1201—1207年诸战中见一首领忽都合别乞；其前之首领或常设组织无所记载（I4：须有两位相继统治者，如克烈与乃蛮，P01536、P01537）：i4。', X2(REC, 'zhwiki;yuanshi1_ws'))
rec('X0185', 'i5_v3', 'P01549',
    TAG_EN + 'Yarkand\'s Dungan garrison set up Ghulam Husayn as padishah (26 July 1864), and Kuropatkin counts Yarkand among the towns that '
    'recognised Rashidin of Kucha (P01549); Yakub Beg took it in 1866. Two years under a puppet of the garrison, acknowledging Kucha, with no war '
    'or treaty of its own read: i5_v3 with Rashidin\'s Kucha (Kim 2004 not read).',
    TAG_ZH + '叶尔羌之东干驻军立古拉姆·侯赛因为帕迪沙（1864年7月26日），库罗帕特金列叶尔羌为承认库车热西丁（P01549）之城；1866年阿古柏取之。驻军所立傀儡统治二年，承认库车，'
    '所读资料未见其自行战和：i5_v3，属热西丁之库车（金浩东2004未读）。', 'enwiki;zhwiki;kuropatkin1882')
# G02 — Java and Lesser Sunda
rec('X0343', 'i4', 'P01613',
    TAG_EN + 'Pasuruan is named under Menak Sepetak (fl. 1513, Pires) and in the wars of 1546 and 1597 until Mataram took it (1616 or 1617), but '
    'no ruler list or independent account could be read and there is no enwiki article on the principality: I4 not met for a polity of its own.',
    TAG_ZH + '帕苏鲁安见于梅纳克·塞佩塔克（1513年在位，皮雷斯）及1546年与1597年诸战，至马打兰取之（1616或1617年），然无可读之统治者世系或独立记述，亦无英文维基专条：作为独立政权不合I4。', REC)
rec('X0344', 'i5_v3', 'P00616',
    TAG_EN + 'Tuban under its adipati line was a Majapahit port, still loyal to the inland Majapahit court after its Islamisation (enwiki), until '
    'Demak took it about 1527; after 1546 it joined Surabaya\'s alliance until Mataram conquered it (1619). No war or treaty of its own is read '
    'for either period: i5_v3 with Majapahit (then Demak and Surabaya).',
    TAG_ZH + '图班之阿迪帕蒂世系为满者伯夷之港口，伊斯兰化后仍忠于内陆满者伯夷宫廷（英文维基），至约1527年为淡目所取；1546年后加入泗水同盟，至马打兰征服（1619年）。'
    '两期均未见其自行战和：i5_v3，属满者伯夷（后属淡目与泗水）。', REC)
rec('X0347', 'i4', 'P01617',
    TAG_EN + 'Payangan is counted among the nine Balinese kingdoms (1735–1843) and named in the treaty of 1837 and the contract of 1843, but no '
    'ruler, war or treaty of its own can be dated in the sources read (R1 b test not met); I4 not met.',
    TAG_ZH + '帕扬安列于巴厘九王国（1735—1843年），见于1837年条约与1843年契约，然所读资料无可定年之本国统治者、战争或条约（不合R1 b检验）；不合I4。', 'enwiki;citralekha_badung;nirwasita2022')
rec('X0350', 'i4', '',
    TAG_EN + 'Selaparang is attested as the Sasak centre of Lombok, retaken by Gelgel in 1645 and in VOC treaties with "the Sasak princess" (1674) '
    'until Karangasem\'s conquest (c. 1692), but its rulers are not named with dates in the sources read; only 1667–1692 could pass V1–V3, and '
    'that period has no ruler: I4 not met.',
    TAG_ZH + '塞拉帕朗为龙目萨萨克人之中心，1645年为吉尔吉尔收复，见于公司与“萨萨克公主”之条约（1674年），至卡朗阿森征服（约1692年），然所读资料未列有年代之统治者；'
    '仅1667—1692年或可合V1–V3，而该期无统治者可考：不合I4。', 'enwiki;idwiki;austin_sasak')
rec('X0351', 'i5_v1', 'P01617',
    TAG_EN + 'After Buleleng\'s expedition (1697) the princes of Tawangalun\'s house ruled Blambangan under Buleleng and then Mengwi (P01617), who '
    'chose among them, removed Danuningrat (1763) and placed Pangeran Wilis, until the VOC conquest (1767–1768): an overlord that installs and '
    'removes the ruler fails V1 (the S128 Tai müang reading). The Blambangan Kingdom (P01625) ends 1697.',
    TAG_ZH + '布勒冷远征（1697年）后，塔旺阿隆家族诸亲王先后于布勒冷、门格维（P01617）之下统治巴兰邦安；宗主于其中择立，废达努宁拉特（1763年），立维利斯亲王，至公司征服（1767—1768年）：'
    '宗主立废统治者，不合V1（S128泰族勐之读法）。巴兰邦安王国（P01625）止于1697年。', REC)
# G02 — Maluku and Sulawesi
rec('X0354', 'i4', 'P00747',
    TAG_EN + 'The Kingdom of Siau (from Lokongbanua II, 1510 in tradition) is known from local tradition and a thinly sourced enwiki article; its '
    'kings before the 17th century and its standing under the Spanish garrison and Ternate could not be checked against an independent source: '
    'I4 not met for a polity of its own before Ternate and the VOC took it (1677).',
    TAG_ZH + '锡奥王国（传说始于1510年之洛孔巴努阿二世）见于地方传统与来源单薄之英文维基条目；17世纪前之国王及其于西班牙驻军与特尔纳特下之地位均无独立资料可核：'
    '于特尔纳特与公司取之（1677年）前作为独立政权不合I4。', REC)
rec('X0355', 'i4', '',
    TAG_EN + 'Loloda Mokoagow took the title datu at Bolaang (1670) and ruled the Minahasa coast until the VOC-backed border agreement of 1694; one '
    'ruler is dated, the enwiki article is unsourced and no VOC contract could be read: I4 not met (two successive rulers are needed).',
    TAG_ZH + '洛洛达·莫科阿戈于波拉昂称达图（1670年），统治米纳哈萨海岸至1694年公司支持之划界协议；仅一位统治者有年代，英文维基条目无出处，亦无可读之公司契约：不合I4（须两位相继统治者）。', REC)
rec('X0356', 'i5_v3', 'P01630',
    TAG_EN + 'Soppeng, the younger brother of the Tellumpocco (1582), was converted by Gowa (1609) and was Arung Palakka\'s ally; after 1667 it '
    'stood under Bone\'s hegemony, often in personal union with Bone and Luwu, and no war or treaty of its own is read for any period (no enwiki '
    'article on the kingdom): i5_v3 with Bone (P01630).',
    TAG_ZH + '索彭为“三邦盟”（1582年）之幼弟，为戈瓦所改宗（1609年），为阿隆·帕拉卡之盟友；1667年后处于波尼霸权之下，常与波尼、卢武同君，任何时期均未见其自行战和（无英文维基王国专条）：i5_v3，属波尼（P01630）。',
    'enwiki;caldwell2019;idwiki_sulsel')
rec('X0357', 'non_polity', '',
    TAG_EN + 'The Ajatappareng (Sidenreng, Sawitto, Suppa, Rappang, Alitta) is described as a confederation "west of the lake", but no standing '
    'council, common war or treaty acting for its members is read (I5 v1.12 step 1 not met), and the members, conquered by Gowa in the 1550s, '
    'are not shown to pass V1–V3 singly: non_polity.',
    TAG_ZH + '阿查塔帕伦（锡登陵、萨维托、苏帕、拉庞、阿利塔）称为“湖西”之联盟，然未见代表成员之常设议会、共同战争或条约（不合I5 v1.12第一步），'
    '成员于1550年代为戈瓦所征，亦不能显示各自合于V1–V3：non_polity。', 'enwiki;andaya1981')
rec('X0358', 'i5_v3', 'P01629',
    TAG_EN + 'Tanete (Agangnionjo) was a Gowa dependency in the 17th century and a Dutch ally in the 19th; its chronicle is a late work (Niemann '
    '1883), and no war or treaty of its own is read: i5_v3 with Gowa (P01629).',
    TAG_ZH + '塔讷特（阿甘尼翁卓）17世纪为戈瓦之附属，19世纪为荷兰之盟友；其编年史为晚出之作（尼曼1883年），未见其自行战和：i5_v3，属戈瓦（P01629）。', 'enwiki;macknight2020')
rec('X0359', 'non_polity', '',
    TAG_EN + 'The Mandar league (Pitu Baqbana Binanga) under Balanipa\'s lead is known from short articles naming no council, war or treaty of '
    'the league as a unit (I5 v1.12 step 1 not met); its members were dependants of Gowa and then of the VOC: non_polity.',
    TAG_ZH + '以巴兰尼帕为首之曼达尔联盟（七河口）仅见于简短条目，未见联盟作为整体之议会、战争或条约（不合I5 v1.12第一步）；其成员先后附属戈瓦与公司：non_polity。', REC)
# G02 — Sumatra (D4 a, D5 a)
rec('X0364', 'i5_v3', SIAK,
    TAG_EN + 'S370 D4 a. Deli\'s sultan took his title by a certificate of the sultan of Siak (8 August 1814), and Deli stayed in Siak\'s claimed '
    'sphere (Siak signed beside it in 1823) until Aceh retook it (1854) and Netscher\'s contract (1862) put it under Siak and the Netherlands. '
    'Penang\'s agent Anderson procured an engagement from Deli directly in 1823, but no war or treaty of Deli\'s own against Siak or Aceh is read: '
    'i5_v3 with Siak. (b: added c. 1814–1854.)',
    TAG_ZH + 'S370 D4 a。日里苏丹凭锡亚克苏丹之证书受封（1814年8月8日），日里留在锡亚克所称之势力范围（1823年锡亚克与之并列签约），至亚齐复取之（1854年），'
    '内彻尔契约（1862年）将其置于锡亚克与荷兰之下。槟榔屿代表安德森于1823年直接与日里订约，然未见日里对锡亚克或亚齐自行战和：i5_v3，属锡亚克。（b：约1814—1854年列入。）', X2(W, ESX))
rec('X0365', 'i5_v3', SIAK,
    TAG_EN + 'S370 D4 a. Serdang (from 1723), Langkat and Asahan (c. 1630) were dependants of Aceh and Siak; Langkat "accepted the protection of '
    'the Sultans of Siak" and Asahan claimed independence under Muhammad Husain Rahmad Shah, until Aceh\'s return in the 1850s and the Dutch '
    'contracts of 1862–1865. No ruler list for Langkat before 1887 and no war or treaty of their own against Siak or Aceh is read: i5_v3 with '
    'Siak. (b: Serdang and Asahan added c. 1814–1854.)',
    TAG_ZH + 'S370 D4 a。日里冷（1723年起）、浪加与阿沙汉（约1630年）为亚齐与锡亚克之附属；浪加“接受锡亚克苏丹之保护”，阿沙汉于穆罕默德·侯赛因·拉赫马德沙时自称独立，'
    '至1850年代亚齐复来与1862—1865年荷兰诸契约。浪加1887年前无统治者世系，亦未见诸国对锡亚克或亚齐自行战和：i5_v3，属锡亚克。（b：日里冷与阿沙汉约1814—1854年列入。）', X2(W, ESX))
rec('X0366', 'i5_v3', 'P00649',
    TAG_EN + 'Indragiri, a Minangkabau rantau port in Pires, was later a dependency of Malacca and Johor, raided by Jambi (1670, 1673), and '
    'recognised Dutch sovereignty in 1838; no enwiki article, ruler list or period of its own external action is read: i5_v3 with Pagaruyung '
    '(the rantau tie; Johor in the 17th century).',
    TAG_ZH + '因德拉吉里为皮雷斯所记米南加保外域之港，后附于马六甲与柔佛，遭占碑劫掠（1670、1673年），1838年承认荷兰主权；无英文维基条目、统治者世系或自行对外之时期：i5_v3，属巴加鲁勇（外域之联系；17世纪属柔佛）。', REC)
rec('X0367', 'i3', 'P00819',
    TAG_EN + 'S370 D5 a. Sultan Taha Saifuddin, deposed by the expedition of 1858, withdrew to Upper Jambi and stayed its de facto ruler until '
    'the Resident took over (1901) and he was killed (1904), while contract sultans reigned at Jambi (Locher-Scholten). He proclaimed no state '
    'of his own and claimed the sultanate itself; the summary read shows no administration, courts or boundary of his (the v1.57 note) beside '
    'the contract sultans\' realm: i3 with Jambi (P00819, which ends 1833). (b: a second span of Jambi 1858–1901.)',
    TAG_ZH + 'S370 D5 a。塔哈·赛甫丁苏丹为1858年远征所废，退居上占碑，实际统治至驻扎官接管（1901年）并于1904年被杀，其间契约苏丹在占碑在位（洛赫尔—朔尔滕）。'
    '其未宣布自立之国，而主张苏丹国本身；所读摘要未见其于契约苏丹领地之外有行政、法庭或边界（v1.57说明）：i3，属占碑（P00819，止于1833年）。（b：占碑第二区间1858—1901年。）',
    'locherscholten2003;enwiki')
# G02 — Borneo and Mindanao
rec('X0368', 'non_polity', 'P00772',
    TAG_EN + 'The four Maranao pangampong of Lake Lanao seceded from Maguindanao (1616) and resisted Spain and the United States, but the articles '
    'read describe a segmentary society of autonomous towns under some forty sultans, with no council, war or treaty of the confederation as a '
    'unit (I5 v1.12 step 1 not met; the S128 Philippine row): non_polity; the towns fall under the Philippine bayan filter.',
    TAG_ZH + '拉瑙湖马拉瑙四邦于1616年脱离马京达瑙，抵抗西班牙与美国，然所读条目描述为由约四十位苏丹分治之自治城镇构成之分节社会，未见联盟作为整体之议会、战争或条约'
    '（不合I5 v1.12第一步；S128菲律宾一行）：non_polity；诸镇适用菲律宾巴朗盖筛选。', REC)
rec('X0369', 'i5_v3', 'P00781',
    TAG_EN + 'Tanjungpura (Sukadana, Matan) and Mempawah are known from genealogical lists with several versions; Sukadana was conquered by Mataram '
    '(1622) and claimed by Banjar and Banten, and Mempawah, under Bugis princes from 1740, fell to Pontianak and the VOC (1787). No period of '
    'their own war and treaties is dated in the sources read (Cliopatria draws them 1619–1833 and 1619–1827): i5_v3 with Banjar (P00781).',
    TAG_ZH + '丹戎布拉（苏卡达纳、马坦）与门帕瓦仅见于有多种版本之世系；苏卡达纳为马打兰所征（1622年），为马辰与万丹所索，门帕瓦1740年起由武吉斯亲王统治，'
    '1787年为坤甸与公司所取。所读资料未有可定年之自主战和时期（Cliopatria绘于1619—1833年与1619—1827年）：i5_v3，属马辰（P00781）。', X2(REC, CLIO))
rec('X0370', 'i5_v3', 'P01635',
    TAG_EN + 'S370 D3 a: Bulungan is added (1789–1834). Paser (a dependency of Banjar, ceded on paper to the VOC in 1787), Berau (a vassal of Kutai, '
    'split into Gunung Tabur and Sambaliung in the 1810s, conquered by the Dutch in 1834) and Sambaliung are not shown to make war or treaties '
    'of their own: i5_v3 with Kutai (P01635).',
    TAG_ZH + 'S370 D3 a：布隆安列入（1789—1834年）。帕塞尔（马辰之附属，1787年名义上割予公司）、贝劳（古戴之附庸，1810年代分为古农塔布尔与桑巴里翁，1834年为荷兰所征）'
    '与桑巴里翁均未显示自行战和：i5_v3，属古戴（P01635）。', X2(W, 'idwiki', BLW), name_en='Berau, Paser and Sambaliung', name_zh='贝劳、帕塞尔与桑巴里翁')
rec('X0373', 'i4', 'P00897',
    TAG_EN + 'Wu Yuansheng\'s house at Tayan (from 1783) is known only from one zhwiki sentence on Lanfang; no independent account, ruler dates or '
    'end could be read: I4 not met.',
    TAG_ZH + '吴元盛家族据达岙（1783年起）仅见于中文维基兰芳条目一句；无独立记述、统治者年代或终止可读：不合I4。', 'zhwiki')
# G03 (D7 a)
rec('X0419', 'i4', 'P01034',
    TAG_EN + 'S370 D7 a. Macuata (1841–1874), Bua (1800–1874) and Nadroga rest on WorldStatesmen\'s lists alone, with no second source for their '
    'paramount chiefs or their rule over several districts (the R1 a test); the Tui Nayau of Lakeba was the "nominal overlord" of southern Lau '
    'before Maʻafu\'s unification (c. 1855; enwiki "Lau Islands"): i4, with the Kingdom of Fiji (P01034).',
    TAG_ZH + 'S370 D7 a。马夸塔（1841—1874年）、布阿（1800—1874年）与纳德罗加仅依WorldStatesmen列表，其最高酋长及对数区之统治（R1 a检验）无第二来源；'
    '拉肯巴之瑙瑙王（Tui Nayau）于马阿夫统一（约1855年；英文维基“劳群岛”）前为南劳之“名义宗主”：i4，属斐济王国（P01034）。', X2(REC, 'worldstatesmen_fiji;fijitimes_bau'))

# ------------------------------------------------------------------ D6 a: Chiang Hung recorded
for nen, nzh, s, e, out, rel, en, zh in [
        ('Chiang Hung (Heokam) before the Yuan', '景洪（勐泐）元代以前', 1180, 1292, 'i4', 'P00618',
         TAG_EN + 'S370 D6 a; S128 C064, carried in S146. The Tai Lü kingdom of Chiang Hung founded by Phaya Choeng (1180 in the Chronicle of '
         'Sipsòng Panna, Liew-Herres, Grabowsky and Wichasin 2012), with tributaries from Kengtung to Luang Prabang under Inmueng, until the '
         'Mongol conquest (1290s). Its rulers and dates rest on the later chronicle alone, with no contemporary record before the Yuan '
         '(I4 v1.24: a chronicle list without a contemporary record; as Möng Kawng, X0326): i4.',
         TAG_ZH + 'S370 D6 a；S128 C064，S146转入。帕耶澄所建之傣泐景洪王国（《西双版纳编年史》作1180年，廖—赫雷斯、格拉博夫斯基与维查辛2012年），因勐时属国自景栋至琅勃拉邦，'
         '至蒙古征服（1290年代）。其统治者与年代仅据后出编年史，元以前无同时代记录（I4 v1.24：无同时代记录之编年世系；同孟拱，X0326）：i4。'),
        ('Chiang Hung (Sipsong Panna) under the Yuan, Ming, Qing and Burma', '元明清及缅甸治下之景洪（西双版纳）', 1292, 1950, 'i5_v1', 'P00618',
         TAG_EN + 'S370 D6 a. From the Mongol conquest the rulers of Chiang Hung held the Chinese native office of Cheli (Yuan, the Ming pacification '
         'commission from 1384, the Qing) and were tributaries of Lan Na and, from Bayinnaung\'s conquest (1558), of Burma, whose kings installed '
         'and re-installed them (Sarawan restored by Ava after 1847; the S128 Tai müang reading of V1). The brief autonomy of the early 16th century '
         'is not dated in the sources read. The office ended with the last tusi, Dao Shixun (1950): i5_v1, with Lan Na (P00618) and its successors.',
         TAG_ZH + 'S370 D6 a。自蒙古征服起，景洪统治者任中国车里土司（元、1384年起明之宣慰使司、清），并为兰纳之属国，自莽应龙征服（1558年）起为缅甸属国，'
         '缅王立之复立之（1847年后阿瓦复立召萨拉万；S128泰族勐之V1读法）。16世纪初之短暂自治于所读资料中无年代。土司职至末任刀世勋（1950年）止：i5_v1，属兰纳（P00618）及其后继者。')]:
    d.add_exclusion(name_en=nen, name_zh=nzh, start=s, end=e, region_id=SEA, outcome=out, related_polity_id=rel, reason_en=en, reason_zh=zh,
                    source=REC, start_precision='circa', end_precision='circa' if e == 1292 else '')

# retired exclusion IDs: Chinese reasons and replacements
for x in d.t['retired_ids']:
    if x['id'] == 'X0342':
        x['replaced_by'] = GIRI; x['reason_zh'] = f'C4（S370）D1 a：吉利合I1，增列（{GIRI}）'
    if x['id'] == 'X0362':
        x['replaced_by'] = BUTON; x['reason_zh'] = f'C4（S370）D2 a：布顿至1667年合I1与I2，增列（{BUTON}）'
d._touch('retired_ids')

d.save()
print('S370 done')
