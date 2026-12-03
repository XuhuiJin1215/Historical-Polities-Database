"""S233 — S3-G09-B2b: Poland from 1320 — the restored kingdom (P02040), the State of the Teutonic Order (P00575), the Polish–Lithuanian
Commonwealth (P00804), the Second Republic (P01075), the Polish People's Republic (P01125) and the Third Republic (P01295); the Lemko test (C110).
Second half of B2 (split by Xuhui in S232). Every polity re-phased (§1a), its rulers checked against enwiki with an independent list, attributes
dated, measures and ratings per phase, events, flags, administrations for the Polish land 1795–1918 and 1939–1944, the Cliopatria crosswalk
and the Poland lineage note. PROPOSED 2026-11-19 (S233). Report notes/sessions/2026-11-19-S233-G09-B2b.md. Template: changes/S232_G09_B2a.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Teutonic Order after the Second Peace of Thorn (C050): 'a' one polity to 1525; 1466–1525 is a phase as a Polish fief (Ph2 d): the
     grand masters were still elected by the Order, kept its army, revenue and castles, sided with Hungary against Poland in the War of the
     Priests (1478–1479), refused homage from 1498 and fought the war of 1519–1521 (I5 V1–V3 in practice) | 'b' the state ends in 1466
     (the treaty bound the grand master to homage, military service and the king's council: I2 T1 / I5 V3), 1466–1525 recorded i5_v3.
  D2 The Lemko republics (C110): 'a' recorded i1: the Florynka council (December 1918 – March 1920) sought union with Russia and then with
     Czechoslovakia, held villages without an army or foreign relations; the Komańcza republic (November 1918 – January 1919) is under a year
     (i3) | 'b' the Lemko-Rusyn Republic a polity 1918–1920.
  D3 The Commonwealth's last phase (C076): 'a' one phase 1764–1795 (the reign of Stanisław August, with the first partition inside it) |
     'b' two phases, 1764–1772 and 1772–1795 (the first partition took about 30 per cent of the land, Ph3).

Run from the repo root:  python changes/S233_G09_B2b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S233')
DATE = '2026-11-19'
W = 'enwiki'
CE = 'reg.central_europe'
CLIO = 'cliopatria'
REST, TEUT, PLC, R2, PRL, R3 = 'P02040', 'P00575', 'P00804', 'P01075', 'P01125', 'P01295'
ALL = [REST, TEUT, PLC, R2, PRL, R3]
POL, KRK, HRE, BOH, LITH, HUNG, RUS, OTT, SWE, PRU, SAX = 'P00430', 'P02041', 'P00338', 'P00355', 'P00584', 'P00367', 'P00600', 'P00621', 'P00432', 'P00780', 'P00659'
REICH, GEMP, AUH, USSR, RSFSR, FRE, LIVO, MASV = 'P01073', 'P01035', 'P01028', 'P01087', 'P01068', 'P00920', 'P02008', 'P02043'
TAG = ('S3-G09-B2b (S233): ', 'S3-G09-B2b（S233）：')

# ------------------------------------------------------------------ sources
TAC, RWP, EBSCO, ARCH, UCA, DZIEJE, ZIEBA = ('tacitus_poland_regents', 'regionwielkopolska_homage', 'ebsco_thorn_1466', 'archontology_poland',
                                             'uca_dadm_poland', 'dzieje_premierzy_1918_1939', 'zieba_carpatho_rus')
for args in [
        (TAC, 'Ö. Martinsson, Tacitus Historical Atlas, "Kings and Princes of Poland" (tacitus.nu/historical-atlas/regents/poland/poland.htm; read with the web fetch tool, S233)',
         'https://www.tacitus.nu/historical-atlas/regents/poland/poland.htm', DATE,
         'List of the Polish kings 1320–1795 with reign years (Władysław I to Stanisław August, the interregnum of 1444–1447, the rival reigns of Leszczyński).'),
        (RWP, 'Region Wielkopolska, "Homage of the Teutonic Knights in Poznań" (regionwielkopolska.pl; read through a search extract, S233)',
         'https://regionwielkopolska.pl/en/artykuly-dzieje-wielkopolski/homage-of-the-teutonic-knights-in-poznan/', DATE,
         'Search extract: the Teutonic Knights became a vassal of the Crown after the Second Peace of Thorn (1466); successive grand masters owed homage, tribute and military '
         'help; Johann von Tiefen (grand master 1489–1497) did homage at Poznań; his successor Frederick of Saxony refused homage and Albrecht was forced to submit after a war.'),
        (EBSCO, 'W. L. Urban, "Second Peace of Thorn", EBSCO Research Starters (2022) (ebsco.com; read through a search extract, S233)', 'https://ebsco.com/research-starters/history/second-peace-thorn', DATE,
         'Search extract: the Second Peace of Thorn (19 October 1466) ended the Thirteen Years\' War; Konrad von Erlichshausen grand master 1441–1449, Ludwig von Erlichshausen 1450–1467.'),
        (ARCH, 'Archontology.org, "Poland: Heads of State: 1944–2024" and "Chairmen of the Council of State: 1952–1989" (read through search extracts, S233)',
         'https://archontology.org/nations/poland/00_1944_td_s.php', DATE,
         'Search extracts: Bierut chairman, then president, of the State National Council (from 1944); Zawadzki 1952–1964, Ochab 1964–1968, Spychalski 1968–1970, Cyrankiewicz '
         '1970–1972, Jabłoński 1972–1985, Jaruzelski 1985–1989 chairmen of the Council of State; Jaruzelski president of the People\'s Republic 19 July – 31 December 1989.'),
        (UCA, 'University of Central Arkansas, Dynamic Analysis of Dispute Management project, "15. Poland (1918–present)" (uca.edu; read through a search extract, S233)',
         'https://uca.edu/politicalscience/dadm-project/europerussiacentral-asia-region/poland-1923-2004', DATE,
         'Search extract: Piłsudski provisional head of state from 11 November 1918, Moraczewski prime minister from 18 November 1918; the succession of prime ministers '
         '(Paderewski, Skulski, Grabski, Witos) to 1920; German invasion 1 September 1939, Soviet invasion 17 September 1939.'),
        (DZIEJE, 'Dzieje.pl (Muzeum Historii Polski), note on the lexicon "Premierzy i ministrowie Rzeczypospolitej Polskiej 1918–1939" (Instytut De Republica) (read through a search extract, S233)',
         'https://dzieje.pl/node/150946', DATE,
         'Search extract: the first government of the Second Republic is counted from Moraczewski\'s cabinet, appointed by Piłsudski on 17 November 1918; 30 cabinets in 1918–1939.'),
        (ZIEBA, 'A. Zięba, "Poland and Political Life in Carpatho-Rus and among Carpatho-Rusyns in Emigration in North America: 1918–1939", Carpatho-Rusyn Studies 1 (lemko.org; read through a search extract, S233)',
         'https://www.lemko.org/lih/zieba.html', DATE,
         'Search extract: among the demands of the so-called Lemko Republic in Florynka was a call for union with Czechoslovakia; Jarosław Kaczmarczyk went to Warsaw on 20 February 1920.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# ------------------------------------------------------------------ 0. vocabulary (coordinates, QIDs and zh titles from the English Wikipedia API, 2026-11-19)
d.set_term('places', 'place.marienburg', lat='54.033', lon='19.033', wikidata='Q146820', source=W, reason='coordinates and QID from the English Wikipedia API (Malbork; S233)')
d.set_term('places', 'place.konigsberg', lat='54.7', lon='20.453', wikidata='Q1829', source=W, reason='coordinates and QID from the English Wikipedia API (Kaliningrad; S233)')
for tid, en, zh, cc, lat, lon, qid, nen, nzh in [
        ('place.elblag', 'Elbląg (Elbing)', '埃尔布隆格（埃尔宾）', 'POL', '54.167', '19.4', 'Q104712', 'Seat of the Teutonic land masters of Prussia before 1309', '1309年前条顿骑士团普鲁士地区长官之驻地'),
        ('place.lublin', 'Lublin', '卢布林', 'POL', '51.25', '22.567', 'Q37333', 'Seat of the Polish Committee of National Liberation (1944–1945)', '波兰民族解放委员会驻地（1944—1945年）')]:
    d.add_term('places', id=tid, en=en, zh=zh, modern_en=en.split(' (')[0], modern_zh=zh.split('（')[0], country=cc, lat=lat, lon=lon, wikidata=qid,
               note_en=nen, note_zh=nzh, source=W)
d.add_term('ethnic_groups', id='eth.ruthenian', en='Ruthenians', zh='鲁塞尼亚人', parent='eth.slavic_peoples', level='people', source=W,
           note_en='The East Slavs of the Polish and Lithuanian lands before the modern Ukrainian and Belarusian nations', note_zh='波兰与立陶宛诸地之东斯拉夫人，早于近代乌克兰与白俄罗斯民族')
d.add_term('ethnic_groups', id='eth.old_prussian', en='Old Prussians', zh='古普鲁士人', parent='eth.baltic_peoples', level='people', source=W,
           note_en='The Baltic people of Prussia conquered by the Teutonic Order (1230–1283)', note_zh='为条顿骑士团所征服（1230—1283年）之普鲁士波罗的民族')
for tid, en, zh, nen, nzh in [
        ('title.president_of_the_state_national_council', 'President of the State National Council', '全国国民议会主席', 'Head of the Krajowa Rada Narodowa, the provisional parliament of communist Poland (1944–1947)', '波兰共产党政权临时议会（全国国民议会，1944—1947年）之首脑'),
        ('title.first_secretary_of_ppr', 'First Secretary of PPR', '波兰工人党第一书记', 'Leader of the Polish Workers\' Party (1942–1948)', '波兰工人党（1942—1948年）之领导人'),
        ('title.chairman_of_the_pkwn', 'Chairman of the Polish Committee of National Liberation', '波兰民族解放委员会主席', 'Head of the PKWN, the first communist government of Poland (July–December 1944)', '波兰民族解放委员会（1944年7—12月）即波兰首个共产党政府之首脑'),
        ('title.marshal_of_poland', 'Marshal of Poland', '波兰元帅', 'The highest Polish military rank; Piłsudski\'s rank as the effective leader of 1926–1935', '波兰最高军衔；毕苏斯基1926—1935年作为实际领导人之军衔')]:
    d.add_term('titles', id=tid, en=en, zh=zh, gender='n', note_en=nen, note_zh=nzh, source=W)

# ------------------------------------------------------------------ 1. polity fields and names (enwiki titles checked against the API, 2026-11-19)
for pid, kw in [(REST, dict(enwiki='Crown of the Kingdom of Poland', wikidata='Q171348', founder_zh='肘高者瓦迪斯瓦夫一世')),
                (TEUT, dict(enwiki='State of the Teutonic Order', wikidata='Q156020')),
                (PLC, dict(enwiki='Polish–Lithuanian Commonwealth', wikidata='Q172107', present_day_codes='POL;LTU;BLR;UKR;LVA;RUS;EST')),
                (R2, dict(enwiki='Second Polish Republic', wikidata='Q207272')),
                (PRL, dict(enwiki='Polish People\'s Republic', wikidata='Q211274', founder_en='Edward Osóbka-Morawski', founder_zh='爱德华·奥苏布卡-莫拉夫斯基')),
                (R3, dict(enwiki='Poland', wikidata='Q36'))]:
    d.set_polity(pid, source=W, **kw)
NAMES = [(REST, 'historiographic', 'Crown of the Kingdom of Poland', '波兰王国王冠', '1370', '1569', W, 'Corona Regni Poloniae, the kingdom as a body distinct from the king (from the late 14th century)', '“波兰王国王冠”，作为区别于国王本人之王国整体（14世纪末起）'),
         (REST, 'historiographic', 'Jagiellonian Poland', '雅盖隆王朝之波兰', '1386', '1569', W, 'After the ruling house', '以统治家族为名'),
         (PLC, 'historiographic', 'First Polish Republic', '波兰第一共和国', '', '', W, 'I Rzeczpospolita, the Polish name by analogy with the later republics', '即“第一共和国”，波兰史学据其后诸共和国类推之称'),
         (TEUT, 'historiographic', 'Teutonic Prussia', '条顿普鲁士', '', '', W, 'The Order\'s state in Prussia', '骑士团于普鲁士之国家')]
for pid, typ, en, zh, s, e, src, nen, nzh in NAMES:
    if not any(r['polity_id'] == pid and r['name_type'] == typ and r['name_en'] == en for r in d.t['polity_names']):
        d.add_name(pid, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans (notes rewritten; nominal years labelled, v1.44)
RE_EN = ('S230 C057. Władysław I the Elbow-high, duke of Kraków (1306) and of Greater Poland (1314), was crowned king at Kraków (20 January 1320): after 182 years of '
         'separate duchies the kingdom is a new polity (R2 b, standards v1.54; §3.3), its first phase the union of the duchies of Kraków and Greater Poland. Casimir III '
         'took Red Ruthenia (1340–1366) and made Masovia a fief (1351). On his death (1370) the crown passed by agreement to his nephew Louis I of Hungary (personal union '
         'U0024) and, after an interregnum (1382–1384), to Louis\' daughter Jadwiga; her marriage to Jogaila of Lithuania (Union of Krewo, 1385) began the Jagiellonian '
         'kings (personal union U0009 in three periods). One polity across the changes of house (§3.2: inheritance and election within the state\'s own process). '
         'The Thirteen Years\' War gained Royal Prussia (1466); Nihil novi (1505) bound the king to the Sejm. Ends 1569: the Union of Lublin made one Commonwealth of the '
         'kingdom and the Grand Duchy (a formal union, §3.2; P00804). Evidence tier A (I4 v1.24): first contemporary record 1320 (the coronation; Casimir III\'s charters).')
RE_ZH = ('S230 C057。克拉科夫公（1306年）兼大波兰公（1314年）肘高者瓦迪斯瓦夫一世于克拉科夫加冕为王（1320年1月20日）：在分立诸公国182年之后，王国为新政权（R2 b，标准v1.54；§3.3），'
         '其首阶段为克拉科夫与大波兰二公国之合一。卡齐米日三世取红罗斯（1340—1366年）并以马佐夫舍为封地（1351年）。其去世（1370年）后，王冠依协议传于其外甥匈牙利的路易一世（共主联邦U0024），'
         '经空位期（1382—1384年）后传于路易之女雅德维加；其与立陶宛的约盖拉成婚（克列沃联合，1385年），开启雅盖隆诸王（共主联邦U0009，分三段）。王室更替而政权如一（§3.2：继承与依本国程序之选举）。'
         '十三年战争取得王室普鲁士（1466年）；《无新法》（1505年）使国王受议会约束。止于1569年：卢布林联合使王国与大公国合为一联邦（正式联合，§3.2；P00804）。'
         '证据等级A（I4 v1.24）：最早同时代记载为1320年（加冕；卡齐米日三世之特许状）。')
d.set_span(REST, 1, certainty='probable', source=W + ';' + TAC, note_en=TAG[0] + RE_EN, note_zh=TAG[1] + RE_ZH)
TE_EN = ('S230 C050. The Teutonic Order\'s state in Prussia from the Treaty of Kruszwica (1230), when the knights began the conquest from the Chełmno Land, to its '
         'secularisation (1525). The Prussian tribes were subdued by 1283; the Order took Pomerelia with Gdańsk (1308–1309) and moved the grand master\'s seat from Venice '
         'to Marienburg (1309), and Königsberg after Marienburg was lost (1457). Grunwald (1410) and the Thirteen Years\' War, begun by the Prussian Confederation\'s '
         'revolt (1454), ended with the Second Peace of Thorn (1466): Royal Prussia passed to Poland and the grand master became the Polish king\'s vassal. The Order still '
         'elected its grand masters and kept its army, revenue and castles; it sided with Hungary against Poland (1478–1479), refused homage from 1498 and fought the war '
         'of 1519–1521, so 1466–1525 is a phase as a Polish fief, not an end (D1 a; I5 V1–V3 in practice). The Livonian branch (P02008, to 1561) is a polity of its own '
         '(S217 R5 a). Ends 1525: Albert of Brandenburg-Ansbach secularised the state as the Duchy of Prussia under Polish suzerainty (Treaty of Kraków, Prussian Homage). '
         'Nominal start: 1226 (the Golden Bull of Rimini granted the Chełmno Land and the future conquests; the conquest began in 1230). Evidence tier A (I4 v1.24): '
         'first contemporary record 1230 (the Order\'s charters; Peter of Dusburg\'s chronicle, 1326).')
TE_ZH = ('S230 C050。条顿骑士团之普鲁士国家，始于克鲁什维察条约（1230年）骑士团自海乌姆诺地区开始征服，至其世俗化（1525年）止。普鲁士诸部至1283年平定；骑士团取波美雷利亚及格但斯克'
         '（1308—1309年），将大团长驻地自威尼斯迁至马利恩堡（1309年），马利恩堡失陷（1457年）后迁柯尼斯堡。格伦瓦尔德之战（1410年）及由普鲁士联盟起事（1454年）引发之十三年战争，'
         '以第二次托伦和约（1466年）告终：王室普鲁士归波兰，大团长成为波兰国王之封臣。骑士团仍自选大团长，保有军队、财政与城堡；1478—1479年助匈牙利攻波兰，1498年起拒绝效忠，并进行1519—1521年战争，'
         '故1466—1525年为作为波兰封地之阶段，而非终结（D1 a；实际符合I5 V1—V3）。立窝尼亚分支（P02008，至1561年）另为政权（S217 R5 a）。止于1525年：勃兰登堡-安斯巴赫的阿尔布雷希特'
         '将其世俗化为波兰宗主权下之普鲁士公国（克拉科夫条约，普鲁士效忠）。名义起始：1226年（里米尼金玺诏书授予海乌姆诺地区及未来征服之地；征服始于1230年）。'
         '证据等级A（I4 v1.24）：最早同时代记载为1230年（骑士团特许状；杜斯堡的彼得之编年史，1326年）。')
d.set_span(TEUT, 1, certainty='probable', source=W + ';' + RWP + ';' + EBSCO, note_en=TAG[0] + TE_EN, note_zh=TAG[1] + TE_ZH)
CO_EN = ('S230 C076. The Union of Lublin (1 July 1569) merged the Kingdom of Poland (P02040) and the Grand Duchy of Lithuania (P00584) into one state with a common '
         'elected king and Sejm (a formal union, §3.2); each kept its own army, treasury, offices and law. Free elections of the king from 1573 (the Henrician Articles). '
         'One polity through the elections of kings from other houses (§3.2) and the rival kingships of Stanisław Leszczyński (1704–1709, under Charles XII; 1733–1736). '
         'The personal unions with Sweden (U0032), France (U0033) and Saxony (U0034) are recorded. Ends 1795: the Third Partition divided the rest of the Commonwealth '
         'among Russia, Prussia and Austria and Stanisław II Augustus abdicated (25 November 1795). Evidence tier A (I4 v1.24): first contemporary record 1569 (the act of union).')
CO_ZH = ('S230 C076。卢布林联合（1569年7月1日）将波兰王国（P02040）与立陶宛大公国（P00584）合为一国，共戴一位选举产生之国王并设共同议会（正式联合，§3.2）；两国各保军队、财政、官职与法律。'
         '1573年起国王由自由选举产生（《亨利条款》）。外来诸家之国王经选举继位及斯坦尼斯瓦夫·莱什琴斯基之对立王位（1704—1709年，查理十二世扶持；1733—1736年）期间政权如一（§3.2）。'
         '与瑞典（U0032）、法国（U0033）及萨克森（U0034）之共主联邦另有记录。止于1795年：第三次瓜分将联邦余土分予俄国、普鲁士与奥地利，斯坦尼斯瓦夫二世·奥古斯都退位（1795年11月25日）。'
         '证据等级A（I4 v1.24）：最早同时代记载为1569年（联合法令）。')
d.set_span(PLC, 1, certainty='probable', source=W + ';' + TAC, note_en=TAG[0] + CO_EN, note_zh=TAG[1] + CO_ZH)
SR_EN = ('Republic of Poland (Second Republic), from the Regency Council\'s transfer of authority to Piłsudski (11–14 November 1918) and Moraczewski\'s first government '
         '(17 November 1918). The Small Constitution (1919) and the March Constitution (1921) made it a parliamentary republic; the May Coup (1926) began Piłsudski\'s '
         'personal rule (the Sanation) and the April Constitution (1935) the rule of his successors: phases and government types of one republic (v1.9). Ends 1939: the '
         'German and Soviet invasions (September–October 1939); the government in exile (Angers, then London) held no territory (S47 convention; recorded i3, S230) and '
         'passed its insignia to President Wałęsa in December 1990. Evidence tier A (I4 v1.24).')
SR_ZH = ('波兰共和国（第二共和国），始于摄政委员会向毕苏斯基移交权力（1918年11月11—14日）及莫拉切夫斯基首届政府（1918年11月17日）。小宪法（1919年）与三月宪法（1921年）使之成为议会共和国；'
         '五月政变（1926年）开启毕苏斯基之个人统治（萨纳齐亚），四月宪法（1935年）开启其继承者之统治：均为同一共和国之阶段与政体（v1.9）。止于1939年：德国与苏联入侵（1939年9—10月）；'
         '流亡政府（昂热，后伦敦）未控制领土（S47惯例；记为i3，S230），1990年12月将国家信物交予瓦文萨总统。证据等级A（I4 v1.24）。')
d.set_span(R2, 1, certainty='probable', source=W + ';' + UCA + ';' + DZIEJE, note_en=TAG[0] + SR_EN, note_zh=TAG[1] + SR_ZH)
PR_EN = ('Communist Poland, from the Polish Committee of National Liberation (PKWN; manifesto of 22 July 1944), the new regime\'s first government on Polish soil. The '
         'Provisional Government (1 January 1945), the Provisional Government of National Unity (June 1945), the Small Constitution (1947), the merger into the Polish '
         'United Workers\' Party (1948) and the constitution of 22 July 1952, which introduced the name Polish People\'s Republic, are steps of the founding regime (v1.14 '
         '(3)). Ends 1989: the amendment of 29 December 1989 removed the party\'s leading role and renamed the state Republic of Poland (v1.14 (1)). Nominal start: 1947 '
         '(the Small Constitution and the first Sejm of the people\'s republic; the name Polish People\'s Republic from 1952). Evidence tier A (I4 v1.24).')
PR_ZH = ('共产党波兰，始于波兰民族解放委员会（PKWN；1944年7月22日宣言），即新政权在波兰境内之首个政府。临时政府（1945年1月1日）、民族团结临时政府（1945年6月）、小宪法（1947年）、'
         '合并为波兰统一工人党（1948年）及启用“波兰人民共和国”国名之1952年7月22日宪法，皆为创立政权之步骤（v1.14 (3)）。止于1989年：1989年12月29日修宪取消该党之领导地位并改国名为波兰共和国'
         '（v1.14 (1)）。名义起始：1947年（小宪法及人民共和国首届议会；1952年起称波兰人民共和国）。证据等级A（I4 v1.24）。')
d.set_span(PRL, 1, certainty='probable', source=W + ';' + ARCH, note_en=TAG[0] + PR_EN, note_zh=TAG[1] + PR_ZH)
TR_EN = ('Republic of Poland (Third Republic), from the amendment of 29 December 1989 (in force 31 December), after the Round Table and the partly free elections of '
         'June 1989 (a re-founding with a new name and head-of-state order, v1.20); the Small Constitution (1992) and the constitution of 1997; a member of NATO (1999) '
         'and the European Union (2004). Evidence tier A (I4 v1.24).')
TR_ZH = ('波兰共和国（第三共和国），始于1989年12月29日修宪（12月31日生效），此前有圆桌会议与1989年6月半自由选举（以新国名与新元首制度重建，v1.20）；小宪法（1992年）与1997年宪法；'
         '北约（1999年）与欧盟（2004年）成员国。证据等级A（I4 v1.24）。')
d.set_span(R3, 1, certainty='probable', source=W + ';' + ARCH, note_en=TAG[0] + TR_EN, note_zh=TAG[1] + TR_ZH)

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words)
rp(REST, [P(1320, 1370, 'Last Piast kings', '末代皮雅斯特诸王',
            'From Władysław I\'s coronation (1320): the war with the Order (1326–1332), Casimir III\'s Treaty of Kalisz (1343), the conquest of Red Ruthenia, the statutes and the Kraków academy (1364), until his death (1370).',
            '自瓦迪斯瓦夫一世加冕（1320年）起：对骑士团之战（1326—1332年），卡齐米日三世之卡利什条约（1343年），征服红罗斯，诸法令与克拉科夫学院（1364年），至其去世（1370年）止。'),
          P(1370, 1386, 'Angevin kings', '安茹诸王',
            'From Louis I\'s accession (1370): the union with Hungary, the Privilege of Koszyce (1374), the interregnum (1382–1384) and Jadwiga\'s reign, until Jogaila\'s coronation (1386).',
            '自路易一世即位（1370年）起：与匈牙利之共主联邦，《科希策特权》（1374年），空位期（1382—1384年）及雅德维加之治，至约盖拉加冕（1386年）止。'),
          P(1386, 1454, 'Union with Lithuania', '与立陶宛之联合',
            'From Władysław II Jagiełło\'s coronation (1386): the union with Lithuania, Grunwald (1410), Varna (1444) and the interregnum, until the Thirteen Years\' War (1454).',
            '自瓦迪斯瓦夫二世·雅盖沃加冕（1386年）起：与立陶宛之联合，格伦瓦尔德之战（1410年），瓦尔纳之战（1444年）及空位期，至十三年战争（1454年）止。'),
          P(1454, 1505, 'Thirteen Years\' War to Nihil novi', '自十三年战争至《无新法》',
            'From the Thirteen Years\' War (1454): Royal Prussia gained (1466), the Vistula grain trade, the bicameral Sejm (1493), until the constitution Nihil novi (1505).',
            '自十三年战争（1454年）起：取得王室普鲁士（1466年），维斯瓦河粮食贸易，两院制议会（1493年），至《无新法》宪法（1505年）止。'),
          P(1505, 1569, 'Last Jagiellonian kings', '末代雅盖隆诸王',
            'From Nihil novi (1505): the reigns of Sigismund I and Sigismund II (the Polish Golden Age), Copernicus and the Renaissance, the incorporation of Masovia (1526) and the execution movement, until the Union of Lublin (1569).',
            '自《无新法》（1505年）起：齐格蒙特一世与齐格蒙特二世之治（波兰黄金时代），哥白尼与文艺复兴，并入马佐夫舍（1526年）及“执法运动”，至卢布林联合（1569年）止。')],
   src=W + ';' + TAC)
rp(TEUT, [P(1230, 1309, 'Conquest of Prussia', '征服普鲁士',
            'From the Treaty of Kruszwica (1230): the conquest of the Prussian tribes and their risings, the Kulm charter (1233) and the Treaty of Christburg (1249), until the seat moved to Marienburg (1309).',
            '自克鲁什维察条约（1230年）起：征服普鲁士诸部及其起义，《海乌姆诺特许状》（1233年）与克里斯特堡条约（1249年），至驻地迁往马利恩堡（1309年）止。'),
          P(1309, 1410, 'From Marienburg to Grunwald', '自马利恩堡至格伦瓦尔德',
            'From the conquest of Pomerelia and the move to Marienburg (1309): the wars with Poland and Lithuania, Winrich von Kniprode, Gotland and the Neumark, until Grunwald (1410).',
            '自征服波美雷利亚并迁驻马利恩堡（1309年）起：对波兰与立陶宛之战，温里希·冯·克尼普罗德，哥得兰与新马克，至格伦瓦尔德之战（1410年）止。'),
          P(1410, 1466, 'From Grunwald to the Second Peace of Thorn', '自格伦瓦尔德至第二次托伦和约',
            'From Grunwald (1410): the Peace of Thorn (1411), the wars of 1414–1435, the Prussian Confederation and the Thirteen Years\' War, until the Second Peace of Thorn (1466).',
            '自格伦瓦尔德之战（1410年）起：托伦和约（1411年），1414—1435年诸战，普鲁士联盟与十三年战争，至第二次托伦和约（1466年）止。'),
          P(1466, 1525, 'Polish fief', '波兰封地',
            'From the Second Peace of Thorn (1466): the grand masters as the Polish king\'s vassals at Königsberg, the War of the Priests, the refusals of homage and the war of 1519–1521, until the secularisation (1525).',
            '自第二次托伦和约（1466年）起：驻柯尼斯堡之大团长为波兰国王之封臣，“教士战争”，拒绝效忠及1519—1521年战争，至世俗化（1525年）止。')],
   src=W + ';' + RWP)
rp(PLC, [P(1569, 1648, 'Union of Lublin to the Khmelnytsky Uprising', '自卢布林联合至赫梅利尼茨基起义',
           'From the Union of Lublin (1569): the free elections and the Warsaw Confederation (1573), Báthory\'s and Sigismund III\'s wars with Muscovy and Sweden, the occupation of Moscow and Khotyn (1621), until the Khmelnytsky Uprising (1648).',
           '自卢布林联合（1569年）起：自由选举与华沙联盟协约（1573年），巴托里与齐格蒙特三世对莫斯科及瑞典之战，占领莫斯科及霍京之战（1621年），至赫梅利尼茨基起义（1648年）止。'),
         P(1648, 1667, 'Khmelnytsky Uprising and the Deluge', '赫梅利尼茨基起义与大洪水',
           'From the Khmelnytsky Uprising (1648): the Cossack war, the Russian and Swedish invasions (the Deluge, 1655–1660), the first liberum veto (1652), until the Truce of Andrusovo (1667).',
           '自赫梅利尼茨基起义（1648年）起：哥萨克战争，俄国与瑞典入侵（大洪水，1655—1660年），首次自由否决（1652年），至安德鲁索沃停战（1667年）止。'),
         P(1667, 1697, 'From Andrusovo to the Saxon election', '自安德鲁索沃至萨克森选王',
           'From the Truce of Andrusovo (1667): the Ottoman wars, Khotyn (1673), John III Sobieski and the relief of Vienna (1683), until the election of Augustus II (1697).',
           '自安德鲁索沃停战（1667年）起：对奥斯曼之战，霍京之战（1673年），扬三世·索别斯基与解维也纳之围（1683年），至选立奥古斯都二世（1697年）止。'),
         P(1697, 1717, 'Augustus II and the Great Northern War', '奥古斯都二世与大北方战争',
           'From Augustus II\'s election (1697): the union with Saxony, the Great Northern War and Leszczyński\'s rival kingship (1704–1709), the plague, until the Silent Sejm (1717).',
           '自选立奥古斯都二世（1697年）起：与萨克森之共主联邦，大北方战争与莱什琴斯基之对立王位（1704—1709年），瘟疫，至“无声议会”（1717年）止。'),
         P(1717, 1764, 'From the Silent Sejm', '自“无声议会”起',
           'From the Silent Sejm (1717): the army limited under Russian guarantee, the War of the Polish Succession (1733–1736) and Augustus III, until Stanisław August\'s election (1764).',
           '自“无声议会”（1717年）起：在俄国保证下限制军队，波兰王位继承战争（1733—1736年）与奥古斯都三世，至选立斯坦尼斯瓦夫·奥古斯都（1764年）止。'),
         P(1764, 1795, 'Reign of Stanisław August', '斯坦尼斯瓦夫·奥古斯都之治',
           'From Stanisław August\'s election (1764): the Bar Confederation, the partitions (1772, 1793), the Commission of National Education and the Constitution of 3 May (1791), the Kościuszko Uprising, until the Third Partition (1795).',
           '自选立斯坦尼斯瓦夫·奥古斯都（1764年）起：巴尔联盟，诸次瓜分（1772、1793年），国民教育委员会与五三宪法（1791年），柯斯丘什科起义，至第三次瓜分（1795年）止。')],
   src=W + ';' + TAC)
rp(R2, [P(1918, 1926, 'Parliamentary republic', '议会共和国',
          'ends at the May Coup, a change of government type (Ph2 a). From independence (November 1918): the wars for the borders and with Soviet Russia, the March Constitution (1921), unstable cabinets and the inflation of 1923, until the May Coup (1926).',
          '止于五月政变，政体变更（Ph2 a）。自独立（1918年11月）起：边界诸战与对苏俄之战，三月宪法（1921年），内阁更迭与1923年通货膨胀，至五月政变（1926年）止。'),
        P(1926, 1935, 'Piłsudski\'s Sanation', '毕苏斯基之萨纳齐亚',
          'bounded by changes of government type (Ph2 a). From the May Coup (1926): Piłsudski\'s personal rule behind presidents and prime ministers, the Brest elections (1930), until the April Constitution and his death (1935).',
          '前后皆为政体变更（Ph2 a）。自五月政变（1926年）起：毕苏斯基在总统与总理之后之个人统治，布列斯特选举（1930年），至四月宪法及其去世（1935年）止。'),
        P(1935, 1939, 'Rule of the colonels', '“上校集团”统治',
          'begins with a change of government type (Ph2 a). From the April Constitution (1935): Mościcki and Rydz-Śmigły, the Central Industrial District, until the German and Soviet invasions (1939).',
          '始于政体变更（Ph2 a）。自四月宪法（1935年）起：莫希茨基与雷兹-希米格维，中央工业区，至德苏入侵（1939年）止。')],
   src=W + ';' + UCA)
rp(PRL, [P(1944, 1948, 'Provisional governments', '临时政府时期',
           'the communist takeover is a period of its own in Polish historiography (Ph5 rare short phase). From the PKWN manifesto (1944): the provisional governments, the referendum of 1946 and the election of 1947, the Small Constitution, until the Unification Congress (1948).',
           '共产党夺权于波兰史学中自成一期（Ph5罕见短阶段）。自民族解放委员会宣言（1944年）起：诸临时政府，1946年公投与1947年选举，小宪法，至统一代表大会（1948年）止。'),
         P(1948, 1956, 'Stalinist period', '斯大林主义时期',
           'From the founding of the Polish United Workers\' Party (1948): the Six-Year Plan, the constitution of 1952 and the terror, until the Poznań protests and the Polish October (1956).',
           '自波兰统一工人党成立（1948年）起：六年计划，1952年宪法与恐怖统治，至波兹南事件与波兰十月（1956年）止。'),
         P(1956, 1970, 'Gomułka era', '哥穆尔卡时期',
           'From the Polish October (1956): Gomułka\'s "little stabilisation", the crisis of 1968, until the December protests of 1970.',
           '自波兰十月（1956年）起：哥穆尔卡之“小稳定”，1968年危机，至1970年12月抗议止。'),
         P(1970, 1980, 'Gierek decade', '盖莱克十年',
           'From the December protests (1970): Gierek\'s credit-financed growth, the protests of 1976, until the strikes and the August Agreements (1980).',
           '自1970年12月抗议起：盖莱克以借贷支撑之增长，1976年抗议，至罢工与八月协议（1980年）止。'),
         P(1980, 1989, 'Solidarity and martial law', '团结工会与戒严',
           'the Solidarity years are a period of its own in Polish historiography (Ph5 rare short phase). From the August Agreements (1980): Solidarity, martial law (1981–1983), the economic crisis, the Round Table and the elections of June 1989, until the amendment of December 1989.',
           '团结工会时期于波兰史学中自成一期（Ph5罕见短阶段）。自八月协议（1980年）起：团结工会，戒严（1981—1983年），经济危机，圆桌会议与1989年6月选举，至1989年12月修宪止。')],
   src=W + ';' + ARCH)
rp(R3, [P(1989, 2004, 'Transition and the constitution of 1997', '转型与1997年宪法',
          'From the amendment of December 1989: the Balcerowicz plan (1990), the first direct presidential election (1990), the Small Constitution (1992), the constitution of 1997 and NATO accession (1999), until EU accession (2004).',
          '自1989年12月修宪起：巴尔采罗维奇计划（1990年），首次总统直选（1990年），小宪法（1992年），1997年宪法与加入北约（1999年），至加入欧盟（2004年）止。'),
        P(2004, '', 'In the European Union', '欧盟时期',
          'From EU accession (1 May 2004): growth through the financial crisis, the Smolensk disaster (2010), the governments of Civic Platform and Law and Justice and the rule-of-law dispute, the rearmament after 2022.',
          '自加入欧盟（2004年5月1日）起：金融危机期间仍保持增长，斯摩棱斯克空难（2010年），公民纲领党与法律与公正党诸政府及法治争议，2022年后之重整军备。')],
   src=W)

# ------------------------------------------------------------------ 4. RULERS (every legacy row checked; enwiki lists with an independent list)
USED = set()
LEG_RIDS = {r['ruler_id'] for pid in ALL for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基'), acting='false'):
    if rid and zh is None:
        zh = row(rid)['name_zh']
    if rid and en is None:
        en = row(rid)['name_en']
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=(ep if e != '' else ''), is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED and rid in LEG_RIDS and row(rid)['polity_id'] == pid, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MON, RIV, EFF, REG, HOS, HOG, PTY = 'monarch', 'rival_claimant', 'effective_ruler', 'regent', 'head_of_state', 'head_of_government', 'party_leader'
KING, QUEEN, QREG, GM = 'title.king', 'title.queen', 'title.queen_regent', 'title.grand_master'
PM, PRES, CHIEF, CSTATE, KRN, PPR, PZPR, PKWN, MARSHAL = ('title.prime_minister', 'title.president', 'title.chief_of_state', 'title.chairman_of_the_council_of_state',
    'title.president_of_the_state_national_council', 'title.first_secretary_of_ppr', 'title.first_secretary_of_pzpr', 'title.chairman_of_the_pkwn', 'title.marshal_of_poland')
EX = 'exact'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, en, zh, s, e, ti, ro, cert, xe, xz, *alt = x
        R(pid, rid, en, zh, s, e, ti, ro, cert=cert, x_en=xe, x_zh=xz, src=src, lst=lst,
          alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', acting=alt[2] if len(alt) > 2 else 'false')

# --- restored kingdom (enwiki "List of Polish monarchs"; Tacitus Historical Atlas)
RUN(REST, [
    ('R007792', 'Władysław I the Elbow-high', '肘高者瓦迪斯瓦夫一世', 1320, 1333, KING, MON, 'probable', 'crowned 20 January 1320, d. 2 March 1333 (duke of Kraków from 1306, P02041)', '1320年1月20日加冕，1333年3月2日卒（1306年起为克拉科夫公，P02041）', 'Władysław the Short', '矮子瓦迪斯瓦夫'),
    ('R007793', 'Casimir III the Great', '卡齐米日三世大王', 1333, 1370, KING, MON, 'probable', '25 April 1333 – 5 November 1370, the last Piast king', '1333年4月25日—1370年11月5日，末代皮雅斯特国王'),
    ('R007794', 'Louis I of Hungary', '匈牙利的路易一世', 1370, 1382, KING, MON, 'probable', '17 November 1370 – 10 September 1382, by the agreements with Casimir III (personal union with Hungary)', '1370年11月17日—1382年9月10日，依与卡齐米日三世之协议（与匈牙利共主）', 'Louis the Great', '路易大王'),
    ('', 'Elizabeth of Poland', '波兰的伊丽莎白', 1370, 1376, QREG, REG, 'probable', 'Louis I\'s mother, Casimir III\'s sister, regent of Poland for her son 1370–1376', '路易一世之母、卡齐米日三世之姊，1370—1376年为其子摄政波兰'),
    ('R007795', 'Jadwiga of Poland', '雅德维加', 1384, 1399, QUEEN, MON, 'probable', 'crowned 16 October 1384 (as rex), d. 17 July 1399; co-ruler with her husband from 1386; interregnum 1382–1384', '1384年10月16日加冕（以“国王”称号），1399年7月17日卒；1386年起与其夫共治；1382—1384年空位'),
    ('R007796', 'Władysław II Jagiełło', '瓦迪斯瓦夫二世·雅盖沃', 1386, 1434, KING, MON, 'probable', '2 February 1386 (crowned 4 March) – 1 June 1434; grand duke of Lithuania as Jogaila', '1386年2月2日（3月4日加冕）—1434年6月1日；即立陶宛大公约盖拉', 'Jogaila', '约盖拉'),
    ('R007797', 'Władysław III of Varna', '瓦尔纳的瓦迪斯瓦夫三世', 1434, 1444, KING, MON, 'probable', '25 July 1434 – 10 November 1444, killed at Varna; king of Hungary from 1440; interregnum 1444–1447', '1434年7月25日—1444年11月10日，战死于瓦尔纳；1440年起兼匈牙利国王；1444—1447年空位'),
    ('R007798', 'Casimir IV Jagiellon', '卡齐米日四世', 1447, 1492, KING, MON, 'probable', '25 June 1447 – 7 June 1492; grand duke of Lithuania from 1440', '1447年6月25日—1492年6月7日；1440年起为立陶宛大公'),
    ('R007799', 'John I Albert', '扬一世·奥尔布拉赫特', 1492, 1501, KING, MON, 'probable', '27 August 1492 – 17 June 1501, elected', '1492年8月27日—1501年6月17日，经选举'),
    ('R007800', 'Alexander Jagiellon', '亚历山大', 1501, 1506, KING, MON, 'probable', '3 October 1501 – 19 August 1506; grand duke of Lithuania from 1492', '1501年10月3日—1506年8月19日；1492年起为立陶宛大公'),
    ('R007801', 'Sigismund I the Old', '老齐格蒙特一世', 1506, 1548, KING, MON, 'probable', '8 December 1506 – 1 April 1548', '1506年12月8日—1548年4月1日'),
    ('R007802', 'Sigismund II Augustus', '齐格蒙特二世·奥古斯都', 1548, 1569, KING, MON, 'probable', 'sole king from 1 April 1548 (elected vivente rege 1529, crowned 1530); to the Union of Lublin (1569), then P00804', '1548年4月1日起独自为王（1529年于父王在世时当选，1530年加冕）；至卢布林联合（1569年），其后见P00804')],
    W + ';' + TAC, ('enwiki "List of Polish monarchs"', '英文维基“波兰君主列表”'))

# --- grand masters (enwiki "Grand Master of the Teutonic Order", list 1198–1525; Urban/EBSCO; Region Wielkopolska)
GMS = [('R009548', None, 1230, 1239, 'grand master from 1209/1210; from the start of the Prussian state (1230) to 20 March 1239', '1209/1210年起为大团长；自普鲁士国家起始（1230年）至1239年3月20日'),
       ('R009549', None, 1239, 1240, '1239 – 24 July 1240', '1239—1240年7月24日'),
       ('R009550', None, 1240, 1244, '1240–1244, resigned', '1240—1244年，辞职'),
       ('R009551', None, 1244, 1249, '1244 – 15 July 1249', '1244—1249年7月15日'),
       ('R009552', None, 1249, 1252, '1249 – 3/4 May 1252', '1249—1252年5月3/4日'),
       ('R009553', None, None, 1252, 1256, '1252–1256, resigned; opposed by Wilhelm von Urenbach (1253–1256)', '1252—1256年，辞职；1253—1256年有维廉·冯·乌伦巴赫与之对立'),
       ('R009554', None, None, 1256, 1273, '1256 – 8 July 1273', '1256—1273年7月8日'),
       ('R009555', None, 1273, 1282, '1273 – 19 August 1282', '1273—1282年8月19日'),
       ('R009556', None, 1283, 1290, '1282 or 1283 (the Order\'s German and Austrian sites differ) – 1290, resigned', '1282或1283年（骑士团德国与奥地利网站所载不同）—1290年，辞职'),
       ('R009557', None, 1290, 1296, '1290 – d. 4 July 1296 (the list gives 1290–1297); moved the headquarters to Venice', '1290—1296年7月4日卒（列表作1290—1297年）；将总部迁往威尼斯'),
       ('R009558', None, 1297, 1303, '1297–1303, resigned', '1297—1303年，辞职'),
       ('R009559', None, 1303, 1311, '1303–1311; moved the seat to Marienburg (1309)', '1303—1311年；将驻地迁往马利恩堡（1309年）'),
       ('R009560', None, 1311, 1324, '1311 – 11 February 1324', '1311—1324年2月11日'),
       ('R009561', None, 1324, 1330, '1324 – 18 November 1330, murdered', '1324—1330年11月18日，遇刺'),
       ('R009562', None, 1331, 1335, '1331 – 18 April 1335 (also Lothar)', '1331—1335年4月18日（亦作洛塔尔）'),
       ('R009563', None, 1335, 1341, '1335 – October 1341', '1335—1341年10月'),
       ('R009564', None, 1342, 1345, '1342–1345, resigned', '1342—1345年，辞职'),
       ('R009565', None, 1345, 1351, '1345–1351, resigned', '1345—1351年，辞职'),
       ('R009566', None, 1351, 1382, '1351–1382', '1351—1382年'),
       ('R009567', None, 1382, 1390, '1382 – 20 August 1390', '1382—1390年8月20日'),
       ('R009568', None, 1391, 1393, '1391 – 23 July 1393', '1391—1393年7月23日'),
       ('R009569', None, 1393, 1407, '1393 – 30 March 1407', '1393—1407年3月30日'),
       ('R009570', None, 1407, 1410, '1407 – 15 July 1410, killed at Grunwald', '1407—1410年7月15日，战死于格伦瓦尔德'),
       ('R009571', None, 1410, 1413, '1410–1413, deposed', '1410—1413年，被废'),
       ('R009572', None, 1414, 1422, '1414–1422, resigned', '1414—1422年，辞职'),
       ('R009573', None, 1422, 1441, '1422–1441, resigned', '1422—1441年，辞职'),
       ('R009574', None, 1441, 1449, '1441–1449', '1441—1449年'),
       ('R009575', None, 1450, 1467, '1450 (1449 on the Order\'s German site) – 4 April 1467; signed the Second Peace of Thorn', '1450年（骑士团德国网站作1449年）—1467年4月4日；签订第二次托伦和约'),
       ('R009576', None, 1467, 1470, '1467 – 2 January 1470 (lieutenant from 1467, elected 1469)', '1467—1470年1月2日（1467年起为代理，1469年当选）'),
       ('R009577', None, 1470, 1477, '1470–1477', '1470—1477年'),
       ('R009578', None, 1477, 1489, '1477 – 3 January 1489; sided with Hungary in the War of the Priests', '1477—1489年1月3日；“教士战争”中助匈牙利'),
       ('R009579', None, 1489, 1497, '1489 – 25 August 1497; did homage at Poznań', '1489—1497年8月25日；于波兹南效忠'),
       ('R009580', 'Frederick of Saxony (Teutonic Knight)', '萨克森的弗里德里希', 1497, 1510, '1497/1498 – 14 December 1510; refused homage to the Polish king', '1497/1498—1510年12月14日；拒绝向波兰国王效忠'),
       ('R009581', 'Albert of Brandenburg-Ansbach', None, 1510, 1525, '1510–1525; duke of Prussia after the secularisation (P00780)', '1510—1525年；世俗化后为普鲁士公（P00780）')]
for x in GMS:
    rid, en, zh, s, e, xe, xz = x if len(x) == 7 else (x[0], x[1], None, *x[2:])
    if en == 'Frederick of Saxony (Teutonic Knight)':
        en = 'Frederick of Saxony'
    R(TEUT, rid, en, zh, s, e, GM, MON, x_en=xe, x_zh=xz, src=W + (';' + EBSCO if 1441 <= s <= 1467 else '') + (';' + RWP if s >= 1489 else ''),
      lst=('enwiki "Grand Master of the Teutonic Order"', '英文维基“条顿骑士团大团长”'))
R(TEUT, '', 'Wilhelm von Urenbach', '维廉·冯·乌伦巴赫', 1253, 1256, GM, RIV, cert='disputed', x_en='elected in opposition to Poppo von Osterna (1253–1256)', x_zh='与波普·冯·奥斯特纳对立而被选出（1253—1256年）',
  lst=('enwiki "Grand Master of the Teutonic Order"', '英文维基“条顿骑士团大团长”'))

# --- Commonwealth (enwiki "List of Polish monarchs"; Tacitus Historical Atlas)
RUN(PLC, [
    ('R015530', None, None, 1569, 1572, KING, MON, 'probable', 'from the Union of Lublin to 7 July 1572, the last Jagiellonian king', '自卢布林联合至1572年7月7日，末代雅盖隆国王'),
    ('R015531', 'Henry of Valois', None, 1573, 1575, KING, MON, 'probable', 'elected 16 May 1573, crowned February 1574, left Poland June 1574, deposed 12 May 1575; interregna 1572–1573 and 1574–1575', '1573年5月16日当选，1574年2月加冕，1574年6月离开波兰，1575年5月12日被废；1572—1573、1574—1575年空位', 'Henry III of France', '法国的亨利三世'),
    ('R015532', 'Anna Jagiellon', None, 1575, 1587, QUEEN, MON, 'probable', 'elected 15 December 1575, co-monarch with Stephen Báthory, de facto to 1587 (de jure to 1596)', '1575年12月15日当选，与斯特凡·巴托里共治，实际至1587年（名义至1596年）'),
    ('R015533', 'Stephen Báthory', None, 1576, 1586, KING, MON, 'probable', '1 May 1576 – 12 December 1586', '1576年5月1日—1586年12月12日'),
    ('R015534', 'Sigismund III Vasa', None, 1587, 1632, KING, MON, 'probable', '19 August 1587 – 30 April 1632; king of Sweden 1592–1599 (U0032)', '1587年8月19日—1632年4月30日；1592—1599年兼瑞典国王（U0032）'),
    ('R015535', 'Władysław IV Vasa', None, 1632, 1648, KING, MON, 'probable', '8 November 1632 – 20 May 1648', '1632年11月8日—1648年5月20日'),
    ('R015536', 'John II Casimir Vasa', None, 1648, 1668, KING, MON, 'probable', '20 November 1648 – 16 September 1668, abdicated', '1648年11月20日—1668年9月16日，退位'),
    ('R015537', 'Michał Korybut Wiśniowiecki', '米哈乌·科雷布特·维希尼奥维茨基', 1669, 1673, KING, MON, 'probable', '19 June 1669 – 10 November 1673', '1669年6月19日—1673年11月10日'),
    ('R015538', 'John III Sobieski', None, 1674, 1696, KING, MON, 'probable', '19 May 1674 – 17 June 1696', '1674年5月19日—1696年6月17日'),
    ('R015539', 'Augustus II the Strong', '强力王奥古斯都二世', 1697, 1706, KING, MON, 'probable', '15 September 1697 – 1706, elector of Saxony (U0034); dethroned at Altranstädt (1706)', '1697年9月15日—1706年，萨克森选帝侯（U0034）；于阿尔特兰施泰特被废（1706年）'),
    ('R015540', 'Stanisław I Leszczyński', None, 1704, 1709, KING, MON, 'probable', '12 July 1704 – 8 July 1709, elected under Charles XII; rival to Augustus II until 1706, exiled 1709', '1704年7月12日—1709年7月8日，查理十二世扶持下当选；1706年前与奥古斯都二世对立，1709年流亡'),
    ('R015541', 'Augustus II the Strong', '强力王奥古斯都二世', 1709, 1733, KING, MON, 'probable', '8 July 1709 – 1 February 1733, restored after Poltava', '1709年7月8日—1733年2月1日，波尔塔瓦之战后复位'),
    ('R015542', 'Stanisław I Leszczyński', None, 1733, 1736, KING, MON, 'probable', 'elected 12 September 1733, abdicated 26 January 1736 (War of the Polish Succession), rival to Augustus III', '1733年9月12日当选，1736年1月26日退位（波兰王位继承战争），与奥古斯都三世对立'),
    ('R015543', 'Augustus III of Poland', '奥古斯都三世', 1733, 1763, KING, MON, 'probable', '5 October 1733 – 5 October 1763, elected by a minority under Russian protection, sole king from 1736', '1733年10月5日—1763年10月5日，在俄国保护下由少数派选出，1736年起独自为王'),
    ('R015544', 'Stanisław II August Poniatowski', '斯坦尼斯瓦夫二世·奥古斯都', 1764, 1795, KING, MON, 'probable', '7 September 1764 – 25 November 1795, abdicated after the Third Partition', '1764年9月7日—1795年11月25日，第三次瓜分后退位')],
    W + ';' + TAC, ('enwiki "List of Polish monarchs"', '英文维基“波兰君主列表”'))

# --- Second Republic (enwiki "List of heads of state of Poland", "List of prime ministers of Poland"; UCA DADM; dzieje.pl)
L2 = ('enwiki "List of heads of state of Poland" and "List of prime ministers of Poland"', '英文维基“波兰国家元首列表”与“波兰总理列表”')
RUN(R2, [
    ('R019879', None, None, 1918, 1922, CHIEF, HOS, 'probable', '14 November 1918 – 11 December 1922 (provisional chief of state to February 1919)', '1918年11月14日—1922年12月11日（1919年2月前为临时国家元首）'),
    ('R019885', None, None, 1922, 1922, PRES, HOS, 'probable', '11–16 December 1922, assassinated', '1922年12月11—16日，遇刺'),
    ('R019888', None, None, 1922, 1926, PRES, HOS, 'probable', '22 December 1922 – 14 May 1926, deposed in the May Coup', '1922年12月22日—1926年5月14日，五月政变中被推翻'),
    ('R019894', None, None, 1926, 1939, PRES, HOS, 'probable', '4 June 1926 – 30 September 1939, interned in Romania', '1926年6月4日—1939年9月30日，在罗马尼亚被拘押'),
    ('R019878', None, None, 1918, 1919, PM, HOG, 'probable', '17 November 1918 – 16 January 1919', '1918年11月17日—1919年1月16日'),
    ('R019880', None, None, 1919, 1919, PM, HOG, 'probable', '16 January – 9 November 1919', '1919年1月16日—11月9日'),
    ('R019881', None, None, 1919, 1920, PM, HOG, 'probable', '13 November 1919 – 9 June 1920', '1919年11月13日—1920年6月9日'),
    ('R019882', None, None, 1920, 1920, PM, HOG, 'probable', '23 June – 24 July 1920', '1920年6月23日—7月24日'),
    ('R019883', None, None, 1920, 1921, PM, HOG, 'probable', '24 July 1920 – 5 September 1921 (Government of National Defence)', '1920年7月24日—1921年9月5日（国防政府）'),
    ('R019884', None, None, 1921, 1922, PM, HOG, 'probable', '19 September 1921 – 6 June 1922 (two cabinets)', '1921年9月19日—1922年6月6日（两届内阁）'),
    ('', 'Artur Śliwiński', '阿图尔·希利温斯基', 1922, 1922, PM, HOG, 'probable', '28 June – 7 July 1922, not confirmed by the Sejm', '1922年6月28日—7月7日，未获议会确认'),
    ('R019886', None, None, 1922, 1922, PM, HOG, 'probable', '31 July – 14 December 1922', '1922年7月31日—12月14日'),
    ('R019887', None, None, 1922, 1923, PM, HOG, 'probable', '16 December 1922 – 26 May 1923', '1922年12月16日—1923年5月26日'),
    ('R019889', None, None, 1923, 1923, PM, HOG, 'probable', '28 May – 14 December 1923', '1923年5月28日—12月14日'),
    ('R019890', None, None, 1923, 1925, PM, HOG, 'probable', '19 December 1923 – 14 November 1925 (currency reform, 1924)', '1923年12月19日—1925年11月14日（1924年币制改革）'),
    ('R019891', None, None, 1925, 1926, PM, HOG, 'probable', '20 November 1925 – 5 May 1926', '1925年11月20日—1926年5月5日'),
    ('', 'Wincenty Witos', '文森蒂·维托斯', 1926, 1926, PM, HOG, 'probable', '10–14 May 1926, overthrown in the May Coup', '1926年5月10—14日，五月政变中被推翻'),
    ('R019892', None, None, 1926, 1926, PM, HOG, 'probable', '15 May – 30 September 1926 (three cabinets)', '1926年5月15日—9月30日（三届内阁）'),
    ('R019893', None, None, 1926, 1928, PM, HOG, 'probable', '2 October 1926 – 27 June 1928', '1926年10月2日—1928年6月27日'),
    ('R019895', None, None, 1928, 1929, PM, HOG, 'probable', '28 June 1928 – 13 April 1929', '1928年6月28日—1929年4月13日'),
    ('R019896', None, None, 1929, 1929, PM, HOG, 'probable', '14 April – 7 December 1929', '1929年4月14日—12月7日'),
    ('R019897', None, None, 1929, 1930, PM, HOG, 'probable', '29 December 1929 – 15 March 1930', '1929年12月29日—1930年3月15日'),
    ('R019898', None, None, 1930, 1930, PM, HOG, 'probable', '29 March – 23 August 1930', '1930年3月29日—8月23日'),
    ('R019899', None, None, 1930, 1930, PM, HOG, 'probable', '25 August – 4 December 1930', '1930年8月25日—12月4日'),
    ('R019900', None, None, 1930, 1931, PM, HOG, 'probable', '5 December 1930 – 26 May 1931', '1930年12月5日—1931年5月26日'),
    ('R019901', None, None, 1931, 1933, PM, HOG, 'probable', '28 May 1931 – 10 May 1933', '1931年5月28日—1933年5月10日'),
    ('R019902', None, None, 1933, 1934, PM, HOG, 'probable', '10 May 1933 – 16 May 1934', '1933年5月10日—1934年5月16日'),
    ('R019903', None, None, 1934, 1935, PM, HOG, 'probable', '16 May 1934 – 28 March 1935', '1934年5月16日—1935年3月28日'),
    ('R019904', None, None, 1935, 1935, PM, HOG, 'probable', '28 March – 14 October 1935', '1935年3月28日—10月14日'),
    ('R019905', None, None, 1935, 1936, PM, HOG, 'probable', '13 October 1935 – 16 May 1936', '1935年10月13日—1936年5月16日'),
    ('R019906', None, None, 1936, 1939, PM, HOG, 'probable', '16 May 1936 – 30 September 1939', '1936年5月16日—1939年9月30日'),
    ('', 'Józef Piłsudski', '约瑟夫·毕苏斯基', 1926, 1935, MARSHAL, EFF, 'probable', 'effective leader from the May Coup (12–14 May 1926) to his death (12 May 1935), as minister of military affairs and inspector general of the armed forces', '自五月政变（1926年5月12—14日）至其去世（1935年5月12日）为实际领导人，任军事部长与武装力量总监')],
    W + ';' + UCA + ';' + DZIEJE, L2)

# --- People's Republic (enwiki lists; archontology.org)
RUN(PRL, [
    ('R020944', None, None, 1944, 1948, PPR, PTY, 'probable', 'secretary of the Polish Workers\' Party from 23 November 1943 (in the span from 1944) to 10 August 1948', '1943年11月23日起为波兰工人党书记（本政权自1944年起），至1948年8月10日'),
    ('R020946', 'Bolesław Bierut', '博莱斯瓦夫·贝鲁特', 1948, 1948, PPR, PTY, 'probable', 'first secretary of the PPR 10 August – 16 December 1948', '1948年8月10日—12月16日为波兰工人党第一书记'),
    ('', 'Bolesław Bierut', '博莱斯瓦夫·贝鲁特', 1948, 1956, PZPR, PTY, 'probable', 'leader of the PZPR from 22 December 1948 (chairman of the Central Committee, first secretary from 1954) to his death (12 March 1956)', '1948年12月22日起为波兰统一工人党领导人（中央委员会主席，1954年起为第一书记），至其去世（1956年3月12日）'),
    ('R020948', None, None, 1956, 1956, PZPR, PTY, 'probable', '20 March – 21 October 1956', '1956年3月20日—10月21日'),
    ('R020949', None, None, 1956, 1970, PZPR, PTY, 'probable', '21 October 1956 – 20 December 1970', '1956年10月21日—1970年12月20日'),
    ('R020953', None, None, 1970, 1980, PZPR, PTY, 'probable', '20 December 1970 – 6 September 1980', '1970年12月20日—1980年9月6日'),
    ('R020955', None, None, 1980, 1981, PZPR, PTY, 'probable', '6 September 1980 – 18 October 1981', '1980年9月6日—1981年10月18日'),
    ('R020956', None, None, 1981, 1989, PZPR, PTY, 'probable', '18 October 1981 – 29 July 1989', '1981年10月18日—1989年7月29日'),
    ('R020958', None, None, 1989, 1989, PZPR, PTY, 'probable', '29 July 1989 – 29 January 1990 (the party dissolved itself)', '1989年7月29日—1990年1月29日（该党自行解散）'),
    ('R020945', 'Bolesław Bierut', '博莱斯瓦夫·贝鲁特', 1944, 1947, KRN, HOS, 'probable', 'head of the State National Council (from 31 December 1943; in the span from 1944) to 4 February 1947', '全国国民议会首脑（1943年12月31日起；本政权自1944年起），至1947年2月4日'),
    ('', 'Bolesław Bierut', '博莱斯瓦夫·贝鲁特', 1947, 1952, PRES, HOS, 'probable', 'president 5 February 1947 – 20 November 1952 (office abolished by the constitution of 1952)', '1947年2月5日—1952年11月20日为总统（1952年宪法废除此职）'),
    ('R020947', None, None, 1952, 1964, CSTATE, HOS, 'probable', '20 November 1952 – 7 August 1964, died in office', '1952年11月20日—1964年8月7日，卒于任上'),
    ('R020950', None, None, 1964, 1968, CSTATE, HOS, 'probable', '12 August 1964 – 10 April 1968', '1964年8月12日—1968年4月10日'),
    ('R020951', None, None, 1968, 1970, CSTATE, HOS, 'probable', '10 April 1968 – 23 December 1970', '1968年4月10日—1970年12月23日'),
    ('R020952', 'Józef Cyrankiewicz', '约瑟夫·西伦凯维兹', 1970, 1972, CSTATE, HOS, 'probable', '23 December 1970 – 28 March 1972', '1970年12月23日—1972年3月28日'),
    ('R020954', None, None, 1972, 1985, CSTATE, HOS, 'probable', '28 March 1972 – 6 November 1985', '1972年3月28日—1985年11月6日'),
    ('R020957', None, None, 1985, 1989, CSTATE, HOS, 'probable', '6 November 1985 – 19 July 1989 (the Council of State abolished)', '1985年11月6日—1989年7月19日（国务委员会废除）'),
    ('R020959', None, None, 1989, 1989, PRES, HOS, 'probable', 'president of the People\'s Republic 19 July – 31 December 1989, then of the Third Republic (P01295)', '1989年7月19日—12月31日为人民共和国总统，其后为第三共和国总统（P01295）'),
    ('', 'Edward Osóbka-Morawski', '爱德华·奥苏布卡-莫拉夫斯基', 1944, 1944, PKWN, HOG, 'probable', 'chairman of the PKWN 22 July – 31 December 1944', '1944年7月22日—12月31日为民族解放委员会主席'),
    ('', 'Edward Osóbka-Morawski', '爱德华·奥苏布卡-莫拉夫斯基', 1944, 1947, PM, HOG, 'probable', 'prime minister of the Provisional Government and of the Provisional Government of National Unity, 31 December 1944 – 6 February 1947', '1944年12月31日—1947年2月6日任临时政府及民族团结临时政府总理'),
    ('', 'Józef Cyrankiewicz', '约瑟夫·西伦凯维兹', 1947, 1952, PM, HOG, 'probable', '6 February 1947 – 20 November 1952', '1947年2月6日—1952年11月20日'),
    ('', 'Bolesław Bierut', '博莱斯瓦夫·贝鲁特', 1952, 1954, PM, HOG, 'probable', '20 November 1952 – 18 March 1954', '1952年11月20日—1954年3月18日'),
    ('', 'Józef Cyrankiewicz', '约瑟夫·西伦凯维兹', 1954, 1970, PM, HOG, 'probable', '18 March 1954 – 23 December 1970', '1954年3月18日—1970年12月23日'),
    ('', 'Piotr Jaroszewicz', '彼得·雅罗谢维奇', 1970, 1980, PM, HOG, 'probable', '23 December 1970 – 18 February 1980', '1970年12月23日—1980年2月18日'),
    ('', 'Edward Babiuch', '爱德华·巴比乌赫', 1980, 1980, PM, HOG, 'probable', '18 February – 24 August 1980', '1980年2月18日—8月24日'),
    ('', 'Józef Pińkowski', '约瑟夫·平科夫斯基', 1980, 1981, PM, HOG, 'probable', '24 August 1980 – 11 February 1981', '1980年8月24日—1981年2月11日'),
    ('', 'Wojciech Jaruzelski', '沃伊切赫·雅鲁泽尔斯基', 1981, 1985, PM, HOG, 'probable', '11 February 1981 – 6 November 1985', '1981年2月11日—1985年11月6日'),
    ('', 'Zbigniew Messner', '兹比格涅夫·梅斯内尔', 1985, 1988, PM, HOG, 'probable', '6 November 1985 – 27 September 1988', '1985年11月6日—1988年9月27日'),
    ('', 'Mieczysław Rakowski', '米奇斯瓦夫·拉科夫斯基', 1988, 1989, PM, HOG, 'probable', '27 September 1988 – 2 August 1989', '1988年9月27日—1989年8月2日'),
    ('', 'Czesław Kiszczak', '切斯瓦夫·基什恰克', 1989, 1989, PM, HOG, 'probable', '2–24 August 1989, appointed but unable to form a government', '1989年8月2—24日，获任命而未能组阁'),
    ('', 'Tadeusz Mazowiecki', '塔德乌什·马佐维耶茨基', 1989, 1989, PM, HOG, 'probable', '24 August – 31 December 1989, the first non-communist prime minister; then of the Third Republic (P01295)', '1989年8月24日—12月31日，首位非共产党总理；其后为第三共和国总理（P01295）')],
    W + ';' + ARCH, L2)

# --- Third Republic (enwiki lists; archontology.org; the current holders checked on enwiki, 2026-11-19)
RUN(R3, [
    ('R022780', None, None, 1989, 1990, PRES, HOS, 'probable', '31 December 1989 – 22 December 1990, resigned', '1989年12月31日—1990年12月22日，辞职'),
    ('R022782', None, None, 1990, 1995, PRES, HOS, 'probable', '22 December 1990 – 22 December 1995, the first directly elected president', '1990年12月22日—1995年12月22日，首位直选总统'),
    ('R022789', None, None, 1995, 2005, PRES, HOS, 'probable', '23 December 1995 – 23 December 2005', '1995年12月23日—2005年12月23日'),
    ('R022795', None, None, 2005, 2010, PRES, HOS, 'probable', '23 December 2005 – 10 April 2010, killed at Smolensk', '2005年12月23日—2010年4月10日，于斯摩棱斯克遇难'),
    ('', 'Bronisław Komorowski', '布罗尼斯瓦夫·科莫罗夫斯基', 2010, 2010, PRES, HOS, 'probable', 'acting president as marshal of the Sejm, 10 April – 8 July 2010', '以议会议长身份代理总统，2010年4月10日—7月8日', '', '', 'true'),
    ('R022798', None, None, 2010, 2015, PRES, HOS, 'probable', '6 August 2010 – 6 August 2015', '2010年8月6日—2015年8月6日'),
    ('R022801', None, None, 2015, 2025, PRES, HOS, 'probable', '6 August 2015 – 6 August 2025', '2015年8月6日—2025年8月6日'),
    ('R022804', None, None, 2025, '', PRES, HOS, 'probable', 'from 6 August 2025 (in office on 19 November 2026)', '2025年8月6日起（2026年11月19日在任）'),
    ('R022781', None, None, 1989, 1991, PM, HOG, 'probable', '(from 24 August 1989 in the People\'s Republic) to 4 January 1991', '（1989年8月24日起于人民共和国任职）至1991年1月4日'),
    ('R022783', None, None, 1991, 1991, PM, HOG, 'probable', '4 January – 6 December 1991', '1991年1月4日—12月6日'),
    ('R022784', None, None, 1991, 1992, PM, HOG, 'probable', '6 December 1991 – 5 June 1992, voted out', '1991年12月6日—1992年6月5日，遭不信任投票'),
    ('R022785', None, None, 1992, 1992, PM, HOG, 'probable', '5 June – 11 July 1992', '1992年6月5日—7月11日'),
    ('R022786', None, None, 1992, 1993, PM, HOG, 'probable', '11 July 1992 – 26 October 1993', '1992年7月11日—1993年10月26日'),
    ('R022787', None, None, 1993, 1995, PM, HOG, 'probable', '26 October 1993 – 7 March 1995', '1993年10月26日—1995年3月7日'),
    ('R022788', None, None, 1995, 1996, PM, HOG, 'probable', '7 March 1995 – 7 February 1996', '1995年3月7日—1996年2月7日'),
    ('R022790', None, None, 1996, 1997, PM, HOG, 'probable', '7 February 1996 – 31 October 1997', '1996年2月7日—1997年10月31日'),
    ('R022791', None, None, 1997, 2001, PM, HOG, 'probable', '31 October 1997 – 19 October 2001', '1997年10月31日—2001年10月19日'),
    ('R022792', None, None, 2001, 2004, PM, HOG, 'probable', '19 October 2001 – 2 May 2004', '2001年10月19日—2004年5月2日'),
    ('R022793', None, None, 2004, 2005, PM, HOG, 'probable', '2 May 2004 – 31 October 2005', '2004年5月2日—2005年10月31日'),
    ('R022794', None, None, 2005, 2006, PM, HOG, 'probable', '31 October 2005 – 14 July 2006', '2005年10月31日—2006年7月14日'),
    ('R022796', None, None, 2006, 2007, PM, HOG, 'probable', '14 July 2006 – 16 November 2007', '2006年7月14日—2007年11月16日'),
    ('R022797', None, None, 2007, 2014, PM, HOG, 'probable', '16 November 2007 – 22 September 2014', '2007年11月16日—2014年9月22日'),
    ('R022799', None, None, 2014, 2015, PM, HOG, 'probable', '22 September 2014 – 16 November 2015', '2014年9月22日—2015年11月16日'),
    ('R022800', None, None, 2015, 2017, PM, HOG, 'probable', '16 November 2015 – 11 December 2017', '2015年11月16日—2017年12月11日'),
    ('R022802', None, None, 2017, 2023, PM, HOG, 'probable', '11 December 2017 – 13 December 2023', '2017年12月11日—2023年12月13日'),
    ('R022803', None, None, 2023, '', PM, HOG, 'probable', 'from 13 December 2023 (in office on 19 November 2026)', '2023年12月13日起（2026年11月19日在任）')],
    W + ';' + ARCH, L2)
LEFT = LEG_RIDS - USED
assert not LEFT, sorted(LEFT)

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    sp = d.spans(pid)[0]
    lo = s if s is not None else int(sp['start'])
    hi = e if e is not None else (int(sp['end']) if sp['end'] else '')
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    d.add_attribute(pid, attr, val, role, start=lo, end=hi, is_primary=primary, source=src, **kw)
CATH, ORTH, JUD = 'rel.catholicism', 'rel.eastern_orthodoxy', 'rel.judaism'
# restored kingdom
A(REST, 'government_type', 'gov.mon', '', N_, 1386, T, 'Hereditary Piast kings, then Louis I and Jadwiga by agreement with the lords (Privilege of Koszyce, 1374)', '世袭之皮雅斯特诸王，其后路易一世与雅德维加依与权贵之协议继位（《科希策特权》，1374年）')
A(REST, 'government_type', 'gov.mon.elective', '', 1386, N_, F, 'Jagiellonian kings accepted or elected by the lords and from 1493 the Sejm; Nihil novi (1505) bound the king to the Sejm', '雅盖隆诸王由权贵接受或选出，1493年起由议会选出；《无新法》（1505年）使国王受议会约束')
A(REST, 'religion', CATH, 'official', N_, N_, T, 'Latin Christianity, the province of Gniezno', '拉丁基督教，格涅兹诺教省')
A(REST, 'religion', ORTH, 'minor', 1349, N_, F, 'Orthodox Ruthenians of Red Ruthenia and Podolia', '红罗斯与波多利亚之东正教鲁塞尼亚人', cert='disputed')
A(REST, 'language', 'lang.latin', 'official', N_, N_, T, 'Latin of the chancery, the courts and the university', '文书院、法庭与大学之拉丁语')
A(REST, 'language', 'lang.polish', 'majority', N_, N_, F, 'Polish, written from the 15th century (the statutes in Polish translation; Rej\'s and Kochanowski\'s works)', '波兰语，15世纪起见诸书面（诸法令之波兰语译本；雷伊与科哈诺夫斯基之作品）')
A(REST, 'ethnic_group', 'eth.pole', 'ruling', N_, N_, T, 'The Piast and Jagiellonian kings and the Polish nobility', '皮雅斯特与雅盖隆诸王及波兰贵族')
A(REST, 'ethnic_group', 'eth.ruthenian', 'minor', 1349, N_, F, 'Ruthenians of Red Ruthenia, taken by Casimir III (1340–1366)', '卡齐米日三世所取（1340—1366年）红罗斯之鲁塞尼亚人', cert='disputed')
A(REST, 'ethnic_group', 'eth.german', 'small', N_, N_, F, 'German burghers of Kraków and the towns, and of Royal Prussia from 1466', '克拉科夫及诸城之德意志市民，1466年起另有王室普鲁士', cert='disputed')
A(REST, 'capital', 'place.krakow', 'seat', N_, N_, T, 'Kraków (Wawel), the coronation and royal seat', '克拉科夫（瓦维尔），加冕地与王室驻地')
# Teutonic Order
A(TEUT, 'government_type', 'gov.theocracy', '', N_, N_, T, 'Military religious order: the grand master elected for life by the general chapter, ruling through commanderies', '军事修会：大团长由总会终身选出，经各骑士团分团统治')
A(TEUT, 'religion', CATH, 'official', N_, N_, T, 'Latin Christianity; the Prussian bishoprics under the Order\'s influence', '拉丁基督教；普鲁士诸主教区受骑士团影响')
A(TEUT, 'language', 'lang.middle_high_german', 'official', N_, N_, T, 'German of the Order\'s chancery (Middle High German, later Early New High German) beside Latin', '骑士团文书院之德语（中古高地德语，后为早期新高地德语），与拉丁语并用')
A(TEUT, 'language', 'lang.latin', 'official', N_, N_, F, 'Latin of the charters and the church', '特许状与教会之拉丁语')
A(TEUT, 'ethnic_group', 'eth.german', 'ruling', N_, N_, T, 'The German knights of the Order and the settlers of the towns and villages', '骑士团之德意志骑士及城镇与村庄之移民')
A(TEUT, 'ethnic_group', 'eth.old_prussian', 'majority', N_, 1410, F, 'The subjugated Prussians, still a majority in the countryside of the east', '被征服之普鲁士人，在东部乡村仍占多数', cert='disputed')
A(TEUT, 'ethnic_group', 'eth.pole', 'minor', 1309, 1466, F, 'Poles and Pomeranians of Pomerelia and the Chełmno Land', '波美雷利亚与海乌姆诺地区之波兰人与波美拉尼亚人', cert='disputed')
A(TEUT, 'capital', 'place.elblag', 'seat', N_, 1309, F, 'Elbing, seat of the land masters of Prussia; the grand masters resided at Acre and from 1291 at Venice', '埃尔宾，普鲁士地区长官之驻地；大团长驻阿卡，1291年起驻威尼斯')
A(TEUT, 'capital', 'place.marienburg', 'seat', 1309, 1457, T, 'Marienburg, the grand master\'s seat until it was sold to the Polish king (1457)', '马利恩堡，大团长驻地，至其被卖予波兰国王（1457年）')
A(TEUT, 'capital', 'place.konigsberg', 'seat', 1457, N_, F, 'Königsberg, the grand master\'s seat after the loss of Marienburg', '柯尼斯堡，失去马利恩堡后之大团长驻地')
# Commonwealth
A(PLC, 'government_type', 'gov.mon.elective', '', N_, N_, T, 'Elected kings with the Sejm and Senate (the nobles\' democracy); free elections from 1573', '选举产生之国王与议会及参议院共治（贵族民主制）；1573年起自由选举')
A(PLC, 'religion', CATH, 'official', N_, N_, T, 'Latin Christianity, with the Warsaw Confederation\'s toleration (1573); the Uniate church from 1596', '拉丁基督教，有华沙联盟协约之宗教宽容（1573年）；1596年起有东仪天主教会')
A(PLC, 'religion', ORTH, 'major', N_, 1648, F, 'Orthodox Ruthenians of the Lithuanian and Ukrainian lands (in part Uniate after 1596)', '立陶宛与乌克兰诸地之东正教鲁塞尼亚人（1596年后部分归东仪天主教）', cert='disputed')
A(PLC, 'religion', JUD, 'small', N_, N_, F, 'Jews, about a tenth of the population (700,000 in 1569)', '犹太人，约占人口十分之一（1569年约70万）', cert='disputed')
A(PLC, 'language', 'lang.polish', 'official', N_, N_, T, 'Polish, the language of the nobility and the Sejm', '波兰语，贵族与议会之语言')
A(PLC, 'language', 'lang.latin', 'official', N_, N_, F, 'Latin of the courts and diplomacy', '法庭与外交之拉丁语')
A(PLC, 'language', 'lang.ruthenian', 'official', N_, 1697, F, 'Ruthenian of the Lithuanian chancery and the Statutes of Lithuania, until Polish replaced it (1697)', '立陶宛文书院及《立陶宛法典》之鲁塞尼亚语，至1697年为波兰语所代')
A(PLC, 'ethnic_group', 'eth.pole', 'ruling', N_, N_, T, 'The Polish and polonised nobility (szlachta) and the kings\' court; about 4.5 of 7 million in 1569', '波兰及波兰化之贵族（施拉赫塔）与王廷；1569年约占700万中之450万')
A(PLC, 'ethnic_group', 'eth.ruthenian', 'major', N_, N_, F, 'Ruthenians, about 2 million in 1569', '鲁塞尼亚人，1569年约200万', cert='disputed')
A(PLC, 'ethnic_group', 'eth.lithuanian', 'small', N_, N_, F, 'Lithuanians, about 750,000 in 1569', '立陶宛人，1569年约75万', cert='disputed')
A(PLC, 'ethnic_group', 'eth.jew', 'small', N_, N_, F, 'Jews, about 700,000 in 1569', '犹太人，1569年约70万', cert='disputed')
A(PLC, 'capital', 'place.krakow', 'seat', N_, 1596, F, 'Kraków, until Sigismund III moved the court to Warsaw', '克拉科夫，至齐格蒙特三世将宫廷迁往华沙止')
A(PLC, 'capital', 'place.warsaw', 'seat', 1596, N_, T, 'Warsaw, seat of the Sejm (from 1569) and of the court (from 1596); Kraków stayed the coronation city', '华沙，议会（1569年起）与宫廷（1596年起）之驻地；克拉科夫仍为加冕城市')
# Second Republic
A(R2, 'government_type', 'gov.rep.parliamentary', '', N_, 1926, T, 'Parliamentary republic under the Small Constitution (1919) and the March Constitution (1921), the president elected by the National Assembly', '依小宪法（1919年）与三月宪法（1921年）之议会共和国，总统由国民大会选举')
A(R2, 'government_type', 'gov.personalist', '', 1926, 1935, F, 'Piłsudski\'s personal rule after the May Coup, behind formal presidents and prime ministers (the Sanation; the Brest trials)', '五月政变后毕苏斯基于名义总统与总理之后之个人统治（萨纳齐亚；布列斯特审判）')
A(R2, 'government_type', 'gov.auth', '', 1935, N_, F, 'Authoritarian rule of Piłsudski\'s successors (Mościcki, Rydz-Śmigły, the Camp of National Unity) under the April Constitution', '毕苏斯基之继承者（莫希茨基、雷兹-希米格维、国民团结阵营）依四月宪法之威权统治')
A(R2, 'religion', CATH, 'majority', N_, N_, T, 'Roman and Greek Catholics, 75 per cent in 1931; the Concordat of 1925', '罗马与希腊天主教徒，1931年占75%；1925年政教协定')
A(R2, 'religion', ORTH, 'minor', N_, N_, F, 'Orthodox, 11.8 per cent in 1931', '东正教徒，1931年占11.8%')
A(R2, 'religion', JUD, 'small', N_, N_, F, 'Jews, 9.8 per cent in 1931', '犹太教徒，1931年占9.8%')
A(R2, 'language', 'lang.polish', 'official', N_, N_, T, 'Polish; German, Ukrainian, Belarusian and Lithuanian recognised regionally', '波兰语；德语、乌克兰语、白俄罗斯语与立陶宛语获地方承认')
A(R2, 'ethnic_group', 'eth.pole', 'ruling', N_, N_, T, 'Poles, about 69 per cent (census of 1931, by mother tongue)', '波兰人，约69%（1931年普查，按母语）')
A(R2, 'ethnic_group', 'eth.ukrainian', 'minor', N_, N_, F, 'Ukrainians, about 14 per cent (1931)', '乌克兰人，约14%（1931年）', cert='disputed')
A(R2, 'ethnic_group', 'eth.jew', 'small', N_, N_, F, 'Jews, about 9 per cent (1931, by mother tongue)', '犹太人，约9%（1931年，按母语）', cert='disputed')
A(R2, 'capital', 'place.warsaw', 'seat', N_, N_, T, 'Warsaw', '华沙')
# People's Republic
A(PRL, 'government_type', 'gov.party.communist', '', N_, N_, T, 'Communist rule of the Polish Workers\' Party and from 1948 the Polish United Workers\' Party, its leading role written into the constitution (1976)', '波兰工人党及1948年起波兰统一工人党之共产党统治，其领导地位载入宪法（1976年）')
A(PRL, 'ideology', 'ideo.marxism_leninism', 'official', N_, N_, T, 'Marxism–Leninism', '马克思列宁主义')
A(PRL, 'religion', CATH, 'predominant', N_, N_, T, 'Catholics, about nine-tenths after the war; the Church kept its independence under the regime', '天主教徒，战后约占十分之九；教会在该政权下保持独立')
A(PRL, 'language', 'lang.polish', 'official', N_, N_, T, 'Polish', '波兰语')
A(PRL, 'ethnic_group', 'eth.pole', 'ruling', N_, N_, T, 'Poles, about 97 per cent after the border changes, expulsions and exchanges of 1944–1947', '波兰人，经1944—1947年边界变动、驱逐与交换后约占97%')
A(PRL, 'capital', 'place.lublin', 'seat', N_, 1945, F, 'Lublin, seat of the PKWN and the Provisional Government until Warsaw was taken (January 1945)', '卢布林，民族解放委员会与临时政府驻地，至取得华沙（1945年1月）止')
A(PRL, 'capital', 'place.warsaw', 'seat', 1945, N_, T, 'Warsaw (many ministries in Łódź during the rebuilding, 1945–1949)', '华沙（重建期间多部委驻罗兹，1945—1949年）')
# Third Republic
A(R3, 'government_type', 'gov.rep.semi_presidential', '', N_, N_, T, 'Premier-presidential: the president elected by the National Assembly (1989), directly from 1990; the government responsible to the Sejm (Small Constitution 1992, constitution 1997; A.3: president and prime minister)', '总理—总统制：总统由国民大会选出（1989年），1990年起直选；政府对议会负责（1992年小宪法、1997年宪法；A.3：总统与总理）')
A(R3, 'religion', CATH, 'predominant', N_, N_, T, 'Catholics, about 87 per cent (2011); 71 per cent in the census of 2021', '天主教徒，约87%（2011年）；2021年普查为71%')
A(R3, 'language', 'lang.polish', 'official', N_, N_, T, 'Polish', '波兰语')
A(R3, 'ethnic_group', 'eth.pole', 'ruling', N_, N_, T, 'Poles, about 97 per cent', '波兰人，约97%')
A(R3, 'capital', 'place.warsaw', 'seat', N_, N_, T, 'Warsaw', '华沙')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def MS(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, aen + ' ' + pen, azh + pzh)
GA = lambda name, yrs, a: (f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².', f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。')
def G(a, ay, name, yrs, p, py, pm, pc, pen, pzh, aen='', azh=''):
    e_, z_ = GA(name, yrs, a)
    return MS(a, ay, 'gis', CLIO, 'probable', e_ + (' ' + aen if aen else ''), z_ + azh, p, py, pm, W, pc, pen, pzh)
EST = lambda yr, v, b_en, b_zh: (f'Population: estimate for {yr}, about {v} million ({b_en}).', f'人口：{yr}年估计，约{v}百万（{b_zh}）。')
PUB = lambda yr, v, b_en, b_zh: (f'Population: {b_en} for {yr}, {v} million.', f'人口：{yr}年{b_zh}，{v}百万。')
CEN = lambda yr, v: (f'Population: census of {yr}, {v} million.', f'人口：{yr}年普查，{v}百万。')
MEAS = {
    REST: [G(240.7, 1360, 'Kingdom of Poland', '1352–1362', 2.0, 1360, 'estimate', 'disputed', *EST(1360, '2.0', 'Casimir III\'s kingdom with Red Ruthenia; the usual order of magnitude', '卡齐米日三世含红罗斯之王国；通行之量级'),
             aen='The polygon includes Masovia, a fief from 1351.', azh='多边形含1351年起为封地之马佐夫舍。'),
           G(230.1, 1380, 'Kingdom of Poland', '1375–1384', 2.2, 1380, 'estimate', 'disputed', *EST(1380, '2.2', 'the kingdom under Louis I', '路易一世治下之王国')),
           G(285.4, 1445, 'Kingdom of Poland', '1440–1449', 3.0, 1445, 'estimate', 'disputed', *EST(1445, '3.0', 'the Crown with Podolia', '含波多利亚之王冠领地')),
           MS(315.8, 1480, 'derived', CLIO, 'probable', 'Area: derived, Cliopatria\'s "Kingdom of Poland" 1440–1449 (285.4 thousand km²) and the land taken from the Order in 1466 (the "Teutonic Order" layer falls from 68.8 to 38.4): 315.8 thousand km². Cliopatria draws the Crown with Lithuania after 1450 ("House of Jagiellon").',
              '面积：推算，Cliopatria 1440—1449年“Kingdom of Poland”（285.4千平方公里）加1466年取自骑士团之地（“Teutonic Order”图层由68.8降至38.4）：315.8千平方公里。1450年后Cliopatria将王冠领地与立陶宛合绘（“House of Jagiellon”）。',
              3.5, 1480, 'estimate', W, 'disputed', *EST(1480, '3.5', 'the Crown with Royal Prussia', '含王室普鲁士之王冠领地')),
           MS(315.8, 1550, 'derived', CLIO, 'probable', 'Area: derived as for 1480 (315.8 thousand km²); Masovia, incorporated in 1526, is inside the earlier polygon as a fief.', '面积：推算同1480年（315.8千平方公里）；1526年并入之马佐夫舍此前已作为封地计入多边形。',
              4.5, 1560, 'estimate', W, 'disputed', *EST(1560, '4.5', 'the Crown before the Union of Lublin; the Commonwealth had about 7 million in 1569, 4.5 million of them Poles (enwiki)', '卢布林联合前之王冠领地；联邦1569年约700万人，其中波兰人450万（英文维基）'))],
    TEUT: [G(112.4, 1290, 'Teutonic Order', '1272–1304', 0.22, 1300, 'published', 'disputed', *PUB(1300, '0.22', 'estimate of about 220,000 at the beginning of the 14th century (enwiki)', '14世纪初约22万之估计（英文维基）')),
           G(144.6, 1380, 'Teutonic Order', '1352–1401', 0.45, 1400, 'estimate', 'disputed', *EST(1400, '0.45', 'Prussia with Pomerelia after the settlement', '移民后含波美雷利亚之普鲁士')),
           G(150.9, 1420, 'Teutonic Order', '1415–1421', 0.4, 1420, 'estimate', 'disputed', *EST(1420, '0.4', 'after the war of 1409–1411', '1409—1411年战争之后'),
             aen='The next polygon (1422–1458, 68.8 thousand km²) is undersized and not used.', azh='其后多边形（1422—1458年，68.8千平方公里）偏小，未采用。'),
           G(38.4, 1480, 'Teutonic Order', '1468–1496', 0.3, 1500, 'estimate', 'disputed', *EST(1500, '0.3', 'the Order\'s eastern Prussia', '骑士团之东普鲁士'))],
    PLC: [G(940.1, 1620, 'Polish-Lithuanian Commonwealth', '1619–1621', 12.0, 1618, 'published', 'disputed', *PUB(1618, '12', 'estimate of Kopczyński and Tygielski after the Truce of Deulino (enwiki)', '科普钦斯基与蒂杰尔斯基对杰乌利诺停战后之估计（英文维基）')),
          G(759.1, 1665, 'Polish-Lithuanian Commonwealth', '1662–1672', 8.0, 1660, 'estimate', 'disputed', *EST(1660, '8', 'after at least 4 million deaths in 1648–1657 and the loss of land (enwiki)', '1648—1657年至少400万人死亡并失地之后（英文维基）')),
          G(725.5, 1690, 'Polish-Lithuanian Commonwealth', '1687–1695', 10.0, 1690, 'estimate', 'disputed', *EST(1690, '10', 'recovering before the Great Northern War', '大北方战争前之恢复')),
          G(763.4, 1715, 'Polish-Lithuanian Commonwealth', '1713–1720', 9.0, 1717, 'published', 'disputed', *PUB(1717, '9', 'estimate after the war and the plague (enwiki)', '战争与瘟疫后之估计（英文维基）')),
          G(763.1, 1740, 'Polish-Lithuanian Commonwealth', '1734–1740', 12.0, 1750, 'estimate', 'disputed', *EST(1750, '12', 'between 9 million in 1717 and 14 million before the first partition (enwiki)', '介于1717年900万与第一次瓜分前1400万之间（英文维基）')),
          G(532.9, 1780, 'Polish-Lithuanian Commonwealth', '1775–1790', 11.0, 1792, 'published', 'disputed', *PUB(1792, '11', 'estimate after the first partition (enwiki)', '第一次瓜分后之估计（英文维基）'))],
    R2: [G(373.3, 1921, 'Second Polish Republic', '1920–1923', 27.224, 1921, 'published', 'probable', *PUB(1921, '27.224', 'official estimate (the census of 1921 counted 25.69 million without Upper Silesia and Vilnius)', '官方估计（1921年普查不含上西里西亚与维尔纽斯，计2569万）')),
         G(373.2, 1931, 'Second Polish Republic', '1924–1935', 31.916, 1931, 'census', 'probable', *CEN(1931, '31.916')),
         G(373.1, 1938, 'Second Polish Republic', '1936–1938', 34.849, 1938, 'published', 'probable', *PUB(1938, '34.849', 'official estimate', '官方估计'))],
    PRL: [MS(312.7, 1946, 'published', W, 'probable', 'Area: official figure, 312,685 km² (enwiki infobox); Cliopatria draws no polygon for Poland in 1944–1952.', '面积：官方数字，312,685平方公里（英文维基信息框）；1944—1952年Cliopatria无波兰多边形。',
              23.777, 1946, 'published', W, 'probable', *PUB(1946, '23.777', 'official estimate', '官方估计')),
          G(314.6, 1953, 'Republic of Poland', '1953–1968', 24.614, 1950, 'census', 'probable', *CEN(1950, '24.614')),
          G(314.6, 1960, 'Republic of Poland', '1953–1968', 29.406, 1960, 'census', 'probable', *CEN(1960, '29.406')),
          G(314.6, 1975, 'Republic of Poland', '1969–1989', 35.061, 1978, 'census', 'probable', *CEN(1978, '35.061')),
          G(314.6, 1985, 'Republic of Poland', '1969–1989', 37.879, 1988, 'census', 'probable', *CEN(1988, '37.879'))],
    R3: [G(314.1, 1995, 'Republic of Poland', '1992–2023', 38.588, 1995, 'published', 'probable', *PUB(1995, '38.588', 'official estimate', '官方估计')),
         G(314.1, 2021, 'Republic of Poland', '1992–2023', 38.036, 2021, 'census', 'probable', *CEN(2021, '38.036'))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 7. events (§4a): every phase boundary explained (V35); existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def mark(eid, pid, marks):
    rows = [x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid]
    if rows:
        for x in rows:
            if x['marks'] != marks:
                d._note('set_event_link', f'{eid};{pid}', f'marks {x["marks"] or "∅"} -> {marks}', W); x['marks'] = marks; d._touch('event_polities')
    else:
        d.link_event(eid, pid, 'party', marks, source=W)
PH_ = 'phase'
EVS = [
    ('Coronation of Władysław I at Kraków', '瓦迪斯瓦夫一世于克拉科夫加冕', 'evt.succession', 1320, 1320, [(REST, 'party', 'start'), (KRK, 'party', 'end')],
     'Archbishop Janisław crowned Władysław I the Elbow-high king of Poland in Wawel Cathedral (20 January 1320), with Pope John XXII\'s consent.', '大主教雅尼斯瓦夫于瓦维尔主教座堂为肘高者瓦迪斯瓦夫一世加冕为波兰国王（1320年1月20日），得教宗若望二十二世之同意。'),
    ('Polish–Teutonic War (1326–1332)', '波兰—条顿战争（1326—1332年）', 'evt.war', 1326, 1332, [(REST, 'party', ''), (TEUT, 'party', '')],
     'Władysław I fought the Order and its Bohemian ally over Pomerelia; the Order took Kuyavia and Dobrzyń, and the battle of Płowce (1331) was indecisive.', '瓦迪斯瓦夫一世为争夺波美雷利亚与骑士团及其盟友波希米亚交战；骑士团取库亚维与多布任，普沃夫采之战（1331年）未分胜负。'),
    ('Treaty of Kalisz (1343)', '卡利什条约（1343年）', 'evt.treaty', 1343, 1343, [(REST, 'party', ''), (TEUT, 'party', '')],
     'Casimir III recovered Kuyavia and Dobrzyń and left Pomerelia and the Chełmno Land to the Order as a perpetual alms.', '卡齐米日三世收回库亚维与多布任，将波美雷利亚与海乌姆诺地区作为“永久施舍”留予骑士团。'),
    ('Privilege of Koszyce', '科希策特权', 'evt.reform', 1374, 1374, [(REST, 'party', '')],
     'Louis I exempted the nobility from most taxes in return for the succession of one of his daughters (17 September 1374).', '路易一世免除贵族大部分赋税，以换取其一女之继承权（1374年9月17日）。'),
    ('Thirteen Years\' War (1454–1466)', '十三年战争（1454—1466年）', 'evt.war', 1454, 1466, [(REST, 'party', PH_), (TEUT, 'party', '')],
     'The Prussian Confederation rose against the Order and placed itself under Casimir IV (1454); after the sale of Marienburg (1457) and Świecino (1462) the Order sued for peace.', '普鲁士联盟起而反抗骑士团并归附卡齐米日四世（1454年）；马利恩堡被卖（1457年）与希维茨诺之战（1462年）后骑士团求和。'),
    ('Second Peace of Thorn (1466)', '第二次托伦和约（1466年）', 'evt.treaty', 1466, 1466, [(REST, 'party', ''), (TEUT, 'party', PH_)],
     'Pomerelia, the Chełmno Land, Marienburg, Elbing and Warmia passed to Poland as Royal Prussia; the grand master became the Polish king\'s vassal, bound to homage and military aid (19 October 1466).', '波美雷利亚、海乌姆诺地区、马利恩堡、埃尔宾与瓦尔米亚作为王室普鲁士归波兰；大团长成为波兰国王之封臣，须效忠与出兵（1466年10月19日）。', {'source': W + ';' + EBSCO}),
    ('War of the Priests (1467–1479)', '教士战争（1467—1479年）', 'evt.war', 1467, 1479, [(REST, 'party', ''), (TEUT, 'party', ''), (HUNG, 'party', '')],
     'Casimir IV fought the chapter of Warmia over its bishop; Grand Master Martin Truchseß joined Hungary against Poland (1478) and was forced to renew his homage (1479).', '卡齐米日四世与瓦尔米亚主教座堂圣职团争夺主教人选；大团长马丁·特鲁赫塞斯与匈牙利联合反波兰（1478年），后被迫重新效忠（1479年）。'),
    ('Nihil novi', '《无新法》', 'evt.constitution', 1505, 1505, [(REST, 'party', PH_)],
     'The Sejm of Radom forbade the king to make new laws without the consent of the senate and the chamber of deputies (1505).', '拉多姆议会禁止国王未经参议院与众议院同意制定新法（1505年）。'),
    ('Polish–Teutonic War (1519–1521)', '波兰—条顿战争（1519—1521年）', 'evt.war', 1519, 1521, [(REST, 'party', ''), (TEUT, 'party', '')],
     'Grand Master Albert refused homage and fought Sigismund I with Muscovite subsidies; the truce of Thorn (1521) led to the secularisation of 1525.', '大团长阿尔布雷希特拒绝效忠，并借莫斯科之资助与齐格蒙特一世交战；托伦停战（1521年）导致1525年之世俗化。', {'source': W + ';' + RWP}),
    ('Teutonic conquest of Pomerelia and the move to Marienburg', '条顿骑士团征服波美雷利亚并迁驻马利恩堡', 'evt.annexation', 1308, 1309, [(TEUT, 'party', PH_), (KRK, 'affected', '')],
     'The Order seized Gdańsk (November 1308) and Pomerelia, bought out Brandenburg\'s claim (Treaty of Soldin, 1309) and moved the grand master\'s seat from Venice to Marienburg (1309).', '骑士团夺取格但斯克（1308年11月）与波美雷利亚，以索尔丁条约（1309年）买断勃兰登堡之继承要求，并将大团长驻地自威尼斯迁至马利恩堡（1309年）。'),
    ('First Peace of Thorn (1411)', '第一次托伦和约（1411年）', 'evt.treaty', 1411, 1411, [(REST, 'party', ''), (TEUT, 'party', ''), (LITH, 'party', '')],
     'After Grunwald the Order kept most of its land but returned Samogitia to Lithuania for life and paid a large indemnity (1 February 1411).', '格伦瓦尔德之战后骑士团保有大部领土，但将萨莫吉希亚终身归还立陶宛并支付巨额赔款（1411年2月1日）。'),
    ('Warsaw Confederation', '华沙联盟协约', 'evt.reform', 1573, 1573, [(PLC, 'party', '')],
     'The convocation Sejm guaranteed peace among the religions to the nobility (28 January 1573), the first such act in Europe.', '召集议会保证贵族之间宗教和平（1573年1月28日），为欧洲首个此类法令。'),
    ('Henrician Articles', '《亨利条款》', 'evt.constitution', 1573, 1573, [(PLC, 'party', '')],
     'The terms sworn by every elected king from Henry of Valois (1573): free election, regular Sejms, no war or taxes without the Sejm, and the right of resistance.', '自瓦卢瓦的亨利起每位当选国王所宣誓之条款（1573年）：自由选举、定期召开议会、未经议会不得宣战或征税，及反抗权。'),
    ('Battle of Kircholm', '基尔霍尔姆之战', 'evt.battle', 1605, 1605, [(PLC, 'party', ''), (SWE, 'party', '')],
     'Jan Karol Chodkiewicz\'s Lithuanian army, about a third of the Swedish strength, routed Charles IX near Riga (27 September 1605).', '扬·卡罗尔·霍德凯维奇之立陶宛军，兵力约为瑞典军三分之一，于里加附近击溃查理九世（1605年9月27日）。'),
    ('Second Northern War', '第二次北方战争', 'evt.war', 1655, 1660, [(PLC, 'party', ''), (SWE, 'party', ''), (PRU, 'party', '')],
     'Charles X Gustav overran most of the Commonwealth (the Deluge); the defence of Częstochowa and the Russian, Danish and Austrian wars on Sweden turned it, ended by the Peace of Oliva (1660).', '查理十世·古斯塔夫席卷联邦大部（大洪水）；琴斯托霍瓦之守卫及俄国、丹麦与奥地利对瑞典之战扭转局势，以奥利瓦和约（1660年）告终。'),
    ('Truce of Andrusovo', '安德鲁索沃停战', 'evt.treaty', 1667, 1667, [(PLC, 'party', PH_), (RUS, 'party', '')],
     'The Commonwealth ceded Smolensk, Chernihiv and Ukraine east of the Dnieper (with Kiev, at first for two years) to Russia (30 January 1667).', '联邦将斯摩棱斯克、切尔尼戈夫及第聂伯河以东乌克兰（含基辅，初定为两年）割予俄国（1667年1月30日）。'),
    ('Battle of Khotyn (1673)', '霍京之战（1673年）', 'evt.battle', 1673, 1673, [(PLC, 'party', ''), (OTT, 'party', '')],
     'Hetman John Sobieski destroyed an Ottoman army at Khotyn (11 November 1673), the victory that made him king.', '统领扬·索别斯基于霍京歼灭奥斯曼军（1673年11月11日），此胜使其登上王位。'),
    ('Silent Sejm', '“无声议会”', 'evt.reform', 1717, 1717, [(PLC, 'party', PH_), (RUS, 'party', '')],
     'A one-day Sejm under Russian mediation ended the Tarnogród Confederation, limited the army to about 24,000 and Saxon troops in Poland (1 February 1717).', '俄国调停下召开之一日议会结束塔尔诺格鲁德联盟，将军队限于约2.4万人并限制萨克森驻军（1717年2月1日）。'),
    ('Bar Confederation', '巴尔联盟', 'evt.revolt', 1768, 1772, [(PLC, 'party', ''), (RUS, 'party', '')],
     'A confederation of nobles against Russian domination and the king fought Russian troops for four years; its defeat preceded the first partition.', '反对俄国控制与国王之贵族联盟与俄军交战四年；其失败为第一次瓜分之前奏。'),
    ('Commission of National Education', '国民教育委员会', 'evt.reform', 1773, 1773, [(PLC, 'party', '')],
     'Created by the Sejm (14 October 1773) from the Jesuit property, the first ministry of education in Europe, reforming the universities and schools.', '议会以耶稣会财产设立（1773年10月14日），为欧洲首个教育部，改革大学与学校。'),
    ('Constitution of 3 May 1791', '五三宪法', 'evt.constitution', 1791, 1791, [(PLC, 'party', '')],
     'The Great Sejm adopted Europe\'s first codified national constitution, abolishing the liberum veto and making the throne hereditary (3 May 1791); overturned after the Russian invasion of 1792.', '四年议会通过欧洲首部成文国家宪法，废除自由否决权并使王位世袭（1791年5月3日）；1792年俄国入侵后被推翻。'),
    ('Kościuszko Uprising', '柯斯丘什科起义', 'evt.revolt', 1794, 1794, [(PLC, 'party', ''), (RUS, 'party', ''), (PRU, 'party', '')],
     'Tadeusz Kościuszko\'s rising against Russia and Prussia (March–November 1794), won at Racławice and lost at Maciejowice and Praga.', '塔德乌什·柯斯丘什科反抗俄国与普鲁士之起义（1794年3—11月），胜于拉茨瓦维采，败于马切约维采与布拉加。'),
    ('Restoration of Polish independence', '波兰恢复独立', 'evt.independence', 1918, 1918, [(R2, 'party', 'start')],
     'The Regency Council handed military command (11 November) and then all authority (14 November 1918) to Józef Piłsudski as the German and Austrian occupation collapsed.', '德国与奥地利占领瓦解之际，摄政委员会将军事指挥权（11月11日）继而全部权力（1918年11月14日）移交约瑟夫·毕苏斯基。', {'source': W + ';' + UCA}),
    ('March Constitution (Poland)', '三月宪法（波兰）', 'evt.constitution', 1921, 1921, [(R2, 'party', '')],
     'The Legislative Sejm adopted a parliamentary constitution with a weak president elected by the National Assembly (17 March 1921).', '立法议会通过议会制宪法，总统由国民大会选出、权力弱小（1921年3月17日）。'),
    ('Battle of Warsaw (1920)', '华沙战役（1920年）', 'evt.battle', 1920, 1920, [(R2, 'party', ''), (RSFSR, 'party', '')],
     'Piłsudski\'s counter-offensive from the Wieprz (16 August 1920) routed Tukhachevsky\'s Red Army before Warsaw.', '毕苏斯基自维普日河反攻（1920年8月16日），于华沙城下击溃图哈切夫斯基之红军。'),
    ('May Coup (Poland)', '五月政变（波兰）', 'evt.coup', 1926, 1926, [(R2, 'party', PH_)],
     'Piłsudski marched on Warsaw with loyal regiments (12–14 May 1926); President Wojciechowski and Witos\' government resigned.', '毕苏斯基率忠于己之部队进军华沙（1926年5月12—14日）；沃伊切霍夫斯基总统与维托斯政府辞职。'),
    ('April Constitution of Poland', '四月宪法（波兰）', 'evt.constitution', 1935, 1935, [(R2, 'party', PH_)],
     'A presidential constitution giving the president authority over all organs of state (23 April 1935); Piłsudski died three weeks later (12 May).', '赋予总统统辖全部国家机关之权之总统制宪法（1935年4月23日）；三周后毕苏斯基去世（5月12日）。'),
    ('German invasion of Poland', '德国入侵波兰', 'evt.invasion', 1939, 1939, [(R2, 'affected', 'end'), (REICH, 'party', '')],
     'Germany attacked on 1 September 1939; Warsaw capitulated on 28 September and the last Polish forces on 6 October, as the Soviet army occupied the east.', '德国于1939年9月1日进攻；华沙于9月28日投降，最后之波兰部队于10月6日投降，苏军同时占领东部。', {'source': W + ';' + UCA}),
    ('PKWN Manifesto', '波兰民族解放委员会宣言', 'evt.revolution', 1944, 1944, [(PRL, 'party', 'start')],
     'The Polish Committee of National Liberation, formed in Moscow, proclaimed itself the government of liberated Poland (22 July 1944) and settled at Lublin.', '于莫斯科组成之波兰民族解放委员会宣布为解放区波兰之政府（1944年7月22日），驻卢布林。'),
    ('Unification Congress of the Polish United Workers\' Party', '波兰统一工人党统一代表大会', 'evt.congress', 1948, 1948, [(PRL, 'party', PH_)],
     'The Polish Workers\' Party absorbed the purged Polish Socialist Party into the Polish United Workers\' Party (15–21 December 1948).', '波兰工人党将经清洗之波兰社会党并入波兰统一工人党（1948年12月15—21日）。'),
    ('Constitution of the Polish People\'s Republic', '波兰人民共和国宪法', 'evt.constitution', 1952, 1952, [(PRL, 'party', '')],
     'The Soviet-model constitution of 22 July 1952 renamed the state the Polish People\'s Republic and replaced the presidency with the Council of State.', '1952年7月22日之苏联式宪法改国名为波兰人民共和国，并以国务委员会取代总统职位。'),
    ('Founding of the Warsaw Pact', '华沙条约组织成立', 'evt.treaty', 1955, 1955, [(PRL, 'party', ''), (USSR, 'party', '')],
     'The Soviet Union and seven allies signed the Treaty of Friendship, Co-operation and Mutual Assistance at Warsaw (14 May 1955).', '苏联与七个盟国于华沙签订《友好合作互助条约》（1955年5月14日）。'),
    ('Polish October', '波兰十月', 'evt.reform', 1956, 1956, [(PRL, 'party', PH_)],
     'After the Poznań protests (June 1956) the party restored Gomułka as first secretary against Soviet pressure (21 October 1956), ending Stalinist rule.', '波兹南事件（1956年6月）后，该党顶住苏联压力恢复哥穆尔卡第一书记之职（1956年10月21日），结束斯大林主义统治。'),
    ('December 1970 protests in Poland', '1970年12月波兰抗议', 'evt.revolt', 1970, 1970, [(PRL, 'party', PH_)],
     'Price rises set off strikes on the Baltic coast that the army put down with dozens killed (14–19 December 1970); Gierek replaced Gomułka.', '物价上涨引发波罗的海沿岸罢工，遭军队镇压，数十人死亡（1970年12月14—19日）；盖莱克取代哥穆尔卡。'),
    ('August Agreements', '八月协议', 'evt.treaty', 1980, 1980, [(PRL, 'party', PH_)],
     'The government conceded independent trade unions to the strikers of Gdańsk, Szczecin and Jastrzębie (31 August 1980), the birth of Solidarity.', '政府向格但斯克、什切青与亚斯琴别的罢工者让步，承认独立工会（1980年8月31日），团结工会由此诞生。'),
    ('Martial law in Poland', '波兰戒严', 'evt.coup', 1981, 1983, [(PRL, 'party', '')],
     'Jaruzelski\'s Military Council of National Salvation suspended civil rights and interned Solidarity\'s leaders (13 December 1981 – 22 July 1983).', '雅鲁泽尔斯基之救国军事委员会中止公民权利并拘押团结工会领导人（1981年12月13日—1983年7月22日）。'),
    ('Polish Round Table Agreement', '波兰圆桌会议', 'evt.congress', 1989, 1989, [(PRL, 'party', ''), (R3, 'party', '')],
     'Talks between the government and the opposition (6 February – 5 April 1989) re-legalised Solidarity and set partly free elections and a senate and presidency.', '政府与反对派之会谈（1989年2月6日—4月5日）恢复团结工会之合法地位，并确定半自由选举及设立参议院与总统职位。'),
    ('Balcerowicz Plan', '巴尔采罗维奇计划', 'evt.reform', 1990, 1990, [(R3, 'party', '')],
     'Leszek Balcerowicz\'s shock therapy freed prices and made the złoty convertible from 1 January 1990.', '莱谢克·巴尔采罗维奇之休克疗法自1990年1月1日起放开价格并使兹罗提可兑换。'),
    ('1997 Constitution of Poland', '1997年波兰宪法', 'evt.constitution', 1997, 1997, [(R3, 'party', '')],
     'Adopted by the National Assembly (2 April) and approved by referendum (25 May 1997); in force from 17 October 1997.', '国民大会通过（4月2日）并经公投批准（1997年5月25日）；1997年10月17日生效。'),
    ('Accession of Poland to NATO', '波兰加入北约', 'evt.treaty', 1999, 1999, [(R3, 'party', '')],
     'Poland joined NATO with the Czech Republic and Hungary (12 March 1999).', '波兰与捷克及匈牙利一同加入北约（1999年3月12日）。')]
for en, zh, typ, s, e, links, nen, nzh, *kw in EVS:
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
mark('E03750', TEUT, PH_)                                  # Grunwald (1410)
mark('E03823', PLC, PH_)                                   # Khmelnytsky Uprising (1648)
mark('E03627', R3, PH_)                                    # 2004 enlargement of the European Union
for eid, pid, role in [('E03441', REST, 'party'), ('E03446', PLC, 'party'), ('E03745', TEUT, 'party'), ('E03928', R2, 'affected')]:
    if not any(x['event_id'] == eid and x['polity_id'] == pid for x in d.t['event_polities']):
        d.link_event(eid, pid, role, '', source=W)

# ------------------------------------------------------------------ 8. records (exclusions.csv)
XR = [d.add_exclusion(region_id=CE, name_en='Lemko republics (Florynka and Komańcza)', name_zh='兰科诸共和国（弗沃林卡与科曼恰）', start=1918, end=1920,
                      start_precision='exact', end_precision='exact', outcome='i1', related_polity_id=R2, source=W + ';' + ZIEBA,
                      reason_en='Tested (S230 C110; D2 a): the Lemko-Rusyn council at Florynka (5 December 1918 – March 1920, under Jarosław Kaczmarczyk) ran its villages but sought '
                                'union first with a democratic Russia and then with Czechoslovakia, had no army able to hold its ground and no foreign relations; the Polish authorities '
                                'arrested its leaders in March 1920. The pro-Ukrainian Komańcza republic (4 November 1918 – 24 January 1919, 33 villages) sought union with the West '
                                'Ukrainian People\'s Republic and lasted under a year (I3). Neither claimed or exercised independence (I1). Under D2 b the Florynka republic is a polity 1918–1920.',
                      reason_zh='经检验（S230 C110；D2 a）：弗沃林卡之兰科—卢森委员会（1918年12月5日—1920年3月，雅罗斯瓦夫·卡奇马尔奇克领导）管理其村庄，但先求与民主俄国合并，继求并入捷克斯洛伐克，'
                                '无足以自守之军队，亦无对外关系；波兰当局于1920年3月逮捕其领导人。亲乌克兰之科曼恰共和国（1918年11月4日—1919年1月24日，33个村庄）求与西乌克兰人民共和国合并，'
                                '存续不足一年（I3）。二者皆未主张或行使独立（I1）。若取D2 b则弗沃林卡共和国为1918—1920年之政权。')]
assert XR == ['X0937'], XR

# ------------------------------------------------------------------ 9. administrations (W10): the Polish land between the Commonwealth (1795) and the Second Republic (1918), and 1939–1945
for kw in [
        dict(name_en='Duchy of Warsaw (1807–1815)', name_zh='华沙公国（1807—1815年）', type='client_state', start=1807, end=1815, admin_polity_ids=FRE + ';' + SAX, native_polity_id=R2,
             present_day_codes='POL', wikidata='Q152115',
             note_en='Created by Napoleon at Tilsit from Prussian Poland (1807; Austrian Galicia added 1809) under Frederick Augustus I of Saxony as duke (recorded i2_t3, S230); occupied by Russia from 1813 and divided at Vienna (1815).',
             note_zh='拿破仑于提尔西特以普属波兰设立（1807年；1809年增奥属加利西亚），萨克森的弗里德里希·奥古斯特一世为公（记为i2_t3，S230）；1813年起为俄国占领，维也纳会议时被分割（1815年）。'),
        dict(name_en='Congress Poland (1815–1915)', name_zh='波兰会议王国（1815—1915年）', type='colony', start=1815, end=1915, admin_polity_ids=RUS, native_polity_id=R2,
             present_day_codes='POL', wikidata='Q221457',
             note_en='The Kingdom of Poland of the Congress of Vienna with the Russian emperor as king (recorded i2_t1, S230): its constitution, Sejm and army ended after the uprising of 1830–1831, and after 1864 it was governed as the Vistula Land; occupied by the Central Powers in 1915.',
             note_zh='维也纳会议所设、以俄国皇帝为国王之波兰王国（记为i2_t1，S230）：其宪法、议会与军队于1830—1831年起义后废止，1864年后作为维斯瓦边区治理；1915年为同盟国占领。'),
        dict(name_en='Central Powers\' occupation of Congress Poland (1915–1918)', name_zh='同盟国占领波兰会议王国（1915—1918年）', type='military_occupation', start=1915, end=1918,
             admin_polity_ids=GEMP + ';' + AUH, native_polity_id=R2, present_day_codes='POL',
             note_en='The German Government General of Warsaw and the Austro-Hungarian Military Government of Lublin, with the Regency Kingdom of Poland proclaimed by both (1916; recorded i2_t3, S230), until the Regency Council handed power to Piłsudski (November 1918).',
             note_zh='德国华沙总督府与奥匈卢布林军政府，二者宣布之摄政波兰王国（1916年；记为i2_t3，S230），至摄政委员会将权力移交毕苏斯基（1918年11月）止。'),
        dict(name_en='General Government (1939–1945)', name_zh='波兰总督府（1939—1945年）', type='military_occupation', start=1939, end=1945, admin_polity_ids=REICH, native_polity_id=R2,
             present_day_codes='POL;UKR', wikidata='Q156111',
             note_en='The German civil administration of central Poland under Hans Frank from 26 October 1939, with Galicia from 1941 (recorded i2_t2, S230); the western lands were annexed to the Reich and the east to the Soviet Union (1939–1941); taken by the Soviet and Polish armies in 1944–1945.',
             note_zh='自1939年10月26日起汉斯·弗兰克治下之德国波兰中部民政当局，1941年起含加利西亚（记为i2_t2，S230）；西部诸地并入德国，东部并入苏联（1939—1941年）；1944—1945年为苏军与波兰军队所取。')]:
    d.add_administration(certainty='probable', source=W, **kw)

# ------------------------------------------------------------------ 10. lineage note (L0045)
for r in d.t['lineages']:
    if r['lineage_id'] == 'L0045':
        new_en = ('The Kingdom of Poland of the Piasts (960–1138), the kingdom restored in 1320 (to 1569), the Polish–Lithuanian Commonwealth (1569–1795), the Second Republic '
                  '(1918), the People\'s Republic (1944) and the Third Republic (1989). The duchies of the fragmentation (1138–1320) and the Duchy of Warsaw (1807–1815) are outside.')
        new_zh = ('皮雅斯特之波兰王国（960—1138年）、1320年复兴之王国（至1569年）、波兰立陶宛联邦（1569—1795年）、第二共和国（1918年）、人民共和国（1944年）与第三共和国（1989年）。'
                  '分裂时期诸公国（1138—1320年）与华沙公国（1807—1815年）不在此统绪内。')
        d._note('set_lineage', 'L0045', 'note: the kingdom split at 1138/1320 (R2 b, S232) and the duchies outside', W)
        r.update({'note_en': new_en, 'note_zh': new_zh}); d._touch('lineages')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-19)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(REST, 'Kingdom of Poland', 'same', 'Q577867', 'Snapshots 1320–1449 (115.5 to 285.4 thousand km²; with Masovia as a fief from 1352); the 1305–1319 snapshots are the duchies of Kraków and Greater Poland, the 962–1138 ones P00430', '快照1320—1449年（115.5至285.4千平方公里；1352年起含作为封地之马佐夫舍）；1305—1319年快照为克拉科夫与大波兰诸公国，962—1138年快照为P00430')
CW(REST, '(Kingdom of Poland)', 'composite', 'Q577867', 'Composite of the same polygons', '复合体，多边形相同')
CW(REST, '(Polish-Lithuania Kingdom)', 'composite', 'Q194355', 'Poland with Lithuania in personal union (U0009), snapshots 1395–1449 (920.4 to 1040.4 thousand km²)', '波兰与立陶宛共主联邦（U0009），快照1395—1449年（920.4至1040.4千平方公里）')
CW(REST, 'House of Jagiellon', 'part', 'Q194355', 'The Crown and Lithuania drawn together, snapshots 1450–1571 (751.1 to 1054.0 thousand km²); 1569–1571 the Commonwealth', '王冠领地与立陶宛合绘，快照1450—1571年（751.1至1054.0千平方公里）；1569—1571年为联邦')
CW(REST, '(Personal union of Kingdom of Poland with Kingdom of Hungary)', 'composite', 'Q9366696', 'Louis I\'s union (U0024), snapshot 1375–1384', '路易一世之共主联邦（U0024），快照1375—1384年')
CW(REST, '(Personal union of Polish-Lithuania Kingdom with Kingdom of Hungary)', 'composite', 'Q9366696', 'Władysław III\'s union (U0025), snapshot 1440–1449', '瓦迪斯瓦夫三世之共主联邦（U0025），快照1440—1449年')
CW(TEUT, 'Teutonic Order', 'same', 'Q48189', 'Snapshots 1236–1525 (4.0 to 192.3 thousand km²; the 1422–1458 polygon, 68.8, is undersized); our span from 1230 (date_check: start +6)', '快照1236—1525年（4.0至192.3千平方公里；1422—1458年多边形68.8偏小）；本库自1230年（date_check：起年晚6年）')
CW(TEUT, '(Allegiance of Teutonic Order to Holy Roman Empire)', 'composite', 'Q48189', 'Composite with the Livonian branch (P02008), snapshots 1305–1401 (1021.0 to 1056.8 thousand km²)', '与立窝尼亚分支（P02008）之复合体，快照1305—1401年（1021.0至1056.8千平方公里）')
CW(PLC, 'Polish-Lithuanian Commonwealth', 'same', 'Q172107', 'Snapshots 1572–1793 (222.3 to 950.9 thousand km²; the 1709–1712 snapshot, 32.7, is the remnant beside "Pro-Swedish Poland"); our span 1569–1795 (date_check: start +3, end −2)', '快照1572—1793年（222.3至950.9千平方公里；1709—1712年快照32.7为“Pro-Swedish Poland”以外之残部）；本库1569—1795年（date_check：起年晚3年，止年早2年）')
CW(PLC, 'Pro-Swedish Poland', 'part', 'Q10543737', 'Leszczyński\'s Poland under Charles XII, snapshots 1706–1712 (348.7 to 758.7 thousand km²), a part of the Commonwealth in a phase with rival kings', '查理十二世扶持下莱什琴斯基之波兰，快照1706—1712年（348.7至758.7千平方公里），为联邦对立王位阶段之一部')
CW(PLC, 'House of Jagiellon', 'part', 'Q194355', 'The snapshot 1564–1571 covers the Commonwealth\'s first years (1569–1571)', '1564—1571年快照涵盖联邦初年（1569—1571年）')
CW(R2, 'Second Polish Republic', 'same', 'Q207272', 'Snapshots 1919–1939 (223.6 to 374.1 thousand km²)', '快照1919—1939年（223.6至374.1千平方公里）')
CW(R2, 'Polish Armed Forces', 'part', 'Q248989', 'The land held by the Polish army in 1918 (50.8 thousand km²)', '1918年波兰军队所控制之地（50.8千平方公里）')
CW(PRL, 'Republic of Poland', 'part', 'Q36', 'Snapshots 1953–1989 (314.6 thousand km²); no polygon for 1944–1952; 1990–2024 the Third Republic', '快照1953—1989年（314.6千平方公里）；1944—1952年无多边形；1990—2024年为第三共和国')
CW(R3, 'Republic of Poland', 'part', 'Q36', 'Snapshots 1990–2024 (314.1 to 314.2 thousand km²); 1953–1989 the People\'s Republic', '快照1990—2024年（314.1至314.2千平方公里）；1953—1989年为人民共和国')
for r in d.t['crosswalk_cliopatria']:                           # G07 note that named the split legacy kingdom
    if r['polity_id'] == LITH and r['cliopatria_name'] == '(Polish-Lithuania Kingdom)' and 'P00430' in r['note_en']:
        r['note_en'] = r['note_en'].replace('P00430', 'P02040'); r['note_zh'] = r['note_zh'].replace('P00430', 'P02040')
        d._touch('crosswalk_cliopatria'); d._note('set_crosswalk', f'{LITH};(Polish-Lithuania Kingdom)', 'note: P00430 -> P02040 (split at 1320, S232)', CLIO)

# ------------------------------------------------------------------ 12. flags (§7c)
FL = [(REST, 1320, 1569, 'Banner of the Kingdom of Poland.svg', 'Banner of the Kingdom of Poland', '波兰王国之旗', 'attested', 'probable',
       'The White Eagle on red, established under Władysław I as the banner of the kingdom, used at coronations and in battle (enwiki "Flag of Poland"; Długosz describes the great banner of Kraków in his own time).',
       '红底白鹰，瓦迪斯瓦夫一世时确立为王国之旗，用于加冕与战阵（英文维基“波兰国旗”；德乌戈什记其时代之克拉科夫大旗）。'),
      (TEUT, 1230, 1525, 'Flag of the State of the Teutonic Order.svg', 'Banner of the Teutonic Order', '条顿骑士团之旗', 'depicted', 'probable',
       'The black cross on white, the Order\'s banner, as depicted in the Banderia Prutenorum (1448), the paintings of the banners taken at Grunwald (enwiki infobox).',
       '白底黑十字，骑士团之旗，见于《普鲁士旗帜图录》（1448年），即格伦瓦尔德缴获诸旗之图绘（英文维基信息框）。'),
      (R2, 1919, 1928, 'Flag of Poland (1919–1928).svg', 'White-and-red flag', '白红旗', 'official', 'probable',
       'Adopted by the Sejm on 1 August 1919; the shade of red, not yet fixed, was usually crimson (enwiki "Flag of Poland").', '议会于1919年8月1日采用；红色色调尚未规定，通常为深红（英文维基“波兰国旗”）。'),
      (R2, 1928, 1939, 'Flag of Poland (1928–1980).svg', 'White-and-red flag', '白红旗', 'official', 'probable',
       'The decree of 1927 (in force 1928) fixed the red as vermilion (enwiki "Flag of Poland").', '1927年法令（1928年生效）规定红色为朱红（英文维基“波兰国旗”）。'),
      (PRL, 1944, 1980, 'Flag of Poland (1928–1980).svg', 'White-and-red flag', '白红旗', 'official', 'probable',
       'The white-and-red flag kept without communist symbols (enwiki "Flag of Poland").', '沿用白红旗，未加共产主义标志（英文维基“波兰国旗”）。'),
      (PRL, 1980, 1989, 'Flag of Poland.svg', 'White-and-red flag', '白红旗', 'official', 'probable',
       'The law of 31 January 1980 defined the colours by colorimetric coordinates (enwiki "Flag of Poland").', '1980年1月31日法律以色度坐标规定颜色（英文维基“波兰国旗”）。'),
      (R3, 1989, '', 'Flag of Poland.svg', 'White-and-red flag', '白红旗', 'official', 'probable',
       'The flag under the law of 1980 and article 28 of the constitution of 1997 (enwiki "Flag of Poland").', '依1980年法律及1997年宪法第28条之国旗（英文维基“波兰国旗”）。')]
for pid, s, e, f, en, zh, evd, cert, nen, nzh in FL:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W, name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the HRE and Bohemia (S231), Lithuania and Russia (S220–S226), Sweden and Denmark (S228–S229), Finland and Lithuania after 1918.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
RT = {}
RT[REST] = [CC(g('B', 'Salt mines, new towns, Kraków trade.', '盐矿、新城镇与克拉科夫商贸。'), g('B', 'Took Red Ruthenia; held off the Order.', '取红罗斯；抵挡骑士团。'),
               g('B', 'Kraków academy (1364); the statutes.', '克拉科夫学院（1364年）；诸法令。'), TC, g('B', 'Casimir III\'s statutes and royal offices.', '卡齐米日三世之法令与王室官职。'), OC),
            CC(OC, OC, OC, TC, g('C', 'Absent king; interregnum war 1382–1384.', '国王不在；1382—1384年空位之战。'), OC),
            CC(g('B', 'Vistula and Black Sea trade routes.', '维斯瓦河与黑海商路。'), g('A', 'Grunwald (1410) broke the Order\'s power.', '格伦瓦尔德之战（1410年）摧折骑士团。'),
               g('B', 'University refounded (1400); Długosz.', '大学重建（1400年）；德乌戈什。'), TC, g('B', 'Union with Lithuania; noble privileges.', '与立陶宛联合；贵族特权。'), OC),
            CC(g('B', 'Grain trade through Gdańsk opened.', '经格但斯克之粮食贸易开通。'), g('B', 'Won the Thirteen Years\' War.', '赢得十三年战争。'),
               g('B', 'Veit Stoss altar; Kraków astronomy.', '维特·施托斯祭坛；克拉科夫天文学。'), TC, g('B', 'Bicameral Sejm (1493).', '两院制议会（1493年）。'), OC),
            CC(g('A', 'Baltic grain boom; Gdańsk the chief port.', '波罗的海粮食繁荣；格但斯克为首要港口。'), g('B', 'Obertyn (1531); defeat at Orsha avenged.', '奥贝尔廷之战（1531年）。'),
               g('A', 'Copernicus (1543); Renaissance Wawel; Polish letters.', '哥白尼（1543年）；文艺复兴之瓦维尔；波兰文学。'), g('B', 'Printing at Kraków; Renaissance building.', '克拉科夫印刷业；文艺复兴建筑。'),
               g('B', 'Nihil novi; the execution movement.', '《无新法》；“执法运动”。'), g('C', 'Serfdom tightened; religious peace.', '农奴制加强；宗教和平。'))]
RT[TEUT] = [CC(OC, g('B', 'Conquered Prussia over fifty years.', '五十年间征服普鲁士。'), OC, g('B', 'Brick castles and Kulm-law towns.', '砖砌城堡与海乌姆诺法城镇。'),
               g('B', 'Commanderies under a written rule.', '依成文会规之分团体制。'), g('C', 'Prussians subjugated by force.', '以武力征服普鲁士人。')),
            CC(g('A', 'Grain and amber trade; Hanseatic towns.', '粮食与琥珀贸易；汉萨城镇。'), g('A', 'Yearly crusades into Lithuania; took Gotland.', '每年对立陶宛之十字军；取哥得兰。'),
               g('B', 'Marienburg; Dusburg\'s chronicle.', '马利恩堡；杜斯堡之编年史。'), g('B', 'Marienburg, the largest brick castle.', '马利恩堡，最大之砖砌城堡。'),
               g('A', 'Administration admired across Europe.', '其行政为欧洲所称道。'), OC),
            CC(g('C', 'War indemnities and debts.', '战争赔款与债务。'), g('C', 'Defeated at Grunwald and in 1454–1466.', '败于格伦瓦尔德及1454—1466年。'), OC, TC,
               g('D', 'Estates rebelled (Prussian Confederation).', '诸等级起事（普鲁士联盟）。'), g('D', 'Thirteen years of war.', '十三年战争。')),
            CC(OC, g('D', 'A vassal; lost the war of 1519–1521.', '为封臣；败于1519—1521年战争。'), OC, TC, g('C', 'Order rule from Königsberg.', '骑士团自柯尼斯堡统治。'), OC)]
RT[PLC] = [CC(g('A', 'Grain exports at their height.', '粮食出口达于顶峰。'), g('A', 'Kircholm, Klushino, Moscow taken, Khotyn.', '基尔霍尔姆、克卢希诺，占莫斯科，霍京。'),
              g('A', 'Religious toleration; Vilnius academy; Zamość.', '宗教宽容；维尔纽斯学院；扎莫希奇。'), g('B', 'Winged hussars; fortified towns.', '翼骑兵；设防城镇。'),
              g('B', 'Free elections and Sejm government.', '自由选举与议会政治。'), OC),
           CC(g('D', 'Devastation of the Deluge.', '大洪水之蹂躏。'), g('C', 'Lost the east; drove out the Swedes.', '失东部；逐瑞典人。'), OC, TC,
              g('D', 'First liberum veto; rebellions.', '首次自由否决；叛乱。'), g('D', 'Millions dead in war and famine.', '数百万人死于战争与饥荒。')),
           CC(OC, g('A', 'Khotyn (1673) and the relief of Vienna (1683).', '霍京之战（1673年）与解维也纳之围（1683年）。'), g('B', 'Sarmatian baroque; Wilanów.', '萨尔马提亚巴洛克；维拉努夫宫。'), TC,
              g('D', 'Sejms broken by the veto.', '议会屡为否决所破。'), OC),
           CC(g('D', 'War and plague.', '战争与瘟疫。'), g('D', 'Overrun by Sweden and Russia.', '为瑞典与俄国所席卷。'), OC, TC, g('D', 'Two kings and civil war.', '两王并立与内战。'),
              g('D', 'Plague of 1708–1712.', '1708—1712年瘟疫。')),
           CC(OC, g('D', 'Army limited to about 24,000.', '军队限于约2.4万人。'), g('B', 'Załuski Library; Collegium Nobilium.', '扎乌斯基图书馆；贵族学院。'), TC,
              g('D', 'Russian guarantee; Sejms broken.', '俄国保证；议会屡破。'), OC),
           CC(OC, g('C', 'Racławice; defeated in 1792 and 1794.', '拉茨瓦维采；1792与1794年战败。'), g('A', 'National Education Commission; 3 May Constitution.', '国民教育委员会；五三宪法。'), TC,
              g('C', 'Reforms of 1788–1792, then partitions.', '1788—1792年改革，继而瓜分。'), g('B', 'First ministry of education in Europe.', '欧洲首个教育部。'))]
RT[R2] = [CC(g('C', 'War damage; hyperinflation of 1923.', '战争破坏；1923年恶性通胀。'), g('A', 'Defeated the Red Army at Warsaw (1920).', '于华沙击败红军（1920年）。'), g('B', 'Universities and letters revived.', '大学与文学复兴。'), TC,
             g('C', 'Fourteen cabinets in seven years.', '七年间十四届内阁。'), OC),
          CC(g('C', 'Depression; Gdynia port built.', '大萧条；修建格丁尼亚港。'), g('B', 'Large army; non-aggression pacts.', '庞大军队；互不侵犯条约。'), g('B', 'Literature and science flourished.', '文学与科学繁荣。'), TC,
             g('C', 'Stable but authoritarian.', '稳定但威权。'), OC),
          CC(g('C', 'Central Industrial District begun.', '始建中央工业区。'), g('D', 'Overrun in five weeks (1939).', '五周内被攻占（1939年）。'), g('B', 'Literature and science flourished.', '文学与科学繁荣。'),
             g('B', 'Enigma broken; PZL aircraft.', '破解恩尼格玛；PZL飞机。'), g('C', 'Rule of the colonels.', '“上校集团”统治。'), OC)]
RT[PRL] = [CC(g('D', 'Ruined country; reconstruction.', '国土残破；重建。'), OC, OC, TC, g('D', 'Terror and rigged votes.', '恐怖与操纵选举。'), g('D', 'War losses; expulsions.', '战争损失；驱逐。')),
           CC(g('C', 'Six-Year Plan industrialisation.', '六年计划工业化。'), OC, g('D', 'Socialist realism imposed.', '强制推行社会主义现实主义。'), TC, g('D', 'Stalinist terror.', '斯大林主义恐怖。'),
              g('C', 'Mass schooling; housing shortage.', '普及教育；住房短缺。')),
           CC(OC, g('C', 'Second army of the Warsaw Pact.', '华约第二大军队。'), g('B', 'Polish film school; Lem; Penderecki.', '波兰电影学派；莱姆；潘德列茨基。'), TC, g('C', 'One-party rule, eased.', '一党统治，有所放松。'),
              g('B', 'Schools, health care, full employment.', '学校、医疗与充分就业。')),
           CC(g('B', 'Growth on Western credit.', '借西方贷款增长。'), OC, g('B', 'A Polish pope (1978); Wajda.', '波兰籍教宗（1978年）；瓦伊达。'), TC, g('C', 'One-party rule.', '一党统治。'),
              g('B', 'Rising consumption and housing.', '消费与住房提升。')),
           CC(g('D', 'Debt crisis and rationing.', '债务危机与配给。'), OC, g('B', 'Solidarity; Miłosz\'s Nobel prize.', '团结工会；米沃什获诺贝尔奖。'), TC, g('D', 'Martial law.', '戒严。'), OC)]
RT[R3] = [CC(g('B', 'Shock therapy, then fast growth.', '休克疗法，继而快速增长。'), OC, g('B', 'Szymborska\'s Nobel prize; free press.', '辛波斯卡获诺贝尔奖；新闻自由。'), TC,
             g('B', 'Peaceful transition; constitution of 1997.', '和平转型；1997年宪法。'), g('C', 'High unemployment in the 1990s.', '1990年代高失业率。')),
          CC(g('A', 'Steady growth; no recession in 2009.', '持续增长；2009年无衰退。'), g('B', 'Rapid rearmament after 2022.', '2022年后迅速重整军备。'), g('B', 'Tokarczuk\'s Nobel prize.', '托卡尔丘克获诺贝尔奖。'),
             g('B', 'Modern industry and IT services.', '现代工业与信息技术服务。'), g('B', 'Democratic, with a rule-of-law dispute.', '民主，但有法治争议。'), g('A', 'Very high human development.', '极高人类发展水平。'))]
RSRC = {REST: W + ';' + TAC, TEUT: W + ';' + RWP, PLC: W + ';' + TAC, R2: W + ';' + UCA, PRL: W + ';' + ARCH, R3: W}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
