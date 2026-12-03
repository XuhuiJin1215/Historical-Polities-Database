"""S372 — Stage 3 close session C6: the deferred records of G07–G17 (V40) decided.

Scope: the 37 `defer` records of East Europe (G07, 6), South Europe (G11, 3), North Africa (G12, 15), West Africa (G13, 4), East Africa
(G15, 5), South Africa (G16, 3) and South America (G17, 2). X1397 (G14) was already decided in G15 B6 (S328: filter) and is not touched.
Every record ends with an outcome; nothing stays deferred (W12 at the close: where the sources read cannot establish a polity, the record
says so under I4 or I5).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-02-S372-C6.md):
  D1  Sarir (X0851): 'a' added c. 850–c. 1130 (the Christian kingdom of the Avar highlands after it threw off the caliph's tribute; wars
      with Shirvan, Derbent and the Khazars; Magaramov 2007 after the Tarikh al-Bab) | 'b' i4 (rulers known by floruits only).
  D2  Western Numidia (X1198): 'a' added 81–46 and 44–40 BCE (Masinissa II and Arabio) | 'b' i5_v3 (Roman client; Juba's ally).
  D3  Esmeraldas (X1534): 'a' the zambo lordship of the Illescas added c. 1568–1600 (end at the asiento of 1600, in which Sebastián
      de Illescas came to Quito and gave "la paz y obediencia"); the Cartagena palenques stay in the record, i4 | 'b' end c. 1610
      (Barrio de Sepúlveda's mission) or i4 for all.
  D4  Qaid lordships of Sicily (X1063): 'a' i4 (one holder each, no succession; starts 1044 or 1053 unsettled) | 'b' Syracuse and
      Castrogiovanni added under the single-ruler taifa reading (S261 D5).
  D5  Suriname maroons (X1535): 'a' i2_t1 (the paramount chiefs were created by the treaties, which gave the colony their dealings with
      other groups; as S363 R2 a) | 'b' non_polity | 'c' added 1760/1762–1863.
  D6  Maghreb houses with partial lists (X1209 Sfax and Gabès, X1225 the Shabanat of Marrakesh, X1237 the Awlad Muhammad of Fezzan):
      'a' i4 | 'b' added.
  D7  Oral king-lists of the Horn and Namibia (X1424 Garo and Sheka, X1513 Bethanie and the Bondelswarts, X1514 Kwangali): 'a' i4 |
      'b' added from the WorldStatesmen lists.
  D8  Communities without a common government shown (X1239 the Mzab, X1246 the Shaigiya): 'a' non_polity | 'b' i4.
  D9  The other records: outcomes as in the report (§2).
Run from the repo root:  python changes/S372_C6_deferred_G07_G17.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
from nominal_labels import check as nl_check

d = Data('.', session='S372')
DATE = '2026-12-02'
W = 'enwiki'
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
TAG_EN, TAG_ZH = 'C6 (S372): ', 'C6（S372）：'

S = dict(
    RECW=('enwiki_deferred_g07_g17_c6', 'English Wikipedia, "Principality of Nizhny Novgorod-Suzdal", "Sarir", "Chemguys", "Besleney", '
          '"Surkhay II", "Endirey", "Muslim Sicily", "Ibn al-Thumna", "Benavert", "Taifa of Seville", "Republic of Ragusa", "Masinissa II", '
          '"Arabio", "Publius Sittius", "Sulaymanid dynasty", "Banu Jami\'", "Banu Ifran", "Hintata", "Al-Rashid of Morocco", "Fezzan", '
          '"M\'zab", "Kel Ajjer", "Shaigiya tribe", "Kordofan", "Iwellemmedan people", "Kel Adagh", "Daura Emirate", "Wollo Province", '
          '"Kingdom of Garo", "Uukwangali", "Mbukushu", "Gciriku", "Bethanie, Namibia", "Alonso de Illescas", "Benkos Biohó", '
          '"Ndyuka people", "Saramaka" (built-in browser, through the API, S372)', 'https://en.wikipedia.org/wiki/Sarir', ''),
    SRX=('sarir_magaramov_c6', 'Sh. A. Magaramov, "Political relations of the Dagestani rulers with the Shirvanshahs in the 9th–11th centuries", '
         'Vestnik Instituta IAE 2007 no. 1, pp. 8–16 (after the Tarikh al-Bab and Minorsky; read through the web fetch tool, S372)',
         'https://caucasushistory.ru/2618-6772/article/download/847/821',
         'p. 10: in 912 Sarir with Shandan and the Khazars captured the ruler of Shirvan and the emir of al-Bab and released them after three '
         'months; p. 11: in 968 a ruler of Derbent attacked Shabaran with an army drawn mainly from Sarir; p. 12: in 1024 the Shirvanshah '
         'restored Mansur of Derbent with the support of "the ruler of Serir Bukht-Yishu", whose daughter Mansur had married; p. 13: in 1032 '
         'the Saririans and the Alans together took Shamakhi; p. 14: in 1064 the lord of Sarir attacked Derbent and withdrew.'),
    NMX=('numidia_west_c6', 'Cicero, Ad Atticum 15.17 (news of Arabio\'s conquests, 14 June 44 BCE), and Appian, Civil Wars 4.54–56, as cited in '
         'English Wikipedia "Publius Sittius" and "Arabio"; World History Encyclopedia, "The Masaesyli and Massylii of Numidia" (Arabio "the '
         'last king of an independent Numidia", killed in 40 BCE); read through search extracts, S372',
         'https://www.worldhistory.org/article/1196/the-masaesyli-and-massylii-of-numidia/', ''),
    ESX=('esmeraldas_c6', 'C. Beatty Medina, "Caught between rivals: the Spanish-African maroon competition for captive Indian labor in the region of '
         'Esmeraldas", The Americas (Cambridge); J.-P. Tardieu, El negro en la Real Audiencia de Quito (IFEA, OpenEdition), with the text of '
         'the "Asiento hecho con Alonso Sebastián de Illescas, mulato principal de la provincia de las Esmeraldas y Campaz, reduzidos al servicio '
         'del Rey"; an article on the oidor Juan del Barrio Sepúlveda and the Esmeraldas frontier, 1600–1610 (Redalyc); read through search '
         'extracts, S372', 'https://books.openedition.org/ifea/4625',
         'Asiento: Sebastián came down from "mi pueblo y asiento que mis padres y yo y mis hijos emos tenido" to "dar y rrefirmar la paz y '
         'obediencia" at the Audiencia; Barrio Sepúlveda: alliances with maroon and indigenous caciques through gifts, "limited success".'),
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

EE, NA, SAM = 'reg.east_europe', 'reg.north_africa', 'reg.south_america'
ROME, NUMIDIA = 'P00089', 'P00123'
C = lambda g: G(g, 'Ordinary for its era.', '同时代一般水平。')

# ------------------------------------------------------------------ D1 a: Sarir added
SR_SRC = X2(W, S['RECW'][0], SRX)
SR_EN = ('C6 (S372) D1 a; S224 X0851, S217 C063. The Christian kingdom of the Avar highlands of Dagestan, named after the golden throne of its '
         'kings (sahib al-sarir), with its seat at Humraj (perhaps Khunzakh). After Marwan\'s campaign (737–739) it paid the caliph tribute and '
         'sent men to the Arab garrison of Derbent; in the 9th century it threw this off and made its own wars and alliances: with Shandan and '
         'the Khazars it captured the ruler of Shirvan and the emir of al-Bab (912), it fought for and against the emirs of Derbent, raided the '
         'Khazar steppe, married into the royal house of Alania and with the Alans took Shamakhi (1032) (Magaramov after the Tarikh al-Bab). '
         'A Muslim coalition and internal strife broke it up in the early 12th century; the Avar nutsals later ruled from Khunzakh. The start '
         'is set at the end of the caliph\'s tribute (mid-9th century) and the end at its break-up, both approximate. Nominal start: 737 (the '
         'kingdom submitted to Marwan with its own kings; al-Masudi and the Avar tradition place its founding under the Sasanians). Evidence '
         'tier A (I4 v1.24): first contemporary record c. 903 (Ibn Rusta), then al-Masudi (943) and the Tarikh al-Bab (to 1075). Rulers are '
         'known by floruits only (Abuhosro and Khosro in the 8th century are before the start).')
SR_ZH = ('C6（S372）D1 a；S224 X0851，S217 C063。达吉斯坦阿瓦尔高地之基督教王国，以其王之金宝座（宝座之主）得名，驻胡姆拉吉（或即洪扎赫）。'
         '马尔万之役（737—739年）后向哈里发纳贡，并遣兵入杰尔宾特之阿拉伯戍军；9世纪摆脱之，自行作战结盟：与尚丹及可萨俘希尔万之主与巴布埃米尔（912年），'
         '为杰尔宾特埃米尔或助或攻，袭掠可萨草原，与阿兰王室联姻，并与阿兰人共取沙马基（1032年）（马加拉莫夫据《巴布史》）。'
         '12世纪初为穆斯林联盟与内乱所瓦解；其后阿瓦尔努察尔据洪扎赫而治。起点定于摆脱哈里发贡赋（9世纪中叶），终点定于瓦解，皆为约数。'
         '名义起始：737年（该国自有国王而臣服马尔万；马苏第与阿瓦尔传说置其建国于萨珊时代）。证据等级A（I4 v1.24）：最早同时代记载为约903年（伊本·鲁斯塔），'
         '继以马苏第（943年）与《巴布史》（至1075年）。诸王仅知活动年代（8世纪之阿布霍斯罗与霍斯罗在起点之前）。')
check_notes(SR_EN, SR_ZH)
SARIR = d.add_polity(
    fields={'name_en': 'Sarir', 'name_zh': '萨利尔', 'region_id': EE, 'present_day_codes': 'RUS', 'founder_en': '', 'founder_zh': '',
            'evidence_tier': 'A', 'wikidata': 'Q1965778', 'enwiki': 'Sarir'},
    spans=[{'start': 850, 'end': 1130, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': DP, 'source': SR_SRC,
            'note_en': SR_EN, 'note_zh': SR_ZH}],
    phases=[{'start': 850, 'end': 912, 'name_en': 'Breaking free of the caliph', 'name_zh': '摆脱哈里发',
             'note_en': 'From the end of the caliph\'s tribute and of the levies for Derbent (mid-9th century): the kingdom\'s claims over Gumik, '
                        'Filan and parts of Arran and its wars with the emirs of Derbent and Shirvan, until the campaign of 912.',
             'note_zh': '自摆脱哈里发贡赋及杰尔宾特兵役（9世纪中叶）起：该国对古米克、菲兰及阿兰部分地区之宣称，与杰尔宾特及希尔万埃米尔之战，至912年之役止。'},
            {'start': 912, 'end': 1032, 'name_en': 'Wars and alliances with Derbent and Shirvan', 'name_zh': '与杰尔宾特及希尔万之战和',
             'note_en': 'From the capture of the ruler of Shirvan and the emir of al-Bab with Shandan and the Khazars (912): Sarir\'s army in Derbent\'s '
                        'service (968), raids into the steppe after Khazaria\'s fall, Bukht-Yishu\'s daughter married to Mansur of Derbent and his '
                        'restoration (1024), until the taking of Shamakhi (1032).',
             'note_zh': '自偕尚丹与可萨俘希尔万之主与巴布埃米尔（912年）起：萨利尔军为杰尔宾特效力（968年），可萨覆亡后袭掠草原，布赫特—伊肖之女嫁杰尔宾特之曼苏尔并助其复位（1024年），至取沙马基（1032年）止。'},
            {'start': 1032, 'end': 1130, 'name_en': 'The Alan alliance and the break-up', 'name_zh': '阿兰同盟与瓦解',
             'note_en': 'From the taking of Shamakhi with the Alans (1032): mediation at Derbent (1055), the failed attack on Derbent (1064), Takhu, '
                        'the Muslim powers\' league against Sarir and its internal strife, until its break-up in the early 12th century.',
             'note_zh': '自偕阿兰取沙马基（1032年）起：调停杰尔宾特（1055年），攻杰尔宾特失利（1064年），塔胡，穆斯林诸国结盟对付萨利尔及其内乱，至12世纪初瓦解止。'}],
    ratings={}, source=SR_SRC, reason_en='C6 (S372) D1 a: X0851 decided; Sarir passes I1–I4 from its break with the caliph')
for attr_, val, role, prim, nen, nzh, cert in [
        ('ethnic_group', 'eth.caucasian_avar', 'majority', T, 'The Avar highlanders', '阿瓦尔高地居民', PB),
        ('language', 'lang.avar', 'predominant', T, 'Avar, the language of the highlands', '阿瓦尔语，高地之语言', PB),
        ('religion', 'rel.eastern_orthodoxy', 'official', T, 'Christianity of the king and his fortress, from Georgia (al-Masudi: the countryside pagan)',
         '国王及其要塞之基督教，传自格鲁吉亚（马苏第：乡间信异教）', PB),
        ('capital', 'place.khunzakh', 'seat', T, 'Humraj, tentatively identified with Khunzakh', '胡姆拉吉，暂定为洪扎赫', DP),
        ('government_type', 'gov.mon', '', T, 'Hereditary kings of the throne', '世袭之宝座之王', PB)]:
    d.add_attribute(SARIR, attr_, val, role, source=SR_SRC, start=850, end=1130, start_precision='circa', end_precision='circa',
                    is_primary=prim, certainty=cert, note_en=nen, note_zh=nzh)
for en, zh, s, e, src, nen, nzh in [
        ('Bukht-Yishu I', '布赫特—伊肖一世', 903, 903, X2(W, S['RECW'][0]), 'Floruit c. 903 (enwiki list)', '约903年在位（英文维基列表）'),
        ('Bukht-Yishu II', '布赫特—伊肖二世', 1008, 1025, SR_SRC, 'Floruit 1008 (a silver plate from a Georgian monastery) to 1025; Magaramov: '
         '"the ruler of Serir Bukht-Yishu" in 1024', '1008年（格鲁吉亚修道院之银盘）至1025年在位；马加拉莫夫：1024年之“萨利尔统治者布赫特—伊肖”'),
        ('Takhu', '塔胡', 1065, 1065, X2(W, S['RECW'][0]), 'Floruit c. 1065 (enwiki list)', '约1065年在位（英文维基列表）')]:
    d.add_ruler(SARIR, role='monarch', title_id='title.king', name_en=en, name_zh=zh, start=s, end=e, start_precision='floruit',
                end_precision='floruit', source=src, certainty=DP, note_en=nen, note_zh=nzh, reason='C6 (S372) D1 a: Sarir added')
for scope, y in ((SARIR + '-01', 880), (SARIR + '-02', 1000), (SARIR + '-03', 1080)):
    measures(scope, 15, 0.15, y, 'Area: about 15 thousand km² (the Avar highlands round Khunzakh; claims over Gumik and Filan not counted; no '
             'Cliopatria layer). Population: about 150 thousand (no count; order of magnitude).',
             '面积：约15千平方公里（洪扎赫周边之阿瓦尔高地；对古米克与菲兰之宣称不计；无Cliopatria图层）。人口：约15万（无统计；数量级）。', SR_SRC)
rate_new(SARIR + '-01', {'econ': C('C'), 'mil': G('C', 'A mountain kingdom fighting its neighbours.', '与邻邦交战之山地王国。'),
                         'cult': G('C', 'A Christian court with Sasanian royal claims.', '自称萨珊王统之基督教宫廷。'), 'tech': C('C'),
                         'gov': G('C', 'Hereditary kings over mountain communities.', '统治山地村社之世袭国王。'), 'soc': C('C')})
rate_new(SARIR + '-02', {'econ': C('C'), 'mil': G('B', 'Captured the rulers of Shirvan and al-Bab (912) and arbitrated Derbent\'s successions: notable in its region and era.',
                                                    '俘希尔万与巴布之主（912年），并左右杰尔宾特之继承：同时代该地区中显著。'),
                         'cult': G('C', 'The Datuna church and Christian monuments of Avaria.', '达图纳教堂与阿瓦尔之基督教遗迹。'), 'tech': C('C'),
                         'gov': G('C', 'Hereditary kings over mountain communities.', '统治山地村社之世袭国王。'), 'soc': C('C')})
rate_new(SARIR + '-03', {'econ': C('C'), 'mil': G('C', 'Took Shamakhi with the Alans (1032), then repulsed at Derbent (1064).', '偕阿兰取沙马基（1032年），后败退于杰尔宾特（1064年）。'),
                         'cult': C('C'), 'tech': C('C'), 'gov': G('C', 'Internal strife before the break-up.', '瓦解前之内乱。'), 'soc': C('C')})
d.delete_rating(SARIR, reason='C6 (S372): every phase graded (v1.35 §9)', source=SR_SRC)
d.add_event(name_en='Sarir and the Alans take Shamakhi', name_zh='萨利尔与阿兰取沙马基', type='evt.invasion', start=1032, certainty=PB, source=SR_SRC,
            note_en='Under an agreement, the Saririans and the Alans attacked Shirvan together and took its capital Shamakhi by force (Magaramov '
                    'after the Tarikh al-Bab).',
            note_zh='萨利尔人与阿兰人依约共攻希尔万，以武力取其都城沙马基（马加拉莫夫据《巴布史》）。',
            links=[(SARIR, 'party', 'phase'), ('P02005', 'party', ''), ('P00353', 'affected', '')])
d.add_event(name_en='Sarir captures the rulers of Shirvan and al-Bab', name_zh='萨利尔俘希尔万与巴布之主', type='evt.battle', start=912, certainty=PB,
            source=SR_SRC,
            note_en='Sarir, Shandan and the Khazars defeated the forces of Shirvan and Derbent, took Ali ibn Haytham of Shirvan and the emir of '
                    'al-Bab prisoner with about 10,000 Muslims and divided the captives; Sarir released its share after three months without '
                    'ransom (Magaramov after the Tarikh al-Bab).',
            note_zh='萨利尔、尚丹与可萨击败希尔万与杰尔宾特之军，俘希尔万之阿里·伊本·海塞姆与巴布埃米尔及约一万穆斯林并瓜分之；萨利尔三月后未索赎金而释其所得之俘'
                    '（马加拉莫夫据《巴布史》）。',
            links=[(SARIR, 'party', 'phase'), ('P00280', 'party', ''), ('P00353', 'affected', '')])
d.delete_exclusion('X0851', reason=f'C6 (S372) D1 a: Sarir passes I1–I4 from its break with the caliph and is added ({SARIR})', source=SR_SRC)

# ------------------------------------------------------------------ D2 a: Western Numidia added
WN_SRC = X2(W, S['RECW'][0], NMX)
WN_EN1 = ('C6 (S372) D2 a; S288 X1198. The smaller western Numidian kingdom between the Sava and the Ampsaga (the Petite Kabylie), with its '
          'seat perhaps at Cirta. Gauda divided Numidia between Hiempsal II and Masteabar (88 BCE); Pompey restored Hiempsal and "established" '
          'Masinissa II (81), which Roman writers read as recognition of two kingdoms. Masinissa ruled his own kingdom beside Juba I of eastern '
          'Numidia, his cousin, and took the Pompeian side in the civil war; Caesar\'s allies Bocchus II and Sittius conquered it after Thapsus '
          '(46) and divided it. Nominal start: 88 BCE (Gauda\'s division; Masteabar is known from one inscription). Evidence tier A (I4 v1.24): '
          'first contemporary record 46 BCE (the Bellum Africum); Cicero names Arabio in 44.')
WN_ZH1 = ('C6（S372）D2 a；S288 X1198。萨瓦河与安普萨加河之间（小卡比利亚）较小之努米底亚西部王国，或驻瑟尔塔。高达将努米底亚分予西耶普萨二世与马斯特阿巴尔（前88年）；'
          '庞培复立西耶普萨，并“立”马西尼萨二世（前81年），罗马作者视之为对两国之承认。马西尼萨与其堂兄弟、努米底亚东部之尤巴一世并立，自治其国，'
          '内战中站在庞培一方；塔普苏斯之战（前46年）后为凯撒之盟友博库斯二世与西提乌斯所征服并瓜分。名义起始：前88年（高达之分国；马斯特阿巴尔仅见于一铭文）。'
          '证据等级A（I4 v1.24）：最早同时代记载为前46年（《阿非利加战记》）；西塞罗于前44年提及阿拉比奥。')
WN_EN2 = ('After a gap (46–44 BCE: Bocchus II and Sittius held the kingdom), Arabio, Masinissa\'s son, returned from Spain with Pompeian-trained men, '
          'drove out Bocchus, had Sittius killed and recovered his father\'s kingdom (44; Cicero, Ad Atticum 15.17). He sided with the governor of '
          'Africa Nova, Titus Sextius, against Cornificius (42), was driven out by Fango and killed by Sextius (40); western Numidia was then joined '
          'to the Roman province.')
WN_ZH2 = ('经中断（前46—前44年：博库斯二世与西提乌斯据其国）后，马西尼萨之子阿拉比奥率在西班牙受庞培派训练之兵归来，逐博库斯，设计杀西提乌斯，复其父之国'
          '（前44年；西塞罗《致阿提库斯书》15.17）。其助新阿非利加总督提图斯·塞克斯提乌斯攻科尔尼菲基乌斯（前42年），后为凡戈所逐，并为塞克斯提乌斯所杀（前40年）；'
          '努米底亚西部遂并入罗马行省。')
check_notes(WN_EN1, WN_ZH1); check_notes(WN_EN2, WN_ZH2)
WNUM = d.add_polity(
    fields={'name_en': 'Western Numidian Kingdom', 'name_zh': '努米底亚西部王国', 'region_id': NA, 'present_day_codes': 'DZA',
            'founder_en': 'Masinissa II', 'founder_zh': '马西尼萨二世', 'evidence_tier': 'A', 'wikidata': '', 'enwiki': ''},
    spans=[{'start': -81, 'end': -46, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': PB, 'source': WN_SRC,
            'note_en': WN_EN1, 'note_zh': WN_ZH1},
           {'start': -44, 'end': -40, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': PB, 'source': WN_SRC,
            'note_en': WN_EN2, 'note_zh': WN_ZH2}],
    phases=[{'start': -81, 'end': -46, 'name_en': 'Masinissa II', 'name_zh': '马西尼萨二世',
             'note_en': 'From Pompey\'s settlement of Numidia (81 BCE), through Masinissa\'s alliance with Juba I and the Pompeians, to Thapsus and '
                        'the conquest by Bocchus and Sittius (46).',
             'note_zh': '自庞培安排努米底亚（前81年）起，历马西尼萨与尤巴一世及庞培派之同盟，至塔普苏斯之战及博库斯与西提乌斯之征服（前46年）止。'},
            {'start': -44, 'end': -40, 'name_en': 'Arabio', 'name_zh': '阿拉比奥',
             'note_en': 'Short phase: the restored kingdom is the polity\'s second span (V25). From Arabio\'s return (44 BCE) to his death (40).',
             'note_zh': '短阶段：复国为该政权之第二时段（V25）。自阿拉比奥归来（前44年）至其死（前40年）。'}],
    ratings={}, source=WN_SRC, reason_en='C6 (S372) D2 a: X1198 decided; the western kingdom passes I1–I4 under Masinissa II and Arabio')
for s0, e0 in ((-81, -46), (-44, -40)):
    for attr_, val, role, prim0, nen, nzh, cert in [
            ('ethnic_group', 'eth.berber', 'ruling', T, 'The Massylian royal house and the Numidians', '马西利王族与努米底亚人', CT),
            ('language', 'lang.numidian', 'predominant', T, 'Numidian', '努米底亚语', PB),
            ('language', 'lang.punic', 'official', F, 'Punic, the written language of the Numidian courts', '布匿语，努米底亚诸宫廷之书面语', PB),
            ('religion', 'rel.traditional_berber_religion', 'official', T, 'Numidian religion', '努米底亚宗教', PB),
            ('capital', 'place.cirta', 'seat', T, 'Cirta (enwiki; perhaps Juba\'s, Arabio article)', '瑟尔塔（英文维基；阿拉比奥条目谓或属尤巴）', DP),
            ('government_type', 'gov.mon', '', T, 'Hereditary kings of the house of Masinissa', '马西尼萨家族之世袭国王', CT)]:
        prim = prim0 if s0 == -81 else F
        d.add_attribute(WNUM, attr_, val, role, source=WN_SRC, start=s0, end=e0, is_primary=prim, certainty=cert, note_en=nen, note_zh=nzh)
for en, zh, s, e, nen, nzh in [
        ('Masinissa II', '马西尼萨二世', -81, -46, 'Established by Pompey (81 BCE); fate after Thapsus unknown', '庞培所立（前81年）；塔普苏斯之战后下落不明'),
        ('Arabio', '阿拉比奥', -44, -40, 'Son of Masinissa II (Appian); killed by Titus Sextius (40 BCE)', '马西尼萨二世之子（阿庇安）；为提图斯·塞克斯提乌斯所杀（前40年）')]:
    d.add_ruler(WNUM, role='monarch', title_id='title.king', name_en=en, name_zh=zh, start=s, end=e, start_precision='circa',
                end_precision='circa', source=WN_SRC, certainty=PB, note_en=nen, note_zh=nzh, reason='C6 (S372) D2 a: western Numidia added')
d.add_relation(WNUM, NUMIDIA, 'split_from', start=-81, certainty=PB, source=WN_SRC,
               note_en='Gauda\'s division (88 BCE), confirmed by Pompey\'s settlement (81)', note_zh='高达之分国（前88年），经庞培之安排确认（前81年）')
d.add_relation(WNUM, ROME, 'merged_into', start=-40, certainty=PB, source=WN_SRC,
               note_en='Joined to the province of Africa Nova after Arabio\'s death', note_zh='阿拉比奥死后并入新阿非利加行省')
for scope, y, a, p, pz in ((WNUM + '-01', -60, 22, 0.3, '30'), (WNUM + '-02', -42, 18, 0.25, '25')):
    measures(scope, a, p, y, f'Area: about {a} thousand km² (between the Sava and the Ampsaga; Cirta perhaps not included; no Cliopatria layer). '
             f'Population: about {int(p * 1000)} thousand (no count; order of magnitude). V29: checked (a coincidence of round estimates).',
             f'面积：约{a}千平方公里（萨瓦河与安普萨加河之间；或不含瑟尔塔；无Cliopatria图层）。人口：约{pz}万（无统计；数量级）。V29：已核（约数巧合）。', WN_SRC)
for scope, mil in ((WNUM + '-01', G('C', 'A small kingdom fighting beside Juba I.', '与尤巴一世并肩作战之小国。')),
                   (WNUM + '-02', G('C', 'Recovered the kingdom with a trained force, then lost it.', '以训练之兵复国，后又失之。'))):
    rate_new(scope, {'econ': C('C'), 'mil': mil, 'cult': G('C', 'A Numidian court using Punic.', '使用布匿语之努米底亚宫廷。'), 'tech': C('C'),
                     'gov': G('C', 'Hereditary kingship as a Roman client.', '作为罗马附庸之世袭王权。'), 'soc': C('C')})
d.delete_rating(WNUM, reason='C6 (S372): every phase graded (v1.35 §9)', source=WN_SRC)
d.link_event('E04739', WNUM, 'party', '', source=WN_SRC)
d.link_event('E06083', WNUM, 'party', 'end', source=WN_SRC)
d.add_event(name_en='Annexation of western Numidia', name_zh='努米底亚西部之并入', type='evt.annexation', start=-40, certainty=PB, place_id='place.cirta',
            source=WN_SRC,
            note_en='Fango drove Arabio out of his kingdom; Titus Sextius, whom he had joined, had him killed, and western Numidia was joined to '
                    'the Roman province of Africa Nova.',
            note_zh='凡戈逐阿拉比奥出其国；其所投奔之提图斯·塞克斯提乌斯将其杀害，努米底亚西部遂并入罗马新阿非利加行省。',
            links=[(WNUM, 'affected', 'end'), (ROME, 'party', '')])
d.delete_exclusion('X1198', reason=f'C6 (S372) D2 a: the western Numidian kingdom passes I1–I4 and is added ({WNUM})', source=WN_SRC)

# ------------------------------------------------------------------ D3 a: Esmeraldas added
ES_SRC = X2(W, S['RECW'][0], ESX)
ES_EN = ('C6 (S372) D3 a; S346 X1534, S345 C015. The zambo lordship of the Illescas on the Esmeraldas coast. Africans who escaped from a '
         'ship wrecked in San Mateo Bay (1553) allied with and subjugated the Nigua and other native communities; Alonso de Illescas became '
         'their leader in the late 1560s, beat a rival maroon band (the Mangaches) and the expedition of Martín de Carranza, refused the '
         'Audiencia\'s offer to make him governor (1577) and the grant to Rodrigo de Ribadeneyra (1586), and ruled with his sons Sebastián and '
         'Antonio (Beatty Medina: a polity of its own beyond Spanish control). Ends 1600 (R3 a, S345): Sebastián came down to Quito, made the '
         'asiento by which the Illescas were "reduzidos al servicio del Rey" and gave "la paz y obediencia"; the Audiencia then sent its oidor '
         'Barrio de Sepúlveda to settle the province through the caciques (1600–1610), with limited success. Nominal end: 1650 (the Illescas '
         'family led the Esmeraldas zambos under the Audiencia for at least two more generations; approximate). Evidence tier A (I4 v1.24): '
         'first contemporary record 1577 (the Audiencia\'s provision), then Illescas\'s letter of 1586.')
ES_ZH = ('C6（S372）D3 a；S346 X1534，S345 C015。埃斯梅拉达斯海岸伊列斯卡斯家族之赞博领地。1553年于圣马特奥湾失事船上出逃之非洲人与尼瓜等原住民村社结盟并征服之；'
         '阿隆索·德·伊列斯卡斯于1560年代末成为其首领，击败另一支逃奴（曼加切人）及马丁·德·卡兰萨之远征，拒绝检审庭授其总督之议（1577年）与授予罗德里戈·德·里瓦德内伊拉之特许（1586年），'
         '并与其子塞巴斯蒂安及安东尼奥共治（贝蒂·梅迪纳：西班牙控制之外之自主政权）。1600年终（R3 a，S345）：塞巴斯蒂安下至基多，订立协议，伊列斯卡斯家族由此“归顺国王”，'
         '并奉上“和平与服从”；检审庭随即遣法官巴里奥·德·塞普尔韦达经诸酋长经营该省（1600—1610年），成效有限。'
         '名义终止：1650年（伊列斯卡斯家族于检审庭之下至少再领导埃斯梅拉达斯赞博人两代；约数）。证据等级A（I4 v1.24）：最早同时代记载为1577年（检审庭之令），继以1586年伊列斯卡斯之信。')
check_notes(ES_EN, ES_ZH)
ESM = d.add_polity(
    fields={'name_en': 'Zambo Lordship of Esmeraldas', 'name_zh': '埃斯梅拉达斯赞博领地', 'region_id': SAM, 'present_day_codes': 'ECU',
            'founder_en': 'Alonso de Illescas', 'founder_zh': '阿隆索·德·伊列斯卡斯', 'evidence_tier': 'A', 'wikidata': '', 'enwiki': ''},
    spans=[{'start': 1568, 'end': 1600, 'start_precision': 'circa', 'end_precision': 'exact', 'certainty': DP, 'source': ES_SRC,
            'note_en': ES_EN, 'note_zh': ES_ZH}],
    phases=[{'start': 1568, 'end': 1600, 'name_en': 'Alonso de Illescas and his sons', 'name_zh': '阿隆索·德·伊列斯卡斯及其诸子',
             'note_en': 'From Illescas\'s leadership (late 1560s): the alliances and wars with the Nigua and Campaz, the Audiencia\'s missions '
                        '(Cabello Balboa, Espinosa) and the Ribadeneyra grant, until Sebastián\'s asiento at Quito (1600).',
             'note_zh': '自伊列斯卡斯为首领（1560年代末）起：与尼瓜人及坎帕斯人之结盟与战争，检审庭之使团（卡贝略·巴尔沃亚、埃斯皮诺萨）与里瓦德内伊拉之特许，至塞巴斯蒂安于基多订约（1600年）止。'}],
    ratings={}, source=ES_SRC, reason_en='C6 (S372) D3 a: X1534 decided for Esmeraldas; the Illescas lordship passes I1–I4 (R3 a), c. 1568–1600')
for attr_, val, role, prim, nen, nzh, cert in [
        ('language', 'lang.spanish', 'major', T, 'Spanish, spoken by Illescas and in his dealings with the Audiencia', '伊列斯卡斯所说并用于与检审庭往来之西班牙语', DP),
        ('religion', 'rel.catholicism', 'major', T, 'Catholic practice of the Illescas household (the friar Espinosa at Illescas\'s request)',
         '伊列斯卡斯家族之天主教（应其请而来之埃斯皮诺萨修士）', DP),
        ('religion', 'rel.american_indigenous', 'major', F, 'The religions of the Nigua and Campaz communities', '尼瓜与坎帕斯村社之宗教', DP),
        ('government_type', 'gov.mon', '', T, 'A hereditary maroon chieftainship (the sons succeeded)', '世袭之逃奴首领制（由诸子继承）', PB)]:
    d.add_attribute(ESM, attr_, val, role, source=ES_SRC, start=1568, end=1600, start_precision='circa', is_primary=prim, certainty=cert,
                    note_en=nen, note_zh=nzh)
for en, zh, s, e, ep, nen, nzh in [
        ('Alonso de Illescas', '阿隆索·德·伊列斯卡斯', 1568, 1590, 'circa', 'Leader from the late 1560s; no record after the 1590s, died between 1587 and 1596 (enwiki)',
         '1560年代末起为首领；1590年代后无记载，卒于1587至1596年间（英文维基）'),
        ('Sebastián de Illescas', '塞巴斯蒂安·德·伊列斯卡斯', 1590, 1600, 'exact', 'Alonso Sebastián, the son; leader "by 1600", made the asiento at Quito (1600)',
         '阿隆索·塞巴斯蒂安，其子；“至1600年”为首领，于基多订约（1600年）')]:
    d.add_ruler(ESM, role='monarch', title_id='title.chieftain', name_en=en, name_zh=zh, start=s, end=e, start_precision='circa',
                end_precision=ep, source=ES_SRC, certainty=DP, note_en=nen, note_zh=nzh, reason='C6 (S372) D3 a: Esmeraldas added')
measures(ESM + '-01', 10, 0.01, 1585, 'Area: about 10 thousand km² (the coast and rivers of Esmeraldas from San Mateo Bay; no Cliopatria layer). '
         'Population: about 10 thousand (the maroon households with their native subjects and allies; order of magnitude).',
         '面积：约10千平方公里（自圣马特奥湾起之埃斯梅拉达斯海岸与河流；无Cliopatria图层）。人口：约1万（逃奴家户及其原住民属民与盟友；数量级）。', ES_SRC)
rate_new(ESM + '-01', {'econ': C('C'), 'mil': G('C', 'Held off Spanish expeditions and rival bands in difficult country.', '于险地拒西班牙远征与敌对逃奴。'),
                       'cult': G('C', 'A new zambo society of African, native and Spanish elements.', '融合非洲、原住民与西班牙成分之新赞博社会。'),
                       'tech': C('C'), 'gov': G('C', 'A chieftain and his sons over allied and subject communities.', '首领及其诸子统领盟友与属民村社。'),
                       'soc': G('C', 'Freed Africans ruling subject native communities.', '获自由之非洲人统治原住民属民村社。')})
d.delete_rating(ESM, reason='C6 (S372): every phase graded (v1.35 §9)', source=ES_SRC)
d.add_event(name_en='Asiento of Esmeraldas', name_zh='埃斯梅拉达斯协议', type='evt.treaty', start=1600, certainty=PB, source=ES_SRC,
            note_en='Sebastián de Illescas, "mulato principal" of Esmeraldas and Campaz, came to Quito with the captain Francisco de Arobe and made '
                    'an asiento with the Audiencia, receiving a pardon for himself and his people and giving the king peace and obedience.',
            note_zh='埃斯梅拉达斯与坎帕斯之“首要穆拉托人”塞巴斯蒂安·德·伊列斯卡斯偕首领弗朗西斯科·德·阿罗贝至基多，与检审庭订约，为其本人及部众获赦，并向国王奉上和平与服从。',
            links=[(ESM, 'party', 'end')])
d.set_exclusion('X1534', source=X2(W, S['RECW'][0], ESX), name_en='Maroon palenques of the Cartagena coast (Benkos Biohó\'s La Matuna, 1599–1619, '
                'and the later palenques of the Montes de María to San Basilio, 1713)',
                name_zh='卡塔赫纳海岸诸逃奴寨（本科斯·比奥霍之拉马图纳，1599—1619年，及其后蒙特斯德马里亚诸寨至圣巴西里奥，1713年）',
                start='1599', start_precision='circa', end='1713', outcome='i4', related_polity_id='',
                reason_en=TAG_EN + 'S372 D3 a; the Esmeraldas lordship in this record is added (' + ESM + '). Benkos Biohó, "king of Arcabuco", '
                'is "semi-legendary" in the sources read: the treaty of 1605 (ratified 1612) and his capture (1619) are dated, but his rule and any '
                'successor rest on later writing (enwiki; Navarrete not read), and the later palenques were under captains such as Domingo Padilla '
                'until San Basilio\'s entente of 1713: I4 not met for two successive rulers. (b: La Matuna added 1599–1619.)',
                reason_zh=TAG_ZH + 'S372 D3 a；本记录中之埃斯梅拉达斯领地已增列（' + ESM + '）。“阿尔卡武科之王”本科斯·比奥霍于所读资料中为“半传说人物”：'
                '1605年条约（1612年批准）与其被捕（1619年）有年代，然其统治及任何继承者皆据后世记述（英文维基；纳瓦雷特未读），其后诸寨由多明戈·帕迪利亚等首领统领，'
                '至圣巴西里奥1713年之协议：两代相继统治者不合I4。（b：拉马图纳1599—1619年列入。）',
                reason='C6 (S372) D3 a: record narrowed to the Cartagena palenques')

# ------------------------------------------------------------------ the records decided (D4–D9)
def rec(xid, outcome, related, en, zh, src=None, **kw):
    d.set_exclusion(xid, source=src or X2(W, S['RECW'][0]), outcome=outcome, related_polity_id=related, reason_en=TAG_EN + en,
                    reason_zh=TAG_ZH + zh, reason='C6 (S372): deferred record decided', **kw)

# G07 East Europe
rec('X0834', 'i4', 'P00643',
    'Daniil Borisovich\'s second reign in Nizhny Novgorod (c. 1423–1429) rests on coins and one Horde patent read in a secondary note, and the '
    'return of Fyodor and Vasily Yurievich with Shemyaka (1446–1447) lasted under a year; enwiki ("Principality of Nizhny Novgorod-Suzdal") '
    'records only Daniil\'s restoration of 1409–1415, already in the data: I4 not met for the 1420s (no dated chronicle account read), and '
    'the 1446–1447 return fails I3.',
    '达尼尔·鲍里索维奇于下诺夫哥罗德之第二次统治（约1423—1429年）仅据钱币及二手记述所引之一份汗国敕书，费奥多尔与瓦西里·尤里耶维奇偕舍米亚卡之归来（1446—1447年）不足一年；'
    '英文维基（“下诺夫哥罗德—苏兹达尔公国”）仅载已入数据之1409—1415年达尼尔复辟：1420年代不合I4（未读到有纪年之编年史记载），1446—1447年之归来不合I3。')
rec('X0852', 'i4', 'P02025',
    'The western Circassian tribes under the Boletoqo and Qanoqo houses (Chemguy, Besleney, Hatuqay, Bzhedug, Zhaney, Yegeruqay, Mamkhegh) are '
    'described in enwiki as tribes without a dated succession of princes; Jembulat Bolotoko\'s own peace with Russia (1829) is one act of one '
    'prince (Khotko and Kagazezhev not read): I4 not met.',
    '博列托科与卡诺科家族统领下之西切尔克斯诸部（切姆圭、别斯列涅伊、哈图卡伊、布热杜格、扎涅伊、叶格鲁卡伊、马姆赫格），英文维基仅述为部落，无诸公有年代之世系；'
    '扎姆布拉特·博洛托科自与俄国议和（1829年）仅为一公之一举（霍特科与卡加泽热夫未读）：不合I4。')
rec('X0855', 'i4', 'P02017',
    'The Tabasaran maysums and qadis have partly dated lists in ruwiki only (Akmaysum-khan 1587–1626, then poorly dated successors), and the hold '
    'of the Kaitag, Derbent and Quba overlords cannot be dated from them (Ramazanov and Shikhsaidov not read): I4 not met for a dated succession.',
    '塔巴萨兰之迈苏姆与卡迪仅俄文维基有部分纪年之名单（阿克迈苏姆汗1587—1626年，其后诸继承者年代不详），凯塔格、杰尔宾特与库巴宗主之控制亦无从据以系年'
    '（拉马扎诺夫与希赫赛多夫未读）：有年代之继承不合I4。')
rec('X0859', 'i1', 'P01976',
    'Hasan Aga, a son of Fath-Ali Khan, held Derbent against his brother Shaykh Ali Khan of Quba in 1796–1797 and, installed by Surkhay II, the '
    'utsmi and the Tabasaran qadi, in 1800–1802, until his death returned the town to Quba (enwiki "Surkhay II"). He held part of the Quba realm '
    'in a family war for about two years with no succession of his own and his neighbours\' backing (the S284 R3 a reading of divisions within a '
    'reigning house): i1, inside the Quba Khanate.',
    '法特赫—阿里汗之子哈桑·阿加于1796—1797年与其兄库巴之谢赫·阿里汗争据杰尔宾特，1800—1802年由苏尔海二世、乌兹米与塔巴萨兰卡迪所立，至其死后城归库巴（英文维基“苏尔海二世”）。'
    '其于家族战争中据库巴之一部约两年，无自身之继承，赖邻邦扶持（依S284 R3 a对统治家族内部分裂之读法）：i1，属库巴汗国之内。')
rec('X0860', 'i5_v3', 'P02016',
    'The Kumyk domains of Endirey, Kostek, Aksay, Buynak and Kazanishche were held by branches of the shamkhals\' house; Sultan-Mut\'s victory at '
    'Karaman (1605) and the Endirey raids on the Terek forts were fought in the shamkhalate\'s wars with Russia, and no treaty or war of the '
    'branches on their own account is dated in the sources read (enwiki "Endirey"; Kusheva and Kandaurov not read): i5_v3 with the Shamkhalate.',
    '恩迪雷、科斯捷克、阿克赛、布伊纳克与卡扎尼谢之库梅克领地为沙姆哈尔家族诸支所据；苏丹—穆特于卡拉曼之胜（1605年）及恩迪雷对捷列克诸堡之袭掠，皆属沙姆哈尔国对俄之战，'
    '所读资料未见诸支自行订约或作战之年代（英文维基“恩迪雷”；库舍娃与坎道罗夫未读）：i5_v3，属沙姆哈尔国。')
# G11 South Europe
rec('X1063', 'i4', 'P02135',
    'S372 D4 a. The qaid lordships of Sicily (Ibn Mankut at Trapani and Mazara, Ibn al-Hawwas at Agrigento and Castrogiovanni, Ibn al-Maklati at '
    'Catania, Ibn al-Thumna at Syracuse; later Ayyub, Ibn al-Ba\'ba\'s Palermo, Hammud at Castrogiovanni to 1087 and Ibn Abbad at Syracuse to '
    '1086) each had one holder without a succession of his own: Ayyub was a Zirid prince, Hammud and Ibn Abbad are not shown as heirs of '
    'Ibn al-Hawwas or Ibn al-Thumna, and the devolution is dated 1044 in enwiki against the emirate\'s end in 1053 in the data. The taifas '
    'added by S261 D5 had their own dynasties: I4 not met for these. (b: Syracuse c. 1053–1062 and 1071–1086 and Castrogiovanni c. 1053–1087 '
    'added under the single-ruler taifa reading.)',
    'S372 D4 a。西西里诸卡伊德领地（特拉帕尼与马扎拉之伊本·曼库特，阿格里真托与卡斯特罗焦瓦尼之伊本·哈瓦斯，卡塔尼亚之伊本·马克拉提，叙拉古之伊本·苏姆纳；'
    '其后之阿尤布、伊本·巴卜巴之巴勒莫、至1087年之卡斯特罗焦瓦尼的哈穆德与至1086年之叙拉古的伊本·阿巴德）各仅一位持有者，无自身之继承：阿尤布为齐里王子，'
    '哈穆德与伊本·阿巴德未见为伊本·哈瓦斯或伊本·苏姆纳之继承者，英文维基定其分立于1044年，而数据中埃米尔国终于1053年。S261 D5所增之泰法皆有自身王朝：'
    '此诸领地不合I4。（b：依单一统治者泰法读法增列叙拉古约1053—1062年与1071—1086年、卡斯特罗焦瓦尼约1053—1087年。）')
rec('X1092', 'i4', 'P00513',
    'Seville between 1234 and 1248 recognised Ibn Hud, the Almohad caliph al-Rashid and the Hafsids in turn; who governed the city between these '
    'recognitions (a council of notables, al-Baji\'s faction) and for how long is not dated in the sources read (enwiki "Taifa of Seville" '
    'covers the 11th century; DBE "al-Rashid"): I4 not met for a government of its own.',
    '1234至1248年间塞维利亚先后承认伊本·胡德、穆瓦希德哈里发拉希德与哈夫斯王朝；于诸次承认之间由谁治城（显贵议会、巴吉一派）及历时多久，所读资料皆无纪年'
    '（英文维基“塞维利亚泰法”述11世纪；《西班牙传记大辞典》“拉希德”）：自有政府不合I4。')
rec('X1137', 'i5_v3', 'P00176',
    'Ragusa before 1205 was a commune under Byzantine overlordship with Venetian and Norman interludes; its priors and counts made trade treaties '
    '(Serbia 1186, Kulin\'s charter 1189, Pisa) but its wars were fought as a Byzantine or Norman dependency, and enwiki ("Republic of Ragusa") '
    'dates the self-governing republic from Venetian suzerainty\'s end (1358), as the data: i5_v3 with the Byzantine Empire.',
    '1205年前之拉古萨为拜占庭宗主权下之公社，间有威尼斯与诺曼统治；其执政与伯爵订有贸易条约（塞尔维亚1186年，库林特许状1189年，比萨），'
    '然其战事皆以拜占庭或诺曼属地身份进行，英文维基（“拉古萨共和国”）亦以威尼斯宗主权终止（1358年）为自治共和国之始，与数据一致：i5_v3，属拜占庭帝国。')
# G12 North Africa
rec('X1205', 'i4', 'P00324',
    'The Sulaymanid lordships of Tlemcen, Arshgul, the Jarawa, Ténès and Suq Ibrahim are "poorly understood and historians have few chronological '
    'benchmarks" (enwiki "Sulaymanid dynasty"); only the coins of Muhammad ibn Sulayman and Ahmad ibn Isa are known (Eustache not read): I4 not met.',
    '特莱姆森、阿尔什古勒、贾拉瓦、泰奈斯与伊卜拉欣集之苏莱曼家族诸领地“所知甚少，史家几无年代依据”（英文维基“苏莱曼王朝”）；仅知穆罕默德·伊本·苏莱曼与艾哈迈德·伊本·伊萨之钱币'
    '（厄斯塔什未读）：不合I4。')
rec('X1209', 'i4', 'P00477',
    'S372 D6 a. Sfax under Mansur al-Barghawati and Hammu ibn Malil (c. 1057–1100) and Gabès under the Banu Walmiya (1062–1095) would pass I1–I3, '
    'but neither has a dated ruler list or an article of its own (enwiki "Banu Jami\'" names the Walmiya only as the house the Banu Jami\' '
    'replaced in 1096; Idris not read): I4 not met. (b: Sfax added c. 1057–1100.)',
    'S372 D6 a。曼苏尔·巴尔加瓦提与哈穆·伊本·马利勒治下之斯法克斯（约1057—1100年）与瓦尔米亚家族治下之加贝斯（1062—1095年）或可通过I1—I3，然皆无纪年统治者名单，亦无专条'
    '（英文维基“贾米家族”仅称瓦尔米亚为1096年被贾米家族取代之家族；伊德里斯未读）：不合I4。（b：斯法克斯约1057—1100年列入。）')
rec('X1214', 'i4', '',
    'The Banu Ifran held Tlemcen, Tadla and Salé after 954 and Fez in 993 and 1033–1038, but enwiki ("Banu Ifran") names Yaddu, Tamim and '
    'Abu Soda without reigns and gives no succession for any branch: I4 not met.',
    '伊夫兰部于954年后据特莱姆森、塔德拉与萨累，并于993年及1033—1038年据非斯，然英文维基（“伊夫兰部”）仅列亚杜、塔米姆与阿布·索达之名而无在位年代，任何一支皆无继承：不合I4。')
rec('X1215', 'i4', '',
    'The Maghrawa emirs of Sijilmasa from Khazrun ibn Fulful (976–977) to Mas\'ud ibn Wanudin (killed 1055) are named only at the two ends; no '
    'dated list was found (enwiki has no article): I4 not met.',
    '西吉勒马萨之马格拉瓦埃米尔自哈兹伦·伊本·富勒富勒（976—977年）至马斯乌德·伊本·瓦努丁（1055年被杀），仅首尾有名；未见纪年名单（英文维基无专条）：不合I4。')
rec('X1223', 'i4', 'P00740',
    'The Awlad Yunus of the Hintata governed the south for the Marinids from 1360 and became "kings of Marrakesh" in the 15th century, but only '
    '\'Amir (executed 1370) and the last emir Muhammad ibn al-Nasir Bu-Shantuf (killed 1525) are named with dates (enwiki "Hintata"; Deverdun not '
    'read): I4 not met for the independent period.',
    '欣塔塔部之优努斯家族自1360年起为马林治理南方，15世纪成为“马拉喀什之王”，然仅阿米尔（1370年被处死）与末代埃米尔穆罕默德·伊本·纳西尔·布尚图夫（1525年被杀）有名有年'
    '（英文维基“欣塔塔”；德韦尔丹未读）：独立时期不合I4。')
rec('X1225', 'i4', 'P00766',
    'S372 D6 a. Abd al-Karim al-Shabani killed Ahmad al-Abbas (1659), "proclaimed himself sultan of lower Morocco, though without popular support", '
    'and his family held Marrakesh until al-Rashid took it (1668–1669); "commentators disagree on the legitimacy and effectiveness of their rule" '
    '(enwiki "Al-Rashid of Morocco"), and no independent dated account was read: I4 not met. (b: added 1659–1669.)',
    'S372 D6 a。阿卜杜勒—卡里姆·沙巴尼杀艾哈迈德·阿拔斯（1659年），“自立为下摩洛哥苏丹，然不得民心”，其家族据马拉喀什至拉希德取之（1668—1669年）；'
    '“论者对其统治之合法性与实效看法不一”（英文维基“摩洛哥的拉希德”），亦未读到独立之纪年记述：不合I4。（b：1659—1669年列入。）')
rec('X1228', 'i4', '',
    'The Naqsis governed Tetouan after the Saadi collapse until Ismail\'s armies overcame them (1687), but no dated list of the family\'s heads '
    'and no account of its relation to the Dila\'iya was found (enwiki "Tétouan" has no passage on them): I4 not met.',
    '萨阿德崩溃后纳克西斯家族治得土安，至伊斯梅尔之军平之（1687年），然未见家族首领之纪年名单，亦不知其与迪拉之关系（英文维基“得土安”无相关段落）：不合I4。')
rec('X1237', 'i4', 'P01417',
    'S372 D6 a. The Awlad Muhammad ruled the Fezzan from Murzuq from the 16th century (Muhammad ibn al-Muntasir c. 1565) to 1811; enwiki '
    '("Fezzan") says the Turks "refrained from trying to exercise any influence there" after the allegiance of the 1580s, against the Tripoli '
    'expeditions and governors listed in the screening (1577–1582, 1612–1614, 1623–1626, after 1639, 1682–1690), and the two lists disagree on '
    'the 18th-century reigns: the spans cannot be drawn, I4 not met. (b: added c. 1550–1811 with gaps for the Tripoli governors.)',
    'S372 D6 a。穆罕默德家族自16世纪（约1565年穆罕默德·伊本·蒙塔西尔）至1811年自穆尔祖格统治费赞；英文维基（“费赞”）谓1580年代效忠后土耳其人“未尝试施加任何影响”，'
    '与筛选所列的黎波里之远征与总督（1577—1582、1612—1614、1623—1626年、1639年后、1682—1690年）相抵，两名单于18世纪诸王亦互异：时段无从划定，不合I4。'
    '（b：约1550—1811年列入，的黎波里总督期间为中断。）')
rec('X1238', 'i4', '',
    'Ouargla had sultans of its own, at times tributary to Touggourt and Algiers, until the French occupation (1872), but enwiki ("Ouargla") has no '
    'history of the sultanate and no dated list was found: I4 not met.',
    '瓦尔格拉自有苏丹，时向图古尔特与阿尔及尔纳贡，至法国占领（1872年），然英文维基（“瓦尔格拉”）无该苏丹国之历史，亦未见纪年名单：不合I4。')
rec('X1239', 'non_polity', '',
    'S372 D8 a. The seven Ibadi towns of the Mzab were each governed by their clerical councils (azzaba); the federal council Majlis Ammi Said is '
    '"a federative body for religious, social and, increasingly, cultural matters" (enwiki "M\'zab"), not a government that made law for the '
    'towns and acted for them abroad; the dealings with Algiers ran through the towns\' agent, and France treated with them in 1853 (the S227 R2 '
    'a reading of assembly communities not met): non_polity. (b: i4.)',
    'S372 D8 a。姆扎卜七座伊巴德派城镇各由其教士议会治理；联合议会“阿米·赛义德议会”为“宗教、社会及日益增多之文化事务之联合机构”（英文维基“姆扎卜”），'
    '而非为诸城立法并对外代表之政府；与阿尔及尔之往来经诸城之代表，1853年法国与之订约（不合S227 R2 a对议会共同体之读法）：非政权。（b：i4。）')
rec('X1240', 'i4', '',
    'The Kel Ajjer had an amenokal who refused the Flatters mission passage (1880) and fought the Kel Ahaggar (1874–1878), but enwiki ("Kel '
    'Ajjer") and the G13 sources give no succession of amenokals; under S284 R2 a an oral list needs a dated outside record (tier B), else i4: '
    'I4 not met.',
    '凯尔阿杰尔有阿梅诺卡尔，曾拒弗拉泰尔考察团通行（1880年），并与凯尔阿哈加尔交战（1874—1878年），然英文维基（“凯尔阿杰尔”）与G13所用史料皆无阿梅诺卡尔之继承；'
    '依S284 R2 a，口传名单须有外部纪年记载（等级B），否则为i4：不合I4。')
rec('X1246', 'non_polity', 'P00763',
    'S372 D8 a. The Shaigiya broke from the Abdallab and the Funj around 1690 and raided from Wadi Halfa to Shendi until Korti (1820), but were '
    '"ruled by two Macs" at once (Jawish and Zubayr, enwiki "Shaigiya tribe" after Burckhardt), each over his own section; no common government '
    'acted for the tribe (I1): non_polity. (b: i4.)',
    'S372 D8 a。沙伊吉亚约1690年脱离阿卜杜拉卜与丰吉，自瓦迪哈勒法至申迪劫掠，至库尔提之战（1820年），然同时“由两位梅克统治”（贾维什与祖拜尔，英文维基“沙伊吉亚部落”据布尔克哈特），'
    '各领其支；无代全部落行事之共同政府（I1）：非政权。（b：i4。）')
rec('X1247', 'i4', 'P00817',
    'The Musabba\'at took Kordofan from the Funj (1734), lost it to Abu Likayik (1755) and expelled the Funj again (1775) until Darfur\'s conquest '
    '(1785) (enwiki "Kordofan"); their rulers (Isawi, Hashim) are dated only "c." in WorldStatesmen and no dated account was read: I4 not met.',
    '穆萨巴阿特自丰吉手中取科尔多凡（1734年），失之于阿布·利卡伊克（1755年），1775年复逐丰吉，至达尔富尔征服（1785年）（英文维基“科尔多凡”）；'
    '其统治者（伊萨维、哈希姆）于WorldStatesmen中仅有约数，亦未读到纪年记述：不合I4。')
# G13 West Africa
rec('X1278', 'i4', 'P02261',
    'The Iwellemmeden dominated the Niger bend and Timbuktu (tributary 1787–1826) and treated with France (1896, 1903), but only five amenokals are '
    'named in the sources read, with no continuous succession (enwiki "Iwellemmedan people"; Richer and Grémont not read); under S284 R2 a an '
    'oral list needs a dated outside record: I4 not met.',
    '伊乌勒梅登称雄尼日尔河湾与廷巴克图（1787—1826年纳贡），并与法国订约（1896、1903年），然所读资料仅载五位阿梅诺卡尔，无连续之继承（英文维基“伊乌勒梅登人”；里歇与格雷蒙未读）；'
    '依S284 R2 a，口传名单须有外部纪年记载：不合I4。')
rec('X1279', 'i4', 'P02261',
    'The Kel Adagh of the Adrar des Ifoghas were tributaries of the Iwellemmeden until the 19th century and French allies in 1916; enwiki ("Kel '
    'Adagh") names their sections but no amenokal before the colonial period: I4 not met.',
    '伊福加斯山之凯尔阿达格至19世纪为伊乌勒梅登之纳贡者，1916年为法国盟友；英文维基（“凯尔阿达格”）列其诸支，然殖民时期前无任何阿梅诺卡尔：不合I4。')
rec('X1280', 'i4', 'P00698',
    'The Kel Ewey, Kel Gress and Kel Ayr chose the sultan of Agadez, and the Kel Ewey under their anastafidet dominated Aïr from 1740, but no '
    'succession of their chiefs and no act of a confederation apart from the sultan is dated in the sources read (enwiki "Sultanate of Agadez", '
    '"Kel Gres"): I4 not met.',
    '凯尔埃维、凯尔格雷斯与凯尔艾尔推选阿加德兹苏丹，凯尔埃维在其阿纳斯塔菲德统领下自1740年称雄艾尔，然所读资料无其首领之继承，亦无联盟离苏丹而自行之举之年代'
    '（英文维基“阿加德兹苏丹国”“凯尔格雷斯”）：不合I4。')
rec('X1295', 'i4', 'P02262',
    'The Hausa lineages of Daura at Zango and Baure have dated kings (enwiki "Daura Emirate": Baure from Tsoho to 1847 to Khaliru 1903–1906; '
    'Zango from Sarkin Gwani Abdu; WorldStatesmen), but no source read shows whether Damagaram or Katsina chose their kings or whether they made war '
    'and treaties on their own account (V1–V3), and Smith\'s Affairs of Daura was not reachable: I4 not met for a polity of its own (the dated '
    'lists without the tests of independence).',
    '道拉之豪萨支系于赞戈与包雷之诸王有年代（英文维基“道拉酋长国”：包雷自至1847年之措霍至1903—1906年之哈利鲁；赞戈自萨尔金·瓜尼·阿卜杜起；WorldStatesmen），'
    '然所读资料未示达马加拉姆或卡齐纳是否择立其王，亦未示其是否自行作战订约（V1—V3），史密斯《道拉事务》无从获取：作为独立政权不合I4（仅有纪年名单而无独立性之检验）。')
# G15 East Africa
rec('X1422', 'i4', 'P00602',
    'The Mammedoch imams of Wollo and the wagshums of Wag held their provinces by inheritance in the Zemene Mesafint (R3 a, S322), but no dated '
    'list of either house was reached (enwiki "Wollo Province" has none; Abir and Hussein Ahmed not read): I4 not met.',
    '沃洛之马梅多赫伊玛目与瓦格之瓦格舒姆于王子时代世袭其省（R3 a，S322），然两家皆无纪年名单（英文维基“沃洛省”无之；阿比尔与侯赛因·艾哈迈德未读）：不合I4。')
rec('X1424', 'i4', 'P00680',
    'S372 D7 a. Garo (Bosha), Sheka, Yamma, Gimirra, Amarro, Kambata and the Gamo kingdoms are named in the Ethiopian records from Yeshaq I, but '
    'no dated succession is fixed: the WorldStatesmen and rulers.org lists of Bosha and Sheka run in steps of 20–35 years, the others are undated, '
    'and Garo\'s end is 1862–1878 (enwiki "Kingdom of Garo") or 1883 (Lange and Haberland not read): I4 not met. (b: Garo and Sheka added from '
    'the WorldStatesmen lists.)',
    'S372 D7 a。加罗（博沙）、谢卡、亚马、吉米拉、阿马罗、坎巴塔与加莫诸王国自耶沙克一世起见于埃塞俄比亚记载，然无可确定之纪年继承：WorldStatesmen与rulers.org之博沙与谢卡名单以20—35年为一级，'
    '其余无年代，加罗之终或作1862—1878年（英文维基“加罗王国”）或作1883年（兰格与哈伯兰未读）：不合I4。（b：据WorldStatesmen名单增列加罗与谢卡。）')
rec('X1426', 'i4', 'P02352',
    'Leqa Qellem under Jote Tulu, "a dyadic-like state" with Neqemte, passed to Shewa in the 1880s; one ruler, no dated founding and no article '
    'of its own (Triulzi and Tesema Ta\'a not read): I4 not met (two successive rulers).',
    '若泰·图卢治下之莱卡克莱姆，与内肯特“类似二元之国”，1880年代归于绍阿；仅一位统治者，无纪年之建立，亦无专条（特里乌尔齐与特塞马·塔阿未读）：不合I4（须两位相继统治者）。')
rec('X1459', 'i4', 'P02363',
    'The Jumbes of Nkhotakota, the Yao chiefs Mataka, Makanjira and Mponda and the Kololo chiefs of the Shire have no dated lists in the sources '
    'read (no enwiki article or WorldStatesmen entry for any line; Johnston and the missionary records not read): I4 not met, and F1 for the Yao '
    'chiefdoms cannot be applied.',
    '恩科塔科塔之容贝、姚人首领马塔卡、马坎吉拉与姆蓬达及希雷河之科洛洛首领，所读资料皆无纪年名单（无英文维基专条或WorldStatesmen条目；约翰斯顿与传教士记录未读）：'
    '不合I4，姚人诸酋邦之F1亦无从适用。')
rec('X1460', 'i4', 'P02363',
    'The Gwangwara kingdoms of Njelu and Mshope pass I1 tested singly, but only Mharule of Njelu (d. 1889) and Chabruma of Mshope are dated; no '
    'list and no article was found (Gulliver, Ebner and Redmond not read): I4 not met.',
    '恩杰卢与姆绍佩之瓜瓜拉王国单独检验可过I1，然仅恩杰卢之姆哈鲁勒（1889年卒）与姆绍佩之查布鲁马有年代；未见名单与专条（古利弗、埃布纳与雷德蒙未读）：不合I4。')
# G16 South Africa
rec('X1513', 'i4', '',
    'S372 D7 a. The Nama and Oorlam captaincies of Bethanie, Berseba, the Bondelswarts, the Swartboois, the Topnaars, the Veldskoendraers, '
    'Fransman, Keetmanshoop and the Groot Doden each had a kaptein and raad, but the first chief recorded in his time and the first German act on '
    'the protection treaties (S322 R4 a) are not settled for most of them in the sources read (enwiki "Bethanie, Namibia", "Bondelswarts"; '
    'Dierks in part; Vedder and Lau not read): I4 not met. (b: Bethanie 1814–1894 and the Bondelswarts c. 1834–1894 added.)',
    'S372 D7 a。贝塔尼、贝尔谢巴、邦德尔斯瓦茨、斯瓦特博伊、托普纳尔、费尔德斯昆德拉尔、弗朗斯曼、基特曼斯胡普与格罗特多登之纳马及奥尔兰诸首领领地各有首领与议会，'
    '然所读资料对其多数未能确定同时代记载之首位首领及德国首次依保护条约行事（S322 R4 a）（英文维基“贝塔尼”“邦德尔斯瓦茨”；迪尔克斯部分；费德与劳未读）：不合I4。'
    '（b：贝塔尼1814—1894年与邦德尔斯瓦茨约1834—1894年列入。）')
rec('X1514', 'i4', '',
    'S372 D7 a. The Kavango kingdoms (Kwangali, Mbunza, Shambyu, Gciriku, Mbukushu) have king-lists from oral tradition and WorldStatesmen (the '
    'Kwangali from Queen Mate I c. 1750; enwiki "Uukwangali"), but the rulers before about 1880 have no dated outside record and the effect of '
    'the Tawana attack (1893) and the Portuguese forts (1909) is not settled (the Köln dissertation and Shiremo not read): I4 not met. (b: the '
    'Kwangali kingdom added 1886–1910.)',
    'S372 D7 a。卡万戈诸王国（宽加利、姆本扎、尚比尤、格西里库、姆布库舒）有口传与WorldStatesmen之王表（宽加利自约1750年马特一世女王起；英文维基“宽加利”），'
    '然约1880年前之统治者无外部纪年记载，塔瓦纳之攻击（1893年）与葡萄牙诸堡（1909年）之影响亦未定（科隆论文与希雷莫未读）：不合I4。（b：宽加利王国1886—1910年列入。）')
rec('X1515', 'i4', '',
    'Ombalantu, Uukolonkadhi and Eunda and the Ovambo kingdoms north of the later border (the two Ombadja kingdoms, Evale, Onkhumbi) have no dated '
    'list of rulers or of the Portuguese acts that ended them in the sources read (enwiki "Uukwambi" and the Ovambo articles; Dierks in part): '
    'I4 not met.',
    '翁巴兰图、乌科隆卡迪与欧恩达及后来边界以北之奥万博诸王国（两奥姆巴贾王国、埃瓦莱、翁昆比），所读资料无其统治者之纪年名单，亦无终结之之葡萄牙行动之年代'
    '（英文维基“乌库安比”及奥万博诸条目；迪尔克斯部分）：不合I4。')
# G17 South America
rec('X1535', 'i2_t1', 'P00812',
    'S372 D5 a. Before the treaties the Ndyuka, Saramaka and Matawai lived in clans under their own captains with no paramount ruler (I1 not met); '
    'the paramount chief (gaanman) with the governor\'s staff came with the treaties of 1760, 1762 and 1767–1769, which bound the peoples to '
    'return runaways and fight for the colony in its wars, barred their dealings with other groups and placed a posthouder among them (enwiki '
    '"Ndyuka people", "Saramaka": "a government-approved paramount chief"). As the self-governing nations under the United States\' treaties '
    '(S363 R2 a), a government created under a treaty that gave another state its external relations fails I2 T1, though the peoples lived '
    '"almost as a state-within-a-state": i2_t1 with the Dutch Republic. (b: non_polity; c: the Ndyuka and Saramaka added 1760/1762–1863.)',
    'S372 D5 a。条约之前恩朱卡、萨拉马卡与马塔瓦伊各氏族由其首领统领，无最高统治者（不合I1）；最高首领（甘曼）及总督所授权杖始于1760、1762与1767—1769年诸条约，'
    '条约令诸族交还新逃奴、为殖民地之战出兵，禁其与他族往来，并于其中驻派代表（英文维基“恩朱卡人”“萨拉马卡”：“政府认可之最高首领”）。'
    '一如美国条约下之自治诸族（S363 R2 a），依将其对外关系交予他国之条约而设之政府不合I2 T1，虽诸族“几如国中之国”：i2_t1，属荷兰共和国。'
    '（b：非政权；c：恩朱卡与萨拉马卡1760/1762—1863年列入。）')

# retired exclusion IDs: Chinese reasons and replacements
for x in d.t['retired_ids']:
    if x['id'] == 'X0851':
        x['replaced_by'] = SARIR; x['reason_zh'] = f'C6（S372）D1 a：萨利尔自摆脱哈里发起合I1—I4，增列（{SARIR}）'
    if x['id'] == 'X1198':
        x['replaced_by'] = WNUM; x['reason_zh'] = f'C6（S372）D2 a：努米底亚西部王国合I1—I4，增列（{WNUM}）'
d._touch('retired_ids')

d.save()
print('S372 done', SARIR, WNUM, ESM)
