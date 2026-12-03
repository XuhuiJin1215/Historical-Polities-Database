"""S264 — S3-G11-B12: Genoa, Noli and Ancona (R1 b, the maritime republics); Corsica (standards v1.58; S250 screening R1 b, batch plan B12).
Treats the Republic of Genoa (P00502), the Republic of Noli (P00549) and the Republic of Ancona (P00551); adds the Corsican Republic
(1755–1769, screening C099); records Theodore's Kingdom of Corsica (1736), the Anglo-Corsican Kingdom (1794–1796, tested) and the foreign
lordships that interrupt Genoa's spans. Every legacy ruler row (183 Genoese doges) checked against enwiki "Doge of Genoa", itwiki "Dogi
della Repubblica di Genova" and WorldStatesmen ("Italian States", Genoa); the captains of the people added from itwiki "Podestà della
Compagna Communis Ianuensis"; re-phasing, dated attributes, codes, per-phase measures, events, the flag check, relations,
administrations (W10), records, crosswalk (Cliopatria v0.21, cloned 2026-11-22) and ratings (rubric v2.1).
PROPOSED 2026-11-22 (S264). Report notes/sessions/2026-11-22-S264-G11-B12.md. Template: changes/S263_G11_B11.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Genoa under Henry VII (1311–1313) and Robert of Naples (1318–1335): 'a' two gaps (the lords governed through their vicars; the commune
     chose no head of its own: V1 as for the Visconti and French lordships already in the legacy) | 'b' no gaps (the signorie read as
     protection over a commune that kept its councils): phase notes, two spans fewer.
  D2 Genoa under Teodoro Trivulzio (August 1527 – September 1528): 'a' a gap (French governor, about thirteen months; WorldStatesmen and
     itwiki: French occupation) | 'b' no gap (under the 13-month threshold reading): one span 1522–1797.
  D3 Genoa's ruler rows before 1339: 'a' the captains of the people who held personal power (the diarchies, 1257–1339; 13 rows); the consuls
     and the annual, foreign podestà not entered (as Pisa, S263 D7 a) | 'b' also the podestà of 1191–1317 from itwiki's list (about 85 rows).
  D4 Noli under Genoese protection (from 1202): 'a' kept 1192–1797 (V3 passes: an alliance among equals in the documents, own statutes,
     podestà and wars with Savona and Finale; disputed) | 'b' ends 1202 (the alliance made Genoa's wars Noli's: V3 fails); 1202–1797
     recorded i5_v3.
  D5 Ancona's start: 'a' 1137 (the commune withstood Lothair II's siege, then Frederick I's in 1167 and 1173; the de facto liberty of the
     11th century as the nominal start) | 'b' keep 1198 (enwiki's bracketed year).
  D6 Ancona 1348–1383 (the Malatesta, then direct papal rule under Albornoz's fortress): 'a' a dependency gap (the commune's councils kept
     internal government and treaty-making: the treaty with Venice of 1366) | 'b' a new polity from 1383 (§3.3: 35 years; restoration_of).
  D7 The Anglo-Corsican Kingdom (1794–1796): 'a' recorded i2_t3 with an administration (a British client: viceroy with a veto, British
     army and fleet) | 'b' added as a polity in personal union with Great Britain (§3.2).

Run from the repo root:  python changes/S264_G11_B12.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S264')
DATE = '2026-11-22'
W, IT, CLIO = 'enwiki', 'itwiki', 'cliopatria'
SE = 'reg.south_europe'
GEN, NOL, ANC = 'P00502', 'P00549', 'P00551'
HRE, FRA, FR1, PAP, NAPA, BYZ, VEN, PIS, AUS, GB, CYP = 'P00338', 'P00339', 'P00904', 'P00317', 'P00609', 'P00176', 'P00297', 'P00441', 'P00726', 'P00859', 'P00548'
TAG = ('S3-G11-B12 (S264): ', 'S3-G11-B12（S264）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI, FL = 'exact', 'circa', 'floruit'
HOS, EFF = 'head_of_state', 'effective_ruler'
DOGE, CAPT = 'title.doge', 'title.captain_of_the_people'

# ------------------------------------------------------------------ sources (2026-11-22)
S = dict(
    ITW=('itwiki', 'Italian Wikipedia (it.wikipedia.org), articles read through the API', 'https://it.wikipedia.org/',
         'Read (S264): Dogi della Repubblica di Genova (doges with days, the foreign governors in the gaps), Podestà della Compagna Communis Ianuensis '
         '(podestà, captains of the people, the dedications to Henry VII 1311–1313 and Robert of Naples 1318–1335), Repubblica di Genova, Storia di Genova, '
         'Repubblica di Noli, Repubblica di Ancona, Opizzino Spinola, Oberto Spinola, Guglielmo Boccanegra, Gaspare Grimaldi.'),
    WS_IT=('worldstatesmen_italy', 'WorldStatesmen.org, "Italian States" (A–N), the Genoa section (chronology, doges, foreign governors) (read in the built-in browser, S264)', 'https://www.worldstatesmen.org/Italy_states.htm',
           'Genoa: 1097/1099 Compagna and consuls; 1191 first podestà; 1257 first captain of the people; 1271 the diarchies; 27 Jul 1318 – 3 Dec 1334 condominium of the papacy '
           'and Naples; 23 Sep 1339 doge for life; 9 Oct 1353 – 14 Nov 1356 Milan; 4 Nov 1396 – 3 Sep 1409 France; 6 Sep 1409 – 22 Mar 1413 Montferrat; 2 Nov 1421 – 27 Dec 1435 '
           'Milan; 11 May 1458 – 12 Mar 1461 France; 19 Apr 1464 – 8 Aug 1478 Milan; 23 Aug 1487 – 26 Oct 1499 Milan; 1499–1512 France (1507 excepted); 7 Sep 1515 – 2 Jun 1522 '
           'France; Aug 1527 – 12 Sep 1528 France; 12 Oct 1528 constitution; 10 Mar 1576 constitution; 6 Sep – 7 Dec 1746 Austrian occupation; 14 Jun 1797 French occupation. '
           'Doges with days, among them Battista Fregoso (24 Mar 1437), Prospero Adorno (17 Aug – 25 Nov 1478), Ferdinando Spinola (7–12 Jan 1773).'),
    BR_GEN=('britannica_genoa', 'Encyclopaedia Britannica, "Genoa" (history), "Doria family" and "Boccanegra family" (britannica.com; read through search extracts, S264)', 'https://www.britannica.com/place/Genoa-Italy',
            'Before 1100 a voluntary association (compagna) generated the independent commune, with consuls elected yearly; French domination (1394–1409) and Milanese '
            'overlordship (1421–35); Andrea Doria forced through a new constitution (1528) under biennial doges. Doria family: in 1270 Oberto Doria and Oberto Spinola '
            'inaugurated two-man governments as captains of the people. Boccanegra family: popular revolutions of 1257 and 1339.'),
    CATH=('catholic_encyclopedia_genoa', 'Catholic Encyclopedia (1909), "Genoa" (newadvent.org; read through a search extract, S264)', 'https://www.newadvent.org/cathen/06419a.htm',
          'Robert of Anjou (1318–1335) called in by the Guelphs; in 1353 Genoa chose Giovanni Visconti as its signore; in the fifteenth century Genoa called on outsiders '
          'to rule her and rebelled against them (1396–1409 France; 1409–1413 Teodoro of Montferrat; …).'),
    BR_ANC=('britannica_ancona', 'Encyclopaedia Britannica, "Ancona" (britannica.com; read through a search extract, S264)', 'https://www.britannica.com/place/Ancona-Italy',
            'The seat of a Carolingian march, it eventually became a semi-independent republic under papal control; direct papal rule was established in 1532.'),
    NOLI_COM=('noli_comune', 'Comune di Noli, "Noli: libero comune, diocesi, repubblica" (municipal leaflet; read through a search extract, S264)', 'https://noli-api.municipiumapp.it/s3/4647/allegati/noli-libero-comune-diocesi-repubblica.pdf',
              'On 7 August 1192 at the canonry of San Paragorio the act of the commune\'s autonomy was signed; its rights were guaranteed under the direct protection of Genoa '
              'for more than six centuries until Napoleon; the diocese proclaimed on 26 October 1239 under the podestà Lamberto Cibo.'),
    NAPO=('napoleon_org_paoli', 'Fondation Napoléon, "Paoli, Pascal" (napoleon.org) and the Dictionary of National Biography, "Paoli, Pascal" (en.wikisource) (read through search extracts, S264)', 'https://www.napoleon.org/en/history-of-the-two-empires/biographies/paoli-pascal-philippe-antoine-also-known-as-pasquale-paoli/',
          'Paoli returned to Corsica on 29 April 1755 and was elected general-in-chief of the Corsican nation on 13 July (DNB: 25 July 1755, by the supreme council); '
          'independence was proclaimed and a republican constitution written; defeated at Ponte Nuovo (8 May 1769).'),
    BR_PAOLI=('britannica_paoli', 'Encyclopaedia Britannica, "Pasquale Paoli" and "Theodor, Baron Neuhof" (britannica.com; read through search extracts, S264)', 'https://www.britannica.com/biography/Pasquale-Paoli',
              'In 1755 Paoli returned to Corsica and, after overcoming the Genoese faction, was elected to executive power under a constitution more democratic than any other '
              'in Europe; fled to England after 1769. Neuhof: for a time (1736–43) the nominal king of Corsica under the style of Theodore I.'),
    ELLIOT=('tna_corsica_elliot', 'The National Archives (UK), Home Office: Corsica, Entry Books (Discovery C4256), and The London Gazette no. 13686 (1794) (read through search extracts, S264)', 'https://discovery.nationalarchives.gov.uk/details/r/C4256',
            'Sir Gilbert Elliot (later the 1st Earl of Minto) was Constitutional Viceroy of Corsica 1794–1796; the Gazette prints the Act of acceptance of the Corsican '
            'constitution by Elliot as His Majesty\'s commissary plenipotentiary (June 1794).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC_G = ';'.join((W, IT, WS_IT, BR_GEN))
SRC_N = ';'.join((W, IT, NOLI_COM))
SRC_A = ';'.join((W, IT, BR_ANC))
SRC_C = ';'.join((W, NAPO, BR_PAOLI))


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


# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-22)
def g_(x):
    return f'{float(x):g}'
d.add_term('titles', id='title.general_of_the_nation', en='General of the Nation', zh='民族将军',
           note_en='Generale della Nazione, the elected head of the Corsican Republic (Pasquale Paoli, 1755–1769)', note_zh='科西嘉共和国民选之首脑（帕斯夸莱·保利，1755—1769年）', gender='n', source=W)
d.add_term('languages', id='lang.corsican', en='Corsican', zh='科西嘉语', parent='lang.romance', level='language', iso639_3='cos', glottocode='cors1242', wikidata='Q33111',
           note_en='The Italo-Romance language of Corsica; Tuscan Italian was the written language of the Corsican Republic', note_zh='科西嘉之意大利—罗曼语；托斯卡纳意大利语为科西嘉共和国之书面语', source=W)
d.add_term('languages', id='lang.ligurian', en='Ligurian (Genoese)', zh='利古里亚语（热那亚语）', parent='lang.romance', level='language', iso639_3='lij', glottocode='ligu1248', wikidata='Q36106',
           note_en='The Romance language of Genoa and the Ligurian Riviera, spoken beside Latin and later Tuscan Italian in the Republic\'s records', note_zh='热那亚与利古里亚沿岸之罗曼语，与拉丁语及后来之托斯卡纳意大利语并见于共和国文书', source=W)
d.add_term('ethnic_groups', id='eth.corsican', en='Corsican', zh='科西嘉', parent='eth.romance_peoples', level='people', wikidata='Q509590',
           note_en='The people of Corsica', note_zh='科西嘉岛之民族', source=W)
d.add_term('places', id='place.corte', en='Corte', zh='科尔泰', note_en='Seat of Paoli\'s government and university (1755–1769) and of the Anglo-Corsican parliament (1794)',
           note_zh='保利政府与大学之所在（1755—1769年）及英国—科西嘉议会之所在（1794年）', modern_en='Corte, Haute-Corse', modern_zh='上科西嘉省科尔泰', country='FRA',
           lat=g_('42.3064'), lon=g_('9.1514'), wikidata='Q213555', source=W)

# ------------------------------------------------------------------ 1. polities and spans
d.set_polity(GEN, source=SRC_G, enwiki='Republic of Genoa', wikidata='Q174306', present_day_codes='ITA;FRA;MCO;GRC;TUR;UKR;CYP;TUN', founder_en='', founder_zh='')
d.set_polity(NOL, source=SRC_N, enwiki='Republic of Noli', wikidata='Q3933247', founder_en='', founder_zh='')
d.set_polity(ANC, source=SRC_A, enwiki='Republic of Ancona', wikidata='Q1627613', founder_en='', founder_zh='')

# Genoa: the legacy eight spans re-cut (D1 a, D2 a; WorldStatesmen and itwiki for the dates)
d.add_gap(GEN, last_year=1311, resume_year=1313, source=SRC_G, reason_en='Genoa gave the lordship to Henry VII for twenty years (1311); his vicars governed until his death (August 1313) (D1 a)')
d.add_gap(GEN, last_year=1318, resume_year=1335, source=SRC_G + ';' + CATH, reason_en='the Guelphs gave the lordship to Robert of Naples and the pope (27 July 1318); Angevin vicars to December 1334 (D1 a)')
SP = sorted(d.spans(GEN), key=lambda s: int(s['start']))
assert [(s['start'], s['end']) for s in SP] == [('1099', '1311'), ('1313', '1318'), ('1335', '1353'), ('1356', '1396'), ('1413', '1421'), ('1436', '1458'),
                                                ('1461', '1463'), ('1477', '1488'), ('1512', '1515'), ('1522', '1797')], [(s['start'], s['end']) for s in SP]
d.set_span(GEN, 6, start=1435, source=SRC_G)
d.set_span(GEN, 7, end=1464, source=SRC_G)
d.set_span(GEN, 8, start=1478, source=SRC_G)
d.set_span(GEN, 10, end=1527, source=SRC_G, drop_phases=True)
d.add_span(GEN, start=1528, end=1797, source=SRC_G, phase=dict(name_en='Andrea Doria\'s republic', name_zh='安德烈亚·多里亚之共和国'))
NOM_G = ('Nominal start: 958 (Berengar II\'s diploma confirmed the citizens of Genoa in their customs and lands, under the Obertenghi marquises).',
         '名义起始：958年（贝伦加尔二世之特许状确认热那亚市民之习惯与土地，时仍属奥贝尔腾吉边疆伯）。')
GN = [  # (span_no, start, end, certainty, note_en, note_zh)
    (1, 1099, 1311, C,
     TAG[0] + 'The commune of Genoa, counted from the Compagna Communis (1099), the sworn association of the citizens and the lords of the valleys that elected annual '
     'consuls (Britannica: "before 1100" the compagna generated the independent commune; S250 R1 b, F2(b) maritime republics). Podestà from 1191, a captain of the people '
     '(Guglielmo Boccanegra) 1257–1262, the Doria–Spinola diarchies from 1270. The span breaks when Genoa gave the lordship to Henry VII (1311; D1 a). ' + NOM_G[0],
     TAG[1] + '热那亚公社，自同盟会（Compagna Communis，1099年）起算，此为市民与山谷领主之宣誓联合，岁选执政官（不列颠百科：“1100年以前”同盟会造就独立公社；S250 R1 b，'
     'F2(b)海上共和国）。1191年起设督政官，1257—1262年有人民长官（古列尔莫·博卡内格拉），1270年起为多里亚—斯皮诺拉二头统治。热那亚以领主权授予亨利七世（1311年）时中断（D1 a）。' + NOM_G[1]),
    (2, 1313, 1318, PR,
     'After a gap (1311–1313: the lordship of Henry VII and his vicars, Uguccione della Faggiuola among them), the commune returned to its podestà on the emperor\'s death '
     '(1313/1314; itwiki); the same commune and councils (§3.3). Guelph captains (Carlo Fieschi and Gaspare Grimaldi, December 1317) fought the Ghibelline exiles. Ends when '
     'the Guelphs gave the lordship to Robert of Naples and the pope (27 July 1318).',
     '经中断（1311—1313年：亨利七世及其代理人之领主统治，乌古乔内·德拉法焦拉在其中）后，皇帝卒时（1313/1314年；意大利文维基）公社复归其督政官；同一公社与议会（§3.3）。'
     '归尔甫派长官（卡洛·菲耶斯基与加斯帕雷·格里马尔迪，1317年12月）与吉伯林派流亡者交战。归尔甫派以领主权授予那不勒斯之罗伯特与教宗（1318年7月27日）而止。'),
    (3, 1335, 1353, C,
     'After a gap (1318–1335: the lordship of Robert of Naples and the pope, governed by Angevin vicars until 3 December 1334; WorldStatesmen, Catholic Encyclopedia), '
     'the Ghibellines Raffaele Doria and Galeotto Spinola took power as captains of the people (1335) and the commune\'s order returned (§3.3: 17 years). A popular rising '
     'made Simone Boccanegra the first doge for life (23 September 1339). Ends when Genoa submitted to Giovanni Visconti, archbishop and lord of Milan (9 October 1353).',
     '经中断（1318—1335年：那不勒斯之罗伯特与教宗之领主统治，由安茹代理人治理至1334年12月3日；WorldStatesmen，天主教百科）后，吉伯林派拉法埃莱·多里亚与加莱奥托·斯皮诺拉'
     '以人民长官执政（1335年），公社秩序恢复（§3.3：17年）。平民起事推西莫内·博卡内格拉为首任终身总督（1339年9月23日）。1353年10月9日臣服米兰大主教兼领主乔万尼·维斯孔蒂而止。'),
    (4, 1356, 1396, C,
     'After a gap (1353–1356: the lordship of the Visconti and their governors), the rising of 14 November 1356 restored Simone Boccanegra as doge (§3.3). The War of Chioggia '
     '(1378–1381) and the factional dogeships of the Adorno, Fregoso, Guarco and Montaldo follow. Ends when Antoniotto Adorno gave the lordship to Charles VI of France '
     '(27 November 1396).',
     '经中断（1353—1356年：维斯孔蒂家族及其总督之领主统治）后，1356年11月14日起事复立西莫内·博卡内格拉为总督（§3.3）。其后为基奥贾战争（1378—1381年）与阿多尔诺、'
     '弗雷戈索、瓜尔科、蒙塔尔多诸家派系之总督。1396年11月27日安东尼奥托·阿多尔诺以领主权授予法王查理六世而止。'),
    (5, 1413, 1421, C,
     'After a gap (1396–1413: the French governors, Boucicaut among them, to 1409, then Theodore II of Montferrat as captain to 22 March 1413), the commune elected eight '
     'rectors and Giorgio Adorno as doge (27 March 1413; §3.3: 17 years). Ends when Tomaso di Campofregoso gave Genoa to Filippo Maria Visconti (November 1421).',
     '经中断（1396—1413年：至1409年为法国总督，布西科在其中，继以蒙费拉之狄奥多尔二世为长官至1413年3月22日）后，公社选八长官并推乔治·阿多尔诺为总督（1413年3月27日；'
     '§3.3：17年）。1421年11月托马索·迪坎波弗雷戈索以热那亚归附菲利波·马里亚·维斯孔蒂而止。'),
    (6, 1435, 1458, C,
     'After a gap (1421–1435: Filippo Maria Visconti\'s lordship and governors), the Genoese rose on 27 December 1435 and set up eight captains of liberty, then doges from '
     'March 1436 (§3.3: 14 years; WorldStatesmen and itwiki: the Milanese lordship ended 27 December 1435; Britannica: Milanese overlordship 1421–35; the legacy 1436). Ends '
     'when Pietro di Campofregoso gave Genoa to Charles VII of France (1458).',
     '经中断（1421—1435年：菲利波·马里亚·维斯孔蒂之领主统治与总督）后，热那亚人于1435年12月27日起事，设八名自由长官，1436年3月起复立总督（§3.3：14年；WorldStatesmen'
     '与意大利文维基：米兰领主统治止于1435年12月27日；不列颠百科：米兰宗主1421—35年；旧数据作1436年）。1458年彼得罗·迪坎波弗雷戈索以热那亚归法王查理七世而止。'),
    (7, 1461, 1464, C,
     'After a gap (1458–1461: John of Anjou and the French governors), the Genoese rose with Milanese help (9 March 1461) and restored the dogeship (§3.3). Ends when '
     'Francesco Sforza took the lordship (19 April 1464; WorldStatesmen and itwiki; the legacy 1463).',
     '经中断（1458—1461年：安茹之约翰与法国总督）后，热那亚人得米兰之助起事（1461年3月9日），恢复总督职（§3.3）。1464年4月19日弗朗切斯科·斯福尔扎取得领主权而止'
     '（WorldStatesmen与意大利文维基；旧数据作1463年）。'),
    (8, 1478, 1488, C,
     'After a gap (1464–1478: the Sforza lordship; Prospero Adorno governed for Milan from April 1477), the revolt of July 1478 drove out the Milanese and Prospero Adorno '
     'was acclaimed doge (17 August 1478), then Battista Fregoso (25 November 1478) (§3.3: 14 years; WorldStatesmen; the legacy 1477). Ends when Paolo Fregoso gave Genoa to '
     'the Sforza (WorldStatesmen: Milanese lordship from 23 August 1487; he governed for Milan from January 1488).',
     '经中断（1464—1478年：斯福尔扎家族之领主统治；1477年4月起普罗斯佩罗·阿多尔诺为米兰治理）后，1478年7月起事逐米兰人，普罗斯佩罗·阿多尔诺被拥为总督（1478年8月17日），'
     '继以巴蒂斯塔·弗雷戈索（1478年11月25日）（§3.3：14年；WorldStatesmen；旧数据作1477年）。保罗·弗雷戈索以热那亚归斯福尔扎家族而止（WorldStatesmen：1487年8月23日起'
     '属米兰领主；1488年1月起彼为米兰治理）。'),
    (9, 1512, 1515, C,
     'After a gap (1488–1512: the Sforza to 1499, then Louis XII\'s governors; Paolo da Novi\'s popular dogeship lasted seventeen days in April 1507), Giano di Campofregoso was '
     'elected doge with the Holy League\'s backing (29 June 1512) (§3.3: 24 years). Ends when Ottaviano Fregoso submitted to Francis I and became his governor (7 September 1515).',
     '经中断（1488—1512年：至1499年为斯福尔扎家族，继以路易十二之总督；1507年4月保罗·达诺维之平民总督仅十七日）后，贾诺·迪坎波弗雷戈索得神圣同盟支持当选总督（1512年6月29日）'
     '（§3.3：24年）。1515年9月7日奥塔维亚诺·弗雷戈索臣服弗朗索瓦一世并为其总督而止。'),
    (10, 1522, 1527, PR,
     'After a gap (1515–1522: Ottaviano Fregoso as French governor), the Spanish and imperial army took and sacked Genoa (30 May 1522) and Antoniotto II Adorno, of the house '
     'that had given four doges, was elected doge (2 June 1522) (§3.3; a Genoese chosen with foreign backing, as in 1461). Ends when the French, with Andrea Doria\'s galleys, '
     'took Genoa and made Teodoro Trivulzio governor (August 1527; D2 a).',
     '经中断（1515—1522年：奥塔维亚诺·弗雷戈索为法国总督）后，西班牙与帝国军攻取并洗劫热那亚（1522年5月30日），曾出四任总督之家族之安东尼奥托二世·阿多尔诺当选总督'
     '（1522年6月2日）（§3.3；与1461年同为外援支持下推选之热那亚人）。1527年8月法军借安德烈亚·多里亚之桨帆船取热那亚，以特奥多罗·特里武尔齐奥为总督而止（D2 a）。'),
    (11, 1528, 1797, C,
     'After a gap (1527–1528: Teodoro Trivulzio as French governor, about thirteen months; D2 a), Andrea Doria went over to Charles V and freed the city (12 September 1528); '
     'twelve reformers gave the republic a new constitution with biennial doges and the Great and Minor Councils (12 October 1528; Britannica). The constitution of 1576, '
     'the bombardment of 1684 and the Austrian occupation of September–December 1746 (under a year, §3.3a) are phases. Ends with the French occupation and the provisional '
     'government (14 June 1797); the Ligurian Republic is recorded (X1024).',
     '经中断（1527—1528年：特奥多罗·特里武尔齐奥为法国总督，约十三个月；D2 a）后，安德烈亚·多里亚转投查理五世并解放该城（1528年9月12日）；十二名改革者予共和国以新宪法，'
     '设两年任期之总督及大小议会（1528年10月12日；不列颠百科）。1576年宪法、1684年炮击与1746年9—12月奥地利占领（不足一年，§3.3a）为诸阶段。1797年6月14日法国占领、设临时政府而止；'
     '利古里亚共和国另有记录（X1024）。')]
for no, s_, e_, cert, nen, nzh in GN:
    sp = next(x for x in d.spans(GEN) if x['span_no'] == str(no))
    assert (int(sp['start']), int(sp['end'])) == (s_, e_), (no, sp['start'], sp['end'])
    d.set_span(GEN, no, start_precision=X, end_precision=X, certainty=cert, source=SRC_G + (';' + CATH if no in (3, 5) else ''), note_en=nen, note_zh=nzh)

# Noli (D4 a)
d.set_span(NOL, 1, start=1192, end=1797, start_precision=X, end_precision=X, certainty=DI, source=SRC_N,
           note_en=TAG[0] + 'The commune of Noli, from the act of 7 August 1192 by which Henry II del Carretto sold the castle of Segno and his lordly rights to the citizens '
           '(Comune di Noli; Henry VI\'s diploma of 1196 separated Noli from Finale), with a podestà, the consuls and the council of heads of household. Its alliance with '
           'Genoa against Savona and Finale (1202) is described as a protectorate, but the documents show a relationship between equals (enwiki, itwiki); Noli kept its '
           'statutes, its own podestà and its wars with Savona and Finale (the sack of Spotorno, 1227): kept under D4 a with V3 marked disputed (S250 R1 b: on the canonical '
           'list of the maritime republics). Ends when the Ligurian Republic absorbed it (2 December 1797).',
           note_zh=TAG[1] + '诺利公社，自1192年8月7日恩里科二世·德尔卡雷托将塞尼奥城堡及其领主权利售予市民之文书起算（诺利市政府；亨利六世1196年之特许状使诺利脱离菲纳莱），'
           '设督政官、执政官与户主会议。其与热那亚结盟以抗萨沃纳与菲纳莱（1202年）常被称为保护关系，然文书显示双方平等（英文维基、意大利文维基）；诺利保有其法规、自选之督政官'
           '及与萨沃纳、菲纳莱之战（劫掠斯波托尔诺，1227年）：依D4 a保留，V3标为有争议（S250 R1 b：列于海上共和国之通行名单）。1797年12月2日并入利古里亚共和国而止。')

# Ancona (D5 a, D6 a)
d.set_span(ANC, 1, start=1137, end=1532, start_precision=X, end_precision=X, certainty=PR, source=SRC_A)
d.add_gap(ANC, last_year=1348, resume_year=1383, source=SRC_A, reason_en='the Malatesta took the city (1348); from 1355 direct papal rule under Albornoz\'s fortress until the citizens destroyed it (1383) (D6 a: a dependency gap)')
NOM_A = ('Nominal start: 11th century (documents of the early 11th century show the city\'s de facto liberty beside the imperial marquis and the claims of the Church; itwiki).',
         '名义起始：11世纪（11世纪初之文献显示该城于帝国边疆伯与教会主张之旁已享事实上之自由；意大利文维基）。')
d.set_span(ANC, 1, start_precision=X, end_precision=X, certainty=PR, source=SRC_A,
           note_en=TAG[0] + 'The commune of Ancona under the high sovereignty of the papacy (Britannica: a semi-independent republic under papal control), counted from its '
           'resistance to Lothair II\'s siege (1137), the first datable war of its own, then Frederick I\'s sieges of 1167 and 1173 (D5 a; enwiki\'s bracketed 1198 kept as '
           'D5 b). Governed by six elders (anziani) of the three terzieri, with its own coinage (the agontano) and maritime statutes; allied with Ragusa from 1199 (S250 R1 b, F2(b) '
           'maritime republics). The span breaks when the Malatesta took the city (1348). ' + NOM_A[0],
           note_zh=TAG[1] + '奉教宗最高主权之安科纳公社（不列颠百科：教宗控制下之半独立共和国），自其抵御洛泰尔二世之围（1137年）起算，此为可确定年代之首次自主战争，继有腓特烈一世'
           '1167年与1173年之围（D5 a；英文维基括注之1198年作为D5 b）。由三区所选六长老（anziani）治理，有自铸货币（阿贡塔诺）与海事法规；1199年起与拉古萨结盟（S250 R1 b，F2(b)'
           '海上共和国）。马拉泰斯塔家族取该城（1348年）时中断。' + NOM_A[1])
d.set_span(ANC, 2, start_precision=X, end_precision=X, certainty=PR, source=SRC_A,
           note_en='After a dependency gap (1348–1383: the Malatesta lordship (1348–1355), then direct papal rule under Cardinal Albornoz\'s fortress and the rectors of the March '
           '(1355–1383), while the commune\'s councils kept their internal government and concluded the treaty of 1366 with Venice on free navigation; D6 a), the citizens '
           'besieged and razed the fortress (1383) and the republic of the anziani returned (§3.3a dependency gap; under D6 b a new polity). Eugene IV recognised it as the '
           'Respublica Anconitana (2 September 1443). Ends when Clement VII\'s troops occupied the city and imposed direct papal rule (19 September 1532).',
           note_zh='经依附中断（1348—1383年：马拉泰斯塔家族之领主统治（1348—1355年），继以阿尔沃诺斯枢机之堡垒与马尔凯长官下之教宗直辖（1355—1383年），其间公社议会保有内政，'
           '并于1366年与威尼斯缔结自由航行之约；D6 a）后，市民围攻并夷平该堡（1383年），长老共和国恢复（§3.3a依附中断；依D6 b则为新政体）。尤金四世承认其为“安科纳共和国”'
           '（1443年9月2日）。1532年9月19日克雷芒七世之军占领该城、实行教宗直辖而止。')

# ------------------------------------------------------------------ 1b. add: the Corsican Republic (screening C099)
CR = d.add_polity(fields=dict(name_en='Corsican Republic', name_zh='科西嘉共和国', region_id=SE, present_day_codes='FRA', evidence_tier='A', wikidata='Q71234',
                              enwiki='Corsican Republic', founder_en='Pasquale Paoli', founder_zh='帕斯夸莱·保利'),
                  spans=[dict(start=1755, end=1769, start_precision=X, end_precision=X, certainty=C, source=SRC_C,
                              note_en=TAG[0] + 'Added (screening C099): Pasquale Paoli was elected General of the Nation (13/25 July 1755) and the Consulta of Corte adopted the '
                              'constitution (18 November 1755), which proclaimed Corsica sovereign and independent of Genoa; the republic held the island except a few coastal towns '
                              'for fourteen years, with its own diet, army, courts, coinage (Murato, 1761) and university (Corte, 1765), and was recognised by the Bey of Tunis. '
                              'Genoa sold its rights to France (Treaty of Versailles, 15 May 1768); ends with the defeat at Ponte Novu (8–9 May 1769) and Paoli\'s exile (June 1769). '
                              'Evidence tier A (I4 v1.24). Nominal start: 1735 (the insurgents\' consulta at Corte declared the island independent of Genoa; Theodore\'s kingdom of 1736 is recorded).',
                              note_zh=TAG[1] + '新增（筛选C099）：帕斯夸莱·保利当选民族将军（1755年7月13/25日），科尔泰会议通过宪法（1755年11月18日），宣告科西嘉为主权国家、独立于热那亚；共和国据有全岛'
                              '（少数沿海城镇除外）十四年，有自己之议会、军队、法院、货币（穆拉托，1761年）与大学（科尔泰，1765年），并获突尼斯贝伊承认。热那亚将其权利售予法国（《凡尔赛条约》，'
                              '1768年5月15日）；1769年5月8—9日败于蓬泰诺武、保利流亡（1769年6月）而止。证据等级A（I4 v1.24）。名义起始：1735年（起事者于科尔泰之会议宣布该岛脱离热那亚独立；'
                              '1736年狄奥多尔之王国另有记录）。')],
                  phases=[P(1755, 1769, 'Paoli\'s republic', '保利之共和国',
                            'From Paoli\'s election (1755): the constitution, the war against the Genoese strongholds, the capture of Capraia (1767), the French war after the Treaty of Versailles (1768), until Ponte Novu (1769).',
                            '自保利当选（1755年）起：宪法、对热那亚据点之战、攻取卡普拉亚（1767年）、《凡尔赛条约》（1768年）后对法战争，至蓬泰诺武（1769年）止。')],
                  ratings={}, source=SRC_C, reason_en='S264: the Corsican Republic (1755–1769), screening C099')

# ------------------------------------------------------------------ 2. re-phasing (§1a; Ph2 at changes of government and span, Ph3 and Ph4 elsewhere)
PH = {}
PH[GEN] = d.rephase(GEN, [
    P(1099, 1191, 'The Compagna and the consuls', '同盟会与执政官',
      'From the Compagna Communis (1099): consuls elected yearly, the crusader quarters in the Levant, Almería and Tortosa (1147–1148), the Riviera granted by Frederick I (1162), until the first podestà (1191).',
      '自同盟会（1099年）起：岁选执政官，黎凡特之十字军商区，阿尔梅里亚与托尔托萨（1147—1148年），腓特烈一世授予之沿海地区（1162年），至首任督政官（1191年）止。'),
    P(1191, 1257, 'The podestà', '督政官时期',
      'From the first podestà (1191; Ph2 a: an annual foreign magistrate in place of the consuls): wars with Pisa over Sardinia and Corsica, the Guelph regime, until the popular rising that made Guglielmo Boccanegra captain (1257).',
      '自首任督政官（1191年；Ph2 a：以外来年任长官代执政官）起：与比萨争撒丁与科西嘉之战，归尔甫派政权，至平民起事推古列尔莫·博卡内格拉为长官（1257年）止。'),
    P(1257, 1270, 'Boccanegra and the Treaty of Nymphaeum', '博卡内格拉与尼姆菲昂条约',
      'From Boccanegra\'s captaincy (1257; Ph2 a): the Treaty of Nymphaeum with Michael VIII (1261), the War of Saint Sabas, the Guelph restoration (1262), until the diarchy (1270).',
      '自博卡内格拉任长官（1257年；Ph2 a）起：与米海尔八世之尼姆菲昂条约（1261年），圣萨巴斯战争，归尔甫派复辟（1262年），至二头统治（1270年）止。'),
    P(1270, 1311, 'The Doria–Spinola diarchies', '多里亚—斯皮诺拉二头统治',
      'From the captaincy of Oberto Doria and Oberto Spinola (28 October 1270; Ph2 a): Caffa and the Black Sea, Meloria (1284), Curzola (1298), until the lordship of Henry VII (1311).',
      '自奥贝托·多里亚与奥贝托·斯皮诺拉任长官（1270年10月28日；Ph2 a）起：卡法与黑海，梅洛里亚（1284年），库尔佐拉（1298年），至亨利七世之领主统治（1311年）止。'),
    P(1313, 1318, 'Between the lordships', '两领主统治之间',
      'From the death of Henry VII (1313): podestà again, the war of the Guelph city against the Ghibelline exiles, until the Angevin lordship (1318).',
      '自亨利七世卒（1313年）起：复设督政官，归尔甫派城市与吉伯林派流亡者之战，至安茹领主统治（1318年）止。'),
    P(1335, 1353, 'The captains and the first doges', '人民长官与首批总督',
      'From the Doria–Spinola captaincy (1335): the popular revolution that made Simone Boccanegra doge for life (1339), the Black Death, Corsica annexed (1347), until the defeat at Alghero and the submission to Giovanni Visconti (1353).',
      '自多里亚—斯皮诺拉任长官（1335年）起：平民革命推西莫内·博卡内格拉为终身总督（1339年），黑死病，吞并科西嘉（1347年），至阿尔盖罗之败与臣服乔万尼·维斯孔蒂（1353年）止。'),
    P(1356, 1396, 'Boccanegra restored and Chioggia', '博卡内格拉复位与基奥贾',
      'From the rising of 1356: Boccanegra\'s second dogeship, Famagusta (1373), the War of Chioggia (1378–1381), the Adorno and Fregoso doges, until the French lordship (1396).',
      '自1356年起事起：博卡内格拉第二次任总督，法马古斯塔（1373年），基奥贾战争（1378—1381年），阿多尔诺与弗雷戈索诸总督，至法国领主统治（1396年）止。'),
    P(1413, 1421, 'Giorgio Adorno and Tomaso Fregoso', '乔治·阿多尔诺与托马索·弗雷戈索',
      'From the restoration of March 1413: Giorgio Adorno, Barnaba Guano and Tomaso di Campofregoso, the Bank of Saint George (founded 1407) in its first years, until the submission to Milan (1421).',
      '自1413年3月恢复起：乔治·阿多尔诺、巴尔纳巴·瓜诺与托马索·迪坎波弗雷戈索，圣乔治银行（1407年创立）之初年，至臣服米兰（1421年）止。'),
    P(1435, 1458, 'The Adorno and Fregoso doges', '阿多尔诺与弗雷戈索诸总督',
      'From the rising of December 1435: the Fregoso dogeships, Raffaele Adorno, the loss of Pera after 1453, the Bank of Saint George taking over Corsica and the eastern colonies (1453), until the French lordship (1458).',
      '自1435年12月起事起：弗雷戈索家族诸总督，拉法埃莱·阿多尔诺，1453年后失佩拉，圣乔治银行接管科西嘉与东方殖民地（1453年），至法国领主统治（1458年）止。'),
    P(1461, 1464, 'The rising of 1461', '1461年起事',
      'From the rising of March 1461: Prospero Adorno, Spinetta, Lodovico and Paolo Fregoso, until Francesco Sforza\'s lordship (1464).',
      '自1461年3月起事起：普罗斯佩罗·阿多尔诺、斯皮内塔、洛多维科与保罗·弗雷戈索，至弗朗切斯科·斯福尔扎之领主统治（1464年）止。'),
    P(1478, 1488, 'Battista and Paolo Fregoso', '巴蒂斯塔与保罗·弗雷戈索',
      'From the revolt of July 1478: Prospero Adorno, Battista Fregoso and Cardinal Paolo Fregoso, the war over Sarzana (1484–1487), until the submission to the Sforza (1488).',
      '自1478年7月起事起：普罗斯佩罗·阿多尔诺、巴蒂斯塔·弗雷戈索与保罗·弗雷戈索枢机，萨尔扎纳之战（1484—1487年），至臣服斯福尔扎家族（1488年）止。'),
    P(1512, 1515, 'Giano and Ottaviano Fregoso', '贾诺与奥塔维亚诺·弗雷戈索',
      'From Giano di Campofregoso\'s election (1512): the French counterattack of 1513, Ottaviano Fregoso, until his submission to Francis I (1515).',
      '自贾诺·迪坎波弗雷戈索当选（1512年）起：1513年法军反攻，奥塔维亚诺·弗雷戈索，至其臣服弗朗索瓦一世（1515年）止。'),
    P(1522, 1527, 'Antoniotto II Adorno', '安东尼奥托二世·阿多尔诺',
      'From the imperial capture and sack of Genoa (May 1522): the last doge for life, under imperial protection, until the French capture (1527).',
      '自帝国军攻取并洗劫热那亚（1522年5月）起：末任终身总督，受帝国保护，至法军攻取（1527年）止。'),
    P(1528, 1576, 'Andrea Doria\'s republic', '安德烈亚·多里亚之共和国',
      'From Andrea Doria\'s liberation and the constitution of October 1528: the alliance with Charles V, the Fieschi conspiracy (1547), the French and Corsican war of 1553–1559, the loss of Chios (1566), until the civil war of 1575 and the new laws of Casale (1576).',
      '自安德烈亚·多里亚解放该城与1528年10月之宪法起：与查理五世结盟，菲耶斯基阴谋（1547年），1553—1559年法国与科西嘉之战，失希俄斯（1566年），至1575年内战与卡萨莱新法（1576年）止。'),
    P(1576, 1684, 'The age of the Genoese bankers', '热那亚银行家之时代',
      'From the constitution of 1576 (Ph3): the "age of the Genoese" in Spanish finance, the Savoyard war of 1625, the plague of 1656–1657, until the French bombardment (1684).',
      '自1576年宪法（Ph3）起：西班牙财政中之“热那亚人时代”，1625年萨伏依之战，1656—1657年瘟疫，至法国炮击（1684年）止。'),
    P(1684, 1746, 'After the bombardment', '炮击之后',
      'From the French bombardment (May 1684; Ph3): the doge\'s submission at Versailles (1685), Finale bought (1713), the Corsican revolts from 1729, until the Austrian occupation (1746).',
      '自法国炮击（1684年5月；Ph3）起：总督于凡尔赛请罪（1685年），购得菲纳莱（1713年），1729年起之科西嘉起事，至奥地利占领（1746年）止。'),
    P(1746, 1797, 'From the Balilla revolt to the end', '自巴利拉起义至终结',
      'From the Austrian occupation and the popular revolt that expelled it (September–December 1746; Ph3): the siege of 1747, Paoli\'s Corsica, the sale of Corsica to France (1768), neutrality, until the French occupation (1797).',
      '自奥地利占领及驱逐其军之平民起义（1746年9—12月；Ph3）起：1747年之围，保利之科西嘉，科西嘉售予法国（1768年），中立，至法国占领（1797年）止。')],
    source=SRC_G, reason='S264: Genoa re-phased (D1 a, D2 a)')
PH[NOL] = d.rephase(NOL, [
    P(1192, 1239, 'Foundation and the Genoese alliance', '建立与热那亚同盟',
      'From the act of 7 August 1192: Henry VI\'s diploma (1196), the alliance with Genoa (1202), the wars with Savona and Finale, until the diocese (1239).',
      '自1192年8月7日之文书起：亨利六世之特许状（1196年），与热那亚结盟（1202年），与萨沃纳及菲纳莱之战，至设教区（1239年）止。'),
    P(1239, 1396, 'The seat of a diocese', '教区所在',
      'From the diocese proclaimed on 26 October 1239 (Ph3): the statutes, Noli\'s ship for Louis IX\'s crusade to Tunis (1270), until Genoa passed under French lordship (1396).',
      '自1239年10月26日宣布设教区（Ph3）起：法规，诺利之船载路易九世赴突尼斯十字军（1270年），至热那亚归法国领主统治（1396年）止。',
      long_=('no datable turning point between the diocese and the change of Noli\'s protector', '自设教区至诺利保护者更迭之间无可确定年代之转折')),
    P(1396, 1528, 'Under changing protectors', '保护者更迭之下',
      'From Genoa\'s submission to Charles VI (1396; Ph3: Noli\'s protector under foreign lords): the harbour too small for larger ships, fishing in place of trade, until Andrea Doria\'s republic (1528).',
      '自热那亚臣服查理六世（1396年；Ph3：诺利之保护者受外来领主统治）起：港口不足以容大船，以渔代商，至安德烈亚·多里亚之共和国（1528年）止。'),
    P(1528, 1672, 'Under Doria\'s Genoa', '多里亚之热那亚庇护下',
      'From Genoa\'s new constitution (1528; Ph3): the cathedral moved within the walls (1572), raids by Spanish and Savoyard troops, until the plot to give Noli to Savoy (1672).',
      '自热那亚新宪法（1528年；Ph3）起：主教座堂迁入城墙内（1572年），西班牙与萨伏依军之侵扰，至谋以诺利献萨伏依之阴谋（1672年）止。'),
    P(1672, 1797, 'The last century', '最后一百年',
      'From the conspiracy of 1672 (Ph3): the council of the forty and the magistracy of the eight (constitution of 1745), until the Ligurian Republic (1797).',
      '自1672年阴谋（Ph3）起：四十人议会与八人执政团（1745年之体制），至利古里亚共和国（1797年）止。')],
    source=SRC_N, reason='S264: Noli re-phased (D4 a)')
PH[ANC] = d.rephase(ANC, [
    P(1137, 1173, 'The commune against the emperors', '公社抗皇帝',
      'From the resistance to Lothair II (1137): the Byzantine alliance under Manuel I, Frederick I\'s first siege (1167), until the great siege of 1173.',
      '自抵御洛泰尔二世（1137年）起：曼努埃尔一世治下与拜占庭结盟，腓特烈一世首次围城（1167年），至1173年大围城止。'),
    P(1173, 1281, 'After the siege of 1173', '1173年围城之后',
      'From the siege by Christian of Mainz and the Venetian fleet (1173; Ph3): Byzantine trading rights, the alliance with Ragusa (1199), the wars with Venice (1229, 1257, 1273–1277), until the Treaty of Ravenna (1281).',
      '自美因茨之克里斯蒂安与威尼斯舰队围城（1173年；Ph3）起：拜占庭贸易特权，与拉古萨结盟（1199年），与威尼斯诸战（1229、1257、1273—1277年），至《拉文纳条约》（1281年）止。'),
    P(1281, 1348, 'From the Treaty of Ravenna', '自《拉文纳条约》起',
      'From the Treaty of Ravenna (1281; Ph3: navigation conceded to Venice): the fondachi of Constantinople and Alexandria, the treaty of 1345, until the Malatesta took the city after the plague and fire (1348).',
      '自《拉文纳条约》（1281年；Ph3：航行权让与威尼斯）起：君士坦丁堡与亚历山大之商站，1345年条约，至瘟疫与大火后马拉泰斯塔家族取城（1348年）止。'),
    P(1383, 1443, 'The restored republic', '复兴之共和国',
      'From the destruction of Albornoz\'s fortress (1383): Galeazzo Malatesta\'s assault repelled (1413), the war with Venice (1428), until Eugene IV\'s recognition of the Respublica Anconitana (1443).',
      '自摧毁阿尔沃诺斯之堡垒（1383年）起：击退加莱亚佐·马拉泰斯塔之攻（1413年），与威尼斯之战（1428年），至尤金四世承认安科纳共和国（1443年）止。'),
    P(1443, 1532, 'The Respublica Anconitana', '安科纳共和国',
      'From the recognition of 2 September 1443 (Ph3): the golden age of trade, Cyriac of Ancona and the Adriatic Renaissance, Pius II\'s crusade (1464), the Greek and Levantine merchants, until the papal occupation (1532).',
      '自1443年9月2日之承认（Ph3）起：贸易黄金时代，安科纳之奇里亚科与亚得里亚文艺复兴，庇护二世之十字军（1464年），希腊与黎凡特商人，至教宗占领（1532年）止。')],
    source=SRC_A, reason='S264: Ancona re-phased (D5 a, D6 a)')
for pid_ in (GEN, NOL, ANC, CR):
    PH[pid_] = [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: the 183 legacy doge rows checked; rows added and deleted (a source on every row)
LEG = sorted(d.rulers(GEN), key=lambda r: (int(r['start']), r['ruler_id']))
assert len(LEG) == 183, len(LEG)
# Before 1528: dates from itwiki "Dogi della Repubblica di Genova" and WorldStatesmen (days), enwiki "Doge of Genoa" for the years
PRE = {
    'R008267': ('23 Sep 1339 – 23 Dec 1344', '1339年9月23日—1344年12月23日', {}, 'acclaimed in the popular revolution; forced to resign (Britannica: the revolution of 1339)'),
    'R008268': ('25 Dec 1344 – 6 Jan 1350', '1344年12月25日—1350年1月6日', {}, 'died in office'),
    'R008269': ('9 Jan 1350 – 8 Oct 1353', '1350年1月9日—1353年10月8日', {}, 'left when Genoa submitted to Giovanni Visconti'),
    'R008270': ('15 Nov 1356 – March 1363', '1356年11月15日—1363年3月', {}, 'restored by the rising of 14 November 1356; died, perhaps poisoned (14 March 1363)'),
    'R008271': ('14 Mar 1363 – 13 Aug 1370', '1363年3月14日—1370年8月13日', {}, ''),
    'R008272': ('13 Aug 1370 – 17 Jun 1378', '1370年8月13日—1378年6月17日', {}, ''),
    'R008273': ('17 Jun 1378', '1378年6月17日', {}, 'renounced the same evening'),
    'R008274': ('17 Jun 1378 – 7 Apr 1383', '1378年6月17日—1383年4月7日', {}, 'Nicolò Guarco; the War of Chioggia'),
    'R008276': ('7 Apr 1383', '1383年4月7日', {}, 'deposed the same day'),
    'R008277': ('7 Apr 1383 – 14 Jun 1384', '1383年4月7日—1384年6月14日', {}, 'died in office'),
    'R008278': ('15 Jun 1384 – 3 Aug 1390', '1384年6月15日—1390年8月3日', {}, 'second dogeship'),
    'R008279': ('3 Aug 1390 – 6 Apr 1391', '1390年8月3日—1391年4月6日', {}, 'son of Domenico Fregoso'),
    'R008280': ('6 Apr 1391 – 16 Jun 1392', '1391年4月6日—1392年6月16日', {}, 'third dogeship'),
    'R008281': ('16 Jun 1392 – 15 Jul 1393', '1392年6月16日—1393年7月15日', {}, 'Antonio Montaldo, son of Leonardo'),
    'R008282': ('15 Jul 1393', '1393年7月15日', {}, 'self-proclaimed, gave way the same evening'),
    'R008283': ('15–16 Jul 1393', '1393年7月15—16日', {}, ''),
    'R008284': ('16 Jul – 30 Aug 1393', '1393年7月16日—8月30日', {}, ''),
    'R008285': ('30 Aug 1393 – 24 May 1394', '1393年8月30日—1394年5月24日', {}, 'second dogeship'),
    'R008286': ('24 May – 17 Aug 1394', '1394年5月24日—8月17日', {}, ''),
    'R008287': ('17/27 Aug – 3 Sep 1394', '1394年8月17/27日—9月3日', {}, ''),
    'R008288': ('3 Sep 1394 – 27 Nov 1396', '1394年9月3日—1396年11月27日', {}, 'gave the lordship to Charles VI and stayed as his first governor'),
    'R008289': ('27 Mar 1413 – 23 Mar 1415', '1413年3月27日—1415年3月23日', {}, ''),
    'R008290': ('29 Mar – 3 Jul 1415', '1415年3月29日—7月3日', {}, 'WorldStatesmen: Barnaba Guarco'),
    'R008291': ('4 Jul 1415 – 2 Nov 1421', '1415年7月4日—1421年11月2日', {}, 'gave Genoa to Filippo Maria Visconti'),
    'R008292': ('28 Mar – 3 Apr 1436', '1436年3月28日—4月3日', {}, ''),
    'R008293': ('3 Apr 1436 – 24 Mar 1437', '1436年4月3日—1437年3月24日', {}, 'second dogeship; ousted for a day by his brother Battista'),
    'R008294': ('24 Mar 1437 – 18 Dec 1442', '1437年3月24日—1442年12月18日', {}, 'third dogeship'),
    'R008295': ('28 Jan 1443 – 4 Jan 1447', '1443年1月28日—1447年1月4日', {}, ''),
    'R008296': ('4–30 Jan 1447', '1447年1月4—30日', {}, ''),
    'R008297': ('30 Jan 1447 – 16 Dec 1448', '1447年1月30日—1448年12月16日', {}, 'died in office'),
    'R008298': ('16 Dec 1448 – 4 Sep 1450', '1448年12月16日—1450年9月4日', {}, ''),
    'R008299': ('8 Sep 1450 – 1458', '1450年9月8日—1458年', {}, 'gave Genoa to Charles VII (WorldStatesmen: to 11 May 1458; itwiki: January 1458)'),
    'R008300': ('12 Mar – 3/17 Jul 1461', '1461年3月12日—7月3/17日', {}, 'fled Genoa'),
    'R008301': ('3/18 – 14/24 Jul 1461', '1461年7月3/18日—7月14/24日', {}, ''),
    'R008302': ('24/25 Jul 1461 – 14 May 1462', '1461年7月24/25日—1462年5月14日', {}, 'second dogeship'),
    'R008303': ('14–31 May 1462', '1462年5月14—31日', {}, 'Paolo Fregoso, archbishop of Genoa'),
    'R008304': ('8 Jun 1462 – 9 Jan 1463', '1462年6月8日—1463年1月9日', dict(end=1463), 'third dogeship (enwiki: one day, 8 June 1462; itwiki and WorldStatesmen: to January 1463)'),
    'R008305': ('8 Jan 1463 – 19 Apr 1464', '1463年1月8日—1464年4月19日', dict(start=1463, end=1464), 'second dogeship, until Francesco Sforza\'s lordship (enwiki: 9 June 1462 – late 1463)'),
    'R008306': ('17 Aug – 25 Nov 1478', '1478年8月17日—11月25日', dict(start=1478, end=1478), 'acclaimed after the revolt against Milan; with Lodovico Fregoso from 23 October (WorldStatesmen, itwiki; enwiki and the legacy row: 1477)'),
    'R008307': ('25/26 Nov 1478 – 25 Nov 1483', '1478年11月25/26日—1483年11月25日', {}, 'Battista II Fregoso; deposed by his uncle Paolo'),
    'R008308': ('25 Nov 1483 – 1487/1488', '1483年11月25日—1487/1488年', {}, 'third dogeship; gave Genoa to the Sforza (WorldStatesmen: Milanese lordship from 23 August 1487; itwiki: doge to 6 January 1488) and governed for Milan'),
    'R008310': ('29 Jun 1512 – 25 May 1513', '1512年6月29日—1513年5月25日', {}, 'Giano II di Campofregoso'),
    'R008311': ('18/20 Jun 1513 – 7 Sep 1515', '1513年6月18/20日—1515年9月7日', {}, 'submitted to Francis I and governed for France to 1522'),
    'R008312': ('31 May/2 Jun 1522 – Aug 1527', '1522年5月31日/6月2日—1527年8月', {}, 'the last doge for life, under imperial protection'),
}
PRE_ZH = {'acclaimed in the popular revolution; forced to resign (Britannica: the revolution of 1339)': '于平民革命中被拥立；被迫辞职（不列颠百科：1339年革命）',
          'died in office': '卒于任上', 'left when Genoa submitted to Giovanni Visconti': '热那亚臣服乔万尼·维斯孔蒂时离城',
          'restored by the rising of 14 November 1356; died, perhaps poisoned (14 March 1363)': '1356年11月14日起事复位；卒，或遭毒杀（1363年3月14日）',
          'renounced the same evening': '当晚辞职', 'Nicolò Guarco; the War of Chioggia': '尼科洛·瓜尔科；基奥贾战争', 'deposed the same day': '当日被废',
          'second dogeship': '第二次任总督', 'son of Domenico Fregoso': '多梅尼科·弗雷戈索之子', 'third dogeship': '第三次任总督',
          'Antonio Montaldo, son of Leonardo': '即安东尼奥·蒙塔尔多，莱奥纳尔多之子', 'self-proclaimed, gave way the same evening': '自立，当晚让位',
          'gave the lordship to Charles VI and stayed as his first governor': '以领主权授予查理六世，并任其首任总督', 'WorldStatesmen: Barnaba Guarco': 'WorldStatesmen作巴尔纳巴·瓜尔科',
          'gave Genoa to Filippo Maria Visconti': '以热那亚归附菲利波·马里亚·维斯孔蒂', 'second dogeship; ousted for a day by his brother Battista': '第二次任总督；曾为其弟巴蒂斯塔逐下一日',
          'gave Genoa to Charles VII (WorldStatesmen: to 11 May 1458; itwiki: January 1458)': '以热那亚归查理七世（WorldStatesmen：至1458年5月11日；意大利文维基：1458年1月）',
          'fled Genoa': '逃离热那亚', 'Paolo Fregoso, archbishop of Genoa': '保罗·弗雷戈索，热那亚大主教',
          'third dogeship (enwiki: one day, 8 June 1462; itwiki and WorldStatesmen: to January 1463)': '第三次任总督（英文维基：仅1462年6月8日一日；意大利文维基与WorldStatesmen：至1463年1月）',
          'second dogeship, until Francesco Sforza\'s lordship (enwiki: 9 June 1462 – late 1463)': '第二次任总督，至弗朗切斯科·斯福尔扎之领主统治（英文维基：1462年6月9日—1463年末）',
          'acclaimed after the revolt against Milan; with Lodovico Fregoso from 23 October (WorldStatesmen, itwiki; enwiki and the legacy row: 1477)': '反米兰起事后被拥立；10月23日起与洛多维科·弗雷戈索共掌（WorldStatesmen、意大利文维基；英文维基与旧数据作1477年）',
          'Battista II Fregoso; deposed by his uncle Paolo': '即巴蒂斯塔二世·弗雷戈索；为其叔保罗所废',
          'third dogeship; gave Genoa to the Sforza (WorldStatesmen: Milanese lordship from 23 August 1487; itwiki: doge to 6 January 1488) and governed for Milan': '第三次任总督；以热那亚归斯福尔扎家族（WorldStatesmen：1487年8月23日起属米兰领主；意大利文维基：任总督至1488年1月6日），并为米兰治理',
          'Giano II di Campofregoso': '即贾诺二世·迪坎波弗雷戈索', 'submitted to Francis I and governed for France to 1522': '臣服弗朗索瓦一世，并为法国治理至1522年',
          'the last doge for life, under imperial protection': '末任终身总督，受帝国保护', '': ''}
# From 1528: the enwiki table (research/doges_enwiki_1528.txt), checked against itwiki and WorldStatesmen
EN28 = [l.split(' ~ ') for l in '''12 October 1528 ~ 4 January 1531 ~ Oberto Cattaneo Lazzari
4 January 1531 ~ 4 January 1533 ~ Battista Spinola
4 January 1533 ~ 4 January 1535 ~ Battista Lomellini
4 January 1535 ~ 4 January 1537 ~ Cristoforo Grimaldi Rosso
4 January 1537 ~ 4 January 1539 ~ Giovanni Battista Doria
4 January 1539 ~ 4 January 1541 ~ Giannandrea Giustiniani Longo
4 January 1541 ~ 4 January 1543 ~ Leonardo Cattaneo della Volta
4 January 1543 ~ 4 January 1545 ~ Andrea Centurione Pietrasanta
4 January 1545 ~ 4 January 1547 ~ Giovanni Battista De Fornari
4 January 1547 ~ 4 January 1549 ~ Benedetto Gentile Pevere
4 January 1549 ~ 4 January 1551 ~ Gaspare Grimaldi Bracelli
4 January 1551 ~ 4 January 1553 ~ Luca Spinola
4 January 1553 ~ 4 January 1555 ~ Giacomo Promontorio
4 January 1555 ~ 4 January 1557 ~ Agostino Pinelli Ardimenti
4 January 1557 ~ 3 December 1558 ~ Pietro Giovanni Chiavica Cibo
4 January 1559 ~ 4 January 1561 ~ Girolamo Vivaldi
4 January 1561 ~ 27 September 1561 ~ Paolo Battista Giudice Calvi
4 October 1561 ~ 4 October 1563 ~ Giovanni Battista Cicala Zoagli
7 October 1563 ~ 7 October 1565 ~ Giovanni Battista Lercari
11 October 1565 ~ 11 October 1567 ~ Ottavio Gentile Oderico
15 October 1567 ~ 3 October 1569 ~ Simone Spinola
6 October 1569 ~ 6 October 1571 ~ Paolo Giustiniani Moneglia
10 October 1571 ~ 10 October 1573 ~ Giannotto Lomellini
16 October 1573 ~ 17 October 1575 ~ Giacomo Grimaldi Durazzo
17 October 1575 ~ 17 October 1577 ~ Prospero Centurione Fattinanti
19 October 1577 ~ 19 October 1579 ~ Giovanni Battista Gentile Pignolo
20 October 1579 ~ 20 October 1581 ~ Nicolò Doria
21 October 1581 ~ 21 October 1583 ~ Gerolamo De Franchi Toso
4 November 1583 ~ 4 November 1585 ~ Gerolamo Chiavari
8 November 1585 ~ 13 November 1587 ~ Ambrogio Di Negro
14 November 1587 ~ 14 November 1589 ~ Davide Vacca
20 November 1589 ~ 15 November 1591 ~ Battista Negrone
27 November 1591 ~ 26 November 1593 ~ Giovanni Agostino Giustiniani Campi
27 November 1593 ~ 26 November 1595 ~ Antonio Grimaldi Cebà
5 December 1595 ~ 4 December 1597 ~ Matteo Senarega
7 December 1597 ~ 15 February 1599 ~ Lazzaro Grimaldi Cebà
22 February 1599 ~ 21 February 1601 ~ Lorenzo Sauli
24 February 1601 ~ 25 February 1603 ~ Agostino Doria
26 February 1603 ~ 27 February 1605 ~ Pietro De Franchi Sacco
1 March 1605 ~ 2 March 1607 ~ Luca Grimaldi De Castro
3 March 1607 ~ 17 March 1607 ~ Silvestro Invrea
22 March 1607 ~ 23 March 1609 ~ Gerolamo Assereto
1 April 1609 ~ 2 April 1611 ~ Agostino Pinelli Luciani
6 April 1611 ~ 6 April 1613 ~ Alessandro Giustiniani Longo
21 April 1613 ~ 21 April 1615 ~ Tomaso Spinola
25 April 1615 ~ 25 April 1617 ~ Bernardo Clavarezza
25 April 1617 ~ 29 April 1619 ~ Giovanni Giacomo Imperiale Tartaro
2 May 1619 ~ 2 May 1621 ~ Pietro Durazzo
4 May 1621 ~ 12 June 1621 ~ Ambrogio Doria
22 June 1621 ~ 22 June 1623 ~ Giorgio Centurione
25 June 1623 ~ 16 June 1625 ~ Federico De Franchi Toso
16 June 1625 ~ 25 June 1627 ~ Giacomo Lomellini
28 June 1627 ~ 28 June 1629 ~ Giovanni Luca Chiavari
26 June 1629 ~ 26 June 1631 ~ Andrea Spinola
30 June 1631 ~ 30 June 1633 ~ Leonardo Della Torre
5 July 1633 ~ 5 July 1635 ~ Giovanni Stefano Doria
11 July 1635 ~ 11 July 1637 ~ Giovanni Francesco I Brignole Sale
13 July 1637 ~ 13 July 1639 ~ Agostino Pallavicini
28 July 1639 ~ 28 July 1641 ~ Giovanni Battista Durazzo
14 August 1641 ~ 19 June 1642 ~ Giovanni Agostino De Marini
4 July 1642 ~ 4 July 1644 ~ Giovanni Battista Lercari
21 July 1644 ~ 21 July 1646 ~ Luca Giustiniani
24 July 1646 ~ 24 July 1648 ~ Giovanni Battista Lomellini
1 August 1648 ~ 1 August 1650 ~ Giacomo De Franchi Toso
23 August 1650 ~ 23 August 1652 ~ Agostino Centurione
8 September 1652 ~ 8 September 1654 ~ Gerolamo De Franchi Toso
9 October 1654 ~ 9 October 1656 ~ Alessandro Spinola
12 October 1656 ~ 12 October 1658 ~ Giulio Sauli
15 October 1658 ~ 15 October 1660 ~ Giovanni Battista Centurione
28 October 1660 ~ 22 March 1661 ~ Gian Bernardo Frugoni
28 March 1661 ~ 29 March 1663 ~ Antoniotto Invrea
13 April 1663 ~ 12 April 1665 ~ Stefano De Mari
18 April 1665 ~ 18 April 1667 ~ Cesare Durazzo
10 May 1667 ~ 10 May 1669 ~ Cesare Gentile
18 June 1669 ~ 18 June 1671 ~ Francesco Garbarino
27 June 1671 ~ 27 June 1673 ~ Alessandro Grimaldi
5 July 1673 ~ 4 July 1675 ~ Agostino Saluzzo
11 July 1675 ~ 11 July 1677 ~ Antonio Da Passano
16 July 1677 ~ 16 July 1679 ~ Giannettino Odone
29 July 1679 ~ 29 July 1681 ~ Agostino Spinola
13 August 1681 ~ 13 August 1683 ~ Luca Maria Invrea
18 August 1683 ~ 18 August 1685 ~ Francesco Maria Imperiale Lercari
23 August 1685 ~ 23 August 1687 ~ Pietro Durazzo
27 August 1687 ~ 27 August 1689 ~ Luca Spinola
31 August 1689 ~ 1 September 1691 ~ Oberto Della Torre
4 September 1691 ~ 5 September 1693 ~ Giovanni Battista Cattaneo Della Volta
9 September 1693 ~ 9 September 1695 ~ Francesco Invrea
16 September 1695 ~ 16 September 1697 ~ Bendinelli Negrone
19 September 1697 ~ 26 May 1699 ~ Francesco Maria Sauli
3 June 1699 ~ 3 June 1701 ~ Girolamo De Mari
7 June 1701 ~ 7 June 1703 ~ Federico De Franchi Toso
1 August 1703 ~ 1 August 1705 ~ Antonio Grimaldi
22 August 1705 ~ 22 August 1707 ~ Stefano Onorato Ferretti
9 September 1707 ~ 9 September 1709 ~ Domenico Maria De Mari
14 September 1709 ~ 14 September 1711 ~ Vincenzo Durazzo
22 September 1711 ~ 22 September 1713 ~ Francesco Maria Imperiale
22 September 1713 ~ 22 September 1715 ~ Giovanni Antonio Giustiniani
26 September 1715 ~ 26 September 1717 ~ Lorenzo Centurione
30 September 1717 ~ 30 September 1719 ~ Benedetto Viale
4 October 1719 ~ 4 October 1721 ~ Ambrogio Imperiale
8 October 1721 ~ 8 October 1723 ~ Cesare De Franchi Toso
13 October 1723 ~ 13 October 1725 ~ Domenico Negrone
18 January 1726 ~ 18 January 1728 ~ Gerolamo Veneroso
22 January 1728 ~ 22 January 1730 ~ Luca Grimaldi
20 January 1730 ~ 20 January 1732 ~ Francesco Maria Balbi
29 January 1732 ~ 29 January 1734 ~ Domenico Maria Spinola
3 February 1734 ~ 3 February 1736 ~ Stefano Durazzo
7 February 1736 ~ 7 February 1738 ~ Nicolò Cattaneo Della Volta
7 February 1738 ~ 7 February 1740 ~ Costantino Balbi
16 February 1740 ~ 16 February 1742 ~ Nicolò Spinola
20 February 1742 ~ 20 February 1744 ~ Domenico Canevaro
1 February 1744 ~ 1 February 1746 ~ Lorenzo De Mari
3 March 1746 ~ 3 March 1748 ~ Giovanni Francesco II Brignole Sale
6 March 1748 ~ 6 March 1750 ~ Cesare Cattaneo Della Volta
10 March 1750 ~ 10 March 1752 ~ Agostino Viale
28 March 1752 ~ 7 June 1752 ~ Stefano Lomellini
7 June 1752 ~ 7 June 1754 ~ Giovanni Battista Grimaldi
23 June 1754 ~ 23 June 1756 ~ Gian Giacomo Veneroso
22 June 1756 ~ 22 June 1758 ~ Giovanni Giacomo Grimaldi
22 August 1758 ~ 22 August 1760 ~ Matteo Franzoni
22 September 1760 ~ 10 September 1762 ~ Agostino Lomellini
25 November 1762 ~ 25 November 1764 ~ Rodolfo Emilio Brignole Sale
29 January 1765 ~ 29 January 1767 ~ Francesco Maria Della Rovere
3 February 1767 ~ 3 February 1769 ~ Marcello Durazzo
16 February 1769 ~ 26 January 1771 ~ Giovanni Battista Negrone
16 April 1771 ~ 21/23 December 1772 ~ Giovanni Battista Cambiaso
7 January 1773 ~ 12/19 January 1773 ~ Ferdinando Spinola
26 January 1773 ~ 26 January 1775 ~ Pier Francesco Grimaldi
31 January 1775 ~ 31 January 1777 ~ Brizio Giustiniani
4 February 1777 ~ 4 February 1779 ~ Giuseppe Lomellini
4 March 1779 ~ 4 March 1781 ~ Giacomo Maria Brignole
8 March 1781 ~ 8 March 1783 ~ Marco Antonio Gentile
6 May 1783 ~ 6 May 1785 ~ Giovanni Battista Ayroli
6 June 1785 ~ 6 June 1787 ~ Gian Carlo Pallavicino
4 July 1787 ~ 4 July 1789 ~ Raffaele Agostino De Ferrari
30 July 1789 ~ 30 July 1791 ~ Alerame Maria Pallavicini
3 September 1791 ~ 3 September 1793 ~ Michelangelo Cambiaso
16 September 1793 ~ 16 September 1795 ~ Giuseppe Maria Doria
17 November 1795 ~ 14 June 1797 ~ Giacomo Maria Brignole'''.split('\n')]
assert len(EN28) == 139, len(EN28)
EXTRA28 = {'Giovanni Battista Cambiaso': ('died in office (itwiki: 23 December 1772; WorldStatesmen: 21 December 1772; enwiki and the legacy row: to 1773)', '卒于任上（意大利文维基：1772年12月23日；WorldStatesmen：1772年12月21日；英文维基与旧数据作至1773年）'),
           'Domenico Negrone': ('itwiki and WorldStatesmen: to 13 October 1725 (the legacy row: 1726)', '意大利文维基与WorldStatesmen：至1725年10月13日（旧数据作1726年）'),
           'Rodolfo Emilio Brignole Sale': ('the legacy name "Rodolfo Giulio" corrected (itwiki, WorldStatesmen: Rodolfo Emilio Maria)', '旧数据之名“罗多尔福·朱利奥”已改正（意大利文维基、WorldStatesmen：罗多尔福·埃米利奥·马里亚）'),
           'Pier Francesco Grimaldi': ('the legacy name "Pier Franco" corrected (itwiki; WorldStatesmen: Alessandro Piero Francesco)', '旧数据之名“皮耶尔·弗兰科”已改正（意大利文维基；WorldStatesmen：亚历山德罗·皮耶罗·弗朗切斯科）'),
           'Giacomo Maria Brignole': ('the last doge; president of the provisional government after 14 June 1797', '末任总督；1797年6月14日后任临时政府主席'),
           'Nicolò Cattaneo Della Volta': ('the doges styled themselves kings of Corsica after Theodore\'s kingdom (1736)', '狄奥多尔之王国（1736年）后诸总督自称科西嘉国王')}
RENAME = {'R008434': ('Rodolfo Emilio Brignole Sale', '罗多尔福·埃米利奥·布里尼奥莱·萨莱'), 'R008439': ('Pier Francesco Grimaldi', '皮耶尔·弗朗切斯科·格里马尔迪')}
CORR28 = {'R008414': dict(end=1725), 'R008438': dict(end=1772)}
N_SET, N_ADD = 0, 0
yrs = lambda s: int(s.split()[-1].split('/')[-1])
pre = [r for r in LEG if int(r['start']) < 1528]
post = [r for r in LEG if int(r['start']) >= 1528]
assert len(pre) == 45 and len(post) == 138, (len(pre), len(post))
DEL = {'R008275': 'Antoniotto I Adorno "1383 (second reign)": in enwiki\'s list only; itwiki and WorldStatesmen pass from Nicolò Guarco (17 June 1378 – 7 April 1383) to Federico da Pagana and Leonardo Montaldo on 7 April 1383'}
for rid, why in DEL.items():
    d.delete_ruler(rid, reason=why, source=SRC_G)
for r in pre:
    if r['ruler_id'] in DEL:
        continue
    den, dzh, cor, cen = PRE[r['ruler_id']]
    s, e = int(cor.get('start', r['start'])), int(cor.get('end', r['end']))
    nen = f'itwiki "Dogi della Repubblica di Genova", WorldStatesmen and enwiki "Doge of Genoa": {den}' + (f'; {cen}' if cen else '')
    nzh = f'意大利文维基“热那亚共和国总督”、WorldStatesmen与英文维基“热那亚总督”：{dzh}' + (f'；{PRE_ZH[cen]}' if cen else '')
    d.set_ruler(r['ruler_id'], source=SRC_G, role=HOS, title_id=DOGE, start=str(s), end=str(e), start_precision=X, end_precision=X, is_acting=F,
                certainty=PR if r['ruler_id'] in ('R008299', 'R008304', 'R008305', 'R008308') else C, note_en=nen, note_zh=nzh)
    N_SET += 1
j = 0
for r in post:
    a, b, nm = EN28[j][:3]
    if nm == 'Ferdinando Spinola':
        d.add_ruler(GEN, source=SRC_G, role=HOS, title_id=DOGE, name_en='Ferdinando Spinola', name_zh='费尔迪南多·斯皮诺拉', start='1773', end='1773',
                    start_precision=X, end_precision=X, is_acting=F, certainty=C,
                    note_en='itwiki "Dogi della Repubblica di Genova" and WorldStatesmen: 7 January 1773 – 12/19 January 1773; elected after Cambiaso\'s death and renounced the office (not in the legacy data)',
                    note_zh='意大利文维基“热那亚共和国总督”与WorldStatesmen：1773年1月7日—1月12/19日；坎比亚索卒后当选，旋辞职（旧数据未录）')
        N_ADD += 1; j += 1; a, b, nm = EN28[j][:3]
    s, e = yrs(a), yrs(b)
    cor = CORR28.get(r['ruler_id'], {})
    assert (str(s), str(e)) == (str(cor.get('start', r['start'])), str(cor.get('end', r['end']))), (r['ruler_id'], r['name_en'], s, e, r['start'], r['end'])
    assert nm == r['name_en'] or r['ruler_id'] in RENAME, (r['ruler_id'], nm, r['name_en'])
    ex = EXTRA28.get(nm)
    nen = f'enwiki "Doge of Genoa", checked against itwiki and WorldStatesmen: {a} – {b}' + (f'; {ex[0]}' if ex else '')
    nzh = f'英文维基“热那亚总督”，经意大利文维基与WorldStatesmen核对：{a}—{b}' + (f'；{ex[1]}' if ex else '')
    f = dict(role=HOS, title_id=DOGE, start=str(s), end=str(e), start_precision=X, end_precision=X, is_acting=F, certainty=C, note_en=nen, note_zh=nzh)
    if r['ruler_id'] in RENAME:
        f.update(name_en=RENAME[r['ruler_id']][0], name_zh=RENAME[r['ruler_id']][1])
    d.set_ruler(r['ruler_id'], source=SRC_G, **f)
    N_SET += 1; j += 1
assert j == len(EN28), j
# Added before 1528: Battista Fregoso (1437) and the captains of the people (D3 a; itwiki "Podestà della Compagna Communis Ianuensis", Britannica, WorldStatesmen)
ADD = [
    (DOGE, HOS, 'Battista Fregoso', '巴蒂斯塔·弗雷戈索', 1437, 1437, C, '24 March 1437: seized the dogeship from his brother Tomaso for a day (itwiki: "golpista per un giorno"; WorldStatesmen; enwiki: a few hours)',
     '1437年3月24日：自其兄托马索手中夺总督职一日（意大利文维基：“一日政变者”；WorldStatesmen；英文维基：数小时）'),
    (CAPT, EFF, 'Guglielmo Boccanegra', '古列尔莫·博卡内格拉', 1257, 1262, C, 'the first captain of the people, raised by the popular rising of 1257; a real lordship with a council of 32 elders; overthrown by the Guelphs (1262) (Britannica: the revolution of 1257)',
     '首任人民长官，由1257年平民起事所推；实为领主统治，辅以三十二长老会议；为归尔甫派所推翻（1262年）（不列颠百科：1257年革命）'),
    (CAPT, EFF, 'Oberto Doria', '奥贝托·多里亚', 1270, 1285, DI, 'co-captain with Oberto Spinola from 28 October 1270 (Britannica: two-man governments with dictatorial powers); admiral at Meloria; renounced in 1285 (enwiki; the itwiki list: 1288)',
     '自1270年10月28日起与奥贝托·斯皮诺拉共任长官（不列颠百科：握独裁权之二人政府）；梅洛里亚海战之统帅；1285年辞去（英文维基；意大利文维基列表作1288年）'),
    (CAPT, EFF, 'Oberto Spinola', '奥贝托·斯皮诺拉', 1270, 1291, C, 'co-captain from 28 October 1270 until 1291, first with Oberto Doria, then with his son Corrado', '自1270年10月28日至1291年任共治长官，先与奥贝托·多里亚，后与其子科拉多'),
    (CAPT, EFF, 'Corrado Doria', '科拉多·多里亚', 1285, 1291, DI, 'succeeded his father Oberto as co-captain (enwiki: 1285; the itwiki list: 1288)', '继其父奥贝托为共治长官（英文维基：1285年；意大利文维基列表：1288年）'),
    (CAPT, EFF, 'Corrado Spinola', '科拉多·斯皮诺拉', 1296, 1299, PR, 'the third Doria–Spinola diarchy (itwiki list: 1296–1299; his son Opizzino\'s article: 1295–1299)', '第三次多里亚—斯皮诺拉二头统治（意大利文维基列表：1296—1299年；其子奥皮齐诺之条目：1295—1299年）'),
    (CAPT, EFF, 'Corrado Doria', '科拉多·多里亚', 1296, 1298, PR, 'second captaincy, with Corrado Spinola', '第二次任长官，与科拉多·斯皮诺拉共任'),
    (CAPT, EFF, 'Lamba Doria', '兰巴·多里亚', 1299, 1299, PR, 'succeeded Corrado Doria; the victor of Curzola (1298)', '继科拉多·多里亚；库尔佐拉之胜者（1298年）'),
    (CAPT, EFF, 'Opizzino Spinola', '奥皮齐诺·斯皮诺拉', 1306, 1309, PR, 'co-captain from 7 January 1306, sole "perpetual captain" in 1308, defeated at Sestri Ponente and banished (1309; the itwiki list: to 1310)',
     '自1306年1月7日起任共治长官，1308年自立为唯一“终身长官”，败于塞斯特里·波嫩特并被放逐（1309年；意大利文维基列表作至1310年）'),
    (CAPT, EFF, 'Bernabò Doria', '贝尔纳博·多里亚', 1306, 1308, PR, 'co-captain from 7 January 1306, imprisoned by Opizzino Spinola (1308; the itwiki list: to 1309)', '自1306年1月7日起任共治长官，为奥皮齐诺·斯皮诺拉所囚（1308年；意大利文维基列表作至1309年）'),
    (CAPT, EFF, 'Carlo Fieschi', '卡洛·菲耶斯基', 1317, 1318, C, 'Guelph co-captain, 10 December 1317 – 27 July 1318, against the Ghibelline exiles; then the lordship passed to Robert of Naples', '归尔甫派共治长官，1317年12月10日—1318年7月27日，抗吉伯林派流亡者；其后领主权归那不勒斯之罗伯特'),
    (CAPT, EFF, 'Gaspare Grimaldi', '加斯帕雷·格里马尔迪', 1317, 1318, C, 'Guelph co-captain with Carlo Fieschi; they ceded power to Robert of Naples (1318)', '与卡洛·菲耶斯基共任归尔甫派长官；二人将权力让与那不勒斯之罗伯特（1318年）'),
    (CAPT, EFF, 'Raffaele Doria', '拉法埃莱·多里亚', 1335, 1339, C, 'Ghibelline co-captain after the Angevin lordship, until the popular revolution of 1339 (itwiki list; enwiki infobox: Galeotto Spinola the last captain, 1335–1339)', '安茹领主统治后之吉伯林派共治长官，至1339年平民革命（意大利文维基列表；英文维基信息框：加莱奥托·斯皮诺拉为末任长官，1335—1339年）'),
    (CAPT, EFF, 'Galeotto Spinola', '加莱奥托·斯皮诺拉', 1335, 1339, C, 'co-captain with Raffaele Doria until the election of Simone Boccanegra (1339)', '与拉法埃莱·多里亚共任长官，至西莫内·博卡内格拉当选（1339年）')]
for title, role, en, zh, s, e, cert, cen, czh in ADD:
    src_ = 'itwiki "Podestà della Compagna Communis Ianuensis"' if title == CAPT else 'itwiki "Dogi della Repubblica di Genova" and WorldStatesmen'
    src_zh = '意大利文维基“热那亚公社督政官”' if title == CAPT else '意大利文维基“热那亚共和国总督”与WorldStatesmen'
    d.add_ruler(GEN, source=SRC_G, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=X, end_precision=X, is_acting=F,
                certainty=cert, note_en=f'{src_}: {s}–{e}; {cen}', note_zh=f'{src_zh}：{s}—{e}年；{czh}')
    N_ADD += 1
# The Corsican Republic
d.add_ruler(CR, source=SRC_C, role=HOS, title_id='title.general_of_the_nation', name_en='Pasquale Paoli', name_zh='帕斯夸莱·保利', start='1755', end='1769',
            start_precision=X, end_precision=X, is_acting=F, certainty=C,
            note_en='enwiki "Pasquale Paoli": General of Corsica 18 November 1755 – 9 May 1769; elected general-in-chief of the nation in July 1755 (napoleon.org: 13 July; DNB: 25 July); exiled to Britain after Ponte Novu',
            note_zh='英文维基“帕斯夸莱·保利”：科西嘉将军，1755年11月18日—1769年5月9日；1755年7月当选民族总将军（拿破仑基金会：7月13日；英国人物传记辞典：7月25日）；蓬泰诺武后流亡英国')
N_ADD += 1

# ------------------------------------------------------------------ 4. attributes (§7): the legacy undated rows replaced by dated rows
for p_ in (GEN, NOL, ANC):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == p_]:
        d.delete_attribute(p_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
GS = [(int(s['start']), int(s['end'])) for s in sorted(d.spans(GEN), key=lambda q: int(q['start']))]
assert len(GS) == 11, GS
for jj, (a_, b_) in enumerate(GS):
    pr = T if jj == 0 else F
    if a_ < 1528:
        A(GEN, 'language', 'lang.latin', 'official', a_, b_, 'Latin, the language of the commune\'s annals, laws and treaties', '拉丁语，公社编年史、法律与条约之语言', primary=pr, src=SRC_G)
    else:
        A(GEN, 'language', 'lang.italian', 'official', a_, b_, 'Tuscan Italian beside Latin in the acts of the republic', '托斯卡纳意大利语，与拉丁语并用于共和国文书', primary=F, src=SRC_G)
    A(GEN, 'language', 'lang.ligurian', 'majority', a_, b_, 'Ligurian (Genoese), the spoken language of the city and the Riviera', '利古里亚语（热那亚语），城市与沿岸之口语', cert=PR, primary=F, src=SRC_G)
    A(GEN, 'religion', 'rel.catholicism', 'official', a_, b_, 'Latin Christianity; the archbishopric of Genoa (1133)', '拉丁基督教；热那亚大主教区（1133年）', primary=pr, src=SRC_G)
    A(GEN, 'ethnic_group', 'eth.italian', 'ruling', a_, b_, 'The Genoese nobility and popolo (the Doria, Spinola, Fieschi, Grimaldi; the Adorno and Fregoso)', '热那亚贵族与平民（多里亚、斯皮诺拉、菲耶斯基、格里马尔迪；阿多尔诺与弗雷戈索）', primary=pr, src=SRC_G)
    A(GEN, 'capital', 'place.genoa', 'seat', a_, b_, 'Genoa', '热那亚', primary=pr, src=SRC_G)
    A(GEN, 'government_type', 'gov.rep.oligarchic', '', a_, b_,
      ('Consuls, then podestà and captains of the people' if b_ <= 1318 else 'Doges for life amid factions, with the Anziani and the councils' if a_ < 1528 else 'Biennial doges elected by the Great and Minor Councils (constitutions of 1528 and 1576)'),
      ('执政官，继以督政官与人民长官' if b_ <= 1318 else '派系中之终身总督，与长老会及诸议会' if a_ < 1528 else '大小议会选出之两年任期总督（1528年与1576年宪法）'), primary=pr, src=SRC_G)
for attr, v, ro, nen, nzh, ce in [('language', 'lang.latin', 'official', 'Latin, the language of the statutes', '拉丁语，法规之语言', C),
                                  ('language', 'lang.ligurian', 'majority', 'Ligurian, the spoken language', '利古里亚语，口语', PR),
                                  ('religion', 'rel.catholicism', 'official', 'Latin Christianity; the see of Noli from 1239', '拉丁基督教；1239年起之诺利主教座', C),
                                  ('ethnic_group', 'eth.italian', 'ruling', 'The citizens of Noli', '诺利市民', C),
                                  ('capital', 'place.noli', 'seat', 'Noli', '诺利', C),
                                  ('government_type', 'gov.rep.oligarchic', '', 'A podestà with the consuls and councils of heads of household; later the council of forty and the magistracy of the eight', '督政官与执政官及户主会议；后为四十人议会与八人执政团', C)]:
    A(NOL, attr, v, ro, 1192, 1797, nen, nzh, cert=ce, primary=F if v == 'lang.ligurian' else T, src=SRC_N)
AS = [(int(s['start']), int(s['end'])) for s in sorted(d.spans(ANC), key=lambda q: int(q['start']))]
for jj, (a_, b_) in enumerate(AS):
    pr = T if jj == 0 else F
    A(ANC, 'language', 'lang.latin', 'official', a_, b_, 'Latin, the language of the statutes of the sea and the customs', '拉丁语，海事与关税法规之语言', primary=pr, src=SRC_A)
    A(ANC, 'language', 'lang.italian', 'majority', a_, b_, 'The Marchigiano vernacular of central Italy', '意大利中部之马尔凯方言', cert=PR, primary=F, src=SRC_A)
    A(ANC, 'religion', 'rel.catholicism', 'official', a_, b_, 'Latin Christianity, with Greek, Armenian and Jewish communities', '拉丁基督教，兼有希腊、亚美尼亚与犹太社群', primary=pr, src=SRC_A)
    A(ANC, 'ethnic_group', 'eth.italian', 'ruling', a_, b_, 'The Anconitan nobles and merchants', '安科纳贵族与商人', primary=pr, src=SRC_A)
    A(ANC, 'capital', 'place.ancona', 'seat', a_, b_, 'Ancona', '安科纳', primary=pr, src=SRC_A)
    A(ANC, 'government_type', 'gov.rep.oligarchic', '', a_, b_, 'Six anziani elected by the three terzieri', '三区所选之六长老', primary=pr, src=SRC_A)
for attr, v, ro, nen, nzh, ce, pr in [('language', 'lang.italian', 'official', 'Italian, the language of the constitution of 1755 and of the university', '意大利语，1755年宪法与大学之语言', C, T),
                                      ('language', 'lang.corsican', 'majority', 'Corsican, the spoken language of the island', '科西嘉语，岛上之口语', C, F),
                                      ('religion', 'rel.catholicism', 'official', 'Latin Christianity; the clergy sat in the diet from 1763', '拉丁基督教；1763年起神职人员入议会', C, T),
                                      ('ethnic_group', 'eth.corsican', 'ruling', 'The Corsican notables of the consulta', '会议中之科西嘉显要', C, T),
                                      ('capital', 'place.corte', 'seat', 'Corte, seat of the government and the university', '科尔泰，政府与大学所在', C, T),
                                      ('government_type', 'gov.rep', '', 'A diet elected by the parishes and a council of state under the General of the Nation', '各堂区选出之议会与民族将军主持之国务会议', C, T)]:
    A(CR, attr, v, ro, 1755, 1769, nen, nzh, cert=ce, primary=pr, src=SRC_C)

# ------------------------------------------------------------------ 5. names, relations
d.add_name(GEN, 'official', 'Compagna Communis Ianuensis', '热那亚公社同盟会', source=SRC_G, note_en='The commune\'s official name from the 11th century until Andrea Doria\'s constitution (1528); years left empty because the name runs across the gaps (V10)', note_zh='自11世纪至安德烈亚·多里亚宪法（1528年）公社之正式名称；因跨越中断，年份留空（V10）')
d.add_name(ANC, 'official', 'Respublica Anconitana', '安科纳共和国', start=1443, end=1532, source=SRC_A, note_en='The name recognised by Eugene IV (1443); earlier the Communitas Anconitana', note_zh='尤金四世承认之名（1443年）；此前称“安科纳共同体”')
REL = [((GEN, HRE, 'split_from'), dict(start='1099', certainty=PR, source=SRC_G, note_en='The commune of the Compagna under the nominal overlordship of the emperor (I1)', note_zh='名义上奉皇帝宗主权之同盟会公社（I1）')),
       ((GEN, FR1, 'merged_into'), dict(start='1797', certainty=PR, source=SRC_G, note_en='Occupied by France; the provisional government and the Ligurian Republic (X1024) followed', note_zh='为法国所占领；其后为临时政府与利古里亚共和国（X1024）')),
       ((NOL, FR1, 'merged_into'), dict(start='1797', certainty=PR, source=SRC_N, note_en='Absorbed into the Ligurian Republic, a French client (X1024), on 2 December 1797', note_zh='1797年12月2日并入法国之附庸利古里亚共和国（X1024）')),
       ((ANC, HRE, 'split_from'), dict(start='1137', certainty=PR, source=SRC_A, note_en='The commune of the imperial march, under papal high sovereignty, withstood the emperors\' sieges (D5 a)', note_zh='帝国边区之公社，奉教宗最高主权，抵御诸帝之围（D5 a）')),
       ((ANC, PAP, 'merged_into'), dict(start='1532', certainty=C, source=SRC_A, note_en='Occupied by Clement VII\'s troops and placed under direct papal rule (19 September 1532)', note_zh='为克雷芒七世之军占领，归教宗直辖（1532年9月19日）')),
       ((CR, GEN, 'split_from'), dict(start='1755', certainty=C, source=SRC_C, note_en='The Corsican revolt against Genoa (from 1729) made a state under Paoli', note_zh='反热那亚之科西嘉起事（1729年起）于保利治下建国')),
       ((CR, FRA, 'merged_into'), dict(start='1769', certainty=C, source=SRC_C, note_en='Conquered by France after the Treaty of Versailles; a French province from 1770', note_zh='《凡尔赛条约》后为法国所征服；1770年起为法国行省'))]
for args, kw in REL:
    d.add_relation(*args, **kw)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs_, p, py, pen, pzh):
    return M(a, ay, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, pen, pzh, **G)
RG = 'Republic of Genoa'
LIG = ('Genoa and the Riviera', '热那亚与沿岸')
LC = ('Liguria with Corsica and the colonies', '利古里亚连同科西嘉与殖民地')
MEAS = {
  GEN: [MG(4.19, 1150, RG, '1099–1146', 0.2, 1150, *LIG), MG(5.85, 1220, RG, '1202–1249', 0.3, 1220, *LIG),
        MG(13.21, 1265, RG, '1260–1271', 0.35, 1265, 'Liguria and the first Corsican holdings', '利古里亚与最初之科西嘉属地'),
        MG(25.77, 1290, RG, '1285–1304', 0.5, 1290, 'Liguria, Corsica and the Sardinian holdings after Meloria', '梅洛里亚后之利古里亚、科西嘉与撒丁属地'),
        MG(28.15, 1315, RG, '1314–1351', 0.55, 1315, *LC), MG(28.15, 1345, RG, '1314–1351', 0.5, 1345, 'before the Black Death', '黑死病以前'),
        MG(23.13, 1370, RG, '1363–1374', 0.35, 1370, 'after the Black Death', '黑死病以后'),
        MG(25.25, 1418, RG, '1415–1421', 0.38, 1418, *LC), MG(14.79, 1445, RG, '1440–1449', 0.3, 1445, 'Liguria and the coastal towns of Corsica', '利古里亚与科西嘉沿海城镇'),
        MG(26.14, 1462, RG, '1453–1525', 0.4, 1462, 'with Corsica under the Bank of Saint George', '连同圣乔治银行治下之科西嘉'),
        MG(26.14, 1480, RG, '1453–1525', 0.42, 1480, 'with Corsica under the Bank of Saint George', '连同圣乔治银行治下之科西嘉'),
        MG(26.14, 1513, RG, '1453–1525', 0.45, 1513, *LC), MG(26.14, 1525, RG, '1453–1525', 0.46, 1525, *LC),
        MG(12.73, 1560, RG, '1547–1563', 0.5, 1560, 'during and after the French occupation of Corsica (1553–1559)', '法国占领科西嘉期间及其后（1553—1559年）'),
        MG(14.49, 1650, RG, '1645–1708', 0.55, 1650, 'Liguria and Corsica', '利古里亚与科西嘉'), MG(14.45, 1720, RG, '1709–1733', 0.56, 1720, 'Liguria, Finale and Corsica', '利古里亚、菲纳莱与科西嘉'),
        M(6, 1760, 'Liguria, Capraia and the Corsican coastal towns; estimate (Cliopatria still draws 14.31 with all Corsica, 1748–1793)', '利古里亚、卡普拉亚与科西嘉沿海城镇；估计（Cliopatria 1748—1793年仍绘含全科西嘉之14.31）',
          0.5, 1760, 'Liguria', '利古里亚')],
  NOL: [M(0.004, 1200, 'the town, Voze and Tosse, about 4 km² (itwiki)', '城镇及沃泽与托塞，约4平方公里（意大利文维基）', 0.0021, 1200, 'the town', '城镇'),
        M(0.004, 1300, 'about 4 km² with Bergeggi and Segno at its height', '极盛时连同贝尔杰吉与塞尼奥约4平方公里', 0.0025, 1300, 'the town', '城镇'),
        M(0.004, 1450, 'about 4 km²', '约4平方公里', 0.0019, 1450, 'a fishing town', '渔镇'),
        M(0.004, 1600, 'about 4 km²', '约4平方公里', 0.0017, 1600, 'the town and two villages', '城镇与两村'),
        M(0.004, 1745, 'about 4 km²', '约4平方公里', 0.0015, 1745, '1,534 inhabitants in the 18th century (itwiki)', '18世纪居民1534人（意大利文维基）')],
  ANC: [M(0.265, 1150, 'the city and its castles between the Esino and the Musone, about 265 km² (itwiki); Cliopatria draws no layer', '埃西诺河与穆索内河间之城市及诸堡，约265平方公里（意大利文维基）；Cliopatria无图层', 0.02, 1150, 'the city and contado', '城市与周边'),
        M(0.265, 1250, 'about 265 km²', '约265平方公里', 0.025, 1250, 'the city and contado', '城市与周边'),
        M(0.265, 1320, 'about 265 km²', '约265平方公里', 0.03, 1320, 'before the Black Death', '黑死病以前'),
        M(0.265, 1410, 'about 265 km²', '约265平方公里', 0.022, 1410, 'after the plagues', '诸次瘟疫以后'),
        M(0.265, 1490, 'about 265 km²', '约265平方公里', 0.028, 1490, 'the trading city of the golden age', '黄金时代之商业城市')],
  CR: [MG(11.22, 1760, 'Corsican Republic', '1757–1768', 0.13, 1760, 'most of Corsica', '科西嘉大部')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = (GEN, NOL, ANC, CR)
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

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Compagna Communis of Genoa', '热那亚同盟会之成立', 'evt.constitution', 1099, 1099, [(GEN, 'party', ST_)],
     'The citizens and the lords of the valleys swore the Compagna Communis and elected consuls (1099; the compagna is dated 1097 by WorldStatesmen; Britannica: before 1100).', '市民与山谷领主宣誓结成同盟会并选举执政官（1099年；WorldStatesmen作1097年；不列颠百科：1100年以前）。', {'source': SRC_G}),
    ('First podestà of Genoa', '热那亚首任督政官', 'evt.reform', 1191, 1191, [(GEN, 'party', PH_)],
     'Manegoldo del Tettuccio of Brescia was chosen as the first podestà, an annual foreign magistrate replacing the consuls (1191).', '布雷西亚之马内戈尔多·德尔泰图乔被选为首任督政官，以外来年任长官取代执政官（1191年）。', {'source': SRC_G}),
    ('Popular revolution of 1257 in Genoa', '1257年热那亚平民革命', 'evt.revolution', 1257, 1257, [(GEN, 'party', PH_)],
     'A rising against the old aristocracy made Guglielmo Boccanegra the first captain of the people with a council of 32 elders (1257; Britannica).', '反旧贵族之起事推古列尔莫·博卡内格拉为首任人民长官，辅以三十二长老会议（1257年；不列颠百科）。', {'source': SRC_G}),
    ('Treaty of Nymphaeum', '尼姆菲昂条约', 'evt.treaty', 1261, 1261, [(GEN, 'party', ''), (BYZ, 'party', '')],
     'Boccanegra and Michael VIII Palaiologos allied against Venice (13 March 1261); the Genoese gained free trade and quarters in the restored Byzantine Empire.', '博卡内格拉与米海尔八世·巴列奥略结盟抗威尼斯（1261年3月13日）；热那亚人于复国之拜占庭帝国获自由贸易与商区。', {'wikidata': 'Q2476810', 'source': SRC_G}),
    ('Diarchy of the two Obertos', '两奥贝托之二头统治', 'evt.coup', 1270, 1270, [(GEN, 'party', PH_)],
     'The Ghibelline Oberto Doria and Oberto Spinola seized power as joint captains of the people with dictatorial powers (28 October 1270; Britannica).', '吉伯林派奥贝托·多里亚与奥贝托·斯皮诺拉夺权，共任握独裁权之人民长官（1270年10月28日；不列颠百科）。', {'source': SRC_G}),
    ('Battle of Curzola', '库尔佐拉海战', 'evt.battle', 1298, 1298, [(GEN, 'party', ''), (VEN, 'party', '')],
     'Lamba Doria\'s fleet defeated the Venetians off Curzola (Korčula) (September 1298).', '兰巴·多里亚之舰队于库尔佐拉（科尔丘拉）外海击败威尼斯人（1298年9月）。', {'wikidata': 'Q2139987', 'source': SRC_G}),
    ('Henry VII\'s lordship of Genoa', '亨利七世之热那亚领主统治', 'evt.annexation', 1311, 1311, [(GEN, 'affected', EN_), (HRE, 'party', '')],
     'Genoa gave the lordship to Henry VII for twenty years (1311); his vicars governed until his death in August 1313 (D1 a).', '热那亚以二十年领主权授予亨利七世（1311年）；其代理人治理至其1313年8月卒（D1 a）。', {'certainty': PR, 'source': SRC_G}),
    ('Restoration of the commune of Genoa (1313)', '热那亚公社之恢复（1313年）', 'evt.restoration', 1313, 1313, [(GEN, 'party', ST_)],
     'After the death of Henry VII the commune returned to its own podestà (1313/1314).', '亨利七世卒后公社复归其自己之督政官（1313/1314年）。', {'certainty': PR, 'source': SRC_G}),
    ('Angevin lordship of Genoa', '安茹之热那亚领主统治', 'evt.annexation', 1318, 1318, [(GEN, 'affected', EN_), (NAPA, 'party', '')],
     'Besieged by the Ghibelline exiles, the Guelphs gave the lordship to Robert of Naples and Pope John XXII (27 July 1318); Angevin vicars governed to December 1334 (D1 a).', '为吉伯林派流亡者所围，归尔甫派以领主权授予那不勒斯之罗伯特与教宗约翰二十二世（1318年7月27日）；安茹代理人治理至1334年12月（D1 a）。', {'source': SRC_G + ';' + CATH}),
    ('Doria–Spinola captaincy of 1335', '1335年多里亚—斯皮诺拉长官统治', 'evt.restoration', 1335, 1335, [(GEN, 'party', ST_)],
     'After the Angevin lordship the Ghibellines Raffaele Doria and Galeotto Spinola took power as captains of the people (1335).', '安茹领主统治后，吉伯林派拉法埃莱·多里亚与加莱奥托·斯皮诺拉以人民长官执政（1335年）。', {'source': SRC_G}),
    ('Election of the first doge of Genoa', '热那亚首任总督当选', 'evt.revolution', 1339, 1339, [(GEN, 'party', '')],
     'A popular rising acclaimed Simone Boccanegra doge for life (23 September 1339; Britannica: the revolution of 1339).', '平民起事拥立西莫内·博卡内格拉为终身总督（1339年9月23日；不列颠百科：1339年革命）。', {'source': SRC_G}),
    ('Submission of Genoa to Giovanni Visconti', '热那亚臣服乔万尼·维斯孔蒂', 'evt.annexation', 1353, 1353, [(GEN, 'affected', EN_)],
     'After the defeat at Alghero, Genoa gave the lordship to Giovanni Visconti, archbishop and lord of Milan (9 October 1353).', '阿尔盖罗之败后，热那亚以领主权授予米兰大主教兼领主乔万尼·维斯孔蒂（1353年10月9日）。', {'source': SRC_G + ';' + CATH}),
    ('Genoese rising of 1356', '1356年热那亚起事', 'evt.revolt', 1356, 1356, [(GEN, 'party', ST_)],
     'The anti-Visconti rising of 14 November 1356 restored Simone Boccanegra as doge.', '1356年11月14日反维斯孔蒂之起事复立西莫内·博卡内格拉为总督。', {'source': SRC_G}),
    ('Submission of Genoa to Charles VI', '热那亚臣服查理六世', 'evt.annexation', 1396, 1396, [(GEN, 'affected', EN_), (FRA, 'party', ''), (NOL, 'affected', PH_)],
     'Antoniotto Adorno made Charles VI of France lord and "defender of the commune" of Genoa (25 October / 27 November 1396).', '安东尼奥托·阿多尔诺立法王查理六世为热那亚领主与“公社保护者”（1396年10月25日/11月27日）。', {'source': SRC_G}),
    ('Restoration of the dogeship (1413)', '总督职之恢复（1413年）', 'evt.restoration', 1413, 1413, [(GEN, 'party', ST_)],
     'The Genoese expelled Theodore II of Montferrat\'s captaincy and elected Giorgio Adorno doge (27 March 1413).', '热那亚人逐蒙费拉之狄奥多尔二世之长官统治，推乔治·阿多尔诺为总督（1413年3月27日）。', {'source': SRC_G}),
    ('Submission of Genoa to Filippo Maria Visconti', '热那亚归附菲利波·马里亚·维斯孔蒂', 'evt.annexation', 1421, 1421, [(GEN, 'affected', EN_)],
     'Tomaso di Campofregoso gave up the dogeship and Genoa passed to the lordship of the duke of Milan (2 November 1421).', '托马索·迪坎波弗雷戈索弃总督职，热那亚归米兰公爵之领主统治（1421年11月2日）。', {'source': SRC_G}),
    ('Genoese rising of 1435', '1435年热那亚起事', 'evt.revolt', 1435, 1435, [(GEN, 'party', ST_)],
     'After the Genoese fleet\'s victory at Ponza, the city rose against the Milanese governor and set up eight captains of liberty (27 December 1435).', '热那亚舰队于蓬扎获胜后，该城起而反米兰总督，设八名自由长官（1435年12月27日）。', {'source': SRC_G}),
    ('Submission of Genoa to Charles VII', '热那亚臣服查理七世', 'evt.annexation', 1458, 1458, [(GEN, 'affected', EN_), (FRA, 'party', '')],
     'Threatened by Alfonso V, Pietro di Campofregoso gave Genoa to Charles VII; John of Anjou became governor of the Duchy of Genoa (1458).', '受阿方索五世威胁，彼得罗·迪坎波弗雷戈索以热那亚归查理七世；安茹之约翰为热那亚公国总督（1458年）。', {'source': SRC_G}),
    ('Genoese rising of 1461', '1461年热那亚起事', 'evt.revolt', 1461, 1461, [(GEN, 'party', ST_), (FRA, 'affected', '')],
     'With Milanese support the Genoese drove out the French (9 March 1461) and elected Prospero Adorno doge.', '热那亚人得米兰支持逐法国人（1461年3月9日），推普罗斯佩罗·阿多尔诺为总督。', {'source': SRC_G}),
    ('Sforza lordship of Genoa', '斯福尔扎之热那亚领主统治', 'evt.annexation', 1464, 1464, [(GEN, 'affected', EN_)],
     'Francesco Sforza took Genoa as a fief of the French crown (19 April 1464).', '弗朗切斯科·斯福尔扎以法国王室封地取热那亚（1464年4月19日）。', {'source': SRC_G}),
    ('Genoese revolt of 1478', '1478年热那亚起事', 'evt.revolt', 1478, 1478, [(GEN, 'party', ST_)],
     'The revolt of July 1478 drove out the Milanese; Prospero Adorno was acclaimed doge (17 August 1478).', '1478年7月起事逐米兰人；普罗斯佩罗·阿多尔诺被拥为总督（1478年8月17日）。', {'source': SRC_G}),
    ('Submission of Genoa to the Sforza (1487–1488)', '热那亚归附斯福尔扎家族（1487—1488年）', 'evt.annexation', 1487, 1488, [(GEN, 'affected', EN_)],
     'Paolo Fregoso placed Genoa under the duke of Milan (23 August 1487, WorldStatesmen) and governed for him from January 1488.', '保罗·弗雷戈索将热那亚置于米兰公爵之下（1487年8月23日，WorldStatesmen），1488年1月起为其治理。', {'certainty': PR, 'source': SRC_G}),
    ('Election of Giano di Campofregoso', '贾诺·迪坎波弗雷戈索当选', 'evt.restoration', 1512, 1512, [(GEN, 'party', ST_), (FRA, 'affected', '')],
     'With the Holy League driving the French from Italy, Giano di Campofregoso was elected doge (29 June 1512).', '神圣同盟逐法军出意大利之际，贾诺·迪坎波弗雷戈索当选总督（1512年6月29日）。', {'source': SRC_G}),
    ('French reconquest of Genoa (1515)', '法国复取热那亚（1515年）', 'evt.annexation', 1515, 1515, [(GEN, 'affected', EN_), (FRA, 'party', '')],
     'After Marignano, Ottaviano Fregoso submitted to Francis I and governed Genoa as his governor (7 September 1515).', '马里尼亚诺之役后，奥塔维亚诺·弗雷戈索臣服弗朗索瓦一世，以其总督身份治理热那亚（1515年9月7日）。', {'source': SRC_G}),
    ('Sack of Genoa (1522)', '热那亚之劫（1522年）', 'evt.siege', 1522, 1522, [(GEN, 'affected', ST_)],
     'The Spanish and imperial army took and sacked Genoa (30 May 1522); Antoniotto II Adorno was elected doge.', '西班牙与帝国军攻取并洗劫热那亚（1522年5月30日）；安东尼奥托二世·阿多尔诺当选总督。', {'source': SRC_G}),
    ('French capture of Genoa (1527)', '法国攻取热那亚（1527年）', 'evt.siege', 1527, 1527, [(GEN, 'affected', EN_), (FRA, 'party', '')],
     'French troops and Andrea Doria\'s galleys took Genoa; Teodoro Trivulzio governed for Francis I (August 1527 – September 1528; D2 a).', '法军与安德烈亚·多里亚之桨帆船取热那亚；特奥多罗·特里武尔齐奥为弗朗索瓦一世治理（1527年8月—1528年9月；D2 a）。', {'source': SRC_G}),
    ('Andrea Doria\'s constitution of 1528', '安德烈亚·多里亚之1528年宪法', 'evt.constitution', 1528, 1528, [(GEN, 'party', ST_), (NOL, 'affected', PH_)],
     'Andrea Doria freed Genoa for Charles V (12 September 1528); the twelve reformers\' constitution created biennial doges and the Great and Minor Councils (12 October 1528).', '安德烈亚·多里亚为查理五世解放热那亚（1528年9月12日）；十二改革者之宪法设两年任期总督及大小议会（1528年10月12日）。', {'source': SRC_G}),
    ('Genoese constitution of 1576', '1576年热那亚宪法', 'evt.constitution', 1576, 1576, [(GEN, 'party', PH_)],
     'After the civil war between the old and new nobility (1575), the laws of Casale, mediated by Spain, the emperor and the pope, reformed the constitution (10 March 1576).', '新旧贵族内战（1575年）后，经西班牙、皇帝与教宗调停之卡萨莱法改革宪法（1576年3月10日）。', {'source': SRC_G}),
    ('Bombardment of Genoa (1684)', '热那亚炮击（1684年）', 'evt.siege', 1684, 1684, [(GEN, 'affected', PH_), (FRA, 'party', '')],
     'A French fleet bombarded Genoa for its support of Spain (May 1684); the doge had to make submission at Versailles (1685).', '法国舰队因热那亚支持西班牙而炮击之（1684年5月）；总督被迫赴凡尔赛请罪（1685年）。', {'wikidata': 'Q2909600', 'source': SRC_G}),
    ('Austrian occupation and the Balilla revolt', '奥地利占领与巴利拉起义', 'evt.revolt', 1746, 1746, [(GEN, 'party', PH_), (AUS, 'affected', '')],
     'Genoa surrendered to the Austrians (6 September 1746); a popular revolt drove them out (5–10 December 1746).', '热那亚降于奥地利人（1746年9月6日）；平民起义将其逐出（1746年12月5—10日）。', {'source': SRC_G}),
    ('Theodore\'s Kingdom of Corsica', '狄奥多尔之科西嘉王国', 'evt.revolt', 1736, 1736, [(GEN, 'affected', '')],
     'Theodor von Neuhoff landed with Tunisian help (March 1736), was crowned king by the insurgents (15 April 1736) and left the island (11 November 1736) (X record, I3).', '狄奥多尔·冯·诺伊霍夫借突尼斯之助登陆（1736年3月），为起事者加冕为王（1736年4月15日），后离岛（1736年11月11日）（另有记录，I3）。', {'source': ';'.join((W, BR_PAOLI))}),
    ('Election of Pasquale Paoli', '帕斯夸莱·保利当选', 'evt.independence', 1755, 1755, [(CR, 'party', ST_), (GEN, 'affected', '')],
     'The Corsican insurgents elected Pasquale Paoli General of the Nation (July 1755); the constitution of 18 November 1755 proclaimed Corsica independent of Genoa.', '科西嘉起事者推帕斯夸莱·保利为民族将军（1755年7月）；1755年11月18日之宪法宣告科西嘉脱离热那亚独立。', {'source': SRC_C}),
    ('Treaty of Versailles (1768)', '凡尔赛条约（1768年）', 'evt.treaty', 1768, 1768, [(GEN, 'party', ''), (FRA, 'party', ''), (CR, 'affected', '')],
     'Genoa ceded its rights over Corsica to France against its debts (15 May 1768); France invaded the island.', '热那亚以其债务为价将科西嘉之权利让与法国（1768年5月15日）；法国入侵该岛。', {'wikidata': 'Q961673', 'source': SRC_C}),
    ('Battle of Ponte Novu', '蓬泰诺武战役', 'evt.battle', 1769, 1769, [(CR, 'party', EN_), (FRA, 'party', '')],
     'The Comte de Vaux defeated Paoli\'s army at Ponte Novu (8–9 May 1769); Paoli left for Britain (June 1769).', '沃伯爵于蓬泰诺武击败保利之军（1769年5月8—9日）；保利赴英国（1769年6月）。', {'wikidata': 'Q2342985', 'source': SRC_C}),
    ('Fall of the Republic of Genoa', '热那亚共和国之终结', 'evt.revolution', 1797, 1797, [(GEN, 'affected', EN_), (FR1, 'party', '')],
     'Under French pressure the doge and councils gave way to a provisional government (14 June 1797); the Ligurian Republic followed (X1024).', '在法国压力下，总督与诸议会让位于临时政府（1797年6月14日）；其后为利古里亚共和国（X1024）。', {'source': SRC_G}),
    ('Foundation of the commune of Noli', '诺利公社之建立', 'evt.independence', 1192, 1192, [(NOL, 'party', ST_)],
     'By the act signed at San Paragorio on 7 August 1192, Henry II del Carretto sold the castle of Segno and his lordly rights to the commune of Noli (Comune di Noli).', '依1192年8月7日于圣帕拉戈里奥签署之文书，恩里科二世·德尔卡雷托将塞尼奥城堡及其领主权利售予诺利公社（诺利市政府）。', {'source': SRC_N}),
    ('Alliance of Noli and Genoa', '诺利与热那亚之同盟', 'evt.treaty', 1202, 1202, [(NOL, 'party', ''), (GEN, 'party', '')],
     'Threatened by Savona and Finale, Noli allied with Genoa (1202): a protectorate in later accounts, a relationship between equals in the documents (D4 a).', '受萨沃纳与菲纳莱威胁，诺利与热那亚结盟（1202年）：后世称为保护关系，文书显示为平等关系（D4 a）。', {'source': SRC_N}),
    ('Diocese of Noli', '诺利教区之设立', 'evt.religious', 1239, 1239, [(NOL, 'party', PH_)],
     'Gregory IX\'s legate proclaimed the diocese of Noli at San Paragorio (26 October 1239).', '格里高利九世之特使于圣帕拉戈里奥宣布设立诺利教区（1239年10月26日）。', {'source': SRC_N}),
    ('Conspiracy of 1672 at Noli', '1672年诺利阴谋', 'evt.coup', 1672, 1672, [(NOL, 'party', PH_)],
     'Members of the small council plotted to hand Noli to the duke of Savoy and proclaim his lordship (1672; itwiki).', '小议会成员密谋将诺利献予萨伏依公爵并宣布其领主统治（1672年；意大利文维基）。', {'certainty': PR, 'source': SRC_N}),
    ('End of the Republic of Noli', '诺利共和国之终结', 'evt.annexation', 1797, 1797, [(NOL, 'affected', EN_)],
     'The Ligurian Republic absorbed Noli (2 December 1797).', '利古里亚共和国并吞诺利（1797年12月2日）。', {'source': SRC_N}),
    ('Siege of Ancona (1137)', '安科纳之围（1137年）', 'evt.siege', 1137, 1137, [(ANC, 'party', ST_), (HRE, 'party', '')],
     'Ancona withstood the siege of Emperor Lothair II (1137).', '安科纳抵御皇帝洛泰尔二世之围（1137年）。', {'certainty': PR, 'source': SRC_A}),
    ('Siege of Ancona (1173)', '安科纳之围（1173年）', 'evt.siege', 1173, 1173, [(ANC, 'party', PH_), (HRE, 'party', ''), (VEN, 'party', '')],
     'Christian of Mainz for Frederick I and the Venetian fleet besieged Ancona; relief from Bertinoro and Ferrara broke the siege (1173).', '美因茨之克里斯蒂安代腓特烈一世与威尼斯舰队围攻安科纳；贝尔蒂诺罗与费拉拉之援军解围（1173年）。', {'source': SRC_A}),
    ('Treaty of Ravenna (1281)', '拉文纳条约（1281年）', 'evt.treaty', 1281, 1281, [(ANC, 'party', PH_), (VEN, 'party', '')],
     'After the war of 1273–1277 Ancona accepted a peace favourable to Venice\'s claims on Adriatic navigation (1281).', '1273—1277年之战后，安科纳接受有利于威尼斯亚得里亚海航行主张之和约（1281年）。', {'certainty': PR, 'source': SRC_A}),
    ('Malatesta capture of Ancona', '马拉泰斯塔家族取安科纳', 'evt.invasion', 1348, 1348, [(ANC, 'affected', EN_)],
     'The Malatesta took Ancona, weakened by the Black Death and a great fire (1348); Albornoz\'s papal rule followed after the battle of Paterno (1355).', '马拉泰斯塔家族乘黑死病与大火之弱取安科纳（1348年）；帕泰尔诺之战（1355年）后继以阿尔沃诺斯之教宗统治。', {'source': SRC_A}),
    ('Destruction of the Albornoz fortress', '阿尔沃诺斯堡垒之摧毁', 'evt.revolt', 1383, 1383, [(ANC, 'party', ST_)],
     'The citizens besieged the papal fortress, whose castellan had gone over to the antipope Clement VII, undermined and razed it, and restored the commune\'s liberty (1383).', '市民围攻其堡主已投奔对立教宗克雷芒七世之教宗堡垒，掘坑破之并夷平，恢复公社自由（1383年）。', {'source': SRC_A}),
    ('Recognition of the Republic of Ancona', '安科纳共和国之承认', 'evt.reform', 1443, 1443, [(ANC, 'party', PH_), (PAP, 'party', '')],
     'Eugene IV confirmed Ancona\'s legal position and declared it a republic, the Respublica Anconitana (2 September 1443).', '尤金四世确认安科纳之法律地位，宣布其为共和国，即“安科纳共和国”（1443年9月2日）。', {'source': SRC_A}),
    ('Papal occupation of Ancona', '教宗占领安科纳', 'evt.annexation', 1532, 1532, [(ANC, 'affected', EN_), (PAP, 'party', '')],
     'Under the pretext of an Ottoman threat, Clement VII\'s troops occupied the new citadel and the city surrendered its independence (19 September 1532).', '以奥斯曼威胁为借口，克雷芒七世之军占据新城堡，该城交出独立（1532年9月19日）。', {'source': SRC_A})]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    links = [(p_, ro or 'affected', mk) for p_, ro, mk in links]
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))

# ------------------------------------------------------------------ 8. flags (§7c, strict): the Corsican Moor's head; none recorded for Genoa, Noli, Ancona (notes/scripts/s264_flag_check.py)
d.add_flag(CR, start=1755, end=1769, commons_file='Flag of Corsica.svg', evidence='attested', source=SRC_C, name_en='Moor\'s head flag', name_zh='摩尔人头旗', certainty=PR,
           note_en='The Moor\'s head with the bandana raised above the eyes, adopted by Paoli in 1755 from the traditional emblem (enwiki "Flag of Corsica"; the unblindfolded head is in the Gelre armorial of the late 14th century); '
                   'the Commons drawing is the regional flag re-adopted in 1980, of the same design.',
           note_zh='额带上移至眼上之摩尔人头，1755年保利据传统徽记采用（英文维基“科西嘉旗”；未蒙眼之头像见于14世纪末之《盖尔德纹章集》）；维基共享资源之图为1980年重新采用之区旗，图案相同。')

# ------------------------------------------------------------------ 9. administrations (W10)
AD = []
for kw in [
        dict(name_en='Pisan Corsica', name_zh='比萨之科西嘉', type='colony', start=1091, end=1284, admin_polity_ids=PIS, present_day_codes='FRA', certainty=PR, source=SRC_G + ';' + IT,
             note_en='Urban II granted Corsica to the bishop of Pisa (1091); Pisan rule over the island, contested by Genoa (Bonifacio, 1195; Calvi, 1268), until Meloria (1284).',
             note_zh='乌尔班二世以科西嘉授予比萨主教（1091年）；比萨统治该岛，与热那亚相争（博尼法乔，1195年；卡尔维，1268年），至梅洛里亚（1284年）。'),
        dict(name_en='Genoese Corsica', name_zh='热那亚之科西嘉', type='colony', start=1284, end=1768, admin_polity_ids=GEN, present_day_codes='FRA', certainty=C, source=SRC_G,
             note_en='Held after Meloria (1284) and formally annexed (1347); governed by the Bank of Saint George 1453–1562 and by Genoese governors at Bastia; French occupation 1553–1559; '
                     'the revolts from 1729 and Paoli\'s republic (1755–1769, P02176 by this batch) left Genoa the coastal towns; sold to France (1768). Genoese colonies are recorded i1 (X1018).',
             note_zh='梅洛里亚（1284年）后据有，1347年正式吞并；1453—1562年由圣乔治银行治理，后由驻巴斯蒂亚之热那亚总督治理；1553—1559年法国占领；1729年起之起事与保利之共和国'
                     '（1755—1769年）使热那亚仅余沿海城镇；售予法国（1768年）。热那亚殖民地记为i1（X1018）。'),
        dict(name_en='Genoese Chios (the Maona)', name_zh='热那亚之希俄斯（马奥纳）', type='colony', start=1346, end=1566, admin_polity_ids=GEN, present_day_codes='GRC;TUR', wikidata='Q6753657', certainty=C, source=SRC_G,
             note_en='Taken by Simone Vignoso\'s fleet (1346) and governed by the Maona of Chios and Phocaea, a company of Genoese creditors under the republic, until the Ottoman conquest (1566).',
             note_zh='西莫内·维尼奥索之舰队攻取（1346年），由热那亚债权人之公司“希俄斯与福西亚马奥纳”在共和国之下治理，至奥斯曼征服（1566年）。'),
        dict(name_en='Genoese Galata (Pera)', name_zh='热那亚之加拉塔（佩拉）', type='colony', start=1267, end=1453, admin_polity_ids=GEN, present_day_codes='TUR', certainty=C, source=SRC_G,
             note_en='The Genoese colony across the Golden Horn granted by Michael VIII after Nymphaeum (1267), governed by a podestà sent from Genoa, until it surrendered to Mehmed II (1453).',
             note_zh='尼姆菲昂条约后米海尔八世授予之金角湾对岸热那亚殖民地（1267年），由热那亚派遣之督政官治理，至其降于穆罕默德二世（1453年）。'),
        dict(name_en='Genoese Gazaria (Caffa)', name_zh='热那亚之加扎里亚（卡法）', type='colony', start=1266, end=1475, start_precision=CI, admin_polity_ids=GEN, present_day_codes='UKR', certainty=C, source=SRC_G,
             note_en='Caffa and the Crimean towns (Soldaia, Cembalo) under a consul and the Officium Gazariae, held by grant of the khans, until the Ottoman conquest (1475); recorded i1 (X0776).',
             note_zh='卡法与克里米亚诸城（索尔代亚、切姆巴洛），由领事及加扎里亚署治理，依可汗之特许据有，至奥斯曼征服（1475年）；记为i1（X0776）。'),
        dict(name_en='Anglo-Corsican Kingdom', name_zh='英国—科西嘉王国', type='client_state', start=1794, end=1796, admin_polity_ids=GB, present_day_codes='FRA', wikidata='Q83536', certainty=C, source=SRC_C + ';' + ELLIOT,
             note_en='The kingdom of Corsica under George III (constitution of 19 June 1794): a viceroy, Sir Gilbert Elliot, with a veto, an elected parliament and a council under Pozzo di Borgo, '
                     'defended by the British fleet and army, until the British evacuation and the French reconquest (October 1796) (D7 a; recorded i2_t3).',
             note_zh='乔治三世治下之科西嘉王国（1794年6月19日宪法）：总督吉尔伯特·埃利奥特爵士握否决权，民选议会与波佐·迪博尔戈主持之会议，由英国舰队与陆军防卫，'
                     '至英军撤离与法国复取（1796年10月）（D7 a；记为i2_t3）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. records (exclusions.csv)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Foreign lordships of Genoa (1311–1528)', '热那亚之外来领主统治（1311—1528年）', 1311, 1528, '', '', 'i1', GEN, SRC_G,
         'Tested (S264, D1 a, D2 a): the gaps in Genoa\'s spans, when the commune gave the lordship to outside rulers who governed through their vicars and governors — Henry VII '
         '(1311–1313), Robert of Naples and the pope (1318–1334), the Visconti (1353–1356, 1421–1435), Charles VI and Boucicaut (1396–1409), Theodore II of Montferrat (1409–1413), '
         'Charles VII (1458–1461), the Sforza (1464–1478, 1488–1499), Louis XII (1499–1512), Francis I (1515–1522, 1527–1528): parts of the lords\' dominions, no Genoese head of state.',
         '已检验（S264，D1 a，D2 a）：热那亚时段之中断，公社以领主权授予外来统治者，由其代理人与总督治理——亨利七世（1311—1313年）、那不勒斯之罗伯特与教宗（1318—1334年）、'
         '维斯孔蒂家族（1353—1356、1421—1435年）、查理六世与布西科（1396—1409年）、蒙费拉之狄奥多尔二世（1409—1413年）、查理七世（1458—1461年）、斯福尔扎家族'
         '（1464—1478、1488—1499年）、路易十二（1499—1512年）、弗朗索瓦一世（1515—1522、1527—1528年）：属领主之领地，无热那亚之国家元首。'),
        ('Kingdom of Corsica (1736)', '科西嘉王国（1736年）', 1736, 1736, '', '', 'i3', GEN, ';'.join((W, BR_PAOLI)),
         'Tested (S264, screening C099): Theodor von Neuhoff, crowned by the insurgents (15 April 1736) with a constitution and a diet, left the island on 11 November 1736; the insurgents '
         'held the interior for under a year under him (I3). His later landings (1738, 1739, 1743) gave no government; Britannica: "nominal king" 1736–43.',
         '已检验（S264，筛选C099）：狄奥多尔·冯·诺伊霍夫为起事者加冕（1736年4月15日），有宪法与议会，1736年11月11日离岛；起事者在其治下据有内陆不足一年（I3）。'
         '其后之登陆（1738、1739、1743年）未成政府；不列颠百科：1736—43年为“名义国王”。'),
        ('Anglo-Corsican Kingdom (1794–1796)', '英国—科西嘉王国（1794—1796年）', 1794, 1796, '', '', 'i2_t3', GB, SRC_C + ';' + ELLIOT,
         'Tested (S264, D7 a): created under British protection after Paoli\'s break with the Convention; George III king through a viceroy who held a veto, the British fleet and army '
         'its defence, the viceroy moving the capital to Bastia and forcing Paoli into exile (1795): a patron-made state whose ruler the patron supplied (T3; administration). '
         'Under D7 b a polity in personal union with Great Britain (§3.2).',
         '已检验（S264，D7 a）：保利与国民公会决裂后于英国保护下建立；乔治三世经握否决权之总督为王，英国舰队与陆军负其防卫，总督迁都巴斯蒂亚并迫保利流亡（1795年）：'
         '由庇护者扶植且其君主由庇护者提供之国家（T3；属地）。依D7 b则为与大不列颠共主之政体（§3.2）。')]:
    XS.append(d.add_exclusion(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren, reason_zh=rzh))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-22)
CW = [(GEN, 'Republic of Genoa', 'same', 'Q174306', 'Snapshots 1010–1795 (3.2 to 28.2 thousand km²; date_check: 1010–1098 before the 1099 start; continuous through the gaps (1311–1313, 1318–1335, 1353–1356, 1396–1413, 1421–1435, 1458–1461, 1464–1478, 1488–1512, 1515–1522, 1527–1528); 1748–1793 still draws Corsica; 1794–1795 the Ligurian layer\'s area)',
       '快照1010—1795年（0.32万至2.82万平方公里；date_check：1010—1098年早于1099年之起始；中断期间（1311—1313、1318—1335、1353—1356、1396—1413、1421—1435、1458—1461、1464—1478、1488—1512、1515—1522、1527—1528年）连续绘出；1748—1793年仍绘科西嘉；1794—1795年为利古里亚之面积）'),
      (CR, 'Corsican Republic', 'same', 'Q71234', 'Snapshots 1757–1768 (11.2; no layer for 1755–1756 and 1769)', '快照1757—1768年（1.12万；1755—1756年与1769年无图层）')]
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
FAC = g('D', 'Factional strife and short-lived doges.', '派系争斗与短命总督。')
SHIP = g('B', 'Galley fleets, portolan charts and navigation.', '桨帆船队、波特兰海图与航海术。')
TRD = g('B', 'Mediterranean and Black Sea trade and banking.', '地中海与黑海贸易及银行业。')
TOWN = g('C', 'A small port of fishermen and traders.', '渔民与商人之小港。')
COM = g('C', 'A podestà and councils of citizens.', '督政官与市民议会。')
ANCG = g('C', 'Six anziani and the councils.', '六长老与诸议会。')
LEV = g('B', 'Levantine trade through its fondachi.', '经其商站之黎凡特贸易。')
RT = {
  GEN: [CC(g('B', 'Crusader quarters and Levantine trade.', '十字军商区与黎凡特贸易。'), g('B', 'Fleets for the Crusades, Almería and Tortosa.', '为十字军、阿尔梅里亚与托尔托萨出动舰队。'), OC, SHIP,
           g('C', 'Annual consuls of a sworn association.', '宣誓联合之岁选执政官。'), ORD),
        CC(TRD, g('B', 'Wars with Pisa and Venice at sea.', '与比萨及威尼斯之海战。'), OC, SHIP, g('C', 'Foreign podestà amid noble feuds.', '贵族世仇中之外来督政官。'), ORD),
        CC(TRD, g('C', 'Lost Acre in the War of Saint Sabas.', '圣萨巴斯战争中失阿卡。'), g('C', 'The Palazzo San Giorgio built (1260).', '建圣乔治宫（1260年）。'), SHIP,
           g('C', 'A popular captain, then the Guelph return.', '平民长官，继以归尔甫派复归。'), ORD),
        CC(g('A', 'Black Sea and Mediterranean trade at its height: Caffa, Pera, Chios and the genovino gold coin.', '黑海与地中海贸易鼎盛：卡法、佩拉、希俄斯与热那亚金币。'),
           g('A', 'Crushed Pisa at Meloria (1284) and Venice at Curzola (1298).', '梅洛里亚（1284年）大败比萨，库尔佐拉（1298年）大败威尼斯。'),
           g('B', 'Jacobus de Voragine\'s Golden Legend; the annals of Caffaro\'s successors.', '雅各·德沃拉吉内之《黄金传说》；卡法罗后继者之编年史。'), SHIP,
           g('C', 'Diarchies of two noble houses.', '两贵族世家之二头统治。'), ORD),
        CC(TRD, g('C', 'Civil war between Guelphs and Ghibellines.', '归尔甫派与吉伯林派之内战。'), OC, SHIP, FAC, ORD),
        CC(TRD, g('B', 'Corsica annexed; the war with Venice of 1350–1355.', '吞并科西嘉；1350—1355年对威尼斯之战。'), OC, SHIP, g('C', 'A popular doge against the nobles.', '对抗贵族之平民总督。'),
           g('D', 'The Black Death reached Europe through Genoese ships (1347).', '黑死病经热那亚船只传入欧洲（1347年）。')),
        CC(TRD, g('B', 'Fought Venice to the end at Chioggia.', '于基奥贾与威尼斯血战到底。'), OC, SHIP, FAC, ORD),
        CC(g('B', 'The Bank of Saint George and the public debt.', '圣乔治银行与公债。'), SMW, OC, SHIP, FAC, ORD),
        CC(g('B', 'Banking and the Bank of Saint George.', '银行业与圣乔治银行。'), g('B', 'Won at Ponza (1435); lost Pera (1453).', '蓬扎获胜（1435年）；失佩拉（1453年）。'), OC, SHIP, FAC, ORD),
        CC(g('B', 'Banking despite colonial losses.', '殖民地流失而银行业仍存。'), SMW, OC, SHIP, FAC, ORD),
        CC(g('B', 'Banking; Atlantic ventures of Genoese seamen.', '银行业；热那亚海员之大西洋事业。'), SMW, OC, SHIP, FAC, ORD),
        CC(g('B', 'Banking amid the Italian Wars.', '意大利战争中之银行业。'), g('D', 'A pawn of the French and the Holy League.', '法国与神圣同盟之棋子。'), OC, SHIP, FAC, ORD),
        CC(g('C', 'Trade disrupted; the city sacked (1522).', '贸易受阻；城市遭劫（1522年）。'), g('D', 'Taken and sacked by the imperial army.', '为帝国军攻取并洗劫。'), OC, SHIP,
           g('D', 'A doge under imperial protection.', '受帝国保护之总督。'), ORD),
        CC(g('A', 'Genoese bankers became the financiers of the Spanish crown (Braudel\'s "age of the Genoese").', '热那亚银行家成为西班牙王室之金主（布罗代尔之“热那亚人时代”）。'),
           g('B', 'Andrea Doria\'s galleys led Charles V\'s Mediterranean fleets.', '安德烈亚·多里亚之桨帆船率领查理五世之地中海舰队。'), g('B', 'The Strada Nuova palaces and Galeazzo Alessi.', '新街宫殿与加莱亚佐·阿莱西。'), SHIP,
           g('B', 'A stable aristocratic constitution after 1528.', '1528年后稳定之贵族宪政。'), ORD),
        CC(g('B', 'Asientos and Spanish silver until the bankruptcies.', '西班牙破产前之借贷合同与白银。'), SMW, g('B', 'Genoese Baroque; Rubens and van Dyck in the palazzi.', '热那亚巴洛克；鲁本斯与凡·戴克于诸宫殿。'), NT,
           g('B', 'Orderly biennial doges and councils.', '有序之两年任期总督与议会。'), g('D', 'Plague killed half the city (1656–1657).', '瘟疫致半城死亡（1656—1657年）。')),
        CC(g('C', 'Decline with Spain.', '随西班牙衰落。'), g('C', 'A demilitarised state with about 2,000 soldiers.', '约两千兵之去军事化国家。'), OC, NT,
           g('C', 'A closed oligarchy.', '封闭之寡头政体。'), ORD),
        CC(g('C', 'A regional port and banking centre.', '区域港口与银行中心。'), g('D', 'Lost Corsica; occupied in 1746.', '失科西嘉；1746年遭占领。'), OC, NT, g('C', 'A closed oligarchy under pressure.', '受压之封闭寡头政体。'), ORD)],
  NOL: [CC(TOWN, SMW, OC, NT, COM, ORD), CC(TOWN, SMW, OC, NT, COM, ORD),
        CC(g('D', 'Trade gave way to fishing.', '以渔代商。'), g('D', 'Exposed to Spanish and Savoyard raids.', '受西班牙与萨伏依之侵扰。'), OC, NT, COM, ORD),
        CC(g('D', 'A fishing town.', '渔镇。'), g('D', 'No forces beyond its walls.', '城墙外无兵力。'), OC, NT, COM, ORD),
        CC(g('D', 'A fishing town.', '渔镇。'), g('D', 'No forces beyond its walls.', '城墙外无兵力。'), OC, NT, g('C', 'Councils praised by Baretti as a political marvel.', '巴雷蒂誉为政治奇迹之议会体制。'), ORD)],
  ANC: [CC(LEV, g('B', 'Repelled two imperial sieges.', '击退两次帝国之围。'), OC, NT, ANCG, ORD),
        CC(LEV, g('C', 'Repeated wars with Venice.', '与威尼斯屡战。'), g('B', 'The cathedral of San Ciriaco rebuilt on a Byzantine model.', '以拜占庭式样重建圣奇里亚科主教座堂。'), NT, ANCG, ORD),
        CC(LEV, SMW, OC, NT, ANCG, g('D', 'The Black Death and the fire of 1348.', '1348年之黑死病与大火。')),
        CC(LEV, g('C', 'Defended itself against the Malatesta and Venice.', '抵御马拉泰斯塔家族与威尼斯。'), OC, NT, ANCG, ORD),
        CC(g('B', 'The golden age of Levantine trade and the agontano.', '黎凡特贸易与阿贡塔诺币之黄金时代。'), SMW,
           g('B', 'Cyriac of Ancona and the Adriatic Renaissance.', '安科纳之奇里亚科与亚得里亚文艺复兴。'), g('B', 'Benincasa\'s portolan charts.', '本宁卡萨之波特兰海图。'), ANCG, ORD)],
  CR: [CC(g('D', 'A poor island economy at war.', '战时贫瘠之岛屿经济。'), g('C', 'Drove the Genoese to the coast; lost to France.', '逐热那亚人至海岸；败于法国。'),
          g('B', 'The university of Corte and European fame through Boswell and Rousseau.', '科尔泰大学；经博斯韦尔与卢梭闻名欧洲。'), NT,
          g('B', 'An elected diet and a written constitution (1755).', '民选议会与成文宪法（1755年）。'), ORD)]}
SRC_R = {GEN: SRC_G, NOL: SRC_N, ANC: SRC_A, CR: SRC_C}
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
