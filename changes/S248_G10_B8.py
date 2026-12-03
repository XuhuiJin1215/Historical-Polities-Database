"""S248 — S3-G10-B8: the Low Countries, Luxembourg and Monaco (standards v1.57; S239 R5 a). Adds the Burgundian State with the
Habsburg (Spanish) Netherlands, 1384–1714 (R5 a; D1 a: from Louis of Male's death, meeting Flanders' end), with the Austrian Netherlands,
1714–1794 recorded as provinces of the Archduchy of Austria (D2 b), and the Lordship of Monaco, 1419–1428, 1436–1524 (D4 a); records the
Frisian freedom (D5 a: no common government);
re-phases the Dutch Republic (the rubric anchor phase P00812-02 kept with its grades), the Batavian Republic, the Kingdom of the
Netherlands, Luxembourg (D3 a: from 1839), Belgium and Monaco; checks every legacy ruler row against the enwiki lists and an independent
list; Mulhouse stays recorded with the lesser associates (X0946); dated attributes, per-phase measures (Cliopatria v0.21, cloned
2026-11-20), personal unions, events, flags, administrations (W10), crosswalk and ratings.
PROPOSED 2026-11-20 (S248); APPLIED 2026-11-20 with D1 a, D2 b, D3 a, D4 a, D5 a (Xuhui). Report notes/sessions/2026-11-20-S248-G10-B8.md. Template: changes/S247_G10_B7b.py (adds) and
changes/S243_G10_B4.py (legacy re-phasing and ruler checks).

W11 (revised S199): the proposal carried the a outcomes; D2 b was written and tested at application (decided 2026-11-20).
Decisions (see the report):
  D1 The Burgundian State's start (S239 R5 a: "between 1384 and 1419"; Flanders ends 1384, S247): 'a' 1384 (Philip the Bold inherited
     Flanders, Artois, Rethel, Nevers and the Free County; the chambers of accounts of Lille and Dijon, 1386; nominal start 1363) |
     'b' 1419 (Montereau: Philip the Good's break with the crown), with Flanders extended to 1419 under the first two Valois dukes.
  D2 The Austrian Netherlands, 1714–1794 (S239 C095): 'a' a new polity (§3.1: transfer by treaty to another branch), a member of the
     Habsburg Monarchy's union (U0028), as the Spanish Netherlands were of the Spanish crowns (same councils, estates and governors-general)
     | 'b' recorded `i1` as a province of the Archduchy of Austria (P00726, as its span note reads; no administration row: a province is not a non-polity territory). CHOSEN.
  D3 Luxembourg's start (S239 §8): 'a' 1839 (Treaty of London: William I had governed the grand duchy as a province of the United
     Kingdom of the Netherlands, 1815–1830, and Belgium held all but the fortress, 1830–1839; administered apart from 1839) | 'b' 1815
     (Congress of Vienna: a separate state in law, in personal union).
  D4 The Grimaldi lordship of Monaco, 1419–1524 (S239 C082): 'a' added, 1419–1428 and 1436–1524 (Milanese rule 1428–1436 a gap), ending
     with the Spanish protection of Burgos and Tordesillas (1524, X0970) | 'b' recorded `i1` with X0970.
  D5 The Frisian freedom (S239 C071): 'a' recorded `non_polity` (self-governing districts without a common government; the Upstalsboom
     league met at intervals) | 'b' a polity c. 1156–1498 under the S227 R2 a reading of assembly communities.

Run from the repo root:  python changes/S248_G10_B8.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S248')
DATE = '2026-11-20'
W = 'enwiki'
WE = 'reg.west_europe'
CLIO = 'cliopatria'
DR, BAT, NL, LU, BE, MO = 'P00812', 'P00905', 'P00950', 'P00954', 'P00974', 'P00948'
LEG = [DR, BAT, NL, LU, BE, MO]
FRA, HRE, AUS, CAS, ARA, FLA, FR1, FEMP, GER2, GER3, SAR, GEN = ('P00339', 'P00338', 'P00726', 'P00579', 'P00539', 'P02088', 'P00904',
                                                             'P00920', 'P01035', 'P01073', 'P00870', 'P00502')
TAG = ('S3-G10-B8 (S248): ', 'S3-G10-B8（S248）：')

# ------------------------------------------------------------------ sources (search extracts read 2026-11-20)
B_PHB, EB_PHB, B_LUX, LUX_GOV, B_BAR, B_ANTW, WS_MON, GOUV_MC, HER_MON, ARCH_NL, TAC_NL, PARL_GER, MON_LU, GOV_LU, AP_JET, BELGA_DW, HF_AUN = (
    'britannica_philip_bold', 'eb1911_philip_bold', 'britannica_luxembourg_history', 'luxembourg_public_renaissance', 'britannica_barrier_treaties',
    'britannica_treaty_antwerp', 'worldstatesmen_monaco', 'gouv_mc_history', 'heraldica_monaco', 'archontology_netherlands', 'tacitus_netherlands',
    'parlement_com_gerlache', 'monarchie_lu_maria_anna', 'gouvernement_lu_accession_2025', 'ap_jetten_2026', 'belga_de_wever_2025',
    'historyfiles_austrian_netherlands')
for args in [
        (B_PHB, 'Encyclopaedia Britannica, "Philip II, duke of Burgundy" (read through a search extract, S248)', 'https://www.britannica.com/print/article/456013', DATE,
         'In 1384 Philip and his wife inherited Flanders, Artois, Rethel, Nevers, Franche-Comté and some lands in Champagne.'),
        (EB_PHB, 'Encyclopaedia Britannica (11th edition), "Philip the Bold" (wehd.com transcription; read through a search extract, S248)', 'https://wehd.com/bios/Philip_the_Bold.html', DATE,
         'In January 1384 the death of Louis of Mâle made Philip master of Flanders, Artois, Rethel and Nevers; in 1386 he created two chambres des comptes, at Dijon and at Lille.'),
        (B_LUX, 'Encyclopaedia Britannica, "History of Luxembourg" (read through search extracts, S248)', 'https://www.britannica.com/topic/history-of-Luxembourg', DATE,
         'William I accepted the partition only in 1839; from that year until 1867 the duchy was administered autonomously from the Netherlands.'),
        (LUX_GOV, 'Luxembourg government portal, "A country\'s renaissance" (read through a search extract, S248)', 'https://luxembourg.public.lu/en/society-and-culture/history/renaissance-dun-pays.html', DATE,
         'Even though Luxembourg was independent on paper, William I treated it as a Dutch province; the Treaty of London of 28 April 1839 imposed the division.'),
        (B_BAR, 'Encyclopaedia Britannica, "Barrier Treaties" (read through a search extract, S248)', 'https://www.britannica.com/event/Barrier-Treaties', DATE,
         'Three treaties of 1709–1715 gave the Dutch republic the right to garrison and govern certain towns along the southern boundary of the Spanish, subsequently Austrian, Netherlands.'),
        (B_ANTW, 'Encyclopaedia Britannica, "Treaty of Antwerp" (1715; read through a search extract, S248)', 'https://britannica.com/topic/Treaty-of-Antwerp', DATE,
         'The Treaty of Antwerp (1715) further provided that the Austrian administration of the southern Low Countries would remain essentially unchanged from the Spanish rule.'),
        (WS_MON, 'B. Cahoon, WorldStatesmen.org, "Monaco" (read through a search extract, S248)', 'https://worldstatesmen.org/Monaco.htm', DATE,
         'Genoese rule 1402–1419; Milanese rule 6 Oct 1428 – 18 Mar 1436; protectorate of France 1498–1524; under siege by Genoa 1506–1507; France recognises the sovereignty of Monaco 20 Feb 1512.'),
        (GOUV_MC, 'Gouvernement Princier de Monaco, history pages "The beginnings of independence", "International recognition", "Emancipation from Genoa" (read through search extracts, S248)',
         'https://www.gouv.mc/en/government-institutions/history-and-heritage/periods/the-beginnings-of-independence-middle-ages', DATE,
         'Jean Grimaldi infeudated Menton and Roquebrune to Savoy (1448); Charles VIII granted his protection; the Genoese siege lasted until 19 March 1507.'),
        (HER_MON, 'F. Velde, "Monaco" (heraldica.org; read through a search extract, S248)', 'https://heraldica.org/topics/national/monaco.htm', DATE,
         'Monaco broke away finally from Genoa in 1419; treaties with Florence (1424), Savoy (1428, 1448) and Milan (1477); sovereignty recognised by Savoy in 1489 and by the Pope in 1524.'),
        (ARCH_NL, 'archontology.org, "Netherlands" (heads of state and government; read through a search extract, S248)', 'https://archontology.org/nations/netherlands', DATE,
         'Lists of the Dutch heads of state 1813–1940 and 1945–2025 and of the earlier republican offices.'),
        (TAC_NL, 'Tacitus Historical Atlas, "Netherlands" (stadtholders and raads-pensioners; read through a search extract, S248)', 'https://tacitus.nu/historical-atlas/regents/benelux/netherlands.htm', DATE,
         'The United Netherlands were ruled alternately by a hereditary stadtholder or under republican forms by a raads-pensioner; the stadtholders were only those of Holland, Zeeland, Utrecht, Gelderland and Overijssel.'),
        (PARL_GER, 'Parlement.com, "Mr. E.C. De Gerlache" (read through a search extract, S248)', 'https://parlement.com/biografie/mr-ec-de-gerlache', DATE,
         'Minister without portfolio and chairman of the council of ministers from 26 February to 15 March 1831.'),
        (MON_LU, 'Cour grand-ducale, monarchie.lu, "HRH Grand Duchess Maria Anna" (read through a search extract, S248)',
         'https://monarchie.lu/en/luxembourg-monarchy/former-sovereigns/hrh-grand-duke-william-iv/hrh-grand-duchess-maria-anna', DATE,
         'In 1908 the Grand Duke was forced to appoint Grand Duchess Maria Anna as his representative and then regent.'),
        (GOV_LU, 'Gouvernement du Grand-Duché de Luxembourg, "Accession to the Throne – 3 October 2025" (read through a search extract, S248)',
         'https://gouvernement.lu/en/actualites/toutes_actualites/articles/2025/10-octobre/03-avenement-trone.html', DATE,
         'Grand Duke Henri signed the act of abdication on 3 October 2025 and Grand Duke Guillaume was sworn in; Prime Minister Luc Frieden.'),
        (AP_JET, 'Associated Press, "New era of Dutch politics opens as Jetten is sworn in to lead minority coalition" (wtop.com, 23 February 2026; search extract, S248)',
         'https://wtop.com/europe/2026/02/a-new-era-for-dutch-politics-with-rob-jetten-set-to-be-sworn-in-as-prime-minister/', DATE,
         'King Willem-Alexander swore in a minority coalition led by Rob Jetten on 23 February 2026; he succeeded Dick Schoof.'),
        (BELGA_DW, 'Belga News Agency, "De Wever and ministers sworn in at Palace as new government takes office" (3 February 2025; search extract, S248)',
         'https://www.belganewsagency.eu/de-wever-and-ministers-sworn-in-at-palace-as-new-government-takes-office', DATE,
         'Bart De Wever and his government were sworn in before King Philippe; De Croo handed over power. In November 2026 the King refused his resignation.'),
        (HF_AUN, 'History Files, "Austrian Netherlands" (read through a search extract, S248)', 'https://www.historyfiles.co.uk/KingListsEurope/WesternNetherlandsAustrian.htm', DATE,
         'The Antwerp Barrier Treaty (1715) kept Dutch garrisons in the barrier towns; list of the Austrian governors and their deputies, 1716–1794.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    n = abs((int(e) if e != '' else 2026) - int(s))
    if n < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if n > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
def ST(pid, no, en, zh, src, cert='probable', sp='exact', ep='exact', **kw):
    gap = en.startswith(('After a gap', 'After a dependency gap'))
    d.set_span(pid, no, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=('' if gap else TAG[0]) + en,
               note_zh=('' if gap else TAG[1]) + zh, **kw)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the English Wikipedia API, 2026-11-20)
for pid, lat, lon, q in [('place.amsterdam', '52.3728', '4.8936', 'Q727'), ('place.brussels', '50.8467', '4.3525', 'Q240'),
                         ('place.luxembourg', '49.6114', '6.13', 'Q1842'), ('place.monaco_city', '43.7309', '7.4241', 'Q55115'),
                         ('place.the_hague', '52.08', '4.31', 'Q36600')]:
    d.set_term('places', pid, lat=lat, lon=lon, wikidata=q, source=W, reason='coordinates and QID from the English Wikipedia API (S248)')
d.add_term('places', id='place.mechelen', en='Mechelen', zh='梅赫伦', note_en='Seat of the Great Council and the Parlement of Mechelen (1473) and of Margaret of Austria\'s court',
           note_zh='大议会与梅赫伦高等法院（1473年）驻地，奥地利的玛格丽特之宫廷所在', modern_en='Mechelen', modern_zh='梅赫伦', country='BEL', lat='51.0278', lon='4.4806',
           wikidata='Q162022', source=W)
d.add_term('ethnic_groups', id='eth.walloon', en='Walloon', zh='瓦隆', parent='eth.romance_peoples', level='people', wikidata='Q207066',
           note_en='The French-speaking people of southern Belgium', note_zh='比利时南部之法语族群', source=W)
d.add_term('titles', id='title.lady_lingzhu', en='Lady', zh='女领主', gender='f',
           note_en='A female lord in her own right (Claudine Grimaldi, lady of Monaco)', note_zh='自身享有领主之位之女性（摩纳哥女领主克洛迪娜·格里马尔迪）', source=W)
d.add_term('titles', id='title.prince_and_lord_of_the_netherlands', en='Prince and Lord of the Netherlands', zh='尼德兰亲王与领主', gender='m',
           note_en='The style under which the States General accepted Francis, duke of Anjou, as sovereign (Treaty of Plessis-lès-Tours, 1580)',
           note_zh='联省议会依普莱西-莱图尔条约（1580年）接受安茹公爵弗朗索瓦为君主时所用之称号', source=W)
KING, QUEEN, PRINCE, DUKE, DUCHESS, GDUKE, GDUCH = 'title.king', 'title.queen', 'title.prince', 'title.duke_gongjue', 'title.duchess', 'title.grand_duke', 'title.grand_duchess'
ARCHD, ARCHDS, REGT, QREG, GG, PM, STH, GP, LORD, LADY = ('title.archduke', 'title.archduchess', 'title.regent_shezheng', 'title.queen_regent', 'title.governor_general',
                                                       'title.prime_minister_shouxiang', 'title.stadtholder', 'title.grand_pensionary', 'title.lord_lingzhu', 'title.lady_lingzhu')

# ------------------------------------------------------------------ 1. adds (S239 R5 a; D1 a, D4 a)
def ADD(fields, spans, phases, src, why, codes):
    base = {'region_id': WE, 'lineage_id': '', 'qualifier_en': '', 'qualifier_zh': '', 'present_day_codes': codes, 'evidence_tier': 'A'}
    base.update(fields)
    return d.add_polity(fields=base, spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
def SP(s, e, sp, ep, cert, src, en, zh, tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}

# ---- Burgundian State and the Habsburg Netherlands, 1384–1714 (R5 a; D1 a)
BUR_PH = [
    P(1384, 1419, 'Philip the Bold and John the Fearless', '大胆腓力与无畏约翰',
      'From Louis of Male\'s death (1384): the chambers of accounts at Lille and Dijon (1386), Philip\'s share in the government of France, the marriages with the Wittelsbachs of Hainaut and Holland, John\'s murder of Louis of Orléans (1407) and the Armagnac–Burgundian war, until John was killed at Montereau (1419).',
      '自马勒的路易卒（1384年）起：里尔与第戎两审计院（1386年），腓力参与法国朝政，与埃诺及荷兰之维特尔斯巴赫家族联姻，约翰刺杀奥尔良的路易（1407年）与阿马尼亚克—勃艮第内战，至约翰于蒙特罗被杀（1419年）止。'),
    P(1419, 1467, 'Philip the Good', '好人腓力',
      'From Montereau (1419): the English alliance and the Treaty of Troyes (1420), Namur, Brabant (1430), Hainaut, Holland and Zeeland (1433) and Luxembourg (1443), the Order of the Golden Fleece (1430), the Peace of Arras (1435), the revolts of Bruges and Ghent, until his death (1467).',
      '自蒙特罗事件（1419年）起：英格兰同盟与特鲁瓦条约（1420年），那慕尔、布拉班特（1430年）、埃诺、荷兰与泽兰（1433年）及卢森堡（1443年），金羊毛骑士团（1430年），阿拉斯和约（1435年），布鲁日与根特之起事，至其卒（1467年）止。'),
    P(1467, 1477, 'Charles the Bold', '大胆查理',
      'From Charles\'s accession (1467): the sack of Liège (1468), the purchase of Guelders (1473), the Parlement of Mechelen (1473), the conquest of Lorraine (1475) and the Burgundian Wars, until his death at Nancy (1477).',
      '自查理即位（1467年）起：洗劫列日（1468年），购得海尔德兰（1473年），梅赫伦高等法院（1473年），征服洛林（1475年）与勃艮第战争，至其战死于南锡（1477年）止。'),
    P(1477, 1506, 'Mary, Maximilian and Philip the Handsome', '玛丽、马克西米利安与美男子腓力',
      'From Nancy (1477): Louis XI took the duchy of Burgundy and Picardy, the Great Privilege (1477), Mary\'s marriage to Maximilian, Guinegate (1479), Maximilian\'s regency and the Flemish revolts (1482–1492), the Treaty of Senlis (1493) and Philip\'s rule, until his death in Castile (1506).',
      '自南锡之役（1477年）起：路易十一取勃艮第公国与皮卡第，大特权（1477年），玛丽嫁马克西米利安，吉内加特之役（1479年），马克西米利安摄政与佛兰德诸起事（1482—1492年），桑利斯条约（1493年）与腓力亲政，至其卒于卡斯蒂利亚（1506年）止。'),
    P(1506, 1555, 'Charles V', '查理五世',
      'From Philip\'s death (1506): Margaret of Austria\'s governorship, Charles king of Spain (1516) and emperor (1519), Tournai, Friesland, Utrecht and Guelders added (1521–1543), French suzerainty over Flanders and Artois renounced (1526–1529), the Transaction of Augsburg (1548) and the Pragmatic Sanction (1549), until his abdication (1555).',
      '自腓力卒（1506年）起：奥地利的玛格丽特任总督，查理为西班牙国王（1516年）与皇帝（1519年），并入图尔奈、弗里斯兰、乌得勒支与海尔德兰（1521—1543年），法国放弃对佛兰德与阿图瓦之宗主权（1526—1529年），奥格斯堡协定（1548年）与国事诏书（1549年），至其退位（1555年）止。'),
    P(1555, 1581, 'Philip II and the Revolt', '腓力二世与起义',
      'From Charles V\'s abdication in Brussels (1555): the new bishoprics (1559), the iconoclastic fury (1566), Alba\'s Council of Troubles (1567), the revolt of Holland and Zeeland (1572), the Pacification of Ghent (1576), the Unions of Arras and Utrecht (1579), until the Act of Abjuration (1581).',
      '自查理五世于布鲁塞尔退位（1555年）起：新设诸主教区（1559年），破坏圣像运动（1566年），阿尔瓦之除乱委员会（1567年），荷兰与泽兰起义（1572年），根特协定（1576年），阿拉斯同盟与乌得勒支同盟（1579年），至誓绝法案（1581年）止。'),
    P(1581, 1621, 'Farnese and the Archdukes', '法尔内塞与大公夫妇',
      'From the Act of Abjuration (1581): Farnese\'s reconquest of Flanders and Brabant and the fall of Antwerp (1585), the cession of the Netherlands to Albert and Isabella as sovereigns (1598), Nieuwpoort and Ostend (1600–1604), the Twelve Years\' Truce (1609), until Albert\'s death (1621).',
      '自誓绝法案（1581年）起：法尔内塞收复佛兰德与布拉班特，安特卫普陷落（1585年），尼德兰让予阿尔布雷希特与伊莎贝拉为君主（1598年），纽波特与奥斯坦德之役（1600—1604年），十二年休战（1609年），至阿尔布雷希特卒（1621年）止。'),
    P(1621, 1648, 'Spanish Netherlands in the Thirty Years\' War', '三十年战争中之西属尼德兰',
      'From the reversion to Philip IV (1621): the siege of Breda (1625), Isabella\'s death (1633), the Cardinal-Infante, the war with France from 1635 and Rocroi (1643), until the Peace of Münster (1648).',
      '自归于腓力四世（1621年）起：布雷达之围（1625年），伊莎贝拉卒（1633年），枢机亲王斐迪南，1635年起对法战争与罗克鲁瓦之役（1643年），至明斯特和约（1648年）止。'),
    P(1648, 1714, 'Wars of Louis XIV and the Spanish Succession', '路易十四诸战争与西班牙王位继承战争',
      'From the Peace of Münster (1648): Artois lost at the Pyrenees (1659), the War of Devolution (1667–1668), Nijmegen (1678) and Ryswick (1697), Philip V and Max Emanuel, Ramillies and the Anglo-Dutch condominium (1706), until the Treaty of Rastatt (1714).',
      '自明斯特和约（1648年）起：比利牛斯和约失阿图瓦（1659年），遗产战争（1667—1668年），奈梅亨（1678年）与里斯维克（1697年）和约，腓力五世与马克西米利安·埃马努埃尔，拉米伊之役与英荷共管（1706年），至拉施塔特条约（1714年）止。')]
BUR = ADD({'name_en': 'Burgundian State', 'name_zh': '勃艮第国家', 'enwiki': 'Burgundian State', 'wikidata': 'Q7882199', 'founder_en': 'Philip the Bold', 'founder_zh': '大胆腓力'},
          [SP(1384, 1714, 'exact', 'exact', 'probable', W + ';' + B_PHB + ';' + EB_PHB, (
              'S239 C080; R5 a (one polity, the Burgundian State continued as the Habsburg Netherlands); D1 a. From the death of Louis of Male (30 '
              'January 1384), when Philip the Bold, duke of Burgundy, and his wife Margaret inherited Flanders, Artois, Rethel, Nevers and the Free County; '
              'he merged the chancelleries of Burgundy and Flanders (1385) and set up chambers of accounts at Lille and Dijon (1386). Flanders (P02088) '
              'ends in the same year. Nominal start: 1363 (Philip\'s appanage of the duchy of Burgundy, a member of the French crown, S184 R4 a). The '
              'Valois dukes gathered the Low Countries (Namur, Brabant, Limburg, Hainaut, Holland, Zeeland, Luxembourg, Guelders) and built common '
              'institutions (the Great Council, the States General from 1464, the Parlement of Mechelen, the compagnies d\'ordonnance), fought and '
              'treated as one power (Troyes 1420, Arras 1435) though nominal vassals of France and the Empire (§3.2 v1.56 note). At Charles the Bold\'s '
              'death (1477) Louis XI took the duchy and Picardy; Mary\'s marriage brought the Netherlands to the Habsburgs (1482), Charles V made them '
              'one indivisible whole (Pragmatic Sanction, 1549), and from 1556 they were held with the Spanish crowns, as a sovereignty of their own '
              'under Albert and Isabella (1598–1621). The northern provinces seceded as the Dutch Republic (1581). After Ramillies (1706) an Anglo-Dutch '
              'condominium governed most provinces in the name of Charles III against Philip V, who kept Namur and Luxembourg and ceded them to Max '
              'Emanuel (1712): a contested succession, not a gap. Ends 1714: the Treaty of Rastatt gave the Netherlands to the Austrian Habsburgs, who governed them as provinces of the Archduchy of Austria (D2 b). '
              'Evidence tier A.'), (
              'S239 C080；R5 a（一个政权：勃艮第国家延续为哈布斯堡尼德兰）；D1 a。始于马勒的路易卒（1384年1月30日），勃艮第公爵大胆腓力及其妻玛格丽特继承佛兰德、阿图瓦、雷特尔、'
              '讷韦尔与自由伯国；腓力合并勃艮第与佛兰德之文书院（1385年），于里尔与第戎设审计院（1386年）。佛兰德（P02088）同年终止。名义起始：1363年（腓力受封勃艮第公国为采邑，'
              '属法国王室之成员，S184 R4 a）。瓦卢瓦诸公聚合低地诸邦（那慕尔、布拉班特、林堡、埃诺、荷兰、泽兰、卢森堡、海尔德兰），建立共同机构（大议会、1464年起之三级会议、'
              '梅赫伦高等法院、敕令骑兵队），虽名义上为法国与帝国之封臣，仍以一国之身作战与缔约（1420年特鲁瓦、1435年阿拉斯）（§3.2 v1.56之注）。大胆查理卒（1477年），路易十一'
              '取公国与皮卡第；玛丽之婚姻使尼德兰归于哈布斯堡家族（1482年），查理五世使之成为不可分割之整体（1549年国事诏书），1556年起与西班牙诸王冠共戴一君，阿尔布雷希特与'
              '伊莎贝拉时期（1598—1621年）为独立之君主国。北方诸省分离为荷兰共和国（1581年）。拉米伊之役（1706年）后，英荷共管以查理三世之名治理多数省份，与腓力五世相争，后者'
              '保有那慕尔与卢森堡并于1712年让予马克西米利安·埃马努埃尔：属有争议之继承，不作中断。1714年终：拉施塔特条约将尼德兰交予奥地利哈布斯堡家族，作为奥地利大公国之诸省治理（D2 b）。证据等级A。'))],
          BUR_PH, W + ';' + B_PHB, 'Burgundian State and the Habsburg Netherlands 1384–1714 (R5 a; D1 a)', 'FRA;BEL;NLD;LUX')
d.add_name(BUR, 'historiographic', 'Valois Burgundy', '瓦卢瓦勃艮第', start=1384, end=1477, source=W,
           note_en='The lands of the Valois dukes of Burgundy', note_zh='瓦卢瓦系勃艮第公爵之领地')
d.add_name(BUR, 'historiographic', 'Habsburg Netherlands', '哈布斯堡尼德兰', start=1482, end=1714, source=W,
           note_en='The Burgundian inheritance in the Low Countries under the house of Habsburg', note_zh='哈布斯堡家族治下之低地勃艮第遗产')
d.add_name(BUR, 'conventional', 'Seventeen Provinces', '十七省', start=1549, end=1581, source=W,
           note_en='The provinces united by the Pragmatic Sanction (1549)', note_zh='依国事诏书（1549年）联合之诸省')
d.add_name(BUR, 'conventional', 'Spanish Netherlands', '西属尼德兰', start=1581, end=1714, source=W,
           note_en='The southern provinces under the Spanish Habsburgs after the secession of the north', note_zh='北方分离后西班牙哈布斯堡家族治下之南方诸省')

# ---- Lordship of Monaco, 1419–1428, 1436–1524 (D4 a)
LMO_PH = [
    P(1419, 1428, 'Jean I and his brothers', '让一世及其兄弟',
      'From the Grimaldi recovery of Monaco from Genoa (1419): the joint rule of Jean, Ambroise and Antoine, treaties with Florence (1424) and Savoy (1428), until Jean ceded the rock to the duke of Milan (1428).',
      '自格里马尔迪家族自热那亚收复摩纳哥（1419年）起：让、昂布鲁瓦兹与安托万共治，与佛罗伦萨（1424年）及萨伏依（1428年）订约，至让将城岩让予米兰公爵（1428年）止。'),
    P(1436, 1489, 'Jean I, Catalan and Lambert', '让一世、卡塔兰与朗贝尔',
      'From Jean I\'s recovery of Monaco from Milan (1436): Pomellina Fregoso\'s defence against Savoy, the infeudation of Menton and Roquebrune to Savoy (1448), Claudine\'s succession and Lambert\'s rule, until the recognition of the lordship by Charles VIII and Savoy (1489).',
      '自让一世自米兰收复摩纳哥（1436年）起：波梅莉娜·弗雷戈索抵御萨伏依，芒通与罗克布吕讷受封于萨伏依（1448年），克洛迪娜继位与朗贝尔之统治，至查理八世与萨伏依承认该领地（1489年）止。'),
    P(1489, 1524, 'Jean II, Lucien and Augustin', '让二世、吕西安与奥古斯坦',
      'From the recognitions of 1489: French protection from 1498, Jean II\'s murder (1505), the Genoese siege beaten off by Lucien (1506–1507), Louis XII\'s recognition of the lordship "from God and the sword" (1512), Lucien\'s murder (1523), until Augustin placed Monaco under Spanish protection (1524).',
      '自1489年之承认起：1498年起受法国保护，让二世遇害（1505年），吕西安击退热那亚之围（1506—1507年），路易十二承认该领地“受之于上帝与剑”（1512年），吕西安遇害（1523年），至奥古斯坦将摩纳哥置于西班牙保护之下（1524年）止。')]
LMO = ADD({'name_en': 'Lordship of Monaco', 'name_zh': '摩纳哥领地', 'founder_en': 'Jean I', 'founder_zh': '让一世'},
          [SP(1419, 1428, 'exact', 'exact', 'probable', W + ';' + WS_MON + ';' + HER_MON, (
              'S239 C082; D4 a. The sons of Rainier II, Jean, Ambroise and Antoine Grimaldi, recovered the rock of Monaco from Genoa (5 June 1419) and held '
              'it with Menton and Roquebrune by their own succession; they made their own treaties (Florence 1424, Savoy 1428) and war. Nominal start: '
              '1297 (François Grimaldi\'s seizure of the rock; Genoese rule 1301–1331, 1357–1395 and 1402–1419). Interrupted (1428) when Jean I ceded '
              'Monaco to Filippo Maria Visconti, duke of Milan, who held it with Genoa until 1436 (WorldStatesmen; the enwiki list gives only a short '
              'Milanese occupation in 1436). Evidence tier A.'), (
              'S239 C082；D4 a。雷尼耶二世之子让、昂布鲁瓦兹与安托万·格里马尔迪自热那亚收复摩纳哥城岩（1419年6月5日），连同芒通与罗克布吕讷以自身继承据之；自订条约（1424年佛罗伦萨、'
              '1428年萨伏依）、自行作战。名义起始：1297年（弗朗索瓦·格里马尔迪夺取城岩；1301—1331年、1357—1395年与1402—1419年为热那亚统治）。1428年让一世将摩纳哥让予米兰公爵'
              '菲利波·马里亚·维斯孔蒂，后者连同热那亚据之至1436年，政权中断（据WorldStatesmen；英文维基列表仅记1436年短暂之米兰占领）。证据等级A。')),
           SP(1436, 1524, 'exact', 'exact', 'probable', W + ';' + WS_MON + ';' + GOUV_MC, (
              'After a gap (1428–1436: Milanese rule), Jean I recovered Monaco (March 1436) and ruled it until 1454, defended by his wife Pomellina Fregoso '
              'against Savoy while he was a prisoner; he held Menton and Roquebrune of Savoy from 1448, Monaco itself of no one. Lambert (1458–1494), '
              'Claudine\'s husband, obtained the recognition of the lordship by Charles VIII and the duke of Savoy (1489); Jean II and Lucien served '
              'France, which protected them from 1498 and recognised their independence (1512); Lucien beat off the last Genoese siege (1506–1507). Ends '
              '1524: Augustin Grimaldi, regent for Honoré I, placed Monaco under Spanish protection with a Spanish garrison (Treaties of Burgos and '
              'Tordesillas; X0970, I2 T1). The Principality of Monaco from 1861 (P00948) is a new polity (§3.3: 337 years).'), (
              '经中断（1428—1436年：米兰统治）后，让一世收复摩纳哥（1436年3月），统治至1454年，其被俘期间由其妻波梅莉娜·弗雷戈索抵御萨伏依；1448年起芒通与罗克布吕讷受封于萨伏依，'
              '摩纳哥本身则不受封于任何人。克洛迪娜之夫朗贝尔（1458—1494年）获查理八世与萨伏依公爵承认该领地（1489年）；让二世与吕西安效力于法国，法国1498年起予以保护并承认其'
              '独立（1512年）；吕西安击退热那亚最后一次围攻（1506—1507年）。1524年终：奥诺雷一世之摄政奥古斯坦·格里马尔迪将摩纳哥置于西班牙保护之下，并由西班牙驻军（布尔戈斯与'
              '托尔德西利亚斯条约；X0970，I2 T1）。1861年起之摩纳哥亲王国（P00948）为新政权（§3.3：相隔337年）。'), tag=False)],
          LMO_PH, W + ';' + WS_MON, 'Lordship of Monaco 1419–1428, 1436–1524 (D4 a)', 'MCO;FRA')
NEWP = [BUR, LMO]

# ------------------------------------------------------------------ 2. legacy polities: fields, names and spans (QIDs and titles from the English Wikipedia API, 2026-11-20)
for pid, t, q in [(DR, 'Dutch Republic', 'Q170072'), (BAT, 'Batavian Republic', 'Q188553'), (NL, 'Kingdom of the Netherlands', 'Q29999'),
                  (LU, 'Luxembourg', 'Q32'), (BE, 'Belgium', 'Q31'), (MO, 'Monaco', 'Q235')]:
    d.set_polity(pid, source=W, enwiki=t, wikidata=q)
d.add_name(BE, 'official', 'Kingdom of Belgium', '比利时王国', start=1831, source=W, note_en='Under the constitution of 1831', note_zh='依1831年宪法')
d.add_name(LU, 'official', 'Grand Duchy of Luxembourg', '卢森堡大公国', start=1839, end=1940, source=W, note_en='', note_zh='')
d.add_name(LU, 'official', 'Grand Duchy of Luxembourg', '卢森堡大公国', start=1944, source=W, note_en='', note_zh='')
d.add_name(MO, 'official', 'Principality of Monaco', '摩纳哥公国', start=1861, source=W, note_en='', note_zh='')
d.add_name(DR, 'conventional', 'Dutch Republic', '荷兰共和国', start=1581, end=1795, source=W, note_en='Usual English name; the official name from 1588 was the Republic of the Seven United Netherlands',
           note_zh='英语通称；1588年起正式国名为七省联合共和国')

ST(DR, 1, (
    'S239 C090, C091. The northern provinces of the Habsburg Netherlands, allied in the Union of Utrecht (23 January 1579, still under the king\'s '
    'nominal sovereignty), renounced Philip II by the Act of Abjuration (26 July 1581), their declaration of independence; 1579 was tested and the '
    'start is kept (an alliance inside the Burgundian State, P02097, until the abjuration). The States General already held the government, army '
    'and treaties (I3). They offered the sovereignty to Francis of Anjou (1581–1583), Henry III of France and Elizabeth I, accepted Leicester as '
    'governor-general (1586–1587), and then assumed it themselves (12 April 1588): the formal republic is a phase of the same state. Sovereignty lay '
    'with the States General and the provincial States; the stadtholders of Holland and the grand pensionaries of Holland led it in practice. '
    'Independence was recognised by Spain at Münster (1648). Stadtholderless periods 1650–1672 and 1702–1747; the stadtholderate hereditary in all '
    'provinces from 1747. Its colonies and the Company territories in Asia, Africa and America count to it (§7b D2). Ends 1795: the Batavian '
    'Revolution, backed by the French army, drove out Stadtholder William V and proclaimed the Batavian Republic. Evidence tier A.'), (
    'S239 C090、C091。哈布斯堡尼德兰北部诸省于乌得勒支同盟（1579年1月23日，名义上仍奉国王为君）结盟，以《誓绝法案》（1581年7月26日）宣布脱离腓力二世，是为独立宣言；'
    '1579年经检验，起始年保持不变（誓绝之前为勃艮第国家P02097内部之同盟）。联省议会已掌政府、军队与缔约（I3）。诸省先后将主权奉予安茹的弗朗索瓦（1581—1583年）、法王亨利三世'
    '与伊丽莎白一世，接受莱斯特为总督（1586—1587年），终由联省议会自掌主权（1588年4月12日）：正式共和国为同一国家之阶段。主权属联省议会与各省议会；荷兰省执政与荷兰省大议长'
    '实际主政。1648年明斯特和约中西班牙承认其独立。1650—1672年与1702—1747年为无执政时期；1747年起执政于各省世袭。其殖民地及公司在亚洲、非洲与美洲之领地计入本国（§7b D2）。'
    '1795年终：巴达维亚革命在法军支持下驱逐执政威廉五世，建立巴达维亚共和国。证据等级A。'), W + ';' + TAC_NL, cert='certain')
ST(BAT, 1, (
    'Proclaimed in the Batavian Revolution (19 January 1795) with the French army; the Treaty of The Hague (1795) bound it to France and to pay '
    'for a French occupying army, but its own National Assembly (1796) governed and drafted a constitution. Ends 1798: the coup of 22 January 1798, '
    'backed by the French envoy Delacroix and French troops, installed a radical government and the constitution of 1798, and the counter-coup of 12 '
    'June 1798 had French consent; from then on its governments and constitutions (1801 with General Augereau, 1805 Schimmelpenninck imposed by '
    'Napoleon) were installed by France (I2 v1.22 T3, S62; an administration from 1798). Nominal end: 1806 (the Batavian Republic and Commonwealth, '
    'then the Kingdom of Holland under Louis Bonaparte, 1806–1810, and annexation to France, 1810). Its collective executives are not entered as '
    'rulers (A.3).'), (
    '巴达维亚革命（1795年1月19日）中在法军支持下成立；海牙条约（1795年）使其从属法国并负担法国驻军，但由本国国民议会（1796年）执政并起草宪法。1798年终：1798年1月22日政变'
    '得法国使节德拉克鲁瓦与法军支持，扶立激进政府并施行1798年宪法，6月12日反政变亦经法国同意；此后其政府与宪法（1801年借奥热罗将军，1805年拿破仑强立斯希梅尔彭宁克）皆由法国'
    '扶立（I2 v1.22 T3，S62；1798年起为非政权领土）。名义终止：1806年（巴达维亚共和国与联邦，其后为路易·波拿巴之荷兰王国，1806—1810年，1810年并入法国）。其集体执政机构不录为'
    '统治者（A.3）。'), W, cert='probable')
ST(NL, 1, (
    'After the liberation from France a provisional government took power (November 1813), and William Frederick of Orange-Nassau landed (30 '
    'November) and accepted the sovereignty as Sovereign Prince (2 December 1813); constitution of 1814. He proclaimed himself king (16 March 1815); '
    'the Congress of Vienna joined the Southern Netherlands to the kingdom and gave him Luxembourg, which he governed as a province until 1830 '
    '(P00954 from 1839, D3 a). The south revolted (1830) and Belgium became independent, recognised by the Treaty of London (1839): a territorial '
    'loss of the same kingdom (§3.2). The Duchy of Limburg (1839–1867), held by the king in the German Confederation, was governed as a Dutch province '
    '(S239 C101). Constitutional revision of 1848 (parliamentary monarchy; v1.4). In the Second World War the queen and government went to London '
    '(May 1940) and governed the Indies until the Japanese conquest (March 1942), Suriname and Curaçao throughout, and the liberated south from '
    'September 1944: not a gap (the S227 R4 a reading: unlike Norway, the government held territory with a population). The Indies (to 1949), New '
    'Guinea (to 1962), Suriname (to 1975) and the Antilles count to the kingdom (§7b D2). Evidence tier A.'), (
    '脱离法国后临时政府掌权（1813年11月），奥兰治-拿骚的威廉·弗雷德里克登陆（11月30日）并接受主权为主权亲王（1813年12月2日）；1814年宪法。1815年3月16日自立为王；维也纳会议将'
    '南尼德兰并入王国并授以卢森堡，其治卢森堡如一省至1830年（1839年起为P00954，D3 a）。南部起义（1830年），比利时独立，经伦敦条约（1839年）承认：为同一王国之领土损失（§3.2）。'
    '林堡公国（1839—1867年）由国王以德意志邦联成员身份领有，按荷兰一省治理（S239 C101）。1848年修宪（议会君主制；v1.4）。第二次世界大战中女王与政府迁往伦敦（1940年5月），'
    '治理东印度至日本征服（1942年3月），苏里南与库拉索始终在其治下，1944年9月起并治理已解放之南部：不作中断（S227 R4 a之解读：与挪威不同，政府据有有人口之领土）。东印度'
    '（至1949年）、新几内亚（至1962年）、苏里南（至1975年）与安的列斯计入王国（§7b D2）。证据等级A。'), W + ';' + ARCH_NL, cert='certain', ep='')
ST(LU, 1, (
    'S239 §8; D3 a. The Congress of Vienna made Luxembourg a grand duchy for William I of the Netherlands (9 June 1815), a member of the German '
    'Confederation with a Prussian federal garrison; "independent on paper", it was governed by William as a province of the United Kingdom of the '
    'Netherlands (Dutch constitution, laws and officials), and in the Belgian Revolution (1830–1839) all but the fortress was administered by Belgium '
    '(Nominal start: 1815). From the Treaty of London (19 April 1839), which gave the western part to Belgium, the grand duchy was administered apart '
    'from the Netherlands (Britannica), with its own constitution (1841, 1848, 1856, 1868) and the Zollverein (1842); personal union with the '
    'Netherlands until 1890 (U0036). The Treaty of London (1867) made it neutral and removed the garrison; Adolphe of Nassau-Weilburg succeeded in '
    '1890. Occupied by Germany in the First World War with its government in place (not a gap). Ends 1940: the German invasion (10 May 1940); '
    'the grand duchess and the government left for London.'), (
    'S239 §8；D3 a。维也纳会议立卢森堡为大公国，授荷兰国王威廉一世（1815年6月9日），为德意志邦联成员，设普鲁士联邦驻军；其“名义上独立”，实则由威廉作为尼德兰联合王国之一省治理'
    '（荷兰宪法、法律与官员），比利时革命期间（1830—1839年）除要塞外皆由比利时管理（名义起始：1815年）。伦敦条约（1839年4月19日）将西部划归比利时，自此大公国与荷兰分开治理'
    '（据大英百科），自有宪法（1841、1848、1856、1868年），并加入关税同盟（1842年）；与荷兰共主邦联至1890年（U0036）。1867年伦敦条约使其中立并撤除驻军；1890年拿骚-魏尔堡的'
    '阿道夫继位。第一次世界大战中为德国占领，政府仍在（不作中断）。1940年终：德国入侵（1940年5月10日）；女大公与政府前往伦敦。'), W + ';' + B_LUX + ';' + LUX_GOV, cert='probable', start=1839)
ST(BE, 1, (
    'The southern provinces revolted against William I; the provisional government declared independence (4 October 1830), the National Congress '
    'adopted the constitution (1831) and elected Leopold of Saxe-Coburg king. Independence recognised by the Treaty of London (1839). The Congo, the '
    'king\'s own state from 1885, was annexed in 1908 (to 1960), and Ruanda-Urundi was held under mandate and trusteeship (1922–1962); both count to '
    'Belgium (§7b D2). In both world wars most of the country was occupied, but the state kept territory and a government: the Yser front (1914–1918) '
    'and the Belgian Congo under the government in London (1940–1944): not a gap (the S227 R4 a reading). Federal state from 1993. Evidence tier A.'), (
    '南部诸省反抗威廉一世；临时政府宣布独立（1830年10月4日），国民议会通过宪法（1831年）并选萨克森-科堡的利奥波德为王。伦敦条约（1839年）承认其独立。1885年起为国王私人领地'
    '之刚果于1908年并入（至1960年），卢旺达-乌隆迪为委任统治与托管地（1922—1962年）；二者均计入比利时（§7b D2）。两次世界大战中大部分国土被占，但国家保有领土与政府：伊瑟河'
    '前线（1914—1918年）与伦敦政府治下之比属刚果（1940—1944年）：不作中断（S227 R4 a之解读）。1993年起为联邦制国家。证据等级A。'), W, cert='probable', ep='')
ST(MO, 1, (
    'Principality of Monaco from the Franco-Monegasque Treaty (2 February 1861), by which France recognised its sovereignty and Monaco ceded Menton '
    'and Roquebrune, after the Sardinian protectorate ended (1860). Nominal start: 1297 (Grimaldi seizure of Monaco; the Lordship of Monaco 1419–1524, '
    + LMO + '; protectorate of Spain 1524–1641 and France 1641–1793; annexed by France 1793; restored to Honoré IV by the Treaty of Paris, 1814; '
    'protectorate of the Kingdom of Sardinia 1815–1860 under the Treaty of Stupinigi (1817), with a Sardinian garrison; I2 v1.22 T1, S62). The treaty '
    'of 17 July 1918 bound Monaco to exercise its sovereignty in conformity with French interests and to agree its international relations and '
    'succession with France beforehand: a veto over acts Monaco itself took, a limit and not control (I2 v1.22 T1); it was replaced by the treaty of '
    '24 October 2002. Occupied by Italy (November 1942) and Germany (September 1943 to September 1944) with the prince and his government in office: '
    'not a gap (S227 R4 a: an occupation accepted under protest is not T2). UN member since 1993.'), (
    '摩纳哥亲王国，自法摩条约（1861年2月2日）起：撒丁保护（1860年）结束后，法国承认其主权，摩纳哥割让芒通与罗克布吕讷。名义起始：1297年（格里马尔迪家族夺取摩纳哥；1419—1524年'
    '为摩纳哥领地，' + LMO + '；1524—1641年为西班牙、1641—1793年为法国保护国；1793年为法国吞并；1814年巴黎条约归还奥诺雷四世；1815—1860年依斯图皮尼吉条约（1817年）为撒丁王国保护国'
    '并由其驻军；I2 v1.22 T1，S62）。1918年7月17日条约规定摩纳哥行使主权须符合法国利益，其国际关系与继承须事先与法国协商：属对摩纳哥自身行为之否决，为限制而非控制'
    '（I2 v1.22 T1）；2002年10月24日条约取而代之。1942年11月为意大利、1943年9月至1944年9月为德国占领，亲王及其政府仍在任：不作中断（S227 R4 a：抗议下接受之占领不属T2）。'
    '1993年起为联合国会员国。'), W, cert='probable', ep='')

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words); the rubric anchor P00812-02 keeps its ID
rp(DR, [P(1581, 1588, 'Search for a sovereign', '寻求君主',
          'From the Act of Abjuration (1581): Anjou as prince and lord of the Netherlands (1582–1583), the murder of William of Orange (1584), the fall of Antwerp (1585) and Leicester\'s governorship (1586–1587), until the States General assumed the sovereignty (1588).',
          '自誓绝法案（1581年）起：安茹公爵为尼德兰亲王与领主（1582—1583年），奥兰治的威廉遇刺（1584年），安特卫普陷落（1585年）与莱斯特任总督（1586—1587年），至联省议会自掌主权（1588年）止。'),
        P(1588, 1648, 'Maurice, Oldenbarnevelt and Frederick Henry', '毛里茨、奥尔登巴内费尔特与腓特烈·亨利',
          'From the States\' sovereignty (1588): Maurice\'s campaigns, the East India Company (1602), the Twelve Years\' Truce (1609–1621), the Synod of Dort and Oldenbarnevelt\'s execution (1619), Frederick Henry\'s sieges, until the Peace of Münster (1648).',
          '自联省议会自掌主权（1588年）起：毛里茨之征战，东印度公司（1602年），十二年休战（1609—1621年），多德雷赫特宗教会议与奥尔登巴内费尔特被处决（1619年），腓特烈·亨利之围城战，至明斯特和约（1648年）止。'),
        P(1648, 1713, 'From Münster to Utrecht', '自明斯特至乌得勒支',
          'From the Peace of Münster (1648): the First Stadtholderless Period under Johan de Witt, the Anglo-Dutch wars, the disaster year (1672) and William III\'s stadtholderate, the Glorious Revolution (1688–1689) and the wars against Louis XIV, until the Peace of Utrecht (1713). The rubric anchor phase (§5 no. 22), kept with its ID and grades.',
          '自明斯特和约（1648年）起：约翰·德维特主政之第一次无执政时期，英荷战争，灾难之年（1672年）与威廉三世任执政，光荣革命（1688—1689年）与对路易十四之战争，至乌得勒支和约（1713年）止。评分基准阶段（§5第22号），保留其编号与评级。'),
        P(1713, 1747, 'Second Stadtholderless Period', '第二次无执政时期',
          'From the Peace of Utrecht (1713): the barrier garrisons, the regents\' government without a stadtholder in Holland since 1702, public debt and neutrality, until the French invasion of Zeelandic Flanders and the Orangist revolution (1747).',
          '自乌得勒支和约（1713年）起：屏障驻军，荷兰省自1702年起无执政之摄政者政府，公债与中立，至法军入侵泽兰佛兰德与奥兰治派革命（1747年）止。'),
        P(1747, 1795, 'Hereditary stadtholderate', '世袭执政时期',
          'From the Orangist revolution (1747): William IV hereditary stadtholder of all provinces, the regencies for William V, the Fourth Anglo-Dutch War (1780–1784), the Patriot movement and the Prussian invasion (1787), until the Batavian Revolution (1795).',
          '自奥兰治派革命（1747年）起：威廉四世为各省世袭执政，威廉五世之摄政，第四次英荷战争（1780—1784年），爱国者运动与普鲁士入侵（1787年），至巴达维亚革命（1795年）止。')], W + ';' + TAC_NL)
rp(BAT, [P(1795, 1798, 'Batavian Revolution and the National Assembly', '巴达维亚革命与国民议会',
           'From the Batavian Revolution (1795): the Treaty of The Hague and the French army, the abolition of the stadtholderate and the guilds, the National Assembly (1796) and the debate on a unitary constitution, until the coup of January 1798.',
           '自巴达维亚革命（1795年）起：海牙条约与法军，废除执政与行会，国民议会（1796年）与单一制宪法之争，至1798年1月政变止。')], W)
rp(NL, [P(1813, 1815, 'Sovereign Principality', '主权亲王国时期',
          'From the liberation and William\'s acceptance of the sovereignty (1813): the constitution of 1814 and the Eight Articles of London, until he proclaimed himself king (1815).',
          '自解放与威廉接受主权（1813年）起：1814年宪法与伦敦八条，至其自立为王（1815年）止。'),
        P(1815, 1830, 'United Kingdom of the Netherlands', '尼德兰联合王国时期',
          'From the proclamation of the kingdom and the union with the Southern Netherlands (1815): Waterloo, the return of the Indies (1816), William I\'s industrial, banking and school policy, until the Belgian Revolution (1830).',
          '自宣布成立王国与南尼德兰合并（1815年）起：滑铁卢之役，东印度归还（1816年），威廉一世之工业、银行与学校政策，至比利时革命（1830年）止。'),
        P(1830, 1848, 'From the Belgian Revolution to the constitution of 1848', '自比利时革命至1848年宪法',
          'From the Belgian Revolution (1830): the Ten Days\' Campaign (1831), the cultivation system in Java (1830), the Treaty of London (1839), William I\'s abdication (1840), until the constitutional revision (1848).',
          '自比利时革命（1830年）起：十日战役（1831年），爪哇强迫种植制度（1830年），伦敦条约（1839年），威廉一世退位（1840年），至修宪（1848年）止。'),
        P(1848, 1917, 'Parliamentary monarchy', '议会君主制时期',
          'From Thorbecke\'s constitution (1848): ministerial responsibility, the end of the cultivation system, the Aceh War (1873–1904), the school struggle, the end of the union with Luxembourg (1890), neutrality in 1914, until the Pacification (1917).',
          '自托尔贝克宪法（1848年）起：内阁责任制，强迫种植制度终止，亚齐战争（1873—1904年），学校之争，与卢森堡共主结束（1890年），1914年中立，至和解（1917年）止。'),
        P(1917, 1940, 'Universal suffrage and the interwar years', '普选与两次大战之间',
          'From the Pacification (1917): universal male (1917) and female (1919) suffrage, pillarisation, the Afsluitdijk (1932), the Depression, until the German invasion (1940).',
          '自和解（1917年）起：男子（1917年）与妇女（1919年）普选，社会柱化，拦海大坝（1932年），大萧条，至德国入侵（1940年）止。'),
        P(1940, 1945, 'Occupation and the government in London', '占领与伦敦政府',
          'From the German invasion (May 1940): Wilhelmina and the government in London, the Reichskommissariat, the deportation of the Jews, the Japanese conquest of the Indies (1942), the hunger winter, until the liberation (1945).',
          '自德国入侵（1940年5月）起：威廉明娜与伦敦政府，帝国专员辖区，驱逐犹太人，日本征服东印度（1942年），饥饿之冬，至解放（1945年）止。'),
        P(1945, 1975, 'Reconstruction and decolonisation', '重建与非殖民化',
          'From the liberation (1945): the Indonesian war and the transfer of sovereignty (1949), NATO (1949), the Delta Works, the Treaty of Rome (1957), New Guinea (1962), until the independence of Suriname (1975).',
          '自解放（1945年）起：印度尼西亚战争与主权移交（1949年），北约（1949年），三角洲工程，罗马条约（1957年），新几内亚（1962年），至苏里南独立（1975年）止。'),
        P(1975, '', 'Since the independence of Suriname', '苏里南独立以来',
          'From the independence of Suriname (1975): the polder model, the Maastricht Treaty (1992) and the euro, the constitutional reform of the Kingdom (2010), the accession of Willem-Alexander (2013), to the present.',
          '自苏里南独立（1975年）起：圩田模式，马斯特里赫特条约（1992年）与欧元，王国宪制改革（2010年），威廉-亚历山大即位（2013年），至今。')], W + ';' + ARCH_NL)
rp(LU, [P(1839, 1867, 'Grand duchy in the German Confederation', '德意志邦联中之大公国',
          'From the Treaty of London (1839): the grand duchy\'s own administration, the constitution of 1841, the Zollverein (1842), the liberal constitution (1848) and William III\'s coup (1856), until the Treaty of London (1867).',
          '自伦敦条约（1839年）起：大公国自有行政，1841年宪法，关税同盟（1842年），自由主义宪法（1848年）与威廉三世之政变（1856年），至伦敦条约（1867年）止。'),
        P(1867, 1890, 'Neutral grand duchy under William III', '威廉三世治下之中立大公国',
          'From the Treaty of London (1867): perpetual neutrality, the withdrawal of the Prussian garrison and the razing of the fortress, the constitution of 1868, railways and the first steelworks, until William III\'s death (1890).',
          '自伦敦条约（1867年）起：永久中立，普鲁士驻军撤离与要塞拆毁，1868年宪法，铁路与最早之钢铁厂，至威廉三世卒（1890年）止。'),
        P(1890, 1919, 'House of Nassau-Weilburg', '拿骚-魏尔堡家族时期',
          'From Adolphe\'s accession (1890): Eyschen\'s long government, Maria Ana\'s regency (1908–1912), Marie-Adélaïde and the German occupation of 1914–1918, until her abdication (1919).',
          '自阿道夫即位（1890年）起：艾谢恩长期执政，玛丽亚·安娜摄政（1908—1912年），玛丽-阿黛拉伊德与1914—1918年德国占领，至其退位（1919年）止。'),
        P(1919, 1940, 'Charlotte and the interwar years', '夏洛特与两次大战之间',
          'From Charlotte\'s accession and the referendum (1919): universal suffrage, the economic union with Belgium (1921), the steel industry, until the German invasion (1940).',
          '自夏洛特即位与公投（1919年）起：普选，与比利时之经济联盟（1921年），钢铁工业，至德国入侵（1940年）止。'),
        P(1944, 1974, 'Liberation and European integration', '解放与欧洲一体化',
          'From the liberation (1944): the end of neutrality (1948), Benelux, NATO (1949), the seat of the European Coal and Steel Community (1952), Jean\'s accession (1964), until Thorn\'s government and the steel crisis (1974).',
          '自解放（1944年）起：放弃中立（1948年），比荷卢联盟，北约（1949年），欧洲煤钢共同体驻地（1952年），让即位（1964年），至托恩政府与钢铁危机（1974年）止。'),
        P(1974, '', 'Steel crisis and the financial centre', '钢铁危机与金融中心',
          'From the steel crisis and Thorn\'s government (1974): the tripartite model, the growth of banking and investment funds, Santer and Juncker, Henri (2000) and Guillaume V (2025), to the present.',
          '自钢铁危机与托恩政府（1974年）起：三方协商模式，银行与投资基金之兴起，桑特与容克，亨利（2000年）与纪尧姆五世（2025年），至今。')], W + ';' + B_LUX)
rp(BE, [P(1830, 1865, 'Revolution and Leopold I', '革命与利奥波德一世',
          'From the Belgian Revolution (1830): the constitution and Leopold I\'s election (1831), the first railway on the Continent (1835), the Treaty of London (1839), industrialisation in Wallonia, until Leopold I\'s death (1865).',
          '自比利时革命（1830年）起：宪法与选立利奥波德一世（1831年），欧陆第一条铁路（1835年），伦敦条约（1839年），瓦隆工业化，至利奥波德一世卒（1865年）止。'),
        P(1865, 1908, 'Leopold II', '利奥波德二世时期',
          'From Leopold II\'s accession (1865): the school war, the Congo Free State as the king\'s own state (1885), universal male suffrage with plural votes (1893), until the annexation of the Congo (1908).',
          '自利奥波德二世即位（1865年）起：学校之争，刚果自由邦为国王私人领地（1885年），附复数投票之男子普选（1893年），至兼并刚果（1908年）止。'),
        P(1908, 1918, 'Belgian Congo and the First World War', '比属刚果与第一次世界大战',
          'From the annexation of the Congo (1908): Albert I (1909), the German invasion (1914), the Yser front and the occupation, until the armistice (1918).',
          '自兼并刚果（1908年）起：阿尔贝一世（1909年），德国入侵（1914年），伊瑟河前线与占领，至停战（1918年）止。'),
        P(1918, 1940, 'Interwar Belgium', '两次大战之间之比利时',
          'From the armistice (1918): universal male suffrage (1919), Eupen-Malmedy (1920), Ruanda-Urundi (1922), the language laws of 1932, the Depression and the return to neutrality (1936), until the German invasion (1940).',
          '自停战（1918年）起：男子普选（1919年），欧本-马尔梅迪（1920年），卢旺达-乌隆迪（1922年），1932年语言法，大萧条与恢复中立（1936年），至德国入侵（1940年）止。'),
        P(1940, 1944, 'Occupation and the government in London', '占领与伦敦政府',
          'From the German invasion (May 1940): Leopold III a prisoner, the Pierlot government in London with the Congo, the German military administration, until the liberation (1944).',
          '自德国入侵（1940年5月）起：利奥波德三世被俘，皮尔洛政府携刚果在伦敦，德国军事管理，至解放（1944年）止。'),
        P(1944, 1960, 'Liberation and the Royal Question', '解放与国王问题',
          'From the liberation (1944): Prince Charles\'s regency, the Royal Question and Leopold III\'s abdication (1950–1951), Benelux, NATO and the European communities, the school pact (1958), until the independence of the Congo (1960).',
          '自解放（1944年）起：夏尔亲王摄政，国王问题与利奥波德三世退位（1950—1951年），比荷卢联盟、北约与欧洲诸共同体，学校协定（1958年），至刚果独立（1960年）止。'),
        P(1960, 1993, 'Language laws and state reform', '语言法与国家改革',
          'From the independence of the Congo (1960): the general strike of 1960–1961, the language border (1962–1963), the split of Leuven (1968), the state reforms of 1970, 1980 and 1988–1989, until the federal constitution (1993).',
          '自刚果独立（1960年）起：1960—1961年大罢工，语言边界（1962—1963年），鲁汶大学分立（1968年），1970、1980与1988—1989年国家改革，至联邦宪法（1993年）止。'),
        P(1993, '', 'Federal Belgium', '联邦制比利时',
          'From the federal constitution and Albert II\'s accession (1993): the euro, the political crisis of 2010–2011, the sixth state reform (2014), Philippe (2013), the De Wever government (2025), to the present.',
          '自联邦宪法与阿尔贝二世即位（1993年）起：欧元，2010—2011年政治危机，第六次国家改革（2014年），菲利普（2013年），德韦弗政府（2025年），至今。')], W)
rp(MO, [P(1861, 1911, 'Charles III and Albert I', '夏尔三世与阿尔贝一世',
          'From the Franco-Monegasque Treaty (1861): the casino of Monte Carlo (1863) and the railway (1868), the national flag (1881), Albert I\'s oceanography, until the constitution (1911).',
          '自法摩条约（1861年）起：蒙特卡洛赌场（1863年）与铁路（1868年），国旗（1881年），阿尔贝一世之海洋学，至宪法（1911年）止。'),
        P(1911, 1949, 'Constitution and Louis II', '宪法与路易二世',
          'From the constitution after the revolution of 1910 (1911): the treaty with France (1918), Louis II (1922), the Italian and German occupations (1942–1944), until Rainier III\'s accession (1949).',
          '自1910年革命后之宪法（1911年）起：与法国之条约（1918年），路易二世（1922年），意大利与德国占领（1942—1944年），至兰尼埃三世即位（1949年）止。'),
        P(1949, 2005, 'Rainier III', '兰尼埃三世时期',
          'From Rainier III\'s accession (1949): the constitution of 1962 and the crisis with France (1962), land reclamation at Fontvieille, UN membership (1993), until his death (2005).',
          '自兰尼埃三世即位（1949年）起：1962年宪法与对法危机（1962年），丰特维耶填海，加入联合国（1993年），至其卒（2005年）止。'),
        P(2005, '', 'Albert II', '阿尔贝二世时期',
          'From Albert II\'s accession (2005): the treaty of 2002 with France in force, climate and ocean diplomacy, to the present.',
          '自阿尔贝二世即位（2005年）起：2002年与法国之条约生效，气候与海洋外交，至今。')], W)
assert 'P00812-02' in PH[DR], PH[DR]                            # the rubric anchor keeps its ID

# ------------------------------------------------------------------ 4. RULERS (every legacy row checked against the enwiki lists and an independent list; a source on every row)
USED = set()
LEG_RIDS = {r['ruler_id'] for pid in LEG for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, cert='certain', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基'),
      acting='false', sp='exact', ep=None):
    if rid and zh is None:
        zh = row(rid)['name_zh']
    if rid and en is None:
        en = row(rid)['name_en']
    if ep is None:
        ep = 'exact' if e != '' else ''
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp,
             end_precision=ep, is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED and rid in LEG_RIDS and row(rid)['polity_id'] == pid, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MON, HOS, HOG, GOV, REG, RIV = 'monarch', 'head_of_state', 'head_of_government', 'governor_general', 'regent', 'rival_claimant'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, en, zh, s, e, ti, ro, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        src_ = kw.pop('src', src)
        R(pid, rid, en, zh, s, e, ti, ro, cert=cert, x_en=xe, x_zh=xz, src=src_, lst=lst, alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
C, PR = 'certain', 'probable'

# ---- Burgundian State: enwiki "Duke of Burgundy" (Valois and Habsburg dukes) and "List of governors of the Habsburg Netherlands"
LBUR = ('enwiki "Duke of Burgundy" and "List of governors of the Habsburg Netherlands"', '英文维基“勃艮第公爵”与“哈布斯堡尼德兰总督列表”')
RUN(BUR, [
    (None, 'Philip the Bold', '大胆腓力', 1384, 1404, DUKE, MON, C, 'duke of Burgundy from 1363 (appanage); count of Flanders, Artois and the Free County jure uxoris from 30 January 1384; died 27 April 1404; his wife Margaret III of Flanders held her counties until her death (1405)',
     '1363年起为勃艮第公爵（采邑）；1384年1月30日起凭妻权为佛兰德、阿图瓦与自由伯国伯爵；1404年4月27日卒；其妻佛兰德的玛格丽特三世领其诸伯国至其卒（1405年）', 'Philip II, Duke of Burgundy', '勃艮第公爵腓力二世', {'src': W + ';' + B_PHB}),
    (None, 'John the Fearless', '无畏约翰', 1404, 1419, DUKE, MON, C, '27 April 1404 – 10 September 1419 (murdered at Montereau)', '1404年4月27日—1419年9月10日（于蒙特罗遇刺）', 'John I, Duke of Burgundy', '勃艮第公爵约翰一世'),
    (None, 'Philip the Good', '好人腓力', 1419, 1467, DUKE, MON, C, '10 September 1419 – 15 June 1467; exempted from homage to Charles VII by the Peace of Arras (1435)', '1419年9月10日—1467年6月15日；依阿拉斯和约（1435年）免对查理七世效忠', 'Philip III, Duke of Burgundy', '勃艮第公爵腓力三世'),
    (None, 'Charles the Bold', '大胆查理', 1467, 1477, DUKE, MON, C, '15 June 1467 – 5 January 1477 (killed at Nancy)', '1467年6月15日—1477年1月5日（战死于南锡）', 'Charles I, Duke of Burgundy', '勃艮第公爵查理一世'),
    (None, 'Mary', '玛丽', 1477, 1482, DUCHESS, MON, C, '5 January 1477 – 27 March 1482; granted the Great Privilege (February 1477)', '1477年1月5日—1482年3月27日；颁大特权（1477年2月）', 'Mary of Burgundy', '勃艮第的玛丽'),
    (None, 'Maximilian', '马克西米利安', 1477, 1482, DUKE, MON, C, 'married Mary (19 August 1477) and ruled with her jure uxoris until her death; later Emperor Maximilian I', '与玛丽成婚（1477年8月19日），凭妻权与其共治至其卒；后为皇帝马克西米利安一世', 'Maximilian I', '马克西米利安一世'),
    (None, 'Maximilian', '马克西米利安', 1482, 1494, REGT, REG, C, 'regent for his son Philip from 1482, contested by the States and the Flemish towns (Bruges held him prisoner in 1488), until Philip\'s majority (1494)', '1482年起为其子腓力摄政，遭三级会议与佛兰德诸城反对（1488年为布鲁日所囚），至腓力成年（1494年）', 'Maximilian I', '马克西米利安一世'),
    (None, 'Philip the Handsome', '美男子腓力', 1482, 1506, DUKE, MON, C, '27 March 1482 – 25 September 1506; personal rule from 1494; king of Castile from 1504 (jure uxoris, 1506)', '1482年3月27日—1506年9月25日；1494年起亲政；1504年起凭妻权为卡斯蒂利亚国王（1506年）', 'Philip I of Castile', '卡斯蒂利亚的腓力一世'),
    (None, 'Charles V', '查理五世', 1506, 1555, DUKE, MON, C, '25 September 1506 – 25 October 1555 (abdicated at Brussels); declared of age in 1515; king of Spain from 1516, emperor from 1519', '1506年9月25日—1555年10月25日（于布鲁塞尔退位）；1515年宣布成年；1516年起为西班牙国王，1519年起为皇帝', 'Charles V, Holy Roman Emperor', '神圣罗马皇帝查理五世'),
    (None, 'Philip II', '腓力二世', 1555, 1598, DUKE, MON, C, '25 October 1555 – 6 May 1598 (ceded the Netherlands to Isabella and Albert); king of Spain from 1556', '1555年10月25日—1598年5月6日（将尼德兰让予伊莎贝拉与阿尔布雷希特）；1556年起为西班牙国王', 'Philip II of Spain', '西班牙的腓力二世'),
    (None, 'Albert', '阿尔布雷希特', 1598, 1621, ARCHD, MON, C, 'sovereign of the Netherlands with Isabella under the Act of Cession (6 May 1598), the land to revert to Spain if they had no heir; died 13 July 1621', '依让与法案（1598年5月6日）与伊莎贝拉共为尼德兰君主，无嗣则归西班牙；1621年7月13日卒', 'Albert VII, Archduke of Austria', '奥地利大公阿尔布雷希特七世'),
    (None, 'Isabella Clara Eugenia', '伊莎贝拉·克拉拉·欧亨尼娅', 1598, 1621, ARCHDS, MON, C, 'co-sovereign with Albert from 1598 until his death (1621); then governor for Philip IV', '1598年起与阿尔布雷希特共为君主，至其卒（1621年）；其后为腓力四世之总督'),
    (None, 'Philip IV', '腓力四世', 1621, 1665, DUKE, MON, C, '13 July 1621 – 17 September 1665; king of Spain', '1621年7月13日—1665年9月17日；西班牙国王', 'Philip IV of Spain', '西班牙的腓力四世'),
    (None, 'Charles II', '卡洛斯二世', 1665, 1700, DUKE, MON, C, '17 September 1665 – 1 November 1700; king of Spain', '1665年9月17日—1700年11月1日；西班牙国王', 'Charles II of Spain', '西班牙的卡洛斯二世'),
    (None, 'Philip V', '腓力五世', 1700, 1706, DUKE, MON, C, 'proclaimed in Brussels after Charles II\'s death (1700); after Ramillies (May 1706) Brussels and most provinces recognised Charles III', '卡洛斯二世卒后于布鲁塞尔即位（1700年）；拉米伊之役（1706年5月）后布鲁塞尔与多数省份承认卡洛斯三世', 'Philip V of Spain', '西班牙的腓力五世'),
    (None, 'Philip V', '腓力五世', 1706, 1712, DUKE, RIV, C, 'kept Namur, Luxembourg, Charleroi and Nieuwpoort through Max Emanuel until he ceded them to him (2 January 1712)', '经马克西米利安·埃马努埃尔保有那慕尔、卢森堡、沙勒罗瓦与纽波特，至将其让予后者（1712年1月2日）', 'Philip V of Spain', '西班牙的腓力五世'),
    (None, 'Charles VI', '查理六世', 1706, 1714, DUKE, MON, C, 'recognised as Charles III of Spain in Brussels after Ramillies (1706), the provinces governed by the Anglo-Dutch condominium; emperor from 1711; confirmed by the Treaty of Rastatt (1714)', '拉米伊之役后于布鲁塞尔被承认为西班牙的卡洛斯三世（1706年），诸省由英荷共管治理；1711年起为皇帝；依拉施塔特条约确认（1714年）', 'Charles III of Spain', '西班牙的卡洛斯三世'),
    (None, 'Maximilian II Emanuel', '马克西米利安二世·埃马努埃尔', 1712, 1714, DUKE, RIV, C, 'sovereign of the Spanish Netherlands in Namur and Luxembourg by Philip V\'s cession (1712); renounced at Rastatt and Baden (1714)', '依腓力五世之让与为那慕尔与卢森堡之西属尼德兰君主（1712年）；于拉施塔特与巴登放弃（1714年）', 'Elector of Bavaria', '巴伐利亚选帝侯'),
    (None, 'Engelbert II of Nassau', '拿骚的恩格尔贝特二世', 1501, 1504, GG, GOV, C, 'lieutenant-general for Philip the Handsome during his journey to Spain', '美男子腓力赴西班牙期间之副将军'),
    (None, 'William de Croÿ', '威廉·德克罗伊', 1504, 1507, GG, GOV, C, 'governor during Philip\'s second journey and after his death, until Margaret\'s appointment', '腓力第二次出行期间及其卒后之总督，至玛格丽特受任'),
    (None, 'Margaret of Austria', '奥地利的玛格丽特', 1507, 1530, GG, GOV, C, 'governor for her nephew Charles from 1507 (regent during his minority to 1515) until her death (1 December 1530), at Mechelen', '1507年起为其侄查理之总督（至1515年其未成年期间为摄政），驻梅赫伦，至其卒（1530年12月1日）'),
    (None, 'Mary of Hungary', '匈牙利的玛丽', 1531, 1555, GG, GOV, C, 'January 1531 – October 1555, Charles V\'s sister', '1531年1月—1555年10月，查理五世之妹'),
    (None, 'Emmanuel Philibert', '埃马努埃莱·菲利贝托', 1555, 1559, GG, GOV, C, 'duke of Savoy; governor for Philip II; won at Saint-Quentin (1557)', '萨伏依公爵；腓力二世之总督；胜于圣康坦（1557年）', 'Duke of Savoy', '萨伏依公爵'),
    (None, 'Margaret of Parma', '帕尔马的玛格丽特', 1559, 1567, GG, GOV, C, 'Philip II\'s half-sister; resigned when Alba arrived', '腓力二世之异母姐；阿尔瓦抵达后辞职'),
    (None, 'Fernando Álvarez de Toledo', '费尔南多·阿尔瓦雷斯·德托莱多', 1567, 1573, GG, GOV, C, 'set up the Council of Troubles (1567)', '设除乱委员会（1567年）', 'Duke of Alba', '阿尔瓦公爵'),
    (None, 'Luis de Requesens', '路易斯·德雷克森斯', 1573, 1576, GG, GOV, C, '1573 – 5 March 1576 (died)', '1573年—1576年3月5日（卒）'),
    (None, 'John of Austria', '奥地利的唐胡安', 1576, 1578, GG, GOV, C, 'Philip II\'s half-brother; signed the Perpetual Edict (1577); died 1 October 1578', '腓力二世之异母弟；签订永久敕令（1577年）；1578年10月1日卒'),
    (None, 'Alexander Farnese', '亚历山德罗·法尔内塞', 1578, 1592, GG, GOV, C, 'reconquered Flanders and Brabant, took Antwerp (1585); died 3 December 1592', '收复佛兰德与布拉班特，攻取安特卫普（1585年）；1592年12月3日卒', 'Duke of Parma', '帕尔马公爵'),
    (None, 'Peter Ernst of Mansfeld', '曼斯费尔德的彼得·恩斯特', 1592, 1594, GG, GOV, C, 'interim governor', '代理总督'),
    (None, 'Ernest of Austria', '奥地利的埃内斯特', 1594, 1595, GG, GOV, C, 'archduke; died 20 February 1595', '大公；1595年2月20日卒', 'Archduke Ernest', '埃内斯特大公'),
    (None, 'Pedro Enríquez de Acevedo', '佩德罗·恩里克斯·德阿塞韦多', 1595, 1596, GG, GOV, C, 'interim governor', '代理总督', 'Count of Fuentes', '富恩特斯伯爵'),
    (None, 'Albert', '阿尔布雷希特', 1596, 1598, GG, GOV, C, 'governor for Philip II before the cession of 1598', '1598年让与前为腓力二世之总督', 'Albert VII, Archduke of Austria', '奥地利大公阿尔布雷希特七世'),
    (None, 'Isabella Clara Eugenia', '伊莎贝拉·克拉拉·欧亨尼娅', 1621, 1633, GG, GOV, C, 'governor for Philip IV from Albert\'s death until her own (1 December 1633)', '自阿尔布雷希特卒起为腓力四世之总督，至其卒（1633年12月1日）'),
    (None, 'Ferdinand of Austria', '奥地利的斐迪南', 1633, 1641, GG, GOV, C, 'the Cardinal-Infante; won at Nördlingen (1634) on his way to Brussels; died 9 November 1641', '枢机亲王；赴布鲁塞尔途中胜于讷德林根（1634年）；1641年11月9日卒', 'Cardinal-Infante Ferdinand', '枢机亲王斐迪南'),
    (None, 'Francisco de Melo', '弗朗西斯科·德梅洛', 1641, 1644, GG, GOV, C, 'defeated at Rocroi (1643)', '败于罗克鲁瓦（1643年）'),
    (None, 'Manuel de Moura Corte Real', '曼努埃尔·德莫拉·科尔特-雷亚尔', 1644, 1647, GG, GOV, C, '', '', 'Marquis of Castelo Rodrigo', '卡斯特洛罗德里戈侯爵'),
    (None, 'Leopold Wilhelm of Austria', '奥地利的利奥波德·威廉', 1647, 1656, GG, GOV, C, 'archduke; patron of painting (Teniers)', '大公；绘画之赞助者（特尼尔斯）', 'Archduke Leopold Wilhelm', '利奥波德·威廉大公'),
    (None, 'John Joseph of Austria', '奥地利的胡安·何塞', 1656, 1659, GG, GOV, C, 'Philip IV\'s son; defeated at the Dunes (1658)', '腓力四世之子；败于沙丘之役（1658年）'),
    (None, 'Luis de Benavides Carrillo', '路易斯·德贝纳维德斯·卡里略', 1659, 1664, GG, GOV, C, '', '', 'Marquis of Caracena', '卡拉塞纳侯爵'),
    (None, 'Francisco de Moura Corte Real', '弗朗西斯科·德莫拉·科尔特-雷亚尔', 1664, 1668, GG, GOV, C, 'the War of Devolution (1667–1668)', '遗产战争（1667—1668年）', 'Marquis of Castelo Rodrigo', '卡斯特洛罗德里戈侯爵'),
    (None, 'Íñigo Melchor de Velasco', '伊尼戈·梅尔乔·德贝拉斯科', 1668, 1670, GG, GOV, C, '', '', 'Duke of Frías', '弗里亚斯公爵'),
    (None, 'Juan Domingo de Zúñiga y Fonseca', '胡安·多明戈·德苏尼加-丰塞卡', 1670, 1675, GG, GOV, C, '', '', 'Count of Monterrey', '蒙特雷伯爵'),
    (None, 'Carlos de Aragón de Gurrea', '卡洛斯·德阿拉贡·德古雷亚', 1675, 1677, GG, GOV, C, '', '', 'Duke of Villahermosa', '比利亚埃尔莫萨公爵'),
    (None, 'Alessandro Farnese', '亚历山德罗·法尔内塞', 1678, 1682, GG, GOV, C, 'the Prince of Parma (1635–1689), not the governor of 1578–1592', '帕尔马亲王（1635—1689年），非1578—1592年之总督', 'Prince of Parma', '帕尔马亲王'),
    (None, 'Ottone Enrico del Carretto', '奥托内·恩里科·德尔卡雷托', 1682, 1685, GG, GOV, C, '', '', 'Marquis of Grana', '格拉纳侯爵'),
    (None, 'Francisco Antonio de Agurto', '弗朗西斯科·安东尼奥·德阿古尔托', 1685, 1692, GG, GOV, C, '', '', 'Marquess of Gastañaga', '加斯塔尼亚加侯爵'),
    (None, 'Maximilian II Emanuel', '马克西米利安二世·埃马努埃尔', 1692, 1706, GG, GOV, C, 'elector of Bavaria; governor for Charles II and Philip V until Ramillies', '巴伐利亚选帝侯；卡洛斯二世与腓力五世之总督，至拉米伊之役', 'Elector of Bavaria', '巴伐利亚选帝侯'),
    (None, 'Isidoro de la Cueva y Benavides', '伊西多罗·德拉奎瓦-贝纳维德斯', 1701, 1704, GG, GOV, C, 'acting governor during Max Emanuel\'s absence in Bavaria', '马克西米利安·埃马努埃尔赴巴伐利亚期间之代理总督', {'acting': 'true'}),
], W, LBUR)

# ---- Austrian Netherlands: enwiki "List of governors of the Habsburg Netherlands" and "Austrian Netherlands"

# ---- Lordship of Monaco: enwiki "List of rulers of Monaco"
LLMO = ('enwiki "List of rulers of Monaco"', '英文维基“摩纳哥统治者列表”')
RUN(LMO, [
    (None, 'Jean I', '让一世', 1419, 1428, LORD, MON, C, 'joint lord with his brothers from 5 June 1419, sole lord from 1427; ceded Monaco to the duke of Milan (1428, WorldStatesmen)', '1419年6月5日起与其兄弟共为领主，1427年起独为领主；将摩纳哥让予米兰公爵（1428年，据WorldStatesmen）'),
    (None, 'Ambroise', '昂布鲁瓦兹', 1419, 1427, LORD, MON, C, 'joint lord; took Menton and Roquebrune when Jean bought out his brothers (1427)', '共为领主；让收买其兄弟时取芒通与罗克布吕讷（1427年）'),
    (None, 'Antoine', '安托万', 1419, 1427, LORD, MON, C, 'joint lord; died 1427', '共为领主；1427年卒'),
    (None, 'Jean I', '让一世', 1436, 1454, LORD, MON, C, 'recovered Monaco (March 1436); a prisoner of Savoy, his wife Pomellina Fregoso held the rock; died 8 May 1454', '收复摩纳哥（1436年3月）；为萨伏依所囚期间由其妻波梅莉娜·弗雷戈索守城岩；1454年5月8日卒'),
    (None, 'Catalan', '卡塔兰', 1454, 1457, LORD, MON, C, '8 May 1454 – July 1457', '1454年5月8日—1457年7月'),
    (None, 'Claudine', '克洛迪娜', 1457, 1458, LADY, MON, C, 'lady of Monaco from July 1457 under the regency of her grandmother Pomellina Fregoso; ceded the rule to Lambert (16 March 1458), lady de jure until 1515', '1457年7月起为摩纳哥女领主，由其祖母波梅莉娜·弗雷戈索摄政；1458年3月16日将统治让予朗贝尔，名义上为女领主至1515年'),
    (None, 'Pomellina Fregoso', '波梅莉娜·弗雷戈索', 1457, 1458, REGT, REG, C, 'regent for her granddaughter Claudine', '为其孙女克洛迪娜摄政'),
    (None, 'Lambert', '朗贝尔', 1458, 1494, LORD, MON, C, '16 March 1458 – March 1494; married Claudine (1465)', '1458年3月16日—1494年3月；娶克洛迪娜（1465年）', 'Lamberto Grimaldi', '朗贝托·格里马尔迪'),
    (None, 'Jean II', '让二世', 1494, 1505, LORD, MON, C, 'March 1494 – 11 October 1505 (murdered by his brother Lucien)', '1494年3月—1505年10月11日（为其弟吕西安所杀）'),
    (None, 'Lucien', '吕西安', 1505, 1523, LORD, MON, C, '11 October 1505 – 22 August 1523 (murdered by his nephew Bartolomeo Doria)', '1505年10月11日—1523年8月22日（为其甥巴尔托洛梅奥·多里亚所杀）'),
    (None, 'Augustin', '奥古斯坦', 1523, 1524, REGT, REG, C, 'bishop of Grasse, regent for Honoré I (de facto lord) from 22 August 1523 to 1532; placed Monaco under Spanish protection (1524)', '格拉斯主教，1523年8月22日至1532年为奥诺雷一世摄政（事实上之领主）；将摩纳哥置于西班牙保护之下（1524年）', 'Augustin Grimaldi', '奥古斯坦·格里马尔迪'),
    (None, 'Honoré I', '奥诺雷一世', 1523, 1524, LORD, MON, C, 'lord from 22 August 1523 (aged nine months) to 1581; clipped at the end of the lordship (1524)', '1523年8月22日（九个月大）起为领主至1581年；截至领地终止（1524年）'),
], W + ';' + WS_MON, LLMO)

# ---- Dutch Republic: enwiki "List of stadtholders in the Low Countries" (Holland) and "List of grand pensionaries" (Holland)
LDR = ('enwiki "List of stadtholders in the Low Countries" (Holland) and "List of grand pensionaries"', '英文维基“低地国家执政列表”（荷兰省）与“大议长列表”')
RUN(DR, [
    ('R023990', None, None, 1581, 1584, STH, HOS, C, 'stadtholder of Holland and Zeeland from 1572; murdered at Delft (10 July 1584)', '1572年起为荷兰与泽兰执政；于代尔夫特遇刺（1584年7月10日）', 'William the Silent', '沉默者威廉'),
    ('R023991', None, None, 1581, 1584, GP, HOG, C, 'land\'s advocate of Holland 1572 – 16 March 1584', '1572年—1584年3月16日任荷兰省法律顾问'),
    (None, 'Francis', '弗朗索瓦', 1582, 1583, 'title.prince_and_lord_of_the_netherlands', MON, C, 'duke of Anjou, accepted as sovereign under the Treaty of Plessis-lès-Tours (1580), inaugurated in Brabant and Flanders (1582); left after the "French Fury" at Antwerp (January 1583) in June 1583', '安茹公爵，依普莱西-莱图尔条约（1580年）被接受为君主，于布拉班特与佛兰德就位（1582年）；安特卫普“法国之怒”（1583年1月）后于1583年6月离去', 'Francis, Duke of Anjou', '安茹公爵弗朗索瓦'),
    ('R015625', None, None, 1585, 1625, STH, HOS, C, 'stadtholder of Holland and Zeeland from 1 November 1585; prince of Orange from 1618; died 23 April 1625', '1585年11月1日起为荷兰与泽兰执政；1618年起为奥兰治亲王；1625年4月23日卒'),
    ('R015626', None, None, 1586, 1619, GP, HOG, C, '16 March 1586 – 12 May 1619; executed 13 May 1619', '1586年3月16日—1619年5月12日；1619年5月13日被处决'),
    (None, 'Robert Dudley', '罗伯特·达德利', 1586, 1587, GG, GOV, C, 'governor-general accepted by the States General (January 1586) under the Treaty of Nonsuch; returned to England (December 1587)', '依农萨奇条约为联省议会所接受之总督（1586年1月）；返回英格兰（1587年12月）', 'Earl of Leicester', '莱斯特伯爵'),
    ('R015627', None, None, 1619, 1621, GP, HOG, C, '12 May 1619 – 1621', '1619年5月12日—1621年'),
    ('R015628', None, None, 1621, 1629, GP, HOG, C, '', ''),
    ('R015629', None, None, 1625, 1647, STH, HOS, C, 'stadtholder of Holland and Zeeland 1625 – 14 March 1647', '1625年—1647年3月14日任荷兰与泽兰执政'),
    ('R015630', None, None, 1629, 1631, GP, HOG, C, 'first tenure', '第一任'),
    ('R015631', None, None, 1631, 1636, GP, HOG, C, 'first tenure', '第一任'),
    ('R015632', None, None, 1636, 1651, GP, HOG, C, 'second tenure', '第二任'),
    ('R015633', None, None, 1647, 1650, STH, HOS, C, '14 March 1647 – 6 November 1650 (died)', '1647年3月14日—1650年11月6日（卒）'),
    ('R015634', None, None, 1651, 1653, GP, HOG, C, 'second tenure, to 30 July 1653', '第二任，至1653年7月30日'),
    ('R015635', None, None, 1653, 1672, GP, HOG, C, '30 July 1653 – 4 August 1672; murdered 20 August 1672', '1653年7月30日—1672年8月4日；1672年8月20日遇害'),
    ('R015636', None, None, 1672, 1688, GP, HOG, C, '20 August 1672 – 5 December 1688', '1672年8月20日—1688年12月5日'),
    ('R015637', None, None, 1672, 1702, STH, HOS, C, 'stadtholder of Holland from 4 July 1672; king of England, Scotland and Ireland from 1689 (not a union, S243); died 8 March 1702', '1672年7月4日起为荷兰省执政；1689年起为英格兰、苏格兰与爱尔兰国王（不作君合，S243）；1702年3月8日卒'),
    ('R015638', None, None, 1688, 1689, GP, HOG, C, '5 December 1688 – 24 March 1689', '1688年12月5日—1689年3月24日'),
    ('R015639', None, None, 1689, 1720, GP, HOG, C, '27 May 1689 – 3 August 1720', '1689年5月27日—1720年8月3日'),
    ('R015640', None, None, 1720, 1727, GP, HOG, C, '', ''),
    ('R015641', None, None, 1727, 1736, GP, HOG, C, '', ''),
    ('R015642', None, None, 1737, 1746, GP, HOG, C, '4 April 1737 – 7 July 1746', '1737年4月4日—1746年7月7日'),
    ('R015643', None, None, 1746, 1746, GP, HOG, C, '7 July – 23 September 1746', '1746年7月7日—9月23日'),
    ('R015644', None, None, 1746, 1749, GP, HOG, C, '23 September 1746 – 18 June 1749', '1746年9月23日—1749年6月18日'),
    ('R015645', None, None, 1747, 1751, STH, HOS, C, 'stadtholder of Holland from May 1747, hereditary stadtholder of all provinces; died 22 October 1751', '1747年5月起为荷兰省执政，各省世袭执政；1751年10月22日卒'),
    (None, 'Anne', '安妮', 1751, 1759, REGT, REG, C, 'gouvernante for her son William V from October 1751 to her death (12 January 1759)', '1751年10月起为其子威廉五世之摄政，至其卒（1759年1月12日）', 'Anne of Hanover', '汉诺威的安妮'),
    (None, 'Louis Ernest of Brunswick-Lüneburg', '不伦瑞克-吕讷堡的路易·恩斯特', 1759, 1766, REGT, REG, C, 'guardian of William V and acting captain-general until his majority (8 March 1766)', '威廉五世之监护人与代理总司令，至其成年（1766年3月8日）'),
    ('R015646', None, None, 1749, 1772, GP, HOG, C, '18 June 1749 – 5 November 1772', '1749年6月18日—1772年11月5日'),
    ('R015647', None, None, 1751, 1795, STH, HOS, C, 'hereditary stadtholder from 22 October 1751 (regencies to 1766); fled to England 18 January 1795', '1751年10月22日起为世袭执政（至1766年由人摄政）；1795年1月18日逃往英格兰'),
    ('R015648', None, None, 1772, 1787, GP, HOG, C, '', ''),
    ('R015649', None, None, 1787, 1795, GP, HOG, C, '9 November 1787 – 9 February 1795', '1787年11月9日—1795年2月9日'),
], W + ';' + TAC_NL, LDR)

# ---- Kingdom of the Netherlands: enwiki "Monarchy of the Netherlands" and "List of prime ministers of the Netherlands"
LNL = ('enwiki "Monarchy of the Netherlands" and "List of prime ministers of the Netherlands"', '英文维基“荷兰君主制”与“荷兰首相列表”')
RUN(NL, [
    ('R023998', None, None, 1813, 1815, PRINCE, MON, C, 'Sovereign Prince from 2 December 1813 until he proclaimed himself king (16 March 1815)', '1813年12月2日起为主权亲王，至其自立为王（1815年3月16日）', 'William Frederick, Prince of Orange-Nassau', '奥兰治-拿骚亲王威廉·弗雷德里克'),
    ('R017127', None, None, 1815, 1840, KING, MON, C, '16 March 1815 – 7 October 1840 (abdicated)', '1815年3月16日—1840年10月7日（退位）'),
    ('R017864', None, None, 1840, 1849, KING, MON, C, '7 October 1840 – 17 March 1849', '1840年10月7日—1849年3月17日'),
    ('R017865', None, None, 1848, 1848, PM, HOG, C, '25 March – 17 May 1848; chairman of the Council of Ministers', '1848年3月25日—5月17日；部长会议主席'),
    ('R017866', None, None, 1848, 1849, PM, HOG, C, '21 November 1848 – 1 November 1849', '1848年11月21日—1849年11月1日'),
    ('R017867', None, None, 1849, 1853, PM, HOG, C, 'first government', '第一次组阁'),
    ('R017868', None, None, 1849, 1890, KING, MON, C, '17 March 1849 – 23 November 1890', '1849年3月17日—1890年11月23日'),
    ('R017869', None, None, 1853, 1856, PM, HOG, C, 'first government', '第一次组阁'),
    ('R017870', None, None, 1856, 1858, PM, HOG, C, '', ''),
    ('R017871', None, None, 1858, 1860, PM, HOG, C, '', ''),
    ('R017872', None, None, 1860, 1861, PM, HOG, C, 'second government', '第二次组阁'),
    ('R017873', None, None, 1861, 1861, PM, HOG, C, '14 March – 10 November 1861', '1861年3月14日—11月10日'),
    ('R017874', None, None, 1861, 1862, PM, HOG, C, '', ''),
    ('R017875', None, None, 1862, 1866, PM, HOG, C, 'second government', '第二次组阁'),
    ('R017876', None, None, 1866, 1866, PM, HOG, C, '10 February – 1 June 1866', '1866年2月10日—6月1日'),
    ('R017877', 'Julius van Zuylen van Nijevelt', '尤利乌斯·范席伦·范奈韦尔特', 1866, 1868, PM, HOG, C, '1 June 1866 – 4 June 1868 (the legacy row named his cousin Jacob, PM in 1861)', '1866年6月1日—1868年6月4日（旧行误作其堂兄、1861年任首相之雅各布）'),
    ('R017878', None, None, 1868, 1871, PM, HOG, C, '', ''),
    ('R017879', None, None, 1871, 1872, PM, HOG, C, 'third government; died in office', '第三次组阁；卒于任上'),
    ('R017880', None, None, 1872, 1874, PM, HOG, C, '', ''),
    ('R017881', None, None, 1874, 1877, PM, HOG, C, 'first government', '第一次组阁'),
    ('R017882', None, None, 1877, 1879, PM, HOG, C, '', ''),
    ('R017883', 'Theo van Lynden van Sandenburg', '特奥·范林登·范桑登堡', 1879, 1883, PM, HOG, C, '21 August 1879 – 22 April 1883 (the legacy row had the first name Constantijn)', '1879年8月21日—1883年4月22日（旧行作康斯坦丁）'),
    ('R017884', None, None, 1883, 1888, PM, HOG, C, 'second government', '第二次组阁'),
    ('R017885', None, None, 1888, 1891, PM, HOG, C, '', ''),
    ('R017886', None, None, 1890, 1948, QUEEN, MON, C, '23 November 1890 – 4 September 1948 (abdicated); her mother Emma regent to 1898; in London 1940–1945', '1890年11月23日—1948年9月4日（退位）；其母埃玛摄政至1898年；1940—1945年在伦敦'),
    (None, 'Emma', '埃玛', 1890, 1898, QREG, REG, C, 'queen mother, regent for Wilhelmina from 23 November 1890 to 31 August 1898', '王太后，1890年11月23日至1898年8月31日为威廉明娜摄政', 'Emma of Waldeck and Pyrmont', '瓦尔德克-皮尔蒙特的埃玛', {'src': W + ';' + ARCH_NL}),
    ('R017887', None, None, 1891, 1894, PM, HOG, C, '', ''),
    ('R017888', None, None, 1894, 1897, PM, HOG, C, '', ''),
    ('R017889', None, None, 1897, 1901, PM, HOG, C, '', ''),
    ('R017890', None, None, 1901, 1905, PM, HOG, C, '', ''),
    ('R017891', None, None, 1905, 1908, PM, HOG, C, '', ''),
    ('R017892', None, None, 1908, 1913, PM, HOG, C, '', ''),
    ('R017893', None, None, 1913, 1918, PM, HOG, C, '', ''),
    ('R017894', None, None, 1918, 1925, PM, HOG, C, 'first and second governments', '第一、二次组阁'),
    ('R017895', None, None, 1925, 1926, PM, HOG, C, 'first government', '第一次组阁'),
    ('R017896', None, None, 1926, 1929, PM, HOG, C, 'first government', '第一次组阁'),
    ('R017897', None, None, 1929, 1933, PM, HOG, C, 'third government', '第三次组阁'),
    ('R017898', None, None, 1933, 1939, PM, HOG, C, 'second to fifth governments', '第二至五次组阁'),
    ('R017899', None, None, 1939, 1940, PM, HOG, C, 'second government; went into exile with the government (May 1940)', '第二次组阁；随政府流亡（1940年5月）'),
    ('R017900', None, None, 1940, 1945, PM, HOG, C, 'in London, 3 September 1940 – 25 June 1945', '在伦敦，1940年9月3日—1945年6月25日'),
    ('R017901', None, None, 1945, 1946, PM, HOG, C, '', ''),
    ('R017902', None, None, 1946, 1948, PM, HOG, C, 'first government', '第一次组阁'),
    ('R017903', None, None, 1948, 1958, PM, HOG, C, '', ''),
    ('R017904', None, None, 1948, 1980, QUEEN, MON, C, '4 September 1948 – 30 April 1980 (abdicated)', '1948年9月4日—1980年4月30日（退位）'),
    ('R017905', None, None, 1958, 1959, PM, HOG, C, 'second government', '第二次组阁'),
    ('R017906', None, None, 1959, 1963, PM, HOG, C, '', ''),
    ('R017907', None, None, 1963, 1965, PM, HOG, C, '', ''),
    ('R017908', None, None, 1965, 1966, PM, HOG, C, '', ''),
    ('R017909', None, None, 1966, 1967, PM, HOG, C, '', ''),
    ('R017910', None, None, 1967, 1971, PM, HOG, C, '', ''),
    ('R017911', None, None, 1971, 1973, PM, HOG, C, '', ''),
    ('R017912', None, None, 1973, 1977, PM, HOG, C, '', ''),
    ('R017913', None, None, 1977, 1982, PM, HOG, C, '', ''),
    ('R017914', None, None, 1980, 2013, QUEEN, MON, C, '30 April 1980 – 30 April 2013 (abdicated)', '1980年4月30日—2013年4月30日（退位）'),
    ('R017915', None, None, 1982, 1994, PM, HOG, C, '', ''),
    ('R017916', None, None, 1994, 2002, PM, HOG, C, '', ''),
    ('R017917', None, None, 2002, 2010, PM, HOG, C, '', ''),
    ('R017918', None, None, 2010, 2024, PM, HOG, C, '14 October 2010 – 2 July 2024', '2010年10月14日—2024年7月2日'),
    ('R017919', None, None, 2013, '', KING, MON, C, 'from 30 April 2013', '2013年4月30日起'),
    ('R017920', None, None, 2024, 2026, PM, HOG, C, '2 July 2024 – 23 February 2026', '2024年7月2日—2026年2月23日', {'src': W + ';' + AP_JET}),
    ('R017921', None, None, 2026, '', PM, HOG, C, 'from 23 February 2026 (minority government of D66, VVD and CDA)', '2026年2月23日起（民主六六党、自民党与基民盟之少数政府）', {'src': W + ';' + AP_JET}),
], W + ';' + ARCH_NL, LNL)

# ---- Luxembourg: enwiki "Monarchy of Luxembourg" and "List of prime ministers of Luxembourg"
LLU = ('enwiki "Monarchy of Luxembourg" and "List of prime ministers of Luxembourg"', '英文维基“卢森堡君主制”与“卢森堡首相列表”')
RUN(LU, [
    ('R017170', None, None, 1839, 1840, GDUKE, MON, C, 'grand duke from 9 June 1815; the grand duchy counts from 1839 (D3 a); abdicated 7 October 1840', '1815年6月9日起为大公；大公国自1839年起计（D3 a）；1840年10月7日退位', {'src': W + ';' + B_LUX}),
    ('R017171', None, None, 1840, 1849, GDUKE, MON, C, '7 October 1840 – 17 March 1849', '1840年10月7日—1849年3月17日'),
    ('R017172', None, None, 1848, 1848, PM, HOG, C, '1 August – 6 December 1848; the first head of government', '1848年8月1日—12月6日；首任政府首脑'),
    ('R017173', None, None, 1848, 1853, PM, HOG, C, '6 December 1848 – 23 September 1853 (dismissed)', '1848年12月6日—1853年9月23日（被免）'),
    ('R017174', None, None, 1849, 1890, GDUKE, MON, C, '17 March 1849 – 23 November 1890', '1849年3月17日—1890年11月23日'),
    ('R017175', None, None, 1853, 1860, PM, HOG, C, 'president of the government from 1857 after the coup of 1856', '1856年政变后，1857年起为政府主席'),
    ('R017176', None, None, 1860, 1867, PM, HOG, C, '', ''),
    ('R017177', None, None, 1867, 1874, PM, HOG, C, '', ''),
    ('R017178', None, None, 1874, 1885, PM, HOG, C, '', ''),
    ('R017179', None, None, 1885, 1888, PM, HOG, C, '', ''),
    ('R017180', None, None, 1888, 1915, PM, HOG, C, '22 September 1888 – 12 October 1915 (died in office); Mathias Mongenast\'s interim of 25 days is not entered (A.3)', '1888年9月22日—1915年10月12日（卒于任上）；马蒂亚斯·蒙热纳斯特为期25日之代理未录入（A.3）'),
    ('R017181', None, None, 1890, 1905, GDUKE, MON, C, '23 November 1890 – 17 November 1905; regent in 1889 and 1890 for William III', '1890年11月23日—1905年11月17日；1889年与1890年为威廉三世摄政'),
    ('R017182', None, None, 1905, 1912, GDUKE, MON, C, '17 November 1905 – 25 February 1912; ill, under his wife\'s regency from 1908', '1905年11月17日—1912年2月25日；患病，1908年起由其妻摄政'),
    (None, 'Marie Anne', '玛丽·安娜', 1908, 1912, REGT, REG, C, 'regent for her husband William IV from 19 November 1908 and for her daughter Marie-Adélaïde until 18 June 1912', '1908年11月19日起为其夫威廉四世摄政，并为其女玛丽-阿黛拉伊德摄政至1912年6月18日', 'Maria Ana of Portugal', '葡萄牙的玛丽亚·安娜', {'src': W + ';' + MON_LU}),
    ('R017183', None, None, 1912, 1919, GDUCH, MON, C, '25 February 1912 – 14 January 1919 (abdicated)', '1912年2月25日—1919年1月14日（退位）'),
    ('R017184', None, None, 1915, 1916, PM, HOG, C, '', ''),
    ('R017185', None, None, 1916, 1917, PM, HOG, C, '', ''),
    ('R017186', None, None, 1917, 1918, PM, HOG, C, '', ''),
    ('R017187', None, None, 1918, 1925, PM, HOG, C, '', ''),
    ('R017188', None, None, 1919, 1940, GDUCH, MON, C, '14 January 1919; in exile from May 1940 (the gap 1940–1944)', '1919年1月14日起；1940年5月起流亡（1940—1944年中断）'),
    ('R017189', None, None, 1925, 1926, PM, HOG, C, '', ''),
    ('R017190', None, None, 1926, 1937, PM, HOG, C, 'first tenure', '第一任'),
    ('R017191', None, None, 1937, 1940, PM, HOG, C, 'from 5 November 1937; in exile in London 1940–1944', '1937年11月5日起；1940—1944年流亡伦敦'),
    ('R024010', None, None, 1944, 1964, GDUCH, MON, C, 'after the liberation (returned April 1945) until her abdication (12 November 1964)', '解放后（1945年4月回国）至其退位（1964年11月12日）'),
    ('R024011', None, None, 1944, 1953, PM, HOG, C, 'after the liberation (23 November 1944) until his death (23 December 1953)', '解放后（1944年11月23日）至其卒（1953年12月23日）'),
    ('R017192', None, None, 1953, 1958, PM, HOG, C, 'second tenure', '第二任'),
    ('R017193', None, None, 1958, 1959, PM, HOG, C, 'died in office', '卒于任上'),
    ('R017194', None, None, 1959, 1974, PM, HOG, C, 'first tenure', '第一任'),
    ('R017195', None, None, 1964, 2000, GDUKE, MON, C, '12 November 1964 – 7 October 2000 (abdicated)', '1964年11月12日—2000年10月7日（退位）'),
    ('R017196', None, None, 1974, 1979, PM, HOG, C, '', ''),
    ('R017197', None, None, 1979, 1984, PM, HOG, C, 'second tenure', '第二任'),
    ('R017198', None, None, 1984, 1995, PM, HOG, C, '', ''),
    ('R017199', None, None, 1995, 2013, PM, HOG, C, '', ''),
    ('R017200', None, None, 2000, 2025, GDUKE, MON, C, '7 October 2000 – 3 October 2025 (abdicated); his son Guillaume lieutenant-representative from 8 October 2024', '2000年10月7日—2025年10月3日（退位）；其子纪尧姆2024年10月8日起为代表亲王', {'src': W + ';' + GOV_LU}),
    ('R017201', None, None, 2013, 2023, PM, HOG, C, '', ''),
    ('R017202', None, None, 2023, '', PM, HOG, C, 'from 17 November 2023', '2023年11月17日起', {'src': W + ';' + GOV_LU}),
    ('R017203', None, None, 2025, '', GDUKE, MON, C, 'sworn in on 3 October 2025', '2025年10月3日宣誓就任', {'src': W + ';' + GOV_LU}),
], W, LLU)

# ---- Belgium: enwiki "Monarchy of Belgium" and "List of prime ministers of Belgium"
LBE = ('enwiki "Monarchy of Belgium" and "List of prime ministers of Belgium"', '英文维基“比利时君主制”与“比利时首相列表”')
RUN(BE, [
    ('R017472', None, None, 1831, 1831, REGT, REG, C, 'regent elected by the National Congress, 25 February – 21 July 1831', '国民议会所选之摄政，1831年2月25日—7月21日'),
    (None, 'Étienne Constantin de Gerlache', '埃蒂安·康斯坦丁·德·热拉什', 1831, 1831, PM, HOG, C, '27 February – 10 March 1831, the first government (Parlement.com: chairman of the council of ministers, 26 February – 15 March 1831)', '1831年2月27日—3月10日，首届政府（据Parlement.com：部长会议主席，1831年2月26日—3月15日）', {'src': W + ';' + PARL_GER}),
    ('R017473', None, None, 1831, 1831, PM, HOG, C, '10 March – 24 July 1831', '1831年3月10日—7月24日'),
    ('R017474', None, None, 1831, 1832, PM, HOG, C, '', ''),
    ('R017475', None, None, 1831, 1865, KING, MON, C, '21 July 1831 – 10 December 1865', '1831年7月21日—1865年12月10日'),
    ('R017476', None, None, 1832, 1834, PM, HOG, C, '', ''),
    ('R017477', None, None, 1834, 1840, PM, HOG, C, 'first tenure', '第一任'),
    ('R017478', None, None, 1840, 1841, PM, HOG, C, 'second tenure', '第二任'),
    ('R017479', None, None, 1841, 1845, PM, HOG, C, '', ''),
    ('R017480', None, None, 1845, 1846, PM, HOG, C, '', ''),
    ('R017481', None, None, 1846, 1847, PM, HOG, C, 'second tenure', '第二任'),
    ('R017482', None, None, 1847, 1852, PM, HOG, C, 'first tenure', '第一任'),
    ('R017483', None, None, 1852, 1855, PM, HOG, C, '', ''),
    ('R017484', None, None, 1855, 1857, PM, HOG, C, '', ''),
    ('R017485', None, None, 1857, 1868, PM, HOG, C, 'second tenure', '第二任'),
    ('R017486', None, None, 1865, 1909, KING, MON, C, '17 December 1865 – 17 December 1909; sovereign of the Congo Free State in person 1885–1908', '1865年12月17日—1909年12月17日；1885—1908年以个人身份为刚果自由邦君主'),
    ('R017487', None, None, 1868, 1870, PM, HOG, C, 'first tenure', '第一任'),
    ('R017488', None, None, 1870, 1871, PM, HOG, C, '', ''),
    ('R017489', None, None, 1871, 1874, PM, HOG, C, 'third tenure; died in office', '第三任；卒于任上'),
    ('R017490', None, None, 1874, 1878, PM, HOG, C, 'first tenure', '第一任'),
    ('R017491', None, None, 1878, 1884, PM, HOG, C, 'second tenure', '第二任'),
    ('R017492', None, None, 1884, 1884, PM, HOG, C, '16 June – 26 October 1884', '1884年6月16日—10月26日'),
    ('R017493', None, None, 1884, 1894, PM, HOG, C, '', ''),
    ('R017494', None, None, 1894, 1896, PM, HOG, C, '', ''),
    ('R017495', None, None, 1896, 1899, PM, HOG, C, 'first tenure', '第一任'),
    ('R017496', None, None, 1899, 1899, PM, HOG, C, '24 January – 5 August 1899', '1899年1月24日—8月5日'),
    ('R017497', None, None, 1899, 1907, PM, HOG, C, 'second tenure', '第二任'),
    ('R017498', None, None, 1907, 1907, PM, HOG, C, '2 May – 31 December 1907 (died in office)', '1907年5月2日—12月31日（卒于任上）'),
    ('R017499', None, None, 1908, 1911, PM, HOG, C, '', ''),
    ('R017500', None, None, 1909, 1934, KING, MON, C, '23 December 1909 – 17 February 1934', '1909年12月23日—1934年2月17日'),
    ('R017501', None, None, 1911, 1918, PM, HOG, C, 'first tenure, in Sainte-Adresse from 1914', '第一任，1914年起在圣阿德雷斯'),
    ('R017502', None, None, 1918, 1918, PM, HOG, C, '1 June – 21 November 1918', '1918年6月1日—11月21日'),
    ('R017503', None, None, 1918, 1920, PM, HOG, C, '', ''),
    ('R017504', None, None, 1920, 1921, PM, HOG, C, '', ''),
    ('R017505', None, None, 1921, 1925, PM, HOG, C, 'first tenure', '第一任'),
    ('R017506', None, None, 1925, 1925, PM, HOG, C, '13 May – 17 June 1925', '1925年5月13日—6月17日'),
    ('R017507', None, None, 1925, 1926, PM, HOG, C, '', ''),
    ('R017508', None, None, 1926, 1931, PM, HOG, C, '', ''),
    ('R017509', None, None, 1931, 1932, PM, HOG, C, '', ''),
    ('R017510', None, None, 1932, 1934, PM, HOG, C, 'second tenure', '第二任'),
    ('R017511', None, None, 1934, 1935, PM, HOG, C, 'second tenure', '第二任'),
    ('R017512', None, None, 1934, 1951, KING, MON, C, '23 February 1934 – 16 July 1951 (abdicated); a prisoner of the Germans 1940–1945, his brother Charles regent 1944–1950', '1934年2月23日—1951年7月16日（退位）；1940—1945年为德国所囚，其弟夏尔1944—1950年摄政'),
    ('R017513', None, None, 1935, 1937, PM, HOG, C, '', ''),
    ('R017514', None, None, 1937, 1938, PM, HOG, C, '', ''),
    ('R017515', None, None, 1938, 1939, PM, HOG, C, 'first tenure', '第一任'),
    ('R017516', None, None, 1939, 1945, PM, HOG, C, 'in London from October 1940', '1940年10月起在伦敦'),
    ('R017517', None, None, 1944, 1950, REGT, REG, C, 'Prince Charles, regent from 20 September 1944 to 22 July 1950', '夏尔亲王，1944年9月20日至1950年7月22日为摄政'),
    ('R017518', None, None, 1945, 1946, PM, HOG, C, 'first and second governments, 12 February 1945 – 13 March 1946', '第一、二次组阁，1945年2月12日—1946年3月13日'),
    (None, 'Paul-Henri Spaak', '保罗-亨利·斯帕克', 1946, 1946, PM, HOG, C, '13 – 31 March 1946 (second tenure; the government failed its vote of confidence)', '1946年3月13日—31日（第二任；政府未获信任票）'),
    ('R017519', None, None, 1946, 1946, PM, HOG, C, '31 March – 3 August 1946', '1946年3月31日—8月3日'),
    ('R017520', None, None, 1946, 1947, PM, HOG, C, '', ''),
    ('R017521', None, None, 1947, 1949, PM, HOG, C, 'third tenure', '第三任'),
    ('R017522', None, None, 1949, 1950, PM, HOG, C, 'first tenure', '第一任'),
    ('R017523', None, None, 1950, 1950, PM, HOG, C, '8 June – 16 August 1950', '1950年6月8日—8月16日'),
    ('R017524', None, None, 1950, 1952, PM, HOG, C, '', ''),
    ('R017525', None, None, 1951, 1993, KING, MON, C, '17 July 1951 – 31 July 1993 (died)', '1951年7月17日—1993年7月31日（卒）'),
    ('R017526', None, None, 1952, 1954, PM, HOG, C, '', ''),
    ('R017527', None, None, 1954, 1958, PM, HOG, C, 'fourth government', '第四次组阁'),
    ('R017528', None, None, 1958, 1961, PM, HOG, C, 'second to fourth governments', '第二至四次组阁'),
    ('R017529', None, None, 1961, 1965, PM, HOG, C, '', ''),
    ('R017530', None, None, 1965, 1966, PM, HOG, C, '', ''),
    ('R017531', None, None, 1966, 1968, PM, HOG, C, 'first tenure', '第一任'),
    ('R017532', None, None, 1968, 1973, PM, HOG, C, 'fifth and sixth governments', '第五、六次组阁'),
    ('R017533', None, None, 1973, 1974, PM, HOG, C, '', ''),
    ('R017534', None, None, 1974, 1978, PM, HOG, C, '', ''),
    ('R017535', None, None, 1978, 1979, PM, HOG, C, 'second tenure', '第二任'),
    ('R017536', None, None, 1979, 1981, PM, HOG, C, 'first to fourth governments', '第一至四次组阁'),
    ('R017537', None, None, 1981, 1981, PM, HOG, C, '31 March – 17 December 1981', '1981年3月31日—12月17日'),
    ('R017538', None, None, 1981, 1992, PM, HOG, C, 'fifth to ninth governments', '第五至九次组阁'),
    ('R017539', None, None, 1992, 1999, PM, HOG, C, '', ''),
    ('R017540', None, None, 1993, 2013, KING, MON, C, '9 August 1993 – 21 July 2013 (abdicated)', '1993年8月9日—2013年7月21日（退位）'),
    ('R017541', None, None, 1999, 2008, PM, HOG, C, '', ''),
    ('R017542', None, None, 2008, 2008, PM, HOG, C, '20 March – 30 December 2008', '2008年3月20日—12月30日'),
    ('R017543', None, None, 2008, 2009, PM, HOG, C, '', ''),
    ('R017544', None, None, 2009, 2011, PM, HOG, C, 'second tenure', '第二任'),
    ('R017545', None, None, 2011, 2014, PM, HOG, C, '', ''),
    ('R017546', None, None, 2013, '', KING, MON, C, 'from 21 July 2013', '2013年7月21日起'),
    ('R017547', None, None, 2014, 2019, PM, HOG, C, '', ''),
    ('R017548', None, None, 2019, 2020, PM, HOG, C, '', ''),
    ('R017549', None, None, 2020, 2025, PM, HOG, C, '1 October 2020 – 3 February 2025', '2020年10月1日—2025年2月3日'),
    ('R017550', None, None, 2025, '', PM, HOG, C, 'from 3 February 2025; the King refused his resignation of 2 November 2026', '2025年2月3日起；国王拒绝其2026年11月2日之辞呈', {'src': W + ';' + BELGA_DW}),
], W, LBE)

# ---- Monaco: enwiki "List of rulers of Monaco"
LMOL = ('enwiki "List of rulers of Monaco"', '英文维基“摩纳哥统治者列表”')
RUN(MO, [
    ('R017120', None, None, 1861, 1889, PRINCE, MON, C, 'prince from 20 June 1856; clipped at the principality\'s start (1861); died 10 September 1889', '1856年6月20日起为亲王；截至亲王国起始（1861年）；1889年9月10日卒'),
    ('R017121', None, None, 1889, 1922, PRINCE, MON, C, '10 September 1889 – 26 June 1922', '1889年9月10日—1922年6月26日'),
    ('R017122', None, None, 1922, 1949, PRINCE, MON, C, '26 June 1922 – 9 May 1949', '1922年6月26日—1949年5月9日'),
    ('R017123', None, None, 1949, 2005, PRINCE, MON, C, '9 May 1949 – 6 April 2005', '1949年5月9日—2005年4月6日'),
    ('R017124', None, None, 2005, '', PRINCE, MON, C, 'from 6 April 2005', '2005年4月6日起'),
], W + ';' + WS_MON, LMOL)
assert USED == LEG_RIDS, sorted(LEG_RIDS - USED)

# ------------------------------------------------------------------ 4b. personal unions (§3.2 v1.15, v1.23)
U_NS = d.add_union('Habsburg Netherlands and the Spanish crowns', '哈布斯堡尼德兰与西班牙诸王冠',
                   [(BUR, 1516, 1598), (CAS, 1516, 1598), (ARA, 1516, 1598), (BUR, 1621, 1706), (CAS, 1621, 1706), (ARA, 1621, 1706)], source=W,
                   note_en='Charles V, lord of the Netherlands from 1506, became king of Castile and Aragon in 1516; Philip II held both from 1556. The Netherlands were a sovereignty of their own under Albert and Isabella (1598–1621) and returned to Philip IV; after Ramillies (1706) most provinces recognised Charles III, Philip V keeping Namur and Luxembourg to 1712.',
                   note_zh='1506年起为尼德兰领主之查理五世于1516年成为卡斯蒂利亚与阿拉贡国王；腓力二世1556年起兼领二者。阿尔布雷希特与伊莎贝拉时期（1598—1621年）尼德兰为独立之君主国，其后归腓力四世；拉米伊之役（1706年）后多数省份承认卡洛斯三世，腓力五世保有那慕尔与卢森堡至1712年。')
d.add_union_member('U0040', BUR, 1555, 1558, source=W, note_en='Philip, king of England with Mary I, received the Netherlands from Charles V (25 October 1555)',
                   note_zh='与玛丽一世共为英格兰国王之腓力自查理五世受尼德兰（1555年10月25日）')
for r in [x for x in d.t['union_members'] if x['union_id'] == 'U0036' and x['start'] == '1815']:   # D3 a: the union counts from 1839
    d._note('set_union_member', f'U0036;{r["polity_id"]}', 'start 1815 -> 1839 (Luxembourg counted from the Treaty of London, D3 a)', W)
    r['start'] = '1839'; d._touch('union_members')

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows; rows cut at the gaps (V10)
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, nen='', nzh='', cert='probable', src=W, primary=None):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    E = lambda x: int(x) if x != '' else 9999
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else E(sps[-1]['end'])
    pieces = [(max(lo, int(x['start'])), min(hi, E(x['end']))) for x in sps if max(lo, int(x['start'])) < min(hi, E(x['end']))]
    longest = max(pieces, key=lambda p: p[1] - p[0])
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    has_primary = any(r['polity_id'] == pid and r['attribute'] == attr and r['is_primary'] == T for r in d.t['polity_attributes'])
    pr = primary if primary is not None else (F if has_primary else T)
    for p in pieces:
        d.add_attribute(pid, attr, val, role, start=p[0], end='' if p[1] == 9999 else p[1], is_primary=pr if p == longest else F, source=src, **kw)
CATH, PROT, OFF, GT, REL, LANG, ETH, CAP = 'rel.catholicism', 'rel.protestantism', 'official', 'government_type', 'religion', 'language', 'ethnic_group', 'capital'
FEUD, ABS, MONC, OLIG, REP = 'gov.mon.feudal', 'gov.mon.absolute', 'gov.mon.constitutional', 'gov.rep.oligarchic', 'gov.rep'
LAT, FRE, DUT, GER, LUXL = 'lang.latin', 'lang.french', 'lang.dutch', 'lang.german', 'lang.luxembourgish'
# Burgundian State
A(BUR, GT, FEUD, '', N_, 1555, 'Rule of the duke through the Great Council, the chambers of accounts and the provincial and general estates; each province kept its charters', '公爵经由大议会、审计院与各省及全体三级会议统治；各省保有其特许状', cert='certain', primary=T)
A(BUR, GT, ABS, '', 1555, N_, 'Rule of the absent king through a governor-general and the three collateral councils; the States General met rarely after 1600 (last in 1632)', '远在之国王经由总督与三个附属议会统治；1600年后三级会议罕有召开（末次于1632年）')
A(BUR, REL, CATH, OFF, N_, N_, 'Catholic; heresy placards from 1520, the Inquisition and the new bishoprics (1559); Protestants expelled from the south after 1585', '天主教；1520年起颁布惩治异端告示，宗教裁判所与新设诸主教区（1559年）；1585年后新教徒被逐出南方', cert='certain')
A(BUR, ETH, 'eth.french', 'ruling', N_, 1482, 'The Valois dukes of Burgundy', '瓦卢瓦系勃艮第诸公', cert='certain', primary=F)
A(BUR, ETH, 'eth.austrian_german', 'ruling', 1482, 1556, 'The house of Habsburg (Maximilian, Philip the Handsome, Charles V)', '哈布斯堡家族（马克西米利安、美男子腓力、查理五世）', cert='probable', primary=F)
A(BUR, ETH, 'eth.spaniard', 'ruling', 1556, N_, 'The Spanish Habsburgs and their Spanish and Italian governors; Archduke Albert (1598–1621) was Austrian', '西班牙哈布斯堡家族及其西班牙与意大利籍总督；阿尔布雷希特大公（1598—1621年）为奥地利人', cert='probable', primary=T)
A(BUR, LANG, FRE, OFF, N_, N_, 'French, the language of the court, the councils and the chambers of accounts', '法语，宫廷、诸议会与审计院之语言', cert='certain', primary=T)
A(BUR, LANG, DUT, OFF, N_, N_, 'Middle Dutch in the acts for Flanders, Brabant, Holland and the other Dutch-speaking provinces', '中古荷兰语用于佛兰德、布拉班特、荷兰等荷兰语诸省之文书', cert='certain')
A(BUR, CAP, 'place.dijon', 'official', N_, 1477, 'Dijon, capital of the duchy, its chamber of accounts and the dukes\' burial place (Champmol)', '第戎，公国首府、其审计院所在与诸公葬地（尚莫尔修道院）', cert='certain', primary=F)
A(BUR, CAP, 'place.brussels', 'seat', 1430, N_, 'Brussels (the Coudenberg palace), the usual residence from Philip the Good and the seat of the governors-general', '布鲁塞尔（库登贝格宫），好人腓力起之常驻地与历任总督之驻地', cert='certain', primary=T)
A(BUR, CAP, 'place.mechelen', 'secondary', 1473, 1531, 'Mechelen, seat of the Parlement and Great Council and of Margaret of Austria\'s court', '梅赫伦，高等法院与大议会驻地及奥地利的玛格丽特之宫廷所在', cert='certain')
# Austrian Netherlands
# Lordship of Monaco
A(LMO, GT, FEUD, '', N_, N_, 'Lordship of the Grimaldi: Monaco held of no one, Menton and Roquebrune of Savoy from 1448', '格里马尔迪家族之领地：摩纳哥不受封于任何人，1448年起芒通与罗克布吕讷受封于萨伏依', cert='probable')
A(LMO, REL, CATH, OFF, N_, N_, 'Catholic', '天主教', cert='certain')
A(LMO, ETH, 'eth.italian', 'ruling', N_, N_, 'The Grimaldi, a Genoese house', '格里马尔迪家族，热那亚世家', cert='certain')
A(LMO, LANG, LAT, OFF, N_, N_, 'Latin in charters; the people spoke Ligurian (Monégasque)', '特许状用拉丁语；居民操利古里亚语（摩纳哥语）', cert='probable')
A(LMO, CAP, 'place.monaco_city', 'seat', N_, N_, 'The fortress on the rock of Monaco', '摩纳哥城岩上之要塞', cert='certain')
# Dutch Republic
A(DR, GT, OLIG, '', N_, N_, 'A confederal republic: the States General of the seven provinces, with the provincial States, the stadtholders and the town regents', '邦联共和国：七省联省议会，连同各省议会、执政与城市摄政者', cert='certain')
A(DR, REL, PROT, OFF, N_, N_, 'The Reformed (Calvinist) public church; Catholics, Mennonites and Jews tolerated without public worship', '归正宗（加尔文宗）公共教会；天主教徒、门诺派与犹太人受宽容而不得公开礼拜', cert='certain')
A(DR, ETH, 'eth.dutch', 'ruling', N_, N_, 'The regent class of Holland and the house of Orange-Nassau', '荷兰省之摄政阶层与奥兰治-拿骚家族', cert='certain')
A(DR, LANG, DUT, OFF, N_, N_, 'Dutch', '荷兰语', cert='certain')
A(DR, CAP, 'place.the_hague', 'seat', N_, N_, 'The Hague (the Binnenhof), seat of the States General and the stadtholders; Amsterdam was the largest city', '海牙（内庭），联省议会与执政之驻地；阿姆斯特丹为最大城市', cert='certain')
# Batavian Republic
A(BAT, GT, REP, '', N_, N_, 'A republic of the revolutionary assemblies: the provisional representatives and the National Assembly (1796)', '革命议会之共和国：临时代表与国民议会（1796年）', cert='certain')
A(BAT, REL, PROT, OFF, N_, 1796, 'The Reformed church until the separation of church and state (5 August 1796)', '归正宗教会，至政教分离（1796年8月5日）', cert='certain')
A(BAT, ETH, 'eth.dutch', 'ruling', N_, N_, 'The Patriots', '爱国者派', cert='certain')
A(BAT, LANG, DUT, OFF, N_, N_, 'Dutch', '荷兰语', cert='certain')
A(BAT, CAP, 'place.the_hague', 'seat', N_, N_, 'The Hague, seat of the National Assembly', '海牙，国民议会驻地', cert='certain')
# Kingdom of the Netherlands
A(NL, GT, MONC, '', N_, N_, 'Constitutional monarchy under the Fundamental Law of 1814/1815, with a strong king; parliamentary from the revision of 1848', '依1814／1815年基本法之君主立宪制，王权强大；1848年修宪后为议会制', cert='certain')
A(NL, REL, PROT, OFF, N_, 1848, 'The Dutch Reformed Church, the king\'s church, with state salaries and privileges until the revision of 1848; freedom of religion throughout', '荷兰归正教会，国王之教会，享国家薪俸与特权至1848年修宪；始终有宗教自由', cert='probable')
A(NL, ETH, 'eth.dutch', 'ruling', N_, N_, 'The house of Orange-Nassau and the Dutch political class', '奥兰治-拿骚家族与荷兰政治阶层', cert='certain')
A(NL, LANG, DUT, OFF, N_, N_, 'Dutch; Frisian an official language in Friesland since 1956 (recognised nationally 2014)', '荷兰语；弗里斯兰语1956年起为弗里斯兰省官方语言（2014年全国承认）', cert='certain', primary=T)
A(NL, LANG, FRE, OFF, 1815, 1830, 'French beside Dutch in the southern provinces until the language decrees of 1819–1823', '南方诸省法语与荷兰语并用，至1819—1823年语言法令', cert='probable')
A(NL, CAP, 'place.amsterdam', 'official', N_, N_, 'Amsterdam, the constitutional capital (1814)', '阿姆斯特丹，宪法所定之首都（1814年）', cert='certain', primary=T)
A(NL, CAP, 'place.the_hague', 'seat', N_, N_, 'The Hague, seat of the king, the government and the States General; Brussels alternated with it 1815–1830', '海牙，国王、政府与议会驻地；1815—1830年与布鲁塞尔轮替', cert='certain')
# Luxembourg
A(LU, GT, MONC, '', N_, N_, 'Constitutional monarchy (constitutions of 1841, 1848, 1856 and 1868; parliamentary from 1919)', '君主立宪制（1841、1848、1856与1868年宪法；1919年起为议会制）', cert='certain')
A(LU, ETH, 'eth.luxembourger', 'ruling', N_, N_, 'The grand-ducal houses of Orange-Nassau (to 1890) and Nassau-Weilburg, with a Luxembourgish political class', '奥兰治-拿骚（至1890年）与拿骚-魏尔堡大公家族，连同卢森堡政治阶层', cert='certain')
A(LU, LANG, FRE, OFF, N_, N_, 'French, the language of legislation and administration', '法语，立法与行政之语言', cert='certain', primary=T)
A(LU, LANG, GER, OFF, N_, N_, 'German, official beside French', '德语，与法语并为官方语言', cert='certain')
A(LU, LANG, LUXL, OFF, 1984, N_, 'Luxembourgish, the national language by the Language Act of 1984', '卢森堡语，依1984年语言法为国语', cert='certain')
A(LU, CAP, 'place.luxembourg', 'official', N_, N_, 'Luxembourg City', '卢森堡市', cert='certain')
# Belgium
A(BE, GT, MONC, '', N_, N_, 'Constitutional, parliamentary monarchy under the constitution of 1831 (provisional government and regency until July 1831); federal from 1993', '依1831年宪法之议会君主立宪制（至1831年7月为临时政府与摄政）；1993年起为联邦制', cert='certain')
A(BE, ETH, 'eth.flemish', 'ruling', N_, N_, 'Flemings; the French-speaking bourgeoisie of both regions governed in the 19th century, Dutch equal in law from 1898', '弗拉芒人；19世纪由两地之法语资产阶级执政，1898年起荷兰语在法律上平等', cert='probable', primary=T)
A(BE, ETH, 'eth.walloon', 'ruling', N_, N_, 'Walloons', '瓦隆人', cert='probable')
A(BE, LANG, FRE, OFF, N_, N_, 'French, the sole language of the state in practice until the Equality Law (1898)', '法语，至平等法（1898年）实际为国家唯一语言', cert='certain', primary=T)
A(BE, LANG, DUT, OFF, 1898, N_, 'Dutch, equal with French by the Equality Law (1898)', '荷兰语，依平等法（1898年）与法语平等', cert='certain')
A(BE, LANG, GER, OFF, 1963, N_, 'German in the German-speaking area fixed by the language laws (1962–1963)', '德语，用于语言法（1962—1963年）所定之德语区', cert='certain')
A(BE, CAP, 'place.brussels', 'official', N_, N_, 'Brussels', '布鲁塞尔', cert='certain')
# Monaco
A(MO, GT, ABS, '', N_, 1911, 'Rule of the prince without a constitution', '亲王无宪法之统治', cert='certain', primary=F)
A(MO, GT, MONC, '', 1911, N_, 'Constitutional monarchy (constitutions of 1911 and 1962), the prince sharing legislative power with the National Council', '君主立宪制（1911年与1962年宪法），亲王与国民议会共享立法权', cert='certain', primary=T)
A(MO, REL, CATH, OFF, N_, N_, 'Catholic, the religion of the state (constitution of 1962, art. 9)', '天主教，国教（1962年宪法第9条）', cert='certain')
A(MO, ETH, 'eth.monegasque', 'ruling', N_, N_, 'The house of Grimaldi and Monégasque citizens', '格里马尔迪家族与摩纳哥公民', cert='certain')
A(MO, LANG, FRE, OFF, N_, N_, 'French; Italian was official under the Sardinian protectorate, before the phase', '法语；撒丁保护时期（阶段之前）意大利语为官方语言', cert='certain')
A(MO, CAP, 'place.monaco_city', 'official', N_, N_, 'Monaco (Monaco-Ville)', '摩纳哥（摩纳哥城）', cert='certain')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase (Cliopatria v0.21, cloned 2026-11-20); colonies count (§7b D2)
for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def M(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, aen + ' ' + pen, azh + pzh)
GA = lambda name, yrs, a, xe='', xz='': (f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + xe, f'面积：Cliopatria“{name}”{yrs}年多边形，{a:g}千平方公里。' + xz)
EA = lambda a, en, zh: (f'Area: about {a:g} thousand km² ({en}); estimate.', f'面积：约{a:g}千平方公里（{zh}）；估计。')
PO = lambda yr, v, en, zh: (f'Population: about {v:g} million in {yr} ({en}); rough estimate.', f'人口：{yr}年约{v:g}百万（{zh}）；粗略估计。')
E_, CL = 'estimate', CLIO
MEAS = {
    BUR: [M(69.8, 1395, 'gis', CL, 'probable', *GA('Duchy of Burgundy', '1395–1401', 69.8, ' The layer draws the Burgundian lands under the duchy\'s name: the duchy, the Free County, Flanders, Artois, Rethel and Nevers.', '该图层以公国之名绘勃艮第诸领：公国、自由伯国、佛兰德、阿图瓦、雷特尔与讷韦尔。'),
            2.2, 1400, E_, W, 'disputed', *PO(1400, 2.2, 'Flanders and Artois about 1.2 million, the two Burgundies and the rest about 1.0 million', '佛兰德与阿图瓦约120万，两勃艮第及其余约100万')),
          M(97.3, 1455, 'gis', CL, 'probable', *GA('Duchy of Burgundy', '1453–1474', 97.3, ' With Brabant, Hainaut, Holland, Zeeland, Namur and Luxembourg.', '连同布拉班特、埃诺、荷兰、泽兰、那慕尔与卢森堡。'),
            3.3, 1460, E_, W, 'disputed', *PO(1460, 3.3, 'the Low Countries about 2.6 million and the Burgundies about 0.7 million', '低地约260万，两勃艮第约70万')),
          M(119.6, 1476, 'gis', CL, 'probable', *GA('Duchy of Burgundy', '1475–1481', 119.6, ' With Guelders and the occupied duchy of Lorraine.', '连同海尔德兰与所占之洛林公国。'),
            3.6, 1476, E_, W, 'disputed', *PO(1476, 3.6, 'with Guelders and Lorraine', '连同海尔德兰与洛林')),
          M(80, 1500, E_, W, 'disputed', *EA(80, 'the Netherlands, Artois and the Free County after the loss of the duchy and Picardy; Cliopatria draws them inside the Habsburg composite', '失去公国与皮卡第后之尼德兰、阿图瓦与自由伯国；Cliopatria将其绘入哈布斯堡合成实体'),
            2.5, 1500, E_, W, 'disputed', *PO(1500, 2.5, 'the Netherlands about 2.2 million and the Free County about 0.3 million', '尼德兰约220万，自由伯国约30万')),
          M(105, 1550, E_, W, 'disputed', *EA(105, 'the Seventeen Provinces with Friesland, Utrecht, Groningen and Guelders, and the Free County', '十七省连同弗里斯兰、乌得勒支、格罗宁根与海尔德兰，及自由伯国'),
            3.3, 1550, E_, W, 'disputed', *PO(1550, 3.3, 'the Seventeen Provinces about 3.0 million and the Free County about 0.3 million', '十七省约300万，自由伯国约30万')),
          M(105, 1560, E_, W, 'disputed', *EA(105, 'the Seventeen Provinces and the Free County before the revolt', '起义前之十七省与自由伯国'),
            3.4, 1560, E_, W, 'disputed', *PO(1560, 3.4, 'before the revolt and the emigration', '起义与移民之前')),
          M(70, 1600, E_, W, 'disputed', *EA(70, 'the southern provinces with Artois and the Free County after the secession of the north', '北方分离后之南方诸省连同阿图瓦与自由伯国'),
            2, 1600, E_, W, 'disputed', *PO(1600, 2, 'the southern provinces about 1.6 million after the war and the emigration to the north, and the Free County', '战争与北迁之后之南方诸省约160万，及自由伯国')),
          M(70, 1630, E_, W, 'disputed', *EA(70, 'as in 1600', '同1600年'), 2.12, 1630, E_, W, 'disputed', *PO(1630, 2.12, 'the southern provinces and the Free County', '南方诸省与自由伯国')),
          M(62, 1650, E_, W, 'disputed', *EA(62, 'before Artois was lost (1659) and the Free County (1678)', '失阿图瓦（1659年）与自由伯国（1678年）之前'),
            2.2, 1650, E_, W, 'disputed', *PO(1650, 2.2, 'the southern provinces, Artois and the Free County', '南方诸省、阿图瓦与自由伯国'))],
    LMO: [M(0.025, 1420, E_, W, 'disputed', *EA(0.025, 'Monaco, Menton and Roquebrune, about 25 km²; no Cliopatria layer before 1642', '摩纳哥、芒通与罗克布吕讷，约25平方公里；Cliopatria 1642年前无图层'),
            0.003, 1420, E_, W, 'disputed', *PO(1420, 0.003, 'the rock and the two villages', '城岩与二村')),
          M(0.025, 1460, E_, W, 'disputed', *EA(0.025, 'Monaco, Menton and Roquebrune', '摩纳哥、芒通与罗克布吕讷'), 0.004, 1460, E_, W, 'disputed', *PO(1460, 0.004, 'the lordship', '领地')),
          M(0.025, 1510, E_, W, 'disputed', *EA(0.025, 'Monaco, Menton and Roquebrune', '摩纳哥、芒通与罗克布吕讷'), 0.005, 1510, E_, W, 'disputed', *PO(1510, 0.005, 'the lordship', '领地'))],
    DR: [M(32, 1585, 'gis', CL, 'probable', *GA('(Dutch Republic)', '1582–1587', 32.0), 1.3, 1585, E_, W, 'disputed', *PO(1585, 1.3, 'the rebel provinces', '起义诸省')),
         M(109.2, 1646, 'gis', CL, 'probable', *GA('(Dutch Republic)', '1645–1647', 109.2, ' The provinces with the Generality lands, Dutch Brazil and the Company\'s posts.', '诸省连同公地、荷属巴西与公司诸据点。'),
           2.3, 1646, E_, W, 'disputed', *PO(1646, 2.3, 'the provinces about 1.9 million, Dutch Brazil and the Company\'s territories about 0.4 million', '诸省约190万，荷属巴西与公司领地约40万')),
         M(337.9, 1697, 'gis', CL, 'probable', *GA('(Dutch Republic)', '1696–1699', 337.9, ' With the Cape, Ceylon\'s coast, the Company\'s lands in Java and the Moluccas, Suriname and the Gold Coast forts.', '连同开普、锡兰沿海、公司在爪哇与马鲁古之领地、苏里南与黄金海岸诸堡。'),
           2.8, 1700, E_, W, 'disputed', *PO(1700, 2.8, 'the provinces about 1.9 million and the colonies and Company lands about 0.9 million', '诸省约190万，殖民地与公司领地约90万')),
         M(427.8, 1745, 'gis', CL, 'probable', *GA('(Dutch Republic)', '1744–1756', 427.8, ' With the north coast of Java ceded by Mataram (1743).', '连同马打蓝所让之爪哇北岸（1743年）。'),
           4.2, 1745, E_, W, 'disputed', *PO(1745, 4.2, 'the provinces about 1.95 million and the colonies and Company lands, above all Java\'s north coast, about 2.2 million', '诸省约195万，殖民地与公司领地（以爪哇北岸为主）约220万')),
         M(525.8, 1770, 'gis', CL, 'probable', *GA('(Dutch Republic)', '1769–1774', 525.8, ' With the Company\'s lands after the division of Mataram (1755) and the Cape interior.', '连同马打蓝分立（1755年）后之公司领地与开普内地。'),
           5.2, 1770, E_, W, 'disputed', *PO(1770, 5.2, 'the provinces about 2.0 million (2.08 million at the census of 1795) and the colonies and Company lands about 3.2 million', '诸省约200万（1795年普查208万），殖民地与公司领地约320万'))],
    BAT: [M(259.7, 1797, 'gis', CL, 'probable', *GA('(Batavian Republic)', '1796–1799', 259.7, ' With the Company\'s lands in Java and the posts not yet taken by Britain.', '连同公司在爪哇之领地与尚未为英国所取之据点。'),
            4.3, 1797, E_, W, 'disputed', *PO(1797, 4.3, 'the provinces about 2.1 million and Java\'s Company lands about 2.2 million', '诸省约210万，爪哇公司领地约220万'))],
    NL: [M(35.8, 1814, 'gis', CL, 'probable', *GA('Sovereign Principality of the United Netherlands', '1814', 35.8, ' The colonies were returned only from 1816.', '殖民地至1816年起方归还。'),
           2.2, 1814, E_, W, 'disputed', *PO(1814, 2.2, 'the northern provinces', '北方诸省')),
         M(515, 1829, 'gis', CL, 'probable', *GA('(Netherlands)', '1828–1829', 515.0, ' With the Southern Netherlands, Luxembourg and the Indies.', '连同南尼德兰、卢森堡与东印度。'),
           13.5, 1829, E_, W, 'disputed', *PO(1829, 13.5, 'the kingdom about 6.2 million with the south, and Java and the other possessions about 7.3 million', '连同南方之王国约620万，爪哇及其他属地约730万')),
         M(528.2, 1847, 'gis', CL, 'probable', *GA('(Netherlands)', '1846–1848', 528.2), 13.5, 1847, E_, W, 'disputed',
           *PO(1847, 13.5, 'the Netherlands about 3.0 million and the Indies about 10.5 million', '荷兰约300万，东印度约1050万')),
         M(2061.5, 1917, 'gis', CL, 'probable', *GA('(Netherlands)', '1917–1921', 2061.5, ' With the whole archipelago after the Aceh and Bali wars.', '连同亚齐与巴厘战争后之整个群岛。'),
           54, 1917, E_, W, 'disputed', *PO(1917, 54, 'the Netherlands 6.7 million and the Indies about 47 million', '荷兰670万，东印度约4700万')),
         M(2061.4, 1930, 'gis', CL, 'probable', *GA('(Netherlands)', '1930–1935', 2061.4), 68.6, 1930, 'census', W, 'probable',
           'Population: about 68.6 million in 1930 (the Netherlands 7.9 million; the Indies 60.7 million at the census of 1930).', '人口：1930年约6860万（荷兰790万；东印度1930年普查6070万）。'),
         M(2060.6, 1940, 'gis', CL, 'probable', *GA('(Netherlands)', '1936–1940', 2060.6, ' The Indies until the Japanese conquest (March 1942).', '东印度至日本征服（1942年3月）。'),
           79, 1940, E_, W, 'disputed', *PO(1940, 79, 'the Netherlands 8.9 million and the Indies about 70 million', '荷兰890万，东印度约7000万')),
         M(1611.5, 1948, 'gis', CL, 'probable', *GA('(Netherlands)', '1947–1948', 1611.5, ' The parts of Indonesia under Dutch control after the two police actions.', '两次警察行动后荷兰所控之印度尼西亚部分。'),
           40, 1948, E_, W, 'disputed', *PO(1948, 40, 'the Netherlands 9.8 million and the Indonesian territories under Dutch control, perhaps 30 million', '荷兰980万，荷兰所控之印度尼西亚领土或约3000万')),
         M(42.5, 2025, 'published', W, 'probable', 'Area: about 42.5 thousand km² (the Netherlands 41.9 with the Caribbean islands of the Kingdom).', '面积：约42.5千平方公里（荷兰41.9，连同王国之加勒比诸岛）。',
           18.4, 2025, 'published', W, 'probable', 'Population: about 18.4 million in 2025 (the Netherlands 18.0 million and the Caribbean islands about 0.35 million).', '人口：2025年约1840万（荷兰1800万，加勒比诸岛约35万）。')],
    LU: [M(2.6, 1840, 'published', W, 'probable', 'Area: 2,586 km² (the borders of 1839) (D15).', '面积：2,586平方公里（1839年疆界）（D15）。',
           0.17, 1840, E_, W, 'disputed', *PO(1840, 0.17, 'after the partition', '分割之后')),
         M(2.6, 1880, 'published', W, 'probable', 'Area: 2,586 km² (D15).', '面积：2,586平方公里（D15）。', 0.21, 1880, 'census', W, 'probable',
           'Population: about 0.21 million at the census of 1880.', '人口：1880年普查约21万。'),
         M(2.6, 1910, 'published', W, 'probable', 'Area: 2,586 km² (D15).', '面积：2,586平方公里（D15）。', 0.26, 1910, 'census', W, 'probable',
           'Population: about 0.26 million at the census of 1910.', '人口：1910年普查约26万。'),
         M(2.6, 1935, 'published', W, 'probable', 'Area: 2,586 km² (D15).', '面积：2,586平方公里（D15）。', 0.3, 1935, 'census', W, 'probable',
           'Population: about 0.30 million at the census of 1935.', '人口：1935年普查约30万。'),
         M(2.6, 1970, 'published', W, 'probable', 'Area: 2,586 km² (D15).', '面积：2,586平方公里（D15）。', 0.34, 1970, 'census', W, 'probable',
           'Population: about 0.34 million at the census of 1970.', '人口：1970年普查约34万。'),
         M(2.6, 2025, 'published', W, 'probable', 'Area: 2,586 km² (D15).', '面积：2,586平方公里（D15）。', 0.68, 2025, 'published', W, 'probable',
           'Population: about 0.68 million in 2025.', '人口：2025年约68万。')],
    BE: [M(34.1, 1835, 'gis', CL, 'probable', *GA('Kingdom of Belgium', '1834–1839', 34.1, ' With the parts of Limburg and Luxembourg returned in 1839.', '连同1839年交还之林堡与卢森堡部分。'),
           4.1, 1835, E_, W, 'disputed', *PO(1835, 4.1, 'before the losses of 1839', '1839年割地之前')),
         M(30.5, 1900, 'published', W, 'probable', 'Area: about 30.5 thousand km² (the Congo Free State was the king\'s own state until 1908).', '面积：约30.5千平方公里（刚果自由邦至1908年为国王私人领地）。',
           6.7, 1900, 'census', W, 'probable', 'Population: about 6.7 million at the census of 1900.', '人口：1900年普查约670万。'),
         M(2375.5, 1910, 'derived', CL, 'probable', 'Area: Cliopatria "Kingdom of Belgium" 1900–1918 (30.9) and "Belgian Congo" 1900–1910 (2,307.9) with the Katanga border of 1910, about 2,375 thousand km².',
           '面积：Cliopatria“Kingdom of Belgium”1900—1918年（30.9）与“Belgian Congo”1900—1910年（2,307.9），连同1910年加丹加边界，约2,375千平方公里。',
           17.4, 1910, E_, W, 'disputed', *PO(1910, 17.4, 'Belgium 7.4 million and the Congo perhaps 10 million', '比利时740万，刚果或约1000万')),
         M(2425.8, 1930, 'derived', CL, 'probable', 'Area: Cliopatria "Kingdom of Belgium" 1930–1935 (31.7) and "Belgian Congo" (2,358.5) with Ruanda-Urundi (about 54), about 2,426 thousand km².',
           '面积：Cliopatria“Kingdom of Belgium”1930—1935年（31.7）与“Belgian Congo”（2,358.5），连同卢旺达-乌隆迪（约54），约2,426千平方公里。',
           22.4, 1938, E_, W, 'disputed', *PO(1938, 22.4, 'Belgium 8.4 million, the Congo about 10.5 million and Ruanda-Urundi about 3.5 million', '比利时840万，刚果约1050万，卢旺达-乌隆迪约350万')),
         M(2443.7, 1941, 'derived', CL, 'probable', 'Area: Belgium (30.7) with the Congo (2,358.5) and Ruanda-Urundi (54.5), about 2,444 thousand km², the colony governed from London.',
           '面积：比利时（30.7）连同刚果（2,358.5）与卢旺达-乌隆迪（54.5），约2,444千平方公里，殖民地由伦敦治理。',
           23, 1941, E_, W, 'disputed', *PO(1941, 23, 'Belgium 8.3 million, the Congo about 11 million and Ruanda-Urundi about 3.7 million', '比利时830万，刚果约1100万，卢旺达-乌隆迪约370万')),
         M(2443.8, 1955, 'derived', CL, 'probable', 'Area: Belgium (30.7) with the Congo (2,358.6) and the trust territory of Ruanda-Urundi (54.5), about 2,444 thousand km².',
           '面积：比利时（30.7）连同刚果（2,358.6）与卢旺达-乌隆迪托管地（54.5），约2,444千平方公里。',
           27.5, 1959, E_, W, 'disputed', *PO(1959, 27.5, 'Belgium 9.1 million, the Congo about 13.6 million and Ruanda-Urundi about 4.8 million', '比利时910万，刚果约1360万，卢旺达-乌隆迪约480万')),
         M(30.7, 1993, 'published', W, 'probable', 'Area: 30,689 km² (D15).', '面积：30,689平方公里（D15）。', 10.07, 1993, 'published', W, 'probable',
           'Population: about 10.07 million on 1 January 1993 (Ruanda-Urundi left in 1962, before the measure year).', '人口：1993年1月1日约1007万（卢旺达-乌隆迪1962年独立，早于测量年）。'),
         M(30.69, 2025, 'published', W, 'probable', 'Area: 30,689 km² (D15).', '面积：30,689平方公里（D15）。', 11.9, 2025, 'published', W, 'probable',
           'Population: about 11.9 million in 2025.', '人口：2025年约1190万。')],
    MO: [M(0.002, 1880, 'published', W, 'probable', 'Area: about 2 km² after the cession of Menton and Roquebrune (1861).', '面积：割让芒通与罗克布吕讷（1861年）后约2平方公里。',
           0.013, 1900, 'census', W, 'disputed', 'Population: about 13,000 in 1900.', '人口：1900年约1.3万。'),
         M(0.002, 1930, 'published', W, 'probable', 'Area: about 2 km² (D15).', '面积：约2平方公里（D15）。', 0.023, 1930, 'census', W, 'disputed',
           'Population: about 23,000 in 1930.', '人口：1930年约2.3万。'),
         M(0.0021, 2000, 'published', W, 'probable', 'Area: about 2.1 km² with Fontvieille and the other reclamations (D15).', '面积：连同丰特维耶等填海约2.1平方公里（D15）。',
           0.032, 2000, 'census', W, 'probable', 'Population: about 32,000 at the census of 2000.', '人口：2000年普查约3.2万。'),
         M(0.0021, 2025, 'published', W, 'probable', 'Area: about 2.1 km² (D15).', '面积：约2.1平方公里（D15）。', 0.038, 2025, 'published', W, 'probable',
           'Population: about 38,000 in 2025.', '人口：2025年约3.8万。')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
for pid in NEWP + LEG:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= (e if e < 9000 else 2026), (sid, s, e, v[6])
        assert s <= int(v[1]) <= (e if e < 9000 else 2026), (sid, s, e, v[1])
        put_measure(sid, v)


# ------------------------------------------------------------------ 7. relations
d.add_relation(FLA, BUR, 'merged_into', start=1384, certainty='certain', source=W + ';' + B_PHB,
               note_en='Flanders inherited by Philip the Bold and Margaret (1384)', note_zh='佛兰德由大胆腓力与玛格丽特继承（1384年）')
d.add_relation(BUR, HRE, 'member_of', start=1512, end=1714, certainty='certain', source=W,
               note_en='The Burgundian Circle (1512); the Transaction of Augsburg (1548) left it almost independent', note_zh='勃艮第行政区（1512年）；奥格斯堡协定（1548年）使其近乎独立')
d.add_relation(DR, BUR, 'split_from', start=1581, certainty='certain', source=W, note_en='Act of Abjuration', note_zh='誓绝法案')
d.add_relation(BUR, AUS, 'merged_into', start=1714, certainty='certain', source=W + ';' + B_ANTW, note_en='Treaty of Rastatt: the provinces passed to the Austrian Habsburgs and were governed as part of the Archduchy of Austria (D2 b)', note_zh='拉施塔特条约：诸省归于奥地利哈布斯堡家族，作为奥地利大公国之一部治理（D2 b）')
d.add_relation(LU, NL, 'split_from', start=1839, certainty='probable', source=W + ';' + B_LUX,
               note_en='Administered apart from the Netherlands from the Treaty of London (1839), in personal union to 1890 (D3 a)', note_zh='自伦敦条约（1839年）起与荷兰分开治理，共主至1890年（D3 a）')
d.add_relation(MO, LMO, 'restoration_of', start='', certainty='probable', source=W + ';' + WS_MON,
               note_en='The Grimaldi principality, sovereign again from 1861 after 337 years of protection and annexation (§3.3)', note_zh='格里马尔迪亲王国，经保护与吞并337年后于1861年重获主权（§3.3）')

# ------------------------------------------------------------------ 8. events (§4a): starts, ends, gaps and phase boundaries; existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def mark(eid, pid, marks, role='party'):
    rows = [x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid]
    if rows:
        for x in rows:
            if x['marks'] != marks:
                d._note('set_event_link', f'{eid};{pid}', f'marks {x["marks"] or "∅"} -> {marks}', W); x['marks'] = marks; d._touch('event_polities')
    else:
        d.link_event(eid, pid, role, marks, source=W)
PH_ = 'phase'
mark('E04533', BUR, 'start')                                     # Death of Louis of Male (1384)
mark('E04507', BUR, '')                                          # Treaty of Troyes (1420)
mark('E04257', BUR, '')                                          # Burgundian Wars (1474–1477)
mark('E04049', BUR, PH_)                                         # Peace of Westphalia (Münster, 1648)
mark('E04049', DR, PH_)
mark('E04047', BUR, '')                                          # Thirty Years' War (1618–1648)
mark('E04047', DR, '')
mark('E04202', BUR, '', 'affected')                              # Nine Years' War (1688–1697)
mark('E04202', DR, '')
mark('E04249', BUR, '', 'affected')                              # War of the Spanish Succession (1701–1714)
mark('E04249', DR, '')
mark('E04127', DR, '')
mark('E04225', NL, '')                                           # Congress of Vienna (1814–1815)
mark('E04440', NL, '')                                           # Battle of Waterloo (1815)
mark('E04317', NL, PH_)                                          # German Instrument of Surrender (1945)
mark('E04070', NL, '')                                           # Founding of NATO (1949)
mark('E04070', BE, '')
mark('E04070', LU, '')
EVS = [
    ('Assassination of John the Fearless', '无畏约翰遇刺', 'evt.assassination', 1419, 1419, [(BUR, 'affected', '')],
     'Duke John was killed by the Dauphin\'s men during a parley on the bridge at Montereau (10 September 1419); his son Philip allied with England.', '约翰公爵于蒙特罗桥上会谈时为王太子之人所杀（1419年9月10日）；其子腓力与英格兰结盟。', {'start_month': '9', 'start_day': '10'}),
    ('Peace of Arras (1435)', '阿拉斯和约（1435年）', 'evt.treaty', 1435, 1435, [(BUR, 'party', ''), (FRA, 'party', '')],
     'Philip the Good recognised Charles VII as king, who ceded the Somme towns and exempted the duke from homage for life.', '好人腓力承认查理七世为王，后者割让索姆河诸城并终身免除公爵之效忠。'),
    ('Battle of Nancy', '南锡之役', 'evt.battle', 1477, 1477, [(BUR, 'party', '')],
     'Charles the Bold was killed by the army of René II of Lorraine and his Swiss allies before Nancy (5 January 1477); Louis XI seized the duchy of Burgundy.', '大胆查理于南锡城下为洛林的勒内二世及其瑞士盟军所杀（1477年1月5日）；路易十一夺取勃艮第公国。', {'start_month': '1', 'start_day': '5'}),
    ('Great Privilege', '大特权', 'evt.constitution', 1477, 1477, [(BUR, 'party', '')],
     'Mary of Burgundy granted the States General the Great Privilege (February 1477), abolishing the Parlement of Mechelen and restoring provincial rights.', '勃艮第的玛丽向三级会议颁大特权（1477年2月），废除梅赫伦高等法院并恢复各省权利。'),
    ('Pragmatic Sanction of 1549', '1549年国事诏书', 'evt.constitution', 1549, 1549, [(BUR, 'party', ''), (HRE, 'party', '')],
     'Charles V made the Seventeen Provinces one indivisible inheritance, to pass under the same succession.', '查理五世使十七省成为不可分割之遗产，依同一继承法传承。'),
    ('Abdication of Charles V', '查理五世退位', 'evt.succession', 1555, 1555, [(BUR, 'party', '')],
     'In the great hall of the Coudenberg palace in Brussels (25 October 1555) Charles V handed the Netherlands to his son Philip.', '查理五世于布鲁塞尔库登贝格宫大厅（1555年10月25日）将尼德兰交予其子腓力。', {'start_month': '10', 'start_day': '25'}),
    ('Act of Abjuration', '誓绝法案', 'evt.independence', 1581, 1581, [(DR, 'party', 'start'), (BUR, 'affected', '')],
     'The States General of the rebel provinces declared Philip II deposed as their lord (26 July 1581).', '起义诸省之联省议会宣布废黜腓力二世之领主地位（1581年7月26日）。', {'start_month': '7', 'start_day': '26'}),
    ('Fall of Antwerp', '安特卫普陷落', 'evt.siege', 1584, 1585, [(BUR, 'party', ''), (DR, 'party', '')],
     'Alexander Farnese blockaded the Scheldt with a bridge of boats and took Antwerp (17 August 1585); the Dutch closed the river.', '亚历山德罗·法尔内塞以船桥封锁斯海尔德河，攻取安特卫普（1585年8月17日）；荷兰人封闭该河。'),
    ('Cession of the Netherlands to the Archdukes', '尼德兰让予大公夫妇', 'evt.succession', 1598, 1598, [(BUR, 'party', '')],
     'By the Act of Cession (6 May 1598) Philip II gave the Netherlands to his daughter Isabella and her husband-to-be Albert as sovereigns.', '腓力二世依让与法案（1598年5月6日）将尼德兰授予其女伊莎贝拉及其未婚夫阿尔布雷希特为君主。', {'start_month': '5', 'start_day': '6'}),
    ('Twelve Years\' Truce', '十二年休战', 'evt.treaty', 1609, 1609, [(BUR, 'party', ''), (DR, 'party', '')],
     'The Archdukes and Spain agreed with the States General a truce of twelve years at Antwerp (9 April 1609), treating with them "as with free provinces".', '大公夫妇与西班牙于安特卫普与联省议会议定十二年休战（1609年4月9日），以“自由诸省”待之。', {'start_month': '4', 'start_day': '9'}),
    ('Treaty of the Pyrenees', '比利牛斯条约', 'evt.treaty', 1659, 1659, [(BUR, 'affected', ''), (FRA, 'party', ''), (CAS, 'party', '')],
     'Spain ceded Artois and towns in Flanders, Hainaut and Luxembourg to France (7 November 1659).', '西班牙将阿图瓦及佛兰德、埃诺与卢森堡诸城割予法国（1659年11月7日）。', {'start_month': '11', 'start_day': '7'}),
    ('Franco-Dutch War', '法荷战争', 'evt.war', 1672, 1678, [(DR, 'party', ''), (FRA, 'party', ''), (BUR, 'party', '')],
     'Louis XIV invaded the Republic in the disaster year (1672); William III became stadtholder and allied with Spain and the emperor, until the treaties of Nijmegen (1678).', '路易十四于灾难之年（1672年）入侵共和国；威廉三世任执政并与西班牙及皇帝结盟，至奈梅亨条约（1678年）。'),
    ('Battle of Ramillies', '拉米伊之役', 'evt.battle', 1706, 1706, [(BUR, 'affected', ''), (DR, 'party', ''), (FRA, 'party', '')],
     'Marlborough\'s Anglo-Dutch army routed Villeroi (23 May 1706); Brussels and most of the provinces recognised Charles III.', '马尔伯勒之英荷联军击溃维勒鲁瓦（1706年5月23日）；布鲁塞尔与多数省份承认卡洛斯三世。', {'start_month': '5', 'start_day': '23'}),
    ('Peace of Utrecht', '乌得勒支和约', 'evt.treaty', 1713, 1713, [(DR, 'party', PH_), (FRA, 'party', '')],
     'The treaties signed at Utrecht (April 1713) ended the war for Britain, the Republic and France and assigned the Spanish Netherlands to the emperor.', '于乌得勒支签订之诸条约（1713年4月）结束英国、共和国与法国之战争，并将西属尼德兰划归皇帝。'),
    ('Treaty of Rastatt', '拉施塔特条约', 'evt.treaty', 1714, 1714, [(BUR, 'affected', 'end'), (AUS, 'party', ''), (FRA, 'party', ''), (HRE, 'party', '')],
     'Charles VI and Louis XIV made peace (7 March 1714); the emperor received the Spanish Netherlands, Milan, Naples and Sardinia.', '查理六世与路易十四议和（1714年3月7日）；皇帝获西属尼德兰、米兰、那不勒斯与撒丁岛。', {'source': W + ';' + B_ANTW, 'start_month': '3', 'start_day': '7'}),
    ('Barrier Treaty (1715)', '屏障条约（1715年）', 'evt.treaty', 1715, 1715, [(AUS, 'party', ''), (DR, 'party', '')],
     'At Antwerp (15 November 1715) the emperor allowed Dutch garrisons in Namur, Tournai, Menen, Veurne, Warneton, Ypres and Knokke, paid by the Austrian Netherlands.', '于安特卫普（1715年11月15日）皇帝允荷兰于那慕尔、图尔奈、梅嫩、弗尔讷、瓦讷通、伊珀尔与克诺克驻军，费用由奥属尼德兰承担。', {'source': W + ';' + B_BAR, 'start_month': '11', 'start_day': '15'}),
    ('French conquest of the Austrian Netherlands', '法国征服奥属尼德兰', 'evt.invasion', 1745, 1748, [(AUS, 'affected', ''), (FRA, 'party', '')],
     'Maurice de Saxe won at Fontenoy (1745) and took Brussels (1746); the provinces, except Luxembourg, were returned at Aix-la-Chapelle (1748).', '萨克斯元帅胜于丰特努瓦（1745年）并取布鲁塞尔（1746年）；除卢森堡外诸省依亚琛和约（1748年）归还。'),
    ('Brabant Revolution', '布拉班特革命', 'evt.revolution', 1789, 1790, [(AUS, 'affected', '')],
     'The émigré army won at Turnhout (27 October 1789) and the United Belgian States were proclaimed (January 1790); Austrian rule was restored in December 1790 (X0974).', '流亡军胜于蒂伦豪特（1789年10月27日），比利时合众国宣告成立（1790年1月）；奥地利统治于1790年12月恢复（X0974）。'),
    ('Battle of Fleurus (1794)', '弗勒吕斯之役（1794年）', 'evt.battle', 1794, 1794, [(AUS, 'affected', ''), (FR1, 'party', '')],
     'Jourdan\'s army defeated the Austrians under Coburg (26 June 1794); the Austrians evacuated the Netherlands.', '茹尔当之军击败科堡率领之奥军（1794年6月26日）；奥军撤离尼德兰。', {'start_month': '6', 'start_day': '26'}),
    ('Grimaldi recovery of Monaco (1419)', '格里马尔迪家族收复摩纳哥（1419年）', 'evt.independence', 1419, 1419, [(LMO, 'party', 'start'), (GEN, 'party', '')],
     'Jean, Ambroise and Antoine Grimaldi took back the rock of Monaco from Genoa (5 June 1419), for the last time.', '让、昂布鲁瓦兹与安托万·格里马尔迪自热那亚收复摩纳哥城岩（1419年6月5日），此后未再失去。', {'source': W + ';' + HER_MON, 'start_month': '6', 'start_day': '5'}),
    ('Milanese rule over Monaco', '米兰统治摩纳哥', 'evt.annexation', 1428, 1436, [(LMO, 'affected', 'end'), ('P00685', 'party', '')],
     'Jean I ceded Monaco to Filippo Maria Visconti, lord of Genoa and duke of Milan (October 1428); Jean recovered it in March 1436.', '让一世将摩纳哥让予热那亚领主兼米兰公爵菲利波·马里亚·维斯孔蒂（1428年10月）；让于1436年3月收复。', {'source': W + ';' + WS_MON, 'certainty': 'probable'}),
    ('Recognition of the lordship of Monaco (1489)', '摩纳哥领地之承认（1489年）', 'evt.treaty', 1489, 1489, [(LMO, 'party', PH_), (FRA, 'party', '')],
     'Charles VIII of France and the duke of Savoy recognised Lambert Grimaldi\'s lordship, freeing it from Genoese claims.', '法王查理八世与萨伏依公爵承认朗贝尔·格里马尔迪之领地，使其免于热那亚之主张。', {'source': W + ';' + GOUV_MC}),
    ('Genoese siege of Monaco (1506–1507)', '热那亚围攻摩纳哥（1506—1507年）', 'evt.siege', 1506, 1507, [(LMO, 'party', '')],
     'Lucien Grimaldi held the rock against a Genoese army from December 1506 to March 1507, with French help.', '吕西安·格里马尔迪在法国援助下于1506年12月至1507年3月坚守城岩，抵御热那亚军。', {'source': GOUV_MC + ';' + WS_MON}),
    ('Treaties of Burgos and Tordesillas (1524)', '布尔戈斯与托尔德西利亚斯条约（1524年）', 'evt.treaty', 1524, 1524, [(LMO, 'affected', 'end'), (CAS, 'party', '')],
     'Augustin Grimaldi placed Monaco under the protection of Charles V, with a Spanish garrison (7 June 1524).', '奥古斯坦·格里马尔迪将摩纳哥置于查理五世保护之下，并由西班牙驻军（1524年6月7日）。', {'source': W + ';' + WS_MON, 'start_month': '6', 'start_day': '7'}),
    ('States General assume the sovereignty (1588)', '联省议会自掌主权（1588年）', 'evt.constitution', 1588, 1588, [(DR, 'party', PH_)],
     'After Leicester\'s departure the States General took the sovereignty themselves (instruction of 12 April 1588), founding the Republic of the Seven United Netherlands.', '莱斯特离去后，联省议会自掌主权（1588年4月12日训令），建立七省联合共和国。', {'start_month': '4', 'start_day': '12'}),
    ('Orangist revolution (1747)', '奥兰治派革命（1747年）', 'evt.revolution', 1747, 1747, [(DR, 'party', '')],
     'With French troops in Zeelandic Flanders, popular risings made William IV stadtholder of all provinces, hereditary in his house.', '法军入侵泽兰佛兰德之际，民众起事拥立威廉四世为各省执政，并在其家族中世袭。'),
    ('Prussian invasion of Holland', '普鲁士入侵荷兰', 'evt.invasion', 1787, 1787, [(DR, 'affected', '')],
     'A Prussian army restored William V\'s authority against the Patriots (September–October 1787).', '普鲁士军队恢复威廉五世对爱国者派之权威（1787年9—10月）。'),
    ('Batavian Revolution', '巴达维亚革命', 'evt.revolution', 1795, 1795, [(DR, 'affected', 'end'), (BAT, 'party', 'start'), (FR1, 'party', '')],
     'The French army crossed the frozen rivers, William V fled (18 January 1795) and the Patriots proclaimed the Batavian Republic (19 January).', '法军越过冰封河流，威廉五世出逃（1795年1月18日），爱国者派宣告巴达维亚共和国成立（1月19日）。', {'start_month': '1', 'start_day': '19'}),
    ('Batavian coup of January 1798', '1798年1月巴达维亚政变', 'evt.coup', 1798, 1798, [(BAT, 'affected', 'end'), (FR1, 'party', '')],
     'Radical Unitarists, backed by the French envoy Delacroix and General Joubert\'s troops, purged the National Assembly (22 January 1798).', '激进单一派在法国使节德拉克鲁瓦与茹贝尔将军部队支持下清洗国民议会（1798年1月22日）。', {'start_month': '1', 'start_day': '22'}),
    ('Return of William of Orange (1813)', '奥兰治的威廉归国（1813年）', 'evt.restoration', 1813, 1813, [(NL, 'party', 'start')],
     'William Frederick landed at Scheveningen (30 November 1813) and accepted the sovereignty from the provisional government (2 December).', '威廉·弗雷德里克于斯赫弗宁根登陆（1813年11月30日），自临时政府接受主权（12月2日）。', {'start_month': '11', 'start_day': '30'}),
    ('Belgian Revolution', '比利时革命', 'evt.revolution', 1830, 1831, [(BE, 'party', 'start'), (NL, 'affected', PH_)],
     'Riots in Brussels (25 August 1830) and the September days drove out the Dutch army; the provisional government declared independence (4 October 1830).', '布鲁塞尔骚乱（1830年8月25日）与九月战斗逐走荷军；临时政府宣布独立（1830年10月4日）。'),
    ('Treaty of London (1839)', '伦敦条约（1839年）', 'evt.treaty', 1839, 1839, [(BE, 'party', ''), (NL, 'party', ''), (LU, 'affected', 'start')],
     'The Netherlands recognised Belgium (19 April 1839), which received western Luxembourg and Limburg; the powers guaranteed its neutrality.', '荷兰承认比利时（1839年4月19日），比利时获卢森堡西部与林堡；列强保证其中立。', {'source': W + ';' + B_LUX, 'start_month': '4', 'start_day': '19'}),
    ('Dutch constitutional revision of 1848', '1848年荷兰修宪', 'evt.constitution', 1848, 1848, [(NL, 'party', PH_)],
     'Drafted by Thorbecke and accepted by William II, it introduced ministerial responsibility and direct elections (November 1848).', '由托尔贝克起草、经威廉二世接受，引入内阁责任制与直接选举（1848年11月）。'),
    ('Franco-Monegasque Treaty (1861)', '法摩条约（1861年）', 'evt.treaty', 1861, 1861, [(MO, 'party', 'start'), ('P01008', 'party', '')],
     'Charles III ceded Menton and Roquebrune for four million francs and France recognised Monaco\'s sovereignty (2 February 1861).', '夏尔三世以四百万法郎割让芒通与罗克布吕讷，法国承认摩纳哥之主权（1861年2月2日）。', {'start_month': '2', 'start_day': '2'}),
    ('Treaty of London (1867)', '伦敦条约（1867年）', 'evt.treaty', 1867, 1867, [(LU, 'party', PH_), (NL, 'party', '')],
     'After the Luxembourg crisis the powers made the grand duchy perpetually neutral; the Prussian garrison left and the fortress was razed (11 May 1867).', '卢森堡危机后，列强使大公国永久中立；普鲁士驻军撤离，要塞拆毁（1867年5月11日）。', {'start_month': '5', 'start_day': '11'}),
    ('Annexation of the Congo Free State', '兼并刚果自由邦', 'evt.annexation', 1908, 1908, [(BE, 'party', PH_)],
     'After the reports on the abuses in Leopold II\'s Congo, the Belgian parliament annexed it as the Belgian Congo (15 November 1908).', '利奥波德二世治下刚果暴行之报告发表后，比利时议会将其兼并为比属刚果（1908年11月15日）。', {'start_month': '11', 'start_day': '15'}),
    ('German invasion of Belgium (1914)', '德国入侵比利时（1914年）', 'evt.invasion', 1914, 1914, [(BE, 'affected', ''), (GER2, 'party', '')],
     'Germany invaded on 4 August 1914; the Belgian army held the Yser front to 1918.', '德国于1914年8月4日入侵；比利时军坚守伊瑟河前线至1918年。', {'start_month': '8', 'start_day': '4'}),
    ('Pacification of 1917', '1917年和解', 'evt.reform', 1917, 1917, [(NL, 'party', PH_)],
     'The constitutional revision granted universal male suffrage with proportional representation and equal state funding for religious schools.', '修宪实行男子普选与比例代表制，并以国家资金平等资助宗教学校。'),
    ('Armistice of 11 November 1918', '1918年11月11日停战协定', 'evt.treaty', 1918, 1918, [(BE, 'party', PH_), (GER2, 'party', '')],
     'Germany signed the armistice at Compiègne; the Belgian government returned to Brussels.', '德国于贡比涅签署停战协定；比利时政府返回布鲁塞尔。', {'start_month': '11', 'start_day': '11'}),
    ('Monégasque Revolution and constitution', '摩纳哥革命与宪法', 'evt.constitution', 1910, 1911, [(MO, 'party', PH_)],
     'Popular protests (1910) forced Albert I to grant the first constitution (5 January 1911), with an elected National Council.', '民众抗议（1910年）迫使阿尔贝一世颁布首部宪法（1911年1月5日），设民选国民议会。'),
    ('German invasion of the Low Countries (1940)', '德国入侵低地国家（1940年）', 'evt.invasion', 1940, 1940, [(NL, 'affected', PH_), (BE, 'affected', PH_), (LU, 'affected', 'end'), (GER3, 'party', '')],
     'Germany invaded on 10 May 1940; the Netherlands capitulated (15 May) and Belgium (28 May); the Dutch queen and government and the Luxembourg grand duchess and government went to London.',
     '德国于1940年5月10日入侵；荷兰（5月15日）与比利时（5月28日）投降；荷兰女王与政府及卢森堡女大公与政府前往伦敦。', {'start_month': '5', 'start_day': '10'}),
    ('Liberation of Belgium and Luxembourg (1944)', '比利时与卢森堡之解放（1944年）', 'evt.restoration', 1944, 1944, [(BE, 'party', PH_), (LU, 'party', 'start')],
     'Allied armies liberated Brussels (3 September) and Luxembourg (10 September 1944); the Pierlot government returned (8 September) and Prince Charles became regent.',
     '盟军解放布鲁塞尔（9月3日）与卢森堡（1944年9月10日）；皮尔洛政府回国（9月8日），夏尔亲王任摄政。'),
    ('Treaty of Rome (1957)', '罗马条约（1957年）', 'evt.treaty', 1957, 1957, [(NL, 'party', ''), (BE, 'party', ''), (LU, 'party', '')],
     'Belgium, the Netherlands, Luxembourg, France, West Germany and Italy founded the European Economic Community (25 March 1957).', '比利时、荷兰、卢森堡、法国、西德与意大利创立欧洲经济共同体（1957年3月25日）。', {'start_month': '3', 'start_day': '25'}),
    ('Independence of the Congo', '刚果独立', 'evt.independence', 1960, 1960, [(BE, 'party', PH_)],
     'The Belgian Congo became independent on 30 June 1960, followed by the Congo crisis.', '比属刚果于1960年6月30日独立，随即爆发刚果危机。', {'start_month': '6', 'start_day': '30'}),
    ('1974 Luxembourg general election', '1974年卢森堡大选', 'evt.election', 1974, 1974, [(LU, 'party', PH_)],
     'The Christian Social party lost office for the first time since 1919; Gaston Thorn formed a Democratic–Socialist government as the steel crisis began.', '基督教社会人民党自1919年以来首次失去执政地位；加斯东·托恩于钢铁危机开始之际组成民主党—社会党政府。'),
    ('Independence of Suriname', '苏里南独立', 'evt.independence', 1975, 1975, [(NL, 'party', PH_)],
     'Suriname left the Kingdom of the Netherlands and became independent on 25 November 1975.', '苏里南脱离荷兰王国，于1975年11月25日独立。', {'start_month': '11', 'start_day': '25'}),
    ('Belgian federal constitution (1993)', '比利时联邦宪法（1993年）', 'evt.constitution', 1993, 1993, [(BE, 'party', PH_)],
     'The fourth state reform made Belgium a federal state of communities and regions (the St Michael\'s agreement, 1992–1993).', '第四次国家改革使比利时成为由语言社群与大区组成之联邦国家（圣米迦勒协议，1992—1993年）。')]
EV_IDS = []
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))

# ------------------------------------------------------------------ 9. flags (§7c, strict; notes in s248_flag_check.py)
d.add_flag(NL, start=1813, end=1937, commons_file='Flag of the Netherlands.svg', evidence='attested', source=W, name_en='Tricolour', name_zh='三色旗', certainty='probable',
           note_en='The red, white and blue tricolour, the States flag of the Republic at sea, flown as the national flag from the restoration (1813); the shades varied until the decree of 1937.',
           note_zh='红白蓝三色旗，原为共和国海上之联省旗，自复国（1813年）起作为国旗使用；1937年法令前色调不一。')
d.add_flag(NL, start=1937, commons_file='Flag of the Netherlands.svg', evidence='official', source=W, name_en='Tricolour', name_zh='三色旗', certainty='certain',
           note_en='Confirmed as the national flag by the royal decree of 19 February 1937.', note_zh='依1937年2月19日王室法令确认为国旗。')
d.add_flag(BE, start=1831, commons_file='Flag of Belgium.svg', evidence='official', source=W, name_en='Tricolour', name_zh='三色旗', certainty='certain',
           note_en='Black, yellow and red in vertical bands, the colours of the arms of Brabant, adopted in January 1831 and enshrined in the constitution; the horizontal flag of 1830 is not recorded (four months).',
           note_zh='黑黄红三色竖条，取自布拉班特纹章之色，1831年1月采用并载入宪法；1830年之横条旗未录入（四个月）。')
for s_, e_, ev_, c_, en_, zh_ in [(1848, 1940, 'attested', 'probable', 'The red, white and light blue tricolour, defined in 1848 from the colours of the arms of Luxembourg; used without a law until 1993.', '红白浅蓝三色旗，1848年依卢森堡纹章之色确定；至1993年无法律规定而沿用。'),
                                  (1944, 1993, 'attested', 'probable', 'The tricolour after the liberation, still without a law.', '解放后之三色旗，仍无法律规定。'),
                                  (1993, '', 'official', 'certain', 'Adopted by the law of 1993 (ratio 1:2 or 3:5).', '依1993年法律采用（比例1:2或3:5）。')]:
    d.add_flag(LU, start=s_, end=e_, commons_file='Flag of Luxembourg.svg', evidence=ev_, source=W, name_en='Tricolour', name_zh='三色旗', certainty=c_, note_en=en_, note_zh=zh_)
d.add_flag(MO, start=1881, commons_file='Flag of Monaco.svg', evidence='official', source=W, name_en='National flag', name_zh='国旗', certainty='certain',
           note_en='Red over white, the colours of the Grimaldi, adopted by Charles III on 4 April 1881; the earlier princely flag with the arms is not recorded (no sourced drawing).',
           note_zh='上红下白，格里马尔迪家族之色，夏尔三世1881年4月4日采用；此前带纹章之亲王旗未录入（无有出处之图样）。')

# ------------------------------------------------------------------ 10. administrations (W10)
AD = []
def ADM(**kw):
    AD.append(d.add_administration(source=kw.pop('source', W), **kw))
ADM(name_en='Batavian Republic under French control and the Kingdom of Holland (1798–1810)', name_zh='法国控制下之巴达维亚共和国与荷兰王国（1798—1810年）', type='client_state', start=1798, end=1810,
    admin_polity_ids=f'{FR1};{FEMP}', native_polity_id=BAT, present_day_codes='NLD', certainty='certain',
    note_en='Governments and constitutions installed by France from the coup of 1798: the Batavian Republic and Commonwealth (1801–1806) and Louis Bonaparte\'s Kingdom of Holland (1806–1810), annexed to the French Empire in July 1810 (I2 T3, S62); counted to nobody.',
    note_zh='自1798年政变起由法国扶立之政府与宪法：巴达维亚共和国与联邦（1801—1806年）及路易·波拿巴之荷兰王国（1806—1810年），1810年7月并入法兰西帝国（I2 T3，S62）；不计入任何政权。')
ADM(name_en='Luxembourg under German civil administration (1940–1944)', name_zh='德国民政管理下之卢森堡（1940—1944年）', type='military_occupation', start=1940, end=1944, admin_polity_ids=GER3, native_polity_id=LU,
    present_day_codes='LUX', certainty='certain',
    note_en='Under Gauleiter Gustav Simon\'s civil administration from July 1940, annexed de facto to Germany (August 1942): the gap of P00954; counted to nobody.',
    note_zh='1940年7月起由大区长古斯塔夫·西蒙之民政管理，1942年8月事实上并入德国：P00954之中断；不计入任何政权。')
ADM(name_en='Monaco under Spanish protection (1524–1641)', name_zh='西班牙保护下之摩纳哥（1524—1641年）', type='protectorate', start=1524, end=1641, admin_polity_ids=CAS, native_polity_id=LMO,
    present_day_codes='MCO;FRA', certainty='certain', source=W + ';' + WS_MON,
    note_en='The Grimaldi lords and princes under the protection of the Spanish crown with a Spanish garrison (Treaties of Burgos and Tordesillas, 1524; X0970, I2 T1); counted to Castile.',
    note_zh='受西班牙王冠保护并由西班牙驻军之格里马尔迪领主与亲王（布尔戈斯与托尔德西利亚斯条约，1524年；X0970，I2 T1）；计入卡斯蒂利亚。')
ADM(name_en='Monaco under French protection (1641–1793)', name_zh='法国保护下之摩纳哥（1641—1793年）', type='protectorate', start=1641, end=1793, admin_polity_ids=FRA, native_polity_id=MO,
    present_day_codes='MCO;FRA', certainty='certain',
    note_en='Honoré II expelled the Spanish garrison and accepted French protection with a French garrison (Treaty of Péronne, 1641; X0970, I2 T1); annexed to France in 1793; counted to France.',
    note_zh='奥诺雷二世逐出西班牙驻军，接受法国保护并由法国驻军（佩罗讷条约，1641年；X0970，I2 T1）；1793年并入法国；计入法国。')
ADM(name_en='Monaco under Sardinian protection (1815–1861)', name_zh='撒丁保护下之摩纳哥（1815—1861年）', type='protectorate', start=1815, end=1861, admin_polity_ids=SAR, native_polity_id=MO,
    present_day_codes='MCO;FRA', certainty='certain',
    note_en='Protectorate of the Kingdom of Sardinia with a Sardinian garrison by the Congress of Vienna and the Treaty of Stupinigi (1817); Menton and Roquebrune seceded as free cities (1848) under Sardinian protection; ended by the cession of Nice (1860) and the Franco-Monegasque Treaty (1861); counted to Sardinia.',
    note_zh='依维也纳会议与斯图皮尼吉条约（1817年）为撒丁王国保护国并由其驻军；芒通与罗克布吕讷以自由市身份分离（1848年）并受撒丁保护；随尼斯之割让（1860年）与法摩条约（1861年）结束；计入撒丁。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-20)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(BUR, 'Duchy of Burgundy', 'part', 'Q4712', 'Snapshots 1385–1481 (56.3 to 119.6 thousand km²): the Burgundian State drawn under the duchy\'s name; after 1481 the Netherlands are drawn inside the Habsburg composite; the 1003–1017 rows are P02089',
   '快照1385—1481年（56.3至119.6千平方公里）：以公国之名所绘之勃艮第国家；1481年后尼德兰绘入哈布斯堡合成实体；1003—1017年各行为P02089')
CW(DR, 'Dutch Republic', 'same', 'Q170072', 'Snapshots 1582–1790 (17.9 to 334.0 thousand km², with the larger colonies)', '快照1582—1790年（17.9至334.0千平方公里，含较大殖民地）')
CW(DR, '(Dutch Republic)', 'composite', 'Q170072', 'Composite of the Republic with the Company territories and colonies, 1582–1795 (up to 525.8 thousand km²), counted to it (§7b D2)', '共和国连同公司领地与殖民地之合成实体，1582—1795年（至525.8千平方公里），计入本国（§7b D2）')
CW(DR, 'Union of Utrecht', 'part', 'Q216165', 'Snapshots 1579–1581: the rebel provinces before the Act of Abjuration, inside the Burgundian State (S239 C090; date_check: ours from 1581)', '快照1579—1581年：誓绝法案前之起义诸省，属勃艮第国家（S239 C090；date_check：本库自1581年起）')
CW(BAT, 'Batavian Republic', 'same', 'Q188553', 'Snapshots 1796–1810 (35.8 to 259.7 thousand km²) (date_check: ours ends 1798; 1798–1810 a French client, an administration)', '快照1796—1810年（35.8至259.7千平方公里）（date_check：本库止于1798年；1798—1810年为法国附庸，属非政权领土）')
CW(BAT, '(Batavian Republic)', 'composite', 'Q188553', 'Composite with the colonies, 1796–1810', '连同殖民地之合成实体，1796—1810年')
CW(NL, 'Netherlands', 'same', 'Q55', 'Snapshots 1815–2024 (37.1 to 71.1 thousand km²; 1815–1829 with the Southern Netherlands and Luxembourg; none 1940–1944)', '快照1815—2024年（37.1至71.1千平方公里；1815—1829年含南尼德兰与卢森堡；1940—1944年无图层）')
CW(NL, '(Netherlands)', 'composite', 'Q55', 'Composite of the kingdom with the Indies and the other colonies, 1811–2024 (up to 2,061.5 thousand km²), counted to it (§7b D2; 1811–1813 the French period)', '王国连同东印度及其他殖民地之合成实体，1811—2024年（至2,061.5千平方公里），计入本国（§7b D2；1811—1813年为法国时期）')
CW(NL, 'Sovereign Principality of the United Netherlands', 'same', 'Q774783', 'Snapshot 1814 (35.8 thousand km²)', '快照1814年（35.8千平方公里）')
CW(LU, 'Luxembourg', 'same', 'Q2719360', 'Snapshots 1890–2024 (2.2 to 2.4 thousand km²) (date_check: ours from 1839, D3 a)', '快照1890—2024年（2.2至2.4千平方公里）（date_check：本库自1839年起，D3 a）')
CW(BE, 'Kingdom of Belgium', 'same', 'Q31', 'Snapshots 1830–2024 (25.1 to 46.4 thousand km²; none 1940–1944)', '快照1830—2024年（25.1至46.4千平方公里；1940—1944年无图层）')
CW(BE, 'Belgian Congo', 'part', 'Q213510', 'Snapshots 1890–1962: the Congo Free State, the king\'s own state, to 1908; from 1908 to 1960 the colony counted to Belgium (§7b D2)', '快照1890—1962年：至1908年为国王私人之刚果自由邦；1908至1960年为计入比利时之殖民地（§7b D2）')
CW(MO, 'Principality of Monaco', 'part', 'Q235', 'Snapshots 1642–1793 and 1945–2024 (0.1–0.2 thousand km², a coarse drawing); 1642–1793 the French protectorate (X0970, administration)', '快照1642—1793年与1945—2024年（0.1—0.2千平方公里，粗略绘制）；1642—1793年为法国保护国（X0970，非政权领土）')
CW(MO, 'Kingdom of Monaco', 'part', 'Q235', 'Snapshots 1815–1939 under a mistaken name; 1815–1860 the Sardinian protectorate (X0970) (date_check: ours from 1861)', '快照1815—1939年，名称有误；1815—1860年为撒丁保护国（X0970）（date_check：本库自1861年起）')

# ------------------------------------------------------------------ 12. records (exclusions.csv)
XR = []
XR.append(d.add_exclusion(name_en='Frisian freedom (the self-governing Frisian lands between the Vlie and the Weser)', name_zh='弗里斯兰自由（弗利河与威悉河之间之自治弗里斯兰诸地）', start=1156, end=1498,
                          start_precision='circa', end_precision='exact', region_id=WE, outcome='non_polity', related_polity_id=HRE, source=W,
                          reason_en=('Tested (S239 C071; D5 a): from the 12th century the Frisian lands governed themselves through rural communes and district '
                                     'communities (terrae, Landesgemeinden) with elected judges and their own law codes, "without any kind of central government" (enwiki); '
                                     'the Upstalsboom league of the seven sealands met at intervals (c. 1216–1231, the laws of 1323, Groningen\'s attempt of 1361), and the '
                                     'districts and chieftains (haedlingen) made their own alliances and feuds. No general assembly made law for the whole land and acted for it '
                                     'for about 25 years (the S227 R2 a test), so the freedom is a social order, not a polity; West Frisia was at times held by Holland and from '
                                     '1498 by Albert of Saxony; East Frisia became a county (1464). Under D5 b a polity c. 1156–1498.'),
                          reason_zh=('经检验（S239 C071；D5 a）：12世纪起弗里斯兰诸地经由乡村公社与地区共同体（terrae，Landesgemeinden）自治，选举法官并有本地法典，'
                                     '“全无中央政府”（英文维基）；七海地之乌普斯塔尔斯博姆同盟仅间或集会（约1216—1231年、1323年之法、1361年格罗宁根之尝试），各地区与首领（haedlingen）'
                                     '自结同盟、自相仇战。无全体议会为全境立法并代表全境行事达约25年（S227 R2 a之检验），故弗里斯兰自由为社会秩序而非政权；西弗里斯兰时为荷兰所据，'
                                     '1498年起归萨克森的阿尔布雷希特；东弗里斯兰成为伯国（1464年）。依D5 b则为约1156—1498年之政权。')))
# ---- the Austrian Netherlands, 1714–1794 (D2 b, decided by Xuhui 2026-11-20): provinces of the Archduchy of Austria (P00726), recorded `i1`
X_AUN = d.add_exclusion(name_en='Austrian Netherlands', name_zh='奥属尼德兰', start=1714, end=1794, start_precision='exact', end_precision='exact',
                        region_id=WE, outcome='i1', related_polity_id=AUS, source=W + ';' + B_ANTW + ';' + B_BAR + ';' + HF_AUN,
                        reason_en=('Tested (S239 C095; S248 D2 b): the southern Netherlands passed to the Austrian Habsburgs by the Treaty of Rastatt (7 March 1714). '
                                   'The provinces kept their estates, charters and the councils at Brussels (the Treaty of Antwerp, 1715, kept the administration '
                                   'essentially as under Spain), but the governors-general and ministers plenipotentiary were appointed from Vienna and answered to the '
                                   'Supreme Council of the Netherlands there (1717–1757) and then to the State Chancellery; war and foreign policy were Vienna\'s (the '
                                   'Ostend Company given up for the Pragmatic Sanction, 1727–1731; Joseph II\'s exchange plans for Bavaria, 1778 and 1784–1785), the '
                                   'Austrian army defended them, and Dutch barrier garrisons held their fortresses by treaty (1715–1782). Counted as provinces of the '
                                   'Archduchy of Austria (P00726): its span note, area and population include them, as they include the Italian lands; on maps they '
                                   'take P00726\'s territory (the Habsburg composite in Cliopatria). Under D2 a they were a polity of their own in personal union '
                                   '(U0028). The revolutionary United Belgian States (1790) are X0974.'),
                        reason_zh=('经检验（S239 C095；S248 D2 b）：南尼德兰依拉施塔特条约（1714年3月7日）归于奥地利哈布斯堡家族。诸省保有其等级会议、特许状及布鲁塞尔之诸议会'
                                   '（1715年安特卫普条约使行政大体一如西班牙时期），然总督与全权公使由维也纳任命，先对维也纳之尼德兰最高议会（1717—1757年）、后对国务总理府负责；'
                                   '战争与外交悉由维也纳决定（为国事诏书放弃奥斯坦德公司，1727—1731年；约瑟夫二世以之交换巴伐利亚之计划，1778年与1784—1785年），由奥地利军队防守，'
                                   '其要塞依条约由荷兰屏障驻军据守（1715—1782年）。计为奥地利大公国（P00726）之诸省：其存续说明、面积与人口均含之，一如含意大利诸领；地图上归入'
                                   'P00726之领土（Cliopatria之哈布斯堡合成实体）。依D2 a则为共主之另一政权（U0028）。革命之比利时合众国（1790年）见X0974。'))
sp_aus = next(s_ for s_ in d.spans(AUS) if s_['span_no'] == '1')
assert ', the Austrian Netherlands, the Italian lands' in sp_aus['note_en'] and '、奥属尼德兰、意大利诸领' in sp_aus['note_zh']
d.set_span(AUS, 1, source=sp_aus['source'] + ';' + B_ANTW,
           note_en=sp_aus['note_en'].replace(', the Austrian Netherlands, the Italian lands', ', the Austrian Netherlands (1714–1794, governed through a governor-general at Brussels; S248 D2 b, ' + X_AUN + '), the Italian lands'),
           note_zh=sp_aus['note_zh'].replace('、奥属尼德兰、意大利诸领', '、奥属尼德兰（1714—1794年，经布鲁塞尔之总督治理；S248 D2 b，' + X_AUN + '）、意大利诸领'))
AUS_NOTE = {  # Austria's measures already include the provinces (S236); the notes now say so (D2 b); values unchanged
    'P00726-11': (('the hereditary lands with the Netherlands, the Italian lands', 'the hereditary lands with the Austrian Netherlands (about 27, S248 D2 b), the Italian lands'),
                  ('世袭领地连同尼德兰、意大利诸领', '世袭领地连同奥属尼德兰（约27，S248 D2 b）、意大利诸领')),
    'P00726-12': (('; Bohemia and Moravia included from 1749.', '; Bohemia and Moravia included from 1749, the Austrian Netherlands (about 27) throughout (S248 D2 b).'),
                  ('；1749年起含波希米亚与摩拉维亚。', '；1749年起含波希米亚与摩拉维亚，奥属尼德兰（约27）全期均含（S248 D2 b）。')),
    'P00726-13': (('; with Galicia (1772) and the Bukovina (1775).', '; with Galicia (1772), the Bukovina (1775) and the Austrian Netherlands (about 27, S248 D2 b).'),
                  ('；含加利西亚（1772年）与布科维纳（1775年）。', '；含加利西亚（1772年）、布科维纳（1775年）与奥属尼德兰（约27，S248 D2 b）。'))}
for sid, ((oe, ne), (oz, nz)) in AUS_NOTE.items():
    m = next(r for r in d.t['measures'] if r['scope_id'] == sid)
    assert oe in m['note_en'] and oz in m['note_zh'], sid
    d.set_measure(sid, note_en=m['note_en'].replace(oe, ne), note_zh=m['note_zh'].replace(oz, nz), source=W + ';' + B_ANTW,
                  reason='the Austrian Netherlands counted to the Archduchy of Austria (S248 D2 b); values unchanged')
cw = next(r for r in d.t['crosswalk_cliopatria'] if r['polity_id'] == AUS and r['cliopatria_name'] == '(Habsburg Monarchy)')
d.set_crosswalk(AUS, '(Habsburg Monarchy)', relation=cw['relation'], release=cw['release'], wikidata=cw['wikidata'],
                note_en=cw['note_en'] + '; the Austrian Netherlands (1714–1794) are counted to it (S248 D2 b, ' + X_AUN + ')',
                note_zh=cw['note_zh'] + '；奥属尼德兰（1714—1794年）计入本条目（S248 D2 b，' + X_AUN + '）', source=CLIO)
x946 = d.exclusion('X0946')
d.set_exclusion('X0946', source=W, reason='S239 C083 re-tested in S248 (Mulhouse)',
                reason_en=x946['reason_en'] + ' Re-tested for Mulhouse in S248 (S239 C083, a G09 hand-over): its alliances with Bern and Solothurn (1466) and the thirteen cantons (1515) were the Confederacy\'s, its soldiers served in the cantons\' wars, and the Protestant cantons restored its government by force (1587); its only act as a state alone was the union with France (1798): kept here.',
                reason_zh=x946['reason_zh'] + ' S248再检验米卢斯（S239 C083，G09移交）：其与伯尔尼及索洛图恩（1466年）、与十三州（1515年）之同盟皆属邦联，其士兵效力于各州之战争，新教诸州以武力恢复其政府（1587年）；其唯一独立之国家行为为与法国合并（1798年）：仍列于此。')
x970 = d.exclusion('X0970')
d.set_exclusion('X0970', source=W, reason='the lordship of 1419–1524 added in S248 (D4 a)',
                reason_en=x970['reason_en'] + ' The lordship before 1524 is the Lordship of Monaco (' + LMO + ', S248 D4 a); the protectorates are administrations.',
                reason_zh=x970['reason_zh'] + ' 1524年前之领地为摩纳哥领地（' + LMO + '，S248 D4 a）；诸保护时期为非政权领土。')

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the Dutch Republic 1649–1713 (rubric §5 no. 22, kept as P00812-02 with its grades), the United Kingdom 1816–1870 (no. 23),
# the Republic of Venice (no. 21), the Republic of Ghana (no. 26, a typical current state), with the B4 and B7 phases for consistency.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
TB = g('B', 'Above the regional norm in crafts and engineering.', '工艺与工程高于本地区一般水平。')
SC = g('C', 'Ordinary for its time: towns with guild charity, a poor countryside.', '同时代一般水平：城市有行会救济，乡村贫困。')
MD = g('D', 'No army of its own beyond a guard; defence left to a protector.', '除卫队外无自有军队；防务依赖保护国。')
RT = {}
RT[BUR] = [
    CC(g('A', 'Flemish cloth and Bruges, the great market of northern Europe.', '佛兰德呢绒与布鲁日，北欧之大市场。'), g('B', 'Won at Roosebeke and Othée; a power in the French civil war.', '胜于罗斯贝克与奥泰；法国内战中之强权。'),
       g('A', 'Claus Sluter at Champmol; the Limbourg brothers.', '尚莫尔之克劳斯·斯吕特；林堡兄弟。'), TB, g('B', 'Chambers of accounts and a merged chancery for scattered lands.', '为分散领地设审计院与合并之文书院。'), SC),
    CC(g('A', 'Bruges and Antwerp, the hub of Hanseatic, Italian and English trade.', '布鲁日与安特卫普，汉萨、意大利与英格兰贸易之枢纽。'), g('A', 'Decisive ally of England, then arbiter of France at Arras.', '先为英格兰之关键盟友，继于阿拉斯成为法国之仲裁者。'),
       g('A', 'Van Eyck, Rogier van der Weyden and the court of the Golden Fleece.', '凡·艾克、罗吉尔·凡·德·韦登与金羊毛宫廷。'), TB, g('A', 'Great Council, States General from 1464 and common coinage.', '大议会、1464年起之三级会议与统一货币。'), SC),
    CC(g('A', 'The richest lands north of the Alps.', '阿尔卑斯以北最富庶之地。'), g('B', 'Standing companies of ordnance, but routed by the Swiss.', '常备敕令骑兵队，但为瑞士人所败。'),
       g('A', 'Memling and the Burgundian court style copied across Europe.', '梅姆林与为全欧仿效之勃艮第宫廷风尚。'), TB, g('A', 'Parlement of Mechelen and centralised finances.', '梅赫伦高等法院与集中之财政。'),
       g('C', 'Heavy taxes for war; Liège sacked (1468).', '为战争课以重税；洗劫列日（1468年）。')),
    CC(g('B', 'Bruges declined; Antwerp rose from the 1490s.', '布鲁日衰落；安特卫普自1490年代兴起。'), g('C', 'Lost the duchy and Picardy; years of civil war.', '失去公国与皮卡第；多年内战。'),
       g('A', 'Bosch and the Franco-Flemish composers (Josquin).', '博斯与法兰德斯乐派作曲家（若斯坎）。'), TB, g('C', 'Great Privilege and revolts against Maximilian\'s regency.', '大特权与反对马克西米利安摄政之诸起事。'), SC),
    CC(g('A', 'Antwerp, the spice and money market of Europe; a candidate for S.', '安特卫普，欧洲之香料与金融市场；可考虑S。'), g('B', 'Imperial and Spanish armies fought Guelders and France here.', '帝国与西班牙军队于此与海尔德兰及法国交战。'),
       g('A', 'Erasmus, Vesalius, Mercator and the Antwerp painters.', '伊拉斯谟、维萨里、墨卡托与安特卫普画派。'), g('A', 'Printing, cartography and instrument making at Antwerp and Leuven.', '安特卫普与鲁汶之印刷、制图与仪器制造。'),
       g('A', 'Collateral councils (1531) and the Pragmatic Sanction.', '附属议会（1531年）与国事诏书。'), g('B', 'Poor-relief reforms of Ypres (1525) and Vives.', '伊珀尔济贫改革（1525年）与比韦斯。')),
    CC(g('A', 'Antwerp at its height until the Spanish Fury (1576).', '安特卫普鼎盛，至西班牙之怒（1576年）。'), g('B', 'The Army of Flanders, but the north was lost.', '佛兰德军团，但失去北方。'),
       g('A', 'Bruegel, Plantin and Ortelius\'s atlas (1570).', '勃鲁盖尔、普朗坦与奥特柳斯地图集（1570年）。'), g('A', 'Mercator\'s projection (1569) and the Plantin press.', '墨卡托投影（1569年）与普朗坦印刷所。'),
       g('C', 'Council of Troubles and the collapse of royal authority.', '除乱委员会与王权崩溃。'), g('D', 'Executions, iconoclasm, sack of Antwerp and mass emigration.', '处决、破坏圣像、洗劫安特卫普与大规模移民。')),
    CC(g('B', 'Antwerp blockaded; recovery and luxury crafts under the Archdukes.', '安特卫普遭封锁；大公夫妇时期复苏与奢侈手工业。'), g('A', 'Farnese\'s reconquest; the Army of Flanders, Europe\'s school of war.', '法尔内塞之收复；佛兰德军团，欧洲之军事学校。'),
       g('A', 'Rubens and the Counter-Reformation baroque; Justus Lipsius.', '鲁本斯与反宗教改革之巴洛克；尤斯图斯·利普修斯。'), TB, g('B', 'Archdukes\' orderly sovereign court at Brussels.', '大公夫妇于布鲁塞尔有序之君主宫廷。'), SC),
    CC(g('B', 'Antwerp\'s trade cut off by the closed Scheldt.', '斯海尔德河封闭，安特卫普之贸易断绝。'), g('B', 'Breda taken, but defeat at Rocroi.', '取布雷达，但败于罗克鲁瓦。'),
       g('A', 'Rubens, Van Dyck and Jordaens.', '鲁本斯、凡·戴克与约尔丹斯。'), TC, g('B', 'Governed from Madrid through governors-general.', '经由总督自马德里治理。'), SC),
    CC(g('C', 'Stagnant, a battlefield of Louis XIV\'s wars.', '停滞，为路易十四诸战争之战场。'), g('C', 'Defended mainly by Dutch and allied troops.', '主要由荷兰及盟军防守。'),
       g('B', 'Late baroque churches and tapestry.', '晚期巴洛克教堂与挂毯。'), TC, g('C', 'Weak Spanish government, then the Anglo-Dutch condominium.', '西班牙政府衰弱，继而英荷共管。'), SC)]
LMO_E = g('C', 'A port of call and fishing; the lords lived by corsairing and service abroad.', '停泊港与渔业；领主以私掠与外出效力为生。')
LMO_C = g('D', 'A castle town of a few thousand.', '数千人之城堡小镇。')
RT[LMO] = [
    CC(LMO_E, g('D', 'A fortress garrison; lost the rock to Milan (1428).', '要塞守军；城岩为米兰所夺（1428年）。'), LMO_C, TC, g('C', 'Joint rule of three brothers.', '三兄弟共治。'), SC),
    CC(LMO_E, g('D', 'Held the rock against Savoy (1438–1441) but little more.', '抵御萨伏依守住城岩（1438—1441年），仅此而已。'), LMO_C, TC, g('C', 'Lordship kept by protection and marriage.', '以保护与婚姻维系之领地。'), SC),
    CC(LMO_E, g('C', 'Beat off the Genoese siege (1506–1507) with French help.', '在法国援助下击退热那亚之围（1506—1507年）。'), LMO_C, TC, g('C', 'Murders within the family (1505, 1523).', '家族内谋杀（1505年、1523年）。'), SC)]
RT[DR] = [
    CC(g('B', 'Holland and Zeeland\'s shipping and fisheries grew as Antwerp fell.', '安特卫普陷落之际荷兰与泽兰航运与渔业增长。'), g('B', 'Held the river line; Antwerp lost (1585).', '守住河流防线；失安特卫普（1585年）。'),
       g('B', 'Leiden University (1575) and Calvinist culture.', '莱顿大学（1575年）与加尔文宗文化。'), TB, g('C', 'No accepted sovereign; Anjou\'s and Leicester\'s failures.', '无公认君主；安茹与莱斯特之失败。'), SC),
    CC(g('S', 'The Amsterdam exchange bank (1609) and the VOC led world trade.', '阿姆斯特丹汇兑银行（1609年）与东印度公司主导世界贸易。'), g('A', 'Maurice\'s drilled army and a navy from Brazil to Indonesia.', '毛里茨之操练军队与远及巴西至印尼之海军。'),
       g('A', 'Grotius, Hals, the young Rembrandt and Dutch printing.', '格劳秀斯、哈尔斯、青年伦勃朗与荷兰印刷业。'), g('A', 'Fluyt ships, windmill sawing and the telescope.', '福禄特帆船、风力锯木与望远镜。'),
       g('A', 'States General governing a federal republic at war.', '联省议会治理战争中之联邦共和国。'), g('B', 'High literacy and town poor relief.', '识字率高，城市济贫。')),
    CC(g('S', 'Amsterdam\'s exchange bank and the VOC set the terms of global trade and finance.', '阿姆斯特丹汇兑银行与东印度公司主导全球贸易与金融。'), g('A', 'A navy fighting England and France on equal terms, with bases from Brazil to Indonesia.', '海军与英法分庭抗礼，基地遍布巴西至印尼。'),
       g('A', 'Golden Age painting, print culture and Grotius\' international law shaped European thought.', '黄金时代绘画、出版文化与格劳秀斯国际法影响欧洲思想。'), g('A', 'Fluyt ships, wind-powered sawmills, Huygens\' pendulum clock and Leeuwenhoek\'s microscopes.', '福禄特帆船、风力锯木厂、惠更斯摆钟与列文虎克显微镜。'),
       g('A', 'Federal States General with the stadtholderate; stable but oligarchic.', '联省议会与执政体制；稳定但具寡头性。'), g('B', 'High urban literacy and poor relief; rural and colonial populations excluded.', '城市识字率高，济贫完善；乡村与殖民地人口受惠有限。')),
    CC(g('A', 'Still Europe\'s money market; trade overtaken by Britain.', '仍为欧洲金融市场；贸易为英国赶超。'), g('C', 'Army and fleet run down; neutrality.', '陆海军削弱；中立。'),
       g('B', 'Boerhaave and \'s Gravesande at Leiden.', '莱顿之布尔哈弗与斯赫拉弗桑德。'), TB, g('C', 'Regent oligarchy without a stadtholder.', '无执政之摄政者寡头统治。'), g('B', 'Wealthy towns with organised charity.', '富裕城市，慈善有组织。')),
    CC(g('A', 'Amsterdam lent to the governments of Europe.', '阿姆斯特丹向欧洲各国政府放贷。'), g('C', 'Defeated in the Fourth Anglo-Dutch War.', '败于第四次英荷战争。'),
       g('B', 'Patriot press and the Enlightenment.', '爱国者报刊与启蒙运动。'), TB, g('C', 'Patriot crisis settled by a Prussian invasion (1787).', '爱国者危机以普鲁士入侵告终（1787年）。'), g('B', 'Literate and urban.', '识字普及，城市化。'))]
RT[BAT] = [CC(g('B', 'Trade crippled by the British blockade.', '贸易因英国封锁而受重创。'), g('D', 'Fleet lost at Camperdown (1797); French troops in the land.', '舰队覆没于坎珀当（1797年）；法军驻境。'),
              g('C', 'Revolutionary clubs and press.', '革命俱乐部与报刊。'), TB, g('C', 'Assembly deadlocked over a unitary constitution.', '议会于单一制宪法问题上僵持。'), g('B', 'Equal rights for Catholics and Jews (1796).', '天主教徒与犹太人平权（1796年）。'))]
RT[NL] = [
    CC(g('B', 'A trading economy recovering from the blockade.', '自封锁中复苏之贸易经济。'), g('C', 'A new army raised with the allies.', '随盟军新建军队。'), g('C', 'Restoration nationalism.', '复国民族主义。'), TB,
       g('B', 'A strong prince under the constitution of 1814.', '1814年宪法下之强势亲王。'), SC),
    CC(g('B', 'William I\'s industry, banks and canals.', '威廉一世之工业、银行与运河。'), g('C', 'Fought at Waterloo; small army.', '参战滑铁卢；军队弱小。'), g('B', 'New universities and schools.', '新设大学与学校。'), TB,
       g('B', 'Personal rule of an energetic king.', '有为国王之亲政。'), g('B', 'State primary schools of good repute.', '颇负盛名之国立初等学校。')),
    CC(g('B', 'Cultivation-system profits restored the finances.', '强迫种植制度之利润恢复财政。'), g('C', 'Ten Days\' Campaign won, Belgium lost.', '赢得十日战役，失去比利时。'), g('B', 'Romantic literature.', '浪漫主义文学。'), TB,
       g('C', 'Resistance to reform until 1848.', '至1848年抗拒改革。'), g('C', 'The cultivation system impoverished Java.', '强迫种植制度使爪哇贫困。')),
    CC(g('A', 'Colonial trade, Rotterdam and early industry.', '殖民贸易、鹿特丹与早期工业。'), g('C', 'Colonial wars (Aceh); neutral in Europe.', '殖民战争（亚齐）；于欧洲中立。'),
       g('A', 'Van Gogh, and Nobel physicists Lorentz and Zeeman.', '凡·高，及诺贝尔物理学奖得主洛伦兹与塞曼。'), g('A', 'Hydraulic engineering and science.', '水利工程与科学。'),
       g('A', 'Parliamentary government and ministerial responsibility.', '议会政府与内阁责任制。'), g('B', 'Social laws from 1874; harsh colonial rule.', '1874年起之社会立法；严酷之殖民统治。')),
    CC(g('A', 'Philips, Shell and Rotterdam port.', '飞利浦、壳牌与鹿特丹港。'), g('C', 'Neutral and lightly armed.', '中立，军备薄弱。'), g('A', 'De Stijl, Mondrian, Huizinga.', '风格派、蒙德里安、赫伊津哈。'),
       g('A', 'Zuiderzee Works and Fokker aircraft.', '须德海工程与福克飞机。'), g('A', 'Stable parliamentary democracy with universal suffrage.', '普选之稳定议会民主。'), g('B', 'Pillarised welfare institutions.', '柱化之福利机构。')),
    CC(g('C', 'Occupation, plunder and the hunger winter.', '占领、掠夺与饥饿之冬。'), g('D', 'Defeated in five days; fought on from Britain and the Indies.', '五日即败；自英国与东印度继续作战。'), g('B', 'Underground press.', '地下报刊。'), TB,
       g('C', 'A government in London with no hold on the homeland.', '伦敦政府无力控制本土。'), g('D', 'About 102,000 Jews murdered; famine in 1944–1945.', '约10.2万犹太人遇害；1944—1945年饥荒。')),
    CC(g('A', 'Marshall aid, Rotterdam and natural gas (1959).', '马歇尔援助、鹿特丹与天然气（1959年）。'), g('C', 'Lost the war in Indonesia; a NATO member.', '印尼战争失利；北约成员。'), g('A', 'Cobra, Dutch design and broadcasting.', '眼镜蛇画派、荷兰设计与广播。'),
       g('A', 'Delta Works and Philips research.', '三角洲工程与飞利浦研究。'), g('A', 'Consensus democracy.', '协商民主。'), g('A', 'A comprehensive welfare state.', '全面之福利国家。')),
    CC(g('A', 'A leading trading and logistics economy (Rotterdam, Schiphol).', '领先之贸易与物流经济（鹿特丹、史基浦）。'), g('C', 'A small NATO force.', '规模较小之北约部队。'), g('A', 'World-renowned architecture and design.', '享誉世界之建筑与设计。'),
       g('A', 'ASML and high-tech agriculture.', '阿斯麦与高科技农业。'), g('A', 'High rule-of-law and democracy indicators.', '法治与民主指标居高。'), g('A', 'Human Development Index about 0.95.', '人类发展指数约0.95。'))]
RT[LU] = [
    CC(g('C', 'Agrarian; the Zollverein from 1842.', '以农业为主；1842年起加入关税同盟。'), MD, g('C', 'A small Francophone and German culture.', '小规模法语与德语文化。'), TC,
       g('C', 'Own constitution, but the king\'s coup of 1856.', '自有宪法，但国王1856年政变。'), SC),
    CC(g('B', 'Iron ore and the first steelworks.', '铁矿与最早之钢铁厂。'), MD, g('C', 'Provincial.', '地方性。'), TB, g('B', 'Neutral constitutional state.', '中立之立宪国家。'), SC),
    CC(g('B', 'ARBED (1911) and a major steel industry.', '阿尔贝德（1911年）与重要之钢铁工业。'), MD, g('C', 'Provincial.', '地方性。'), TB, g('B', 'Eyschen\'s long government; occupation 1914–1918.', '艾谢恩长期执政；1914—1918年被占。'),
       g('B', 'Early social insurance.', '早期社会保险。')),
    CC(g('B', 'Steel in union with Belgium.', '与比利时联盟之钢铁业。'), MD, g('C', 'Radio Luxembourg (1933).', '卢森堡广播电台（1933年）。'), TB, g('B', 'Parliamentary democracy after 1919.', '1919年后之议会民主。'), g('B', 'Social legislation.', '社会立法。')),
    CC(g('A', 'Steel and the European institutions.', '钢铁业与欧洲机构。'), g('D', 'A small army in NATO.', 'NATO中之小型军队。'), g('B', 'European schools and broadcasting.', '欧洲学校与广播。'), TB,
       g('A', 'Stable democracy and a founder of Europe.', '稳定之民主，欧洲之创始国。'), g('A', 'A generous welfare state.', '慷慨之福利国家。')),
    CC(g('A', 'Europe\'s leading investment-fund centre; highest income per head.', '欧洲首要之投资基金中心；人均收入最高。'), g('D', 'A small army in NATO.', 'NATO中之小型军队。'), g('B', 'A multilingual cultural scene.', '多语言之文化氛围。'), TB,
       g('A', 'Stable democracy, host of EU institutions.', '稳定之民主，欧盟机构所在。'), g('A', 'High wages and social protection.', '高工资与社会保障。'))]
RT[BE] = [
    CC(g('A', 'The first industrialised country of the Continent.', '欧陆第一个工业化国家。'), g('C', 'A small army; guaranteed neutrality.', '军队弱小；中立受保障。'), g('B', 'Romantic painting and the universities.', '浪漫主义绘画与大学。'),
       g('A', 'The first Continental railway (1835) and Cockerill\'s works.', '欧陆第一条铁路（1835年）与科克里尔工厂。'), g('B', 'A liberal constitution, narrow franchise.', '自由主义宪法，选举权狭窄。'), g('C', 'Flemish famine of the 1840s; child labour.', '1840年代弗拉芒饥荒；童工。')),
    CC(g('A', 'Coal, steel and Antwerp.', '煤、钢与安特卫普。'), g('C', 'Neutral and lightly armed.', '中立，军备薄弱。'), g('A', 'Art Nouveau (Horta) and Ensor.', '新艺术运动（奥尔塔）与恩索尔。'), g('A', 'Solvay process and engineering.', '索尔维法与工程。'),
       g('B', 'Parliamentary monarchy; plural voting from 1893.', '议会君主制；1893年起复数投票。'), g('C', 'Low wages; strikes of 1886.', '低工资；1886年罢工。')),
    CC(g('A', 'Industry and the Congo\'s resources.', '工业与刚果资源。'), g('B', 'Held the Yser front for four years.', '坚守伊瑟河前线四年。'), g('A', 'Maeterlinck\'s Nobel Prize (1911).', '梅特林克获诺贝尔奖（1911年）。'), g('A', 'Industrial engineering.', '工业工程。'),
       g('B', 'Government at Sainte-Adresse in exile.', '流亡于圣阿德雷斯之政府。'), g('C', 'Occupation, deportations and the Congo\'s forced labour.', '占领、驱逐与刚果强迫劳动。')),
    CC(g('A', 'Reconstruction and the Congo\'s mines.', '重建与刚果矿业。'), g('C', 'Small army; neutral from 1936.', '军队弱小；1936年起中立。'), g('A', 'Magritte and surrealism.', '马格利特与超现实主义。'), g('A', 'Chemical and electrical industries.', '化学与电气工业。'),
       g('B', 'Universal male suffrage; frequent cabinet crises.', '男子普选；内阁危机频繁。'), g('B', 'Social insurance laws.', '社会保险立法。')),
    CC(g('C', 'Occupation and requisitions.', '占领与征用。'), g('D', 'Capitulated in 18 days.', '十八日即投降。'), g('B', 'Underground culture.', '地下文化。'), TB, g('C', 'Government in London, king a prisoner.', '政府在伦敦，国王被囚。'),
       g('D', 'About 25,000 Jews deported; forced labour.', '约2.5万犹太人被驱逐；强迫劳动。')),
    CC(g('A', 'Postwar boom and Congo uranium.', '战后繁荣与刚果铀矿。'), g('C', 'NATO member.', '北约成员。'), g('B', 'Hergé and comics.', '埃尔热与漫画。'), g('A', 'Nuclear research and industry.', '核研究与工业。'),
       g('B', 'The Royal Question divided the country.', '国王问题使国家分裂。'), g('B', 'Social security (1944).', '社会保障（1944年）。')),
    CC(g('A', 'Ports, chemicals and the European capital.', '港口、化工与欧洲首都。'), g('C', 'NATO member.', '北约成员。'), g('B', 'Comics and cinema.', '漫画与电影。'), g('A', 'Advanced industry.', '先进工业。'),
       g('B', 'Language conflicts and state reforms.', '语言冲突与国家改革。'), g('A', 'A comprehensive welfare state.', '全面之福利国家。')),
    CC(g('A', 'A rich services, logistics and pharmaceutical economy.', '富裕之服务、物流与制药经济。'), g('C', 'NATO member.', '北约成员。'), g('B', 'Comics, design and festivals.', '漫画、设计与节庆。'), g('A', 'Pharmaceutical research.', '制药研究。'),
       g('B', 'Complex federalism and long formations.', '复杂之联邦制与漫长之组阁。'), g('A', 'Human Development Index about 0.94.', '人类发展指数约0.94。'))]
RT[MO] = [
    CC(g('B', 'The casino and tourism created a rich principality.', '赌场与旅游造就富裕之亲王国。'), MD, g('B', 'Albert I\'s oceanography and the opera.', '阿尔贝一世之海洋学与歌剧。'), TC,
       g('C', 'Absolute rule of the prince.', '亲王之专制统治。'), SC),
    CC(g('B', 'Tourism and the Grand Prix (1929).', '旅游与大奖赛（1929年）。'), MD, g('B', 'The Ballets Russes (from 1911).', '俄罗斯芭蕾舞团（1911年起）。'), TC,
       g('C', 'Constitution, but French tutelage and occupation.', '有宪法，但受法国监护与占领。'), g('B', 'Prosperous and stable.', '富裕稳定。')),
    CC(g('A', 'A financial and tourist centre with very high income per head.', '人均收入极高之金融与旅游中心。'), MD, g('B', 'Festivals and the Princess Grace foundation.', '节庆与格蕾丝王妃基金会。'), TC,
       g('B', 'The constitution of 1962.', '1962年宪法。'), g('A', 'Very high living standards.', '生活水平极高。')),
    CC(g('A', 'Finance, luxury tourism and property.', '金融、奢华旅游与房地产。'), MD, g('B', 'Cultural institutions and sport.', '文化机构与体育。'), TC,
       g('B', 'Stable constitutional monarchy.', '稳定之君主立宪制。'), g('A', 'Very high living standards.', '生活水平极高。'))]
RSRC = {BUR: W + ';' + B_PHB, LMO: W + ';' + WS_MON, DR: W + ';' + TAC_NL, BAT: W, NL: W + ';' + ARCH_NL, LU: W + ';' + B_LUX, BE: W, MO: W}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in NEWP + LEG:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
anc = next(r for r in d.t['ratings'] if r['scope_id'] == 'P00812-02')
assert [anc[k] for k in ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')] == list('SAAAAB'), anc   # the rubric anchor's grades (rubric §5 no. 22)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid in NEWP + LEG:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('new polities:', NEWP)
print('phases:', {p: [x['phase_id'] for x in sorted(d.phases(p), key=lambda q: int(q['start']))] for p in NEWP + LEG})
print('records:', XR, 'administrations:', AD, 'union:', U_NS, 'events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS))
