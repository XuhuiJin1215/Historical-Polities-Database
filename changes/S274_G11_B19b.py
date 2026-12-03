"""S274 — S3-G11-B19b: the southern Italian kingdoms to 1735 — the Kingdom of Sicily, the three Naples entries (Angevin, Trastámara, Spanish and
Austrian), the Kingdom of Sardinia under Aragon and Spain (1323–1720, added) and Austrian Sicily (1720–1735, added) (standards v1.58; S250 screening,
batch plan B19, candidate C085; B19 split by Xuhui on 2026-11-23, S273). Every ruler row checked against the English Wikipedia lists ("List of
Neapolitan monarchs", "List of Sicilian monarchs", "List of Sardinian monarchs") and WorldStatesmen "Italian States P–V" (Italy_states2.htm: Two
Sicilies, Naples, Sicily, Sardinia-Piedmont), read in the built-in browser (2026-11-23); re-phasing, dated attributes, codes, per-phase measures,
events, the flag check, relations, unions, administrations (W10), records, crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S274). Report notes/sessions/2026-11-23-S274-G11-B19b.md. Templates: changes/S273_G11_B19a.py, changes/S272_G11_B18.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Kingdom of Sardinia under Aragon and Spain (screening C085): 'a' added as a polity 1323–1720 (a separate kingdom with its own Stamenti,
     viceroy and Reale Udienza in personal union, v1.15) | 'b' not added: a realm of the Crown of Aragon covered by P00539 to 1708 (administered
     by the Council of Aragon after 1556, unlike Naples and Sicily, which passed to the Council of Italy), with administrations for 1708–1720.
  D2 Naples under Charles VI (1707–1734): 'a' a phase of P01424, which runs to 1734 (the Habsburg claimant of the same Spanish succession took
     it in the war; S217 R3 a, as Aragon 1705–1716 in S273) | 'b' P01424 ends in 1707 and Austrian Naples (1707–1734) is a polity of its own (R2).
  D3 Austrian Sicily (1720–1735): 'a' a polity of its own (R2 external: the Habsburgs received it by treaty from Savoy, as Savoy did in 1713) |
     'b' a second span of P00521 (§3.3 restoration of the Habsburg line after seven years) | 'c' P00867 (Savoyard Sicily) extended to 1735.
  D4 Naples 1501–1503 (the Franco-Spanish partition): 'a' a gap with a record (each share held by a foreign king's lieutenant; P01424 from
     Ferdinand's capture of Naples, 1503) | 'b' Louis XII's Kingdom of Naples (1501–1503) added as a polity (R2, personal union with France).

Run from the repo root:  python changes/S274_G11_B19b.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S274')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
SE = 'reg.south_europe'
SIC, NAPA, NAPT, NAPS = 'P00521', 'P00609', 'P00729', 'P01424'
ARA, CAS, FRA, AUS, HRE, OTT, SAV, SAVSIC, ITA_K, BNAP, BSIC = ('P00539', 'P00579', 'P00339', 'P00726', 'P00338', 'P00621', 'P00702', 'P00867',
                                                             'P00870', 'P00877', 'P00878')
ARB, PAP, GEN, UK = 'P00484', 'P00317', 'P00502', 'P00859'
TAG = ('S3-G11-B19b (S274): ', 'S3-G11-B19b（S274）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, RIV, EFF = 'monarch', 'regent', 'rival_claimant', 'effective_ruler'
KING, QUEEN, RGT, QRGT = 'title.king', 'title.queen', 'title.regent_shezheng', 'title.queen_regent'

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LS=('enwiki_italy_b19b', 'English Wikipedia, "List of Neapolitan monarchs", "List of Sicilian monarchs", "List of Sardinian monarchs", "Kingdom of '
        'Sardinia (1324–1720)", "Kingdom of Sardinia (1700–1720)", "Kingdom of Sicily under Savoy", "Council of Italy", "Stamenti", "Flag of Sardinia", '
        '"Flag of Sicily", "State of the Presidi" and the event articles (read through the API in the built-in browser, S274)',
        'https://en.wikipedia.org/wiki/List_of_Neapolitan_monarchs',
        'The Angevin, Durazzo and Valois-Anjou kings of Naples with the claimants of 1382–1434; Naples united with France 1501–1504 and with Spain from '
        '1504; Charles VI 1713–1734/1735; the Sicilian kings 1130–1816 with the Savoy (1713–1720) and Habsburg (1720–1735) kings; the kings of Sardinia '
        'and Corsica from 1323, the Bourbon (1700–1708) and Habsburg (1708–1720) kings, the Spanish reconquest of 1717; the Council of Italy (1556) '
        'administered Naples, Sicily and Milan, the Council of Aragon the rest.'),
    WI=('worldstatesmen_italy2_b19b', 'WorldStatesmen.org, "Italian States P–V" (Italy_states2.htm: the Two Sicilies with Naples and Sicily, and '
        'Sardinia-Piedmont with the island of Sardinia: chronologies, kings, regents, viceroys) (read in the built-in browser, S274)',
        'https://www.worldstatesmen.org/Italy_states2.htm',
        'Independent list of the kings of Naples and Sicily with days, the kings "in dissidence" (Louis of Hungary 1347–1349, Louis I and II of Anjou, '
        'Louis III), James of Bourbon (1415–1416), the regents, Louis XII (2 August 1501 – 14 May 1503), Ferdinand III from 14 May 1503, Charles VI in '
        'Naples from September 1707 to 2 June 1734 and in Sicily from 2 August 1718 (Austrian rule 8 August 1720) to July 1735; Sardinia occupied by '
        'James II on 12 June 1323, a kingdom from 24 April 1326, Austrian 13 August 1708 – 30 September 1717, Spanish occupation to 17 February 1720.'),
    BR=('britannica_b19b', 'Encyclopaedia Britannica, "Sardinia: Aragonese domination" and "Italy: Reform and Enlightenment in the 18th century" (read '
        'through search extracts, S274)', 'https://www.britannica.com/place/Sardinia-island-Italy/Aragonese-domination',
        'The Aragonese conquered Sardinia in 1323–1324 and placed it under a viceroy at Cagliari; Arborea was subdued after Macomer (1478); Victor Amadeus '
        'ceded Sicily to Austria for Sardinia (The Hague, 1720); in 1734 Charles of Bourbon conquered Naples and Sicily from Austria.'),
    NV=('naples_viceroyalty_lit_b19b', 'Literature on the Neapolitan viceroyalties, read through search extracts (S274): A. Clemente, "The Kingless Capital: '
        'Naples under Spanish and Austrian Rule (1503–1734)" (2026, fair.unifg.it); N. Ballbé, "Tra centrale e locale … Napoli durante il viceregno '
        'austriaco (1707–1734)", RiMe (CNR); the Ulster University article "Habsburg redux … the Austrian viceroyalty of Naples (1707–34)"; '
        'encyclopedia.com "Naples, Kingdom of"', 'https://rime.cnr.it/index.php/rime/article/view/175',
        'The Spanish and Austrian viceroyalties of Naples treated as one continuous kingless kingdom from 1503 to 1734, the Austrian viceroyalty a bridge '
        'between the Castilian viceroyalty and Charles of Bourbon\'s independent kingdom (1734).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SW = ';'.join((W, LS, WI))                 # rows and spans: enwiki lists + WorldStatesmen
SWB = ';'.join((W, LS, WI, BR))
SWN = ';'.join((W, LS, WI, NV))
ALL3 = ';'.join((W, LS, WI, BR, NV))


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2 b): a change of ruling house', '强制分界（Ph2 b）：统治家族更替')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ date notes (S272 mini-format): 'D.M.Y', 'M.Y', 'Y', ranges with '–', terms with '; '
MON_EN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
def _tok(t, fill=()):
    c = t.startswith('c'); t = t[1:] if c else t
    q = '?' in t; t = t.replace('?', '')
    parts = t.split('.')
    if fill and len(parts[-1]) < 3:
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
d.set_term('places', 'place.cagliari', lat=g_('39.22777778'), lon=g_('9.11111111'), wikidata='Q1897', source=W,
           reason='coordinates and QID from the enwiki API "Cagliari" (S274)')
for id_, en, zh, nen, nzh, iso, glot, q in [
        ('lang.sicilian', 'Sicilian', '西西里语', 'The Romance language of Sicily, written in the chancery and parliament of the Aragonese kingdom from the 14th century',
         '西西里之罗曼语，14世纪起用于阿拉贡治下王国之文书院与议会', 'scn', 'sici1248', 'Q33973'),
        ('lang.neapolitan', 'Neapolitan', '那不勒斯语', 'The Italo-Romance language of the mainland kingdom, used in the chancery of the Aragonese kings of Naples',
         '大陆王国之意大利—罗曼语，阿拉贡家族那不勒斯诸王之文书院所用', 'nap', 'neap1235', 'Q33845')]:
    d.add_term('languages', id=id_, en=en, zh=zh, parent='lang.romance', note_en=nen, note_zh=nzh, level='language', iso639_3=iso, glottocode=glot,
               wikidata=q, source=W)

# ------------------------------------------------------------------ 1. polities and spans
d.set_polity(SIC, source=SW, enwiki='Kingdom of Sicily', wikidata='Q188586', present_day_codes='ITA;MLT')
d.set_polity(NAPA, source=SW, enwiki='Kingdom of Naples', wikidata='Q173065', present_day_codes='ITA')
d.set_polity(NAPT, source=SW, enwiki='Kingdom of Naples', present_day_codes='ITA')
d.set_polity(NAPS, source=SWN, enwiki='Kingdom of Naples', present_day_codes='ITA', qualifier_en='Spanish and Austrian', qualifier_zh='西班牙与奥地利',
             founder_en='Ferdinand II of Aragon', founder_zh='阿拉贡的斐迪南二世')

assert [(s['start'], s['end']) for s in d.spans(SIC)] == [('1130', '1266'), ('1282', '1713')]
d.set_span(SIC, 1, start_precision=X, end_precision=X, certainty=C, source=SW,
           note_en=TAG[0] + 'The Kingdom of Sicily, from the coronation of Roger II at Palermo (25 December 1130), uniting the County of Sicily with Apulia, '
           'Calabria and Capua. The Hohenstaufen Henry VI took the throne in right of his wife Constance, Roger II\'s daughter, against Tancred\'s line '
           '(1194; a new house by inheritance and conquest within the claim, §3.2, a phase). Ends with Charles of Anjou\'s conquest and Manfred\'s death at '
           'Benevento (26 February 1266; R2 external); the Angevin kingdom is the Kingdom of Naples (P00609).',
           note_zh=TAG[1] + '西西里王国，自罗杰二世于巴勒莫加冕（1130年12月25日）起算，合西西里伯国与阿普利亚、卡拉布里亚及卡普阿。霍亨施陶芬家族之亨利六世以其妻、罗杰二世之女'
           '康斯坦丝之权利，排斥坦克雷德一系而即位（1194年；于继承主张之内以继承与征服引入新家族，§3.2，为一阶段）。安茹之查理征服、曼弗雷德战死贝内文托（1266年2月26日；'
           'R2外部）而止；安茹王国即那不勒斯王国（P00609）。')
d.set_span(SIC, 2, start_precision=X, end_precision=X, certainty=C, source=SWB,
           note_en='After a gap (1266–1282: Angevin rule of the island under Charles I, P00609), the Sicilian Vespers (30 March 1282) gave the island to Peter '
           'III of Aragon, husband of Manfred\'s daughter Constance, crowned at Palermo (4 September 1282): the Hohenstaufen line restored by its legal heir '
           'after 16 years (§3.3). Known as the Kingdom of Trinacria under the Peace of Caltabellotta (1302). It passed to Martin of Aragon (1409) and, after '
           'the Compromise of Caspe, to the Trastámara kings of Aragon (1412) and the Spanish kings, a separate kingdom with its own parliament under '
           'viceroys, administered from 1556 by the Council of Italy (v1.15). Philip V of Bourbon succeeded by inheritance (1700, a phase). Ends when the '
           'Treaty of Utrecht gave it to Victor Amadeus of Savoy (1713; R2 external, P00867).',
           note_zh='经中断（1266—1282年：查理一世治下之安茹统治，P00609）后，西西里晚祷（1282年3月30日）使该岛归阿拉贡之佩德罗三世，其妻康斯坦丝为曼弗雷德之女，'
           '于巴勒莫加冕（1282年9月4日）：霍亨施陶芬一系经16年由合法继承人复位（§3.3）。依卡尔塔贝洛塔和约（1302年）称特里纳克里亚王国。1409年归阿拉贡之马丁，'
           '卡斯佩协定后归阿拉贡之特拉斯塔马拉诸王（1412年）及西班牙诸王，为设有自身议会、由总督治理之独立王国，1556年起由意大利御前会议管辖（v1.15）。波旁家族之腓力五世'
           '以继承即位（1700年，一阶段）。乌得勒支和约以之予萨伏依之维托里奥·阿梅迪奥（1713年；R2外部，P00867）而止。')

assert [(s['start'], s['end']) for s in d.spans(NAPA)] == [('1266', '1442')]
d.set_span(NAPA, 1, start_precision=X, end_precision=X, certainty=C, source=SW,
           note_en=TAG[0] + 'The Angevin kingdom, from Charles of Anjou\'s conquest of the Kingdom of Sicily (Benevento, 26 February 1266; crowned in Rome, '
           '6 January 1266; R2 external). After the Sicilian Vespers (1282) it kept the mainland: officially still the Kingdom of Sicily (citra Pharum), the '
           'Kingdom of Naples in modern usage. The Durazzo branch took the throne from Joanna I (1381) and Valois-Anjou heirs adopted by the queens claimed '
           'it (Louis II ruled at Naples 1390–1399; René from 1435): successions inside the house and by adoption (§3.2, phases). Ends with Alfonso V of '
           'Aragon\'s capture of Naples (2 June 1442; R2 external).',
           note_zh=TAG[1] + '安茹王国，自安茹之查理征服西西里王国（贝内文托之战，1266年2月26日；是年1月6日于罗马加冕；R2外部）起算。西西里晚祷（1282年）后保有大陆部分：'
           '官方仍称西西里王国（灯塔此侧），今通称那不勒斯王国。都拉佐支系自乔万娜一世手中夺位（1381年），诸女王收养之瓦卢瓦—安茹继承人主张王位（路易二世1390—1399年'
           '治那不勒斯；勒内自1435年）：均为家族之内及收养所致之继承（§3.2，为阶段）。阿拉贡之阿方索五世攻取那不勒斯（1442年6月2日；R2外部）而止。')

assert [(s['start'], s['end']) for s in d.spans(NAPT)] == [('1442', '1501')]
d.set_span(NAPT, 1, start_precision=X, end_precision=X, certainty=C, source=SW,
           note_en=TAG[0] + 'The Kingdom of Naples under the Aragonese Trastámara, from Alfonso V\'s capture of Naples (2 June 1442; R2 external), who ruled from '
           'Naples in personal union with Aragon and Sicily until his death (1458), when his natural son Ferdinand I inherited Naples alone (v1.15). Charles '
           'VIII\'s occupation (February–July 1495) did not end the dynasty: capital lost, territory held (§3.3a). Ends with the Franco-Spanish partition '
           '(Treaty of Granada, 1500) and Frederick\'s surrender to Louis XII (1 August 1501); the years 1501–1503 are a gap with a record (D4 a).',
           note_zh=TAG[1] + '阿拉贡特拉斯塔马拉家族治下之那不勒斯王国，自阿方索五世攻取那不勒斯（1442年6月2日；R2外部）起算，其于那不勒斯施政，与阿拉贡、西西里共主至其卒'
           '（1458年），庶子斐迪南一世单独继承那不勒斯（v1.15）。查理八世之占领（1495年2—7月）未终结王朝：失首都而保有领土（§3.3a）。法西瓜分（格拉纳达条约，1500年）'
           '与腓特烈降于路易十二（1501年8月1日）而止；1501—1503年为中断，另行记录（D4 a）。')

assert [(s['start'], s['end']) for s in d.spans(NAPS)] == [('1504', '1707')]
d.set_span(NAPS, 1, start=1503, end=1734, start_precision=X, end_precision=X, certainty=C, source=SWN,
           note_en=TAG[0] + 'The Kingdom of Naples under viceroys, from the Great Captain\'s capture of Naples for Ferdinand II of Aragon (16 May 1503; '
           'WorldStatesmen 14 May 1503; the French left Gaeta on 1 January 1504 and the Truce of Lyon followed, the enwiki list\'s 1504; D4 a). A separate '
           'kingdom with its own parliament (to 1642) and Collateral Council in personal union with Aragon and then the Spanish crowns, administered from '
           '1556 by the Council of Italy (v1.15). Philip V of Bourbon succeeded by inheritance (1700, a phase). In the War of the Spanish Succession the '
           'Austrian army took Naples for the Habsburg claimant Charles "III" (July–September 1707), who kept it as emperor and king (Rastatt, 1714): the war '
           'of two claimants of one succession, a phase (D2 a; S217 R3 a, as the Crown of Aragon in 1705–1716). Ends with Charles of Bourbon\'s conquest in '
           'the War of the Polish Succession (Bitonto, 25 May 1734; WorldStatesmen 2 June 1734), after which Naples had its own king (P00877).',
           note_zh=TAG[1] + '总督治下之那不勒斯王国，自大将军为阿拉贡之斐迪南二世攻取那不勒斯（1503年5月16日；WorldStatesmen作5月14日；法军1504年1月1日撤出加埃塔，继以里昂'
           '休战，即英文维基列表之1504年；D4 a）起算。设有自身议会（至1642年）与辅政院之独立王国，先后与阿拉贡及西班牙诸王冠共主，1556年起由意大利御前会议管辖（v1.15）。'
           '波旁家族之腓力五世以继承即位（1700年，一阶段）。西班牙王位继承战争中奥军为哈布斯堡王位主张者“卡洛斯三世”攻取那不勒斯（1707年7—9月），其以皇帝兼国王保有之'
           '（拉施塔特条约，1714年）：同一继承之两主张者之战，为一阶段（D2 a；S217 R3 a，同1705—1716年之阿拉贡联合王国）。波兰王位继承战争中波旁之卡洛斯征服（比通托之战，'
           '1734年5月25日；WorldStatesmen作6月2日）而止，此后那不勒斯有其自身国王（P00877）。')

# ------------------------------------------------------------------ 2. the two adds (D1 a, D3 a)
SAR = d.add_polity(fields=dict(region_id=SE, evidence_tier='A', name_en='Kingdom of Sardinia', name_zh='撒丁王国', qualifier_en='Aragonese and Spanish',
                               qualifier_zh='阿拉贡与西班牙', present_day_codes='ITA', founder_en='James II of Aragon', founder_zh='阿拉贡的海梅二世', wikidata='Q55599391',
                               enwiki='Kingdom of Sardinia (1324–1720)'),
                   spans=[dict(start=1323, end=1720, start_precision=X, end_precision=X, certainty=C, source=SWB,
                               note_en=TAG[0] + 'Added (screening C085, D1 a): the Kingdom of Sardinia (and Corsica to 1479) of the kings of Aragon and Spain. The infante '
                               'Alfonso landed with the help of Arborea and took the Pisan lands of Cagliari and Gallura and Sassari (from June 1323; WorldStatesmen '
                               '12 June 1323; Pisa ceded them in 1324 and Castel di Castro fell in 1326). The kingdom kept its own laws and parliament (the Stamenti, '
                               'from 1355), a viceroy at Cagliari and from 1564 its own Reale Udienza, a separate realm in personal union with the Crown of Aragon and '
                               'the Spanish crowns (v1.15); Arborea held most of the island until 1409–1420. Philip V succeeded by inheritance (1700); the British '
                               'fleet took the island for the Habsburg claimant Charles "III" (13 August 1708), whom the Treaty of Rastatt confirmed (1714); Philip V\'s '
                               'expedition retook it (August–October 1717): phases (S217 R3 a). Ends when the Treaty of The Hague gave it to Victor Amadeus II of Savoy '
                               '(17 February 1720; handed over in August), whose Kingdom of Sardinia is P00870. Evidence tier A (I4 v1.24). Nominal start: 1297 (Boniface '
                               'VIII\'s investiture of James II with the Regnum Sardiniae et Corsicae under the Treaty of Anagni).',
                               note_zh=TAG[1] + '新增（筛选C085，D1 a）：阿拉贡与西班牙诸王之撒丁王国（至1479年兼称科西嘉）。阿方索王子得阿尔博雷亚之助登陆，取比萨所属之卡利亚里与'
                               '加卢拉之地及萨萨里（1323年6月起；WorldStatesmen作1323年6月12日；比萨1324年割让，卡斯特罗堡1326年陷落）。王国保有自身法律与议会（三级议会，1355年起）、'
                               '驻卡利亚里之总督及1564年起之王家法院，为与阿拉贡联合王国及西班牙诸王冠共主之独立王国（v1.15）；阿尔博雷亚据岛之大半至1409—1420年。腓力五世以继承即位'
                               '（1700年）；英国舰队为哈布斯堡王位主张者“卡洛斯三世”攻取全岛（1708年8月13日），拉施塔特条约确认之（1714年）；腓力五世之远征复取之（1717年8—10月）：'
                               '均为阶段（S217 R3 a）。海牙条约以之予萨伏依之维托里奥·阿梅迪奥二世（1720年2月17日；8月交接）而止，其撒丁王国即P00870。证据等级A（I4 v1.24）。'
                               '名义起始：1297年（卜尼法斯八世依阿纳尼条约以撒丁与科西嘉王国册封海梅二世）。')],
                   phases=[P(1323, 1353, 'Conquest and the Pisan and Doria wars', '征服与对比萨、多里亚家族之战',
                             'From the landing of the infante Alfonso (1323): the siege of Villa di Chiesa, the cession of the Pisan lands (1324), Castel di Castro '
                             'resettled with Catalans (1326), the revolts of Sassari and the war with the Doria and Malaspina, until the conquest of Alghero and '
                             'Arborea\'s war (1353).',
                             '自阿方索王子登陆（1323年）起：围伊格莱西亚斯，比萨割让其地（1324年），卡斯特罗堡以加泰罗尼亚人移居（1326年），萨萨里之叛与对多里亚、马拉斯皮纳家族之战，'
                             '至攻取阿尔盖罗与阿尔博雷亚之战（1353年）止。'),
                           P(1353, 1412, 'The wars with Arborea', '对阿尔博雷亚之战',
                             'From Marianus IV\'s war (1353): the first parliament (1355), the kingdom reduced to Cagliari and Alghero (1368), Eleanor of Arborea and '
                             'the peace of 1388, Brancaleone Doria\'s campaigns, Martin the Younger\'s victory at Sanluri (1409), the end of the house of Barcelona '
                             'and the interregnum, until Caspe (1412).',
                             '自马里亚诺四世之战（1353年）起：首届议会（1355年），王国退守卡利亚里与阿尔盖罗（1368年），阿尔博雷亚之埃莉诺拉与1388年和约，布兰卡莱奥内·多里亚之战，'
                             '小马丁胜于桑卢里（1409年），巴塞罗那家族之终与空位，至卡斯佩（1412年）止。'),
                           P(1412, 1516, 'Trastámara Sardinia', '特拉斯塔马拉家族之撒丁',
                             'From Ferdinand I\'s election at Caspe (1412; Ph2 b): the purchase of Arborea (1420) and Castelsardo (1448), the Kingdom of Sardinia without '
                             'Corsica, Leonardo Alagon\'s rising and Macomer (1478), Ferdinand II\'s parliaments, until his death (1516).',
                             '自斐迪南一世于卡斯佩当选（1412年；Ph2 b）起：购得阿尔博雷亚（1420年）与卡斯泰尔萨尔多（1448年），王国去科西嘉之号，莱昂纳多·阿拉贡之起事与马科梅尔之战'
                             '（1478年），斐迪南二世之议会，至其卒（1516年）止。'),
                           P(1516, 1598, 'Charles I and Philip II', '查理一世与腓力二世',
                             'From Charles I\'s accession (1516; Ph2 b): the French attack on the north (1527), the coastal towers against the corsairs, the Reale '
                             'Udienza (1564) and the first printing press at Cagliari (1566), until Philip II\'s death (1598).',
                             '自查理一世即位（1516年；Ph2 b）起：法军攻北部（1527年），防海盗之沿海塔楼，王家法院（1564年）与卡利亚里首家印刷所（1566年），至腓力二世卒（1598年）止。'),
                           P(1598, 1700, 'The seventeenth-century kingdom', '十七世纪之王国',
                             'From Philip III\'s accession (1598): the universities of Cagliari (1607) and Sassari (1617), the French sack of Oristano (1637), the plague '
                             'of 1652–1656, the Camarassa affair (1668), until Charles II\'s death (1700).',
                             '自腓力三世即位（1598年）起：卡利亚里（1607年）与萨萨里（1617年）大学，法军劫掠奥里斯塔诺（1637年），1652—1656年瘟疫，卡马拉萨事件（1668年），'
                             '至查理二世卒（1700年）止。'),
                           P(1700, 1708, 'Philip IV of Sardinia', '撒丁之腓力四世',
                             'From Philip of Bourbon\'s accession (1700; Ph2 b): viceroys loyal to him and a pro-Habsburg plot suppressed, until the British fleet '
                             'took Cagliari for Charles "III" (August 1708).',
                             '自波旁的腓力即位（1700年；Ph2 b）起：总督效忠于他，亲哈布斯堡之密谋被镇压，至英国舰队为“卡洛斯三世”攻取卡利亚里（1708年8月）止。'),
                           P(1708, 1717, 'Habsburg Sardinia', '哈布斯堡家族之撒丁',
                             'From the capture of Cagliari for Charles "III" (1708; Ph2 b: the claimant\'s government, S217 R3 a): Utrecht and Rastatt (1713–1714) '
                             'confirmed him, until Philip V\'s expedition (August–October 1717).',
                             '自为“卡洛斯三世”攻取卡利亚里（1708年；Ph2 b：王位主张者之政府，S217 R3 a）起：乌得勒支与拉施塔特条约（1713—1714年）确认之，至腓力五世之远征'
                             '（1717年8—10月）止。'),
                           P(1717, 1720, 'Spanish reconquest', '西班牙之复取',
                             'From Philip V\'s conquest of the island (1717; Ph2 b): the War of the Quadruple Alliance, until the Treaty of The Hague gave Sardinia to '
                             'Savoy (1720).',
                             '自腓力五世取岛（1717年；Ph2 b）起：四国同盟战争，至海牙条约以撒丁予萨伏依（1720年）止。',
                             short=('a mandatory boundary (Ph2 b) and the end of the span', '强制分界（Ph2 b）与时段之终'))],
                   ratings={}, source=ALL3, reason_en='S274: the Kingdom of Sardinia under Aragon and Spain (1323–1720), screening C085, D1 a')
SIA = d.add_polity(fields=dict(region_id=SE, evidence_tier='A', name_en='Kingdom of Sicily', name_zh='西西里王国', qualifier_en='Austrian', qualifier_zh='奥地利',
                               present_day_codes='ITA', founder_en='Charles VI', founder_zh='查理六世', enwiki='Kingdom of Sicily'),
                   spans=[dict(start=1720, end=1735, start_precision=X, end_precision=X, certainty=C, source=SWB,
                               note_en=TAG[0] + 'Added (screening C085, D3 a): the Kingdom of Sicily under the Austrian Habsburgs. By the Treaty of London (1718) and the '
                               'Treaty of The Hague (17 February 1720) Victor Amadeus II exchanged Sicily for Sardinia; Charles VI\'s troops, which had fought the Spanish '
                               'invasion since 1719, took over the island (8 August 1720, WorldStatesmen). A house from outside the Savoyard kingdom receiving it by '
                               'treaty, as Savoy had in 1713 (R2 external); not a restoration of P00521, whose last king was Philip V of Bourbon (§3.3 criterion 1). Sicily '
                               'kept its parliament and was governed by viceroys at Palermo in personal union with Naples and the Habsburg lands (v1.15). Ends with the '
                               'Bourbon conquest in the War of the Polish Succession (1734–1735; Charles of Bourbon crowned at Palermo, 3 July 1735). Evidence tier A '
                               '(I4 v1.24).',
                               note_zh=TAG[1] + '新增（筛选C085，D3 a）：奥地利哈布斯堡家族治下之西西里王国。依伦敦条约（1718年）与海牙条约（1720年2月17日），维托里奥·阿梅迪奥二世以'
                               '西西里换撒丁；查理六世之军自1719年抗击西班牙入侵，接管全岛（1720年8月8日，WorldStatesmen）。外于萨伏依王国之家族依条约受之，同萨伏依1713年之例（R2外部）；'
                               '非P00521之复位，其末代国王为波旁之腓力五世（§3.3第1项）。西西里保有议会，由驻巴勒莫之总督治理，与那不勒斯及哈布斯堡诸领地共主（v1.15）。波兰王位继承战争中'
                               '波旁之征服（1734—1735年；波旁之卡洛斯于1735年7月3日在巴勒莫加冕）而止。证据等级A（I4 v1.24）。')],
                   phases=[P(1720, 1735, 'Austrian viceroyalty of Sicily', '奥地利之西西里总督辖治',
                             'From the Treaty of The Hague (1720): the Habsburg viceroys at Palermo, the dispute over the Apostolic Legateship, the trade company of '
                             'Messina, until the Spanish landing (1734) and the fall of Syracuse and Trapani (1735).',
                             '自海牙条约（1720年）起：驻巴勒莫之哈布斯堡总督，教廷特使权之争，墨西拿贸易公司，至西班牙登陆（1734年）与锡拉库萨、特拉帕尼陷落（1735年）止。')],
                   ratings={}, source=SWB, reason_en='S274: Austrian Sicily (1720–1735), screening C085, D3 a')
assert (SAR, SIA) == ('P02214', 'P02215'), (SAR, SIA)

# ------------------------------------------------------------------ 3. re-phasing (§1a)
PH = {}
PH[SIC] = d.rephase(SIC, [
    P(1130, 1194, 'Norman kingdom', '诺曼王国',
      'From Roger II\'s coronation (1130): the conquest of Naples and Capua (1139), the Assizes of Ariano, the Kingdom of Africa (1148–1160), the Palatine '
      'Chapel and the dīwān, William I and the Treaty of Benevento (1156), William II, Tancred\'s war with Henry VI, until Henry VI\'s conquest (1194).',
      '自罗杰二世加冕（1130年）起：取那不勒斯与卡普阿（1139年），阿里亚诺法令，非洲王国（1148—1160年），帕拉丁礼拜堂与迪万，威廉一世与贝内文托条约（1156年），'
      '威廉二世，坦克雷德对亨利六世之战，至亨利六世征服（1194年）止。'),
    P(1194, 1250, 'Henry VI and Frederick II', '亨利六世与腓特烈二世',
      'From Henry VI\'s conquest (1194; Ph2 b): Constance\'s regency and the papal guardianship, Frederick II\'s reign, the Constitutions of Melfi (1231), the '
      'University of Naples (1224), the Sicilian School of poetry and the deportation of the Muslims to Lucera, until his death (1250).',
      '自亨利六世征服（1194年；Ph2 b）起：康斯坦丝之摄政与教宗之监护，腓特烈二世之治，梅尔菲宪章（1231年），那不勒斯大学（1224年），西西里诗派与穆斯林迁往卢切拉，'
      '至其卒（1250年）止。'),
    P(1250, 1266, 'Conrad, Conradin and Manfred', '康拉德、康拉丁与曼弗雷德',
      'From Frederick II\'s death (1250): Conrad I, the regencies for Conradin, Manfred\'s coronation (1258) and his war with the papacy, until Charles of Anjou\'s '
      'victory at Benevento (1266).',
      '自腓特烈二世卒（1250年）起：康拉德一世，为康拉丁之摄政，曼弗雷德加冕（1258年）及其对教廷之战，至安茹之查理胜于贝内文托（1266年）止。'),
    P(1282, 1302, 'War of the Sicilian Vespers', '西西里晚祷战争',
      'After the gap, from the Vespers and Peter III\'s coronation (1282; Ph2 c): the Angevin and French attacks, James\'s reign and his treaty of Anagni (1295), '
      'Frederick III\'s election, until the Peace of Caltabellotta (1302).',
      '中断之后，自晚祷与佩德罗三世加冕（1282年；Ph2 c）起：安茹与法国之进攻，海梅之治及其阿纳尼条约（1295年），腓特烈三世当选，至卡尔塔贝洛塔和约（1302年）止。'),
    P(1302, 1377, 'Kingdom of Trinacria', '特里纳克里亚王国',
      'From Caltabellotta (1302): Frederick III\'s renewed wars with Naples (from 1313), the Black Death landing at Messina (1347), the regencies and the baronial '
      'factions under Peter II, Louis and Frederick IV, the Treaty of Avignon (1372), until Frederick IV\'s death (1377).',
      '自卡尔塔贝洛塔和约（1302年）起：腓特烈三世重启对那不勒斯之战（1313年起），黑死病于墨西拿登陆（1347年），佩德罗二世、路易与腓特烈四世时之摄政与贵族派系，'
      '阿维尼翁条约（1372年），至腓特烈四世卒（1377年）止。'),
    P(1377, 1412, 'Maria and the Martins', '玛丽亚与两马丁',
      'From Maria\'s accession (1377): the four vicars who divided the island, her abduction to Aragon, the Martins\' conquest (1392), Martin the Younger\'s death '
      'at Cagliari and Martin the Elder\'s union with Aragon (1409), Blanche of Navarre\'s vicariate, until Caspe (1412).',
      '自玛丽亚即位（1377年）起：瓜分全岛之四代理，其被劫往阿拉贡，两马丁之征服（1392年），小马丁卒于卡利亚里与老马丁之阿拉贡联合（1409年），纳瓦拉的布兰卡之代理，'
      '至卡斯佩（1412年）止。'),
    P(1412, 1516, 'Trastámara viceroyalty', '特拉斯塔马拉家族之总督辖治',
      'From Ferdinand I\'s election at Caspe (1412; Ph2 b): the viceroys, Alfonso V\'s Naples (1442–1458), John II, the University of Catania (1434), the '
      'expulsion of the Jews (1492), until Ferdinand II\'s death (1516).',
      '自斐迪南一世于卡斯佩当选（1412年；Ph2 b）起：诸总督，阿方索五世之那不勒斯（1442—1458年），胡安二世，卡塔尼亚大学（1434年），驱逐犹太人（1492年），'
      '至斐迪南二世卒（1516年）止。'),
    P(1516, 1598, 'Charles II and Philip I', '查理二世与腓力一世',
      'From Charles II\'s accession (1516; Ph2 b): the riots of 1516–1517, Tunis (1535), the cession of Malta to the Hospitallers (1530), the Council of Italy '
      '(1556), the relief of Malta (1565) and Lepanto (1571), until Philip I\'s death (1598).',
      '自查理二世即位（1516年；Ph2 b）起：1516—1517年骚乱，突尼斯（1535年），以马耳他予医院骑士团（1530年），意大利御前会议（1556年），解马耳他之围（1565年）'
      '与勒班陀（1571年），至腓力一世卒（1598年）止。'),
    P(1598, 1700, 'The seventeenth-century kingdom', '十七世纪之王国',
      'From Philip II\'s accession (1598): the silk and grain trade, the Palermo revolt (1647), the Messina revolt and French occupation (1674–1678), the '
      'earthquake of 1693 and the rebuilding of the Val di Noto, until Charles III\'s death (1700).',
      '自腓力二世即位（1598年）起：丝与谷物贸易，巴勒莫起义（1647年），墨西拿起义与法国占领（1674—1678年），1693年地震与诺托谷之重建，至查理三世卒（1700年）止。',
      short=None),
    P(1700, 1713, 'Philip IV of Sicily', '西西里之腓力四世',
      'From Philip of Bourbon\'s accession (1700; Ph2 b): the War of the Spanish Succession, in which Sicily stayed loyal to him, until the Treaty of Utrecht '
      'gave it to Savoy (1713).',
      '自波旁的腓力即位（1700年；Ph2 b）起：西班牙王位继承战争，西西里始终效忠于他，至乌得勒支和约以之予萨伏依（1713年）止。')],
    source=SWB, reason='re-phased (§1a)')

PH[NAPA] = d.rephase(NAPA, [
    P(1266, 1282, 'Charles I\'s Kingdom of Sicily', '查理一世之西西里王国',
      'From Benevento (1266): Tagliacozzo and Conradin\'s execution (1268), the move of the capital to Naples, the Albanian and Achaean ventures and the '
      'Byzantine plans, until the Sicilian Vespers took the island (1282).',
      '自贝内文托之战（1266年）起：塔利亚科佐之战与处死康拉丁（1268年），迁都那不勒斯，阿尔巴尼亚与亚该亚之经营及对拜占庭之图谋，至西西里晚祷失岛（1282年）止。'),
    P(1282, 1309, 'War of the Vespers and Charles II', '晚祷战争与查理二世',
      'From the Vespers (1282; Ph3: the island lost): the naval defeat in the Bay of Naples and Charles II\'s captivity (1284–1288), Tarascon and Anagni, the '
      'Peace of Caltabellotta (1302), the destruction of Lucera (1300), until Charles II\'s death (1309).',
      '自晚祷（1282年；Ph3：失岛）起：那不勒斯湾之败与查理二世被囚（1284—1288年），塔拉斯孔与阿纳尼条约，卡尔塔贝洛塔和约（1302年），毁卢切拉（1300年），'
      '至查理二世卒（1309年）止。'),
    P(1309, 1343, 'Robert the Wise', '智者罗贝托',
      'From Robert\'s accession (1309): the Guelph leadership in Italy, the lordship of Genoa (1318–1335) and Florence, Giotto, Petrarch and the young Boccaccio '
      'at Naples, the renewed wars with Sicily, until his death (1343).',
      '自罗贝托即位（1309年）起：于意大利领导归尔甫派，热那亚（1318—1335年）与佛罗伦萨之领主权，乔托、彼特拉克与少年薄伽丘在那不勒斯，再启对西西里之战，'
      '至其卒（1343年）止。'),
    P(1343, 1381, 'Joanna I', '乔万娜一世',
      'From Joanna I\'s accession (1343): the murder of Andrew of Hungary (1345) and Louis of Hungary\'s invasions (1347–1352), the Black Death, Louis of '
      'Taranto\'s rule, the Western Schism, until Charles of Durazzo took Naples and the queen (1381).',
      '自乔万娜一世即位（1343年）起：匈牙利的安德烈被杀（1345年）与匈牙利之路易之入侵（1347—1352年），黑死病，塔兰托的路易之治，天主教会大分裂，至都拉佐的查理'
      '攻取那不勒斯并俘女王（1381年）止。'),
    P(1381, 1414, 'Durazzo kings: Charles III and Ladislaus', '都拉佐诸王：查理三世与拉迪斯劳',
      'From Charles III\'s conquest (1381; Ph2 b: the Durazzo branch): his Hungarian crown and murder (1386), Louis II of Anjou in Naples (1390–1399), Ladislaus\'s '
      'recovery of the kingdom and his conquests in Rome and central Italy, until his death (1414).',
      '自查理三世征服（1381年；Ph2 b：都拉佐支系）起：其匈牙利王冠与遇刺（1386年），安茹的路易二世据那不勒斯（1390—1399年），拉迪斯劳收复王国并征服罗马与意大利中部，'
      '至其卒（1414年）止。'),
    P(1414, 1435, 'Joanna II', '乔万娜二世',
      'From Joanna II\'s accession (1414): James of Bourbon\'s seizure of power (1415–1416), the favourites, the adoptions of Alfonso V (1421) and Louis III '
      '(1423) and their war, until her death (1435).',
      '自乔万娜二世即位（1414年）起：波旁的雅克夺权（1415—1416年），诸宠臣，先后收养阿方索五世（1421年）与路易三世（1423年）及二人之战，至其卒（1435年）止。'),
    P(1435, 1442, 'René of Anjou', '安茹的勒内',
      'From René\'s succession (1435; Ph2 b: Valois-Anjou): Isabella of Lorraine\'s regency while he was a prisoner, the Battle of Ponza (1435), the war with '
      'Alfonso V, until Naples fell (2 June 1442).',
      '自勒内继位（1435年；Ph2 b：瓦卢瓦—安茹）起：其被囚时洛林的伊莎贝拉之摄政，蓬扎海战（1435年），对阿方索五世之战，至那不勒斯陷落（1442年6月2日）止。',
      short=('a mandatory boundary (Ph2 b: the house of Valois-Anjou) and the end of the span', '强制分界（Ph2 b：瓦卢瓦—安茹家族）与时段之终'))],
    source=SW, reason='re-phased (§1a)')

PH[NAPT] = d.rephase(NAPT, [
    P(1442, 1458, 'Alfonso the Magnanimous', '宽宏者阿方索',
      'From the capture of Naples (1442): Alfonso\'s court and humanists (Valla, Panormita), the Treaty of Gaeta with Skanderbeg (1451), the Italian League (1455), '
      'until his death (1458).',
      '自攻取那不勒斯（1442年）起：阿方索之宫廷与人文学者（瓦拉、帕诺尔米塔），与斯坎德培之加埃塔条约（1451年），意大利同盟（1455年），至其卒（1458年）止。'),
    P(1458, 1494, 'Ferdinand I (Ferrante)', '斐迪南一世（费兰特）',
      'From Ferdinand I\'s accession (1458): the Angevin war and the first barons\' revolt (1459–1464), Otranto (1480–1481), the Conspiracy of the Barons '
      '(1485–1486), until his death (1494).',
      '自斐迪南一世即位（1458年）起：安茹战争与第一次男爵叛乱（1459—1464年），奥特朗托（1480—1481年），男爵阴谋（1485—1486年），至其卒（1494年）止。'),
    P(1494, 1501, 'The French invasion and the last kings', '法军入侵与末代诸王',
      'From Alfonso II\'s accession (1494): Charles VIII\'s march on Naples (February 1495), Ferdinand II\'s recovery with Spanish help, Frederick, the Treaty of '
      'Granada (1500), until Louis XII\'s conquest (1501).',
      '自阿方索二世即位（1494年）起：查理八世进军那不勒斯（1495年2月），斐迪南二世借西班牙之助收复，腓特烈，格拉纳达条约（1500年），至路易十二征服（1501年）止。',
      short=('the Italian Wars and the end of the span', '意大利战争与时段之终'))],
    source=SW, reason='re-phased (§1a)')

PH[NAPS] = d.rephase(NAPS, [
    P(1503, 1516, 'Ferdinand III', '斐迪南三世',
      'From the Great Captain\'s capture of Naples (1503): Cerignola and the Garigliano, Gonzalo Fernández de Córdoba\'s viceroyalty and recall (1507), until '
      'Ferdinand\'s death (1516).',
      '自大将军攻取那不勒斯（1503年）起：切里尼奥拉与加里利亚诺之战，贡萨洛·费尔南德斯·德科尔多瓦之总督任与召回（1507年），至斐迪南卒（1516年）止。'),
    P(1516, 1598, 'Charles IV and Philip I', '查理四世与腓力一世',
      'From Charles IV\'s accession (1516; Ph2 b): Lautrec\'s siege of Naples (1528), Pedro de Toledo\'s viceroyalty and the rebuilding of the city, the State of '
      'the Presidi (1557), Lepanto (1571), until Philip I\'s death (1598).',
      '自查理四世即位（1516年；Ph2 b）起：洛特雷克围那不勒斯（1528年），佩德罗·德托莱多之总督任与重建城市，驻军国（1557年），勒班陀（1571年），至腓力一世卒（1598年）止。'),
    P(1598, 1700, 'The seventeenth-century viceroyalty', '十七世纪之总督辖治',
      'From Philip II\'s accession (1598): the war taxes of the Thirty Years\' War, Masaniello\'s revolt and the Neapolitan Republic (1647–1648), the plague of '
      '1656, the Neapolitan baroque, until Charles V\'s death (1700).',
      '自腓力二世即位（1598年）起：三十年战争之战税，马萨涅洛起义与那不勒斯共和国（1647—1648年），1656年瘟疫，那不勒斯巴洛克，至查理五世卒（1700年）止。'),
    P(1700, 1707, 'Philip IV of Naples', '那不勒斯之腓力四世',
      'From Philip of Bourbon\'s accession (1700; Ph2 b): the Conspiracy of Macchia (1701), his visit to Naples (1702), until the Austrian army took Naples '
      '(July 1707).',
      '自波旁的腓力即位（1700年；Ph2 b）起：马基亚阴谋（1701年），其访那不勒斯（1702年），至奥军攻取那不勒斯（1707年7月）止。'),
    P(1707, 1734, 'Austrian viceroyalty', '奥地利之总督辖治',
      'From the Austrian conquest (1707; Ph2 b: the Habsburg claimant, D2 a): the siege of Gaeta, Rastatt (1714), the viceroys Daun and Althann, Giannone\'s Civil '
      'History (1723), until Charles of Bourbon\'s conquest (1734).',
      '自奥军征服（1707年；Ph2 b：哈布斯堡王位主张者，D2 a）起：围加埃塔，拉施塔特条约（1714年），总督道恩与阿尔坦，詹诺内之《民史》（1723年），至波旁之卡洛斯征服'
      '（1734年）止。')],
    source=SWN, reason='re-phased (§1a)')
PH[SAR] = [x['phase_id'] for x in sorted(d.phases(SAR), key=lambda p: int(p['start']))]
PH[SIA] = [x['phase_id'] for x in d.phases(SIA)]

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_REN = 0
def find(pid_, name, s, role=None):
    rs = [r for r in d.t['rulers'] if r['polity_id'] == pid_ and r['name_en'] == name and r['start'] == str(s) and (role is None or r['role'] == role)]
    assert len(rs) == 1, (pid_, name, s, role, len(rs))
    return rs[0]
def chk(pid_, name, old, s, e, wiki, ws='=', xen='', xzh='', src=None, sp=X, ep=X, cert=C, role=None, new_name=None, new_zh=None, **f):
    global N_SET, N_REN
    r = find(pid_, name, old, role)
    nen, nzh = N(wiki, ws, xen, xzh)
    if src is None:
        src = SW if ws != '' else ';'.join((W, LS))
    d.set_ruler(r['ruler_id'], source=src, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert,
                note_en=nen, note_zh=nzh, **f)
    if new_name:
        d.rename_ruler(r['ruler_id'], source=src, reason='regnal number of this kingdom (enwiki list, WorldStatesmen)', name_en=new_name,
                       **({'name_zh': new_zh} if new_zh else {}))
        N_REN += 1
    N_SET += 1
def add(pid_, role, title, en, zh, s, e, wiki, ws='=', xen='', xzh='', src=None, cert=C, sp=X, ep=X):
    global N_ADD
    nen, nzh = N(wiki, ws, xen, xzh)
    if src is None:
        src = SW
        if ws == '':
            src = ';'.join((W, LS))
        if wiki == '':
            src = ';'.join((W, WI))
    d.add_ruler(pid_, source=src, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                is_acting=F, certainty=cert, note_en=nen, note_zh=nzh)
    N_ADD += 1

# --- Kingdom of Sicily: 34 legacy rows (enwiki "List of Sicilian monarchs"; WorldStatesmen "Italian States P–V": Sicily)
for name, old, s, e, wiki, ws, xe, xz, kw in [
        ('Roger II', 1130, 1130, 1154, '1130–1154', '25.12.1130–26.2.1154', '', '', {}),
        ('William I', 1154, 1154, 1166, '1154–1166', '26.2.1154–7.5.1166', 'William the Bad', '恶人威廉', {}),
        ('William II', 1166, 1166, 1189, '1166–1189', '7.5.1166–16.11.1189', 'William the Good; his mother Margaret of Navarre regent to 1171', '善人威廉；其母纳瓦拉的玛格丽特摄政至1171年', {}),
        ('Tancred', 1189, 1189, 1194, '1189–1194', '16.11.1189–20.2.1194', 'Illegitimate grandson of Roger II, chosen against Constance\'s claim', '罗杰二世之庶孙，与康斯坦丝之主张相抗而被立', {}),
        ('Roger III', 1193, 1193, 1193, '1193', '1193–24.12.1193', 'Co-king with his father Tancred', '与其父坦克雷德共为国王', {}),
        ('William III', 1194, 1194, 1194, '1194', '20.2.1194–11.1194', 'Deposed by Henry VI', '为亨利六世所废', {}),
        ('Henry I', 1194, 1194, 1197, '1194–1197', '11.1194–28.9.1197', 'Emperor Henry VI, king in right of his wife Constance', '即皇帝亨利六世，以其妻康斯坦丝之权利为王', {}),
        ('Constance I', 1194, 1194, 1198, '1194–1198', '11.1194–27.11.1198', 'Daughter of Roger II; WorldStatesmen lists her as regent for her husband and son', '罗杰二世之女；WorldStatesmen列为其夫与其子之摄政', dict(title_id=QUEEN)),
        ('Frederick II', 1198, 1198, 1250, '1198–1250', '28.9.1197–13.12.1250', 'Emperor from 1220; under papal guardianship to 1208', '1220年起为皇帝；至1208年受教宗监护', {}),
        ('Henry II', 1212, 1212, 1217, '1212–1217', '', 'Henry (VII) of Germany, crowned co-king as a child', '即德意志之亨利（七世），幼年加冕为共治国王', {}),
        ('Conrad I', 1250, 1250, 1254, '1250–1254', '13.12.1250–21.5.1254', 'King Conrad IV of Germany', '即德意志国王康拉德四世', {}),
        ('Conrad II', 1254, 1254, 1258, '1254–1258', '21.5.1254–11.8.1258', 'Conradin; displaced by his uncle Manfred, claimed the crown until his execution (1268)', '即康拉丁；为其叔曼弗雷德所取代，主张王位至1268年被处死', {}),
        ('Manfred', 1258, 1258, 1266, '1258–1266', '11.8.1258–26.2.1266', 'Killed at Benevento', '战死于贝内文托', {}),
        ('Constance II', 1282, 1282, 1285, '1282–1285', '', 'Daughter of Manfred, queen with her husband Peter', '曼弗雷德之女，与其夫佩德罗共为君主', dict(title_id=QUEEN)),
        ('Peter I', 1282, 1282, 1285, '1282–1285', '2.9.1282–10.11.1285', 'Peter III of Aragon', '即阿拉贡之佩德罗三世', {}),
        ('James', 1285, 1285, 1295, '1285–1295', '10.11.1285–15.1.1296', 'King of Aragon from 1291; gave up Sicily at Anagni (1295)', '1291年起为阿拉贡国王；依阿纳尼条约放弃西西里（1295年）', {}),
        ('Frederick III', 1295, 1295, 1337, '1295–1337', '15.1.1296–25.6.1337', 'Regent for his brother from 1291, elected king by the Sicilian parliament (December 1295)', '1291年起为其兄摄政，1295年12月经西西里议会选立为王', {}),
        ('Peter II', 1337, 1337, 1342, '1337–1342', '25.6.1337–15.8.1342', '', '', {}),
        ('Louis', 1342, 1342, 1355, '1342–1355', '15.8.1342–16.10.1355', 'A minor under regents', '幼主，由摄政辅政', {}),
        ('Frederick IV', 1355, 1355, 1377, '1355–1377', '16.10.1355–27.7.1377', 'Frederick the Simple (WorldStatesmen: Frederick III)', '即单纯者腓特烈（WorldStatesmen作腓特烈三世）', {}),
        ('Maria', 1377, 1377, 1401, '1377–25.5.1401', '27.7.1377–25.5.1402', 'The four vicars governed the island in her minority; abducted to Aragon (1379–1392)', '其幼年时由四代理分治全岛；被劫往阿拉贡（1379—1392年）', {}),
        ('Martin I', 1390, 1390, 1409, '1390–1409', '1392–25.7.1409', 'Martin the Younger, king by marriage to Maria (1390), in Sicily from 1392', '即小马丁，以与玛丽亚成婚为王（1390年），1392年起在西西里', {}),
        ('Martin II', 1409, 1409, 1410, '1409–1410', '25.7.1409–31.5.1410', 'Martin the Elder, King of Aragon', '即老马丁，阿拉贡国王', {}),
        ('Ferdinand I', 1412, 1412, 1416, '1412–1416', '30.6.1412–2.4.1416', 'Chosen by the Compromise of Caspe', '由卡斯佩协定选立', {}),
        ('Alfonso V', 1416, 1416, 1458, '1416–1458', '2.4.1416–27.6.1458', 'Alfonso the Magnanimous, King of Aragon and from 1442 of Naples', '即宽宏者阿方索，阿拉贡国王，1442年起兼那不勒斯国王', {}),
        ('John II', 1458, 1458, 1479, '1458–1468', '27.6.1458–19.1.1479', 'King of Aragon; made his son Ferdinand king of Sicily (1468) and kept the crown to his death', '阿拉贡国王；1468年立其子斐迪南为西西里国王，自保王位至卒', {}),
        ('Ferdinand II', 1479, 1468, 1516, '1468–1516', '19.1.1479–23.1.1516', 'Ferdinand the Catholic; co-king with his father from 1468 (enwiki), sole king from 1479', '即天主教徒斐迪南；1468年起与其父共为国王（英文维基），1479年起独为国王', {}),
        ('Joanna', 1516, 1516, 1555, '1516–1555', '', 'Joanna of Castile, kept confined; her son Charles reigned with her', '即卡斯蒂利亚的胡安娜，遭幽禁；其子查理与之并为君主', dict(title_id=QUEEN)),
        ('Charles V', 1516, 1516, 1554, '1516–1554', '23.1.1516–16.1.1556', 'Emperor Charles V; gave Naples and Sicily to his son Philip on his marriage to Mary I (July 1554)', '即皇帝查理五世；其子腓力与玛丽一世成婚时（1554年7月）以那不勒斯与西西里授之', dict(new_name='Charles II', new_zh='查理二世')),
        ('Philip II', 1556, 1554, 1598, '1554–1598', '16.1.1556–13.9.1598', 'Philip II of Spain', '即西班牙腓力二世', dict(new_name='Philip I', new_zh='腓力一世')),
        ('Philip III', 1598, 1598, 1621, '1598–1621', '13.9.1598–31.3.1621', 'Philip III of Spain', '即西班牙腓力三世', dict(new_name='Philip II', new_zh='腓力二世')),
        ('Philip IV', 1621, 1621, 1665, '1621–1665', '31.3.1621–17.9.1665', 'Philip IV of Spain', '即西班牙腓力四世', dict(new_name='Philip III', new_zh='腓力三世')),
        ('Charles II', 1665, 1665, 1700, '1665–1700', '17.9.1665–1.11.1700', 'Charles II of Spain', '即西班牙查理二世', dict(new_name='Charles III', new_zh='查理三世')),
        ('Philip V', 1700, 1700, 1713, '1700–1713', '1.11.1700–21.12.1713', 'Philip V of Spain; his troops reoccupied the island in 1718–1720, against Savoy (P00867)', '即西班牙腓力五世；1718—1720年其军再据该岛以抗萨伏依（P00867）', dict(new_name='Philip IV', new_zh='腓力四世'))]:
    nn = kw.pop('new_name', None); nz = kw.pop('new_zh', None)
    chk(SIC, name, old, s, e, wiki, ws, xe, xz, new_name=nn, new_zh=nz, **kw)
for role, title, en, zh, s, e, wiki, ws, xe, xz, cert in [
        (REG, QRGT, 'Margaret of Navarre', '纳瓦拉的玛格丽特', 1166, 1171, '', '7.5.1166–12.1171', 'Regent for her son William II', '为其子威廉二世摄政', C),
        (REG, RGT, 'Bertold of Hohenburg', '霍恩堡的贝托尔德', 1254, 1257, '', '21.5.1254–1257', 'Regent for Conradin (WorldStatesmen; Manfred took over the regency in 1254 in other accounts)', '为康拉丁摄政（WorldStatesmen；他说谓曼弗雷德于1254年接掌摄政）', PR),
        (REG, RGT, 'Manfred', '曼弗雷德', 1257, 1258, '', '1257–11.8.1258', 'Regent for his nephew Conradin before taking the crown', '称王之前为其侄康拉丁摄政', PR),
        (REG, RGT, 'John of Randazzo', '兰达佐的乔瓦尼', 1342, 1348, '', '15.8.1342–7.4.1348', 'Duke of Randazzo, regent for his nephew Louis', '兰达佐公爵，为其侄路易摄政', C),
        (REG, RGT, 'Blasco II of Alagona', '阿拉戈纳的布拉斯科二世', 1348, 1355, '', '1348–16.10.1355', 'Regent for Louis, the leader of the Catalan faction', '为路易摄政，加泰罗尼亚派之首领', PR),
        (REG, RGT, 'Euphemia of Sicily', '西西里的欧菲米娅', 1355, 1357, '', '16.10.1355–1357', 'Regent for her brother Frederick IV', '为其弟腓特烈四世摄政', PR),
        (REG, QRGT, 'Blanche of Navarre', '纳瓦拉的布兰卡', 1410, 1412, '', '31.5.1410–30.6.1412', 'Martin the Younger\'s widow, vicar-general during the interregnum', '小马丁之遗孀，空位期间为总代理', C)]:
    add(SIC, role, title, en, zh, s, e, wiki, ws, xe, xz, cert=cert)

# --- Angevin Naples: 9 legacy rows (enwiki "List of Neapolitan monarchs"; WorldStatesmen "Italian States P–V": Naples)
for name, old, s, e, wiki, ws, xe, xz, kw in [
        ('Charles I', 1266, 1266, 1285, '6.1.1266–7.1.1285', '=', 'King of Sicily (the island lost in 1282); the Naples list counts him from 1282', '西西里国王（1282年失岛）；那不勒斯列表自1282年计', {}),
        ('Charles II', 1285, 1285, 1309, '7.1.1285–5.5.1309', '7.1.1285–6.5.1309', 'A prisoner in Aragon until 1288', '至1288年为阿拉贡所囚', {}),
        ('Robert the Wise', 1309, 1309, 1343, '5.5.1309–20.1.1343', '6.5.1309–19.1.1343', '', '', {}),
        ('Joanna I', 1343, 1343, 1381, '20.1.1343–12.5.1382', '19.1.1343–26.8.1381', 'Deposed and captured by Charles of Durazzo (1381), killed in prison (1382); end at her deposition (WorldStatesmen)', '为都拉佐的查理所废并俘（1381年），1382年死于狱中；终止年取其被废（WorldStatesmen）', {}),
        ('Louis I of Taranto', 1348, 1348, 1362, '18.8.1348–26.5.1362', '', 'King jure uxoris, Joanna I\'s second husband', '依妻权为王，乔万娜一世之第二任丈夫', {}),
        ('Charles III', 1382, 1381, 1386, '12.5.1382–24.2.1386', '16.7.1381–24.2.1386', 'Charles of Durazzo; took Naples in July 1381 (WorldStatesmen); King of Hungary 1385–1386', '即都拉佐的查理；1381年7月取那不勒斯（WorldStatesmen）；1385—1386年为匈牙利国王', {}),
        ('Ladislaus', 1386, 1386, 1414, '24.2.1386–1390; 1399–6.8.1414', '24.2.1386–6.8.1414', 'His mother Margaret of Durazzo governed in his minority; Louis II of Anjou held Naples 1390–1399', '其幼年时由其母都拉佐的玛格丽特理政；安茹的路易二世于1390—1399年据那不勒斯', {}),
        ('Joanna II', 1414, 1414, 1435, '6.8.1414–2.2.1435', '6.8.1414–11.2.1435', '', '', {}),
        ('René of Anjou', 1435, 1435, 1442, '2.2.1435–2.6.1442', '2.2.1435–12.6.1442', 'A prisoner of Burgundy until 1437; claimed the kingdom until his death (1480)', '至1437年为勃艮第所囚；主张王国至其卒（1480年）', {})]:
    chk(NAPA, name, old, s, e, wiki, ws, xe, xz, **kw)
for role, title, en, zh, s, e, wiki, ws, xe, xz, cert in [
        (RIV, KING, 'Louis the Great', '路易大王', 1347, 1349, '', '12.1347–12.1349', 'Louis I of Hungary, who invaded to avenge his brother Andrew and held Naples in 1348', '即匈牙利之路易一世，为其弟安德烈复仇而入侵，1348年据那不勒斯', C),
        (RIV, KING, 'Louis I of Anjou', '安茹的路易一世', 1382, 1384, '1382–1384', '6.1382–10.1384', 'Adopted heir of Joanna I, crowned at Avignon; died in Apulia', '乔万娜一世之养子继承人，于阿维尼翁加冕；卒于阿普利亚', C),
        (RIV, KING, 'Louis II of Anjou', '安茹的路易二世', 1384, 1417, '1384–1417', '20.9.1384–29.4.1417', 'Crowned in 1389, ruled at Naples 1390–1399', '1389年加冕，1390—1399年治那不勒斯', C),
        (EFF, KING, 'James of Bourbon', '波旁的雅克', 1415, 1416, '', '10.10.1415–10.1416', 'Count of La Marche, Joanna II\'s husband, who held her captive and ruled with the royal title until a rising freed her', '拉马什伯爵，乔万娜二世之夫，囚女王而以国王名号施政，至一次起事使其获释', PR),
        (RIV, KING, 'Louis III of Anjou', '安茹的路易三世', 1424, 1434, '1417–1434', '1424–15.11.1434', 'Adopted heir of Joanna II from 1423, holding Calabria; WorldStatesmen counts his claim from 1424', '1423年起为乔万娜二世之养子继承人，据卡拉布里亚；WorldStatesmen自1424年计其主张', C),
        (REG, QRGT, 'Isabella of Lorraine', '洛林的伊莎贝拉', 1435, 1438, '', '18.10.1435–19.5.1438', 'Regent for her captive husband René', '为被囚之其夫勒内摄政', C)]:
    add(NAPA, role, title, en, zh, s, e, wiki, ws, xe, xz, cert=cert)

# --- Trastámara Naples: 5 legacy rows
for name, old, s, e, wiki, ws, xe, xz, kw in [
        ('Alfonso I', 1442, 1442, 1458, '2.6.1442–27.6.1458', '12.6.1442–27.6.1458', 'Alfonso V of Aragon', '即阿拉贡之阿方索五世', {}),
        ('Ferdinand I', 1458, 1458, 1494, '27.6.1458–25.1.1494', '=', 'Ferrante, natural son of Alfonso', '即费兰特，阿方索之庶子', {}),
        ('Alfonso II', 1494, 1494, 1495, '25.1.1494–23.1.1495', '25.1.1494–21.1.1495', 'Abdicated before the French advance', '于法军进逼前退位', {}),
        ('Ferdinand II', 1495, 1495, 1496, '23.1.1495–7.9.1496', '23.1.1495–22.2.1495; 7.7.1495–7.10.1496', 'Ferrandino; driven out by Charles VIII and back in July 1495', '即费兰迪诺；为查理八世所逐，1495年7月复归', {}),
        ('Frederick', 1496, 1496, 1501, '7.9.1496–1.8.1501', '7.10.1496–2.8.1501', 'Surrendered to Louis XII and received the county of Maine', '降于路易十二，受封曼恩伯国', {})]:
    chk(NAPT, name, old, s, e, wiki, ws, xe, xz, **kw)
add(NAPT, RIV, KING, 'Charles VIII of France', '法国查理八世', 1495, 1495, '', '22.2.1495–7.7.1495', 'Entered Naples and was crowned king; his garrisons surrendered in 1496', '入那不勒斯并加冕为王；其驻军1496年投降', cert=C)

# --- Spanish and Austrian Naples: 8 legacy rows; Charles VI added (D2 a)
for name, old, s, e, wiki, ws, xe, xz, kw in [
        ('Ferdinand III', 1504, 1503, 1516, '31.1.1504–23.1.1516', '14.5.1503–23.1.1516', 'Ferdinand II of Aragon; held Apulia and Calabria from 1501 under the Treaty of Granada', '即阿拉贡之斐迪南二世；依格拉纳达条约自1501年据阿普利亚与卡拉布里亚', {}),
        ('Joanna III', 1516, 1516, 1555, '23.1.1516–12.4.1555', '=', 'Joanna of Castile, kept confined', '即卡斯蒂利亚的胡安娜，遭幽禁', dict(title_id=QUEEN)),
        ('Charles IV', 1516, 1516, 1554, '14.3.1516–25.7.1554', '14.3.1516–16.1.1556', 'Emperor Charles V', '即皇帝查理五世', {}),
        ('Philip I', 1554, 1554, 1598, '25.7.1554–13.9.1598', '16.1.1556–13.9.1598', 'Philip II of Spain', '即西班牙腓力二世', {}),
        ('Philip II', 1598, 1598, 1621, '13.9.1598–31.3.1621', '=', 'Philip III of Spain', '即西班牙腓力三世', {}),
        ('Philip III', 1621, 1621, 1665, '31.3.1621–17.9.1665', '=', 'Philip IV of Spain; the Neapolitan Republic of 1647–1648 recorded (X1023)', '即西班牙腓力四世；1647—1648年那不勒斯共和国另行记录（X1023）', {}),
        ('Charles V', 1665, 1665, 1700, '17.9.1665–1.11.1700', '=', 'Charles II of Spain', '即西班牙查理二世', {}),
        ('Philip IV', 1700, 1700, 1707, '1.11.1700–1713', '16.11.1700–9.1707', 'Philip V of Spain; lost Naples to the Austrians (1707) and claimed it until the Treaty of The Hague (1720)', '即西班牙腓力五世；1707年失那不勒斯于奥军，主张之至海牙条约（1720年）', {})]:
    chk(NAPS, name, old, s, e, wiki, ws, xe, xz, **kw)
add(NAPS, MON, KING, 'Charles VI', '查理六世', 1707, 1734, '11.4.1713–1734', '9.1707–2.6.1734', 'Archduke Charles, the Habsburg claimant "Charles III" of Spain, emperor from 1711; '
    'his army took Naples in July–September 1707 and the Treaty of Rastatt confirmed it (1714); the enwiki list counts him from Utrecht', '即卡洛斯大公，哈布斯堡家族之西班牙王位主张者'
    '“卡洛斯三世”，1711年起为皇帝；其军于1707年7—9月攻取那不勒斯，拉施塔特条约确认之（1714年）；英文维基列表自乌得勒支和约计', src=SWN)

# --- Kingdom of Sardinia (added, D1 a): 18 rows (enwiki "List of Sardinian monarchs"; WorldStatesmen: the chronology of Sardinia and the kings of
#     Aragon and Spain, as checked in S273). Names and numbers as in the Crown of Aragon's rows (P00539).
for role, title, en, zh, s, e, wiki, ws, xe, xz in [
        (MON, KING, 'James II', '海梅二世', 1323, 1327, '1323–1327', '12.6.1323–5.11.1327', 'James II of Aragon; Sardinia occupied from June 1323', '即阿拉贡之海梅二世；1323年6月起占据撒丁'),
        (MON, KING, 'Alfonso IV', '阿方索四世', 1327, 1336, '1327–1336', '5.11.1327–24.1.1336', 'The conqueror of the island as infante', '为王子时征服该岛'),
        (MON, KING, 'Peter IV', '佩德罗四世', 1336, 1387, '1336–1387', '24.1.1336–5.1.1387', 'Called the first Sardinian parliament (1355)', '召开首届撒丁议会（1355年）'),
        (MON, KING, 'John I', '胡安一世', 1387, 1396, '1387–1396', '5.1.1387–19.5.1396', '', ''),
        (MON, KING, 'Martin', '马丁', 1396, 1410, '1396–1410', '19.5.1396–31.5.1410', 'Martin the Elder; his son Martin the Younger won at Sanluri (1409)', '即老马丁；其子小马丁胜于桑卢里（1409年）'),
        (MON, KING, 'Ferdinand I', '斐迪南一世', 1412, 1416, '1412–1416', '5.8.1412–2.4.1416', 'Chosen at Caspe', '于卡斯佩选立'),
        (MON, KING, 'Alfonso V', '阿方索五世', 1416, 1458, '1416–1458', '2.4.1416–27.6.1458', 'Bought Arborea (1420)', '购得阿尔博雷亚（1420年）'),
        (MON, KING, 'John II', '胡安二世', 1458, 1479, '1458–1479', '27.6.1458–19.1.1479', '', ''),
        (MON, KING, 'Ferdinand II', '斐迪南二世', 1479, 1516, '1479–1516', '19.1.1479–23.1.1516', 'Dropped Corsica from the title (1479)', '去王号中之科西嘉（1479年）'),
        (MON, QUEEN, 'Joanna', '胡安娜', 1516, 1555, '1516–1555', '23.1.1516–12.4.1555', 'Joanna of Castile, kept confined; her son Charles reigned with her', '即卡斯蒂利亚的胡安娜，遭幽禁；其子查理与之并为君主'),
        (MON, KING, 'Charles I', '查理一世', 1516, 1556, '1516–1556', '23.1.1516–16.1.1556', 'Emperor Charles V', '即皇帝查理五世'),
        (MON, KING, 'Philip I', '腓力一世', 1556, 1598, '1556–1598', '16.1.1556–13.9.1598', 'Philip II of Spain', '即西班牙腓力二世'),
        (MON, KING, 'Philip II', '腓力二世', 1598, 1621, '1598–1621', '13.9.1598–31.3.1621', 'Philip III of Spain', '即西班牙腓力三世'),
        (MON, KING, 'Philip III', '腓力三世', 1621, 1665, '1621–1665', '31.3.1621–17.9.1665', 'Philip IV of Spain', '即西班牙腓力四世'),
        (MON, KING, 'Charles II', '查理二世', 1665, 1700, '1665–1700', '17.9.1665–1.11.1700', '', ''),
        (MON, KING, 'Philip IV', '腓力四世', 1700, 1708, '1700–1708', '1.11.1700–13.8.1708', 'Philip V of Spain', '即西班牙腓力五世'),
        (MON, KING, 'Charles III', '查理三世', 1708, 1717, '1708–1720', '13.8.1708–30.9.1717', 'Emperor Charles VI, the Habsburg claimant; his rule ended with the Spanish reconquest (1717), and he ceded the island to Savoy (1720)',
         '即皇帝查理六世，哈布斯堡家族之王位主张者；西班牙复取该岛（1717年）而其统治终，1720年以岛让予萨伏依'),
        (MON, KING, 'Philip IV', '腓力四世', 1717, 1720, '', '30.9.1717–17.2.1720', 'Philip V of Spain again, holding the island by his reconquest until the Treaty of The Hague', '再为西班牙腓力五世，以复取而据岛至海牙条约')]:
    add(SAR, role, title, en, zh, s, e, wiki, ws, xe, xz, src=SWB if wiki else ';'.join((W, WI, BR)))

# --- Austrian Sicily (added, D3 a): 1 row
add(SIA, MON, KING, 'Charles IV', '查理四世', 1720, 1735, '1720–1735', '2.8.1718–7.1735', 'Emperor Charles VI; recognised king of Sicily by the Treaty of London (2 August 1718), '
    'his troops held the island from 1720 until the Bourbon conquest', '即皇帝查理六世；伦敦条约（1718年8月2日）承认其为西西里国王，其军自1720年据岛至波旁征服', src=SWB)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows over every span; legacy rows replaced
OLD = (SIC, NAPA, NAPT, NAPS)
ALL = (SIC, NAPA, NAPT, NAPS, SAR, SIA)
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
SRC = {SIC: SWB, NAPA: SW, NAPT: SW, NAPS: SWN, SAR: SWB, SIA: SWB}
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])

# government type: one row per span (the kingdoms kept their parliaments; no change of type inside a span)
for pid_, s, e, nen, nzh in [
        (SIC, 1130, 1266, 'Hereditary monarchy with a royal curia, justiciars and the dīwān; the Constitutions of Melfi (1231)', '设王廷、大法官与迪万之世袭君主制；梅尔菲宪章（1231年）'),
        (SIC, 1282, 1713, 'Monarchy with a parliament of three arms (from 1282), ruled through viceroys from 1412', '设三院议会（1282年起）之君主制，1412年起由总督治理'),
        (NAPA, 1266, 1442, 'Hereditary monarchy with the great officers of the realm and a feudal parliament', '设王国大臣与封建议会之世袭君主制'),
        (NAPT, 1442, 1501, 'Hereditary monarchy; the Sommaria and the Sacro Regio Consiglio of Alfonso I', '世袭君主制；阿方索一世之审计院与神圣王家会议'),
        (NAPS, 1503, 1734, 'Monarchy under viceroys with the Collateral Council and a parliament (summoned until 1642)', '总督治下设辅政院与议会（召集至1642年）之君主制'),
        (SAR, 1323, 1720, 'Monarchy under viceroys with the Stamenti (from 1355) and the Reale Udienza (from 1564)', '总督治下设三级议会（1355年起）与王家法院（1564年起）之君主制'),
        (SIA, 1720, 1735, 'Monarchy under Habsburg viceroys with the Sicilian parliament', '哈布斯堡总督治下设西西里议会之君主制')]:
    A(pid_, 'government_type', 'gov.mon', '', s, e, nen, nzh, primary=T if not (pid_ == SIC and s == 1282) else F)

# religion
for pid_, spans_ in ((SIC, ((1130, 1266), (1282, 1713))), (NAPA, ((1266, 1442),)), (NAPT, ((1442, 1501),)), (NAPS, ((1503, 1734),)), (SAR, ((1323, 1720),)), (SIA, ((1720, 1735),))):
    for i, (a_, b_) in enumerate(spans_):
        A(pid_, 'religion', 'rel.catholicism', 'official', a_, b_, 'Catholic Christianity; the kingdom a papal fief' if pid_ in (SIC, NAPA, NAPT, NAPS, SIA) else 'Catholic Christianity',
          '天主教；王国为教廷采邑' if pid_ in (SIC, NAPA, NAPT, NAPS, SIA) else '天主教', primary=T if i == 0 else F)
A(SIC, 'religion', 'rel.islam', 'minor', 1130, 1246, 'The Muslims of western Sicily, deported to Lucera by Frederick II (1220s–1246)', '西西里西部之穆斯林，腓特烈二世时迁往卢切拉（1220年代—1246年）', cert=PR, primary=F)
A(SIC, 'religion', 'rel.eastern_orthodoxy', 'minor', 1130, 1266, 'Greek-rite Christians of eastern Sicily and Calabria', '西西里东部与卡拉布里亚之希腊礼基督徒', cert=PR, primary=F)
A(SIC, 'religion', 'rel.judaism', 'minor', 1130, 1266, 'Jewish communities', '犹太社群', cert=PR, primary=F)
A(SIC, 'religion', 'rel.judaism', 'minor', 1282, 1492, 'Jewish communities until the expulsion of 1492', '犹太社群，至1492年驱逐', cert=PR, primary=F)
A(NAPA, 'religion', 'rel.islam', 'minor', 1266, 1300, 'The Muslim colony of Lucera until Charles II destroyed it (1300)', '卢切拉之穆斯林聚落，至查理二世毁之（1300年）', cert=C, primary=F)
A(NAPA, 'religion', 'rel.judaism', 'minor', 1266, 1442, 'Jewish communities', '犹太社群', cert=PR, primary=F)
A(NAPT, 'religion', 'rel.judaism', 'minor', 1442, 1501, 'Jewish communities, joined by refugees from Spain (1492)', '犹太社群，1492年西班牙难民来附', cert=PR, primary=F)
A(NAPS, 'religion', 'rel.judaism', 'minor', 1503, 1541, 'Jewish communities until the expulsions of 1510 and 1541', '犹太社群，至1510与1541年驱逐', cert=PR, primary=F)
A(SAR, 'religion', 'rel.judaism', 'minor', 1323, 1492, 'Jewish communities of Cagliari and Alghero until the expulsion of 1492', '卡利亚里与阿尔盖罗之犹太社群，至1492年驱逐', cert=PR, primary=F)

# ethnic groups
for pid_, val, role, s, e, nen, nzh, cert, prim in [
        (SIC, 'eth.norman', 'ruling', 1130, 1194, 'The Hauteville kings and the Norman and Frankish barons', '欧特维尔家族诸王与诺曼、法兰克贵族', C, T),
        (SIC, 'eth.german', 'ruling', 1194, 1266, 'The Hohenstaufen kings with German and Sicilian officials', '霍亨施陶芬家族诸王及德意志与西西里官员', C, F),
        (SIC, 'eth.catalan', 'ruling', 1282, 1412, 'The house of Barcelona and the Catalan and Aragonese barons', '巴塞罗那家族与加泰罗尼亚、阿拉贡贵族', C, F),
        (SIC, 'eth.spaniard', 'ruling', 1412, 1713, 'The Trastámara, Habsburg and Bourbon kings and their Spanish viceroys, with the Sicilian baronage', '特拉斯塔马拉、哈布斯堡与波旁诸王及其西班牙总督，兼西西里贵族', C, F),
        (SIC, 'eth.italian', 'majority', 1130, 1266, 'Latin Christians of Sicily and the mainland, with Greeks and Arabs in Sicily (a call)', '西西里与大陆之拉丁基督徒，西西里兼有希腊人与阿拉伯人（判定）', PR, F),
        (SIC, 'eth.arab', 'minor', 1130, 1246, 'The Arabic-speaking Muslims of Sicily', '西西里之讲阿拉伯语之穆斯林', PR, F),
        (SIC, 'eth.greek', 'minor', 1130, 1266, 'Greeks of eastern Sicily and Calabria', '西西里东部与卡拉布里亚之希腊人', PR, F),
        (SIC, 'eth.italian', 'majority', 1282, 1713, 'Sicilians', '西西里人', PR, F),
        (NAPA, 'eth.french', 'ruling', 1266, 1442, 'The Capetian Angevin and Valois-Anjou kings and their French and Provençal nobles', '卡佩安茹与瓦卢瓦—安茹诸王及其法国、普罗旺斯贵族', C, T),
        (NAPA, 'eth.italian', 'majority', 1266, 1442, 'Neapolitans, Apulians and Calabrians, with Greek and Albanian villages', '那不勒斯人、阿普利亚人与卡拉布里亚人，兼有希腊与阿尔巴尼亚村落', PR, F),
        (NAPT, 'eth.catalan', 'ruling', 1442, 1501, 'The Aragonese Trastámara with Catalan and Aragonese officials beside the Neapolitan baronage', '阿拉贡特拉斯塔马拉家族及加泰罗尼亚与阿拉贡官员，兼那不勒斯贵族', C, T),
        (NAPT, 'eth.italian', 'majority', 1442, 1501, 'Neapolitans, Apulians and Calabrians, with Albanian settlers', '那不勒斯人、阿普利亚人与卡拉布里亚人，兼有阿尔巴尼亚移民', PR, F),
        (NAPS, 'eth.spaniard', 'ruling', 1503, 1707, 'The Spanish kings and viceroys, with the Neapolitan nobility in the Collateral Council and the seggi', '西班牙诸王与总督，兼辅政院与贵族区之那不勒斯贵族', C, T),
        (NAPS, 'eth.austrian_german', 'ruling', 1707, 1734, 'The Habsburg emperor and his Austrian, German and Spanish viceroys and officials', '哈布斯堡皇帝及其奥地利、德意志与西班牙籍总督与官员', C, F),
        (NAPS, 'eth.italian', 'majority', 1503, 1734, 'Neapolitans and the peoples of the southern provinces', '那不勒斯人与南部诸省之民', PR, F),
        (SAR, 'eth.catalan', 'ruling', 1323, 1479, 'The Catalan and Aragonese kings, viceroys and feudatories', '加泰罗尼亚与阿拉贡之国王、总督与封臣', C, T),
        (SAR, 'eth.spaniard', 'ruling', 1479, 1708, 'The Spanish kings and viceroys with the Catalan-Aragonese and Sardinian nobility', '西班牙诸王与总督，兼加泰罗尼亚—阿拉贡与撒丁贵族', C, F),
        (SAR, 'eth.austrian_german', 'ruling', 1708, 1717, 'The Habsburg claimant\'s viceroys', '哈布斯堡王位主张者之总督', PR, F),
        (SAR, 'eth.spaniard', 'ruling', 1717, 1720, 'Philip V\'s viceroy and garrison', '腓力五世之总督与驻军', C, F),
        (SAR, 'eth.sardinian', 'majority', 1323, 1720, 'Sardinians, with Catalan settlers at Cagliari and Alghero', '撒丁人，卡利亚里与阿尔盖罗有加泰罗尼亚移民', PR, F),
        (SIA, 'eth.austrian_german', 'ruling', 1720, 1735, 'The Habsburg emperor and his viceroys', '哈布斯堡皇帝及其总督', C, T),
        (SIA, 'eth.italian', 'majority', 1720, 1735, 'Sicilians', '西西里人', PR, F)]:
    A(pid_, 'ethnic_group', val, role, s, e, nen, nzh, cert=cert, primary=prim)

# languages
for pid_, val, role, s, e, nen, nzh, cert, prim in [
        (SIC, 'lang.latin', 'official', 1130, 1266, 'Latin of the royal charters', '王室特许状之拉丁语', C, T),
        (SIC, 'lang.ancient_greek', 'official', 1130, 1194, 'Greek of the Norman chancery', '诺曼文书院之希腊语', C, F),
        (SIC, 'lang.arabic', 'official', 1130, 1194, 'Arabic of the dīwān and the royal inscriptions', '迪万与王家铭文之阿拉伯语', C, F),
        (SIC, 'lang.sicilian', 'predominant', 1130, 1266, 'Sicilian and the Romance of the mainland, with Greek and Arabic in Sicily (a call)', '西西里语与大陆之罗曼语，西西里兼用希腊语与阿拉伯语（判定）', PR, F),
        (SIC, 'lang.latin', 'official', 1282, 1713, 'Latin of the chancery and parliament', '文书院与议会之拉丁语', C, F),
        (SIC, 'lang.catalan', 'official', 1282, 1412, 'Catalan of the Aragonese court', '阿拉贡宫廷之加泰罗尼亚语', PR, F),
        (SIC, 'lang.sicilian', 'official', 1350, 1543, 'Sicilian in the chancery and parliament until Tuscan Italian replaced it', '文书院与议会所用之西西里语，至为托斯卡纳意大利语所取代', PR, F),
        (SIC, 'lang.spanish', 'official', 1516, 1713, 'Spanish of the viceregal government', '总督政府之西班牙语', PR, F),
        (SIC, 'lang.sicilian', 'predominant', 1282, 1713, 'Sicilian', '西西里语', PR, F),
        (NAPA, 'lang.latin', 'official', 1266, 1442, 'Latin of the chancery', '文书院之拉丁语', C, T),
        (NAPA, 'lang.french', 'official', 1266, 1381, 'French of the Angevin court', '安茹宫廷之法语', PR, F),
        (NAPA, 'lang.neapolitan', 'predominant', 1266, 1442, 'Neapolitan and the other southern dialects', '那不勒斯语及南方诸方言', PR, F),
        (NAPT, 'lang.latin', 'official', 1442, 1501, 'Latin of the humanist chancery', '人文主义文书院之拉丁语', C, T),
        (NAPT, 'lang.catalan', 'official', 1442, 1458, 'Catalan of Alfonso\'s court', '阿方索宫廷之加泰罗尼亚语', PR, F),
        (NAPT, 'lang.neapolitan', 'official', 1458, 1501, 'Neapolitan in Ferrante\'s chancery', '费兰特文书院所用之那不勒斯语', PR, F),
        (NAPT, 'lang.neapolitan', 'predominant', 1442, 1501, 'Neapolitan', '那不勒斯语', PR, F),
        (NAPS, 'lang.latin', 'official', 1503, 1734, 'Latin of the courts', '法庭之拉丁语', C, T),
        (NAPS, 'lang.spanish', 'official', 1503, 1707, 'Spanish of the viceregal government', '总督政府之西班牙语', C, F),
        (NAPS, 'lang.italian', 'official', 1503, 1734, 'Tuscan Italian of the administration and letters', '行政与文学所用之托斯卡纳意大利语', PR, F),
        (NAPS, 'lang.neapolitan', 'predominant', 1503, 1734, 'Neapolitan', '那不勒斯语', PR, F),
        (SAR, 'lang.latin', 'official', 1323, 1720, 'Latin of the chancery', '文书院之拉丁语', C, T),
        (SAR, 'lang.catalan', 'official', 1323, 1720, 'Catalan of the government and the towns, giving way to Castilian in the 17th century', '政府与城镇所用之加泰罗尼亚语，17世纪让位于卡斯蒂利亚语', C, F),
        (SAR, 'lang.spanish', 'official', 1600, 1720, 'Castilian Spanish of the viceregal government', '总督政府之卡斯蒂利亚西班牙语', PR, F),
        (SAR, 'lang.sardinian', 'predominant', 1323, 1720, 'Sardinian, with Catalan at Alghero and Corsican-Sardinian dialects in the north', '撒丁语，阿尔盖罗用加泰罗尼亚语，北部有科西嘉—撒丁方言', PR, F),
        (SIA, 'lang.italian', 'official', 1720, 1735, 'Italian and Latin of the administration', '行政所用之意大利语与拉丁语', PR, T),
        (SIA, 'lang.sicilian', 'predominant', 1720, 1735, 'Sicilian', '西西里语', PR, F)]:
    A(pid_, 'language', val, role, s, e, nen, nzh, cert=cert, primary=prim)

# capitals (seats of the court or the viceroy)
for pid_, pl, s, e, nen, nzh, cert, prim in [
        (SIC, 'place.palermo', 1130, 1266, 'Palermo, seat of the Norman court; Frederick II\'s court travelled', '巴勒莫，诺曼宫廷之驻地；腓特烈二世之宫廷巡行', C, T),
        (SIC, 'place.palermo', 1282, 1713, 'Palermo; the Aragonese kings often resided at Catania and Messina, the viceroys alternated with Messina', '巴勒莫；阿拉贡诸王常驻卡塔尼亚与墨西拿，总督与墨西拿轮驻', PR, F),
        (NAPA, 'place.naples', 1266, 1442, 'Naples (Castel Nuovo)', '那不勒斯（新堡）', C, T),
        (NAPT, 'place.naples', 1442, 1501, 'Naples', '那不勒斯', C, T),
        (NAPS, 'place.naples', 1503, 1734, 'Naples, seat of the viceroy', '那不勒斯，总督驻地', C, T),
        (SAR, 'place.cagliari', 1323, 1720, 'Cagliari (Castel di Castro), seat of the viceroy; Bonaria 1324–1326', '卡利亚里（卡斯特罗堡），总督驻地；1324—1326年为博纳里亚', C, T),
        (SIA, 'place.palermo', 1720, 1735, 'Palermo, seat of the viceroy', '巴勒莫，总督驻地', C, T)]:
    A(pid_, 'capital', pl, 'seat', s, e, nen, nzh, cert=cert, primary=prim)

# ------------------------------------------------------------------ 6. names, relations, unions
for pid_, typ, en, zh, s, e, nen, nzh in [
        (NAPA, 'official', 'Kingdom of Sicily', '西西里王国', 1266, 1442, 'The official name (Regnum Siciliae, citra Pharum after 1282); "Kingdom of Naples" is modern usage', '官方名称（拉丁语Regnum Siciliae，1282年后为灯塔此侧）；“那不勒斯王国”为今通称'),
        (NAPT, 'official', 'Kingdom of Sicily', '西西里王国', 1442, 1501, 'The official name (Regnum Siciliae citra Pharum)', '官方名称（灯塔此侧之西西里王国）'),
        (NAPS, 'official', 'Kingdom of Sicily', '西西里王国', 1503, 1734, 'The official name (Regnum Siciliae citra Pharum); "Regno di Napoli" in common use', '官方名称（灯塔此侧之西西里王国）；通称那不勒斯王国'),
        (SAR, 'official', 'Kingdom of Sardinia and Corsica', '撒丁与科西嘉王国', 1323, 1479, 'Regnum Sardiniae et Corsicae, the papal grant of 1297; Corsica, held by Genoa, dropped from the title by Ferdinand II', '撒丁与科西嘉王国，1297年教廷之授予；热那亚所据之科西嘉为斐迪南二世自王号中删去')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SW, note_en=nen, note_zh=nzh)

d.delete_relation(ARB, ARA, 'merged_into', '1420', reason='Arborea\'s lands joined the Kingdom of Sardinia, a polity from S274 (D1 a)', source=SWB)
REL = [((ARB, SAR, 'merged_into'), dict(start='1420', certainty=C, source=SWB, note_en='William of Narbonne sold his rights to Alfonso V for 100,000 florins; his lands joined the kingdom',
                                         note_zh='纳博讷之威廉以十万弗罗林将权利售予阿方索五世；其地并入王国')),
       ((SAR, ITA_K, 'succeeded_by'), dict(start='1720', certainty=C, source=SWB, note_en='The Treaty of The Hague gave Sardinia to Victor Amadeus II, who took the royal style of Sardinia',
                                            note_zh='海牙条约以撒丁予维托里奥·阿梅迪奥二世，其取撒丁国王称号')),
       ((SAVSIC, SIA, 'succeeded_by'), dict(start='1720', certainty=C, source=SWB, note_en='The Treaty of The Hague: Sicily exchanged for Sardinia', note_zh='海牙条约：以西西里换撒丁')),
       ((SIA, BSIC, 'succeeded_by'), dict(start='1735', certainty=C, source=SWB, note_en='Charles of Bourbon\'s conquest (R2)', note_zh='波旁之卡洛斯征服（R2）')),
       ((NAPS, BNAP, 'succeeded_by'), dict(certainty=C, source=SWN, note_en='Charles of Bourbon\'s conquest (1734, R2); the data counts the Bourbon kingdom from 1735 (B20), so the year is left empty (V10)',
                                           note_zh='波旁之卡洛斯征服（1734年，R2）；本数据自1735年计波旁王国（B20），故年份留空（V10）'))]
for args, kw in REL:
    d.add_relation(*args, **kw)

U = d.add_union('Sardinia under the Aragonese and Spanish crowns', '阿拉贡与西班牙王冠治下之撒丁',
                [(SAR, 1323, 1708, 'A separate kingdom under viceroys, administered by the Council of Aragon', '由总督治理之独立王国，隶阿拉贡御前会议'),
                 (ARA, 1323, 1708, 'The kings of Aragon, kings of Sardinia', '阿拉贡诸王兼撒丁国王'),
                 (CAS, 1516, 1708, 'The kings of Spain from Charles I', '查理一世以降之西班牙诸王'),
                 (SAR, 1717, 1720, 'Philip V\'s reconquest', '腓力五世之复取'), (CAS, 1717, 1720, 'Philip V', '腓力五世')],
                source=SWB, note_en='The kings of Aragon and then of Spain were kings of Sardinia, ruling through viceroys at Cagliari, until the Habsburg conquest (1708) and again '
                'during Philip V\'s reconquest (1717–1720).', note_zh='阿拉贡继以西班牙诸王兼撒丁国王，经驻卡利亚里之总督施政，至哈布斯堡征服（1708年），腓力五世复取时（1717—1720年）再然。')
assert U == 'U0106', U
for uid, pid_, s, e, nen, nzh in [
        ('U0006', ARA, 1516, 1713, 'The Spanish kings were kings of Aragon and Sicily', '西班牙诸王兼阿拉贡与西西里国王'),
        ('U0015', ARA, 1516, 1707, 'The Spanish kings were kings of Aragon and Naples', '西班牙诸王兼阿拉贡与那不勒斯国王'),
        ('U0028', NAPS, 1707, 1734, 'Naples under Charles VI (D2 a)', '查理六世治下之那不勒斯（D2 a）'),
        ('U0028', SAR, 1708, 1717, 'Sardinia under Charles VI', '查理六世治下之撒丁'),
        ('U0028', SIA, 1720, 1735, 'Sicily under Charles VI', '查理六世治下之西西里'),
        ('U0040', SAR, 1556, 1558, 'Philip, King of Aragon from January 1556, was King of Sardinia', '腓力自1556年1月为阿拉贡国王，兼撒丁国王')]:
    d.add_union_member(uid, pid_, s, e, nen, nzh, source=SWB)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs_, p, py, pen, pzh, **kw):
    return M(a, ay, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, pen, pzh, **{**G, **kw})
KS, KN = 'Kingdom of Sicily', 'Kingdom of Naples'
ISL = ('the island with Malta and Pantelleria; estimate', '本岛及马耳他与潘泰莱里亚；估计')
ISL2 = ('the island and Pantelleria, Malta ceded in 1530; estimate', '本岛及潘泰莱里亚，马耳他1530年割出；估计')
NAPE = ('the mainland kingdom (Cliopatria "Kingdom of Naples" 68.7 for 1285–1501) with the State of the Presidi from 1557; estimate',
        '大陆王国（Cliopatria“Kingdom of Naples”1285—1501年为6.87万）及1557年起之驻军国；估计')
SARD = ('the island; estimate', '全岛；估计')
MEAS = {
  SIC: [MG(91.98, 1150, KS, '1147–1201', 2.5, 1150, 'the island and the mainland', '本岛与大陆'),
        MG(91.79, 1220, KS, '1202–1259', 2.8, 1220, 'the island and the mainland', '本岛与大陆'),
        MG(91.62, 1260, KS, '1260–1271', 2.9, 1260, 'the island and the mainland', '本岛与大陆'),
        M(25.9, 1290, *ISL, 0.85, 1290, 'the island before the wars', '战前之本岛'),
        MG(22.88, 1330, KS, '1305–1374', 0.6, 1330, 'before the Black Death', '黑死病之前'),
        MG(22.88, 1380, KS, '1375–1384', 0.35, 1380, 'after the plagues', '瘟疫之后'),
        M(25.9, 1480, *ISL, 0.6, 1500, 'about 1500', '约1500年'),
        M(25.6, 1570, *ISL2, 1.0, 1570, 'the census figures of the 1570s', '1570年代之户口数'),
        M(25.6, 1650, *ISL2, 1.1, 1650, 'the mid-17th century', '17世纪中叶'),
        M(25.6, 1705, *ISL2, 1.15, 1713, 'about 1713 (the count of 1714 gave about 1.14 million)', '约1713年（1714年计数约114万）')],
  NAPA: [MG(91.83, 1275, KS, '1272–1278', 3.3, 1275, 'the mainland and the island', '大陆与本岛'),
         MG(68.69, 1300, KN, '1285–1449', 2.5, 1300, 'the mainland', '大陆'),
         MG(68.69, 1330, KN, '1285–1449', 2.6, 1330, 'before the Black Death', '黑死病之前'),
         MG(68.69, 1360, KN, '1285–1449', 1.8, 1360, 'after the Black Death', '黑死病之后'),
         MG(68.69, 1400, KN, '1285–1449', 1.6, 1400, 'about 1400', '约1400年'),
         MG(68.69, 1425, KN, '1285–1449', 1.7, 1425, 'about 1425', '约1425年'),
         MG(68.69, 1440, KN, '1285–1449', 1.75, 1440, 'about 1440', '约1440年')],
  NAPT: [MG(68.69, 1445, KN, '1285–1449', 1.8, 1445, 'the hearth count of 1443', '1443年户口统计'),
         MG(68.69, 1480, KN, '1459–1496', 2.0, 1480, 'about 1480', '约1480年'),
         MG(68.69, 1500, KN, '1497–1501', 2.1, 1500, 'about 1500', '约1500年')],
  NAPS: [M(69, 1510, *NAPE, 2.2, 1510, 'about 1510', '约1510年'),
         M(69.3, 1560, *NAPE, 2.9, 1560, 'the hearth counts of the 16th century', '16世纪户口统计'),
         M(69.3, 1650, *NAPE, 3.0, 1640, 'before the plague of 1656', '1656年瘟疫之前'),
         M(69.3, 1705, *NAPE, 2.6, 1700, 'about 1700', '约1700年'),
         M(69.3, 1720, *NAPE, 3.0, 1730, 'about 1730', '约1730年')],
  SAR: [M(13, 1340, 'Cagliari, Gallura, Sassari and Alghero; Arborea held the rest; estimate', '卡利亚里、加卢拉、萨萨里与阿尔盖罗；其余为阿尔博雷亚所据；估计', 0.2, 1340, 'the royal lands', '王室所领之地'),
        M(8, 1380, 'reduced to Cagliari and Alghero (1368–1388) and recovered after Sanluri; estimate', '退守卡利亚里与阿尔盖罗（1368—1388年），桑卢里之后收复；估计', 0.1, 1380, 'the royal lands after the plagues', '瘟疫后之王室所领之地'),
        M(24, 1480, 'the island after the purchase of Arborea (1420); estimate', '购得阿尔博雷亚（1420年）后之全岛；估计', 0.15, 1485, 'the hearth count of 1485', '1485年户口统计'),
        M(24.1, 1580, *SARD, 0.27, 1589, 'the count of 1589', '1589年计数'),
        M(24.1, 1650, *SARD, 0.26, 1678, 'the count of 1678, after the plague of 1652–1656', '1678年计数，1652—1656年瘟疫之后'),
        M(24.1, 1705, *SARD, 0.27, 1700, 'about 1700', '约1700年'),
        M(24.1, 1712, *SARD, 0.28, 1712, 'about 1712', '约1712年'),
        M(24.1, 1718, *SARD, 0.29, 1718, 'about 1718', '约1718年')],
  SIA: [M(25.6, 1725, *ISL2, 1.2, 1725, 'about 1725', '约1725年')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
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

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Assizes of Ariano', '阿里亚诺法令', 'evt.reform', 1140, 1140, [(SIC, 'party', '')], 'Roger II\'s law code for the kingdom, issued at Ariano (1140).', '罗杰二世于阿里亚诺颁布之王国法典（1140年）。', dict(source=SW, wikidata='Q742256')),
    ('Treaty of Benevento', '贝内文托条约', 'evt.treaty', 1156, 1156, [(SIC, 'party', ''), (PAP, 'party', '')], 'Pope Adrian IV recognised William I as king of Sicily, Apulia and Capua (June 1156).',
     '教宗阿德里安四世承认威廉一世为西西里、阿普利亚与卡普阿国王（1156年6月）。', dict(source=SW, wikidata='Q1566410')),
    ('Henry VI\'s conquest of the Kingdom of Sicily', '亨利六世征服西西里王国', 'evt.invasion', 1194, 1194, [(SIC, 'party', PH_), (HRE, 'party', '')],
     'After Tancred\'s death Emperor Henry VI took the kingdom and was crowned at Palermo (25 December 1194).', '坦克雷德卒后，皇帝亨利六世取王国并于巴勒莫加冕（1194年12月25日）。', dict(source=SW)),
    ('Constitutions of Melfi', '梅尔菲宪章', 'evt.constitution', 1231, 1231, [(SIC, 'party', '')], 'Frederick II\'s code of laws for the Kingdom of Sicily (September 1231).', '腓特烈二世为西西里王国所颁之法典（1231年9月）。',
     dict(source=SW, wikidata='Q549684')),
    ('Battle of Benevento', '贝内文托战役', 'evt.battle', 1266, 1266, [(SIC, 'party', EN_), (NAPA, 'party', ST_), (PAP, 'party', '')], 'Charles of Anjou defeated and killed Manfred (26 February 1266) and took the kingdom.',
     '安茹之查理击败并杀死曼弗雷德（1266年2月26日），夺得王国。', dict(source=SW, wikidata='Q283062')),
    ('Battle of Tagliacozzo', '塔利亚科佐战役', 'evt.battle', 1268, 1268, [(NAPA, 'party', '')], 'Charles I defeated Conradin (23 August 1268), who was beheaded at Naples.', '查理一世击败康拉丁（1268年8月23日），后者于那不勒斯被斩首。',
     dict(source=SW, wikidata='Q1894062')),
    ('Peace of Caltabellotta', '卡尔塔贝洛塔和约', 'evt.treaty', 1302, 1302, [(SIC, 'party', PH_), (NAPA, 'party', '')],
     'Ended the War of the Vespers (31 August 1302): Frederick III kept the island as King of Trinacria and Charles II the mainland.', '结束晚祷战争（1302年8月31日）：腓特烈三世以特里纳克里亚国王保有本岛，查理二世保有大陆。',
     dict(source=SW, wikidata='Q661425')),
    ('Black Death in Italy', '意大利黑死病', 'evt.epidemic', 1347, 1348, [(SIC, 'affected', ''), (NAPA, 'affected', '')], 'The plague reached Messina in October 1347 and spread through Italy in 1348.',
     '瘟疫于1347年10月抵墨西拿，1348年遍及意大利。', dict(source=W, wikidata='Q91702918')),
    ('Western Schism', '天主教会大分裂', 'evt.religious', 1378, 1417, [(NAPA, 'party', '')], 'Joanna I backed the Avignon pope; Urban VI deposed her and crowned Charles of Durazzo (1381).',
     '乔万娜一世支持阿维尼翁教宗；乌尔班六世废之并为都拉佐的查理加冕（1381年）。', dict(source=SW, wikidata='Q26189')),
    ('Charles of Durazzo\'s conquest of Naples', '都拉佐的查理征服那不勒斯', 'evt.invasion', 1381, 1381, [(NAPA, 'party', PH_)], 'Charles of Durazzo took Naples (16 July 1381) and captured Joanna I.',
     '都拉佐的查理攻取那不勒斯（1381年7月16日）并俘乔万娜一世。', dict(source=SW)),
    ('Battle of Ponza (1435)', '蓬扎海战（1435年）', 'evt.battle', 1435, 1435, [(NAPA, 'party', ''), (ARA, 'party', ''), (GEN, 'party', '')], 'The Genoese fleet defeated and captured Alfonso V (5 August 1435).',
     '热那亚舰队击败并俘获阿方索五世（1435年8月5日）。', dict(source=W, wikidata='Q2274566')),
    ('Aragonese conquest of Naples', '阿拉贡征服那不勒斯', 'evt.war', 1435, 1442, [(NAPA, 'party', EN_), (NAPT, 'party', ST_), (ARA, 'party', '')],
     'Alfonso V\'s war against René of Anjou, ending with the capture of Naples (2 June 1442).', '阿方索五世对安茹的勒内之战，以攻取那不勒斯（1442年6月2日）告终。', dict(source=SW, wikidata='Q20100434')),
    ('Ottoman conquest of Otranto', '奥斯曼攻取奥特朗托', 'evt.invasion', 1480, 1481, [(NAPT, 'affected', ''), (OTT, 'party', '')], 'An Ottoman force took and held Otranto (August 1480 – September 1481).',
     '奥斯曼军攻取并据守奥特朗托（1480年8月—1481年9月）。', dict(source=SW, wikidata='Q695198')),
    ('Conspiracy of the Barons', '男爵阴谋', 'evt.revolt', 1485, 1486, [(NAPT, 'party', '')], 'The great barons rose against Ferdinand I with papal support and were crushed.', '大贵族得教宗支持起兵反斐迪南一世，被镇压。',
     dict(source=SW, wikidata='Q21187236')),
    ('Italian War of 1494–1495', '1494—1495年意大利战争', 'evt.war', 1494, 1495, [(NAPT, 'party', PH_), (FRA, 'party', '')], 'Charles VIII\'s march on Naples (February 1495) and his retreat after Fornovo.',
     '查理八世进军那不勒斯（1495年2月）及福尔诺沃之战后之撤退。', dict(source=SW, wikidata='Q1355145')),
    ('Treaty of Granada (1500)', '格拉纳达条约（1500年）', 'evt.treaty', 1500, 1500, [(NAPT, 'affected', ''), (FRA, 'party', ''), (ARA, 'party', '')],
     'Louis XII and Ferdinand II agreed to partition the Kingdom of Naples (11 November 1500).', '路易十二与斐迪南二世约定瓜分那不勒斯王国（1500年11月11日）。', dict(source=SW, wikidata='Q2298421')),
    ('Italian Wars of 1499–1504', '1499—1504年意大利战争', 'evt.war', 1499, 1504, [(NAPT, 'affected', EN_), (NAPS, 'party', ST_), (FRA, 'party', ''), (ARA, 'party', '')],
     'Louis XII\'s conquest of Milan and Naples and his war with Ferdinand over the partition, which Spain won (1503–1504).', '路易十二攻取米兰与那不勒斯，继与斐迪南因瓜分而战，西班牙获胜（1503—1504年）。',
     dict(source=SW, wikidata='Q2087151')),
    ('Battle of Cerignola', '切里尼奥拉战役', 'evt.battle', 1503, 1503, [(NAPS, 'party', ''), (FRA, 'party', '')], 'The Great Captain\'s arquebusiers defeated the French (28 April 1503).', '大将军之火绳枪兵击败法军（1503年4月28日）。',
     dict(source=SW, wikidata='Q2264459')),
    ('Battle of Garigliano (1503)', '加里利亚诺战役（1503年）', 'evt.battle', 1503, 1503, [(NAPS, 'party', ''), (FRA, 'party', '')], 'The Spanish victory (29 December 1503) after which Gaeta surrendered.',
     '西班牙之胜（1503年12月29日），此后加埃塔投降。', dict(source=SW, wikidata='Q1443091')),
    ('Siege of Naples (1528)', '那不勒斯之围（1528年）', 'evt.siege', 1528, 1528, [(NAPS, 'party', ''), (FRA, 'party', '')], 'Lautrec\'s French army besieged Naples until plague and Doria\'s defection broke it.',
     '洛特雷克之法军围那不勒斯，至瘟疫与多里亚倒戈而败。', dict(source=SW, wikidata='Q16529030')),
    ('Revolt of Masaniello', '马萨涅洛起义', 'evt.revolt', 1647, 1648, [(NAPS, 'affected', '')], 'The fruit-tax rising of July 1647 led by Masaniello, followed by the Neapolitan Republic (recorded X1023) until April 1648.',
     '1647年7月马萨涅洛领导之水果税起义，继以那不勒斯共和国（另行记录X1023），至1648年4月。', dict(source=SW)),
    ('Naples Plague (1656)', '那不勒斯鼠疫（1656年）', 'evt.epidemic', 1656, 1656, [(NAPS, 'affected', '')], 'The plague killed about half the people of Naples.', '瘟疫致那不勒斯人口约半数死亡。',
     dict(source=W, wikidata='Q3115111', certainty=PR)),
    ('Messina revolt', '墨西拿起义', 'evt.revolt', 1672, 1678, [(SIC, 'affected', ''), (FRA, 'party', '')], 'Messina rose against Spain (1674) under French protection until the Peace of Nijmegen (1678).',
     '墨西拿于法国保护下起兵反西班牙（1674年），至奈梅亨和约（1678年）。', dict(source=SW, wikidata='Q760026')),
    ('1693 Sicily earthquake', '1693年西西里地震', 'evt.natural_disaster', 1693, 1693, [(SIC, 'affected', '')], 'The earthquake of 11 January 1693 destroyed Catania and the towns of the Val di Noto.',
     '1693年1月11日之地震毁卡塔尼亚与诺托谷诸城。', dict(source=W, wikidata='Q2706283')),
    ('Conspiracy of Macchia', '马基亚阴谋', 'evt.revolt', 1701, 1701, [(NAPS, 'affected', '')], 'A three-day pro-Habsburg noble rising in Naples against Philip V\'s viceroy (September 1701).',
     '那不勒斯贵族亲哈布斯堡之三日起事，反腓力五世之总督（1701年9月）。', dict(source=SW, wikidata='Q3686849')),
    ('Siege of Gaeta (1707)', '加埃塔之围（1707年）', 'evt.siege', 1707, 1707, [(NAPS, 'party', PH_), (AUS, 'party', '')], 'Daun\'s Austrian army took Gaeta (30 September 1707), completing the conquest of Naples.',
     '道恩之奥军攻取加埃塔（1707年9月30日），完成对那不勒斯之征服。', dict(source=SWN, wikidata='Q3485892')),
    ('Habsburg capture of Sardinia (1708)', '哈布斯堡攻取撒丁（1708年）', 'evt.invasion', 1708, 1708, [(SAR, 'party', PH_), (UK, 'party', '')],
     'Admiral Leake\'s fleet forced Cagliari to surrender to Charles "III" (13 August 1708).', '利克海军上将之舰队迫使卡利亚里降于“卡洛斯三世”（1708年8月13日）。', dict(source=SWB)),
    ('Spanish conquest of Sardinia', '西班牙征服撒丁', 'evt.invasion', 1717, 1717, [(SAR, 'party', PH_), (CAS, 'party', ''), (AUS, 'party', '')],
     'Philip V\'s expedition retook Sardinia from the emperor (22 August – 30 October 1717).', '腓力五世之远征自皇帝手中复取撒丁（1717年8月22日—10月30日）。', dict(source=SWB, wikidata='Q8349925')),
    ('War of the Quadruple Alliance', '四国同盟战争', 'evt.war', 1718, 1720, [(SAR, 'party', ''), (SIA, 'party', ''), (CAS, 'party', ''), (AUS, 'party', ''), (SAV, 'party', ''), (FRA, 'party', ''), (UK, 'party', '')],
     'Britain, France, Austria and Savoy forced Spain to give up Sicily and Sardinia; Savoy exchanged Sicily for Sardinia.', '英、法、奥与萨伏依迫使西班牙放弃西西里与撒丁；萨伏依以西西里换撒丁。',
     dict(source=SWB, wikidata='Q221941')),
    ('Battle of Macomer', '马科梅尔之战', 'evt.battle', 1478, 1478, [(SAR, 'party', '')], 'The viceroy\'s army defeated Leonardo Alagon, Marquis of Oristano (19 May 1478), ending the last Sardinian rising.',
     '总督之军击败奥里斯塔诺侯爵莱昂纳多·阿拉贡（1478年5月19日），终结撒丁最后之起事。', dict(source=SWB)),
    ('War of the Polish Succession', '波兰王位继承战争', 'evt.war', 1733, 1735, [(NAPS, 'party', ''), (SIA, 'party', ''), (CAS, 'party', ''), (AUS, 'party', ''), (FRA, 'party', '')],
     'Spain and France fought Austria; Spain took Naples and Sicily for Charles of Bourbon.', '西班牙与法国对奥地利作战；西班牙为波旁之卡洛斯取那不勒斯与西西里。', dict(source=SWB, wikidata='Q212658')),
    ('Battle of Bitonto', '比通托战役', 'evt.battle', 1734, 1734, [(NAPS, 'party', ''), (CAS, 'party', '')], 'Montemar\'s Spanish army defeated the Austrians (25 May 1734).', '蒙特马尔之西班牙军击败奥军（1734年5月25日）。',
     dict(source=SWN, wikidata='Q574881')),
    ('Bourbon conquest of the Two Sicilies', '波旁征服两西西里', 'evt.invasion', 1734, 1735, [(NAPS, 'affected', EN_), (SIA, 'affected', EN_), (CAS, 'party', '')],
     'The Spanish conquest of Naples (1734) and Sicily (1734–1735) for Charles of Bourbon, who became their king.', '西班牙为波旁之卡洛斯征服那不勒斯（1734年）与西西里（1734—1735年），卡洛斯为其国王。',
     dict(source=SWB, wikidata='Q3687145'))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop('source', W), **kw))
LINKS = [('E04886', SIC, 'party', ST_, 'The royal title and the start of the kingdom', '王号与王国之始'),
         ('E05539', SIC, 'party', ST_, 'The rising that restored the kingdom on the island (span 2)', '于岛上复建王国之起事（第二时段）'),
         ('E05539', NAPA, 'affected', PH_, 'Charles I lost the island', '查理一世失岛'),
         ('E05546', SIC, 'party', PH_, 'The Trastámara succession in Sicily', '特拉斯塔马拉家族继承西西里'),
         ('E05546', SAR, 'party', PH_, 'The Trastámara succession in Sardinia', '特拉斯塔马拉家族继承撒丁'),
         ('E05066', SAR, 'party', ST_, 'The kingdom\'s conquest from Pisa', '自比萨征服之王国'),
         ('E05067', SAR, 'party', PH_, 'The wars with Arborea', '对阿尔博雷亚之战'),
         ('E05069', SAR, 'party', '', 'Martin the Younger\'s victory', '小马丁之胜'),
         ('E05070', SAR, 'party', '', 'Arborea\'s lands joined the kingdom', '阿尔博雷亚之地并入王国'),
         ('E05365', SIC, 'party', '', 'The viceroy García de Toledo brought the relief force', '总督加西亚·德托莱多率援军'),
         ('E03445', SIC, 'party', '', 'Sicilian galleys in the Holy League fleet', '神圣同盟舰队中之西西里桨帆船'),
         ('E03445', NAPS, 'party', '', 'Neapolitan galleys in the Holy League fleet', '神圣同盟舰队中之那不勒斯桨帆船'),
         ('E04249', SIC, 'party', '', 'Sicily held for Philip V', '西西里为腓力五世而守'),
         ('E04249', NAPS, 'party', PH_, 'Naples taken for the Habsburg claimant (1707)', '那不勒斯为哈布斯堡王位主张者所取（1707年）'),
         ('E04249', SAR, 'party', '', 'Sardinia taken for the Habsburg claimant (1708)', '撒丁为哈布斯堡王位主张者所取（1708年）'),
         ('E04557', SIC, 'affected', EN_, 'Sicily ceded to Savoy', '西西里割予萨伏依'),
         ('E04557', NAPS, 'affected', '', 'Naples and Sardinia assigned to Charles VI', '那不勒斯与撒丁归查理六世'),
         ('E04557', SAR, 'affected', '', 'Sardinia assigned to Charles VI', '撒丁归查理六世'),
         ('E04558', NAPS, 'affected', '', 'Naples confirmed to Charles VI', '那不勒斯确认归查理六世'),
         ('E04558', SAR, 'affected', '', 'Sardinia confirmed to Charles VI', '撒丁确认归查理六世'),
         ('E05205', SAR, 'affected', EN_, 'Sardinia given to Victor Amadeus II', '撒丁予维托里奥·阿梅迪奥二世'),
         ('E05205', SIA, 'party', ST_, 'Sicily given to Charles VI', '西西里予查理六世'),
         ('E04964', NAPA, 'party', '', 'Charles of Anjou\'s ally Philip III of France invaded Catalonia', '安茹之查理之盟友法王腓力三世入侵加泰罗尼亚')]
for eid, pid_, role, mk, nen, nzh in LINKS:
    d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=W)

# ------------------------------------------------------------------ 9. flags (§7c, strict): none recorded; see notes/scripts/s274_flag_check.py

# ------------------------------------------------------------------ 10. administrations (W10): occupations and colonies on the polities' land
AD = []
for kw in [
        dict(name_en='Partition of the Kingdom of Naples (1501–1503)', name_zh='那不勒斯王国之瓜分（1501—1503年）', type='military_occupation', start=1501, end=1503,
             admin_polity_ids=f'{FRA};{ARA}', present_day_codes='ITA', certainty=C, source=SW,
             note_en='Under the Treaty of Granada the French held Naples, Campania and the Abruzzi under Louis XII\'s viceroy the Duke of Nemours, and the Spanish army '
             'Apulia and Calabria for Ferdinand II, until the war over the partition gave Naples to Spain (May 1503; recorded, D4 a).',
             note_zh='依格拉纳达条约，法军以路易十二之总督内穆尔公爵据那不勒斯、坎帕尼亚与阿布鲁佐，西班牙军为斐迪南二世据阿普利亚与卡拉布里亚，至因瓜分而起之战使那不勒斯归西班牙'
             '（1503年5月；另行记录，D4 a）。'),
        dict(name_en='Ottoman Otranto (1480–1481)', name_zh='奥斯曼之奥特朗托（1480—1481年）', type='military_occupation', start=1480, end=1481, admin_polity_ids=OTT,
             present_day_codes='ITA', certainty=C, source=SW, note_en='Gedik Ahmed Pasha\'s garrison held Otranto from August 1480 until it surrendered to the Neapolitans (September 1481).',
             note_zh='格迪克·艾哈迈德帕夏之驻军自1480年8月据奥特朗托，至1481年9月降于那不勒斯人。'),
        dict(name_en='French Messina (1674–1678)', name_zh='法国之墨西拿（1674—1678年）', type='military_occupation', start=1674, end=1678, admin_polity_ids=FRA,
             present_day_codes='ITA', certainty=C, source=SW, note_en='Messina in revolt under French protection, governed by Louis XIV\'s viceroy the Duc de Vivonne, until the French withdrawal (March 1678; recorded).',
             note_zh='起事之墨西拿受法国保护，由路易十四之总督维沃讷公爵治理，至法军撤离（1678年3月；另行记录）。'),
        dict(name_en='State of the Presidi', name_zh='驻军国', type='colony', start=1557, end=1801, admin_polity_ids=f'{NAPS};{BNAP}', present_day_codes='ITA', wikidata='Q1778792',
             certainty=C, source=SW, note_en='The Sienese coastal fortresses (Orbetello, Porto Ercole, Porto Santo Stefano, Talamone, Porto Longone) kept by Philip II (1557) and governed '
             'from Naples by the viceroys, then by the Austrian viceroys (1707–1733) and the Bourbon kings, until ceded to Etruria (1801).',
             note_zh='腓力二世所留之锡耶纳沿海要塞（奥尔贝泰洛、埃尔科莱港、圣斯特凡诺港、塔拉莫内、隆戈内港）（1557年），由那不勒斯总督治理，继由奥地利总督（1707—1733年）与'
             '波旁诸王治理，至割予伊特鲁里亚（1801年）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 11. records (exclusions.csv)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Louis XII\'s Kingdom of Naples', '路易十二之那不勒斯王国', 1501, 1503, X, X, 'i1', NAPS, SW,
         'Tested (S274, D4 a): under the Treaty of Granada (1500) Louis XII took the title King of Naples and Jerusalem and held the capital, Campania and the '
         'Abruzzi through his viceroy the Duke of Nemours (2 August 1501 – 14 May 1503, WorldStatesmen), while Ferdinand II\'s army held Apulia and Calabria: '
         'a partitioned kingdom whose shares were governed as conquests by the lieutenants of two foreign kings at war (I1). The enwiki list counts a union '
         'with France (1501–1504); P01424 begins with Ferdinand\'s capture of Naples (1503).',
         '已检验（S274，D4 a）：依格拉纳达条约（1500年），路易十二取那不勒斯与耶路撒冷国王称号，经其总督内穆尔公爵据首都、坎帕尼亚与阿布鲁佐（1501年8月2日—1503年5月14日，'
         'WorldStatesmen），斐迪南二世之军据阿普利亚与卡拉布里亚：遭瓜分之王国，其各部由交战之两外国国王之代理人作为征服地治理（I1）。英文维基列表计为与法国之联合（1501—1504年）；'
         'P01424自斐迪南攻取那不勒斯（1503年）起算。'),
        ('Messina under French protection', '法国保护下之墨西拿', 1674, 1678, X, X, 'i1', SIC, SW,
         'Tested (S274): the senate of Messina rose against Spain (July 1674), acclaimed Louis XIV as king of Sicily and received his viceroy, the Duc de Vivonne, '
         'and a French garrison; the city was governed by France until the French evacuation (March 1678) before the Peace of Nijmegen (I1; enwiki "Messina revolt"). '
         'The land is an administration.',
         '已检验（S274）：墨西拿元老院起兵反西班牙（1674年7月），拥路易十四为西西里国王，接受其总督维沃讷公爵与法国驻军；该城由法国治理至法军撤离（1678年3月），奈梅亨和约之前'
         '（I1；英文维基“墨西拿起义”）。其地列为行政区。')]:
    kw = dict(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome, source=src, reason_en=ren, reason_zh=rzh)
    if rel:
        kw['related_polity_id'] = rel
    XS.append(d.add_exclusion(**kw))

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (SIC, 'Kingdom of Sicily', 'same', 'Q188586', 'Snapshots 1139–1259 (80.3 to 92.0 thousand km², the island and the mainland), 1260–1278 (drawn for Charles of Anjou), 1279–1284 (0.55) and '
         '1305–1384 (22.9, the island); no layer after 1384 (the island drawn with the Crown of Aragon and the Spanish composites)',
         '快照1139—1259年（8.03万至9.20万平方公里，本岛与大陆），1260—1278年（为安茹之查理绘出），1279—1284年（0.55千）与1305—1384年（2.29万，本岛）；1384年后无图层（本岛与阿拉贡联合王国及西班牙复合图层合绘）'),
        (NAPA, 'Kingdom of Naples', 'part', 'Q173065', 'Snapshots 1285–1449 (68.7 thousand km²), shared with P00729 (1442–1449)', '快照1285—1449年（6.87万平方公里），与P00729（1442—1449年）共用'),
        (NAPA, 'Kingdom of Sicily', 'part', 'Q188586', 'Snapshots 1260–1278: the kingdom of Charles I before the Vespers', '快照1260—1278年：晚祷前查理一世之王国'),
        (NAPT, 'Kingdom of Naples', 'part', 'Q173065', 'Snapshots 1459–1501 (68.7 thousand km²) and the last years of the 1285–1449 layer', '快照1459—1501年（6.87万平方公里）及1285—1449年图层之末数年')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Republic of Venice 1205–1508 (no. 21: A B A B A B), Ottoman Empire 1451–1683 (no. 11: A S A B A B), Western Qin (no. 6: C C C C C C).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
AGR = g('C', 'Grain, silk and regional trade.', '谷物、丝与区域贸易。')
SMW = g('C', 'Wars without decisive result.', '战事无决定性结果。')
VIC = g('C', 'Viceroys and a parliament under a distant king.', '远方国王之总督与议会。')
BAR = g('D', 'Baronial factions divided the kingdom.', '贵族派系分裂王国。')
WARD = g('D', 'War, plague and lost revenue.', '战争、瘟疫与财政流失。')
REV = g('D', 'Revolts and heavy war taxes.', '叛乱与沉重战税。')
RT = {
  SIC: [CC(g('A', 'Palermo\'s Mediterranean trade, silk and the royal monopolies.', '巴勒莫之地中海贸易、丝与王室专营。'), g('B', 'Conquered Mahdia and fought Byzantium and the empire.', '取马赫迪耶，与拜占庭及帝国交战。'),
           g('A', 'Arab-Norman-Byzantine art: the Palatine Chapel, Monreale, al-Idrisi.', '阿拉伯—诺曼—拜占庭艺术：帕拉丁礼拜堂、蒙雷阿莱、伊德里西。'), g('B', 'Al-Idrisi\'s geography and the royal workshops.', '伊德里西之地理学与王室作坊。'),
           g('A', 'A centralised realm with the dīwān and justiciars.', '设迪万与大法官之中央集权王国。'), g('B', 'Latins, Greeks and Muslims under one crown.', '拉丁人、希腊人与穆斯林同处一王冠之下。')),
        CC(g('B', 'Royal monopolies and the fairs of the kingdom.', '王室专营与王国之集市。'), g('B', 'Frederick II\'s wars in Italy and his crusade.', '腓特烈二世之意大利战争与十字军。'),
           g('A', 'The Sicilian School of poetry and Frederick\'s court.', '西西里诗派与腓特烈之宫廷。'), g('B', 'Castel del Monte and the falconry treatise.', '蒙特堡与鹰猎论著。'),
           g('A', 'The Constitutions of Melfi and a salaried bureaucracy.', '梅尔菲宪章与领俸官僚。'), g('C', 'The Muslims deported to Lucera.', '穆斯林被迁往卢切拉。')),
        CC(AGR, g('D', 'Defeated at Benevento.', '败于贝内文托。'), OC, NT, g('C', 'Regencies and a usurped crown.', '摄政与篡得之王冠。'), ORD),
        CC(AGR, g('B', 'Roger of Lauria\'s naval victories.', '劳里亚的罗杰之海战胜利。'), OC, NT, g('B', 'The parliament chose Frederick III.', '议会选立腓特烈三世。'), ORD),
        CC(AGR, SMW, OC, NT, BAR, g('D', 'Plague and baronial war.', '瘟疫与贵族之战。')),
        CC(WARD, g('D', 'Conquered by the Martins.', '为两马丁所征服。'), OC, NT, BAR, g('D', 'The island divided among the vicars.', '全岛为诸代理所分。')),
        CC(AGR, ORD, g('B', 'The University of Catania and Antonello da Messina.', '卡塔尼亚大学与安东内洛·达梅西纳。'), NT, VIC, ORD),
        CC(g('B', 'Grain and silk exports.', '谷物与丝之输出。'), g('C', 'Galleys at Tunis, Malta and Lepanto.', '桨帆船参与突尼斯、马耳他与勒班陀之役。'), OC, NT, VIC, ORD),
        CC(AGR, ORD, g('B', 'The Sicilian baroque and the rebuilt Val di Noto.', '西西里巴洛克与重建之诺托谷。'), NT, VIC, REV),
        CC(AGR, SMW, OC, NT, VIC, ORD)],
  NAPA: [CC(AGR, g('B', 'Won at Benevento and Tagliacozzo.', '胜于贝内文托与塔利亚科佐。'), OC, NT, g('B', 'Charles I\'s strong administration.', '查理一世之强势行政。'), ORD),
         CC(AGR, g('D', 'Lost Sicily and the war of the Vespers.', '失西西里与晚祷战争。'), OC, NT, g('C', 'A captive king and regents.', '国王被囚与摄政。'), ORD),
         CC(g('B', 'Florentine banks and the port of Naples.', '佛罗伦萨银行与那不勒斯港。'), SMW, g('A', 'Robert\'s court: Giotto, Petrarch, Boccaccio.', '罗贝托之宫廷：乔托、彼特拉克、薄伽丘。'), NT,
            g('B', 'Leader of the Guelphs.', '归尔甫派之领袖。'), ORD),
         CC(WARD, g('D', 'Hungarian invasions.', '匈牙利之入侵。'), OC, NT, BAR, g('D', 'Plague and civil war.', '瘟疫与内战。')),
         CC(AGR, g('B', 'Ladislaus took Rome and central Italy.', '拉迪斯劳取罗马与意大利中部。'), OC, NT, BAR, ORD),
         CC(AGR, SMW, OC, NT, BAR, ORD),
         CC(WARD, g('D', 'Lost the war to Alfonso.', '对阿方索之战失利。'), OC, NT, g('D', 'A captive king and a regent queen.', '国王被囚，王后摄政。'), ORD)],
  NAPT: [CC(AGR, g('B', 'Conquered the kingdom.', '征服王国。'), g('A', 'The humanist court of Valla and Panormita.', '瓦拉与帕诺尔米塔之人文主义宫廷。'), NT, g('B', 'The Sommaria and the royal council.', '审计院与王家会议。'), ORD),
         CC(AGR, SMW, g('B', 'Pontano\'s academy and the Neapolitan Renaissance.', '蓬塔诺学园与那不勒斯文艺复兴。'), NT, g('B', 'Ferrante curbed the barons.', '费兰特抑制贵族。'), ORD),
         CC(WARD, g('D', 'Overrun by Charles VIII and Louis XII.', '为查理八世与路易十二所攻占。'), OC, NT, g('D', 'Four kings in seven years.', '七年之间四位国王。'), ORD)],
  NAPS: [CC(AGR, g('B', 'The Great Captain\'s victories.', '大将军之胜。'), OC, NT, VIC, ORD),
         CC(g('B', 'Naples became one of Europe\'s largest cities.', '那不勒斯成为欧洲最大城市之一。'), g('C', 'Galleys and tercios for Spain\'s wars.', '为西班牙战争提供桨帆船与步兵方阵。'),
            g('B', 'Tasso and Pedro de Toledo\'s city.', '塔索与佩德罗·德托莱多之城。'), NT, VIC, ORD),
         CC(g('C', 'War taxes and the plague of 1656.', '战税与1656年瘟疫。'), ORD, g('B', 'Caravaggio, Ribera and the Neapolitan baroque.', '卡拉瓦乔、里贝拉与那不勒斯巴洛克。'), NT, VIC, REV),
         CC(AGR, SMW, OC, NT, VIC, ORD),
         CC(AGR, ORD, g('B', 'Giannone, Vico and the Neapolitan Enlightenment.', '詹诺内、维科与那不勒斯启蒙。'), NT, VIC, ORD)],
  SAR: [CC(AGR, g('C', 'Conquest and Sassari\'s revolts.', '征服与萨萨里之叛。'), OC, NT, g('C', 'Feudal grants to Catalan lords.', '分封加泰罗尼亚领主。'), ORD),
        CC(WARD, g('D', 'Reduced to two towns by Arborea.', '为阿尔博雷亚逼退至两城。'), OC, NT, g('C', 'The first parliament.', '首届议会。'), g('D', 'War and plague.', '战争与瘟疫。')),
        CC(AGR, g('C', 'Won at Macomer.', '胜于马科梅尔。'), OC, NT, VIC, ORD),
        CC(AGR, ORD, OC, NT, VIC, ORD),
        CC(AGR, ORD, g('C', 'Two universities founded.', '创两所大学。'), NT, VIC, g('D', 'Plague and a viceroy murdered.', '瘟疫与总督遇刺。')),
        CC(AGR, SMW, OC, NT, VIC, ORD),
        CC(AGR, SMW, OC, NT, VIC, ORD),
        CC(AGR, SMW, OC, NT, g('C', 'A military occupation.', '军事占领。'), ORD)],
  SIA: [CC(AGR, SMW, OC, NT, VIC, ORD)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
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
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'renamed', N_REN, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD[0], '…', AD[-1], '| union', U)
