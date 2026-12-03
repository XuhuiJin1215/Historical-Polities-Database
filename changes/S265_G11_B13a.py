"""S265 — S3-G11-B13a: Imperial and Papal Italy to 1530, Tuscany and Lombardy (standards v1.58; S250 screening R1 b, batch plan B13, split
B13a/B13b by Xuhui on 2026-11-23 because B13 came to about 78 phases and 260 ruler rows).
Treats the Republic of Florence (P00509), the Republic of Siena (P00517), the commune of Lucca (P00538, retired: F3 not met) and the Republic
of Lucca (P01422, counted from 1530), Milan (P00685) with the Golden Ambrosian Republic (P01423); adds Scaliger Verona and Padua (screening
C082). Every legacy ruler row checked against enwiki ("Lordship of Milan", "List of heads of state of Florence", "Lords of Verona", "Lords of
Padua"), itwiki and WorldStatesmen ("Italian States" A–N: Lombardy (Milan), Lucca; P–V: Tuscany (Florence), Siena); F3 tested for each
unit (S250 R1 b: "a commune, signoria or march counts while it holds other communes or rules well beyond its contado for about 25 years";
one span through later lapses, as Syracuse, S253); re-phasing, dated attributes, codes, per-phase measures, events, the flag check,
relations, administrations (W10), records, crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S265). Report notes/sessions/2026-11-23-S265-G11-B13a.md. Template: changes/S264_G11_B12.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 F3 starts of the inland units: 'a' the first year each held another city or ruled well beyond its contado — Florence 1125 (Fiesole),
     Siena 1224 (Grosseto), Milan 1111 (Lodi; Como from 1127), Padua 1266 (Vicenza) — one span through later lapses | 'b' the legacy and
     screened starts: Florence 1115, Siena 1125, Milan 1311 (Matteo Visconti's vicariate; nominal start 1259), Padua 1318 (the Carraresi).
  D2 Florence under foreign lords (Manfred's vicar Guido Novello 1260–1266, Charles of Anjou 1267–1279, Robert of Naples 1313–1322, Charles of Calabria 1326–1328):
     'a' phases with effective_ruler rows (the priors and councils kept governing and Florence fought its own wars) | 'b' gaps, as Genoa's
     lordships in S264 D1 a (WorldStatesmen: "occupied by Sicily (Naples)" 1260–1266, 1313–1327). Chosen a (2026-11-23), with the rule: a gap when the lord's
     men replace the commune's own executive (Genoa 1311–1313, 1318–1335), a phase when the commune's executive keeps governing (Florence: priors in office 1322, 1326).
  D3 Siena under Gian Galeazzo Visconti (1399–1404): 'a' a gap (the lordship given to the duke, Milanese governors; as Pisa 1399–1405 and
     Genoa's lordships) | 'b' a phase.
  D4 The Golden Ambrosian Republic (1447–1450): 'a' a phase of Milan (P01423 retired): the commune's councils restored between two ducal
     houses, as Pisa's commune and signoria are one polity | 'b' kept a polity of its own (§3.1 R1, a change of state form).
  D5 Milan under Louis IV (July 1327 – January 1329): 'a' a gap (Galeazzo I deposed and imprisoned, an imperial vicar governed; WorldStatesmen:
     imperial rule 5 Jul 1327 – 23 Sep 1329; as Pisa 1327–1329, S263) | 'b' no gap (Azzone bought the vicariate; enwiki runs the lords on).
  D6 Siena under the Spanish garrison (1548–1552): 'a' a phase (the Balìa and the Concistoro kept governing; Siena rose and expelled the
     garrison) | 'b' a dependency gap (WorldStatesmen: Spanish occupation; an imperial minister, Diego Hurtado de Mendoza, directed affairs).

Run from the repo root:  python changes/S265_G11_B13a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S265')
DATE = '2026-11-23'
W, IT, CLIO = 'enwiki', 'itwiki', 'cliopatria'
SE = 'reg.south_europe'
FLO, SIE, LUC, LUC0, MIL, AMB = 'P00509', 'P00517', 'P01422', 'P00538', 'P00685', 'P01423'
HRE, FRA, FR1, VEN, PIS, TUS, NAPA, GEN, SIC = 'P00338', 'P00339', 'P00904', 'P00297', 'P00441', 'P00788', 'P00609', 'P00502', 'P00521'
TAG = ('S3-G11-B13a (S265): ', 'S3-G11-B13a（S265）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
HOS, EFF, MON, REG = 'head_of_state', 'effective_ruler', 'monarch', 'regent'
SIG, CAPT, POD, DUKE, GFL = 'title.signore', 'title.captain_of_the_people', 'title.podesta', 'title.duke_gongjue', 'title.gonfaloniere_for_life'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    WS_A=('ws_italy_b13a', 'WorldStatesmen.org, "Italian States" (A–N), the Lombardy (Milan) and Lucca sections (chronology and rulers) (read in the built-in browser, S265)', 'https://www.worldstatesmen.org/Italy_states.htm',
          'Milan: 16 Jan 1045 free commune; 6 Mar 1162 – 1176 imperial rule (largely destroyed March 1162); May 1259 lordship; della Torre 1259–1277 and Jun 1302 – Jul 1311; '
          'Visconti from 21 Jan 1277; 5 Jul 1327 – 23 Sep 1329 imperial rule (Guglielmo di Monforte, imperial vicar, Jul 1327 – Feb 1329); 1 May 1395 duchy; 14 Aug 1447 – 22 Mar 1450 '
          'Ambrosian Republic ("captains and defenders"); 6 Sep 1499 French occupation. Captains and lords with days (Pagano della Torre 1240; Martino 1247–1263; Manfredo Lancia 1253–1256; '
          'Filippo 1263–1265; Napo 1265–1277; Ottone Visconti 1277–1295 with William VII of Montferrat 1278–1282; Matteo I 1295–1302, 1311–1322; Guido della Torre 1307–1311; '
          'Galeazzo I 1322–1327; Azzone 15 Jan 1329 – 16 Aug 1339; Luchino 1339–1349; Giovanni 1349–1354; Bernabò, Galeazzo II, Matteo II from 5 Oct 1354; Gian Galeazzo 1378–1402; '
          'the dukes to Ludovico Sforza 1499; Bona of Savoy regent 1476–1480, Ludovico regent 1480–1494). Lucca: 1369 sovereignty bought; Paolo Guinigi lord Oct 1400 – 14 Aug 1430; '
          '4 Feb 1799 French occupation; bimonthly gonfalonieri.'),
    WS_P=('ws_italy2_b13a', 'WorldStatesmen.org, "Italian States" (P–V), the Tuscany (Florence) and Siena sections (chronology and rulers) (read in the built-in browser, S265)', 'https://www.worldstatesmen.org/Italy_states2.htm',
          'Florence: 1115–1120 free commune; 1160–1173 and 1195–1197 imperial administration; 16 Sep 1260 – 11 Nov 1266 and Jul 1313 – 28 Dec 1327 "occupied by Sicily (Naples)"; '
          '1293 gonfaloniere of justice; 1331 Prato, 1351 Pistoia, 1384 Arezzo, 1405 Pisa; Medici lords 1434–1494; 28 Nov 1494 – 7 Apr 1498 Savonarola; 11 May 1527 – 1530 Medici '
          'exiled; 4 Aug 1530 – 6 Jul 1531 imperial occupation; 27 Oct 1530 Medici heads of state; 1 May 1532 duchy. Siena: 1125 republic; 1186 recognised by Frederick I; 1224 Grosseto '
          'annexed; 15 Aug 1270 occupied by Naples; 6 Sep 1399 – 1404 occupied by Milan; 22 Jul 1487 lordship of the Petrucci; 1525 republic restored; 1548–1552 Spanish occupation; '
          '21 Apr 1555 – 3 Apr 1559 the republic at Montalcino. Petrucci lords with days.'),
    BR_LC=('britannica_lodi_como', 'Encyclopaedia Britannica, "Lodi" and "Como" (britannica.com; read through search extracts, S265)', 'https://www.britannica.com/place/Lodi-Italy',
           'Lodi: destroyed in the communal struggles of 1111 and by the Milanese in 1158, refounded by Frederick I; lost its independence to Milan in the 14th century. Como: a free '
           'commune in the 11th century, destroyed by the Milanese (1127); peace with Milan in 1183; after 1335 under the Visconti.'),
    CE_FG=('catholic_encyclopedia_florence_grosseto', 'Catholic Encyclopedia (1909), "Florence" and "Grosseto" (newadvent.org; en.wikisource; read through search extracts, S265)', 'https://www.newadvent.org/cathen/06105c.htm',
           'Florence: in the eleventh and twelfth centuries the Florentines fought successfully against Fiesole, which was destroyed in 1125, and against neighbouring feudal lords. '
           'Grosseto: in 1224 the Sienese captured it and were legally invested with it by the imperial vicar; thereafter Grosseto shared the fortunes of Siena.'),
    GARD=('gardner_siena_1902', 'Edmund G. Gardner, The Story of Siena and San Gimignano (London 1902) (read through a search extract, S265)', 'https://www.gutenberg.org/',
          'Grosseto was the first place of importance that, in 1224, fell permanently into the hands of the Sienese, a town previously swayed by the counts Aldobrandeschi.'),
    VIC=('padua_vicenza_1266', 'G. Cusa, "Changes of Rule and Historical Writings: the Transition from the Commune to the Signoria in the Historiography of Northeastern Italy" (Heidelberg University '
         'Publishing; abstract), and Encyclopaedia Britannica, "Vicenza" and "Italy" (read through search extracts, S265)', 'https://heiup.uni-heidelberg.de/catalog/view/1646/2845/132403',
         'Cusa compares Vicenza\'s changes of rule in 1266 and 1311 and the accession of the da Carrara in Padua between 1318 and 1337. Britannica: Vicenza was ruled by the Scaligers from 1311 '
         'until it passed to the Visconti (1387) and in 1404 to Venice; Padua was subject to the Carrara family from 1318.'),
    ANG=('angevin_florence_b13a', 'A. Zorzi, "Gli statuti di Firenze del 1322–1325: regimi politici e produzione normativa" (storiadifirenze.org); FLORE (University of Florence) '
         'handle 2158/1262439, abstract; N. Rubinstein, "Florence and the despots", TRHS 1952 (reference notes); Decameron Web, "Charles I of Anjou" (after DBI) (read through search extracts, S265)',
         'https://hdl.handle.net/2158/1262439',
         'Zorzi: the signorie of Charles of Anjou 1267–1279, Robert 1313–1322, Charles of Calabria 1326–1328, Walter of Brienne 1342–1343. FLORE: about 26 of the 77 years 1267–1343 under '
         'Angevin signoria (Charles 1267–9 [sic], Robert 1313–22, Charles 1326–8, Walter 1342–3). Rubinstein: Robert\'s signoria (1313–22) more in the nature of a protectorate. '
         'Decameron Web: Charles podestà of Florence, often in absentia, until 1280.'),
    LISTS=('enwiki_lords_lists', 'English Wikipedia, "Lords of Verona", "Lords of Padua", "List of heads of state of Florence" and "Lordship of Milan" (the tables of lords, read through the API, S265)', 'https://en.wikipedia.org/wiki/Lords_of_Padua',
           'Padua (after Kohl, Padua under the Carrara, 1998): Jacopo I 25 Jul 1318 – Nov 1324 (de jure abdicated in Nov 1319 to imperial vicars, de facto in control); Marsilio 1324–1338 '
           '(1328–1337 as Cangrande\'s vicar); Ubertino 1338–1345; Marsilietto Papafava 1345; Jacopo II 1345–1350; Jacopino 1350–1355 with Francesco I 1350–1388; Francesco II 1388–1389 and '
           '1390–1405; Gian Galeazzo Visconti 1389–1390. Verona: Mastino I 1259/1262–1277, Alberto I 1277–1301, Bartolomeo I, Alboino 1304–1311, Cangrande I (joint lord from 1308), '
           'Mastino II and Alberto II, Cangrande II 1351–1359, Cansignorio and Paolo Alboino 1359–1375, Bartolomeo II 1375–1381, Antonio 1381–1387. Florence: the Medici lords with days.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC_F = ';'.join((W, IT, WS_P, CE_FG))
SRC_S = ';'.join((W, IT, WS_P, CE_FG, GARD))
SRC_L = ';'.join((W, IT, WS_A))
SRC_M = ';'.join((W, IT, WS_A, BR_LC))
SRC_V = ';'.join((W, IT, LISTS, VIC))
SRC_P = ';'.join((W, IT, LISTS, VIC))


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    """A phase; short/long_ = (reason_en, reason_zh) for the Ph5 exceptions (the note opens with it)."""
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2): the span itself is short', '强制分界（Ph2）：时段本身短暂')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-23)
def g_(x):
    return f'{float(x):g}'
d.add_term('languages', id='lang.lombard', en='Lombard', zh='伦巴第语', parent='lang.romance', level='language', iso639_3='lmo', glottocode='lomb1257', wikidata='Q33754',
           note_en='The Gallo-Italic Romance language of Milan and Lombardy (not the Germanic language of the Lombards)', note_zh='米兰与伦巴第之加洛—意大利罗曼语（非伦巴底人之日耳曼语）', source=W)
d.add_term('places', id='place.verona', en='Verona', zh='维罗纳', note_en='Seat of the della Scala lords (1259–1387)', note_zh='斯卡拉家族领主之所在（1259—1387年）',
           modern_en='Verona, Veneto', modern_zh='威尼托大区维罗纳', country='ITA', lat=g_('45.43861111'), lon=g_('10.99277778'), wikidata='Q2028', source=W)
d.add_term('places', id='place.padua', en='Padua', zh='帕多瓦', note_en='Seat of the commune and of the Carrara lords (1318–1405)', note_zh='公社与卡拉拉家族领主之所在（1318—1405年）',
           modern_en='Padua, Veneto', modern_zh='威尼托大区帕多瓦', country='ITA', lat=g_('45.4078'), lon=g_('11.8733'), wikidata='Q617', source=W)
d.add_term('places', id='place.montalcino', en='Montalcino', zh='蒙塔尔奇诺', note_en='Seat of the Republic of Siena retired in Montalcino (1555–1559); hand point (the API gives no coordinates)',
           note_zh='退守蒙塔尔奇诺之锡耶纳共和国所在（1555—1559年）；手定坐标（API无坐标）', modern_en='Montalcino, Tuscany', modern_zh='托斯卡纳大区蒙塔尔奇诺', country='ITA',
           lat=g_('43.0592'), lon=g_('11.4892'), wikidata='Q91208', source=W)
for pid_, q in (('place.florence', ('43.77138889', '11.25416667', 'Q2044')), ('place.siena', ('43.31861111', '11.33055556', 'Q2751')), ('place.lucca', ('43.84166667', '10.50277778', 'Q13373'))):
    d.set_term('places', pid_, lat=g_(q[0]), lon=g_(q[1]), wikidata=q[2], source=W, reason='coordinates and QID from the enwiki API (S265)')

# ------------------------------------------------------------------ 1. polities and spans
d.set_polity(FLO, source=SRC_F, enwiki='Republic of Florence', wikidata='Q148540', founder_en='', founder_zh='')
d.set_polity(SIE, source=SRC_S, enwiki='Republic of Siena', wikidata='Q736727', founder_en='', founder_zh='')
d.set_polity(LUC, source=SRC_L, enwiki='Republic of Lucca', wikidata='Q1235720')
d.set_polity(MIL, source=SRC_M, enwiki='Duchy of Milan', wikidata='Q153529', founder_en='', founder_zh='')

# the commune of Lucca (P00538) fails F3 (screening C074, R1 b); the Golden Ambrosian Republic becomes a phase of Milan (D4 a)
d.remove_polity(LUC0, source=SRC_L,
                reason_en='S265 (screening C074, R1 b): the commune of Lucca held only its contado, Castruccio Castracani\'s conquests (Pistoia, Luni, Sarzana; 1316–1328) lasting under 25 years: F3 not met; recorded with the Guinigi signoria (filter); the Republic of Lucca (P01422) counts from 1530',
                reason_zh='S265（筛选C074，R1 b）：卢卡公社仅有其周边，卡斯特鲁乔·卡斯特拉卡尼之征服（皮斯托亚、卢尼、萨尔扎纳；1316—1328年）不足25年：不符F3；与圭尼吉家族统治一并记录（filter）；卢卡共和国（P01422）自1530年起算')
d.remove_polity(AMB, source=SRC_M,
                reason_en='S265 D4 a: the Golden Ambrosian Republic (1447–1450) is a phase of Milan (P00685), the commune\'s councils restored between the Visconti and the Sforza, as Pisa\'s commune and signoria are one polity',
                reason_zh='S265 D4 a：黄金安布罗西亚共和国（1447—1450年）为米兰（P00685）之一阶段，即维斯孔蒂与斯福尔扎之间恢复之公社议会，与比萨之公社与领主统治同属一政体')

# Florence (D1 a): from the conquest of Fiesole (1125)
d.set_span(FLO, 1, start=1125, end=1532, start_precision=X, end_precision=X, certainty=C, source=SRC_F,
           note_en=TAG[0] + 'The commune of Florence, counted from the capture and destruction of Fiesole (1125; Catholic Encyclopedia), the city and see whose comitatus Florence '
           'then held (S250 R1 b, F3: territory well beyond its contado; D1 a). Consuls are named from 1138; Frederick I and Henry VI took its contado under imperial administration '
           '(1185–1197; WorldStatesmen), a lapse of the filter read as Syracuse (S253), not a gap. The lordships given to Charles of Anjou (1267–1279), Robert of Naples (1313–1322) and Charles of Calabria '
           '(1326–1328) and the Ghibelline regime under Manfred\'s vicar (1260–1266) are phases (D2 a: the priors and councils kept governing). Ends when the Balìa\'s constitution of 27 April 1532 abolished the Signoria '
           'and the gonfaloniere and made Alessandro de\' Medici hereditary Duke of the Florentine Republic (1 May 1532; §3.1 R1: the Duchy of Florence, P00788). '
           'Nominal start: 1115 (the citizens refused Matilda\'s successor and formed a commune).',
           note_zh=TAG[1] + '佛罗伦萨公社，自攻取并摧毁菲耶索莱（1125年；天主教百科）起算，佛罗伦萨自此据有该城及其主教区之领地（S250 R1 b，F3：远超其周边之领土；D1 a）。'
           '1138年起见执政官之名；腓特烈一世与亨利六世将其周边置于帝国管辖（1185—1197年；WorldStatesmen），此为过滤条件之暂失，如叙拉古（S253）之例，非中断。授予安茹之查理（1267—1279年）、那不勒斯之罗伯特'
           '（1313—1322年）与卡拉布里亚之查理（1326—1328年）之领主权及曼弗雷德代理人下之吉伯林政权（1260—1266年）均为阶段（D2 a）。1532年4月27日巴利亚之宪法废除执政团与旗手，'
           '立亚历山德罗·德·美第奇为世袭“佛罗伦萨共和国公爵”（1532年5月1日；§3.1 R1：佛罗伦萨公国，P00788）而止。名义起始：1115年（市民拒奉玛蒂尔达之继承者，结成公社）。')

# Siena (D1 a, D3 a)
d.set_span(SIE, 1, start=1224, end=1559, source=SRC_S)
d.add_gap(SIE, last_year=1399, resume_year=1404, source=SRC_S, reason_en='Siena gave the lordship to Gian Galeazzo Visconti (6 September 1399); Milanese governors until 1404 (D3 a)')
d.set_span(SIE, 1, start_precision=X, end_precision=X, certainty=C, source=SRC_S,
           note_en=TAG[0] + 'The commune of Siena, counted from the capture of Grosseto (1224), a city and see beyond its contado that Siena was invested with by the imperial vicar and '
           'held thereafter (Catholic Encyclopedia; Gardner: "fell permanently into the hands of the Sienese"; S250 R1 b, F3; D1 a), then Montalcino, Montepulciano and the lands won '
           'at Montaperti (1260). Consuls from 1125, podestà from 1199, the Twenty-Four (1236), the Nine (1287–1355). The span breaks when Siena gave the lordship to Gian Galeazzo '
           'Visconti (6 September 1399; D3 a). Nominal start: 1125 (the first consul, after the deposition of Bishop Gualfredo).',
           note_zh=TAG[1] + '锡耶纳公社，自攻取格罗塞托（1224年）起算，此为其周边以外之城市与主教座，锡耶纳由帝国代理人授予并此后据有（天主教百科；加德纳：“永久落入锡耶纳人之手”；'
           'S250 R1 b，F3；D1 a），继有蒙塔尔奇诺、蒙特普尔恰诺及蒙塔佩尔蒂（1260年）所得之地。1125年起设执政官，1199年起设督政官，二十四人政府（1236年），九人政府（1287—1355年）。'
           '锡耶纳以领主权授予吉安·加莱亚佐·维斯孔蒂（1399年9月6日；D3 a）时中断。名义起始：1125年（主教瓜尔弗雷多被废后之首任执政官）。')
d.set_span(SIE, 2, start_precision=X, end_precision=X, certainty=C, source=SRC_S,
           note_en='After a gap (1399–1404: the lordship of Gian Galeazzo Visconti and his son\'s governors; D3 a), the Sienese expelled the Milanese and restored the Priors (1404; §3.3: '
           'the same republic, five years). The Petrucci signoria (1487–1525) and the Spanish garrison (1548–1552; D6 a) are phases. After the surrender of Siena (17 April 1555) the '
           'republic carried on at Montalcino under French protection, its capital lost and territory held (§3.3a). Ends when Montalcino was handed over after the Peace of '
           'Cateau-Cambrésis (3 April 1559); Siena went to Cosimo de\' Medici as a fief of Philip II (P00788).',
           note_zh='经中断（1399—1404年：吉安·加莱亚佐·维斯孔蒂及其子之总督之领主统治；D3 a）后，锡耶纳人逐米兰人，恢复执政官（1404年；§3.3：同一共和国，五年）。彼得鲁奇家族统治'
           '（1487—1525年）与西班牙驻军（1548—1552年；D6 a）为阶段。锡耶纳投降（1555年4月17日）后共和国在法国庇护下延续于蒙塔尔奇诺，失首都而保有领土（§3.3a）。卡托-康布雷齐和约后'
           '交出蒙塔尔奇诺（1559年4月3日）而止；锡耶纳作为腓力二世之封地归科西莫·德·美第奇（P00788）。')

# Lucca (screening C074): from 1530
d.set_span(LUC, 1, start=1530, end=1799, start_precision=X, end_precision=X, certainty=C, source=SRC_L,
           note_en=TAG[0] + 'The Republic of Lucca, counted from 1530, when Charles V\'s settlement of Italy ended the F1 period of the communes (S250 R1 b): from then on Lucca, '
           'governed by the Anziani and a bimonthly gonfaloniere, kept its own militia, treaties and envoys among the larger states (tested singly). Before 1530 the commune held only '
           'its contado and Castruccio Castracani\'s conquests lasted under 25 years: F3 not met (the commune and the Guinigi signoria are recorded, filter; P00538 retired). '
           'The Martinian law (1556) and the closure of the patriciate (1628) are phases. Ends with the French occupation and the democratic constitution (22 January – 4 February 1799); '
           'the democratic and later Napoleonic Lucca are recorded (X1024). Nominal start: 1369 (Charles IV\'s grant restored self-rule after Pisan rule).',
           note_zh=TAG[1] + '卢卡共和国，自1530年起算，是年查理五世之意大利安排结束诸公社之F1时期（S250 R1 b）：此后卢卡由长老会与两月一任之旗手治理，于诸大国间保有自己之民兵、'
           '条约与使节（单独检验）。1530年前公社仅有其周边，卡斯特鲁乔·卡斯特拉卡尼之征服不足25年：不符F3（公社与圭尼吉家族统治记录为filter；P00538退役）。马丁尼亚法（1556年）与贵族名录之封闭'
           '（1628年）为阶段。1799年法国占领、施行民主宪法（1799年1月22日—2月4日）而止；民主时期及其后之拿破仑时期卢卡另有记录（X1024）。名义起始：1369年（查理四世之许可于比萨统治后恢复自治）。')

# Milan (D1 a, D4 a, D5 a): the commune from 1111, through the lordship and the duchy to 1499
d.set_span(MIL, 1, start=1111, source=SRC_M)
d.set_span(MIL, 2, start=1447, source=SRC_M)
d.join_spans(MIL, source=SRC_M, reason='the Golden Ambrosian Republic is a phase (D4 a)')
d.add_gap(MIL, last_year=1162, resume_year=1167, source=SRC_M, reason_en='Frederick I razed Milan (March 1162) and dispersed its people into four villages under imperial officers until the rebuilding (April 1167)')
d.add_gap(MIL, last_year=1327, resume_year=1329, source=SRC_M, reason_en='Louis IV deposed and imprisoned Galeazzo I (July 1327); an imperial vicar governed until Azzone bought the vicariate (January 1329) (D5 a)')
SPM = sorted(d.spans(MIL), key=lambda s: int(s['start']))
assert [(s['start'], s['end']) for s in SPM] == [('1111', '1162'), ('1167', '1327'), ('1329', '1499')], [(s['start'], s['end']) for s in SPM]
MN = [
    (1, C, TAG[0] + 'Milan, counted from the commune\'s destruction of Lodi (1111; Britannica), whose people lived thereafter in villages under Milan, and the war that destroyed Como '
     '(1127): the commune held other communes for half a century (S250 R1 b, F3; D1 a; the screening\'s 1311 is D1 b). Ruled by consuls of the captains, valvassors and citizens '
     '(first attested 1117). The span breaks when Frederick I razed the city (March 1162). One polity from the commune through the lordship to the duchy: the signoria grew inside '
     'the commune\'s offices and the duchy (1395) was an elevation (v1.19), as Pisa\'s commune and lords are one polity.',
     TAG[1] + '米兰，自公社摧毁洛迪（1111年；不列颠百科）起算，洛迪居民此后居于米兰治下之村落，继有摧毁科莫之战（1127年）：公社据有他公社达半世纪（S250 R1 b，F3；D1 a；筛选之1311年为'
     'D1 b）。由首领、陪臣与市民之执政官治理（1117年始见）。腓特烈一世夷平该城（1162年3月）时中断。自公社经领主统治至公国为同一政体：领主权于公社职位中成长，公国（1395年）为晋封（v1.19），'
     '与比萨之公社与领主同属一政体同理。'),
    (2, C, 'After a gap (1162–1167: the city razed by Frederick I, its people dispersed into four villages under imperial officers), the Milanese rebuilt the walls with the Lombard League '
     '(April 1167; §3.3: the same commune, five years); Legnano (1176) and the Peace of Constance (1183). The della Torre (from 1240) and the Visconti (from 1277) rose through the '
     'commune\'s offices. Ends when Louis IV deposed and imprisoned Galeazzo I (5 July 1327; D5 a).',
     '经中断（1162—1167年：城为腓特烈一世所夷，居民散居帝国官员治下之四村）后，米兰人与伦巴第同盟重建城墙（1167年4月；§3.3：同一公社，五年）；莱尼亚诺（1176年）与康斯坦茨和约'
     '（1183年）。德拉托雷家族（1240年起）与维斯孔蒂家族（1277年起）经公社职位崛起。1327年7月5日路易四世废黜并囚禁加莱亚佐一世而止（D5 a）。'),
    (3, C, 'After a gap (1327–1329: Louis IV\'s imperial vicar governed; WorldStatesmen: imperial rule 5 July 1327 – 23 September 1329; D5 a), Azzone Visconti bought the vicariate and '
     'entered Milan (15 January 1329; §3.3: the same house). The duchy (1395) was an elevation of title (v1.19); the Golden Ambrosian Republic (1447–1450) restored the commune\'s '
     'councils between the Visconti and the Sforza and is a phase (D4 a). Ends with Louis XII\'s conquest (6 September 1499); the Sforza restorations and French, Spanish and '
     'Austrian Milan are tested in B20 (screening C092).',
     '经中断（1327—1329年：路易四世之帝国代理人治理；WorldStatesmen：1327年7月5日—1329年9月23日帝国统治；D5 a）后，阿佐内·维斯孔蒂购得代理权并入米兰（1329年1月15日；§3.3：'
     '同一家族）。公国（1395年）为晋封（v1.19）；黄金安布罗西亚共和国（1447—1450年）于维斯孔蒂与斯福尔扎之间恢复公社议会，为一阶段（D4 a）。1499年9月6日路易十二征服而止；'
     '斯福尔扎复位及法属、西属与奥属米兰于B20检验（筛选C092）。')]
for no, cert, nen, nzh in MN:
    d.set_span(MIL, no, start_precision=X, end_precision=X, certainty=cert, source=SRC_M, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 1b. adds: Scaliger Verona and Padua (screening C082)
VER = d.add_polity(fields=dict(name_en='Lordship of Verona', name_zh='维罗纳领地', qualifier_en='della Scala', qualifier_zh='斯卡拉家族', region_id=SE, present_day_codes='ITA',
                               evidence_tier='A', founder_en='Mastino I della Scala', founder_zh='马斯蒂诺一世·德拉斯卡拉',
                               note_en='No enwiki article on the lordship itself ("Lords of Verona" is a list, "Scaliger" the family); no QID set.',
                               note_zh='英文维基无该领地本身之条目（“维罗纳领主”为列表，“斯卡利杰里”为家族）；未设QID。'),
                   spans=[dict(start=1311, end=1387, start_precision=X, end_precision=X, certainty=C, source=SRC_V,
                               note_en=TAG[0] + 'Added (screening C082): the della Scala lordship of Verona, counted from 1311, when Henry VII made Alboino and Cangrande imperial vicars and '
                               'Vicenza passed from Padua to Cangrande (Britannica: ruled by the Scaligers from 1311): F3, held to 1387 (S250 R1 b). Cangrande added Padua, Feltre, Belluno and '
                               'Treviso (1328–1329); Mastino II and Alberto II held Brescia, Parma and Lucca until the war with Venice and Florence (1336–1339). Ends when Gian Galeazzo Visconti\'s '
                               'troops took Verona (18–19 October 1387) and Antonio della Scala fled to Venice. Evidence tier A. Nominal start: 1262 (Mastino I made perpetual captain of the people).',
                               note_zh=TAG[1] + '新增（筛选C082）：维罗纳之斯卡拉家族领地，自1311年起算，是年亨利七世立阿尔博伊诺与坎格兰德为帝国代理人，维琴察自帕多瓦转归坎格兰德（不列颠百科：'
                               '1311年起由斯卡利杰里统治）：F3，据有至1387年（S250 R1 b）。坎格兰德增得帕多瓦、费尔特雷、贝卢诺与特雷维索（1328—1329年）；马斯蒂诺二世与阿尔贝托二世据有布雷西亚、'
                               '帕尔马与卢卡，至与威尼斯及佛罗伦萨之战（1336—1339年）。1387年10月18—19日吉安·加莱亚佐·维斯孔蒂之军取维罗纳、安东尼奥·德拉斯卡拉逃往威尼斯而止。证据等级A。'
                               '名义起始：1262年（马斯蒂诺一世被立为终身人民长官）。')],
                   phases=[P(1311, 1329, 'Cangrande I', '坎格兰德一世',
                             'From the imperial vicariate and Vicenza (1311): the wars with Padua, Cangrande captain of the Ghibelline League (1318), Dante at his court, until he entered Padua and Treviso and died (1329).',
                             '自帝国代理权与维琴察（1311年）起：与帕多瓦之战，坎格兰德任吉伯林同盟统帅（1318年），但丁居其宫廷，至其入帕多瓦与特雷维索并卒（1329年）止。'),
                           P(1329, 1339, 'Mastino II and Alberto II', '马斯蒂诺二世与阿尔贝托二世',
                             'From the accession of Cangrande\'s nephews (1329): Brescia, Parma, Lucca and Pontremoli, the widest extent, until the war with Venice and Florence and the peace of 1339.',
                             '自坎格兰德之侄继位（1329年）起：布雷西亚、帕尔马、卢卡与蓬特雷莫利，疆域最广，至与威尼斯及佛罗伦萨之战与1339年和约止。'),
                           P(1339, 1387, 'The reduced lordship', '收缩之领地',
                             'From the peace of 24 January 1339 (Ph3: Padua, Treviso and Brescia lost): Verona and Vicenza under Mastino II, Cangrande II, Cansignorio and his sons, Castelvecchio and the Scaliger tombs, until the Visconti conquest (1387).',
                             '自1339年1月24日和约（Ph3：失帕多瓦、特雷维索与布雷西亚）起：马斯蒂诺二世、坎格兰德二世、坎西尼奥里奥及其子治下之维罗纳与维琴察，老城堡与斯卡拉家族墓，至维斯孔蒂征服（1387年）止。')],
                   ratings={}, source=SRC_V, reason_en='S265: Scaliger Verona (1311–1387), screening C082')
PAD = d.add_polity(fields=dict(name_en='Commune and Lordship of Padua', name_zh='帕多瓦公社与领地', region_id=SE, present_day_codes='ITA', evidence_tier='A',
                               note_en='No enwiki article on the state itself ("Lords of Padua" is a list, "Carraresi" the family); no QID set.',
                               note_zh='英文维基无该国本身之条目（“帕多瓦领主”为列表，“卡拉拉家族”为家族）；未设QID。'),
                   spans=[dict(start=1266, end=1328, start_precision=X, end_precision=X, certainty=PR, source=SRC_P,
                               note_en=TAG[0] + 'Added (screening C082, D1 a): Padua, counted from the commune\'s lordship over Vicenza (1266), which it held with Bassano and Rovigo until '
                               'Vicenza passed to Cangrande della Scala (1311): F3 for 45 years (S250 R1 b; the screening\'s Carrarese start is D1 b). The commune elected Jacopo da Carrara '
                               'captain and lord (25 July 1318); he submitted to Frederick of Austria (November 1319), whose imperial vicars governed beside the Carraresi until 1328 (a phase). '
                               'The span breaks when Marsilio da Carrara gave Padua to Cangrande and governed it as his vicar (September 1328).',
                               note_zh=TAG[1] + '新增（筛选C082，D1 a）：帕多瓦，自公社对维琴察之领主统治（1266年）起算，与巴萨诺及罗维戈一并据有，至维琴察转归坎格兰德·德拉斯卡拉（1311年）：'
                               'F3达45年（S250 R1 b；筛选之卡拉拉家族起点为D1 b）。公社推雅各布·达卡拉拉为长官与领主（1318年7月25日）；彼臣服奥地利之腓特烈（1319年11月），其帝国代理人'
                               '与卡拉拉家族并治至1328年（一阶段）。马尔西利奥·达卡拉拉以帕多瓦归坎格兰德并为其代理人治理（1328年9月）时中断。'),
                          dict(start=1337, end=1388, start_precision=X, end_precision=X, certainty=C, source=SRC_P,
                               note_en='After a gap (1328–1337: Scaliger lordship, Marsilio da Carrara governing as Cangrande\'s and then Mastino II\'s vicar), Marsilio rose with the Venetian '
                               'and Florentine league and expelled the Scaligeri (3 August 1337; §3.3: the same house, nine years). Francesco I il Vecchio held Feltre and Belluno (1360–1373) '
                               'and Treviso, Ceneda, Feltre and Belluno (1384–1388) and fought Venice in the War of Chioggia. Ends when Gian Galeazzo Visconti\'s troops entered Padua after Francesco '
                               'I\'s abdication (November 1388).',
                               note_zh='经中断（1328—1337年：斯卡拉家族之领主统治，马尔西利奥·达卡拉拉为坎格兰德及其后马斯蒂诺二世之代理人）后，马尔西利奥借威尼斯与佛罗伦萨同盟起事，逐斯卡拉家族'
                               '（1337年8月3日；§3.3：同一家族，九年）。老弗朗切斯科一世据有费尔特雷与贝卢诺（1360—1373年）及特雷维索、切内达、费尔特雷与贝卢诺（1384—1388年），并于基奥贾战争中'
                               '与威尼斯交战。弗朗切斯科一世退位后吉安·加莱亚佐·维斯孔蒂之军入帕多瓦（1388年11月）而止。'),
                          dict(start=1390, end=1405, start_precision=X, end_precision=X, certainty=C, source=SRC_P,
                               note_en='After a gap (1388–1390: Visconti lordship), Francesco II Novello retook Padua with Florentine and Bavarian help (19 June – 8 September 1390; §3.3: the same '
                               'house). Ends when Venice took Padua in the War of Padua (22 November 1405); Francesco and his sons were executed in Venice (1406).',
                               note_zh='经中断（1388—1390年：维斯孔蒂家族之领主统治）后，小弗朗切斯科二世得佛罗伦萨与巴伐利亚之助复取帕多瓦（1390年6月19日—9月8日；§3.3：同一家族）。帕多瓦战争中'
                               '威尼斯取帕多瓦（1405年11月22日）而止；弗朗切斯科及其子于威尼斯被处死（1406年）。')],
                   phases=[P(1266, 1318, 'The commune of Padua', '帕多瓦公社',
                             'From the lordship over Vicenza (1266): the university, Giotto\'s Scrovegni Chapel, the Salt War with Venice (1304), the loss of Vicenza (1311) and the wars with Cangrande, until the election of Jacopo da Carrara (1318).',
                             '自对维琴察之领主统治（1266年）起：大学，乔托之斯克罗威尼礼拜堂，与威尼斯之盐战（1304年），失维琴察（1311年）及与坎格兰德之战，至推举雅各布·达卡拉拉（1318年）止。'),
                           P(1318, 1328, 'Jacopo I and the imperial vicars', '雅各布一世与帝国代理人',
                             'From Jacopo da Carrara\'s election as captain and lord (1318; Ph2 a): the submission to Frederick of Austria and his vicars Ulrich of Walsee and Henry of Carinthia, Marsilio\'s succession (1324), until the surrender to Cangrande (1328).',
                             '自雅各布·达卡拉拉被推为长官与领主（1318年；Ph2 a）起：臣服奥地利之腓特烈及其代理人瓦尔塞之乌尔里希与卡林西亚之亨利，马尔西利奥继位（1324年），至降于坎格兰德（1328年）止。'),
                           P(1337, 1350, 'Marsilio, Ubertino and Jacopo II', '马尔西利奥、乌贝尔蒂诺与雅各布二世',
                             'From the expulsion of the Scaligeri (1337): Ubertino\'s building of the walls and the Reggia, the murder of Marsilietto Papafava (1345), until Jacopo II\'s murder (1350).',
                             '自逐斯卡拉家族（1337年）起：乌贝尔蒂诺筑城墙与宫殿，马尔西列托·帕帕法瓦被杀（1345年），至雅各布二世被杀（1350年）止。'),
                           P(1350, 1388, 'Francesco I il Vecchio', '老弗朗切斯科一世',
                             'From the accession of Francesco I with his uncle Jacopino (1350): Petrarch at Arquà, the wars with Venice (1372–1373) and of Chioggia (1378–1381), Treviso bought from Leopold of Austria (1384), until his abdication and the Visconti conquest (1388).',
                             '自弗朗切斯科一世与其叔雅科皮诺继位（1350年）起：彼特拉克居阿尔夸，与威尼斯之战（1372—1373年）及基奥贾战争（1378—1381年），自奥地利之利奥波德购得特雷维索（1384年），至其退位与维斯孔蒂征服（1388年）止。'),
                           P(1390, 1405, 'Francesco II Novello', '小弗朗切斯科二世',
                             'From the reconquest of 1390: the alliance with Florence against Gian Galeazzo, the seizure of Verona (1404), until the War of Padua and the Venetian conquest (1405).',
                             '自1390年复取起：与佛罗伦萨结盟抗吉安·加莱亚佐，夺取维罗纳（1404年），至帕多瓦战争与威尼斯征服（1405年）止。')],
                   ratings={}, source=SRC_P, reason_en='S265: Padua (1266–1405), screening C082, D1 a')

# ------------------------------------------------------------------ 2. re-phasing (§1a; Ph2 at changes of government and span, Ph3 and Ph4 elsewhere)
PH = {}
PH[FLO] = d.rephase(FLO, [
    P(1125, 1197, 'The consular commune', '执政官公社',
      'From the destruction of Fiesole (1125): consuls from 1138, the Tuscan league against the margrave, the wars with the Alberti and the Guidi, the imperial administration of the contado (1185–1197; F3 lapse), until the Tuscan league of San Genesio (1197).',
      '自摧毁菲耶索莱（1125年）起：1138年起之执政官，对边疆伯之托斯卡纳同盟，与阿尔贝蒂及圭迪家族之战，周边归帝国管辖（1185—1197年；F3暂失），至圣杰内西奥之托斯卡纳同盟（1197年）止。'),
    P(1197, 1250, 'The commune of the podestà', '督政官公社',
      'From the recovery of the contado on Henry VI\'s death (1197; Ph3): Semifonte destroyed (1202), the first podestà (1207), the feud of the Buondelmonti and the Amidei (1216), Frederick of Antioch\'s Ghibelline regime (1246), until the Primo Popolo (1250).',
      '自亨利六世卒后收复周边（1197年；Ph3）起：摧毁塞米丰泰（1202年），首任督政官（1207年），邦戴尔蒙蒂与阿米德伊之仇（1216年），安条克之腓特烈之吉伯林政权（1246年），至第一平民政府（1250年）止。'),
    P(1250, 1293, 'The Primo Popolo and the Guelph–Ghibelline wars', '第一平民政府与归尔甫—吉伯林之争',
      'From the Primo Popolo (October 1250; Ph3): the florin (1252), Montaperti and the Ghibelline regime under Manfred\'s vicar Guido Novello (1260–1266; D2 a), the Guelph return and the lordship of Charles of Anjou (1267–1279; D2 a), the peace of Cardinal Latino (1280), the priors of the guilds (1282), Campaldino (1289), until the Ordinances of Justice (1293).',
      '自第一平民政府（1250年10月；Ph3）起：弗罗林金币（1252年），蒙塔佩尔蒂及曼弗雷德代理人圭多·诺韦洛下之吉伯林政权（1260—1266年；D2 a），归尔甫派复归及安茹之查理之领主统治（1267—1279年；D2 a），拉蒂诺枢机之和约（1280年），行会执政团（1282年），坎帕尔迪诺（1289年），至《正义法规》（1293年）止。'),
    P(1293, 1343, 'From the Ordinances of Justice to the Duke of Athens', '自《正义法规》至雅典公爵',
      'From the Ordinances of Justice (1293; Ph3): the Black and White Guelphs and Dante\'s exile (1302), the lordships of Robert of Naples (1313–1322) and Charles of Calabria (1326–1328; D2 a), Altopascio (1325), Prato and Pistoia, the bank failures, until the expulsion of Walter of Brienne (1343).',
      '自《正义法规》（1293年；Ph3）起：黑白归尔甫派与但丁流放（1302年），那不勒斯之罗伯特（1313—1322年）与卡拉布里亚之查理（1326—1328年；D2 a）之领主统治，阿尔托帕肖（1325年），普拉托与皮斯托亚，银行倒闭，至逐布列讷之瓦尔特（1343年）止。'),
    P(1343, 1382, 'The guild republic and the Ciompi', '行会共和国与梳毛工',
      'From the rising against the Duke of Athens (26 July 1343; Ph3): the Black Death (1348), the War of the Eight Saints (1375–1378), the Ciompi revolt (1378), until the fall of the minor guilds\' government (1382).',
      '自反雅典公爵之起事（1343年7月26日；Ph3）起：黑死病（1348年），八圣徒之战（1375—1378年），梳毛工起义（1378年），至小行会政府倒台（1382年）止。'),
    P(1382, 1434, 'The Albizzi oligarchy', '阿尔比齐寡头政体',
      'From the restoration of the great guilds (1382; Ph3): Arezzo (1384), the wars with Gian Galeazzo Visconti, Pisa (1406), Livorno (1421), the catasto (1427), the war with Lucca, until Cosimo de\' Medici\'s return (1434).',
      '自大行会复辟（1382年；Ph3）起：阿雷佐（1384年），与吉安·加莱亚佐·维斯孔蒂诸战，比萨（1406年），里窝那（1421年），财产登记税（1427年），对卢卡之战，至科西莫·德·美第奇归来（1434年）止。'),
    P(1434, 1494, 'The Medici ascendancy', '美第奇家族之优势',
      'From Cosimo de\' Medici\'s return (October 1434; Ph3): Anghiari (1440), the Peace of Lodi (1454), Lorenzo the Magnificent, the Pazzi conspiracy (1478), until Piero II\'s expulsion (November 1494).',
      '自科西莫·德·美第奇归来（1434年10月；Ph3）起：安吉亚里（1440年），洛迪和约（1454年），“豪华者”洛伦佐，帕齐阴谋（1478年），至彼得罗二世被逐（1494年11月）止。'),
    P(1494, 1512, 'The popular republic', '平民共和国',
      'From the expulsion of the Medici (9 November 1494; Ph3): the Great Council, Savonarola (to 1498), Piero Soderini gonfaloniere for life (1502), Machiavelli\'s militia and the reconquest of Pisa (1509), until the Spanish sack of Prato and the Medici return (1512).',
      '自逐美第奇家族（1494年11月9日；Ph3）起：大议会，萨伏那洛拉（至1498年），皮耶罗·索德里尼任终身旗手（1502年），马基雅维利之民兵与收复比萨（1509年），至西班牙军洗劫普拉托与美第奇复归（1512年）止。'),
    P(1512, 1527, 'The Medici restored', '美第奇家族复归',
      'From the return of Cardinal Giovanni de\' Medici (31 August 1512; Ph3): Florence governed for the Medici popes Leo X and Clement VII through Giuliano, Lorenzo, Cardinal Giulio and Cardinal Passerini, until the expulsion after the Sack of Rome (May 1527).',
      '自乔万尼·德·美第奇枢机归来（1512年8月31日；Ph3）起：佛罗伦萨经朱利亚诺、洛伦佐、朱利奥枢机与帕塞里尼枢机为美第奇家族之教宗利奥十世与克雷芒七世治理，至罗马之劫后被逐（1527年5月）止。'),
    P(1527, 1532, 'The last republic and the siege', '最后之共和国与围城',
      'From the expulsion of the Medici (16 May 1527; Ph3): the last republic, the siege by the imperial army (October 1529 – August 1530), Charles V\'s decree making the Medici heads of state (1530) and Alessandro\'s arrival (1531), until the duchy (1532).',
      '自逐美第奇家族（1527年5月16日；Ph3）起：最后之共和国，帝国军之围（1529年10月—1530年8月），查理五世立美第奇家族为国家首脑之诏令（1530年）与亚历山德罗到任（1531年），至公国（1532年）止。',
      short=('the last Florentine republic and the siege, a period historiography treats on its own (Ph5 rare short phase)', '最后之佛罗伦萨共和国与围城，史学视为独立时期（Ph5罕见短阶段）'))],
    source=SRC_F, reason='S265: Florence re-phased (D1 a, D2 a)')
PH[SIE] = d.rephase(SIE, [
    P(1224, 1270, 'Ghibelline Siena and Montaperti', '吉伯林派之锡耶纳与蒙塔佩尔蒂',
      'From the capture of Grosseto (1224): the Twenty-Four (1236), the alliance with Manfred, the victory at Montaperti (1260) and the lands it brought, Colle (1269), until the surrender to Charles of Anjou (1270).',
      '自攻取格罗塞托（1224年）起：二十四人政府（1236年），与曼弗雷德结盟，蒙塔佩尔蒂之胜（1260年）及其所得之地，科莱（1269年），至降于安茹之查理（1270年）止。'),
    P(1270, 1287, 'The Guelph turn', '转向归尔甫派',
      'From the surrender to Charles of Anjou (15 August 1270; Ph3): the Guelph governments of the Thirty-Six and the Fifteen, the exclusion of the magnates (1277), until the Nine (1287).',
      '自降于安茹之查理（1270年8月15日；Ph3）起：三十六人与十五人之归尔甫派政府，排除豪门（1277年），至九人政府（1287年）止。'),
    P(1287, 1355, 'The Government of the Nine', '九人政府',
      'From the Nine (1287; Ph3): the Palazzo Pubblico and Lorenzetti\'s Good Government, the cathedral, Massa Marittima and Grosseto (1335–1336), the Black Death (1348), until Charles IV\'s passage and the fall of the Nine (1355).',
      '自九人政府（1287年；Ph3）起：市政厅与洛伦泽蒂之《好政府》，主教座堂，马萨马里蒂马与格罗塞托（1335—1336年），黑死病（1348年），至查理四世过境与九人政府倒台（1355年）止。'),
    P(1355, 1399, 'The Twelve, the Reformers and the Priors', '十二人、改革派与执政官',
      'From the fall of the Nine (1355; Ph3): the Twelve, the Thirteen, the Reformers and the Bruco rising (1371), the Priors (1385), the war with Florence over Montepulciano, until the submission to Gian Galeazzo Visconti (1399).',
      '自九人政府倒台（1355年；Ph3）起：十二人、十三人、改革派与布鲁科起事（1371年），执政官（1385年），与佛罗伦萨争蒙特普尔恰诺之战，至臣服吉安·加莱亚佐·维斯孔蒂（1399年）止。'),
    P(1404, 1487, 'The restored republic', '复兴之共和国',
      'From the expulsion of the Milanese (1404): the treaty with Florence over Montepulciano (1404), Pius II and Pienza, the high sovereignty over Santa Fiora (1471), the Aragonese influence (1480–1482), until Pandolfo Petrucci\'s return (1487).',
      '自逐米兰人（1404年）起：与佛罗伦萨关于蒙特普尔恰诺之约（1404年），庇护二世与皮恩扎，对圣菲奥拉之最高主权（1471年），阿拉贡之影响（1480—1482年），至潘多尔福·彼得鲁奇归来（1487年）止。'),
    P(1487, 1525, 'The Petrucci signoria', '彼得鲁奇家族统治',
      'From Pandolfo Petrucci\'s return with the exiles (22 July 1487; Ph3): his rule through the Balìa, Cesare Borgia (1503), his sons and kin Borghese, Raffaele, Francesco and Fabio, until their expulsion (1525).',
      '自潘多尔福·彼得鲁奇偕流亡者归来（1487年7月22日；Ph3）起：其经巴利亚之统治，切萨雷·博尔贾（1503年），其子与亲属博尔盖塞、拉法埃莱、弗朗切斯科与法比奥，至被逐（1525年）止。'),
    P(1525, 1555, 'The last republic', '最后之共和国',
      'From the expulsion of the Petrucci (1525; Ph3): Camollia (1526), Charles V\'s protection and the Spanish garrison (1548–1552; D6 a), the rising of 26 July 1552 and French protection, the war with Cosimo de\' Medici, Marciano (1554), until the surrender after the siege (17 April 1555).',
      '自逐彼得鲁奇家族（1525年；Ph3）起：卡莫利亚（1526年），查理五世之庇护与西班牙驻军（1548—1552年；D6 a），1552年7月26日起事与法国庇护，与科西莫·德·美第奇之战，马尔恰诺（1554年），至围城后投降（1555年4月17日）止。'),
    P(1555, 1559, 'The Republic at Montalcino', '蒙塔尔奇诺之共和国',
      'From the surrender of Siena (April 1555; Ph3: the capital lost): the republic retired to Montalcino under Piero Strozzi, Monluc and French protection, until Montalcino was handed over after Cateau-Cambrésis (1559).',
      '自锡耶纳投降（1555年4月；Ph3：失首都）起：共和国在皮耶罗·斯特罗齐、蒙吕克与法国庇护下退守蒙塔尔奇诺，至卡托-康布雷齐和约后交出蒙塔尔奇诺（1559年）止。',
      short=('the republic retired to Montalcino, its capital lost (Ph3), a period of its own in Sienese history', '共和国退守蒙塔尔奇诺，失首都（Ph3），为锡耶纳史上之独立时期'))],
    source=SRC_S, reason='S265: Siena re-phased (D1 a, D3 a, D6 a)')
PH[LUC] = d.rephase(LUC, [
    P(1530, 1556, 'The republic of the Anziani', '长老会共和国',
      'From the settlement of 1530: the Straccioni rising (1531–1532), Burlamacchi\'s plot and execution (1548), until the Martinian law (1556).',
      '自1530年之安排起：褴褛者起事（1531—1532年），布尔拉马基之密谋与被处死（1548年），至马丁尼亚法（1556年）止。'),
    P(1556, 1628, 'From the Martinian law', '自马丁尼亚法起',
      'From the Martinian law (1556; Ph3: office limited to old Lucchese families): the silk trade, the war with Modena in the Garfagnana (1613), until the book of the nobility (1628).',
      '自马丁尼亚法（1556年；Ph3：任职限于卢卡世家）起：丝绸贸易，与摩德纳争加尔法尼亚纳之战（1613年），至贵族名录（1628年）止。'),
    P(1628, 1799, 'The closed patriciate', '封闭之贵族共和国',
      'From the book of the nobility (1628; Ph3): an oligarchy of about two hundred families, neutrality bought from Spain and the emperor (1700), the waters dispute with Tuscany (1755), until the French entry (January 1799).',
      '自贵族名录（1628年；Ph3）起：约二百家族之寡头政体，向西班牙与皇帝购买中立（1700年），与托斯卡纳之水争（1755年），至法军入城（1799年1月）止。',
      long_=('no turning point of the kinds Ph2 and Ph3 name between the closure of the patriciate and the French entry', '自贵族封闭至法军入城之间无Ph2、Ph3所列之转折'))],
    source=SRC_L, reason='S265: Lucca counted from 1530 and re-phased')
PH[MIL] = d.rephase(MIL, [
    P(1111, 1162, 'The consular commune: Lodi and Como', '执政官公社：洛迪与科莫',
      'From the destruction of Lodi (1111): the consuls (1117), the destruction of Como (1127), the hegemony over Lombardy that the diet of Constance heard complaints of (1153), Frederick I\'s wars, until the city was razed (1162).',
      '自摧毁洛迪（1111年）起：执政官（1117年），摧毁科莫（1127年），康斯坦茨帝国会议所闻控诉之伦巴第霸权（1153年），腓特烈一世之战，至城被夷平（1162年）止。'),
    P(1167, 1240, 'The commune of the Lombard League', '伦巴第同盟之公社',
      'From the rebuilding with the Lombard League (1167): Legnano (1176), the Peace of Constance (1183), the Credenza di Sant\'Ambrogio (1198), the second league against Frederick II and Cortenuova (1237), until Pagano della Torre (1240).',
      '自与伦巴第同盟重建（1167年）起：莱尼亚诺（1176年），康斯坦茨和约（1183年），圣安布罗修斯信众会（1198年），抗腓特烈二世之第二同盟与科尔泰诺瓦（1237年），至帕加诺·德拉托雷（1240年）止。'),
    P(1240, 1277, 'The della Torre', '德拉托雷家族',
      'From Pagano della Torre\'s captaincy of the Credenza (1240; Ph3): Martino della Torre, lord from 1259, Filippo and Napo, Como and Lodi under Milan, until Napo\'s defeat at Desio (1277).',
      '自帕加诺·德拉托雷任信众会长官（1240年；Ph3）起：1259年起为领主之马蒂诺·德拉托雷，菲利波与纳波，米兰治下之科莫与洛迪，至纳波败于德西奥（1277年）止。'),
    P(1277, 1311, 'Ottone and Matteo Visconti', '奥托内与马泰奥·维斯孔蒂',
      'From Archbishop Ottone Visconti\'s victory at Desio (21 January 1277; Ph3): William VII of Montferrat as captain, Matteo Visconti captain and lord, the della Torre return under Guido (1302–1311), until Henry VII\'s coronation at Milan and Matteo\'s vicariate (1311).',
      '自奥托内·维斯孔蒂大主教于德西奥获胜（1277年1月21日；Ph3）起：蒙费拉之威廉七世任长官，马泰奥·维斯孔蒂任长官与领主，德拉托雷家族在圭多治下复归（1302—1311年），至亨利七世于米兰加冕与马泰奥受代理权（1311年）止。'),
    P(1311, 1327, 'Matteo I and Galeazzo I', '马泰奥一世与加莱亚佐一世',
      'From Matteo Visconti\'s imperial vicariate (1311; Ph2 a: a hereditary signoria): Piacenza, Pavia, Tortona, Alessandria, Cremona and Bergamo, the papal crusade (1322–1324), Vaprio (1324), until Louis IV deposed Galeazzo (1327).',
      '自马泰奥·维斯孔蒂之帝国代理权（1311年；Ph2 a：世袭领主统治）起：皮亚琴察、帕维亚、托尔托纳、亚历山德里亚、克雷莫纳与贝加莫，教宗之十字军（1322—1324年），瓦普里奥（1324年），至路易四世废加莱亚佐（1327年）止。'),
    P(1329, 1354, 'Azzone, Luchino and Archbishop Giovanni', '阿佐内、卢基诺与乔万尼大主教',
      'From Azzone\'s purchase of the vicariate (1329): Bergamo, Novara, Cremona, Brescia, Parabiago (1339), Luchino and Giovanni, Bologna (1350) and Genoa (1353), until Giovanni\'s death (1354).',
      '自阿佐内购得代理权（1329年）起：贝加莫、诺瓦拉、克雷莫纳、布雷西亚，帕拉比亚戈（1339年），卢基诺与乔万尼，博洛尼亚（1350年）与热那亚（1353年），至乔万尼卒（1354年）止。'),
    P(1354, 1385, 'Bernabò and Galeazzo II', '贝尔纳博与加莱亚佐二世',
      'From the division among Giovanni\'s nephews (5 October 1354; Ph3): Milan held jointly, Bernabò in the east and Galeazzo II at Pavia, the wars with Montferrat and the papacy, Gian Galeazzo\'s succession at Pavia (1378), until his coup against Bernabò (1385).',
      '自乔万尼诸侄分治（1354年10月5日；Ph3）起：米兰共治，贝尔纳博居东、加莱亚佐二世居帕维亚，与蒙费拉及教廷之战，吉安·加莱亚佐于帕维亚继位（1378年），至其对贝尔纳博之政变（1385年）止。'),
    P(1385, 1402, 'Gian Galeazzo Visconti', '吉安·加莱亚佐·维斯孔蒂',
      'From the coup of 6 May 1385 (Ph3): Verona, Vicenza and Padua (1387–1388), the duchy (1395), Pisa (1399), Siena, Perugia and Bologna (1402), until his death (3 September 1402).',
      '自1385年5月6日政变（Ph3）起：维罗纳、维琴察与帕多瓦（1387—1388年），公国（1395年），比萨（1399年），锡耶纳、佩鲁贾与博洛尼亚（1402年），至其卒（1402年9月3日）止。'),
    P(1402, 1412, 'Giovanni Maria and the break-up', '乔万尼·马里亚与瓦解',
      'From Gian Galeazzo\'s death (1402): the regency, the cities seized by condottieri and old lords, Venice taking Verona, Vicenza and Padua, until Giovanni Maria\'s murder (1412).',
      '自吉安·加莱亚佐卒（1402年）起：摄政，诸城为雇佣兵队长与旧领主所夺，威尼斯取维罗纳、维琴察与帕多瓦，至乔万尼·马里亚被杀（1412年）止。'),
    P(1412, 1447, 'Filippo Maria Visconti', '菲利波·马里亚·维斯孔蒂',
      'From Filippo Maria\'s accession (1412): the reconquest of Lombardy with Carmagnola, Genoa (1421–1435), the wars with Venice and Florence, Maclodio (1427), Anghiari (1440), until his death (13 August 1447).',
      '自菲利波·马里亚继位（1412年）起：与卡尔马尼奥拉重征伦巴第，热那亚（1421—1435年），与威尼斯及佛罗伦萨之战，马克洛迪奥（1427年），安吉亚里（1440年），至其卒（1447年8月13日）止。'),
    P(1447, 1450, 'The Ambrosian Republic', '安布罗西亚共和国',
      'From the proclamation of 14 August 1447 (Ph2 a: a republic): the captains and defenders of liberty, the war with Venice, Francesco Sforza first as general and then as besieger, until his entry (1450).',
      '自1447年8月14日宣告（Ph2 a：共和制）起：自由之长官与捍卫者，与威尼斯之战，弗朗切斯科·斯福尔扎先为统帅后为围城者，至其入城（1450年）止。',
      short=('a mandatory boundary (Ph2 a): the republic between the Visconti and the Sforza', '强制分界（Ph2 a）：维斯孔蒂与斯福尔扎之间之共和国')),
    P(1450, 1476, 'Francesco and Galeazzo Maria Sforza', '弗朗切斯科与加莱亚佐·马里亚·斯福尔扎',
      'From Francesco Sforza\'s entry and acclamation (1450; Ph2 a, b): the Peace of Lodi (1454) and the Italian League, Genoa (1464), Galeazzo Maria, until his murder (26 December 1476).',
      '自弗朗切斯科·斯福尔扎入城与被拥立（1450年；Ph2 a、b）起：洛迪和约（1454年）与意大利同盟，热那亚（1464年），加莱亚佐·马里亚，至其被杀（1476年12月26日）止。'),
    P(1476, 1499, 'Gian Galeazzo Sforza and Ludovico il Moro', '吉安·加莱亚佐·斯福尔扎与“摩尔人”卢多维科',
      'From Galeazzo Maria\'s murder (1476; Ph3): Bona of Savoy\'s regency, Ludovico il Moro\'s regency (1480) and dukedom (1494), Leonardo and Bramante at court, Charles VIII\'s invasion, until Louis XII\'s conquest (1499).',
      '自加莱亚佐·马里亚被杀（1476年；Ph3）起：萨伏依之博娜摄政，“摩尔人”卢多维科摄政（1480年）与为公爵（1494年），达·芬奇与布拉曼特在宫廷，查理八世入侵，至路易十二征服（1499年）止。')],
    source=SRC_M, reason='S265: Milan re-phased (D1 a, D4 a, D5 a)')
for pid_ in (FLO, SIE, LUC, MIL, VER, PAD):
    PH[pid_] = [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added and deleted (a source on every row)
N_SET = N_ADD = 0
DEL = []
def chk(rid, pid_, name, **f):
    """Check a legacy row: assert its name, then set the checked fields (role, title, years, precision, notes)."""
    global N_SET
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r['polity_id'] == pid_ and r['name_en'] == name, (rid, r['polity_id'], r['name_en'])
    src = f.pop('src')
    f.setdefault('start_precision', X); f.setdefault('end_precision', X); f.setdefault('is_acting', F)
    d.set_ruler(rid, source=src, **f); N_SET += 1
def add(pid_, role, title, en, zh, s, e, nen, nzh, src, cert=C, sp=X, ep=X):
    global N_ADD
    d.add_ruler(pid_, source=src, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                is_acting=F, certainty=cert, note_en=nen, note_zh=nzh); N_ADD += 1
def dele(rid, name, why, src):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r['name_en'] == name, (rid, r['name_en'])
    d.delete_ruler(rid, reason=why, source=src); DEL.append(rid)

LF = ';'.join((W, LISTS, WS_P))
# Florence: the Medici as effective rulers inside the republic (as Pisa's lords, S263); Soderini head of state
assert len(d.rulers(FLO)) == 9, len(d.rulers(FLO))
chk('R008492', FLO, "Cosimo de' Medici", role=EFF, title_id=SIG, start='1434', end='1464', certainty=C, src=LF,
    note_en='6 October 1434 – 1 August 1464; de facto lord through the councils and the Balìa (enwiki list; WorldStatesmen from 1 October 1434)', note_zh='1434年10月6日—1464年8月1日；经诸议会与巴利亚之事实上之领主（英文维基列表；WorldStatesmen作1434年10月1日起）')
chk('R008493', FLO, "Piero I de' Medici", role=EFF, title_id=SIG, start='1464', end='1469', certainty=C, src=LF,
    note_en='1 August 1464 – 2 December 1469 ("the Gouty")', note_zh='1464年8月1日—1469年12月2日（“痛风者”）')
chk('R008494', FLO, "Lorenzo de' Medici", role=EFF, title_id=SIG, start='1469', end='1492', certainty=C, src=LF,
    note_en='2 December 1469 – 8 April 1492 ("the Magnificent"); with his brother Giuliano to the Pazzi conspiracy (1478)', note_zh='1469年12月2日—1492年4月8日（“豪华者”）；与其弟朱利亚诺共治至帕齐阴谋（1478年）')
chk('R008495', FLO, "Piero II de' Medici", role=EFF, title_id=SIG, start='1492', end='1494', certainty=C, src=LF,
    note_en='9 April 1492 – 9 November 1494 ("the Unfortunate"); expelled after yielding to Charles VIII', note_zh='1492年4月9日—1494年11月9日（“不幸者”）；屈从查理八世后被逐')
chk('R008496', FLO, 'Piero Soderini', role=HOS, title_id=GFL, start='1502', end='1512', certainty=C, src=LF,
    note_en='Elected gonfaloniere of justice for life (September 1502; in office from 1 November); deposed on 31 August 1512', note_zh='当选终身正义旗手（1502年9月；11月1日就任）；1512年8月31日被废')
chk('R008497', FLO, "Lorenzo II de' Medici", role=EFF, title_id=SIG, start='1516', end='1519', certainty=C, src=LF,
    note_en='17 March 1516 – 4 May 1519; governed for his uncle Leo X; Duke of Urbino (1516)', note_zh='1516年3月17日—1519年5月4日；为其叔利奥十世治理；乌尔比诺公爵（1516年）')
chk('R008498', FLO, "Giulio de' Medici", role=EFF, title_id=SIG, start='1519', end='1523', certainty=C, src=LF,
    note_en='Cardinal; 4 May 1519 – 19 November 1523, when he became Pope Clement VII', note_zh='枢机；1519年5月4日—1523年11月19日，是日成为教宗克雷芒七世')
chk('R008499', FLO, "Ippolito de' Medici", role=EFF, title_id=SIG, start='1523', end='1527', certainty=C, src=LF,
    note_en='19 November 1523 – 16 May 1527, with Alessandro under the guardianship of Cardinal Silvio Passerini (corrected from 1524; enwiki list)', note_zh='1523年11月19日—1527年5月16日，与亚历山德罗同受帕塞里尼枢机监护（由1524年更正；英文维基列表）')
chk('R008500', FLO, "Alessandro de' Medici", role=EFF, title_id=SIG, start='1531', end='1532', certainty=C, src=LF,
    note_en='Head of the republic by Charles V\'s decree (27 October 1530, proclaimed 6 July 1531, when he arrived) to 1 May 1532, when he became Duke of the Florentine Republic (P00788) '
            '(corrected from 1530 and the ducal title)', note_zh='依查理五世之诏令为共和国首脑（1530年10月27日，1531年7月6日到任时宣布）至1532年5月1日，是日成为佛罗伦萨共和国公爵（P00788）（由1530年及公爵头衔更正）')
for en, zh, s, e, role, title, nen, nzh, cert in [
        ('Guido Novello Guidi', '圭多·诺韦洛·圭迪', 1260, 1266, EFF, POD, 'Count Guido Novello of the Guidi, Manfred\'s vicar general and podestà of Ghibelline Florence after Montaperti (September 1260 – November 1266; D2 a)',
         '圭迪家族之圭多·诺韦洛伯爵，蒙塔佩尔蒂后为曼弗雷德之总代理与吉伯林派佛罗伦萨之督政官（1260年9月—1266年11月；D2 a）', PR),
        ('Charles of Anjou', '安茹之查理', 1267, 1279, EFF, SIG, 'King of Sicily; given the lordship (signoria, with the office of podestà) of Guelph Florence for six years (1267), renewed; governed through vicars '
         'beside the councils until the peace of Cardinal Latino (1279–1280). End year uncertain: 1279 (Zorzi), 1280 (DBI via Decameron Web); the FLORE abstract\'s "1267–9" does not fit '
         'its own count of about 26 Angevin years in 1267–1343 (D2 a)',
         '西西里国王；获授归尔甫派佛罗伦萨之领主权（兼督政官之职）六年（1267年），后续延；经代理人与诸议会并治至拉蒂诺枢机之和约（1279—1280年）。终年不确定：1279年（佐尔齐），'
         '1280年（意大利人物传记辞典，据Decameron Web）；FLORE摘要之“1267—9”与其1267—1343年间约26年安茹统治之计数不合（D2 a）', PR),
        ('Robert of Naples', '那不勒斯之罗伯特', 1313, 1322, EFF, SIG, 'King of Naples, given the lordship of Florence for five years (1313), extended to 1322 (corrected from 1321: Zorzi; FLORE; Rubinstein); governed through vicars beside the priors (D2 a)',
         '那不勒斯国王，获授佛罗伦萨领主权五年（1313年），延至1322年（由1321年更正：佐尔齐；FLORE；鲁宾斯坦）；经代理人与执政团并治（D2 a）', PR),
        ('Charles of Calabria', '卡拉布里亚之查理', 1326, 1328, EFF, SIG, 'Duke of Calabria, son of Robert; elected lord for ten years after Altopascio (December 1325), in Florence from July 1326 to December 1327, died 9 November 1328 (D2 a)',
         '卡拉布里亚公爵，罗伯特之子；阿尔托帕肖后被推为领主十年（1325年12月），1326年7月至1327年12月居佛罗伦萨，1328年11月9日卒（D2 a）', C),
        ('Walter VI of Brienne', '布列讷之瓦尔特六世', 1342, 1343, EFF, SIG, 'Titular Duke of Athens; lord of Florence for life by the parliament of 8 September 1342, expelled by the rising of 26 July 1343',
         '名义上之雅典公爵；1342年9月8日议会立为终身佛罗伦萨领主，1343年7月26日起事被逐', C),
        ("Giovanni de' Medici", '乔万尼·德·美第奇', 1512, 1513, EFF, SIG, 'Cardinal; restored the Medici with the Spanish army (31 August 1512) until his election as Pope Leo X (9 March 1513)',
         '枢机；借西班牙军恢复美第奇家族（1512年8月31日），至当选教宗利奥十世（1513年3月9日）', C),
        ("Giuliano de' Medici", '朱利亚诺·德·美第奇', 1513, 1516, EFF, SIG, '9 March 1513 – 17 March 1516; governed for his brother Leo X; Duke of Nemours (1515)',
         '1513年3月9日—1516年3月17日；为其兄利奥十世治理；内穆尔公爵（1515年）', C)]:
    add(FLO, role, title, en, zh, s, e, nen, nzh, (LF + ';' + ANG) if s < 1400 else LF, cert=cert)

# Siena: the Petrucci as effective rulers inside the republic
LS = ';'.join((W, IT, WS_P))
assert len(d.rulers(SIE)) == 4, len(d.rulers(SIE))
chk('R008622', SIE, 'Pandolfo Petrucci', role=EFF, title_id=SIG, start='1487', end='1512', certainty=C, src=LS,
    note_en='22 July 1487 – 21 May 1512; returned with the Noveschi exiles and ruled through the Balìa ("primus" of Siena)', note_zh='1487年7月22日—1512年5月21日；偕九人派流亡者归来，经巴利亚统治（锡耶纳之“首席”）')
chk('R008623', SIE, 'Borghese Petrucci', role=EFF, title_id=SIG, start='1512', end='1516', certainty=C, src=LS,
    note_en='21 May 1512 – March 1516; son of Pandolfo, expelled', note_zh='1512年5月21日—1516年3月；潘多尔福之子，被逐')
chk('R008624', SIE, 'Raffaele Petrucci', role=EFF, title_id=SIG, start='1516', end='1522', certainty=C, src=LS,
    note_en='March 1516 – 11 December 1522; cardinal, cousin of Pandolfo, installed with Leo X\'s support', note_zh='1516年3月—1522年12月11日；枢机，潘多尔福之堂弟，得利奥十世支持而立')
chk('R008625', SIE, 'Fabio Petrucci', role=EFF, title_id=SIG, start='1523', end='1525', certainty=C, src=LS,
    note_en='1523–1525; son of Pandolfo, expelled with the restoration of the republic (corrected from 1522–1524; WorldStatesmen, itwiki)', note_zh='1523—1525年；潘多尔福之子，共和国恢复时被逐（由1522—1524年更正；WorldStatesmen、意大利文维基）')
add(SIE, EFF, SIG, 'Francesco Petrucci', '弗朗切斯科·彼得鲁奇', 1522, 1523, 'Successor of Raffaele (1522–1523; WorldStatesmen, itwiki)', '拉法埃莱之继任者（1522—1523年；WorldStatesmen、意大利文维基）', LS)

# Lucca: the Guinigi row lies before the 1530 start
dele('R009044', 'Paolo Guinigi', 'Paolo Guinigi\'s signoria (October 1400 – 14 August 1430) lies before the Republic of Lucca\'s start in 1530 (screening C074); recorded with the commune (X1101)', SRC_L)

# Milan: the commune's captains and lords to 1311 (effective rulers), the Visconti lords 1311–1395 (monarchs), the seven legacy duke rows checked
LM = ';'.join((W, IT, WS_A))
assert len(d.rulers(MIL)) == 7, len(d.rulers(MIL))
for rid, name, s, e, nen, nzh in [
        ('R013854', 'Gian Galeazzo Visconti', 1395, 1402, 'Duke from the investiture of 1 May 1395 (diploma of 11 May) to his death (3 September 1402); lord from 1378 (separate row)', '自1395年5月1日受封（5月11日特许状）为公爵至其卒（1402年9月3日）；1378年起为领主（另行列出）'),
        ('R013855', 'Giovanni Maria Visconti', 1402, 1412, '3 September 1402 – 16 May 1412, murdered; under the regency of his mother Caterina to 1404', '1402年9月3日—1412年5月16日，被杀；1404年前由其母卡泰丽娜摄政'),
        ('R013856', 'Filippo Maria Visconti', 1412, 1447, '16 June 1412 – 13 August 1447', '1412年6月16日—1447年8月13日'),
        ('R013857', 'Francesco I Sforza', 1450, 1466, 'Entered Milan (26 February 1450), acclaimed duke (22–25 March 1450); died 8 March 1466', '入米兰（1450年2月26日），被拥立为公爵（1450年3月22—25日）；1466年3月8日卒'),
        ('R013858', 'Galeazzo Maria Sforza', 1466, 1476, '8 March 1466 – 26 December 1476, murdered in Santo Stefano', '1466年3月8日—1476年12月26日，于圣斯特凡诺教堂被杀'),
        ('R013859', 'Gian Galeazzo Sforza', 1476, 1494, '26 December 1476 – 21 October 1494; under the regency of his mother Bona and then of his uncle Ludovico', '1476年12月26日—1494年10月21日；先后由其母博娜与其叔卢多维科摄政'),
        ('R013860', 'Ludovico Sforza', 1494, 1499, '21 October 1494 – 2 September 1499 ("il Moro"); fled before Louis XII\'s army; his brief return of 1500 lies outside the span (B20)', '1494年10月21日—1499年9月2日（“摩尔人”）；于路易十二之军前出逃；其1500年短暂复归在时段之外（B20）')]:
    chk(rid, MIL, name, role=MON, title_id=DUKE, start=str(s), end=str(e), certainty=C, note_en=nen, note_zh=nzh, src=LM)
for role, title, en, zh, s, e, nen, nzh, cert in [
        (EFF, CAPT, 'Pagano della Torre', '帕加诺·德拉托雷', 1240, 1241, 'Elder (anziano) of the Credenza and captain of the people (1240) until his death (6 January 1241; WorldStatesmen gives 1240–1247)', '信众会长老与人民长官（1240年），至其卒（1241年1月6日；WorldStatesmen作1240—1247年）', PR),
        (EFF, SIG, 'Martino della Torre', '马蒂诺·德拉托雷', 1247, 1263, 'Elder of the Credenza (26 May 1247), lord of Milan (May/8 September 1259) to his death (20 November 1263)', '信众会长老（1247年5月26日），米兰领主（1259年5月/9月8日）至其卒（1263年11月20日）', C),
        (EFF, SIG, 'Manfredo Lancia', '曼弗雷多·兰恰', 1253, 1256, 'Marquis of Busca, called to govern Milan (1253–1256) beside the Credenza', '布斯卡侯爵，受召治理米兰（1253—1256年），与信众会并立', PR),
        (EFF, SIG, 'Filippo della Torre', '菲利波·德拉托雷', 1263, 1265, '20 November 1263 – 24 September 1265; annexed Como', '1263年11月20日—1265年9月24日；并科莫', C),
        (EFF, SIG, 'Napoleone della Torre', '拿破仑·德拉托雷', 1265, 1277, '"Napo"; September/December 1265 – 21 January 1277, defeated and captured at Desio; imperial vicar from 1273', '“纳波”；1265年9月/12月—1277年1月21日，于德西奥战败被俘；1273年起为帝国代理人', C),
        (EFF, SIG, 'Ottone Visconti', '奥托内·维斯孔蒂', 1277, 1295, 'Archbishop of Milan; lord from Desio (21 January 1277) to his death (8 August 1295)', '米兰大主教；自德西奥（1277年1月21日）为领主至其卒（1295年8月8日）', C),
        (EFF, CAPT, 'William VII of Montferrat', '蒙费拉之威廉七世', 1278, 1282, 'Captain general and perpetual lord at Ottone\'s request (1278), expelled in December 1281/1282', '应奥托内之请任总长官与终身领主（1278年），1281/1282年12月被逐', PR),
        (EFF, SIG, 'Matteo I Visconti', '马泰奥一世·维斯孔蒂', 1287, 1302, 'Captain of the people (December 1287), lord after Ottone (8 August 1295) until the della Torre drove him out (June 1302)', '人民长官（1287年12月），奥托内之后为领主（1295年8月8日），至德拉托雷家族逐之（1302年6月）', C),
        (EFF, CAPT, 'Guido della Torre', '圭多·德拉托雷', 1307, 1311, 'Captain of the people (17 December 1307), perpetual captain (1308), fled after his rising against Henry VII (February 1311)', '人民长官（1307年12月17日），终身长官（1308年），反亨利七世起事后出逃（1311年2月）', C),
        (MON, SIG, 'Matteo I Visconti', '马泰奥一世·维斯孔蒂', 1311, 1322, 'Imperial vicar (13 July 1311), lord general (1313/1317) until his abdication and death (24 June 1322)', '帝国代理人（1311年7月13日），总领主（1313/1317年）至其退位与卒（1322年6月24日）', C),
        (MON, SIG, 'Galeazzo I Visconti', '加莱亚佐一世·维斯孔蒂', 1322, 1327, '10 July 1322 – 5 July 1327 (expelled for a month in November–December 1322), deposed and imprisoned by Louis IV (D5 a)', '1322年7月10日—1327年7月5日（1322年11—12月曾被逐一月），为路易四世所废并囚（D5 a）', C),
        (MON, SIG, 'Azzone Visconti', '阿佐内·维斯孔蒂', 1329, 1339, 'Bought the imperial vicariate and entered Milan (15 January 1329); died 16 August 1339', '购得帝国代理权并入米兰（1329年1月15日）；1339年8月16日卒', C),
        (MON, SIG, 'Luchino Visconti', '卢基诺·维斯孔蒂', 1339, 1349, 'With his brother Giovanni from 1339 to his death (24 January 1349)', '1339年起与其兄乔万尼共治至其卒（1349年1月24日）', C),
        (MON, SIG, 'Giovanni Visconti', '乔万尼·维斯孔蒂', 1339, 1354, 'Archbishop of Milan; co-lord with Luchino from 1339, sole lord 1349 – 5 October 1354; took Bologna and Genoa', '米兰大主教；1339年起与卢基诺共治，1349年至1354年10月5日独治；取博洛尼亚与热那亚', C),
        (MON, SIG, 'Matteo II Visconti', '马泰奥二世·维斯孔蒂', 1354, 1355, 'Co-lord with his brothers from 5 October 1354 to his death (26/29 September 1355)', '1354年10月5日起与其兄弟共治至其卒（1355年9月26/29日）', C),
        (MON, SIG, 'Galeazzo II Visconti', '加莱亚佐二世·维斯孔蒂', 1354, 1378, 'Co-lord from 5 October 1354, holding the western cities from Pavia, to his death (4 August 1378)', '1354年10月5日起共治，据帕维亚以西诸城，至其卒（1378年8月4日）', C),
        (MON, SIG, 'Bernabò Visconti', '贝尔纳博·维斯孔蒂', 1354, 1385, 'Co-lord from 5 October 1354, holding the eastern cities, deposed by his nephew Gian Galeazzo (6 May 1385)', '1354年10月5日起共治，据东部诸城，为其侄吉安·加莱亚佐所废（1385年5月6日）', C),
        (MON, SIG, 'Gian Galeazzo Visconti', '吉安·加莱亚佐·维斯孔蒂', 1378, 1395, 'Lord at Pavia after his father (4 August 1378), of all the Visconti lands after the coup of 6 May 1385, duke from 1395 (separate row)', '父卒后为帕维亚领主（1378年8月4日），1385年5月6日政变后领维斯孔蒂全境，1395年起为公爵（另行列出）', C),
        (REG, 'title.regent', 'Bona of Savoy', '萨伏依之博娜', 1476, 1480, 'Regent for her son Gian Galeazzo Sforza (26 December 1476 – 2 November 1480)', '为其子吉安·加莱亚佐·斯福尔扎摄政（1476年12月26日—1480年11月2日）', C),
        (REG, 'title.regent', 'Ludovico Sforza', '卢多维科·斯福尔扎', 1480, 1494, 'Duke of Bari, regent for his nephew (3 November 1480 – 21 October 1494); duke from 1494 (separate row)', '巴里公爵，为其侄摄政（1480年11月3日—1494年10月21日）；1494年起为公爵（另行列出）', C)]:
    add(MIL, role, title, en, zh, s, e, nen, nzh, LM, cert=cert)

# Verona (della Scala lords) and Padua (the Carraresi)
for en, zh, s, e, nen, nzh, cert in [
        ('Alboino della Scala', '阿尔博伊诺·德拉斯卡拉', 1311, 1311, 'Lord from 7 March 1304, joint lord with Cangrande from 1308, imperial vicar (1311); died 28/29 November 1311 (the row starts with the span)', '1304年3月7日起为领主，1308年起与坎格兰德共治，帝国代理人（1311年）；1311年11月28/29日卒（行自时段起）', C),
        ('Cangrande I della Scala', '坎格兰德一世·德拉斯卡拉', 1311, 1329, 'Joint lord from 1308, sole lord from 29 November 1311 to his death (22 July 1329)', '1308年起共治，1311年11月29日起独治至其卒（1329年7月22日）', C),
        ('Mastino II della Scala', '马斯蒂诺二世·德拉斯卡拉', 1329, 1351, 'With his brother Alberto II from 22 July 1329 to his death (3 June 1351)', '1329年7月22日起与其弟阿尔贝托二世共治至其卒（1351年6月3日）', C),
        ('Alberto II della Scala', '阿尔贝托二世·德拉斯卡拉', 1329, 1352, 'Joint lord from 1329; captured by the Venetian league (1337); withdrew after Mastino\'s death and died in 1352', '1329年起共治；为威尼斯同盟所俘（1337年）；马斯蒂诺卒后退隐，1352年卒', PR),
        ('Cangrande II della Scala', '坎格兰德二世·德拉斯卡拉', 1351, 1359, '3 June 1351 – 14 December 1359, killed by his brother Cansignorio', '1351年6月3日—1359年12月14日，为其弟坎西尼奥里奥所杀', C),
        ('Cansignorio della Scala', '坎西尼奥里奥·德拉斯卡拉', 1359, 1375, '14 December 1359 – 18 October 1375', '1359年12月14日—1375年10月18日', C),
        ('Paolo Alboino della Scala', '保罗·阿尔博伊诺·德拉斯卡拉', 1359, 1365, 'Joint lord with Cansignorio from 1359; imprisoned by him (1365) and killed in 1375', '1359年起与坎西尼奥里奥共治；1365年为其所囚，1375年被杀', PR),
        ('Bartolomeo II della Scala', '巴尔托洛梅奥二世·德拉斯卡拉', 1375, 1381, 'Natural son of Cansignorio; joint lord from 18 October 1375 until murdered (12 July 1381)', '坎西尼奥里奥之私生子；1375年10月18日起共治，至被杀（1381年7月12日）', C),
        ('Antonio della Scala', '安东尼奥·德拉斯卡拉', 1375, 1387, 'Joint lord from 1375, sole lord from 1381; fled to Venice at the Visconti conquest (19 October 1387)', '1375年起共治，1381年起独治；维斯孔蒂征服时逃往威尼斯（1387年10月19日）', C)]:
    add(VER, MON, SIG, en, zh, s, e, nen, nzh, SRC_V, cert=cert)
for en, zh, s, e, nen, nzh, cert in [
        ('Jacopo I da Carrara', '雅各布一世·达卡拉拉', 1318, 1324, 'Elected captain and lord by the commune (25 July 1318); de jure abdicated to Frederick of Austria\'s vicars (November 1319) but kept control until his death (22/23 November 1324)', '公社推为长官与领主（1318年7月25日）；1319年11月名义上让位于奥地利之腓特烈之代理人，然保有实权至其卒（1324年11月22/23日）', C),
        ('Marsilio da Carrara', '马尔西利奥·达卡拉拉', 1324, 1328, 'Nephew of Jacopo I; lord under the Habsburg vicars until he gave Padua to Cangrande (September 1328)', '雅各布一世之侄；于哈布斯堡代理人之下为领主，至以帕多瓦归坎格兰德（1328年9月）', C),
        ('Marsilio da Carrara', '马尔西利奥·达卡拉拉', 1337, 1338, 'Lord again after expelling the Scaligeri (3 August 1337) until his death (21 March 1338)', '逐斯卡拉家族（1337年8月3日）后复为领主，至其卒（1338年3月21日）', C),
        ('Ubertino da Carrara', '乌贝尔蒂诺·达卡拉拉', 1338, 1345, '21 March 1338 – 27 March 1345', '1338年3月21日—1345年3月27日', C),
        ('Marsilietto Papafava da Carrara', '马尔西列托·帕帕法瓦·达卡拉拉', 1345, 1345, '27 March – 6 May 1345, murdered by Jacopo II', '1345年3月27日—5月6日，为雅各布二世所杀', C),
        ('Jacopo II da Carrara', '雅各布二世·达卡拉拉', 1345, 1350, '6 May 1345 – 19 December 1350, murdered by Guglielmo da Carrara', '1345年5月6日—1350年12月19日，为圭列尔莫·达卡拉拉所杀', C),
        ('Jacopino da Carrara', '雅科皮诺·达卡拉拉', 1350, 1355, 'Brother of Jacopo II, joint lord with his nephew Francesco I (19 December 1350 – 1355), then imprisoned', '雅各布二世之弟，与其侄弗朗切斯科一世共治（1350年12月19日—1355年），后被囚', C),
        ('Francesco I da Carrara', '弗朗切斯科一世·达卡拉拉', 1350, 1388, '"il Vecchio"; 19 December 1350 – 29 June 1388, abdicated under Visconti pressure', '“老者”；1350年12月19日—1388年6月29日，迫于维斯孔蒂而退位', C),
        ('Francesco II da Carrara', '弗朗切斯科二世·达卡拉拉', 1388, 1388, '"il Novello"; 29 June 1388 until he surrendered Padua to the Visconti (November 1388; enwiki: 11 February 1389)', '“新者”；1388年6月29日起，至以帕多瓦降于维斯孔蒂家族（1388年11月；英文维基：1389年2月11日）', C),
        ('Francesco II da Carrara', '弗朗切斯科二世·达卡拉拉', 1390, 1405, 'Lord again from the reconquest (8 September 1390) until the Venetian conquest (22 November 1405); executed in Venice (January 1406)', '自复取（1390年9月8日）复为领主，至威尼斯征服（1405年11月22日）；于威尼斯被处死（1406年1月）', C)]:
    add(PAD, MON, SIG, en, zh, s, e, nen, nzh, SRC_P, cert=cert)

# ------------------------------------------------------------------ 4. attributes (§7): the legacy undated rows replaced by dated rows per span
for p_ in (FLO, SIE, LUC, MIL):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == p_]:
        d.delete_attribute(p_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
def spans_of(pid_):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid_), key=lambda q: int(q['start']))]
def common(pid_, src, vern, vern_en, vern_zh, ruling_en, ruling_zh, latin_to=9999):
    for jj, (a_, b_) in enumerate(spans_of(pid_)):
        pr = T if jj == 0 else F
        if a_ < latin_to:
            A(pid_, 'language', 'lang.latin', 'official', a_, min(b_, latin_to) if b_ > latin_to else b_, 'Latin, the language of the statutes, councils and treaties', '拉丁语，法规、议会与条约之语言', primary=pr, src=src)
        A(pid_, 'language', vern, 'majority', a_, b_, vern_en, vern_zh, cert=PR, primary=F, src=src)
        A(pid_, 'religion', 'rel.catholicism', 'official', a_, b_, 'Latin Christianity', '拉丁基督教', primary=pr, src=src)
        A(pid_, 'ethnic_group', 'eth.italian', 'ruling', a_, b_, ruling_en, ruling_zh, primary=pr, src=src)
common(FLO, SRC_F, 'lang.italian', 'Tuscan (Florentine) vernacular, the basis of literary Italian (Dante, Petrarch, Boccaccio)', '托斯卡纳（佛罗伦萨）方言，意大利文学语言之基础（但丁、彼特拉克、薄伽丘）',
       'The Florentine merchant and guild families (the Medici, Albizzi, Strozzi)', '佛罗伦萨商人与行会家族（美第奇、阿尔比齐、斯特罗齐）')
A(FLO, 'capital', 'place.florence', 'seat', 1125, 1532, 'Florence', '佛罗伦萨', src=SRC_F)
A(FLO, 'government_type', 'gov.rep.oligarchic', '', 1125, 1532, 'Consuls, podestà and captains, then the priors of the guilds and the gonfaloniere of justice; the Medici ruling through the councils (1434–1494, 1512–1527)',
  '执政官、督政官与长官，继以行会执政团与正义旗手；美第奇家族经诸议会统治（1434—1494、1512—1527年）', src=SRC_F)
common(SIE, SRC_S, 'lang.italian', 'Tuscan (Sienese) vernacular', '托斯卡纳（锡耶纳）方言', 'The Sienese banking and merchant families (the Bonsignori, Salimbeni, Tolomei, Petrucci)', '锡耶纳银行与商人家族（邦西尼奥里、萨林贝尼、托洛梅伊、彼得鲁奇）')
A(SIE, 'capital', 'place.siena', 'seat', 1224, 1399, 'Siena', '锡耶纳', src=SRC_S)
A(SIE, 'capital', 'place.siena', 'seat', 1404, 1555, 'Siena', '锡耶纳', primary=F, src=SRC_S)
A(SIE, 'capital', 'place.montalcino', 'seat', 1555, 1559, 'Montalcino, seat of the republic retired after the surrender of Siena', '蒙塔尔奇诺，锡耶纳投降后共和国退守之所在', primary=F, src=SRC_S)
A(SIE, 'government_type', 'gov.rep.oligarchic', '', 1224, 1399, 'Podestà and the successive governments of the Twenty-Four, the Thirty-Six, the Nine, the Twelve, the Reformers and the Priors', '督政官及相继之二十四人、三十六人、九人、十二人、改革派与执政官政府', src=SRC_S)
A(SIE, 'government_type', 'gov.rep.oligarchic', '', 1404, 1559, 'The Priors and the Concistoro; the Petrucci ruling through the Balìa (1487–1525)', '执政官与执政团；彼得鲁奇家族经巴利亚统治（1487—1525年）', primary=F, src=SRC_S)
A(LUC, 'language', 'lang.italian', 'official', 1530, 1799, 'Italian, the language of the republic\'s acts beside Latin', '意大利语，与拉丁语并用于共和国文书', src=SRC_L)
A(LUC, 'religion', 'rel.catholicism', 'official', 1530, 1799, 'Latin Christianity; the Volto Santo', '拉丁基督教；圣容像', src=SRC_L)
A(LUC, 'ethnic_group', 'eth.italian', 'ruling', 1530, 1799, 'The Lucchese silk merchant patriciate (the Burlamacchi, Buonvisi, Arnolfini, Mansi)', '卢卡丝绸商贵族（布尔拉马基、博恩维西、阿尔诺尔菲尼、曼西）', src=SRC_L)
A(LUC, 'capital', 'place.lucca', 'seat', 1530, 1799, 'Lucca', '卢卡', src=SRC_L)
A(LUC, 'government_type', 'gov.rep.oligarchic', '', 1530, 1799, 'The Anziani under a bimonthly gonfaloniere and the General Council; from 1628 a closed patriciate', '两月一任之旗手主持之长老会与大议会；1628年起为封闭之贵族', src=SRC_L)
common(MIL, SRC_M, 'lang.lombard', 'Lombard (Milanese), the spoken language of the city and its contado', '伦巴第语（米兰话），城市与周边之口语',
       'The Milanese nobility and citizens; the Visconti and Sforza houses', '米兰贵族与市民；维斯孔蒂与斯福尔扎家族')
for jj, (a_, b_) in enumerate(spans_of(MIL)):
    A(MIL, 'capital', 'place.milan', 'seat', a_, b_, 'Milan', '米兰', primary=T if jj == 0 else F, src=SRC_M)
for jj, (a_, b_, v, nen, nzh) in enumerate([
        (1111, 1162, 'gov.rep.oligarchic', 'Consuls drawn from the captains, valvassors and citizens', '出自首领、陪臣与市民之执政官'),
        (1167, 1311, 'gov.rep.oligarchic', 'Consuls, then podestà; the Credenza di Sant\'Ambrogio; the della Torre and Visconti ruling through the commune\'s offices', '执政官，继以督政官；圣安布罗修斯信众会；德拉托雷与维斯孔蒂家族经公社职位统治'),
        (1311, 1327, 'gov.mon', 'The Visconti signoria: imperial vicars and lords general (Ph2 a)', '维斯孔蒂家族领主统治：帝国代理人与总领主（Ph2 a）'),
        (1329, 1447, 'gov.mon', 'The Visconti lords, dukes from 1395', '维斯孔蒂家族领主，1395年起为公爵'),
        (1447, 1450, 'gov.rep.oligarchic', 'The Golden Ambrosian Republic: captains and defenders of liberty and the council of nine hundred', '黄金安布罗西亚共和国：自由之长官与捍卫者及九百人议会'),
        (1450, 1499, 'gov.mon', 'The Sforza dukes', '斯福尔扎家族诸公爵')]):
    A(MIL, 'government_type', v, '', a_, b_, nen, nzh, primary=T if jj == 0 else F, src=SRC_M)
common(VER, SRC_V, 'lang.venetian', 'Venetian (Veronese), the spoken language', '威尼斯语（维罗纳话），口语', 'The della Scala house and the Veronese nobility', '斯卡拉家族与维罗纳贵族')
A(VER, 'capital', 'place.verona', 'seat', 1311, 1387, 'Verona', '维罗纳', src=SRC_V)
A(VER, 'government_type', 'gov.mon', '', 1311, 1387, 'A hereditary signoria of the della Scala as imperial vicars', '斯卡拉家族以帝国代理人身份之世袭领主统治', src=SRC_V)
common(PAD, SRC_P, 'lang.venetian', 'Venetian (Paduan), the spoken language', '威尼斯语（帕多瓦话），口语', 'The Paduan nobility and the Carrara house', '帕多瓦贵族与卡拉拉家族')
for jj, (a_, b_) in enumerate(spans_of(PAD)):
    A(PAD, 'capital', 'place.padua', 'seat', a_, b_, 'Padua', '帕多瓦', primary=T if jj == 0 else F, src=SRC_P)
for jj, (a_, b_, v, nen, nzh) in enumerate([
        (1266, 1318, 'gov.rep.oligarchic', 'The commune of the podestà, the anziani and the Great Council', '督政官、长老与大议会之公社'),
        (1318, 1328, 'gov.mon', 'The Carrarese signoria under the Habsburg imperial vicars (Ph2 a)', '哈布斯堡帝国代理人下之卡拉拉家族领主统治（Ph2 a）'),
        (1337, 1388, 'gov.mon', 'The Carrarese signoria', '卡拉拉家族领主统治'),
        (1390, 1405, 'gov.mon', 'The Carrarese signoria', '卡拉拉家族领主统治')]):
    A(PAD, 'government_type', v, '', a_, b_, nen, nzh, primary=T if jj == 0 else F, src=SRC_P)
d.set_polity(MIL, source=SRC_M, present_day_codes='ITA;CHE')

# ------------------------------------------------------------------ 5. names, relations
d.add_name(FLO, 'official', 'Respublica Florentina', '佛罗伦萨共和国', start=1125, end=1532, source=SRC_F, note_en='The commune\'s Latin name; the Florentine Republic', note_zh='公社之拉丁文名称；佛罗伦萨共和国')
d.add_name(SIE, 'official', 'Respublica Senensis', '锡耶纳共和国', source=SRC_S, note_en='The commune\'s Latin name; years left empty because the name runs across the gap (V10)', note_zh='公社之拉丁文名称；因跨越中断，年份留空（V10）')
d.add_name(LUC, 'official', 'Respublica Lucensis', '卢卡共和国', start=1530, end=1799, source=SRC_L, note_en='The republic\'s Latin name, with Libertas on its banners', note_zh='共和国之拉丁文名称，旗上书“自由”')
d.add_name(MIL, 'alternative', 'Commune of Milan', '米兰公社', source=SRC_M, note_en='1111–1259, before the lordship of Martino della Torre; years left empty because the name runs across the gap of 1162–1167 (V10)', note_zh='1111—1259年，马蒂诺·德拉托雷领主统治以前；因跨越1162—1167年之中断，年份留空（V10）')
d.add_name(MIL, 'alternative', 'Lordship of Milan', '米兰领地', source=SRC_M, note_en='Dominium Mediolani, from Martino della Torre\'s election as lord (1259) to the duchy (1395); years left empty because the name runs across the gap of 1327–1329 (V10)', note_zh='“米兰领地”，自马蒂诺·德拉托雷被推为领主（1259年）至公国（1395年）；因跨越1327—1329年之中断，年份留空（V10）')
d.add_name(MIL, 'alternative', 'Golden Ambrosian Republic', '黄金安布罗西亚共和国', start=1447, end=1450, source=SRC_M, note_en='Aurea Repubblica Ambrosiana, the republic of 1447–1450 (D4 a: a phase of Milan)', note_zh='“黄金安布罗西亚共和国”，1447—1450年之共和国（D4 a：米兰之一阶段）')
REL = [((FLO, HRE, 'split_from'), dict(start='1125', certainty=PR, source=SRC_F, note_en='The commune of the March of Tuscany, under the nominal overlordship of the emperor (I1)', note_zh='托斯卡纳边区之公社，名义上奉皇帝宗主权（I1）')),
       ((SIE, HRE, 'split_from'), dict(start='1224', certainty=PR, source=SRC_S, note_en='The commune, recognised by Frederick I (1186), under the nominal overlordship of the emperor (I1)', note_zh='为腓特烈一世承认（1186年）之公社，名义上奉皇帝宗主权（I1）')),
       ((SIE, TUS, 'merged_into'), dict(start='1559', certainty=C, source=SRC_S, note_en='Siena granted to Cosimo de\' Medici by Philip II (1557); Montalcino handed over after Cateau-Cambrésis (1559)', note_zh='腓力二世以锡耶纳授予科西莫·德·美第奇（1557年）；卡托-康布雷齐和约后交出蒙塔尔奇诺（1559年）')),
       ((LUC, FR1, 'merged_into'), dict(start='1799', certainty=PR, source=SRC_L, note_en='Occupied by France; the democratic republic and Napoleonic Lucca followed (X1024)', note_zh='为法国所占领；其后为民主共和国与拿破仑时期之卢卡（X1024）')),
       ((MIL, HRE, 'split_from'), dict(start='1111', certainty=PR, source=SRC_M, note_en='The commune of the Kingdom of Italy, under the nominal overlordship of the emperor (I1)', note_zh='意大利王国之公社，名义上奉皇帝宗主权（I1）')),
       ((MIL, FRA, 'merged_into'), dict(start='1499', certainty=C, source=SRC_M, note_en='Conquered by Louis XII, who claimed the duchy as heir of Valentina Visconti (September 1499); the later Sforza returns are tested in B20', note_zh='为以瓦伦蒂娜·维斯孔蒂继承人自居之路易十二所征服（1499年9月）；其后斯福尔扎之复归于B20检验')),
       ((VER, HRE, 'split_from'), dict(start='1311', certainty=PR, source=SRC_V, note_en='The della Scala as imperial vicars of Henry VII (1311)', note_zh='斯卡拉家族为亨利七世之帝国代理人（1311年）')),
       ((VER, MIL, 'merged_into'), dict(start='1387', certainty=C, source=SRC_V, note_en='Conquered by Gian Galeazzo Visconti (October 1387); Venice took Verona in 1405', note_zh='为吉安·加莱亚佐·维斯孔蒂所征服（1387年10月）；1405年威尼斯取维罗纳')),
       ((PAD, HRE, 'split_from'), dict(start='1266', certainty=PR, source=SRC_P, note_en='The commune, free since the fall of Ezzelino da Romano (1256), under the nominal overlordship of the emperor (I1)', note_zh='自埃泽利诺·达罗马诺倒台（1256年）以来自由之公社，名义上奉皇帝宗主权（I1）')),
       ((PAD, VEN, 'merged_into'), dict(start='1405', certainty=C, source=SRC_P, note_en='Taken by Venice in the War of Padua (22 November 1405)', note_zh='帕多瓦战争中为威尼斯所取（1405年11月22日）'))]
for args, kw in REL:
    d.add_relation(*args, **kw)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs_, p, py, pen, pzh):
    return M(a, ay, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, pen, pzh, **G)
RF, DM = 'Republic of Florence', 'Duchy of Milan'
MEAS = {
  FLO: [M(2.5, 1150, 'the dioceses of Florence and Fiesole; estimate (Cliopatria draws Florence from 1260)', '佛罗伦萨与菲耶索莱两教区；估计（Cliopatria自1260年起绘佛罗伦萨）', 0.08, 1150, 'the city and contado', '城市与周边'),
        M(4, 1220, 'the contado from the Mugello to the Valdelsa; estimate', '自穆杰洛至瓦尔德尔萨之周边；估计', 0.15, 1220, 'the city and contado', '城市与周边'),
        MG(10.11, 1265, RF, '1260–1271', 0.3, 1265, 'the city and its district', '城市与其辖区'),
        MG(10.11, 1320, RF, '1279–1401', 0.4, 1320, 'Florence at about 100,000 before the Black Death', '黑死病前约十万人之佛罗伦萨'),
        MG(10.11, 1360, RF, '1279–1401', 0.25, 1360, 'after the Black Death', '黑死病以后'),
        MG(14.17, 1420, RF, '1407–1486', 0.26, 1420, 'with Arezzo and Pisa', '连同阿雷佐与比萨'),
        MG(14.17, 1470, RF, '1407–1486', 0.3, 1470, 'the Florentine dominion', '佛罗伦萨领地'),
        MG(12.06, 1500, RF, '1487–1506', 0.32, 1500, 'without Pisa (1494–1509)', '无比萨（1494—1509年）'),
        MG(12.04, 1520, RF, '1507–1546', 0.35, 1520, 'with Pisa recovered', '收复比萨后'),
        MG(12.04, 1530, RF, '1507–1546', 0.33, 1530, 'during the siege', '围城期间')],
  SIE: [M(4, 1250, 'the contado with Grosseto; estimate (Cliopatria draws no Sienese layer)', '连同格罗塞托之周边；估计（Cliopatria无锡耶纳图层）', 0.1, 1250, 'the city and contado', '城市与周边'),
        M(5, 1280, 'with the lands won at Montaperti; estimate', '连同蒙塔佩尔蒂所得之地；估计', 0.12, 1280, 'the city and contado', '城市与周边'),
        M(7, 1330, 'southern Tuscany to the Maremma; estimate', '至马雷玛之托斯卡纳南部；估计', 0.2, 1330, 'Siena at about 50,000 before the Black Death', '黑死病前约五万人之锡耶纳'),
        M(7, 1380, 'southern Tuscany; estimate', '托斯卡纳南部；估计', 0.12, 1380, 'after the plagues', '诸次瘟疫以后'),
        M(7.5, 1450, 'southern Tuscany with Montepulciano lost; estimate', '失蒙特普尔恰诺之托斯卡纳南部；估计', 0.13, 1450, 'the state', '全境'),
        M(7.5, 1500, 'the provinces of Siena and Grosseto; estimate', '锡耶纳与格罗塞托两省；估计', 0.15, 1500, 'the state', '全境'),
        M(7.5, 1540, 'the provinces of Siena and Grosseto; estimate', '锡耶纳与格罗塞托两省；估计', 0.16, 1540, 'the state', '全境'),
        M(2, 1557, 'Montalcino and the southern hill towns still held; estimate', '仍据有之蒙塔尔奇诺与南部山城；估计', 0.04, 1557, 'the towns still held', '仍据有之城镇')],
  LUC: [M(1.6, 1540, 'the city, the Six Miles, the Garfagnana vicariates and Viareggio; estimate (Cliopatria draws no layer)', '城市、六里区、加尔法尼亚纳诸辖区与维亚雷焦；估计（Cliopatria无图层）', 0.11, 1540, 'the state', '全境'),
        M(1.6, 1600, 'estimate', '估计', 0.12, 1600, 'the state', '全境'),
        M(1.6, 1744, 'estimate', '估计', 0.115, 1744, '114,693 at the census of 1744 (itwiki)', '1744年户口114,693人（意大利文维基）', pm='census', pc='probable', psrc=IT)],
  MIL: [M(4, 1140, 'the contado with Lodi\'s villages and Como; estimate (Cliopatria draws Milan from 1402)', '连同洛迪之村落与科莫之周边；估计（Cliopatria自1402年起绘米兰）', 0.1, 1140, 'the city and contado', '城市与周边'),
        M(3, 1200, 'the contado, Seprio and Martesana; estimate', '周边、塞普里奥与马尔泰萨纳；估计', 0.12, 1200, 'the city and contado', '城市与周边'),
        M(5, 1265, 'with Como and Lodi under the della Torre; estimate', '连同德拉托雷家族治下之科莫与洛迪；估计', 0.15, 1265, 'Milan at over 100,000', '逾十万人之米兰'),
        M(4, 1290, 'the contado and its allies; estimate', '周边及其盟城；估计', 0.15, 1290, 'Milan at over 100,000', '逾十万人之米兰'),
        M(15, 1320, 'Milan, Piacenza, Pavia, Tortona, Alessandria, Cremona, Bergamo; estimate', '米兰、皮亚琴察、帕维亚、托尔托纳、亚历山德里亚、克雷莫纳、贝加莫；估计', 0.6, 1320, 'the Visconti cities', '维斯孔蒂诸城'),
        M(30, 1350, 'most of Lombardy with Bologna; estimate', '伦巴第大部连同博洛尼亚；估计', 1.0, 1350, 'the Visconti dominions', '维斯孔蒂领地'),
        M(32, 1370, 'Lombardy and Piedmontese towns, divided between Bernabò and Galeazzo II; estimate', '伦巴第与皮埃蒙特诸城，分属贝尔纳博与加莱亚佐二世；估计', 0.9, 1370, 'the Visconti dominions after the plagues', '诸次瘟疫后之维斯孔蒂领地'),
        M(50, 1400, 'Lombardy, the Veneto mainland to Belluno, Pisa, Siena and Perugia at Gian Galeazzo\'s death; estimate', '吉安·加莱亚佐卒时之伦巴第、至贝卢诺之威尼托大陆、比萨、锡耶纳与佩鲁贾；估计', 1.3, 1400, 'the Visconti state', '维斯孔蒂国家'),
        MG(37.44, 1404, DM, '1402–1406', 1.0, 1404, 'the duchy breaking up', '瓦解中之公国'),
        MG(42.92, 1425, DM, '1422–1428', 1.1, 1425, 'with Genoa', '连同热那亚'),
        MG(29.91, 1448, DM, '1440–1449', 1.0, 1448, 'the lands the republic held', '共和国所据之地'),
        MG(35.36, 1465, DM, '1463–1481', 1.1, 1465, 'with Genoa (1464)', '连同热那亚（1464年）'),
        MG(35.36, 1494, DM, '1492–1496', 1.2, 1494, 'the duchy under Ludovico', '卢多维科治下之公国')],
  VER: [M(12, 1320, 'Verona, Vicenza, Feltre and Belluno; estimate (Cliopatria draws no Scaliger layer)', '维罗纳、维琴察、费尔特雷与贝卢诺；估计（Cliopatria无斯卡拉家族图层）', 0.35, 1320, 'the lordship', '领地'),
        M(25, 1335, 'with Padua, Treviso, Brescia, Parma and Lucca; estimate', '连同帕多瓦、特雷维索、布雷西亚、帕尔马与卢卡；估计', 0.6, 1335, 'the lordship at its widest', '极盛时之领地'),
        M(6, 1360, 'Verona and Vicenza; estimate', '维罗纳与维琴察；估计', 0.2, 1360, 'after the Black Death', '黑死病以后')],
  PAD: [M(5, 1290, 'Padua, Vicenza, Bassano and Rovigo; estimate (Cliopatria draws no layer)', '帕多瓦、维琴察、巴萨诺与罗维戈；估计（Cliopatria无图层）', 0.15, 1290, 'the city and its dominion', '城市及其领地'),
        M(2.5, 1320, 'Padua and its contado; estimate', '帕多瓦及其周边；估计', 0.1, 1320, 'the city and contado', '城市与周边'),
        M(2.5, 1345, 'Padua and its contado; estimate', '帕多瓦及其周边；估计', 0.08, 1345, 'the city and contado', '城市与周边'),
        M(4, 1385, 'with Treviso, Feltre and Belluno; estimate', '连同特雷维索、费尔特雷与贝卢诺；估计', 0.1, 1385, 'after the plagues', '诸次瘟疫以后'),
        M(3, 1395, 'Padua with Bassano; estimate', '帕多瓦连同巴萨诺；估计', 0.08, 1395, 'the city and contado', '城市与周边')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = (FLO, SIE, LUC, MIL, VER, PAD)
OURS = set()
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
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    # Florence
    ('Destruction of Fiesole', '摧毁菲耶索莱', 'evt.invasion', 1125, 1125, [(FLO, 'party', ST_)],
     'The Florentines took and destroyed Fiesole, whose leading families had to live in Florence; its diocese became part of the Florentine contado (Catholic Encyclopedia).', '佛罗伦萨人攻取并摧毁菲耶索莱，其世家被迫居于佛罗伦萨；其教区并入佛罗伦萨周边（天主教百科）。', {'source': SRC_F}),
    ('Recovery of the Florentine contado (1197)', '佛罗伦萨收复周边（1197年）', 'evt.restoration', 1197, 1197, [(FLO, 'party', PH_)],
     'On Henry VI\'s death the Florentines ended the imperial administration of their contado (1185–1197) and joined the Tuscan league of San Genesio.', '亨利六世卒，佛罗伦萨人结束帝国对其周边之管辖（1185—1197年），加入圣杰内西奥之托斯卡纳同盟。', {'source': SRC_F}),
    ('Primo Popolo of Florence', '佛罗伦萨第一平民政府', 'evt.revolution', 1250, 1250, [(FLO, 'party', PH_)],
     'A rising of the popolo expelled the Ghibelline regime of Frederick of Antioch and set up a captain of the people and twelve anziani (October 1250).', '平民起事逐安条克之腓特烈之吉伯林政权，设人民长官与十二长老（1250年10月）。', {'source': SRC_F}),
    ('Battle of Montaperti', '蒙塔佩尔蒂之战', 'evt.battle', 1260, 1260, [(SIE, 'party', ''), (FLO, 'party', '')],
     'Ghibelline Siena, with Manfred\'s German knights and the Florentine exiles, routed the Guelph army of Florence and its allies (4 September 1260); a Ghibelline regime under Manfred\'s vicar followed in Florence.', '吉伯林派锡耶纳偕曼弗雷德之德意志骑士与佛罗伦萨流亡者，大败佛罗伦萨及其盟军之归尔甫派军（1260年9月4日）；佛罗伦萨随即为曼弗雷德代理人下之吉伯林政权。', {'source': SRC_S, 'wikidata': 'Q587095'}),
    ('Ordinances of Justice', '正义法规', 'evt.constitution', 1293, 1293, [(FLO, 'party', PH_)],
     'Giano della Bella\'s Ordinances excluded the magnates from the priorate and created the gonfaloniere of justice (January 1293), the republic\'s constitution thereafter.', '贾诺·德拉贝拉之法规将豪门排除于执政团之外，设正义旗手（1293年1月），此后为共和国之宪制。', {'source': SRC_F, 'wikidata': 'Q3885115'}),
    ('Battle of Altopascio', '阿尔托帕肖之战', 'evt.battle', 1325, 1325, [(FLO, 'party', '')],
     'Castruccio Castracani, lord of Lucca, defeated the Florentine army (23 September 1325); Florence then gave the lordship to Charles of Calabria (D2 a).', '卢卡领主卡斯特鲁乔·卡斯特拉卡尼击败佛罗伦萨军（1325年9月23日）；佛罗伦萨随即以领主权授予卡拉布里亚之查理（D2 a）。', {'source': SRC_F, 'wikidata': 'Q13479753'}),
    ('Expulsion of the Duke of Athens', '逐雅典公爵', 'evt.revolt', 1343, 1343, [(FLO, 'party', PH_)],
     'The rising of 26 July 1343 drove out Walter of Brienne, lord for life since September 1342; a government of the guilds followed.', '1343年7月26日起事逐布列讷之瓦尔特（1342年9月起为终身领主）；继以行会政府。', {'source': SRC_F}),
    ('Ciompi revolt', '梳毛工起义', 'evt.revolt', 1378, 1378, [(FLO, 'party', '')],
     'The wool workers rose and won guilds of their own and a share of the priorate (July 1378); the great guilds restored their regime in 1382.', '毛纺工人起事，得建自己之行会并分享执政团（1378年7月）；1382年大行会复其政权。', {'source': SRC_F, 'wikidata': 'Q1092673'}),
    ('Restoration of the great guilds (1382)', '大行会复辟（1382年）', 'evt.coup', 1382, 1382, [(FLO, 'party', PH_)],
     'The minor guilds\' government fell and the oligarchy of the great guilds, led by the Albizzi, took power (January 1382).', '小行会政府倒台，阿尔比齐家族领导之大行会寡头掌权（1382年1月）。', {'source': SRC_F}),
    ('Return of Cosimo de\' Medici', '科西莫·德·美第奇归来', 'evt.coup', 1434, 1434, [(FLO, 'party', PH_)],
     'A favourable Signoria recalled Cosimo from exile and banished the Albizzi (October 1434); the Medici ruled through the councils until 1494.', '亲美第奇之执政团召科西莫自流放归来，放逐阿尔比齐家族（1434年10月）；美第奇家族经诸议会统治至1494年。', {'source': SRC_F}),
    ('Peace of Lodi', '洛迪和约', 'evt.treaty', 1454, 1454, [(MIL, 'party', ''), (VEN, 'party', ''), (FLO, 'party', '')],
     'Venice and Francesco Sforza\'s Milan made peace (9 April 1454), joined by Florence; the Italian League that followed kept a balance among the Italian states for forty years.', '威尼斯与弗朗切斯科·斯福尔扎之米兰媾和（1454年4月9日），佛罗伦萨加入；其后之意大利同盟维持诸国均势四十年。', {'source': SRC_M, 'wikidata': 'Q1456635'}),
    ('Pazzi conspiracy', '帕齐阴谋', 'evt.assassination', 1478, 1478, [(FLO, 'party', '')],
     'The Pazzi, backed by Sixtus IV, murdered Giuliano de\' Medici and wounded Lorenzo in the cathedral (26 April 1478); a war with the pope and Naples followed.', '帕齐家族得西克斯图斯四世支持，于主教座堂杀朱利亚诺·德·美第奇、伤洛伦佐（1478年4月26日）；继以对教宗与那不勒斯之战。', {'source': SRC_F, 'wikidata': 'Q772874'}),
    ('Expulsion of the Medici (1494)', '逐美第奇家族（1494年）', 'evt.revolution', 1494, 1494, [(FLO, 'party', PH_)],
     'After Piero II yielded fortresses to Charles VIII the Florentines expelled him (9 November 1494) and set up the Great Council.', '彼得罗二世向查理八世交出要塞后，佛罗伦萨人逐之（1494年11月9日），设大议会。', {'source': SRC_F}),
    ('Medici restoration of 1512', '1512年美第奇复归', 'evt.restoration', 1512, 1512, [(FLO, 'party', PH_)],
     'After the Spanish army of the Holy League sacked Prato, Soderini fled and Cardinal Giovanni de\' Medici entered Florence (31 August – September 1512).', '神圣同盟之西班牙军洗劫普拉托后，索德里尼出逃，乔万尼·德·美第奇枢机入佛罗伦萨（1512年8月31日—9月）。', {'source': SRC_F}),
    ('Expulsion of the Medici (1527)', '逐美第奇家族（1527年）', 'evt.revolution', 1527, 1527, [(FLO, 'party', PH_)],
     'At the news of the Sack of Rome the Florentines drove out Cardinal Passerini and the young Medici (16 May 1527) and restored the Great Council.', '闻罗马之劫，佛罗伦萨人逐帕塞里尼枢机与美第奇少主（1527年5月16日），恢复大议会。', {'source': SRC_F}),
    ('Siege of Florence (1529–1530)', '佛罗伦萨之围（1529—1530年）', 'evt.siege', 1529, 1530, [(FLO, 'party', '')],
     'The imperial army besieged Florence for eleven months under the Treaty of Barcelona between Charles V and Clement VII; the city capitulated on 12 August 1530.', '依查理五世与克雷芒七世之巴塞罗那条约，帝国军围佛罗伦萨十一个月；1530年8月12日城降。', {'source': SRC_F, 'wikidata': 'Q981042'}),
    ('Creation of the Duchy of Florence', '佛罗伦萨公国之建立', 'evt.constitution', 1532, 1532, [(FLO, 'affected', EN_), (TUS, 'party', '')],
     'The Balìa\'s constitution (27 April 1532) abolished the Signoria and the gonfaloniere and made Alessandro de\' Medici hereditary Duke of the Florentine Republic (1 May 1532).', '巴利亚之宪法（1532年4月27日）废除执政团与旗手，立亚历山德罗·德·美第奇为世袭佛罗伦萨共和国公爵（1532年5月1日）。', {'source': SRC_F}),
    # Siena
    ('Sienese conquest of Grosseto (1224)', '锡耶纳攻取格罗塞托（1224年）', 'evt.invasion', 1224, 1224, [(SIE, 'party', ST_)],
     'The Sienese captured Grosseto from the Aldobrandeschi and were invested with it by the imperial vicar (1224; Catholic Encyclopedia, Gardner).', '锡耶纳人自阿尔多布兰代斯基家族手中攻取格罗塞托，并由帝国代理人授予（1224年；天主教百科、加德纳）。', {'source': SRC_S}),
    ('Surrender of Siena to Charles of Anjou', '锡耶纳降于安茹之查理', 'evt.annexation', 1270, 1270, [(SIE, 'party', PH_)],
     'Besieged by the Guelphs, Siena yielded to the forces of Charles of Anjou (15 August 1270); Guelph governments followed.', '为归尔甫派所围，锡耶纳降于安茹之查理之军（1270年8月15日）；继以归尔甫派政府。', {'source': SRC_S}),
    ('Government of the Nine', '九人政府之建立', 'evt.reform', 1287, 1287, [(SIE, 'party', PH_)],
     'The Nine Governors and Defenders of the Commune, drawn from the Guelph merchant families, took office (1287) and governed until 1355.', '出自归尔甫派商家之“公社九人执政与捍卫者”就任（1287年），统治至1355年。', {'source': SRC_S}),
    ('Fall of the Nine', '九人政府倒台', 'evt.revolution', 1355, 1355, [(SIE, 'party', PH_)],
     'During Charles IV\'s passage the excluded families rose and overthrew the Nine (March 1355); the Twelve followed.', '查理四世过境时，被排除之家族起事推翻九人政府（1355年3月）；继以十二人政府。', {'source': SRC_S}),
    ('Submission of Siena to Gian Galeazzo Visconti', '锡耶纳臣服吉安·加莱亚佐·维斯孔蒂', 'evt.annexation', 1399, 1399, [(SIE, 'affected', EN_), (MIL, 'party', '')],
     'Siena gave the lordship to Gian Galeazzo Visconti (6 September 1399); Milanese governors ruled until 1404 (D3 a).', '锡耶纳以领主权授予吉安·加莱亚佐·维斯孔蒂（1399年9月6日）；米兰总督统治至1404年（D3 a）。', {'source': SRC_S}),
    ('Expulsion of the Milanese from Siena', '锡耶纳逐米兰人', 'evt.restoration', 1404, 1404, [(SIE, 'party', ST_)],
     'After Gian Galeazzo\'s death the Sienese expelled the Milanese governor and restored the Priors (1404), making peace with Florence over Montepulciano.', '吉安·加莱亚佐卒后，锡耶纳人逐米兰总督，恢复执政官（1404年），并就蒙特普尔恰诺与佛罗伦萨媾和。', {'source': SRC_S}),
    ('Return of Pandolfo Petrucci', '潘多尔福·彼得鲁奇归来', 'evt.coup', 1487, 1487, [(SIE, 'party', PH_)],
     'The Noveschi exiles led by Pandolfo Petrucci re-entered Siena (22 July 1487); Pandolfo ruled through the Balìa.', '潘多尔福·彼得鲁奇率九人派流亡者重入锡耶纳（1487年7月22日）；潘多尔福经巴利亚统治。', {'source': SRC_S}),
    ('Expulsion of the Petrucci', '逐彼得鲁奇家族', 'evt.revolution', 1525, 1525, [(SIE, 'party', PH_)],
     'The Sienese expelled Fabio Petrucci and restored the republican magistracies (1525).', '锡耶纳人逐法比奥·彼得鲁奇，恢复共和官职（1525年）。', {'source': SRC_S}),
    ('Sienese revolt against the Spanish garrison', '锡耶纳反西班牙驻军起事', 'evt.revolt', 1552, 1552, [(SIE, 'party', '')],
     'The Sienese rose against the Spanish garrison building the citadel and let in a French and Sienese army (26 July 1552).', '锡耶纳人起而反对修筑城堡之西班牙驻军，迎入法国与锡耶纳之军（1552年7月26日）。', {'source': SRC_S}),
    ('Siege of Siena (1554–1555)', '锡耶纳之围（1554—1555年）', 'evt.siege', 1554, 1555, [(SIE, 'party', PH_), (TUS, 'party', '')],
     'The imperial and Florentine army under Gian Giacomo Medici besieged Siena; after Marciano (2 August 1554) the city surrendered from hunger (17 April 1555) and the republic retired to Montalcino.', '詹贾科莫·美第奇率帝国与佛罗伦萨之军围锡耶纳；马尔恰诺（1554年8月2日）后城因饥饿投降（1555年4月17日），共和国退守蒙塔尔奇诺。', {'source': SRC_S}),
    ('Surrender of Montalcino', '蒙塔尔奇诺之交出', 'evt.treaty', 1559, 1559, [(SIE, 'affected', EN_), (TUS, 'party', '')],
     'Under the Peace of Cateau-Cambrésis (2–3 April 1559) the French gave up Montalcino and the last Sienese territory to Cosimo de\' Medici.', '依卡托-康布雷齐和约（1559年4月2—3日），法国将蒙塔尔奇诺及锡耶纳最后之领土交予科西莫·德·美第奇。', {'source': SRC_S}),
    # Lucca
    ('Charles V\'s settlement of Italy (1530)', '查理五世之意大利安排（1530年）', 'evt.congress', 1530, 1530, [(LUC, 'party', ST_)],
     'At Bologna Charles V was crowned and settled the Italian states (1529–1530), ending the period of the communes (S250 R1 b: the F1 period ends in 1530).', '查理五世于博洛尼亚加冕并安排意大利诸国（1529—1530年），结束诸公社之时期（S250 R1 b：F1时期止于1530年）。', {'source': SRC_L}),
    ('Martinian law', '马丁尼亚法', 'evt.constitution', 1556, 1556, [(LUC, 'party', PH_)],
     'Lucca limited office to the descendants of old Lucchese families to keep out foreign interference (1556).', '卢卡将任职限于卢卡世家之后裔，以拒外来干涉（1556年）。', {'source': SRC_L}),
    ('Book of the nobility of Lucca', '卢卡贵族名录', 'evt.reform', 1628, 1628, [(LUC, 'party', PH_)],
     'The book of the nobility closed the patriciate (1628); Lucca was governed thereafter as an oligarchy of about two hundred families.', '贵族名录封闭贵族（1628年）；此后卢卡由约二百家族之寡头统治。', {'source': SRC_L}),
    ('French occupation of Lucca (1799)', '法国占领卢卡（1799年）', 'evt.invasion', 1799, 1799, [(LUC, 'affected', EN_)],
     'French troops entered Lucca (22 January 1799) and replaced the oligarchy with a democratic republic under French protection (4 February 1799).', '法军入卢卡（1799年1月22日），以法国保护下之民主共和国取代寡头政体（1799年2月4日）。', {'source': SRC_L}),
    # Milan
    ('Destruction of Lodi (1111)', '摧毁洛迪（1111年）', 'evt.invasion', 1111, 1111, [(MIL, 'party', ST_)],
     'After a four-year war the Milanese stormed and destroyed Lodi (May 1111); its people lived in villages under Milan until Frederick I refounded the town (1158) (Britannica).', '经四年战争，米兰人攻破并摧毁洛迪（1111年5月）；其民居于米兰治下之村落，至腓特烈一世重建该城（1158年）（不列颠百科）。', {'source': SRC_M}),
    ('Destruction of Como (1127)', '摧毁科莫（1127年）', 'evt.invasion', 1127, 1127, [(MIL, 'party', '')],
     'The Ten Years\' War ended with the destruction of Como by the Milanese (1127; Britannica).', '十年战争以米兰人摧毁科莫告终（1127年；不列颠百科）。', {'source': SRC_M}),
    ('Destruction of Milan (1162)', '米兰之毁（1162年）', 'evt.siege', 1162, 1162, [(MIL, 'affected', EN_), (HRE, 'party', '')],
     'Starved into surrender, Milan was razed by Frederick I (March 1162) and its people dispersed into four villages.', '米兰因饥饿投降，为腓特烈一世所夷平（1162年3月），居民散居四村。', {'source': SRC_M}),
    ('Rebuilding of Milan and the Lombard League', '米兰重建与伦巴第同盟', 'evt.restoration', 1167, 1167, [(MIL, 'party', ST_)],
     'The Lombard cities swore the league (7 April 1167) and brought the Milanese back to rebuild their city (27 April 1167).', '伦巴第诸城宣誓结盟（1167年4月7日），并助米兰人回城重建（1167年4月27日）。', {'source': SRC_M}),
    ('Battle of Legnano', '莱尼亚诺之战', 'evt.battle', 1176, 1176, [(MIL, 'party', ''), (HRE, 'party', '')],
     'The Lombard League, with Milan\'s carroccio, defeated Frederick I (29 May 1176); the Peace of Constance (1183) recognised the communes\' liberties.', '伦巴第同盟偕米兰之战车击败腓特烈一世（1176年5月29日）；康斯坦茨和约（1183年）承认诸公社之自由。', {'source': SRC_M, 'wikidata': 'Q283364'}),
    ('Pagano della Torre captain of the people', '帕加诺·德拉托雷任人民长官', 'evt.election', 1240, 1240, [(MIL, 'party', PH_)],
     'After sheltering the army defeated at Cortenuova (1237), Pagano della Torre was made elder of the Credenza and captain of the people (1240), the beginning of the della Torre ascendancy.', '帕加诺·德拉托雷收容科尔泰诺瓦（1237年）败军后，被立为信众会长老与人民长官（1240年），德拉托雷家族之优势自此始。', {'source': SRC_M}),
    ('Battle of Desio', '德西奥之战', 'evt.battle', 1277, 1277, [(MIL, 'party', PH_)],
     'Archbishop Ottone Visconti defeated and captured Napo della Torre (21 January 1277) and became lord of Milan.', '奥托内·维斯孔蒂大主教击败并俘获纳波·德拉托雷（1277年1月21日），成为米兰领主。', {'source': SRC_M, 'wikidata': 'Q1109794'}),
    ('Matteo Visconti imperial vicar', '马泰奥·维斯孔蒂任帝国代理人', 'evt.succession', 1311, 1311, [(MIL, 'party', PH_), (HRE, 'party', '')],
     'Henry VII, crowned at Milan, expelled Guido della Torre and named Matteo Visconti imperial vicar (13 July 1311); the Visconti lordship became hereditary.', '亨利七世于米兰加冕，逐圭多·德拉托雷，立马泰奥·维斯孔蒂为帝国代理人（1311年7月13日）；维斯孔蒂领主统治遂世袭。', {'source': SRC_M}),
    ('Louis IV deposes Galeazzo Visconti', '路易四世废加莱亚佐·维斯孔蒂', 'evt.coup', 1327, 1327, [(MIL, 'affected', EN_), (HRE, 'party', '')],
     'Louis IV, crowned at Milan, had Galeazzo I and his brothers imprisoned (5 July 1327) and governed through an imperial vicar until January 1329 (D5 a).', '路易四世于米兰加冕，囚加莱亚佐一世及其兄弟（1327年7月5日），经帝国代理人统治至1329年1月（D5 a）。', {'source': SRC_M}),
    ('Azzone Visconti buys the vicariate of Milan', '阿佐内·维斯孔蒂购得米兰代理权', 'evt.restoration', 1329, 1329, [(MIL, 'party', ST_), (HRE, 'party', '')],
     'Azzone Visconti paid Louis IV for the imperial vicariate and entered Milan (15 January 1329).', '阿佐内·维斯孔蒂向路易四世购得帝国代理权并入米兰（1329年1月15日）。', {'source': SRC_M}),
    ('Battle of Parabiago', '帕拉比亚戈之战', 'evt.battle', 1339, 1339, [(MIL, 'party', ''), (VER, 'party', '')],
     'Luchino and Giovanni Visconti defeated Lodrisio Visconti\'s Company of St George, raised with Scaliger backing (21 February 1339).', '卢基诺与乔万尼·维斯孔蒂击败得斯卡拉家族支持之洛德里西奥·维斯孔蒂之圣乔治佣兵团（1339年2月21日）。', {'source': SRC_M, 'wikidata': 'Q153712'}),
    ('Division of the Visconti dominions (1354)', '维斯孔蒂领地之分治（1354年）', 'evt.partition', 1354, 1354, [(MIL, 'party', PH_)],
     'On Archbishop Giovanni\'s death his nephews Matteo II, Galeazzo II and Bernabò shared the dominions, holding Milan in common (5 October 1354).', '乔万尼大主教卒，其侄马泰奥二世、加莱亚佐二世与贝尔纳博分领其地，米兰共治（1354年10月5日）。', {'source': SRC_M}),
    ('Coup of Gian Galeazzo Visconti', '吉安·加莱亚佐·维斯孔蒂之政变', 'evt.coup', 1385, 1385, [(MIL, 'party', PH_)],
     'Gian Galeazzo seized his uncle Bernabò outside Milan (6 May 1385) and united the Visconti dominions.', '吉安·加莱亚佐于米兰城外擒其叔贝尔纳博（1385年5月6日），统一维斯孔蒂领地。', {'source': SRC_M}),
    ('Elevation of Milan to a duchy', '米兰晋为公国', 'evt.reform', 1395, 1395, [(MIL, 'party', '')],
     'King Wenceslaus invested Gian Galeazzo Visconti as Duke of Milan (1 May 1395; v1.19: an elevation of title).', '文策斯劳斯国王册封吉安·加莱亚佐·维斯孔蒂为米兰公爵（1395年5月1日；v1.19：晋封）。', {'source': SRC_M}),
    ('Death of Gian Galeazzo Visconti', '吉安·加莱亚佐·维斯孔蒂之死', 'evt.succession', 1402, 1402, [(MIL, 'party', PH_)],
     'Gian Galeazzo died of plague (3 September 1402) after taking Bologna; his state broke up under the regency of his widow.', '吉安·加莱亚佐取博洛尼亚后死于瘟疫（1402年9月3日）；其国在其遗孀摄政下瓦解。', {'source': SRC_M}),
    ('Murder of Giovanni Maria Visconti', '乔万尼·马里亚·维斯孔蒂被杀', 'evt.assassination', 1412, 1412, [(MIL, 'party', PH_)],
     'Ghibelline conspirators killed Duke Giovanni Maria (16 May 1412); his brother Filippo Maria took Milan.', '吉伯林派密谋者杀乔万尼·马里亚公爵（1412年5月16日）；其弟菲利波·马里亚取米兰。', {'source': SRC_M}),
    ('Proclamation of the Golden Ambrosian Republic', '黄金安布罗西亚共和国之宣告', 'evt.revolution', 1447, 1447, [(MIL, 'party', PH_)],
     'The day after Filippo Maria\'s death the Milanese proclaimed a republic under the captains and defenders of liberty (14 August 1447; D4 a).', '菲利波·马里亚卒次日，米兰人宣告成立自由之长官与捍卫者治下之共和国（1447年8月14日；D4 a）。', {'source': SRC_M, 'wikidata': 'Q746443'}),
    ('Francesco Sforza\'s entry into Milan', '弗朗切斯科·斯福尔扎入米兰', 'evt.invasion', 1450, 1450, [(MIL, 'party', PH_)],
     'The starving city opened its gates to Francesco Sforza, husband of Bianca Maria Visconti (26 February 1450), and acclaimed him duke (March 1450).', '饥饿之城向比安卡·马里亚·维斯孔蒂之夫弗朗切斯科·斯福尔扎开门（1450年2月26日），拥为公爵（1450年3月）。', {'source': SRC_M}),
    ('Murder of Galeazzo Maria Sforza', '加莱亚佐·马里亚·斯福尔扎被杀', 'evt.assassination', 1476, 1476, [(MIL, 'party', PH_)],
     'Three young nobles stabbed the duke in the church of Santo Stefano (26 December 1476); his widow Bona of Savoy became regent.', '三名青年贵族于圣斯特凡诺教堂刺杀公爵（1476年12月26日）；其遗孀萨伏依之博娜摄政。', {'source': SRC_M}),
    ('French conquest of Milan (1499)', '法国征服米兰（1499年）', 'evt.invasion', 1499, 1499, [(MIL, 'affected', EN_), (FRA, 'party', '')],
     'Louis XII\'s army under Gian Giacomo Trivulzio took the duchy; Ludovico fled (2 September) and the French entered Milan (6 September 1499).', '路易十二之军在詹贾科莫·特里武尔齐奥率领下取公国；卢多维科出逃（9月2日），法军入米兰（1499年9月6日）。', {'source': SRC_M}),
    # Verona and Padua
    ('Paduan lordship over Vicenza', '帕多瓦对维琴察之领主统治', 'evt.annexation', 1266, 1266, [(PAD, 'party', ST_)],
     'Vicenza entrusted its protection to Padua (1266); the custodia became dominion until 1311 (Cusa; enwiki "Vicenza").', '维琴察以其保护托付帕多瓦（1266年）；监护变为统治，至1311年（库萨；英文维基“维琴察”）。', {'source': SRC_P}),
    ('Vicenza passes to Cangrande della Scala', '维琴察转归坎格兰德·德拉斯卡拉', 'evt.annexation', 1311, 1311, [(VER, 'party', ST_), (PAD, 'affected', '')],
     'With Henry VII\'s backing Vicenza rose against Padua and submitted to Cangrande della Scala (April 1311), whom the emperor made its imperial vicar.', '得亨利七世支持，维琴察起而反抗帕多瓦，归附坎格兰德·德拉斯卡拉（1311年4月），皇帝立其为帝国代理人。', {'source': SRC_V}),
    ('Election of Jacopo da Carrara', '雅各布·达卡拉拉之推举', 'evt.election', 1318, 1318, [(PAD, 'party', PH_)],
     'To end the factional war the commune acclaimed Jacopo da Carrara captain and lord with full powers (25 July 1318).', '为止派系之战，公社拥立雅各布·达卡拉拉为握全权之长官与领主（1318年7月25日）。', {'source': SRC_P}),
    ('Cangrande della Scala enters Padua', '坎格兰德·德拉斯卡拉入帕多瓦', 'evt.annexation', 1328, 1328, [(PAD, 'affected', EN_), (VER, 'party', '')],
     'Marsilio da Carrara gave Padua to Cangrande, who entered it in triumph (10 September 1328) and kept Marsilio as his vicar.', '马尔西利奥·达卡拉拉以帕多瓦归坎格兰德，后者凯旋入城（1328年9月10日），留马尔西利奥为其代理人。', {'source': SRC_V}),
    ('Death of Cangrande I della Scala', '坎格兰德一世·德拉斯卡拉之死', 'evt.succession', 1329, 1329, [(VER, 'party', PH_)],
     'Cangrande died at Treviso days after taking it (22 July 1329); his nephews Mastino II and Alberto II succeeded.', '坎格兰德取特雷维索数日后卒于该城（1329年7月22日）；其侄马斯蒂诺二世与阿尔贝托二世继位。', {'source': SRC_V}),
    ('Marsilio da Carrara retakes Padua', '马尔西利奥·达卡拉拉复取帕多瓦', 'evt.restoration', 1337, 1337, [(PAD, 'party', ST_), (VER, 'affected', '')],
     'In the war of Venice and Florence against the Scaligeri, Marsilio let the league\'s army into Padua and was made its lord (3 August 1337).', '于威尼斯与佛罗伦萨对斯卡拉家族之战中，马尔西利奥迎同盟军入帕多瓦，被立为领主（1337年8月3日）。', {'source': SRC_P}),
    ('Peace of Venice (1339)', '威尼斯和约（1339年）', 'evt.treaty', 1339, 1339, [(VER, 'party', PH_), (VEN, 'party', ''), (FLO, 'party', '')],
     'The Scaligeri made peace with Venice and Florence (24 January 1339), giving up Treviso, Bassano, Brescia and Padua; Lucca was sold to Florence (1341).', '斯卡拉家族与威尼斯及佛罗伦萨媾和（1339年1月24日），让出特雷维索、巴萨诺、布雷西亚与帕多瓦；卢卡后售予佛罗伦萨（1341年）。', {'source': SRC_V}),
    ('Murder of Jacopo II da Carrara', '雅各布二世·达卡拉拉被杀', 'evt.assassination', 1350, 1350, [(PAD, 'party', PH_)],
     'Guglielmo da Carrara killed Jacopo II (19 December 1350); Jacopino and Francesco I succeeded jointly.', '圭列尔莫·达卡拉拉杀雅各布二世（1350年12月19日）；雅科皮诺与弗朗切斯科一世共同继位。', {'source': SRC_P}),
    ('Battle of Castagnaro', '卡斯塔尼亚罗之战', 'evt.battle', 1387, 1387, [(PAD, 'party', ''), (VER, 'party', '')],
     'John Hawkwood\'s Paduan army defeated the Veronese at Castagnaro (11 March 1387); in October Gian Galeazzo Visconti took Verona.', '约翰·霍克伍德率帕多瓦军于卡斯塔尼亚罗击败维罗纳军（1387年3月11日）；10月吉安·加莱亚佐·维斯孔蒂取维罗纳。', {'source': SRC_V, 'wikidata': 'Q646532'}),
    ('Visconti conquest of Verona', '维斯孔蒂征服维罗纳', 'evt.invasion', 1387, 1387, [(VER, 'affected', EN_), (MIL, 'party', '')],
     'Gian Galeazzo Visconti\'s troops took Verona (18–19 October 1387) and Antonio della Scala fled to Venice.', '吉安·加莱亚佐·维斯孔蒂之军取维罗纳（1387年10月18—19日），安东尼奥·德拉斯卡拉逃往威尼斯。', {'source': SRC_V}),
    ('Visconti conquest of Padua', '维斯孔蒂征服帕多瓦', 'evt.invasion', 1388, 1388, [(PAD, 'affected', EN_), (MIL, 'party', '')],
     'Francesco I abdicated (29 June 1388) and Francesco II surrendered Padua to Gian Galeazzo\'s army (November 1388).', '弗朗切斯科一世退位（1388年6月29日），弗朗切斯科二世以帕多瓦降于吉安·加莱亚佐之军（1388年11月）。', {'source': SRC_P}),
    ('Francesco Novello retakes Padua', '小弗朗切斯科复取帕多瓦', 'evt.restoration', 1390, 1390, [(PAD, 'party', ST_), (MIL, 'affected', '')],
     'Francesco II Novello entered Padua with Florentine and Bavarian help (19 June 1390) and took the castle (8 September 1390).', '小弗朗切斯科二世得佛罗伦萨与巴伐利亚之助入帕多瓦（1390年6月19日），取其城堡（1390年9月8日）。', {'source': SRC_P}),
    ('War of Padua', '帕多瓦战争', 'evt.war', 1404, 1405, [(PAD, 'affected', EN_), (VEN, 'party', '')],
     'Francesco Novello\'s seizure of Verona (1404) brought war with Venice, which took Verona (June 1405) and Padua (22 November 1405).', '小弗朗切斯科夺取维罗纳（1404年）引发与威尼斯之战，威尼斯取维罗纳（1405年6月）与帕多瓦（1405年11月22日）。', {'source': SRC_P, 'wikidata': 'Q3778671'})]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    links = [(p_, ro or 'affected', mk) for p_, ro, mk in links]
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))
d.link_event('E05040', PAD, 'party', source=SRC_P, note_en='Francesco I da Carrara fought beside Genoa and Hungary against Venice', note_zh='弗朗切斯科一世·达卡拉拉与热那亚及匈牙利并肩对威尼斯作战')

# ------------------------------------------------------------------ 8. flags (§7c, strict): none recorded (notes/scripts/s265_flag_check.py)

# ------------------------------------------------------------------ 9. administrations (W10)
AD = []
for kw in [
        dict(name_en='Florentine Pisa', name_zh='佛罗伦萨之比萨', type='colony', start=1406, end=1494, admin_polity_ids=FLO, native_polity_id=PIS, present_day_codes='ITA', certainty=C, source=SRC_F + ';britannica_pisa',
             note_en='Pisa and its contado conquered by Florence (9 October 1406) and governed by Florentine captains and the Consoli del Mare until the Pisan revolt at Charles VIII\'s entry (1494; the Second Pisan Republic, P02175); Florence retook it in 1509.',
             note_zh='比萨及其周边为佛罗伦萨所征服（1406年10月9日），由佛罗伦萨之长官与海事执政治理，至查理八世入城时比萨起事（1494年；第二比萨共和国，P02175）；1509年佛罗伦萨复取之。'),
        dict(name_en='Scaliger Padua', name_zh='斯卡拉家族之帕多瓦', type='client_state', start=1328, end=1337, admin_polity_ids=VER, native_polity_id=PAD, present_day_codes='ITA', certainty=C, source=SRC_P,
             note_en='Padua given to Cangrande della Scala (September 1328) and governed by Marsilio da Carrara as the Scaligeri\'s vicar until he expelled them (3 August 1337).',
             note_zh='帕多瓦归坎格兰德·德拉斯卡拉（1328年9月），由马尔西利奥·达卡拉拉以斯卡拉家族代理人身份治理，至其逐斯卡拉家族（1337年8月3日）。'),
        dict(name_en='Visconti Verona and Vicenza', name_zh='维斯孔蒂家族之维罗纳与维琴察', type='colony', start=1387, end=1404, admin_polity_ids=MIL, native_polity_id=VER, present_day_codes='ITA', certainty=C, source=SRC_V,
             note_en='Taken by Gian Galeazzo Visconti (October 1387) and held by his heirs until Guglielmo della Scala and Francesco Novello da Carrara seized Verona (April 1404); Venice took both (1404–1405).',
             note_zh='为吉安·加莱亚佐·维斯孔蒂所取（1387年10月），由其继承人据有，至古列尔莫·德拉斯卡拉与小弗朗切斯科·达卡拉拉夺取维罗纳（1404年4月）；威尼斯后取二城（1404—1405年）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. records (exclusions.csv)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Commune of Lucca and the Guinigi signoria (1160–1530)', '卢卡公社与圭尼吉家族统治（1160—1530年）', 1160, 1530, '', '', 'filter', LUC, SRC_L,
         'Tested (S265, screening C074, R1 b): the commune held its contado (independent of the margraves from 1160, with Pisan rule 1342–1369 and foreign lords from 1328); Castruccio '
         'Castracani\'s lordship (1316–1328) held Pistoia, Luni and Sarzana for under 25 years, and Paolo Guinigi\'s (1400–1430) held only the contado: F3 not met (F1 applies to 1530). '
         'The legacy polity P00538 is retired; the Republic of Lucca (P01422) counts from 1530.',
         '已检验（S265，筛选C074，R1 b）：公社据有其周边（1160年起脱离边疆伯，1342—1369年受比萨统治，1328年起受外来领主统治）；卡斯特鲁乔·卡斯特拉卡尼之统治（1316—1328年）据有皮斯托亚、'
         '卢尼与萨尔扎纳不足25年，保罗·圭尼吉之统治（1400—1430年）仅有周边：不符F3（F1适用至1530年）。旧政体P00538退役；卢卡共和国（P01422）自1530年起算。'),
        ('Visconti lordship of Siena (1399–1404)', '维斯孔蒂家族之锡耶纳领地（1399—1404年）', 1399, 1404, '', '', 'i1', MIL, SRC_S,
         'Tested (S265, D3 a): Siena gave the lordship to Gian Galeazzo Visconti (6 September 1399), whose governors ruled it as part of his dominions until the Sienese expelled them '
         'after his death (1404): the gap in P00517, as Pisa 1399–1405 (X1094). Under D3 b a phase of Siena.',
         '已检验（S265，D3 a）：锡耶纳以领主权授予吉安·加莱亚佐·维斯孔蒂（1399年9月6日），其总督将之作为其领地之一部统治，至其卒后锡耶纳人逐之（1404年）：P00517之中断，'
         '如比萨1399—1405年（X1094）。依D3 b则为锡耶纳之一阶段。'),
        ('Imperial rule in Milan (1162–1167, 1327–1329)', '帝国统治米兰（1162—1167、1327—1329年）', 1162, 1329, '', '', 'i1', HRE, SRC_M,
         'Tested (S265, D5 a): the gaps in P00685 — Frederick I razed Milan and governed its people from four villages through imperial officers (1162–1167); Louis IV deposed Galeazzo I '
         'and governed through his vicar Guglielmo di Monforte (July 1327 – January 1329; WorldStatesmen): no Milanese government of its own.',
         '已检验（S265，D5 a）：P00685之中断——腓特烈一世夷平米兰，经帝国官员自四村治理其民（1162—1167年）；路易四世废加莱亚佐一世，经其代理人圭列尔莫·迪蒙福尔特治理'
         '（1327年7月—1329年1月；WorldStatesmen）：无米兰自身之政府。'),
        ('Scaliger and Visconti lordships of Padua (1328–1337, 1388–1390)', '斯卡拉与维斯孔蒂家族之帕多瓦领地（1328—1337、1388—1390年）', 1328, 1390, '', '', 'i1', VER, SRC_P,
         'Tested (S265): the gaps in Padua\'s spans — Cangrande della Scala and Mastino II held Padua through Marsilio da Carrara as their vicar (1328–1337; administration), and Gian '
         'Galeazzo Visconti held it through his governors (1388–1390); the Carraresi returned within 25 years (§3.3).',
         '已检验（S265）：帕多瓦时段之中断——坎格兰德·德拉斯卡拉与马斯蒂诺二世经其代理人马尔西利奥·达卡拉拉据有帕多瓦（1328—1337年；属地），吉安·加莱亚佐·维斯孔蒂经其总督据有之'
         '（1388—1390年）；卡拉拉家族于25年内复归（§3.3）。')]:
    XS.append(d.add_exclusion(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren, reason_zh=rzh))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
CW = [(FLO, 'Republic of Florence', 'part', 'Q148540', 'Snapshots 1260–1737 (10.1 to 20.1 thousand km²): the republic to 1532 and the Duchy and Grand Duchy of Tuscany (P00788) after it; no layer before 1260',
       '快照1260—1737年（1.01万至2.01万平方公里）：至1532年为共和国，其后为佛罗伦萨公国与托斯卡纳大公国（P00788）；1260年前无图层'),
      (MIL, 'Duchy of Milan', 'same', 'Q153529', 'Snapshots 1402–1539 (17.5 to 42.9 thousand km²; date_check: no layer before 1402; 1450–1452 drawn as the Ambrosian Republic; 1499–1539 the French, Sforza and Spanish years tested in B20)',
       '快照1402—1539年（1.75万至4.29万平方公里；date_check：1402年前无图层；1450—1452年绘作安布罗西亚共和国；1499—1539年为法国、斯福尔扎与西班牙时期，于B20检验）'),
      (MIL, 'Ambrosian Republic', 'contains', 'Q746443', 'One snapshot 1450–1452 (29.9 thousand km²; date_check: the republic lasted 1447–1450); a phase of Milan (D4 a)',
       '快照一幅1450—1452年（2.99万平方公里；date_check：共和国存续1447—1450年）；米兰之一阶段（D4 a）')]
for pid_, name, rel, q, nen, nzh in CW:
    d.set_crosswalk(pid_, name, relation=rel, wikidata=q, note_en=nen, note_zh=nzh, source=CLIO)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Republic of Venice 1205–1508 (no. 21: A B A B A B); Western Qin (no. 6: C C C C C C, a typical small state);
# Kamakura shogunate 1221–1274 (no. 5: C B B C B C).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
SMW = g('C', 'Local wars of a small state.', '小国之地方战事。')
FAC = g('D', 'Factional strife and coups.', '派系争斗与政变。')
COMG = g('C', 'Collegial magistrates of a commune.', '公社之合议官员。')
PLG = g('D', 'Plague and famine.', '瘟疫与饥荒。')
CLOTH = g('B', 'Woollen cloth and banking.', '毛纺与银行业。')
NOMIL = g('D', 'No forces of its own beyond a militia.', '民兵外无自有兵力。')
RT = {
  FLO: [CC(g('C', 'An early cloth trade.', '早期布匹贸易。'), SMW, OC, NT, COMG, ORD),
        CC(CLOTH, SMW, OC, NT, FAC, ORD),
        CC(g('A', 'The gold florin became Europe\'s trade coin (1252).', '弗罗林金币成为欧洲贸易货币（1252年）。'), g('B', 'Won at Campaldino (1289) after Montaperti.', '蒙塔佩尔蒂后于坎帕尔迪诺获胜（1289年）。'),
           g('B', 'Cimabue and Arnolfo di Cambio.', '契马布埃与阿诺尔福·迪坎比奥。'), NT, FAC, ORD),
        CC(g('A', 'The Bardi and Peruzzi, Europe\'s largest banks.', '巴尔迪与佩鲁齐，欧洲最大之银行。'), g('C', 'Defeated at Montecatini and Altopascio.', '败于蒙特卡蒂尼与阿尔托帕肖。'),
           g('A', 'Dante, Giotto and Villani.', '但丁、乔托与维拉尼。'), g('B', 'Double-entry bookkeeping and bills of exchange.', '复式记账与汇票。'), g('C', 'The priors of the guilds amid feuds.', '世仇中之行会执政团。'), ORD),
        CC(g('B', 'Recovered from the bank crashes.', '自银行倒闭中恢复。'), SMW, g('B', 'Boccaccio\'s Decameron.', '薄伽丘之《十日谈》。'), NT, g('D', 'The Ciompi revolt and its repression.', '梳毛工起义及其镇压。'),
           g('D', 'The Black Death killed about half the city.', '黑死病致约半城死亡。')),
        CC(CLOTH, g('B', 'Held off Gian Galeazzo and took Pisa (1406).', '抵御吉安·加莱亚佐，取比萨（1406年）。'), g('A', 'Brunelleschi, Donatello, Masaccio and civic humanism.', '布鲁内莱斯基、多纳泰罗、马萨乔与公民人文主义。'),
           g('B', 'Brunelleschi\'s dome and linear perspective.', '布鲁内莱斯基之穹顶与线性透视。'), g('C', 'A guild oligarchy.', '行会寡头。'), ORD),
        CC(g('A', 'The Medici bank across Europe.', '遍布欧洲之美第奇银行。'), SMW, g('A', 'The Renaissance at its centre: Botticelli, Ficino, the Platonic Academy.', '文艺复兴之中心：波提切利、菲奇诺、柏拉图学园。'),
           g('B', 'Renaissance architecture and engineering.', '文艺复兴建筑与工程。'), g('B', 'Stable Medici management of the councils.', '美第奇家族稳定操控诸议会。'), ORD),
        CC(CLOTH, g('C', 'A long war to retake Pisa.', '为收复比萨之长期战争。'), g('A', 'Michelangelo\'s David, Leonardo and Machiavelli.', '米开朗基罗之《大卫》、达·芬奇与马基雅维利。'), NT,
           g('C', 'The Great Council and a gonfaloniere for life.', '大议会与终身旗手。'), ORD),
        CC(CLOTH, g('D', 'Dependent on papal and Spanish arms.', '依赖教宗与西班牙之兵。'), g('B', 'Michelangelo\'s Medici Chapel.', '米开朗基罗之美第奇礼拜堂。'), NT, g('C', 'Governed for the Medici popes.', '为美第奇家族教宗所治。'), ORD),
        CC(g('C', 'Trade cut off by war.', '贸易为战事所断。'), g('C', 'Held out for eleven months, then capitulated.', '坚守十一个月后投降。'), OC, NT, g('D', 'A besieged republic, then imperial occupation.', '被围之共和国，继以帝国占领。'), PLG)],
  SIE: [CC(g('B', 'Sienese bankers to the papacy.', '为教廷服务之锡耶纳银行家。'), g('B', 'Routed Florence at Montaperti (1260).', '于蒙塔佩尔蒂大败佛罗伦萨（1260年）。'), OC, NT, COMG, ORD),
        CC(g('B', 'Banking and the Via Francigena trade.', '银行业与法兰契杰纳大道之贸易。'), SMW, OC, NT, COMG, ORD),
        CC(g('B', 'Banking until the Bonsignori failure (1298).', '银行业至邦西尼奥里倒闭（1298年）。'), SMW, g('A', 'Duccio, Simone Martini and the Lorenzetti.', '杜乔、西蒙内·马尔蒂尼与洛伦泽蒂兄弟。'), NT,
           g('B', 'The Nine\'s stable "good government".', '九人政府稳定之“好政府”。'), ORD),
        CC(g('C', 'Banking lost to Florence.', '银行业让位于佛罗伦萨。'), SMW, g('B', 'Catherine of Siena.', '锡耶纳之凯瑟琳。'), NT, FAC, PLG),
        CC(g('C', 'A regional market town.', '区域市镇。'), SMW, g('B', 'Jacopo della Quercia, Sassetta and Pius II\'s Pienza.', '雅各布·德拉奎尔恰、萨塞塔与庇护二世之皮恩扎。'), NT, COMG, ORD),
        CC(g('C', 'A regional market town.', '区域市镇。'), SMW, g('B', 'Pinturicchio\'s Piccolomini Library.', '平图里基奥之皮科洛米尼图书馆。'), NT, g('C', 'The Petrucci ruling through the Balìa.', '彼得鲁奇家族经巴利亚统治。'), ORD),
        CC(g('C', 'Trade disrupted by war.', '贸易为战事所扰。'), g('C', 'Won at Camollia (1526), lost at Marciano (1554).', '卡莫利亚获胜（1526年），马尔恰诺战败（1554年）。'), OC, NT, FAC,
           g('D', 'Famine in the siege of 1554–1555.', '1554—1555年围城中之饥荒。')),
        CC(g('D', 'A rump of hill towns.', '残存之山城。'), g('D', 'Held only by French protection.', '仅凭法国庇护维持。'), OC, NT, g('D', 'A government in a besieged town.', '困守城镇之政府。'), g('D', 'Refugees after the siege.', '围城后之难民。'))],
  LUC: [CC(g('B', 'Silk weaving for European markets.', '供欧洲市场之丝织业。'), NOMIL, OC, NT, COMG, ORD),
        CC(g('B', 'Silk and banking families abroad.', '丝绸业与海外银行家族。'), NOMIL, OC, NT, COMG, ORD),
        CC(g('C', 'Silk in decline; agriculture.', '丝绸业衰落；农业。'), NOMIL, OC, NT, g('C', 'A closed oligarchy.', '封闭之寡头政体。'), ORD)],
  MIL: [CC(g('B', 'Lombard trade and crafts.', '伦巴第之贸易与手工业。'), g('B', 'Destroyed Lodi (1111) and Como (1127).', '摧毁洛迪（1111年）与科莫（1127年）。'), OC, NT, COMG, ORD),
        CC(g('B', 'Arms, wool and the Lombard market.', '兵器、毛纺与伦巴第市场。'), g('A', 'Led the Lombard League to victory over Frederick I at Legnano (1176).', '率伦巴第同盟于莱尼亚诺战胜腓特烈一世（1176年）。'), OC, NT, COMG, ORD),
        CC(g('B', 'One of Europe\'s largest cities.', '欧洲最大城市之一。'), SMW, OC, NT, FAC, ORD),
        CC(g('B', 'One of Europe\'s largest cities.', '欧洲最大城市之一。'), SMW, OC, NT, FAC, ORD),
        CC(g('B', 'Lombard cities under one lord.', '伦巴第诸城归于一主。'), g('B', 'Conquered the western Lombard cities; beat the papal crusade.', '征服伦巴第西部诸城；击败教宗之十字军。'), OC, NT, g('C', 'An imperial vicariate over the communes.', '统辖诸公社之帝国代理权。'), ORD),
        CC(g('B', 'The wealth of the Lombard plain.', '伦巴第平原之财富。'), g('B', 'Took Bologna and Genoa.', '取博洛尼亚与热那亚。'), OC, NT, g('B', 'A centralised signoria over many cities.', '统辖诸城之集权领主统治。'), ORD),
        CC(g('B', 'The wealth of the Lombard plain.', '伦巴第平原之财富。'), g('B', 'Wars with Montferrat and the papacy.', '与蒙费拉及教廷之战。'), g('B', 'The castle and university of Pavia; Petrarch.', '帕维亚城堡与大学；彼特拉克。'), NT, g('C', 'Two lords sharing the state.', '二主分治。'), ORD),
        CC(g('A', 'The richest state in Italy; the Duomo begun (1386).', '意大利最富之国；始建大教堂（1386年）。'), g('A', 'Conquered the Veneto mainland, Pisa, Siena and Bologna.', '征服威尼托大陆、比萨、锡耶纳与博洛尼亚。'),
           g('B', 'The Duomo and the Certosa of Pavia.', '大教堂与帕维亚修道院。'), g('B', 'Gothic engineering of the Duomo.', '大教堂之哥特式工程。'), g('B', 'Gian Galeazzo\'s centralised administration.', '吉安·加莱亚佐之集权行政。'), ORD),
        CC(g('C', 'Cities lost to condottieri.', '诸城为雇佣兵队长所夺。'), g('D', 'The state broke up.', '国家瓦解。'), OC, NT, g('D', 'A minor duke and a murdered regime.', '幼主与被杀之政权。'), g('D', 'Disorder and plague.', '动乱与瘟疫。')),
        CC(g('B', 'Lombard wealth restored.', '伦巴第财富恢复。'), g('B', 'Reconquered Lombardy; held Genoa.', '重征伦巴第；据热那亚。'), g('B', 'Pisanello and the Visconti court.', '皮萨内洛与维斯孔蒂宫廷。'), NT, g('B', 'A strong ducal administration.', '强有力之公爵行政。'), ORD),
        CC(g('C', 'War and blockade.', '战争与封锁。'), SMW, OC, NT, FAC, g('D', 'Famine in the siege of 1449–1450.', '1449—1450年围城中之饥荒。')),
        CC(g('A', 'Silk, canals and irrigated agriculture.', '丝绸、运河与灌溉农业。'), g('B', 'A standing army; Genoa taken (1464).', '常备军；取热那亚（1464年）。'), g('B', 'Filarete\'s Ospedale Maggiore.', '菲拉雷特之大医院。'),
           g('B', 'The Navigli canals.', '纳维利运河。'), g('B', 'Ducal councils and a permanent diplomacy.', '公爵议会与常驻外交。'), ORD),
        CC(g('A', 'One of the richest states of Europe.', '欧洲最富国家之一。'), g('C', 'Lost the duchy to France (1499).', '失公国于法国（1499年）。'), g('A', 'Leonardo\'s Last Supper and Bramante.', '达·芬奇之《最后的晚餐》与布拉曼特。'),
           g('B', 'Leonardo\'s engineering and the canal locks.', '达·芬奇之工程与运河船闸。'), g('C', 'A regency and a usurped duchy.', '摄政与被篡之公国。'), ORD)],
  VER: [CC(g('B', 'The Adige trade and the Brenner road.', '阿迪杰河贸易与布伦纳大道。'), g('B', 'Cangrande\'s conquests to Padua and Treviso.', '坎格兰德征服至帕多瓦与特雷维索。'), g('B', 'Dante at Cangrande\'s court.', '但丁在坎格兰德之宫廷。'), NT,
           g('C', 'A hereditary signoria.', '世袭领主统治。'), ORD),
        CC(g('B', 'Tolls of a wide lordship.', '广阔领地之通行税。'), g('B', 'Brescia, Parma and Lucca, then defeat by the league.', '布雷西亚、帕尔马与卢卡，继败于同盟。'), OC, NT, g('C', 'Two brothers ruling jointly.', '兄弟共治。'), ORD),
        CC(g('C', 'A regional city.', '区域城市。'), SMW, g('B', 'Castelvecchio and the Scaliger tombs.', '老城堡与斯卡拉家族墓。'), NT, FAC, ORD)],
  PAD: [CC(g('B', 'A rich commune of the Veneto.', '威尼托之富庶公社。'), SMW, g('B', 'The university and Giotto\'s Scrovegni Chapel.', '大学与乔托之斯克罗威尼礼拜堂。'), NT, COMG, ORD),
        CC(g('C', 'Ravaged by the Scaliger wars.', '为斯卡拉之战所蹂躏。'), g('D', 'Defended by imperial troops.', '赖帝国军防卫。'), OC, NT, g('D', 'Lords under imperial vicars.', '帝国代理人下之领主。'), ORD),
        CC(g('C', 'A regional city.', '区域城市。'), SMW, OC, NT, FAC, ORD),
        CC(g('B', 'A wider lordship with Treviso.', '连同特雷维索之较大领地。'), g('B', 'Fought Venice in the War of Chioggia.', '于基奥贾战争中与威尼斯交战。'), g('B', 'Petrarch, Altichiero and Giusto de\' Menabuoi.', '彼特拉克、阿尔蒂基耶罗与朱斯托·德·梅纳博伊。'),
           g('B', 'Giovanni Dondi\'s astrarium.', '乔瓦尼·东迪之天文钟。'), g('C', 'A stable Carrarese court.', '稳定之卡拉拉宫廷。'), ORD),
        CC(g('C', 'A regional city.', '区域城市。'), SMW, OC, NT, g('C', 'The restored Carrarese lordship.', '复兴之卡拉拉领主统治。'), ORD)]}
SRC_R = {FLO: SRC_F, SIE: SRC_S, LUC: SRC_L, MIL: SRC_M, VER: SRC_V, PAD: SRC_P}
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
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', len(DEL), '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
