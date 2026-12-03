"""S257 — S3-G11-B7: the early medieval Balkans (standards v1.58; S250 screening, batch plan B7).
Treats the First Bulgarian Empire (P00293), the Principality of Serbia (P00322), the Kingdom of Croatia (P00328) and the Principality
of Zachlumia (P00387); adds Duklja (screening C066) and, by the test of C051, Ljudevit's Lower Pannonia. Tests C051 (Travunia,
Pagania, Ljutovid's Zahumlje, Lower Pannonia) and records C072 (Croatia within the Hungarian crown). Every legacy ruler row checked
against the enwiki lists with an independent source; re-phasing, dated attributes, present-day codes, per-phase measures, events,
the flag check (none attested), administrations for the Byzantine provinces over these polities' land (C044, W10), crosswalk
(Cliopatria v0.21, cloned 2026-11-21) and ratings (rubric v2.1).
PROPOSED 2026-11-21 (S257). Report notes/sessions/2026-11-21-S257-G11-B7.md. Templates: changes/S256_G11_B6.py, changes/S255_G11_B5.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Serbian start: 'a' c. 830, Vlastimir, the first prince with recorded acts (S49 rule 2: Višeslav, Radoslav and Prosigoj are a
     genealogy in the DAI; traditional (nominal) start c. 780) | 'b' c. 780 kept (+3 rows, the first phase 780–870).
  D2 Croatian start: 'a' 839, Mislav's treaty with Venice, the duchy's first own external action (I5 V3: Borna and Vladislav ruled
     as Frankish vassals and fought the Franks' war; recorded i5_v3, nominal start c. 810) | 'b' c. 810 kept (+2 rows, +1 phase).
  D3 Lower Pannonia under Ljudevit (C051): 'a' a polity 819–822 (own war against the Franks, Sisak held for three years) |
     'b' recorded i3 (a rebellion of a Frankish vassal duke).
  D4 Pagania (C051): 'a' recorded i4 (no succession of rulers attested: two leaders named in 839 and 840, perhaps of separate clans)
     | 'b' a polity c. 830–1000 (tier A, two ruler rows).
  D5 Duklja (C066): 'a' c. 1040–1148, from Stefan Vojislav's victory over the Byzantines to Raška's conquest of most of Duklja,
     the Byzantine-installed princes of 1131–1148 a vassal phase; nominal end 1186 | 'b' end 1101 (Bodin's death; the later
     princes as Raška's and Byzantium's protégés, −2 phases, −8 rows).
  D6 Byzantine provinces (C044, W10): 'a' four administrations (Bulgaria 1018–1185, Ras 971–976, Serbia 1018–c. 1060, Dalmatia
     537–1069) | 'b' none.
  D7 Early Bulgarian khans: 'a' Curta's (2019) chronology, Kormesiy and Kormisosh one ruler (721–738; the legacy row of 753–756
     deleted) | 'b' Fine's (1991) chronology with two rulers (Kormesiy 718–725, Kormisosh 739–756).

Run from the repo root:  python changes/S257_G11_B7.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S257')
DATE = '2026-11-21'
W = 'enwiki'
SE = 'reg.south_europe'
CLIO = 'cliopatria'
BUL, SRB, CRO, ZAC = 'P00293', 'P00322', 'P00328', 'P00387'
BYZ, FRA, HUN, RAS, VEN, OST, SBE = 'P00176', 'P00225', 'P00367', 'P00497', 'P00297', 'P00229', 'P00545'
TAG = ('S3-G11-B7 (S257): ', 'S3-G11-B7（S257）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
KHAN, KNYAZ, TSAR, PRINCE, DUKE, KING = 'title.khan_kehan', 'title.knyaz', 'title.tsar', 'title.prince', 'title.duke_gongjue', 'title.king'
QREG, COUNT = 'title.queen_regent', 'title.count'
MON, RIV, RGT, EFF = 'monarch', 'rival_claimant', 'regent', 'effective_ruler'

# ------------------------------------------------------------------ sources (2026-11-21)
S = dict(
    BR_BUL=('britannica_bulgaria_first_empire', 'Encyclopaedia Britannica, "Bulgaria: The first Bulgarian empire" and "Bulgar" (read through search extracts, S257)',
            'https://www.britannica.com/place/Bulgaria/The-first-Bulgarian-empire',
            'In 681 the first Bulgarian empire was officially founded and recognised by the Byzantine Empire; expansion under Krum (803–814) and Presian (836–852); conversion under Boris I; the reign of Simeon I (893–927) the high point; after Simeon internal divisions and invasions; in 1018 Bulgaria was incorporated into the Byzantine Empire.'),
    PBE=('pbe_kormesios', 'Prosopography of the Byzantine Empire (King\'s College London), "Kormesios 1" (read through a search extract, S257)',
         'https://pbe.kcl.ac.uk/data/D46/F61.htm', 'The Kormesios of Theophanes is the Kormisosh of the List of Old Bulgar Rulers (the Nominalia), of the Vokil clan, who reigned seventeen years.'),
    BR_SRB=('britannica_serbia_early', 'Encyclopaedia Britannica, "Serbia: The early Slav states" and "Vlastimir" (read through search extracts, S257)',
            'https://www.britannica.com/biography/Vlastimir', 'A Serbian political identity was created by Vlastimir in about 850.'),
    MLAD=('mladjov_croatian_rulers', 'I. Mladjov, "Rulers of Croatia (Hrvatska) and Slavonia: historical note" (University of Michigan; read with the web fetch tool, S257)',
          'https://www-personal.umich.edu/~imladjov/CroatianRulers.htm',
          'A compiled, explicitly conjectural list: Vladislav 821–835, Mislav 835–845, Trpimir 845–864, Domagoj 864–876, Zdeslav restored 877–879, Branimir 879–892, Muntimir 892–900, Tomislav king 925, Stjepan Držislav 969–997, Petar Krešimir IV 1058–1074, Zvonimir 1075–1089, Stjepan II 1089–1091, Almoš 1091–1095, Petar 1095–1102.'),
    BR_CRO=('britannica_croatia_history', 'Encyclopaedia Britannica, "Croatia: History" (read through a search extract, S257)', 'https://www.britannica.com/place/Croatia/History',
            'The Croatian state grew into a powerful military force under King Tomislav (reigned c. 910–928) and retained its independence under native kings until 1102, when the crown passed to the Hungarian dynasty.'),
    LIUD=('brepols_liudewit', 'Addenda minora ad Liudewiti rebellionem (Brepols Online, chapter abstract; read through a search extract, S257)',
          'https://www.brepolsonline.net/content/books/10.1484/M.DEM-EB.5.143802',
          'The Royal Frankish Annals are the main source for the rebellion of Liudewit, duke of Lower Pannonia (818/819–822/823); Bavarian sources complement the events of 819.'),
    FMG=('fmg_medlands_montenegro', 'Foundation for Medieval Genealogy, MedLands "Montenegro" (read through a search extract, S257)', 'https://fmg.ac/Projects/MedLands/MONTENEGRO.htm',
         'Duklja was conquered by Byzantium; its revival followed Knez Vojislav\'s restoration and conquest of most of Zahumlje; his son Mihailo received a royal crown from the pope in 1077; Serbia completed its conquest of Zeta by 1189.'))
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

# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-21; hand points marked)
R_API = 'QID and coordinates from the English Wikipedia API (S257)'
R_HAND = 'QID from the English Wikipedia API; hand point, the API gives no coordinates (S257)'
for pid_, lat, lon, q, why in [('place.pliska', '43.3667', '27.1167', 'Q318889', R_HAND), ('place.skopje', '41.9961', '21.4317', 'Q384', R_API),
                               ('place.knin', '44.0414', '16.1986', 'Q208514', R_API), ('place.nin', '44.2422', '15.1814', 'Q396372', R_HAND),
                               ('place.ston', '42.8333', '17.7', 'Q428227', R_API)]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=q, source=W, reason=why)
for id_, en, zh, nen, nzh, men, mzh, cc, lat, lon, q in [
        ('place.preslav', 'Preslav', '普雷斯拉夫', 'Veliki Preslav, Bulgarian capital from the Council of Preslav (893) to its capture by John Tzimiskes (971); hand point',
         '大普雷斯拉夫，自普雷斯拉夫会议（893年）至约翰·齐米斯基斯攻陷（971年）为保加利亚首都；坐标为手工定点', 'Veliki Preslav', '大普雷斯拉夫', 'BGR', '43.1608', '26.8136', 'Q243616'),
        ('place.ohrid', 'Ohrid', '奥赫里德', 'Seat of Tsar Samuel and his successors (c. 990–1018) and of the Bulgarian patriarchs', '萨穆伊尔沙皇及其继承者（约990—1018年）与保加利亚牧首之驻地',
         'Ohrid', '奥赫里德', 'MKD', '41.1169', '20.8017', 'Q1223508'),
        ('place.klis', 'Klis', '克利斯', 'Fortress above Split; residence of Duke Trpimir I (his charter of 852); hand point', '斯普利特上方之要塞；特尔皮米尔一世公爵之驻地（852年特许状）；坐标为手工定点',
         'Klis', '克利斯', 'HRV', '43.56', '16.5233', 'Q738630'),
        ('place.biograd', 'Biograd', '比奥格勒', 'Biograd na Moru, a residence of the Croatian kings (Peter Krešimir IV) and the coronation place of Coloman (1102); hand point',
         '海滨比奥格勒，克罗地亚诸王之驻地（彼得·克雷希米尔四世），科洛曼加冕之地（1102年）；坐标为手工定点', 'Biograd na Moru', '海滨比奥格勒', 'HRV', '43.9431', '15.4447', 'Q399139'),
        ('place.bar', 'Bar', '巴尔', 'Coastal town of Duklja; seat of the archbishopric raised in 1089', '杜克利亚之滨海城镇；1089年升格之大主教区驻地', 'Bar, Montenegro', '黑山巴尔', 'MNE', '42.1', '19.1', 'Q115276'),
        ('place.sisak', 'Sisak', '锡萨克', 'Roman Siscia; Ljudevit\'s fortified seat (819–822)', '罗马之锡西亚；柳德维特之设防驻地（819—822年）', 'Sisak', '锡萨克', 'HRV', '45.4872', '16.3761', 'Q192119')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=q, source=W)

# ------------------------------------------------------------------ 1. polities and spans (names, enwiki and Wikidata checked against the API: article titles, not redirects)
ADD_TIER = ' Evidence tier A (I4 v1.24): first contemporary record '
ADD_TIER_ZH = '证据等级A（I4 v1.24）：最早同时代记载为'
d.set_polity(BUL, source=W + ';' + BR_BUL, enwiki='First Bulgarian Empire', wikidata='Q203817', present_day_codes='BGR;MKD;ROU;SRB;GRC;ALB;MDA;UKR;XKX')
d.set_span(BUL, 1, start_precision='exact', end_precision='exact', certainty='certain', source=W + ';' + BR_BUL,
           note_en=TAG[0] + ('From the treaty of 681, by which Constantine IV recognised the state that Asparuh\'s Bulgars and the Slavs had formed south of the Danube after '
                             'the battle of Ongal (680). Khans to 864, then princes (knyaz) after Boris I\'s baptism, and tsars from Simeon I (913). After John Tzimiskes took '
                             'Preslav and Boris II (971) the western lands stayed Bulgarian under the Cometopuli, who ruled for Boris II and Roman until Samuel took the title '
                             '(997): losing the capital while holding territory is not a gap (§3.3a). Ends 1018, when Ivan Vladislav\'s widow Maria surrendered the realm '
                             'to Basil II after the Byzantine conquest (968–1018).' + ADD_TIER + '681 (Theophanes and Nikephoros on the treaty; the Greek inscriptions of '
                             'the khans from the early 8th century).'),
           note_zh=TAG[1] + ('自681年条约起算：君士坦丁四世借此承认阿斯帕鲁赫之保加尔人与斯拉夫人于翁加尔之役（680年）后在多瑙河以南所建之国。864年前称可汗，鲍里斯一世受洗后'
                             '称亲王（克尼亚兹），西美昂一世起（913年）称沙皇。约翰·齐米斯基斯攻取普雷斯拉夫并俘鲍里斯二世（971年）后，西部仍归保加利亚，由科梅托普里家族为鲍里斯二世'
                             '与罗曼主政，至萨穆伊尔称沙皇（997年）：失首都而保有领土不构成中断（§3.3a）。拜占庭征服（968—1018年）后，1018年伊万·弗拉迪斯拉夫之遗孀玛丽亚'
                             '向巴西尔二世献国而终。' + ADD_TIER_ZH + '681年（塞奥法内斯与尼基弗鲁斯记和约；8世纪初起可汗之希腊文铭文）。'))
d.set_polity(SRB, source=W + ';' + BR_SRB, enwiki='Principality of Serbia (early medieval)', wikidata='Q13107370', present_day_codes='SRB;MNE;BIH;XKX')
d.set_span(SRB, 1, start='830', start_precision='circa', end_precision='exact', certainty='probable', source=W + ';' + BR_SRB,
           note_en=TAG[0] + ('D1 a. From Vlastimir (c. 830), the first Serbian prince whose acts are recorded: the De Administrando Imperio has him defeat Khan Presian in '
                             'a three-year war (839–842), and Britannica dates the Serbian political identity to him (about 850). Višeslav, Radoslav and Prosigoj are '
                             'names in the DAI\'s genealogy without events (S49 rule 2). Under nominal Byzantine overlordship (I1); Christian from the Byzantine mission '
                             'of about 870. Ends 924, when Simeon I of Bulgaria took the Serbian župans captive and annexed the principality. Traditional (nominal) start: '
                             'c. 780 (Višeslav, the first prince known by name). Under D1 b the polity would start c. 780.' + ADD_TIER +
                             'c. 873 (Pope John VIII\'s letter to the dux Mutimir), within the first half of the polity\'s years.'),
           note_zh=TAG[1] + ('D1 a。自弗拉斯蒂米尔（约830年）起算，为首位事迹有载之塞尔维亚亲王：《帝国行政论》载其于三年战争（839—842年）中击败普雷西安可汗，大英百科将'
                             '塞尔维亚政治认同之形成归于其时（约850年）。维舍斯拉夫、拉多斯拉夫与普罗西戈伊仅见于《帝国行政论》之世系而无事迹（S49第2条）。名义上奉拜占庭为宗主'
                             '（I1）；约870年拜占庭传教后奉基督教。924年保加利亚之西美昂一世拘塞尔维亚诸茹潘并吞并公国而止。传统（名义）起始：约780年（维舍斯拉夫，首位留名之亲王）。'
                             '依D1 b则始于约780年。' + ADD_TIER_ZH + '约873年（教宗约翰八世致穆蒂米尔公爵书），在本政权年数之前半之内。'))
d.set_span(SRB, 2, start_precision='exact', end_precision='circa', certainty='disputed', source=W + ';' + BR_SRB,
           note_en=('After a gap (924–927: annexed by Bulgaria), Časlav, of the exiled branch of the Vlastimirović house, escaped from Bulgaria after Simeon\'s death and '
                    'restored the principality (927/928; 933 in some reckonings) as a Byzantine vassal. Ends with the end of his rule, c. 960 after the Chronicle of '
                    'the Priest of Duklja (by the DAI possibly 943/944): the dynasty\'s record ends, the realm broke up and Byzantium held Ras by 971.'),
           note_zh=('经中断（924—927年：为保加利亚所并）后，弗拉斯蒂米罗维奇家族流亡支系之恰斯拉夫于西美昂死后自保加利亚逃归，复建公国（927/928年；或作933年），为拜占庭藩属。'
                    '其统治终止（依《杜克利亚司铎编年史》约960年；依《帝国行政论》或为943/944年）而止：王朝记载至此终结，国土瓦解，拜占庭至971年据拉斯。'))
d.set_polity(CRO, source=W + ';' + BR_CRO, enwiki='Kingdom of Croatia (925–1102)', wikidata='Q858841', present_day_codes='HRV;BIH')
d.set_span(CRO, 1, start='839', start_precision='exact', end_precision='exact', certainty='probable', source=W + ';' + BR_CRO + ';' + MLAD,
           note_en=TAG[0] + ('D2 a. From the peace that Prince Mislav concluded with Doge Pietro Tradonico (839), the first war and treaty the duchy made on its own account: '
                             'Borna (c. 810–821), duke of Dalmatia and Liburnia under the Franks, fought Ljudevit for Louis the Pious, and his nephew Vladislav was installed '
                             'with the emperor\'s consent (I5 V3; recorded). "The Frankish overlordship ended during the reign of Mislav"; Trpimir I (845) still named Lothair '
                             'in his charter (nominal, I1) but attacked the Byzantine cities (846) and fought Boris I; Branimir received papal recognition (879). Tomislav took '
                             'the title of king (925): a change of the ruler\'s title by the same regime (v1.7, v1.19), so the duchy and the kingdom are one polity. Ends with '
                             'the death of Petar Snačić at Gvozd (1097) and the Hungarian takeover; Coloman was crowned King of Croatia and Dalmatia at Biograd in 1102 (recorded, '
                             'i1). Nominal start: c. 810 (Borna). Under D2 b the polity would start c. 810.' + ADD_TIER + '839 (John the Deacon\'s chronicle on the peace with '
                             'Mislav; Trpimir\'s charter of 852).'),
           note_zh=TAG[1] + ('D2 a。自米斯拉夫亲王与总督彼得罗·特拉多尼科议和（839年）起算，为公国首次以自身名义之战争与条约：法兰克治下之达尔马提亚与利布尔尼亚公爵博尔纳'
                             '（约810—821年）为虔诚者路易讨伐柳德维特，其侄弗拉迪斯拉夫经皇帝同意受立（I5 V3；已记录）。“法兰克宗主权于米斯拉夫在位时终结”；特尔皮米尔一世（845年）'
                             '特许状仍书洛泰尔之名（名义，I1），而攻拜占庭诸城（846年），并与鲍里斯一世交战；布拉尼米尔获教宗承认（879年）。托米斯拉夫称王（925年）：同一政权之君主称号'
                             '变更（v1.7、v1.19），故公国与王国为同一政体。1097年佩塔尔·斯纳契奇战死于格沃兹德山、匈牙利接管而止；1102年科洛曼于比奥格勒加冕为克罗地亚与达尔马提亚国王'
                             '（已记录，i1）。名义起始：约810年（博尔纳）。依D2 b则始于约810年。' + ADD_TIER_ZH + '839年（执事约翰编年史记与米斯拉夫议和；852年特尔皮米尔特许状）。'))
for r in d.t['polity_names']:
    if r['polity_id'] == CRO and r['name_en'] == 'Duchy of Croatia' and r['start'] == '812':
        r['start'] = '839'; d._touch('polity_names')
        d._note('set_name', CRO, 'Duchy of Croatia: start 812 -> 839 (D2 a)', W)
d.set_polity(ZAC, source=W, enwiki='Zachlumia', wikidata='Q1311704', present_day_codes='HRV;BIH;MNE')
d.set_span(ZAC, 1, start_precision='circa', end_precision='circa', certainty='probable', source=W,
           note_en=TAG[0] + ('Principality of Michael Višević (c. 910–935), son of Busebutze, of a family the DAI derives from the Vistula: he held Zahumlje with Travunia '
                             'and much of Duklja, seized the Venetian doge\'s son (912) as Simeon of Bulgaria\'s ally, sacked Siponto in Byzantine Apulia (926) and sat at '
                             'the Council of Split (925) beside Tomislav; later honoured by Byzantium as anthypatos and patrikios. Zahumlje then passed under Časlav\'s Serbia '
                             'and later Duklja. Ljutovid (c. 1039–1043), a Byzantine strategos with no known link to Michael, is recorded (I5 V3).' + ADD_TIER +
                             '912 (John the Deacon\'s chronicle; Pope John X\'s letter of 925).'),
           note_zh=TAG[1] + ('布塞布策之子米哈伊洛·维舍维奇之公国（约910—935年），《帝国行政论》谓其家族源自维斯瓦河：据扎胡姆列及特拉武尼亚与杜克利亚大部，以保加利亚西美昂'
                             '盟友身份擒威尼斯总督之子（912年），劫掠拜占庭阿普利亚之西蓬托（926年），与托米斯拉夫同列斯普利特会议（925年）；后获拜占庭授予执政官衔与贵族衔。'
                             '扎胡姆列其后归恰斯拉夫之塞尔维亚，再归杜克利亚。柳托维德（约1039—1043年）为拜占庭将军，与米哈伊洛无已知关联，已记录（I5 V3）。'
                             + ADD_TIER_ZH + '912年（执事约翰编年史；925年教宗约翰十世书信）。'))

# ---- the adds: Lower Pannonia under Ljudevit (C051; D3 a) and Duklja (C066; D5 a)
LPN = d.add_polity(fields={'name_en': 'Lower Pannonia', 'name_zh': '下潘诺尼亚', 'qualifier_en': 'Ljudevit', 'qualifier_zh': '柳德维特', 'lineage_id': '',
                           'region_id': SE, 'region2_id': 'reg.central_europe', 'present_day_codes': 'HRV;SVN;BIH', 'founder_en': 'Ljudevit', 'founder_zh': '柳德维特',
                           'evidence_tier': 'A'},
                   spans=[{'start': 819, 'end': 822, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': 'probable', 'source': W + ';' + LIUD,
                           'note_en': TAG[0] + ('S250 C051; D3 a. Ljudevit, duke of Lower Pannonia (dux Pannoniae inferioris) at Sisak under the Franks from about 810, '
                                                'rose against Margrave Cadolah of Friuli (819): he defeated Cadolah, routed Borna on the Kupa (819), raided Dalmatia, allied '
                                                'with the Carantanians, Carniolans and the Timočani, and held his fortified realm against the three Frankish armies of 820 '
                                                'and 821, with masons sent by Patriarch Fortunatus of Grado. Ends 822, when the last Frankish invasion drove him from Sisak '
                                                'to the Serbs; he was killed in Dalmatia (823). Before 819 the duchy was a Frankish dependency (I5 V3); Ratimir (c. 829–838) '
                                                'was a Bulgarian governor. Nominal start: 810 (Ljudevit duke under the Franks). Under D3 b the rising would be recorded i3.'
                                                + ADD_TIER + '819 (the Royal Frankish Annals).'),
                           'note_zh': TAG[1] + ('S250 C051；D3 a。柳德维特约810年起于法兰克治下为驻锡萨克之下潘诺尼亚公爵，819年起兵反抗弗留利边伯卡多拉赫：败卡多拉赫，于库帕河击溃博尔纳'
                                                '（819年），侵掠达尔马提亚，联合卡兰塔尼亚人、卡尼奥拉人与蒂莫克人，凭格拉多牧首福尔图纳图斯所遣工匠筑城，抵御820与821年法兰克三路大军。822年'
                                                '法兰克末次入侵逐之出锡萨克、奔塞尔维亚人而终；823年死于达尔马提亚。819年前公国为法兰克附庸（I5 V3）；拉蒂米尔（约829—838年）为保加利亚总督。'
                                                '名义起始：810年（柳德维特于法兰克治下为公爵）。依D3 b，此次起事记为i3。' + ADD_TIER_ZH + '819年（《法兰克王家年代记》）。')}],
                   phases=[P(819, 822, 'Ljudevit\'s rebellion', '柳德维特起事',
                             'From Ljudevit\'s rising against Cadolah (819): the battle of the Kupa, the raid into Dalmatia and the defence against the Frankish armies of 820–822, until his flight from Sisak (822).',
                             '自柳德维特起兵反抗卡多拉赫（819年）起：库帕河之役，侵掠达尔马提亚，抵御820—822年法兰克大军，至其出奔锡萨克（822年）止。',
                             short=('the whole polity', '政权之全部'))],
                   ratings={}, source=W + ';' + LIUD, reason_en=TAG[0] + 'Lower Pannonia under Ljudevit, 819–822 (S250 C051, D3 a)')
assert LPN == 'P02129', LPN
DUK_PH = [
    P(1040, 1077, 'Stefan Vojislav and Mihailo as princes', '斯特凡·沃伊斯拉夫与米哈伊洛为亲王',
      'From Stefan Vojislav\'s revolt against Byzantium (c. 1040): the battle of Bar (1042), Travunia and Zahumlje taken, Neda and her sons, Mihailo\'s Byzantine title and the uprising of Georgi Voyteh (1072), until Mihailo\'s royal crown (1077).',
      '自斯特凡·沃伊斯拉夫起兵反抗拜占庭（约1040年）起：巴尔之役（1042年），取特拉武尼亚与扎胡姆列，内达与诸子共治，米哈伊洛受拜占庭官衔与格奥尔基·沃伊特赫起义（1072年），至米哈伊洛受王冠（1077年）止。'),
    P(1077, 1101, 'Kingdom of Mihailo and Bodin', '米哈伊洛与博丁之王国',
      'From Mihailo\'s royal crown (1077): Constantine Bodin\'s vassals in Raška and Bosnia, the archbishopric of Bar (1089), his capture by the Byzantines, until his death (1101).',
      '自米哈伊洛受王冠（1077年）起：康斯坦丁·博丁于拉什卡与波斯尼亚立藩属，巴尔大主教区（1089年），博丁为拜占庭所俘，至其卒（1101年）止。'),
    P(1101, 1131, 'Succession wars', '继承战争',
      'From Bodin\'s death (1101): rival Vojislavljević princes backed by Raška and Byzantium (Dobroslav II, Kočapar, Vladimir II, Đorđe, Grubeša), until the Byzantine–Dukljan war of 1131 and Đorđe\'s capture.',
      '自博丁卒（1101年）起：拉什卡与拜占庭各扶沃伊斯拉夫列维奇家族诸亲王相争（多布罗斯拉夫二世、科查帕尔、弗拉基米尔二世、焦尔杰、格鲁贝沙），至1131年拜占庭—杜克利亚战争与焦尔杰被俘止。'),
    P(1131, 1148, 'Princes under Byzantine overlordship', '拜占庭宗主下之亲王',
      'From the Byzantine–Dukljan war of 1131: Gradinja and Radoslav installed by the emperors from the Vojislavljević house, the realm shrinking, until the Raškan conquest of Duklja (1148).',
      '自1131年拜占庭—杜克利亚战争起：皇帝自沃伊斯拉夫列维奇家族立格拉迪尼亚与拉多斯拉夫，疆域日蹙，至拉什卡征服杜克利亚（1148年）止。')]
DUK = d.add_polity(fields={'name_en': 'Duklja', 'name_zh': '杜克利亚', 'qualifier_en': '', 'qualifier_zh': '', 'lineage_id': '',
                           'region_id': SE, 'present_day_codes': 'MNE;ALB;BIH;HRV;SRB', 'founder_en': 'Stefan Vojislav', 'founder_zh': '斯特凡·沃伊斯拉夫',
                           'evidence_tier': 'A', 'enwiki': 'Duklja', 'wikidata': 'Q1252942'},
                   spans=[{'start': 1040, 'end': 1148, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': W + ';' + FMG,
                           'note_en': TAG[0] + ('S250 C066; D5 a. Stefan Vojislav, archon and toparch of Zeta and Ston under Byzantium, revolted in 1034, was taken to '
                                                'Constantinople, escaped (1039) and defeated the imperial armies (c. 1040; Probatas) and the coalition of the strategos of '
                                                'Dyrrhachium with the župan of Raška, the ban of Bosnia and Ljutovid of Zahumlje at Bar (1042), ruling Duklja, Travunia and '
                                                'Zahumlje from Scutari. His son Mihailo received a royal crown from Gregory VII (1077: a change of title, v1.19) and his grandson '
                                                'Constantine Bodin set his cousins over Raška and his men over Bosnia. After Bodin (1101) princes of the house fought one another '
                                                'with Raškan or Byzantine backing (an overlord\'s choice among the house is investiture, I5); after the war of 1131 the emperors '
                                                'installed Gradinja and Radoslav as vassals (Ph2 d). Ends c. 1148, when Uroš II and Desa of Raška took over two thirds of Duklja '
                                                'and Radoslav kept only the coast around Kotor. Nominal start: 1034 (Vojislav\'s first revolt; earlier princes, Peter and Jovan '
                                                'Vladimir, ruled under Byzantium or Samuel). Nominal end: 1186 (Mihailo III, a Byzantine vassal on the coast, when Stefan Nemanja '
                                                'annexed Duklja). Many 12th-century princes are known only from the Chronicle of the Priest of Duklja (certainty marked). Under '
                                                'D5 b the polity would end in 1101.' + ADD_TIER + '1042 (John Skylitzes and Kekaumenos on Vojislav, near-contemporary; Gregory '
                                                'VII\'s letter of 1078 to Michael, king of the Slavs).'),
                           'note_zh': TAG[1] + ('S250 C066；D5 a。斯特凡·沃伊斯拉夫于拜占庭治下为泽塔与斯通之执政官兼地方长官，1034年起事，被押至君士坦丁堡，1039年脱逃，击败帝国军队（约1040年；'
                                                '普罗巴塔斯），并于巴尔（1042年）大败都拉基乌姆将军联合拉什卡茹潘、波斯尼亚班与扎胡姆列之柳托维德之军，以斯库台为治所统治杜克利亚、特拉武尼亚与'
                                                '扎胡姆列。其子米哈伊洛受格列高利七世所赐王冠（1077年：称号变更，v1.19），其孙康斯坦丁·博丁以堂兄弟治拉什卡、以亲信治波斯尼亚。博丁（1101年）后'
                                                '家族诸亲王借拉什卡或拜占庭之助相争（宗主于家族成员中择立属授职，I5）；1131年战后皇帝立格拉迪尼亚与拉多斯拉夫为藩属（Ph2 d）。约1148年拉什卡之'
                                                '乌罗什二世与德萨取杜克利亚三分之二、拉多斯拉夫仅保科托尔一带海岸而止。名义起始：1034年（沃伊斯拉夫首次起事；此前之彼得与约万·弗拉基米尔诸亲王'
                                                '臣属拜占庭或萨穆伊尔）。名义终止：1186年（拜占庭藩属米哈伊洛三世据海岸，斯特凡·奈马尼亚吞并杜克利亚）。12世纪诸亲王多仅见于《杜克利亚司铎编年史》'
                                                '（已标注确定度）。依D5 b则终于1101年。' + ADD_TIER_ZH + '1042年（约翰·斯基利齐斯与凯考梅诺斯记沃伊斯拉夫，近同时代；1078年格列高利七世致斯拉夫人之王'
                                                '米哈伊洛书）。')}],
                   phases=DUK_PH, ratings={}, source=W + ';' + FMG, reason_en=TAG[0] + 'Duklja, c. 1040–1148 (S250 C066, D5 a)')
assert DUK == 'P02130', DUK

# ------------------------------------------------------------------ 2. rulers deleted outside the new spans (D1 a, D2 a, D7 a)
for rid, why in [('R005941', 'Višeslav: a name in the DAI\'s genealogy without events; P00322 starts with Vlastimir c. 830 (D1 a, S49 rule 2)'),
                 ('R005942', 'Radoslav: a name in the DAI\'s genealogy without events (D1 a, S49 rule 2)'),
                 ('R005943', 'Prosigoj: a name in the DAI\'s genealogy without events (D1 a, S49 rule 2)'),
                 ('R006052', 'Borna: a Frankish vassal duke who fought the Franks\' war against Ljudevit; P00328 starts 839 (D2 a; recorded i5_v3)'),
                 ('R006053', 'Vladislav: installed with the emperor\'s consent under Frankish overlordship; P00328 starts 839 (D2 a; recorded i5_v3)'),
                 ('R005203', 'Kormisosh (753–756): the same ruler as Kormesiy (721–738) in the chronology of Morby and Curta that the data follows (D7 a); the Nominalia\'s Kormisosh and Theophanes\' Kormesios are one person (PBE)')]:
    d.delete_ruler(rid, reason=why, source=W)

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph2 b at the ruling houses as the enwiki lists group them, Ph3 where a period needs breaking)
PH = {}
PH[BUL] = d.rephase(BUL, [
    P(681, 803, 'Early khans', '早期诸可汗',
      'From the treaty of 681: Asparuh\'s khanate between the Balkan range and the Danube, Tervel\'s help to Justinian II (705) and at the siege of Constantinople (717–718), the clans\' contests and Constantine V\'s campaigns, until Krum\'s accession (803).',
      '自681年条约起：阿斯帕鲁赫之汗国据巴尔干山脉与多瑙河之间，泰尔韦尔助查士丁尼二世复位（705年）并援君士坦丁堡之围（717—718年），诸氏族争立与君士坦丁五世之征讨，至克鲁姆即位（803年）止。'),
    P(803, 864, 'Krum to the conversion', '克鲁姆至改宗',
      'From Krum\'s accession (803): the destruction of the Avar khaganate\'s remnants, the battle of Pliska (811), Omurtag\'s thirty-year peace (815), Presian\'s expansion into Macedonia, until the Christianization of Bulgaria (864).',
      '自克鲁姆即位（803年）起：消灭阿瓦尔汗国残部，普利斯卡之役（811年），奥穆尔塔格之三十年和约（815年），普雷西安扩张至马其顿，至保加利亚基督教化（864年）止。'),
    P(864, 893, 'Conversion under Boris I', '鲍里斯一世之改宗',
      'From the Christianization of Bulgaria (864): the boyars\' revolt (866), the autonomous archbishopric (870), Methodius\' disciples at Ohrid and Preslav (886), Vladimir\'s pagan reaction, until the Council of Preslav (893).',
      '自保加利亚基督教化（864年）起：贵族叛乱（866年），自主之大主教区（870年），美多德门徒于奥赫里德与普雷斯拉夫（886年），弗拉基米尔之异教反动，至普雷斯拉夫会议（893年）止。'),
    P(893, 927, 'Reign of Simeon I', '西美昂一世时期',
      'From the Council of Preslav (893): Preslav the capital and Slavonic the language of church and state, the wars with Byzantium, the imperial title (913), Achelous (917) and the annexation of Serbia (924), until Simeon\'s death (927).',
      '自普雷斯拉夫会议（893年）起：以普雷斯拉夫为都、斯拉夫语为教会与国家语言，与拜占庭交战，称帝（913年），阿谢洛斯之役（917年）与吞并塞尔维亚（924年），至西美昂卒（927年）止。'),
    P(927, 971, 'Peter I and Boris II', '彼得一世与鲍里斯二世',
      'From Peter I\'s accession and peace with Byzantium (927): his imperial title and patriarchate recognised, the Magyar raids, the Bogomils, Sviatoslav\'s invasions (968–969), until the siege of Preslav (971).',
      '自彼得一世即位并与拜占庭议和（927年）起：其帝号与牧首区获承认，马扎尔人侵掠，鲍格米勒派，斯维亚托斯拉夫入侵（968—969年），至普雷斯拉夫之围（971年）止。'),
    P(971, 997, 'The Cometopuli in the west', '西部之科梅托普里家族',
      'From the siege of Preslav (971): the eastern lands Byzantine, the Cometopuli ruling from the west for the captive Boris II and for Roman, Samuel\'s victory at Trajan\'s Gate (986), until Samuel took the title of tsar (997).',
      '自普雷斯拉夫之围（971年）起：东部归拜占庭，科梅托普里家族于西部为被俘之鲍里斯二世及罗曼主政，萨穆伊尔于图拉真门大捷（986年），至萨穆伊尔称沙皇（997年）止。'),
    P(997, 1018, 'Tsar Samuel and his successors', '萨穆伊尔沙皇及其继承者',
      'From Samuel\'s imperial title (997): the campaigns to Duklja and Dalmatia (998), Basil II\'s war of attrition, the battle of Kleidion (1014), Gavril Radomir and Ivan Vladislav, until the Byzantine conquest of Bulgaria (1018).',
      '自萨穆伊尔称帝（997年）起：远征杜克利亚与达尔马提亚（998年），巴西尔二世之消耗战，克雷迪昂之战（1014年），加夫里尔·拉多米尔与伊万·弗拉迪斯拉夫，至拜占庭征服保加利亚（1018年）止。')],
    source=W + ';' + BR_BUL)
PH[SRB] = d.rephase(SRB, [
    P(830, 870, 'Vlastimir and his sons', '弗拉斯蒂米尔及其诸子',
      'From Vlastimir\'s rule (c. 830): the Bulgar–Serb War (839–842), Travunia given to his son-in-law Krajina, the joint rule of Mutimir, Strojimir and Gojnik and the defeat of Vladimir-Rasate (853), until the Christianization of the Serbs (c. 870).',
      '自弗拉斯蒂米尔统治（约830年）起：保加尔—塞尔维亚战争（839—842年），以特拉武尼亚予其婿克拉伊纳，穆蒂米尔、斯特罗伊米尔与戈伊尼克共治并击败弗拉基米尔—拉萨特（853年），至塞尔维亚人基督教化（约870年）止。'),
    P(870, 924, 'Christian principality to the Bulgarian annexation', '基督教公国至保加利亚吞并',
      'From the Christianization of the Serbs (c. 870): the bishopric of Ras, Mutimir\'s sons and Petar Gojniković (892–917), the princes installed by Simeon and Byzantium, until the Bulgarian–Serbian wars of 917–924 ended in annexation.',
      '自塞尔维亚人基督教化（约870年）起：拉斯主教区，穆蒂米尔诸子与彼得·戈伊尼科维奇（892—917年），西美昂与拜占庭所立诸亲王，至917—924年保加利亚—塞尔维亚战争以吞并告终止。'),
    P(927, 960, 'Časlav\'s principality', '恰斯拉夫之公国',
      'From Časlav\'s return (927): the principality rebuilt as a Byzantine vassal, the župans recovered from Bulgaria, the Magyar wars of the later tradition, until the end of his rule (c. 960).',
      '自恰斯拉夫归国（927年）起：以拜占庭藩属身份重建公国，自保加利亚赎回诸茹潘，后世传说之马扎尔战争，至其统治终止（约960年）止。')],
    source=W + ';' + BR_SRB)
PH[CRO] = d.rephase(CRO, [
    P(839, 879, 'Mislav, Trpimir and Domagoj', '米斯拉夫、特尔皮米尔与多马戈伊',
      'From the Venetian–Croatian treaty of 839: Mislav at Klis, Trpimir I and his charter (852), the war with Boris I, Domagoj\'s usurpation (864) and wars with Venice and the Franks, Zdeslav\'s Byzantine-backed return (878), until the papal recognition of Branimir (879).',
      '自839年威尼斯—克罗地亚条约起：米斯拉夫驻克利斯，特尔皮米尔一世及其特许状（852年），与鲍里斯一世交战，多马戈伊篡位（864年）并与威尼斯及法兰克交战，兹德斯拉夫借拜占庭之助复位（878年），至教宗承认布拉尼米尔（879年）止。'),
    P(879, 925, 'Branimir to Tomislav', '布拉尼米尔至托米斯拉夫',
      'From the papal recognition of Branimir (879): the Šopot inscription, Muncimir\'s return of the Trpimirović line (892), Tomislav\'s wars against the Magyars, until the First Council of Split (925).',
      '自教宗承认布拉尼米尔（879年）起：绍波特铭文，蒙西米尔复特尔皮米罗维奇一系（892年），托米斯拉夫抗击马扎尔人，至第一次斯普利特会议（925年）止。'),
    P(925, 1000, 'Kingdom of Tomislav and his successors', '托米斯拉夫及其继承者之王国',
      'From the First Council of Split (925): the victory in the Bosnian Highlands (926), the civil war after Miroslav (949), Michael Krešimir II and Helen, Stephen Držislav\'s Byzantine regalia, the war among his sons, until the Venetian expedition to Dalmatia (1000).',
      '自第一次斯普利特会议（925年）起：波斯尼亚高地之捷（926年），米罗斯拉夫后之内战（949年），米哈伊洛·克雷希米尔二世与海伦，斯捷潘·德尔日斯拉夫受拜占庭王权标志，其诸子之争，至威尼斯远征达尔马提亚（1000年）止。'),
    P(1000, 1058, 'Krešimir III and Stephen I', '克雷希米尔三世与斯捷潘一世',
      'From the Venetian expedition to Dalmatia (1000): Gojslav and Krešimir III, Venice in the Dalmatian cities, Stephen I, until Peter Krešimir IV\'s accession (1058).',
      '自威尼斯远征达尔马提亚（1000年）起：戈伊斯拉夫与克雷希米尔三世，威尼斯据达尔马提亚诸城，斯捷潘一世，至彼得·克雷希米尔四世即位（1058年）止。'),
    P(1058, 1075, 'Reign of Peter Krešimir IV', '彼得·克雷希米尔四世时期',
      'From Peter Krešimir IV\'s accession (1058): the Dalmatian cities and islands under the crown (1069), the church reform councils, the Norman raid (1074), until Demetrius Zvonimir\'s accession (1075).',
      '自彼得·克雷希米尔四世即位（1058年）起：达尔马提亚诸城与岛屿归王权（1069年），教会改革会议，诺曼人袭击（1074年），至德米特里·兹沃尼米尔即位（1075年）止。'),
    P(1075, 1093, 'Zvonimir and Stephen II', '兹沃尼米尔与斯捷潘二世',
      'From Demetrius Zvonimir\'s accession (1075): his papal crown (1076), Stephen II, the end of the Trpimirović line (1091) and Ladislaus I\'s conquest of the north with Álmos as duke, until Petar Snačić\'s election (1093).',
      '自德米特里·兹沃尼米尔即位（1075年）起：其受教宗王冠（1076年），斯捷潘二世，特尔皮米罗维奇一系断绝（1091年），拉斯洛一世取北部并以阿尔莫什为公爵，至佩塔尔·斯纳契奇被选立（1093年）止。'),
    P(1093, 1097, 'Petar Snačić', '佩塔尔·斯纳契奇',
      'From Petar Snačić\'s election by the Croatian nobles (1093): the war against Álmos and Coloman, until his death at the battle of Gvozd Mountain (1097).',
      '自佩塔尔·斯纳契奇为克罗地亚贵族所选立（1093年）起：与阿尔莫什及科洛曼交战，至其战死于格沃兹德山之役（1097年）止。')],
    source=W + ';' + BR_CRO)
PH[ZAC] = d.rephase(ZAC, [
    P(910, 935, 'Michael Višević', '米哈伊洛·维舍维奇',
      'From Michael Višević\'s rule (c. 910): the capture of the Venetian envoy (912), the alliance with Simeon against Petar of Serbia, the First Council of Split (925) and the sack of Siponto (926), until he disappears from the record (c. 935).',
      '自米哈伊洛·维舍维奇统治（约910年）起：擒威尼斯使节（912年），联合西美昂对抗塞尔维亚之彼得，第一次斯普利特会议（925年）与劫掠西蓬托（926年），至其自记载中消失（约935年）止。')],
    source=W)
PH[LPN] = [x['phase_id'] for x in d.phases(LPN)]
PH[DUK] = [x['phase_id'] for x in sorted(d.phases(DUK), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 4. RULERS: every legacy row against the enwiki lists (a source on every row)
LIST = {BUL: 'List of Bulgarian monarchs', SRB: 'List of Serbian monarchs" (Vlastimirović dynasty', CRO: 'List of rulers of Croatia', ZAC: 'Michael of Zahumlje',
        LPN: 'Ljudevit Posavski', DUK: 'List of Serbian monarchs" (Vojislavljević dynasty'}
LIST_ZH = {BUL: '保加利亚君主列表', SRB: '塞尔维亚君主列表”（弗拉斯蒂米罗维奇王朝', CRO: '克罗地亚统治者列表', ZAC: '扎胡姆列的米哈伊洛', LPN: '柳德维特',
           DUK: '塞尔维亚君主列表”（沃伊斯拉夫列维奇王朝'}
SRC = {BUL: W + ';' + BR_BUL, SRB: W + ';' + BR_SRB, CRO: W + ';' + BR_CRO + ';' + MLAD, ZAC: W, LPN: W + ';' + LIUD, DUK: W + ';' + FMG}
def yr(s, e, sp, ep):
    a = ('fl. ' if sp == 'floruit' else 'c. ' if sp == 'circa' else '') + (str(s) if s != '' else '?')
    b = ('c. ' if ep == 'circa' else '') + (str(e) if e != '' else '?')
    return a if (s == e and sp == 'floruit') else f'{a}–{b}'
def yr_zh(s, e, sp, ep):
    a = ('约' if sp in ('floruit', 'circa') else '') + (f'{s}年' if s != '' else '？')
    b = ('约' if ep == 'circa' else '') + (f'{e}年' if e != '' else '？')
    return a + ('在位' if sp == 'floruit' else '') if (s == e and sp == 'floruit') else f'{a}—{b}'
CU = 'Curta (2019) in the list\'s table of chronologies'
CU_ZH = '据列表所载库尔塔（2019年）年表'
# (legacy ruler_id or None, polity, role, title, name_en, name_zh, start, end, start_precision, end_precision, certainty, comment_en, comment_zh, extra source)
ROWS = [
    # --- First Bulgarian Empire (D7 a: Curta's chronology for the early khans)
    ('R005199', BUL, MON, KHAN, 'Asparuh', '阿斯帕鲁赫', 681, 700, 'exact', 'circa', PR, CU + '; counted from the treaty of 681; Fine 670s–701', CU_ZH + '；自681年条约起计；法恩作670年代—701年', ''),
    ('R005200', BUL, MON, KHAN, 'Tervel', '泰尔韦尔', 700, 721, 'circa', 'exact', PR, CU + '; kaisar from Justinian II (705); Fine 701–718', CU_ZH + '；获查士丁尼二世授凯撒衔（705年）；法恩作701—718年', ''),
    ('R005201', BUL, MON, KHAN, 'Kormisosh', '科尔米索什', 721, 738, 'exact', 'exact', DI, CU + ' and Morby; the Kormesios of Theophanes; Fine and Detrez put a Kormisosh after Sevar (739–756) (D7 a)', CU_ZH + '与莫比；即塞奥法内斯之科尔梅西奥斯；法恩与德特雷兹将科尔米索什置于塞瓦尔之后（739—756年）（D7 a）', PBE),
    ('R005202', BUL, MON, KHAN, 'Sevar', '塞瓦尔', 738, 753, 'exact', 'exact', PR, CU + '; the last of the Dulo clan in the Nominalia', CU_ZH + '；《名录》中杜洛氏族之末', ''),
    ('R005204', BUL, MON, KHAN, 'Vineh', '维内赫', 753, 760, 'exact', 'exact', PR, CU + '; Fine 756–c. 761', CU_ZH + '；法恩作756—约761年', ''),
    ('R005205', BUL, MON, KHAN, 'Telets', '泰列茨', 760, 763, 'exact', 'exact', PR, CU + '; of the Ugain clan; killed after Anchialus (763)', CU_ZH + '；乌盖因氏族；安基阿洛斯之役（763年）后被杀', ''),
    ('R005206', BUL, MON, KHAN, 'Sabin', '萨宾', 763, 766, 'exact', 'exact', PR, CU + '; fled to Byzantium', CU_ZH + '；逃往拜占庭', ''),
    (None, BUL, MON, KHAN, 'Umor', '乌莫尔', 766, 766, 'exact', 'exact', PR, CU + '; reigned forty days (Nominalia)', CU_ZH + '；在位四十日（《名录》）', ''),
    ('R005207', BUL, MON, KHAN, 'Toktu', '托克图', 766, 767, 'exact', 'exact', PR, CU, CU_ZH, ''),
    ('R005208', BUL, MON, KHAN, 'Pagan', '帕甘', 767, 768, 'exact', 'exact', PR, CU, CU_ZH, ''),
    ('R005209', BUL, MON, KHAN, 'Telerig', '泰勒里格', 768, 777, 'exact', 'exact', PR, CU + '; fled to Constantine V', CU_ZH + '；投奔君士坦丁五世', ''),
    ('R005210', BUL, MON, KHAN, 'Kardam', '卡尔达姆', 777, 803, 'exact', 'circa', PR, CU + '; defeated Constantine VI at Marcellae (792)', CU_ZH + '；于马塞莱击败君士坦丁六世（792年）', ''),
    ('R005211', BUL, MON, KHAN, 'Krum', '克鲁姆', 803, 814, 'circa', 'exact', C, 'perhaps from 796/797; killed Nikephoros I at Pliska (811)', '或早至796/797年；于普利斯卡杀尼基弗鲁斯一世（811年）', ''),
    (None, BUL, MON, KHAN, 'Dukum', '杜库姆', 814, 814, 'exact', 'exact', DI, 'brother of Krum, "possibly 814" (briefly); named only in hagiography, perhaps a local ruler', '克鲁姆之弟，“或为814年”（短暂）；仅见于圣徒传，或为地方统治者', ''),
    (None, BUL, MON, KHAN, 'Ditzeng', '迪岑格', 814, 815, 'exact', 'exact', DI, '"possibly 814–815"; named only in hagiography, perhaps a local ruler', '“或为814—815年”；仅见于圣徒传，或为地方统治者', ''),
    ('R005212', BUL, MON, KHAN, 'Omurtag', '奥穆尔塔格', 814, 831, 'exact', 'exact', C, '814/815–831; the thirty-year peace with Byzantium (815)', '814/815—831年；与拜占庭订三十年和约（815年）', ''),
    ('R005213', BUL, MON, KHAN, 'Malamir', '马拉米尔', 831, 836, 'exact', 'exact', C, 'probably a minor under the kavkhan Isbul', '或为幼主，由卡夫汗伊斯布尔辅政', ''),
    ('R005214', BUL, MON, KHAN, 'Presian I', '普雷西安一世', 836, 852, 'exact', 'exact', C, 'grandson of Omurtag; expanded west of the Vardar', '奥穆尔塔格之孙；扩张至瓦尔达尔河以西', ''),
    ('R005215', BUL, MON, KNYAZ, 'Boris I', '鲍里斯一世', 852, 889, 'exact', 'exact', C, 'khan until his baptism (864/865), then knyaz; abdicated (889)', '受洗（864/865年）前称可汗，其后称亲王；889年退位', ''),
    ('R005216', BUL, MON, KNYAZ, 'Vladimir', '弗拉基米尔', 889, 893, 'exact', 'exact', C, 'Vladimir-Rasate; deposed and blinded by Boris (893)', '弗拉基米尔—拉萨特；893年为鲍里斯所废并刺瞎', ''),
    ('R005217', BUL, MON, TSAR, 'Simeon I', '西美昂一世', 893, 927, 'exact', 'exact', C, 'knyaz from 893, tsar from 913', '893年起为亲王，913年起称沙皇', ''),
    ('R005218', BUL, MON, TSAR, 'Peter I', '彼得一世', 927, 969, 'exact', 'exact', C, 'abdicated after a stroke (969)', '中风后退位（969年）', ''),
    ('R005219', BUL, MON, TSAR, 'Boris II', '鲍里斯二世', 969, 977, 'exact', 'exact', C, 'a prisoner in Constantinople from 971; killed on his escape (977); the legacy row ended in 971', '971年起囚于君士坦丁堡；977年逃归途中被杀；旧数据止于971年', ''),
    (None, BUL, EFF, COUNT, 'Samuel', '萨穆伊尔', 976, 997, 'exact', 'exact', PR, 'the youngest of the Cometopuli (sons of the komes Nicholas), who upheld Boris II\'s and Roman\'s rights; sole commander after his brothers\' deaths (976)', '科梅托普里诸兄弟（伯爵尼古拉之子）中最幼者，维护鲍里斯二世与罗曼之权利；其兄弟死后（976年）独掌兵权', ''),
    ('R005220', BUL, MON, TSAR, 'Roman', '罗曼', 977, 997, 'exact', 'exact', C, 'a figurehead for the Cometopuli; captured again (991) and died in captivity (997)', '科梅托普里家族之傀儡；991年再度被俘，997年卒于囚中', ''),
    ('R005221', BUL, MON, TSAR, 'Samuel', '萨穆伊尔', 997, 1014, 'exact', 'exact', C, 'proclaimed emperor after Roman\'s death; died after Kleidion', '罗曼卒后称帝；克雷迪昂之战后卒', ''),
    ('R005222', BUL, MON, TSAR, 'Gavril Radomir', '加夫里尔·拉多米尔', 1014, 1015, 'exact', 'exact', C, 'murdered by his cousin Ivan Vladislav', '为其堂弟伊万·弗拉迪斯拉夫所杀', ''),
    ('R005223', BUL, MON, TSAR, 'Ivan Vladislav', '伊万·弗拉迪斯拉夫', 1015, 1018, 'exact', 'exact', C, 'killed at Dyrrhachium (1018); his son Presian II\'s resistance not entered', '战死于都拉基乌姆（1018年）；其子普雷西安二世之抵抗未录', ''),
    # --- Serbia (D1 a: Višeslav, Radoslav and Prosigoj deleted)
    ('R005944', SRB, MON, PRINCE, 'Vlastimir', '弗拉斯蒂米尔', 830, 851, 'circa', 'circa', PR, 'c. 830–c. 851 (the list 850); defeated Presian (839–842)', '约830—约851年（列表作850年）；击败普雷西安（839—842年）', ''),
    ('R005945', SRB, MON, PRINCE, 'Strojimir', '斯特罗伊米尔', 851, 856, 'circa', 'circa', PR, 'co-ruler subordinate to Mutimir; exiled to Bulgaria 855/856 or in the 860s (the legacy row ended in 880)', '从属于穆蒂米尔之共治者；855/856年或860年代被逐往保加利亚（旧数据止于880年）', ''),
    ('R005946', SRB, MON, PRINCE, 'Gojnik', '戈伊尼克', 851, 856, 'circa', 'circa', PR, 'co-ruler subordinate to Mutimir; exiled with Strojimir (the legacy row ended in 880)', '从属于穆蒂米尔之共治者；与斯特罗伊米尔同被逐（旧数据止于880年）', ''),
    ('R005947', SRB, MON, PRINCE, 'Mutimir', '穆蒂米尔', 851, 891, 'circa', 'exact', C, 'the supreme ruler; addressed by Pope John VIII (c. 873)', '最高统治者；教宗约翰八世致书（约873年）', ''),
    ('R005948', SRB, MON, PRINCE, 'Pribislav', '普里比斯拉夫', 891, 892, 'exact', 'exact', C, 'son of Mutimir; driven out by Petar', '穆蒂米尔之子；为彼得所逐', ''),
    ('R005949', SRB, MON, PRINCE, 'Petar', '彼得尔', 892, 917, 'exact', 'exact', C, 'Petar Gojniković; captured by Simeon\'s generals (917)', '彼得·戈伊尼科维奇；917年为西美昂之将所擒', ''),
    (None, SRB, RIV, PRINCE, 'Klonimir', '克洛尼米尔', 897, 897, 'exact', 'exact', PR, 'son of Strojimir; came from Bulgaria, took Destinikon and was killed (896/897)', '斯特罗伊米尔之子；自保加利亚来，取德斯蒂尼孔，被杀（896/897年）', ''),
    ('R005950', SRB, MON, PRINCE, 'Pavle', '帕夫莱', 917, 921, 'exact', 'exact', C, 'installed by Simeon from the ruling house (investiture, I5); turned to Byzantium', '西美昂自统治家族中所立（授职，I5）；后转向拜占庭', ''),
    ('R005951', SRB, MON, PRINCE, 'Zaharija', '扎哈里亚', 921, 924, 'exact', 'exact', C, 'son of Pribislav; the list gives 921–925/926', '普里比斯拉夫之子；列表作921—925/926年', ''),
    ('R005952', SRB, MON, PRINCE, 'Časlav', '恰斯拉夫', 927, 960, 'exact', 'circa', DI, '927/928 (933 in some reckonings) – before 945 by the DAI, c. 960 by the Chronicle of the Priest of Duklja', '927/928年（或作933年）—依《帝国行政论》945年前，依《杜克利亚司铎编年史》约960年', ''),
    # --- Croatia (D2 a: Borna and Vladislav deleted)
    ('R006054', CRO, MON, DUKE, 'Mislav', '米斯拉夫', 839, 845, 'exact', 'circa', PR, 'prince from c. 835, counted from the treaty with Venice (839)', '约835年起为亲王，自与威尼斯之条约（839年）起计', ''),
    ('R006055', CRO, MON, DUKE, 'Trpimir I', '特尔皮米尔一世', 845, 864, 'circa', 'exact', C, 'founder of the Trpimirović house; dux Croatorum in his charter of 852', '特尔皮米罗维奇家族之祖；852年特许状自称克罗地亚人之公', ''),
    (None, CRO, MON, DUKE, 'Zdeslav', '兹德斯拉夫', 864, 864, 'exact', 'exact', PR, 'son of Trpimir; first reign, overthrown by Domagoj', '特尔皮米尔之子；首次在位，为多马戈伊所推翻', ''),
    ('R006056', CRO, MON, DUKE, 'Domagoj', '多马戈伊', 864, 876, 'exact', 'exact', C, 'founder of the Domagojević house', '多马戈耶维奇家族之祖', ''),
    ('R006057', CRO, MON, DUKE, 'Unnamed son of Domagoj', '多马戈伊之子', 876, 878, 'exact', 'exact', PR, 'name unknown (Iljko?); killed in the civil war', '其名不详（伊尔科？）；死于内战', ''),
    ('R006058', CRO, MON, DUKE, 'Zdeslav', '兹德斯拉夫', 878, 879, 'exact', 'exact', C, 'restored with Byzantine help; killed by Branimir (May 879)', '借拜占庭之助复位；879年5月为布拉尼米尔所杀', ''),
    ('R006059', CRO, MON, DUKE, 'Branimir', '布拉尼米尔', 879, 892, 'exact', 'circa', C, 'recognised by Pope John VIII (7 June 879)', '获教宗约翰八世承认（879年6月7日）', ''),
    ('R006060', CRO, MON, DUKE, 'Muncimir', '蒙西米尔', 892, 910, 'exact', 'circa', C, 'son of Trpimir; his charter of 892 (Mladjov 892–900)', '特尔皮米尔之子；892年特许状（姆拉乔夫作892—900年）', ''),
    ('R006061', CRO, MON, DUKE, 'Tomislav', '托米斯拉夫', 910, 925, 'circa', 'exact', C, 'duke from between 910 and 914', '910至914年间为公爵', ''),
    ('R006912', CRO, MON, KING, 'Tomislav', '托米斯拉夫', 925, 928, 'exact', 'circa', C, 'rex in Pope John X\'s letter and the Council of Split (925)', '教宗约翰十世书信与斯普利特会议（925年）称之为王', ''),
    ('R006913', CRO, MON, KING, 'Trpimir II', '特尔皮米尔二世', 928, 935, 'circa', 'circa', DI, 'in Šišić\'s chronology; the revised chronologies hold him an invention', '见于希希奇年表；修订年表认为系虚构', ''),
    ('R006914', CRO, MON, KING, 'Krešimir I', '克雷希米尔一世', 935, 945, 'circa', 'circa', DI, 'placed before Tomislav (900–908) by Mladjov and the revised chronologies', '姆拉乔夫与修订年表置之于托米斯拉夫之前（900—908年）', ''),
    ('R006915', CRO, MON, KING, 'Miroslav', '米罗斯拉夫', 945, 949, 'circa', 'circa', DI, 'killed by ban Pribina (DAI); placed earlier in the revised chronologies', '为班普里比纳所杀（《帝国行政论》）；修订年表置之较早', ''),
    ('R006916', CRO, MON, KING, 'Michael Krešimir II', '米哈伊洛·克雷希米尔二世', 949, 969, 'circa', 'exact', PR, 'ruled with Queen Helen; recovered Bosnia', '与海伦王后共治；收复波斯尼亚', ''),
    (None, CRO, RGT, QREG, 'Helen of Zadar', '扎达尔的海伦', 969, 976, 'exact', 'exact', PR, 'regent for her son Stephen Držislav until her death (8 October 976)', '为其子斯捷潘·德尔日斯拉夫摄政至卒（976年10月8日）', ''),
    ('R006917', CRO, MON, KING, 'Stephen Držislav', '斯捷潘·德尔日斯拉夫', 969, 997, 'exact', 'exact', C, 'royal insignia from Basil II, crowned at Biograd (988)', '获巴西尔二世所赐王权标志，于比奥格勒加冕（988年）', ''),
    ('R006918', CRO, MON, KING, 'Svetoslav Suronja', '斯韦托斯拉夫·苏罗尼亚', 997, 1000, 'exact', 'exact', C, 'dethroned by his brothers with Bulgarian help', '为其诸弟借保加利亚之助废黜', ''),
    ('R006919', CRO, MON, KING, 'Gojslav', '戈伊斯拉夫', 1000, 1020, 'exact', 'exact', C, 'co-king with Krešimir III', '与克雷希米尔三世共治', ''),
    ('R006920', CRO, MON, KING, 'Krešimir III', '克雷希米尔三世', 1000, 1030, 'exact', 'exact', C, 'sole king after Gojslav\'s death (1020)', '戈伊斯拉夫卒（1020年）后独治', ''),
    ('R006921', CRO, MON, KING, 'Stephen I', '斯捷潘一世', 1030, 1058, 'exact', 'exact', C, '', '', ''),
    ('R006922', CRO, MON, KING, 'Peter Krešimir IV', '彼得·克雷希米尔四世', 1058, 1074, 'exact', 'exact', C, 'took the Dalmatian cities (1069); captured in the Norman raid (1074)', '取达尔马提亚诸城（1069年）；诺曼人袭击中被俘（1074年）', ''),
    ('R006923', CRO, MON, KING, 'Demetrius Zvonimir', '德米特里·兹沃尼米尔', 1075, 1089, 'exact', 'exact', C, 'crowned at Solin by Gregory VII\'s legate (8 October 1076)', '于索林由格列高利七世使节加冕（1076年10月8日）', ''),
    ('R006924', CRO, MON, KING, 'Stephen II', '斯捷潘二世', 1089, 1091, 'exact', 'exact', C, 'the last of the Trpimirović line', '特尔皮米罗维奇一系之末', ''),
    (None, CRO, RIV, DUKE, 'Álmos', '阿尔莫什', 1091, 1095, 'exact', 'exact', PR, 'nephew of Ladislaus I of Hungary, who took the title King of Croatia (1091) and set Álmos over the conquered north as duke', '匈牙利拉斯洛一世之侄；拉斯洛取克罗地亚国王称号（1091年），以阿尔莫什为公爵治所取北部', ''),
    ('R006925', CRO, MON, KING, 'Petar Snačić', '彼得·斯纳契奇', 1093, 1097, 'exact', 'exact', C, 'elected by the Croatian nobles (1093/1095); killed at Gvozd', '为克罗地亚贵族所选立（1093/1095年）；战死于格沃兹德', ''),
    # --- Zachlumia
    ('R006774', ZAC, MON, PRINCE, 'Michael Višević', '米哈伊洛·维舍维奇', 910, 935, 'circa', 'circa', PR, 'first recorded 912; the reign usually dated c. 910–935, perhaps into the 940s', '首见于912年；在位通常定为约910—935年，或延至940年代', ''),
    # --- Lower Pannonia (add)
    (None, LPN, MON, DUKE, 'Ljudevit', '柳德维特', 819, 822, 'exact', 'exact', C, 'duke under the Franks from c. 810, counted from the rising (819); killed in Dalmatia (823)', '约810年起于法兰克治下为公爵，自起事（819年）起计；823年死于达尔马提亚', ''),
    # --- Duklja (add)
    (None, DUK, MON, PRINCE, 'Stefan Vojislav', '斯特凡·沃伊斯拉夫', 1040, 1043, 'circa', 'exact', C, 'archon under Byzantium from 1018 (not counted), independent from his victories of c. 1040', '1018年起于拜占庭治下为执政官（不计），约1040年胜利后独立', ''),
    (None, DUK, RGT, QREG, 'Neda', '内达', 1043, 1046, 'exact', 'exact', DI, 'Vojislav\'s widow, ruled with her sons (Chronicle of the Priest of Duklja)', '沃伊斯拉夫之遗孀，与诸子共治（《杜克利亚司铎编年史》）', ''),
    (None, DUK, MON, PRINCE, 'Mihailo I', '米哈伊洛一世', 1046, 1077, 'exact', 'exact', C, 'prince of the Triballians and Serbs; Byzantine protospatharios (1050)', '特里巴利人与塞尔维亚人之亲王；拜占庭首席佩剑侍卫（1050年）', ''),
    (None, DUK, MON, KING, 'Mihailo I', '米哈伊洛一世', 1077, 1081, 'exact', 'exact', C, 'king of the Slavs with a crown from Gregory VII (1077)', '获格列高利七世所赐王冠，称斯拉夫人之王（1077年）', ''),
    (None, DUK, MON, KING, 'Constantine Bodin', '康斯坦丁·博丁', 1081, 1101, 'exact', 'exact', C, 'proclaimed tsar of the Bulgarians as Peter (1072); captured by the Byzantines (c. 1090)', '1072年被拥立为保加利亚人之沙皇（彼得）；约1090年为拜占庭所俘', ''),
    (None, DUK, MON, KING, 'Dobroslav II', '多布罗斯拉夫二世', 1101, 1102, 'exact', 'exact', PR, 'overthrown by Vukan of Raška and Kočapar', '为拉什卡之武坎与科查帕尔所推翻', ''),
    (None, DUK, MON, PRINCE, 'Kočapar', '科查帕尔', 1102, 1103, 'exact', 'exact', DI, 'brought to power by Vukan; killed fighting Zahumlje (Chronicle of the Priest of Duklja)', '由武坎扶立；与扎胡姆列交战时被杀（《杜克利亚司铎编年史》）', ''),
    (None, DUK, MON, KING, 'Vladimir II', '弗拉基米尔二世', 1103, 1113, 'exact', 'exact', DI, 'married Vukan\'s daughter; poisoned (Chronicle of the Priest of Duklja)', '娶武坎之女；被毒杀（《杜克利亚司铎编年史》）', ''),
    (None, DUK, MON, KING, 'Đorđe', '焦尔杰', 1113, 1118, 'exact', 'exact', PR, 'son of Bodin; first reign, overthrown with Byzantine help', '博丁之子；首次在位，为拜占庭支持者所推翻', ''),
    (None, DUK, MON, KING, 'Grubeša', '格鲁贝沙', 1118, 1125, 'exact', 'exact', DI, 'son of Branislav, set up by the Byzantines (Chronicle of the Priest of Duklja)', '布拉尼斯拉夫之子，拜占庭所立（《杜克利亚司铎编年史》）', ''),
    (None, DUK, MON, KING, 'Đorđe', '焦尔杰', 1125, 1131, 'exact', 'exact', PR, 'second reign with Uroš I of Raška\'s help; captured by the Byzantines', '借拉什卡之乌罗什一世之助再次在位；为拜占庭所俘', ''),
    (None, DUK, MON, KING, 'Gradinja', '格拉迪尼亚', 1131, 1146, 'exact', 'exact', DI, 'appointed by the Byzantines as their vassal (1131–1142 or 1135–1146; known only from the Chronicle of the Priest of Duklja)', '拜占庭立为藩属（1131—1142年或1135—1146年；仅见于《杜克利亚司铎编年史》）', ''),
    (None, DUK, MON, PRINCE, 'Radoslav', '拉多斯拉夫', 1146, 1148, 'exact', 'circa', PR, 'installed by Manuel I; driven to the coast by Uroš II and Desa (c. 1148)', '曼努埃尔一世所立；约1148年为乌罗什二世与德萨逐至海岸', ''),
]
LEG = {r['ruler_id'] for p in (BUL, SRB, CRO, ZAC) for r in d.rulers(p)}
assert len(LEG) == 56, len(LEG)
USED, N_ADD, N_SET = set(), 0, 0
for rid, pol, role, title, en, zh, s, e, sp, ep, cert, cen, czh, xsrc in ROWS:
    src = SRC[pol] + (';' + xsrc if xsrc else '')
    rng, rng_zh = yr(s, e, sp, ep), yr_zh(s, e, sp, ep)
    nen = f'enwiki "{LIST[pol]}"' + (')' if '(' in LIST[pol] else '') + f': {rng}' + (f'; {cen}' if cen else '')
    nzh = f'英文维基“{LIST_ZH[pol]}' + ('）' if '（' in LIST_ZH[pol] else '”') + f'：{rng_zh}' + (f'；{czh}' if czh else '')
    f = dict(role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
             is_acting='false', certainty=cert, note_en=nen, note_zh=nzh)
    if rid:
        assert rid in LEG and rid not in USED, rid
        assert next(r for r in d.t['rulers'] if r['ruler_id'] == rid)['polity_id'] == pol, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid); N_SET += 1
    else:
        d.add_ruler(pol, source=src, **f); N_ADD += 1
assert USED == LEG, sorted(LEG - USED)
d.set_ruler('R005201', source=SRC[BUL] + ';' + PBE, alt_name_en='Kormesiy', alt_name_zh='科尔梅西', reason='alternative name (Theophanes\' Kormesios)')

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid_ in (BUL, SRB, CRO, ZAC):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W, sp='', ep=''):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src,
                    start_precision=sp, end_precision=ep)
# First Bulgarian Empire
A(BUL, 'ethnic_group', 'eth.bulgar', 'ruling', 681, 893, 'The Bulgar khans and boyars over a Slavic majority, merging with it by the late 9th century', '保加尔可汗与贵族统治斯拉夫多数人口，至9世纪末与之融合')
A(BUL, 'ethnic_group', 'eth.bulgarian', 'ruling', 893, 1018, 'The Slavic-speaking Bulgarian people with the old Bulgar nobility', '操斯拉夫语之保加利亚人与旧保加尔贵族', primary=F)
A(BUL, 'language', 'lang.ancient_greek', 'official', 681, 893, 'Greek, the language of the khans\' inscriptions and treaties', '希腊语，可汗铭文与条约之语言', cert=PR)
A(BUL, 'language', 'lang.bulgar', 'minor', 681, 893, 'Bulgar, the Turkic language of the ruling clans (titles and the Nominalia\'s year names)', '保加尔语，统治氏族之突厥语（称号与《名录》之年名）', cert=PR, primary=F)
A(BUL, 'language', 'lang.church_slavonic', 'official', 893, 1018, 'Old Church Slavonic, the language of church and state from the Council of Preslav (893)', '古教会斯拉夫语，自普雷斯拉夫会议（893年）起为教会与国家语言', primary=F)
A(BUL, 'religion', 'rel.tengrism', 'official', 681, 864, 'Tengri worship of the khans, beside the Slavs\' paganism', '可汗之腾格里崇拜，与斯拉夫人之多神教并存', cert=PR)
A(BUL, 'religion', 'rel.eastern_orthodoxy', 'official', 864, 1018, 'Byzantine Christianity from Boris I\'s baptism; autonomous archbishopric (870), patriarchate recognised (927)', '自鲍里斯一世受洗起奉拜占庭基督教；自主大主教区（870年），牧首区获承认（927年）', primary=F)
A(BUL, 'capital', 'place.pliska', 'seat', 681, 893, 'Pliska', '普利斯卡')
A(BUL, 'capital', 'place.preslav', 'seat', 893, 971, 'Preslav, from the Council of Preslav', '普雷斯拉夫，自普雷斯拉夫会议起', primary=F)
A(BUL, 'capital', 'place.skopje', 'seat', 971, 990, 'Skopje, a seat of the Cometopuli (Prespa also used)', '斯科普里，科梅托普里家族之驻地（亦用普雷斯帕）', cert=DI, primary=F, ep='circa')
A(BUL, 'capital', 'place.ohrid', 'seat', 990, 1018, 'Ohrid, Samuel\'s capital and patriarchal see', '奥赫里德，萨穆伊尔之都与牧首驻地', cert=PR, primary=F, sp='circa')
A(BUL, 'government_type', 'gov.mon', '', 681, 1018, 'Monarchy: khans, princes and from 913 tsars', '君主制：可汗、亲王，913年起为沙皇')
# Serbia (two spans)
for s0, e0, pr in ((830, 924, T), (927, 960, F)):
    A(SRB, 'ethnic_group', 'eth.serb', 'ruling', s0, e0, 'The Serbian princes and župans', '塞尔维亚亲王与茹潘', primary=pr)
    A(SRB, 'language', 'lang.serbo_croatian', 'official', s0, e0, 'The Slavic vernacular (Old Serbian); the princes\' seals in Greek', '斯拉夫俗语（古塞尔维亚语）；亲王印玺用希腊文', cert=PR, primary=pr)
    A(SRB, 'capital', 'place.destinikon', 'seat', s0, e0, 'Destinikon, the first of the DAI\'s cities of baptized Serbia (site unknown)', '德斯蒂尼孔，《帝国行政论》所列受洗塞尔维亚诸城之首（地点不详）', cert=DI, primary=pr)
    A(SRB, 'government_type', 'gov.mon', '', s0, e0, 'Princely monarchy, hereditary in the Vlastimirović house', '亲王君主制，在弗拉斯蒂米罗维奇家族世袭', primary=pr)
A(SRB, 'religion', 'rel.slavic_paganism', 'official', 830, 870, 'Slavic paganism before the Byzantine mission', '拜占庭传教前之斯拉夫多神教', cert=PR, ep='circa')
A(SRB, 'religion', 'rel.eastern_orthodoxy', 'official', 870, 924, 'Byzantine Christianity from about 870; the bishopric of Ras', '约870年起奉拜占庭基督教；拉斯主教区', cert=PR, primary=F, sp='circa')
A(SRB, 'religion', 'rel.eastern_orthodoxy', 'official', 927, 960, 'Byzantine Christianity', '拜占庭基督教', cert=PR, primary=F)
A(SRB, 'language', 'lang.church_slavonic', 'liturgical', 885, 924, 'Church Slavonic liturgy after Methodius\' disciples reached the Balkans', '美多德门徒至巴尔干后之教会斯拉夫语礼拜', cert=DI, primary=F, sp='circa')
A(SRB, 'language', 'lang.church_slavonic', 'liturgical', 927, 960, 'Church Slavonic liturgy', '教会斯拉夫语礼拜', cert=DI, primary=F)
# Croatia
A(CRO, 'ethnic_group', 'eth.croat', 'ruling', 839, 1097, 'The Croatian dukes, kings and nobility', '克罗地亚公爵、国王与贵族')
A(CRO, 'language', 'lang.latin', 'official', 839, 1097, 'Latin, the language of the charters, inscriptions and councils', '拉丁语，特许状、铭文与会议之语言')
A(CRO, 'language', 'lang.serbo_croatian', 'predominant', 839, 1097, 'The Slavic vernacular (Old Croatian), written in Glagolitic by the late 11th century (the Baška tablet)', '斯拉夫俗语（古克罗地亚语），至11世纪末以格拉哥里字母书写（巴什卡石板）', cert=PR, primary=F)
A(CRO, 'language', 'lang.church_slavonic', 'liturgical', 880, 1097, 'Glagolitic Church Slavonic liturgy beside the Latin rite (debated at the Councils of Split)', '格拉哥里字母教会斯拉夫语礼拜，与拉丁礼并行（斯普利特会议所争）', cert=PR, primary=F, sp='circa')
A(CRO, 'religion', 'rel.catholicism', 'official', 839, 1097, 'Western (Roman) Christianity; the bishopric of Nin and the archbishopric of Split', '西方（罗马）基督教；宁主教区与斯普利特大主教区')
A(CRO, 'capital', 'place.klis', 'seat', 839, 879, 'Klis, Mislav\'s and Trpimir I\'s residence', '克利斯，米斯拉夫与特尔皮米尔一世之驻地', cert=PR)
A(CRO, 'capital', 'place.nin', 'seat', 879, 1000, 'Nin, the bishopric of the Croats and a ducal and royal residence (no permanent capital)', '宁，克罗地亚人之主教区与公爵及国王驻地（无固定首都）', cert=DI, primary=F)
A(CRO, 'capital', 'place.knin', 'seat', 1000, 1097, 'Knin, a residence of the later kings', '克宁，后期诸王之驻地', cert=PR, primary=F)
A(CRO, 'capital', 'place.biograd', 'secondary', 1058, 1075, 'Biograd, Peter Krešimir IV\'s seat', '比奥格勒，彼得·克雷希米尔四世之驻地', cert=PR, primary=F)
A(CRO, 'government_type', 'gov.mon', '', 839, 1097, 'Ducal, from 925 royal, monarchy, hereditary in the Trpimirović house with usurpations and elections', '公爵（925年起王国）君主制，在特尔皮米罗维奇家族世袭，间有篡位与推选')
# Zachlumia
A(ZAC, 'ethnic_group', 'eth.zachlumian', 'ruling', 910, 935, 'The Zachlumians under Michael\'s family', '米哈伊洛家族治下之扎胡姆列人')
A(ZAC, 'language', 'lang.serbo_croatian', 'official', 910, 935, 'The Slavic vernacular; Latin in dealings with the papacy', '斯拉夫俗语；与教廷往来用拉丁语', cert=PR)
A(ZAC, 'religion', 'rel.catholicism', 'official', 910, 935, 'Western Christianity (Michael at the Council of Split, 925)', '西方基督教（米哈伊洛出席斯普利特会议，925年）', cert=PR)
A(ZAC, 'capital', 'place.ston', 'seat', 910, 935, 'Ston', '斯通', cert=PR)
A(ZAC, 'government_type', 'gov.mon', '', 910, 935, 'Princely monarchy', '亲王君主制')
# Lower Pannonia
A(LPN, 'ethnic_group', 'eth.slavic_peoples', 'ruling', 819, 822, 'The Pannonian Slavs', '潘诺尼亚斯拉夫人', cert=PR)
A(LPN, 'language', 'lang.slavic', 'official', 819, 822, 'The Slavic vernacular of the Pannonian Slavs', '潘诺尼亚斯拉夫人之斯拉夫俗语', cert=DI)
A(LPN, 'religion', 'rel.catholicism', 'official', 819, 822, 'Western Christianity of the Aquileian mission (Ljudevit\'s ally, Patriarch Fortunatus)', '阿奎莱亚传教之西方基督教（柳德维特之盟友福尔图纳图斯牧首）', cert=PR)
A(LPN, 'capital', 'place.sisak', 'seat', 819, 822, 'Sisak (Siscia)', '锡萨克（锡西亚）')
A(LPN, 'government_type', 'gov.mon', '', 819, 822, 'Ducal rule', '公爵统治')
# Duklja
A(DUK, 'ethnic_group', 'eth.serb', 'ruling', 1040, 1148, 'The Vojislavljević princes, called Serbs by 11th-century writers', '沃伊斯拉夫列维奇家族诸亲王，11世纪作者称之为塞尔维亚人', cert=PR)
A(DUK, 'language', 'lang.serbo_croatian', 'official', 1040, 1148, 'The Slavic vernacular; Latin and Greek in charters and seals', '斯拉夫俗语；特许状与印玺用拉丁文与希腊文', cert=PR)
A(DUK, 'religion', 'rel.catholicism', 'official', 1040, 1148, 'The rulers turned to Rome (the crown of 1077; the archbishopric of Bar, 1089)', '统治者倾向罗马（1077年王冠；1089年巴尔大主教区）', cert=PR)
A(DUK, 'religion', 'rel.eastern_orthodoxy', 'major', 1040, 1148, 'The inland under the archbishops of Ohrid and Dyrrhachium', '内陆属奥赫里德与都拉基乌姆大主教辖区', cert=PR, primary=F)
A(DUK, 'capital', 'place.skodra', 'seat', 1040, 1148, 'Scutari (Shkodër), Vojislav\'s seat', '斯库台，沃伊斯拉夫之驻地', cert=PR)
A(DUK, 'capital', 'place.bar', 'secondary', 1077, 1148, 'Bar, the royal town and archiepiscopal see', '巴尔，王城与大主教驻地', cert=PR, primary=F)
A(DUK, 'government_type', 'gov.mon', '', 1040, 1148, 'Princely, from 1077 royal, monarchy in the Vojislavljević house', '亲王（1077年起王国）君主制，在沃伊斯拉夫列维奇家族')

# ------------------------------------------------------------------ 6. relations
d.add_relation(BUL, BYZ, 'merged_into', start='1018', certainty=C, source=W + ';' + BR_BUL, note_en='Basil II\'s conquest; Maria surrendered the realm (1018)', note_zh='巴西尔二世之征服；玛丽亚献国（1018年）')
d.add_relation(CRO, HUN, 'merged_into', start='1097', certainty=PR, source=W + ';' + BR_CRO, note_en='Coloman\'s victory at Gvozd; crowned King of Croatia and Dalmatia (1102)', note_zh='科洛曼胜于格沃兹德；1102年加冕为克罗地亚与达尔马提亚国王')
d.add_relation(ZAC, SRB, 'merged_into', start='935', certainty=DI, source=W, note_en='Zahumlje under Časlav\'s Serbia after Michael (the DAI\'s coastal principalities)', note_zh='米哈伊洛之后扎胡姆列归恰斯拉夫之塞尔维亚（《帝国行政论》之沿海诸公国）')
d.add_relation(LPN, FRA, 'merged_into', start='822', certainty=PR, source=W + ';' + LIUD, note_en='The Frankish reconquest of Lower Pannonia', note_zh='法兰克收复下潘诺尼亚')
d.add_relation(DUK, BYZ, 'vassal_of', start='1131', end='1148', certainty=PR, source=W, note_en='Gradinja and Radoslav installed by the emperors as vassals (Ph2 d)', note_zh='格拉迪尼亚与拉多斯拉夫由皇帝立为藩属（Ph2 d）')
d.add_relation(DUK, RAS, 'merged_into', start='1148', certainty=PR, source=W + ';' + FMG, note_en='Uroš II and Desa of Raška took most of Duklja; it became a crown land (Zeta)', note_zh='拉什卡之乌罗什二世与德萨取杜克利亚大部，成为王室领地（泽塔）')
d.add_relation(RAS, DUK, 'split_from', start='1091', certainty=PR, source=W, note_en='Vukan, set over Raška by Bodin (1083), became independent after Bodin\'s capture', note_zh='武坎由博丁立于拉什卡（1083年），博丁被俘后独立')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase (areas in thousand km²; Cliopatria v0.21 peaks where it draws the polity)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
MEAS = {
  BUL: [M(190.3, 750, 'Cliopatria "First Bulgarian Empire" 705–805, between the Balkan range and the Danube with Wallachia', 'Cliopatria“First Bulgarian Empire”705—805年，巴尔干山脉与多瑙河之间连同瓦拉几亚', 1, 750, 'Bulgars and Slavs', '保加尔人与斯拉夫人', **G),
        M(428.3, 855, 'Cliopatria "First Bulgarian Empire" 850–859, with the Avar lands and Macedonia', 'Cliopatria“First Bulgarian Empire”850—859年，含原阿瓦尔之地与马其顿', 2, 855, 'with the conquests of Krum and Presian', '含克鲁姆与普雷西安之征服', **G),
        M(425.1, 885, 'Cliopatria "First Bulgarian Empire" 884–895', 'Cliopatria“First Bulgarian Empire”884—895年', 2.2, 885, 'Christian Bulgaria', '基督教化之保加利亚', **G),
        M(426.8, 898, 'Cliopatria "First Bulgarian Empire" 898–899 (420.7 with Serbia in 926–935)', 'Cliopatria“First Bulgarian Empire”898—899年（926—935年含塞尔维亚为420.7）', 2.5, 920, 'Simeon\'s realm', '西美昂之疆域', **G),
        M(420.7, 930, 'Cliopatria "First Bulgarian Empire" 926–935', 'Cliopatria“First Bulgarian Empire”926—935年', 2.4, 940, 'under Peter I', '彼得一世时期', **G),
        M(276.4, 995, 'Cliopatria "First Bulgarian Empire" 990–999, the western realm (226.2 in 970–979)', 'Cliopatria“First Bulgarian Empire”990—999年，西部之国（970—979年为226.2）', 1.5, 990, 'the western lands', '西部诸地', **G),
        M(281.1, 1001, 'Cliopatria "First Bulgarian Empire" 1000–1002, Samuel\'s widest extent', 'Cliopatria“First Bulgarian Empire”1000—1002年，萨穆伊尔之最大疆域', 1.6, 1001, 'Samuel\'s realm', '萨穆伊尔之疆域', **G)],
  SRB: [M(37.8, 865, 'Cliopatria "Principality of Serbia" 860–910 (36.3 in 850–859)', 'Cliopatria“Principality of Serbia”860—910年（850—859年为36.3）', 0.2, 850, 'the Serbian župas', '塞尔维亚诸茹帕', **G),
        M(61.3, 923, 'Cliopatria "Principality of Serbia" 922–925', 'Cliopatria“Principality of Serbia”922—925年', 0.3, 900, 'the principality with Bosnia', '含波斯尼亚之公国', **G),
        M(61.0, 940, 'Cliopatria "Principality of Serbia" 936–959', 'Cliopatria“Principality of Serbia”936—959年', 0.28, 940, 'Časlav\'s principality', '恰斯拉夫之公国', **G)],
  CRO: [M(20.9, 860, 'Cliopatria "Duchy of Croatia" 850–875, Dalmatian Croatia', 'Cliopatria“Duchy of Croatia”850—875年，达尔马提亚克罗地亚', 0.2, 860, 'the eleven župas of the DAI', '《帝国行政论》之十一茹帕', **G),
        M(21.5, 915, 'Cliopatria "Duchy of Croatia" 911–921 (the DAI\'s army figures suggest more)', 'Cliopatria“Duchy of Croatia”911—921年（《帝国行政论》兵数显示更大）', 0.25, 915, 'Dalmatian Croatia', '达尔马提亚克罗地亚', **G),
        M(92.8, 995, 'Cliopatria "Kingdom of Croatia" 990–999, with Pannonian Croatia (55.5 in 926–935)', 'Cliopatria“Kingdom of Croatia”990—999年，含潘诺尼亚克罗地亚（926—935年为55.5）', 0.5, 960, 'the kingdom', '王国', **G),
        M(90.4, 1020, 'Cliopatria "Kingdom of Croatia" 1000–1017', 'Cliopatria“Kingdom of Croatia”1000—1017年', 0.6, 1030, 'the kingdom', '王国', **G),
        M(90.4, 1070, 'Cliopatria "Kingdom of Croatia" 1018–1084; the Dalmatian cities under the crown from 1069 not drawn', 'Cliopatria“Kingdom of Croatia”1018—1084年；1069年起归王权之达尔马提亚诸城未绘', 0.7, 1070, 'with the Dalmatian cities', '含达尔马提亚诸城', **G),
        M(90.4, 1080, 'Cliopatria "Kingdom of Croatia" 1018–1084 (70.1 in 1085–1093)', 'Cliopatria“Kingdom of Croatia”1018—1084年（1085—1093年为70.1）', 0.7, 1080, 'Zvonimir\'s kingdom', '兹沃尼米尔之王国', **G),
        M(35.5, 1095, 'Cliopatria "Kingdom of Croatia" 1094–1098, the south without Slavonia', 'Cliopatria“Kingdom of Croatia”1094—1098年，不含斯拉沃尼亚之南部', 0.3, 1095, 'the lands of Petar Snačić', '佩塔尔·斯纳契奇所据之地', **G)],
  ZAC: [M(12, 920, 'Zahumlje with Travunia and part of Duklja; Cliopatria draws no Zahumlje', '扎胡姆列连同特拉武尼亚与杜克利亚之一部；Cliopatria未绘扎胡姆列', 0.08, 920, 'the Zachlumians and their neighbours', '扎胡姆列人及其邻人')],
  LPN: [M(35, 820, 'the Sava–Drava interfluve around Sisak; Cliopatria draws no Lower Pannonia', '锡萨克周围萨瓦河与德拉瓦河之间；Cliopatria未绘下潘诺尼亚', 0.15, 820, 'the Pannonian Slavs', '潘诺尼亚斯拉夫人')],
  DUK: [M(28.3, 1066, 'Cliopatria "Great Principality of Duklja" 1066–1071 (8.6 in 1056–1065)', 'Cliopatria“Great Principality of Duklja”1066—1071年（1056—1065年为8.6）', 0.2, 1060, 'Duklja, Travunia and Zahumlje', '杜克利亚、特拉武尼亚与扎胡姆列', **G),
        M(50.0, 1085, 'Cliopatria "Kingdom of Duklja" 1085–1093, with Raška and Bosnia as vassals', 'Cliopatria“Kingdom of Duklja”1085—1093年，含拉什卡与波斯尼亚藩属', 0.3, 1085, 'Bodin\'s realm', '博丁之疆域', **G),
        M(9.0, 1110, 'Cliopatria "Kingdom of Duklja" 1094–1125', 'Cliopatria“Kingdom of Duklja”1094—1125年', 0.1, 1110, 'Duklja proper', '杜克利亚本部', **G),
        M(9.0, 1135, 'Cliopatria "Kingdom of Duklja" 1126–1138', 'Cliopatria“Kingdom of Duklja”1126—1138年', 0.08, 1135, 'the reduced principality', '缩小之亲王国', **G)]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
OURS = set()
ALL = (BUL, SRB, CRO, ZAC, LPN, DUK)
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
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same Cliopatria layer and rough estimate in successive phases).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（相继阶段之同一Cliopatria图层与粗略估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 8. events (§4a): non-derived phase boundaries, starts and ends, main wars; existing events linked
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
PH_, ST_, EN_ = 'phase', 'start', 'end'
EVS = [
    ('Byzantine–Bulgarian treaty of 681', '681年拜占庭—保加利亚条约', 'evt.treaty', 681, 681, [(BUL, 'party', ST_), (BYZ, 'party', '')], 'After the battle of Ongal (680) Constantine IV recognised Asparuh\'s state south of the Danube and paid it an annual tribute.', '翁加尔之役（680年）后君士坦丁四世承认阿斯帕鲁赫于多瑙河以南之国，并岁纳贡金。', {'source': W + ';' + BR_BUL}),
    ('Battle of Pliska', '普利斯卡战役', 'evt.battle', 811, 811, [(BUL, 'party', ''), (BYZ, 'party', '')], 'Krum destroyed the army of Nikephoros I in the passes (26 July 811); the emperor was killed and his skull made into a cup.', '克鲁姆于山口歼灭尼基弗鲁斯一世之军（811年7月26日）；皇帝被杀，头骨被制为酒杯。', {'wikidata': 'Q403416'}),
    ('Christianization of Bulgaria', '保加利亚基督教化', 'evt.conversion', 864, 864, [(BUL, 'party', PH_)], 'Boris I was baptised with the Byzantine emperor Michael III as godfather (864/865) and took the title of knyaz.', '鲍里斯一世受洗，拜占庭皇帝米海尔三世为教父（864/865年），改称亲王。', {'wikidata': 'Q1281955', 'source': W + ';' + BR_BUL}),
    ('Council of Preslav', '普雷斯拉夫会议', 'evt.reform', 893, 893, [(BUL, 'party', PH_)], 'The council deposed Vladimir, raised Simeon, moved the capital to Preslav and made Slavonic the language of church and state.', '会议废弗拉基米尔、立西美昂，迁都普雷斯拉夫，以斯拉夫语为教会与国家语言。', {'wikidata': 'Q1261067'}),
    ('Battle of Achelous (917)', '阿谢洛斯之役（917年）', 'evt.battle', 917, 917, [(BUL, 'party', ''), (BYZ, 'party', '')], 'Simeon I routed the Byzantine army of Leo Phokas near Anchialus (20 August 917).', '西美昂一世于安基阿洛斯附近大破利奥·福卡斯所率拜占庭军（917年8月20日）。', {'wikidata': 'Q658731'}),
    ('Siege of Preslav (971)', '普雷斯拉夫之围（971年）', 'evt.siege', 971, 971, [(BUL, 'affected', PH_), (BYZ, 'party', '')], 'John Tzimiskes took Preslav from Sviatoslav\'s Rus\' garrison and carried off Boris II; eastern Bulgaria became Byzantine.', '约翰·齐米斯基斯自斯维亚托斯拉夫之罗斯守军手中取普雷斯拉夫，掳鲍里斯二世；保加利亚东部归拜占庭。', {'source': W + ';' + BR_BUL}),
    ('Byzantine conquest of Bulgaria', '拜占庭征服保加利亚', 'evt.war', 968, 1018, [(BUL, 'affected', EN_), (BYZ, 'party', '')], 'From Sviatoslav\'s invasion and Tzimiskes\' war (968–971) to Basil II\'s campaigns against Samuel and his successors, ending with the surrender of 1018.', '自斯维亚托斯拉夫入侵与齐米斯基斯之战（968—971年）至巴西尔二世征讨萨穆伊尔及其继承者，以1018年之投降告终。', {'wikidata': 'Q2817295', 'source': W + ';' + BR_BUL}),
    ('Bulgar–Serb War (839–842)', '保加尔—塞尔维亚战争（839—842年）', 'evt.war', 839, 842, [(SRB, 'party', ''), (BUL, 'party', '')], 'Presian I invaded Serbia; Vlastimir\'s army drove the Bulgars out after three years.', '普雷西安一世入侵塞尔维亚；三年后弗拉斯蒂米尔之军逐出保加尔人。', {}),
    ('Christianization of the Serbs', '塞尔维亚人基督教化', 'evt.conversion', 870, 870, [(SRB, 'party', PH_)], 'Missionaries sent by Basil I baptised the Serbian princes (by about 870); the bishopric of Ras was founded.', '巴西尔一世所遣传教士为塞尔维亚诸亲王施洗（约870年前）；设拉斯主教区。', {'certainty': PR, 'start_precision': 'circa'}),
    ('Bulgarian–Serbian wars of 917–924', '917—924年保加利亚—塞尔维亚战争', 'evt.war', 917, 924, [(SRB, 'affected', EN_), (BUL, 'party', '')], 'Simeon captured Petar (917), set up and deposed princes, and in 924 took the župans captive and annexed Serbia.', '西美昂擒彼得（917年），扶立并废黜诸亲王，924年拘诸茹潘、吞并塞尔维亚。', {'wikidata': 'Q19902017'}),
    ('Venetian–Croatian treaty of 839', '839年威尼斯—克罗地亚条约', 'evt.treaty', 839, 839, [(CRO, 'party', ST_), (VEN, 'party', '')], 'Doge Pietro Tradonico, sailing against the Slavs, made peace with Prince Mislav at St Martin (John the Deacon).', '总督彼得罗·特拉多尼科出征斯拉夫人，于圣马丁与米斯拉夫亲王议和（执事约翰）。', {'source': W + ';' + BR_CRO}),
    ('Papal recognition of Branimir', '教宗承认布拉尼米尔', 'evt.independence', 879, 879, [(CRO, 'party', PH_)], 'Pope John VIII blessed Duke Branimir, his authority and his people (letters of May–June 879).', '教宗约翰八世为布拉尼米尔公爵及其权力与人民祝福（879年5—6月书信）。', {}),
    ('First Council of Split', '第一次斯普利特会议', 'evt.religious', 925, 925, [(CRO, 'party', PH_), (ZAC, 'party', '')], 'Called by Pope John X on the Slavonic liturgy and the sees of Croatia and Byzantine Dalmatia; its acts name Tomislav king.', '教宗约翰十世召开，议斯拉夫语礼拜及克罗地亚与拜占庭达尔马提亚诸主教区；会议文书称托米斯拉夫为王。', {'source': W + ';' + BR_CRO}),
    ('Battle of the Bosnian Highlands', '波斯尼亚高地之役', 'evt.battle', 926, 926, [(CRO, 'party', ''), (BUL, 'party', '')], 'Tomislav\'s army destroyed the Bulgarian army sent by Simeon (DAI).', '托米斯拉夫之军歼灭西美昂所遣保加利亚军（《帝国行政论》）。', {'wikidata': 'Q854523'}),
    ('Venetian expedition to Dalmatia (1000)', '威尼斯远征达尔马提亚（1000年）', 'evt.invasion', 1000, 1000, [(CRO, 'affected', PH_), (VEN, 'party', '')], 'Doge Pietro II Orseolo received the homage of the Dalmatian cities and islands and took the title of Duke of Dalmatia.', '总督彼得罗二世·奥尔塞奥洛受达尔马提亚诸城与岛屿之效忠，取达尔马提亚公爵称号。', {}),
    ('Battle of Gvozd Mountain', '格沃兹德山之役', 'evt.battle', 1097, 1097, [(CRO, 'affected', EN_), (HUN, 'party', '')], 'Coloman\'s army defeated and killed Petar Snačić; the Hungarian kings took the Croatian crown.', '科洛曼之军击败并杀佩塔尔·斯纳契奇；匈牙利诸王遂取克罗地亚王冠。', {'wikidata': 'Q842361', 'source': W + ';' + BR_CRO}),
    ('Ljudevit\'s rebellion', '柳德维特起事', 'evt.revolt', 819, 822, [(LPN, 'party', ST_), (FRA, 'party', '')], 'Ljudevit rose against Margrave Cadolah (819), defeated Borna on the Kupa and held out against three Frankish invasions until he fled Sisak (822).', '柳德维特起兵反抗卡多拉赫边伯（819年），于库帕河败博尔纳，抵御法兰克三次入侵，至822年出奔锡萨克。', {'source': W + ';' + LIUD}),
    ('Revolt of Stefan Vojislav', '斯特凡·沃伊斯拉夫起事', 'evt.revolt', 1040, 1040, [(DUK, 'party', ST_), (BYZ, 'party', '')], 'Escaped from Constantinople (1039), Vojislav took Byzantine districts, seized the imperial gold ship and defeated Georgios Probatas\' army (c. 1040).', '沃伊斯拉夫自君士坦丁堡逃归（1039年），夺拜占庭诸区，截帝国运金船，击败乔治·普罗巴塔斯之军（约1040年）。', {'certainty': PR, 'start_precision': 'circa', 'source': W + ';' + FMG}),
    ('Battle of Bar', '巴尔之役', 'evt.battle', 1042, 1042, [(DUK, 'party', ''), (BYZ, 'party', '')], 'Vojislav ambushed and routed the strategos of Dyrrhachium and his Slavic vassals in the mountains (1042 or 1043).', '沃伊斯拉夫于山中伏击并击溃都拉基乌姆将军及其斯拉夫藩属（1042或1043年）。', {'wikidata': 'Q3442989'}),
    ('Uprising of Georgi Voyteh', '格奥尔基·沃伊特赫起义', 'evt.revolt', 1072, 1072, [(DUK, 'party', ''), (BYZ, 'affected', '')], 'Bulgarian nobles at Prizren proclaimed Mihailo\'s son Constantine Bodin tsar; the Byzantines crushed the revolt and captured him (1072–1073).', '普里兹伦之保加利亚贵族拥立米哈伊洛之子康斯坦丁·博丁为沙皇；拜占庭镇压起义并俘之（1072—1073年）。', {'wikidata': 'Q195805'}),
    ('Royal crown of Mihailo I', '米哈伊洛一世受王冠', 'evt.independence', 1077, 1077, [(DUK, 'party', PH_)], 'Pope Gregory VII sent insignia to Mihailo, whom his letter of January 1078 addresses as king of the Slavs.', '教宗格列高利七世遣使赐米哈伊洛王权标志，其1078年1月书信称之为斯拉夫人之王。', {'source': W + ';' + FMG}),
    ('Byzantine–Dukljan war (1131)', '拜占庭—杜克利亚战争（1131年）', 'evt.war', 1131, 1131, [(DUK, 'party', PH_), (BYZ, 'party', '')], 'In the second war with the Byzantines King Đorđe was defeated and imprisoned; the emperor installed Gradinja as a vassal.', '第二次与拜占庭之战中焦尔杰王战败被囚；皇帝立格拉迪尼亚为藩属。', {'certainty': PR}),
    ('Raškan conquest of Duklja', '拉什卡征服杜克利亚', 'evt.invasion', 1148, 1148, [(DUK, 'affected', EN_), (RAS, 'party', '')], 'Uroš II and Desa revolted against Byzantium and took over two thirds of Duklja and Trebinje; Radoslav kept the coast around Kotor.', '乌罗什二世与德萨反抗拜占庭，取杜克利亚与特雷比涅三分之二；拉多斯拉夫仅保科托尔一带海岸。', {'certainty': PR, 'start_precision': 'circa'}),
    ('Uprising of Peter Delyan', '彼得·德良起义', 'evt.revolt', 1040, 1041, [(BYZ, 'affected', '')], 'Peter Delyan, claiming descent from Samuel, was proclaimed tsar at Belgrade; the rebels took Skopje and Dyrrhachium until Alusian\'s betrayal and the defeat at Ostrovo (1041).', '自称萨穆伊尔后裔之彼得·德良于贝尔格莱德称沙皇；起义者取斯科普里与都拉基乌姆，至阿卢西安背叛与奥斯特罗沃之败（1041年）。', {'wikidata': 'Q195812'}),
]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))
d.link_event('E04769', BUL, 'party', '', source=W)

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested for any of the six

# ------------------------------------------------------------------ 10. administrations (W10; screening C044, D6 a): the Byzantine provinces over the land of the batch's polities
ADM = []
for name_en, name_zh, typ, s, e, sp, ep, adm, nat, cc, q, cert, nen, nzh in [
        ('Byzantine Bulgaria: the themes of Bulgaria, Paristrion and Sirmium (1018–1185)', '拜占庭保加利亚：保加利亚、帕里斯特隆与锡尔米乌姆军区（1018—1185年）', 'colony', 1018, 1185, '', '', BYZ, BUL,
         'BGR;MKD;SRB;ROU;GRC;ALB;XKX', 'Q1003703', C,
         'The land of the First Bulgarian Empire after Basil II\'s conquest: the theme of Bulgaria under a strategos at Skopje, Paristrion (Paradounavon) on the lower Danube and Sirmium in the north-west (lost to Hungary 1071), with the autocephalous archbishopric of Ohrid; the uprisings of 1040–1041 and 1072 failed, until the rising of Asen and Peter (1185; P00545).',
         '巴西尔二世征服后保加利亚第一帝国之地：以斯科普里将军统辖之保加利亚军区、多瑙河下游之帕里斯特隆（帕拉多瑙）与西北之锡尔米乌姆（1071年失于匈牙利），并有自主之奥赫里德大主教区；1040—1041年与1072年之起义均告失败，至阿森与彼得起事（1185年；P00545）。'),
        ('Byzantine Catepanate of Ras (971–976)', '拜占庭拉斯督军区（971—976年）', 'colony', 971, 976, 'circa', '', BYZ, SRB, 'SRB', 'Q1312068', PR,
         'A Byzantine catepanate in central Serbia set up after John Tzimiskes\' conquest of Bulgaria (a seal of its strategos); it collapsed in the Cometopuli rising after 976.',
         '约翰·齐米斯基斯征服保加利亚后于塞尔维亚中部所设之拜占庭督军区（有其将军之印）；976年后于科梅托普里家族起事中瓦解。'),
        ('Byzantine Serbia under the strategoi after the conquest of Bulgaria (1018–c. 1060)', '征服保加利亚后诸将军治下之拜占庭塞尔维亚（1018—约1060年）', 'colony', 1018, 1060, '', 'circa', BYZ, SRB, 'SRB;MNE;XKX', '', DI,
         'Inland Serbia under the strategos of Sirmium and the strategoi "of Serbia", with local župans as vassals (the župan of Raška at Bar, 1042), until Mihailo of Duklja took Raška in the 1060s; Duklja broke away c. 1040 (P02130).',
         '塞尔维亚内陆由锡尔米乌姆将军与“塞尔维亚”诸将军统辖，地方茹潘为藩属（1042年巴尔之役中之拉什卡茹潘），至1060年代杜克利亚之米哈伊洛取拉什卡；杜克利亚约1040年脱离（P02130）。'),
        ('Byzantine Dalmatia: the archontate and theme of Dalmatia (537–1069)', '拜占庭达尔马提亚：达尔马提亚执政区与军区（537—1069年）', 'colony', 537, 1069, '', '', BYZ, OST, 'HRV;MNE', 'Q1071751', PR,
         'Dalmatia taken from the Ostrogoths in the Gothic War (535–537); after the Avar and Slav invasions the coastal cities (Zadar, Split, Trogir, Dubrovnik, Kotor) and islands under an archon at Zadar, a theme from Basil I (870s), Frankish only in 803–812; the Croatian kings held its titles under Stephen Držislav and Venice its homage from 1000, until Peter Krešimir IV was recognised as its supreme ruler (1069).',
         '哥特战争中自东哥特人手中取达尔马提亚（535—537年）；阿瓦尔与斯拉夫入侵后沿海诸城（扎达尔、斯普利特、特罗吉尔、杜布罗夫尼克、科托尔）与岛屿由驻扎达尔之执政官治理，巴西尔一世时（870年代）设军区，仅803—812年属法兰克；斯捷潘·德尔日斯拉夫时克罗地亚国王领其官衔，1000年起威尼斯受其效忠，至彼得·克雷希米尔四世获承认为其最高统治者（1069年）。')]:
    ADM.append(d.add_administration(name_en=name_en, name_zh=name_zh, type=typ, start=s, end=e, admin_polity_ids=adm, native_polity_id=nat, present_day_codes=cc,
                                    wikidata=q, certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep, source=W))

# ------------------------------------------------------------------ 11. records (exclusions.csv; D2 a, D4 a; C051, C072; the Delyan rising)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Duchy of Croatia under Frankish overlordship (c. 810–839)', '法兰克宗主权下之克罗地亚公国（约810—839年）', 810, 839, 'circa', '', 'i5_v3', CRO, W + ';' + BR_CRO,
         'Tested (S257, D2 a): Borna, duke of the Guduscani and of Dalmatia and Liburnia, was a vassal of Louis the Pious and fought Ljudevit for him (819–821); his nephew Vladislav was installed with the emperor\'s consent (821). No war or treaty of its own is recorded before Mislav\'s peace with Venice (839), from which P00328 counts (I5 V3, as the sāmanta reading, S151 R1). Under D2 b P00328 would start c. 810.',
         '已检验（S257，D2 a）：古杜斯卡尼人及达尔马提亚与利布尔尼亚公爵博尔纳为虔诚者路易之附庸，为其讨伐柳德维特（819—821年）；其侄弗拉迪斯拉夫经皇帝同意受立（821年）。米斯拉夫与威尼斯议和（839年）前无自身战争或条约之记载，P00328自此起算（I5 V3，同封臣解读，S151 R1）。依D2 b，P00328始于约810年。'),
        ('Pagania (the Narentine principality)', '帕加尼亚（纳伦塔公国）', 830, 1000, 'circa', 'circa', 'i4', SRB, W,
         'Tested (S257, screening C051; D4 a): the Narentine Slavs of the lower Neretva and the islands warred and made treaties with Venice from the 830s to 1000 (the doge killed in 887; tribute exacted in 948), but no succession of rulers is attested: John the Deacon names Drosaico, iudex of the Narentines, who made peace in 839 with part of them, and Ljudislav, who defeated the doge in 840, "possibly a successor or co-ruler"; Petar of Serbia annexed them (892–917), and later rulers are unnamed. The S128/S227 readings ask for two successive rulers in a contemporary record (i4). Under D4 b Pagania would be a polity c. 830–1000.',
         '已检验（S257，筛选C051；D4 a）：内雷特瓦河下游与诸岛之纳伦塔斯拉夫人自830年代至1000年与威尼斯交战并订约（887年杀总督；948年索取贡金），但无统治者继承之记载：执事约翰记纳伦塔人之法官德罗萨伊科于839年与其中一部议和，及840年击败总督之柳迪斯拉夫，“或为其继承者或共治者”；塞尔维亚之彼得曾吞并之（892—917年），其后统治者无名。S128/S227之解读要求同时代记载中有两代相继之统治者（i4）。依D4 b，帕加尼亚为约830—1000年之政权。'),
        ('Travunia under the Belojević župans (c. 850–c. 1050)', '贝洛耶维奇家族茹潘治下之特拉武尼亚（约850—约1050年）', 850, 1050, 'circa', 'circa', 'i5_v1', SRB, W,
         'Tested (S257, screening C051): Vlastimir gave the župa of Trebinje to his son-in-law Krajina, son of Beloje, to govern under his suzerainty, and Hvalimir and Čučimir held it "under the Serbian crown" (DAI); later it was ruled by Časlav, Jovan Vladimir, Byzantium and Duklja. Its rulers held office from the Serbian princes (I5 V1).',
         '已检验（S257，筛选C051）：弗拉斯蒂米尔以特雷比涅茹帕予其婿、贝洛耶之子克拉伊纳，于其宗主权下治理，赫瓦利米尔与丘契米尔“于塞尔维亚王权下”继任（《帝国行政论》）；其后先后归恰斯拉夫、约万·弗拉基米尔、拜占庭与杜克利亚。其统治者之职由塞尔维亚亲王授予（I5 V1）。'),
        ('Zahumlje under Ljutovid (c. 1039–1043)', '柳托维德治下之扎胡姆列（约1039—1043年）', 1039, 1043, 'circa', '', 'i5_v3', ZAC, W,
         'Tested (S257, screening C051): Ljutovid was "protospatharios epi tou Chrysotriklinou, hypatos, strategos of Serbia and Zahumlje" (1039), a Byzantine title-holder who led the emperor\'s coalition against Stefan Vojislav at Bar (1042–1043) and was overthrown by him. His war was the empire\'s (I5 V3).',
         '已检验（S257，筛选C051）：柳托维德为“金殿首席佩剑侍卫、执政官、塞尔维亚与扎胡姆列将军”（1039年），持拜占庭官衔，率皇帝之联军于巴尔讨伐斯特凡·沃伊斯拉夫（1042—1043年）而为其所推翻。其战争系帝国之战争（I5 V3）。'),
        ('Uprising of Peter Delyan (1040–1041)', '彼得·德良起义（1040—1041年）', 1040, 1041, '', '', 'i3', BUL, W,
         'Tested (S257, not in the screening): Peter Delyan, claiming descent from Samuel, was proclaimed tsar at Belgrade (1040); his rebels took Skopje and Dyrrhachium and raided Greece, but Delyan was blinded by his rival Alusian and the rising was crushed at Ostrovo and Prilep (1041). It held no defined territory as a state for about a year (I3, S243 note: campaigning zones). Recorded with the First Bulgarian Empire (P00293), whose restoration it sought.',
         '已检验（S257，筛选外）：自称萨穆伊尔后裔之彼得·德良于贝尔格莱德称沙皇（1040年）；起义者取斯科普里与都拉基乌姆并侵掠希腊，然德良为其对手阿卢西安刺瞎，起义于奥斯特罗沃与普里莱普被镇压（1041年）。未以国家身份据有确定领土约一年（I3，S243注：战区）。与其所欲恢复之保加利亚第一帝国（P00293）一并记录。'),
        ('Kingdom of Croatia within the Hungarian crown (1102–1918)', '匈牙利王冠下之克罗地亚王国（1102—1918年）', 1102, 1918, '', '', 'i1', HUN, W + ';' + BR_CRO,
         'Recorded (S257, screening C072): after Coloman\'s coronation at Biograd (1102) Croatia kept its Sabor, its ban and its law, but the ban was the king\'s appointee and its wars and treaties were Hungary\'s and, from the Cetin election (1527), the Habsburgs\'; the union is called "unequal" by modern historiography. Not de facto independent (I1). P00328 ends in 1097.',
         '已记录（S257，筛选C072）：科洛曼于比奥格勒加冕（1102年）后克罗地亚保有其议会、班与法律，然班由国王任命，其战争与条约属匈牙利，自切廷选举（1527年）起属哈布斯堡；现代史学称之为“不平等”之联合。非事实独立（I1）。P00328终于1097年。')]:
    XS.append(d.add_exclusion(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren, reason_zh=rzh))

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, cloned 2026-11-21)
for pid_, name, rel, q, nen, nzh in [
        (BUL, 'First Bulgarian Empire', 'same', 'Q203817', 'Snapshots 682–1017 (103.9 to 428.3 thousand km² in 850–859)', '快照682—1017年（10.39万至850—859年42.83万平方公里）'),
        (SRB, 'Principality of Serbia', 'same', 'Q1311990', 'Snapshots 768–961 (24.3 to 61.3 thousand km²; date_check: Cliopatria starts in 768, the polity c. 830 (D1 a), and draws no gap for 924–927)', '快照768—961年（2.43万至6.13万平方公里；date_check：Cliopatria始于768年，本政权约830年（D1 a），且未绘924—927年之中断）'),
        (CRO, 'Duchy of Croatia', 'contains', 'Q2576305', 'Snapshots 741–925 (20.7 to 21.5 thousand km²); only 839–925 fall inside the polity (date_check: the years before 839 are recorded, D2 a)', '快照741—925年（2.07万至2.15万平方公里）；仅839—925年在本政权之内（date_check：839年前已记录，D2 a）'),
        (CRO, 'Kingdom of Croatia', 'contains', 'Q858841', 'Snapshots 926–1098 (35.5 to 92.8 thousand km²; date_check: Cliopatria continues to 1098, the polity ends in 1097)', '快照926—1098年（3.55万至9.28万平方公里；date_check：Cliopatria延至1098年，本政权终于1097年）'),
        (DUK, 'Great Principality of Duklja', 'contains', 'Q1252942', 'Snapshots 1056–1071 (8.6 to 28.3 thousand km²)', '快照1056—1071年（0.86万至2.83万平方公里）'),
        (DUK, 'Kingdom of Duklja', 'contains', 'Q1252942', 'Snapshots 1072–1138 (9.0 to 50.0 thousand km²; date_check: Cliopatria ends in 1138, the polity c. 1148)', '快照1072—1138年（0.9万至5万平方公里；date_check：Cliopatria止于1138年，本政权约1148年）')]:
    d.set_crosswalk(pid_, name, relation=rel, wikidata=q, note_en=nen, note_zh=nzh, source=CLIO)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Western Qin (no. 6: C C C C C C, a typical small state); Rouran Khaganate 461–520 (no. 12: C B D C C C); Kamakura shogunate
# 1221–1274 (no. 5: C B B C B C); Kingdom of Benin 1440–1600 (no. 18: B B B B B B); Republic of Venice 1205–1508 (no. 21: A B A B A B).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LTD = ('C', 'Limited evidence; a typical small principality of its age assumed (G5).', '证据有限；按同期典型小公国评定（G5）。')
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
RT = {BUL: [
    CC(g('C', 'Farming and herding with Byzantine tribute and trade treaties.', '农牧业，辅以拜占庭贡金与通商条约。'), g('B', 'Tervel relieved Constantinople (718); held off Constantine V.', '泰尔韦尔解君士坦丁堡之围（718年）；抵御君士坦丁五世。'),
       g('C', 'The Madara Rider and Greek inscriptions.', '马达拉骑士浮雕与希腊文铭文。'), NT,
       g('C', 'Clan contests; nine khans in 753–777.', '氏族争立；753—777年间九位可汗。'), g('C', 'Ordinary for its time.', '同时代一般水平。')),
    CC(g('C', 'Agrarian base; plunder and Byzantine trade.', '农业为本；掠夺与拜占庭贸易。'), g('B', 'Killed Nikephoros I (811); destroyed the Avar remnant; reached Constantinople.', '杀尼基弗鲁斯一世（811年）；灭阿瓦尔残部；兵临君士坦丁堡。'),
       g('C', 'Omurtag\'s inscriptions and the palaces of Pliska.', '奥穆尔塔格铭文与普利斯卡宫殿。'), NT,
       g('B', 'Krum\'s written laws; Omurtag\'s central government and komites.', '克鲁姆成文法；奥穆尔塔格之中央政府与伯爵。'), g('C', 'Ordinary for its time.', '同时代一般水平。')),
    CC(g('C', 'Agrarian economy at peace with Byzantium.', '与拜占庭和平下之农业经济。'), g('C', 'Lost wars with the Serbs and Croats; held its borders.', '败于塞尔维亚人与克罗地亚人；守住疆界。'),
       g('B', 'Methodius\' disciples founded the Ohrid and Preslav schools (886).', '美多德门徒创奥赫里德与普雷斯拉夫学派（886年）。'), NT,
       g('B', 'An autocephalous church organised; the boyars\' revolt crushed.', '组织自主教会；镇压贵族叛乱。'), g('C', 'Ordinary for its time.', '同时代一般水平。')),
    CC(g('B', 'Preslav\'s crafts; fought a war over the Thessalonica market (894).', '普雷斯拉夫手工业；为塞萨洛尼基市场开战（894年）。'), g('A', 'Achelous (917); dominated the Balkans and threatened Constantinople.', '阿谢洛斯之役（917年）；称雄巴尔干、威胁君士坦丁堡。'),
       g('A', 'The Preslav school spread Cyrillic and Slavonic letters to the Serbs and Rus\'.', '普雷斯拉夫学派将西里尔字母与斯拉夫文学传至塞尔维亚人与罗斯。'), g('C', 'Preslav ceramics; otherwise standard techniques.', '普雷斯拉夫陶瓷；余皆通行技术。'),
       g('B', 'Imperial court and church; power rested on Simeon.', '帝国宫廷与教会；权力系于西美昂。'), g('C', 'Long wars burdened the peasants.', '长期战争加重农民负担。')),
    CC(g('C', 'Peace and trade, then Rus\' and Magyar devastation.', '先和平通商，后遭罗斯与马扎尔蹂躏。'), g('D', 'Could not stop the Magyars or Sviatoslav (968–971).', '无力阻挡马扎尔人与斯维亚托斯拉夫（968—971年）。'),
       g('B', 'The patriarchate recognised; Bogomilism and Slavonic letters.', '牧首区获承认；鲍格米勒派与斯拉夫文学。'), NT,
       g('B', 'Recognised tsardom; revolts of Peter\'s brothers.', '沙皇国获承认；彼得诸弟叛乱。'), g('C', 'Ordinary; Bogomil protest against the boyars.', '一般水平；鲍格米勒派反对贵族。')),
    CC(g('C', 'War economy of the western lands.', '西部诸地之战时经济。'), g('B', 'Samuel beat Basil II at Trajan\'s Gate (986).', '萨穆伊尔于图拉真门击败巴西尔二世（986年）。'),
       g('C', 'Church life continued at Ohrid and Prespa.', '奥赫里德与普雷斯帕之教会生活延续。'), NT,
       g('C', 'Military rule by the Cometopuli for absent tsars.', '科梅托普里家族为不在位之沙皇行军事统治。'), g('C', 'Ordinary, under constant war.', '一般水平，战事不断。')),
    CC(g('C', 'War economy under Byzantine attrition.', '拜占庭消耗战下之战时经济。'), g('C', 'Raided to Dalmatia (998); destroyed at Kleidion (1014).', '远袭达尔马提亚（998年）；克雷迪昂之战覆没（1014年）。'),
       g('C', 'The Ohrid patriarchate; Ivan Vladislav\'s Bitola inscription.', '奥赫里德牧首区；伊万·弗拉迪斯拉夫之比托拉铭文。'), NT,
       g('C', 'Personal rule; a murder within the house (1015).', '个人统治；家族内弑君（1015年）。'), g('D', 'Mass blinding and devastation in the last war.', '末期战争中大规模刺瞎与破坏。'))],
  SRB: [
    CC(LTD, g('C', 'Repelled the Bulgars (839–842, 853) without expanding.', '击退保加尔人（839—842年、853年），未曾扩张。'), g('D', 'Pagan and unlettered; known only from the DAI.', '奉多神教、无文字；仅见于《帝国行政论》。'), NT,
       g('C', 'Rule through župans and the princely kin.', '经茹潘与亲王亲族统治。'), LTD),
    CC(LTD, g('C', 'Held its land until annexed by Simeon (924).', '守土至为西美昂吞并（924年）。'), g('C', 'Christianity, the bishopric of Ras and Slavonic liturgy.', '基督教、拉斯主教区与斯拉夫语礼拜。'), NT,
       g('D', 'Dynastic wars and princes set up by Bulgaria and Byzantium.', '王朝内战，诸亲王由保加利亚与拜占庭扶立。'), LTD),
    CC(LTD, g('C', 'Defended the restored principality as a Byzantine ally.', '作为拜占庭盟友守卫复建之公国。'), g('C', 'Christian principality; little record.', '基督教公国；记载甚少。'), NT,
       g('C', 'Personal rule of Časlav over the župans.', '恰斯拉夫对诸茹潘之个人统治。'), LTD)],
  CRO: [
    CC(LTD, g('C', 'Trpimir raided the Byzantine cities and held off Boris I.', '特尔皮米尔袭拜占庭诸城并抵御鲍里斯一世。'), g('C', 'Latin charters, churches and the Rižinice monastery.', '拉丁文特许状、教堂与里日尼采修道院。'), NT,
       g('C', 'Rule through župans; usurpations in 864 and 878–879.', '经茹潘统治；864年与878—879年篡位。'), LTD),
    CC(g('C', 'Tribute from the Dalmatian cities and Venetian shipping.', '收取达尔马提亚诸城与威尼斯船只之贡金。'), g('B', 'A large army and fleet (DAI); repelled the Magyars.', '军队与舰队庞大（《帝国行政论》）；击退马扎尔人。'), g('C', 'Latin inscriptions and Glagolitic beginnings.', '拉丁文铭文与格拉哥里字母之初创。'), NT,
       g('C', 'Ducal rule through župans.', '公爵经茹潘统治。'), LTD),
    CC(LTD, g('B', 'Destroyed Simeon\'s army in the Bosnian Highlands (926).', '于波斯尼亚高地歼灭西美昂之军（926年）。'), g('C', 'The Councils of Split; Queen Helen\'s epitaph.', '斯普利特会议；海伦王后墓志。'), NT,
       g('C', 'Royal title, but civil wars in 949 and 997–1000.', '有王号，然949年与997—1000年内战。'), LTD),
    CC(LTD, g('C', 'Held its land while Venice took the coast.', '守住本土，沿海为威尼斯所取。'), g('C', 'Pre-Romanesque churches; Latin and Glagolitic letters.', '前罗马式教堂；拉丁文与格拉哥里文。'), NT,
       g('C', 'Co-kings and Venetian marriages.', '共治诸王与威尼斯联姻。'), LTD),
    CC(g('B', 'The Dalmatian cities and their trade under the crown.', '达尔马提亚诸城及其贸易归王权。'), g('B', 'Brought the Dalmatian cities and islands under his rule (1069).', '收达尔马提亚诸城与岛屿（1069年）。'), g('C', 'Church reform councils; Latin culture of the cities.', '教会改革会议；诸城之拉丁文化。'), NT,
       g('B', 'Royal charters, bans and a court; "Croatia and Dalmatia".', '王室特许状、班与宫廷；“克罗地亚与达尔马提亚”。'), LTD),
    CC(g('B', 'Dalmatian trade continued under the crown.', '达尔马提亚贸易在王权下延续。'), g('C', 'Held its land until the Hungarian invasion (1091).', '守土至匈牙利入侵（1091年）。'), g('C', 'Papal coronation; Glagolitic inscriptions.', '教宗加冕；格拉哥里文铭文。'), NT,
       g('C', 'Papal vassalage; succession crisis from 1089.', '臣属教宗；1089年起继承危机。'), LTD),
    CC(LTD, g('D', 'Lost Slavonia and fell to Coloman at Gvozd.', '失斯拉沃尼亚，于格沃兹德败于科洛曼。'), g('C', 'The Baška tablet\'s age; little else.', '巴什卡石板之时代；余甚少。'), NT,
       g('D', 'Rival kings and Hungarian conquest.', '诸王并立与匈牙利征服。'), LTD)],
  ZAC: [
    CC(LTD, g('C', 'Seized a Venetian envoy and sacked Siponto (926).', '擒威尼斯使节，劫掠西蓬托（926年）。'), g('C', 'At the Council of Split; Latin ties to Rome.', '出席斯普利特会议；与罗马有拉丁文往来。'), NT,
       g('C', 'Personal rule of Michael over the Zachlumians.', '米哈伊洛对扎胡姆列人之个人统治。'), LTD)],
  LPN: [
    CC(LTD, g('B', 'Beat Cadolah and Borna and held off three Frankish armies.', '败卡多拉赫与博尔纳，抵御法兰克三路大军。'), g('D', 'Known only from the Frankish annals.', '仅见于法兰克年代记。'), NT,
       g('C', 'A duke with allied Slav tribes.', '公爵与联盟之斯拉夫部落。'), g('D', 'Frankish devastation and flight to the forts.', '法兰克之蹂躏，民众避入堡垒。'))],
  DUK: [
    CC(LTD, g('B', 'Routed the Byzantine coalition at Bar (1042); took Zahumlje.', '于巴尔击溃拜占庭联军（1042年）；取扎胡姆列。'), g('C', 'Frescoes at Ston; Latin and Greek charters.', '斯通壁画；拉丁文与希腊文特许状。'), NT,
       g('C', 'Princely rule with the brothers\' treaty (1046).', '亲王统治，兄弟订约（1046年）。'), LTD),
    CC(LTD, g('B', 'Bodin set vassals in Raška and Bosnia.', '博丁于拉什卡与波斯尼亚立藩属。'), g('C', 'The archbishopric of Bar (1089).', '巴尔大主教区（1089年）。'), NT,
       g('C', 'Vassal regions kept their own nobles.', '藩属地区各保其贵族。'), LTD),
    CC(LTD, g('D', 'Princes made and unmade by Raška and Byzantium.', '诸亲王由拉什卡与拜占庭废立。'), g('C', 'Little cultural output.', '文化产出甚少。'), NT,
       g('D', 'Chronic succession wars within the house.', '家族内继承战争不断。'), LTD),
    CC(LTD, g('D', 'Lost most of its land to Raška.', '大部领土失于拉什卡。'), g('C', 'Little cultural output.', '文化产出甚少。'), NT,
       g('C', 'Byzantine-installed princes.', '拜占庭所立之亲王。'), LTD)]}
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
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46); rulers inside spans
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', ADM)
