"""S267 — S3-G11-B13c: the signorie of Imperial and Papal Italy (standards v1.58; S250 screening R1 b, batch plan B13; B13 split into
B13a/B13b/B13c by Xuhui on 2026-11-23). Treats the Este state (P00725 Modena and P00739 Ferrara, screening C083), the Duchy of Urbino
(P00719) and, by the F3 tests of R1 b, Mantua (C060), Rimini, Bologna and Perugia (C069), the Marquisate of Saluzzo (C069) and the
Gonzaga Montferrat deferred in S266 (X1107); the other communes and signorie of C069 are recorded.
Every legacy ruler row checked against WorldStatesmen ("Italian States" A–N: Ferrara, Modena, Mantua, Montferrat; P–V: Urbino, Rimini,
Saluzzo) and enwiki/itwiki; re-phasing, dated attributes, codes, per-phase measures, events, the flag check, relations, a personal union,
administrations (W10), records, crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S267). Report notes/sessions/2026-11-23-S267-G11-B13c.md. Template: changes/S266_G11_B13b.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Este state: 'a' one polity (the Este lands governed from one court: P00725 continues from 1288, P00739 Ferrara retired into it,
     union U0016 dropped) | 'b' two polities (Ferrara P00739 from 1288 to 1597 and Modena P00725 from 1452, in personal union 1452–1597).
  D2 The Este start: 'a' 1288, when Obizzo II was made lord of Modena (F3: another city), nominal start 1264 | 'b' 1264 (Obizzo's
     perpetual lordship of Ferrara with the Este lands of the Polesine).
  D3 The Este occupations of the 18th century: 'a' gaps 1734–1736 (French commanders, the duke abroad) and 1742–1749 (an Austrian
     administrator-general), the 1702–1706 occupation a phase (the duke's regent governed Modena) | 'b' no gaps (the legacy reading).
  D4 Mantua's start: 'a' 1335, when the Gonzaga took Reggio (held to 1371; F3) | 'b' 1530 (the ducal state; the screening's fallback).
  D5 Gonzaga Montferrat (X1107): 'a' P02181 resumes 1536–1566 under Margaret Palaiologina (the heir, recognised 1536) in personal union
     with Mantua, then incorporated (X1107 re-tested i1 for 1566–1708) | 'b' X1107 i1 for 1536–1708 (no second span).
  D6 Urbino's start: 'a' 1376, when Cagli joined Antonio II's state (F3; Gubbio 1384) | 'b' 1443 (the legacy start, the ducal title).
  D7 The Malatesta of Rimini: 'a' a polity 1355–1500 (Albornoz's vicariate of Rimini, Pesaro, Fano and Fossombrone: F3) | 'b' recorded
     `filter` (a family consortium of papal vicars).
  D8 The Marquisate of Saluzzo: 'a' a polity 1142–1487, 1490–1548 (a territorial march as Montferrat, S266 D3 a) | 'b' recorded `filter`
     (the screening's C069 list).

Run from the repo root:  python changes/S267_G11_B13c.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S267')
DATE = '2026-11-23'
W, IT, CLIO = 'enwiki', 'itwiki', 'cliopatria'
SE = 'reg.south_europe'
EST, FER, URB, MOF = 'P00725', 'P00739', 'P00719', 'P02181'
HRE, PAP, VEN, FRA, AUT, SAR, SAV, FR1 = 'P00338', 'P00317', 'P00297', 'P00339', 'P00726', 'P00870', 'P00702', 'P00904'
TAG = ('S3-G11-B13c (S267): ', 'S3-G11-B13c（S267）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, RIV = 'monarch', 'regent', 'rival_claimant'
CNT, DUKE, MRQ, SIG, RG = 'title.count_bojue', 'title.duke_gongjue', 'title.marquis_houjue', 'title.signore', 'title.regent_shezheng'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    WS_A=('ws_italy_b13c', 'WorldStatesmen.org, "Italian States" (A–N), the Ferrara, Modena, Mantua, Montferrat, Mirandola and Novellara sections (chronology and rulers) (read in the built-in browser, S267)',
          'https://www.worldstatesmen.org/Italy_states.htm',
          'Ferrara: 1208 lordship; 17 Feb 1264 hereditary rule of the Este; 10 Oct 1308 – 28 Aug 1309 ceded to Venice; 28 Aug 1309 – 22 Aug 1317 papal rule; 22 Aug 1317 restored to the Este; '
          '14 Apr 1471 duchy; 16 Jan 1598 annexed to the Papal State; lords from 1352 with days (Aldobrandino III to Borso). Modena: 15 Dec 1288 – 26 Jan 1306 Este lordship; '
          '13 May 1336 – 18 May 1452 a possession of Ferrara; 18 May 1452 duchy under Este rule from Ferrara; 1510–1527 papal and imperial occupation; 30 Jan 1598 the residence moved to Modena; '
          '30 Jul 1702 regency (Taddeo Rangoni), 1 Aug 1702 – 20 Nov 1706 French occupation; 14 Jul 1734 the duke in exile, 20 Jul 1734 – 23 May 1736 French occupation; '
          '19 May 1742 – 11 Feb 1749 Austrian occupation (administrator-general Beltrame Cristiani); 6 Oct 1796 French occupation, Cispadane Republic; 9 Feb 1814 restored; '
          '11 Jun 1859 the duke flees; dukes 1598–1859 with days. Mantua: 16 Aug 1328 – 30 Jun 1708 the Gonzaga; 22 Sep 1433 marquisate; 8 Apr 1530 duchy; 6 Apr 1631 vassal of Austria '
          '(Cherasco); 21 Jan 1707 the duke leaves, French then (2 Apr 1707) Austrian occupation; 30 Jun 1708 deposed; lords, marquises, dukes and regents with days. Montferrat: '
          '30 Apr 1533 – 28 Dec 1566 Margherita (recognised by imperial diploma 3 Nov 1536); marries the Gonzaga duke (agreed 3 Sep 1536); fully incorporated into Mantua on her death '
          '(28 Dec 1566). Novellara: 17 May 1371 Feltrino Gonzaga of Reggio forced to sell Reggio to Bernabò Visconti. Mirandola: 1321–1354 union with Mantua.'),
    WS_P=('ws_italy2_b13c', 'WorldStatesmen.org, "Italian States" (P–V), the Rimini, Saluzzo and Urbino sections (chronology and rulers) (read in the built-in browser, S267)',
          'https://www.worldstatesmen.org/Italy_states2.htm',
          'Rimini: 13 Dec 1295 lordship; 1331–1333 papal rule; Cesena 1315–1334 and 1378–1465; 10 Oct 1500 – 6 Sep 1503 Cesare Borgia; 1503–1509 Venice; papal from 1509; brief returns '
          '1522–1523 and 1527–1528; lords from 1335 with days. Saluzzo: 22 Dec 1142 margraviate; 7 Apr 1487 – 20 Aug 1490 occupied by Piedmont; 1537 French occupation (eight months); '
          '29 Jul 1548 annexed by France; 1588 Savoy; margraves and regents with days. Urbino: 1234–1508 the Montefeltro; papal rule 1286–1289, 1322–1324, 26 Jul 1355 – 24 Dec 1375; '
          '26 Apr 1443 duchy; 24 Jul 1444 – 23 Aug 1474 count again; Apr – Oct 1502 Cesare Borgia; 15 Oct 1516 – 18 May 1522 given to the Medici; Pesaro the capital 1523–1631; '
          '1 Jan 1625 papal rule; 12 May 1631 formally annexed; lords, counts and dukes with days.'),
    BR=('britannica_signorie_b13c', 'Encyclopaedia Britannica, "House of Este" and "Gonzaga Dynasty"; encyclopedia.com "Este" and "Gonzaga" (read through search extracts, S267)',
        'https://www.britannica.com/topic/House-of-Este',
        'Britannica: in 1264 Obizzo II was created perpetual lord by the people of Ferrara; he had himself chosen lord of Modena in 1288 and of Reggio in 1289; Borso duke of Modena and '
        'Reggio (1452) and of Ferrara (1471). Gonzaga: Luigi I supplanted Passerino Bonacolsi as lord of Mantua in August 1328; in July 1335 his son Guido wrested Reggio from the '
        'Scaligeri, and the Gonzaga held it until 1371; marquess 1433, duke 1530; Montferrat and Casale 1536–1707. Encyclopedia.com: Azzo VIII lost Modena and Reggio in 1306; Ferrara '
        'came into Angevin hands; in 1317 Rinaldo regained Ferrara as a fief of the pope.'),
    LS=('enwiki_itwiki_signorie_b13c', 'English Wikipedia, "House of Este", "Duchy of Ferrara", "Duchy of Modena and Reggio", "Obizzo II d\'Este", "Azzo VIII d\'Este", the lords\' articles, '
        '"House of Malatesta", "Antonio II da Montefeltro", "Reggio Emilia"; Italian Wikipedia, "Signoria di Ferrara", "Sovrani di Mantova" (wikitext tables), "Signoria di Rimini", '
        '"Malatesta", "Malatesta III Malatesta", "Antonio II da Montefeltro", "Cagli", "Gubbio", "Marchesato di Saluzzo", "Storia di Bologna", "Storia di Perugia" (read through the APIs, S267)',
        'https://it.wikipedia.org/wiki/Sovrani_di_Mantova',
        'Mantua: the Gonzaga captains, marquises and dukes 1328–1708 with days. Rimini: the Malatesta lordship 1295–1528; 1355 apostolic vicariate over Rimini, Pesaro, Fano and Fossombrone. '
        'Urbino: Antonio retook Urbino on 24 December 1375; Cagli joined the Montefeltro state on equal terms (1376); Gubbio gave itself to the Montefeltro (1384). Saluzzo: the Del Vasto '
        'marquises from 1142; after 1494 France treated the march as ally, then protectorate and vassal.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC_E = ';'.join((W, IT, LS, WS_A, BR))
SRC_M = ';'.join((W, IT, LS, WS_A, BR))
SRC_U = ';'.join((W, IT, LS, WS_P))
SRC_R = ';'.join((W, IT, LS, WS_P))
SRC_S = ';'.join((W, IT, LS, WS_P))
SRC_MO = ';'.join((W, IT, WS_A, BR))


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
d.add_term('titles', id='title.marchioness', en='Marchioness', zh='女侯爵', note_en='A woman holding a march or marquisate in her own right (Margaret Palaiologina of Montferrat)',
           note_zh='以本人名义领有边区或侯爵领之女性（蒙费拉托之玛格丽塔·帕里奥洛吉娜）', gender='f', source=W)
for id_, en, zh, nen, nzh, men, mzh, lat, lon, q in [
        ('place.mantua', 'Mantua', '曼托瓦', 'Seat of the Gonzaga captains, marquises and dukes (1328–1707)', '贡扎加家族长官、侯爵与公爵之驻地（1328—1707年）', 'Mantua, Lombardy', '伦巴第大区曼托瓦', '45.15638889', '10.79166667', 'Q6247'),
        ('place.rimini', 'Rimini', '里米尼', 'Seat of the Malatesta lords (1295–1500)', '马拉泰斯塔家族领主之驻地（1295—1500年）', 'Rimini, Emilia-Romagna', '艾米利亚-罗马涅大区里米尼', '44.05944444', '12.56833333', 'Q13369'),
        ('place.saluzzo', 'Saluzzo', '萨卢佐', 'Seat of the marquises of Saluzzo (1142–1548)', '萨卢佐侯爵之驻地（1142—1548年）', 'Saluzzo, Piedmont', '皮埃蒙特大区萨卢佐', '44.65', '7.48333333', 'Q20454'),
        ('place.pesaro', 'Pesaro', '佩萨罗', 'Capital of the della Rovere dukes of Urbino (1523–1631)', '德拉·罗韦雷家族乌尔比诺公爵之首府（1523—1631年）', 'Pesaro, Marche', '马尔凯大区佩萨罗', '43.91666667', '12.9', 'Q13134')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country='ITA', lat=g_(lat), lon=g_(lon), wikidata=q, source=W)
for pl, lat, lon, q in (('place.ferrara', '44.8392', '11.6175', 'Q13362'), ('place.modena', '44.64694444', '10.92555556', 'Q279'), ('place.urbino', '43.72638889', '12.63638889', 'Q2759')):
    d.set_term('places', pl, lat=g_(lat), lon=g_(lon), wikidata=q, source=W, reason='coordinates and QID from the enwiki API (S267)')

# ------------------------------------------------------------------ 1. the Este state (D1 a: one polity; D2 a: from 1288; D3 a: gaps 1734–1736 and 1742–1749)
assert [(s['start'], s['end']) for s in sorted(d.spans(EST), key=lambda s: int(s['start']))] == [('1452', '1796'), ('1814', '1859')]
assert [(s['start'], s['end']) for s in d.spans(FER)] == [('1471', '1597')]
# Ferrara's five duke rows duplicate Modena's (R014365–R014368 and Borso): checked, then retired with the polity
for rid, name in (('R014586', 'Borso d\'Este'), ('R014587', 'Ercole I d\'Este'), ('R014588', 'Alfonso I d\'Este'), ('R014589', 'Ercole II d\'Este'), ('R014590', 'Alfonso II d\'Este')):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r['polity_id'] == FER and r['name_en'] == name, (rid, r['name_en'])
d.remove_polity(FER, source=SRC_E,
                reason_en='S267 D1 a: the Duchy of Ferrara was the seat of the one Este state (Ferrara, Modena, Reggio) governed from one court; merged into P00725 (Este state, 1288–1859), whose rows hold the same dukes',
                reason_zh='S267 D1 a：费拉拉公国为由同一宫廷治理之埃斯特国家（费拉拉、摩德纳、雷焦）之都城所在；并入P00725（埃斯特国家，1288—1859年），该处已有相同诸公爵')
for r in d.t['retired_ids']:
    if r['id'] == FER:
        r['replaced_by'] = EST
d._touch('retired_ids')
d._note('set_retired', FER, 'replaced_by -> P00725 (merged, D1 a)', SRC_E)
U16 = next(u for u in d.t['unions'] if u['union_id'] == 'U0016')
assert not [m for m in d.t['union_members'] if m['union_id'] == 'U0016' and m['polity_id'] != EST]
for m in [m for m in d.t['union_members'] if m['union_id'] == 'U0016']:
    d._note('delete_row', 'U0016', f'union_members: {m} (D1 a: one Este polity)', SRC_E); d.t['union_members'].remove(m)
d._note('delete_row', 'U0016', f'unions: {U16} (D1 a: one Este polity)', SRC_E)
d.t['unions'].remove(U16)
d.t['retired_ids'].append({'id': 'U0016', 'replaced_by': '', 'reason_en': 'S267 D1 a: Ferrara and Modena are one Este polity (P00725); no personal union',
                           'reason_zh': 'S267 D1 a：费拉拉与摩德纳为同一埃斯特政体（P00725）；非共主邦联', 'session': 'S267'})
d._touch('unions', 'union_members', 'retired_ids')

d.set_polity(EST, source=SRC_E, enwiki='Duchy of Modena and Reggio', wikidata='Q252580', founder_en='Obizzo II d\'Este', founder_zh='奥比佐二世·德·埃斯特', present_day_codes='ITA')
d.set_span(EST, 1, start=1288, source=SRC_E)
d.add_gap(EST, last_year=1308, resume_year=1317, source=SRC_E, reason_en='Ferrara ceded to Venice (10 October 1308) and under papal rule (28 August 1309 – 22 August 1317); Modena and Reggio lost in 1306')
d.add_gap(EST, last_year=1734, resume_year=1736, source=SRC_E, reason_en='French occupation of Modena and Reggio (20 July 1734 – 23 May 1736), the duke in exile (D3 a)')
d.add_gap(EST, last_year=1742, resume_year=1749, source=SRC_E, reason_en='Austrian occupation under an administrator-general (19 May 1742 – 11 February 1749), the duke with the Spanish army (D3 a)')
SPS = sorted(d.spans(EST), key=lambda s: int(s['start']))
assert [(s['start'], s['end']) for s in SPS] == [('1288', '1308'), ('1317', '1734'), ('1736', '1742'), ('1749', '1796'), ('1814', '1859')], [(s['start'], s['end']) for s in SPS]
E_NOTES = [
    (X, X, C,
     TAG[0] + 'The Este state, counted from 15 December 1288, when Obizzo II, perpetual lord of Ferrara since 1264, was chosen lord of Modena (Reggio followed in 1289): F3, '
     'another city held (S250 R1 b; the S265 D1 a reading; D2 a; D2 b: 1264). Ferrara was a papal fief, Modena and Reggio imperial ones, but the Este governed them from one court and '
     'chancery at Ferrara (WorldStatesmen: Modena "a possession of Ferrara" 1336–1452 and a duchy "under d\'Este rule from Ferrara"), so the duchies of Modena and Reggio (1452) and '
     'Ferrara (1471) are elevations of one state (v1.19), not a personal union (D1 a; P00739 retired into this polity). Modena and Reggio rebelled in January 1306; the span breaks when '
     'Fresco d\'Este ceded Ferrara to Venice (10 October 1308; Britannica: Ferrara came into Angevin hands). Nominal start: 1264 (Obizzo II proclaimed perpetual lord of Ferrara; '
     'Ferrara alone fails F3).',
     TAG[1] + '埃斯特国家，自1288年12月15日起算，是年自1264年起为费拉拉终身领主之奥比佐二世被推为摩德纳领主（1289年继得雷焦）：F3，据有另一城市（S250 R1 b；依S265 D1 a之解读；'
     'D2 a；D2 b：1264年）。费拉拉为教宗封地，摩德纳与雷焦为帝国封地，然埃斯特家族以费拉拉之同一宫廷与文书院治理之（WorldStatesmen：1336—1452年摩德纳为“费拉拉之属地”，'
     '其公国“由埃斯特家族自费拉拉统治”），故摩德纳与雷焦公国（1452年）及费拉拉公国（1471年）为同一国家之晋封（v1.19），非共主邦联（D1 a；P00739并入本政体）。1306年1月摩德纳与雷焦叛离；'
     '1308年10月10日弗雷斯科·德·埃斯特将费拉拉让予威尼斯时中断（不列颠百科：费拉拉落入安茹家族之手）。名义起始：1264年（奥比佐二世被推为费拉拉终身领主；仅费拉拉一城不合F3）。'),
    (X, X, C,
     'After a gap (1308–1317: Ferrara ceded to Venice, then under papal rule through Robert of Naples\'s vicars), the Ferrarese rose and recalled the Este (22 August 1317): Rinaldo II, '
     'Obizzo III and Niccolò I, grandsons of Obizzo II (§3.3: the same house, nine years); papal vicars from 1329/1332 (Britannica: Rinaldo regained Ferrara as a fief of the pope). Modena '
     'again from 1336, Reggio from 1409; the court moved from Ferrara to Modena when Clement VIII took Ferrara (January 1598). The French occupation of 1702–1706 is a phase: the duke\'s '
     'regent Taddeo Rangoni governed Modena under the garrison (D3 a). The span breaks when Rinaldo III fled the French (14 July 1734; D3 a).',
     '经中断（1308—1317年：费拉拉让予威尼斯，继由那不勒斯之罗贝尔之代理人代教宗统治）后，费拉拉人起事召回埃斯特家族（1317年8月22日）：奥比佐二世之孙里纳尔多二世、奥比佐三世与尼科洛一世'
     '（§3.3：同一家族，九年）；1329/1332年起为教宗代理人（不列颠百科：里纳尔多以教宗封地复得费拉拉）。1336年复得摩德纳，1409年复得雷焦；克雷芒八世取费拉拉时（1598年1月）宫廷自费拉拉迁至摩德纳。'
     '1702—1706年法国占领为一阶段：公爵之摄政塔代奥·兰戈尼在驻军下治理摩德纳（D3 a）。1734年7月14日里纳尔多三世逃避法军时中断（D3 a）。'),
    (X, X, PR,
     'After a gap (1734–1736: French occupation of Modena and Reggio during the War of the Polish Succession, the duke in exile), Rinaldo III was restored (24 May 1736; §3.3: the same duke). '
     'The span breaks when Austrian and Sardinian troops occupied the duchy (19 May 1742; D3 a).',
     '经中断（1734—1736年：波兰王位继承战争中法国占领摩德纳与雷焦，公爵流亡）后，里纳尔多三世复位（1736年5月24日；§3.3：同一公爵）。1742年5月19日奥地利与撒丁军队占领公国时中断（D3 a）。'),
    (X, X, PR,
     'After a gap (1742–1749: Austrian occupation under the administrator-general Beltrame Cristiani while Francesco III fought with the Spanish army), Francesco III was restored by the '
     'Treaty of Aix-la-Chapelle (October 1748; Modena reoccupied 21 January – 11 February 1749; §3.3). The span breaks with the French conquest and the Cispadane Republic (October 1796).',
     '经中断（1742—1749年：弗朗切斯科三世随西班牙军作战期间，奥地利以总管贝尔特拉梅·克里斯蒂亚尼治理）后，依亚琛条约（1748年10月）弗朗切斯科三世复位（1749年1月21日—2月11日重占摩德纳；'
     '§3.3）。1796年10月法国征服并建奇斯帕达纳共和国时中断。'),
    (X, X, C,
     'After a gap (1796–1814: Cispadane and Cisalpine republics, then the Italian Republic and the Kingdom of Italy), Francis IV of Austria-Este was restored (9 February 1814), heir through '
     'his mother Maria Beatrice d\'Este (§3.2); Massa and Carrara (1829) and Guastalla (1848) inherited. Ends when Francis V left with the Austrian army (11 June 1859) and Modena was '
     'annexed to Sardinia (20 August 1859; plebiscite of March 1860).',
     '经中断（1796—1814年：奇斯帕达纳与奇萨尔皮纳共和国，继为意大利共和国与意大利王国）后，奥地利-埃斯特之弗朗切斯科四世经其母玛丽亚·贝亚特丽丝·德·埃斯特之继承权复位（1814年2月9日；§3.2）；'
     '继承马萨与卡拉拉（1829年）及瓜斯塔拉（1848年）。1859年6月11日弗朗切斯科五世随奥军离开、摩德纳并入撒丁（1859年8月20日；1860年3月公投）而止。')]
for i, (sp, ep, cert, nen, nzh) in enumerate(E_NOTES, 1):
    d.set_span(EST, i, start_precision=sp, end_precision=ep, certainty=cert, note_en=nen, note_zh=nzh, source=SRC_E)

# ------------------------------------------------------------------ 1b. Urbino (D6 a: from 1376; ends 1625 at the devolution, nominal end 1631)
assert [(s['start'], s['end']) for s in sorted(d.spans(URB), key=lambda s: int(s['start']))] == [('1443', '1516'), ('1521', '1631')]
d.set_polity(URB, source=SRC_U, enwiki='Duchy of Urbino', wikidata='Q649202', founder_en='Antonio II da Montefeltro', founder_zh='安东尼奥二世·达·蒙泰费尔特罗', present_day_codes='ITA')
d.set_span(URB, 1, start=1376, start_precision=X, end_precision=X, certainty=C, source=SRC_U,
           note_en=TAG[0] + 'The Montefeltro state, counted from 1376, when Cagli entered it on equal terms with Urbino, which Antonio II had retaken from the papal legate on 24 December 1375 '
           '(itwiki "Cagli"; WorldStatesmen): F3, another city held; Gubbio gave itself to Antonio in 1384 (S250 R1 b; the S265 D1 a reading; D6 a; D6 b: 1443, the legacy start at the '
           'ducal title). The duchy (1443, again from 1474) is an elevation (v1.19). Cesare Borgia held Urbino from April to October 1502 (under a year, §3.3a). The span breaks when Leo X '
           'deprived Francesco Maria I and gave the duchy to Lorenzo de\' Medici (15 October 1516). Nominal start: 1234 (the Montefeltro lords of Urbino; papal rule 1286–1289, 1322–1324 '
           'and 1355–1375, and Urbino alone fails F3).',
           note_zh=TAG[1] + '蒙泰费尔特罗国家，自1376年起算，是年卡利以与乌尔比诺平等之地位加入，乌尔比诺则于1375年12月24日为安东尼奥二世自教宗特使手中夺回（意大利文维基“卡利”；WorldStatesmen）：'
           'F3，据有另一城市；1384年古比奥归附安东尼奥（S250 R1 b；依S265 D1 a之解读；D6 a；D6 b：1443年，既有数据以公爵头衔起算）。公国（1443年，1474年再封）为晋封（v1.19）。'
           '切萨雷·波吉亚于1502年4月至10月据有乌尔比诺（不足一年，§3.3a）。1516年10月15日利奥十世褫夺弗朗切斯科·马里亚一世并以公国授洛伦佐·德·美第奇时中断。'
           '名义起始：1234年（蒙泰费尔特罗家族为乌尔比诺领主；1286—1289、1322—1324与1355—1375年为教宗统治，且乌尔比诺一城不合F3）。')
d.set_span(URB, 2, end=1625, start_precision=X, end_precision=X, certainty=C, source=SRC_U,
           note_en='After a gap (1516–1521: the Medici duchy of Lorenzo de\' Medici, then papal governors; the War of Urbino 1517), Francesco Maria I della Rovere retook the duchy after Leo X\'s '
           'death (§3.3: the same duke, five years); Pesaro the capital from 1523. Ends when the childless Francesco Maria II handed the government to the papal governor (1 January 1625; '
           'WorldStatesmen: "under rule of Papal State"). Nominal end: 1631 (his death and the formal annexation to the Papal States).',
           note_zh='经中断（1516—1521年：洛伦佐·德·美第奇之美第奇公国，继为教宗总督；1517年乌尔比诺战争）后，利奥十世卒后弗朗切斯科·马里亚一世·德拉·罗韦雷夺回公国（§3.3：同一公爵，五年）；'
           '1523年起以佩萨罗为首府。1625年1月1日无嗣之弗朗切斯科·马里亚二世将政府交予教宗总督（WorldStatesmen：“归教宗国统治”）而止。名义终止：1631年（其卒及正式并入教宗国）。')

# ------------------------------------------------------------------ 1c. adds (screening C069, C060), in era order
SAL = d.add_polity(fields=dict(name_en='Marquisate of Saluzzo', name_zh='萨卢佐侯国', region_id=SE, present_day_codes='ITA', evidence_tier='A',
                               founder_en='Manfred I of Saluzzo', founder_zh='萨卢佐的曼弗雷多一世', wikidata='Q681348', enwiki='Marquisate of Saluzzo'),
                   spans=[dict(start=1142, end=1487, start_precision=X, end_precision=X, certainty=C, source=SRC_S,
                               note_en=TAG[0] + 'Added (screening C069, D8 a): the Marquisate of Saluzzo, counted from the division of Boniface del Vasto\'s inheritance (22 December 1142; '
                               'WorldStatesmen), when Manfred I held Saluzzo with the lands between the Stura, the Po and the Alps: a territorial march of many towns (Saluzzo, Carmagnola, Revello, '
                               'Racconigi, Dogliani), well beyond any city\'s contado (F3, as Montferrat, S266 D3 a). The marquises paid tribute to Savoy from 1215 and did homage at times to Savoy, '
                               'the Dauphiné and France, but kept their own wars and alliances (I1; Savoyard sieges 1363 and 1415). The span breaks when Charles I of Savoy took Saluzzo (7 April 1487).',
                               note_zh=TAG[1] + '新增（筛选C069，D8 a）：萨卢佐侯国，自博尼法乔·德尔瓦斯托之遗产分割（1142年12月22日；WorldStatesmen）起算，是年曼弗雷多一世据有萨卢佐及斯图拉河、'
                               '波河与阿尔卑斯山之间诸地：辖萨卢佐、卡尔马尼奥拉、雷韦洛、拉科尼吉、多利亚尼等诸多城镇之领土边区，远超任何城市之周边（F3，同蒙费拉托，S266 D3 a）。侯爵自1215年向萨伏依纳贡，'
                               '并时而向萨伏依、多菲内与法国称臣，然仍自行作战与结盟（I1；萨伏依于1363与1415年围城）。1487年4月7日萨伏依之夏尔一世取萨卢佐时中断。'),
                          dict(start=1490, end=1548, start_precision=X, end_precision=X, certainty=C, source=SRC_S,
                               note_en='After a gap (1487–1490: Savoyard occupation), Ludovico II returned with French help (20 August 1490; §3.3: the same marquis). From 1494 France treated the march '
                               'as an ally, then as a protectorate (itwiki), but the marquises and Margaret of Foix\'s regency governed it; the French occupation of 1537 lasted eight months (§3.3a). '
                               'Ends when France annexed Saluzzo (29 July 1548) after the last marquis, Gabriele, died in French custody.',
                               note_zh='经中断（1487—1490年：萨伏依占领）后，卢多维科二世借法国之助返回（1490年8月20日；§3.3：同一侯爵）。1494年后法国视该边区为盟友，继为保护国（意大利文维基），'
                               '然仍由侯爵与富瓦的玛格丽特之摄政治理；1537年法国占领历时八个月（§3.3a）。1548年7月29日末代侯爵加布里埃莱死于法国羁押后法国并吞萨卢佐而止。')],
                   phases=[P(1142, 1244, 'The first marquises', '最初诸侯爵',
                             'From Manfred I (1142): Manfred II\'s wars with Savoy and the tribute of 1215, Manfred III, until his death (1244).',
                             '自曼弗雷多一世（1142年）起：曼弗雷多二世与萨伏依之战及1215年之贡赋，曼弗雷多三世，至其卒（1244年）止。'),
                           P(1244, 1296, 'Thomas I', '托马索一世',
                             'From Thomas I\'s minority (1244; Ph3: a reign historiography treats as an era): the regencies, the commune of Saluzzo founded by the marquis (1255), expansion towards Cuneo, until his death (1296).',
                             '自托马索一世幼主时期（1244年；Ph3：史学视为一时代之统治）起：诸摄政，侯爵创立萨卢佐公社（1255年），向库内奥扩张，至其卒（1296年）止。'),
                           P(1296, 1357, 'Manfred IV and the civil war', '曼弗雷多四世与内战',
                             'From Manfred IV (1296; Ph3): the succession war between Thomas II and Manfred V with Angevin intervention (1341–1344), until Thomas II\'s death (1357).',
                             '自曼弗雷多四世（1296年；Ph3）起：托马索二世与曼弗雷多五世之继承战争及安茹干预（1341—1344年），至托马索二世卒（1357年）止。'),
                           P(1357, 1416, 'Frederick II and Thomas III', '费德里科二世与托马索三世',
                             'From Frederick II (1357; Ph3): the Savoyard siege (1363) and homage to the Dauphiné, Thomas III the poet of the Chevalier errant, until his death (1416).',
                             '自费德里科二世（1357年；Ph3）起：萨伏依之围（1363年）与向多菲内称臣，《游侠骑士》之作者托马索三世，至其卒（1416年）止。'),
                           P(1416, 1487, 'Ludovico I and Ludovico II', '卢多维科一世与卢多维科二世',
                             'From Ludovico I\'s minority (1416; Ph3): the regencies, a court at Saluzzo and Revello, Ludovico II\'s wars with Savoy, until the Savoyard conquest (1487).',
                             '自卢多维科一世幼主时期（1416年；Ph3）起：诸摄政，萨卢佐与雷韦洛之宫廷，卢多维科二世与萨伏依之战，至萨伏依征服（1487年）止。'),
                           P(1490, 1548, 'The last marquises under French protection', '法国保护下之末代侯爵',
                             'From Ludovico II\'s return (1490; Ph2 c): his service to Charles VIII and Louis XII, Margaret of Foix\'s regency (1504–1528), the brothers\' quarrels, until the French annexation (1548).',
                             '自卢多维科二世返回（1490年；Ph2 c）起：其效力查理八世与路易十二，富瓦的玛格丽特之摄政（1504—1528年），诸兄弟之争，至法国并吞（1548年）止。')],
                   ratings={}, source=SRC_S, reason_en='S267: the Marquisate of Saluzzo (1142–1548), screening C069, D8 a')
MAN = d.add_polity(fields=dict(name_en='Duchy of Mantua', name_zh='曼托瓦公国', region_id=SE, present_day_codes='ITA', evidence_tier='A',
                               founder_en='Luigi I Gonzaga', founder_zh='路易吉一世·贡扎加', wikidata='Q766501', enwiki='Duchy of Mantua'),
                   spans=[dict(start=1335, end=1707, start_precision=X, end_precision=X, certainty=C, source=SRC_M,
                               note_en=TAG[0] + 'Added (screening C060, C069; D4 a): the Gonzaga state of Mantua, counted from July 1335, when Guido Gonzaga took Reggio from the Scaligeri, '
                               'a city the Gonzaga held until they sold it to Bernabò Visconti in 1371 (Britannica; WorldStatesmen; enwiki "Reggio Emilia" gives 1336): F3 (S250 R1 b; the S265 D1 a '
                               'reading; D4 b: 1530, the ducal state). Passerino Bonacolsi\'s lordship of Modena (1312–1327) lasted under 25 years. The Gonzaga coup of 1328 was internal to the commune '
                               '(the captaincy); the marquisate (1433) and the duchy (1530) are elevations (v1.19). Montferrat was a separate realm in personal union from 1536 and a Gonzaga province '
                               'from 1566 (D5 a). Ends when Ferdinand Charles left Mantua and a French governor, then the Austrians, took over (21 January / 2 April 1707). Nominal start: 1328 (Luigi I '
                               'Gonzaga captain of the people; Mantua alone fails F3). Nominal end: 1708 (the Diet of Regensburg declared the duke deposed, 30 June 1708).',
                               note_zh=TAG[1] + '新增（筛选C060、C069；D4 a）：贡扎加家族之曼托瓦国家，自1335年7月起算，是年圭多·贡扎加自斯卡利杰里家族手中夺取雷焦，贡扎加家族据有该城至1371年售予贝尔纳博·维斯孔蒂'
                               '（不列颠百科；WorldStatesmen；英文维基“雷焦艾米利亚”作1336年）：F3（S250 R1 b；依S265 D1 a之解读；D4 b：1530年，公国）。帕塞里诺·博纳科尔西据有摩德纳（1312—1327年）不足25年。'
                               '1328年贡扎加家族之政变为公社内部之事（长官职）；侯国（1433年）与公国（1530年）为晋封（v1.19）。蒙费拉托自1536年为共主邦联之另一领地，1566年起为贡扎加家族之一省（D5 a）。'
                               '1707年1月21日费迪南多·卡洛离开曼托瓦、法国总督继而奥地利人（4月2日）接管而止。名义起始：1328年（路易吉一世·贡扎加任人民长官；曼托瓦一城不合F3）。'
                               '名义终止：1708年（雷根斯堡帝国议会宣布废黜公爵，1708年6月30日）。')],
                   phases=[P(1335, 1369, 'Luigi I and Guido: Mantua and Reggio', '路易吉一世与圭多：曼托瓦与雷焦',
                             'From the capture of Reggio (1335): Luigi I as captain and imperial vicar, Feltrino at Reggio, the Visconti wars and the shared rule of Reggio after 1356, until Guido\'s death (1369).',
                             '自夺取雷焦（1335年）起：路易吉一世任长官与帝国代理人，费尔特里诺据雷焦，与维斯孔蒂家族之战及1356年后共治雷焦，至圭多卒（1369年）止。'),
                           P(1369, 1407, 'Ludovico II and Francesco I', '卢多维科二世与弗朗切斯科一世',
                             'From Ludovico II (1369; Ph3: a loss of territory followed): Reggio sold (1371), Francesco I\'s wars with Gian Galeazzo Visconti and the Castello di San Giorgio, until his death (1407).',
                             '自卢多维科二世（1369年；Ph3：继而失地）起：售出雷焦（1371年），弗朗切斯科一世与吉安·加莱亚佐·维斯孔蒂之战及圣乔治城堡，至其卒（1407年）止。'),
                           P(1407, 1444, 'Gianfrancesco and the marquisate', '詹弗朗切斯科与侯国',
                             'From Gianfrancesco\'s minority (1407; Ph3): Carlo Malatesta\'s regency, Vittorino da Feltre\'s school (1423), the marquisate bought from Sigismund (1433), until his death (1444).',
                             '自詹弗朗切斯科幼主时期（1407年；Ph3）起：卡洛·马拉泰斯塔之摄政，维托里诺·达·费尔特雷之学校（1423年），向西吉斯蒙德购得侯爵头衔（1433年），至其卒（1444年）止。'),
                           P(1444, 1484, 'Ludovico III and Federico I', '卢多维科三世与费德里科一世',
                             'From Ludovico III (1444; Ph3: a reign historiography treats as an era): the Council of Mantua (1459), Mantegna\'s Camera degli Sposi, Alberti\'s churches, until Federico I\'s death (1484).',
                             '自卢多维科三世（1444年；Ph3：史学视为一时代之统治）起：曼托瓦会议（1459年），曼特尼亚之婚礼堂，阿尔贝蒂之教堂，至费德里科一世卒（1484年）止。'),
                           P(1484, 1530, 'Francesco II and Isabella d\'Este', '弗朗切斯科二世与伊莎贝拉·德·埃斯特',
                             'From Francesco II (1484; Ph3): Fornovo (1495), Isabella d\'Este\'s studiolo, the Italian Wars, Federico II, until the ducal title (1530).',
                             '自弗朗切斯科二世（1484年；Ph3）起：福尔诺沃（1495年），伊莎贝拉·德·埃斯特之书房，意大利战争，费德里科二世，至公爵头衔（1530年）止。'),
                           P(1530, 1587, 'The duchy and Montferrat', '公国与蒙费拉托',
                             'From the ducal title (1530; Ph3: the Spanish settlement of Italy): Giulio Romano\'s Palazzo Te, Montferrat by marriage (1536), the regency of Margaret and Cardinal Ercole, Guglielmo, until his death (1587).',
                             '自公爵头衔（1530年；Ph3：西班牙对意大利之安排）起：朱利奥·罗马诺之德泰宫，因婚姻得蒙费拉托（1536年），玛格丽塔与枢机主教埃尔科莱之摄政，古列尔莫，至其卒（1587年）止。'),
                           P(1587, 1627, 'Vincenzo I and his sons', '温琴佐一世及其诸子',
                             'From Vincenzo I (1587; Ph3): Monteverdi\'s Orfeo (1607), the war over Montferrat with Savoy (1613–1617), Ferdinando and Vincenzo II, until the extinction of the main line (1627).',
                             '自温琴佐一世（1587年；Ph3）起：蒙特威尔第之《奥菲欧》（1607年），与萨伏依争蒙费拉托之战（1613—1617年），费迪南多与温琴佐二世，至主支绝嗣（1627年）止。'),
                           P(1627, 1631, 'The War of the Mantuan Succession', '曼托瓦王位继承战争',
                             'From Vincenzo II\'s death and the Nevers succession (December 1627): the siege of Casale, the imperial sack of Mantua (July 1630), until the Treaty of Cherasco (1631).',
                             '自温琴佐二世卒与讷韦尔继承（1627年12月）起：卡萨莱之围，帝国军洗劫曼托瓦（1630年7月），至凯拉斯科条约（1631年）止。',
                             short=('a mandatory boundary (Ph2 b): the Gonzaga-Nevers house, and a war that suspended normal government', '强制分界（Ph2 b）：贡扎加-讷韦尔家族，及中断正常统治之战争')),
                           P(1631, 1707, 'The Gonzaga-Nevers dukes', '贡扎加-讷韦尔诸公爵',
                             'From Cherasco (1631; Ph3: a third of Montferrat lost): Charles I and II, the regencies, Ferdinand Charles\'s sale of Casale to France (1681) and alliance with Louis XIV, until he left Mantua (1707).',
                             '自凯拉斯科（1631年；Ph3：失三分之一蒙费拉托）起：卡洛一世与二世，诸摄政，费迪南多·卡洛售卡萨莱予法国（1681年）并与路易十四结盟，至其离开曼托瓦（1707年）止。')],
                   ratings={}, source=SRC_M, reason_en='S267: the Gonzaga state of Mantua (1335–1707), screening C060, C069, D4 a')
RIM = d.add_polity(fields=dict(name_en='Lordship of Rimini', name_zh='里米尼领地', region_id=SE, present_day_codes='ITA', evidence_tier='A',
                               founder_en='Malatesta da Verucchio', founder_zh='韦鲁基奥的马拉泰斯塔',
                               note_en='No enwiki article on the state (enwiki "House of Malatesta" is a family article); itwiki "Signoria di Rimini".',
                               note_zh='英文维基无该国条目（“马拉泰斯塔家族”为家族条目）；意大利文维基“里米尼领地”。'),
                   spans=[dict(start=1355, end=1500, start_precision=X, end_precision=X, certainty=PR, source=SRC_R,
                               note_en=TAG[0] + 'Added (screening C069, D7 a): the Malatesta lordship of Rimini, counted from 1355, when Cardinal Albornoz, after defeating them, granted Malatesta III '
                               'and Galeotto I the apostolic vicariate of Rimini, Pesaro, Fano and Fossombrone (itwiki "Signoria di Rimini"): F3, other cities held for over 25 years (Fano to 1463, '
                               'Cesena 1378–1465; S250 R1 b; the S265 D1 a reading). The family\'s Cesena of 1315–1334 lasted under 25 years, and the papal settlement of 1347–1348 that gave Fano and '
                               'Pesaro to its members is dated differently in the sources (Fano from 1357 in itwiki\'s list). The lines of Pesaro (to 1445) and Cesena (to 1465) are cadet lordships '
                               '(X record). Ends when Cesare Borgia took Rimini (10 October 1500); Pandolfo IV\'s returns (1503, 1522–1523, 1527–1528) each lasted about a year or less. Nominal '
                               'start: 1295 (Malatesta da Verucchio lord of Rimini; Rimini alone fails F3). Nominal end: 1528 (the last return and the final annexation to the Papal States).',
                               note_zh=TAG[1] + '新增（筛选C069，D7 a）：马拉泰斯塔家族之里米尼领地，自1355年起算，是年枢机主教阿尔沃诺斯击败马拉泰斯塔三世与加莱奥托一世后授予其里米尼、佩萨罗、法诺与福松布罗内之宗座代理权'
                               '（意大利文维基“里米尼领地”）：F3，据有其他城市逾25年（法诺至1463年，切塞纳1378—1465年；S250 R1 b；依S265 D1 a之解读）。家族于1315—1334年据有切塞纳不足25年，'
                               '1347—1348年教宗安排以法诺与佩萨罗授予家族成员之年代诸说不一（意大利文维基之列表作法诺1357年起）。佩萨罗支（至1445年）与切塞纳支（至1465年）为旁支领地（另行记录）。'
                               '1500年10月10日切萨雷·波吉亚取里米尼而止；潘多尔福四世之数次返回（1503、1522—1523、1527—1528年）各约一年或不足。名义起始：1295年（韦鲁基奥的马拉泰斯塔为里米尼领主；'
                               '里米尼一城不合F3）。名义终止：1528年（末次返回及最终并入教宗国）。')],
                   phases=[P(1355, 1385, 'Malatesta III, Ungaro and Galeotto I', '马拉泰斯塔三世、翁加罗与加莱奥托一世',
                             'From Albornoz\'s vicariate (1355): the brothers and their sons as papal captains, Ascoli and Sansepolcro, Cesena (1378), until Galeotto I\'s death (1385).',
                             '自阿尔沃诺斯之代理权（1355年）起：兄弟与其子任教宗统帅，阿斯科利与圣塞波尔克罗，切塞纳（1378年），至加莱奥托一世卒（1385年）止。'),
                           P(1385, 1432, 'Carlo I and Galeotto Roberto', '卡洛一世与加莱奥托·罗伯托',
                             'From Galeotto I\'s death (1385; Ph3: the division among his sons): Carlo I, protector of Gregory XII, Pandolfo III\'s Brescia and Bergamo, Galeotto Roberto, until his death (1432).',
                             '自加莱奥托一世卒（1385年；Ph3：诸子分领）起：格列高利十二世之保护者卡洛一世，潘多尔福三世之布雷西亚与贝加莫，加莱奥托·罗伯托，至其卒（1432年）止。'),
                           P(1432, 1463, 'Sigismondo Pandolfo', '西吉斯蒙多·潘多尔福',
                             'From Sigismondo\'s accession (1432; Ph3: a reign historiography treats as an era): the Tempio Malatestiano and Castel Sismondo, the wars with Federico da Montefeltro, Pius II\'s crusade against him, until the peace of 1463.',
                             '自西吉斯蒙多即位（1432年；Ph3：史学视为一时代之统治）起：马拉泰斯塔神殿与西斯蒙多城堡，与费德里科·达·蒙泰费尔特罗之战，庇护二世对其之讨伐，至1463年和约止。'),
                           P(1463, 1500, 'The reduced lordship', '缩小之领地',
                             'From the peace of 1463 (Ph3: all but Rimini lost): Sigismondo\'s Venetian command, Roberto\'s defence of Rimini (1469) and Campomorto (1482), Pandolfo IV, until Cesare Borgia\'s conquest (1500).',
                             '自1463年和约（Ph3：除里米尼外尽失）起：西吉斯蒙多统率威尼斯军，罗伯托守里米尼（1469年）与坎波莫尔托（1482年），潘多尔福四世，至切萨雷·波吉亚征服（1500年）止。')],
                   ratings={}, source=SRC_R, reason_en='S267: the Malatesta lordship of Rimini (1355–1500), screening C069, D7 a')

# ------------------------------------------------------------------ 1d. Gonzaga Montferrat (D5 a): P02181 resumes 1536–1566 in union with Mantua
d.add_span(MOF, start=1536, end=1566, start_precision=X, end_precision=X, certainty=PR, source=SRC_MO,
           note_en='After a gap (1533–1536: imperial sequestration), Charles V\'s award of 3 November 1536 recognised Margaret Palaiologina, sister of Boniface IV and heir of the house, '
           'and her husband Federico II Gonzaga of Mantua (married 1531) as rulers of Montferrat (WorldStatesmen; §3.3: the legal heir, three years). Montferrat kept its own parliament, '
           'laws and government under a governor, a separate realm in personal union with Mantua (v1.15; D5 a). Ends at Margaret\'s death (28 December 1566), when it was fully '
           'incorporated into the Gonzaga state (WorldStatesmen; the estates suppressed after the revolt of Casale, 1567–1569).',
           note_zh='经中断（1533—1536年：帝国扣管）后，查理五世1536年11月3日之裁决承认博尼法乔四世之姊、家族继承人玛格丽塔·帕里奥洛吉娜及其夫曼托瓦之费德里科二世·贡扎加（1531年成婚）为蒙费拉托统治者'
           '（WorldStatesmen；§3.3：合法继承人，三年）。蒙费拉托保有自身之议会、法律与由总督主持之政府，为与曼托瓦共主邦联之另一领地（v1.15；D5 a）。1566年12月28日玛格丽塔卒，'
           '该地完全并入贡扎加国家而止（WorldStatesmen；1567—1569年卡萨莱叛乱后等级会议被废）。',
           phase=P(1536, 1566, 'Margaret Palaiologina and the Gonzaga', '玛格丽塔·帕里奥洛吉娜与贡扎加家族',
                   'From the imperial award (1536; Ph2 c): Margaret with Federico II, then for her sons Francesco III and Guglielmo, the Senate of Casale, until her death (1566).',
                   '自帝国裁决（1536年；Ph2 c）起：玛格丽塔与费德里科二世共治，继为其子弗朗切斯科三世与古列尔莫治理，卡萨莱元老院，至其卒（1566年）止。'))
d.delete_relation(MOF, HRE, 'merged_into', '1533', reason='replaced: the sequestration of 1533–1536 is a gap before the second span (D5 a)', source=SRC_MO)
U98 = d.add_union('Mantua and Montferrat (1536–1566)', '曼托瓦与蒙费拉托（1536—1566年）', [(MAN, 1536, 1566), (MOF, 1536, 1566)], source=SRC_MO,
                  note_en='Federico II Gonzaga and his sons ruled Montferrat with Margaret Palaiologina, its heir, while it kept its own parliament and laws; incorporated into the Gonzaga state at her death (1566).',
                  note_zh='费德里科二世·贡扎加及其子与蒙费拉托继承人玛格丽塔·帕里奥洛吉娜共治该地，其保有自身之议会与法律；其卒（1566年）时并入贡扎加国家。')

# ------------------------------------------------------------------ 2. re-phasing (§1a; Ph2 at changes of government, house and span, Ph3 elsewhere)
PH = {}
PH[EST] = d.rephase(EST, [
    P(1288, 1308, 'Obizzo II and Azzo VIII', '奥比佐二世与阿佐八世',
      'From the lordship of Modena (1288) and Reggio (1289): Azzo VIII\'s wars with Padua, Bologna and Verona, the Neapolitan marriage, the revolt of Modena and Reggio (1306), until Ferrara was lost (1308).',
      '自摩德纳（1288年）与雷焦（1289年）之领主权起：阿佐八世与帕多瓦、博洛尼亚及维罗纳之战，那不勒斯之婚姻，摩德纳与雷焦叛离（1306年），至失费拉拉（1308年）止。'),
    P(1317, 1352, 'The restored lordship and the papal vicariate', '复辟之领地与教宗代理权',
      'From the return to Ferrara (1317; Ph2 c): the three brothers, the papal vicariate (1329/1332), the defeat of the legate\'s army at Ferrara (1333), Modena regained (1336), Parma (1344–1346), until Obizzo III\'s death (1352).',
      '自返回费拉拉（1317年；Ph2 c）起：三兄弟共治，教宗代理权（1329/1332年），于费拉拉击败教宗特使之军（1333年），复得摩德纳（1336年），帕尔马（1344—1346年），至奥比佐三世卒（1352年）止。'),
    P(1352, 1393, 'Aldobrandino III, Niccolò II and Alberto', '阿尔多布兰迪诺三世、尼科洛二世与阿尔贝托',
      'From Obizzo III\'s death (1352; Ph3): the league against Bernabò Visconti, the revolt of 1385 and the Castello Estense, the University of Ferrara (1391), until Alberto\'s death (1393).',
      '自奥比佐三世卒（1352年；Ph3）起：对抗贝尔纳博·维斯孔蒂之同盟，1385年叛乱与埃斯特城堡，费拉拉大学（1391年），至阿尔贝托卒（1393年）止。'),
    P(1393, 1441, 'Niccolò III', '尼科洛三世',
      'From Niccolò III\'s minority (1393; Ph3: a reign historiography treats as an era): the regency council, Reggio and Parma (1409), the Council of Ferrara (1438), until his death (1441).',
      '自尼科洛三世幼主时期（1393年；Ph3：史学视为一时代之统治）起：摄政会议，雷焦与帕尔马（1409年），费拉拉大公会议（1438年），至其卒（1441年）止。'),
    P(1441, 1471, 'Leonello and Borso', '莱昂内洛与博尔索',
      'From Leonello (1441; Ph3): the humanist court of Guarino, Borso\'s duchy of Modena and Reggio (1452), Borso\'s Bible and Schifanoia, until the duchy of Ferrara and Borso\'s death (1471).',
      '自莱昂内洛（1441年；Ph3）起：瓜里诺之人文主义宫廷，博尔索之摩德纳与雷焦公国（1452年），博尔索圣经与斯基法诺亚宫，至费拉拉公国与博尔索卒（1471年）止。'),
    P(1471, 1505, 'Ercole I', '埃尔科莱一世',
      'From Ercole I (1471; Ph3: a reign historiography treats as an era): the War of Ferrara and the loss of the Polesine (1482–1484), the Addizione Erculea, Josquin and Boiardo, until his death (1505).',
      '自埃尔科莱一世（1471年；Ph3：史学视为一时代之统治）起：费拉拉战争与失波莱西内（1482—1484年），埃尔科莱扩城，若斯坎与博亚尔多，至其卒（1505年）止。'),
    P(1505, 1559, 'Alfonso I and Ercole II', '阿方索一世与埃尔科莱二世',
      'From Alfonso I (1505; Ph3): the League of Cambrai, Polesella (1509) and Ravenna (1512), Modena and Reggio held by the popes (1510–1527), Ariosto, Ercole II and Renée of France, until his death (1559).',
      '自阿方索一世（1505年；Ph3）起：康布雷同盟，波莱塞拉（1509年）与拉文纳（1512年），摩德纳与雷焦为教宗所据（1510—1527年），阿里奥斯托，埃尔科莱二世与法兰西的勒妮，至其卒（1559年）止。'),
    P(1559, 1598, 'Alfonso II and the devolution of Ferrara', '阿方索二世与费拉拉之归还',
      'From Alfonso II (1559; Ph3): Tasso and Guarini, the earthquake of 1570, the extinction of the legitimate line (1597), until Clement VIII took Ferrara (January 1598).',
      '自阿方索二世（1559年；Ph3）起：塔索与瓜里尼，1570年地震，嫡系绝嗣（1597年），至克雷芒八世取费拉拉（1598年1月）止。'),
    P(1598, 1702, 'The duchy at Modena', '以摩德纳为都之公国',
      'From the devolution of Ferrara (1598; Ph3: the capital moved, about half the territory lost): Cesare at Modena, Correggio (1634), Francesco I\'s palace, Laura Martinozzi\'s regency, until the French occupation (1702).',
      '自费拉拉归还（1598年；Ph3：迁都，失约半数领土）起：切萨雷驻摩德纳，科雷焦（1634年），弗朗切斯科一世之宫殿，劳拉·马蒂诺齐之摄政，至法国占领（1702年）止。'),
    P(1702, 1734, 'Rinaldo III and the wars of succession', '里纳尔多三世与王位继承战争',
      'From the French occupation (1702; Ph3: an occupation that suspended normal government): Rangoni\'s regency, the Austrian return (1706), Mirandola acquired (1711), until the duke\'s flight (1734).',
      '自法国占领（1702年；Ph3：中断正常统治之占领）起：兰戈尼之摄政，奥军返回（1706年），取得米兰多拉（1711年），至公爵出逃（1734年）止。'),
    P(1736, 1742, 'Between two occupations', '两次占领之间',
      'From Rinaldo III\'s return (1736; Ph2 c): Novellara annexed (1737), Francesco III\'s accession, until the Austrian occupation (1742).',
      '自里纳尔多三世返回（1736年；Ph2 c）起：并吞诺韦拉拉（1737年），弗朗切斯科三世即位，至奥地利占领（1742年）止。'),
    P(1749, 1796, 'Francesco III and Ercole III', '弗朗切斯科三世与埃尔科莱三世',
      'From Francesco III\'s return (1749; Ph2 c): the reforms and the Via Giardini, the Austrian marriage of the heiress (1771), Ercole III, until the French conquest (1796).',
      '自弗朗切斯科三世返回（1749年；Ph2 c）起：改革与贾尔迪尼大道，女继承人与奥地利之婚姻（1771年），埃尔科莱三世，至法国征服（1796年）止。'),
    P(1814, 1848, 'The Austria-Este restoration', '奥地利-埃斯特复辟',
      'From Francis IV\'s return (1814; Ph2 c): the absolutist restoration, Massa and Carrara inherited (1829), the rising of Ciro Menotti (1831), until the revolution of 1848.',
      '自弗朗切斯科四世返回（1814年；Ph2 c）起：专制复辟，继承马萨与卡拉拉（1829年），奇罗·梅诺蒂起事（1831年），至1848年革命止。'),
    P(1848, 1859, 'Francis V and the end of the duchy', '弗朗切斯科五世与公国之终结',
      'From the revolution of 1848 (Ph3: a revolution that suspended normal government): Guastalla inherited, the duke\'s return under Austrian escort (1849), until his flight and the annexation (1859).',
      '自1848年革命（Ph3：中断正常统治之革命）起：继承瓜斯塔拉，公爵于奥军护送下返回（1849年），至其出逃与并入（1859年）止。')],
    source=SRC_E, reason='S267: the Este state from 1288 re-phased (D1 a, D2 a, D3 a)')
PH[URB] = d.rephase(URB, [
    P(1376, 1404, 'Antonio II: Urbino, Cagli and Gubbio', '安东尼奥二世：乌尔比诺、卡利与古比奥',
      'From Cagli\'s entry (1376): Antonio II\'s alliance with Florence and the Visconti, Gubbio (1384), the papal vicariate (1390), the wars with the Malatesta, until his death (1404).',
      '自卡利加入（1376年）起：安东尼奥二世与佛罗伦萨及维斯孔蒂家族结盟，古比奥（1384年），宗座代理权（1390年），与马拉泰斯塔家族之战，至其卒（1404年）止。'),
    P(1404, 1444, 'Guidantonio and Oddantonio', '圭丹托尼奥与奥丹托尼奥',
      'From Guidantonio (1404; Ph3): lordships in Umbria and the duchy of Spoleto, Oddantonio\'s ducal title (1443), until his murder (1444).',
      '自圭丹托尼奥（1404年；Ph3）起：翁布里亚诸领地与斯波莱托公国，奥丹托尼奥之公爵头衔（1443年），至其被杀（1444年）止。'),
    P(1444, 1482, 'Federico da Montefeltro', '费德里科·达·蒙泰费尔特罗',
      'From Federico\'s accession (1444; Ph3: a reign historiography treats as an era): the condottiere state, the Palazzo Ducale, Piero della Francesca and the library, the duchy (1474), until his death (1482).',
      '自费德里科即位（1444年；Ph3：史学视为一时代之统治）起：雇佣兵统帅之国家，公爵宫，皮耶罗·德拉·弗朗切斯卡与图书馆，公国（1474年），至其卒（1482年）止。'),
    P(1482, 1508, 'Guidobaldo I', '圭多巴尔多一世',
      'From Guidobaldo I (1482; Ph3): Castiglione\'s court, Cesare Borgia\'s seizure (1502), the adoption of Francesco Maria della Rovere, until his death (1508).',
      '自圭多巴尔多一世（1482年；Ph3）起：卡斯蒂廖内之宫廷，切萨雷·波吉亚夺取（1502年），收养弗朗切斯科·马里亚·德拉·罗韦雷，至其卒（1508年）止。'),
    P(1508, 1516, 'Francesco Maria I della Rovere', '弗朗切斯科·马里亚一世·德拉·罗韦雷',
      'From the della Rovere succession (1508): Julius II\'s nephew as duke, Pesaro and Senigallia (1513–1514), until Leo X deprived him (1516).',
      '自德拉·罗韦雷家族继承（1508年）起：尤利乌斯二世之侄为公爵，佩萨罗与塞尼加利亚（1513—1514年），至利奥十世褫夺其位（1516年）止。',
      short=('a mandatory boundary (Ph2 b): a new ruling house, and the span ends', '强制分界（Ph2 b）：新统治家族，且时段终止')),
    P(1521, 1574, 'The restored della Rovere duchy', '复辟之德拉·罗韦雷公国',
      'From Francesco Maria I\'s return (1521; Ph2 c): Pesaro the capital (1523), his command of the Venetian army, Guidobaldo II, until his death (1574).',
      '自弗朗切斯科·马里亚一世返回（1521年；Ph2 c）起：以佩萨罗为首府（1523年），统率威尼斯军，圭多巴尔多二世，至其卒（1574年）止。'),
    P(1574, 1625, 'Francesco Maria II and the devolution', '弗朗切斯科·马里亚二世与归还',
      'From Francesco Maria II (1574; Ph3): a quiet court at Pesaro and Casteldurante, his son\'s brief rule (1621–1623), until he handed the government to the papacy (1625).',
      '自弗朗切斯科·马里亚二世（1574年；Ph3）起：佩萨罗与卡斯特尔杜兰特之安静宫廷，其子短暂执政（1621—1623年），至其将政府交予教廷（1625年）止。')],
    source=SRC_U, reason='S267: Urbino from 1376 re-phased (D6 a)')
for pid_ in (EST, URB, SAL, MAN, RIM, MOF):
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

# --- the Este (P00725): the marquises and lords added; the 15 legacy duke rows checked against WorldStatesmen (days)
assert len(d.rulers(EST)) == 15, len(d.rulers(EST))
for en, zh, s, e, nen, nzh, cert in [
        ('Obizzo II d\'Este', '奥比佐二世·德·埃斯特', 1288, 1293, 'Perpetual lord of Ferrara from 17 February 1264, lord of Modena from 15 December 1288 and of Reggio from 1289; died 13 February 1293 (Britannica; WorldStatesmen)',
         '1264年2月17日起为费拉拉终身领主，1288年12月15日起为摩德纳领主，1289年起为雷焦领主；1293年2月13日卒（不列颠百科；WorldStatesmen）', C),
        ('Azzo VIII d\'Este', '阿佐八世·德·埃斯特', 1293, 1308, 'February 1293 – 31 January 1308; the partition among his brothers (Modena to Aldobrandino, Reggio to Francesco) did not take effect; Modena and Reggio lost on 26 January 1306',
         '1293年2月—1308年1月31日；与诸弟之分领（摩德纳归阿尔多布兰迪诺，雷焦归弗朗切斯科）未实现；1306年1月26日失摩德纳与雷焦', C),
        ('Rinaldo II d\'Este', '里纳尔多二世·德·埃斯特', 1317, 1335, 'Recalled by the Ferrarese on 22 August 1317 with his brothers Obizzo III and Niccolò I; died 31 December 1335',
         '1317年8月22日与其弟奥比佐三世及尼科洛一世一同为费拉拉人召回；1335年12月31日卒', C),
        ('Obizzo III d\'Este', '奥比佐三世·德·埃斯特', 1317, 1352, '22 August 1317 – 20 March 1352, with his brothers, sole lord after 1344; lord of Modena from 1336 and of Parma 1344–1346 (itwiki)',
         '1317年8月22日—1352年3月20日，与其兄弟共治，1344年后独治；1336年起为摩德纳领主，1344—1346年为帕尔马领主（意大利文维基）', C),
        ('Niccolò I d\'Este', '尼科洛一世·德·埃斯特', 1317, 1344, 'Co-lord with his brothers from 1317 until his death (1344); the lordship was shared (enwiki "Obizzo III d\'Este": he initially shared the lordship with his brothers)',
         '1317年起与其兄弟共为领主，至其卒（1344年）；领主权共有（英文维基“奥比佐三世”：其初与兄弟共享领主权）', PR),
        ('Aldobrandino III d\'Este', '阿尔多布兰迪诺三世·德·埃斯特', 1352, 1361, '20 March 1352 – 3 November 1361 (WorldStatesmen)', '1352年3月20日—1361年11月3日（WorldStatesmen）', C),
        ('Niccolò II d\'Este', '尼科洛二世·德·埃斯特', 1361, 1388, '3 November 1361 – 26 March 1388, with his brother Alberto as co-lord (WorldStatesmen)', '1361年11月3日—1388年3月26日，其弟阿尔贝托为共治领主（WorldStatesmen）', C),
        ('Alberto d\'Este', '阿尔贝托·德·埃斯特', 1361, 1393, 'Co-lord with Niccolò II from 1361, sole lord 26 March 1388 – 30 July 1393; founded the University of Ferrara (1391)',
         '1361年起与尼科洛二世共治，1388年3月26日—1393年7月30日独治；创立费拉拉大学（1391年）', C),
        ('Niccolò III d\'Este', '尼科洛三世·德·埃斯特', 1393, 1441, '30 July 1393 – 26 December 1441, under a council of regency to 1402; also lord of Reggio and of Parma (1409)',
         '1393年7月30日—1441年12月26日，至1402年由摄政会议辅政；亦为雷焦与帕尔马领主（1409年）', C),
        ('Leonello d\'Este', '莱昂内洛·德·埃斯特', 1441, 1450, '26 December 1441 – 1 October 1450 (enwiki; WorldStatesmen gives 1 October 1449 for his end)', '1441年12月26日—1450年10月1日（英文维基；WorldStatesmen作1449年10月1日止）', C),
        ('Borso d\'Este', '博尔索·德·埃斯特', 1450, 1452, 'Marquis and lord from 1 October 1450; Duke of Modena and Reggio from 18 May 1452 (separate row)', '1450年10月1日起为侯爵与领主；1452年5月18日起为摩德纳与雷焦公爵（另行记录）', C)]:
    add(EST, MON, MRQ, en, zh, s, e, nen, nzh, SRC_E, cert=cert)
for en, zh, s, e, nen, nzh in [
        ('Laura Martinozzi', '劳拉·马蒂诺齐', 1662, 1674, 'Regent for her son Francesco II, 16 July 1662 – 6 March 1674 (WorldStatesmen)', '为其子弗朗切斯科二世摄政，1662年7月16日—1674年3月6日（WorldStatesmen）'),
        ('Taddeo Rangoni', '塔代奥·兰戈尼', 1702, 1706, 'Regent and governor of Modena for the exiled Rinaldo III, 30 July 1702 – 20 November 1706, under the French occupation (WorldStatesmen; D3 a)',
         '为流亡之里纳尔多三世任摄政与摩德纳总督，1702年7月30日—1706年11月20日，处法国占领下（WorldStatesmen；D3 a）')]:
    add(EST, REG, RG, en, zh, s, e, nen, nzh, SRC_E)
LE = SRC_E
for rid, name, s, e, nen, nzh in [
        ('R014364', 'Borso d\'Este', 1452, 1471, 'Duke of Modena and Reggio from 18 May 1452 (Frederick III), of Ferrara from 14 April 1471 (Paul II); died 20 August 1471', '1452年5月18日起为摩德纳与雷焦公爵（腓特烈三世），1471年4月14日起为费拉拉公爵（保罗二世）；1471年8月20日卒'),
        ('R014365', 'Ercole I d\'Este', 1471, 1505, '20 August 1471 – 25 January 1505', '1471年8月20日—1505年1月25日'),
        ('R014366', 'Alfonso I d\'Este', 1505, 1534, '25 January 1505 – 31 October 1534', '1505年1月25日—1534年10月31日'),
        ('R014367', 'Ercole II d\'Este', 1534, 1559, '31 October 1534 – 3 October 1559', '1534年10月31日—1559年10月3日'),
        ('R014368', 'Alfonso II d\'Este', 1559, 1597, '3 October 1559 – 27 October 1597, the last of the legitimate line', '1559年10月3日—1597年10月27日，嫡系之末'),
        ('R014369', 'Cesare d\'Este', 1597, 1628, '27 October 1597 – 11 December 1628; lost Ferrara to Clement VIII (16 January 1598) and moved to Modena', '1597年10月27日—1628年12月11日；失费拉拉于克雷芒八世（1598年1月16日）并迁往摩德纳'),
        ('R014370', 'Alfonso III d\'Este', 1628, 1629, '11 December 1628 – 24 July 1629, abdicated to become a Capuchin', '1628年12月11日—1629年7月24日，退位为嘉布遣会士'),
        ('R014371', 'Francesco I d\'Este', 1629, 1658, '24 July 1629 – 14 October 1658', '1629年7月24日—1658年10月14日'),
        ('R014372', 'Alfonso IV d\'Este', 1658, 1662, '14 October 1658 – 16 July 1662', '1658年10月14日—1662年7月16日'),
        ('R014373', 'Francesco II d\'Este', 1662, 1694, '16 July 1662 – 6 September 1694, under his mother\'s regency to 1674', '1662年7月16日—1694年9月6日，至1674年由其母摄政'),
        ('R014374', 'Rinaldo d\'Este', 1694, 1734, '6 September 1694 – 14 July 1734 (Rinaldo III); in exile at Bologna 1702–1706 while his regent governed; fled the French in 1734 (the gap 1734–1736, D3 a); second row from 1736',
         '1694年9月6日—1734年7月14日（里纳尔多三世）；1702—1706年流亡博洛尼亚，由其摄政治理；1734年逃避法军（1734—1736年中断，D3 a）；1736年起另行记录'),
        ('R014375', 'Francesco III d\'Este', 1737, 1742, '26 October 1737 – 19 May 1742, when the Austrians occupied the duchy (D3 a); second row from 1749', '1737年10月26日—1742年5月19日，是年奥地利占领公国（D3 a）；1749年起另行记录'),
        ('R014376', 'Ercole III d\'Este', 1780, 1796, '22 February 1780 – October 1796, in exile from May 1796; the last Este duke (died 1803)', '1780年2月22日—1796年10月，1796年5月起流亡；末代埃斯特公爵（1803年卒）'),
        ('R016977', 'Francis IV', 1814, 1846, '9 February 1814 – 21 January 1846, Francis IV of Austria-Este (in exile February–March 1831)', '1814年2月9日—1846年1月21日，奥地利-埃斯特之弗朗切斯科四世（1831年2—3月流亡）'),
        ('R016978', 'Francis V', 1846, 1859, '21 January 1846 – 11 June 1859 (in exile March–August 1848); deposed 20 August 1859', '1846年1月21日—1859年6月11日（1848年3—8月流亡）；1859年8月20日被废')]:
    chk(rid, EST, name, start=str(s), end=str(e), note_en=nen, note_zh=nzh, src=LE)
add(EST, MON, DUKE, 'Rinaldo d\'Este', '里纳尔多·德·埃斯特', 1736, 1737, 'Restored 24 May 1736 – died 26 October 1737 (Rinaldo III; the second row)', '1736年5月24日复位—1737年10月26日卒（里纳尔多三世；第二行）', SRC_E)
add(EST, MON, DUKE, 'Francesco III d\'Este', '弗朗切斯科三世·德·埃斯特', 1749, 1780, 'Restored 11 February 1749 – 22 February 1780 (the second row); governor of Austrian Lombardy 1754–1771', '1749年2月11日复位—1780年2月22日（第二行）；1754—1771年任奥属伦巴第总督', SRC_E)

# --- Urbino (P00719): 9 legacy rows checked against WorldStatesmen; the Montefeltro counts added; Federico's comital and ducal years split
assert len(d.rulers(URB)) == 9, len(d.rulers(URB))
add(URB, MON, CNT, 'Antonio II da Montefeltro', '安东尼奥二世·达·蒙泰费尔特罗', 1376, 1404, 'Lord of Urbino from 24 December 1375, of Cagli (1376) and Gubbio (1384); papal vicar 1390; died 29 April 1404 (WorldStatesmen; itwiki)',
    '1375年12月24日起为乌尔比诺领主，并领卡利（1376年）与古比奥（1384年）；1390年为宗座代理；1404年4月29日卒（WorldStatesmen；意大利文维基）', SRC_U)
add(URB, MON, CNT, 'Guidantonio da Montefeltro', '圭丹托尼奥·达·蒙泰费尔特罗', 1404, 1443, '29 April 1404 – 21 February 1443; also duke of Spoleto and lord of Assisi and other Umbrian towns (itwiki)', '1404年4月29日—1443年2月21日；亦为斯波莱托公爵及阿西西等翁布里亚城镇之领主（意大利文维基）', SRC_U)
add(URB, MON, DUKE, 'Federico da Montefeltro', '费德里科·达·蒙泰费尔特罗', 1474, 1482, 'Duke from 23 August 1474 (Sixtus IV) to his death (10 September 1482); count from 1444 (separate row)', '1474年8月23日（西斯笃四世）起为公爵，至其卒（1482年9月10日）；1444年起为伯爵（另行记录）', SRC_U)
for rid, name, s, e, nen, nzh, extra in [
        ('R014315', 'Oddantonio da Montefeltro', 1443, 1444, 'Count from 21 February 1443, duke from 26 April 1443 (Eugenius IV) until his murder (22 July 1444)', '1443年2月21日起为伯爵，1443年4月26日（尤金四世）起为公爵，至其被杀（1444年7月22日）', {}),
        ('R014316', 'Federico da Montefeltro', 1444, 1474, 'Count of Urbino 22 July 1444 – 23 August 1474 (WorldStatesmen: the ruler styled count again); duke from 1474 (separate row)', '1444年7月22日—1474年8月23日为乌尔比诺伯爵（WorldStatesmen：统治者复称伯爵）；1474年起为公爵（另行记录）', {'title_id': CNT}),
        ('R014317', 'Guidobaldo I da Montefeltro', 1482, 1508, '10 September 1482 – 11 April 1508; driven out by Cesare Borgia April–October 1502', '1482年9月10日—1508年4月11日；1502年4—10月为切萨雷·波吉亚所逐', {}),
        ('R014320', 'Francesco Maria I della Rovere', 1508, 1516, '11 April 1508 – 15 October 1516, adopted heir of Guidobaldo; deprived by Leo X', '1508年4月11日—1516年10月15日，圭多巴尔多之养子；为利奥十世所褫夺', {}),
        ('R014322', 'Francesco Maria I della Rovere', 1521, 1538, 'Restored after Leo X\'s death (December 1521; WorldStatesmen 18 May 1522) – 20 October 1538', '利奥十世卒后复位（1521年12月；WorldStatesmen作1522年5月18日）—1538年10月20日', {}),
        ('R014323', 'Guidobaldo II della Rovere', 1538, 1574, '20 October 1538 – 28 September 1574', '1538年10月20日—1574年9月28日', {}),
        ('R014324', 'Francesco Maria II della Rovere', 1574, 1621, '28 September 1574 – 1621, when he gave the government to his son (enwiki; WorldStatesmen keeps him duke throughout with Federico Ubaldo as governor 1621–1623)', '1574年9月28日—1621年，是年将政府交予其子（英文维基；WorldStatesmen以其始终为公爵，费德里科·乌巴尔多于1621—1623年为总督）', {}),
        ('R014325', 'Federico Ubaldo della Rovere', 1621, 1623, '14 May 1621 – 28 June 1623, governor of the della Rovere states for his father', '1621年5月14日—1623年6月28日，代其父为德拉·罗韦雷诸邦总督', {}),
        ('R014326', 'Francesco Maria II della Rovere', 1623, 1625, '28 June 1623 – 1 January 1625, when he handed the government to the papal governor; duke in name to his death (28 April 1631)', '1623年6月28日—1625年1月1日，是年将政府交予教宗总督；名义公爵至其卒（1631年4月28日）', {})]:
    chk(rid, URB, name, start=str(s), end=str(e), note_en=nen, note_zh=nzh, src=SRC_U, **extra)

# --- Mantua (added): the Gonzaga captains, marquises and dukes (itwiki "Sovrani di Mantova"; WorldStatesmen days) and regents
MAN_ROWS = [
    (SIG, 'Luigi I Gonzaga', '路易吉一世·贡扎加', 1335, 1360, 'Captain general of Mantua from 16 August 1328 (formally elected 28 August), imperial vicar; died 18 January 1360', '1328年8月16日起为曼托瓦总长官（8月28日正式当选），帝国代理人；1360年1月18日卒'),
    (SIG, 'Guido Gonzaga', '圭多·贡扎加', 1360, 1369, '18 January 1360 – 22 September 1369; lord of Reggio from 1335', '1360年1月18日—1369年9月22日；1335年起为雷焦领主'),
    (SIG, 'Ludovico II Gonzaga', '卢多维科二世·贡扎加', 1369, 1382, '22 September 1369 – 4 October 1382', '1369年9月22日—1382年10月4日'),
    (SIG, 'Francesco I Gonzaga', '弗朗切斯科一世·贡扎加', 1382, 1407, '4 October 1382 – 7 March 1407', '1382年10月4日—1407年3月7日'),
    (SIG, 'Gianfrancesco Gonzaga', '詹弗朗切斯科·贡扎加', 1407, 1433, 'Captain from 7 March 1407; marquis from 22 September 1433 (separate row)', '1407年3月7日起为长官；1433年9月22日起为侯爵（另行记录）'),
    (MRQ, 'Gianfrancesco Gonzaga', '詹弗朗切斯科·贡扎加', 1433, 1444, 'Marquis of Mantua by Sigismund\'s grant, 22 September 1433 – 25 September 1444', '依西吉斯蒙德之授予为曼托瓦侯爵，1433年9月22日—1444年9月25日'),
    (MRQ, 'Ludovico III Gonzaga', '卢多维科三世·贡扎加', 1444, 1478, '25 September 1444 – 11 June 1478 ("il Turco")', '1444年9月25日—1478年6月11日（“土耳其人”）'),
    (MRQ, 'Federico I Gonzaga', '费德里科一世·贡扎加', 1478, 1484, '11 June 1478 – 14 July 1484', '1478年6月11日—1484年7月14日'),
    (MRQ, 'Francesco II Gonzaga', '弗朗切斯科二世·贡扎加', 1484, 1519, '14 July 1484 – 29 March 1519; husband of Isabella d\'Este', '1484年7月14日—1519年3月29日；伊莎贝拉·德·埃斯特之夫'),
    (MRQ, 'Federico II Gonzaga', '费德里科二世·贡扎加', 1519, 1530, 'Marquis 29 March 1519 – 8 April 1530; duke from 1530 (separate row)', '1519年3月29日—1530年4月8日为侯爵；1530年起为公爵（另行记录）'),
    (DUKE, 'Federico II Gonzaga', '费德里科二世·贡扎加', 1530, 1540, 'Duke of Mantua by Charles V, 8 April 1530 – 28 June 1540', '查理五世所封曼托瓦公爵，1530年4月8日—1540年6月28日'),
    (DUKE, 'Francesco III Gonzaga', '弗朗切斯科三世·贡扎加', 1540, 1550, '28 June 1540 – 21 February 1550, a minor under his mother and his uncles', '1540年6月28日—1550年2月21日，幼主，由其母与诸叔辅政'),
    (DUKE, 'Guglielmo Gonzaga', '古列尔莫·贡扎加', 1550, 1587, '21 February 1550 – 14 August 1587, under regency to 1556; duke of Montferrat from 1575', '1550年2月21日—1587年8月14日，至1556年由人摄政；1575年起为蒙费拉托公爵'),
    (DUKE, 'Vincenzo I Gonzaga', '温琴佐一世·贡扎加', 1587, 1612, '14 August 1587 – 18 February 1612', '1587年8月14日—1612年2月18日'),
    (DUKE, 'Francesco IV Gonzaga', '弗朗切斯科四世·贡扎加', 1612, 1612, '18 February – 22 December 1612', '1612年2月18日—12月22日'),
    (DUKE, 'Ferdinando Gonzaga', '费迪南多·贡扎加', 1612, 1626, '22 December 1612 – 29 October 1626, a former cardinal', '1612年12月22日—1626年10月29日，原为枢机主教'),
    (DUKE, 'Vincenzo II Gonzaga', '温琴佐二世·贡扎加', 1626, 1627, '29 October 1626 – 25 December 1627, the last of the main line', '1626年10月29日—1627年12月25日，主支之末'),
    (DUKE, 'Charles I Gonzaga', '卡洛一世·贡扎加', 1627, 1637, 'Duke of Nevers; duke of Mantua from 25 December 1627 (WorldStatesmen; itwiki: entered 17 January 1628), invested 1631 at Cherasco; died 22 September 1637', '讷韦尔公爵；1627年12月25日起为曼托瓦公爵（WorldStatesmen；意大利文维基：1628年1月17日入城），1631年于凯拉斯科受封；1637年9月22日卒'),
    (DUKE, 'Charles II Gonzaga', '卡洛二世·贡扎加', 1637, 1665, '22 September 1637 – 14 August 1665, his grandson, under his mother\'s regency to 1647', '1637年9月22日—1665年8月14日，其孙，至1647年由其母摄政'),
    (DUKE, 'Ferdinand Charles Gonzaga', '费迪南多·卡洛·贡扎加', 1665, 1707, '14 August 1665 – 21 January 1707, when he left Mantua; declared deposed 30 June 1708, died 5 July 1708', '1665年8月14日—1707年1月21日，是年离开曼托瓦；1708年6月30日宣布被废，1708年7月5日卒')]
for ti, en, zh, s, e, nen, nzh in MAN_ROWS:
    add(MAN, MON, ti, en, zh, s, e, nen, nzh, SRC_M)
for en, zh, s, e, nen, nzh, cert in [
        ('Carlo Malatesta', '卡洛·马拉泰斯塔', 1407, 1413, 'Regent for the young Gianfrancesco from 20 March 1407 (WorldStatesmen runs the regency to his death in 1429; Gianfrancesco governed in person from about 1413)', '自1407年3月20日为年幼之詹弗朗切斯科摄政（WorldStatesmen记其摄政至1429年其卒；詹弗朗切斯科约自1413年亲政）', PR),
        ('Margaret Palaiologina', '玛格丽塔·帕里奥洛吉娜', 1540, 1556, 'Regent with Cardinal Ercole Gonzaga for her sons Francesco III and Guglielmo, 28 June 1540 – 23 April 1556', '与枢机主教埃尔科莱·贡扎加为其子弗朗切斯科三世与古列尔莫摄政，1540年6月28日—1556年4月23日', C),
        ('Ercole Gonzaga', '埃尔科莱·贡扎加', 1540, 1556, 'Cardinal, regent with Margaret for his nephews, 1540–1556', '枢机主教，与玛格丽塔为其诸侄摄政，1540—1556年', C),
        ('Maria Gonzaga', '玛丽亚·贡扎加', 1637, 1647, 'Regent for her son Charles II, 22 September 1637 – 30 October 1647', '为其子卡洛二世摄政，1637年9月22日—1647年10月30日', C),
        ('Isabella Clara of Austria', '奥地利的伊莎贝拉·克拉拉', 1665, 1669, 'Regent for her son Ferdinand Charles, 14 August 1665 – 30 August 1669', '为其子费迪南多·卡洛摄政，1665年8月14日—1669年8月30日', C),
        ('Anna Isabella Gonzaga', '安娜·伊莎贝拉·贡扎加', 1702, 1703, 'Regent while her husband Ferdinand Charles was away, 9 September 1702 – 19 November 1703', '其夫费迪南多·卡洛离开期间摄政，1702年9月9日—1703年11月19日', C)]:
    add(MAN, REG, RG, en, zh, s, e, nen, nzh, SRC_M, cert=cert)

# --- Montferrat, second span (D5 a)
add(MOF, MON, 'title.marchioness', 'Margaret Palaiologina', '玛格丽塔·帕里奥洛吉娜', 1536, 1566, 'Marchioness of Montferrat, heir from 30 April 1533, recognised by imperial diploma on 3 November 1536; died 28 December 1566 (WorldStatesmen)',
    '蒙费拉托女侯爵，1533年4月30日起为继承人，1536年11月3日经帝国诏书承认；1566年12月28日卒（WorldStatesmen）', SRC_MO)
add(MOF, MON, MRQ, 'Federico II Gonzaga', '费德里科二世·贡扎加', 1536, 1540, 'Marquis of Montferrat by his marriage to Margaret (jure uxoris), from the imperial award of 1536 to his death (28 June 1540); his sons ruled with their mother afterwards',
    '因娶玛格丽塔而为蒙费拉托侯爵（依妻之权），自1536年帝国裁决至其卒（1540年6月28日）；其后由其子与其母共治', SRC_MO)

# --- Rimini (added): the Malatesta lords (WorldStatesmen from 1335; enwiki)
for en, zh, s, e, nen, nzh in [
        ('Malatesta III Malatesta', '马拉泰斯塔三世·马拉泰斯塔', 1355, 1363, 'Lord of Rimini from May 1335 ("Guastafamiglia"), papal vicar from 1355; to October 1363, died 1364 (WorldStatesmen)', '1335年5月起为里米尼领主（“破家者”），1355年起为宗座代理；至1363年10月，1364年卒（WorldStatesmen）'),
        ('Malatesta Ungaro', '马拉泰斯塔·翁加罗', 1363, 1372, 'October 1363 – 17 July 1372 (Malatesta IV; WorldStatesmen)', '1363年10月—1372年7月17日（马拉泰斯塔四世；WorldStatesmen）'),
        ('Galeotto I Malatesta', '加莱奥托一世·马拉泰斯塔', 1372, 1385, 'Co-lord with his brother from 1335 and lord of Fano; sole lord 17 July 1372 – 21 January 1385', '1335年起与其兄共为领主并为法诺领主；1372年7月17日—1385年1月21日独治'),
        ('Carlo I Malatesta', '卡洛一世·马拉泰斯塔', 1385, 1429, '21 January 1385 – 14 September 1429; lord of Rimini, Fano and Cesena', '1385年1月21日—1429年9月14日；里米尼、法诺与切塞纳领主'),
        ('Galeotto Roberto Malatesta', '加莱奥托·罗伯托·马拉泰斯塔', 1429, 1432, '14 September 1429 – 10 October 1432', '1429年9月14日—1432年10月10日'),
        ('Sigismondo Pandolfo Malatesta', '西吉斯蒙多·潘多尔福·马拉泰斯塔', 1432, 1468, '10 October 1432 – 9 October 1468; lord of Rimini and Fano (Fano lost 1463)', '1432年10月10日—1468年10月9日；里米尼与法诺领主（1463年失法诺）'),
        ('Roberto Malatesta', '罗伯托·马拉泰斯塔', 1468, 1482, '9 October 1468 – 10 September 1482', '1468年10月9日—1482年9月10日'),
        ('Pandolfo IV Malatesta', '潘多尔福四世·马拉泰斯塔', 1482, 1500, '10 September 1482 – 10 October 1500 ("Pandolfaccio"); brief returns in 1503, 1522–1523 and 1527–1528', '1482年9月10日—1500年10月10日（“坏潘多尔福”）；1503、1522—1523与1527—1528年短暂返回')]:
    add(RIM, MON, SIG, en, zh, s, e, nen, nzh, SRC_R, cert=PR if en == 'Malatesta Ungaro' else C)

# --- Saluzzo (added): the margraves and regents (WorldStatesmen, with days)
for en, zh, s, e, nen, nzh in [
        ('Manfred I of Saluzzo', '萨卢佐的曼弗雷多一世', 1142, 1175, '22 December 1142 – 1175', '1142年12月22日—1175年'),
        ('Manfred II of Saluzzo', '萨卢佐的曼弗雷多二世', 1175, 1215, '1175 – 2 February 1215', '1175年—1215年2月2日'),
        ('Manfred III of Saluzzo', '萨卢佐的曼弗雷多三世', 1215, 1244, '2 February 1215 – 29 October 1244', '1215年2月2日—1244年10月29日'),
        ('Thomas I of Saluzzo', '萨卢佐的托马索一世', 1244, 1296, '29 October 1244 – 3 December 1296, under regency to 1254', '1244年10月29日—1296年12月3日，至1254年由人摄政'),
        ('Manfred IV of Saluzzo', '萨卢佐的曼弗雷多四世', 1296, 1334, '3 December 1296 – 29 December 1334 (died 1340)', '1296年12月3日—1334年12月29日（1340年卒）'),
        ('Frederick I of Saluzzo', '萨卢佐的费德里科一世', 1334, 1336, '29 December 1334 – 29 June 1336', '1334年12月29日—1336年6月29日'),
        ('Thomas II of Saluzzo', '萨卢佐的托马索二世', 1336, 1357, '29 June 1336 – 15 August 1357; prisoner of Manfred V 1341–1344', '1336年6月29日—1357年8月15日；1341—1344年为曼弗雷多五世所囚'),
        ('Frederick II of Saluzzo', '萨卢佐的费德里科二世', 1357, 1396, '15 August 1357 – 1396', '1357年8月15日—1396年'),
        ('Thomas III of Saluzzo', '萨卢佐的托马索三世', 1396, 1416, '1396 – October 1416', '1396年—1416年10月'),
        ('Ludovico I of Saluzzo', '萨卢佐的卢多维科一世', 1416, 1475, 'October 1416 – 8 April 1475, under regency to 1424', '1416年10月—1475年4月8日，至1424年由人摄政'),
        ('Ludovico II of Saluzzo', '萨卢佐的卢多维科二世', 1475, 1487, '8 April 1475 – 7 April 1487 (first time)', '1475年4月8日—1487年4月7日（第一次）'),
        ('Ludovico II of Saluzzo', '萨卢佐的卢多维科二世', 1490, 1504, '20 August 1490 – 27 January 1504 (second time)', '1490年8月20日—1504年1月27日（第二次）'),
        ('Michele Antonio of Saluzzo', '萨卢佐的米凯莱·安东尼奥', 1504, 1528, '27 January 1504 – 18 October 1528, under his mother Margaret of Foix', '1504年1月27日—1528年10月18日，由其母富瓦的玛格丽特辅政'),
        ('Giovanni Ludovico of Saluzzo', '萨卢佐的乔瓦尼·卢多维科', 1528, 1529, '18 October 1528 – 29 June 1529 (deposed; again June 1543 – March 1544)', '1528年10月18日—1529年6月29日（被废；1543年6月—1544年3月再立）'),
        ('Francesco Ludovico of Saluzzo', '萨卢佐的弗朗切斯科·卢多维科', 1529, 1537, '29 June 1529 – 28 March 1537', '1529年6月29日—1537年3月28日'),
        ('Gabriele of Saluzzo', '萨卢佐的加布里埃莱', 1537, 1548, '3 November 1537 – 23 February 1548, the last marquis (deposed by the Spanish June 1543 – March 1544); the French commissioner governed March–November 1537 (§3.3a)', '1537年11月3日—1548年2月23日，末代侯爵（1543年6月—1544年3月为西班牙人所废）；1537年3—11月由法国专员治理（§3.3a）')]:
    add(SAL, MON, MRQ, en, zh, s, e, nen, nzh, SRC_S)
add(SAL, RIV, MRQ, 'Manfred V of Saluzzo', '萨卢佐的曼弗雷多五世', 1341, 1344, 'Pretender who held the march while Thomas II was his prisoner, April 1341 – 27 March 1344, with Angevin support', '托马索二世被囚期间据有边区之僭位者，1341年4月—1344年3月27日，得安茹家族支持', SRC_S)
for en, zh, s, e, nen, nzh in [
        ('Beatrice of Savoy', '萨伏依的贝阿特丽丝', 1244, 1247, 'Regent for her son Thomas I, 1244–1247', '为其子托马索一世摄政，1244—1247年'),
        ('Boniface II of Montferrat', '蒙费拉托的卜尼法斯二世', 1247, 1253, 'Regent for Thomas I, 1247 – 12 June 1253', '为托马索一世摄政，1247年—1253年6月12日'),
        ('Margaret of Roucy', '鲁西的玛格丽特', 1416, 1419, 'Regent (governatrice) for her son Ludovico I, 1416–1419', '为其子卢多维科一世摄政（女总督），1416—1419年'),
        ('Valerano of Saluzzo', '萨卢佐的瓦莱拉诺', 1419, 1424, 'Regent for Ludovico I, 1419–1424 (Valerano Saluzzo della Manta)', '为卢多维科一世摄政，1419—1424年（曼塔的瓦莱拉诺·萨卢佐）'),
        ('Margaret of Foix', '富瓦的玛格丽特', 1504, 1528, 'Regent for her son Michele Antonio, tutrix to 1521 and then governor', '为其子米凯莱·安东尼奥摄政，至1521年为监护人，其后为女总督')]:
    add(SAL, REG, RG, en, zh, s, e, nen, nzh, SRC_S)

# ------------------------------------------------------------------ 4. attributes (§7): the legacy undated rows replaced by dated rows per span
for pid_ in (EST, URB):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
def SPANS(pid_):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid_), key=lambda s: int(s['start']))]
def per_span(pid_, attr, val, role, nen, nzh, cert=C, src=W, within=None):
    """One row per span (or per span clipped to `within`), the first primary (V8)."""
    first = not any(r['polity_id'] == pid_ and r['attribute'] == attr and r['is_primary'] == T for r in d.t['polity_attributes'])
    for a_, b_ in SPANS(pid_):
        if within:
            a_, b_ = max(a_, within[0]), min(b_, within[1])
            if a_ >= b_:
                continue
        A(pid_, attr, val, role, a_, b_, nen, nzh, cert=cert, primary=T if first else F, src=src); first = False
# the Este
per_span(EST, 'religion', 'rel.catholicism', 'official', 'Latin Christianity', '拉丁基督教', src=SRC_E)
per_span(EST, 'ethnic_group', 'eth.italian', 'ruling', 'The Este and the Emilian nobility; from 1814 the Austria-Este dukes with an Italian court', '埃斯特家族与艾米利亚贵族；1814年起为奥地利-埃斯特诸公爵与意大利宫廷', cert=PR, src=SRC_E)
per_span(EST, 'language', 'lang.italian', 'majority', 'The Emilian vernaculars of Ferrara, Modena and Reggio', '费拉拉、摩德纳与雷焦之艾米利亚方言', cert=PR, src=SRC_E)
per_span(EST, 'language', 'lang.latin', 'official', 'Latin, the language of the chancery and the statutes', '拉丁语，文书院与法规之语言', cert=PR, src=SRC_E, within=(1288, 1471))
per_span(EST, 'language', 'lang.italian', 'official', 'Italian beside Latin at the ducal court and chancery', '公爵宫廷与文书院于拉丁语之外用意大利语', cert=PR, src=SRC_E, within=(1471, 1859))
per_span(EST, 'government_type', 'gov.mon', '', 'A hereditary signoria, papal vicars for Ferrara and imperial vicars, then dukes, for Modena and Reggio', '世袭领主统治，为费拉拉之教宗代理人及摩德纳与雷焦之帝国代理人，继为公爵', src=SRC_E)
per_span(EST, 'capital', 'place.ferrara', 'seat', 'Ferrara, the seat of the Este court', '费拉拉，埃斯特宫廷所在', src=SRC_E, within=(1288, 1598))
per_span(EST, 'capital', 'place.modena', 'seat', 'Modena, the residence from 30 January 1598', '摩德纳，1598年1月30日起为驻地', src=SRC_E, within=(1598, 1859))
# Urbino
per_span(URB, 'religion', 'rel.catholicism', 'official', 'Latin Christianity', '拉丁基督教', src=SRC_U)
per_span(URB, 'ethnic_group', 'eth.italian', 'ruling', 'The Montefeltro, then the della Rovere, with the nobility of the Marche', '蒙泰费尔特罗家族，继为德拉·罗韦雷家族，与马尔凯贵族', cert=PR, src=SRC_U)
per_span(URB, 'language', 'lang.italian', 'majority', 'The vernaculars of the northern Marche', '马尔凯北部方言', cert=PR, src=SRC_U)
per_span(URB, 'language', 'lang.latin', 'official', 'Latin, the language of the chancery and the papal vicariate', '拉丁语，文书院与宗座代理之语言', cert=PR, src=SRC_U, within=(1376, 1474))
per_span(URB, 'language', 'lang.italian', 'official', 'Italian beside Latin at Federico\'s court and after', '费德里科宫廷及其后于拉丁语之外用意大利语', cert=PR, src=SRC_U, within=(1474, 1625))
per_span(URB, 'government_type', 'gov.mon', '', 'A hereditary lordship, papal vicars and dukes', '世袭领主统治，宗座代理人与公爵', src=SRC_U)
per_span(URB, 'capital', 'place.urbino', 'seat', 'Urbino', '乌尔比诺', src=SRC_U, within=(1376, 1523))
per_span(URB, 'capital', 'place.pesaro', 'seat', 'Pesaro, the della Rovere capital from 1523', '佩萨罗，1523年起为德拉·罗韦雷家族首府', src=SRC_U, within=(1523, 1625))
# Mantua
A(MAN, 'religion', 'rel.catholicism', 'official', 1335, 1707, 'Latin Christianity; a Jewish community under ducal protection', '拉丁基督教；受公爵保护之犹太社群', src=SRC_M)
A(MAN, 'ethnic_group', 'eth.italian', 'ruling', 1335, 1707, 'The Gonzaga and the Mantuan nobility', '贡扎加家族与曼托瓦贵族', cert=PR, src=SRC_M)
A(MAN, 'language', 'lang.italian', 'majority', 1335, 1707, 'The Mantuan vernacular (Emilian–Lombard)', '曼托瓦方言（艾米利亚—伦巴第）', cert=PR, src=SRC_M)
A(MAN, 'language', 'lang.latin', 'official', 1335, 1460, 'Latin, the language of the chancery', '拉丁语，文书院之语言', cert=PR, primary=F, src=SRC_M)
A(MAN, 'language', 'lang.italian', 'official', 1460, 1707, 'Italian beside Latin in the chancery and at court', '文书院与宫廷于拉丁语之外用意大利语', cert=PR, primary=F, src=SRC_M)
A(MAN, 'government_type', 'gov.mon', '', 1335, 1707, 'A hereditary signoria of captains general and imperial vicars, marquises from 1433, dukes from 1530', '世袭领主统治，总长官与帝国代理人，1433年起为侯爵，1530年起为公爵', src=SRC_M)
A(MAN, 'capital', 'place.mantua', 'seat', 1335, 1707, 'Mantua', '曼托瓦', src=SRC_M)
# Rimini
A(RIM, 'religion', 'rel.catholicism', 'official', 1355, 1500, 'Latin Christianity', '拉丁基督教', src=SRC_R)
A(RIM, 'ethnic_group', 'eth.italian', 'ruling', 1355, 1500, 'The Malatesta and the Romagnol nobility', '马拉泰斯塔家族与罗马涅贵族', cert=PR, src=SRC_R)
A(RIM, 'language', 'lang.italian', 'majority', 1355, 1500, 'The Romagnol vernacular', '罗马涅方言', cert=PR, src=SRC_R)
A(RIM, 'language', 'lang.latin', 'official', 1355, 1500, 'Latin, the language of the chancery and of Sigismondo\'s humanists', '拉丁语，文书院与西吉斯蒙多人文学者之语言', cert=PR, primary=F, src=SRC_R)
A(RIM, 'government_type', 'gov.mon', '', 1355, 1500, 'A hereditary signoria of papal vicars', '世袭领主统治，宗座代理人', src=SRC_R)
A(RIM, 'capital', 'place.rimini', 'seat', 1355, 1500, 'Rimini', '里米尼', src=SRC_R)
# Saluzzo
per_span(SAL, 'religion', 'rel.catholicism', 'official', 'Latin Christianity; Waldensians in the upper valleys', '拉丁基督教；上游诸谷有瓦勒度派', src=SRC_S)
per_span(SAL, 'ethnic_group', 'eth.italian', 'ruling', 'The Del Vasto marquises and the Piedmontese nobility', '德尔瓦斯托家族侯爵与皮埃蒙特贵族', cert=PR, src=SRC_S)
per_span(SAL, 'language', 'lang.piedmontese', 'majority', 'Piedmontese; Occitan in the Alpine valleys', '皮埃蒙特语；阿尔卑斯诸谷用奥克语', cert=PR, src=SRC_S)
per_span(SAL, 'language', 'lang.latin', 'official', 'Latin, the language of the charters and the statutes', '拉丁语，特许状与法规之语言', cert=PR, src=SRC_S)
per_span(SAL, 'government_type', 'gov.mon.feudal', '', 'Marquises over vassal lords and towns, with the commune of Saluzzo created by the marquis (1255)', '侯爵统辖封臣领主与城镇，萨卢佐公社由侯爵创立（1255年）', src=SRC_S)
per_span(SAL, 'capital', 'place.saluzzo', 'seat', 'Saluzzo; the court also at Revello', '萨卢佐；宫廷亦驻雷韦洛', src=SRC_S)
# Montferrat, second span
for attr, val, role, nen, nzh in [
        ('language', 'lang.latin', 'official', 'Latin and Italian in the chancery and the Senate', '文书院与元老院用拉丁语与意大利语'),
        ('language', 'lang.piedmontese', 'majority', 'Piedmontese (Monferrino)', '皮埃蒙特语（蒙费拉托话）'),
        ('religion', 'rel.catholicism', 'official', 'Latin Christianity', '拉丁基督教'),
        ('ethnic_group', 'eth.italian', 'ruling', 'Margaret Palaiologina, the Gonzaga and the Montferrine nobility', '玛格丽塔·帕里奥洛吉娜、贡扎加家族与蒙费拉托贵族'),
        ('capital', 'place.casale_monferrato', 'seat', 'Casale, seat of the governor and the Senate', '卡萨莱，总督与元老院所在'),
        ('government_type', 'gov.mon.feudal', '', 'The marchioness and her consorts and sons through a governor, with the estates of Montferrat', '女侯爵及其夫与诸子经总督治理，有蒙费拉托等级会议')]:
    A(MOF, attr, val, role, 1536, 1566, nen, nzh, cert=PR, primary=F, src=SRC_MO)

# ------------------------------------------------------------------ 5. names, relations
d.add_name(EST, 'alternative', 'Lordship of Ferrara', '费拉拉领地', source=SRC_E, note_en='Signoria di Ferrara: the Este lordship of Ferrara, Modena and Reggio before the ducal titles (1288–1471); years left empty because the name runs across the gap of 1308–1317 (V10)', note_zh='“费拉拉领地”：公爵头衔以前（1288—1471年）埃斯特家族之费拉拉、摩德纳与雷焦领地；名称跨越1308—1317年之中断，故不填年份（V10）')
d.add_name(EST, 'alternative', 'Duchy of Ferrara', '费拉拉公国', start=1471, end=1598, source=SRC_E, note_en='Ducatus Ferrariensis, the papal duchy (1471) at the seat of the Este court; the legacy polity P00739, merged here (D1 a)', note_zh='“费拉拉公国”，埃斯特宫廷所在之教宗公国（1471年）；既有政体P00739并入此处（D1 a）')
d.add_name(EST, 'alternative', 'Este state', '埃斯特国家', source=SRC_E, note_en='Stati Estensi, the historians\' name for the Este lands; years left empty because the name runs across the gaps (V10)', note_zh='“埃斯特诸邦”，史家对埃斯特家族领地之称；名称跨越中断，故不填年份（V10）')
d.add_name(URB, 'alternative', 'County of Urbino', '乌尔比诺伯国', start=1376, end=1474, source=SRC_U, note_en='The Montefeltro counts of Urbino before Federico\'s ducal title (1474), with Oddantonio\'s brief duchy of 1443–1444', note_zh='费德里科获公爵头衔（1474年）以前之蒙泰费尔特罗家族乌尔比诺伯爵，含奥丹托尼奥1443—1444年之短暂公国')
d.add_name(MAN, 'alternative', 'Lordship of Mantua', '曼托瓦领地', start=1335, end=1433, source=SRC_M, note_en='The captaincy general of the Gonzaga', note_zh='贡扎加家族之总长官统治')
d.add_name(MAN, 'alternative', 'Marquisate of Mantua', '曼托瓦侯国', start=1433, end=1530, source=SRC_M, note_en='Marchionatus Mantuanus (Sigismund\'s grant, 1433)', note_zh='“曼托瓦侯国”（西吉斯蒙德之授予，1433年）')
d.add_name(RIM, 'alternative', 'Malatesta lordship', '马拉泰斯塔领地', start=1355, end=1500, source=SRC_R, note_en='Signoria dei Malatesta: Rimini with Fano, Cesena and the lands of the vicariate', note_zh='“马拉泰斯塔领地”：里米尼连同法诺、切塞纳及代理权所及之地')
REL = [((EST, HRE, 'split_from'), dict(start='1288', certainty=PR, source=SRC_E, note_en='Imperial Modena and Reggio and papal Ferrara under one lord with his own wars and alliances (I1)', note_zh='帝国之摩德纳与雷焦及教宗之费拉拉归同一领主，自行作战与结盟（I1）')),
       ((URB, PAP, 'split_from'), dict(start='1376', certainty=PR, source=SRC_U, note_en='Papal lands under a hereditary lord with his own wars (I1)', note_zh='教宗领地归世袭领主，自行作战（I1）')),
       ((URB, PAP, 'merged_into'), dict(start='1625', certainty=C, source=SRC_U, note_en='Devolved to the Papal States: the papal governor from 1 January 1625, the legation of Urbino after 1631', note_zh='归还教宗国：1625年1月1日起由教宗总督治理，1631年后为乌尔比诺使节区')),
       ((SAL, HRE, 'split_from'), dict(start='1142', certainty=PR, source=SRC_S, note_en='An Aleramic march of the Kingdom of Italy under nominal imperial overlordship (I1)', note_zh='意大利王国之阿莱拉莫边区，名义上奉皇帝宗主权（I1）')),
       ((SAL, FRA, 'merged_into'), dict(start='1548', certainty=C, source=SRC_S, note_en='Annexed by France (29 July 1548) as the marquisate of Saluces, under French governors to 1588', note_zh='为法国所并吞（1548年7月29日）为萨卢斯侯爵领，至1588年由法国总督治理')),
       ((MAN, HRE, 'split_from'), dict(start='1335', certainty=PR, source=SRC_M, note_en='An imperial city under the Gonzaga captains and imperial vicars with their own wars (I1)', note_zh='帝国城市归贡扎加家族长官与帝国代理人，自行作战（I1）')),
       ((MAN, AUT, 'merged_into'), dict(start='1707', certainty=C, source=SRC_M, note_en='Occupied by the Austrians (April 1707), confiscated by the Empire (1708) and governed from Milan', note_zh='为奥地利人占领（1707年4月），帝国没收（1708年）并自米兰治理')),
       ((MOF, MAN, 'merged_into'), dict(start='1566', certainty=PR, source=SRC_MO, note_en='Fully incorporated into the Gonzaga state at Margaret Palaiologina\'s death (28 December 1566)', note_zh='玛格丽塔·帕里奥洛吉娜卒（1566年12月28日）时完全并入贡扎加国家')),
       ((RIM, PAP, 'split_from'), dict(start='1355', certainty=PR, source=SRC_R, note_en='Papal vicars by Albornoz\'s grant, with their own wars and condotte (I1)', note_zh='依阿尔沃诺斯之授予为宗座代理人，自行作战与受雇（I1）')),
       ((RIM, PAP, 'merged_into'), dict(start='1500', certainty=C, source=SRC_R, note_en='Taken by Cesare Borgia for his papal duchy of Romagna (1500); Venetian 1503–1509, then papal', note_zh='为切萨雷·波吉亚所取，纳入其教宗之罗马涅公国（1500年）；1503—1509年属威尼斯，其后归教宗'))]
for args, kw in REL:
    d.add_relation(*args, **kw)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs_, p, py, pen, pzh, **kw):
    return M(a, ay, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, pen, pzh, **G, **kw)
MR = 'Duchy of Modena and Reggio'
MEAS = {
  EST: [M(7.5, 1295, 'Ferrara, Modena and Reggio; estimate (Cliopatria draws the Este state only from 1815)', '费拉拉、摩德纳与雷焦；估计（Cliopatria仅自1815年起绘埃斯特国家）', 0.35, 1295, 'the three cities and their contadi', '三城及其周边'),
        M(6, 1340, 'Ferrara with Rovigo and the Polesine, and Modena from 1336; estimate', '费拉拉连同罗维戈与波莱西内，1336年起连同摩德纳；估计', 0.3, 1340, 'before the Black Death', '黑死病以前'),
        M(6.5, 1370, 'Ferrara and Modena; estimate', '费拉拉与摩德纳；估计', 0.25, 1370, 'after the plagues', '诸次瘟疫以后'),
        M(9.5, 1420, 'with Reggio and Parma (1409–1420); estimate', '连同雷焦与帕尔马（1409—1420年）；估计', 0.33, 1420, 'the Este lands', '埃斯特领地'),
        M(9, 1460, 'Ferrara, Modena, Reggio, the Polesine and the Garfagnana; estimate', '费拉拉、摩德纳、雷焦、波莱西内与加尔法尼亚纳；估计', 0.4, 1460, 'the Este lands', '埃斯特领地'),
        M(8.5, 1490, 'after the loss of the Polesine to Venice (1484); estimate', '波莱西内失于威尼斯（1484年）以后；估计', 0.45, 1490, 'the duchies', '诸公国'),
        M(8.6, 1540, 'Ferrara, Modena, Reggio and the Garfagnana after the papal years; estimate', '教宗据有之年后之费拉拉、摩德纳、雷焦与加尔法尼亚纳；估计', 0.46, 1540, 'the duchies', '诸公国'),
        M(8.7, 1580, 'the duchies before the devolution; estimate', '归还以前之诸公国；估计', 0.5, 1580, 'the duchies', '诸公国'),
        M(5.6, 1650, 'Modena, Reggio, the Garfagnana and Correggio; estimate', '摩德纳、雷焦、加尔法尼亚纳与科雷焦；估计', 0.3, 1650, 'after the plague of 1630', '1630年瘟疫以后'),
        M(6, 1720, 'with Mirandola (1711); estimate', '连同米兰多拉（1711年）；估计', 0.33, 1720, 'the duchy', '公国'),
        M(6.2, 1740, 'with Novellara (1737); estimate', '连同诺韦拉拉（1737年）；估计', 0.35, 1740, 'the duchy', '公国'),
        M(6.3, 1770, 'the duchy; estimate', '公国；估计', 0.4, 1770, 'WorldStatesmen: 400,000 with Reggio (1770)', 'WorldStatesmen：连同雷焦40万（1770年）', psrc=WS_A, pc='probable'),
        MG(6.82, 1830, MR, '1815–1847', 0.39, 1830, 'the restored duchy with Massa and Carrara', '复辟之公国连同马萨与卡拉拉'),
        MG(7.1, 1855, MR, '1849–1858', 0.6, 1855, 'WorldStatesmen: 605,000 (1857)', 'WorldStatesmen：60.5万（1857年）', psrc=WS_A, pc='probable')],
  URB: [M(1.8, 1390, 'Urbino, Cagli and Gubbio; estimate (Cliopatria draws no Urbino layer)', '乌尔比诺、卡利与古比奥；估计（Cliopatria无乌尔比诺图层）', 0.08, 1390, 'the Montefeltro state', '蒙泰费尔特罗国家'),
        M(2.5, 1420, 'with Guidantonio\'s Umbrian lordships; estimate', '连同圭丹托尼奥之翁布里亚诸领地；估计', 0.1, 1420, 'the Montefeltro state', '蒙泰费尔特罗国家'),
        M(3.5, 1470, 'with Fossombrone and the lands won from the Malatesta; estimate', '连同福松布罗内及得自马拉泰斯塔家族之地；估计', 0.15, 1470, 'the county', '伯国'),
        M(3.6, 1495, 'the duchy; estimate', '公国；估计', 0.15, 1495, 'the duchy', '公国'),
        M(4.5, 1514, 'with Pesaro and Senigallia; estimate', '连同佩萨罗与塞尼加利亚；估计', 0.2, 1514, 'the duchy', '公国'),
        M(4.6, 1550, 'Urbino, Pesaro, Senigallia, Gubbio and Montefeltro; estimate', '乌尔比诺、佩萨罗、塞尼加利亚、古比奥与蒙泰费尔特罗；估计', 0.22, 1550, 'the duchy', '公国'),
        M(4.7, 1600, 'the duchy; estimate', '公国；估计', 0.25, 1600, 'the duchy', '公国')],
  MAN: [M(4.6, 1350, 'Mantua and Reggio; estimate (Cliopatria draws no Mantua layer)', '曼托瓦与雷焦；估计（Cliopatria无曼托瓦图层）', 0.2, 1350, 'before the Black Death', '黑死病以前'),
        M(2.4, 1390, 'the Mantovano after Reggio was sold; estimate', '售出雷焦后之曼托瓦地区；估计', 0.15, 1390, 'the Mantovano', '曼托瓦地区'),
        M(2.5, 1420, 'the Mantovano with Asola and Ostiglia; estimate', '曼托瓦地区连同阿索拉与奥斯蒂利亚；估计', 0.16, 1420, 'the Mantovano', '曼托瓦地区'),
        M(2.6, 1460, 'the marquisate; estimate', '侯国；估计', 0.18, 1460, 'the marquisate', '侯国'),
        M(2.7, 1500, 'the marquisate; estimate', '侯国；估计', 0.2, 1500, 'the marquisate', '侯国'),
        M(5.4, 1570, 'Mantua with Montferrat (incorporated 1566); estimate', '曼托瓦连同蒙费拉托（1566年并入）；估计', 0.4, 1570, 'the duchies', '诸公国'),
        M(5.5, 1600, 'Mantua and Montferrat; estimate', '曼托瓦与蒙费拉托；估计', 0.45, 1600, 'the duchies', '诸公国'),
        M(5.3, 1629, 'Mantua and Montferrat in the war; estimate', '战争中之曼托瓦与蒙费拉托；估计', 0.38, 1629, 'war and plague', '战争与瘟疫'),
        M(4.4, 1670, 'Mantua and two-thirds of Montferrat after Cherasco; estimate', '凯拉斯科后之曼托瓦与三分之二蒙费拉托；估计', 0.35, 1670, 'the duchies', '诸公国')],
  MOF: [None] * 7 + [M(2.8, 1550, 'the march under the Gonzaga; estimate', '贡扎加家族治下之边区；估计', 0.15, 1550, 'the march', '边区')],
  RIM: [M(2.5, 1370, 'Rimini, Fano, Pesaro, Fossombrone and from 1378 Cesena; estimate (Cliopatria draws no Malatesta layer)', '里米尼、法诺、佩萨罗、福松布罗内及1378年起之切塞纳；估计（Cliopatria无马拉泰斯塔图层）', 0.1, 1370, 'the vicariate', '代理领地'),
        M(2.2, 1410, 'Rimini, Fano and Cesena with the hill castles; estimate', '里米尼、法诺与切塞纳连同山地诸堡；估计', 0.09, 1410, 'the lordship', '领地'),
        M(2, 1450, 'Rimini, Fano, Senigallia and the castles before Pius II\'s war; estimate', '庇护二世之战以前之里米尼、法诺、塞尼加利亚与诸堡；估计', 0.08, 1450, 'the lordship', '领地'),
        M(0.6, 1480, 'Rimini and its contado; estimate', '里米尼及其周边；估计', 0.04, 1480, 'the reduced lordship', '缩小之领地')],
  SAL: [M(1, 1200, 'the march between the Stura, the Po and the Alps; estimate (Cliopatria draws no Saluzzo layer)', '斯图拉河、波河与阿尔卑斯山之间之边区；估计（Cliopatria无萨卢佐图层）', 0.03, 1200, 'the march', '边区'),
        M(1.5, 1270, 'with Carmagnola and Racconigi; estimate', '连同卡尔马尼奥拉与拉科尼吉；估计', 0.05, 1270, 'the march', '边区'),
        M(1.6, 1320, 'the march before the civil war; estimate', '内战以前之边区；估计', 0.06, 1320, 'the march', '边区'),
        M(1.3, 1390, 'after the losses to Savoy; estimate', '失地于萨伏依以后；估计', 0.04, 1390, 'the march', '边区'),
        M(1.4, 1450, 'the march; estimate', '边区；估计', 0.05, 1450, 'the march', '边区'),
        M(1.5, 1520, 'the march under Margaret of Foix; estimate', '富瓦的玛格丽特治下之边区；估计', 0.06, 1520, 'the march', '边区')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = (EST, URB, SAL, MAN, RIM, MOF)
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows = ph_rows(pid_)
    assert len(rows) == len(MEAS[pid_]), (pid_, len(rows), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows, MEAS[pid_]):
        if v is None:
            continue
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
    # the Este
    ('Obizzo II made lord of Modena', '奥比佐二世受推为摩德纳领主', 'evt.annexation', 1288, 1288, [(EST, 'party', ST_)],
     'The commune of Modena chose Obizzo II d\'Este, perpetual lord of Ferrara, as its lord (15 December 1288); Reggio followed in 1289.', '摩德纳公社推费拉拉终身领主奥比佐二世·德·埃斯特为其领主（1288年12月15日）；1289年雷焦继之。', dict(source=SRC_E)),
    ('Revolt of Modena and Reggio against Azzo VIII', '摩德纳与雷焦反阿佐八世之叛乱', 'evt.revolt', 1306, 1306, [(EST, 'affected', '')],
     'Modena and Reggio rose against Azzo VIII (January 1306) when he tried to assign them to his Neapolitan bride, and a league of neighbouring cities occupied them.', '阿佐八世欲以摩德纳与雷焦予其那不勒斯新娘，二城起事（1306年1月），邻近诸城之同盟占领之。', dict(source=SRC_E)),
    ('War of Ferrara (1308–1313)', '费拉拉战争（1308—1313年）', 'evt.war', 1308, 1313, [(EST, 'affected', EN_), (VEN, 'party', ''), (PAP, 'party', '')],
     'Fresco d\'Este ceded Ferrara to Venice (October 1308); Clement V\'s army took it (August 1309) and Robert of Naples governed it for the pope.', '弗雷斯科·德·埃斯特将费拉拉让予威尼斯（1308年10月）；克雷芒五世之军取之（1309年8月），那不勒斯之罗贝尔代教宗治理。', dict(wikidata='Q3778668', source=SRC_E)),
    ('Return of the Este to Ferrara', '埃斯特家族返回费拉拉', 'evt.restoration', 1317, 1317, [(EST, 'party', ST_)],
     'The Ferrarese rose against the Angevin garrison and recalled Rinaldo, Obizzo and Niccolò d\'Este (22 August 1317).', '费拉拉人起事反安茹驻军，召回里纳尔多、奥比佐与尼科洛·德·埃斯特（1317年8月22日）。', dict(source=SRC_E)),
    ('Death of Obizzo III d\'Este', '奥比佐三世·德·埃斯特之死', 'evt.succession', 1352, 1352, [(EST, 'party', PH_)],
     'Obizzo III died (20 March 1352); his son Aldobrandino III succeeded.', '奥比佐三世卒（1352年3月20日）；其子阿尔多布兰迪诺三世继位。', dict(source=SRC_E)),
    ('Revolt of Ferrara (1385)', '费拉拉叛乱（1385年）', 'evt.revolt', 1385, 1385, [(EST, 'affected', '')],
     'A tax revolt in Ferrara killed the official Tommaso da Tortona; Niccolò II began the Castello Estense.', '费拉拉抗税叛乱杀官员托尔托纳的托马索；尼科洛二世始建埃斯特城堡。', dict(source=SRC_E)),
    ('Accession of Niccolò III d\'Este', '尼科洛三世·德·埃斯特即位', 'evt.succession', 1393, 1393, [(EST, 'party', PH_)],
     'Alberto d\'Este died (30 July 1393); his ten-year-old son Niccolò III succeeded under a council of regency.', '阿尔贝托·德·埃斯特卒（1393年7月30日）；其十岁之子尼科洛三世在摄政会议辅佐下继位。', dict(source=SRC_E)),
    ('Death of Niccolò III d\'Este', '尼科洛三世·德·埃斯特之死', 'evt.succession', 1441, 1441, [(EST, 'party', PH_)],
     'Niccolò III died (26 December 1441); his natural son Leonello succeeded.', '尼科洛三世卒（1441年12月26日）；其庶子莱昂内洛继位。', dict(source=SRC_E)),
    ('Borso d\'Este made Duke of Modena and Reggio', '博尔索·德·埃斯特受封摩德纳与雷焦公爵', 'evt.constitution', 1452, 1452, [(EST, 'party', '')],
     'Frederick III made Borso Duke of Modena and Reggio and Count of Rovigo (18 May 1452).', '腓特烈三世封博尔索为摩德纳与雷焦公爵及罗维戈伯爵（1452年5月18日）。', dict(source=SRC_E)),
    ('Creation of the Duchy of Ferrara', '费拉拉公国之设立', 'evt.constitution', 1471, 1471, [(EST, 'party', PH_)],
     'Paul II made Borso Duke of Ferrara (14 April 1471); Borso died in August and his half-brother Ercole I succeeded.', '保罗二世封博尔索为费拉拉公爵（1471年4月14日）；博尔索于8月卒，其异母弟埃尔科莱一世继位。', dict(source=SRC_E)),
    ('War of Ferrara (1482–1484)', '费拉拉战争（1482—1484年）', 'evt.war', 1482, 1484, [(EST, 'party', ''), (VEN, 'party', ''), (PAP, 'party', '')],
     'Venice and Sixtus IV made war on Ercole I; by the Peace of Bagnolo (1484) Ferrara lost the Polesine of Rovigo to Venice.', '威尼斯与西斯笃四世攻埃尔科莱一世；依巴尼奥洛和约（1484年）费拉拉失罗维戈之波莱西内予威尼斯。', dict(wikidata='Q2445409', source=SRC_E)),
    ('Death of Ercole I d\'Este', '埃尔科莱一世·德·埃斯特之死', 'evt.succession', 1505, 1505, [(EST, 'party', PH_)],
     'Ercole I died (25 January 1505); his son Alfonso I succeeded.', '埃尔科莱一世卒（1505年1月25日）；其子阿方索一世继位。', dict(source=SRC_E)),
    ('Battle of Polesella', '波莱塞拉战役', 'evt.battle', 1509, 1509, [(EST, 'party', ''), (VEN, 'party', '')],
     'Alfonso I\'s artillery destroyed a Venetian river fleet on the Po (22 December 1509).', '阿方索一世之火炮于波河上摧毁威尼斯河上舰队（1509年12月22日）。', dict(wikidata='Q3636579', source=SRC_E)),
    ('Battle of Ravenna (1512)', '拉文纳战役（1512年）', 'evt.battle', 1512, 1512, [(EST, 'party', ''), (FRA, 'party', '')],
     'The French and Alfonso I\'s artillery defeated the Spanish and papal army of the Holy League (11 April 1512).', '法军与阿方索一世之火炮击败神圣同盟之西班牙与教宗军（1512年4月11日）。', dict(wikidata='Q1137980', source=SRC_E)),
    ('Death of Ercole II d\'Este', '埃尔科莱二世·德·埃斯特之死', 'evt.succession', 1559, 1559, [(EST, 'party', PH_)],
     'Ercole II died (3 October 1559); his son Alfonso II succeeded.', '埃尔科莱二世卒（1559年10月3日）；其子阿方索二世继位。', dict(source=SRC_E)),
    ('Devolution of Ferrara', '费拉拉之归还', 'evt.annexation', 1597, 1598, [(EST, 'affected', PH_), (PAP, 'party', '')],
     'On Alfonso II\'s death without legitimate heirs Clement VIII claimed Ferrara as a vacant fief; Cesare d\'Este gave it up (16 January 1598) and moved to Modena.', '阿方索二世无嫡嗣而卒，克雷芒八世以费拉拉为空缺封地收回；切萨雷·德·埃斯特让出（1598年1月16日）并迁往摩德纳。', dict(source=SRC_E)),
    ('French occupation of Modena (1702–1706)', '法国占领摩德纳（1702—1706年）', 'evt.invasion', 1702, 1706, [(EST, 'affected', PH_), (FRA, 'party', '')],
     'In the War of the Spanish Succession the French occupied Modena and Reggio (August 1702); Rinaldo III went to Bologna and his regent governed until the Austrians came (November 1706).', '西班牙王位继承战争中法国占领摩德纳与雷焦（1702年8月）；里纳尔多三世往博洛尼亚，由其摄政治理至奥军到来（1706年11月）。', dict(source=SRC_E)),
    ('Mirandola acquired by Modena', '摩德纳取得米兰多拉', 'evt.annexation', 1711, 1711, [(EST, 'party', '')],
     'Rinaldo III bought the confiscated duchy of Mirandola and the marquisate of Concordia from the emperor (3 April 1711).', '里纳尔多三世向皇帝购得被没收之米兰多拉公国与孔科尔迪亚侯国（1711年4月3日）。', dict(source=SRC_E)),
    ('French occupation of Modena (1734–1736)', '法国占领摩德纳（1734—1736年）', 'evt.invasion', 1734, 1736, [(EST, 'affected', EN_), (FRA, 'party', '')],
     'In the War of the Polish Succession Rinaldo III fled (14 July 1734) and the French occupied Modena and Reggio until 23 May 1736.', '波兰王位继承战争中里纳尔多三世出逃（1734年7月14日），法国占领摩德纳与雷焦至1736年5月23日。', dict(source=SRC_E)),
    ('Restoration of Rinaldo III d\'Este', '里纳尔多三世·德·埃斯特复位', 'evt.restoration', 1736, 1736, [(EST, 'party', ST_)],
     'Rinaldo III returned to Modena (24 May 1736) under the Austro-French preliminaries of Vienna.', '依奥法维也纳初步和约，里纳尔多三世返回摩德纳（1736年5月24日）。', dict(source=SRC_E)),
    ('Austrian occupation of Modena (1742–1749)', '奥地利占领摩德纳（1742—1749年）', 'evt.invasion', 1742, 1749, [(EST, 'affected', EN_), (AUT, 'party', '')],
     'Francesco III joined Spain in the War of the Austrian Succession; Austrian and Sardinian troops occupied the duchy (May 1742), governed by an administrator-general until 1749.', '奥地利王位继承战争中弗朗切斯科三世加入西班牙一方；奥地利与撒丁军占领公国（1742年5月），由总管治理至1749年。', dict(source=SRC_E)),
    ('Restoration of Francesco III d\'Este', '弗朗切斯科三世·德·埃斯特复位', 'evt.restoration', 1749, 1749, [(EST, 'party', ST_)],
     'Restored by the Treaty of Aix-la-Chapelle (1748), Francesco III reoccupied Modena, Reggio and Mirandola (January–February 1749).', '依亚琛条约（1748年）复位，弗朗切斯科三世重占摩德纳、雷焦与米兰多拉（1749年1—2月）。', dict(source=SRC_E)),
    ('French conquest of Modena (1796)', '法国征服摩德纳（1796年）', 'evt.invasion', 1796, 1796, [(EST, 'affected', EN_), (FR1, 'party', '')],
     'Bonaparte\'s army occupied Modena (6 October 1796); with Reggio, Bologna and Ferrara it formed the Cispadane Republic.', '波拿巴之军占领摩德纳（1796年10月6日）；与雷焦、博洛尼亚及费拉拉组成奇斯帕达纳共和国。', dict(source=SRC_E)),
    ('Restoration of Francis IV of Modena', '摩德纳之弗朗切斯科四世复位', 'evt.restoration', 1814, 1814, [(EST, 'party', ST_)],
     'Francis IV of Austria-Este took possession of Modena (9 February 1814); the Congress of Vienna confirmed him.', '奥地利-埃斯特之弗朗切斯科四世接管摩德纳（1814年2月9日）；维也纳会议予以确认。', dict(source=SRC_E)),
    ('Rising of Ciro Menotti', '奇罗·梅诺蒂起事', 'evt.revolt', 1831, 1831, [(EST, 'affected', '')],
     'Ciro Menotti\'s conspiracy and the risings of February 1831 drove Francis IV out until Austrian troops restored him (9 March 1831).', '奇罗·梅诺蒂之密谋与1831年2月诸起事逐弗朗切斯科四世，至奥军使其复位（1831年3月9日）。', dict(source=SRC_E)),
    ('Revolution of 1848 in Modena', '1848年摩德纳革命', 'evt.revolution', 1848, 1848, [(EST, 'affected', PH_)],
     'Francis V fled (21 March 1848); provisional governments voted to join Piedmont until Austrian troops returned him (August 1848).', '弗朗切斯科五世出逃（1848年3月21日）；临时政府投票并入皮埃蒙特，至奥军护送其返回（1848年8月）。', dict(source=SRC_E)),
    ('Flight of Francis V of Modena', '摩德纳之弗朗切斯科五世出逃', 'evt.annexation', 1859, 1859, [(EST, 'affected', EN_), (SAR, 'party', '')],
     'After Magenta, Francis V left with the Austrian army (11 June 1859); an assembly deposed him and voted annexation to Sardinia (20 August 1859).', '马真塔之战后弗朗切斯科五世随奥军离开（1859年6月11日）；议会废黜之并投票并入撒丁（1859年8月20日）。', dict(source=SRC_E)),
    # Mantua and Montferrat
    ('Gonzaga capture of Reggio', '贡扎加家族夺取雷焦', 'evt.invasion', 1335, 1335, [(MAN, 'party', ST_)],
     'Guido Gonzaga, with Filippino and Feltrino, wrested Reggio from the Scaligeri (July 1335; Britannica).', '圭多·贡扎加与菲利皮诺及费尔特里诺自斯卡利杰里家族手中夺取雷焦（1335年7月；不列颠百科）。', dict(source=SRC_M)),
    ('Death of Guido Gonzaga', '圭多·贡扎加之死', 'evt.succession', 1369, 1369, [(MAN, 'party', PH_)],
     'Guido Gonzaga died (22 September 1369); his son Ludovico II succeeded.', '圭多·贡扎加卒（1369年9月22日）；其子卢多维科二世继位。', dict(source=SRC_M)),
    ('Reggio sold to the Visconti', '雷焦售予维斯孔蒂家族', 'evt.annexation', 1371, 1371, [(MAN, 'affected', '')],
     'Feltrino Gonzaga sold Reggio to Bernabò Visconti (17 May 1371) and kept Novellara.', '费尔特里诺·贡扎加将雷焦售予贝尔纳博·维斯孔蒂（1371年5月17日），保留诺韦拉拉。', dict(source=SRC_M)),
    ('Death of Francesco I Gonzaga', '弗朗切斯科一世·贡扎加之死', 'evt.succession', 1407, 1407, [(MAN, 'party', PH_)],
     'Francesco I died (7 March 1407); his son Gianfrancesco succeeded under Carlo Malatesta\'s regency.', '弗朗切斯科一世卒（1407年3月7日）；其子詹弗朗切斯科在卡洛·马拉泰斯塔摄政下继位。', dict(source=SRC_M)),
    ('Mantua raised to a marquisate', '曼托瓦晋为侯国', 'evt.constitution', 1433, 1433, [(MAN, 'party', '')],
     'Sigismund made Gianfrancesco Gonzaga marquis of Mantua (22 September 1433) for 12,000 florins.', '西吉斯蒙德以一万二千弗罗林封詹弗朗切斯科·贡扎加为曼托瓦侯爵（1433年9月22日）。', dict(source=SRC_M)),
    ('Death of Gianfrancesco Gonzaga', '詹弗朗切斯科·贡扎加之死', 'evt.succession', 1444, 1444, [(MAN, 'party', PH_)],
     'Gianfrancesco died (25 September 1444); his son Ludovico III succeeded.', '詹弗朗切斯科卒（1444年9月25日）；其子卢多维科三世继位。', dict(source=SRC_M)),
    ('Council of Mantua (1459)', '曼托瓦会议（1459年）', 'evt.congress', 1459, 1460, [(MAN, 'party', '')],
     'Pius II held a congress of the Christian powers at Mantua (June 1459 – January 1460) to call a crusade against the Ottomans.', '庇护二世于曼托瓦召开基督教诸国会议（1459年6月—1460年1月），号召对奥斯曼之十字军。', dict(wikidata='Q3686242', source=SRC_M)),
    ('Death of Federico I Gonzaga', '费德里科一世·贡扎加之死', 'evt.succession', 1484, 1484, [(MAN, 'party', PH_)],
     'Federico I died (14 July 1484); his son Francesco II succeeded.', '费德里科一世卒（1484年7月14日）；其子弗朗切斯科二世继位。', dict(source=SRC_M)),
    ('Battle of Fornovo', '福尔诺沃战役', 'evt.battle', 1495, 1495, [(MAN, 'party', ''), (FRA, 'party', '')],
     'Francesco II Gonzaga commanded the army of the League of Venice against Charles VIII\'s retreating army (6 July 1495).', '弗朗切斯科二世·贡扎加统率威尼斯同盟军迎击撤退中之查理八世军（1495年7月6日）。', dict(wikidata='Q764793', source=SRC_M)),
    ('Mantua raised to a duchy', '曼托瓦晋为公国', 'evt.constitution', 1530, 1530, [(MAN, 'party', PH_)],
     'Charles V made Federico II Gonzaga duke of Mantua (8 April 1530).', '查理五世封费德里科二世·贡扎加为曼托瓦公爵（1530年4月8日）。', dict(source=SRC_M)),
    ('Imperial award of Montferrat to the Gonzaga', '帝国以蒙费拉托授予贡扎加家族之裁决', 'evt.succession', 1536, 1536, [(MOF, 'party', ST_), (MAN, 'party', ''), (SAV, 'party', '')],
     'Charles V awarded Montferrat to Margaret Palaiologina and her husband Federico II Gonzaga against the claims of Savoy and Saluzzo (3 November 1536).', '查理五世驳回萨伏依与萨卢佐之主张，以蒙费拉托授予玛格丽塔·帕里奥洛吉娜及其夫费德里科二世·贡扎加（1536年11月3日）。', dict(source=SRC_MO)),
    ('Death of Margaret Palaiologina', '玛格丽塔·帕里奥洛吉娜之死', 'evt.succession', 1566, 1566, [(MOF, 'affected', EN_), (MAN, 'party', '')],
     'Margaret died (28 December 1566) and Montferrat was fully incorporated into the Gonzaga state; Casale rebelled (1567–1569).', '玛格丽塔卒（1566年12月28日），蒙费拉托完全并入贡扎加国家；卡萨莱叛乱（1567—1569年）。', dict(source=SRC_MO)),
    ('Death of Guglielmo Gonzaga', '古列尔莫·贡扎加之死', 'evt.succession', 1587, 1587, [(MAN, 'party', PH_)],
     'Guglielmo died (14 August 1587); his son Vincenzo I succeeded.', '古列尔莫卒（1587年8月14日）；其子温琴佐一世继位。', dict(source=SRC_M)),
    ('Extinction of the main Gonzaga line', '贡扎加家族主支绝嗣', 'evt.succession', 1627, 1627, [(MAN, 'party', PH_)],
     'Vincenzo II died (25 December 1627) after marrying his niece Maria to Charles of Nevers\'s son; Charles of Nevers succeeded, against Spain and the emperor.', '温琴佐二世将其侄女玛丽亚嫁予讷韦尔的卡洛之子后卒（1627年12月25日）；讷韦尔的卡洛继位，与西班牙及皇帝对立。', dict(source=SRC_M)),
    ('Sack of Mantua (1630)', '曼托瓦之劫（1630年）', 'evt.siege', 1630, 1630, [(MAN, 'affected', ''), (HRE, 'party', '')],
     'Imperial troops took and sacked Mantua (18 July 1630) amid the plague; Charles I held out in Montferrat with French support.', '帝国军于瘟疫中攻陷并洗劫曼托瓦（1630年7月18日）；卡洛一世在法国支持下据守蒙费拉托。', dict(source=SRC_M)),
    ('Treaty of Cherasco', '凯拉斯科条约', 'evt.treaty', 1631, 1631, [(MAN, 'party', PH_), (SAV, 'party', ''), (FRA, 'party', '')],
     'The treaties of Cherasco (April–June 1631) confirmed Charles of Nevers in Mantua and Montferrat and gave Savoy a third of Montferrat with Trino and Alba.', '凯拉斯科诸条约（1631年4—6月）确认讷韦尔的卡洛据有曼托瓦与蒙费拉托，以三分之一蒙费拉托连同特里诺与阿尔巴予萨伏依。', dict(wikidata='Q427840', source=SRC_M)),
    ('Sale of Casale to France', '卡萨莱售予法国', 'evt.annexation', 1681, 1681, [(MAN, 'affected', ''), (FRA, 'party', '')],
     'Ferdinand Charles sold the fortress of Casale to Louis XIV (1681).', '费迪南多·卡洛将卡萨莱要塞售予路易十四（1681年）。', dict(certainty=PR, source=SRC_M)),
    ('Austrian occupation of Mantua (1707)', '奥地利占领曼托瓦（1707年）', 'evt.invasion', 1707, 1707, [(MAN, 'affected', EN_), (AUT, 'party', '')],
     'Ferdinand Charles left Mantua (21 January 1707); the French governor surrendered it to the Austrians (2 April 1707), and the Diet declared him deposed (1708).', '费迪南多·卡洛离开曼托瓦（1707年1月21日）；法国总督将其交予奥地利人（1707年4月2日），帝国议会宣布废黜之（1708年）。', dict(source=SRC_M)),
    # Urbino
    ('Cagli joins the Montefeltro state', '卡利加入蒙泰费尔特罗国家', 'evt.annexation', 1376, 1376, [(URB, 'party', ST_)],
     'After Antonio da Montefeltro retook Urbino from the papal legate (24 December 1375), Cagli joined his state on equal terms with Urbino (1376).', '安东尼奥·达·蒙泰费尔特罗自教宗特使手中夺回乌尔比诺（1375年12月24日）后，卡利以与乌尔比诺平等之地位加入其国家（1376年）。', dict(source=SRC_U)),
    ('Gubbio gives itself to the Montefeltro', '古比奥归附蒙泰费尔特罗家族', 'evt.annexation', 1384, 1384, [(URB, 'party', '')],
     'Gubbio, in revolt against its bishop, gave itself to Antonio da Montefeltro (1384).', '反抗其主教之古比奥归附安东尼奥·达·蒙泰费尔特罗（1384年）。', dict(source=SRC_U)),
    ('Death of Antonio II da Montefeltro', '安东尼奥二世·达·蒙泰费尔特罗之死', 'evt.succession', 1404, 1404, [(URB, 'party', PH_)],
     'Antonio died of the plague (29 April 1404); his son Guidantonio succeeded.', '安东尼奥死于瘟疫（1404年4月29日）；其子圭丹托尼奥继位。', dict(source=SRC_U)),
    ('Murder of Oddantonio da Montefeltro', '奥丹托尼奥·达·蒙泰费尔特罗遇害', 'evt.assassination', 1444, 1444, [(URB, 'party', PH_)],
     'Duke Oddantonio was killed in a conspiracy (22 July 1444); his half-brother Federico took power as count.', '奥丹托尼奥公爵于密谋中遇害（1444年7月22日）；其异母兄费德里科以伯爵身份掌权。', dict(source=SRC_U)),
    ('Federico da Montefeltro made Duke of Urbino', '费德里科·达·蒙泰费尔特罗受封乌尔比诺公爵', 'evt.constitution', 1474, 1474, [(URB, 'party', '')],
     'Sixtus IV made Federico duke (23 August 1474).', '西斯笃四世封费德里科为公爵（1474年8月23日）。', dict(source=SRC_U)),
    ('Death of Federico da Montefeltro', '费德里科·达·蒙泰费尔特罗之死', 'evt.succession', 1482, 1482, [(URB, 'party', PH_)],
     'Federico died at Ferrara during the War of Ferrara (10 September 1482); his son Guidobaldo I succeeded.', '费德里科于费拉拉战争中卒于费拉拉（1482年9月10日）；其子圭多巴尔多一世继位。', dict(source=SRC_U)),
    ('Cesare Borgia\'s seizure of Urbino', '切萨雷·波吉亚夺取乌尔比诺', 'evt.invasion', 1502, 1502, [(URB, 'affected', '')],
     'Cesare Borgia took Urbino by surprise (June 1502); Guidobaldo returned in October.', '切萨雷·波吉亚突袭乌尔比诺（1502年6月）；圭多巴尔多于10月返回。', dict(source=SRC_U)),
    ('Della Rovere succession in Urbino', '德拉·罗韦雷家族继承乌尔比诺', 'evt.succession', 1508, 1508, [(URB, 'party', PH_)],
     'Guidobaldo I died (11 April 1508); his adopted heir Francesco Maria della Rovere, Julius II\'s nephew, succeeded.', '圭多巴尔多一世卒（1508年4月11日）；其养子、尤利乌斯二世之侄弗朗切斯科·马里亚·德拉·罗韦雷继位。', dict(source=SRC_U)),
    ('Leo X deprives Francesco Maria I of Urbino', '利奥十世褫夺弗朗切斯科·马里亚一世之乌尔比诺', 'evt.annexation', 1516, 1516, [(URB, 'affected', EN_), (PAP, 'party', '')],
     'Leo X excommunicated Francesco Maria I and gave the duchy to his nephew Lorenzo de\' Medici (October 1516); the War of Urbino followed (1517).', '利奥十世绝罚弗朗切斯科·马里亚一世，以公国授其侄洛伦佐·德·美第奇（1516年10月）；继以乌尔比诺战争（1517年）。', dict(source=SRC_U)),
    ('Return of Francesco Maria I della Rovere', '弗朗切斯科·马里亚一世·德拉·罗韦雷返回', 'evt.restoration', 1521, 1521, [(URB, 'party', ST_)],
     'After Leo X\'s death (December 1521) Francesco Maria I retook Urbino; Adrian VI confirmed him (1522).', '利奥十世卒（1521年12月）后弗朗切斯科·马里亚一世夺回乌尔比诺；阿德里安六世予以确认（1522年）。', dict(source=SRC_U)),
    ('Death of Guidobaldo II della Rovere', '圭多巴尔多二世·德拉·罗韦雷之死', 'evt.succession', 1574, 1574, [(URB, 'party', PH_)],
     'Guidobaldo II died (28 September 1574); his son Francesco Maria II succeeded.', '圭多巴尔多二世卒（1574年9月28日）；其子弗朗切斯科·马里亚二世继位。', dict(source=SRC_U)),
    ('Devolution of Urbino', '乌尔比诺之归还', 'evt.annexation', 1625, 1631, [(URB, 'affected', EN_), (PAP, 'party', '')],
     'The childless Francesco Maria II handed the government to a papal governor (1 January 1625); at his death (1631) Urban VIII annexed the duchy.', '无嗣之弗朗切斯科·马里亚二世将政府交予教宗总督（1625年1月1日）；其卒（1631年）后乌尔班八世并吞公国。', dict(source=SRC_U)),
    # Rimini
    ('Albornoz\'s vicariate for the Malatesta', '阿尔沃诺斯授予马拉泰斯塔家族代理权', 'evt.treaty', 1355, 1355, [(RIM, 'party', ST_), (PAP, 'party', '')],
     'Defeated by Cardinal Albornoz, Malatesta III and Galeotto I submitted and received the apostolic vicariate of Rimini, Pesaro, Fano and Fossombrone (1355).', '为枢机主教阿尔沃诺斯所败，马拉泰斯塔三世与加莱奥托一世归顺，受里米尼、佩萨罗、法诺与福松布罗内之宗座代理权（1355年）。', dict(source=SRC_R)),
    ('Death of Galeotto I Malatesta', '加莱奥托一世·马拉泰斯塔之死', 'evt.succession', 1385, 1385, [(RIM, 'party', PH_)],
     'Galeotto I died (21 January 1385); his sons divided the lands, Carlo taking Rimini and Fano, Andrea Cesena and Pandolfo III Fano\'s share.', '加莱奥托一世卒（1385年1月21日）；其诸子分领，卡洛取里米尼与法诺，安德烈亚取切塞纳，潘多尔福三世得法诺之一份。', dict(source=SRC_R)),
    ('Accession of Sigismondo Pandolfo Malatesta', '西吉斯蒙多·潘多尔福·马拉泰斯塔即位', 'evt.succession', 1432, 1432, [(RIM, 'party', PH_)],
     'Galeotto Roberto died (10 October 1432); his half-brother Sigismondo Pandolfo succeeded.', '加莱奥托·罗伯托卒（1432年10月10日）；其异母弟西吉斯蒙多·潘多尔福继位。', dict(source=SRC_R)),
    ('Peace of 1463 between Pius II and Sigismondo Malatesta', '1463年庇护二世与西吉斯蒙多·马拉泰斯塔之和约', 'evt.treaty', 1463, 1463, [(RIM, 'affected', PH_), (PAP, 'party', '')],
     'Defeated by Federico da Montefeltro on the Cesano (1462), Sigismondo kept only Rimini and its contado (1463).', '于切萨诺河为费德里科·达·蒙泰费尔特罗所败（1462年），西吉斯蒙多仅保有里米尼及其周边（1463年）。', dict(source=SRC_R)),
    ('Siege of Rimini (1469)', '里米尼之围（1469年）', 'evt.siege', 1469, 1469, [(RIM, 'party', ''), (PAP, 'party', '')],
     'Roberto Malatesta held Rimini against Alessandro Sforza and Paul II\'s army, with help from Federico da Montefeltro.', '罗伯托·马拉泰斯塔在费德里科·达·蒙泰费尔特罗协助下守住里米尼，抵御亚历山德罗·斯福尔扎与保罗二世之军。', dict(source=SRC_R)),
    ('Cesare Borgia\'s conquest of Rimini', '切萨雷·波吉亚征服里米尼', 'evt.invasion', 1500, 1500, [(RIM, 'affected', EN_), (PAP, 'party', '')],
     'Pandolfo IV fled before Cesare Borgia, who took Rimini (10 October 1500) for his duchy of Romagna.', '潘多尔福四世于切萨雷·波吉亚面前出逃，后者取里米尼（1500年10月10日）纳入其罗马涅公国。', dict(source=SRC_R)),
    # Saluzzo
    ('Creation of the Marquisate of Saluzzo', '萨卢佐侯国之设立', 'evt.partition', 1142, 1142, [(SAL, 'party', ST_)],
     'On Boniface del Vasto\'s death his eldest son Manfred I received Saluzzo and its lands as a marquisate (22 December 1142).', '博尼法乔·德尔瓦斯托卒，其长子曼弗雷多一世受萨卢佐及其领地为侯国（1142年12月22日）。', dict(source=SRC_S)),
    ('Death of Manfred III of Saluzzo', '萨卢佐的曼弗雷多三世之死', 'evt.succession', 1244, 1244, [(SAL, 'party', PH_)],
     'Manfred III died (29 October 1244); his infant son Thomas I succeeded under the regency of Beatrice of Savoy.', '曼弗雷多三世卒（1244年10月29日）；其幼子托马索一世在萨伏依的贝阿特丽丝摄政下继位。', dict(source=SRC_S)),
    ('Death of Thomas I of Saluzzo', '萨卢佐的托马索一世之死', 'evt.succession', 1296, 1296, [(SAL, 'party', PH_)],
     'Thomas I died (3 December 1296); his son Manfred IV succeeded.', '托马索一世卒（1296年12月3日）；其子曼弗雷多四世继位。', dict(source=SRC_S)),
    ('Saluzzese War of Succession', '萨卢佐继承战争', 'evt.civil_war', 1341, 1344, [(SAL, 'affected', '')],
     'Manfred V, backed by Robert of Naples, imprisoned his nephew Thomas II and held the march until 1344.', '曼弗雷多五世得那不勒斯之罗贝尔支持，囚其侄托马索二世并据边区至1344年。', dict(source=SRC_S)),
    ('Death of Thomas II of Saluzzo', '萨卢佐的托马索二世之死', 'evt.succession', 1357, 1357, [(SAL, 'party', PH_)],
     'Thomas II died (15 August 1357); his son Frederick II succeeded.', '托马索二世卒（1357年8月15日）；其子费德里科二世继位。', dict(source=SRC_S)),
    ('Siege of Saluzzo (1363)', '萨卢佐之围（1363年）', 'evt.siege', 1363, 1363, [(SAL, 'affected', ''), (SAV, 'party', '')],
     'Amadeus VI of Savoy besieged Saluzzo to enforce his claim to its homage; Frederick II turned to the Dauphiné.', '萨伏依之阿梅代奥六世围萨卢佐以迫其称臣；费德里科二世转投多菲内。', dict(source=SRC_S)),
    ('Accession of Ludovico I of Saluzzo', '萨卢佐的卢多维科一世即位', 'evt.succession', 1416, 1416, [(SAL, 'party', PH_)],
     'Thomas III died (October 1416); his son Ludovico I succeeded under the regency of Margaret of Roucy.', '托马索三世卒（1416年10月）；其子卢多维科一世在鲁西的玛格丽特摄政下继位。', dict(source=SRC_S)),
    ('Savoyard conquest of Saluzzo', '萨伏依征服萨卢佐', 'evt.invasion', 1487, 1487, [(SAL, 'affected', EN_), (SAV, 'party', '')],
     'Charles I of Savoy took Saluzzo (7 April 1487) and drove out Ludovico II.', '萨伏依之夏尔一世取萨卢佐（1487年4月7日）并逐卢多维科二世。', dict(source=SRC_S)),
    ('Restoration of Ludovico II of Saluzzo', '萨卢佐的卢多维科二世复位', 'evt.restoration', 1490, 1490, [(SAL, 'party', ST_), (FRA, 'party', '')],
     'Ludovico II recovered the march with French support (20 August 1490).', '卢多维科二世借法国之助收复边区（1490年8月20日）。', dict(source=SRC_S)),
    ('French annexation of Saluzzo', '法国并吞萨卢佐', 'evt.annexation', 1548, 1548, [(SAL, 'affected', EN_), (FRA, 'party', '')],
     'After Gabriele died in French custody, Henry II annexed the march (29 July 1548).', '加布里埃莱死于法国羁押后，亨利二世并吞该边区（1548年7月29日）。', dict(source=SRC_S))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    kw = dict(kw); src = kw.pop('source', W)
    links = [(p_, ro or 'affected', mk) for p_, ro, mk in links]
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))
for eid, pid_, role, mk, nen, nzh, src in [
        ('E04774', EST, 'party', '', 'The council opened at Ferrara under Niccolò III (1438) before moving to Florence', '大公会议于尼科洛三世治下在费拉拉召开（1438年），后移至佛罗伦萨', SRC_E),
        ('E05041', EST, 'party', '', 'Alfonso I fought for the League of Cambrai against Venice', '阿方索一世为康布雷同盟对威尼斯作战', SRC_E),
        ('E05128', EST, 'party', '', 'Borso d\'Este joined the general peace of Italy', '博尔索·德·埃斯特加入意大利普遍和约', SRC_E),
        ('E04249', EST, 'affected', '', 'Modena occupied by the French (1702–1706)', '摩德纳为法国所占（1702—1706年）', SRC_E),
        ('E04225', EST, 'affected', '', 'The congress confirmed Francis IV in Modena and Reggio', '会议确认弗朗切斯科四世据有摩德纳与雷焦', SRC_E),
        ('E05128', MAN, 'party', '', 'Ludovico III Gonzaga joined the general peace of Italy', '卢多维科三世·贡扎加加入意大利普遍和约', SRC_M),
        ('E05201', MAN, 'party', '', 'The war over the Nevers succession in Mantua and Montferrat', '围绕曼托瓦与蒙费拉托讷韦尔继承之战争', SRC_M),
        ('E04249', MAN, 'party', '', 'Ferdinand Charles sided with France and lost his duchy', '费迪南多·卡洛站在法国一方并失其公国', SRC_M),
        ('E05041', MAN, 'party', '', 'Francesco II Gonzaga fought for the League of Cambrai and was captured by the Venetians (1509)', '弗朗切斯科二世·贡扎加为康布雷同盟作战并为威尼斯人所俘（1509年）', SRC_M)]:
    d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=src)

# ------------------------------------------------------------------ 8. flags (§7c, strict): the Modenese flags of the restoration (notes/scripts/s267_flag_check.py)
d.add_flag(EST, start='1814', end='1830', start_precision=X, end_precision=X, commons_file='Ducado de Modena (antes de 1830).svg', name_en='Flag of Modena before 1830',
           name_zh='1830年以前之摩德纳旗', evidence='attested', certainty=PR, source=SRC_E,
           note_en='The ducal flag shown by WorldStatesmen for 1814 – January 1830 (also before 1796, not dated there); the Commons file follows Flags of the World (public domain).',
           note_zh='WorldStatesmen所示1814年至1830年1月之公国旗（1796年以前亦用，未注年代）；共享资源文件依世界旗帜网（公有领域）。')
d.add_flag(EST, start='1830', end='1859', start_precision=X, end_precision=X, commons_file='State Flag of the Duchy of Modena and Reggio (1830-1859).svg',
           name_en='State flag of Modena and Reggio', name_zh='摩德纳与雷焦国旗', evidence='attested', certainty=PR, source=SRC_E,
           note_en='The state flag of January 1830 – 21 March 1848 and 8 August 1848 – 11 June 1859 (WorldStatesmen); the Italian tricolour of the revolution (March–August 1848) lasted under a year. Commons file CC BY-SA 4.0.',
           note_zh='1830年1月—1848年3月21日及1848年8月8日—1859年6月11日之国旗（WorldStatesmen）；革命之意大利三色旗（1848年3—8月）不足一年。共享资源文件CC BY-SA 4.0。')

# ------------------------------------------------------------------ 9. administrations (W10): gaps and the years after the ends
AD = []
for kw in [
        dict(name_en='Papal Ferrara (1309–1317)', name_zh='教宗之费拉拉（1309—1317年）', type='colony', start=1309, end=1317, admin_polity_ids=PAP, native_polity_id=EST, present_day_codes='ITA', certainty=C, source=SRC_E,
             note_en='Ferrara under the Church after the War of Ferrara: papal legates, then Robert of Naples as papal vicar, until the Este returned (22 August 1317); Venice held it October 1308 – August 1309.',
             note_zh='费拉拉战争后归教会：先为教宗特使，继由那不勒斯之罗贝尔任教宗代理，至埃斯特家族返回（1317年8月22日）；1308年10月—1309年8月为威尼斯所据。'),
        dict(name_en='French-occupied Modena and Reggio (1734–1736)', name_zh='法国占领之摩德纳与雷焦（1734—1736年）', type='military_occupation', start=1734, end=1736, admin_polity_ids=FRA, native_polity_id=EST, present_day_codes='ITA', certainty=C, source=SRC_E,
             note_en='French commanders at Modena (20 July 1734 – 23 May 1736) during the War of the Polish Succession, the duke in exile (D3 a).', note_zh='波兰王位继承战争期间法国指挥官驻摩德纳（1734年7月20日—1736年5月23日），公爵流亡（D3 a）。'),
        dict(name_en='Austrian-occupied Modena and Reggio (1742–1749)', name_zh='奥地利占领之摩德纳与雷焦（1742—1749年）', type='military_occupation', start=1742, end=1749, admin_polity_ids=AUT, native_polity_id=EST, present_day_codes='ITA', certainty=C, source=SRC_E,
             note_en='The Austrian administrator-general of Modena, Reggio and Sabbioneta, Count Beltrame Cristiani (19 May 1742 – 11 February 1749), with Sardinian troops (D3 a).', note_zh='奥地利之摩德纳、雷焦与萨比奥内塔总管贝尔特拉梅·克里斯蒂亚尼伯爵（1742年5月19日—1749年2月11日），有撒丁军队（D3 a）。'),
        dict(name_en='Modena and Reggio in the Cispadane and Cisalpine republics', name_zh='奇斯帕达纳与奇萨尔皮纳共和国中之摩德纳与雷焦', type='client_state', start=1796, end=1802, admin_polity_ids=FR1, native_polity_id=EST, present_day_codes='ITA', certainty=C, source=SRC_E,
             note_en='French client republics (X1024): the Cispadane (October 1796) and Cisalpine (July 1797) republics, with the Austrian occupation of 1799–1800; from 1802 the Italian Republic (P00907) and the Kingdom of Italy (P00923) governed the land.',
             note_zh='法国附庸共和国（X1024）：奇斯帕达纳（1796年10月）与奇萨尔皮纳（1797年7月）共和国，含1799—1800年奥地利占领；1802年起由意大利共和国（P00907）与意大利王国（P00923）治理。'),
        dict(name_en='Medici and papal Urbino (1516–1521)', name_zh='美第奇与教宗之乌尔比诺（1516—1521年）', type='colony', start=1516, end=1521, admin_polity_ids=PAP, native_polity_id=URB, present_day_codes='ITA', certainty=C, source=SRC_U,
             note_en='Leo X\'s grant of the duchy to his nephew Lorenzo de\' Medici (1516–1519), then papal governors, until Francesco Maria I returned (1521); WorldStatesmen: "given to Tuscany".', note_zh='利奥十世以公国授其侄洛伦佐·德·美第奇（1516—1519年），继为教宗总督，至弗朗切斯科·马里亚一世返回（1521年）；WorldStatesmen：“授予托斯卡纳”。'),
        dict(name_en='Papal Urbino (1625–1797)', name_zh='教宗之乌尔比诺（1625—1797年）', type='colony', start=1625, end=1797, admin_polity_ids=PAP, native_polity_id=URB, present_day_codes='ITA', certainty=C, source=SRC_U,
             note_en='The duchy under papal governors from 1 January 1625 and as the Legation of Urbino after 1631, until the French invasion (1797).', note_zh='1625年1月1日起由教宗总督治理，1631年后为乌尔比诺使节区，至法国入侵（1797年）。'),
        dict(name_en='Austrian Mantua (1707–1797)', name_zh='奥地利之曼托瓦（1707—1797年）', type='colony', start=1707, end=1797, admin_polity_ids=AUT, native_polity_id=MAN, present_day_codes='ITA', certainty=C, source=SRC_M,
             note_en='Mantua under imperial administrators from April 1707, joined to Austrian Lombardy (1737, 1745), until the French conquest (February 1797); Montferrat went to Savoy (1708).', note_zh='1707年4月起由帝国行政官治理，并入奥属伦巴第（1737、1745年），至法国征服（1797年2月）；蒙费拉托归萨伏依（1708年）。'),
        dict(name_en='Papal Rimini (1500–1797)', name_zh='教宗之里米尼（1500—1797年）', type='colony', start=1500, end=1797, admin_polity_ids=PAP, native_polity_id=RIM, present_day_codes='ITA', certainty=PR, source=SRC_R,
             note_en='Rimini in Cesare Borgia\'s papal duchy of Romagna (1500–1503) and under papal governors from 1509 (Venetian 1503–1509, the brief Malatesta returns 1522–1523 and 1527–1528), until the French invasion (1797).', note_zh='里米尼属切萨雷·波吉亚之教宗罗马涅公国（1500—1503年），1509年起由教宗总督治理（1503—1509年属威尼斯，1522—1523与1527—1528年马拉泰斯塔家族短暂返回），至法国入侵（1797年）。'),
        dict(name_en='Savoyard-occupied Saluzzo (1487–1490)', name_zh='萨伏依占领之萨卢佐（1487—1490年）', type='military_occupation', start=1487, end=1490, admin_polity_ids=SAV, native_polity_id=SAL, present_day_codes='ITA', certainty=C, source=SRC_S,
             note_en='Charles I of Savoy\'s occupation (7 April 1487 – 20 August 1490).', note_zh='萨伏依之夏尔一世占领（1487年4月7日—1490年8月20日）。'),
        dict(name_en='French Saluzzo (1548–1588)', name_zh='法国之萨卢佐（1548—1588年）', type='colony', start=1548, end=1588, admin_polity_ids=FRA, native_polity_id=SAL, present_day_codes='ITA', certainty=C, source=SRC_S,
             note_en='The marquisate of Saluces under French governors (29 July 1548) until Charles Emmanuel I of Savoy seized it (October 1588; ceded by the Treaty of Lyon, 1601).', note_zh='法国总督治下之萨卢斯侯爵领（1548年7月29日起），至萨伏依之卡洛·埃马努埃莱一世夺取（1588年10月；1601年里昂条约割让）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. records (exclusions.csv)
d.set_exclusion('X1107', source=SRC_MO, reason='re-tested in S267 (D5 a): the personal union of 1536–1566 is P02181\'s second span; Montferrat a Gonzaga province after 1566',
                name_en='Gonzaga Montferrat (1566–1708)', name_zh='贡扎加家族之蒙费拉托（1566—1708年）', start='1566', end='1708', outcome='i1',
                reason_en='Tested (S267, D5 a): after Margaret Palaiologina\'s death (28 December 1566) Montferrat was fully incorporated into the Gonzaga state (WorldStatesmen) and governed from Mantua '
                'by a governor; the estates were suppressed after the revolt of Casale (1567–1569) and the Senate of Casale was a court; the duchy title (1575) is a style of the dukes of Mantua: '
                'a province, not de facto independent (I1). The personal union of 1536–1566 is P02181\'s second span (U0098). Under D5 b this record covers 1536–1708.',
                reason_zh='已检验（S267，D5 a）：玛格丽塔·帕里奥洛吉娜卒（1566年12月28日）后，蒙费拉托完全并入贡扎加国家（WorldStatesmen），由总督自曼托瓦治理；卡萨莱叛乱（1567—1569年）后等级会议被废，'
                '卡萨莱元老院为法院；公国头衔（1575年）为曼托瓦公爵之称号：为一省，非事实独立（I1）。1536—1566年之共主邦联为P02181之第二时段（U0098）。依D5 b本记录涵盖1536—1708年。')
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Commune and signoria of Bologna (1116–1506)', '博洛尼亚公社与领主统治（1116—1506年）', 1116, 1506, CI, '', 'filter', PAP, ';'.join((W, IT, LS)),
         'Tested on F3 (S267; S250 R1 b): Bologna ruled a large contado and imposed terms on Modena and the Romagna cities in the 12th–13th centuries, but held no other city for about 25 years; '
         'after 1278 it was a papal city under legates (Bertrand du Pouget 1327–1334), the Pepoli (1334–1350), the Visconti (1350–1360), the popular commune and the Bentivoglio, whose '
         'power from 1447 rested on Nicholas V\'s capitoli sharing government with a legate: `filter`.',
         '依F3检验（S267；S250 R1 b）：博洛尼亚统辖广大周边，12—13世纪曾迫摩德纳与罗马涅诸城订约，然未据有其他城市约25年；1278年后为教宗城市，先后由教宗特使（贝特朗·杜普热，1327—1334年）、'
         '佩波利家族（1334—1350年）、维斯孔蒂家族（1350—1360年）、平民公社与本蒂沃利奥家族统治，后者1447年起之权力以尼古拉五世之《协定》为本，与教宗特使分享政府：`filter`。'),
        ('Commune of Perugia (1139–1540)', '佩鲁贾公社（1139—1540年）', 1139, 1540, CI, '', 'filter', PAP, ';'.join((W, IT, LS)),
         'Tested on F3 (S267; S250 R1 b): Perugia never accepted papal sovereignty in practice and subdued Assisi, Gualdo and Montone in the 13th century (itwiki), but the years of its rule '
         'over Assisi are not given in the sources read and its other subjects were towns of its contado; papal rule from 1370, Braccio da Montone (1416–1424) and the Baglioni under the '
         'popes followed, until the Salt War (1540): `filter` (a candidate if a dated source shows Assisi held for about 25 years).',
         '依F3检验（S267；S250 R1 b）：佩鲁贾实际上从未接受教宗主权，13世纪征服阿西西、瓜尔多与蒙托内（意大利文维基），然所读资料未载其统治阿西西之年代，其余属地为其周边城镇；1370年起为教宗统治，'
         '继以布拉乔·达·蒙托内（1416—1424年）及教宗治下之巴廖尼家族，至盐战（1540年）：`filter`（若有载明年代之资料显示据有阿西西约25年，则为候选）。'),
        ('Other communes and signorie of Imperial and Papal Italy (Arezzo, Pistoia, Cremona, Brescia, Bergamo, Pavia, Piacenza, Treviso, Massa Marittima)', '帝国与教宗领意大利之其他公社与领主统治（阿雷佐、皮斯托亚、克雷莫纳、布雷西亚、贝加莫、帕维亚、皮亚琴察、特雷维索、马萨马里蒂马）',
         1080, 1530, CI, '', 'filter', HRE, ';'.join((W, IT)),
         'Recorded (S267; screening C069, S250 R1 b): communes that passed I1 for a time but held no other city for about 25 years (F3), absorbed by Florence, Milan, Venice or the Scaligeri; '
         'their lords (the Tarlati of Arezzo, Pandolfo III Malatesta at Brescia and Bergamo, the da Camino of Treviso) held them briefly: `filter`.',
         '已记录（S267；筛选C069，S250 R1 b）：曾一度符合I1、然未据有其他城市约25年（F3）之诸公社，后为佛罗伦萨、米兰、威尼斯或斯卡利杰里家族所并；其领主（阿雷佐之塔尔拉蒂家族、'
         '布雷西亚与贝加莫之潘多尔福三世·马拉泰斯塔、特雷维索之达卡米诺家族）为时甚短：`filter`。'),
        ('Malatesta lordships of Pesaro (1385–1445) and Cesena (1385–1465)', '马拉泰斯塔家族之佩萨罗（1385—1445年）与切塞纳（1385—1465年）领地', 1385, 1465, '', '', 'i1', RIM, SRC_R,
         'Tested (S267, D7 a): the cadet lines of the Malatesta at Pesaro (Malatesta IV to Galeazzo, who sold it to Alessandro Sforza in 1445) and Cesena (Andrea and Malatesta Novello) held '
         'their towns as papal vicars in a family consortium with Rimini; appanages are not polities (S260, S266 X1106).',
         '已检验（S267，D7 a）：马拉泰斯塔家族佩萨罗支（马拉泰斯塔四世至加莱亚佐，后者于1445年售予亚历山德罗·斯福尔扎）与切塞纳支（安德烈亚与马拉泰斯塔·诺韦洛）作为宗座代理人，与里米尼共为家族联合体据有其城；封地非政体（S260，S266 X1106）。')]:
    kw = dict(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome, source=src, reason_en=ren, reason_zh=rzh)
    if rel:
        kw['related_polity_id'] = rel
    XS.append(d.add_exclusion(**kw))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
d.set_crosswalk(EST, 'Duchy of Modena and Reggio', relation='same', wikidata='Q252580', source=CLIO,
                note_en='Snapshots 1815–1859 (6.8 to 7.1 thousand km²; date_check: no layer before 1815, and no layer for Ferrara, Mantua, Urbino, Rimini or Saluzzo)',
                note_zh='快照1815—1859年（6800至7100平方公里；date_check：1815年前无图层，费拉拉、曼托瓦、乌尔比诺、里米尼与萨卢佐均无图层）')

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
SIGN = g('C', 'A family signoria with a small court.', '小宫廷之家族领主统治。')
FEU = g('C', 'Feudal lordship with a small court.', '小宫廷之封建统治。')
AGR = g('C', 'Agrarian lordship.', '农业领地。')
POV = g('C', 'Po valley farming and river trade.', '波河流域农业与河运贸易。')
PLG = g('D', 'Plague and famine.', '瘟疫与饥荒。')
CON = g('B', 'Lords in demand as condottieri.', '领主为抢手之雇佣兵统帅。')
RT = {
  EST: [CC(POV, SMW, OC, NT, SIGN, ORD),
        CC(POV, g('B', 'Defeated the legate\'s army at Ferrara (1333).', '于费拉拉击败教宗特使之军（1333年）。'), OC, NT, SIGN, PLG),
        CC(POV, SMW, g('B', 'The University of Ferrara (1391).', '费拉拉大学（1391年）。'), NT, g('C', 'Papal vicars with a growing chancery.', '教宗代理人，文书院渐增。'), ORD),
        CC(g('B', 'Land reclamation and Po trade.', '垦殖与波河贸易。'), g('B', 'Niccolò III won Reggio and Parma.', '尼科洛三世取雷焦与帕尔马。'), g('B', 'The Council of Ferrara (1438) and Guarino.', '费拉拉大公会议（1438年）与瓜里诺。'), NT, g('B', 'A consolidated Este state.', '巩固之埃斯特国家。'), ORD),
        CC(g('B', 'A rich court economy.', '富庶之宫廷经济。'), SMW, g('B', 'Leonello\'s humanists, Borso\'s Bible and Schifanoia.', '莱昂内洛之人文学者，博尔索圣经与斯基法诺亚宫。'), NT, g('B', 'Two ducal titles, papal and imperial.', '教宗与帝国两公爵头衔。'), ORD),
        CC(g('B', 'A rich court economy.', '富庶之宫廷经济。'), g('C', 'The Polesine lost to Venice (1484).', '波莱西内失于威尼斯（1484年）。'),
           g('A', 'Josquin, Boiardo, the Ferrarese painters and the Addizione Erculea.', '若斯坎、博亚尔多、费拉拉画派与埃尔科莱扩城。'), g('B', 'Rossetti\'s planned city extension.', '罗塞蒂规划之扩城。'), g('B', 'A strong ducal court.', '强大之公爵宫廷。'), ORD),
        CC(g('B', 'A rich court economy.', '富庶之宫廷经济。'), g('B', 'Polesella (1509) and Ravenna (1512).', '波莱塞拉（1509年）与拉文纳（1512年）。'),
           g('A', 'Ariosto\'s Orlando furioso, Titian\'s and Dosso\'s works for Alfonso.', '阿里奥斯托之《疯狂的罗兰》，提香与多索为阿方索之作。'), g('B', 'Alfonso I\'s celebrated artillery foundry.', '阿方索一世著名之火炮铸造。'), g('B', 'Survived the papacy\'s wars of reconquest.', '历经教廷收复之战而存。'), ORD),
        CC(g('B', 'A rich court economy.', '富庶之宫廷经济。'), SMW, g('B', 'Tasso, Guarini and the concerto delle donne.', '塔索、瓜里尼与女声合唱团。'), NT, g('C', 'A court without an heir.', '无嗣之宫廷。'), g('D', 'The earthquake of 1570.', '1570年地震。')),
        CC(g('C', 'A smaller agrarian duchy.', '较小之农业公国。'), SMW, OC, NT, SIGN, g('D', 'The plague of 1630.', '1630年瘟疫。')),
        CC(g('C', 'War requisitions.', '战时征发。'), g('D', 'Occupied by the French.', '为法国所占领。'), OC, NT, g('D', 'A regency for an exiled duke.', '流亡公爵之摄政。'), ORD),
        CC(g('C', 'A small agrarian duchy.', '小型农业公国。'), SMW, OC, NT, SIGN, ORD),
        CC(g('C', 'A small agrarian duchy.', '小型农业公国。'), SMW, OC, NT, g('B', 'Francesco III\'s reforms and the Estense code (1771).', '弗朗切斯科三世之改革与埃斯特法典（1771年）。'), ORD),
        CC(g('C', 'A small agrarian duchy.', '小型农业公国。'), SMW, OC, NT, g('C', 'Absolutist restoration under Austrian protection.', '奥地利保护下之专制复辟。'), ORD),
        CC(g('C', 'A small agrarian duchy.', '小型农业公国。'), g('D', 'Dependent on Austrian troops.', '依赖奥地利军队。'), OC, NT, g('D', 'Revolution, exile and an Austrian garrison.', '革命、流亡与奥地利驻军。'), ORD)],
  URB: [CC(AGR, SMW, OC, NT, SIGN, ORD),
        CC(AGR, CON, OC, NT, SIGN, ORD),
        CC(g('B', 'Condotta income from Federico\'s contracts.', '费德里科雇佣合约之收入。'), g('B', 'Federico, one of the great captains of his age.', '费德里科，当世名将之一。'),
           g('A', 'The Palazzo Ducale, Piero della Francesca and the ducal library.', '公爵宫、皮耶罗·德拉·弗朗切斯卡与公爵图书馆。'), g('B', 'Francesco di Giorgio\'s fortresses.', '弗朗切斯科·迪乔治之要塞。'), g('B', 'A model Renaissance principality.', '模范之文艺复兴君主国。'), ORD),
        CC(AGR, SMW, g('B', 'The court of Castiglione\'s Courtier.', '卡斯蒂廖内《廷臣论》之宫廷。'), NT, SIGN, ORD),
        CC(AGR, SMW, g('B', 'Raphael\'s city at the height of its court.', '拉斐尔之城，宫廷鼎盛。'), NT, SIGN, ORD),
        CC(AGR, g('B', 'Francesco Maria I commanded the Venetian army.', '弗朗切斯科·马里亚一世统率威尼斯军。'), g('B', 'Titian\'s commissions and the maiolica of Casteldurante.', '提香之委托与卡斯特尔杜兰特马略尔卡陶器。'), NT, SIGN, ORD),
        CC(AGR, SMW, OC, NT, SIGN, ORD)],
  MAN: [CC(POV, SMW, OC, NT, SIGN, PLG),
        CC(POV, SMW, OC, NT, SIGN, ORD),
        CC(POV, g('B', 'Gianfrancesco a general of Venice.', '詹弗朗切斯科任威尼斯将领。'), g('B', 'Vittorino da Feltre\'s humanist school.', '维托里诺·达·费尔特雷之人文学校。'), NT, SIGN, ORD),
        CC(POV, SMW, g('A', 'Mantegna\'s Camera degli Sposi and Alberti\'s churches.', '曼特尼亚之婚礼堂与阿尔贝蒂之教堂。'), NT, g('B', 'A strong marquisate and the papal council.', '强大之侯国与教宗会议。'), ORD),
        CC(g('B', 'Wool and a rich court.', '羊毛业与富庶宫廷。'), g('B', 'Francesco II at Fornovo.', '弗朗切斯科二世于福尔诺沃。'), g('A', 'Isabella d\'Este\'s studiolo, Mantegna and Giulio Romano.', '伊莎贝拉·德·埃斯特之书房、曼特尼亚与朱利奥·罗马诺。'), NT, g('B', 'An able court through the Italian Wars.', '历意大利战争而能干之宫廷。'), ORD),
        CC(g('B', 'Wool and a rich court.', '羊毛业与富庶宫廷。'), SMW, g('B', 'Giulio Romano\'s Palazzo Te.', '朱利奥·罗马诺之德泰宫。'), NT, g('B', 'Two duchies under one court.', '一宫廷统二公国。'), ORD),
        CC(g('C', 'Court spending outran revenue.', '宫廷开支超出收入。'), SMW, g('B', 'Monteverdi\'s Orfeo and Rubens at court.', '蒙特威尔第之《奥菲欧》与鲁本斯在宫廷。'), NT, SIGN, ORD),
        CC(g('D', 'War, sack and the sale of the collections.', '战争、劫掠与出售藏品。'), g('D', 'Mantua sacked by imperial troops (1630).', '曼托瓦为帝国军所劫（1630年）。'), OC, NT, g('D', 'A disputed succession and war.', '争议之继承与战争。'), PLG),
        CC(g('C', 'A diminished duchy.', '缩小之公国。'), g('D', 'Casale sold; dependent on France.', '售卡萨莱；依附法国。'), OC, NT, SIGN, ORD)],
  MOF: [None] * 7 + [CC(AGR, SMW, OC, NT, g('C', 'Governed for the Gonzaga through a governor.', '经总督为贡扎加家族治理。'), ORD)],
  RIM: [CC(g('C', 'Adriatic towns and farming.', '亚得里亚海城镇与农业。'), CON, OC, NT, SIGN, PLG),
        CC(g('C', 'Adriatic towns and farming.', '亚得里亚海城镇与农业。'), CON, OC, NT, SIGN, ORD),
        CC(g('C', 'Adriatic towns and farming.', '亚得里亚海城镇与农业。'), g('B', 'Sigismondo, a leading condottiere.', '西吉斯蒙多，一流雇佣兵统帅。'),
           g('B', 'The Tempio Malatestiano by Alberti, Piero and Agostino di Duccio.', '阿尔贝蒂、皮耶罗与阿戈斯蒂诺·迪杜乔之马拉泰斯塔神殿。'), g('B', 'Castel Sismondo and Valturio\'s De re militari.', '西斯蒙多城堡与瓦尔图里奥之《论兵事》。'), SIGN, ORD),
        CC(g('D', 'One city and its contado.', '一城及其周边。'), SMW, OC, NT, SIGN, ORD)],
  SAL: [CC(AGR, SMW, OC, NT, FEU, ORD),
        CC(AGR, SMW, OC, NT, FEU, ORD),
        CC(AGR, SMW, OC, NT, g('D', 'A succession war and foreign intervention.', '继承战争与外国干预。'), PLG),
        CC(AGR, SMW, g('B', 'Thomas III\'s Chevalier errant.', '托马索三世之《游侠骑士》。'), NT, FEU, ORD),
        CC(AGR, SMW, g('B', 'The frescoes of the Castello della Manta.', '曼塔城堡之壁画。'), g('B', 'The Monviso road tunnel (1480).', '蒙维索山道隧道（1480年）。'), FEU, ORD),
        CC(AGR, SMW, OC, NT, g('C', 'Regencies under French protection.', '法国保护下之摄政。'), ORD)]}
SRC_RT = {EST: SRC_E, URB: SRC_U, MAN: SRC_M, MOF: SRC_MO, RIM: SRC_R, SAL: SRC_S}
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
        if gr is not None:
            rate(sid, gr, SRC_RT[pid_])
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD[0], '…', AD[-1], '| union', U98)
