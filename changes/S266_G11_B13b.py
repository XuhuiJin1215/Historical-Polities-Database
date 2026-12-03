"""S266 — S3-G11-B13b: the feudal principalities of Imperial Italy and Savoy (standards v1.58; S250 screening R1 b, batch plan B13;
B13 split into B13a/B13b by Xuhui on 2026-11-23, and B13b split again into B13b (this batch) and B13c (the signorie: the Este, Urbino,
Mantua, Bologna, Perugia, Rimini) by Xuhui on 2026-11-23 because B13b came to about 65–70 phases and 220–250 ruler rows).
Treats the County and Duchy of Savoy (P00702, extended back from 1416 to 1003; screening C062, the G10 hand-over) and adds, by the F3
tests of R1 b, the March of Montferrat (C060), the Patria del Friuli (C068) and the March of Tuscany under Matilda of Canossa (C069).
Every legacy ruler row checked against enwiki ("Counts and dukes of Savoy") and WorldStatesmen ("Italian States" P–V: Savoy; A–N:
Montferrat); the patriarchs from itwiki ("Patriarchi di Aquileia") with the Catholic Encyclopedia; re-phasing, dated attributes, codes,
per-phase measures, events, the flag check, relations, a personal union re-cut at a gap, administrations (W10), records, crosswalk
(Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S266). Report notes/sessions/2026-11-23-S266-G11-B13b.md. Template: changes/S265_G11_B13a.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Savoy's start: 'a' 1003, when Rudolph III made Humbert the White-Handed a count (as the Burgundian counts of Provence c. 961, the
     Free County 982 and the Dauphiné c. 1030 are counted under the last kings of Burgundy, S240) | 'b' 1032 (Humbert's fealty to Conrad II
     and the grant of Maurienne).
  D2 Savoy 1798–1814: 'a' a gap (Charles Emmanuel IV gave up the mainland on 9 December 1798; the house kept only the Kingdom of Sardinia,
     P00870, a separate realm of the personal union; the mainland was annexed to France until 1814) | 'b' no gap (the legacy reading: the
     court on Sardinia continued the Savoyard states).
  D3 Montferrat's start: 'a' c. 1100, when Rainier first held the March of Montferrat as a territorial principality of many towns and
     lesser Aleramic lords, well beyond any city's contado (the S265 D1 a reading) | 'b' 1253 (Conrad IV's grant of the commune of Casale).
  D4 Montferrat's end: 'a' 1533 (the Palaiologi extinct, the march sequestered by Charles V; the Gonzaga Montferrat of 1536–1708 recorded
     `defer` to B13c with Mantua) | 'b' 1708 with a gap 1533–1536 and a personal union with Mantua from 1536 (the union row in B13c).
  D5 The Patria del Friuli and V1: 'a' a polity 1077–1420: the patriarch's appointment by the chapter, the emperor and the pope is the
     see's own succession (as the electors, S230), governing through the Friulian parliament | 'b' recorded `i5_v1` (patriarchs installed
     from outside, by emperors to 1251 and by popes after).
  D6 The March of Tuscany under Matilda (1076–1115): 'a' a polity: she held Tuscany and the Canossa lands of Emilia and Lombardy and made
     war on Henry IV for seventeen years (F3; V3) | 'b' recorded `i1` (the march a royal office, her war a rebellion inside the kingdom).

Run from the repo root:  python changes/S266_G11_B13b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S266')
DATE = '2026-11-23'
W, IT, CLIO = 'enwiki', 'itwiki', 'cliopatria'
SE = 'reg.south_europe'
SAV, SAR, HRE, FRA, FR1, VEN = 'P00702', 'P00870', 'P00338', 'P00339', 'P00904', 'P00297'
TAG = ('S3-G11-B13b (S266): ', 'S3-G11-B13b（S266）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, RIV = 'monarch', 'regent', 'rival_claimant'
CNT, DUKE, RG = 'title.count_bojue', 'title.duke_gongjue', 'title.regent_shezheng'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    WS_S=('ws_italy2_b13b', 'WorldStatesmen.org, "Italian States" (P–V), the Sardinia-Piedmont, Piedmont and Savoy sections (chronology and rulers) (read in the built-in browser, S266)',
          'https://www.worldstatesmen.org/Italy_states2.htm',
          'Savoy: 1003 Aosta given to Humbert; 1032 Maurienne; 1045/1046 Otto marries Adelaide of Turin; 24 Nov 1310 (diploma 11 Jun 1313) princes of the Empire; 28 Sep 1388 Nice; '
          '1401 Genevois; 19 Feb 1416 duchy; 11 Dec 1418 Piedmont; 27 Mar 1536 – 3 Jul 1559 Savoy and 1 Apr 1536 – 7 Feb 1563 Piedmont occupied by France; 8 Aug 1720 Sardinia; '
          '21 Sep 1792 Savoy occupied, 27 Nov 1792 annexed; 12 Dec 1798 Piedmontese Republic; 28 May 1799 – 23 Jun 1800 the monarchy restored under Austro-Russian occupation; '
          '25 Apr / 30 May 1814 restored; 30 Nov 1847 the duchy incorporated in the Kingdom of Sardinia. Counts with days (Humbert I 1003 – 19 Jul 1047; Amadeus I 1047–1051; Otto '
          '1051 – 1 Mar 1060; Peter I 1060 – 9 Jul 1078; Adelaide regent 1080–1091 …; Amadeus VIII 1391–1416) and dukes; regents (Thomas II 1253–1259, Louis of Vaud and Amadeus of '
          'Geneva 1343–1348, Bonne of Bourbon 1391–1397, Louis locumtenens 1434–1440, Yolande 1471–1478, Blanche 1490–1496, Christine 1637–1648, Marie Jeanne 1675–1684). Venice: '
          '13 Jul 1420 the duchy of Friuli and Cadore, part of the Aquileia patriarchate, annexed.'),
    WS_M=('ws_italy_b13b', 'WorldStatesmen.org, "Italian States" (A–N), the Montferrat section (chronology and margraves) (read in the built-in browser, S266)',
          'https://www.worldstatesmen.org/Italy_states.htm',
          'Montferrat: 23 Mar 967 Marca Aleramica created; capital Moncalvo to 1306, Chivasso 1306–1435, Casale; 16 Sep 1306 – 30 Apr 1533 the Paleologo dynasty; May 1533 – 5 Jan 1536 '
          'sequestered by the imperial government (captain Alvaro de Luna); 1536 the Gonzaga, fully incorporated into Mantua on Margherita\'s death (28 Dec 1566); 1575 duchy; 1631 a third '
          'to Savoy; 5 Jul 1708 the rest to Savoy; 1730 the Senate abolished. Margraves 1306–1533 with days; regents Otto of Brunswick (1372–1376), Maria of Serbia (1494–1495), '
          'Costantino Arianiti (1495–1504), Anne of Alençon (1518–1530).'),
    BR_S=('britannica_savoy_b13b', 'Encyclopaedia Britannica, "Humbert I" and "House of Savoy"; Flags of the World, "Duchy of Savoy" and "Savoy" (crwflags.com) (read through search extracts, S266)',
          'https://www.britannica.com/biography/Humbert-I',
          'Britannica: Humbert I the Whitehanded (d. c. 1048), founder of the house of Savoy, rewarded by Conrad II with lands that gave him the Alpine passes; named count of Maurienne. '
          'FOTW: the flag of Savoy, red with a white cross, is a banner of the arms (gules a cross argent), used since the Middle Ages; FERT added in the 18th century at sea.'),
    CE_A=('catholic_encyclopedia_aquileia', 'Catholic Encyclopedia (1907), "Aquileia" (T. J. Shahan; newadvent.org and en.wikisource); encyclopedia.com "Aquileia" (read through search extracts, S266)',
          'https://www.newadvent.org/cathen/01661c.htm',
          'In 1077 Henry IV granted suzerainty to Patriarch Sigehard as count of Friuli and Istria; the patriarch\'s temporal authority constantly disputed by the territorial nobility; '
          'when Louis of Teck (1412–1439) compromised himself in the war between Hungary and Venice, Venice seized all the lands the Empire had given the patriarchate; the loss acquiesced '
          'in (1445) for 5,000 ducats a year.'),
    BR_M=('britannica_matilda', 'Encyclopaedia Britannica, "Matilda of Canossa"; Catholic Encyclopedia, "Matilda of Canossa" (read through search extracts, S266)',
          'https://www.britannica.com/biography/Matilda-of-Canossa',
          'Britannica: countess of Tuscany; after Henry IV\'s excommunication in 1080 she was intermittently at war with him until his death (1106), leading her troops in person; married '
          'Welf V (1089); made peace with Henry V in 1110 (1111 at Bianello). Catholic Encyclopedia: Henry\'s army defeated before Canossa (1092); her vassals made peace with the emperor while she continued the war.'),
    EB_MO=('eb9_montferrat', 'Encyclopaedia Britannica, Ninth Edition, "Monferrato" (en.wikisource), and encyclopedia.com "Montferrat" (read through search extracts, S266)',
           'https://en.wikisource.org/wiki/Encyclop%C3%A6dia_Britannica,_Ninth_Edition/Montferrat',
           'EB9: in 1305, on the extinction of the male line, the marquisate passed to Theodore Palaeologus through his mother, the empress Irene; the Palaeologi became extinct in 1533. '
           'Encyclopedia.com: a marquisate held by the Aleramo family, whose rulers played an important role in the Crusades; Casale the capital from 1435; Charles V gave Montferrat to the '
           'Gonzaga (1536) despite the claims of Savoy.'),
    LS=('enwiki_savoy_lists_b13b', 'English Wikipedia, "Counts and dukes of Savoy" (the table of rulers and regencies), "List of rulers of Montferrat", "Patria del Friuli", "March of Tuscany"; '
        'Italian Wikipedia, "Patriarchi di Aquileia", "Marchesato del Monferrato" (read through the APIs, S266)', 'https://en.wikipedia.org/wiki/Counts_and_dukes_of_Savoy',
        'Savoy: Humbert I 1003 – 19 Jul 1048; Amadeus I 1048–1052; Otto 1052–1057; Adelaide 1057 – 19 Dec 1091 (regent, then co-ruler); Peter I 1057–1078; regencies by reign. '
        'Patriarchs 1077–1420 with days (itwiki). Montferrat: Rainier c. 1100 – c. 1136, William V c. 1136–1191 and the later marquises.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC_S = ';'.join((W, LS, WS_S, BR_S))
SRC_M = ';'.join((W, IT, LS, WS_M, EB_MO))
SRC_F = ';'.join((W, IT, LS, CE_A, WS_S))
SRC_C = ';'.join((W, LS, BR_M))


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


# ------------------------------------------------------------------ 0. vocabulary (QIDs, coordinates and glottocodes from the English Wikipedia API, 2026-11-23)
def g_(x):
    return f'{float(x):g}'
for id_, en, zh, note_en, note_zh, g in [
        ('title.marquis_houjue', 'Marquis', '侯爵', 'A European margrave or marquis as ruler of a march (Montferrat)', '欧洲边区之侯爵或边疆伯作为统治者（蒙费拉托）', 'm'),
        ('title.margravine', 'Margravine', '女边疆伯', 'A woman ruling a march in her own right (Matilda of Tuscany)', '以本人名义统治边区之女性（托斯卡纳之玛蒂尔达）', 'f'),
        ('title.patriarch', 'Patriarch', '宗主教', 'The Patriarch of Aquileia as temporal prince of the Patria del Friuli (1077–1420)', '阿奎莱亚宗主教作为弗留利祖国之世俗君主（1077—1420年）', 'm')]:
    d.add_term('titles', id=id_, en=en, zh=zh, note_en=note_en, note_zh=note_zh, gender=g, source=W)
for id_, en, zh, iso, glot, q, nen, nzh in [
        ('lang.franco_provencal', 'Franco-Provençal', '法兰克-普罗旺斯语', 'frp', 'fran1269', 'Q15087', 'Arpitan, the spoken Romance language of Savoy, the Aosta Valley and Vaud', '阿尔皮坦语，萨伏依、奥斯塔谷与沃州之罗曼口语'),
        ('lang.piedmontese', 'Piedmontese', '皮埃蒙特语', 'pms', 'piem1238', 'Q15085', 'The Gallo-Italic Romance language of Piedmont and Montferrat', '皮埃蒙特与蒙费拉托之加洛—意大利罗曼语'),
        ('lang.friulian', 'Friulian', '弗留利语', 'fur', 'friu1240', 'Q33441', 'The Rhaeto-Romance language of Friuli', '弗留利之雷托—罗曼语')]:
    d.add_term('languages', id=id_, en=en, zh=zh, parent='lang.romance', level='language', iso639_3=iso, glottocode=glot, wikidata=q, note_en=nen, note_zh=nzh, source=W)
for id_, en, zh, nen, nzh, men, mzh, lat, lon, q in [
        ('place.chambery', 'Chambéry', '尚贝里', 'Seat of the counts and dukes of Savoy (1295–1563)', '萨伏依伯爵与公爵之驻地（1295—1563年）', 'Chambéry, Savoie', '萨瓦省尚贝里', '45.57', '5.9118', 'Q165090'),
        ('place.vercelli', 'Vercelli', '韦尔切利', 'Refuge of Charles III of Savoy during the French occupation (1536–1553)', '法国占领期间萨伏依之夏尔三世避居之所（1536—1553年）', 'Vercelli, Piedmont', '皮埃蒙特大区韦尔切利', '45.32555556', '8.42305556', 'Q5990'),
        ('place.moncalvo', 'Moncalvo', '蒙卡尔沃', 'Seat of the Aleramic marquises of Montferrat (to 1306)', '阿莱拉莫家族蒙费拉托侯爵之驻地（至1306年）', 'Moncalvo, Piedmont', '皮埃蒙特大区蒙卡尔沃', '45.05', '8.26666667', 'Q17827'),
        ('place.chivasso', 'Chivasso', '基瓦索', 'Seat of the Palaiologan marquises of Montferrat (1306–1435)', '帕里奥洛格斯家族蒙费拉托侯爵之驻地（1306—1435年）', 'Chivasso, Piedmont', '皮埃蒙特大区基瓦索', '45.18333333', '7.88333333', 'Q9275'),
        ('place.casale_monferrato', 'Casale Monferrato', '卡萨莱蒙费拉托', 'Capital of Montferrat from 1435', '1435年起蒙费拉托之首府', 'Casale Monferrato, Piedmont', '皮埃蒙特大区卡萨莱蒙费拉托', '45.13333333', '8.45', 'Q16333'),
        ('place.cividale', 'Cividale', '奇维达莱', 'Residence of the patriarchs of Aquileia (to 1238)', '阿奎莱亚宗主教之驻地（至1238年）', 'Cividale del Friuli, Friuli-Venezia Giulia', '弗留利-威尼斯朱利亚大区奇维达莱', '46.1', '13.43333333', 'Q53245'),
        ('place.udine', 'Udine', '乌迪内', 'Residence of the patriarchs and seat of the Patria del Friuli (1238–1420)', '宗主教驻地与弗留利祖国之所在（1238—1420年）', 'Udine, Friuli-Venezia Giulia', '弗留利-威尼斯朱利亚大区乌迪内', '46.06666667', '13.23333333', 'Q2790'),
        ('place.canossa', 'Canossa', '卡诺莎', 'Castle of the house of Canossa, Matilda\'s chief stronghold', '卡诺莎家族之城堡，玛蒂尔达之主要据点', 'Canossa Castle, Emilia-Romagna', '艾米利亚-罗马涅大区卡诺莎城堡', '44.576', '10.456', 'Q1033649')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country='ITA' if id_ != 'place.chambery' else 'FRA', lat=g_(lat), lon=g_(lon), wikidata=q, source=W)
d.set_term('places', 'place.turin', lat=g_('45.07916667'), lon=g_('7.67611111'), wikidata='Q495', source=W, reason='coordinates and QID from the enwiki API (S266)')

# ------------------------------------------------------------------ 1. Savoy: span 1003 (D1 a) with a gap 1798–1814 (D2 a)
d.set_polity(SAV, source=SRC_S, enwiki='Duchy of Savoy', wikidata='Q426025', founder_en='Humbert I', founder_zh='翁贝托一世', present_day_codes='ITA;FRA;CHE')
d.set_span(SAV, 1, start=1003, source=SRC_S)
d.add_gap(SAV, last_year=1798, resume_year=1814, source=SRC_S,
          reason_en='Charles Emmanuel IV gave up the mainland (9 December 1798) and kept only the Kingdom of Sardinia; Savoy and Nice (1792) and Piedmont (1798, annexed 1802) were French until 1814 (D2 a)')
SPS = sorted(d.spans(SAV), key=lambda s: int(s['start']))
assert [(s['start'], s['end']) for s in SPS] == [('1003', '1798'), ('1814', '1847')], [(s['start'], s['end']) for s in SPS]
d.set_span(SAV, 1, start_precision=X, end_precision=X, certainty=PR, source=SRC_S,
           note_en=TAG[0] + 'The Savoyard state, counted from 1003, when Rudolph III, the last king of Burgundy, made Humbert the White-Handed a count (enwiki "County of Savoy"; '
           'WorldStatesmen: Aosta given to Humbert, 1003), as the Burgundian counts of Provence, the Free County and the Dauphiné are counted under the last kings (S240; D1 a; '
           'D1 b: 1032, Humbert\'s fealty to Conrad II and the grant of Maurienne). Imperial Burgundy is tested singly (S239 R3 b): the counts held Maurienne, Savoy, Aosta and Chablais '
           'with their own wars, the March of Turin through Adelaide (1046–1091), Vaud (1218), Nice (1388), Geneva (1401) and Piedmont (1418). The duchy (1416) and the royal titles of '
           'Sicily (1713) and Sardinia (1720) are elevations (v1.19); the Kingdom of Sardinia (P00870) is a separate realm of the personal union. The French occupation of 1536–1559 '
           'took Savoy and most of Piedmont but left Charles III Nice, Aosta and Vercelli: capital lost, territory held (§3.3a). The span breaks when Charles Emmanuel IV gave up the mainland '
           'to the French (9 December 1798; D2 a). The certainty is probable because the start rests on the comital title alone.',
           note_zh=TAG[1] + '萨伏依国家，自1003年起算，是年勃艮第末代国王鲁道夫三世立“白手”翁贝托为伯爵（英文维基“萨伏依伯国”；WorldStatesmen：1003年奥斯塔授予翁贝托），'
           '与普罗旺斯、自由伯国及多菲内之勃艮第伯爵于末代国王治下起算相同（S240；D1 a；D1 b：1032年，翁贝托向康拉德二世宣誓效忠并受封莫里耶讷）。帝国勃艮第单独检验（S239 R3 b）：'
           '诸伯爵据有莫里耶讷、萨伏依、奥斯塔与沙布莱并自行作战，经阿德莱德据有都灵边区（1046—1091年），继得沃州（1218年）、尼斯（1388年）、日内瓦（1401年）与皮埃蒙特（1418年）。'
           '公国（1416年）及西西里（1713年）与撒丁（1720年）之王号均为晋封（v1.19）；撒丁王国（P00870）为共主邦联之另一王国。1536—1559年法国占领萨伏依与皮埃蒙特大部，'
           '但夏尔三世仍保有尼斯、奥斯塔与韦尔切利：失首都而保有领土（§3.3a）。1798年12月9日卡洛·埃马努埃莱四世将大陆交予法国时中断（D2 a）。因起点仅凭伯爵头衔，确定性为probable。')
d.set_span(SAV, 2, start_precision=X, end_precision=X, certainty=C, source=SRC_S,
           note_en='After a gap (1798–1814: the mainland under France, Savoy and Nice annexed in 1792 and Piedmont in 1802; the house held only the Kingdom of Sardinia; D2 a), Victor '
           'Emmanuel I returned to Turin (20 May 1814; §3.3: the same house and realms, sixteen years); the Congress of Vienna added the Republic of Genoa (1815). Ends with the Perfect '
           'Fusion (29 November 1847), which merged the mainland states and Sardinia into the unitary Kingdom of Sardinia (P00870).',
           note_zh='经中断（1798—1814年：大陆归法国，萨伏依与尼斯于1792年、皮埃蒙特于1802年并入法国；王室仅保有撒丁王国；D2 a）后，维托里奥·埃马努埃莱一世返回都灵（1814年5月20日；'
           '§3.3：同一王室与诸领地，十六年）；维也纳会议增予热那亚共和国（1815年）。1847年11月29日“完全融合”将大陆诸邦与撒丁合为单一之撒丁王国（P00870）而止。')

# the personal union with Sardinia (U0012, 1720–1847) re-cut at the gap; relations
for r in d.t['union_members']:
    if r['union_id'] == 'U0012' and r['polity_id'] == SAV:
        assert (r['start'], r['end']) == ('1720', '1847'), (r['start'], r['end'])
        r['end'], r['source'] = '1798', SRC_S
        r['note_en'] = 'To Charles Emmanuel IV\'s surrender of the mainland (December 1798; D2 a)'
        r['note_zh'] = '至卡洛·埃马努埃莱四世交出大陆（1798年12月；D2 a）'
d._touch('union_members')
d._note('set_union_member', 'U0012;P00702', 'end 1847 -> 1798 (the gap 1798–1814, D2 a)', SRC_S)
d.add_union_member('U0012', SAV, 1814, 1847, note_en='From the restoration (May 1814) to the Perfect Fusion (1847)', note_zh='自复辟（1814年5月）至“完全融合”（1847年）', source=SRC_S)
d.delete_relation(SAV, HRE, 'member_of', '1416', reason='re-dated: princes of the Empire from 1310/1313 (WorldStatesmen)', source=SRC_S)
d.add_relation(SAV, HRE, 'member_of', start='1313', end='1796', certainty=PR, source=SRC_S,
               note_en='Princes of the Empire from Henry VII\'s grant (24 November 1310, diploma 11 June 1313), a seat in the Council of Princes; Savoy ceded to France (Treaty of Paris, 1796)',
               note_zh='自亨利七世之授予（1310年11月24日，1313年6月11日诏书）为帝国诸侯，于诸侯院有席位；萨伏依割让法国（1796年巴黎条约）')
d.add_relation(SAV, SAR, 'merged_into', start='1847', certainty=C, source=SRC_S,
               note_en='The Perfect Fusion (29 November 1847) merged the mainland states into the unitary Kingdom of Sardinia', note_zh='“完全融合”（1847年11月29日）将大陆诸邦并入单一之撒丁王国')

# ------------------------------------------------------------------ 1b. adds (screening C069, C068, C060), in era order
CAN = d.add_polity(fields=dict(name_en='March of Tuscany', name_zh='托斯卡纳侯国', region_id=SE, present_day_codes='ITA', evidence_tier='A',
                               founder_en='Matilda of Tuscany', founder_zh='卡诺莎的玛蒂尔达', wikidata='Q1867844', enwiki='March of Tuscany',
                               note_en='Counted only for Matilda\'s sole rule (1076–1115, D6 a); the march under the royal and imperial margraves before and after is recorded (i1). enwiki "March of Tuscany" covers 812–1197.',
                               note_zh='仅计玛蒂尔达独治时期（1076—1115年，D6 a）；此前此后王室与帝国所任边疆伯治下之边区另行记录（i1）。英文维基“托斯卡纳侯国”涵盖812—1197年。'),
                   spans=[dict(start=1076, end=1115, start_precision=X, end_precision=X, certainty=PR, source=SRC_C,
                               note_en=TAG[0] + 'Added (screening C069, D6 a): the March of Tuscany and the allodial lands of the house of Canossa in Emilia and Lombardy under Matilda, '
                               'counted from her mother Beatrice\'s death (18 April 1076), from which she ruled alone. She sided with Gregory VII, made war on Henry IV from 1080 to 1097 '
                               '(Volta Mantovana 1080, the relief of Canossa 1092), married Welf V (1089) and kept her lands when her vassals made peace with the emperor: F3 (a march '
                               'far beyond any contado), V3 (her own war and alliances; Britannica). Reconciled with Henry V, who named her imperial vicar in Liguria (1111). Ends with her death '
                               '(24 July 1115); Henry V took the march and the communes of Tuscany rose. Evidence tier A. Nominal start: 1027 (Boniface of Canossa granted the march).',
                               note_zh=TAG[1] + '新增（筛选C069，D6 a）：玛蒂尔达治下之托斯卡纳边区及卡诺莎家族于艾米利亚与伦巴第之自主地，自其母贝阿特丽丝卒（1076年4月18日）、其独治之时起算。'
                               '彼站在格列高利七世一方，1080—1097年与亨利四世交战（1080年沃尔塔曼托瓦纳，1092年卡诺莎解围），嫁韦尔夫五世（1089年），其封臣与皇帝言和时仍保有其领地：'
                               'F3（远超任何城市周边之边区），V3（自行作战与结盟；不列颠百科）。与亨利五世和解，受任利古里亚帝国代理人（1111年）。1115年7月24日其卒而止；'
                               '亨利五世取边区，托斯卡纳诸公社兴起。证据等级A。名义起始：1027年（卡诺莎之博尼法乔受封边区）。')],
                   phases=[P(1076, 1097, 'Matilda and the war with Henry IV', '玛蒂尔达与对亨利四世之战',
                             'From Beatrice\'s death (1076): the walk to Canossa (1077), the war with Henry IV from his second excommunication (1080), Sorbara (1084), the marriage to Welf V (1089), the defeat of the imperial army before Canossa (1092), until Henry IV left Italy (1097).',
                             '自贝阿特丽丝卒（1076年）起：卡诺莎之行（1077年），亨利四世第二次被绝罚后之战争（1080年），索尔巴拉（1084年），嫁韦尔夫五世（1089年），帝国军败于卡诺莎城下（1092年），至亨利四世离开意大利（1097年）止。'),
                           P(1097, 1115, 'The restored march', '恢复之边区',
                             'From Henry IV\'s withdrawal (1097; Ph3: the war ended): Matilda recovered Mantua, Ferrara and Prato, reconciled with Henry V and became his vicar (1111), until her death (1115).',
                             '自亨利四世撤离（1097年；Ph3：战事结束）起：玛蒂尔达收复曼托瓦、费拉拉与普拉托，与亨利五世和解并为其代理人（1111年），至其卒（1115年）止。')],
                   ratings={}, source=SRC_C, reason_en='S266: the March of Tuscany under Matilda (1076–1115), screening C069, D6 a')
FRI = d.add_polity(fields=dict(name_en='Patria del Friuli', name_zh='弗留利祖国', region_id=SE, present_day_codes='ITA;SVN;HRV', evidence_tier='A',
                               founder_en='Sieghard of Beilstein', founder_zh='贝尔施泰因的西格哈德', wikidata='Q23731257', enwiki='Patria del Friuli'),
                   spans=[dict(start=1077, end=1420, start_precision=X, end_precision=X, certainty=C, source=SRC_F,
                               note_en=TAG[0] + 'Added (screening C068, D5 a): the temporal state of the patriarchs of Aquileia, counted from Henry IV\'s grant of the county of Friuli to Patriarch '
                               'Sieghard at Pavia (3 April 1077; Catholic Encyclopedia), with the nominal marches of Carniola and Istria; Istria regained in 1209. The patriarchs, chosen by the chapter, '
                               'the emperor and from 1251 mostly by the popes, governed with the Friulian parliament (constitution of 1355) and made their own wars and treaties with Venice, Görz, Padua and '
                               'Hungary (F3: a principality well beyond any contado; V1 read as the see\'s own succession, as the electors, S230; D5 a). Ends when Venice took Udine (7 June 1420) and '
                               'secularised the patriarch\'s lands (7 July 1420; WorldStatesmen: the duchy of Friuli annexed 13 July 1420).',
                               note_zh=TAG[1] + '新增（筛选C068，D5 a）：阿奎莱亚宗主教之世俗国家，自亨利四世于帕维亚以弗留利伯国授予宗主教西格哈德（1077年4月3日；天主教百科）起算，并有名义上之卡尼奥拉与伊斯特拉两边区；'
                               '1209年复得伊斯特拉。宗主教由圣职团、皇帝及1251年后多由教宗选任，与弗留利议会共治（1355年宪章），自行与威尼斯、戈里齐亚、帕多瓦及匈牙利交战缔约（F3：远超任何城市周边之公国；'
                               'V1视为教区自身之继承，如选侯，S230；D5 a）。威尼斯取乌迪内（1420年6月7日）并将宗主教之领地世俗化（1420年7月7日；WorldStatesmen：1420年7月13日并吞弗留利公国）而止。')],
                   phases=[P(1077, 1122, 'The patriarchs of the Investiture Contest', '叙任权之争时期之宗主教',
                             'From the grant of the county (1077): Henry IV\'s patriarchs Henry, Frederick and Ulrich of Eppenstein, loyal to the Salians against the reform papacy and the dukes of Carinthia, until the Concordat of Worms (1122).',
                             '自授予伯国（1077年）起：亨利四世所立之宗主教亨利、腓特烈与埃彭施泰因的乌尔里希，忠于萨利安王朝，对抗改革派教廷与卡林西亚公爵，至沃尔姆斯宗教协定（1122年）止。'),
                           P(1122, 1204, 'From Worms to Wolfger', '自沃尔姆斯至沃尔夫格',
                             'From the Concordat of Worms (1122; Ph3: canonical election): Pilgrim I, Ulrich II\'s settlement with Grado (1180), Godfrey\'s coronation of Henry VI as king of Italy (1186) and the Görz advocates, until Wolfger of Erla (1204).',
                             '自沃尔姆斯宗教协定（1122年；Ph3：依教规选举）起：皮尔格林一世，乌尔里希二世与格拉多之和解（1180年），戈弗雷为亨利六世加冕意大利国王（1186年）及戈里齐亚之护教伯，至埃尔拉的沃尔夫格（1204年）止。'),
                           P(1204, 1251, 'Wolfger and Berthold', '沃尔夫格与贝特霍尔德',
                             'From Wolfger of Erla (1204; Ph3: a reign of its own): Istria regained (1209), Berthold of Andechs-Merania, roads and trade, the residence moved to Udine (1238) and the first assemblies of the estates, until Berthold\'s death (1251).',
                             '自埃尔拉的沃尔夫格（1204年；Ph3：自成时代之统治）起：复得伊斯特拉（1209年），安德克斯-梅拉尼亚的贝特霍尔德，道路与贸易，驻地移至乌迪内（1238年）及首批等级会议，至贝特霍尔德卒（1251年）止。'),
                           P(1251, 1334, 'The Guelph patriarchs and the della Torre', '归尔甫派宗主教与德拉托雷家族',
                             'From Gregory of Montelongo (1251; Ph3: papal choice of the patriarchs): wars with Görz and Ottokar II\'s grip (1269–1273), Raymond della Torre, the Istrian coast lost to Venice (1291), the parliament regularised, until Bertrand\'s accession (1334).',
                             '自蒙泰隆戈的格雷戈里奥（1251年；Ph3：宗主教改由教宗选任）起：与戈里齐亚之战及奥托卡二世之控制（1269—1273年），雷蒙多·德拉托雷，伊斯特拉沿海失于威尼斯（1291年），议会制度化，至贝特朗即位（1334年）止。'),
                           P(1334, 1350, 'Bertrand of Saint-Geniès', '圣热尼耶斯的贝特朗',
                             'From Bertrand\'s accession (1334; Ph3: a reign historiography treats as an era): the recovery of the patriarchal state, the wars with Görz and the Friulian nobles, until his murder (1350).',
                             '自贝特朗即位（1334年；Ph3：史学视为一时代之统治）起：宗主教国之复兴，与戈里齐亚及弗留利贵族之战，至其被杀（1350年）止。'),
                           P(1350, 1381, 'The Luxembourg patriarchs and the constitution', '卢森堡系宗主教与宪章',
                             'From Bertrand\'s murder (1350; Ph3): Nicholas of Luxembourg\'s punishment of the plotters, the Constitutiones Patriae Foriiulii (1355), Ludovico della Torre and Marquard of Randeck, the War of Chioggia, until Marquard\'s death (1381).',
                             '自贝特朗被杀（1350年；Ph3）起：卢森堡的尼古拉惩治谋逆者，《弗留利祖国宪章》（1355年），卢多维科·德拉托雷与兰德克的马夸德，基奥贾战争，至马夸德卒（1381年）止。'),
                           P(1381, 1420, 'Civil wars and the Venetian conquest', '内战与威尼斯之征服',
                             'From Marquard\'s death (1381; Ph3: a civil war that suspended normal government): the war over Philip of Alençon, the rivalry of Udine and Cividale, the papal schism, Louis of Teck and Sigismund, until the Venetian conquest (1418–1420).',
                             '自马夸德卒（1381年；Ph3：中断正常统治之内战）起：围绕阿朗松的菲利普之战，乌迪内与奇维达莱之争，教会大分裂，泰克的路德维希与西吉斯蒙德，至威尼斯征服（1418—1420年）止。')],
                   ratings={}, source=SRC_F, reason_en='S266: the Patria del Friuli (1077–1420), screening C068, D5 a')
MOF = d.add_polity(fields=dict(name_en='March of Montferrat', name_zh='蒙费拉托侯国', region_id=SE, present_day_codes='ITA', evidence_tier='A',
                               founder_en='Rainier', founder_zh='拉涅里', wikidata='Q10985042', enwiki='March of Montferrat'),
                   spans=[dict(start=1100, end=1533, start_precision=CI, end_precision=X, certainty=PR, source=SRC_M,
                               note_en=TAG[0] + 'Added (screening C060, D3 a): the March of Montferrat, counted from about 1100, when the Aleramic march held in common was divided and Rainier became '
                               'the first marquis of Montferrat (itwiki): a territorial principality of many towns and lesser Aleramic lords between the Po and the Tanaro, well beyond any city\'s contado '
                               '(S250 R1 b, F3, the S265 D1 a reading; D3 b: 1253, Conrad IV\'s grant of the commune of Casale). William VII was lord or captain of Vercelli, Alessandria, Tortona, Pavia '
                               'and Milan (1264–1290); the Palaiologi inherited through Yolande-Irene (1306; EB9). Ends with the death of John George (30 April 1533), the last Palaiologos; Charles V '
                               'sequestered the march and gave it to the Gonzaga of Mantua (1536), tested in B13c (D4 a). Nominal start: 967 (Otto I\'s creation of the Aleramic march).',
                               note_zh=TAG[1] + '新增（筛选C060，D3 a）：蒙费拉托侯国，自约1100年起算，是年共有之阿莱拉莫边区分割，拉涅里成为首位蒙费拉托侯爵（意大利文维基）：位于波河与塔纳罗河之间、'
                               '辖诸多城镇与阿莱拉莫家族小领主之领土公国，远超任何城市之周边（S250 R1 b，F3，依S265 D1 a之解读；D3 b：1253年，康拉德四世授予卡萨莱公社）。威廉七世为韦尔切利、亚历山德里亚、'
                               '托尔托纳、帕维亚与米兰之领主或长官（1264—1290年）；帕里奥洛格斯家族经约兰达-伊琳娜继承（1306年；大英百科第九版）。1533年4月30日末代帕里奥洛格斯约翰·乔治卒而止；'
                               '查理五世扣管该边区并于1536年授予曼托瓦之贡扎加家族，于B13c检验（D4 a）。名义起始：967年（奥托一世设阿莱拉莫边区）。')],
                   phases=[P(1100, 1191, 'Rainier and William V', '拉涅里与威廉五世',
                             'From the division of the Aleramic march (c. 1100): Rainier, William V\'s marriage to Judith of Babenberg and alliance with Frederick I, the wars with Asti and the Lombard League (Alessandria founded 1168), his sons in the Crusader states, until his death (1191).',
                             '自阿莱拉莫边区分割（约1100年）起：拉涅里，威廉五世娶巴本贝格的尤迪特并与腓特烈一世结盟，与阿斯蒂及伦巴第同盟之战（1168年建亚历山德里亚），其诸子在十字军国家，至其卒（1191年）止。'),
                           P(1191, 1253, 'The crusading marquises', '十字军侯爵',
                             'From Conrad\'s succession (1191): Boniface I, leader of the Fourth Crusade and king of Thessalonica (1204), William VI\'s failed expedition (1225), Boniface II\'s wars with Asti and Alessandria, until the grant of Casale (1253).',
                             '自康拉德继位（1191年）起：第四次十字军统帅、塞萨洛尼基国王卜尼法斯一世（1204年），威廉六世远征失败（1225年），卜尼法斯二世与阿斯蒂及亚历山德里亚之战，至授予卡萨莱（1253年）止。'),
                           P(1253, 1292, 'William VII the Great Marquis', '“大侯爵”威廉七世',
                             'From William VII\'s accession and the grant of Casale (1253; Ph3): the war with Charles of Anjou and Roccavione (1275), lord and captain of the Ghibelline cities and of Milan (1278–1282), until his death in Alessandria\'s captivity (1292).',
                             '自威廉七世即位与授予卡萨莱（1253年；Ph3）起：与安茹之查理之战及罗卡维奥内（1275年），任吉伯林派诸城与米兰之领主及长官（1278—1282年），至其死于亚历山德里亚之囚禁（1292年）止。'),
                           P(1292, 1306, 'John I', '约翰一世',
                             'From John I\'s accession (1292): the war with Alessandria, the seizure of Asti (1303), his death without heirs (1305) and the partition by Saluzzo and the Angevins, until Theodore Palaiologos arrived (1306).',
                             '自约翰一世即位（1292年）起：与亚历山德里亚之战，夺取阿斯蒂（1303年），其无嗣而卒（1305年）及萨卢佐与安茹家族之瓜分，至狄奥多尔·帕里奥洛格斯到来（1306年）止。'),
                           P(1306, 1372, 'Theodore I and John II', '狄奥多尔一世与约翰二世',
                             'From the Palaiologan succession (1306; Ph2 b: a new ruling house): Theodore\'s investiture by Henry VII, John II\'s conquests of Asti (1339) and Ivrea (1344), the victory over the Angevins at Gamenario (1345), until his death (1372).',
                             '自帕里奥洛格斯家族继承（1306年；Ph2 b：新统治家族）起：亨利七世授予狄奥多尔封地，约翰二世征服阿斯蒂（1339年）与伊夫雷亚（1344年），于加梅纳里奥战胜安茹家族（1345年），至其卒（1372年）止。'),
                           P(1372, 1435, 'From Secondotto to John James', '自塞孔多托至约翰·雅各布',
                             'From John II\'s death (1372; Ph3: loss of the conquests to the Visconti): Secondotto and John III, Theodore II\'s recovery of Casale (1404) and lordship of Genoa (1409–1413), John James\'s war with Milan and Savoy, until the peace of 1435.',
                             '自约翰二世卒（1372年；Ph3：所征服之地失于维斯孔蒂家族）起：塞孔多托与约翰三世，狄奥多尔二世收复卡萨莱（1404年）并为热那亚领主（1409—1413年），约翰·雅各布与米兰及萨伏依之战，至1435年和约止。'),
                           P(1435, 1533, 'Casale and the last Palaiologi', '卡萨莱与末代帕里奥洛格斯',
                             'From the peace of 1435 and Casale as capital (Ph3: a capital move and new orientation): John IV and Alessandria (1449–1450), William VIII the Gran Marchese, the Italian Wars and the regencies, until the extinction of the house (1533).',
                             '自1435年和约及以卡萨莱为首府（Ph3：迁都与新方向）起：约翰四世与亚历山德里亚（1449—1450年），“大侯爵”威廉八世，意大利战争与诸摄政，至家族绝嗣（1533年）止。')],
                   ratings={}, source=SRC_M, reason_en='S266: the March of Montferrat (c. 1100–1533), screening C060, D3 a, D4 a')

# ------------------------------------------------------------------ 2. re-phasing of Savoy (§1a; Ph2 at changes of government and span, Ph3 elsewhere)
PH = {}
PH[SAV] = d.rephase(SAV, [
    P(1003, 1091, 'The Humbertine counts and the March of Turin', '翁贝托系伯爵与都灵边区',
      'From Humbert I\'s countship (1003): Aosta, Maurienne and Chablais, the fealty to Conrad II (1032), Otto\'s marriage to Adelaide of Turin (1046) and her rule over the march with her sons, until her death (1091).',
      '自翁贝托一世为伯爵（1003年）起：奥斯塔、莫里耶讷与沙布莱，向康拉德二世宣誓效忠（1032年），奥托内娶都灵的阿德莱德（1046年）及其与诸子统治都灵边区，至其卒（1091年）止。'),
    P(1091, 1189, 'From Humbert II to Humbert III', '自翁贝托二世至翁贝托三世',
      'From Adelaide\'s death and the break-up of the March of Turin (1091; Ph3: territory lost): Humbert II, Amadeus III\'s crusade, Humbert III\'s wars with Frederick I, until his death (1189).',
      '自阿德莱德卒与都灵边区瓦解（1091年；Ph3：失地）起：翁贝托二世，阿梅代奥三世之十字军，翁贝托三世与腓特烈一世之战，至其卒（1189年）止。'),
    P(1189, 1253, 'Thomas I and Amadeus IV', '托马索一世与阿梅代奥四世',
      'From Thomas I\'s accession (1189; Ph3: a reign of its own): the franchises to the towns, Vaud from the Zähringen (1218), Chambéry bought (1232), Pinerolo and the Piedmontese lands, until Amadeus IV\'s death (1253).',
      '自托马索一世即位（1189年；Ph3：自成时代之统治）起：授予诸城特许，自策林根家族得沃州（1218年），购尚贝里（1232年），皮内罗洛与皮埃蒙特诸地，至阿梅代奥四世卒（1253年）止。'),
    P(1253, 1285, 'Peter II and Philip I', '彼得罗二世与菲利波一世',
      'From Boniface\'s minority (1253; Ph3): Peter II, "the Little Charlemagne", his statutes and castles in Vaud, Philip I, until Philip\'s death and the settlement of the succession (1285).',
      '自博尼法乔幼主时期（1253年；Ph3）起：“小查理曼”彼得罗二世，其法规与沃州诸城堡，菲利波一世，至菲利波卒与继承之安排（1285年）止。'),
    P(1285, 1343, 'Amadeus V, Edward and Aymon', '阿梅代奥五世、爱德华多与艾莫内',
      'From Amadeus V the Great (1285; Ph3): Chambéry the capital (1295), princes of the Empire (1310–1313), the wars with the Dauphiné, until Aymon\'s death (1343).',
      '自“大”阿梅代奥五世（1285年；Ph3）起：以尚贝里为首府（1295年），为帝国诸侯（1310—1313年），与多菲内之战，至艾莫内卒（1343年）止。'),
    P(1343, 1391, 'The Green and Red Counts', '绿伯爵与红伯爵',
      'From Amadeus VI\'s minority (1343; Ph3): the Green Count\'s crusade (1366), imperial vicar (1365), the Piedmontese lands, the Red Count\'s dedition of Nice (1388), until his death (1391).',
      '自阿梅代奥六世幼主时期（1343年；Ph3）起：绿伯爵之十字军（1366年），帝国代理人（1365年），皮埃蒙特诸地，红伯爵得尼斯之归附（1388年），至其卒（1391年）止。'),
    P(1391, 1440, 'Amadeus VIII', '阿梅代奥八世',
      'From Amadeus VIII\'s accession (1391; Ph3: a reign of its own): Geneva (1401), the duchy (1416), Piedmont united (1418), the Statuta Sabaudiae (1430), until his abdication (1440).',
      '自阿梅代奥八世即位（1391年；Ph3：自成时代之统治）起：日内瓦（1401年），公国（1416年），统一皮埃蒙特（1418年），《萨伏依法典》（1430年），至其退位（1440年）止。'),
    P(1440, 1536, 'The weak dukes and the Italian Wars', '弱主与意大利战争',
      'From Duke Louis (1440): French tutelage, the regencies of Yolande and Blanche, the Burgundian Wars and the loss of lands to the Swiss, Charles III\'s neutrality, until the French invasion (1536).',
      '自路易公爵（1440年）起：法国之监护，约朗德与布兰卡之摄政，勃艮第战争与失地于瑞士，夏尔三世之中立，至法国入侵（1536年）止。'),
    P(1536, 1559, 'The French occupation', '法国占领',
      'From the French invasion (March–April 1536; Ph3: a foreign occupation, the capital lost): Charles III at Vercelli and Nice, Vaud lost to Bern, Emmanuel Philibert in imperial service and St Quentin (1557), until the Treaty of Cateau-Cambrésis (1559).',
      '自法国入侵（1536年3—4月；Ph3：外国占领，失首都）起：夏尔三世退居韦尔切利与尼斯，沃州失于伯尔尼，埃马努埃尔·菲利贝尔效力帝国并胜于圣康坦（1557年），至卡托-康布雷齐和约（1559年）止。'),
    P(1559, 1630, 'Emmanuel Philibert and Charles Emmanuel I', '埃马努埃尔·菲利贝尔与卡洛·埃马努埃莱一世',
      'From Cateau-Cambrésis (1559; Ph2 a: absolute rule): Turin the capital (1563), a standing militia, Saluzzo (1601), Charles Emmanuel I\'s wars over Montferrat, until his death (1630).',
      '自卡托-康布雷齐（1559年；Ph2 a：专制统治）起：以都灵为首都（1563年），常备民兵，萨卢佐（1601年），卡洛·埃马努埃莱一世争蒙费拉托之战，至其卒（1630年）止。'),
    P(1630, 1713, 'Regencies, civil war and French tutelage', '摄政、内战与法国之监护',
      'From Charles Emmanuel I\'s death and the plague (1630; Ph3): Cherasco (1631), the Piedmontese Civil War, the regencies of the two Madame Reali, the Nine Years\' War, the siege of Turin (1706), until the Peace of Utrecht (1713).',
      '自卡洛·埃马努埃莱一世卒与瘟疫（1630年；Ph3）起：凯拉斯科（1631年），皮埃蒙特内战，两位“王太后”之摄政，九年战争，都灵之围（1706年），至乌得勒支和约（1713年）止。'),
    P(1713, 1773, 'The royal title and the reforms', '王号与改革',
      'From the Peace of Utrecht (1713; Ph3): Sicily (1713) exchanged for Sardinia (1720), Victor Amadeus II\'s Royal Constitutions and cadastre, Charles Emmanuel III and Assietta (1747), until his death (1773).',
      '自乌得勒支和约（1713年；Ph3）起：西西里（1713年）换撒丁（1720年），维托里奥·阿梅代奥二世之《王国宪章》与地籍，卡洛·埃马努埃莱三世与阿谢塔（1747年），至其卒（1773年）止。'),
    P(1773, 1798, 'Victor Amadeus III and the Revolutionary wars', '维托里奥·阿梅代奥三世与革命战争',
      'From Victor Amadeus III\'s accession (1773; Ph3): the French annexation of Savoy and Nice (1792), the Armistice of Cherasco (1796), until Charles Emmanuel IV gave up the mainland (1798).',
      '自维托里奥·阿梅代奥三世即位（1773年；Ph3）起：法国并吞萨伏依与尼斯（1792年），凯拉斯科停战协定（1796年），至卡洛·埃马努埃莱四世交出大陆（1798年）止。'),
    P(1814, 1847, 'The Restoration', '复辟',
      'From Victor Emmanuel I\'s return (1814; Ph2 c): Genoa annexed (1815), the revolution of 1821 and Charles Felix, Charles Albert\'s reforms, until the Perfect Fusion (1847).',
      '自维托里奥·埃马努埃莱一世返回（1814年；Ph2 c）起：并吞热那亚（1815年），1821年革命与卡洛·费利切，卡洛·阿尔贝托之改革，至“完全融合”（1847年）止。')],
    source=SRC_S, reason='S266: Savoy from 1003 re-phased (D1 a, D2 a)')
for pid_ in (SAV, CAN, FRI, MOF):
    PH[pid_] = [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = 0
def chk(rid, pid_, name, **f):
    """Check a legacy row: assert its name, then set the checked fields."""
    global N_SET
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r['polity_id'] == pid_ and r['name_en'] == name, (rid, r['polity_id'], r['name_en'])
    src = f.pop('src')
    f.setdefault('start_precision', X); f.setdefault('end_precision', X); f.setdefault('is_acting', F); f.setdefault('certainty', C)
    d.set_ruler(rid, source=src, **f); N_SET += 1
def add(pid_, role, title, en, zh, s, e, nen, nzh, src, cert=C, sp=X, ep=X):
    global N_ADD
    d.add_ruler(pid_, source=src, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                is_acting=F, certainty=cert, note_en=nen, note_zh=nzh); N_ADD += 1

LS_ = ';'.join((W, LS, WS_S))
# Savoy: the 21 legacy dukes against enwiki's table and WorldStatesmen's days
assert len(d.rulers(SAV)) == 21, len(d.rulers(SAV))
for rid, name, s, e, nen, nzh in [
        ('R013997', 'Amadeus VIII', 1416, 1440, 'Duke from 19 February 1416 until he abdicated (6 January 1440) to become Antipope Felix V; count from 1391 (separate row); WorldStatesmen runs him to his death (1451), with Louis as lieutenant from 1434',
         '1416年2月19日为公爵，至1440年1月6日退位成为对立教宗菲利克斯五世；1391年起为伯爵（另行记录）；WorldStatesmen记至其卒（1451年），路易自1434年为副手'),
        ('R013998', 'Louis', 1440, 1465, '6 January 1440 – 29 January 1465; King of Cyprus by marriage to Anne of Lusignan claimed for his son', '1440年1月6日—1465年1月29日'),
        ('R013999', 'Amadeus IX', 1465, 1472, '29 January 1465 – 30 March 1472 ("the Blessed"); Yolande of Valois governed for him', '1465年1月29日—1472年3月30日（“真福者”）；法兰西的约朗德代为治理'),
        ('R014000', 'Philibert I', 1472, 1482, '30 March 1472 – 22 September 1482 ("the Hunter"), under his mother\'s regency to 1478', '1472年3月30日—1482年9月22日（“猎人”），至1478年由其母摄政'),
        ('R014001', 'Charles I', 1482, 1490, '22 September 1482 – 13 March 1490 ("the Warrior")', '1482年9月22日—1490年3月13日（“战士”）'),
        ('R014002', 'Charles II', 1490, 1496, '13 March 1490 – 16 April 1496, a child under Blanche of Montferrat\'s regency', '1490年3月13日—1496年4月16日，幼主，由蒙费拉托的布兰卡摄政'),
        ('R014003', 'Philip II', 1496, 1497, '16 April 1496 – 7 November 1497 ("the Landless")', '1496年4月16日—1497年11月7日（“无地者”）'),
        ('R014004', 'Philibert II', 1497, 1504, '7 November 1497 – 10 September 1504 ("the Handsome")', '1497年11月7日—1504年9月10日（“美男子”）'),
        ('R014005', 'Charles III', 1504, 1553, '10 September 1504 – 17 August 1553 ("the Good"); from 1536 at Vercelli and Nice under the French occupation', '1504年9月10日—1553年8月17日（“善良者”）；1536年起于法国占领下退居韦尔切利与尼斯'),
        ('R014006', 'Emmanuel Philibert', 1553, 1580, '17 August 1553 – 30 August 1580 ("Ironhead"); restored by the Treaty of Cateau-Cambrésis (1559)', '1553年8月17日—1580年8月30日（“铁头”）；依卡托-康布雷齐和约复国（1559年）'),
        ('R014007', 'Charles Emmanuel I', 1580, 1630, '30 August 1580 – 26 July 1630 ("the Great")', '1580年8月30日—1630年7月26日（“大”）'),
        ('R014008', 'Victor Amadeus I', 1630, 1637, '26 July 1630 – 7 October 1637', '1630年7月26日—1637年10月7日'),
        ('R014009', 'Francis Hyacinth', 1637, 1638, '7 October 1637 – 4 October 1638, a child under his mother\'s regency', '1637年10月7日—1638年10月4日，幼主，由其母摄政'),
        ('R014010', 'Charles Emmanuel II', 1638, 1675, '4 October 1638 – 12 June 1675; his mother Christine regent to 1648 and dominant to her death (1663)', '1638年10月4日—1675年6月12日；其母克里斯蒂娜摄政至1648年，主政至其卒（1663年）'),
        ('R014011', 'Victor Amadeus II', 1675, 1730, '12 June 1675 – 3 September 1730 (abdicated); King of Sicily 1713–1720 and of Sardinia from 1720 (P00867, P00870)', '1675年6月12日—1730年9月3日（退位）；1713—1720年为西西里国王，1720年起为撒丁国王（P00867、P00870）'),
        ('R014012', 'Charles Emmanuel III', 1730, 1773, '3 September 1730 – 20 February 1773; also King of Sardinia', '1730年9月3日—1773年2月20日；兼撒丁国王'),
        ('R014013', 'Victor Amadeus III', 1773, 1796, '20 February 1773 – 16 October 1796; also King of Sardinia', '1773年2月20日—1796年10月16日；兼撒丁国王'),
        ('R014014', 'Charles Emmanuel IV', 1796, 1798, '16 October 1796 until he gave up the mainland (9 December 1798; corrected from 1802, his abdication as King of Sardinia; D2 a)', '1796年10月16日起，至交出大陆（1798年12月9日；由1802年即其退撒丁王位之年更正；D2 a）'),
        ('R014015', 'Victor Emmanuel I', 1814, 1821, 'Restored to the mainland (20 May 1814) until his abdication (13 March 1821); King of Sardinia from 1802 (corrected from 1802 for the gap; D2 a)', '1814年5月20日复归大陆，至1821年3月13日退位；1802年起为撒丁国王（因中断由1802年更正；D2 a）'),
        ('R014016', 'Charles Felix', 1821, 1831, '13 March 1821 – 27 April 1831', '1821年3月13日—1831年4月27日'),
        ('R014017', 'Charles Albert', 1831, 1847, '27 April 1831 to the Perfect Fusion (1847); King of Sardinia to 1849', '1831年4月27日至“完全融合”（1847年）；撒丁国王至1849年')]:
    chk(rid, SAV, name, role=MON, title_id=DUKE, start=str(s), end=str(e), note_en=nen, note_zh=nzh, src=LS_)
for en, zh, s, e, nen, nzh, cert, sp, ep in [
        ('Humbert I', '翁贝托一世', 1003, 1048, '"the White-Handed"; count from 1003 (enwiki, WorldStatesmen); died 19 July 1048 (enwiki) or 1047 (WorldStatesmen)', '“白手”；1003年起为伯爵（英文维基、WorldStatesmen）；1048年7月19日卒（英文维基）或1047年（WorldStatesmen）', PR, X, CI),
        ('Amadeus I', '阿梅代奥一世', 1048, 1052, '"of the Tail"; 1048 – c. 1052 (enwiki; WorldStatesmen 1047–1051)', '“随从众多者”；1048年—约1052年（英文维基；WorldStatesmen作1047—1051年）', PR, CI, CI),
        ('Otto', '奥托内', 1052, 1057, 'c. 1052 – c. 1057 (enwiki; WorldStatesmen 1051 – 1 March 1060); husband of Adelaide of Turin', '约1052年—约1057年（英文维基；WorldStatesmen作1051年—1060年3月1日）；都灵的阿德莱德之夫', PR, CI, CI),
        ('Peter I', '彼得罗一世', 1057, 1078, 'With his mother Adelaide, c. 1057 (WorldStatesmen 1060) – 9 July 1078', '与其母阿德莱德共治，约1057年（WorldStatesmen作1060年）—1078年7月9日', PR, CI, X),
        ('Amadeus II', '阿梅代奥二世', 1078, 1080, '9 July 1078 – 26 January 1080, with Adelaide', '1078年7月9日—1080年1月26日，与阿德莱德共治', C, X, X),
        ('Humbert II', '翁贝托二世', 1080, 1103, '26 January 1080 – 14 October 1103 ("the Reinforced"), with his grandmother Adelaide to 1091', '1080年1月26日—1103年10月14日（“强壮者”），至1091年与其祖母阿德莱德共治', C, X, X),
        ('Amadeus III', '阿梅代奥三世', 1103, 1148, '14 October 1103 – 30 March 1148, died on the Second Crusade at Nicosia', '1103年10月14日—1148年3月30日，死于第二次十字军途中之尼科西亚', C, X, X),
        ('Humbert III', '翁贝托三世', 1148, 1189, '30 March 1148 – 4 March 1189 ("the Blessed")', '1148年3月30日—1189年3月4日（“真福者”）', C, X, X),
        ('Thomas I', '托马索一世', 1189, 1233, '4 March 1189 – 1 March 1233', '1189年3月4日—1233年3月1日', C, X, X),
        ('Amadeus IV', '阿梅代奥四世', 1233, 1253, '1 March 1233 – 24 June 1253 (WorldStatesmen 13 July)', '1233年3月1日—1253年6月24日（WorldStatesmen作7月13日）', C, X, X),
        ('Boniface', '博尼法乔', 1253, 1263, '24 June 1253 – June 1263, a minor to 1259; mortally wounded at Turin', '1253年6月24日—1263年6月，至1259年为幼主；于都灵受致命伤', C, X, X),
        ('Peter II', '彼得罗二世', 1263, 1268, 'June 1263 – 15 May 1268 ("the Little Charlemagne"), baron of Vaud', '1263年6月—1268年5月15日（“小查理曼”），沃州男爵', C, X, X),
        ('Philip I', '菲利波一世', 1268, 1285, '15 May 1268 – 15 August 1285', '1268年5月15日—1285年8月15日', C, X, X),
        ('Amadeus V', '阿梅代奥五世', 1285, 1323, '15 August 1285 – 16 October 1323 ("the Great")', '1285年8月15日—1323年10月16日（“大”）', C, X, X),
        ('Edward', '爱德华多', 1323, 1329, '16 October 1323 – 4 November 1329 ("the Liberal")', '1323年10月16日—1329年11月4日（“慷慨者”）', C, X, X),
        ('Aymon', '艾莫内', 1329, 1343, '4 November 1329 – 22 June 1343 ("the Peaceful")', '1329年11月4日—1343年6月22日（“和平者”）', C, X, X),
        ('Amadeus VI', '阿梅代奥六世', 1343, 1383, '22 June 1343 – 1 March 1383 ("the Green Count")', '1343年6月22日—1383年3月1日（“绿伯爵”）', C, X, X),
        ('Amadeus VII', '阿梅代奥七世', 1383, 1391, '1 March 1383 – 1 November 1391 ("the Red Count")', '1383年3月1日—1391年11月1日（“红伯爵”）', C, X, X),
        ('Amadeus VIII', '阿梅代奥八世', 1391, 1416, 'Count from 1 November 1391 until the duchy (19 February 1416; duke in a separate row)', '1391年11月1日为伯爵，至公国成立（1416年2月19日；公爵另行记录）', C, X, X)]:
    add(SAV, MON, CNT, en, zh, s, e, nen, nzh, LS_, cert=cert, sp=sp, ep=ep)
for en, zh, s, e, nen, nzh, cert in [
        ('Adelaide of Turin', '都灵的阿德莱德', 1057, 1091, 'Marchioness of Turin in her own right; regent and co-ruler for her sons and grandson from Otto\'s death (enwiki c. 1057; WorldStatesmen lists her as regent 1080–1091) until her death (19 December 1091)', '以本人名义为都灵女侯爵；自奥托内卒为其子与孙之摄政与共治者（英文维基约1057年；WorldStatesmen列其1080—1091年摄政），至其卒（1091年12月19日）', PR),
        ('Amadeus of Lausanne', '洛桑的阿梅代奥', 1148, 1150, 'Bishop of Lausanne, regent for Humbert III', '洛桑主教，为翁贝托三世摄政', C),
        ('Beatrice of Viennois', '维埃诺瓦的贝阿特丽丝', 1189, 1191, 'Widow of Humbert III, regent for Thomas I with Boniface I of Montferrat', '翁贝托三世之遗孀，与蒙费拉托的卜尼法斯一世共为托马索一世摄政', C),
        ('Thomas II of Savoy', '萨伏依的托马索二世', 1253, 1259, 'Lord of Piedmont, regent for his nephew Boniface with Cecile of Baux until his death (7 February 1259)', '皮埃蒙特领主，与博的切奇莉亚共为其侄博尼法乔摄政，至其卒（1259年2月7日）', C),
        ('Louis II of Vaud', '沃州的路易二世', 1343, 1348, 'Baron of Vaud, regent for Amadeus VI with Amadeus III of Geneva (WorldStatesmen to 3 January 1348; enwiki 1349)', '沃州男爵，与日内瓦的阿梅代奥三世共为阿梅代奥六世摄政（WorldStatesmen至1348年1月3日；英文维基作1349年）', PR),
        ('Bonne of Bourbon', '波旁的博纳', 1391, 1397, 'Widow of Amadeus VI, regent for her grandson Amadeus VIII (WorldStatesmen to 3 September 1397; enwiki 1398, with Odon de Villars)', '阿梅代奥六世之遗孀，为其孙阿梅代奥八世摄政（WorldStatesmen至1397年9月3日；英文维基作1398年，与奥东·德维拉尔共治）', PR),
        ('Louis of Savoy', '萨伏依的路易', 1434, 1440, 'Lieutenant-general (locumtenens generalis) while Amadeus VIII lived at Ripaille (16 October 1434 – 6 January 1440); duke from 1440', '阿梅代奥八世隐居里帕伊期间为总代理（1434年10月16日—1440年1月6日）；1440年起为公爵', C),
        ('Yolande of Valois', '瓦卢瓦的约朗德', 1472, 1478, 'Widow of Amadeus IX, regent for Philibert I (30 March 1472 – 29 August 1478); she had governed for her sick husband from 1471', '阿梅代奥九世之遗孀，为菲利贝尔一世摄政（1472年3月30日—1478年8月29日）；自1471年起已为其病夫治理', C),
        ('Blanche of Montferrat', '蒙费拉托的布兰卡', 1490, 1496, 'Widow of Charles I, regent for Charles II (13 March 1490 – 16 April 1496)', '夏尔一世之遗孀，为夏尔二世摄政（1490年3月13日—1496年4月16日）', C),
        ('Christine of France', '法兰西的克里斯蒂娜', 1637, 1648, 'Madama Reale, regent for Francis Hyacinth and Charles Emmanuel II (7 October 1637 – 1648) against the princes in the civil war; she kept power until her death (1663)', '“王太后”，为弗朗切斯科·贾钦托与卡洛·埃马努埃莱二世摄政（1637年10月7日—1648年），内战中对抗诸亲王；至其卒（1663年）仍掌权', C),
        ('Marie Jeanne Baptiste of Savoy-Nemours', '萨伏依-内穆尔的玛丽·让娜·巴蒂斯特', 1675, 1684, 'The second Madama Reale, regent for Victor Amadeus II (12 June 1675 – 30 November 1684)', '第二位“王太后”，为维托里奥·阿梅代奥二世摄政（1675年6月12日—1684年11月30日）', C)]:
    add(SAV, REG, RG, en, zh, s, e, nen, nzh, LS_, cert=cert)

LM = ';'.join((W, IT, LS, WS_M))
MQ = 'title.marquis_houjue'
for en, zh, s, e, nen, nzh, cert, sp, ep in [
        ('Rainier', '拉涅里', 1100, 1136, 'The first marquis of Montferrat after the division of the Aleramic march (c. 1100 – c. 1136; enwiki list, itwiki)', '阿莱拉莫边区分割后首位蒙费拉托侯爵（约1100年—约1136年；英文维基列表、意大利文维基）', PR, CI, CI),
        ('William V', '威廉五世', 1136, 1191, '"the Old"; c. 1136 (enwiki article 1135) – 1191; left for the Holy Land in 1186, his son Conrad acting; died at Tyre', '“老者”；约1136年（英文维基本人条目作1135年）—1191年；1186年前往圣地，其子康拉德代理；卒于提尔', PR, CI, X),
        ('Conrad', '康拉德', 1191, 1192, 'Lord of Tyre and king-elect of Jerusalem; murdered at Tyre (28 April 1192)', '提尔领主、耶路撒冷当选国王；于提尔被刺（1192年4月28日）', C, X, X),
        ('Boniface I', '卜尼法斯一世', 1192, 1207, 'Leader of the Fourth Crusade, king of Thessalonica (1204); killed by the Bulgarians (4 September 1207)', '第四次十字军统帅，塞萨洛尼基国王（1204年）；为保加利亚人所杀（1207年9月4日）', C, X, X),
        ('William VI', '威廉六世', 1207, 1225, 'Died on his expedition to recover Thessalonica (1225)', '于收复塞萨洛尼基之远征中卒（1225年）', C, X, X),
        ('Boniface II', '卜尼法斯二世', 1225, 1253, '"the Giant"; 1225 – 1253 (enwiki 1253/1255)', '“巨人”；1225—1253年（英文维基作1253/1255年）', PR, X, X),
        ('William VII', '威廉七世', 1253, 1292, '"the Great Marquis"; 1253 – 6 February 1292, died caged by the Alessandrians; captain of Milan 1278–1282 (P00685)', '“大侯爵”；1253年—1292年2月6日，为亚历山德里亚人囚于铁笼而死；1278—1282年任米兰长官（P00685）', C, X, X),
        ('John I', '约翰一世', 1292, 1305, '6 February 1292 – January 1305, the last Aleramic marquis', '1292年2月6日—1305年1月，末代阿莱拉莫侯爵', C, X, X),
        ('Theodore I', '狄奥多尔一世', 1306, 1338, 'Palaiologos, son of Andronikos II and Yolande-Irene of Montferrat; 16 September 1306 – 21 April 1338', '帕里奥洛格斯，安德洛尼卡二世与蒙费拉托的约兰达-伊琳娜之子；1306年9月16日—1338年4月21日', C, X, X),
        ('John II', '约翰二世', 1338, 1372, '21 April 1338 – 20 March 1372', '1338年4月21日—1372年3月20日', C, X, X),
        ('Secondotto', '塞孔多托', 1372, 1378, 'Otto III; 20 March 1372 – 16 December 1378', '奥托三世；1372年3月20日—1378年12月16日', C, X, X),
        ('John III', '约翰三世', 1378, 1381, '16 December 1378 – 25 August 1381', '1378年12月16日—1381年8月25日', C, X, X),
        ('Theodore II', '狄奥多尔二世', 1381, 1418, '25 August 1381 – 26 April 1418; lord of Genoa 1409–1413', '1381年8月25日—1418年4月26日；1409—1413年为热那亚领主', C, X, X),
        ('John James', '约翰·雅各布', 1418, 1445, 'Giangiacomo; 26 April 1418 – 13 March 1445', '乔万·贾科莫；1418年4月26日—1445年3月13日', C, X, X),
        ('John IV', '约翰四世', 1445, 1464, '13 March 1445 – 29 January 1464', '1445年3月13日—1464年1月29日', C, X, X),
        ('William VIII', '威廉八世', 1464, 1483, '"the Gran Marchese"; 29 January 1464 – 28 February 1483 (WorldStatesmen numbers him Guglielmo VI)', '“大侯爵”；1464年1月29日—1483年2月28日（WorldStatesmen称古列尔莫六世）', C, X, X),
        ('Boniface III', '卜尼法斯三世', 1483, 1494, '28 February 1483 – March 1494', '1483年2月28日—1494年3月', C, X, X),
        ('William IX', '威廉九世', 1494, 1518, 'March 1494 – 4 October 1518, a minor under regents to about 1500', '1494年3月—1518年10月4日，约至1500年由摄政辅佐', C, X, X),
        ('Boniface IV', '卜尼法斯四世', 1518, 1530, '4 October 1518 – 17 October 1530, a minor under his mother Anne of Alençon', '1518年10月4日—1530年10月17日，幼主，由其母阿朗松的安妮辅政', C, X, X),
        ('John George', '约翰·乔治', 1530, 1533, '17 October 1530 – 30 April 1533, the last Palaiologos', '1530年10月17日—1533年4月30日，末代帕里奥洛格斯', C, X, X)]:
    add(MOF, MON, MQ, en, zh, s, e, nen, nzh, LM, cert=cert, sp=sp, ep=ep)
for en, zh, s, e, nen, nzh, cert in [
        ('Margaret of Savoy', '萨伏依的玛格丽特', 1253, 1257, 'Widow of Boniface II, regent for William VII (enwiki)', '卜尼法斯二世之遗孀，为威廉七世摄政（英文维基）', PR),
        ('Otto of Brunswick', '不伦瑞克的奥托', 1372, 1376, 'Regent for Secondotto (WorldStatesmen)', '为塞孔多托摄政（WorldStatesmen）', PR),
        ('Maria of Serbia', '塞尔维亚的玛丽亚', 1494, 1495, 'Marija Branković, widow of Boniface III, regent for William IX (March 1494 – 27 August 1495)', '玛丽亚·布兰科维奇，卜尼法斯三世之遗孀，为威廉九世摄政（1494年3月—1495年8月27日）', C),
        ('Constantine Arianiti', '康斯坦丁·阿里亚尼蒂', 1495, 1504, 'Costantino Arianiti Cominato, "duke of Macedonia", regent for William IX (WorldStatesmen to 1504)', '科斯坦蒂诺·阿里亚尼蒂·科米纳托，“马其顿公爵”，为威廉九世摄政（WorldStatesmen至1504年）', PR),
        ('Anne of Alençon', '阿朗松的安妮', 1518, 1530, 'Widow of William IX, regent for Boniface IV with his uncle John George', '威廉九世之遗孀，与其叔约翰·乔治共为卜尼法斯四世摄政', C)]:
    add(MOF, REG, RG, en, zh, s, e, nen, nzh, LM, cert=cert)

LF = ';'.join((IT, LS, CE_A))
PA = 'title.patriarch'
for en, zh, s, e, nen, nzh, cert, role in [
        ('Sieghard of Beilstein', '贝尔施泰因的西格哈德', 1077, 1077, 'Patriarch from 1068; invested with the county of Friuli (3 April 1077); died 12 August 1077', '1068年起为宗主教；受封弗留利伯国（1077年4月3日）；1077年8月12日卒', C, MON),
        ('Henry of Biburg', '比堡的亨利', 1077, 1084, 'Before 17 September 1077 – 1084, Henry IV\'s nominee', '1077年9月17日前—1084年，亨利四世所立', C, MON),
        ('Frederick of Moravia', '摩拉维亚的腓特烈', 1084, 1085, 'Svatobor, a Přemyslid; 1084–1085', '斯瓦托博尔，普热米斯尔家族；1084—1085年', C, MON),
        ('Ulrich of Eppenstein', '埃彭施泰因的乌尔里希', 1085, 1121, '1085 – 11 December 1121, brother of the duke of Carinthia', '1085年—1121年12月11日，卡林西亚公爵之弟', C, MON),
        ('Gerard', '杰拉尔多', 1122, 1128, 'Before 21 May 1122 – 1128, deposed', '1122年5月21日前—1128年，被废', C, MON),
        ('Pilgrim I', '皮尔格林一世', 1130, 1161, 'Pellegrino of Povo; c. 1130 – c. 1161, deposed', '波沃的佩莱格里诺；约1130年—约1161年，被废', PR, MON),
        ('Ulrich of Treffen', '特雷芬的乌尔里希', 1161, 1182, '24 September 1161 – 2 April 1182; the settlement with Grado (1180)', '1161年9月24日—1182年4月2日；与格拉多之和解（1180年）', C, MON),
        ('Godfrey', '戈弗雷', 1182, 1194, '1182 – c. 1194; crowned Henry VI king of Italy (1186)', '1182年—约1194年；为亨利六世加冕意大利国王（1186年）', PR, MON),
        ('Pilgrim II of Ortenburg', '奥尔滕堡的皮尔格林二世', 1195, 1204, 'Before 8 February 1195 – c. 15 May 1204', '1195年2月8日前—约1204年5月15日', PR, MON),
        ('Wolfger of Erla', '埃尔拉的沃尔夫格', 1204, 1218, '24 June 1204 – 10 February 1218', '1204年6月24日—1218年2月10日', C, MON),
        ('Berthold of Andechs-Merania', '安德克斯-梅拉尼亚的贝特霍尔德', 1218, 1251, '27 March 1218 – 23 May 1251', '1218年3月27日—1251年5月23日', C, MON),
        ('Gregory of Montelongo', '蒙泰隆戈的格雷戈里奥', 1251, 1269, '29 November 1251 – 8 September 1269, the papal legate who led the Guelphs of Lombardy', '1251年11月29日—1269年9月8日，曾率伦巴第归尔甫派之教宗使节', C, MON),
        ('Philip of Carinthia', '卡林西亚的菲利普', 1269, 1273, 'Elected by the chapter (1269) and backed by his brother Ottokar II of Bohemia, never confirmed by the pope', '为圣职团所选（1269年），得其兄波希米亚之奥托卡二世支持，始终未获教宗确认', PR, MON),
        ('Raymond della Torre', '雷蒙多·德拉托雷', 1273, 1299, '21 December 1273 – 23 February 1299', '1273年12月21日—1299年2月23日', C, MON),
        ('Peter Gera', '彼得罗·格拉', 1299, 1301, '8 July 1299 – 19 February 1301', '1299年7月8日—1301年2月19日', C, MON),
        ('Ottobono de\' Razzi', '奥托博诺·德拉齐', 1302, 1315, '29 April 1302 – 13 January 1315', '1302年4月29日—1315年1月13日', C, MON),
        ('Castone della Torre', '卡斯通·德拉托雷', 1317, 1318, '10 January 1317 – 20 August 1318', '1317年1月10日—1318年8月20日', C, MON),
        ('Pagano della Torre', '帕加诺·德拉托雷', 1319, 1331, '23 March 1319 – 19 December 1331; a descendant of the Milanese captain of the same name (P00685)', '1319年3月23日—1331年12月19日；同名米兰长官（P00685）之后裔', C, MON),
        ('Bertrand of Saint-Geniès', '圣热尼耶斯的贝特朗', 1334, 1350, '4 July 1334 – 6 June 1350, murdered by Friulian nobles; beatified', '1334年7月4日—1350年6月6日，为弗留利贵族所杀；列真福', C, MON),
        ('Nicholas of Luxembourg', '卢森堡的尼古拉', 1350, 1358, '22 October 1350 – 29 July 1358, half-brother of Charles IV', '1350年10月22日—1358年7月29日，查理四世之异母弟', C, MON),
        ('Ludovico della Torre', '卢多维科·德拉托雷', 1359, 1365, '10 May 1359 – 30 July 1365', '1359年5月10日—1365年7月30日', C, MON),
        ('Marquard of Randeck', '兰德克的马夸德', 1365, 1381, '23 August 1365 – 3 January 1381', '1365年8月23日—1381年1月3日', C, MON),
        ('Philip of Alençon', '阿朗松的菲利普', 1381, 1387, 'Cardinal, appointed administrator (1381), opposed by Udine and the parliament in the civil war; resigned 1387', '枢机，受任管理者（1381年），内战中遭乌迪内与议会反对；1387年辞职', PR, MON),
        ('John Sobieslaw of Moravia', '摩拉维亚的扬·索别斯拉夫', 1388, 1394, '13 June 1388 – 12 October 1394, murdered at Udine', '1388年6月13日—1394年10月12日，于乌迪内被杀', C, MON),
        ('Antonio Caetani', '安东尼奥·卡埃塔尼', 1395, 1402, '27 January 1395 – 2 February 1402, resigned', '1395年1月27日—1402年2月2日，辞职', C, MON),
        ('Antonio Panciera', '安东尼奥·潘切拉', 1402, 1412, '27 February 1402 – 4 March 1412; deposed by Gregory XII (13 June 1408) but held by the Pisan obedience and Udine; resigned', '1402年2月27日—1412年3月4日；为格列高利十二世所废（1408年6月13日），然得比萨服从派与乌迪内支持；辞职', PR, MON),
        ('Antonio da Ponte', '安东尼奥·达蓬特', 1409, 1411, 'Gregory XII\'s patriarch (26 June 1409 – June 1411), held by Cividale against Panciera', '格列高利十二世所立之宗主教（1409年6月26日—1411年6月），得奇维达莱支持以对抗潘切拉', PR, RIV),
        ('Louis of Teck', '泰克的路德维希', 1412, 1420, '6 July 1412, Sigismund\'s candidate, until Venice took his lands (July 1420); patriarch without temporal power to his death (1439)', '1412年7月6日，西吉斯蒙德所支持之人选，至威尼斯取其领地（1420年7月）；此后为无世俗权力之宗主教至卒（1439年）', C, MON)]:
    add(FRI, role, PA, en, zh, s, e, nen, nzh, LF, cert=cert, sp=CI if en in ('Pilgrim I', 'Godfrey') else X, ep=CI if en in ('Pilgrim I', 'Godfrey', 'Pilgrim II of Ortenburg') else X)
add(CAN, MON, 'title.margravine', 'Matilda of Tuscany', '卡诺莎的玛蒂尔达', 1076, 1115, 'Margravine from her brother Frederick\'s death (1055) under her mother\'s regency and co-rule; sole ruler from Beatrice\'s death (18 April 1076) to her own death (24 July 1115); Welf V co-ruler by marriage 1089–1095 (enwiki)',
    '自其兄腓特烈卒（1055年）为女边疆伯，由其母摄政与共治；自贝阿特丽丝卒（1076年4月18日）独治，至其卒（1115年7月24日）；1089—1095年韦尔夫五世因婚姻共治（英文维基）', SRC_C)

# ------------------------------------------------------------------ 4. attributes (§7): the legacy undated rows replaced by dated rows per span
for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == SAV]:
    d.delete_attribute(SAV, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
# Savoy
A(SAV, 'language', 'lang.latin', 'official', 1003, 1561, 'Latin, the language of the charters, statutes and chancery until the edict of Rivoli', '拉丁语，至里沃利敕令为止之特许状、法规与文书院语言', src=SRC_S)
A(SAV, 'language', 'lang.french', 'official', 1561, 1798, 'French for Savoy, Aosta and Nice by Emmanuel Philibert\'s edicts (1561), beside Italian', '依埃马努埃尔·菲利贝尔之敕令（1561年）萨伏依、奥斯塔与尼斯用法语，与意大利语并用', cert=PR, primary=F, src=SRC_S)
A(SAV, 'language', 'lang.italian', 'official', 1561, 1798, 'Italian for Piedmont by the edicts of 1561 and 1577', '依1561与1577年敕令皮埃蒙特用意大利语', cert=PR, primary=F, src=SRC_S)
A(SAV, 'language', 'lang.italian', 'official', 1814, 1847, 'Italian and French in the restored states', '复辟诸邦用意大利语与法语', cert=PR, primary=F, src=SRC_S)
A(SAV, 'language', 'lang.franco_provencal', 'majority', 1003, 1418, 'Franco-Provençal, the spoken language of Savoy, Aosta and Vaud, the heart of the county', '法兰克-普罗旺斯语，伯国核心萨伏依、奥斯塔与沃州之口语', cert=PR, primary=F, src=SRC_S)
A(SAV, 'language', 'lang.piedmontese', 'majority', 1418, 1798, 'Piedmontese, the spoken language of the larger Piedmontese half after 1418; Franco-Provençal in Savoy and Aosta', '1418年后较大之皮埃蒙特部分之口语皮埃蒙特语；萨伏依与奥斯塔用法兰克-普罗旺斯语', cert=PR, primary=F, src=SRC_S)
A(SAV, 'language', 'lang.piedmontese', 'majority', 1814, 1847, 'Piedmontese; Ligurian in Genoa from 1815; Franco-Provençal in Savoy and Aosta', '皮埃蒙特语；1815年起热那亚用利古里亚语；萨伏依与奥斯塔用法兰克-普罗旺斯语', cert=PR, primary=F, src=SRC_S)
A(SAV, 'religion', 'rel.catholicism', 'official', 1003, 1798, 'Latin Christianity; the Waldensian valleys a tolerated and at times persecuted minority', '拉丁基督教；瓦勒度派诸谷为时受容忍、时受迫害之少数', src=SRC_S)
A(SAV, 'religion', 'rel.catholicism', 'official', 1814, 1847, 'Latin Christianity', '拉丁基督教', primary=F, src=SRC_S)
A(SAV, 'ethnic_group', 'eth.french', 'ruling', 1003, 1563, 'The house of Savoy and the Franco-Provençal-speaking nobility of Savoy and Vaud', '萨伏依家族与萨伏依及沃州说法兰克-普罗旺斯语之贵族', cert=PR, src=SRC_S)
A(SAV, 'ethnic_group', 'eth.italian', 'ruling', 1563, 1798, 'The house of Savoy and the Piedmontese nobility at Turin', '萨伏依家族与都灵之皮埃蒙特贵族', cert=PR, primary=F, src=SRC_S)
A(SAV, 'ethnic_group', 'eth.italian', 'ruling', 1814, 1847, 'The house of Savoy and the Piedmontese nobility at Turin', '萨伏依家族与都灵之皮埃蒙特贵族', cert=PR, primary=F, src=SRC_S)
A(SAV, 'capital', 'place.chambery', 'seat', 1295, 1536, 'Chambéry, the counts\' castle bought by Amadeus V (1295); before it the court moved between Maurienne, Montmélian and Chambéry', '尚贝里，阿梅代奥五世所购之伯爵城堡（1295年）；此前宫廷往来于莫里耶讷、蒙梅利扬与尚贝里之间', src=SRC_S)
A(SAV, 'capital', 'place.vercelli', 'seat', 1536, 1559, 'Vercelli, where Charles III held out during the French occupation (Nice also served)', '韦尔切利，法国占领期间夏尔三世坚守之地（尼斯亦曾为驻地）', cert=PR, primary=F, src=SRC_S)
A(SAV, 'capital', 'place.chambery', 'seat', 1559, 1563, 'Chambéry again until the move to Turin', '迁往都灵前复以尚贝里为驻地', cert=PR, primary=F, src=SRC_S)
A(SAV, 'capital', 'place.turin', 'seat', 1563, 1798, 'Turin, the capital from Emmanuel Philibert\'s entry (1563)', '都灵，自埃马努埃尔·菲利贝尔入城（1563年）起为首都', primary=F, src=SRC_S)
A(SAV, 'capital', 'place.turin', 'seat', 1814, 1847, 'Turin', '都灵', primary=F, src=SRC_S)
for jj, (a_, b_, v, nen, nzh) in enumerate([
        (1003, 1559, 'gov.mon.feudal', 'Counts and dukes over a lordly society, with the estates of Savoy and Piedmont granting taxes', '伯爵与公爵统治领主社会，萨伏依与皮埃蒙特之等级会议批准赋税'),
        (1559, 1798, 'gov.mon.absolute', 'Absolute rule from Emmanuel Philibert: the estates no longer called, a standing militia, ministers and intendants (Ph2 a)', '自埃马努埃尔·菲利贝尔起之专制统治：不再召集等级会议，常备民兵，大臣与督察（Ph2 a）'),
        (1814, 1847, 'gov.mon.absolute', 'The restored absolute monarchy until the Statuto of 1848', '复辟之专制君主制，至1848年宪章')]):
    A(SAV, 'government_type', v, '', a_, b_, nen, nzh, cert=PR, primary=T if jj == 0 else F, src=SRC_S)
# Montferrat
A(MOF, 'language', 'lang.latin', 'official', 1100, 1533, 'Latin, the language of charters and the marquises\' chancery', '拉丁语，特许状与侯爵文书院之语言', src=SRC_M)
A(MOF, 'language', 'lang.piedmontese', 'majority', 1100, 1533, 'Piedmontese (Monferrino), the spoken language', '皮埃蒙特语（蒙费拉托话），口语', cert=PR, primary=F, src=SRC_M)
A(MOF, 'religion', 'rel.catholicism', 'official', 1100, 1533, 'Latin Christianity', '拉丁基督教', src=SRC_M)
A(MOF, 'ethnic_group', 'eth.italian', 'ruling', 1100, 1533, 'The Aleramic and Palaiologan marquises and the Montferrine nobility', '阿莱拉莫与帕里奥洛格斯家族之侯爵及蒙费拉托贵族', cert=PR, src=SRC_M)
A(MOF, 'capital', 'place.moncalvo', 'seat', 1100, 1306, 'Moncalvo (WorldStatesmen); the marquises also resided at Trino, Occimiano and Pontestura', '蒙卡尔沃（WorldStatesmen）；侯爵亦居特里诺、奥奇米亚诺与蓬泰斯图拉', cert=PR, src=SRC_M)
A(MOF, 'capital', 'place.chivasso', 'seat', 1306, 1435, 'Chivasso, the Palaiologi\'s seat', '基瓦索，帕里奥洛格斯家族驻地', primary=F, src=SRC_M)
A(MOF, 'capital', 'place.casale_monferrato', 'seat', 1435, 1533, 'Casale, the capital from 1435', '卡萨莱，1435年起为首府', primary=F, src=SRC_M)
A(MOF, 'government_type', 'gov.mon.feudal', '', 1100, 1533, 'Marquises over the Aleramic lords and the towns, with a parliament of the estates from the 14th century', '侯爵统辖阿莱拉莫家族诸领主与城镇，14世纪起有等级议会', cert=PR, src=SRC_M)
# Friuli
A(FRI, 'language', 'lang.latin', 'official', 1077, 1420, 'Latin, the language of the chancery, the parliament and the constitution of 1355', '拉丁语，文书院、议会与1355年宪章之语言', src=SRC_F)
A(FRI, 'language', 'lang.friulian', 'majority', 1077, 1420, 'Friulian, the spoken language; Slovene in the eastern valleys, German at court in the early patriarchs\' time', '弗留利语，口语；东部诸谷用斯洛文尼亚语，早期宗主教之宫廷用德语', cert=PR, primary=F, src=SRC_F)
A(FRI, 'religion', 'rel.catholicism', 'official', 1077, 1420, 'Latin Christianity; the patriarch the metropolitan of the province', '拉丁基督教；宗主教为本省都主教', src=SRC_F)
A(FRI, 'ethnic_group', 'eth.german', 'ruling', 1077, 1251, 'German patriarchs and ministeriales chosen under the Salian and Staufer emperors', '萨利安与施陶芬皇帝时期所选之德意志宗主教与家臣', cert=PR, src=SRC_F)
A(FRI, 'ethnic_group', 'eth.italian', 'ruling', 1251, 1420, 'Italian and other papal patriarchs with the Friulian nobility and towns', '教宗所选之意大利等地宗主教，与弗留利贵族及城镇', cert=PR, primary=F, src=SRC_F)
A(FRI, 'capital', 'place.cividale', 'seat', 1077, 1238, 'Cividale, the patriarchs\' residence; Aquileia the cathedral see', '奇维达莱，宗主教驻地；阿奎莱亚为主教座堂所在', src=SRC_F)
A(FRI, 'capital', 'place.udine', 'seat', 1238, 1420, 'Udine, the residence from 1238', '乌迪内，1238年起为驻地', primary=F, src=SRC_F)
A(FRI, 'government_type', 'gov.theocracy', '', 1077, 1420, 'Ecclesiastical principality: the patriarch as prince, with the parliament of the three estates from the 13th century', '教会公国：宗主教为君主，13世纪起有三等级议会', src=SRC_F)
# Canossa
A(CAN, 'language', 'lang.latin', 'official', 1076, 1115, 'Latin, the language of Matilda\'s charters and of Donizo', '拉丁语，玛蒂尔达特许状与多尼佐之语言', src=SRC_C)
A(CAN, 'language', 'lang.italian', 'majority', 1076, 1115, 'The Tuscan and Emilian vernaculars', '托斯卡纳与艾米利亚方言', cert=PR, primary=F, src=SRC_C)
A(CAN, 'religion', 'rel.catholicism', 'official', 1076, 1115, 'Latin Christianity; Matilda the protector of the reform papacy', '拉丁基督教；玛蒂尔达为改革派教廷之保护者', src=SRC_C)
A(CAN, 'ethnic_group', 'eth.italian', 'ruling', 1076, 1115, 'The house of Canossa and its vassals of Lombard and Frankish descent', '卡诺莎家族及其伦巴底与法兰克后裔之封臣', cert=PR, src=SRC_C)
A(CAN, 'capital', 'place.canossa', 'seat', 1076, 1115, 'Canossa, the chief castle; the court moved between Canossa, Mantua and Tuscany', '卡诺莎，主要城堡；宫廷往来于卡诺莎、曼托瓦与托斯卡纳之间', cert=PR, src=SRC_C)
A(CAN, 'government_type', 'gov.mon.feudal', '', 1076, 1115, 'A margravine over counts, vassals and allodial castles', '女边疆伯统辖诸伯爵、封臣与自主地城堡', src=SRC_C)

# ------------------------------------------------------------------ 5. names, relations
d.add_name(SAV, 'alternative', 'County of Savoy', '萨伏依伯国', start=1003, end=1416, source=SRC_S, note_en='Comitatus Sabaudiae, before the duchy (1416); the counts styled themselves of Maurienne until Amadeus IV', note_zh='公国（1416年）以前之“萨伏依伯国”；阿梅代奥四世以前诸伯爵自称莫里耶讷伯爵')
d.add_name(SAV, 'alternative', 'Savoyard state', '萨伏依国家', source=SRC_S, note_en='Gli Stati del Duca di Savoia, the historians\' name for the composite of Savoy, Piedmont, Aosta and Nice; years left empty because the name runs across the gap (V10)', note_zh='“萨伏依公爵诸邦”，史家对萨伏依、皮埃蒙特、奥斯塔与尼斯之复合国家之称；因跨越中断，年份留空（V10）')
d.add_name(FRI, 'alternative', 'Patriarchal State of Aquileia', '阿奎莱亚宗主教国', start=1077, end=1420, source=SRC_F, note_en='Stato patriarcale di Aquileia', note_zh='“阿奎莱亚宗主教国”')
d.add_name(MOF, 'alternative', 'Marquisate of Montferrat', '蒙费拉托侯爵领', start=1100, end=1533, source=SRC_M, note_en='Marchesato del Monferrato', note_zh='“蒙费拉托侯爵领”')
REL = [((CAN, HRE, 'split_from'), dict(start='1076', certainty=PR, source=SRC_C, note_en='A march of the Kingdom of Italy whose margravine made war on the emperor (I1)', note_zh='意大利王国之边区，其女边疆伯与皇帝交战（I1）')),
       ((CAN, HRE, 'merged_into'), dict(start='1115', certainty=PR, source=SRC_C, note_en='Henry V took the march and the Canossa lands as Matilda\'s heir; imperial margraves and vicars followed', note_zh='亨利五世以玛蒂尔达继承人身份取边区与卡诺莎领地；其后为帝国所任之边疆伯与代理人')),
       ((FRI, HRE, 'split_from'), dict(start='1077', certainty=PR, source=SRC_F, note_en='Henry IV\'s grant of the county of Friuli made the patriarch an imperial prince (I1)', note_zh='亨利四世授予弗留利伯国，使宗主教成为帝国诸侯（I1）')),
       ((FRI, VEN, 'merged_into'), dict(start='1420', certainty=C, source=SRC_F, note_en='Conquered by Venice (Udine 7 June 1420) and governed as the Patria del Friuli under a lieutenant', note_zh='为威尼斯所征服（1420年6月7日乌迪内），由长官以弗留利祖国之名治理')),
       ((MOF, HRE, 'split_from'), dict(start='1100', certainty=PR, source=SRC_M, note_en='The Aleramic march of the Kingdom of Italy, under the nominal overlordship of the emperor (I1)', note_zh='意大利王国之阿莱拉莫边区，名义上奉皇帝宗主权（I1）')),
       ((MOF, HRE, 'merged_into'), dict(start='1533', certainty=PR, source=SRC_M, note_en='Sequestered by Charles V\'s imperial government (May 1533 – January 1536) and granted to Federico II Gonzaga of Mantua (1536; B13c)', note_zh='为查理五世之帝国政府扣管（1533年5月—1536年1月），授予曼托瓦之费德里科二世·贡扎加（1536年；B13c）'))]
for args, kw in REL:
    d.add_relation(*args, **kw)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs_, p, py, pen, pzh):
    return M(a, ay, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, pen, pzh, **G)
CS, HS, PA_ = 'County of Savoy', 'House of Savoy', 'Patriarchate of Aquileia'
MEAS = {
  SAV: [M(15, 1060, 'Savoy, Maurienne, Aosta and Chablais with the March of Turin; estimate (Cliopatria draws Savoy from 1260)', '萨伏依、莫里耶讷、奥斯塔与沙布莱连同都灵边区；估计（Cliopatria自1260年起绘萨伏依）', 0.3, 1060, 'the counties and the march', '诸伯国与边区'),
        M(10, 1140, 'the Alpine counties with the Susa valley; estimate', '诸阿尔卑斯伯国连同苏萨谷；估计', 0.25, 1140, 'the Alpine counties', '诸阿尔卑斯伯国'),
        M(14, 1220, 'with Vaud and Pinerolo; estimate', '连同沃州与皮内罗洛；估计', 0.35, 1220, 'the counties with Vaud', '诸伯国连同沃州'),
        MG(14.99, 1270, CS, '1260–1384', 0.4, 1270, 'Savoy, Vaud and the Piedmontese lands', '萨伏依、沃州与皮埃蒙特诸地'),
        MG(14.99, 1320, CS, '1260–1384', 0.5, 1320, 'before the Black Death', '黑死病以前'),
        MG(15.08, 1388, CS, '1385–1394', 0.4, 1388, 'after the plagues, with Nice', '诸次瘟疫以后，连同尼斯'),
        MG(35.96, 1420, CS, '1402–1439', 0.8, 1420, 'with Geneva and Piedmont', '连同日内瓦与皮埃蒙特'),
        MG(35.53, 1490, CS, '1482–1496', 0.9, 1490, 'the duchy', '公国'),
        M(5, 1545, 'Nice, Aosta, Vercelli and a few Piedmontese towns still held; estimate', '仍据有之尼斯、奥斯塔、韦尔切利与少数皮埃蒙特城镇；估计', 0.15, 1545, 'the lands still held', '仍据有之地'),
        MG(39.98, 1610, HS, '1602–1631', 1.2, 1610, 'Savoy, Piedmont, Nice and Saluzzo', '萨伏依、皮埃蒙特、尼斯与萨卢佐'),
        MG(41.32, 1670, HS, '1645–1690', 1.3, 1670, 'with a third of Montferrat', '连同三分之一之蒙费拉托'),
        M(50, 1750, 'the mainland states with Montferrat, Alessandria and the Lomellina; Cliopatria "Kingdom of Sardinia" 1748–1791 (77.7) less the island; estimate', '连同蒙费拉托、亚历山德里亚与洛梅利纳之大陆诸邦；Cliopatria“撒丁王国”1748—1791年（7.77万）减去岛屿；估计', 2.3, 1750, 'the mainland states', '大陆诸邦'),
        M(50, 1790, 'the mainland states before the losses of 1792; estimate', '1792年失地以前之大陆诸邦；估计', 2.6, 1790, 'Piedmont 2.1 million with Savoy and Nice (WorldStatesmen)', '皮埃蒙特210万连同萨伏依与尼斯（WorldStatesmen）', psrc=WS_S),
        M(54, 1830, 'the mainland states with Genoa; Cliopatria "Kingdom of Sardinia" 1815–1847 (78.0) less the island; estimate', '连同热那亚之大陆诸邦；Cliopatria“撒丁王国”1815—1847年（7.80万）减去岛屿；估计', 3.9, 1830, 'the mainland states', '大陆诸邦')],
  MOF: [M(2.5, 1150, 'the march between the Po and the Tanaro; estimate (Cliopatria draws no Montferrat layer)', '波河与塔纳罗河之间之边区；估计（Cliopatria无蒙费拉托图层）', 0.08, 1150, 'the march', '边区'),
        M(2.5, 1220, 'the march; estimate', '边区；估计', 0.1, 1220, 'the march', '边区'),
        M(4, 1280, 'with Casale, Trino and the lordships of William VII\'s cities left out; estimate', '连同卡萨莱与特里诺，不计威廉七世所领诸城；估计', 0.15, 1280, 'the march', '边区'),
        M(4.5, 1304, 'with Asti; estimate', '连同阿斯蒂；估计', 0.16, 1304, 'the march with Asti', '边区连同阿斯蒂'),
        M(4, 1350, 'with Asti and the conquests of John II; estimate', '连同阿斯蒂与约翰二世之征服；估计', 0.14, 1350, 'after the Black Death', '黑死病以后'),
        M(3, 1400, 'the core march, Casale lost to 1404; estimate', '核心边区，卡萨莱失至1404年；估计', 0.12, 1400, 'the march', '边区'),
        M(2.8, 1500, 'the two territories of the march; estimate', '边区之两块领土；估计', 0.15, 1500, 'the march', '边区')],
  FRI: [M(10, 1100, 'the county of Friuli with nominal Carniola and Istria; estimate (Cliopatria draws Aquileia from 1260)', '弗留利伯国连同名义上之卡尼奥拉与伊斯特拉；估计（Cliopatria自1260年起绘阿奎莱亚）', 0.15, 1100, 'Friuli', '弗留利'),
        M(9, 1180, 'Friuli and Cadore; estimate', '弗留利与卡多雷；估计', 0.18, 1180, 'Friuli', '弗留利'),
        M(11, 1230, 'with the Istrian march (1209); estimate', '连同伊斯特拉边区（1209年）；估计', 0.25, 1230, 'Friuli and Istria', '弗留利与伊斯特拉'),
        MG(9.01, 1280, PA_, '1272–1293', 0.3, 1280, 'before the plagues', '诸次瘟疫以前'),
        MG(8.33, 1340, PA_, '1314–1343', 0.28, 1340, 'before the Black Death', '黑死病以前'),
        MG(8.22, 1355, PA_, '1344–1362', 0.2, 1355, 'after the Black Death', '黑死病以后'),
        MG(8.17, 1400, PA_, '1385–1406', 0.2, 1400, 'the patriarchal state', '宗主教国')],
  CAN: [M(45, 1080, 'Tuscany and the Canossa lands in Emilia and Lombardy; estimate (Cliopatria draws no layer for the march)', '托斯卡纳及卡诺莎家族于艾米利亚与伦巴第之领地；估计（Cliopatria无该边区图层）', 1.0, 1080, 'the march and the Canossa lands', '边区与卡诺莎领地'),
        M(40, 1110, 'the march with the recovered Emilian lands, the Tuscan cities growing free; estimate', '边区连同收复之艾米利亚领地，托斯卡纳诸城渐趋自由；估计', 1.0, 1110, 'the march and the Canossa lands', '边区与卡诺莎领地')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = (SAV, CAN, FRI, MOF)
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
    # Savoy
    ('Humbert the White-Handed made count', '“白手”翁贝托受封伯爵', 'evt.succession', 1003, 1003, [(SAV, 'party', ST_)],
     'Rudolph III of Burgundy made Humbert a count (1003); his lands in Sermorens, Aosta and the Viennois became the core of the county of Savoy.', '勃艮第之鲁道夫三世立翁贝托为伯爵（1003年）；其于塞尔莫朗、奥斯塔与维埃诺瓦之领地成为萨伏依伯国之核心。', dict(certainty=PR, source=SRC_S)),
    ('Marriage of Otto of Savoy and Adelaide of Turin', '萨伏依的奥托内与都灵的阿德莱德之婚姻', 'evt.succession', 1046, 1046, [(SAV, 'party', '')],
     'Otto married Adelaide, heiress of the March of Turin, bringing the house its first lands in Piedmont.', '奥托内娶都灵边区女继承人阿德莱德，使萨伏依家族首次得皮埃蒙特之地。', dict(certainty=PR, source=SRC_S)),
    ('Death of Adelaide of Turin and the break-up of the March of Turin', '都灵的阿德莱德之死与都灵边区之瓦解', 'evt.partition', 1091, 1091, [(SAV, 'party', PH_)],
     'On Adelaide\'s death (19 December 1091) the March of Turin fell apart among rival heirs and the rising communes; Savoy kept the Susa valley.', '阿德莱德卒（1091年12月19日），都灵边区为争位之继承人与兴起之公社所分；萨伏依保有苏萨谷。', dict(source=SRC_S)),
    ('Death of Humbert III of Savoy', '萨伏依之翁贝托三世之死', 'evt.succession', 1189, 1189, [(SAV, 'party', PH_)],
     'Humbert III died (4 March 1189), leaving the eleven-year-old Thomas I under the regency of Beatrice of Viennois and Boniface of Montferrat.', '翁贝托三世卒（1189年3月4日），留下十一岁之托马索一世由维埃诺瓦的贝阿特丽丝与蒙费拉托的卜尼法斯摄政。', dict(source=SRC_S)),
    ('Death of Amadeus IV of Savoy', '萨伏依之阿梅代奥四世之死', 'evt.succession', 1253, 1253, [(SAV, 'party', PH_)],
     'Amadeus IV died (24 June 1253); his son Boniface reigned under the regency of Thomas II and Cecile of Baux, and Peter II later took the county.', '阿梅代奥四世卒（1253年6月24日）；其子博尼法乔在托马索二世与博的切奇莉亚摄政下即位，后彼得罗二世取得伯国。', dict(source=SRC_S)),
    ('Savoyard succession settlement of 1285', '1285年萨伏依继承之安排', 'evt.succession', 1285, 1286, [(SAV, 'party', PH_)],
     'On Philip I\'s death (August 1285) Amadeus V took the county, Louis Vaud and Philip of Savoy-Achaea the Piedmontese lands as appanages.', '菲利波一世卒（1285年8月），阿梅代奥五世取伯国，路易得沃州，萨伏依-阿卡亚的菲利波得皮埃蒙特诸地为封地。', dict(source=SRC_S)),
    ('Counts of Savoy made princes of the Empire', '萨伏依伯爵成为帝国诸侯', 'evt.reform', 1310, 1313, [(SAV, 'party', '')],
     'Henry VII made Amadeus V a prince of the Empire (24 November 1310), confirmed by diploma (11 June 1313).', '亨利七世立阿梅代奥五世为帝国诸侯（1310年11月24日），以诏书确认（1313年6月11日）。', dict(source=SRC_S)),
    ('Death of Aymon of Savoy', '萨伏依之艾莫内之死', 'evt.succession', 1343, 1343, [(SAV, 'party', PH_)],
     'Aymon died (22 June 1343), leaving the nine-year-old Amadeus VI under the regency of Louis of Vaud and Amadeus of Geneva.', '艾莫内卒（1343年6月22日），留下九岁之阿梅代奥六世由沃州的路易与日内瓦的阿梅代奥摄政。', dict(source=SRC_S)),
    ('Dedition of Nice to Savoy', '尼斯归附萨伏依', 'evt.annexation', 1388, 1388, [(SAV, 'party', '')],
     'Nice and its valleys placed themselves under Amadeus VII (28 September 1388), giving Savoy an outlet to the sea.', '尼斯及其诸谷归附阿梅代奥七世（1388年9月28日），使萨伏依得出海口。', dict(source=SRC_S)),
    ('Death of Amadeus VII of Savoy', '萨伏依之阿梅代奥七世之死', 'evt.succession', 1391, 1391, [(SAV, 'party', PH_)],
     'The Red Count died (1 November 1391); his eight-year-old son Amadeus VIII succeeded under Bonne of Bourbon\'s regency.', '红伯爵卒（1391年11月1日）；其八岁之子阿梅代奥八世在波旁的博纳摄政下继位。', dict(source=SRC_S)),
    ('Savoy raised to a duchy', '萨伏依升为公国', 'evt.reform', 1416, 1416, [(SAV, 'party', '')],
     'Sigismund raised Amadeus VIII to duke of Savoy at Chambéry (19 February 1416), an elevation of title (v1.19).', '西吉斯蒙德于尚贝里擢阿梅代奥八世为萨伏依公爵（1416年2月19日），为晋封（v1.19）。', dict(source=SRC_S)),
    ('Statuta Sabaudiae', '《萨伏依法典》', 'evt.constitution', 1430, 1430, [(SAV, 'party', '')],
     'Amadeus VIII\'s general statutes for his states (1430), regulating the courts, offices and estates.', '阿梅代奥八世为其诸邦颁布之总法规（1430年），规定法院、官职与等级。', dict(certainty=PR, source=SRC_S)),
    ('Abdication of Amadeus VIII', '阿梅代奥八世退位', 'evt.succession', 1440, 1440, [(SAV, 'party', PH_)],
     'Amadeus VIII abdicated (6 January 1440) to become Antipope Felix V; his son Louis became duke.', '阿梅代奥八世退位（1440年1月6日）成为对立教宗菲利克斯五世；其子路易为公爵。', dict(source=SRC_S)),
    ('Italian War of 1536–1538', '1536—1538年意大利战争', 'evt.war', 1536, 1538, [(SAV, 'affected', PH_), (FRA, 'party', '')],
     'Francis I invaded Savoy and Piedmont (March–April 1536); Turin fell on 3 April and Charles III held out at Vercelli and Nice; the truce of Nice (1538) left the French in possession.', '弗朗索瓦一世入侵萨伏依与皮埃蒙特（1536年3—4月）；都灵于4月3日失陷，夏尔三世坚守韦尔切利与尼斯；尼斯停战（1538年）使法国保有占领。', dict(wikidata='Q2452024', source=SRC_S)),
    ('Battle of St. Quentin (1557)', '圣康坦战役（1557年）', 'evt.battle', 1557, 1557, [(SAV, 'party', '')],
     'Emmanuel Philibert, commanding Philip II\'s army, routed the French at Saint-Quentin (10 August 1557), the victory that restored his duchy.', '埃马努埃尔·菲利贝尔统率腓力二世之军于圣康坦大败法军（1557年8月10日），此胜使其复国。', dict(wikidata='Q2066129', source=SRC_S)),
    ('Treaty of Cateau-Cambrésis', '卡托-康布雷齐和约', 'evt.treaty', 1559, 1559, [(SAV, 'party', PH_), (FRA, 'party', '')],
     'France and Spain made peace (April 1559); Savoy and most of Piedmont were returned to Emmanuel Philibert, with French garrisons in five towns until 1562–1574.', '法国与西班牙议和（1559年4月）；萨伏依与皮埃蒙特大部归还埃马努埃尔·菲利贝尔，法军驻守五城至1562—1574年。', dict(wikidata='Q836963', source=SRC_S)),
    ('Treaty of Lyon (1601)', '里昂条约（1601年）', 'evt.treaty', 1601, 1601, [(SAV, 'party', ''), (FRA, 'party', '')],
     'Charles Emmanuel I gained the Marquisate of Saluzzo and ceded Bresse, Bugey and Gex to Henry IV.', '卡洛·埃马努埃莱一世得萨卢佐侯国，以布雷斯、比热与热克斯割予亨利四世。', dict(wikidata='Q2300960', source=SRC_S)),
    ('Death of Charles Emmanuel I and the plague of 1630', '卡洛·埃马努埃莱一世之死与1630年瘟疫', 'evt.succession', 1630, 1630, [(SAV, 'party', PH_)],
     'Charles Emmanuel I died (26 July 1630) in the War of the Mantuan Succession, with the plague raging in Piedmont.', '卡洛·埃马努埃莱一世卒于曼托瓦继承战争中（1630年7月26日），时瘟疫肆虐皮埃蒙特。', dict(source=SRC_S)),
    ('War of the Mantuan Succession', '曼托瓦继承战争', 'evt.war', 1628, 1631, [(SAV, 'party', '')],
     'Savoy fought with Spain for Montferrat against France and the Nevers heir; by the Treaty of Cherasco (1631) it gained a third of Montferrat.', '萨伏依与西班牙同争蒙费拉托，对抗法国与讷韦尔继承人；依凯拉斯科条约（1631年）得蒙费拉托三分之一。', dict(wikidata='Q1527665', source=SRC_S)),
    ('Piedmontese Civil War', '皮埃蒙特内战', 'evt.civil_war', 1639, 1642, [(SAV, 'party', '')],
     'The regent Christine (madamisti) and her brothers-in-law Maurice and Thomas (principisti) fought for the regency until the agreement of 1642.', '摄政克里斯蒂娜（王太后派）与其小叔莫里斯及托马索（亲王派）争夺摄政，至1642年协议止。', dict(wikidata='Q3778584', source=SRC_S)),
    ('Battle of Staffarda', '斯塔法尔达战役', 'evt.battle', 1690, 1690, [(SAV, 'party', ''), (FRA, 'party', '')],
     'Catinat defeated Victor Amadeus II at Staffarda (18 August 1690) in the Nine Years\' War.', '九年战争中卡蒂纳于斯塔法尔达击败维托里奥·阿梅代奥二世（1690年8月18日）。', dict(wikidata='Q2097330', source=SRC_S)),
    ('Siege of Turin', '都灵之围', 'evt.siege', 1706, 1706, [(SAV, 'party', ''), (FRA, 'party', '')],
     'The French besieged Turin (May–September 1706) until Prince Eugene and Victor Amadeus II broke the siege (7 September).', '法军围攻都灵（1706年5—9月），至欧根亲王与维托里奥·阿梅代奥二世解围（9月7日）。', dict(wikidata='Q693282', source=SRC_S)),
    ('Treaty of The Hague (1720)', '海牙条约（1720年）', 'evt.treaty', 1720, 1720, [(SAV, 'party', '')],
     'Victor Amadeus II exchanged Sicily for Sardinia (17 February 1720; taken over 8 August), becoming King of Sardinia.', '维托里奥·阿梅代奥二世以西西里换撒丁（1720年2月17日；8月8日交接），成为撒丁国王。', dict(wikidata='Q1893619', source=SRC_S)),
    ('Battle of Assietta', '阿谢塔战役', 'evt.battle', 1747, 1747, [(SAV, 'party', ''), (FRA, 'party', '')],
     'Piedmontese and Austrian troops repulsed the French attack on the Assietta ridge (19 July 1747) in the War of the Austrian Succession.', '奥地利王位继承战争中皮埃蒙特与奥地利军于阿谢塔山脊击退法军（1747年7月19日）。', dict(wikidata='Q693265', source=SRC_S)),
    ('Death of Charles Emmanuel III', '卡洛·埃马努埃莱三世之死', 'evt.succession', 1773, 1773, [(SAV, 'party', PH_)],
     'Charles Emmanuel III died (20 February 1773); Victor Amadeus III succeeded.', '卡洛·埃马努埃莱三世卒（1773年2月20日）；维托里奥·阿梅代奥三世继位。', dict(source=SRC_S)),
    ('French annexation of Savoy and Nice (1792)', '法国并吞萨伏依与尼斯（1792年）', 'evt.annexation', 1792, 1793, [(SAV, 'affected', ''), (FR1, 'party', '')],
     'French armies occupied Savoy (21 September 1792) and Nice; the Convention annexed Savoy as the department of Mont-Blanc (27 November 1792) and Nice (1793).', '法军占领萨伏依（1792年9月21日）与尼斯；国民公会将萨伏依并为勃朗峰省（1792年11月27日），继并尼斯（1793年）。', dict(source=SRC_S)),
    ('Armistice of Cherasco', '凯拉斯科停战协定', 'evt.treaty', 1796, 1796, [(SAV, 'party', ''), (FR1, 'party', '')],
     'Victor Amadeus III left the First Coalition after Bonaparte\'s victories (28 April 1796); the Treaty of Paris ceded Savoy and Nice.', '波拿巴获胜后维托里奥·阿梅代奥三世退出第一次反法同盟（1796年4月28日）；巴黎条约割让萨伏依与尼斯。', dict(wikidata='Q748110', source=SRC_S)),
    ('Abdication of Charles Emmanuel IV on the mainland', '卡洛·埃马努埃莱四世放弃大陆', 'evt.revolution', 1798, 1798, [(SAV, 'party', EN_), (FR1, 'party', '')],
     'Under French pressure Charles Emmanuel IV renounced his mainland states (9 December 1798) and left for Sardinia; the Piedmontese Republic was proclaimed (12 December), Piedmont annexed to France in 1802.', '迫于法国，卡洛·埃马努埃莱四世放弃大陆诸邦（1798年12月9日）前往撒丁；皮埃蒙特共和国宣告成立（12月12日），1802年皮埃蒙特并入法国。', dict(wikidata='Q1054910', source=SRC_S)),
    ('Return of Victor Emmanuel I to Turin', '维托里奥·埃马努埃莱一世返回都灵', 'evt.restoration', 1814, 1814, [(SAV, 'party', ST_)],
     'After Napoleon\'s fall Victor Emmanuel I re-entered Turin (20 May 1814); the Treaty of Paris returned eastern Savoy (30 May 1814) and the rest in 1815.', '拿破仑倒台后维托里奥·埃马努埃莱一世重入都灵（1814年5月20日）；巴黎条约归还萨伏依东部（1814年5月30日），余下部分于1815年归还。', dict(source=SRC_S)),
    ('Perfect Fusion', '完全融合', 'evt.unification', 1847, 1847, [(SAV, 'party', EN_), (SAR, 'party', '')],
     'Charles Albert merged the mainland states and the island of Sardinia into one kingdom with common laws and institutions (29 November 1847).', '卡洛·阿尔贝托将大陆诸邦与撒丁岛合为法律与制度统一之单一王国（1847年11月29日）。', dict(wikidata='Q943326', source=SRC_S)),
    # March of Tuscany
    ('Death of Beatrice of Bar', '巴尔的贝阿特丽丝之死', 'evt.succession', 1076, 1076, [(CAN, 'party', ST_)],
     'Matilda\'s mother and co-ruler Beatrice died (18 April 1076), weeks after the murder of Matilda\'s husband Godfrey the Hunchback; Matilda ruled the march and the Canossa lands alone.', '玛蒂尔达之母与共治者贝阿特丽丝卒（1076年4月18日），时距玛蒂尔达之夫“驼背”戈弗雷被杀仅数周；玛蒂尔达独治边区与卡诺莎领地。', dict(source=SRC_C)),
    ('Road to Canossa', '卡诺莎之行', 'evt.religious', 1077, 1077, [(CAN, 'party', '')],
     'Henry IV did penance before Matilda\'s castle of Canossa (January 1077) and was absolved by Gregory VII, her guest.', '亨利四世于玛蒂尔达之卡诺莎城堡前忏悔（1077年1月），获其宾客格列高利七世赦免。', dict(wikidata='Q325656', source=SRC_C)),
    ('Matilda\'s war with Henry IV', '玛蒂尔达对亨利四世之战', 'evt.war', 1080, 1097, [(CAN, 'party', PH_), (HRE, 'party', '')],
     'From Henry IV\'s second excommunication (1080) Matilda fought him in Lombardy and Emilia: defeated at Volta Mantovana (1080), victorious at Sorbara (1084) and before Canossa (1092), until he left Italy (1097).', '自亨利四世第二次被绝罚（1080年）起，玛蒂尔达于伦巴第与艾米利亚与之交战：沃尔塔曼托瓦纳战败（1080年），索尔巴拉（1084年）与卡诺莎城下（1092年）获胜，至其离开意大利（1097年）。', dict(source=SRC_C)),
    ('Battle of Volta Mantovana (1080)', '沃尔塔曼托瓦纳战役（1080年）', 'evt.battle', 1080, 1080, [(CAN, 'party', '')],
     'Henry IV\'s supporters defeated Matilda\'s troops near Mantua (October 1080).', '亨利四世之拥护者于曼托瓦附近击败玛蒂尔达之军（1080年10月）。', dict(wikidata='Q16531530', source=SRC_C)),
    ('Reconciliation of Matilda and Henry V', '玛蒂尔达与亨利五世之和解', 'evt.treaty', 1111, 1111, [(CAN, 'party', ''), (HRE, 'party', '')],
     'Matilda met Henry V at Bianello (May 1111); he made her imperial vicar and vice-queen in Liguria.', '玛蒂尔达于比亚内洛会见亨利五世（1111年5月）；亨利五世立其为利古里亚帝国代理人与副王。', dict(certainty=PR, source=SRC_C)),
    ('Death of Matilda of Tuscany', '托斯卡纳的玛蒂尔达之死', 'evt.succession', 1115, 1115, [(CAN, 'party', EN_), (HRE, 'party', '')],
     'Matilda died at Bondeno di Roncore (24 July 1115); Henry V claimed her lands, the papacy her donated allods, and the Tuscan cities governed themselves.', '玛蒂尔达卒于邦代诺迪龙科雷（1115年7月24日）；亨利五世索其领地，教廷索其所捐自主地，托斯卡纳诸城自治。', dict(source=SRC_C)),
    # Patria del Friuli
    ('Henry IV grants Friuli to the patriarch of Aquileia', '亨利四世以弗留利授予阿奎莱亚宗主教', 'evt.succession', 1077, 1077, [(FRI, 'party', ST_)],
     'At Pavia (3 April 1077), on his way back from Canossa, Henry IV invested Patriarch Sieghard with the county of Friuli, adding Carniola and Istria later that year.', '亨利四世自卡诺莎返途中于帕维亚（1077年4月3日）以弗留利伯国授予宗主教西格哈德，同年稍后再加卡尼奥拉与伊斯特拉。', dict(source=SRC_F)),
    ('Wolfger of Erla becomes patriarch', '埃尔拉的沃尔夫格任宗主教', 'evt.succession', 1204, 1204, [(FRI, 'party', PH_)],
     'Wolfger of Erla, bishop of Passau and diplomat of the Staufer, became patriarch (24 June 1204); the Istrian march was regained in 1209.', '帕绍主教、施陶芬家族之外交家埃尔拉的沃尔夫格任宗主教（1204年6月24日）；1209年复得伊斯特拉边区。', dict(source=SRC_F)),
    ('Gregory of Montelongo becomes patriarch', '蒙泰隆戈的格雷戈里奥任宗主教', 'evt.succession', 1251, 1251, [(FRI, 'party', PH_)],
     'Innocent IV made his legate Gregory of Montelongo patriarch (29 November 1251) after Frederick II\'s death: the see passed from the emperors\' to the popes\' choice.', '腓特烈二世卒后，英诺森四世立其使节蒙泰隆戈的格雷戈里奥为宗主教（1251年11月29日）：宗主教之选任由皇帝转归教宗。', dict(source=SRC_F)),
    ('Bertrand of Saint-Geniès becomes patriarch', '圣热尼耶斯的贝特朗任宗主教', 'evt.succession', 1334, 1334, [(FRI, 'party', PH_)],
     'John XXII appointed the jurist Bertrand of Saint-Geniès (4 July 1334), who restored the patriarchal state.', '约翰二十二世任命法学家圣热尼耶斯的贝特朗（1334年7月4日），彼复兴宗主教国。', dict(source=SRC_F)),
    ('Murder of Bertrand of Saint-Geniès', '圣热尼耶斯的贝特朗被杀', 'evt.assassination', 1350, 1350, [(FRI, 'party', PH_)],
     'Friulian nobles allied with the count of Görz killed the ninety-year-old patriarch near Spilimbergo (6 June 1350).', '与戈里齐亚伯爵结盟之弗留利贵族于斯皮林贝尔戈附近杀死九十岁之宗主教（1350年6月6日）。', dict(source=SRC_F)),
    ('Constitutiones Patriae Foriiulii', '《弗留利祖国宪章》', 'evt.constitution', 1355, 1355, [(FRI, 'party', '')],
     'The Friulian parliament codified the constitution of the Patria (March 1355), amended in 1366, 1368 and 1380 and kept by Venice until 1797.', '弗留利议会编纂祖国宪章（1355年3月），1366、1368与1380年修订，威尼斯沿用至1797年。', dict(source=SRC_F)),
    ('Friulian civil war over Philip of Alençon', '围绕阿朗松的菲利普之弗留利内战', 'evt.civil_war', 1381, 1388, [(FRI, 'party', PH_)],
     'Udine and its allies rejected the cardinal Philip of Alençon as administrator after Marquard\'s death (1381); Cividale, Padua and Venice took sides until his resignation (1387) and a new patriarch (1388).', '马夸德卒（1381年）后，乌迪内及其盟友拒绝枢机阿朗松的菲利普为管理者；奇维达莱、帕多瓦与威尼斯各有所助，至其辞职（1387年）与新宗主教就任（1388年）。', dict(certainty=PR, source=SRC_F)),
    ('Venetian conquest of Friuli', '威尼斯征服弗留利', 'evt.invasion', 1418, 1420, [(FRI, 'affected', EN_), (VEN, 'party', '')],
     'Venice took Cividale (23 July 1419) and Udine (7 June 1420) from Louis of Teck and Sigismund\'s allies, then Gemona, Venzone and the Istrian towns, and secularised the patriarch\'s lands (July 1420).', '威尼斯自泰克的路德维希与西吉斯蒙德之盟友手中取奇维达莱（1419年7月23日）与乌迪内（1420年6月7日），继取杰莫纳、文佐内与伊斯特拉诸城，并将宗主教领地世俗化（1420年7月）。', dict(source=SRC_F)),
    # Montferrat
    ('Division of the Aleramic march', '阿莱拉莫边区之分割', 'evt.partition', 1100, 1100, [(MOF, 'party', ST_)],
     'The march held in common by Aleramo\'s descendants was divided at the end of the 11th century: Rainier took Montferrat, Boniface del Vasto the southern lands with Savona (itwiki).', '阿莱拉莫后裔共有之边区于11世纪末分割：拉涅里取蒙费拉托，德尔瓦斯托的博尼法乔取包括萨沃纳之南部诸地（意大利文维基）。', dict(certainty=PR, start_precision=CI, end_precision=CI, source=SRC_M)),
    ('Death of William V of Montferrat', '蒙费拉托之威廉五世之死', 'evt.succession', 1191, 1191, [(MOF, 'party', PH_)],
     'William V died in the Holy Land (1191); his son Conrad, defender of Tyre, succeeded.', '威廉五世卒于圣地（1191年）；其子、提尔之守卫者康拉德继位。', dict(source=SRC_M)),
    ('Grant of Casale to the marquis of Montferrat', '卡萨莱授予蒙费拉托侯爵', 'evt.annexation', 1253, 1253, [(MOF, 'party', PH_)],
     'Conrad IV granted Boniface II the lordship of the commune of Casale Sant\'Evasio (1253), days before his death and William VII\'s accession.', '康拉德四世授予卜尼法斯二世卡萨莱圣埃瓦西奥公社之领主权（1253年），数日后卜尼法斯二世卒，威廉七世即位。', dict(certainty=PR, source=SRC_M)),
    ('Battle of Roccavione', '罗卡维奥内战役', 'evt.battle', 1275, 1275, [(MOF, 'party', '')],
     'William VII and the Ghibellines of Asti, Genoa and Pavia routed Charles of Anjou\'s army (10 November 1274/1275), driving the Angevins from Piedmont.', '威廉七世与阿斯蒂、热那亚及帕维亚之吉伯林派大败安茹之查理之军（1274/1275年11月10日），将安茹势力逐出皮埃蒙特。', dict(wikidata='Q4872192', certainty=PR, source=SRC_M)),
    ('Death of William VII of Montferrat', '蒙费拉托之威廉七世之死', 'evt.succession', 1292, 1292, [(MOF, 'party', PH_)],
     'The Alessandrians seized William VII during negotiations and let him die in an iron cage (6 February 1292); his son John I succeeded.', '亚历山德里亚人于谈判中擒获威廉七世，令其死于铁笼（1292年2月6日）；其子约翰一世继位。', dict(source=SRC_M)),
    ('Palaiologan succession in Montferrat', '帕里奥洛格斯家族继承蒙费拉托', 'evt.succession', 1305, 1306, [(MOF, 'party', PH_)],
     'John I died without heirs (January 1305) and named his sister Yolande-Irene\'s son; Theodore Palaiologos landed at Genoa and took the march (16 September 1306).', '约翰一世无嗣而卒（1305年1月），指定其姊约兰达-伊琳娜之子为继承人；狄奥多尔·帕里奥洛格斯于热那亚登陆并取得边区（1306年9月16日）。', dict(source=SRC_M)),
    ('Battle of Gamenario', '加梅纳里奥战役', 'evt.battle', 1345, 1345, [(MOF, 'party', '')],
     'John II of Montferrat and his allies defeated the Angevin seneschal of Piedmont at Gamenario (22 April 1345).', '蒙费拉托之约翰二世及其盟友于加梅纳里奥击败安茹之皮埃蒙特总管（1345年4月22日）。', dict(wikidata='Q3636441', source=SRC_M)),
    ('Death of John II of Montferrat', '蒙费拉托之约翰二世之死', 'evt.succession', 1372, 1372, [(MOF, 'party', PH_)],
     'John II died (20 March 1372); his young son Secondotto succeeded under Otto of Brunswick, and the Visconti kept Casale and the conquests.', '约翰二世卒（1372年3月20日）；其幼子塞孔多托在不伦瑞克的奥托辅佐下继位，维斯孔蒂家族保有卡萨莱与诸征服地。', dict(source=SRC_M)),
    ('Peace of 1435 and Casale made capital', '1435年和约与以卡萨莱为首府', 'evt.treaty', 1435, 1435, [(MOF, 'party', PH_), (SAV, 'party', '')],
     'Beaten by Milan and Savoy, John James ceded Chivasso to Savoy and accepted its protection; Casale became the capital (1434–1435).', '为米兰与萨伏依所败，约翰·雅各布割基瓦索予萨伏依并受其保护；卡萨莱成为首府（1434—1435年）。', dict(certainty=PR, source=SRC_M)),
    ('Extinction of the Palaiologi of Montferrat', '蒙费拉托帕里奥洛格斯家族之绝嗣', 'evt.succession', 1533, 1533, [(MOF, 'party', EN_), (HRE, 'party', '')],
     'John George died (30 April 1533); Charles V sequestered the march under an imperial captain until he granted it to the Gonzaga (1536).', '约翰·乔治卒（1533年4月30日）；查理五世以帝国长官扣管该边区，至1536年授予贡扎加家族。', dict(source=SRC_M))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    links = [(p_, ro or 'affected', mk) for p_, ro, mk in links]
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))
for eid, pid_, role, mk, nen, nzh, src in [
        ('E04356', SAV, 'affected', '', 'Humbert I swore fealty to Conrad II and received Maurienne and Chablais', '翁贝托一世向康拉德二世宣誓效忠，受封莫里耶讷与沙布莱', SRC_S),
        ('E04202', SAV, 'party', '', 'Savoy joined the Grand Alliance against France (1690–1696)', '萨伏依加入反法大同盟（1690—1696年）', SRC_S),
        ('E04249', SAV, 'party', '', 'Savoy changed sides to the Grand Alliance (1703)', '萨伏依转投大同盟（1703年）', SRC_S),
        ('E04557', SAV, 'party', PH_, 'Victor Amadeus II received Sicily with the royal title (1713)', '维托里奥·阿梅代奥二世获西西里与王号（1713年）', SRC_S),
        ('E04127', SAV, 'party', '', 'Charles Emmanuel III fought for Maria Theresa and gained Vigevano and Angera (1748)', '卡洛·埃马努埃莱三世为玛丽亚·特蕾莎作战，得维杰瓦诺与安杰拉（1748年）', SRC_S),
        ('E04225', SAV, 'party', '', 'The congress confirmed the restoration and added Genoa', '会议确认复辟并增予热那亚', SRC_S),
        ('E04115', FRI, 'affected', PH_, 'Canonical election of the patriarchs replaced imperial investiture with the ring and staff', '宗主教改依教规选举，取代皇帝以权戒与权杖之授职', SRC_F),
        ('E05040', FRI, 'party', '', 'Patriarch Marquard sided with Genoa, Padua and Hungary against Venice', '宗主教马夸德与热那亚、帕多瓦及匈牙利同盟对抗威尼斯', SRC_F),
        ('E03165', MOF, 'party', '', 'Boniface I of Montferrat led the Fourth Crusade and took Thessalonica as a kingdom', '蒙费拉托之卜尼法斯一世统率第四次十字军，以塞萨洛尼基为王国', SRC_M)]:
    d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=src)

# ------------------------------------------------------------------ 8. flags (§7c, strict): the banner of the arms of Savoy (notes/scripts/s266_flag_check.py)
for s, e, prim in ((1263, 1798, T), (1814, 1847, F)):
    d.add_flag(SAV, start=str(s), end=str(e), start_precision=CI if s == 1263 else X, end_precision=X, commons_file='Flag of Savoie.svg', name_en='Cross of Savoy',
               name_zh='萨伏依十字旗', evidence='attested', certainty=PR, source=SRC_S,
               note_en='The banner of the arms of Savoy, gules a cross argent (FOTW: "red with a white cross … since the Middle Ages"; WorldStatesmen: adopted c. 1263); the date of adoption is given '
                       'as the 13th or the 14th century; FERT was added at sea in the 18th century. '
                       + ('Split at the gap of 1798–1814 (§7c D3).' if s == 1263 else 'The same banner after the restoration, until the tricolour of 1848 (P00870).'),
               note_zh='萨伏依纹章之旗，红底白十字（FOTW：“红底白十字……自中世纪起”；WorldStatesmen：约1263年采用）；采用年代或作13世纪或作14世纪；18世纪海上加FERT字样。'
                       + ('于1798—1814年中断处分开（§7c D3）。' if s == 1263 else '复辟后沿用同一旗帜，至1848年三色旗（P00870）。'))

# ------------------------------------------------------------------ 9. administrations (W10)
AD = []
for kw in [
        dict(name_en='French Savoy and Piedmont', name_zh='法国占领之萨伏依与皮埃蒙特', type='military_occupation', start=1536, end=1559, admin_polity_ids=FRA, native_polity_id='', present_day_codes='FRA;ITA', certainty=C, source=SRC_S,
             note_en='Savoy (27 March 1536) and most of Piedmont (from 1 April 1536) occupied by Francis I and largely annexed to France as part of Dauphiné (June 1538), returned by the Treaty of Cateau-Cambrésis (1559; Turin in 1563). Savoy (P00702) continued at Vercelli and Nice (§3.3a), so no native polity is set.',
             note_zh='萨伏依（1536年3月27日）与皮埃蒙特大部（1536年4月1日起）为弗朗索瓦一世所占领，大部作为多菲内之一部并入法国（1538年6月），依卡托-康布雷齐和约归还（1559年；都灵于1563年）。此为萨伏依（P00702）之领地，萨伏依于韦尔切利与尼斯延续（§3.3a），故不设本土政体。'),
        dict(name_en='Imperial sequestration of Montferrat', name_zh='帝国扣管之蒙费拉托', type='military_occupation', start=1533, end=1536, admin_polity_ids=HRE, native_polity_id=MOF, present_day_codes='ITA', certainty=C, source=SRC_M,
             note_en='Sequestered by Charles V\'s government under the imperial captain Alvaro de Luna (May 1533 – 5 January 1536) while Savoy, Saluzzo and the Gonzaga disputed the succession (WorldStatesmen).',
             note_zh='萨伏依、萨卢佐与贡扎加家族争夺继承期间，由查理五世之政府以帝国长官阿尔瓦罗·德卢纳扣管（1533年5月—1536年1月5日）（WorldStatesmen）。'),
        dict(name_en='Venetian Friuli', name_zh='威尼斯之弗留利', type='colony', start=1420, end=1797, admin_polity_ids=VEN, native_polity_id=FRI, present_day_codes='ITA', certainty=C, source=SRC_F,
             note_en='The former patriarchal state governed by a Venetian lieutenant (luogotenente) at Udine with the Friulian parliament and the constitution of 1355, until the fall of Venice (1797); Görz kept Aquileia and the eastern lands.',
             note_zh='前宗主教国由驻乌迪内之威尼斯长官治理，保留弗留利议会与1355年宪章，至威尼斯灭亡（1797年）；戈里齐亚保有阿奎莱亚与东部诸地。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. records (exclusions.csv)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('French annexation of the Savoyard mainland (1798–1814)', '法国并吞萨伏依大陆诸邦（1798—1814年）', 1798, 1814, '', '', 'i1', SAV, SRC_S,
         'Tested (S266, D2 a): after Charles Emmanuel IV gave up the mainland (9 December 1798) Piedmont was a French client republic and from 1802 French departments, as Savoy and Nice '
         'had been since 1792; the Austro-Russian restoration of 1799–1800 governed in the king\'s name without the king, who stayed on Sardinia (P00870): the gap in P00702.',
         '已检验（S266，D2 a）：卡洛·埃马努埃莱四世放弃大陆（1798年12月9日）后，皮埃蒙特为法国之附庸共和国，1802年起为法国诸省，萨伏依与尼斯自1792年即如此；1799—1800年奥俄之复辟以国王名义治理而国王仍留撒丁（P00870）：P00702之中断。'),
        ('Savoy–Achaea lordship of Piedmont (1294–1418)', '萨伏依-阿卡亚之皮埃蒙特领地（1294—1418年）', 1294, 1418, '', '', 'i1', SAV, SRC_S,
         'Tested (S266): the Piedmontese lands given to Philip of Savoy (1294), whose line styled itself princes of Achaea, were an appanage held in fealty to the counts of Savoy, returning to Amadeus VIII on the line\'s extinction (1418); appanages are not polities (S260).',
         '已检验（S266）：授予萨伏依的菲利波（1294年）之皮埃蒙特诸地，其支系自称阿卡亚亲王，为向萨伏依伯爵效忠之封地，该支绝嗣后（1418年）归阿梅代奥八世；封地非政体（S260）。'),
        ('Gonzaga Montferrat (1536–1708)', '贡扎加家族之蒙费拉托（1536—1708年）', 1536, 1708, '', '', 'defer', MOF, SRC_M,
         'Deferred to B13c (S266, D4 a): Charles V granted Montferrat to Federico II Gonzaga of Mantua (1536), and it kept its own senate and laws to 1730 (WorldStatesmen: "fully incorporated into Mantua" in 1566); '
         'whether it was a realm in personal union with Mantua (v1.15) or a province of the Gonzaga state is tested with Mantua in B13c. Under D4 b P02181 runs to 1708.',
         '暂缓至B13c（S266，D4 a）：查理五世以蒙费拉托授予曼托瓦之费德里科二世·贡扎加（1536年），其保留自身元老院与法律至1730年（WorldStatesmen：1566年“完全并入曼托瓦”）；其为与曼托瓦共主之王国（v1.15）抑或贡扎加国家之一省，于B13c与曼托瓦一并检验。依D4 b则P02181延至1708年。'),
        ('March of Tuscany under royal and imperial margraves (812–1076, 1116–1197)', '王室与帝国所任边疆伯治下之托斯卡纳边区（812—1076、1116—1197年）', 812, 1197, '', '', 'i1', CAN, SRC_C,
         'Tested (S266, D6 a): before Matilda the margraves were appointed and deposed by the kings of Italy and the emperors (Hugh of Arles 931, Conrad II 1027); after her death Henry V and his '
         'successors named margraves and imperial vicars until the Tuscan League (1197): royal officials, not de facto independent (I1). Matilda\'s sole rule (1076–1115) is P02179.',
         '已检验（S266，D6 a）：玛蒂尔达以前，边疆伯由意大利国王与皇帝任免（931年阿尔勒的于格，1027年康拉德二世）；其卒后亨利五世及其继任者任命边疆伯与帝国代理人至托斯卡纳同盟（1197年）：为王室官员，非事实独立（I1）。玛蒂尔达独治时期（1076—1115年）为P02179。')]:
    XS.append(d.add_exclusion(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren, reason_zh=rzh))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
CW = [(SAV, 'County of Savoy', 'same', 'Q1232887', 'Snapshots 1260–1539 (15.0 to 36.0 thousand km²; date_check: no layer before 1260, and the duchy of 1416–1539 drawn under the same name)',
       '快照1260—1539年（1.50万至3.60万平方公里；date_check：1260年前无图层，1416—1539年之公国亦以同名绘出）'),
      (SAV, 'House of Savoy', 'same', 'Q200229', 'Snapshots 1564–1720 (19.3 to 67.3 thousand km²; 1713–1717 with Sicily, the personal union with P00867)',
       '快照1564—1720年（1.93万至6.73万平方公里；1713—1717年连同西西里，即与P00867之共主邦联）'),
      (FRI, 'Patriarchate of Aquileia', 'same', 'Q836894', 'Snapshots 1260–1449 (8.1 to 9.0 thousand km²; date_check: no layer before 1260, and 1422–1449 a remnant of 1.7 thousand km² after the Venetian conquest)',
       '快照1260—1449年（8100至9000平方公里；date_check：1260年前无图层，1422—1449年为威尼斯征服后约1700平方公里之残余）')]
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
FEU = g('C', 'Feudal lordship with a small court.', '小宫廷之封建统治。')
ALP = g('C', 'Alpine passes, tolls and pastoral farming.', '阿尔卑斯山口、通行税与畜牧农业。')
AGR = g('C', 'Agrarian lordship.', '农业领地。')
PLG = g('D', 'Plague and famine.', '瘟疫与饥荒。')
RT = {
  SAV: [CC(ALP, SMW, OC, NT, FEU, ORD),
        CC(ALP, SMW, OC, NT, FEU, ORD),
        CC(ALP, g('C', 'Gains in Vaud and Piedmont.', '于沃州与皮埃蒙特之所得。'), OC, NT, g('C', 'Franchises granted to the towns.', '授予诸城特许。'), ORD),
        CC(ALP, g('B', 'Peter II\'s campaigns in Vaud and the Valais.', '彼得罗二世于沃州与瓦莱之征战。'), OC, g('B', 'Master James\'s castles, later built for Edward I.', '詹姆斯大师之城堡，后为爱德华一世所建。'), g('B', 'Peter II\'s statutes and castellanies.', '彼得罗二世之法规与城堡辖区。'), ORD),
        CC(ALP, SMW, OC, NT, g('C', 'Castellanies and a chamber of accounts.', '城堡辖区与审计院。'), ORD),
        CC(ALP, g('B', 'The Green Count\'s crusade and Piedmontese gains.', '绿伯爵之十字军与皮埃蒙特之所得。'), OC, NT, g('C', 'Councils at Chambéry and Turin.', '尚贝里与都灵之议事会。'), PLG),
        CC(g('B', 'Geneva, Nice and Piedmont united.', '统一日内瓦、尼斯与皮埃蒙特。'), SMW, g('B', 'Jaquerio and the court of Ripaille.', '雅凯里奥与里帕伊宫廷。'), NT, g('B', 'The Statuta Sabaudiae (1430).', '《萨伏依法典》（1430年）。'), ORD),
        CC(g('C', 'A transit state between France and Italy.', '法国与意大利间之过境国。'), g('D', 'Lands lost to the Swiss; French tutelage.', '失地于瑞士；受法国监护。'), OC, NT, g('D', 'Regencies and minors.', '摄政与幼主。'), ORD),
        CC(g('D', 'Most revenues in French hands.', '大部分收入落入法国之手。'), g('D', 'Held only Nice, Aosta and Vercelli.', '仅保有尼斯、奥斯塔与韦尔切利。'), OC, NT, g('D', 'A government in exile.', '流亡政府。'), g('D', 'War and occupation.', '战争与占领。')),
        CC(g('C', 'Recovery after the occupation.', '占领后之恢复。'), g('B', 'A standing militia and wars over Saluzzo and Montferrat.', '常备民兵及争萨卢佐与蒙费拉托之战。'), g('B', 'Turin rebuilt as a capital.', '都灵重建为首都。'), NT, g('B', 'Emmanuel Philibert\'s centralised state.', '埃马努埃尔·菲利贝尔之集权国家。'), ORD),
        CC(g('C', 'War and plague.', '战争与瘟疫。'), g('B', 'The defence of Turin (1706).', '都灵保卫战（1706年）。'), g('B', 'Guarini, Juvarra\'s beginnings and Venaria.', '瓜里尼、尤瓦拉之始与韦纳里亚宫。'), NT, g('C', 'Regencies and civil war, then a strong duke.', '摄政与内战，后有强主。'), g('D', 'The plague of 1630 and the Waldensian massacre.', '1630年瘟疫与瓦勒度派屠杀。')),
        CC(g('B', 'Silk and a reformed fisc.', '丝绸业与改革之财政。'), g('B', 'Assietta (1747) and a disciplined army.', '阿谢塔（1747年）与纪律严明之军队。'), g('B', 'Juvarra\'s Superga and Stupinigi.', '尤瓦拉之苏佩尔加与斯图皮尼吉。'), NT,
           g('A', 'Victor Amadeus II\'s Royal Constitutions and cadastre, a model absolutist state.', '维托里奥·阿梅代奥二世之《王国宪章》与地籍，模范之专制国家。'), ORD),
        CC(g('B', 'Silk exports.', '丝绸出口。'), g('D', 'Defeated by Bonaparte (1796).', '为波拿巴所败（1796年）。'), OC, NT, g('C', 'An absolute court under revolutionary pressure.', '革命压力下之专制宫廷。'), ORD),
        CC(g('B', 'Genoa\'s port and early railways.', '热那亚港与早期铁路。'), SMW, OC, NT, g('C', 'Restored absolutism, then Charles Albert\'s codes.', '复辟之专制，后有卡洛·阿尔贝托之法典。'), ORD)],
  CAN: [CC(g('B', 'The wealth of the Po valley and Tuscany.', '波河流域与托斯卡纳之财富。'), g('B', 'Held out for seventeen years against Henry IV.', '抵御亨利四世十七年。'), g('B', 'Donizo and the reform monasteries.', '多尼佐与改革派修道院。'), NT, FEU, ORD),
        CC(g('B', 'The wealth of the Po valley and Tuscany.', '波河流域与托斯卡纳之财富。'), SMW, g('B', 'Patron of Irnerius\'s school at Bologna.', '伊尔内留斯博洛尼亚学派之赞助者。'), NT, g('C', 'An ageing margravine and rising communes.', '年迈之女边疆伯与兴起之公社。'), ORD)],
  FRI: [CC(AGR, SMW, OC, NT, g('C', 'Imperial prelates with ministeriales.', '帝国高级教士与家臣。'), ORD),
        CC(AGR, SMW, OC, NT, g('C', 'Patriarchs against the advocates of Görz.', '宗主教对抗戈里齐亚之护教伯。'), ORD),
        CC(g('B', 'Trade on the roads to Germany.', '通往德意志诸路之贸易。'), SMW, g('B', 'Courtly culture under Wolfger.', '沃尔夫格时之宫廷文化。'), NT, g('C', 'Early assemblies of the estates.', '早期等级会议。'), ORD),
        CC(AGR, SMW, OC, NT, g('C', 'The parliament regularised amid feuds.', '世仇中议会制度化。'), ORD),
        CC(AGR, SMW, OC, NT, g('B', 'Bertrand\'s restoration of order.', '贝特朗恢复秩序。'), ORD),
        CC(AGR, SMW, OC, NT, g('B', 'The constitution of 1355.', '1355年宪章。'), PLG),
        CC(AGR, g('D', 'Civil war, then conquest by Venice.', '内战，继为威尼斯所征服。'), OC, NT, g('D', 'Disputed patriarchs and civil war.', '争议之宗主教与内战。'), ORD)],
  MOF: [CC(AGR, SMW, OC, NT, FEU, ORD),
        CC(AGR, g('B', 'Crusade leaders and the conquest of Thessalonica.', '十字军领袖与征服塞萨洛尼基。'), g('B', 'Troubadours at the court (Raimbaut de Vaqueiras).', '宫廷中之吟游诗人（兰博·德瓦凯拉斯）。'), NT, FEU, ORD),
        CC(AGR, g('B', 'Roccavione and the lordship of the Ghibelline cities.', '罗卡维奥内与吉伯林派诸城之领主权。'), OC, NT, FEU, ORD),
        CC(AGR, SMW, OC, NT, FEU, ORD),
        CC(AGR, g('B', 'John II\'s conquests and Gamenario.', '约翰二世之征服与加梅纳里奥。'), OC, NT, FEU, PLG),
        CC(AGR, SMW, OC, NT, FEU, ORD),
        CC(g('C', 'Wine and agriculture.', '葡萄酒与农业。'), SMW, OC, NT, g('C', 'A Renaissance court at Casale.', '卡萨莱之文艺复兴宫廷。'), ORD)]}
SRC_R = {SAV: SRC_S, CAN: SRC_C, FRI: SRC_F, MOF: SRC_M}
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
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
