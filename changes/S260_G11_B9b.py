"""S260 — S3-G11-B9b: Barcelona and the Catalan counties, 862–1487 (standards v1.58; S250 screening R4 b, batch plan B9, split by Xuhui on
2026-11-22 into B9a (S259, applied) and B9b (this batch)).
Treats the County of Barcelona (P00326) and tests the Catalan counties of the screening's C058 singly on V1–V3 (R4 b): Urgell, Empúries,
Roussillon, Cerdanya, Besalú, Pallars, Ribagorza, Pallars Jussà and Pallars Sobirà, all added. Every legacy ruler row checked against the enwiki
list with Tacitus and the History Files as independent lists; the counts' rows from the enwiki county articles and lists with the Gran
Enciclopèdia Catalana; re-phasing, dated attributes, present-day codes, per-phase measures, events, the flag check (none attested), unions,
records, crosswalk (Cliopatria v0.21, cloned 2026-11-22) and ratings (rubric v2.1). No administrations (W10: none fits).
PROPOSED 2026-11-22 (S260). Report notes/sessions/2026-11-22-S260-G11-B9b.md. Templates: changes/S259_G11_B9a.py, changes/S258_G11_B8.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The counties that outlived 1162 (Urgell, Empúries, Pallars Sobirà): 'a' polities while their own lines held them, as vassals of the
     count-kings whose homage was nominal (I1): own succession, army, revenue and coinage, and their own wars within the region (Ermengol X
     recovered Urgell from the Montcada, the king and Cardona in 1276–1278; Ponç V's revolt of 1306; Pallars Sobirà against the Couserans,
     1298–1332): Urgell to 1314, Empúries to 1325, Pallars Sobirà to 1487 | 'b' they end with the first general Corts of Catalonia (1283),
     when the counts sat as barons bound by its constitutions; recorded i5_v3 after.
  D2 Urgell 948–992: 'a' one polity, Urgell held by the counts of Barcelona Miro and Borrell II as a separate county (a personal union) and
     bequeathed apart (992) | 'b' two polities, 897–948 and 992–1314.
  D3 Pallars and Ribagorza: 'a' the counties kept whole at Raymond I's division (920), so Pallars continues and Ribagorza splits off; the
     county of Pallars itself divided in 1011, so it ends and Pallars Jussà and Pallars Sobirà begin (the partition reading, S128, S176)
     | 'b' the partition reading at 920 as well: Pallars and Ribagorza 872–920 ends and Pallars 920–1011 is a new polity.
  D4 Empúries' start: 'a' 862, when Charles the Bald gave the county to Sunyer II and Dela, the last counts a king appointed there, whose
     descendants held it by inheritance (as Wilfred at Barcelona, 878) | 'b' 878 (the assembly of Troyes).
  D5 Besalú 988–1111: 'a' a polity: Oliba Cabreta's division created "an independent dynasty" (GEC) with its own coinage, its own see
     (1017) and its own wars (Torà 1003; Roussillon 1014–1020); Cerdanya's suzerainty nominal (I1) | 'b' recorded i5_v3 as a feudatory
     of Cerdanya.
  D6 Gonzalo's Sobrarbe and Ribagorza (1035–1045): 'a' recorded i5_v3: he ruled "as vassal of his elder brother" García III (enwiki), an
     "ephemeral project" without the support of the country (GEC); no war or treaty of his own | 'b' a polity 1035–1045.

Run from the repo root:  python changes/S260_G11_B9b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S260')
DATE = '2026-11-22'
W = 'enwiki'
SE = 'reg.south_europe'
CLIO = 'cliopatria'
BCN = 'P00326'
CARA, NAV, ARA, COR, FRA, PRV, MAJ = 'P00539', 'P00333', 'P00470', 'P00316', 'P00339', 'P02068', 'P00456'
TAG = ('S3-G11-B9b (S260): ', 'S3-G11-B9b（S260）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
COUNT, COUNTESS, REGT = 'title.count_bojue', 'title.countess', 'title.regent_shezheng'
MON, RIV, RGT = 'monarch', 'rival_claimant', 'regent'
X = 'exact'
TAC_ARA = 'tacitus_aragon'

# ------------------------------------------------------------------ sources (2026-11-22)
S = dict(
    HF_BCN=('historyfiles_barcelona', 'The History Files, "Counts of Barcelona" (historyfiles.co.uk; read with the web fetch tool, S260)', 'https://www.historyfiles.co.uk/KingListsEurope/IberiaBarcelona.htm',
            'Counts of Barcelona from Wilfred the Hairy to Ramon Berenguer IV (Borrell II and Miró jointly; Ramon Borrell 992–1018; the twin counts 1076–1082/1097); Borrell II held Urgell from 948.'),
    GEC_URG=('gec_urgell', 'Gran Enciclopèdia Catalana, "comtat d\'Urgell" (enciclopedia.cat; read through a search extract, S260)', 'https://www.enciclopedia.cat/gran-enciclopedia-catalana/comtat-durgell',
             'The Cabrera counts: Ponç I (1236–43), Ermengol IX (1243), his brother Àlvar (1243–67) and Ermengol X (1267–1314).'),
    GEC_EMP=('gec_empuries', 'Gran Enciclopèdia Catalana and Catalunya Romànica, "comtat d\'Empúries" and "Els comtes d\'Empúries anteriors al 1300" (enciclopedia.cat; read through search extracts, S260)', 'https://www.enciclopedia.cat/EC-GEC-0023965',
             'In 862 Charles the Bald entrusted Empúries, now a county of its own, to Sunyer II and his brother Delà; Gausfred I (931–91) began moving the capital to Castelló d\'Empúries, completed under Hug II (1079); Ponç I (1040–78) was the first count of Empúries to render vassalage to the counts of Barcelona.'),
    GEC_ROS=('gec_rossello', 'Gran Enciclopèdia Catalana and Catalunya Romànica, "comtat de Rosselló", "Els comtes de Rosselló fins el 1172" and "Guislabert II de Rosselló" (enciclopedia.cat; read through search extracts, S260)', 'https://www.enciclopedia.cat/EC-GEC-0056936',
             'Gausfred I divided his lands at his death (991) between Hug I (Empúries and Peralada) and Guislabert I (Roussillon, 991–1013); Perpignan was the comital residence by 1025; Guislabert II (c. 1070/74–1102) made a convinença with the count of Empúries (1075, renewed 1085).'),
    GEC_CER=('gec_cerdanya', 'Gran Enciclopèdia Catalana, "comtat de Cerdanya", "comtat de Berga", "Miró II de Cerdanya" and "Oliba I de Cerdanya-Besalú" (enciclopedia.cat; read through search extracts, S260)', 'https://www.enciclopedia.cat/gran-enciclopedia-catalana/comtat-de-cerdanya',
             'From 897 Cerdanya was separated for good from Urgell and given to Miró II the Younger with Berguedà, Conflent, Fenolleda and Capcir; Ramon I signed a pact of alliance and homage with Ramon Berenguer I (1058); on the union of Cerdanya with Barcelona (1117) Berga passed to the counts of Barcelona; Oliba Cabreta held Cerdanya 965–988 and Besalú 984–988.'),
    GEC_BES=('gec_besalu', 'Gran Enciclopèdia Catalana and Catalunya Romànica, "comtat de Besalú", "Bernat I de Besalú" and "Castell de Besalú" (enciclopedia.cat; read through search extracts, S260)', 'https://www.enciclopedia.cat/EC-GEC-0009656',
             'Until 988 Besalú, though it had counts of its own, was linked to the house of Cerdanya; the division of Oliba Cabreta\'s lands gave rise to an independent dynasty of counts of Besalú: Bernat I Tallaferro (988–1020), Guillem I (1020–52), Guillem II and Bernat II (1066–1100); in 1111, on Bernat III\'s death, the county passed directly to the count of Barcelona.'),
    GEC_PAL=('gec_pallars', 'Gran Enciclopèdia Catalana and Catalunya Romànica, "comtat de Pallars", "Els comtes de Pallars anteriors al 1300", "L\'organització política dels comtats del Pallars", "comtat de Pallars Sobirà" and "Hug Roger III de Pallars" (enciclopedia.cat; read through search extracts, S260)', 'https://www.enciclopedia.cat/gran-enciclopedia-catalana/comtat-de-pallars',
             'From 872 the county of Pallars-Ribagorça, held by Ramon I, was detached for good from Toulouse; at his death Bernat and Miró received Ribagorça and Isarn and Llop Pallars; Sunyer I (947–1011) divided the county between his sons; Dolça gave Pallars Jussà to King Alfons I in 1192; the first count of Pallars Sobirà was Guillem II (1011–c. 1035); Hug I and Sibil·la I fought the Couserans, helped by Roger Bernat III of Foix and the French monarchy; Hug Roger III was the last count of Pallars Sobirà (1451–91).'),
    GEC_RIB=('gec_ribagorca', 'Gran Enciclopèdia Catalana and Catalunya Romànica, "comtat de Ribagorça", "Ramon II de Pallars-Ribagorça" and "L\'organització territorial i política del territori de la Ribagorça a l\'època feudal" (enciclopedia.cat; read through search extracts, S260)', 'https://www.enciclopedia.cat/gran-enciclopedia-catalana/comtat-de-ribagorca',
             'Ramon took the county in 872 when Bernat of Toulouse was killed; Toda called her nephew Guillem II to the county (c. 1011), who died at the hands of the men of the Val d\'Aran (1017); the independent kingdom of Ribagorça and Sobrarb attributed to the infante Gonçal (1035–45) was an ephemeral project without the support of the country.'),
    RAH_BES=('rah_dbe_bernat_iii_besalu', 'Real Academia de la Historia, Diccionario Biográfico Español, "Bernardo III" (dbe.rah.es; read through a search extract, S260)', 'https://dbe.rah.es/biografias/8604/bernardo-iii',
             'In 1107 Bernat III was betrothed to Ximena, daughter of Ramon Berenguer III, with a mutual succession pact: if he had no heirs, Besalú, Vallespir and Osona would pass to Ramon Berenguer III, as happened at his death in 1111.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    """A phase; short/long_ = (reason_en, reason_zh) for the Ph5 exceptions (the note opens with it)."""
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2)', '强制分界（Ph2）')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-22; hand points marked)
def g_(x):
    return f'{float(x):g}'
d.set_term('languages', 'lang.catalan', wikidata='Q7026', source=W, reason='QID from the English Wikipedia API (S260)')
for id_, en, zh, nen, nzh, men, mzh, cc, lat, lon, q in [
        ('place.la_seu_durgell', 'La Seu d\'Urgell', '塞奥德乌赫尔', 'See of the bishops and first seat of the counts of Urgell', '乌赫尔主教座城与乌赫尔诸伯爵之最初驻地', 'La Seu d\'Urgell', '塞奥德乌赫尔', 'ESP', '42.358', '1.456', 'Q673412'),
        ('place.balaguer', 'Balaguer', '巴拉格尔', 'Seat of the counts of Urgell from its conquest (1105)', '自征服（1105年）起为乌赫尔诸伯爵之驻地', 'Balaguer', '巴拉格尔', 'ESP', '41.79', '0.805', 'Q696797'),
        ('place.sant_marti_dempuries', 'Sant Martí d\'Empúries', '圣马丁德恩普里斯', 'The old town of Empúries, first seat of its counts; hand point, the API gives no coordinates', '恩普里斯旧城，其伯爵之最初驻地；坐标为手工定点', 'Sant Martí d\'Empúries (L\'Escala)', '圣马丁德恩普里斯（拉埃斯卡拉）', 'ESP', '42.1342', '3.1192', 'Q1106404'),
        ('place.castello_dempuries', 'Castelló d\'Empúries', '安普里亚斯堡', 'Seat of the counts of Empúries from Hug II (1079)', '自于格二世（1079年）起为恩普里斯诸伯爵之驻地', 'Castelló d\'Empúries', '安普里亚斯堡', 'ESP', '42.25833333', '3.075', 'Q11286'),
        ('place.perpignan', 'Perpignan', '佩皮尼昂', 'Residence of the counts of Roussillon by 1025', '1025年前已为鲁西永诸伯爵之驻地', 'Perpignan', '佩皮尼昂', 'FRA', '42.6986', '2.8956', 'Q6730'),
        ('place.llivia', 'Llívia', '利维亚', 'The old chief town of Cerdanya (Julia Libica), with the counts\' castle', '塞尔达尼亚之旧主城（尤利娅·利比卡），有伯爵城堡', 'Llívia', '利维亚', 'ESP', '42.46444444', '1.98083333', 'Q13745'),
        ('place.besalu', 'Besalú', '贝萨卢', 'Seat of the counts of Besalú; hand point, the API gives no coordinates', '贝萨卢诸伯爵之驻地；坐标为手工定点', 'Besalú', '贝萨卢', 'ESP', '42.1989', '2.6986', 'Q12586'),
        ('place.sort', 'Sort', '索尔特', 'Chief town of Pallars and of Pallars Sobirà', '帕利亚尔斯与上帕利亚尔斯之主城', 'Sort', '索尔特', 'ESP', '42.41666667', '1.13333333', 'Q12690'),
        ('place.la_pobla_de_segur', 'La Pobla de Segur', '波夫拉德塞古尔', 'Segur, the seat of the counts of Pallars Jussà', '塞古尔，下帕利亚尔斯诸伯爵之驻地', 'La Pobla de Segur', '波夫拉德塞古尔', 'ESP', '42.2475', '0.9675', 'Q17172'),
        ('place.benabarre', 'Benabarre', '贝纳瓦雷', 'Seat of the counts of Ribagorza', '里瓦戈萨诸伯爵之驻地', 'Benabarre', '贝纳瓦雷', 'ESP', '42.11666667', '0.48333333', 'Q816666')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc, lat=g_(lat), lon=g_(lon), wikidata=q, source=W)

# ------------------------------------------------------------------ 1. polities and spans
ADD_TIER = ' Evidence tier A (I4 v1.24): first contemporary record '
ADD_TIER_ZH = '证据等级A（I4 v1.24）：最早同时代记载为'
# ---- Barcelona (kept 878–1162, R4 b)
d.set_polity(BCN, source=W + ';' + TAC_ARA, enwiki='County of Barcelona', wikidata='Q1233672', present_day_codes='ESP;FRA')
d.set_span(BCN, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + TAC_ARA + ';' + HF_BCN,
           note_en=TAG[0] + ('The County of Barcelona of the Bellonid house, counted from Wilfred the Hairy, count of Urgell and Cerdanya from 870, whom the '
                             'assembly of Troyes gave Barcelona, Girona and Osona (878): the last count of Barcelona a Frankish king appointed, his descendants '
                             'holding the county by inheritance with royal diplomas as investiture (S250 R4 b: the March left the West Frankish system once its '
                             'counts were hereditary). Girona, Osona, Manresa and from 1111 Besalú and from 1117 Cerdanya were held with it (phases); Urgell and '
                             'Cerdanya went to their own lines at Wilfred\'s death (897). Borrell II did not renew his fealty to Hugh Capet after the sack of '
                             'Barcelona (985, 988); Berenguer Ramon I\'s submission to Sancho III of Pamplona and the homage of the other counts to Barcelona were '
                             'nominal (I1). Personal unions with Urgell (948–992) and Provence (1112–1131). Ramon Berenguer IV was betrothed to Petronilla of Aragon '
                             '(1137) and ruled Aragon as prince; ends when their son Alfonso II inherited both realms (1162), the Crown of Aragon (P00539).'
                             + ADD_TIER + 'the late 9th century (Wilfred\'s charters and the consecration act of Ripoll, 888).'),
           note_zh=TAG[1] + ('贝洛家族之巴塞罗那伯国，自多毛者威弗雷德起算；其870年起为乌赫尔与塞尔达尼亚伯爵，特鲁瓦会议（878年）授以巴塞罗那、赫罗纳与奥索纳：为法兰克王所任之最后一位'
                             '巴塞罗那伯爵，其后裔世袭伯国，王室特许状仅为授封（S250 R4 b：伯爵世袭后西班牙边区即脱离西法兰克体系）。赫罗纳、奥索纳、曼雷萨及1111年起之贝萨卢、1117年起之塞尔达尼亚'
                             '与之同领（阶段）；威弗雷德卒（897年）后乌赫尔与塞尔达尼亚归其自身支系。巴塞罗那遭劫（985年）后博雷尔二世未向于格·卡佩续表效忠（988年）；贝伦格尔·拉蒙一世之臣服潘普洛纳'
                             '之桑乔三世及诸伯爵对巴塞罗那之称臣皆为名义（I1）。与乌赫尔（948—992年）及普罗旺斯（1112—1131年）为君合国。拉蒙·贝伦格尔四世与阿拉贡之佩特罗尼拉订婚（1137年），以亲王身份'
                             '统治阿拉贡；1162年二人之子阿方索二世兼承两国，为阿拉贡联合王国（P00539）而止。' + ADD_TIER_ZH + '9世纪后期（威弗雷德之特许状与里波尔祝圣文书，888年）。'))
d.add_name(BCN, 'historiographic', 'Bellonid counties', '贝洛家族诸伯国', start=878, end=1162, source=W,
           note_en='The counties of Wilfred the Hairy\'s house (Barcelona, Girona, Osona and those added), named after his grandfather Belló of Carcassonne', note_zh='多毛者威弗雷德家族之诸伯国（巴塞罗那、赫罗纳、奥索纳及后增者），以其祖父卡尔卡松之贝洛命名')


def add(fields, spans, phases, src, why):
    return d.add_polity(fields={'lineage_id': '', 'region_id': SE, 'evidence_tier': 'A', 'qualifier_en': '', 'qualifier_zh': '', **fields},
                        spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)


def SP(s, e, sp, ep, cert, src, nen, nzh):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src, 'note_en': TAG[0] + nen, 'note_zh': TAG[1] + nzh}
def SP2(s, e, sp, ep, cert, src, nen, nzh):
    """A span after a gap: the note opens with the gap (V6), without the session tag."""
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src, 'note_en': nen, 'note_zh': nzh}

# ---- Empúries (D1 a, D4 a)
EMP = add({'name_en': 'County of Empúries', 'name_zh': '恩普里斯伯国', 'present_day_codes': 'ESP;FRA', 'founder_en': 'Sunyer II', 'founder_zh': '苏尼耶尔二世',
           'enwiki': 'County of Empúries', 'wikidata': 'Q1541699'},
          [SP(862, 1325, X, X, PR, W + ';' + GEC_EMP,
              'S250 C058 (R4 b). Charles the Bald gave Empúries, now a county of its own, to Sunyer II and his brother Dela (862), the last counts a king '
              'appointed there; their descendants held it by inheritance, with Roussillon from 895/896 (the two counties one patrimony until Gausfred I\'s '
              'division, 991, when Roussillon went to the younger son, P02144). Counted from 862 (D4 a; under D4 b from 878). Its counts kept their own '
              'succession, revenue, coinage (from Hug II) and fleet, made war on Roussillon (1014–1020) and the count-kings and treaties with their '
              'neighbours (1075, 1085); Ponç I was the first to do homage to Barcelona (GEC), and the count-kings\' overlordship stayed nominal (I1; the '
              'royal privilege of 1211 guaranteed the county\'s autonomy) until Ponç V\'s revolt was crushed (1306). Ends when Hugh VI sold the county to '
              'the infante Peter, son of James II (1325), after which it was an appanage of the Crown of Aragon (D1 a; under D1 b the county would end '
              'in 1283).' + ADD_TIER[:-1] + ' 862 (the royal grant), the counts\' charters from the 880s.',
              'S250 C058（R4 b）。秃头查理以已成独立伯国之恩普里斯授予苏尼耶尔二世及其兄德拉（862年），为国王于该地所任之最后伯爵；其后裔世袭伯国，自895/896年兼领鲁西永（两伯国为同一'
              '家业，至高斯弗雷德一世分国，991年，鲁西永归幼子，P02144）。自862年起算（D4 a；依D4 b则自878年）。其伯爵保有自身继承、财政、铸币（自于格二世）与舰队，与鲁西永交战（1014—1020年）'
              '并与伯爵—国王交战，与邻邦订约（1075、1085年）；庞斯一世首向巴塞罗那称臣（加泰罗尼亚大百科），伯爵—国王之宗主权始终为名义（I1；1211年王室特权保障伯国自治），至庞斯五世之叛'
              '被平定（1306年）。1325年于格六世将伯国售予海梅二世之子佩德罗王子而止，其后为阿拉贡联合王国之亲王封地（D1 a；依D1 b则伯国于1283年终止）。' + ADD_TIER_ZH + '862年（国王授地），880年代起之伯爵特许状。')],
          [P(862, 991, 'Empúries and Roussillon', '恩普里斯与鲁西永',
             'From Charles the Bald\'s grant to Sunyer II and Dela (862): the fleet that raided the Balearics (c. 900), Roussillon gained (895/896), Gausbert and Gausfred I, Sant Pere de Rodes, until Gausfred\'s division (991).',
             '自秃头查理授地予苏尼耶尔二世与德拉（862年）起：袭掠巴利阿里群岛之舰队（约900年），得鲁西永（895/896年），高斯贝特与高斯弗雷德一世，罗德斯圣佩雷修道院，至高斯弗雷德分国（991年）止。'),
           P(991, 1078, 'Hugh I and Ponç I', '于格一世与庞斯一世',
             'From the division of 991: Hugh I\'s war on Roussillon (1014–1020), Ponç I\'s homage to Barcelona and the church of Castelló (1064), until his death and the separation of Peralada (1078).',
             '自991年分国起：于格一世与鲁西永之战（1014—1020年），庞斯一世向巴塞罗那称臣与卡斯特略教堂（1064年），至其卒并分出佩拉拉达（1078年）止。'),
           P(1078, 1200, 'Hugh II to Ponç III', '于格二世至庞斯三世',
             'From Hugh II\'s accession (1078): the capital at Castelló, the comital coinage, the convenientiae with Roussillon (1085), the wars of Ponç Hug I with Ramon Berenguer IV, until Ponç III\'s death (1200).',
             '自于格二世即位（1078年）起：驻卡斯特略，伯爵铸币，与鲁西永之协定（1085年），庞斯·于格一世与拉蒙·贝伦格尔四世之战，至庞斯三世卒（1200年）止。'),
           P(1200, 1277, 'Hugh IV to Hugh V', '于格四世至于格五世',
             'From Hugh IV\'s accession (1200): the royal privilege of autonomy (1211) and the county\'s peace statutes, Hugh IV in the conquest of Majorca (1229), Ponç Hug III\'s coinage and Sardinian marriage, until Hugh V\'s death (1277).',
             '自于格四世即位（1200年）起：王室自治特权（1211年）与伯国和平法令，于格四世参与征服马略卡（1229年），庞斯·于格三世之铸币与撒丁婚姻，至于格五世卒（1277年）止。'),
           P(1277, 1325, 'Ponç V and the end of the line', '庞斯五世与本支之终',
             'From Ponç V\'s accession (1277): the French invasion of the Empordà (1285), his fleet in Sicily, his revolt and submission to James II (1306), Ponç VI, until Hugh VI sold the county to the infante Peter (1325).',
             '自庞斯五世即位（1277年）起：法军入侵恩波尔达（1285年），其舰队在西西里，反叛海梅二世后屈服（1306年），庞斯六世，至于格六世将伯国售予佩德罗王子（1325年）止。')],
          W + ';' + GEC_EMP, 'County of Empúries, 862–1325 (S250 C058, R4 b; D1 a, D4 a)')
assert EMP == 'P02138', EMP
# ---- Pallars (D3 a)
PAL = add({'name_en': 'County of Pallars', 'name_zh': '帕利亚尔斯伯国', 'present_day_codes': 'ESP', 'founder_en': 'Raymond I', 'founder_zh': '雷蒙一世',
           'enwiki': 'County of Pallars', 'wikidata': 'Q1541787'},
          [SP(872, 1011, X, X, PR, W + ';' + GEC_PAL,
              'S250 C058 (R4 b). Raymond I, probably a vassal of Toulouse south of the Pyrenees, made himself count of Pallars and Ribagorza when Count Bernard '
              'of Toulouse was murdered (872), "the first independent count" (enwiki): he never sought royal confirmation, founded his own see, allied with '
              'the Banu Qasi and the Jiménez of Pamplona and fought the governors of Lleida and Huesca (Ribagorza largely lost in 907). At his death (920) '
              'the two counties went whole to two pairs of sons, so Pallars continues and Ribagorza splits off (P02142; D3 a; under D3 b the partition '
              'reading would end the polity in 920). His descendants ruled jointly and used the title marchio. Ends when Sunyer I divided the county itself '
              'between his sons (1011): Pallars Jussà (P02145) and Pallars Sobirà (P02146).' + ADD_TIER[:-1] + ' 872–884 (the Alaó charters; the '
              'Cordoban accounts of 904).',
              'S250 C058（R4 b）。雷蒙一世或本为图卢兹于比利牛斯山以南之封臣，于图卢兹伯爵贝尔纳遇刺（872年）时自立为帕利亚尔斯与里瓦戈萨伯爵，为“首位独立伯爵”（英文维基）：从未求王室确认，'
              '自设主教区，与巴努·卡西及潘普洛纳之希梅内斯家族结盟，与莱里达与韦斯卡总督交战（907年里瓦戈萨大半失陷）。其卒（920年）后两伯国各自完整归两对儿子，故帕利亚尔斯延续而里瓦戈萨'
              '分出（P02142；D3 a；依D3 b则按分国读法于920年终止）。其后裔共治并用“边区侯”称号。1011年苏尼耶尔一世将伯国本身分予诸子而止：下帕利亚尔斯（P02145）与上帕利亚尔斯（P02146）。'
              + ADD_TIER_ZH + '872—884年（阿拉奥特许状；904年之科尔多瓦记载）。')],
          [P(872, 920, 'Raymond I of Pallars and Ribagorza', '帕利亚尔斯与里瓦戈萨之雷蒙一世',
             'From Raymond I\'s seizure of the counties (872): the see of Pallars, the alliance with the Banu Qasi and the attempt to buy Zaragoza (884), the loss of much of Ribagorza (907), until his death (920).',
             '自雷蒙一世夺取诸伯国（872年）起：帕利亚尔斯主教区，与巴努·卡西结盟及欲购萨拉戈萨（884年），里瓦戈萨大半失陷（907年），至其卒（920年）止。'),
           P(920, 1011, 'The joint counts of Pallars', '帕利亚尔斯之共治诸伯爵',
             'From Raymond I\'s division (920): Isarn and Lope, Goldregot\'s regency, the brothers Raymond II, Borrell I and Sunyer I with the title marchio, the frontier settlements, until Sunyer\'s division of the county (1011).',
             '自雷蒙一世分国（920年）起：伊萨恩与洛佩，戈尔德雷戈特摄政，雷蒙二世、博雷尔一世与苏尼耶尔一世兄弟用“边区侯”称号，边疆垦殖，至苏尼耶尔分伯国（1011年）止。')],
          W + ';' + GEC_PAL, 'County of Pallars, 872–1011 (S250 C058, R4 b; D3 a)')
assert PAL == 'P02139', PAL
# ---- Urgell (D1 a, D2 a)
URG = add({'name_en': 'County of Urgell', 'name_zh': '乌赫尔伯国', 'present_day_codes': 'ESP;AND', 'founder_en': 'Sunifred II', 'founder_zh': '苏尼弗雷德二世',
           'enwiki': 'County of Urgell', 'wikidata': 'Q1514510'},
          [SP(897, 1231, X, X, PR, W + ';' + GEC_URG,
              'S250 C058 (R4 b). Urgell was held with Cerdanya by Wilfred the Hairy from 870; at his death (897) it went to his son Sunifred II, the first '
              'count of its own line. On Sunifred\'s death without sons (948) the counts of Barcelona Miro and Borrell II held it as a separate county '
              '(a personal union) and Borrell bequeathed it apart to his son Ermengol I (992), so the county is one polity (D2 a; under D2 b two polities, '
              '897–948 and 992–1314). The Ermengols made their own wars and conquests (Córdoba 1010, Barbastro 1064–1065, Balaguer 1105, Lleida 1149 with '
              'Barcelona for a third) and their own alliances in Castile and León; "Urgell remained independent" when the other counties joined the Crown '
              '(enwiki). Peter II of Aragon was regent for Aurembiaix (1209–1213) and Guerau of Cabrera held the county against her (1213–1228) until James I '
              'restored her (1228); she held it of him as a fief, and her husband Peter of Portugal exchanged it with James for Majorca (1231).',
              'S250 C058（R4 b）。乌赫尔自870年与塞尔达尼亚同为多毛者威弗雷德所领；其卒（897年）后归其子苏尼弗雷德二世，为本支首位伯爵。苏尼弗雷德无子而卒（948年），巴塞罗那伯爵米罗与'
              '博雷尔二世以独立伯国领之（君合国），博雷尔将之另遗其子埃尔门戈尔一世（992年），故伯国为一政体（D2 a；依D2 b则为897—948年与992—1314年两政体）。诸埃尔门戈尔自行征战与开拓'
              '（科尔多瓦1010年，巴尔瓦斯特罗1064—1065年，巴拉格尔1105年，1149年与巴塞罗那共取莱里达而得其三分之一），并于卡斯蒂利亚与莱昂自结同盟；他伯国并入王室时“乌赫尔仍保持独立”'
              '（英文维基）。阿拉贡之佩德罗二世为奥伦比亚伊斯摄政（1209—1213年），卡夫雷拉的格劳与之争夺伯国（1213—1228年），至海梅一世复立之（1228年）；其以封地领伯国，其夫葡萄牙之佩德罗'
              '以之与海梅交换马略卡（1231年）。'),
           SP2(1236, 1314, X, X, PR, W + ';' + GEC_URG,
              'After a gap (1231–1236: James I held the county after Peter of Portugal exchanged it for Majorca), James enfeoffed Ponç of Cabrera, grandson '
              'of Ermengol VII\'s daughter Marquesa and the claimant of the house (1236; the overlord\'s choice among the house is investiture, I5 V1). The '
              'Cabrera counts kept their own army and wars: Ermengol X joined the barons\' revolt (1276) and in two years recovered his county from the '
              'Montcada, the king and the viscount of Cardona before receiving it as a fief at Agramunt (1278); homage to the count-kings nominal (I1). '
              'Ends when he died leaving Urgell to the infante Alfonso, husband of his grandniece Teresa d\'Entença (1314), after which it was an appanage '
              'of the royal house until 1413 (D1 a; under D1 b the county would end in 1283).' + ADD_TIER[:-1] + ' the 10th century (the charters of '
              'Sunifred II and the acts of the see of Urgell).',
              '经中断（1231—1236年：葡萄牙之佩德罗以伯国交换马略卡后由海梅一世直领）后，海梅以埃尔门戈尔七世之女马尔克萨之孙、本家族之继承主张者卡夫雷拉的庞斯受封（1236年；宗主于本家族中择人'
              '为授封，I5 V1）。卡夫雷拉诸伯爵保有自身军队与战事：埃尔门戈尔十世参与贵族叛乱（1276年），两年间自蒙卡达家族、国王与卡尔多纳子爵手中收复伯国，后于阿格拉蒙特受封（1278年）；'
              '对伯爵—国王称臣为名义（I1）。1314年其卒，以乌赫尔遗其侄孙女特蕾莎·德恩滕萨之夫阿方索王子而止，其后至1413年为王室之亲王封地（D1 a；依D1 b则伯国于1283年终止）。'
              + ADD_TIER_ZH + '10世纪（苏尼弗雷德二世之特许状与乌赫尔主教区文书）。')],
          [P(897, 948, 'Sunifred II', '苏尼弗雷德二世',
             'From Wilfred the Hairy\'s death and division (897): Sunifred II, the first count of Urgell\'s own line, until his death without sons (948).',
             '自多毛者威弗雷德卒并分国（897年）起：乌赫尔本支首位伯爵苏尼弗雷德二世，至其无子而卒（948年）止。'),
           P(948, 992, 'Urgell under the counts of Barcelona', '巴塞罗那伯爵治下之乌赫尔',
             'From Sunifred II\'s death (948): Miro and Borrell II, counts of Barcelona, held Urgell as a separate county (a personal union), Borrell\'s exchange of Andorra for lands in Cerdanya, until his will gave Urgell to Ermengol I (992).',
             '自苏尼弗雷德二世卒（948年）起：巴塞罗那伯爵米罗与博雷尔二世以独立伯国领乌赫尔（君合国），博雷尔以安道尔换取塞尔达尼亚之地，至其遗嘱以乌赫尔予埃尔门戈尔一世（992年）止。'),
           P(992, 1102, 'Ermengol I to Ermengol V', '埃尔门戈尔一世至埃尔门戈尔五世',
             'From Ermengol I\'s accession (992): Torà and Albesa (1003), his death at Córdoba (1010), Ermengol III at Barbastro (1064–1065), Ermengol IV\'s conquests in the Segre plain, until Ermengol V fell at Mollerussa (1102).',
             '自埃尔门戈尔一世即位（992年）起：托拉与阿尔贝萨之战（1003年），其战死于科尔多瓦（1010年），埃尔门戈尔三世于巴尔瓦斯特罗（1064—1065年），埃尔门戈尔四世征服塞格雷平原，至埃尔门戈尔五世战死于莫列鲁萨（1102年）止。'),
           P(1102, 1209, 'Ermengol VI to Ermengol VIII', '埃尔门戈尔六世至埃尔门戈尔八世',
             'From the accession of the child Ermengol VI (1102): Balaguer taken and made the capital (1105), Andorra ceded to the bishop (1133), the third of Lleida (1149), the counts\' Castilian and Leonese lordships and their coinage (1164), until Ermengol VIII\'s death (1208/1209).',
             '自幼主埃尔门戈尔六世即位（1102年）起：取巴拉格尔并定为驻地（1105年），以安道尔让与主教（1133年），得莱里达三分之一（1149年），诸伯爵于卡斯蒂利亚与莱昂之领地及其铸币（1164年），至埃尔门戈尔八世卒（1208/1209年）止。'),
           P(1209, 1231, 'Aurembiaix and the succession war', '奥伦比亚伊斯与继承战争',
             'From Ermengol VIII\'s death (1209): Peter II\'s regency, Guerau of Cabrera\'s seizure of the county (1213), James I\'s restoration of Aurembiaix as his vassal (1228) and her marriage to Peter of Portugal, until the exchange for Majorca (1231).',
             '自埃尔门戈尔八世卒（1209年）起：佩德罗二世摄政，卡夫雷拉的格劳夺取伯国（1213年），海梅一世复立奥伦比亚伊斯为其封臣（1228年）及其嫁葡萄牙之佩德罗，至以伯国交换马略卡（1231年）止。'),
           P(1236, 1314, 'The Cabrera counts', '卡夫雷拉家族诸伯爵',
             'From James I\'s enfeoffment of Ponç of Cabrera (1236; Ph2 b and c, after a gap): Àlvar the Castilian, Ermengol X in the revolt of 1276 and the agreement of Agramunt (1278), the Sicilian and Majorcan campaigns, until Ermengol X\'s death (1314).',
             '自海梅一世封卡夫雷拉的庞斯（1236年；Ph2 b与c，中断之后）起：卡斯蒂利亚人阿尔瓦尔，埃尔门戈尔十世参与1276年叛乱与阿格拉蒙特协议（1278年），西西里与马略卡之役，至埃尔门戈尔十世卒（1314年）止。')],
          W + ';' + GEC_URG, 'County of Urgell, 897–1231 and 1236–1314 (S250 C058, R4 b; D1 a, D2 a)')
assert URG == 'P02140', URG
# ---- Cerdanya
CER = add({'name_en': 'County of Cerdanya', 'name_zh': '塞尔达尼亚伯国', 'present_day_codes': 'ESP;FRA', 'founder_en': 'Miro II', 'founder_zh': '米罗二世',
           'enwiki': 'County of Cerdanya', 'wikidata': 'Q652275'},
          [SP(897, 1117, X, X, PR, W + ';' + GEC_CER,
              'S250 C058 (R4 b). Held with Urgell by Wilfred the Hairy from 870, Cerdanya went at his death (897) "for good" (GEC) to his son Miro II the '
              'Younger with Conflent, Berga, Fenouillèdes and Capcir; Besalú from 913 (its count Miro\'s younger son under his brother\'s suzerainty, a member). '
              'Oliba Cabreta, holding all the house\'s counties (984–988), rivalled Barcelona for primacy and fought Carcassonne; at his retirement (988) '
              'Besalú went to his eldest son\'s own line (P02143). The counts made their own wars (Torà 1003; Bernard Sunifred\'s rebellions, 1047 and 1061; '
              'against Roussillon over Cuixà) and their own alliances: Raymond\'s pact of alliance and homage with Ramon Berenguer I (1058) left the county '
              'its own succession and wars (nominal, I1). William Jordan was count of Tripoli (1105–1109). Ends when Bernard William died without heirs and '
              'the county passed to Ramon Berenguer III (1117; GEC 1117 or 1118); later an appanage of the count-kings\' younger sons.'
              + ADD_TIER[:-1] + ' 897 (Miro II\'s charters; the acts of Ripoll and Cuixà).',
              'S250 C058（R4 b）。塞尔达尼亚自870年与乌赫尔同为多毛者威弗雷德所领，其卒（897年）后“永久”（加泰罗尼亚大百科）归其子少年米罗二世，连同孔夫伦特、贝尔加、弗努耶德与卡普西尔；'
              '913年起兼领贝萨卢（其伯爵为米罗之幼子，居其兄宗主权下，为成员）。奥利巴·卡夫雷塔兼领本家族诸伯国（984—988年），与巴塞罗那争首要地位并与卡尔卡松交战；其退隐（988年）后贝萨卢'
              '归其长子之支系（P02143）。诸伯爵自行征战（托拉1003年；贝尔纳·苏尼弗雷德之叛，1047与1061年；为库克萨与鲁西永交战）并自结同盟：雷蒙与拉蒙·贝伦格尔一世之结盟称臣协定（1058年）'
              '保留伯国自身继承与战事（名义，I1）。纪尧姆·若尔当为的黎波里伯爵（1105—1109年）。1117年贝尔纳·纪尧姆无嗣而卒，伯国归拉蒙·贝伦格尔三世而止（加泰罗尼亚大百科：1117或1118年）；'
              '其后为伯爵—国王幼子之封地。' + ADD_TIER_ZH + '897年（米罗二世之特许状；里波尔与库克萨文书）。')],
          [P(897, 927, 'Miro II the Younger', '少年米罗二世',
             'From Wilfred the Hairy\'s division (897): Miro II in Cerdanya, Conflent and Berga, Besalú from 913, until his death (927).',
             '自多毛者威弗雷德分国（897年）起：米罗二世领塞尔达尼亚、孔夫伦特与贝尔加，913年起兼领贝萨卢，至其卒（927年）止。'),
           P(927, 988, 'Sunifred II and Oliba Cabreta', '苏尼弗雷德二世与奥利巴·卡夫雷塔',
             'From Miro II\'s death (927): Ava\'s regency, Sunifred II with his brothers in Besalú, Oliba Cabreta\'s union of the house\'s counties (984) and his wars with Carcassonne, until his retirement to Montecassino (988).',
             '自米罗二世卒（927年）起：阿瓦摄政，苏尼弗雷德二世与其兄弟分领贝萨卢，奥利巴·卡夫雷塔合并本家族诸伯国（984年）并与卡尔卡松交战，至其退隐蒙特卡西诺（988年）止。'),
           P(988, 1068, 'Wilfred II and Raymond', '威弗雷德二世与雷蒙',
             'From Oliba Cabreta\'s division (988; Besalú separated): Torà (1003), Wilfred II\'s purchase of Narbonne and Urgell for his kin and the abbey of Canigó, Raymond\'s wars with the viscounts and his pact with Barcelona (1058), until his death (1068).',
             '自奥利巴·卡夫雷塔分国（988年；贝萨卢分出）起：托拉之战（1003年），威弗雷德二世为其亲族购得纳博讷与乌赫尔之主教职及卡尼古修道院，雷蒙与诸子爵之战及与巴塞罗那之协定（1058年），至其卒（1068年）止。'),
           P(1068, 1117, 'William I to Bernard William', '纪尧姆一世至贝尔纳·纪尧姆',
             'From William I\'s accession (1068): the war with Roussillon over Cuixà, Vilafranca de Conflent (c. 1090), William Jordan in the First Crusade and at Tripoli, Bernard William and the dispute over Besalú (1111), until his death (1117).',
             '自纪尧姆一世即位（1068年）起：为库克萨与鲁西永之战，孔夫伦特自由镇（约1090年），纪尧姆·若尔当参与第一次十字军并领的黎波里，贝尔纳·纪尧姆与贝萨卢之争（1111年），至其卒（1117年）止。')],
          W + ';' + GEC_CER, 'County of Cerdanya, 897–1117 (S250 C058, R4 b)')
assert CER == 'P02141', CER
# ---- Ribagorza (D3 a)
RIB = add({'name_en': 'County of Ribagorza', 'name_zh': '里瓦戈萨伯国', 'present_day_codes': 'ESP', 'founder_en': 'Bernard I', 'founder_zh': '贝尔纳一世',
           'enwiki': 'County of Ribagorza', 'wikidata': 'Q1297894'},
          [SP(920, 1018, X, X, PR, W + ';' + GEC_RIB,
              'S250 C058 (R4 b). Held with Pallars by Raymond I from 872, Ribagorza went whole at his death (920) to his sons Bernard I and Miro (D3 a: the '
              'county splits off from Pallars, P02139). Bernard\'s marriage to Toda of Aragon brought the claim to Sobrarbe; his heirs restored the see of '
              'Roda (956) and defended the valleys against Córdoba. After the line\'s failure, Sancho García of Castile installed his cousin William Isarn '
              '(c. 1010), whom the men of the Val d\'Aran killed (1017); Mayor García and her husband Raymond III of Pallars Jussà claimed it. Ends when Sancho '
              'III of Pamplona occupied the county (1018); he held the whole by conquest and submission by about 1025, and his son Gonzalo\'s Sobrarbe and '
              'Ribagorza (1035–1045) is recorded (D6 a).' + ADD_TIER[:-1] + ' the 10th century (the Alaó and Roda charters; the Roda Codex genealogy).',
              'S250 C058（R4 b）。里瓦戈萨自872年与帕利亚尔斯同为雷蒙一世所领，其卒（920年）后完整归其子贝尔纳一世与米罗（D3 a：伯国自帕利亚尔斯分出，P02139）。贝尔纳娶阿拉贡之托达，得索夫拉韦'
              '之继承主张；其后嗣复设罗达主教区（956年）并守诸河谷抵御科尔多瓦。本支绝嗣后，卡斯蒂利亚之桑乔·加西亚立其表弟纪尧姆·伊萨恩（约1010年），后者为阿兰谷之民所杀（1017年）；马约尔·'
              '加西亚及其夫下帕利亚尔斯之雷蒙三世主张继承。1018年潘普洛纳之桑乔三世占据伯国而止；约1025年其以征服与臣服尽有全境，其子贡萨洛之索夫拉韦与里瓦戈萨（1035—1045年）另记（D6 a）。'
              + ADD_TIER_ZH + '10世纪（阿拉奥与罗达特许状；罗达抄本之谱系）。')],
          [P(920, 1018, 'Bernard I and his heirs', '贝尔纳一世及其后嗣',
             'From Raymond I\'s division (920): Bernard I and Miro, Sobrarbe through Toda, the see of Roda (956), Humfred, Arnold, Isarn and Tota, the Castilian intervention and William Isarn (c. 1010), until Sancho III occupied the county (1018).',
             '自雷蒙一世分国（920年）起：贝尔纳一世与米罗，经托达得索夫拉韦，罗达主教区（956年），胡姆弗雷德、阿诺德、伊萨恩与托塔，卡斯蒂利亚之干预与纪尧姆·伊萨恩（约1010年），至桑乔三世占据伯国（1018年）止。')],
          W + ';' + GEC_RIB, 'County of Ribagorza, 920–1018 (S250 C058, R4 b; D3 a)')
assert RIB == 'P02142', RIB
# ---- Besalú (D5 a)
BES = add({'name_en': 'County of Besalú', 'name_zh': '贝萨卢伯国', 'present_day_codes': 'ESP;FRA', 'founder_en': 'Bernard I', 'founder_zh': '贝尔纳一世',
           'enwiki': 'County of Besalú', 'wikidata': 'Q1541642'},
          [SP(988, 1111, X, X, PR, W + ';' + GEC_BES + ';' + RAH_BES,
              'S250 C058 (R4 b). Besalú had counts of its own from Wilfred the Hairy\'s brother Radulf (878–913), but Wilfred installed him and from 913 it '
              'was held by the house of Cerdanya, "linked" to it (GEC; members). Oliba Cabreta\'s division (988) gave it with Vallespir, Fenouillèdes and '
              'Peyrepertuse to his eldest son Bernard I Tallaferro, founding "an independent dynasty" (GEC): he fought at Torà (1003), arbitrated the war of '
              'Empúries and Roussillon (1019–1020), obtained a see of his own from Benedict VIII (1017), and the county minted its own coin (969–1111). '
              'Cerdanya\'s claim to suzerainty (raised in 1111) was nominal (I1; D5 a; under D5 b the county would be recorded as Cerdanya\'s feudatory). '
              'Ends when Bernard III died and by the pact of his betrothal to Ramon Berenguer III\'s daughter Ximena (1107) the county passed to Barcelona '
              '(1111).' + ADD_TIER[:-1] + ' 988 (Bernard\'s charters; the papal privilege of 1017).',
              'S250 C058（R4 b）。贝萨卢自多毛者威弗雷德之弟拉杜尔夫（878—913年）起即有本伯爵，然其为威弗雷德所立，913年起由塞尔达尼亚家族领有，与之“相连”（加泰罗尼亚大百科；成员）。'
              '奥利巴·卡夫雷塔分国（988年）以之连同巴利斯佩尔、弗努耶德与佩雷佩尔蒂斯予其长子“铁斩者”贝尔纳一世，开“独立王朝”（加泰罗尼亚大百科）：其参与托拉之战（1003年），调停恩普里斯与'
              '鲁西永之战（1019—1020年），获本笃八世准设本主教区（1017年），伯国自行铸币（969—1111年）。塞尔达尼亚之宗主权主张（1111年提出）为名义（I1；D5 a；依D5 b则伯国作为塞尔达尼亚之封臣另记）。'
              '1111年贝尔纳三世卒，依其与拉蒙·贝伦格尔三世之女希梅娜订婚之协定（1107年）伯国归巴塞罗那而止。' + ADD_TIER_ZH + '988年（贝尔纳之特许状；1017年教宗特权）。')],
          [P(988, 1052, 'Bernard I Tallaferro and William I', '“铁斩者”贝尔纳一世与纪尧姆一世',
             'From Oliba Cabreta\'s division (988): Ripoll annexed (1002), Torà (1003), the see of Besalú (1017–1020), the peace between Empúries and Roussillon, William I the Fat, until his death (1052).',
             '自奥利巴·卡夫雷塔分国（988年）起：并里波尔（1002年），托拉之战（1003年），贝萨卢主教区（1017—1020年），恩普里斯与鲁西永之和议，胖子纪尧姆一世，至其卒（1052年）止。'),
           P(1052, 1111, 'William II, Bernard II and Bernard III', '纪尧姆二世、贝尔纳二世与贝尔纳三世',
             'From William II\'s accession (1052): his murder (1066), Bernard II\'s gift of the abbeys to the papacy, the Romanesque of Besalú, Bernard III\'s betrothal pact with Barcelona (1107), until his death (1111).',
             '自纪尧姆二世即位（1052年）起：其遇刺（1066年），贝尔纳二世以诸修道院献教宗，贝萨卢之罗马式建筑，贝尔纳三世与巴塞罗那之订婚协定（1107年），至其卒（1111年）止。')],
          W + ';' + GEC_BES, 'County of Besalú, 988–1111 (S250 C058, R4 b; D5 a)')
assert BES == 'P02143', BES
# ---- Roussillon
ROU = add({'name_en': 'County of Roussillon', 'name_zh': '鲁西永伯国', 'present_day_codes': 'FRA', 'founder_en': 'Giselbert I', 'founder_zh': '吉塞尔贝特一世',
           'enwiki': 'County of Roussillon', 'wikidata': 'Q1541813'},
          [SP(991, 1172, X, X, PR, W + ';' + GEC_ROS,
              'S250 C058 (R4 b). Roussillon\'s counts were royal appointees, then Wilfred\'s brother Miro the Elder (878–895/896), and from 895/896 the '
              'counts of Empúries held it with their own county (P02138). Gausfred I\'s division (991) gave it to his son Giselbert I, a line of its own; '
              'the division "was irreversible" (Spanish sources). The counts kept their own succession, revenue and coinage, defended the county against '
              'Hugh I of Empúries (1014–1020), fought Cerdanya over Cuixà and made treaties with Empúries (1075, 1085); Girard I went on the First Crusade. '
              'Girard II, "the last de facto independent count" (enwiki), did homage to Alfonso II and bequeathed him the county on the advice of his '
              'nobles; ends at his death (1172). The later counts of Roussillon (1209–1242) were appanagists of the royal house.'
              + ADD_TIER[:-1] + ' 991 (Gausfred I\'s will of 989 and the charters of Giselbert I).',
              'S250 C058（R4 b）。鲁西永之伯爵先为国王所任，后为威弗雷德之弟老米罗（878—895/896年），895/896年起由恩普里斯伯爵与本伯国同领（P02138）。高斯弗雷德一世分国（991年）以之予其子'
              '吉塞尔贝特一世，自成一支；此分割“不可逆转”（西班牙文资料）。诸伯爵保有自身继承、财政与铸币，抵御恩普里斯之于格一世（1014—1020年），为库克萨与塞尔达尼亚交战，并与恩普里斯订约'
              '（1075、1085年）；吉拉尔一世参与第一次十字军。吉拉尔二世为“最后一位事实独立之伯爵”（英文维基），向阿方索二世称臣，并依贵族之议以伯国遗之；1172年其卒而止。其后之鲁西永伯爵'
              '（1209—1242年）为王室之亲王封臣。' + ADD_TIER_ZH + '991年（高斯弗雷德一世989年遗嘱与吉塞尔贝特一世之特许状）。')],
          [P(991, 1074, 'Giselbert I and Gausfred II', '吉塞尔贝特一世与高斯弗雷德二世',
             'From Gausfred I\'s division (991): Hugh I of Empúries\' invasion and the peace of 1019–1020, the Truce of God at Toulouges (1027), Perpignan the comital residence, until Gausfred II\'s death (c. 1074).',
             '自高斯弗雷德一世分国（991年）起：恩普里斯之于格一世入侵与1019—1020年和议，图卢热之上帝休战（1027年），佩皮尼昂为伯爵驻地，至高斯弗雷德二世卒（约1074年）止。'),
           P(1074, 1172, 'Giselbert II to Girard II', '吉塞尔贝特二世至吉拉尔二世',
             'From Giselbert II\'s accession (c. 1074): the convenientiae with Empúries (1075, 1085), the chapter of Perpignan (1102), Girard I in the First Crusade, Gausfred III, Girard II\'s homage to Alfonso II, until his death and bequest (1172).',
             '自吉塞尔贝特二世即位（约1074年）起：与恩普里斯之协定（1075、1085年），佩皮尼昂教士团（1102年），吉拉尔一世参与第一次十字军，高斯弗雷德三世，吉拉尔二世向阿方索二世称臣，至其卒并遗赠（1172年）止。')],
          W + ';' + GEC_ROS, 'County of Roussillon, 991–1172 (S250 C058, R4 b)')
assert ROU == 'P02144', ROU
# ---- Pallars Jussà and Pallars Sobirà (D3 a, D1 a)
PJ = add({'name_en': 'County of Pallars Jussà', 'name_zh': '下帕利亚尔斯伯国', 'present_day_codes': 'ESP', 'founder_en': 'Raymond III', 'founder_zh': '雷蒙三世',
          'enwiki': 'County of Pallars Jussà', 'wikidata': 'Q2068891'},
         [SP(1011, 1192, X, X, PR, W + ';' + GEC_PAL,
             'S250 C058 (R4 b; D3 a). Sunyer I divided the county of Pallars between his sons (1011): the elder, Raymond III, received the richer lower valley '
             'with its frontier against the Muslims of the Conca de Tremp, its seat at Segur. Raymond IV lost most of his castles to Artau I of Pallars Sobirà, '
             'his rebel nobles and Ermengol III of Urgell, and regained them with Muslim help; the two counts made a series of convenientiae (1064, c. 1080, '
             '1094). Bernard Raymond fell at Corbins with Ramon Berenguer III (1124/1126); Arnold Mir moved in Alfonso I\'s orbit and served Ramon Berenguer '
             'IV and Alfonso II. Ends when the countess Dulce de So gave the county to Alfonso II with the consent of its knights (27 May 1192), "the last '
             'major county to be annexed to the Crown" (enwiki).' + ADD_TIER[:-1] + ' 1011 (Sunyer I\'s testament; the oath charters of Raymond III and IV).',
             'S250 C058（R4 b；D3 a）。苏尼耶尔一世将帕利亚尔斯伯国分予诸子（1011年）：长子雷蒙三世得较富之下游河谷，与特伦普盆地之穆斯林接壤，驻塞古尔。雷蒙四世之城堡大多失于上帕利亚尔斯之'
             '阿陶一世、其叛乱贵族与乌赫尔之埃尔门戈尔三世，借穆斯林之助复得；两伯爵订立一系列协定（1064年、约1080年、1094年）。贝尔纳·雷蒙随拉蒙·贝伦格尔三世战死于科尔宾斯（1124/1126年）；'
             '阿诺德·米尔周旋于阿方索一世，并效力于拉蒙·贝伦格尔四世与阿方索二世。1192年5月27日女伯爵杜尔塞·德索经骑士同意以伯国赠阿方索二世而止，为“最后并入王室之大伯国”（英文维基）。'
             + ADD_TIER_ZH + '1011年（苏尼耶尔一世之遗嘱；雷蒙三世与四世之誓约文书）。')],
         [P(1011, 1098, 'Raymond III and Raymond IV', '雷蒙三世与雷蒙四世',
            'From Sunyer I\'s division (1011): the frontier left to Arnau Mir de Tost, the war with Artau I of Pallars Sobirà and the rebel nobles, the loss and recovery of Segur, the convenientiae (1064, 1094), until Raymond IV\'s death (1098).',
            '自苏尼耶尔一世分国（1011年）起：边疆让予阿尔瑙·米尔·德托斯特，与上帕利亚尔斯之阿陶一世及叛乱贵族之战，塞古尔之失与复得，诸协定（1064、1094年），至雷蒙四世卒（1098年）止。'),
          P(1098, 1192, 'Arnold Raymond to Dulce de So', '阿诺德·雷蒙至杜尔塞·德索',
            'From the joint accession of Arnold Raymond and Peter Raymond (1098): Bernard Raymond\'s death at Corbins, Arnold Mir and Fraga, Vilanova de Pallars (c. 1161), the Hospitaller bequest repudiated, until Dulce de So gave the county to Alfonso II (1192).',
            '自阿诺德·雷蒙与佩德罗·雷蒙共同即位（1098年）起：贝尔纳·雷蒙战死于科尔宾斯，阿诺德·米尔与弗拉加，帕利亚尔斯新城（约1161年），拒医院骑士团之遗赠，至杜尔塞·德索以伯国赠阿方索二世（1192年）止。')],
         W + ';' + GEC_PAL, 'County of Pallars Jussà, 1011–1192 (S250 C058, R4 b; D3 a)')
assert PJ == 'P02145', PJ
PS = add({'name_en': 'County of Pallars Sobirà', 'name_zh': '上帕利亚尔斯伯国', 'present_day_codes': 'ESP', 'founder_en': 'William II', 'founder_zh': '纪尧姆二世',
          'enwiki': 'County of Pallars Sobirà', 'wikidata': 'Q2069303'},
         [SP(1011, 1487, X, X, PR, W + ';' + GEC_PAL,
             'S250 C058 (R4 b; D3 a). The younger son of Sunyer I, William II, received the upper valley of the Noguera Pallaresa, the old heartland of '
             'Pallars, at the division of 1011; Artau I made war on Pallars Jussà until his death (1081). Guillemina sold the county to her husband Roger of '
             'Comminges (Couserans), whose house ruled from 1229 (Ph2 b), and Sibil·la\'s marriage to Hugh of Mataplana (1297) brought the third house; the '
             'counts repelled three attacks of the viscounts of Couserans backed by Foix and the French crown (1298–1332). James II\'s intervention of 1295 '
             'settled a disputed succession within the house (investiture, I5 V1); the count-kings\' overlordship otherwise nominal (I1). Hugh Roger III led the '
             'army of the Council of the Principality against John II (1462–1472) and kept up the war from Pallars with French support (1475–1487); ends when he '
             'was defeated and lost the county to the Crown (1487; his wife held Valencia d\'Àneu to 1491, when it passed to the Cardona as the Marquisate of '
             'Pallars) (D1 a; under D1 b the county would end in 1283).' + ADD_TIER[:-1] + ' 1011 (Sunyer I\'s testament; the convenientiae of 1064).',
             'S250 C058（R4 b；D3 a）。苏尼耶尔一世之幼子纪尧姆二世于1011年分国时得帕利亚尔斯旧核心之帕利亚雷萨河上游河谷；阿陶一世与下帕利亚尔斯交战至其卒（1081年）。吉列米娜将伯国售予其夫'
             '科曼日（库塞朗）的罗杰，其家族自1229年起统治（Ph2 b），西比拉嫁马塔普拉纳的于格（1297年）带来第三家族；诸伯爵击退得富瓦与法兰西王室支持之库塞朗子爵之三次进攻（1298—1332年）。'
             '海梅二世1295年之干预解决本家族内之继承争端（授封，I5 V1）；伯爵—国王之宗主权其余时间为名义（I1）。于格·罗杰三世统率加泰罗尼亚公国议会之军对抗胡安二世（1462—1472年），并借法国之助'
             '于帕利亚尔斯持续作战（1475—1487年）；1487年战败失伯国于王室而止（其妻守巴伦西亚德阿内乌至1491年，后归卡尔多纳家族为帕利亚尔斯侯国）（D1 a；依D1 b则伯国于1283年终止）。'
             + ADD_TIER_ZH + '1011年（苏尼耶尔一世之遗嘱；1064年之协定）。')],
         [P(1011, 1081, 'William II to Artau I', '纪尧姆二世至阿陶一世',
            'From Sunyer I\'s division (1011): William II and Bernard II, Artau I\'s war on Pallars Jussà with the barons and Ermengol III of Urgell, the convenientiae of 1064, until his death (1081).',
            '自苏尼耶尔一世分国（1011年）起：纪尧姆二世与贝尔纳二世，阿陶一世联合诸男爵与乌赫尔之埃尔门戈尔三世攻下帕利亚尔斯，1064年之协定，至其卒（1081年）止。'),
          P(1081, 1229, 'Artau II to Guillemina', '阿陶二世至吉列米娜',
            'From Artau II\'s accession (1081): peace with Pallars Jussà, Artau III and Artau IV, Bernard III, Guillemina and her sale of the county to Roger of Comminges, until his accession (1229).',
            '自阿陶二世即位（1081年）起：与下帕利亚尔斯和平，阿陶三世与阿陶四世，贝尔纳三世，吉列米娜及其将伯国售予科曼日的罗杰，至后者即位（1229年）止。'),
          P(1229, 1330, 'The house of Comminges', '科曼日家族',
            'From Roger I\'s accession (1229; Ph2 b): Roger II, Arnau Roger I\'s wars, the disputed succession settled by James II (1295), Sibil·la and Hugh of Mataplana against the Couserans, Foix and France (1298–1332), until her death (1330).',
            '自罗杰一世即位（1229年；Ph2 b）起：罗杰二世，阿尔瑙·罗杰一世之战事，海梅二世解决继承争端（1295年），西比拉与马塔普拉纳的于格对抗库塞朗、富瓦与法兰西（1298—1332年），至其卒（1330年）止。'),
          P(1330, 1451, 'The house of Mataplana', '马塔普拉纳家族',
            'From Arnau Roger II\'s accession (1330; Ph2 b): the end of the Couserans wars, Hugh Roger I against Castile (1363), Hugh Roger II, Roger Bernard I, Bernard Roger I and Arnau Roger IV, until his death (1451).',
            '自阿尔瑙·罗杰二世即位（1330年；Ph2 b）起：库塞朗之战结束，于格·罗杰一世抵御卡斯蒂利亚（1363年），于格·罗杰二世，罗杰·贝尔纳一世，贝尔纳·罗杰一世与阿尔瑙·罗杰四世，至其卒（1451年）止。'),
          P(1451, 1487, 'Hugh Roger III', '于格·罗杰三世',
            'From Hugh Roger III\'s accession (1451): the Catalan Civil War with Hugh Roger as captain general of the Principality (1462–1472), his captivity (1466–1470), the war from Pallars with French help, until his defeat and the loss of the county (1487).',
            '自于格·罗杰三世即位（1451年）起：加泰罗尼亚内战中于格·罗杰任公国总司令（1462—1472年），其被俘（1466—1470年），借法国之助于帕利亚尔斯作战，至其战败失伯国（1487年）止。')],
         W + ';' + GEC_PAL, 'County of Pallars Sobirà, 1011–1487 (S250 C058, R4 b; D1 a, D3 a)')
assert PS == 'P02146', PS
NEW = (EMP, PAL, URG, CER, RIB, BES, ROU, PJ, PS)

# ------------------------------------------------------------------ 2. re-phasing of Barcelona (§1a; Ph2 at the personal unions, Ph3 elsewhere)
PH = {}
PH[BCN] = d.rephase(BCN, [
    P(878, 947, 'Wilfred the Hairy and his sons', '多毛者威弗雷德及其诸子',
      'From Wilfred\'s grant of Barcelona, Girona and Osona (878): the resettlement of Osona and the see of Vic (886), Ripoll (888), his death fighting Lleida (897), Wilfred II Borrell and Sunyer\'s campaigns, until Sunyer\'s retirement (947).',
      '自威弗雷德受封巴塞罗那、赫罗纳与奥索纳（878年）起：重新垦殖奥索纳与复设比克主教区（886年），里波尔（888年），其战死于莱里达之役（897年），威弗雷德二世·博雷尔与苏尼耶尔之征战，至苏尼耶尔退隐（947年）止。'),
    P(947, 1017, 'Borrell II and Ramon Borrell', '博雷尔二世与拉蒙·博雷尔',
      'From Sunyer\'s retirement (947): Miro and Borrell II, Urgell held with Barcelona (948–992), the embassies to Córdoba, Almanzor\'s sack of Barcelona (985) and the fealty not renewed to Hugh Capet (988), Torà (1003) and the expedition to Córdoba (1010), until Ramon Borrell\'s death (1017).',
      '自苏尼耶尔退隐（947年）起：米罗与博雷尔二世，与巴塞罗那同领乌赫尔（948—992年），遣使科尔多瓦，曼苏尔劫掠巴塞罗那（985年）与未向于格·卡佩续表效忠（988年），托拉之战（1003年）与远征科尔多瓦（1010年），至拉蒙·博雷尔卒（1017年）止。'),
    P(1017, 1076, 'Ermesinde and Ramon Berenguer I', '埃尔梅森德与拉蒙·贝伦格尔一世',
      'From Ramon Borrell\'s death (1017): Ermesinde\'s regencies, the Peace and Truce of God, the revolt of Mir Geribert (1040–1059), the parias of the taifas, the purchase of Carcassonne and Razès (1067–1070) and the first Usatges, until Ramon Berenguer I\'s death (1076).',
      '自拉蒙·博雷尔卒（1017年）起：埃尔梅森德摄政，上帝和平与休战，米尔·赫里贝特之叛（1040—1059年），诸泰法之贡金，购得卡尔卡松与拉泽斯（1067—1070年）与最初之《巴塞罗那惯例》，至拉蒙·贝伦格尔一世卒（1076年）止。'),
    P(1076, 1112, 'The twin counts and Ramon Berenguer III', '孪生伯爵与拉蒙·贝伦格尔三世',
      'From Ramon Berenguer I\'s death (1076): the joint rule of the twins, the murder of Ramon Berenguer II (1082), Berenguer Ramon II as guardian and his defeat by the Cid, Tarragona, Ramon Berenguer III and Besalú (1111), until his marriage to Douce of Provence (1112).',
      '自拉蒙·贝伦格尔一世卒（1076年）起：孪生兄弟共治，拉蒙·贝伦格尔二世遇刺（1082年），贝伦格尔·拉蒙二世为监护人及其败于熙德，塔拉戈纳，拉蒙·贝伦格尔三世与贝萨卢（1111年），至其娶普罗旺斯的杜塞（1112年）止。'),
    P(1112, 1131, 'Barcelona and Provence', '巴塞罗那与普罗旺斯',
      'From Ramon Berenguer III\'s marriage to Douce (1112; a personal union with Provence): the Balearic expedition with Pisa (1113–1115), Cerdanya (1117), the restoration of Tarragona, Corbins (1126), until his death and the division of his lands (1131).',
      '自拉蒙·贝伦格尔三世娶杜塞（1112年；与普罗旺斯为君合国）起：与比萨远征巴利阿里群岛（1113—1115年），塞尔达尼亚（1117年），复建塔拉戈纳，科尔宾斯之战（1126年），至其卒并分其领地（1131年）止。'),
    P(1131, 1137, 'Ramon Berenguer IV before the union', '联合前之拉蒙·贝伦格尔四世',
      'From Ramon Berenguer IV\'s accession (1131; Provence to his brother), the young count and the crisis after Alfonso I\'s death (1134), until his betrothal to Petronilla (1137).',
      '自拉蒙·贝伦格尔四世即位（1131年；普罗旺斯归其弟）起：少年伯爵与阿方索一世卒后之危机（1134年），至其与佩特罗尼拉订婚（1137年）止。',
      short=('a mandatory boundary (Ph2: the unions with Provence and with Aragon)', '强制分界（Ph2：与普罗旺斯及与阿拉贡之联合）')),
    P(1137, 1162, 'The union with Aragon', '与阿拉贡之联合',
      'From the betrothal to Petronilla (1137; a personal union with Aragon): Ramon Berenguer IV as prince of Aragon, the conquests of Tortosa (1148) and Lleida (1149), the treaty of Tudilén (1151), until his death (1162).',
      '自与佩特罗尼拉订婚（1137年；与阿拉贡为君合国）起：拉蒙·贝伦格尔四世为阿拉贡亲王，征服托尔托萨（1148年）与莱里达（1149年），图迪伦条约（1151年），至其卒（1162年）止。')],
    source=W + ';' + TAC_ARA)
for pid_ in NEW:
    PH[pid_] = [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: the 14 legacy rows of Barcelona checked; the counts' rows added (a source on every row)
LIST = {BCN: 'Count of Barcelona', URG: 'Counts of Urgell', EMP: 'County of Empúries', ROU: 'Counts of Roussillon', CER: 'County of Cerdanya',
        BES: 'County of Besalú', PAL: 'County of Pallars', RIB: 'County of Ribagorza', PJ: 'County of Pallars Jussà', PS: 'County of Pallars Sobirà'}
LIST_ZH = {BCN: '巴塞罗那伯爵', URG: '乌赫尔伯爵', EMP: '恩普里斯伯国', ROU: '鲁西永伯爵', CER: '塞尔达尼亚伯国', BES: '贝萨卢伯国', PAL: '帕利亚尔斯伯国',
           RIB: '里瓦戈萨伯国', PJ: '下帕利亚尔斯伯国', PS: '上帕利亚尔斯伯国'}
SRC = {BCN: W + ';' + TAC_ARA + ';' + HF_BCN, URG: W + ';' + GEC_URG, EMP: W + ';' + GEC_EMP, ROU: W + ';' + GEC_ROS, CER: W + ';' + GEC_CER, BES: W + ';' + GEC_BES,
       PAL: W + ';' + GEC_PAL, RIB: W + ';' + GEC_RIB, PJ: W + ';' + GEC_PAL, PS: W + ';' + GEC_PAL}
def yr(s, e, sp, ep):
    a = ('fl. ' if sp == 'floruit' else 'c. ' if sp == 'circa' else '') + (str(s) if s != '' else '?')
    b = ('c. ' if ep == 'circa' else '') + (str(e) if e != '' else '?')
    return a if (s == e and sp == 'floruit') else f'{a}–{b}'
def yr_zh(s, e, sp, ep):
    a = ('约' if sp in ('floruit', 'circa') else '') + (f'{s}年' if s != '' else '？')
    b = ('约' if ep == 'circa' else '') + (f'{e}年' if e != '' else '？')
    return a + ('在位' if sp == 'floruit' else '') if (s == e and sp == 'floruit') else f'{a}—{b}'
CI = 'circa'
# (legacy ruler_id or None, polity, role, title, name_en, name_zh, start, end, start_precision, end_precision, certainty, comment_en, comment_zh[, extra source])
ROWS = [
    # --- Barcelona (14 legacy rows; Tacitus and the History Files agree on the order, the History Files dating several reigns by their charters)
    ('R006005', BCN, MON, COUNT, 'Wilfred I', '威尔弗雷德一世', 878, 897, X, X, C, 'the Hairy; count of Urgell and Cerdanya from 870, of Barcelona, Girona and Osona from 878; died fighting Lleida', '多毛者；870年起为乌赫尔与塞尔达尼亚伯爵，878年起兼领巴塞罗那、赫罗纳与奥索纳；战死于莱里达之役'),
    ('R006006', BCN, MON, COUNT, 'Wilfred II', '威尔弗雷德二世', 897, 911, X, X, C, 'Wilfred II Borrell (Borrell I), died 26 April 911', '威弗雷德二世·博雷尔（博雷尔一世），911年4月26日卒'),
    ('R006007', BCN, MON, COUNT, 'Sunyer', '苏尼耶尔', 911, 947, X, X, C, 'retired to a monastery (947), died 950', '退隐修道院（947年），950年卒'),
    ('R006008', BCN, MON, COUNT, 'Miro I', '米罗一世', 947, 966, X, X, C, 'jointly with his brother Borrell II; also count of Urgell from 948', '与其弟博雷尔二世共治；948年起兼为乌赫尔伯爵'),
    ('R006009', BCN, MON, COUNT, 'Borrell II', '博雷尔二世', 947, 992, X, X, C, 'jointly with Miro to 966 and with Ramon Borrell from 988; did not renew his fealty to Hugh Capet (988)', '966年前与米罗共治，988年起与拉蒙·博雷尔共治；未向于格·卡佩续表效忠（988年）'),
    ('R006010', BCN, MON, COUNT, 'Ramon Borrell', '拉蒙·博雷尔', 988, 1017, X, X, C, 'jointly with his father 988–992 (Tacitus and the History Files: from 992); died 8 September 1017', '988—992年与其父共治（塔西佗图集与History Files：自992年）；1017年9月8日卒'),
    ('R006011', BCN, RGT, REGT, 'Ermesinde of Carcassonne', '卡尔卡松的埃尔梅森德', 1017, 1021, X, X, C, 'regent for her son Berenguer Ramon I', '为其子贝伦格尔·拉蒙一世摄政'),
    ('R006012', BCN, MON, COUNT, 'Berenguer Ramon I', '贝伦格尔·拉蒙一世', 1017, 1035, X, X, C, 'the Crooked; died 31 March 1035', '驼背者；1035年3月31日卒'),
    ('R006013', BCN, RGT, REGT, 'Ermesinde of Carcassonne', '卡尔卡松的埃尔梅森德', 1035, 1039, X, X, C, 'regent for her grandson Ramon Berenguer I', '为其孙拉蒙·贝伦格尔一世摄政'),
    ('R006014', BCN, MON, COUNT, 'Ramon Berenguer I', '拉蒙·贝伦格尔一世', 1035, 1076, X, X, C, 'the Old; the first Usatges; died 26 June 1076', '老者；最初之《巴塞罗那惯例》；1076年6月26日卒'),
    ('R006015', BCN, MON, COUNT, 'Ramon Berenguer II', '拉蒙·贝伦格尔二世', 1076, 1082, X, X, C, 'Towhead; jointly with his twin; murdered 6 December 1082', '麻头；与其孪生兄弟共治；1082年12月6日遇刺'),
    ('R006016', BCN, MON, COUNT, 'Berenguer Ramon II', '贝伦格尔·拉蒙二世', 1076, 1097, X, X, C, 'the Fratricide; guardian of his nephew from 1082 (the History Files: Ramon Berenguer III from 1086); died in Jerusalem', '弑兄者；1082年起为其侄之监护人（History Files：拉蒙·贝伦格尔三世自1086年起）；卒于耶路撒冷'),
    ('R006017', BCN, MON, COUNT, 'Ramon Berenguer III', '拉蒙·贝伦格尔三世', 1082, 1131, X, X, C, 'the Great; jointly with his uncle to 1097; count of Besalú from 1111, Cerdanya from 1117 and Provence from 1112', '大者；1097年前与其叔共治；1111年起兼领贝萨卢，1117年起兼领塞尔达尼亚，1112年起兼领普罗旺斯'),
    ('R006018', BCN, MON, COUNT, 'Ramon Berenguer IV', '拉蒙·贝伦格尔四世', 1131, 1162, X, X, C, 'the Saint; prince of Aragon from 1137; died 6 August 1162', '圣者；1137年起为阿拉贡亲王；1162年8月6日卒'),
    # --- Empúries
    (None, EMP, MON, COUNT, 'Sunyer II', '苏尼耶尔二世', 862, 915, X, X, C, 'appointed by Charles the Bald with his brother Dela; count of Roussillon from 895/896', '与其兄德拉同受秃头查理任命；895/896年起兼为鲁西永伯爵'),
    (None, EMP, MON, COUNT, 'Dela', '德拉', 862, 894, X, CI, PR, 'co-count with his brother (GEC: to 894 or 895)', '与其弟共为伯爵（加泰罗尼亚大百科：至894或895年）'),
    (None, EMP, MON, COUNT, 'Bencion', '本西翁', 915, 916, X, X, C, 'son of Sunyer II, jointly with his brother', '苏尼耶尔二世之子，与其弟共治'),
    (None, EMP, MON, COUNT, 'Gausbert', '高斯贝特', 915, 931, X, X, C, 'son of Sunyer II', '苏尼耶尔二世之子'),
    (None, EMP, MON, COUNT, 'Gausfred I', '高斯弗雷德一世', 931, 991, X, X, C, 'count of Empúries, Peralada and Roussillon; will of 989, alive in 991 (the list: to 989)', '恩普里斯、佩拉拉达与鲁西永伯爵；989年立遗嘱，991年仍在世（列表：至989年）'),
    (None, EMP, MON, COUNT, 'Hugh I', '于格一世', 991, 1040, X, X, C, 'invaded Roussillon (1014–1020)', '入侵鲁西永（1014—1020年）'),
    (None, EMP, MON, COUNT, 'Ponç I', '庞斯一世', 1040, 1078, X, X, C, 'the first count of Empúries to do homage to Barcelona (GEC); gave Peralada to his son Berengar', '首位向巴塞罗那称臣之恩普里斯伯爵（加泰罗尼亚大百科）；以佩拉拉达予其子贝伦加尔'),
    (None, EMP, MON, COUNT, 'Hugh II', '于格二世', 1078, 1116, X, X, C, 'moved the seat to Castelló (1079); minted the comital coin', '迁驻卡斯特略（1079年）；铸伯爵钱币'),
    (None, EMP, MON, COUNT, 'Ponç II', '庞斯二世', 1116, 1154, X, X, C, 'also numbered Ponç Hug I', '亦称庞斯·于格一世'),
    (None, EMP, MON, COUNT, 'Hugh III', '于格三世', 1154, 1173, X, X, C, '', ''),
    (None, EMP, MON, COUNT, 'Ponç III', '庞斯三世', 1173, 1200, X, X, C, '', ''),
    (None, EMP, MON, COUNT, 'Ponç Hug d\'Entença', '恩滕萨的庞斯·于格', 1173, 1175, X, X, PR, 'associated in the county (Ponç Hug II)', '共治伯国（庞斯·于格二世）'),
    (None, EMP, MON, COUNT, 'Hugh IV', '于格四世', 1200, 1230, X, X, C, 'in the conquest of Majorca (1229)', '参与征服马略卡（1229年）'),
    (None, EMP, MON, COUNT, 'Ponç IV', '庞斯四世', 1230, 1269, X, X, C, 'also numbered Ponç Hug III', '亦称庞斯·于格三世'),
    (None, EMP, MON, COUNT, 'Hugh V', '于格五世', 1269, 1277, X, X, C, '', ''),
    (None, EMP, MON, COUNT, 'Ponç V', '庞斯五世', 1277, 1313, X, X, C, 'also numbered Ponç Hug IV; viscount of Bas; revolted against James II and submitted (1306)', '亦称庞斯·于格四世；巴斯子爵；反叛海梅二世后屈服（1306年）'),
    (None, EMP, MON, COUNT, 'Ponç VI', '庞斯六世', 1313, 1322, X, X, C, 'Ponç Hug V Malgaulí, the last of the original line', '庞斯·于格五世“马尔高利”，原支系之末'),
    (None, EMP, RIV, COUNTESS, 'Marquesa of Empúries', '恩普里斯的马尔克萨', 1322, 1325, X, X, DI, 'disputed the succession with Hugh VI (the list: 1322–1327)', '与于格六世争继承（列表：1322—1327年）'),
    (None, EMP, MON, COUNT, 'Hugh VI', '于格六世', 1322, 1325, X, X, C, 'of a collateral branch; sold the county to the infante Peter (1325) for Pego, Xaló and Laguar', '旁支；以伯国售予佩德罗王子（1325年），换取佩戈、哈洛与拉瓜尔'),
    # --- Pallars
    (None, PAL, MON, COUNT, 'Raymond I', '雷蒙一世', 872, 920, X, X, C, 'count of Pallars and Ribagorza (GEC numbers him Ramon II)', '帕利亚尔斯与里瓦戈萨伯爵（加泰罗尼亚大百科称拉蒙二世）'),
    (None, PAL, MON, COUNT, 'Isarn', '伊萨恩', 920, 948, X, CI, PR, 'associated with his father from 918 after his captivity at Tudela (904–918)', '于图德拉被囚（904—918年）后自918年起与其父共治'),
    (None, PAL, MON, COUNT, 'Lope I', '洛佩一世', 920, 947, X, CI, PR, 'jointly with his brother Isarn', '与其兄伊萨恩共治'),
    (None, PAL, MON, COUNT, 'William I', '纪尧姆一世', 947, 950, CI, CI, PR, 'son of Isarn (GEC); died without heirs', '伊萨恩之子（加泰罗尼亚大百科）；无嗣而卒'),
    (None, PAL, RGT, REGT, 'Goldregot', '戈尔德雷戈特', 950, 963, CI, X, PR, 'regent for her sons Raymond II, Borrell I and Sunyer I (GEC); daughter of Miro II of Cerdanya', '为其子雷蒙二世、博雷尔一世与苏尼耶尔一世摄政（加泰罗尼亚大百科）；塞尔达尼亚之米罗二世之女'),
    (None, PAL, MON, COUNT, 'Raymond II', '雷蒙二世', 948, 992, X, X, C, 'jointly with his brothers', '与其兄弟共治'),
    (None, PAL, MON, COUNT, 'Borrell I', '博雷尔一世', 948, 995, X, X, C, 'jointly with his brothers', '与其兄弟共治'),
    (None, PAL, MON, COUNT, 'Sunyer I', '苏尼耶尔一世', 948, 1011, X, X, C, 'divided the county between his sons (GEC: 947–1011)', '分伯国予诸子（加泰罗尼亚大百科：947—1011年）'),
    (None, PAL, MON, COUNT, 'Ermengol I', '埃尔门戈尔一世', 992, 1010, X, X, C, 'son of Raymond II, jointly with his uncle', '雷蒙二世之子，与其叔共治'),
    # --- Urgell (D2 a)
    (None, URG, MON, COUNT, 'Sunifred II', '苏尼弗雷德二世', 897, 948, X, X, C, 'son of Wilfred the Hairy (the list: from 898)', '多毛者威弗雷德之子（列表：自898年）'),
    (None, URG, MON, COUNT, 'Miro', '米罗', 948, 966, X, X, C, 'Miro I of Barcelona (a personal union)', '巴塞罗那之米罗一世（君合国）'),
    (None, URG, MON, COUNT, 'Borrell II', '博雷尔二世', 966, 992, X, X, C, 'count of Barcelona (a personal union; the History Files: Urgell from 948); died 30 September 992', '巴塞罗那伯爵（君合国；History Files：948年起领乌赫尔）；992年9月30日卒'),
    (None, URG, MON, COUNT, 'Ermengol I', '埃尔门戈尔一世', 992, 1010, X, X, C, 'of Córdoba; killed in battle at Córdoba (1 September 1010)', '“科尔多瓦的”；战死于科尔多瓦（1010年9月1日）'),
    (None, URG, MON, COUNT, 'Ermengol II', '埃尔门戈尔二世', 1010, 1038, X, X, C, 'the Pilgrim; died on pilgrimage to Jerusalem', '朝圣者；卒于赴耶路撒冷朝圣途中'),
    (None, URG, MON, COUNT, 'Ermengol III', '埃尔门戈尔三世', 1038, 1065, X, X, C, 'of Barbastro; killed there in 1065', '“巴尔瓦斯特罗的”；1065年战死于该地'),
    (None, URG, MON, COUNT, 'Ermengol IV', '埃尔门戈尔四世', 1065, 1092, X, X, C, 'of Gerp; died 11 March 1092', '“赫尔普的”；1092年3月11日卒'),
    (None, URG, MON, COUNT, 'Ermengol V', '埃尔门戈尔五世', 1092, 1102, X, X, C, 'of Mollerussa; killed in the battle there', '“莫列鲁萨的”；战死于该地之战'),
    (None, URG, MON, COUNT, 'Ermengol VI', '埃尔门戈尔六世', 1102, 1154, X, X, C, 'of Castile; took Balaguer (1105); the list: to 1153/1154', '“卡斯蒂利亚的”；取巴拉格尔（1105年）；列表：至1153/1154年'),
    (None, URG, MON, COUNT, 'Ermengol VII', '埃尔门戈尔七世', 1154, 1184, X, X, C, 'of Valencia; majordomo of Ferdinand II of León', '“巴伦西亚的”；莱昂之斐迪南二世之宫相'),
    (None, URG, MON, COUNT, 'Ermengol VIII', '埃尔门戈尔八世', 1184, 1209, X, X, C, 'of Sant Hilari; the list: to 1208/1209', '“圣伊拉里的”；列表：至1208/1209年'),
    (None, URG, RGT, REGT, 'Peter II of Aragon', '阿拉贡的佩德罗二世', 1209, 1213, X, X, C, 'regent for Aurembiaix', '为奥伦比亚伊斯摄政'),
    (None, URG, MON, COUNTESS, 'Aurembiaix', '奥伦比亚伊斯', 1209, 1213, X, X, C, 'first time, under Peter II\'s regency', '第一次，佩德罗二世摄政'),
    (None, URG, MON, COUNT, 'Guerau of Cabrera', '卡夫雷拉的格劳', 1213, 1228, X, X, DI, 'Guerau IV of Cabrera, a usurper (the list), held the county against Aurembiaix', '卡夫雷拉的格劳四世，篡位者（列表），与奥伦比亚伊斯争夺伯国'),
    (None, URG, MON, COUNTESS, 'Aurembiaix', '奥伦比亚伊斯', 1228, 1231, X, X, C, 'second time, restored by James I and holding Urgell of him as a fief (1229)', '第二次，为海梅一世所复立，以封地领乌赫尔（1229年）'),
    (None, URG, MON, COUNT, 'Peter I', '佩德罗一世', 1229, 1231, X, X, C, 'Peter of Portugal, husband of Aurembiaix; exchanged Urgell for Majorca (1231)', '葡萄牙之佩德罗，奥伦比亚伊斯之夫；以乌赫尔交换马略卡（1231年）'),
    (None, URG, MON, COUNT, 'Ponç I', '庞斯一世', 1236, 1243, X, X, C, 'Ponç IV of Cabrera, enfeoffed by James I', '卡夫雷拉的庞斯四世，受海梅一世封'),
    (None, URG, MON, COUNT, 'Ermengol IX', '埃尔门戈尔九世', 1243, 1243, X, X, C, 'son of Ponç I; died the same year', '庞斯一世之子；同年卒'),
    (None, URG, MON, COUNT, 'Àlvar', '阿尔瓦尔', 1243, 1268, X, X, C, 'the Castilian; brother of Ermengol IX (GEC: to 1267)', '卡斯蒂利亚人；埃尔门戈尔九世之弟（加泰罗尼亚大百科：至1267年）'),
    (None, URG, MON, COUNT, 'Ermengol X', '埃尔门戈尔十世', 1268, 1314, X, X, C, 'received Urgell as a fief at Agramunt (1278); left it to the infante Alfonso', '于阿格拉蒙特以封地领乌赫尔（1278年）；遗之于阿方索王子'),
    # --- Cerdanya
    (None, CER, MON, COUNT, 'Miro II', '米罗二世', 897, 927, X, X, C, 'the Younger; count of Besalú from 913 (enwiki article: from 920)', '少年；913年起兼领贝萨卢（英文维基条目：自920年）'),
    (None, CER, RGT, REGT, 'Ava', '阿瓦', 927, 941, X, CI, PR, 'regent for her sons', '为其诸子摄政'),
    (None, CER, MON, COUNT, 'Sunifred II', '苏尼弗雷德二世', 927, 968, X, X, C, 'with primacy over his brothers; GEC: died 965', '居其兄弟之首；加泰罗尼亚大百科：965年卒'),
    (None, CER, MON, COUNT, 'Miro III', '米罗三世', 968, 984, X, X, C, 'Miro Bonfill, bishop of Girona; jointly with Oliba', '米罗·邦菲尔，赫罗纳主教；与奥利巴共治'),
    (None, CER, MON, COUNT, 'Oliba Cabreta', '奥利巴·卡夫雷塔', 968, 988, X, X, C, 'held all the house\'s counties from 984; retired to Montecassino (988) (GEC: count from 965)', '984年起兼领本家族诸伯国；退隐蒙特卡西诺（988年）（加泰罗尼亚大百科：965年起为伯爵）'),
    (None, CER, MON, COUNT, 'Wilfred II', '威弗雷德二世', 988, 1035, X, X, C, 'founder of the abbey of Canigó (1007)', '卡尼古修道院之创建者（1007年）'),
    (None, CER, MON, COUNT, 'Raymond', '雷蒙', 1035, 1068, X, X, C, 'Ramon Guifré; pact of alliance and homage with Ramon Berenguer I (1058)', '拉蒙·吉弗雷；与拉蒙·贝伦格尔一世之结盟称臣协定（1058年）'),
    (None, CER, MON, COUNT, 'William I', '纪尧姆一世', 1068, 1095, X, X, C, 'Guillem Ramon; founded Vilafranca de Conflent', '吉列姆·拉蒙；建孔夫伦特自由镇'),
    (None, CER, MON, COUNT, 'William II', '纪尧姆二世', 1095, 1109, X, X, C, 'William Jordan; count of Tripoli (1105–1109)', '纪尧姆·若尔当；的黎波里伯爵（1105—1109年）'),
    (None, CER, MON, COUNT, 'Bernard William', '贝尔纳·纪尧姆', 1109, 1117, X, X, C, 'count of Berga from 1094; died without heirs (the list: to 1118)', '1094年起为贝尔加伯爵；无嗣而卒（列表：至1118年）'),
    # --- Ribagorza
    (None, RIB, MON, COUNT, 'Bernard I', '贝尔纳一世', 920, 955, X, CI, PR, 'Bernard Humfred; jointly with his brother Miro; husband of Toda of Aragon (the list: to 950/955)', '贝尔纳·胡姆弗雷德；与其弟米罗共治；阿拉贡之托达之夫（列表：至950/955年）'),
    (None, RIB, MON, COUNT, 'Miro', '米罗', 920, 920, 'floruit', X, PR, 'jointly with his brother Bernard I; end of rule unknown', '与其兄贝尔纳一世共治；终年不详'),
    (None, RIB, MON, COUNT, 'Raymond II', '雷蒙二世', 955, 970, CI, X, PR, 'son of Bernard I; restored the see of Roda (956)', '贝尔纳一世之子；复设罗达主教区（956年）'),
    (None, RIB, MON, COUNT, 'Humfred', '胡姆弗雷德', 970, 979, X, X, C, 'son of Raymond II', '雷蒙二世之子'),
    (None, RIB, MON, COUNT, 'Arnold', '阿诺德', 979, 990, X, X, C, 'son of Raymond II', '雷蒙二世之子'),
    (None, RIB, MON, COUNT, 'Isarn', '伊萨恩', 990, 1003, X, X, C, 'son of Raymond II', '雷蒙二世之子'),
    (None, RIB, MON, COUNTESS, 'Tota', '托塔', 1003, 1010, X, X, C, 'daughter of Raymond II; widow of Sunyer I of Pallars', '雷蒙二世之女；帕利亚尔斯之苏尼耶尔一世之遗孀'),
    (None, RIB, MON, COUNT, 'William Isarn', '纪尧姆·伊萨恩', 1010, 1018, X, X, C, 'illegitimate son of Isarn, installed with Castilian troops; killed by the men of the Val d\'Aran (GEC: c. 1011–1017)', '伊萨恩之私生子，借卡斯蒂利亚军队即位；为阿兰谷之民所杀（加泰罗尼亚大百科：约1011—1017年）'),
    (None, RIB, RIV, COUNTESS, 'Mayor García', '马约尔·加西亚', 1010, 1018, X, X, DI, 'granddaughter of Raymond II, sister of Sancho García of Castile; claimed the county to 1025', '雷蒙二世之孙女，卡斯蒂利亚之桑乔·加西亚之姊妹；主张伯国至1025年'),
    (None, RIB, RIV, COUNT, 'Raymond of Pallars Jussà', '下帕利亚尔斯的雷蒙', 1010, 1018, X, X, DI, 'Raymond III of Pallars Jussà, husband of Mayor and co-claimant until their divorce (1019/1020)', '下帕利亚尔斯之雷蒙三世，马约尔之夫，离婚（1019/1020年）前共同主张'),
    # --- Besalú (D5 a)
    (None, BES, MON, COUNT, 'Bernard I', '贝尔纳一世', 988, 1020, X, X, C, 'Tallaferro; died in Provence (GEC: sole count from 994)', '铁斩者；卒于普罗旺斯（加泰罗尼亚大百科：994年起独领）'),
    (None, BES, MON, COUNT, 'William I', '纪尧姆一世', 1020, 1052, X, X, C, 'the Fat', '胖子'),
    (None, BES, MON, COUNT, 'William II', '纪尧姆二世', 1052, 1066, X, X, C, 'Trunnus; apparently murdered (GEC)', '特鲁努斯；似遇刺（加泰罗尼亚大百科）'),
    (None, BES, MON, COUNT, 'Bernard II', '贝尔纳二世', 1066, 1100, X, X, C, 'jointly with his brother, then with his son', '先与其兄、后与其子共治'),
    (None, BES, MON, COUNT, 'Bernard III', '贝尔纳三世', 1066, 1111, X, X, C, 'co-ruler from 1066, sole from 1100; betrothed to Ximena of Barcelona (1107)', '1066年起共治，1100年起独领；与巴塞罗那之希梅娜订婚（1107年）', RAH_BES),
    # --- Roussillon
    (None, ROU, MON, COUNT, 'Giselbert I', '吉塞尔贝特一世', 991, 1014, X, X, C, 'son of Gausfred I (GEC: to 1013)', '高斯弗雷德一世之子（加泰罗尼亚大百科：至1013年）'),
    (None, ROU, MON, COUNT, 'Gausfred II', '高斯弗雷德二世', 1014, 1074, X, CI, C, 'recognised by the pact of 1019 arranged by Abbot Oliba', '经奥利巴修道院长斡旋之1019年协定获承认'),
    (None, ROU, MON, COUNT, 'Giselbert II', '吉塞尔贝特二世', 1074, 1102, CI, X, C, 'convenientiae with Empúries (1075, 1085) (GEC: from c. 1070/1074)', '与恩普里斯之协定（1075、1085年）（加泰罗尼亚大百科：约1070/1074年起）'),
    (None, ROU, MON, COUNT, 'Girard I', '吉拉尔一世', 1102, 1113, X, X, C, 'Guinard; in the First Crusade', '吉纳尔；参与第一次十字军'),
    (None, ROU, MON, COUNT, 'Gausfred III', '高斯弗雷德三世', 1113, 1164, X, X, C, '', ''),
    (None, ROU, MON, COUNT, 'Girard II', '吉拉尔二世', 1164, 1172, X, X, C, 'did homage to Alfonso II and left him the county', '向阿方索二世称臣并以伯国遗之'),
    # --- Pallars Jussà
    (None, PJ, MON, COUNT, 'Raymond III', '雷蒙三世', 1011, 1047, X, X, C, 'elder son of Sunyer I (Fluvià numbers him Raymond IV)', '苏尼耶尔一世之长子（弗卢维亚称雷蒙四世）'),
    (None, PJ, MON, COUNT, 'Raymond IV', '雷蒙四世', 1047, 1098, X, X, C, 'lost and regained Segur; convenientiae with Pallars Sobirà', '失而复得塞古尔；与上帕利亚尔斯之协定'),
    (None, PJ, MON, COUNT, 'Arnold Raymond', '阿诺德·雷蒙', 1098, 1112, X, X, C, 'jointly with his brother Peter Raymond', '与其弟佩德罗·雷蒙共治'),
    (None, PJ, MON, COUNT, 'Peter Raymond', '佩德罗·雷蒙', 1098, 1112, X, X, C, 'jointly with his brother', '与其兄共治'),
    (None, PJ, MON, COUNT, 'Bernard Raymond', '贝尔纳·雷蒙', 1112, 1124, X, X, C, 'killed at Corbins fighting for Ramon Berenguer III', '为拉蒙·贝伦格尔三世战死于科尔宾斯'),
    (None, PJ, MON, COUNT, 'Arnold Mir', '阿诺德·米尔', 1124, 1174, X, X, C, 'nephew of Bernard Raymond; received Fraga from the count-kings', '贝尔纳·雷蒙之侄；受伯爵—国王赐弗拉加'),
    (None, PJ, MON, COUNT, 'Raymond V', '雷蒙五世', 1174, 1177, X, X, C, 'repudiated his father\'s bequest to the Hospitallers', '拒其父遗赠医院骑士团'),
    (None, PJ, MON, COUNTESS, 'Valença', '瓦伦萨', 1177, 1182, X, X, C, 'daughter of Raymond V; died without heirs', '雷蒙五世之女；无嗣而卒'),
    (None, PJ, MON, COUNTESS, 'Dulce de So', '杜尔塞·德索', 1182, 1192, X, X, C, 'daughter of Bernard Raymond; gave the county to Alfonso II (27 May 1192)', '贝尔纳·雷蒙之女；以伯国赠阿方索二世（1192年5月27日）'),
    # --- Pallars Sobirà (D1 a)
    (None, PS, MON, COUNT, 'William II', '纪尧姆二世', 1011, 1035, X, CI, C, 'younger son of Sunyer I, the first count (GEC: 1011–c. 1035)', '苏尼耶尔一世之幼子，首位伯爵（加泰罗尼亚大百科：1011—约1035年）'),
    (None, PS, MON, COUNT, 'Bernard II', '贝尔纳二世', 1035, 1049, CI, X, C, '', ''),
    (None, PS, MON, COUNT, 'Artau I', '阿陶一世', 1049, 1081, X, X, C, 'made war on Pallars Jussà; convenientiae of 1064', '攻下帕利亚尔斯；1064年之协定'),
    (None, PS, MON, COUNT, 'Artau II', '阿陶二世', 1081, 1124, X, X, C, 'never fought his kin of Pallars Jussà', '从未与下帕利亚尔斯之亲族交战'),
    (None, PS, MON, COUNT, 'Artau III', '阿陶三世', 1124, 1167, X, X, C, '', ''),
    (None, PS, MON, COUNT, 'Artau IV', '阿陶四世', 1167, 1182, X, CI, C, 'the list: to 1180/1182', '列表：至1180/1182年'),
    (None, PS, MON, COUNT, 'Bernard III', '贝尔纳三世', 1182, 1199, CI, X, C, '', ''),
    (None, PS, MON, COUNTESS, 'Guillemina', '吉列米娜', 1199, 1229, X, X, C, 'sold the county to her husband Roger of Comminges and retired to a convent', '以伯国售予其夫科曼日的罗杰并退隐修道院'),
    (None, PS, MON, COUNT, 'Roger I', '罗杰一世', 1229, 1240, X, X, C, 'of Comminges (Couserans)', '科曼日（库塞朗）家族'),
    (None, PS, MON, COUNT, 'Roger II', '罗杰二世', 1240, 1256, X, X, C, 'viscount of Couserans (GEC: count 1236–1256)', '库塞朗子爵（加泰罗尼亚大百科：1236—1256年为伯爵）'),
    (None, PS, MON, COUNT, 'Arnau Roger I', '阿尔瑙·罗杰一世', 1256, 1288, X, X, C, '', ''),
    (None, PS, MON, COUNT, 'Raymond Roger I', '雷蒙·罗杰一世', 1288, 1295, X, X, C, 'governed for his niece Sibil·la; fought the Couserans (GEC: 1288–1294)', '为其侄女西比拉理政；与库塞朗交战（加泰罗尼亚大百科：1288—1294年）'),
    (None, PS, MON, COUNTESS, 'Sibil·la', '西比拉', 1295, 1330, X, X, C, 'her succession disputed by the Couserans; James II intervened (1295)', '其继承为库塞朗家族所争；海梅二世干预（1295年）'),
    (None, PS, MON, COUNT, 'Hugh of Mataplana', '马塔普拉纳的于格', 1297, 1328, X, X, PR, 'Hugh I of Pallars, husband and co-count of Sibil·la (GEC)', '帕利亚尔斯之于格一世，西比拉之夫与共治伯爵（加泰罗尼亚大百科）'),
    (None, PS, MON, COUNT, 'Arnau Roger II', '阿尔瑙·罗杰二世', 1330, 1343, X, X, C, 'son of Hugh and Sibil·la (GEC: from 1328)', '于格与西比拉之子（加泰罗尼亚大百科：自1328年）'),
    (None, PS, MON, COUNT, 'Raymond Roger II', '雷蒙·罗杰二世', 1343, 1350, X, X, C, '', ''),
    (None, PS, MON, COUNT, 'Hugh Roger I', '于格·罗杰一世', 1350, 1366, X, X, C, 'defended Aragon against Castile (1363)', '抵御卡斯蒂利亚以卫阿拉贡（1363年）'),
    (None, PS, MON, COUNT, 'Arnau Roger III', '阿尔瑙·罗杰三世', 1366, 1369, X, X, C, '', ''),
    (None, PS, MON, COUNT, 'Hugh Roger II', '于格·罗杰二世', 1369, 1416, X, X, C, '', ''),
    (None, PS, MON, COUNT, 'Roger Bernard I', '罗杰·贝尔纳一世', 1416, 1424, X, X, C, '', ''),
    (None, PS, MON, COUNT, 'Bernard Roger I', '贝尔纳·罗杰一世', 1424, 1442, X, X, C, '', ''),
    (None, PS, MON, COUNT, 'Arnau Roger IV', '阿尔瑙·罗杰四世', 1442, 1451, X, X, C, '', ''),
    (None, PS, MON, COUNT, 'Hugh Roger III', '于格·罗杰三世', 1451, 1487, X, X, C, 'captain general of the Principality in the Catalan Civil War; lost the county (1487; GEC: count to 1491)', '加泰罗尼亚内战中任公国总司令；失伯国（1487年；加泰罗尼亚大百科：伯爵至1491年）')]
LEG = {r['ruler_id'] for r in d.rulers(BCN)}
assert len(LEG) == 14, len(LEG)
USED, N_ADD, N_SET = set(), 0, 0
for row in ROWS:
    rid, pol, role, title, en, zh, s, e, sp, ep, cert, cen, czh = row[:13]
    src = SRC[pol] + (';' + row[13] if len(row) > 13 else '')
    rng, rng_zh = yr(s, e, sp, ep), yr_zh(s, e, sp, ep)
    nen = f'enwiki "{LIST[pol]}": {rng}' + (f'; {cen}' if cen else '')
    nzh = f'英文维基“{LIST_ZH[pol]}”：{rng_zh}' + (f'；{czh}' if czh else '')
    f = dict(role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
             is_acting='false', certainty=cert, note_en=nen, note_zh=nzh)
    if rid:
        assert rid in LEG and rid not in USED, rid
        assert next(r for r in d.t['rulers'] if r['ruler_id'] == rid)['polity_id'] == pol, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid); N_SET += 1
    else:
        d.add_ruler(pol, source=src, **f); N_ADD += 1
assert USED == LEG, sorted(LEG - USED)

# ------------------------------------------------------------------ 4. attributes (§7): Barcelona's legacy undated rows replaced by dated rows
for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == BCN]:
    d.delete_attribute(BCN, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W, sp='', ep=''):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src,
                    start_precision=sp, end_precision=ep)
def BASIC(pid_, s, e, ruling, cap, gov, lang=('lang.catalan', 'predominant', 'Old Catalan Romance (the first Catalan texts date from the 12th century)', '古加泰罗尼亚罗曼语（最早之加泰罗尼亚语文献出自12世纪）'), src=W):
    """One row per attribute over each span (the first row primary, V8); s, e may be lists of span bounds."""
    rng = list(zip(s, e)) if isinstance(s, (list, tuple)) else [(s, e)]
    for j, (a_, b_) in enumerate(rng):
        pr = T if j == 0 else F
        A(pid_, 'ethnic_group', 'eth.hispano_roman', 'ruling', a_, b_, ruling[0], ruling[1], primary=pr, src=src)
        A(pid_, 'language', 'lang.latin', 'official', a_, b_, 'Latin, the language of the charters, oaths and convenientiae', '拉丁语，特许状、誓约与协定之语言', primary=pr, src=src)
        A(pid_, 'language', lang[0], lang[1], a_, b_, lang[2], lang[3], cert=PR, primary=F, src=src)
        A(pid_, 'religion', 'rel.catholicism', 'official', a_, b_, 'Latin Christianity; the Roman rite and the Peace and Truce of God', '拉丁基督教；罗马礼仪与上帝和平与休战', primary=pr, src=src)
        A(pid_, 'government_type', 'gov.mon', '', a_, b_, gov[0], gov[1], primary=pr, src=src)
    for i, (pl, a, b, cen, czh, ce) in enumerate(cap):
        A(pid_, 'capital', pl, 'seat', a, b, cen, czh, cert=ce, primary=T if i == 0 else F, src=src)
HR = ('The counts of the Hispano-Gothic Bellonid house and the Catalan nobility', '具西班牙—哥特传统之贝洛家族诸伯爵与加泰罗尼亚贵族')
BASIC(BCN, 878, 1162, HR, [('place.barcelona', 878, 1162, 'Barcelona', '巴塞罗那', C)], ('Hereditary county; the Usatges from Ramon Berenguer I', '世袭伯国；自拉蒙·贝伦格尔一世起有《巴塞罗那惯例》'), src=W + ';' + TAC_ARA)
BASIC(URG, [897, 1236], [1231, 1314], ('The counts of the Bellonid house, from 1236 of the Cabrera', '贝洛家族诸伯爵，1236年起为卡夫雷拉家族'),
      [('place.la_seu_durgell', 897, 1105, 'La Seu d\'Urgell, the see', '塞奥德乌赫尔，主教座城', PR), ('place.balaguer', 1105, 1231, 'Balaguer, from its conquest', '巴拉格尔，自征服起', C),
       ('place.balaguer', 1236, 1314, 'Balaguer, the Cabrera counts\' seat', '巴拉格尔，卡夫雷拉诸伯爵之驻地', C)],
      ('Hereditary county, a fief of the count-kings from 1229', '世袭伯国，1229年起为伯爵—国王之封地'), src=W + ';' + GEC_URG)
BASIC(EMP, 862, 1325, ('The counts of Sunyer I\'s house, a branch of the Bellonids', '苏尼耶尔一世之家族，贝洛家族之一支'),
      [('place.sant_marti_dempuries', 862, 1079, 'Empúries (Sant Martí)', '恩普里斯（圣马丁）', PR), ('place.castello_dempuries', 1079, 1325, 'Castelló d\'Empúries, from Hug II', '安普里亚斯堡，自于格二世起', C)],
      ('Hereditary county', '世袭伯国'), src=W + ';' + GEC_EMP)
BASIC(ROU, 991, 1172, ('The counts of Roussillon of Sunyer I\'s house', '苏尼耶尔一世家族之鲁西永诸伯爵'), [('place.perpignan', 991, 1172, 'Perpignan, the comital residence by 1025 (earlier Castell-Rosselló)', '佩皮尼昂，1025年前已为伯爵驻地（此前为鲁西永堡）', PR)],
      ('Hereditary county', '世袭伯国'), src=W + ';' + GEC_ROS)
BASIC(CER, 897, 1117, ('The counts of Miro II\'s line of the Bellonids', '贝洛家族米罗二世一支诸伯爵'), [('place.llivia', 897, 1117, 'Llívia and the castle of Hix, the old chief places of Cerdanya', '利维亚与伊克斯堡，塞尔达尼亚之旧主要驻地', PR)],
      ('Hereditary county, divided among sons', '世袭伯国，诸子分领'), src=W + ';' + GEC_CER)
BASIC(BES, 988, 1111, ('The counts of Bernard Tallaferro\'s line of the Bellonids', '贝洛家族“铁斩者”贝尔纳一支诸伯爵'), [('place.besalu', 988, 1111, 'Besalú', '贝萨卢', C)],
      ('Hereditary county with its own coinage and, briefly, its own see', '世袭伯国，有自身铸币，一度有本主教区'), src=W + ';' + GEC_BES)
PALR = ('The counts of Raymond I\'s house, of Gascon (Bigorre) origin, over a Basque, Gothic and Hispano-Roman population', '雷蒙一世之家族，出自加斯科涅（比戈尔），统治巴斯克、哥特与西班牙—罗马人口')
BASIC(PAL, 872, 1011, PALR, [('place.sort', 872, 1011, 'Sort, the chief town', '索尔特，主城', PR)], ('Hereditary county with joint rule by brothers', '兄弟共治之世袭伯国'), src=W + ';' + GEC_PAL)
BASIC(RIB, 920, 1018, PALR, [('place.benabarre', 920, 1018, 'Benabarre (the see at Roda from 956)', '贝纳瓦雷（956年起主教座在罗达）', PR)], ('Hereditary county', '世袭伯国'),
      lang=('lang.navarro_aragonese', 'predominant', 'Ribagorçan Romance, between Aragonese and Catalan', '里瓦戈萨罗曼语，介于阿拉贡语与加泰罗尼亚语之间'), src=W + ';' + GEC_RIB)
BASIC(PJ, 1011, 1192, PALR, [('place.la_pobla_de_segur', 1011, 1192, 'Segur (La Pobla de Segur)', '塞古尔（波夫拉德塞古尔）', PR)], ('Hereditary county', '世袭伯国'), src=W + ';' + GEC_PAL)
BASIC(PS, 1011, 1487, ('The counts of the house of Pallars, then of Comminges (1229) and of Mataplana (1330)', '帕利亚尔斯家族诸伯爵，后为科曼日家族（1229年）与马塔普拉纳家族（1330年）'),
      [('place.sort', 1011, 1487, 'Sort (Valencia d\'Àneu the last stronghold, 1487–1491)', '索尔特（巴伦西亚德阿内乌为最后据点，1487—1491年）', PR)], ('Hereditary county', '世袭伯国'), src=W + ';' + GEC_PAL)
A(PS, 'ethnic_group', 'eth.occitan', 'ruling', 1229, 1330, 'The Occitan counts of Comminges and Couserans', '科曼日与库塞朗之奥克伯爵', primary=F, src=W + ';' + GEC_PAL)
A(PAL, 'ethnic_group', 'eth.basque', 'major', 872, 1011, 'Basque-speaking valleys, the easternmost extent of Basque settlement (enwiki)', '说巴斯克语之河谷，巴斯克人定居之最东端（英文维基）', cert=DI, primary=F, src=W)

# ------------------------------------------------------------------ 5. names, relations and unions
for args, kw in [
        ((URG, BCN, 'split_from'), dict(start='897', certainty=C, source=W + ';' + GEC_CER, note_en='Wilfred the Hairy\'s division gave Urgell to Sunifred II', note_zh='多毛者威弗雷德分国以乌赫尔予苏尼弗雷德二世')),
        ((CER, BCN, 'split_from'), dict(start='897', certainty=C, source=W + ';' + GEC_CER, note_en='Wilfred the Hairy\'s division gave Cerdanya to Miro II', note_zh='多毛者威弗雷德分国以塞尔达尼亚予米罗二世')),
        ((RIB, PAL, 'split_from'), dict(start='920', certainty=C, source=W + ';' + GEC_PAL, note_en='Raymond I\'s division gave Ribagorza to Bernard I and Miro (D3 a)', note_zh='雷蒙一世分国以里瓦戈萨予贝尔纳一世与米罗（D3 a）')),
        ((BES, CER, 'split_from'), dict(start='988', certainty=C, source=W + ';' + GEC_BES, note_en='Oliba Cabreta\'s division gave Besalú to Bernard Tallaferro', note_zh='奥利巴·卡夫雷塔分国以贝萨卢予“铁斩者”贝尔纳')),
        ((ROU, EMP, 'split_from'), dict(start='991', certainty=C, source=W + ';' + GEC_ROS, note_en='Gausfred I\'s division gave Roussillon to Giselbert I', note_zh='高斯弗雷德一世分国以鲁西永予吉塞尔贝特一世')),
        ((PJ, PAL, 'split_from'), dict(start='1011', certainty=C, source=W + ';' + GEC_PAL, note_en='Sunyer I divided the county of Pallars (D3 a)', note_zh='苏尼耶尔一世分帕利亚尔斯伯国（D3 a）')),
        ((PS, PAL, 'split_from'), dict(start='1011', certainty=C, source=W + ';' + GEC_PAL, note_en='Sunyer I divided the county of Pallars (D3 a)', note_zh='苏尼耶尔一世分帕利亚尔斯伯国（D3 a）')),
        ((RIB, NAV, 'merged_into'), dict(start='1018', certainty=PR, source=W + ';' + GEC_RIB, note_en='Sancho III of Pamplona occupied the county (the whole by about 1025)', note_zh='潘普洛纳之桑乔三世占据伯国（约1025年尽有全境）')),
        ((BES, BCN, 'merged_into'), dict(start='1111', certainty=C, source=W + ';' + GEC_BES + ';' + RAH_BES, note_en='By the pact of 1107 the county passed to Ramon Berenguer III at Bernard III\'s death', note_zh='依1107年协定，贝尔纳三世卒后伯国归拉蒙·贝伦格尔三世')),
        ((CER, BCN, 'merged_into'), dict(start='1117', certainty=C, source=W + ';' + GEC_CER, note_en='Bernard William died without heirs and the county passed to Ramon Berenguer III', note_zh='贝尔纳·纪尧姆无嗣而卒，伯国归拉蒙·贝伦格尔三世')),
        ((ROU, CARA, 'merged_into'), dict(start='1172', certainty=C, source=W + ';' + GEC_ROS, note_en='Girard II bequeathed the county to Alfonso II', note_zh='吉拉尔二世以伯国遗赠阿方索二世')),
        ((PJ, CARA, 'merged_into'), dict(start='1192', certainty=C, source=W + ';' + GEC_PAL, note_en='Dulce de So gave the county to Alfonso II', note_zh='杜尔塞·德索以伯国赠阿方索二世')),
        ((URG, CARA, 'merged_into'), dict(start='1314', certainty=C, source=W + ';' + GEC_URG, note_en='Ermengol X left Urgell to the infante Alfonso; an appanage of the royal house to 1413 (D1 a)', note_zh='埃尔门戈尔十世以乌赫尔遗阿方索王子；至1413年为王室亲王封地（D1 a）')),
        ((EMP, CARA, 'merged_into'), dict(start='1325', certainty=C, source=W + ';' + GEC_EMP, note_en='Hugh VI sold the county to the infante Peter; an appanage of the Crown thereafter (D1 a)', note_zh='于格六世以伯国售予佩德罗王子；其后为王室亲王封地（D1 a）')),
        ((PS, CARA, 'merged_into'), dict(start='1487', certainty=C, source=W + ';' + GEC_PAL, note_en='Hugh Roger III was defeated and lost the county to the Crown (D1 a)', note_zh='于格·罗杰三世战败，伯国归王室（D1 a）'))]:
    d.add_relation(*args, **kw)
UN = []
for name_en, name_zh, members, src, nen, nzh in [
        ('Barcelona and Urgell (Miro and Borrell II)', '巴塞罗那与乌赫尔（米罗与博雷尔二世）', [(BCN, 948, 992), (URG, 948, 992)], W + ';' + HF_BCN,
         'On Sunifred II of Urgell\'s death without sons (948) the counts of Barcelona Miro and Borrell II held Urgell as a separate county; Borrell bequeathed it to his son Ermengol I (992) (D2 a).', '乌赫尔之苏尼弗雷德二世无子而卒（948年），巴塞罗那伯爵米罗与博雷尔二世以独立伯国领乌赫尔；博雷尔以之遗其子埃尔门戈尔一世（992年）（D2 a）。'),
        ('Barcelona and Provence (Ramon Berenguer III)', '巴塞罗那与普罗旺斯（拉蒙·贝伦格尔三世）', [(BCN, 1112, 1131), (PRV, 1112, 1131)], W + ';' + TAC_ARA,
         'Ramon Berenguer III married Douce, heiress of Provence (1112), and ruled both until his death (1131), when Provence went to his younger son Berenguer Ramon.', '拉蒙·贝伦格尔三世娶普罗旺斯女继承人杜塞（1112年），兼领两地至其卒（1131年），普罗旺斯归其幼子贝伦格尔·拉蒙。')]:
    UN.append(d.add_union(name_en, name_zh, members, source=src, note_en=nen, note_zh=nzh))

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase (areas in thousand km²)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
MEAS = {
  BCN: [M(9, 920, 'Barcelona, Girona and Osona; Cliopatria\'s "County of Barcelona" 898–959 (5.8) leaves out Osona', '巴塞罗那、赫罗纳与奥索纳；Cliopatria“County of Barcelona”898—959年（5.8）未含奥索纳', 0.1, 920, 'the counties', '诸伯国'),
        M(11.3, 980, 'Cliopatria "County of Barcelona" 970–989 (9.0) with "County of Osona" 990–999 (2.3)', 'Cliopatria“County of Barcelona”970—989年（9.0）加“County of Osona”990—999年（2.3）', 0.15, 980, 'the counties', '诸伯国', **G),
        M(8.9, 1050, 'Cliopatria "County of Barcelona" 1040–1055 (6.7) with "County of Osona" (2.2)', 'Cliopatria“County of Barcelona”1040—1055年（6.7）加“County of Osona”（2.2）', 0.18, 1050, 'the counties', '诸伯国', **G),
        M(9.0, 1100, 'Cliopatria "County of Barcelona" 1085–1110 (7.5) with "County of Osona" (1.5)', 'Cliopatria“County of Barcelona”1085—1110年（7.5）加“County of Osona”（1.5）', 0.2, 1100, 'the counties', '诸伯国', **G),
        M(14, 1120, 'Cliopatria "County of Barcelona" 1111–1125 (9.5, with Besalú) and Cerdanya from 1117 (about 4.5, not drawn); Provence counted apart', 'Cliopatria“County of Barcelona”1111—1125年（9.5，含贝萨卢）加1117年起之塞尔达尼亚（约4.5，未绘）；普罗旺斯另计', 0.25, 1120, 'the Catalan counties of the house', '本家族之加泰罗尼亚诸伯国'),
        M(15, 1135, 'Cliopatria "County of Barcelona" 1126–1151', 'Cliopatria“County of Barcelona”1126—1151年', 0.27, 1135, 'the counties', '诸伯国', **G),
        M(19.4, 1155, 'Cliopatria "County of Barcelona" 1152–1168, with Tortosa and Lleida', 'Cliopatria“County of Barcelona”1152—1168年，含托尔托萨与莱里达', 0.35, 1155, 'the counties with the new conquests', '诸伯国连同新征服之地', **G)],
  EMP: [M(5.5, 950, 'Empúries with Roussillon; Cliopatria draws "County of Rosellón" 896–989 (4.7) and no Empúries layer before 1000', '恩普里斯连同鲁西永；Cliopatria绘“County of Rosellón”896—989年（4.7），1000年前无恩普里斯图层', 0.05, 950, 'the two counties', '两伯国'),
        M(0.8, 1020, 'Cliopatria "County of Ampuria" 1003–1027', 'Cliopatria“County of Ampuria”1003—1027年', 0.02, 1020, 'the county', '伯国', **G),
        M(0.8, 1100, 'Cliopatria "County of Ampuria" 1040–1125, without Peralada', 'Cliopatria“County of Ampuria”1040—1125年，不含佩拉拉达', 0.025, 1100, 'the county', '伯国', **G),
        M(0.8, 1240, 'Cliopatria "County of Ampuria" 1236–1278', 'Cliopatria“County of Ampuria”1236—1278年', 0.03, 1240, 'the county', '伯国', **G),
        M(0.8, 1300, 'Cliopatria "County of Ampuria" 1279–1343', 'Cliopatria“County of Ampuria”1279—1343年', 0.035, 1300, 'the county', '伯国', **G)],
  PAL: [M(8, 900, 'Pallars with the part of Ribagorza held after 907; Cliopatria "County of Pallars" 888–989 (4.9) and its "County of Ribagorza" (20.9) drawn apart, the latter much larger than the valleys', '帕利亚尔斯连同907年后所保之里瓦戈萨部分；Cliopatria“County of Pallars”888—989年（4.9）与其“County of Ribagorza”（20.9）分绘，后者远大于诸河谷', 0.03, 900, 'the valleys', '诸河谷'),
        M(4.9, 960, 'Cliopatria "County of Pallars" 888–989', 'Cliopatria“County of Pallars”888—989年', 0.02, 960, 'the valleys', '诸河谷', **G)],
  URG: [M(3.3, 920, 'Cliopatria "County of Urgell" 898–959', 'Cliopatria“County of Urgell”898—959年', 0.02, 920, 'the upper Segre', '塞格雷河上游', **G),
        M(3.3, 965, 'Cliopatria "County of Urgell" 961–969', 'Cliopatria“County of Urgell”961—969年', 0.025, 965, 'the county', '伯国', **G),
        M(4.0, 1050, 'Cliopatria "County of Urgell" 1040–1065', 'Cliopatria“County of Urgell”1040—1065年', 0.03, 1050, 'the county', '伯国', **G),
        M(4.6, 1160, 'Cliopatria "County of Urgell" 1152–1168, with Balaguer and a third of Lleida', 'Cliopatria“County of Urgell”1152—1168年，含巴拉格尔与莱里达三分之一', 0.05, 1160, 'the county', '伯国', **G),
        M(4.8, 1220, 'Cliopatria "County of Urgell" 1202–1235', 'Cliopatria“County of Urgell”1202—1235年', 0.055, 1220, 'the county', '伯国', **G),
        M(4.8, 1280, 'the county to the plain of Urgell; Cliopatria\'s 0.4 for 1279–1515 draws only a fragment', '伯国至乌赫尔平原；Cliopatria 1279—1515年之0.4仅绘一隅', 0.06, 1280, 'the county', '伯国')],
  CER: [M(6, 910, 'Cerdanya with Conflent, Berga, Fenouillèdes and Capcir; Cliopatria draws no Cerdanya layer', '塞尔达尼亚连同孔夫伦特、贝尔加、弗努耶德与卡普西尔；Cliopatria无塞尔达尼亚图层', 0.03, 910, 'the counties', '诸伯国'),
        M(8.5, 970, 'with Besalú; Cliopatria "County of Besalú" 961–989 (6.4) drawn apart', '连同贝萨卢；Cliopatria“County of Besalú”961—989年（6.4）另绘', 0.045, 970, 'the counties of Miro\'s house', '米罗家族诸伯国'),
        M(5, 1030, 'Cerdanya, Conflent and Berga (Berga annexed 1002)', '塞尔达尼亚、孔夫伦特与贝尔加（1002年并贝尔加）', 0.035, 1030, 'the counties', '诸伯国'),
        M(5, 1090, 'Cerdanya, Conflent and Berga', '塞尔达尼亚、孔夫伦特与贝尔加', 0.04, 1090, 'the counties', '诸伯国')],
  RIB: [M(4, 960, 'the valleys of the Ésera, Isábena and Noguera Ribagorzana; Cliopatria\'s "County of Ribagorza" 922–989 (24.3) takes in Sobrarbe and much beyond', '埃塞拉、伊萨瓦纳与诺格拉里瓦戈萨纳诸河谷；Cliopatria“County of Ribagorza”922—989年（24.3）含索夫拉韦及更远之地', 0.02, 960, 'the valleys', '诸河谷')],
  BES: [M(3.5, 1000, 'Besalú with Vallespir, Fenouillèdes and Peyrepertuse; Cliopatria draws no Besalú layer after 989', '贝萨卢连同巴利斯佩尔、弗努耶德与佩雷佩尔蒂斯；Cliopatria 989年后无贝萨卢图层', 0.025, 1000, 'the county', '伯国'),
        M(3.5, 1080, 'Besalú with Vallespir, Fenouillèdes and Peyrepertuse', '贝萨卢连同巴利斯佩尔、弗努耶德与佩雷佩尔蒂斯', 0.03, 1080, 'the county', '伯国')],
  ROU: [M(4.1, 1040, 'Cliopatria "County of Rosellón" 1003–1065', 'Cliopatria“County of Rosellón”1003—1065年', 0.03, 1040, 'the plain of Roussillon', '鲁西永平原', **G),
        M(4.1, 1120, 'Cliopatria "County of Rosellón" 1066–1168', 'Cliopatria“County of Rosellón”1066—1168年', 0.04, 1120, 'the county', '伯国', **G)],
  PJ: [M(1.6, 1050, 'Cliopatria "County of Pallars Jussà" 1040–1110', 'Cliopatria“County of Pallars Jussà”1040—1110年', 0.01, 1050, 'the lower valleys', '下游河谷', **G),
       M(1.6, 1150, 'Cliopatria "County of Pallars Jussà" 1111–1187', 'Cliopatria“County of Pallars Jussà”1111—1187年', 0.012, 1150, 'the lower valleys', '下游河谷', **G)],
  PS: [M(3.0, 1050, 'Cliopatria "County of Pallars Sobirà" 1040–1191', 'Cliopatria“County of Pallars Sobirà”1040—1191年', 0.008, 1050, 'the upper valleys', '上游河谷', **G),
       M(3.0, 1150, 'Cliopatria "County of Pallars Sobirà" 1040–1191', 'Cliopatria“County of Pallars Sobirà”1040—1191年', 0.009, 1150, 'the upper valleys', '上游河谷', **G),
       M(3.1, 1250, 'the upper valleys; Cliopatria "County of Pallars Sobirà" 1192–1201 (3.1)', '上游河谷；Cliopatria“County of Pallars Sobirà”1192—1201年（3.1）', 0.01, 1250, 'the upper valleys', '上游河谷'),
       M(3.1, 1400, 'the upper valleys; no Cliopatria layer after 1201', '上游河谷；1201年后无Cliopatria图层', 0.011, 1400, 'after the Black Death', '黑死病之后'),
       M(3.1, 1470, 'the upper valleys', '上游河谷', 0.012, 1470, 'the upper valleys', '上游河谷')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
OURS = set()
ALL = (BCN,) + NEW
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows = ph_rows(pid_)
    assert len(rows) == len(MEAS[pid_]), (pid_, len(rows), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows, MEAS[pid_]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in successive phases).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（相继阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, divisions, main wars and acts; existing events linked
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
PH_, ST_, EN_ = 'phase', 'start', 'end'
EVS = [
    ('Charles the Bald grants Empúries to Sunyer II and Dela', '秃头查理以恩普里斯授予苏尼耶尔二世与德拉', 'evt.succession', 862, 862, [(EMP, 'party', ST_)], 'After the fall of Humfrid, Charles the Bald entrusted Empúries, now a county of its own, to the brothers Sunyer II and Dela (862), whose descendants held it by inheritance.', '温弗里德倒台后，秃头查理以已成独立伯国之恩普里斯交付苏尼耶尔二世与德拉兄弟（862年），其后裔世袭之。', {'source': W + ';' + GEC_EMP}),
    ('Raymond I takes Pallars and Ribagorza', '雷蒙一世取帕利亚尔斯与里瓦戈萨', 'evt.independence', 872, 872, [(PAL, 'party', ST_)], 'When Count Bernard of Toulouse was murdered by the men of Bernard Plantapilosa (872), Raymond made himself count of Pallars and Ribagorza, detached for good from Toulouse.', '图卢兹伯爵贝尔纳为多毛者贝尔纳之党羽所杀（872年），雷蒙自立为帕利亚尔斯与里瓦戈萨伯爵，永久脱离图卢兹。', {'source': W + ';' + GEC_RIB}),
    ('Wilfred the Hairy made count of Barcelona', '多毛者威弗雷德受封巴塞罗那伯爵', 'evt.succession', 878, 878, [(BCN, 'party', ST_)], 'At the assembly of Troyes (878), after the revolt of Bernard of Gothia, Louis the Stammerer gave Barcelona, Girona and Osona to Wilfred, count of Urgell and Cerdanya.', '哥特边区之贝尔纳叛乱后，口吃者路易于特鲁瓦会议（878年）以巴塞罗那、赫罗纳与奥索纳授予乌赫尔与塞尔达尼亚伯爵威弗雷德。', {'source': W + ';' + HF_BCN}),
    ('Division of Wilfred the Hairy\'s counties', '多毛者威弗雷德诸伯国之分割', 'evt.partition', 897, 897, [(BCN, 'party', ''), (URG, 'party', ST_), (CER, 'party', ST_)], 'Wilfred died fighting the governor of Lleida (897); his sons divided his counties: Barcelona, Girona and Osona to Wilfred II Borrell and Sunyer, Urgell to Sunifred II, Cerdanya, Conflent and Berga to Miro II.', '威弗雷德与莱里达总督作战阵亡（897年）；诸子分其伯国：巴塞罗那、赫罗纳与奥索纳归威弗雷德二世·博雷尔与苏尼耶尔，乌赫尔归苏尼弗雷德二世，塞尔达尼亚、孔夫伦特与贝尔加归米罗二世。', {'source': W + ';' + GEC_CER}),
    ('Division of Raymond I\'s counties', '雷蒙一世诸伯国之分割', 'evt.partition', 920, 920, [(PAL, 'party', ''), (RIB, 'party', ST_)], 'At Raymond I\'s death (920) Bernard and Miro received Ribagorza and Isarn and Lope Pallars, each county whole.', '雷蒙一世卒（920年），贝尔纳与米罗得里瓦戈萨，伊萨恩与洛佩得帕利亚尔斯，各伯国保持完整。', {'source': W + ';' + GEC_PAL}),
    ('Sack of Barcelona (985)', '巴塞罗那之劫（985年）', 'evt.invasion', 985, 985, [(BCN, 'affected', ''), (COR, 'party', '')], 'Almanzor\'s army took and razed Barcelona (July 985); no help came from the Frankish king, and Borrell II did not renew his fealty to Hugh Capet (988).', '曼苏尔之军攻陷并夷平巴塞罗那（985年7月）；法兰克王未援，博雷尔二世未向于格·卡佩续表效忠（988年）。', {'wikidata': 'Q4110440'}),
    ('Division of Oliba Cabreta\'s counties', '奥利巴·卡夫雷塔诸伯国之分割', 'evt.partition', 988, 988, [(CER, 'party', ''), (BES, 'party', ST_)], 'Oliba Cabreta retired to Montecassino (988) and divided his counties: Besalú with Vallespir, Fenouillèdes and Peyrepertuse to Bernard Tallaferro, Cerdanya and Conflent to Wilfred II, Berga to Oliba.', '奥利巴·卡夫雷塔退隐蒙特卡西诺（988年）并分其伯国：贝萨卢连同巴利斯佩尔、弗努耶德与佩雷佩尔蒂斯归“铁斩者”贝尔纳，塞尔达尼亚与孔夫伦特归威弗雷德二世，贝尔加归奥利巴。', {'source': W + ';' + GEC_BES}),
    ('Division of Gausfred I\'s counties', '高斯弗雷德一世诸伯国之分割', 'evt.partition', 991, 991, [(EMP, 'party', ''), (ROU, 'party', ST_)], 'By his will (989), at Gausfred I\'s death (991) Hugh I received Empúries and Peralada and Giselbert I Roussillon.', '依其遗嘱（989年），高斯弗雷德一世卒（991年）后，于格一世得恩普里斯与佩拉拉达，吉塞尔贝特一世得鲁西永。', {'source': W + ';' + GEC_ROS}),
    ('Battle of Torà', '托拉之战', 'evt.battle', 1003, 1003, [(BCN, 'party', ''), (URG, 'party', ''), (BES, 'party', ''), (CER, 'party', ''), (COR, 'party', '')], 'The counts Ramon Borrell of Barcelona, Bernard I of Besalú, Ermengol I of Urgell and Wilfred II of Cerdanya, allied, fought a Cordoban army at Torà and Albesa (1003).', '巴塞罗那之拉蒙·博雷尔、贝萨卢之贝尔纳一世、乌赫尔之埃尔门戈尔一世与塞尔达尼亚之威弗雷德二世联军于托拉与阿尔贝萨与科尔多瓦军交战（1003年）。', {'wikidata': 'Q2890236'}),
    ('Catalan expedition to Córdoba', '加泰罗尼亚远征科尔多瓦', 'evt.war', 1010, 1010, [(BCN, 'party', ''), (URG, 'party', ''), (BES, 'party', ''), (COR, 'affected', '')], 'Ramon Borrell, Ermengol I of Urgell and Bernard I of Besalú led a Catalan army to Córdoba for the claimant Muhammad II in the caliphate\'s civil war; Ermengol was killed (1 September 1010).', '拉蒙·博雷尔、乌赫尔之埃尔门戈尔一世与贝萨卢之贝尔纳一世率加泰罗尼亚军赴科尔多瓦，于哈里发国内战中助争位者穆罕默德二世；埃尔门戈尔阵亡（1010年9月1日）。', {}),
    ('Division of Pallars', '帕利亚尔斯之分割', 'evt.partition', 1011, 1011, [(PAL, 'party', EN_), (PJ, 'party', ST_), (PS, 'party', ST_)], 'By Sunyer I\'s testament (1011) the county of Pallars was divided between his sons: Pallars Jussà to Raymond III, Pallars Sobirà to William II.', '依苏尼耶尔一世之遗嘱（1011年），帕利亚尔斯伯国分予其子：下帕利亚尔斯归雷蒙三世，上帕利亚尔斯归纪尧姆二世。', {'source': W + ';' + GEC_PAL}),
    ('War of Empúries and Roussillon', '恩普里斯与鲁西永之战', 'evt.war', 1014, 1020, [(EMP, 'party', ''), (ROU, 'party', ''), (BES, 'party', '')], 'On Giselbert I\'s death Hugh I of Empúries invaded Roussillon to reunite the counties; Gausfred II, helped by Bernard I of Besalú and Abbot Oliba, kept it, and peace was made (1019–1020).', '吉塞尔贝特一世卒后，恩普里斯之于格一世入侵鲁西永欲重合两伯国；高斯弗雷德二世得贝萨卢之贝尔纳一世与奥利巴修道院长之助保有之，终议和（1019—1020年）。', {}),
    ('Sancho III\'s conquest of Ribagorza', '桑乔三世征服里瓦戈萨', 'evt.invasion', 1017, 1025, [(RIB, 'affected', EN_), (NAV, 'party', '')], 'After William Isarn\'s death (1017), Sancho III of Pamplona occupied his portion of Ribagorza (1018) and by about 1025 held the whole by conquest and the submission of Mayor García.', '纪尧姆·伊萨恩卒（1017年）后，潘普洛纳之桑乔三世占据其所领之里瓦戈萨（1018年），约1025年以征服及马约尔·加西亚之臣服尽有全境。', {'certainty': PR, 'source': W + ';' + GEC_RIB}),
    ('Synod of Toulouges', '图卢热会议', 'evt.religious', 1027, 1027, [(ROU, 'party', '')], 'Abbot Oliba\'s synod at Toulouges in Roussillon proclaimed the Truce of God (1027), the earliest dated in Western Europe.', '奥利巴修道院长于鲁西永之图卢热召开会议，宣布上帝休战（1027年），为西欧有确切年代之最早者。', {}),
    ('Revolt of Mir Geribert', '米尔·赫里贝特之叛', 'evt.revolt', 1040, 1059, [(BCN, 'party', '')], 'Mir Geribert, the self-declared "prince of Olèrdola", led the longest of the castellans\' revolts against the count of Barcelona (1040–1059), ended by Ramon Berenguer I.', '自称“奥莱尔多拉亲王”之米尔·赫里贝特领导城堡主反抗巴塞罗那伯爵之最长叛乱（1040—1059年），为拉蒙·贝伦格尔一世所平。', {'wikidata': 'Q6872071'}),
    ('War of the two Pallars', '两帕利亚尔斯之战', 'evt.war', 1050, 1081, [(PJ, 'party', ''), (PS, 'party', ''), (URG, 'party', '')], 'Artau I of Pallars Sobirà, with rebel barons and Ermengol III of Urgell, took most of Raymond IV of Pallars Jussà\'s castles and his seat at Segur; Raymond recovered with Muslim help; convenientiae from 1064, peace after Artau\'s death (1081).', '上帕利亚尔斯之阿陶一世联合叛乱男爵与乌赫尔之埃尔门戈尔三世，夺取下帕利亚尔斯之雷蒙四世大部城堡及其驻地塞古尔；雷蒙借穆斯林之助收复；1064年起订立协定，阿陶卒（1081年）后和平。', {'start_precision': 'circa', 'certainty': PR}),
    ('Pact of Raymond of Cerdanya with Ramon Berenguer I', '塞尔达尼亚之雷蒙与拉蒙·贝伦格尔一世之协定', 'evt.treaty', 1058, 1058, [(CER, 'party', ''), (BCN, 'party', '')], 'After Ramon Berenguer I\'s intervention against his meddling in Urgell (1049–1050), Count Raymond of Cerdanya made a pact of alliance and homage with him and took his pay against the Moors (1058).', '拉蒙·贝伦格尔一世因其干预乌赫尔而出兵（1049—1050年）后，塞尔达尼亚伯爵雷蒙与之订立结盟称臣协定，并受其饷以抗摩尔人（1058年）。', {'source': W + ';' + GEC_CER}),
    ('Crusade of Barbastro', '巴尔瓦斯特罗十字军', 'evt.siege', 1064, 1065, [(URG, 'party', ''), (ARA, 'party', '')], 'An army of French, Catalan and Aragonese knights under Ermengol III of Urgell took Barbastro (1064); Ermengol was killed when al-Muqtadir of Zaragoza retook it (1065).', '乌赫尔之埃尔门戈尔三世率法兰西、加泰罗尼亚与阿拉贡骑士攻取巴尔瓦斯特罗（1064年）；萨拉戈萨之穆克塔迪尔收复该城时埃尔门戈尔阵亡（1065年）。', {'wikidata': 'Q1187521'}),
    ('Usatges of Barcelona', '《巴塞罗那惯例》', 'evt.constitution', 1068, 1068, [(BCN, 'party', '')], 'Ramon Berenguer I began the written Usatges, the customs of the comital court and the first full compilation of feudal law in Western Europe (c. 1068).', '拉蒙·贝伦格尔一世始编成文之《巴塞罗那惯例》，为伯爵法庭之习惯法，西欧首部完整之封建法汇编（约1068年）。', {'wikidata': 'Q3552536', 'start_precision': 'circa', 'certainty': PR}),
    ('Murder of Ramon Berenguer II', '拉蒙·贝伦格尔二世遇刺', 'evt.assassination', 1082, 1082, [(BCN, 'party', '')], 'Ramon Berenguer II was murdered while hunting (6 December 1082), it was believed by his twin Berenguer Ramon II, who ruled as guardian of his nephew.', '拉蒙·贝伦格尔二世狩猎时遇刺（1082年12月6日），时人以为其孪生兄弟贝伦格尔·拉蒙二世所为，后者以其侄监护人身份统治。', {}),
    ('Convenientia of Empúries and Roussillon', '恩普里斯与鲁西永之协定', 'evt.treaty', 1085, 1085, [(EMP, 'party', ''), (ROU, 'party', '')], 'Hugh II of Empúries and Giselbert II of Roussillon renewed their convenientia of 1075 defining their rights over castles and churches in the two counties and Peralada (29 May 1085).', '恩普里斯之于格二世与鲁西永之吉塞尔贝特二世重订1075年之协定，界定两伯国及佩拉拉达诸城堡与教会之权利（1085年5月29日）。', {'source': W + ';' + GEC_ROS}),
    ('Battle of Mollerussa', '莫列鲁萨之战', 'evt.battle', 1102, 1102, [(URG, 'party', '')], 'Ermengol V of Urgell was defeated and killed by an Almoravid army at Mollerussa (September 1102).', '乌赫尔之埃尔门戈尔五世于莫列鲁萨为穆拉比特军所败并阵亡（1102年9月）。', {'wikidata': 'Q20876392'}),
    ('Conquest of Balaguer', '征服巴拉格尔', 'evt.siege', 1105, 1105, [(URG, 'party', ''), (BCN, 'party', '')], 'With Guerau II of Cabrera and Ramon Berenguer III, the young Ermengol VI of Urgell took Balaguer (1105) and made it his capital.', '少年乌赫尔之埃尔门戈尔六世在卡夫雷拉之格劳二世与拉蒙·贝伦格尔三世协助下攻取巴拉格尔（1105年），并定为驻地。', {}),
    ('Union of Besalú with Barcelona', '贝萨卢并入巴塞罗那', 'evt.annexation', 1111, 1111, [(BES, 'affected', EN_), (BCN, 'party', '')], 'Bernard III of Besalú died (1111) and by the pact of his betrothal to Ximena (1107) the county passed to Ramon Berenguer III; Bernard William of Cerdanya, claiming its suzerainty, was compensated with Vallespir and Fenouillèdes.', '贝萨卢之贝尔纳三世卒（1111年），依其与希梅娜订婚之协定（1107年）伯国归拉蒙·贝伦格尔三世；主张宗主权之塞尔达尼亚之贝尔纳·纪尧姆获巴利斯佩尔与弗努耶德为补偿。', {'source': W + ';' + RAH_BES}),
    ('1113–1115 Balearic Islands expedition', '1113—1115年巴利阿里群岛远征', 'evt.war', 1113, 1115, [(BCN, 'party', ''), (MAJ, 'affected', '')], 'Founded on a treaty with Pisa (1113), Ramon Berenguer III led a crusade with Pisan, Catalan and Occitan forces that sacked Ibiza and Palma (1114–1115) before the Almoravids recovered the islands.', '依与比萨之条约（1113年），拉蒙·贝伦格尔三世率比萨、加泰罗尼亚与奥克联军发动十字军，劫掠伊维萨与帕尔马（1114—1115年），其后穆拉比特王朝收复诸岛。', {'wikidata': 'Q2472795'}),
    ('Union of Cerdanya with Barcelona', '塞尔达尼亚并入巴塞罗那', 'evt.annexation', 1117, 1117, [(CER, 'affected', EN_), (BCN, 'party', '')], 'Bernard William of Cerdanya died without heirs (1117; some sources 1118) and Cerdanya, Conflent and Berga passed to Ramon Berenguer III.', '塞尔达尼亚之贝尔纳·纪尧姆无嗣而卒（1117年；或作1118年），塞尔达尼亚、孔夫伦特与贝尔加归拉蒙·贝伦格尔三世。', {'source': W + ';' + GEC_CER}),
    ('Battle of Corbins', '科尔宾斯之战', 'evt.battle', 1126, 1126, [(BCN, 'party', ''), (PJ, 'party', '')], 'The Almoravid governor of Lleida defeated Ramon Berenguer III near Corbins; Bernard Raymond of Pallars Jussà was killed (the Pallars Jussà article dates his death 1124).', '莱里达之穆拉比特总督于科尔宾斯附近击败拉蒙·贝伦格尔三世；下帕利亚尔斯之贝尔纳·雷蒙阵亡（下帕利亚尔斯条目定其卒于1124年）。', {'wikidata': 'Q11908733', 'certainty': PR}),
    ('Siege of Tortosa (1148)', '托尔托萨之围（1148年）', 'evt.siege', 1148, 1148, [(BCN, 'party', '')], 'Ramon Berenguer IV, with Genoese, Templar and crusader forces of the Second Crusade, took Tortosa (30 December 1148).', '拉蒙·贝伦格尔四世与热那亚人、圣殿骑士团及第二次十字军之兵攻取托尔托萨（1148年12月30日）。', {'wikidata': 'Q18008727'}),
    ('Siege of Lleida (1149)', '莱里达之围（1149年）', 'evt.siege', 1149, 1149, [(BCN, 'party', ''), (URG, 'party', '')], 'Ramon Berenguer IV and Ermengol VI of Urgell took Lleida (24 October 1149), Ermengol receiving a third of the city.', '拉蒙·贝伦格尔四世与乌赫尔之埃尔门戈尔六世攻取莱里达（1149年10月24日），埃尔门戈尔得该城三分之一。', {'wikidata': 'Q130306874'}),
    ('Girard II\'s bequest of Roussillon', '吉拉尔二世遗赠鲁西永', 'evt.annexation', 1172, 1172, [(ROU, 'affected', EN_), (CARA, 'party', '')], 'Girard II of Roussillon, sick and childless, left the county to Alfonso II on the advice of his subjects; he died in 1172.', '鲁西永之吉拉尔二世患病无子，依其臣民之议以伯国遗阿方索二世；1172年卒。', {'source': W + ';' + GEC_ROS}),
    ('Donation of Pallars Jussà to Alfonso II', '以下帕利亚尔斯赠阿方索二世', 'evt.annexation', 1192, 1192, [(PJ, 'affected', EN_), (CARA, 'party', '')], 'Dulce de So gave Pallars Jussà to Alfonso II with the consent of many knights and good men of the land (27 May 1192).', '杜尔塞·德索经本地众多骑士与良民同意，以下帕利亚尔斯赠阿方索二世（1192年5月27日）。', {'source': W + ';' + GEC_PAL}),
    ('Urgell succession war', '乌赫尔继承战争', 'evt.succession', 1208, 1228, [(URG, 'party', ''), (CARA, 'party', '')], 'Guerau IV of Cabrera disputed Aurembiaix\'s succession (from 1206), held Urgell from 1213 and lost it when James I took Balaguer and restored her as his vassal (1228).', '卡夫雷拉之格劳四世争奥伦比亚伊斯之继承（1206年起），1213年起据有乌赫尔，海梅一世攻取巴拉格尔并复立其为封臣时失之（1228年）。', {}),
    ('Exchange of Urgell for Majorca', '以乌赫尔交换马略卡', 'evt.treaty', 1231, 1231, [(URG, 'affected', ''), (CARA, 'party', '')], 'After Aurembiaix\'s death Peter of Portugal exchanged Urgell with James I for the lordship of Majorca (1231); James held the county until he enfeoffed Ponç of Cabrera (1236).', '奥伦比亚伊斯卒后，葡萄牙之佩德罗以乌赫尔与海梅一世交换马略卡领地（1231年）；海梅领伯国至封卡夫雷拉之庞斯（1236年）。', {}),
    ('Revolt of 1276–1278 and the agreement of Agramunt', '1276—1278年叛乱与阿格拉蒙特协议', 'evt.revolt', 1276, 1278, [(URG, 'party', ''), (CARA, 'party', '')], 'Ermengol X joined the barons\' coalition against Peter III (1276), recovered his county from the Montcada, the king and the viscount of Cardona, and received Urgell as a fief at Agramunt (1278).', '埃尔门戈尔十世参与贵族联盟反抗佩德罗三世（1276年），自蒙卡达家族、国王与卡尔多纳子爵手中收复伯国，并于阿格拉蒙特以封地领乌赫尔（1278年）。', {}),
    ('Aragonese Crusade', '阿拉贡十字军', 'evt.war', 1284, 1285, [(EMP, 'affected', ''), (CARA, 'party', ''), (FRA, 'party', '')], 'Philip III of France invaded Catalonia through the Empordà (1285); Ponç V of Empúries fought with Peter III; the invasion failed.', '法王腓力三世经恩波尔达入侵加泰罗尼亚（1285年）；恩普里斯之庞斯五世随佩德罗三世作战；入侵失败。', {'wikidata': 'Q625133'}),
    ('Couserans wars of Pallars Sobirà', '上帕利亚尔斯之库塞朗战争', 'evt.war', 1298, 1332, [(PS, 'party', '')], 'The counts of Pallars Sobirà, Sibil·la and Hugh of Mataplana and their son, repelled three attacks of the viscounts of Couserans, backed by Roger Bernard III of Foix and the French crown.', '上帕利亚尔斯诸伯爵西比拉、马塔普拉纳的于格及其子击退得富瓦之罗杰·贝尔纳三世与法兰西王室支持之库塞朗子爵之三次进攻。', {'source': W + ';' + GEC_PAL}),
    ('Revolt of Ponç V of Empúries', '恩普里斯之庞斯五世之叛', 'evt.revolt', 1306, 1306, [(EMP, 'party', ''), (CARA, 'party', '')], 'Ponç V turned against James II and drove the king\'s officials out of Empúries, but was ruined and forced to submit (1306).', '庞斯五世反叛海梅二世，逐王室官员出恩普里斯，终败而被迫屈服（1306年）。', {'certainty': PR}),
    ('Death of Ermengol X and the passing of Urgell', '埃尔门戈尔十世之死与乌赫尔之移转', 'evt.succession', 1314, 1314, [(URG, 'party', EN_), (CARA, 'party', '')], 'Ermengol X died at Camporrells (1314), leaving Urgell to the infante Alfonso, husband of his grandniece Teresa d\'Entença; Urgell became an appanage of the royal house.', '埃尔门戈尔十世卒于坎波雷利斯（1314年），以乌赫尔遗其侄孙女特蕾莎·德恩滕萨之夫阿方索王子；乌赫尔成为王室亲王封地。', {}),
    ('Sale of Empúries to the infante Peter', '恩普里斯售予佩德罗王子', 'evt.annexation', 1325, 1325, [(EMP, 'affected', EN_), (CARA, 'party', '')], 'Hugh VI sold Empúries to the infante Peter, son of James II, for the barony of Pego and the towns of Xaló and Laguar in Valencia (1325).', '于格六世以恩普里斯售予海梅二世之子佩德罗王子，换取巴伦西亚之佩戈男爵领与哈洛、拉瓜尔两镇（1325年）。', {'source': W + ';' + GEC_EMP}),
    ('Catalan Civil War', '加泰罗尼亚内战', 'evt.civil_war', 1462, 1472, [(PS, 'party', ''), (CARA, 'party', '')], 'The Generalitat and the Council of the Principality fought John II; Hugh Roger III of Pallars Sobirà led their army until the capitulation of Pedralbes (1472), from which he alone was excluded.', '加泰罗尼亚议会与公国议会与胡安二世交战；上帕利亚尔斯之于格·罗杰三世统率其军至佩德拉尔韦斯投降（1472年），唯其一人不在赦免之列。', {'wikidata': 'Q2476062'}),
    ('Fall of Pallars Sobirà', '上帕利亚尔斯之陷落', 'evt.annexation', 1487, 1491, [(PS, 'affected', EN_), (CARA, 'party', '')], 'Hugh Roger III, in renewed rebellion with French support from 1484, was defeated and lost the county to the Crown (1487); his wife held Valencia d\'Àneu until 1491, when his lands passed to the Cardona as the Marquisate of Pallars.', '于格·罗杰三世自1484年借法国之助再叛，战败失伯国于王室（1487年）；其妻守巴伦西亚德阿内乌至1491年，后其领地归卡尔多纳家族为帕利亚尔斯侯国。', {'source': W + ';' + GEC_PAL})]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))
d.link_event('E04913', BCN, 'party', PH_, source=W + ';britannica_aragon_petronilla')
d.link_event('E04915', BCN, 'party', EN_, source=W + ';britannica_aragon_petronilla')
d.link_event('E04364', BCN, 'party', PH_, source=W)

# ------------------------------------------------------------------ 8. flags (§7c, strict): none attested for any of the ten (see notes/scripts/s260_flag_check.py)

# ------------------------------------------------------------------ 9. administrations (W10): none (the counties' Carolingian years are the West Frankish row's; al-Andalus is B10a)

# ------------------------------------------------------------------ 10. records (exclusions.csv; D6 a)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Sobrarbe and Ribagorza under Gonzalo (1035–1045)', '贡萨洛治下之索夫拉韦与里瓦戈萨（1035—1045年）', 1035, 1045, '', '', 'i5_v3', NAV, W + ';' + GEC_RIB,
         'Tested (S260, screening C058; D6 a): in Sancho III\'s division (1035) his son Gonzalo received Sobrarbe and Ribagorza and styled himself regulus; he "governed them as vassal of his elder brother" García III, who used the title princeps over his brothers (enwiki), and the kingdom was "an ephemeral project" without the support of the country (GEC); his vassals defected to Ramiro I of Aragon, who took the lands at his murder (1045). No war or treaty of his own (V3). Under D6 b it would be a polity 1035–1045.',
         '已检验（S260，筛选C058；D6 a）：桑乔三世分国（1035年）时其子贡萨洛得索夫拉韦与里瓦戈萨，自称“小王”；其“作为长兄加西亚三世之藩属而统治”，加西亚对诸弟用“首领”称号（英文维基），该王国为“昙花一现之计划”，不得当地支持（加泰罗尼亚大百科）；其封臣投奔阿拉贡之拉米罗一世，贡萨洛遇害（1045年）后拉米罗取其地。无自身战争与条约（V3）。依D6 b则为1035—1045年之政体。')]:
    XS.append(d.add_exclusion(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren, reason_zh=rzh))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-22)
for pid_, name, rel, q, nen, nzh in [
        (BCN, 'County of Barcelona', 'contains', 'Q7038', 'Snapshots 898–1168 (5.8 to 19.4 thousand km²; the layer\'s Wikipedia field is "Girona"; date_check: continues to 1168, the polity ends 1162)', '快照898—1168年（0.58万至1.94万平方公里；该图层维基百科字段为“Girona”；date_check：延至1168年，本政权止于1162年）'),
        (BCN, 'County of Osona', 'contains', 'Q1541779', 'Snapshots 990–1110 (1.5 to 2.3 thousand km²), Osona held with Barcelona (a phase of the county, R4 b)', '快照990—1110年（0.15万至0.23万平方公里），奥索纳与巴塞罗那同领（伯国之阶段，R4 b）'),
        (URG, 'County of Urgell', 'same', 'Q1514510', 'Snapshots 870–1795 with gaps (date_check: 870–897 draws Wilfred the Hairy\'s Urgell and Cerdanya (5.4–15.4); 1279 onwards a fragment of 0.3–0.4 for the appanage and the title; the polity is 897–1314)', '快照870—1795年，有缺（date_check：870—897年绘多毛者威弗雷德之乌赫尔与塞尔达尼亚（0.54万—1.54万）；1279年后为亲王封地与称号之0.03万—0.04万碎块；本政权为897—1314年）'),
        (EMP, 'County of Ampuria', 'same', 'Q1541699', 'Snapshots 1000–1414 (0.4 to 0.9 thousand km²; date_check: no layer before 1000, continues past the polity\'s end in 1325 to the appanage)', '快照1000—1414年（0.04万至0.09万平方公里；date_check：1000年前无图层，延至本政权1325年终止后之亲王封地）'),
        (EMP, 'County of Rosellón', 'contains', 'Q13522657', 'Snapshots 896–989 (4.7 thousand km²), Roussillon held by the counts of Empúries', '快照896—989年（0.47万平方公里），恩普里斯伯爵领有之鲁西永'),
        (ROU, 'County of Rosellón', 'same', 'Q13522657', 'Snapshots 990–1176 (3.8 to 4.7 thousand km²; date_check: continues to 1176, the polity ends 1172)', '快照990—1176年（0.38万至0.47万平方公里；date_check：延至1176年，本政权止于1172年）'),
        (CER, 'County of Besalú', 'contains', 'Q1541642', 'Snapshots 936–989 (2.3 to 6.4 thousand km²), Besalú held by the house of Cerdanya; the snapshot 898–921 is Radulf\'s Besalú, under Barcelona', '快照936—989年（0.23万至0.64万平方公里），塞尔达尼亚家族领有之贝萨卢；898—921年之快照为巴塞罗那治下拉杜尔夫之贝萨卢'),
        (PAL, 'County of Pallars', 'same', 'Q1541787', 'Snapshots 875–1014 (4.7 to 4.9 thousand km²; date_check: continues to 1014, the polity ends 1011)', '快照875—1014年（0.47万至0.49万平方公里；date_check：延至1014年，本政权止于1011年）'),
        (RIB, 'County of Ribagorza', 'same', 'Q1297894', 'Snapshots 866–1084 (15.4 to 171.8 thousand km²; date_check: before 920 Raymond I\'s Ribagorza, after 1018 Navarrese and Aragonese; the areas take in Sobrarbe and beyond, and 1028–1039 draw Sancho III\'s realm)', '快照866—1084年（1.54万至17.18万平方公里；date_check：920年前为雷蒙一世之里瓦戈萨，1018年后属纳瓦拉与阿拉贡；面积含索夫拉韦及更远之地，1028—1039年绘桑乔三世之王国）'),
        (PJ, 'County of Pallars Jussà', 'same', 'Q12723', 'Snapshots 1040–1191 (1.6 thousand km²; date_check: no layer 1011–1039)', '快照1040—1191年（0.16万平方公里；date_check：1011—1039年无图层）'),
        (PS, 'County of Pallars Sobirà', 'same', 'Q12719', 'Snapshots 1040–1201 (3.0 to 3.1 thousand km²; date_check: no layer 1011–1039 or after 1201)', '快照1040—1201年（0.30万至0.31万平方公里；date_check：1011—1039年及1201年后无图层）')]:
    d.set_crosswalk(pid_, name, relation=rel, wikidata=q, note_en=nen, note_zh=nzh, source=CLIO)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Western Qin (no. 6: C C C C C C, a typical small state); Kamakura shogunate 1221–1274 (no. 5: C B B C B C);
# Kingdom of Benin 1440–1600 (no. 18: B B B B B B); Republic of Venice 1205–1508 (no. 21: A B A B A B).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LTD = ('C', 'Limited evidence; a typical small state of its age assumed (G5).', '证据有限；按同期典型小国评定（G5）。')
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
MT = g('C', 'A mountain economy of herding and farming.', '山区农牧经济。')
SMALL = g('C', 'Local wars of a small county.', '小伯国之地方战事。')
HC = g('C', 'A hereditary county with a small court.', '有小型宫廷之世袭伯国。')
RT = {
  BCN: [CC(g('C', 'Resettlement of Osona and the frontier.', '重新垦殖奥索纳与边疆。'), g('C', 'Frontier wars with Lleida; Wilfred killed (897).', '与莱里达之边境战争；威弗雷德阵亡（897年）。'),
           g('B', 'Ripoll and Sant Joan de les Abadesses founded.', '创建里波尔与圣胡安德莱斯阿瓦德萨斯修道院。'), NT, g('C', 'Hereditary counts under nominal Frankish kings.', '名义法兰克王下之世袭伯爵。'), ORD),
        CC(g('C', 'Trade with Córdoba; mints at Barcelona.', '与科尔多瓦之贸易；巴塞罗那铸币。'), g('D', 'Barcelona sacked by Almanzor (985).', '巴塞罗那遭曼苏尔劫掠（985年）。'),
           g('B', 'Ripoll\'s scriptorium; Gerbert studied in Catalonia.', '里波尔抄经坊；热尔贝曾游学加泰罗尼亚。'), g('B', 'Arabic astronomy and the astrolabe reached Latin Europe through Ripoll.', '阿拉伯天文学与星盘经里波尔传入拉丁欧洲。'),
           g('C', 'Counts ruling several counties jointly.', '诸伯爵共治数伯国。'), ORD),
        CC(g('B', 'Gold parias from the taifas and the mancus coinage.', '诸泰法之黄金贡金与曼库斯金币。'), g('B', 'Parias imposed on the taifas; Carcassonne bought.', '向诸泰法征贡；购得卡尔卡松。'),
           g('B', 'Romanesque cathedral and Oliba\'s abbeys.', '罗马式主教座堂与奥利巴之修道院。'), NT,
           g('B', 'The first Usatges, a written feudal law, and the Peace and Truce.', '最初之《巴塞罗那惯例》成文封建法与上帝和平与休战。'), g('C', 'Castellans\' revolts subdued.', '城堡主之叛被平定。')),
        CC(g('B', 'Parias and growing Mediterranean trade.', '贡金与日增之地中海贸易。'), g('C', 'Defeated by the Cid; Tarragona held.', '败于熙德；守塔拉戈纳。'), OC, NT,
           g('D', 'Fratricide and a contested guardianship.', '弑兄与有争议之监护。'), ORD),
        CC(g('B', 'Maritime trade and alliance with Pisa and Genoa.', '海上贸易及与比萨、热那亚之同盟。'), g('B', 'The Balearic crusade (1114–1115).', '巴利阿里十字军（1114—1115年）。'),
           g('C', 'Ordinary output.', '文化产出一般。'), NT, g('B', 'Besalú and Cerdanya joined; Provence held.', '并贝萨卢与塞尔达尼亚；兼领普罗旺斯。'), ORD),
        CC(g('B', 'Maritime trade continued.', '海上贸易延续。'), g('C', 'No major campaign.', '无重大战事。'), OC, NT, g('C', 'A young count in a regional crisis.', '地区危机中之少年伯爵。'), ORD),
        CC(g('B', 'Tortosa and Lleida opened the Ebro.', '托尔托萨与莱里达打开埃布罗河谷。'), g('B', 'Took Tortosa (1148) and Lleida (1149).', '取托尔托萨（1148年）与莱里达（1149年）。'), OC, NT,
           g('B', 'A dynastic union keeping each realm\'s institutions.', '保存各国制度之王朝联合。'), ORD)],
  EMP: [CC(g('C', 'Coastal farming and fishing.', '沿海农渔。'), g('C', 'A fleet that raided the Balearics.', '袭掠巴利阿里群岛之舰队。'), g('C', 'Sant Pere de Rodes.', '罗德斯圣佩雷修道院。'), NT, HC, ORD),
        CC(LTD, SMALL, OC, NT, HC, LTD),
        CC(g('C', 'A comital coinage and the port of Empúries.', '伯爵铸币与恩普里斯港。'), SMALL, OC, NT, HC, ORD),
        CC(g('C', 'Ordinary economy.', '经济一般。'), g('C', 'A contingent in the conquest of Majorca.', '参与征服马略卡之部队。'), OC, NT, g('C', 'Royal privilege of autonomy; peace statutes.', '王室自治特权；和平法令。'), ORD),
        CC(g('C', 'Ordinary economy.', '经济一般。'), g('C', 'Fought the French invasion; a failed revolt.', '抵御法军入侵；叛乱失败。'), g('C', 'A rhymed Catalan Bible for the countess.', '为女伯爵所作之加泰罗尼亚语韵文圣经。'), NT,
           g('D', 'Revolt, submission and sale of the county.', '叛乱、屈服与出售伯国。'), ORD)],
  PAL: [CC(MT, g('C', 'Wars with Lleida and Huesca; Ribagorza largely lost.', '与莱里达及韦斯卡之战；里瓦戈萨大半失陷。'), g('C', 'A see of its own.', '自有主教区。'), NT, HC, LTD),
        CC(MT, SMALL, OC, NT, g('C', 'Joint rule by brothers.', '兄弟共治。'), LTD)],
  URG: [CC(LTD, SMALL, OC, NT, HC, LTD),
        CC(LTD, SMALL, OC, NT, g('C', 'Held by the counts of Barcelona.', '由巴塞罗那伯爵领有。'), LTD),
        CC(g('C', 'Frontier farming in the Segre plain.', '塞格雷平原边疆农业。'), g('B', 'Torà, Córdoba and Barbastro; frontier conquests.', '托拉、科尔多瓦与巴尔瓦斯特罗；边疆开拓。'), OC, NT, HC, ORD),
        CC(g('C', 'A comital coinage (1164); Lleida\'s third.', '伯爵铸币（1164年）；莱里达三分之一。'), g('B', 'Balaguer and Lleida taken.', '取巴拉格尔与莱里达。'), g('C', 'Solsona and Bellpuig de les Avellanes.', '索尔索纳与贝尔普伊格德莱斯阿韦利亚内斯。'), NT, HC, ORD),
        CC(g('C', 'Ordinary economy.', '经济一般。'), g('D', 'Civil war over the succession.', '继承内战。'), OC, NT, g('D', 'Usurpation and a king\'s intervention.', '篡位与国王干预。'), ORD),
        CC(g('C', 'Ordinary economy.', '经济一般。'), g('C', 'A revolt and service in royal campaigns.', '叛乱与参与王室征战。'), OC, NT, HC, ORD)],
  CER: [CC(MT, SMALL, g('B', 'Cuixà and Ripoll under the counts.', '诸伯爵治下之库克萨与里波尔。'), NT, HC, LTD),
        CC(MT, g('C', 'Wars with Carcassonne.', '与卡尔卡松之战。'), g('B', 'Cuixà and Ripoll; Abbot Oliba of the house.', '库克萨与里波尔；本家族之奥利巴修道院长。'), NT, g('C', 'The house\'s counties united under Oliba Cabreta.', '奥利巴·卡夫雷塔合并本家族诸伯国。'), ORD),
        CC(MT, SMALL, g('B', 'The abbey of Canigó and Romanesque Cuixà.', '卡尼古修道院与罗马式库克萨。'), NT, HC, ORD),
        CC(MT, g('C', 'A count in the crusade at Tripoli.', '一伯爵参与十字军于的黎波里。'), OC, NT, g('C', 'Weakened by the viscounts.', '为诸子爵所削弱。'), ORD)],
  RIB: [CC(MT, g('C', 'Defended the valleys against Córdoba.', '守诸河谷抵御科尔多瓦。'), g('C', 'The see of Roda.', '罗达主教区。'), NT, g('C', 'A county disputed after its line failed.', '本支绝嗣后伯国遭争夺。'), LTD)],
  BES: [CC(g('C', 'Its own coinage (969–1111).', '自行铸币（969—1111年）。'), SMALL, g('B', 'A see of its own and Romanesque Besalú.', '自有主教区与罗马式贝萨卢。'), NT, HC, ORD),
        CC(g('C', 'Silver coinage continued.', '银币铸造延续。'), SMALL, g('B', 'The Romanesque of Besalú, among the best of its age.', '贝萨卢之罗马式建筑，同时代之佳者。'), NT, g('C', 'A count with little support from his nobles.', '少贵族支持之伯爵。'), ORD)],
  ROU: [CC(LTD, g('C', 'Held off Empúries (1014–1020).', '抵御恩普里斯（1014—1020年）。'), g('C', 'The Truce of God at Toulouges (1027).', '图卢热之上帝休战（1027年）。'), NT, HC, LTD),
        CC(g('C', 'Perpignan grew as a market town.', '佩皮尼昂发展为集镇。'), g('C', 'A count in the First Crusade.', '一伯爵参与第一次十字军。'), OC, NT, HC, ORD)],
  PJ: [CC(MT, g('D', 'Lost Segur and most castles for a time.', '一度失塞古尔与大部城堡。'), OC, NT, g('D', 'Comital power reduced by rebel barons.', '伯爵权力为叛乱男爵所削。'), g('D', 'Peasants burdened with arbitrary exactions.', '农民负担任意征敛。')),
       CC(MT, SMALL, OC, NT, HC, ORD)],
  PS: [CC(MT, g('C', 'Raids on Pallars Jussà.', '袭掠下帕利亚尔斯。'), OC, NT, HC, g('D', 'Peasants burdened with arbitrary exactions.', '农民负担任意征敛。')),
       CC(LTD, SMALL, OC, NT, HC, LTD),
       CC(MT, g('C', 'Repelled the Couserans.', '击退库塞朗家族。'), OC, NT, g('C', 'A disputed succession settled by the king.', '国王裁定之继承争端。'), ORD),
       CC(MT, SMALL, OC, NT, HC, ORD),
       CC(MT, g('C', 'Led the Principality\'s army, then lost the county.', '统率公国之军，后失伯国。'), OC, NT, g('D', 'Rebellion and confiscation.', '叛乱与籍没。'), ORD)]}
SRC_R = {p: SRC[p] for p in ALL}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows = ph_rows(pid_)
    assert len(rows) == len(RT[pid_]), (pid_, len(rows), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows, RT[pid_]):
        rate(sid, gr, SRC_R[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| unions', UN)
