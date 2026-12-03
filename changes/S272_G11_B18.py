"""S272 — S3-G11-B18: Wallachia, Moldavia and Transylvania, 1247–1716; Țara Litua tested; the Principality of Transylvania added
(standards v1.58; S250 screening, batch plan B18: candidate C094). Treats Țara Litua (P00588), the Principality of Wallachia (P00633)
and the Principality of Moldavia (P00646); adds the Principality of Transylvania (1570–1687). Every ruler row checked against the
English Wikipedia lists ("List of princes of Wallachia", "List of monarchs of Moldavia", "List of princes of Transylvania") and
WorldStatesmen "Romania" (read in the built-in browser, 2026-11-23); re-phasing, dated attributes, codes, per-phase measures, events,
the flag check, relations, two personal unions, administrations (W10), records, crosswalk (Cliopatria v0.21, cloned 2026-11-23) and
ratings (rubric v2.1).
PROPOSED and APPLIED 2026-11-23 (S272): Xuhui chose D1 b and D2–D4 a, with Țara Litua's nominal end 1330. Report notes/sessions/2026-11-23-S272-G11-B18.md. Templates: changes/S271_G11_B17.py, changes/S270_G11_B16.py.

W11 (revised S199): the proposal carried the a outcomes; D1 b was written and tested at application (Xuhui, 2026-11-23).
Decisions (see the report):
  D1 (b chosen) Țara Litua (P00588, 1247–1279): 'a' removed (P00588 retired): a voivodeship whose king took half its royal revenue (1247) and
     whose one own act is the refusal of tribute and the war of c. 1277–1279, known from a later royal grant, in which the voivode was
     killed and his brother submitted (I5 V2/V3); the later voivodes recorded | 'b' kept as a polity c. 1277–1279 (the revolt),
     nominal start 1247.
  D2 The Principality of Transylvania: 'a' added from the Treaty of Speyer (1570), nominal start 1541 | 'b' not added (a land of the
     Hungarian crown under Ottoman suzerainty, recorded i5_v3).
  D3 Transylvania's end: 'a' 1687 (Haller's diploma of 1686 gave up its own foreign policy; the imperial army entered and the pact of
     Balázsfalva, 27 October 1687, swore the principality to Leopold I; T1), nominal end 1711 | 'b' 1690 (Michael I Apafi's death;
     1687–1690 a final phase under Habsburg protection).
  D4 The Long War, 1602–1605: 'a' a gap (Habsburg military government under Giorgio Basta and the imperial commissioners after
     Sigismund Báthory's last abdication, until Bocskai's election) | 'b' no gap: a phase of Habsburg occupation inside one span.

Run from the repo root:  python changes/S272_G11_B18.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S272')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
SE = 'reg.south_europe'
LIT, WAL, MOL = 'P00588', 'P00633', 'P00646'
HUN, OTT, PLC, AUS, RUS, CRIM, CONF = 'P00367', 'P00621', 'P00804', 'P00726', 'P00600', 'P00718', 'P02059'
TAG = ('S3-G11-B18 (S272): ', 'S3-G11-B18（S272）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, RIV, EFF = 'monarch', 'regent', 'rival_claimant', 'effective_ruler'
VW, VM, VOI, PRI, PRS, RGT = 'title.voivode_dagong', 'title.voivode', 'title.voivode', 'title.prince', 'title.princess', 'title.regent_shezheng'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LS=('enwiki_romania_b18', 'English Wikipedia, "List of princes of Wallachia", "List of monarchs of Moldavia", "List of princes of Transylvania", '
        '"Wallachia", "Moldavia", "Principality of Transylvania (1570–1711)", "Prince of Transylvania", "Țara Litua", "Litovoi", "Michael I Apafi", '
        '"Diploma Leopoldinum", "Stephen Bocskai", "Treaty of Speyer (1570)" and the event articles (read through the API in the built-in browser, S272)',
        'https://en.wikipedia.org/wiki/List_of_princes_of_Wallachia',
        'Wallachia from Posada (1330), tributary from 1417, Phanariots from 1716; Moldavia from Bogdan I (1359), tributary from 1456, Phanariots from '
        '1711; Transylvania from the Treaty of Speyer (16 August 1570); Haller\'s diploma (28 June 1686) gave up its independent foreign policy, the '
        'imperial army entered in 1687 and the pact of Balázsfalva (27 October 1687) swore the principality to the emperor; Michael I Apafi died 15 '
        'April 1690; Țara Litua: Litovoi named in the Hospitaller diploma (1247), killed c. 1277–1279 refusing tribute, Bărbat captured.'),
    WS=('worldstatesmen_romania', 'WorldStatesmen.org, "Romania" (Romania.htm: Wallachia, Moldavia and Transylvania, chronologies and rulers by day) '
        '(read in the built-in browser, S272)', 'https://www.worldstatesmen.org/Romania.htm',
        'Independent list for every prince of Wallachia (c. 1310–1716), Moldavia (c. 1347–1711) and Transylvania (1556–1711), with the vassalages, '
        'the Transylvanian occupation of Wallachia (Dec 1610 – Mar 1611), the Austrian administrations of Transylvania (1598, 1600–1601, 26 Jul 1602 – '
        '21 Feb 1605) and the recognition of Austrian suzerainty by the Treaty of Hermannstadt (9 May 1688).'),
    BR=('britannica_romania_b18', 'Encyclopaedia Britannica, "Moldavia", "Romania: Romanians and Hungarians", "Transylvania", "István Bocskay" '
        '(read through search extracts, S272)', 'https://www.britannica.com/place/Romania/Romanians-and-Hungarians',
        'Walachia independent by 1330, Moldavia in 1359; Michael the Brave united Walachia, Moldavia and Transylvania (1600); Moldavia under Polish '
        'suzerainty 1601–1618; the Transylvanians recognised Leopold I\'s suzerainty (1687); Bocskay elected prince of Transylvania (1605).'),
    MT=('diaconescu_1998_litovoi', 'M. Diaconescu (ed.), Mediaevalia Transilvanica 2.1 (1998), on the Vlach voivodeships under the Hungarian kings '
        '(Hungaricana, read through search extracts, S272)', 'https://library.hungaricana.hu/en/view/SzatmariMuzeumKiadvanyai_MediaevaliaTransilvanica_1998_1/?pg=14',
        'Any attempt towards independence was put down by force, as the case of voivode Litovoi shows: he joined Carpathian lands to his own and '
        'refused to send the rightful incomes to the king.'),
    HT=('history_of_transylvania_b18', 'B. Köpeczi (ed.), History of Transylvania (mek.oszk.hu), and G. Oborni, "Between Vienna and Constantinople" '
        '(hunghist.org, 2013) (read through search extracts, S272)', 'https://mek.oszk.hu/03400/03407/html/',
        'The Treaty of Speyer (1570–1571) recognised a distinct state formation linked with the Hungarian crown; the insurgents took Transylvania '
        'from Basta in 1604–1605 and the estates elected Bocskai prince (21 February 1605).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC = ';'.join((W, LS, WS))
SRC_B = ';'.join((W, LS, WS, BR))
SRC_T = ';'.join((W, LS, WS, BR, HT))
SRC_L = ';'.join((W, LS, MT))


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2): the span itself is short', '强制分界（Ph2）：时段本身短暂')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ date notes: 'D.M.Y', 'M.Y', 'Y', ranges with '–', terms with '; '
MON_EN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
def _tok(t, fill=()):
    c = t.startswith('c'); t = t[1:] if c else t
    q = '?' in t; t = t.replace('?', '')
    parts = t.split('.')
    if fill and len(parts[-1]) < 3:                # no year: take the missing trailing parts from the other end of the range
        parts = parts + list(fill[len(parts):])
    y = parts[-1]; m = parts[-2] if len(parts) >= 2 else ''; dd = parts[-3] if len(parts) >= 3 else ''
    def mon(x, zh):
        if not x:
            return ''
        if zh:
            return f'{x}月'
        return '/'.join(MON_EN[int(v) - 1] for v in x.split('/'))
    en = ' '.join(v for v in (dd, mon(m, False), y) if v)
    zh = f'{y}年' + (mon(m, True) if m else '') + (f'{dd}日' if dd else '')
    return ('c. ' if c else '') + en + ('?' if q else ''), ('约' if c else '') + zh + ('？' if q else ''), parts
def _rng(r):
    if '–' not in r:
        return _tok(r)[:2]
    a, b = r.split('–')
    be, bz, bp = _tok(b)
    ae, az, _ = _tok(a, bp)
    return f'{ae} – {be}', f'{az}—{bz}'
def D(s):
    if s in ('', None):
        return 'not listed', '未列'
    out = [_rng(t.strip()) for t in s.split(';')]
    return '; '.join(o[0] for o in out), '；'.join(o[1] for o in out)
def N(wiki, ws='=', xen='', xzh=''):
    we, wz = D(wiki)
    se, sz = (we, wz) if ws == '=' else D(ws)
    en = f'enwiki list: {we}; WorldStatesmen: {se}' + (f'. {xen}' if xen else '')
    zh = f'英文维基列表：{wz}；WorldStatesmen：{sz}' + (f'。{xzh}' if xzh else '')
    return en, zh


# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-23)
def g_(x):
    return f'{float(x):g}'
for id_, en, zh, nen, nzh, cc, lat, lon, q in [
        ('place.siret', 'Siret', '锡雷特', 'First princely seat of Moldavia (to 1388)', '摩尔达维亚最初之君主驻地（至1388年）', 'ROU', '47.95305556', '26.0725', 'Q587746'),
        ('place.suceava', 'Suceava', '苏恰瓦', 'Seat of the princes of Moldavia (1388–1564)', '摩尔达维亚君主之驻地（1388—1564年）', 'ROU', '47.65138889', '26.25555556', 'Q46400'),
        ('place.targoviste', 'Târgoviște', '特尔戈维什泰', 'Seat of the princes of Wallachia (1418–1659)', '瓦拉几亚君主之驻地（1418—1659年）', 'ROU', '44.92444444', '25.45722222', 'Q188673'),
        ('place.alba_iulia', 'Gyulafehérvár', '久洛费海尔堡', 'Seat of the princes of Transylvania (Alba Iulia)', '特兰西瓦尼亚君主之驻地（阿尔巴尤利亚）', 'ROU', '46.06694444', '23.57', 'Q174665')]:
    modern = {'place.alba_iulia': ('Alba Iulia', '阿尔巴尤利亚')}.get(id_, (en, zh))
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=modern[0], modern_zh=modern[1], country=cc,
               lat=g_(lat), lon=g_(lon), wikidata=q, source=W)
for pl, lat, lon, q, why in [('place.bucharest', '44.4325', '26.10388889', 'Q19660', 'Bucharest'), ('place.iasi', '47.16222222', '27.58888889', 'Q46852', 'Iași'),
                             ('place.curtea_de_arges', '45.13916667', '24.67916667', 'Q652838', 'Curtea de Argeș')]:
    d.set_term('places', pl, lat=g_(lat), lon=g_(lon), wikidata=q, source=W, reason=f'coordinates and QID from the enwiki API "{why}" (S272)')

# ------------------------------------------------------------------ 1. Țara Litua (P00588): kept c. 1277–1279 (D1 b, Xuhui), nominal start 1247, nominal end 1330
assert [(s['start'], s['end']) for s in d.spans(LIT)] == [('1247', '1279')]
d.set_polity(LIT, source=SRC_L, enwiki='Țara Litua', wikidata='Q18549849', present_day_codes='ROU')
d.set_span(LIT, 1, start=1277, end=1279, start_precision=CI, end_precision=CI, certainty=DI, source=SRC_L,
           note_en=TAG[0] + 'Țara Litua, the voivodeship of Litovoi in northern Oltenia. Counted from his refusal of tribute and war against Ladislaus IV of '
           'Hungary over lands the king claimed for the crown (c. 1277; I1, V3: his own war against the overlord), until he was killed in battle and his '
           'brother Bărbat was captured and made to accept Hungarian rule (c. 1279; the dates rest on the king\'s grant of 8 January 1285 and range from 1277 '
           'to 1280; D1 b). Before, the Hospitaller diploma of 2 July 1247 left the land to the Vlachs "as they had held it" but gave half of its royal '
           'revenue to the Knights (I5 V2). Evidence tier A (I4 v1.24): first contemporary record 1247 (the diploma). Nominal start: 1247 (Litovoi named in '
           'the Hospitaller diploma). Nominal end: 1330 (the voivodeship under Hungarian suzerainty, Bărbat and probably Thocomerius and Basarab I, until '
           'Posada; Romanian historiography counts its land in Wallachia, P00633).',
           note_zh=TAG[1] + '利图亚，利托沃伊于奥尔特尼亚北部之沃伊沃德领地。自其拒纳贡赋、就国王所索之地与匈牙利拉斯洛四世交战起算（约1277年；I1，V3：自行对抗宗主之战），'
           '至其战死、其弟伯尔巴特被俘而被迫接受匈牙利统治止（约1279年；年份据国王1285年1月8日之赐地文书，介于1277与1280年之间；D1 b）。此前，1247年7月2日医院骑士团特许状'
           '以其地“如其旧有”留与弗拉赫人，然以其王室收入之半予骑士团（I5 V2）。证据等级A（I4 v1.24）：最早同时代记载为1247年（特许状）。名义起始：1247年（利托沃伊见于医院'
           '骑士团特许状）。名义终止：1330年（匈牙利宗主权下之沃伊沃德领地，伯尔巴特及或为托科梅留斯与巴萨拉布一世，至波萨达之战；罗马尼亚史学将其地计入瓦拉几亚，P00633）。')
PH = {}
PH[LIT] = d.rephase(LIT, [
    P(1277, 1279, "Litovoi's war with Hungary", '利托沃伊与匈牙利之战',
      'From Litovoi\'s refusal of tribute (c. 1277): the war with Ladislaus IV\'s army under George, son of Simon, until his death in battle and Bărbat\'s capture (c. 1279).',
      '自利托沃伊拒纳贡赋（约1277年）起：与拉斯洛四世所遣西蒙之子久尔吉之军交战，至其战死与伯尔巴特被俘（约1279年）止。')],
    source=SRC_L, reason='re-phased (§1a); span narrowed to the war (D1 b)')
d.delete_relation(LIT, HUN, 'vassal_of', '1247', reason='replaced: the span is now the war against the overlord (D1 b)', source=SRC_L)

# ------------------------------------------------------------------ 2. Wallachia (P00633): 1330–1716 kept, re-phased 5 -> 9
assert [(s['start'], s['end']) for s in d.spans(WAL)] == [('1330', '1716')]
d.set_polity(WAL, source=SRC_B, enwiki='Wallachia', wikidata='Q171393', present_day_codes='ROU')
d.set_span(WAL, 1, start_precision=X, end_precision=X, certainty=C, source=SRC_B,
           note_en=TAG[0] + 'The Principality of Wallachia (Țara Românească, Ungro-Wallachia). Counted from Basarab I\'s victory over Charles I of Hungary at '
           'Posada (9–12 November 1330), which ended the Hungarian overlordship he had renounced from about 1325 (I1, V3; Britannica). Tributary to the '
           'Ottomans from 1417; its princes were elected by the boyars from the princely houses (the Drăculești and Dănești branches of the Basarabs, later '
           'boyar families) and confirmed by the Porte, an overlord\'s choice among them being investiture (I5 v1.21, S12); Wallachia kept its own army, '
           'revenue and diplomacy. Ends in January 1716, when the Porte deposed Ștefan Cantacuzino and appointed Nicholas Mavrocordatos, the first '
           'Phanariot prince (V1: an outsider appointed by the overlord). Nominal start: c. 1310 (Basarab I, voivode under the Hungarian crown; the '
           'earlier voivodes: Țara Litua, P00588, c. 1277–1279, and the others recorded). Nominal end: 1859 (the union with '
           'Moldavia).',
           note_zh=TAG[1] + '瓦拉几亚公国（罗马尼亚之地，匈牙利—瓦拉几亚）。自巴萨拉布一世于波萨达败匈牙利之查理一世（1330年11月9—12日）起算，此役终结其约自1325年即已拒认之匈牙利宗主权'
           '（I1，V3；不列颠百科）。1417年起向奥斯曼纳贡；其君主由大贵族自诸王族（巴萨拉布家族之德古拉支与达内什蒂支，后为大贵族世家）中推举，经高门确认，'
           '宗主于其间择定视为册封（I5 v1.21，S12）；瓦拉几亚保有自身军队、财政与外交。1716年1月高门废斯特凡·坎塔库济诺而任命尼古拉·马夫罗科达托斯（首位法纳尔人君主）而止'
           '（V1：宗主任命外人）。名义起始：约1310年（巴萨拉布一世，匈牙利王冠下之沃伊沃德；此前之沃伊沃德：利图亚P00588，约1277—1279年，余者另行记录）。'
           '名义终止：1859年（与摩尔达维亚合并）。')
PH[WAL] = d.rephase(WAL, [
    P(1330, 1386, 'Basarab I to Dan I', '巴萨拉布一世至丹一世',
      'From Posada (1330): Basarab I\'s and Nicholas Alexander\'s reigns, the Metropolis of Ungro-Wallachia (1359), Vladislav I\'s wars with Hungary and '
      'the Bulgarian lands, the fiefs of Severin, Amlaș and Făgăraș, until Mircea\'s accession (1386).',
      '自波萨达之战（1330年）起：巴萨拉布一世与尼古拉·亚历山德鲁之治，匈牙利—瓦拉几亚都主教区（1359年），弗拉迪斯拉夫一世与匈牙利及保加利亚诸地之战，塞维林、阿姆拉什与'
      '弗格拉什之封地，至米尔恰即位（1386年）止。'),
    P(1386, 1417, 'Reign of Mircea the Elder', '老米尔恰之治',
      'From Mircea\'s accession (1386): Dobruja, Rovine (1395), Nicopolis (1396), Vlad I\'s usurpation, the intervention in the Ottoman Interregnum, until '
      'the tribute to the Ottomans (1417; Ph2 d).',
      '自米尔恰即位（1386年）起：多布罗加，罗维内之战（1395年），尼科波利斯之战（1396年），弗拉德一世之篡位，干预奥斯曼空位期，至向奥斯曼纳贡（1417年；Ph2 d）止。'),
    P(1417, 1462, 'Drăculești and Dănești', '德古拉支与达内什蒂支',
      'From the tribute to the Ottomans (1417; Ph2 d): the wars of succession between the Drăculești and the Dănești, Vlad II Dracul, John Hunyadi\'s '
      'interventions and Varna (1444), Vlad III\'s reign, until the Night Attack at Târgoviște and Mehmed II\'s installation of Radu the Fair (1462).',
      '自向奥斯曼纳贡（1417年；Ph2 d）起：德古拉支与达内什蒂支之继承战争，弗拉德二世·德古拉，匈雅提·亚诺什之干预与瓦尔纳之战（1444年），弗拉德三世之治，至特尔戈维什泰夜袭'
      '及穆罕默德二世立美男子拉杜（1462年）止。'),
    P(1462, 1521, 'Radu the Fair to Neagoe Basarab', '美男子拉杜至内亚戈埃·巴萨拉布',
      'From the Night Attack at Târgoviște (1462): Radu the Fair and Basarab Laiotă between Mehmed II and Stephen of Moldavia, Vlad IV and Radu the Great\'s '
      'church reform, the first printed book (1508), Neagoe Basarab\'s Teachings and the monastery of Curtea de Argeș, until his death (1521).',
      '自特尔戈维什泰夜袭（1462年）起：美男子拉杜与巴萨拉布·莱奥塔周旋于穆罕默德二世与摩尔达维亚之斯特凡之间，弗拉德四世与大拉杜之教会改革，首部印刷书（1508年），'
      '内亚戈埃·巴萨拉布之《训诫》与阿尔杰什河畔库尔泰亚修道院，至其卒（1521年）止。'),
    P(1521, 1593, 'Radu of Afumați to Alexander the Bad', '阿富马齐的拉杜至恶人亚历山德鲁',
      'From Neagoe\'s death (1521): Radu of Afumați\'s wars against Mehmed bey\'s attempt at a pashalik, the end of the Dănești (1530), the princes '
      'raised and deposed at the Porte and the rising tribute, until Michael the Brave (1593).',
      '自内亚戈埃卒（1521年）起：阿富马齐的拉杜抗击穆罕默德贝伊设帕夏辖区之图，达内什蒂支之终（1530年），君主由高门立废与贡赋日增，至勇敢的米哈伊（1593年）止。'),
    P(1593, 1601, 'Michael the Brave', '勇敢的米哈伊',
      'From Michael\'s accession (1593): the rising against the Porte in the Long War, Călugăreni and Giurgiu (1595), the conquest of Transylvania (1599) '
      'and Moldavia (1600) and the union of the three principalities, Mirăslău (1600), until his murder (1601).',
      '自米哈伊即位（1593年）起：长期战争中起兵反高门，克卢格雷尼与久尔久之战（1595年），征服特兰西瓦尼亚（1599年）与摩尔达维亚（1600年）及三公国之联合，米勒斯勒乌之战'
      '（1600年），至其遇害（1601年）止。',
      short=('a period of its own in historiography (Ph5): the Long War and the union of the three principalities', '史学上自成一期（Ph5）：长期战争与三公国之联合')),
    P(1601, 1632, 'Radu Șerban and Radu Mihnea', '拉杜·谢尔班与拉杜·米赫内亚',
      'From Michael\'s death (1601): the Movilă and Polish candidates, Radu Șerban\'s alliance with the Habsburgs and Gabriel Báthory\'s invasion (1610–1611), '
      'Radu Mihnea\'s reigns under the Porte, until Matei Basarab (1632).',
      '自米哈伊卒（1601年）起：莫维勒家族与波兰之人选，拉杜·谢尔班与哈布斯堡结盟及巴托里·加布里埃尔之入侵（1610—1611年），拉杜·米赫内亚在高门之下之诸治，至马泰·巴萨拉布（1632年）止。'),
    P(1632, 1688, 'Matei Basarab to Șerban Cantacuzino', '马泰·巴萨拉布至谢尔班·坎塔库济诺',
      'From Matei Basarab\'s accession (1632): the printing presses and the law code of 1652, the seimeni revolt (1655), the move of the capital to '
      'Bucharest (1659), the Cantacuzino and Băleanu feuds, Vienna (1683), the Cantacuzino Bible (1688), until Brâncoveanu (1688).',
      '自马泰·巴萨拉布即位（1632年）起：印刷所与1652年之法典，塞伊梅尼兵变（1655年），迁都布加勒斯特（1659年），坎塔库济诺与伯莱亚努两家之争，维也纳之战（1683年），'
      '坎塔库济诺《圣经》（1688年），至布伦科维亚努（1688年）止。'),
    P(1688, 1716, 'Brâncoveanu era', '布伦科维亚努时代',
      'From Constantin Brâncoveanu\'s accession (1688): balance between the Porte, the Habsburgs and Russia, the Brâncovenesc style (Hurezi), the presses in '
      'Romanian, Greek and Arabic, his execution (1714) and Ștefan Cantacuzino, until the first Phanariot appointment (1716).',
      '自康斯坦丁·布伦科维亚努即位（1688年）起：周旋于高门、哈布斯堡与俄国之间，布伦科维亚努风格（霍雷祖），罗马尼亚文、希腊文与阿拉伯文之印刷，其被处死（1714年）与'
      '斯特凡·坎塔库济诺，至首次任命法纳尔人君主（1716年）止。')],
    source=SRC_B, reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. Moldavia (P00646): 1359–1711 kept, re-phased 4 -> 7
assert [(s['start'], s['end']) for s in d.spans(MOL)] == [('1359', '1711')]
d.set_polity(MOL, source=SRC_B, enwiki='Moldavia', wikidata='Q10957559', present_day_codes='ROU;MDA;UKR')
d.set_span(MOL, 1, start_precision=CI, end_precision=X, certainty=C, source=SRC_B,
           note_en=TAG[0] + 'The Principality of Moldavia (Țara Moldovei, Bogdania). Counted from Bogdan I, a voivode of Maramureș who crossed the Carpathians, '
           'deposed the Hungarian king\'s voivode Balc and defended the land against Louis I (c. 1359; I1, V3; Britannica). Its princes paid homage at times to '
           'Poland (from 1387) and Hungary (nominal), and tribute to the Ottomans from 1456; Moldavia accepted Polish suzerainty beside the Ottoman under the '
           'Movilești (1595–1618; a phase). Princes were elected by the boyars from the princely houses and confirmed by the Porte (investiture, I5 v1.21, '
           'S12). Ends in 1711: after Dimitrie Cantemir joined Peter I (Treaty of Lutsk) and the Russian defeat on the Pruth, the Porte appointed Nicholas '
           'Mavrocordatos and the Phanariot regime began (V1). Nominal start: c. 1347 (Dragoș, Sas and Balc, voivodes of a Hungarian march; recorded). '
           'Nominal end: 1859 (the union with Wallachia).',
           note_zh=TAG[1] + '摩尔达维亚公国（摩尔多瓦之地，博格丹尼亚）。自博格丹一世起算：其为马拉穆列什之沃伊沃德，越喀尔巴阡山，废匈牙利国王所派沃伊沃德巴尔克，并抵御路易一世'
           '（约1359年；I1，V3；不列颠百科）。其君主时向波兰（1387年起）与匈牙利行臣礼（名义），1456年起向奥斯曼纳贡；莫维勒家族时期于奥斯曼宗主权之外兼受波兰宗主权（1595—1618年；'
           '另立阶段）。君主由大贵族自诸王族中推举，经高门确认（册封，I5 v1.21，S12）。1711年迪米特里·坎特米尔附彼得一世（卢茨克条约），俄军败于普鲁特河后，高门任命尼古拉·'
           '马夫罗科达托斯，法纳尔人统治开始（V1）而止。名义起始：约1347年（德拉戈什、萨斯与巴尔克，匈牙利边区之沃伊沃德；另行记录）。名义终止：1859年（与瓦拉几亚合并）。')
PH[MOL] = d.rephase(MOL, [
    P(1359, 1456, 'Bogdan I to Peter Aaron', '博格丹一世至彼得·阿龙',
      'From Bogdan I\'s rule (c. 1359): the Mușat princes, the Metropolis (1401), Alexander the Good and the trade road from Lviv to Kilia and Cetatea Albă, '
      'the civil wars of his sons, until the first tribute to the Ottomans (1456; Ph2 d).',
      '自博格丹一世统治（约1359年）起：穆沙特家族诸君主，都主教区（1401年），善人亚历山大与自利沃夫至基利亚及白城之商路，其诸子之内战，至首次向奥斯曼纳贡（1456年；Ph2 d）止。'),
    P(1456, 1504, 'Peter Aaron and Stephen the Great', '彼得·阿龙与斯特凡大公',
      'From the tribute to the Ottomans (1456; Ph2 d): Stephen the Great\'s reign, Baia (1467), Vaslui (1475) and Valea Albă (1476), the loss of Kilia and '
      'Cetatea Albă (1484), the Cosmin Forest (1497), the monasteries of Putna and Voroneț, until his death (1504).',
      '自向奥斯曼纳贡（1456年；Ph2 d）起：斯特凡大公之治，巴亚（1467年）、瓦斯卢伊（1475年）与瓦莱阿尔贝（1476年）之战，失基利亚与白城（1484年），科斯明森林之战（1497年），'
      '普特纳与沃罗内茨修道院，至其卒（1504年）止。'),
    P(1504, 1538, 'Bogdan III to Peter Rareș', '博格丹三世至彼得·拉雷什',
      'From Bogdan III\'s accession (1504): Luca Arbore\'s regency, Peter Rareș\'s wars in Pokuttya (Obertyn, 1531) and Transylvania, the painted churches of '
      'Bukovina, until Suleiman\'s campaign deposed Rareș and took Tighina (1538).',
      '自博格丹三世即位（1504年）起：卢卡·阿尔博雷之摄政，彼得·拉雷什于波库蒂亚（奥贝尔滕，1531年）与特兰西瓦尼亚之战，布科维纳之彩绘教堂，至苏莱曼之征废拉雷什并取蒂吉纳（1538年）止。'),
    P(1538, 1595, 'After Suleiman\'s campaign', '苏莱曼之征以后',
      'From Suleiman\'s campaign (1538): the princes raised and deposed at the Porte, Lăpușneanu and the Despot, John the Terrible\'s war (1574), Peter the '
      'Lame and Aaron, until the Movilești and the Polish protection (1595).',
      '自苏莱曼之征（1538年）起：君主由高门立废，勒普什内亚努与“专制者”，可怕的约翰之战（1574年），跛子彼得与阿龙，至莫维勒家族与波兰之保护（1595年）止。'),
    P(1595, 1618, 'The Movilești under Polish protection', '波兰保护下之莫维勒家族',
      'From Jan Zamoyski\'s installation of Ieremia Movilă (1595; Ph2 d): Michael the Brave\'s conquest (1600), the Movilă brothers and their sons, the '
      'Moldavian Magnate Wars, until the end of the Polish suzerainty (1618; Ph2 d).',
      '自扎莫伊斯基立耶雷米亚·莫维勒（1595年；Ph2 d）起：勇敢的米哈伊之征服（1600年），莫维勒兄弟及其子，摩尔达维亚权贵战争，至波兰宗主权结束（1618年；Ph2 d）止。'),
    P(1618, 1653, 'Radu Mihnea to Vasile Lupu', '拉杜·米赫内亚至瓦西里·卢普',
      'From the end of the Polish suzerainty (1618; Ph2 d): Gaspar Graziani, Cecora (1620) and Khotyn (1621), the Movilă and Greek princes, Vasile Lupu\'s '
      'reign, the Three Hierarchs church, the printing press and the law code of 1646, until his fall (1653).',
      '自波兰宗主权结束（1618年；Ph2 d）起：加斯帕尔·格拉齐亚尼，切措拉（1620年）与霍京（1621年）之战，莫维勒家族与希腊人诸君主，瓦西里·卢普之治，三圣徒教堂，印刷所与1646年之法典，'
      '至其失位（1653年）止。'),
    P(1653, 1711, 'Gheorghe Ștefan to Dimitrie Cantemir', '格奥尔基·斯特凡至迪米特里·坎特米尔',
      'From Gheorghe Ștefan\'s accession (1653): the Cossack and Tatar wars, Khotyn (1673), the war of the Holy League, the chronicles of Miron Costin and the '
      'scholarship of Dimitrie Cantemir, until the Pruth campaign (1711).',
      '自格奥尔基·斯特凡即位（1653年）起：哥萨克与鞑靼之战，霍京之战（1673年），神圣同盟战争，米龙·科斯廷之编年史与迪米特里·坎特米尔之学术，至普鲁特河之役（1711年）止。')],
    source=SRC_B, reason='re-phased (§1a)')

# ------------------------------------------------------------------ 4. the Principality of Transylvania added (D2 a), 1570–1602, 1605–1687 (D3 a, D4 a)
TRA = d.add_polity(fields=dict(region_id=SE, evidence_tier='A', name_en='Principality of Transylvania', name_zh='特兰西瓦尼亚公国', present_day_codes='ROU;HUN;UKR',
                               founder_en='John Sigismund Zápolya', founder_zh='扎波利亚·亚诺什·西吉斯蒙德', wikidata='Q655621',
                               enwiki='Principality of Transylvania (1570–1711)'),
                   spans=[dict(start=1570, end=1602, start_precision=X, end_precision=X, certainty=C, source=SRC_T,
                               note_en=TAG[0] + 'Added (screening C094, D2 a): the elective principality of Transylvania and the Partium. By the Treaty of Speyer (16 August '
                               '1570) John Sigismund Zápolya gave up the royal title for Prince of Transylvania and parts of Hungary; his successors were elected by the '
                               'Diet of the three nations (the nobility, the Saxons and the Székelys) and confirmed by the sultan, kept their own army, revenue and '
                               'diplomacy (Stephen Báthory\'s Polish crown, 1576; the alliance with Rudolf II, 1595) and paid tribute to the Porte (I1, I5 V1–V3). Ends '
                               'with Sigismund Báthory\'s last abdication (26 July 1602), after which Giorgio Basta and the imperial commissioners governed (D4 a). Evidence '
                               'tier A (I4 v1.24): first contemporary record 1570 (the treaty). Nominal start: 1541 (the eastern kingdom of Isabella and John Sigismund, '
                               'whose kings are rival claimants of Hungary, P00367).',
                               note_zh=TAG[1] + '新增（筛选C094，D2 a）：特兰西瓦尼亚与帕尔蒂乌姆之选举公国。依施派尔条约（1570年8月16日），扎波利亚·亚诺什·西吉斯蒙德弃国王称号而称特兰西瓦尼亚'
                               '及匈牙利部分之亲王；其继任者由三族议会（贵族、萨克森人与塞克勒人）推举，经苏丹确认，保有自身军队、财政与外交（巴托里·斯特凡之波兰王位，1576年；与鲁道夫二世'
                               '结盟，1595年），并向高门纳贡（I1，I5 V1—V3）。巴托里·日格蒙德最后一次退位（1602年7月26日）而止，此后乔治·巴斯塔与帝国专员施政（D4 a）。证据等级A（I4 v1.24）：'
                               '最早同时代记载为1570年（条约）。名义起始：1541年（伊莎贝拉与亚诺什·西吉斯蒙德之东部王国，其国王为匈牙利之对立君主，P00367）。'),
                          dict(start=1605, end=1687, start_precision=X, end_precision=X, certainty=C, source=SRC_T,
                               note_en='After a gap (1602–1605: Habsburg military government under Giorgio Basta and the imperial commissioners; Moses Székely\'s '
                               'Ottoman-backed rising of 1603, recorded), the Székelys and the estates elected Stephen Bocskai prince (21 February 1605); the Treaty of '
                               'Vienna (1606) recognised the right of the Transylvanians to elect their own princes (§3.3: the same elective state, under 25 years). '
                               'Under Bethlen and the Rákóczis it fought in the Thirty Years\' War on its own account; the Porte deposed George II Rákóczi after his '
                               'Polish campaign (1657) and installed Barcsay and Apafi, who were then elected by the Diet (investiture). Ends in 1687 (D3 a): by '
                               'Haller\'s diploma (28 June 1686) the principality gave up its own foreign policy, and when the imperial army entered it the pact of '
                               'Balázsfalva (27 October 1687) swore it to Leopold I (I2 T1; Britannica 1687; WorldStatesmen: the Treaty of Hermannstadt, 9 May 1688). '
                               'Nominal end: 1711 (the Peace of Szatmár; Apafi I died in 1690, his son never ruled, and Francis II Rákóczi\'s election of 1704 is recorded).',
                               note_zh='经中断（1602—1605年：乔治·巴斯塔与帝国专员之哈布斯堡军政；1603年塞凯伊·莫伊塞借奥斯曼之助起事，另行记录）后，塞克勒人与等级会议推举鲍奇考伊·'
                               '伊什特万为亲王（1605年2月21日）；维也纳条约（1606年）承认特兰西瓦尼亚人自选亲王之权（§3.3：同一选举国家，不足25年）。拜特伦与拉科齐家族时期自行参与三十年战争；'
                               '拉科齐·久尔吉二世出征波兰（1657年）后为高门所废，高门立鲍尔曹伊与阿保菲，继经议会推举（册封）。1687年而止（D3 a）：依哈勒尔特许状（1686年6月28日）公国放弃'
                               '自主外交，帝国军进入后，巴拉日法尔瓦协定（1687年10月27日）使其向利奥波德一世宣誓（I2 T1；不列颠百科作1687年；WorldStatesmen：赫尔曼施塔特条约，1688年5月9日）。'
                               '名义终止：1711年（萨特马尔和约；阿保菲一世卒于1690年，其子未曾统治，拉科齐·费伦茨二世1704年之当选另行记录）。')],
                   phases=[P(1570, 1595, 'John Sigismund and the Báthorys', '亚诺什·西吉斯蒙德与巴托里家族',
                             'From the Treaty of Speyer (1570): the Edict of Torda\'s four received religions, Stephen Báthory\'s election (1571) and his Polish crown (1576), '
                             'Christopher and Sigismund Báthory, until the alliance with Rudolf II (1595; Ph2 d).',
                             '自施派尔条约（1570年）起：托尔达敕令之四种认可宗教，巴托里·斯特凡当选（1571年）及其波兰王位（1576年），巴托里·克里斯托夫与日格蒙德，至与鲁道夫二世结盟'
                             '（1595年；Ph2 d）止。'),
                           P(1595, 1602, 'The Long War', '长期战争',
                             'From the Treaty of Prague with Rudolf II (1595; Ph2 d): Sigismund\'s abdications, Andrew Báthory, Michael the Brave\'s rule (1599–1600), '
                             'Basta and Goroszló (1601), until Sigismund\'s last abdication (1602).',
                             '自与鲁道夫二世之布拉格条约（1595年；Ph2 d）起：日格蒙德之屡次退位，巴托里·安德拉什，勇敢的米哈伊之统治（1599—1600年），巴斯塔与戈罗斯洛之战（1601年），'
                             '至日格蒙德最后一次退位（1602年）止。',
                             short=('a mandatory boundary (Ph2 d) and the end of the span (D4 a)', '强制分界（Ph2 d）与时段之终（D4 a）')),
                           P(1605, 1630, 'Bocskai and Gabriel Bethlen', '鲍奇考伊与拜特伦·加博尔',
                             'From Bocskai\'s election (1605; Ph2 c): the Treaty of Vienna and Zsitvatorok (1606), Gabriel Báthory, Gabriel Bethlen\'s reign, his wars '
                             'against the Habsburgs in the Thirty Years\' War and Nikolsburg (1621), the college at Gyulafehérvár, until the Rákóczi election (1630).',
                             '自鲍奇考伊当选（1605年；Ph2 c）起：维也纳条约与日特瓦托罗克和约（1606年），巴托里·加布里埃尔，拜特伦·加博尔之治，其于三十年战争中对哈布斯堡之战与尼科尔斯堡'
                             '和约（1621年），久洛费海尔堡之学院，至拉科齐当选（1630年）止。'),
                           P(1630, 1657, 'George I and George II Rákóczi', '拉科齐·久尔吉一世与二世',
                             'From George I Rákóczi\'s election (1630): the Swedish alliance and the Peace of Linz (1645), Westphalia (1648), George II\'s reign, until '
                             'his invasion of Poland (1657).',
                             '自拉科齐·久尔吉一世当选（1630年）起：与瑞典结盟及林茨和约（1645年），威斯特伐利亚和约（1648年），久尔吉二世之治，至其入侵波兰（1657年）止。'),
                           P(1657, 1661, 'The Ottoman punitive wars', '奥斯曼之惩讨战争',
                             'From George II Rákóczi\'s invasion of Poland (1657): his deposition by the Porte, Rhédey and Barcsay, the Ottoman and Tatar invasions, the fall '
                             'of Várad (1660), Kemény\'s rising, until Michael Apafi\'s installation (1661).',
                             '自拉科齐·久尔吉二世入侵波兰（1657年）起：其为高门所废，雷代伊与鲍尔曹伊，奥斯曼与鞑靼之入侵，瓦拉德陷落（1660年），凯梅尼之起事，至阿保菲·米哈伊受立（1661年）止。',
                             short=('foreign invasions and rival princes that suspended normal government (Ph3), a period of its own in historiography',
                                    '外国入侵与对立亲王使常态政府中止（Ph3），史学上自成一期')),
                           P(1661, 1687, 'Michael I Apafi', '阿保菲·米哈伊一世',
                             'From Apafi\'s installation (1661): Kemény\'s death (1662), Vasvár (1664), the balance between the Porte and Vienna, Thököly\'s kuruc wars, '
                             'Vienna (1683), until Haller\'s diploma and the pact of Balázsfalva (1686–1687).',
                             '自阿保菲受立（1661年）起：凯梅尼之死（1662年），沃什瓦尔和约（1664年），周旋于高门与维也纳之间，特克伊之库鲁茨战争，维也纳之战（1683年），至哈勒尔特许状与'
                             '巴拉日法尔瓦协定（1686—1687年）止。')],
                   ratings={}, source=SRC_T, reason_en='S272: the Principality of Transylvania (1570–1687), screening C094, D2–D4 a')
assert TRA == 'P02213', TRA
PH[TRA] = [p['phase_id'] for p in sorted(d.phases(TRA), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 5. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(rid, pid_, name, s, e, wiki, ws='=', xen='', xzh='', src=SRC, sp=X, ep=X, cert=C, **f):
    global N_SET
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r['polity_id'] == pid_ and r['name_en'] == name, (rid, r['polity_id'], r['name_en'], name)
    nen, nzh = N(wiki, ws, xen, xzh)
    if ws == '' and src == SRC:
        src = ';'.join((W, LS))                    # not in WorldStatesmen: the enwiki list alone
    d.set_ruler(rid, source=src, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, role, title, en, zh, s, e, nen, nzh, src=SRC, cert=C, sp=X, ep=X, **f):
    global N_ADD
    d.add_ruler(pid_, source=src, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1

# --- Țara Litua: Litovoi
r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == 'R009835')
assert r_['name_en'] == 'Litovoi'
d.set_ruler('R009835', source=SRC_L, start='1277', end='1279', start_precision=CI, end_precision=CI, is_acting=F, certainty=DI,
            note_en='Named voivode in the Hospitaller diploma (2 July 1247); killed fighting the Hungarians c. 1277–1279 (Ladislaus IV\'s grant of 8 January 1285). '
            'Pop holds the Litovoi of 1247 and the one killed to be two men. Clipped to the span (A.7)',
            note_zh='医院骑士团特许状（1247年7月2日）所载之沃伊沃德；约1277—1279年与匈牙利人作战而死（拉斯洛四世1285年1月8日之赐地文书）。波普以1247年之利托沃伊与战死者为二人。依时段截取（A.7）')
d.rename_ruler('R009835', source=SRC_L, reason='the Chinese form used in the polity texts', name_zh='利托沃伊')
N_SET += 1

# --- Wallachia: 90 legacy rows checked (enwiki list, WorldStatesmen)
CLIP = ('Voivode from c. 1310 (clipped to the span, A.7); son of Thocomerius', '约1310年起为沃伊沃德（依时段截取，A.7）；托科梅留斯之子')
for rid, name, s, e, wiki, ws, xe, xz, kw in [
        ('R013130', 'Basarab I', 1330, 1352, 'c1310–1352', '=', *CLIP, {}),
        ('R013131', 'Nicholas Alexander', 1352, 1364, '1352–16.11.1364', '=', 'Son of Basarab I, co-ruler from 1344', '巴萨拉布一世之子，1344年起共治', {}),
        ('R013132', 'Vladislav I', 1364, 1377, '16.11.1364–1377', '17.11.1364–1376?', 'Vlaicu Vodă', '弗拉伊库大公', dict(ep=CI)),
        ('R013133', 'Radu I', 1377, 1383, '1377–1383', '1376?–1385', 'The lists differ by up to two years', '两列表相差至二年', dict(sp=CI, ep=CI, cert=PR)),
        ('R013134', 'Dan I', 1383, 1386, '1383–1386', '1385–23.9.1386', 'Son of Radu I; ancestor of the Dănești', '拉杜一世之子；达内什蒂支之祖', dict(sp=CI, cert=PR)),
        ('R013135', 'Mircea the Elder', 1386, 1395, '23.9.1386–5.1395', '24.9.1386–31.1.1418', 'Deposed by Vlad I (1395)', '为弗拉德一世所废（1395年）', {}),
        ('R013136', 'Vlad I', 1395, 1397, '5.1395–1.1397', '1395–1.1397', 'The Usurper, son of Dan I (in dissidence in WorldStatesmen)', '篡位者，丹一世之子（WorldStatesmen作分立）', dict(cert=PR)),
        ('R013137', 'Mircea the Elder', 1397, 1418, '1.1397–31.1.1418', '24.9.1386–31.1.1418', 'Restored (1397)', '复位（1397年）', {}),
        ('R013138', 'Michael I', 1418, 1420, '31.1.1418–8.1420', '1.2.1418–4?.1420', 'Co-ruler with his father from 1415', '1415年起与其父共治', {}),
        ('R024028', 'Radu II Praznaglava', 1420, 1422, '8.1420–10.1422', '4?.1420–9?.1422', '', '', {}),
        ('R024029', 'Dan II', 1422, 1426, '10.1422–12.1426', '9?.1422–3?.1431', 'Son of Dan I', '丹一世之子', {}),
        ('R024030', 'Radu II Praznaglava', 1426, 1427, '12.1426–3/6.1427', '1426–3.1427', '', '', {}),
        ('R024031', 'Dan II', 1427, 1431, '3/6.1427–1.6.1431', '9?.1422–3?.1431', '', '', {}),
        ('R024032', 'Alexandru I Aldea', 1431, 1436, '1.6.1431–12.1436', '3?.1431–12.1436', 'Son of Mircea the Elder', '老米尔恰之子', {}),
        ('R024033', 'Vlad II Dracul', 1436, 1442, '12.1436–1442', '12.1436–11.1447', '', '', {}),
        ('R024034', 'Mircea II', 1442, 1442, '9–12.1442', '', 'Son of Vlad II; ruled while his father was at the Porte; deposed by Hunyadi', '弗拉德二世之子；其父赴高门时统治；为匈雅提所废', dict(cert=PR)),
        ('R024035', 'Basarab II', 1442, 1443, '1442–1443', '9.1442–1444', 'Son of Dan II, placed by John Hunyadi', '丹二世之子，匈雅提·亚诺什所立', {}),
        ('R024036', 'Vlad II Dracul', 1443, 1447, '1443–7.12.1447', '12.1436–11.1447', 'Restored; killed (1447)', '复位；被杀（1447年）', {}),
        ('R024037', 'Vladislav II', 1447, 1448, '7.12.1447–1448', '12.1447–6?.1456', 'Son of Dan II, backed by Hunyadi', '丹二世之子，得匈雅提支持', {}),
        ('R024038', 'Vlad III the Impaler', 1448, 1448, '10–11.1448', '=', 'First reign, during Vladislav II\'s absence', '首次统治，于弗拉迪斯拉夫二世不在时', {}),
        ('R024039', 'Vladislav II', 1448, 1456, '1448–20.8.1456', '12.1447–6?.1456', 'Killed by Vlad III', '为弗拉德三世所杀', {}),
        ('R024040', 'Vlad III the Impaler', 1456, 1462, '20.8.1456–7.1462', '6?.1456–7?.1462', '', '', {}),
        ('R024041', 'Radu III the Fair', 1462, 1473, '8.1462–11.1473', '7?.1462–23.11.1473', 'Installed by Mehmed II', '穆罕默德二世所立', {}),
        ('R024042', 'Basarab III Laiotă the Old', 1473, 1473, '11.1473–23.12.1473', '24.11–23.12.1473', 'Son of Dan II', '丹二世之子', {}),
        ('R024043', 'Radu III the Fair', 1473, 1474, '23.12.1473–3.1474; 3–9.1474', '23.12.1473–1474', 'Two terms (the end of the second June or September)', '两次在位（第二次止于6月或9月）', dict(ep=CI)),
        ('R024044', 'Basarab III Laiotă the Old', 1474, 1474, '3.1474; 9–10.1474', '1474–20.10.1474', 'Two short terms', '两次短暂在位', dict(cert=PR)),
        ('R024045', 'Radu III the Fair', 1474, 1475, '10.1474–1.1475', '12?.1474–4?.1475', '', '', {}),
        ('R024046', 'Basarab III Laiotă the Old', 1475, 1476, '1.1475–6.1476', '4?.1475–10.1476', '', '', {}),
        ('R024047', 'Vlad III the Impaler', 1476, 1477, '6.1476–1.1477', '10.1476–1.1477', 'Third reign; killed', '第三次统治；被杀', {}),
        ('R024048', 'Basarab III Laiotă the Old', 1477, 1477, '1–12.1477', '1–11?.1477', '', '', {}),
        ('R024049', 'Basarab IV the Younger', 1477, 1481, '12.1477–9.1481', '11?.1477–4?.1482', 'Son of Basarab II; Mircea, a son of Vlad II, held part of the land with Moldavian backing (1480)',
         '巴萨拉布二世之子；弗拉德二世之子米尔恰得摩尔达维亚之助据部分土地（1480年）', {}),
        ('R024050', 'Vlad IV the Monk', 1481, 1481, '9–11.1481', '4.1481', 'Son of Vlad II', '弗拉德二世之子', dict(cert=PR)),
        ('R024051', 'Basarab IV the Younger', 1481, 1482, '11.1481–23.3.1482', '11?.1477–4?.1482', '', '', {}),
        ('R024052', 'Vlad IV the Monk', 1482, 1495, '23.3.1482–11.1495', '4?.1482–9.1495', '', '', {}),
        ('R024053', 'Radu IV the Great', 1495, 1508, '11.1495–23.4.1508', '1492–4.1508', 'Co-ruler from 1492 (WorldStatesmen)', '1492年起共治（WorldStatesmen）', {}),
        ('R024054', 'Mihnea I the Bad', 1508, 1509, '23.4.1508–29.10.1509', '4.1508–10.1509', 'Son of Vlad III', '弗拉德三世之子', {}),
        ('R024055', 'Mircea III the Dragon', 1509, 1510, '29.10.1509–26.1.1510', '10.1509–1.1510', '', '', {}),
        ('R024056', 'Vlad V the Younger', 1510, 1512, '8.4.1510–23.1.1512', '1.1510–23.1.1512', '', '', {}),
        ('R024057', 'Neagoe Basarab', 1512, 1521, '23.1.1512–15.9.1521', '=', 'Of the Craiovești, claimed as a son of Basarab IV', '出自克拉约韦什蒂家族，自称巴萨拉布四世之子', {}),
        ('R024058', 'Teodosie', 1521, 1521, '15.9.1521–12.1521', '16.9.1521–1.1522', 'Under his mother Milica\'s regency', '由其母米利察摄政', {}),
        ('R024059', 'Radu V of Afumați', 1521, 1523, '12.1521–4.1523', '1.1522–4.1523', 'Son of Radu IV', '拉杜四世之子', {}),
        ('R024060', 'Vladislav III', 1523, 1523, '4.1523–8.11.1523', '4–10.1523', '', '', {}),
        ('R024061', 'Radu VI Bădica', 1523, 1524, '11.1523–19.1.1524', '10.1523–1.1524', '', '', {}),
        ('R024062', 'Radu V of Afumați', 1524, 1524, '19.1.1524–6.1524', '1–3.1524', '', '', {}),
        ('R024063', 'Vladislav III', 1524, 1524, '6–9.1524', '3–8.1524', '', '', {}),
        ('R024064', 'Radu V of Afumați', 1524, 1525, '9.1524–4.1525', '8.1524–2.1.1529', '', '', {}),
        ('R024065', 'Vladislav III', 1525, 1525, '19.4.1525–8.1525', '4–8.1525', '', '', {}),
        ('R024066', 'Radu V of Afumați', 1525, 1529, '8.1525–2.4.1529', '8.1524–2.1.1529', 'Killed (1529)', '被杀（1529年）', {}),
        ('R024067', 'Basarab VI', 1529, 1529, '6.1–5.2.1529', '3.1.1529–2.1529', 'Non-dynastic, son of Mehmed bey', '非王族，穆罕默德贝伊之子', {}),
        ('R024068', 'Moise', 1529, 1530, '1529–6.1530', '3.1529–c4.6.1530', 'The last of the Dănești', '达内什蒂支之末', {}),
        ('R024069', 'Vlad VI the Drowned', 1530, 1532, '6.1530–9.1532', 'c4.6.1530–10.1532', '', '', {}),
        ('R024070', 'Vlad VII Vintilă', 1532, 1535, '9.1532–10.6.1535', '10.1532–6.1535', '', '', {}),
        ('R024071', 'Radu VII Paisie', 1535, 1545, '10.6.1535–1545', '6.1535–2.1545', '', '', {}),
        ('R024072', 'Mircea IV the Shepherd', 1545, 1552, '1.1545–16.11.1552', '2.1545–15.11.1552', '', '', {}),
        ('R024073', 'Radu VIII Ilie the Cowherd', 1552, 1553, '16.11.1552–11.5.1553', '15.11.1552–5.1553', '', '', {}),
        ('R024074', 'Mircea IV the Shepherd', 1553, 1554, '11.5.1553–28.2.1554', '5.1553–3.1554', '', '', {}),
        ('R024075', 'Pătrașcu the Good', 1554, 1557, '28.2.1554–24.12.1557', '3.1554–24.12.1557', '', '', {}),
        ('R024076', 'Mircea IV the Shepherd', 1557, 1559, '24.12.1557–25.9.1559', '25.1.1558–25.9.1559', '', '', {}),
        ('R024077', 'Petru I the Younger', 1559, 1568, '25.9.1559–8.6.1568', '26.9.1559–31.5.1568', 'Under his mother Chiajna\'s regency to 1564', '至1564年由其母基亚日娜摄政', {}),
        ('R024078', 'Alexandru II Mircea', 1568, 1577, '8.6.1568–11.9.1577', '6.1568–27.9.1577', '', '', {}),
        ('R024079', 'Mihnea II the Turk', 1577, 1583, '11.9.1577–7.1583', '27.9.1577–7.1583', 'Under his mother Catherine Salvaresso\'s regency', '由其母卡特琳娜·萨尔瓦雷索摄政', {}),
        ('R024080', 'Petru II Cercel', 1583, 1585, '7.1583–6.4.1585', '29.8.1583–6.4.1585', 'Son of Pătrașcu', '珀特拉什库之子', {}),
        ('R024081', 'Mihnea II the Turk', 1585, 1591, '6.4.1585–19.5.1591', '20.5.1585–5.1591', 'Deposed; became a Muslim', '被废；改奉伊斯兰教', {}),
        ('R024082', 'Ștefan I Surdul', 1591, 1592, '1591–1592', '5.1591–10.1592', '', '', {}),
        ('R024083', 'Alexandru III the Bad', 1592, 1593, '1592–1593', '10.1592–8.9.1593', 'Also prince of Moldavia (1592)', '亦为摩尔达维亚君主（1592年）', {}),
        ('R024084', 'Michael the Brave', 1593, 1600, '1593–1600', 'c7.10.1593–10.1600', 'Also ruler of Transylvania (1599–1600) and Moldavia (1600): the union U0105',
         '亦统治特兰西瓦尼亚（1599—1600年）与摩尔达维亚（1600年）：君合U0105', {}),
        ('R024085', 'Simion Movilă', 1600, 1601, '1600–1601; 1602', '10.1600–24.6.1601; 11.1601–7.1602', 'Installed by the Polish army', '为波兰军所立', {}),
        ('R024086', 'Radu IX Mihnea', 1601, 1602, '1601–1602', '9.1601–3.1602', 'Son of Mihnea II', '米赫内亚二世之子', {}),
        ('R024087', 'Radu X Șerban', 1602, 1611, '1602–1610; 1611', '7.1602–12.1610; 5.1611–19.9.1611', 'Gabriel Báthory held Târgoviște from December 1610 to March 1611',
         '巴托里·加布里埃尔自1610年12月至1611年3月据特尔戈维什泰', {}),
        ('R024088', 'Radu IX Mihnea', 1611, 1616, '1611; 1611–1616', '12.3.1611–5.1611; 19.9.1611–24.7.1616', '', '', {}),
        ('R024089', 'Gabriel Movilă', 1616, 1616, '1616', '', 'Son of Simion Movilă', '西米昂·莫维勒之子', dict(cert=PR)),
        ('R024090', 'Alexandru IV Iliaș', 1616, 1618, '1616–1618', '9.1616–27.5.1618', '', '', {}),
        ('R024091', 'Gabriel Movilă', 1618, 1620, '1618–1620', '14.8.1618–8.1620', '', '', {}),
        ('R024092', 'Radu IX Mihnea', 1620, 1623, '1620–1623', '8.1620–8.1623', 'Then prince of Moldavia (1623–1626)', '后为摩尔达维亚君主（1623—1626年）', {}),
        ('R024093', 'Alexandru V Coconul', 1623, 1627, '1623–1627', '8.1623–11.1627', 'Son of Radu Mihnea', '拉杜·米赫内亚之子', {}),
        ('R024094', 'Alexandru IV Iliaș', 1627, 1629, '1627–1629', '28.1.1628–10.1629', '', '', {}),
        ('R024095', 'Leon Tomșa', 1629, 1632, '1629–1632', '10.1629–8.1632', '', '', {}),
        ('R024096', 'Radu XI Iliaș', 1632, 1632, '1632', '8.1632–20.9.1632', '', '', {}),
        ('R024097', 'Matei Basarab', 1632, 1654, '1632–1654', '20.9.1632–9.4.1654', '', '', {}),
        ('R024098', 'Constantin I Șerban', 1654, 1658, '1654–1658', '1654–23.2.1658', '', '', {}),
        ('R024099', 'Mihnea III', 1658, 1659, '1658–1659', '23.2.1658–12.1659', '', '', {}),
        ('R024100', 'Gheorghe Ghica', 1659, 1660, '1659–1660', '12.1659–1.9.1660', 'Earlier prince of Moldavia', '此前为摩尔达维亚君主', {}),
        ('R024101', 'Grigore I Ghica', 1660, 1664, '1660–1664', '6.12.1660–20.11.1664', '', '', {}),
        ('R024102', 'Radu Leon', 1664, 1669, '1664–1669', '12.2.1665–3.1669', '', '', {}),
        ('R024103', 'Antonie of Popești', 1669, 1672, '1669–1672', '9.4.1669–13.1.1672', '', '', {}),
        ('R024104', 'Grigore I Ghica', 1672, 1673, '1672–1673', '20.3.1672–11.1673', '', '', {}),
        ('R024105', 'Gheorghe Duca', 1673, 1678, '1673–1678', '6.12.1673–11.1678', 'Earlier prince of Moldavia', '此前为摩尔达维亚君主', {}),
        ('R024106', 'Șerban Cantacuzino', 1678, 1688, '1678–1688', '6.1.1679–29.10.1688', '', '', {}),
        ('R024107', 'Constantin Brâncoveanu', 1688, 1714, '1688–1714', '30.10.1688–24.3.1714', 'Deposed and executed at Constantinople with his sons (1714)', '被废，与其诸子一并于君士坦丁堡处死（1714年）', {}),
        ('R024108', 'Ștefan Cantacuzino', 1714, 1716, '1714–1715', '25.3.1714–9.1.1716', 'Deposed and executed; the Porte appointed Nicholas Mavrocordatos (the end of the span)',
         '被废并处死；高门任命尼古拉·马夫罗科达托斯（时段之终）', {})]:
    chk(rid, WAL, name, s, e, wiki, ws, xe, xz, **kw)

# --- Moldavia: 98 legacy rows checked
for rid, name, s, e, wiki, ws, xe, xz, kw in [
        ('R013257', 'Bogdan I', 1359, 1367, 'c1359–1367', 'c1363–1367', 'Voivode of Maramureș; deposed Balc, the Hungarian king\'s voivode', '马拉穆列什之沃伊沃德；废匈牙利国王所派之沃伊沃德巴尔克', dict(sp=CI)),
        ('R013258', 'Peter I', 1367, 1368, '1367–7.1368', '=', 'Grandson of Bogdan I; his rule is not accepted by all historians', '博格丹一世之孙；其统治未为所有史家所接受', dict(cert=DI)),
        ('R013259', 'Lațcu', 1368, 1375, '7.1368–1375', '1368–1375', 'Son of Bogdan I', '博格丹一世之子', {}),
        ('R013260', 'Peter II', 1375, 1391, '1375–12.1391', '1375–12.1391', 'Petru Mușat; homage to Władysław II Jagiełło (1387)', '彼得·穆沙特；向弗瓦迪斯瓦夫二世·亚盖沃行臣礼（1387年）', {}),
        ('R013261', 'Roman I', 1391, 1394, '12.1391–3.1394', '12.1391–12.1394', '', '', {}),
        ('R013262', 'Stephen I', 1394, 1399, '3.1394–28.11.1399', '12.1394–1399', '', '', {}),
        ('R013263', 'Iuga', 1399, 1400, '28.11.1399–29.6.1400', '1399–7.1400', 'Deposed by Mircea of Wallachia', '为瓦拉几亚之米尔恰所废', {}),
        ('R013264', 'Alexander I', 1400, 1432, '29.6.1400–1.1.1432', '1400–1.1.1432', 'The Good; installed by Mircea of Wallachia', '善人；瓦拉几亚之米尔恰所立', {}),
        ('R013265', 'Iliaș I', 1432, 1433, '1.1.1432–10.1433', '2.8.1414–2.11.1433', 'Co-ruler from 1414 (WorldStatesmen)', '1414年起共治（WorldStatesmen）', {}),
        ('R013266', 'Stephen II', 1433, 1447, '10.1433–13.7.1447', '9.1433–4.8.1435; 3.1436–13.7.1447', 'Shared the land with his brother Iliaș 1435–1442', '1435—1442年与其兄伊利亚什分治', {}),
        ('R013267', 'Iliaș I', 1435, 1443, '4.8.1435–5.1443', '4.8.1435–8.1442', 'Joint ruler with Stephen II', '与斯特凡二世共治', {}),
        ('R013268', 'Peter III', 1444, 1445, '5.1444–1445', '4.1443–1445', 'Co-ruler with Stephen II', '与斯特凡二世共治', dict(cert=PR)),
        ('R013269', 'Roman II', 1447, 1447, '13.7–22.8.1447', '13.7.1447–8.1447', 'Son of Iliaș I', '伊利亚什一世之子', {}),
        ('R013270', 'Peter III', 1447, 1447, '22.8–23.12.1447', '8.1447–1?.1448', 'Brother-in-law of John Hunyadi', '匈雅提·亚诺什之姻亲', {}),
        ('R013271', 'Roman II', 1447, 1448, '23.12.1447–4.1448', '1?–3.1448', '', '', {}),
        ('R013272', 'Peter III', 1448, 1448, '5.4–10.10.1448', '3–10.1448', '', '', {}),
        ('R013273', 'Csupor de Monoszló', 1448, 1448, '10–12.1448', '=', 'A Hungarian noble, commander of Hunyadi\'s troops; non-dynastic (acting in WorldStatesmen)', '匈牙利贵族，匈雅提部将；非王族（WorldStatesmen作代理）', dict(cert=PR)),
        ('R013274', 'Alexăndrel', 1448, 1449, '12.1448–12.1.1449', '12.1448–12.10.1449', 'Son of Iliaș I', '伊利亚什一世之子', {}),
        ('R013275', 'Bogdan II', 1449, 1451, '12.1.1449–15.10.1451', '12.10.1449–15.10.1451', 'Nephew of Alexander I; father of Stephen the Great', '亚历山大一世之侄；斯特凡大公之父', {}),
        ('R013276', 'Peter III Aaron', 1451, 1452, '15.10.1451–24.2.1452', '15.10.1451–2.1452', 'Illegitimate son of Alexander I', '亚历山大一世之私生子', {}),
        ('R013277', 'Alexăndrel', 1452, 1454, '24.2.1452–22.8.1454', '2.1452–22.8.1454', '', '', {}),
        ('R013278', 'Peter III Aaron', 1454, 1455, '22.8.1454–8.2.1455', '22.8.1454–1?.1455', '', '', {}),
        ('R013279', 'Alexăndrel', 1455, 1455, '8.2–25.3.1455', '1?.1455–25.3.1455', '', '', {}),
        ('R013280', 'Peter III Aaron', 1455, 1457, '25.3.1455–12.4.1457', '=', 'Paid the first tribute to the Ottomans (1456)', '首次向奥斯曼纳贡（1456年）', {}),
        ('R013281', 'Stephen III', 1457, 1504, '12.4.1457–2.7.1504', '=', 'Stephen the Great', '斯特凡大公', {}),
        ('R024109', 'Bogdan III the One-Eyed', 1504, 1517, '2.7.1504–22.4.1517', '24.9.1498–22.4.1517', 'Co-ruler from 1498 (WorldStatesmen)', '1498年起共治（WorldStatesmen）', {}),
        ('R024110', 'Stephen IV the Younger', 1517, 1527, '22.4.1517–14.1.1527', '=', 'Under Luca Arbore\'s regency to 1523', '至1523年由卢卡·阿尔博雷摄政', {}),
        ('R024111', 'Peter IV Rareș', 1527, 1538, '14.1.1527–14.9.1538', '20.1.1527–14.9.1538', 'Illegitimate son of Stephen the Great; deposed by Suleiman (1538)', '斯特凡大公之私生子；为苏莱曼所废（1538年）', {}),
        ('R024112', 'Stephen V Locust', 1538, 1540, '21.9.1538–20.12.1540', '=', 'Grandson of Stephen the Great; installed by Suleiman', '斯特凡大公之孙；苏莱曼所立', {}),
        ('R024113', 'Alexandru Cornea', 1540, 1541, '21.12.1540–9/16.2.1541', '21.12.1540–16.2.1541', '', '', {}),
        ('R024114', 'Peter IV Rareș', 1541, 1546, '9/16.2.1541–2/3.9.1546', '10.3.1541–3.9.1546', 'Restored by the Porte', '为高门所复立', {}),
        ('R024115', 'Ilie II Rareș', 1546, 1551, '2/3.9.1546–30.5.1551', '3.9.1546–30.5.1551', 'Abdicated and became a Muslim', '退位并改奉伊斯兰教', {}),
        ('R024116', 'Stephen VI Rareș', 1551, 1552, '30.5.1551–1.9.1552', '11.6.1551–1.9.1552', 'Killed by the boyars', '为大贵族所杀', {}),
        ('R024117', 'Ioan Joldea', 1552, 1552, '4/12.9.1552', '1–12.9.1552', 'Non-dynastic; ruled a few days', '非王族；在位数日', {}),
        ('R024118', 'Alexandru Lăpușneanu', 1552, 1561, '12.9.1552–30.11.1561', '12.9.1552–18.11.1561', 'Son of Bogdan III', '博格丹三世之子', {}),
        ('R024119', 'Ioan Iacob Heraclid', 1561, 1563, '18.11.1561–9.11.1563', '=', 'The Despot, a Greek adventurer who came with foreign mercenaries; killed by the boyars', '“专制者”，率外国佣兵而来之希腊冒险者；为大贵族所杀', {}),
        ('R024120', 'Ștefan Tomșa', 1563, 1564, '9.8.1563–2/3.1564', '9.8.1563–2.1564', 'Leader of the boyar revolt against Heraclid', '反赫拉克利德之大贵族起事领袖', {}),
        ('R024121', 'Alexandru Lăpușneanu', 1564, 1568, '10.3.1564–9.3.1568', '2.1564–9.3.1568', '', '', {}),
        ('R024122', 'Bogdan IV', 1568, 1572, '9.3.1568–15.2.1572', '9.3.1568–2.1572', 'Under his mother Ruxandra\'s regency to 1570', '至1570年由其母鲁克桑德拉摄政', {}),
        ('R024123', 'John III the Terrible', 1572, 1574, '15.2.1572–11.6.1574', '2.1572–11.6.1574', 'Killed after Jiliște (1574)', '日利什泰之战后被杀（1574年）', {}),
        ('R024124', 'Peter V the Lame', 1574, 1577, '6.1574–23.11.1577', '24.7.1574–2.12.1579', 'Of the Drăculești', '出自德古拉支', {}),
        ('R024125', 'Ivan Pidkova', 1577, 1577, '11–12.1577', '18.11–31.12.1577', 'A Zaporozhian hetman, non-dynastic (in dissidence in WorldStatesmen)', '扎波罗热盖特曼，非王族（WorldStatesmen作分立）', dict(cert=PR)),
        ('R024126', 'Peter V the Lame', 1578, 1579, '1.1.1578–21.11.1579', '24.7.1574–2.12.1579', '', '', {}),
        ('R024127', 'John II the Saxon', 1579, 1582, '21.11.1579–9.1582', '12.1579–9.1582', 'Illegitimate son of Peter Rareș', '彼得·拉雷什之私生子', {}),
        ('R024128', 'Peter V the Lame', 1582, 1591, '17.10.1582–29.8.1591', '17.10.1582–19.8.1591', '', '', {}),
        ('R024129', 'Aaron the Tyrant', 1591, 1592, '9.1591–6.1592', '12.1591–6.1592', '', '', {}),
        ('R024130', 'Alexandru the Bad', 1592, 1592, '6–8.1592', '', 'Son of Bogdan IV; then prince of Wallachia', '博格丹四世之子；继为瓦拉几亚君主', dict(cert=PR)),
        ('R024131', 'Peter VI the Cossack', 1592, 1592, '1592', '7.1592–4.10.1592', 'In dissidence in WorldStatesmen', 'WorldStatesmen作分立', dict(cert=PR)),
        ('R024132', 'Aaron the Tyrant', 1592, 1595, '10.1592–4.5.1595', '8.10.1592–25.6.1595', 'Deposed by Sigismund Báthory', '为巴托里·日格蒙德所废', {}),
        ('R024133', 'Ștefan Răzvan', 1595, 1595, '1595', '4.1595–27.8.1595', 'Installed by Sigismund Báthory; non-dynastic', '巴托里·日格蒙德所立；非王族', {}),
        ('R024134', 'Ieremia Movilă', 1595, 1600, '8.1595–5.1600', '27.8.1595–22.5.1600', 'Installed by Jan Zamoyski\'s army under Polish protection', '扎莫伊斯基之军所立，受波兰保护', {}),
        ('R024135', 'Michael the Brave', 1600, 1600, '1600', '22.5.1600–9.1600', 'Prince of Wallachia (the union U0105); governed through lieutenants', '瓦拉几亚君主（君合U0105）；以代理人施政', {}),
        ('R024136', 'Ieremia Movilă', 1600, 1606, '9.1600–10.7.1606', '9.1600–30.6.1606', 'Restored by the Polish army', '为波兰军所复立', {}),
        ('R024137', 'Simion Movilă', 1606, 1607, '7.1606–14.9.1607', '30.6.1606–14.9.1607', '', '', {}),
        ('R024138', 'Mihail Movilă', 1607, 1607, '24.9.1607–10.1607; 11–12.1607', '14.9–6.12.1607', '', '', {}),
        ('R024139', 'Constantin Movilă', 1607, 1611, '10.1607; 12.1607–20.11.1611', '6.12.1607–18.12.1611', 'Under his mother Elisabeta\'s regency', '由其母伊丽莎白摄政', {}),
        ('R024140', 'Ștefan Tomșa II', 1611, 1615, '20.11.1611–22.11.1615', '20.12.1611–20.11.1615', '', '', {}),
        ('R024141', 'Alexandru Movilă', 1615, 1616, '22.11.1615–2.8.1616', '21.11.1615–24.7.1616', 'Under his mother Elisabeta\'s regency', '由其母伊丽莎白摄政', {}),
        ('R024142', 'Radu Mihnea', 1616, 1619, '2.8.1616–9.2.1619', '24.7.1616–10.2.1619', 'Also prince of Wallachia (other years)', '亦为瓦拉几亚君主（他年）', {}),
        ('R024143', 'Gaspar Graziani', 1619, 1620, '9.2.1619–29.9.1620', '11.2.1619–10.9.1620', 'A Dalmatian in Ottoman service, appointed by the Porte; killed after siding with Poland (1620)',
         '为奥斯曼效力之达尔马提亚人，高门所任；附波兰后被杀（1620年）', {}),
        ('R024144', 'Alexandru Iliaș', 1620, 1621, '29.9.1620–10.1621', '10.9.1620–15.10.1621', '', '', {}),
        ('R024145', 'Ștefan Tomșa II', 1621, 1623, '9.1621–8.1623', '15.10.1621–8.1623', '', '', {}),
        ('R024146', 'Radu Mihnea', 1623, 1626, '4.8.1623–13.1.1626', '9.1623–13.1.1626', '', '', {}),
        ('R024147', 'Miron Barnovschi-Movilă', 1626, 1629, '13.1.1626–7.1629', '20.1.1626–30.8.1629', '', '', {}),
        ('R024148', 'Alexandru the Child', 1629, 1630, '7.1629–29.4.1630', '30.8.1629–5.1630', 'Son of Radu Mihnea', '拉杜·米赫内亚之子', {}),
        ('R024149', 'Moise Movilă', 1630, 1631, '28.4.1630–11.1631', '6.1630–12.1631', '', '', {}),
        ('R024150', 'Alexandru Iliaș', 1631, 1633, '5.12.1631–4.1633', '12.1631–4.1633', '', '', {}),
        ('R024151', 'Miron Barnovschi-Movilă', 1633, 1633, '4.1633–2.7.1633', '4.1633–22.6.1633', 'Executed at Constantinople', '于君士坦丁堡被处死', {}),
        ('R024152', 'Moise Movilă', 1633, 1634, '2.7.1633–4.1634', '8.1633–3.1634', '', '', {}),
        ('R024153', 'Vasile Lupu', 1634, 1653, '4.1634–13.4.1653; 8.5–16.7.1653', '27.4.1634–3.4.1653; 28.4–8.7.1653', '', '', {}),
        ('R024154', 'Gheorghe Ștefan', 1653, 1658, '13.4–8.5.1653; 16.7.1653–13.3.1658', '3–28.4.1653; 8.7.1653–3.3.1658', '', '', {}),
        ('R024155', 'Gheorghe Ghica', 1658, 1659, '1658–1659', '3.1658–2.11.1659', '', '', {}),
        ('R024156', 'Constantin Șerban', 1659, 1659, '1659', '2–21.11.1659', 'The former prince of Wallachia', '前瓦拉几亚君主', {}),
        ('R024157', 'Ștefăniță Lupu', 1659, 1661, '1659–1661', '21.11.1659–17.1.1661', 'Son of Vasile Lupu', '瓦西里·卢普之子', {}),
        ('R024158', 'Constantin Șerban', 1661, 1661, '1661', '17.1–16.2.1661', '', '', {}),
        ('R024159', 'Ștefăniță Lupu', 1661, 1661, '1661', '16.2–19.9.1661', '', '', {}),
        ('R024160', 'Eustratie Dabija', 1661, 1665, '1661–1665', '1661–11.9.1665', '', '', {}),
        ('R024161', 'Gheorghe Duca', 1665, 1666, '1665–1666', '11.1665–24.5.1666', '', '', {}),
        ('R024162', 'Iliaș Alexandru', 1666, 1668, '1666–1668', '24.5.1666–8.11.1668', 'The last of the Bogdan-Mușat house', '博格丹—穆沙特家族之末', {}),
        ('R024163', 'Gheorghe Duca', 1668, 1672, '1668–1672', '8.12.1668–10.8.1672', '', '', {}),
        ('R024164', 'Ștefan Petriceicu', 1672, 1673, '1672–1673', '10.8.1672–23.11.1673', 'Went over to Poland at Khotyn (1673)', '于霍京之战倒向波兰（1673年）', {}),
        ('R024165', 'Dumitrașcu Cantacuzino', 1673, 1673, '1673', '23.11.1673–12.1675', '', '', {}),
        ('R024166', 'Ștefan Petriceicu', 1673, 1674, '1673–1674', '', 'Restored with Polish support after Khotyn', '霍京之战后借波兰之助复位', dict(cert=PR)),
        ('R024167', 'Dumitrașcu Cantacuzino', 1674, 1675, '1674–1675', '23.11.1673–12.1675', '', '', {}),
        ('R024168', 'Antonie Ruset', 1675, 1678, '1675–1678', '12.1675–6.12.1678', '', '', {}),
        ('R024169', 'Gheorghe Duca', 1678, 1683, '1678–1683', '6.12.1678–25.12.1683', 'Also hetman of Right-bank Ukraine (1681)', '亦为右岸乌克兰盖特曼（1681年）', {}),
        ('R024170', 'Ștefan Petriceicu', 1683, 1684, '1683–1684', '25.12.1683–29.3.1684', '', '', {}),
        ('R024171', 'Dumitrașcu Cantacuzino', 1684, 1685, '1684–1685', '29.3.1684–6.1685', '', '', {}),
        ('R024172', 'Constantin Cantemir', 1685, 1693, '1685–1693', '5.7.1685–17.3.1693', '', '', {}),
        ('R024173', 'Dimitrie Cantemir', 1693, 1693, '1693', '19.3.1693–4.1693', 'First reign, not confirmed by the Porte', '首次在位，未获高门确认', {}),
        ('R024174', 'Constantin Duca', 1693, 1695, '1693–1695', '4.1693–1695', '', '', dict(ep=CI)),
        ('R024175', 'Antioh Cantemir', 1695, 1700, '1695–1700', '1.1696–14.9.1700', '', '', {}),
        ('R024176', 'Constantin Duca', 1700, 1703, '1700–1703', '14.9.1700–15.6.1703', '', '', {}),
        ('R024177', 'Mihai Racoviță', 1703, 1705, '1703–1705', '20.11.1703–12.2.1705', '', '', {}),
        ('R024178', 'Antioh Cantemir', 1705, 1707, '1705–1707', '21.5.1705–7.1707', '', '', {}),
        ('R024179', 'Mihai Racoviță', 1707, 1709, '1707–1709', '13.11.1707–17.10.1709', '', '', {}),
        ('R024180', 'Nicholas Mavrocordatos', 1709, 1710, '1709–1710', '25.1.1710–23.11.1710', 'Appointed by the Porte in November 1709; a Phanariot, by his mother a descendant of Alexandru Iliaș (inside the span, §4 of the report)',
         '1709年11月高门所任；法纳尔人，母系出自亚历山德鲁·伊利亚什（在时段之内，见报告§4）', {}),
        ('R024181', 'Dimitrie Cantemir', 1710, 1711, '1710–1711', '10.12.1710–11.7.1711', 'Allied with Peter I (Lutsk, April 1711); left with the Russian army after Stănilești',
         '与彼得一世结盟（卢茨克，1711年4月）；斯特内列什蒂之战后随俄军离去', {})]:
    chk(rid, MOL, name, s, e, wiki, ws, xe, xz, **kw)

# --- regents and a co-ruler added (enwiki lists; WorldStatesmen where it lists them)
for pid_, role, title, en, zh, s, e, nen, nzh, kw in [
        (WAL, REG, RGT, 'Milica of Serbia', '塞尔维亚的米利察', 1521, 1521, 'Widow of Neagoe Basarab, regent for Teodosie (15 Sep – Dec 1521; enwiki list)', '内亚戈埃·巴萨拉布之遗孀，为特奥多西耶摄政（1521年9月15日—12月；英文维基列表）', dict(src=';'.join((W, LS)))),
        (WAL, REG, RGT, 'Chiajna', '基亚日娜', 1559, 1564, 'Daughter of Peter Rareș, widow of Mircea IV, regent for Petru the Younger (enwiki list)', '彼得·拉雷什之女，米尔恰四世之遗孀，为小彼得鲁摄政（英文维基列表）', dict(src=';'.join((W, LS)), cert=PR)),
        (WAL, REG, RGT, 'Catherine Salvaresso', '卡特琳娜·萨尔瓦雷索', 1577, 1583, 'Widow of Alexandru II Mircea, regent for Mihnea II (11 Sep 1577 – Jul 1583; enwiki list)', '亚历山德鲁二世·米尔恰之遗孀，为米赫内亚二世摄政（1577年9月11日—1583年7月；英文维基列表）', dict(src=';'.join((W, LS)), cert=PR)),
        (WAL, MON, VW, 'Nicolae Pătrașcu', '尼古拉·珀特拉什库', 1599, 1600, 'Son of Michael the Brave, co-ruler (WorldStatesmen: Nov 1599 – 12 Sep 1600)', '勇敢的米哈伊之子，共治（WorldStatesmen：1599年11月—1600年9月12日）', {}),
        (MOL, REG, RGT, 'Luca Arbore', '卢卡·阿尔博雷', 1517, 1523, 'Portar of Suceava, regent for Stephen IV (enwiki list); executed 1523', '苏恰瓦城门官，为斯特凡四世摄政（英文维基列表）；1523年被处死', dict(src=';'.join((W, LS)))),
        (MOL, REG, RGT, 'Elena of Serbia', '塞尔维亚的埃莱娜', 1551, 1552, 'Widow of Peter Rareș, regent for Stephen VI (WorldStatesmen: May–Jun 1551; enwiki also for Ilie II from 1546); strangled by the boyars (1552)',
         '彼得·拉雷什之遗孀，为斯特凡六世摄政（WorldStatesmen：1551年5—6月；英文维基亦谓自1546年为伊利耶二世摄政）；为大贵族所缢杀（1552年）', dict(cert=PR)),
        (MOL, REG, RGT, 'Ruxandra Lăpușneanu', '鲁克桑德拉·勒普什内亚努', 1568, 1570, 'Widow of Alexandru Lăpușneanu, regent for Bogdan IV (9 Mar 1568 – 12 Nov 1570)', '亚历山德鲁·勒普什内亚努之遗孀，为博格丹四世摄政（1568年3月9日—1570年11月12日）', {}),
        (MOL, REG, RGT, 'Elisabeta Movilă', '伊丽莎白·莫维勒', 1607, 1611, 'Widow of Ieremia Movilă (Elżbieta Csomortany), regent for Constantin Movilă (enwiki list)', '耶雷米亚·莫维勒之遗孀（伊丽莎白·乔莫尔陶尼），为康斯坦丁·莫维勒摄政（英文维基列表）', dict(src=';'.join((W, LS)))),
        (MOL, REG, RGT, 'Elisabeta Movilă', '伊丽莎白·莫维勒', 1615, 1616, 'Regent for Alexandru Movilă (22 Nov 1615 – 2 Aug 1616; enwiki list)', '为亚历山德鲁·莫维勒摄政（1615年11月22日—1616年8月2日；英文维基列表）', dict(src=';'.join((W, LS))))]:
    add(pid_, role, title, en, zh, s, e, nen, nzh, **kw)

# --- Transylvania (P02213): enwiki "List of princes of Transylvania" and WorldStatesmen
for role, title, en, zh, s, e, wiki, ws, xe, xz, kw in [
        (MON, PRI, 'John Sigismund Zápolya', '扎波利亚·亚诺什·西吉斯蒙德', 1570, 1571, '16.8.1570–14.3.1571', '22.10.1556–14.3.1571',
         'John II, king-elect of Hungary (a rival claimant of P00367 to 1570), prince by the Treaty of Speyer', '亚诺什二世，匈牙利当选国王（至1570年为P00367之对立君主），依施派尔条约为亲王', dict(alt_name_en='John II', alt_name_zh='亚诺什二世')),
        (MON, VOI, 'Stephen Báthory', '巴托里·斯特凡', 1571, 1576, '25.5.1571–1576', '25.5.1571–12.12.1586', 'Elected voivode by the Diet (25 May 1571)', '经议会推举为沃伊沃德（1571年5月25日）', {}),
        (RIV, VOI, 'Gáspár Bekes', '贝凯什·加斯帕尔', 1574, 1575, '', '1574–1575', 'Habsburg-backed claimant, defeated at Kerelőszentpál (1575)', '哈布斯堡支持之觊觎者，败于凯雷勒圣保罗（1575年）', dict(cert=PR)),
        (MON, PRI, 'Stephen Báthory', '巴托里·斯特凡', 1576, 1586, '1576–12.12.1586', '25.5.1571–12.12.1586', 'Prince of Transylvania as King of Poland (the union U0104)', '以波兰国王身份为特兰西瓦尼亚亲王（君合U0104）', {}),
        (EFF, VOI, 'Christopher Báthory', '巴托里·克里斯托夫', 1576, 1581, '1576–1581', '28.1.1576–27.5.1581', 'Voivode governing for his brother Stephen', '为其兄斯特凡施政之沃伊沃德', {}),
        (EFF, VOI, 'Sigismund Báthory', '巴托里·日格蒙德', 1581, 1586, '1581–1586', '27.5.1581–8.12.1588', 'Voivode as a minor under his uncle Stephen', '年幼时于其叔斯特凡之下为沃伊沃德', {}),
        (REG, RGT, 'János Ghyczy', '吉齐·亚诺什', 1585, 1588, '', '1.5.1585–8.12.1588', 'Governor for the minor Sigismund Báthory', '为年幼之巴托里·日格蒙德摄政', dict(src=';'.join((W, WS)))),
        (MON, PRI, 'Sigismund Báthory', '巴托里·日格蒙德', 1586, 1598, '1586–1598', '8.12.1588–10.4.1598', 'First reign; abdicated to Rudolf II', '首次在位；让位于鲁道夫二世', {}),
        (MON, PRI, 'Sigismund Báthory', '巴托里·日格蒙德', 1598, 1599, '1598–1599', '20.8.1598–28.3.1599', 'Second reign; abdicated to his cousin Andrew', '第二次在位；让位于其堂兄安德拉什', {}),
        (MON, PRI, 'Andrew Báthory', '巴托里·安德拉什', 1599, 1599, '1599', '28.3–31.10.1599', 'Cardinal; killed after Șelimbăr', '枢机主教；谢林伯尔之战后被杀', {}),
        (MON, PRI, 'Michael the Brave', '勇敢的米哈伊', 1599, 1600, '1599–1600', '1.11.1599–20.9.1600', 'Prince of Wallachia, elected by the Estates as Rudolf II\'s lieutenant (the union U0105)', '瓦拉几亚君主，经等级会议推举为鲁道夫二世之代理人（君合U0105）', {}),
        (MON, PRI, 'Sigismund Báthory', '巴托里·日格蒙德', 1601, 1602, '1601–1602', '3.4.1601–26.7.1602', 'Third reign; abdicated (the end of the span)', '第三次在位；退位（时段之终）', {}),
        (MON, PRI, 'Stephen Bocskai', '鲍奇考伊·伊什特万', 1605, 1606, '1605–1606', '21.2.1605–29.12.1606', 'Also elected prince of Hungary (1605)', '亦被推举为匈牙利亲王（1605年）', dict(src=SRC_T)),
        (MON, PRI, 'Sigismund Rákóczi', '拉科齐·日格蒙德', 1607, 1608, '1607–1608', '8.2.1607–7.3.1608', 'Governor from 1605; abdicated for Gabriel Báthory', '1605年起为总督；为巴托里·加布里埃尔而退位', {}),
        (MON, PRI, 'Gabriel Báthory', '巴托里·加布里埃尔', 1608, 1613, '1608–1613', '7.3.1608–22.10.1613', 'Also held Wallachia (Dec 1610 – Mar 1611); murdered', '亦据瓦拉几亚（1610年12月—1611年3月）；遇害', {}),
        (MON, PRI, 'Gabriel Bethlen', '拜特伦·加博尔', 1613, 1629, '1613–1629', '23.10.1613–15.11.1629', 'Elected with Ottoman help; also elected King of Hungary (1620, a rival claimant of P00367)', '借奥斯曼之助当选；亦被推举为匈牙利国王（1620年，P00367之对立君主）', {}),
        (MON, PRS, 'Catherine of Brandenburg', '勃兰登堡的卡塔琳娜', 1629, 1630, '1629–1630', '16.11.1629–28.9.1630', 'Bethlen\'s widow; regent in WorldStatesmen; abdicated', '拜特伦之遗孀；WorldStatesmen作摄政；退位', {}),
        (MON, PRI, 'Stephen Bethlen', '拜特伦·伊什特万', 1630, 1630, '1630', '28.9–26.11.1630', 'Brother of Gabriel Bethlen', '拜特伦·加博尔之弟', {}),
        (MON, PRI, 'George I Rákóczi', '拉科齐·久尔吉一世', 1630, 1648, '1630–1648', '26.11.1630–11.10.1648', '', '', {}),
        (MON, PRI, 'George II Rákóczi', '拉科齐·久尔吉二世', 1648, 1657, '1648–1657', '11.10.1648–2.11.1657', 'Deposed by the Porte after his Polish campaign', '出征波兰后为高门所废', {}),
        (MON, PRI, 'Francis Rhédey', '雷代伊·费伦茨', 1657, 1658, '1657–1658', '2.11.1657–14.1.1658', 'Elected on the order of the Porte', '依高门之命当选', {}),
        (MON, PRI, 'George II Rákóczi', '拉科齐·久尔吉二世', 1658, 1658, '1658', '14.1–11.10.1658', 'Second reign; expelled by Ottoman troops', '第二次在位；为奥斯曼军所逐', {}),
        (MON, PRI, 'Ákos Barcsay', '鲍尔曹伊·阿科什', 1658, 1660, '1658–1659; 1660', '11.10.1658–31.12.1660', 'Appointed by the Porte, then elected by the Diet; abdicated', '高门所任，继经议会推举；退位', {}),
        (RIV, PRI, 'George II Rákóczi', '拉科齐·久尔吉二世', 1659, 1660, '1659–1660', '24.9.1659–7.6.1660', 'Third reign (in dissidence in WorldStatesmen); mortally wounded at Szászfenes (1660)', '第三次在位（WorldStatesmen作分立）；于萨斯费内什受致命伤（1660年）', {}),
        (MON, PRI, 'John Kemény', '凯梅尼·亚诺什', 1661, 1662, '1661–1662', '1.1.1661–23.1.1662', 'Renounced Ottoman suzerainty (April 1661); killed at Nagyszőllős', '弃奥斯曼宗主权（1661年4月）；战死于瑙吉瑟勒什', {}),
        (MON, PRI, 'Michael I Apafi', '阿保菲·米哈伊一世', 1661, 1687, '1661–1690', '14.9.1661–15.4.1690', 'Installed by the Pasha of Temesvár and elected by the Diet (20 Nov 1661); clipped to the span (A.7); died 1690',
         '为蒂米什瓦拉帕夏所立，经议会推举（1661年11月20日）；依时段截取（A.7）；卒于1690年', {})]:
    nen, nzh = N(wiki, ws, xe, xz)
    src = kw.pop('src', SRC if wiki else ';'.join((W, WS)))
    add(TRA, role, title, en, zh, s, e, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 6. attributes (§7): dated rows over every span; legacy rows replaced
for pid_ in (LIT, WAL, MOL):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
def SPANS(pid_):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid_), key=lambda s: int(s['start']))]
def per_span(pid_, attr, val, role, nen, nzh, cert=C, src=W, primary=None):
    first = not any(r['polity_id'] == pid_ and r['attribute'] == attr and r['is_primary'] == T for r in d.t['polity_attributes'])
    if primary is False:
        first = False
    for a_, b_ in SPANS(pid_):
        A(pid_, attr, val, role, a_, b_, nen, nzh, cert=cert, primary=T if first else F, src=src); first = False
per_span(LIT, 'government_type', 'gov.mon.feudal', '', 'A voivode over the kenezes of the Vlach valleys', '沃伊沃德统领弗拉赫诸谷地之克内兹', cert=PR, src=SRC_L)
per_span(LIT, 'religion', 'rel.eastern_orthodoxy', 'official', 'Orthodox Christianity (the diploma\'s "schismatic" Vlachs)', '东正教（特许状所称“分裂派”之弗拉赫人）', cert=PR, src=SRC_L)
per_span(LIT, 'ethnic_group', 'eth.romanian', 'ruling', 'Litovoi and the Vlach (Romanian) kenezes', '利托沃伊与弗拉赫（罗马尼亚）克内兹', cert=PR, src=SRC_L)
per_span(LIT, 'ethnic_group', 'eth.romanian', 'predominant', 'Vlachs (Romanians)', '弗拉赫人（罗马尼亚人）', cert=PR, src=SRC_L)
per_span(LIT, 'language', 'lang.romanian', 'predominant', 'Old Romanian, unwritten in the period', '古罗马尼亚语，当时尚无书面', cert=PR, src=SRC_L)
ELECT = ('The prince (domn, voivode) elected by the boyars from the princely houses (os de domn) and confirmed by the Porte, governing with the boyar council',
         '君主（多姆、沃伊沃德）由大贵族自诸王族（王族血统）中推举，经高门确认，与大贵族会议共治')
for pid_, src in ((WAL, SRC_B), (MOL, SRC_B)):
    per_span(pid_, 'government_type', 'gov.mon.elective', '', *ELECT, src=src)
    per_span(pid_, 'religion', 'rel.eastern_orthodoxy', 'official', 'Orthodox Christianity; the metropolis of Ungro-Wallachia (1359) or of Moldavia (1401) under Constantinople',
             '东正教；隶于君士坦丁堡之匈牙利—瓦拉几亚都主教区（1359年）或摩尔达维亚都主教区（1401年）', src=src)
    per_span(pid_, 'ethnic_group', 'eth.romanian', 'ruling', 'The princely houses and the Romanian (Vlach) boyars, with Greek families from the 16th century', '诸王族与罗马尼亚（弗拉赫）大贵族，16世纪起兼有希腊世家', cert=PR, src=src)
    per_span(pid_, 'ethnic_group', 'eth.romanian', 'predominant' if pid_ == WAL else 'majority', 'Romanians (Vlachs)' + ('' if pid_ == WAL else ', with Ruthenians in the north and Tatars and others in the south'),
             '罗马尼亚人（弗拉赫人）' + ('' if pid_ == WAL else '，北部兼有鲁塞尼亚人，南部兼有鞑靼人等'), cert=PR, src=src)
    A(pid_, 'language', 'lang.church_slavonic', 'official', SPANS(pid_)[0][0], 1700, 'Church Slavonic of the chancery and the church, replaced by Romanian in the 17th century',
      '文书院与教会之教会斯拉夫语，17世纪为罗马尼亚语所取代', cert=PR, src=src)
    A(pid_, 'language', 'lang.romanian', 'official', 1640, SPANS(pid_)[0][1], 'Romanian in the printed law codes (Govora 1640, Moldavia 1646, Wallachia 1652) and then in the chancery',
      '罗马尼亚语用于印行之法典（戈沃拉1640年，摩尔达维亚1646年，瓦拉几亚1652年），继用于文书院', cert=PR, primary=F, src=src)
    per_span(pid_, 'language', 'lang.romanian', 'predominant' if pid_ == WAL else 'majority', 'Romanian', '罗马尼亚语', cert=PR, src=src)
# Transylvania
per_span(TRA, 'government_type', 'gov.mon.elective', '', 'An elective principality: the prince elected by the Diet of the three nations (the nobility, the Saxon towns and the Székelys) '
         'and confirmed by the sultan, with a princely council', '选举公国：亲王由三族议会（贵族、萨克森城镇与塞克勒人）推举，经苏丹确认，设亲王会议', src=SRC_T)
per_span(TRA, 'religion', 'rel.protestantism', 'official', 'The received religions of the Edict of Torda (1568): the Reformed, Lutheran and Unitarian churches with the Catholic; '
         'Reformed princes from Bocskai', '托尔达敕令（1568年）之认可宗教：归正宗、路德宗与一位论派，兼及天主教；鲍奇考伊以后之亲王奉归正宗', src=SRC_T)
per_span(TRA, 'religion', 'rel.catholicism', 'official', 'Catholic Christianity, one of the four received religions; the Báthory princes were Catholic', '天主教，四种认可宗教之一；巴托里家族诸亲王奉天主教', src=SRC_T)
per_span(TRA, 'religion', 'rel.eastern_orthodoxy', 'major', 'Orthodox Romanians, tolerated but not a received religion', '东正教之罗马尼亚人，受容忍而非认可宗教', cert=DI, src=SRC_T)
per_span(TRA, 'ethnic_group', 'eth.magyar', 'ruling', 'The Hungarian nobility and the princes, with the Székelys', '匈牙利贵族与诸亲王，兼及塞克勒人', src=SRC_T)
per_span(TRA, 'ethnic_group', 'eth.magyar', 'major', 'Hungarians and Székelys (52% in 1595 by one estimate; their share is disputed)', '匈牙利人与塞克勒人（据一估计1595年占52%；比例有争议）', cert=DI, src=SRC_T)
per_span(TRA, 'ethnic_group', 'eth.romanian', 'major', 'Romanians (28% in 1595 by one estimate, a majority by others)', '罗马尼亚人（据一估计1595年占28%，他说则为多数）', cert=DI, src=SRC_T)
per_span(TRA, 'ethnic_group', 'eth.german', 'minor', 'The Transylvanian Saxons (about 19% in 1595 by one estimate)', '特兰西瓦尼亚萨克森人（据一估计1595年约占19%）', cert=PR, src=SRC_T)
per_span(TRA, 'language', 'lang.latin', 'official', 'Latin of the chancery and diplomacy', '文书院与外交之拉丁语', src=SRC_T)
per_span(TRA, 'language', 'lang.hungarian', 'official', 'Hungarian, the language of the Diet and its laws', '匈牙利语，议会及其法律之语言', src=SRC_T)
CAPS = {
    WAL: [('place.curtea_de_arges', 1330, 1418, 'Curtea de Argeș', '阿尔杰什河畔库尔泰亚'), ('place.targoviste', 1418, 1659, 'Târgoviște', '特尔戈维什泰'),
          ('place.bucharest', 1659, 1716, 'Bucharest', '布加勒斯特')],
    MOL: [('place.siret', 1359, 1388, 'Siret (with Baia)', '锡雷特（兼及巴亚）'), ('place.suceava', 1388, 1564, 'Suceava', '苏恰瓦'), ('place.iasi', 1564, 1711, 'Iași', '雅西')],
    TRA: [('place.alba_iulia', 1570, 1602, 'Gyulafehérvár (Alba Iulia)', '久洛费海尔堡（阿尔巴尤利亚）'), ('place.alba_iulia', 1605, 1687, 'Gyulafehérvár (Alba Iulia)', '久洛费海尔堡（阿尔巴尤利亚）')]}
for pid_, caps in CAPS.items():
    for i, (pl, a_, b_, nen, nzh) in enumerate(caps):
        A(pid_, 'capital', pl, 'seat', a_, b_, nen, nzh, primary=T if i == 0 else F, cert=C if pid_ != MOL else PR, src={WAL: SRC, MOL: SRC, TRA: SRC_T}[pid_])

# vocabulary left unused (V12): Țara Litua's capital and the legacy Vlach rows
d.delete_term('places', 'place.campulung', reason='left unused: Țara Litua\'s legacy capital row replaced (its seat is unknown; Câmpulung, the early Wallachian seat c. 1310–1330, lies outside both spans)', source=W)
d.delete_term('ethnic_groups', 'eth.vlach', reason='left unused: the legacy rows of P00588, P00633 and P00646 replaced by eth.romanian (S272)', source=W)

# ------------------------------------------------------------------ 7. names, relations, personal unions
for pid_, typ, en, zh, s, e, nen, nzh, src in [
        (WAL, 'alternative', 'Țara Românească', '罗马尼亚之地', 1330, 1716, 'The Romanian name, "the Romanian Land"', '罗马尼亚语名称，意为“罗马尼亚人之地”', SRC),
        (WAL, 'alternative', 'Ungro-Wallachia', '匈牙利—瓦拉几亚', 1330, 1716, 'The style of the princes\' Slavonic charters and of the metropolis (Ungrovlahia)', '君主之斯拉夫文特许状与都主教区所用称号', SRC),
        (MOL, 'alternative', 'Țara Moldovei', '摩尔多瓦之地', 1359, 1711, 'The Romanian name', '罗马尼亚语名称', SRC),
        (MOL, 'alternative', 'Bogdania', '博格丹尼亚', 1359, 1711, 'After Bogdan I; Kara Boğdan in Ottoman usage', '依博格丹一世；奥斯曼称卡拉博格丹', SRC),
        (TRA, 'official', 'Principatus Transsilvaniae', '特兰西瓦尼亚公国（拉丁名）', 1570, 1602, 'The Latin name', '拉丁名', SRC_T),
        (TRA, 'official', 'Principatus Transsilvaniae', '特兰西瓦尼亚公国（拉丁名）', 1605, 1687, 'The Latin name', '拉丁名', SRC_T),
        (TRA, 'alternative', 'Erdélyi Fejedelemség', '埃尔代伊公国', 1570, 1602, 'The Hungarian name', '匈牙利语名称', SRC_T),
        (TRA, 'alternative', 'Erdélyi Fejedelemség', '埃尔代伊公国', 1605, 1687, 'The Hungarian name', '匈牙利语名称', SRC_T)]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)
REL = [((LIT, HUN, 'split_from'), dict(start='1277', certainty=DI, source=SRC_L, note_en='Litovoi refused tribute for the lands the king claimed', note_zh='利托沃伊就国王所索之地拒纳贡赋')),
       ((LIT, HUN, 'merged_into'), dict(start='1279', certainty=DI, source=SRC_L, note_en='Bărbat captured and made to accept Hungarian rule; the voivodeship continued under Hungarian suzerainty (nominal end 1330)',
                                         note_zh='伯尔巴特被俘而被迫接受匈牙利统治；沃伊沃德领地在匈牙利宗主权下延续（名义终止1330年）')),
       ((WAL, HUN, 'split_from'), dict(start='1330', certainty=C, source=SRC_B, note_en='Basarab I defeated Charles I at Posada', note_zh='巴萨拉布一世于波萨达败查理一世')),
       ((MOL, HUN, 'split_from'), dict(start='1359', certainty=C, source=SRC_B, note_en='Bogdan I deposed the king\'s voivode and held the land against Louis I', note_zh='博格丹一世废国王所派之沃伊沃德，并抵御路易一世')),
       ((MOL, PLC, 'vassal_of'), dict(start='1595', end='1618', certainty=PR, source=SRC_B, note_en='Polish suzerainty under the Movilești beside the Ottoman (Britannica 1601–1618; Ieremia Movilă\'s homage 1595)',
                                       note_zh='莫维勒家族时期兼受波兰宗主权（不列颠百科作1601—1618年；耶雷米亚·莫维勒1595年行臣礼）')),
       ((TRA, HUN, 'split_from'), dict(start='1570', certainty=C, source=SRC_T, note_en='The Treaty of Speyer separated the principality from the Habsburg Kingdom of Hungary', note_zh='施派尔条约使公国与哈布斯堡之匈牙利王国分立')),
       ((TRA, OTT, 'vassal_of'), dict(start='1570', end='1595', certainty=C, source=SRC_T, note_en='Tributary; princes confirmed by the sultan\'s ahdname', note_zh='纳贡；亲王经苏丹敕书确认')),
       ((TRA, HUN, 'vassal_of'), dict(start='1595', end='1602', certainty=PR, source=SRC_T, note_en='Habsburg suzerainty by the Treaty of Prague (1595), broken by Andrew Báthory (1599) and Sigismund (1601)',
                                       note_zh='依布拉格条约（1595年）受哈布斯堡宗主权，为巴托里·安德拉什（1599年）与日格蒙德（1601年）所断')),
       ((TRA, OTT, 'vassal_of'), dict(start='1605', end='1687', certainty=C, source=SRC_T, note_en='Tributary again from Bocskai\'s election; Kemény\'s renunciation (1661) did not hold', note_zh='自鲍奇考伊当选再为纳贡国；凯梅尼之弃宗主权（1661年）未能维持')),
       ((TRA, HUN, 'merged_into'), dict(start='1687', certainty=C, source=SRC_T, note_en='Sworn to Leopold I; attached to Habsburg-controlled Hungary under the emperor\'s governors (Diploma Leopoldinum 1690–1691)',
                                         note_zh='向利奥波德一世宣誓；在皇帝所派总督之下附属于哈布斯堡治下之匈牙利（利奥波德特许状1690—1691年）'))]
for args, kw in REL:
    d.add_relation(*args, **kw)
U1 = d.add_union('Poland and Transylvania under Stephen Báthory', '巴托里·斯特凡治下之波兰与特兰西瓦尼亚',
                 [(PLC, 1576, 1586, 'Stephen Báthory elected King of Poland (1575, crowned 1576)', '巴托里·斯特凡当选波兰国王（1575年，1576年加冕）'),
                  (TRA, 1576, 1586, 'He kept the princely title and governed through his brother Christopher and his nephew Sigismund', '其保有亲王称号，以其兄克里斯托夫与其侄日格蒙德施政')],
                 source=SRC, note_en='Stephen Báthory was King of Poland and Grand Duke of Lithuania and Prince of Transylvania until his death (12 December 1586); the realms kept their own institutions.',
                 note_zh='巴托里·斯特凡兼为波兰国王、立陶宛大公与特兰西瓦尼亚亲王，至其卒（1586年12月12日）；诸国各保其制。')
U2 = d.add_union('Wallachia, Transylvania and Moldavia under Michael the Brave', '勇敢的米哈伊治下之瓦拉几亚、特兰西瓦尼亚与摩尔达维亚',
                 [(WAL, 1599, 1600, 'Prince of Wallachia from 1593', '1593年起为瓦拉几亚君主'),
                  (TRA, 1599, 1600, 'Elected by the Estates after Șelimbăr (1599) as Rudolf II\'s lieutenant; driven out after Mirăslău (Sept 1600)', '谢林伯尔之战（1599年）后经等级会议推举为鲁道夫二世之代理人；米勒斯勒乌之战（1600年9月）后被逐'),
                  (MOL, 1600, 1600, 'Conquered in May 1600 and governed through lieutenants until the Polish restoration of Ieremia Movilă (Sept 1600)', '1600年5月征服，以代理人施政，至波兰复立耶雷米亚·莫维勒（1600年9月）')],
                 source=SRC_B, note_en='Michael the Brave styled himself "by the grace of God, ruler of Wallachia, Transylvania and Moldavia" (June – September 1600); the three principalities kept their own institutions.',
                 note_zh='勇敢的米哈伊自称“蒙神恩之瓦拉几亚、特兰西瓦尼亚与摩尔达维亚统治者”（1600年6—9月）；三公国各保其制。')
assert (U1, U2) == ('U0104', 'U0105'), (U1, U2)

# ------------------------------------------------------------------ 8. measures (§7b): one row per phase (areas in thousand km²)
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs_, p, py, pen, pzh, **kw):
    return M(a, ay, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, pen, pzh, **{**G, **kw})
PW, PM, PT = 'Principality of Wallachia', 'Principality of Moldavia', 'Principality of Transylvania'
MEAS = {
  LIT: [M(10, 1278, 'the Jiu and Olt valleys of northern Oltenia without Hațeg; estimate (no Cliopatria layer)', '奥尔特尼亚北部之日乌河与奥尔特河谷，不含哈采格；估计（Cliopatria无图层）',
          0.05, 1278, 'the voivodeship', '沃伊沃德领地')],
  WAL: [MG(74.35, 1350, PW, '1333–1362', 0.4, 1350, 'the first principality', '初建之公国'),
        MG(74.68, 1400, PW, '1395–1401', 0.45, 1400, 'with Dobruja', '兼有多布罗加'),
        MG(74.28, 1440, PW, '1422–1528', 0.5, 1440, 'the 15th century', '15世纪'),
        MG(74.28, 1500, PW, '1422–1528', 0.55, 1500, 'about 1500', '约1500年'),
        MG(74.33, 1560, PW, '1540–1599', 0.6, 1560, 'the 16th century', '16世纪'),
        MG(74.33, 1597, PW, '1540–1599', 0.55, 1597, 'the war years', '战争年间'),
        MG(74.33, 1620, PW, '1602–1690', 0.5, 1620, 'after the Long War', '长期战争之后'),
        MG(74.33, 1660, PW, '1602–1690', 0.65, 1660, 'the mid-17th century', '17世纪中叶'),
        MG(74.19, 1700, PW, '1696–1717', 0.7, 1700, 'about 1700', '约1700年')],
  MOL: [MG(97.98, 1420, PM, '1402–1430', 0.35, 1420, 'under Alexander the Good', '善人亚历山大时期'),
        MG(99.18, 1475, PM, '1468–1486', 0.45, 1475, 'under Stephen the Great', '斯特凡大公时期'),
        MG(82.07, 1520, PM, '1507–1528', 0.45, 1520, 'without Kilia and Cetatea Albă', '不含基利亚与白城'),
        MG(82.07, 1570, PM, '1540–1594', 0.5, 1570, 'without Tighina', '不含蒂吉纳'),
        MG(82.07, 1610, PM, '1602–1658', 0.45, 1610, 'the Movilă years', '莫维勒时期'),
        MG(82.07, 1640, PM, '1602–1658', 0.55, 1640, 'under Vasile Lupu', '瓦西里·卢普时期'),
        MG(81.19, 1680, PM, '1673–1695', 0.5, 1680, 'after the wars of the 1670s', '1670年代战争之后')],
  TRA: [MG(101.01, 1590, PT, '1572–1594', 0.67, 1595, '670,000 in 1595 (Kocsis, in enwiki)', '1595年67万（科奇什，见英文维基）', pc='probable'),
        MG(101.15, 1598, PT, '1595–1599', 0.6, 1600, 'war losses', '战争损失'),
        MG(111.72, 1625, PT, '1622–1661', 0.8, 1625, 'with Bethlen\'s Hungarian counties', '含拜特伦之匈牙利诸县'),
        MG(111.72, 1650, PT, '1622–1661', 0.95, 1650, 'near Molnár\'s 955,000 for 1660 (in enwiki)', '近于莫尔纳尔所估1660年之95.5万（见英文维基）'),
        MG(111.72, 1660, PT, '1622–1661', 0.955, 1660, 'Molnár\'s figure with the Partium (in enwiki), before the losses of 1657–1661 were counted', '莫尔纳尔含帕尔蒂乌姆之数（见英文维基），未计1657—1661年之损失', pc='probable'),
        MG(108.72, 1675, PT, '1673–1682', 0.8, 1675, 'after the devastation of 1657–1661', '1657—1661年残破之后')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = (LIT, WAL, MOL, TRA)
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 9. events (§4a): starts and ends, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Litovoi\'s refusal of tribute', '利托沃伊拒纳贡赋', 'evt.revolt', 1277, 1277, [(LIT, 'party', ST_), (HUN, 'party', '')],
     'Litovoi joined lands claimed by Ladislaus IV to his own and refused to pay tribute for them; the king sent an army against him.', '利托沃伊将拉斯洛四世所索之地并入己地并拒为之纳贡；国王遣军讨之。',
     dict(source=SRC_L, certainty=DI, start_precision=CI)),
    ('Death of Litovoi', '利托沃伊之死', 'evt.battle', 1279, 1279, [(LIT, 'affected', EN_), (HUN, 'party', '')],
     'Litovoi was killed fighting George, son of Simon; his brother Bărbat was captured, ransomed and made to accept Hungarian rule (grant of 8 January 1285).', '利托沃伊与西蒙之子久尔吉交战而死；其弟伯尔巴特被俘、赎回，被迫接受匈牙利统治（1285年1月8日之赐地文书）。',
     dict(source=SRC_L, certainty=DI, start_precision=CI)),
    ('Battle of Posada', '波萨达之战', 'evt.battle', 1330, 1330, [(WAL, 'party', ST_), (HUN, 'party', '')],
     'Basarab I ambushed Charles I of Hungary\'s army in a Carpathian pass (9–12 November 1330), ending the Hungarian overlordship.', '巴萨拉布一世于喀尔巴阡山隘伏击匈牙利查理一世之军（1330年11月9—12日），终结匈牙利宗主权。',
     dict(source=SRC_B, wikidata='Q1076246')),
    ('Bogdan I\'s rising in Moldavia', '博格丹一世于摩尔达维亚之起事', 'evt.revolt', 1359, 1359, [(MOL, 'party', ST_), (HUN, 'party', '')],
     'Bogdan of Maramureș crossed into Moldavia, deposed the king\'s voivode Balc and held the land against Louis I.', '马拉穆列什之博格丹越入摩尔达维亚，废国王所派之沃伊沃德巴尔克，并抵御路易一世。',
     dict(source=SRC_B, certainty=PR, start_precision=CI)),
    ('Moldavian tribute to the Ottomans (1456)', '摩尔达维亚向奥斯曼纳贡（1456年）', 'evt.treaty', 1456, 1456, [(MOL, 'party', PH_), (OTT, 'party', '')],
     'Peter Aaron agreed to pay tribute to Mehmed II (5 June 1456).', '彼得·阿龙同意向穆罕默德二世纳贡（1456年6月5日）。', dict(source=SRC_B)),
    ('Night attack at Târgoviște', '特尔戈维什泰夜袭', 'evt.battle', 1462, 1462, [(WAL, 'party', PH_), (OTT, 'party', '')],
     'Vlad III raided Mehmed II\'s camp (17 June 1462); the sultan installed Radu the Fair and Vlad fled to Hungary.', '弗拉德三世夜袭穆罕默德二世之营（1462年6月17日）；苏丹立美男子拉杜，弗拉德逃往匈牙利。',
     dict(source=SRC, wikidata='Q2022139')),
    ('Battle of Baia', '巴亚之战', 'evt.battle', 1467, 1467, [(MOL, 'party', ''), (HUN, 'party', '')],
     'Stephen the Great defeated Matthias Corvinus\'s invasion at Baia (15 December 1467).', '斯特凡大公于巴亚败马加什一世之入侵（1467年12月15日）。', dict(source=SRC, wikidata='Q2510875')),
    ('Battle of Vaslui', '瓦斯卢伊之战', 'evt.battle', 1475, 1475, [(MOL, 'party', ''), (OTT, 'party', ''), (WAL, 'party', '')],
     'Stephen the Great defeated the Ottoman army of Hadım Suleiman Pasha, with Wallachian troops on both sides (10 January 1475).', '斯特凡大公败哈德姆·苏莱曼帕夏之奥斯曼军，瓦拉几亚军分属两方（1475年1月10日）。',
     dict(source=SRC, wikidata='Q1073358')),
    ('Battle of Valea Albă', '瓦莱阿尔贝之战', 'evt.battle', 1476, 1476, [(MOL, 'party', ''), (OTT, 'party', '')],
     'Mehmed II defeated Stephen the Great at Războieni (26 July 1476) but failed to take Suceava and Neamț.', '穆罕默德二世于勒兹博耶尼败斯特凡大公（1476年7月26日），然未能取苏恰瓦与尼亚姆茨。',
     dict(source=SRC, wikidata='Q2533670')),
    ('Battle of the Cosmin Forest', '科斯明森林之战', 'evt.battle', 1497, 1497, [(MOL, 'party', ''), ('P02040', 'party', '')],
     'Stephen the Great routed the retreating army of John I Albert of Poland (26 October 1497).', '斯特凡大公击溃波兰扬一世·奥尔布拉赫特退却之军（1497年10月26日）。', dict(source=SRC, wikidata='Q946056')),
    ('Battle of Obertyn', '奥贝尔滕之战', 'evt.battle', 1531, 1531, [(MOL, 'party', ''), ('P02040', 'party', '')],
     'Jan Tarnowski defeated Peter Rareș in Pokuttya (22 August 1531).', '扬·塔尔诺夫斯基于波库蒂亚败彼得·拉雷什（1531年8月22日）。', dict(source=SRC, wikidata='Q280439')),
    ('Suleiman\'s Moldavian campaign (1538)', '苏莱曼之摩尔达维亚战役（1538年）', 'evt.invasion', 1538, 1538, [(MOL, 'affected', PH_), (OTT, 'party', '')],
     'Suleiman I invaded Moldavia, deposed Peter Rareș, installed Stephen Locust and annexed Tighina (Bender) and the Budjak.', '苏莱曼一世入侵摩尔达维亚，废彼得·拉雷什，立蝗虫斯特凡，并取蒂吉纳（本德尔）与布贾克。',
     dict(source=SRC_B)),
    ('Treaty of Speyer (1570)', '施派尔条约（1570年）', 'evt.treaty', 1570, 1570, [(TRA, 'party', ST_), (HUN, 'party', '')],
     'John Sigismund Zápolya gave up the title of King of Hungary to Maximilian II and became Prince of Transylvania (16 August 1570).', '扎波利亚·亚诺什·西吉斯蒙德将匈牙利国王称号让予马克西米利安二世，而为特兰西瓦尼亚亲王（1570年8月16日）。',
     dict(source=SRC_T, wikidata='Q836424')),
    ('Battle of Jiliște', '日利什泰之战', 'evt.battle', 1574, 1574, [(MOL, 'party', ''), (OTT, 'party', ''), (WAL, 'party', '')],
     'John the Terrible and his Cossacks were defeated by the Ottoman, Crimean and Wallachian army (June 1574); he was killed after his surrender.', '可怕的约翰及其哥萨克为奥斯曼、克里米亚与瓦拉几亚联军所败（1574年6月）；其降后被杀。',
     dict(source=SRC, wikidata='Q18543804')),
    ('Treaty of Prague (1595)', '布拉格条约（1595年）', 'evt.treaty', 1595, 1595, [(TRA, 'party', PH_), (HUN, 'party', '')],
     'Sigismund Báthory joined the Holy League and recognised Rudolf II\'s suzerainty, marrying Archduchess Maria Christina (28 January 1595).', '巴托里·日格蒙德加入神圣同盟并承认鲁道夫二世之宗主权，娶女大公玛丽亚·克里斯蒂娜（1595年1月28日）。',
     dict(source=SRC_T)),
    ('Battle of Călugăreni', '克卢格雷尼之战', 'evt.battle', 1595, 1595, [(WAL, 'party', ''), (OTT, 'party', '')],
     'Michael the Brave checked Sinan Pasha\'s army south of Bucharest (23 August 1595).', '勇敢的米哈伊于布加勒斯特以南阻击锡南帕夏之军（1595年8月23日）。', dict(source=SRC, wikidata='Q2540658')),
    ('Battle of Giurgiu (1595)', '久尔久之战（1595年）', 'evt.battle', 1595, 1595, [(WAL, 'party', ''), (TRA, 'party', ''), (OTT, 'party', '')],
     'Sigismund Báthory and Michael the Brave destroyed Sinan Pasha\'s rearguard at the Danube bridge (27–30 October 1595).', '巴托里·日格蒙德与勇敢的米哈伊于多瑙河桥头歼锡南帕夏之后卫（1595年10月27—30日）。',
     dict(source=SRC, wikidata='Q12723161')),
    ('Battle of Șelimbăr', '谢林伯尔之战', 'evt.battle', 1599, 1599, [(WAL, 'party', ''), (TRA, 'party', '')],
     'Michael the Brave defeated Andrew Báthory near Hermannstadt (18 October 1599) and took Transylvania.', '勇敢的米哈伊于赫尔曼施塔特附近败巴托里·安德拉什（1599年10月18日）并取特兰西瓦尼亚。',
     dict(source=SRC, wikidata='Q592069')),
    ('Battle of Mirăslău', '米勒斯勒乌之战', 'evt.battle', 1600, 1600, [(WAL, 'party', ''), (TRA, 'affected', '')],
     'The Hungarian nobility and Giorgio Basta defeated Michael the Brave (18 September 1600), ending his rule in Transylvania.', '匈牙利贵族与乔治·巴斯塔败勇敢的米哈伊（1600年9月18日），终结其在特兰西瓦尼亚之统治。',
     dict(source=SRC, wikidata='Q722205')),
    ('Battle of Guruslău', '古鲁斯勒乌之战', 'evt.battle', 1601, 1601, [(TRA, 'party', ''), (WAL, 'party', '')],
     'Basta and Michael the Brave defeated Sigismund Báthory at Goroszló (3 August 1601); Basta had Michael murdered on 9 August.', '巴斯塔与勇敢的米哈伊于戈罗斯洛败巴托里·日格蒙德（1601年8月3日）；8月9日巴斯塔使人杀米哈伊。',
     dict(source=SRC, wikidata='Q3565441')),
    ('Bocskai uprising', '鲍奇考伊起义', 'evt.revolt', 1604, 1606, [(TRA, 'party', ST_), (HUN, 'party', '')],
     'Stephen Bocskai\'s hajdús drove Basta out of Upper Hungary and Transylvania; the estates elected him prince (21 February 1605).', '鲍奇考伊·伊什特万之豪伊杜兵将巴斯塔逐出上匈牙利与特兰西瓦尼亚；等级会议推举其为亲王（1605年2月21日）。',
     dict(source=SRC_T, wikidata='Q13538490')),
    ('Treaty of Vienna (1606)', '维也纳条约（1606年）', 'evt.treaty', 1606, 1606, [(TRA, 'party', ''), (HUN, 'party', '')],
     'Rudolf II recognised Bocskai as Prince of Transylvania with four Hungarian counties and the right of the Transylvanians to elect their princes (23 June 1606).', '鲁道夫二世承认鲍奇考伊为特兰西瓦尼亚亲王，兼领匈牙利四县，并承认特兰西瓦尼亚人自选亲王之权（1606年6月23日）。',
     dict(source=SRC_T, wikidata='Q685415')),
    ('Peace of Zsitvatorok', '日特瓦托罗克和约', 'evt.treaty', 1606, 1606, [(TRA, 'affected', ''), (OTT, 'party', ''), (HUN, 'party', '')],
     'The peace that ended the Long Turkish War (11 November 1606).', '结束长期战争之和约（1606年11月11日）。', dict(source=SRC, wikidata='Q695212')),
    ('Battle of Cecora (1620)', '切措拉之战（1620年）', 'evt.battle', 1620, 1620, [(MOL, 'party', ''), (PLC, 'party', ''), (OTT, 'party', '')],
     'The Ottomans destroyed Żółkiewski\'s Polish army, which Gaspar Graziani had joined, on the Prut (September–October 1620).', '奥斯曼于普鲁特河畔歼灭若乌凯夫斯基之波兰军，加斯帕尔·格拉齐亚尼曾附之（1620年9—10月）。',
     dict(source=SRC, wikidata='Q650411')),
    ('Battle of Khotyn (1621)', '霍京之战（1621年）', 'evt.battle', 1621, 1621, [(MOL, 'affected', ''), (PLC, 'party', ''), (OTT, 'party', '')],
     'The Polish and Cossack army held Khotyn against Osman II (2 September – 9 October 1621); the peace left Moldavia to the Ottomans.', '波兰与哥萨克军守霍京以抗奥斯曼二世（1621年9月2日—10月9日）；和约以摩尔达维亚归奥斯曼。',
     dict(source=SRC, wikidata='Q860981')),
    ('Peace of Nikolsburg', '尼科尔斯堡和约', 'evt.treaty', 1621, 1621, [(TRA, 'party', ''), (HUN, 'party', '')],
     'Gabriel Bethlen gave up the Hungarian royal title for seven Hungarian counties for life and the Silesian duchies of Opole and Racibórz (31 December 1621).', '拜特伦·加博尔弃匈牙利国王称号，换取终身领有匈牙利七县及西里西亚之奥波莱与拉齐布日公国（1621年12月31日）。',
     dict(source=SRC, wikidata='Q262522')),
    ('Peace of Linz (1645)', '林茨和约（1645年）', 'evt.treaty', 1645, 1645, [(TRA, 'party', ''), (HUN, 'party', '')],
     'George I Rákóczi made peace with Ferdinand III after joining Sweden in the Thirty Years\' War, confirming the Protestants\' liberties and gaining counties for life (16 September 1645).',
     '拉科齐·久尔吉一世于三十年战争中附瑞典后与斐迪南三世媾和，确认新教徒之自由并终身领有诸县（1645年9月16日）。', dict(source=SRC_T)),
    ('Battle of Finta', '芬塔之战', 'evt.battle', 1653, 1653, [(WAL, 'party', ''), (MOL, 'party', '')],
     'Matei Basarab defeated Vasile Lupu\'s Moldavian, Cossack and Tatar army (27 May 1653).', '马泰·巴萨拉布败瓦西里·卢普之摩尔达维亚、哥萨克与鞑靼联军（1653年5月27日）。', dict(source=SRC, wikidata='Q2576318')),
    ('George II Rákóczi\'s invasion of Poland', '拉科齐·久尔吉二世入侵波兰', 'evt.invasion', 1657, 1657, [(TRA, 'party', PH_), (PLC, 'party', '')],
     'George II Rákóczi invaded Poland as Sweden\'s ally against the Porte\'s wishes; his army was captured by the Tatars and the Porte deposed him (1657).', '拉科齐·久尔吉二世违高门之意，作为瑞典盟友入侵波兰；其军为鞑靼所俘，高门废之（1657年）。',
     dict(source=SRC_T)),
    ('Peace of Vasvár', '沃什瓦尔和约', 'evt.treaty', 1664, 1664, [(TRA, 'affected', ''), (HUN, 'party', ''), (OTT, 'party', '')],
     'The Habsburg–Ottoman peace after Saint Gotthard (10 August 1664) left Várad to the Ottomans and recognised Apafi.', '圣哥达之战后之哈布斯堡—奥斯曼和约（1664年8月10日）以瓦拉德归奥斯曼并承认阿保菲。', dict(source=SRC, wikidata='Q681401')),
    ('Pact of Balázsfalva', '巴拉日法尔瓦协定', 'evt.treaty', 1687, 1687, [(TRA, 'affected', EN_), (HUN, 'party', '')],
     'Under the imperial army, Michael Apafi swore the principality to Leopold I and accepted imperial garrisons (27 October 1687), applying Haller\'s diploma of 1686.',
     '在帝国军之下，阿保菲·米哈伊使公国向利奥波德一世宣誓并接受帝国驻军（1687年10月27日），施行1686年之哈勒尔特许状。', dict(source=SRC_T)),
    ('Treaty of Lutsk', '卢茨克条约', 'evt.treaty', 1711, 1711, [(MOL, 'party', ''), ('P00600', 'party', '')],
     'Dimitrie Cantemir allied Moldavia with Peter I against the Porte (13 April 1711).', '迪米特里·坎特米尔使摩尔达维亚与彼得一世结盟以抗高门（1711年4月13日）。', dict(source=SRC, wikidata='Q4270060')),
    ('Pruth River campaign', '普鲁特河战役', 'evt.war', 1711, 1711, [(MOL, 'party', EN_), ('P00600', 'party', ''), (OTT, 'party', '')],
     'The Ottomans surrounded Peter I and Cantemir at Stănilești (July 1711); Cantemir fled to Russia and the Porte appointed Nicholas Mavrocordatos.', '奥斯曼于斯特内列什蒂围困彼得一世与坎特米尔（1711年7月）；坎特米尔逃往俄国，高门任命尼古拉·马夫罗科达托斯。',
     dict(source=SRC, wikidata='Q846708')),
    ('Execution of the Brâncoveanu family', '布伦科维亚努家族之处决', 'evt.succession', 1714, 1714, [(WAL, 'affected', '')],
     'Constantin Brâncoveanu, deposed by the Porte, was executed in Constantinople with his four sons (15 August 1714).', '为高门所废之康斯坦丁·布伦科维亚努与其四子于君士坦丁堡被处死（1714年8月15日）。', dict(source=SRC)),
    ('First Phanariot appointment in Wallachia', '瓦拉几亚首次任命法纳尔人君主', 'evt.succession', 1716, 1716, [(WAL, 'affected', EN_), (OTT, 'party', '')],
     'The Porte deposed Ștefan Cantacuzino and appointed Nicholas Mavrocordatos prince of Wallachia (January 1716).', '高门废斯特凡·坎塔库济诺而任命尼古拉·马夫罗科达托斯为瓦拉几亚君主（1716年1月）。', dict(source=SRC_B))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop('source', W), **kw))
for eid, pid_, role, mk, nen, nzh, src in [
        ('E03439', WAL, 'party', '', 'Mircea the Elder fought with the crusaders', '老米尔恰随十字军参战', SRC),
        ('E05398', WAL, 'party', '', 'Vlad II Dracul and his son Mircea joined the crusade', '弗拉德二世·德古拉与其子米尔恰参加十字军', SRC),
        ('E03441', WAL, 'party', '', 'A Wallachian contingent under Mircea II fought at Varna', '米尔恰二世率瓦拉几亚分队参加瓦尔纳之战', SRC),
        ('E04242', WAL, 'party', '', 'Michael the Brave rose against the Porte (1594)', '勇敢的米哈伊起兵反高门（1594年）', SRC),
        ('E04242', MOL, 'party', '', 'Aaron the Tyrant joined the Holy League (1594); Moldavia changed sides with its princes', '暴君阿龙加入神圣同盟（1594年）；摩尔达维亚随其君主屡易阵营', SRC),
        ('E04242', TRA, 'party', PH_, 'Sigismund Báthory joined the Holy League (1595)', '巴托里·日格蒙德加入神圣同盟（1595年）', SRC_T),
        ('E04047', TRA, 'party', '', 'Gabriel Bethlen and George I Rákóczi fought the Habsburgs (1619–1626, 1644–1645)', '拜特伦·加博尔与拉科齐·久尔吉一世与哈布斯堡作战（1619—1626年，1644—1645年）', SRC_T),
        ('E04049', TRA, 'party', '', 'Transylvania was included as Sweden\'s ally', '特兰西瓦尼亚作为瑞典盟友被纳入', SRC_T),
        ('E04175', MOL, 'party', '', 'Ștefan Petriceicu went over to the Poles during the battle', '斯特凡·佩特里切伊库于战中倒向波兰', SRC),
        ('E04175', WAL, 'party', '', 'Grigore Ghica went over to the Poles during the battle', '格里戈雷·吉卡于战中倒向波兰', SRC),
        ('E03446', WAL, 'party', '', 'Șerban Cantacuzino\'s Wallachians served in the Ottoman camp', '谢尔班·坎塔库济诺之瓦拉几亚军于奥斯曼营中效力', SRC),
        ('E03446', MOL, 'party', '', 'Gheorghe Duca\'s Moldavians served in the Ottoman army', '格奥尔基·杜卡之摩尔达维亚军于奥斯曼军中效力', SRC),
        ('E03446', TRA, 'party', '', 'Apafi\'s Transylvanians guarded the Ottoman bridges', '阿保菲之特兰西瓦尼亚军为奥斯曼守桥', SRC_T)]:
    d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=src)

# ------------------------------------------------------------------ 10. flags (§7c, strict): none recorded (notes/scripts/s272_flag_check.py)

# ------------------------------------------------------------------ 11. administrations (W10): gaps and the years after the ends
AD = []
for kw in [
        dict(name_en='Habsburg Transylvania during the Long War (1602–1605)', name_zh='长期战争中之哈布斯堡特兰西瓦尼亚（1602—1605年）', type='military_occupation', start=1602, end=1605,
             admin_polity_ids=f'{AUS};{HUN}', native_polity_id=TRA, present_day_codes='ROU', certainty=C, source=SRC_T,
             note_en='Giorgio Basta\'s military government and the imperial commissioners after Sigismund Báthory\'s abdication (26 July 1602), with Moses Székely\'s rising (1603) and Radu Șerban\'s intervention, until Bocskai\'s election (21 February 1605; D4 a).',
             note_zh='巴托里·日格蒙德退位（1602年7月26日）后乔治·巴斯塔之军政与帝国专员之治，间有塞凯伊·莫伊塞之起事（1603年）与拉杜·谢尔班之干预，至鲍奇考伊当选（1605年2月21日；D4 a）。'),
        dict(name_en='Habsburg Transylvania (1687–1867)', name_zh='哈布斯堡之特兰西瓦尼亚（1687—1867年）', type='colony', start=1687, end=1867, admin_polity_ids=f'{AUS};{HUN}', native_polity_id=TRA,
             present_day_codes='ROU', certainty=C, source=SRC_T,
             note_en='The principality under the emperor\'s governors and the Gubernium (Diploma Leopoldinum, 1690–1691), a grand principality from 1765, until its union with Hungary (1867); Rákóczi\'s rule of 1704–1711 recorded.',
             note_zh='皇帝所派总督与总督府治下之公国（利奥波德特许状，1690—1691年），1765年起为大公国，至与匈牙利合并（1867年）；1704—1711年拉科齐之治另行记录。'),
        dict(name_en='Phanariot Wallachia (1716–1859)', name_zh='法纳尔人治下之瓦拉几亚（1716—1859年）', type='client_state', start=1716, end=1859, admin_polity_ids=OTT, native_polity_id=WAL,
             present_day_codes='ROU', certainty=C, source=SRC_B,
             note_en='Princes appointed by the Porte from the Phanariot families (to 1821) and then native princes under Ottoman suzerainty and the Russian protectorate (1829–1856), with the Habsburg (1716–1718, 1789–1791) and Russian occupations, until the double election of Cuza (1859).',
             note_zh='高门自法纳尔世家任命之君主（至1821年），继为奥斯曼宗主权与俄国保护（1829—1856年）下之本地君主，间有哈布斯堡（1716—1718、1789—1791年）与俄国之占领，至库扎之双重当选（1859年）。'),
        dict(name_en='Phanariot Moldavia (1711–1859)', name_zh='法纳尔人治下之摩尔达维亚（1711—1859年）', type='client_state', start=1711, end=1859, admin_polity_ids=OTT, native_polity_id=MOL,
             present_day_codes='ROU;MDA', certainty=C, source=SRC_B,
             note_en='Princes appointed by the Porte from the Phanariot families (to 1821), then native princes under Ottoman suzerainty and the Russian protectorate, with the Russian occupations, until Cuza\'s election (1859).',
             note_zh='高门自法纳尔世家任命之君主（至1821年），继为奥斯曼宗主权与俄国保护下之本地君主，间有俄国之占领，至库扎当选（1859年）。'),
        dict(name_en='Habsburg Oltenia (1718–1739)', name_zh='哈布斯堡之奥尔特尼亚（1718—1739年）', type='colony', start=1718, end=1739, admin_polity_ids=AUS, native_polity_id=WAL,
             present_day_codes='ROU', certainty=C, source=SRC, note_en='Western Wallachia, ceded at Passarowitz and governed from Craiova as the Banat of Craiova, until the Treaty of Belgrade.',
             note_zh='依帕萨罗维茨条约割让之瓦拉几亚西部，以克拉约瓦为治所之克拉约瓦巴纳特，至贝尔格莱德条约。'),
        dict(name_en='Ottoman rayas of Turnu, Giurgiu and Brăila (1417–1829)', name_zh='奥斯曼之图尔努、久尔久与布勒伊拉直辖地（1417—1829年）', type='colony', start=1417, end=1829, admin_polity_ids=OTT, native_polity_id=WAL,
             present_day_codes='ROU', certainty=PR, source=SRC, note_en='Danube fortresses held directly by the Ottomans (Turnu 1417, Giurgiu 1420, Brăila 1538–1540) until the Treaty of Adrianople returned them.',
             note_zh='奥斯曼直辖之多瑙河要塞（图尔努1417年，久尔久1420年，布勒伊拉1538—1540年），至阿德里安堡条约归还。'),
        dict(name_en='Ottoman Budjak and the rayas of Kilia, Akkerman, Bender and Khotyn (1484–1812)', name_zh='奥斯曼之布贾克与基利亚、阿克尔曼、本德尔、霍京直辖地（1484—1812年）', type='colony', start=1484, end=1812,
             admin_polity_ids=OTT, native_polity_id=MOL, present_day_codes='MDA;UKR', certainty=C, source=SRC,
             note_en='Kilia and Akkerman (Cetatea Albă) taken in 1484, Bender and the Budjak in 1538, Khotyn in 1712–1713, with the Nogai of the Budjak, until the cession of Bessarabia to Russia (1812).',
             note_zh='1484年取基利亚与阿克尔曼（白城），1538年取本德尔与布贾克，1712—1713年取霍京，兼及布贾克之诺盖人，至比萨拉比亚割予俄国（1812年）。'),
        dict(name_en='Bukovina (1775–1918)', name_zh='布科维纳（1775—1918年）', type='colony', start=1775, end=1918, admin_polity_ids=f'{AUS};P01028', native_polity_id=MOL,
             present_day_codes='ROU;UKR', certainty=C, source=SRC, note_en='Northern Moldavia ceded by the Porte to the Habsburgs (1775), a crownland from 1849, until 1918.', note_zh='高门割予哈布斯堡之摩尔达维亚北部（1775年），1849年起为王领，至1918年。'),
        dict(name_en='Bessarabia Governorate (1812–1917)', name_zh='比萨拉比亚省（1812—1917年）', type='colony', start=1812, end=1917, admin_polity_ids=RUS, native_polity_id=MOL,
             present_day_codes='MDA;UKR', certainty=C, source=SRC, note_en='Eastern Moldavia between the Prut and the Dniester, ceded to Russia by the Treaty of Bucharest (1812), until 1917 (southern Bessarabia Moldavian 1856–1878).',
             note_zh='普鲁特河与德涅斯特河之间之摩尔达维亚东部，依布加勒斯特条约割予俄国（1812年），至1917年（南比萨拉比亚1856—1878年归摩尔达维亚）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 12. records (exclusions.csv)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Vlach voivodeships and kenezates under Hungarian suzerainty (Seneslau, Farcaș, John; Bărbat and Thocomerius; c. 1247–1330)', '匈牙利宗主权下之弗拉赫沃伊沃德领地与克内兹领（塞内斯劳、法尔卡什、约翰；伯尔巴特与托科梅留斯；约1247—1330年）',
         1247, 1330, CI, '', 'i5_v3', WAL, SRC_L,
         'Tested (S272, D1 b): the kenezates of Farcaș and John and Seneslau\'s voivodeship in the Hospitaller diploma (1247), and Țara Litua after Bărbat\'s '
         'submission (c. 1279; under Thocomerius to c. 1310) held land under the Hungarian kings, who taxed it; Basarab I was the king\'s voivode until he broke '
         'with Charles I (c. 1325–1330). No war or treaty of their own is recorded (I5 V3); Litovoi\'s war of c. 1277–1279 is P00588, whose nominal end (1330) '
         'covers the later voivodes.',
         '已检验（S272，D1 b）：医院骑士团特许状（1247年）所载法尔卡什与约翰之克内兹领及塞内斯劳之沃伊沃德领地，以及伯尔巴特臣服后之利图亚（约1279年；至约1310年为托科梅留斯）'
         '在匈牙利国王之下据地，国王对其课税；巴萨拉布一世为国王之沃伊沃德，至其与查理一世决裂（约1325—1330年）。未见其自行之战争或条约（I5 V3）；利托沃伊约1277—1279年之战即P00588，'
         '其名义终止（1330年）涵盖其后之沃伊沃德。'),
        ('Moldavian march under Dragoș, Sas and Balc (c. 1347–1359)', '德拉戈什、萨斯与巴尔克治下之摩尔达维亚边区（约1347—1359年）', 1347, 1359, CI, CI, 'i1', HUN, SRC_B,
         'Tested (S272): Dragoș of Maramureș was sent by Louis I of Hungary to set up a march against the Golden Horde; he, his son Sas and grandson Balc held it as '
         'the king\'s voivodes until Bogdan I deposed Balc (I1; the nominal start of P00646).',
         '已检验（S272）：马拉穆列什之德拉戈什受匈牙利路易一世派遣，设边区以御金帐汗国；其与其子萨斯、其孙巴尔克以国王之沃伊沃德据之，至博格丹一世废巴尔克（I1；P00646之名义起始）。'),
        ('Moses Székely\'s principality (1603)', '塞凯伊·莫伊塞之公国（1603年）', 1603, 1603, '', '', 'i3', TRA, SRC_T,
         'Tested (S272, D4 a): backed by the Pasha of Temesvár and given the sultan\'s ahdname, Moses Székely was proclaimed prince by a diet in his camp (9 May 1603) '
         'and was killed at Brassó fighting Radu Șerban (17 July 1603): about two months (I3).',
         '已检验（S272，D4 a）：得蒂米什瓦拉帕夏之助并获苏丹敕书，塞凯伊·莫伊塞于营中议会被拥为亲王（1603年5月9日），与拉杜·谢尔班战于布拉索夫而死（1603年7月17日）：约两月（I3）。'),
        ('Imre Thököly\'s principality of Transylvania (1690)', '特克伊·伊姆雷之特兰西瓦尼亚公国（1690年）', 1690, 1690, '', '', 'i3', TRA, SRC_T,
         'Tested (S272): after Apafi I\'s death the Porte named Thököly prince; he won at Zernest (11 August 1690) and was elected at Keresztényszigeti, but the '
         'imperial army drove him out by October 1690 (I3; an outsider named by the overlord also fails V1).',
         '已检验（S272）：阿保菲一世卒后高门任命特克伊为亲王；其胜于泽尔内什特（1690年8月11日）并于凯雷斯泰尼西盖特当选，然帝国军于1690年10月前将其逐出（I3；宗主任命外人亦不符V1）。'),
        ('Francis II Rákóczi\'s Transylvania (1704–1711)', '拉科齐·费伦茨二世之特兰西瓦尼亚（1704—1711年）', 1704, 1711, '', '', 'i5_v3', CONF, SRC_T,
         'Tested (S272, D3 a): the Diet of Gyulafehérvár elected Rákóczi prince (8 July 1704) and installed him at Marosvásárhely (1707) while imperial garrisons '
         'held the towns; Transylvania fought and negotiated as part of his Confederated Estates of Hungary (P02059), whose ruling prince he was (I5 V3).',
         '已检验（S272，D3 a）：久洛费海尔堡议会推举拉科齐为亲王（1704年7月8日），并于马罗什瓦萨尔海伊就位（1707年），而帝国驻军据守诸城；特兰西瓦尼亚作为其匈牙利联合等级（P02059）之一部作战与交涉，'
         '拉科齐即其执政亲王（I5 V3）。')]:
    kw = dict(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome, source=src, reason_en=ren, reason_zh=rzh)
    if rel:
        kw['related_polity_id'] = rel
    XS.append(d.add_exclusion(**kw))

# ------------------------------------------------------------------ 13. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, q, nen, nzh in [
        (WAL, PW, 'Q171393', 'Snapshots 1314–1717 and later (74.1 to 74.7 thousand km²; date_check: from 1314, before the start in 1330)', '快照1314—1717年及以后（7.41万至7.47万平方公里；date_check：始于1314年，早于1330年之起始）'),
        (MOL, PM, 'Q10957559', 'Snapshots 1363–1768 (81.2 to 102.0 thousand km²; 1600–1601 drawn with Michael the Brave\'s lands, 256.7)', '快照1363—1768年（8.12万至10.20万平方公里；1600—1601年连同勇敢的米哈伊之地绘出，25.67万）'),
        (TRA, PT, 'Q655621', 'Snapshots 1572–1695 (84.7 to 111.7 thousand km²; drawn through the gap of 1602–1605; date_check: 1688–1695 after the end in 1687)',
         '快照1572—1695年（8.47万至11.17万平方公里；1602—1605年之中断期间亦绘出；date_check：1687年终止后之1688—1695年）')]:
    d.set_crosswalk(pid_, name, relation='same', wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 14. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Republic of Venice 1205–1508 (no. 21: A B A B A B); Western Qin (no. 6: C C C C C C, a typical small state).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
AGR = g('C', 'Pastoral and agrarian economy with transit trade.', '牧农经济兼有过境贸易。')
TRIB = g('D', 'A heavy and rising Ottoman tribute and purchase of the throne.', '奥斯曼贡赋沉重且日增，王位须买。')
TURN = g('D', 'Princes raised and deposed at the Porte in quick succession.', '君主由高门频繁立废。')
BOY = g('C', 'A prince with the boyar council, the throne contested among the houses.', '君主与大贵族会议共治，诸王族争位。')
SMW = g('C', 'Wars of a tributary principality.', '纳贡公国之战事。')
ELE = g('B', 'An elective prince with a working Diet of the three nations.', '选举亲王与运作之三族议会。')
TOL = g('B', 'Legal toleration of four received religions.', '四种认可宗教之法定宽容。')
WAR = g('D', 'Devastation by war and invasion.', '战争与入侵之残破。')
RT = {
  LIT: [CC(g('C', 'Pastoral economy of the valleys; half the royal revenue went to the Hospitallers.', '谷地畜牧经济；王室收入之半归医院骑士团。'),
           g('D', 'Defeated; the voivode killed and his brother captured.', '战败；沃伊沃德战死，其弟被俘。'), OC, NT, g('C', 'A voivode over the kenezes.', '沃伊沃德统领诸克内兹。'), ORD)],
  WAL: [CC(AGR, g('B', 'Defeated the Hungarian royal army at Posada.', '于波萨达败匈牙利王军。'), g('C', 'The first metropolis and princely church at Curtea de Argeș.', '首个都主教区与阿尔杰什河畔库尔泰亚之王室教堂。'), NT, BOY, ORD),
        CC(AGR, g('B', 'Rovine and the defence of Dobruja against Bayezid I.', '罗维内之战与抵御巴耶济德一世保卫多布罗加。'), g('C', 'Cozia and the monasteries of Mircea\'s age.', '科齐亚及米尔恰时代之修道院。'), NT, BOY, ORD),
        CC(AGR, SMW, OC, NT, g('D', 'Civil war between the Drăculești and the Dănești.', '德古拉支与达内什蒂支之内战。'), ORD),
        CC(AGR, SMW, g('B', 'Neagoe\'s Teachings and the monastery of Curtea de Argeș.', '内亚戈埃之《训诫》与阿尔杰什河畔库尔泰亚修道院。'), g('B', 'The first printing press of the Romanian lands (1508).', '罗马尼亚诸地首部印刷机（1508年）。'), BOY, ORD),
        CC(TRIB, SMW, OC, NT, TURN, ORD),
        CC(g('D', 'War devastation and the cost of the Long War.', '长期战争之残破与耗费。'), g('A', 'Victories over the Ottomans and conquest of two principalities.', '屡胜奥斯曼并征服两公国。'), OC, NT, BOY,
           g('D', 'Peasants bound to the land by Michael\'s decree.', '米哈伊之令使农民附着于土地。')),
        CC(TRIB, SMW, OC, NT, TURN, ORD),
        CC(AGR, SMW, g('B', 'Printing presses, the law code of 1652 and the Cantacuzino Bible.', '印刷所、1652年法典与坎塔库济诺《圣经》。'), NT, BOY, ORD),
        CC(g('B', 'A wealthy court and revenue under a long stable reign.', '长期稳定之治下宫廷富裕、财政充盈。'), SMW, g('A', 'The Brâncovenesc style, Hurezi and presses in four languages.', '布伦科维亚努风格、霍雷祖与四种文字之印刷。'), NT, BOY, ORD)],
  MOL: [CC(g('B', 'The Lviv–Black Sea trade road through Kilia and Cetatea Albă.', '经基利亚与白城之利沃夫—黑海商路。'), SMW, OC, NT, BOY, ORD),
        CC(g('B', 'Black Sea trade until the loss of the ports (1484).', '黑海贸易，至失港口（1484年）。'), g('A', 'Victories over the Hungarians, Ottomans and Poles.', '屡胜匈牙利、奥斯曼与波兰。'), g('B', 'Putna, Voroneț and Stephen\'s churches.', '普特纳、沃罗内茨与斯特凡之诸教堂。'), NT,
           g('B', 'A strong prince over the boyars for 47 years.', '强势君主统御大贵族四十七年。'), ORD),
        CC(AGR, SMW, g('A', 'The painted churches of Bukovina.', '布科维纳之彩绘教堂。'), NT, BOY, ORD),
        CC(TRIB, SMW, OC, NT, TURN, ORD),
        CC(TRIB, g('D', 'A battleground of Poles, Ottomans and Wallachians.', '波兰、奥斯曼与瓦拉几亚人之战场。'), g('B', 'Sucevița and the Movilă foundations.', '苏切维察与莫维勒家族之建置。'), NT, TURN, ORD),
        CC(AGR, SMW, g('B', 'The Three Hierarchs, the printing press and the code of 1646.', '三圣徒教堂、印刷所与1646年法典。'), NT, BOY, ORD),
        CC(g('D', 'Tatar raids and the wars of the Holy League.', '鞑靼侵掠与神圣同盟战争。'), g('D', 'Invaded by Cossacks, Poles and Tatars.', '为哥萨克、波兰与鞑靼所侵。'), g('B', 'The chronicles of Costin and Cantemir\'s scholarship.', '科斯廷之编年史与坎特米尔之学术。'), NT, TURN,
           g('D', 'Depopulation by war and flight.', '战争与逃亡致人口减少。'))],
  TRA: [CC(AGR, g('B', 'Held its ground between the Habsburgs and the Porte.', '于哈布斯堡与高门之间自守。'), g('B', 'Báthory\'s Jesuit college at Kolozsvár (1581).', '巴托里于科洛日堡之耶稣会学院（1581年）。'), NT, ELE, TOL),
        CC(g('D', 'The Long War devastated the land.', '长期战争使其地残破。'), g('C', 'Giurgiu, then defeats and occupation.', '久尔久之胜，继以败绩与占领。'), OC, NT, g('D', 'Abdications, rival princes and foreign rule.', '屡次退位、对立亲王与外国统治。'), WAR),
        CC(g('B', 'Bethlen\'s mercantilist monopolies and mines.', '拜特伦之重商专卖与矿业。'), g('B', 'Bethlen\'s campaigns against the Habsburgs.', '拜特伦对哈布斯堡之诸役。'), g('B', 'The Bethlen college and court at Gyulafehérvár.', '久洛费海尔堡之拜特伦学院与宫廷。'), NT, ELE, TOL),
        CC(g('B', 'Rákóczi estates and a sound treasury.', '拉科齐家族之庄园与健全财政。'), g('B', 'Successful war in the Swedish alliance (1644–1645).', '附瑞典之战获胜（1644—1645年）。'), g('B', 'Protestant schools and printing under the Rákóczis.', '拉科齐家族治下之新教学校与印刷。'), NT, ELE, TOL),
        CC(g('D', 'Tribute increased and the land plundered.', '贡赋增加，土地遭劫。'), g('D', 'The army lost in Poland and Várad lost (1660).', '军队失于波兰，失瓦拉德（1660年）。'), OC, NT, g('D', 'Rival princes deposed and installed by the Porte.', '对立亲王由高门废立。'), WAR),
        CC(AGR, SMW, OC, NT, g('C', 'A weak prince balancing between Vienna and the Porte.', '弱势亲王周旋于维也纳与高门之间。'), ORD)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
SRC_P = {LIT: SRC_L, WAL: SRC_B, MOL: SRC_B, TRA: SRC_T}
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC_P[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 15. nominal years asserted (standards v1.44, V46); rulers inside spans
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
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD[0], '…', AD[-1], '| unions', U1, U2)
