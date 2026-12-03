"""S249 — S3-G10-B9: France from 1792 (standards v1.57; S239 R4 a) and the G10 close. Adds the French State (Vichy France),
10 July 1940 – 11 November 1942 (R4 a, nominal end 1944); starts the Fourth Republic's polity with Free France (D1 a: from the
Brazzaville Manifesto, 27 October 1940); records the Algiers High Commissariat of Darlan and Giraud (1942–1943, under a year);
re-phases the First Republic, the First Empire, the Restoration, the July Monarchy, the Second Republic, the Second Empire, the Third,
Fourth and Fifth Republics; checks every legacy ruler row against the enwiki lists and WorldStatesmen (a source on every row) and adds
the missing heads of government (the Restoration's presidents of the council, the short ministries, Ollivier, the French State's
ministers, Free France and, D2 a, the prime ministers of the three cohabitations); dated attributes, per-phase measures (Cliopatria
v0.21, cloned 2026-11-20; colonies count, §7b D2), events, flags, administrations (W10), crosswalk and ratings; and the short warning
cleanup of the closed regions' residue (V10, V12, V29 with D3 a, V35; Xuhui 2026-11-20).
PROPOSED 2026-11-20 (S249). Report notes/sessions/2026-11-20-S249-G10-B9.md. Template: changes/S248_G10_B8.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Free France and the French Committee of National Liberation (S239 C105): 'a' the start of P01115 (from the Brazzaville Manifesto,
     27 October 1940: the Empire Defence Council governed French Equatorial Africa, Cameroon and the Pacific and Indian settlements with
     its own administration, courts and forces; the I3 note of v1.57 and the S248 reading of the London governments) | 'b' P01115 from
     the CFLN at Algiers (3 June 1943), Free France 1940–1943 recorded `i3` | 'c' P01115 kept from 1944, Free France and the CFLN recorded.
  D2 The Fifth Republic's heads of government: 'a' the prime ministers of the three cohabitations entered (Chirac 1986–1988, Balladur
     1993–1995, Jospin 1997–2002: premier-presidential in practice, A.3 v1.45 "under a presidential majority") | 'b' president only.
  D3 V29 (identical measures on two polities): 'a' each checked pair gets a note "V29: checked against …" and validate.py skips a pair
     whose note says so (nine pairs, all checked) | 'b' the nine warnings stay.

Run from the repo root:  python changes/S249_G10_B9.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S249')
DATE = '2026-11-20'
W = 'enwiki'
WE = 'reg.west_europe'
CLIO = 'cliopatria'
FR1, FEMP, REST, JULY, FR2, SEMP, FR3, FR4, FR5 = 'P00904', 'P00920', 'P00949', 'P00972', 'P01001', 'P01008', 'P01033', 'P01115', 'P01157'
LEG = [FR1, FEMP, REST, JULY, FR2, SEMP, FR3, FR4, FR5]
FRA, HRE, AUS, GER2, GER3, UK, USA, ITA, NL, BE, LU = ('P00339', 'P00338', 'P00726', 'P01035', 'P01073', 'P00859', 'P00895', 'P00870',
                                                     'P00950', 'P00974', 'P00954')
TAG = ('S3-G10-B9 (S249): ', 'S3-G10-B9（S249）：')

# ------------------------------------------------------------------ sources (2026-11-20)
WS_FR, B_VICHY, CDM_FF, CAM_FFA, B_NAPW = ('worldstatesmen_france', 'britannica_vichy_france', 'cheminsdememoire_free_france',
                                          'cambridge_free_french_africa', 'britannica_napoleonic_wars')
for args in [
        (WS_FR, 'B. Cahoon, WorldStatesmen.org, "France" (heads of state and government from 1792; read in the built-in browser, S249)', 'https://www.worldstatesmen.org/France.html', DATE,
         'Dated lists of the directors, consuls, emperors, kings, presidents, chiefs of the French State, presidents of the French National Committee and the CFLN, and the heads of government; used as the independent check of every ruler row.'),
        (B_VICHY, 'Encyclopaedia Britannica, "Vichy France" and "France since 1940" (read through search extracts, S249)', 'https://www.britannica.com/event/Vichy-France', DATE,
         'The armistice of 22 June 1940 divided France into a zone under German military occupation and one left to the French "in full sovereignty, at least nominally"; most of Vichy\'s remaining autonomy was destroyed in November 1942.'),
        (CDM_FF, 'Ministère des Armées, Chemins de mémoire, "Rallying the Empire to Free France" (read through a search extract, S249)', 'https://www.cheminsdememoire.gouv.fr/en/node/438', DATE,
         'Chad rallied on 26 August 1940 and Cameroon on 27 August; from Brazzaville de Gaulle set up the Empire Defence Council, Free France\'s first government body; after Gabon it controlled the whole of French Equatorial Africa.'),
        (CAM_FFA, 'E. T. Jennings, Free French Africa in World War II (Cambridge University Press, 2015), ch. "Africa as legitimacy" (read through a search extract, S249)',
         'https://www.cambridge.org/core/books/free-french-africa-in-world-war-ii/africa-as-legitimacy/E3BA104EC7B3C7F721257FC3E736BF21', DATE,
         'De Gaulle created the Conseil de Défense de l\'Empire at Brazzaville on 27 October 1940; Free France sought to establish its legitimacy there legally and practically.'),
        (B_NAPW, 'Encyclopaedia Britannica, "Napoleonic Wars" (summary) and "France: Campaigns and conquests, 1797–1807" (read through search extracts, S249)', 'https://www.britannica.com/place/France/Campaigns-and-conquests-1797-1807', DATE,
         'Napoleon won major victories at Ulm and Austerlitz (1805), Jena and Auerstedt (1806) and Friedland (1807) against Russia, Austria and Prussia.')]:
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
    d.set_span(pid, no, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + en, note_zh=TAG[1] + zh, **kw)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the English Wikipedia API, 2026-11-20)
d.set_term('places', 'place.algiers', lat='36.7325', lon='3.0872', wikidata='Q3561', source=W, reason='coordinates and QID from the English Wikipedia API (S249)')
d.set_term('places', 'place.brazzaville', lat='-4.2667', lon='15.2667', wikidata='Q3844', source=W, reason='coordinates and QID from the English Wikipedia API (S249)')
d.add_term('places', id='place.vichy', en='Vichy', zh='维希', note_en='Spa town in the free zone, seat of the French State (1940–1944)', note_zh='自由区之温泉城，法兰西国驻地（1940—1944年）',
           modern_en='Vichy', modern_zh='维希', country='FRA', lat='46.1278', lon='3.4267', wikidata='Q93351', source=W)
d.add_term('titles', id='title.vice_president_of_the_council', en='Vice-President of the Council', zh='部长会议副主席', gender='n',
           note_en='Head of the French State\'s government under Pétain, who presided over the council himself (1940–1942)', note_zh='贝当亲自主持部长会议时法兰西国政府之首（1940—1942年）', source=W)
d.add_term('titles', id='title.chief_of_the_government', en='Chief of the Government', zh='政府首脑', gender='n',
           note_en='Laval\'s title as head of the French State\'s government from 18 April 1942 (Constitutional Act no. 11)', note_zh='赖伐尔自1942年4月18日起为法兰西国政府首脑之称号（第11号宪法性法令）', source=W)
d.add_term('titles', id='title.leader_of_the_free_french', en='Leader of the Free French', zh='自由法国领袖', gender='n',
           note_en='De Gaulle as chief of the Free French, presiding over the Empire Defence Council (1940) and the French National Committee (1941–1943)', note_zh='戴高乐作为自由法国之首，主持帝国防务委员会（1940年）与法兰西民族委员会（1941—1943年）', source=W)
d.add_term('titles', id='title.president_of_the_cfln', en='President of the French Committee of National Liberation', zh='法兰西民族解放委员会主席', gender='n',
           note_en='Head of the CFLN at Algiers (1943–1944), jointly held by de Gaulle and Giraud until 9 November 1943', note_zh='阿尔及尔之法兰西民族解放委员会主席（1943—1944年），至1943年11月9日由戴高乐与吉罗共任', source=W)
KING, EMP, PRES, DIR, FCON, COS, PCO, PM, VPC, CGOV, LFF, PCFLN, CPG = ('title.king', 'title.emperor', 'title.president', 'title.director', 'title.first_consul',
    'title.chief_of_state', 'title.president_of_the_council', 'title.prime_minister', 'title.vice_president_of_the_council', 'title.chief_of_the_government',
    'title.leader_of_the_free_french', 'title.president_of_the_cfln', 'title.chairman_of_the_provisional_government')

# ------------------------------------------------------------------ 1. add: the French State (R4 a)
def SP(s, e, sp, ep, cert, src, en, zh):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src, 'note_en': TAG[0] + en, 'note_zh': TAG[1] + zh}
VIC_PH = [P(1940, 1942, 'French State under the armistice', '停战协定下之法兰西国',
            'From the vote of full powers (10 July 1940): the National Revolution, Montoire and collaboration, the statutes on the Jews, Mers-el-Kébir, Dakar, Syria (1941) and Madagascar (1942) fought against the Allies, the round-up of the Vel\' d\'Hiv (July 1942), until the German and Italian occupation of the free zone (11 November 1942).',
            '自授予全权（1940年7月10日）起：国民革命，蒙图瓦尔会晤与合作，犹太人地位法，米尔斯克比尔、达喀尔、叙利亚（1941年）与马达加斯加（1942年）对盟军作战，冬季自行车场大搜捕（1942年7月），至德意占领自由区（1942年11月11日）止。')]
VIC = d.add_polity(fields={'name_en': 'French State', 'name_zh': '法兰西国', 'qualifier_en': '', 'qualifier_zh': '', 'lineage_id': 'L0041', 'region_id': WE,
                           'present_day_codes': 'FRA', 'founder_en': 'Philippe Pétain', 'founder_zh': '菲利普·贝当', 'evidence_tier': 'A',
                           'enwiki': 'Vichy France', 'wikidata': 'Q69808'},
                   spans=[SP(1940, 1942, 'exact', 'exact', 'probable', W + ';' + B_VICHY, (
                       'S239 C104; R4 a (standards v1.56 I2 note). The National Assembly, meeting at Vichy, gave Marshal Pétain full powers to promulgate a new '
                       'constitution (10 July 1940), and the constitutional acts of 11 July made him Chief of the French State, replacing the Third Republic. The '
                       'armistice of 22 June 1940 left Germany "all rights of an occupying power" in the occupied zone (art. 3), where the French administration '
                       'stayed in place, and allowed an armistice army in the free zone and the empire (art. 4); the French State kept the fleet and the empire, '
                       'its own diplomacy (the United States, the Vatican and others until November 1942) and fought the Allies on its own account (Dakar 1940, '
                       'Syria 1941, Madagascar and North Africa 1942). No treaty gave Germany its foreign relations (unlike the Slovak record X0955). Alsace and '
                       'Moselle were annexed de facto by Germany (an administration). Ends 1942: Germany and Italy occupied the free zone on 11 November 1942 '
                       '(Case Anton), the armistice army was disbanded and the fleet scuttled at Toulon; from then on the occupying powers held supreme power '
                       '(T2; an administration over metropolitan France 1942–1944) and Germany imposed ministers. Nominal end: 1944 (the government left Vichy '
                       'for Sigmaringen in August 1944; the Provisional Government declared its acts void). Free France (from 1940) is the start of P01115 (S249 D1 a).'), (
                       'S239 C104；R4 a（标准v1.56之I2注）。国民议会于维希集会，授贝当元帅全权颁布新宪法（1940年7月10日），7月11日之宪法性法令立其为法兰西国元首，取代第三共和国。'
                       '1940年6月22日停战协定使德国于占领区享有“占领国之一切权利”（第3条），法国行政机构仍在该区运作，并准许于自由区及帝国保留停战军（第4条）；法兰西国保有舰队与帝国，'
                       '自行外交（美国、教廷等承认至1942年11月），并自行对盟军作战（1940年达喀尔、1941年叙利亚、1942年马达加斯加与北非）。无条约将其外交交予德国（与斯洛伐克记录X0955不同）。'
                       '阿尔萨斯与摩泽尔事实上为德国吞并（属非政权领土）。1942年终：德意于1942年11月11日占领自由区（安东行动），停战军解散，舰队于土伦自沉；此后占领国握有最高权力'
                       '（T2；1942—1944年本土为非政权领土），德国强加部长。名义终止：1944年（政府于1944年8月离维希赴西格马林根；临时政府宣布其法令无效）。自由法国（1940年起）为P01115之始（S249 D1 a）。'))],
                   phases=VIC_PH, ratings={}, source=W + ';' + B_VICHY, reason_en=TAG[0] + 'French State (Vichy France) 1940–1942 (R4 a)')
d.add_name(VIC, 'conventional', 'Vichy France', '维希法国', start=1940, end=1942, source=W, note_en='After the seat of the government', note_zh='以其政府驻地得名')
d.add_name(VIC, 'official', 'French State', '法兰西国', start=1940, end=1942, source=W, note_en='État français, the official name from the constitutional acts of July 1940', note_zh='État français，1940年7月宪法性法令所定之正式国名')
NEWP = [VIC]

# ------------------------------------------------------------------ 2. legacy polities: fields, names and spans (QIDs and titles from the English Wikipedia API, 2026-11-20)
for pid, t, q in [(FR1, 'French First Republic', 'Q58296'), (FEMP, 'First French Empire', 'Q71084'), (REST, 'Bourbon Restoration in France', 'Q207162'),
                  (JULY, 'July Monarchy', 'Q58202'), (FR2, 'French Second Republic', 'Q58326'), (SEMP, 'Second French Empire', 'Q71092'),
                  (FR3, 'French Third Republic', 'Q70802'), (FR4, 'French Fourth Republic', 'Q69829'), (FR5, 'French Fifth Republic', 'Q200686')]:
    d.set_polity(pid, source=W, enwiki=t, wikidata=q)
d.set_polity(FR4, source=W + ';' + CDM_FF, founder_en='Charles de Gaulle', founder_zh='夏尔·戴高乐', present_day_codes='FRA;DZA;COG')
d.add_name(FR4, 'historiographic', 'Free France', '自由法国', start=1940, end=1943, source=W + ';' + CDM_FF,
           note_en='La France libre, from 1942 La France combattante: the Empire Defence Council (1940) and the French National Committee (1941)', note_zh='自由法国，1942年起称战斗法国：帝国防务委员会（1940年）与法兰西民族委员会（1941年）')
d.add_name(FR4, 'historiographic', 'French Committee of National Liberation', '法兰西民族解放委员会', start=1943, end=1944, source=W,
           note_en='Comité français de Libération nationale (CFLN) at Algiers', note_zh='阿尔及尔之法兰西民族解放委员会（CFLN）')
d.add_name(JULY, 'official', 'Kingdom of the French', '法国人的王国', start=1830, end=1848, source=W,
           note_en='Louis Philippe reigned as King of the French under the Charter of 1830', note_zh='路易-菲利普依1830年宪章称“法国人的国王”')

ST(FR1, 1, (
    'The National Convention abolished the monarchy (21 September 1792) and proclaimed the Republic (22 September). Governed by the Convention and its '
    'committees (1792–1795; no single head of state, A.3), the Directory of five (1795–1799; the directors are entered as heads of state) and the '
    'Consulate (1799–1804; the First Consul). The Austrian Netherlands (1795) and the left bank of the Rhine (1797, ceded 1801) were annexed; the '
    'sister republics are client states or records (I2 T3, S62). Colonies count (§7b D2); Saint-Domingue was lost in the revolution that founded Haiti '
    '(1804). Ends 1804: the Senate proclaimed Napoleon Emperor of the French (18 May 1804).'), (
    '国民公会废除君主制（1792年9月21日）并宣布成立共和国（9月22日）。先后由国民公会及其委员会（1792—1795年；无单一国家元首，A.3）、五人督政府（1795—1799年；督政官录为国家元首）'
    '与执政府（1799—1804年；第一执政）统治。吞并奥属尼德兰（1795年）与莱茵河左岸（1797年，1801年割让）；姊妹共和国为附庸或另作记录（I2 T3，S62）。殖民地计入（§7b D2）；'
    '圣多明各于建立海地之革命中丧失（1804年）。1804年终：元老院宣布拿破仑为法国人的皇帝（1804年5月18日）。'), W + ';' + WS_FR, cert='certain')
ST(FEMP, 1, (
    'The Senate proclaimed First Consul Napoleon Bonaparte Emperor of the French (18 May 1804). The Empire annexed the Low Countries, the Rhineland, '
    'north-western Italy, the Papal States and Illyria (130 departments in 1811); of its client states only those with their own institutions under a '
    'head shared with France or chosen by themselves are counted (the Kingdom of Italy, U0017; Swiss Mediation; the Rhine Confederation members); '
    'those whose rulers or governments Napoleon installed are not (I2 v1.22 T3, S62). Ends 1814: after the Allies took Paris Napoleon abdicated at '
    'Fontainebleau (6 April 1814) and Louis XVIII was restored. His return in the Hundred Days (20 March – 22 June 1815) lasted under a year and is '
    'not a span (§3.3a; S239 C099).'), (
    '元老院宣布第一执政拿破仑·波拿巴为法国人的皇帝（1804年5月18日）。帝国吞并低地国家、莱茵兰、意大利西北部、教皇国与伊利里亚（1811年共130省）；其附庸国中，仅保有本国机构且'
    '元首与法国共有或自选者计入（意大利王国，U0017；调停时期瑞士；莱茵邦联诸邦）；统治者或政府由拿破仑扶立者不计（I2 v1.22 T3，S62）。1814年终：联军攻占巴黎后拿破仑于'
    '枫丹白露退位（1814年4月6日），路易十八复辟。百日王朝（1815年3月20日—6月22日）不足一年，不另立时段（§3.3a；S239 C099）。'), W + ';' + WS_FR, cert='certain')
ST(REST, 1, (
    'Louis XVIII, called by the Senate (6 April 1814), returned and granted the Charter (4 June 1814), a new constitutional order with Catholicism as '
    'the religion of the state (R1; §3.4). He spent the Hundred Days at Ghent (March–July 1815, under a year, §3.3a), and the Second Treaty of Paris '
    '(1815) imposed an Allied occupation until 1818. Algiers was taken in July 1830, days before the revolution. Ends 1830: the July Revolution '
    '(27–29 July) deposed Charles X.'), (
    '路易十八经元老院迎立（1814年4月6日）归国，颁布宪章（1814年6月4日），为以天主教为国教之新宪政秩序（R1；§3.4）。百日王朝期间流亡根特（1815年3月—7月，不足一年，§3.3a），'
    '第二次巴黎条约（1815年）使盟军占领至1818年。1830年7月攻占阿尔及尔，数日后革命爆发。1830年终：七月革命（7月27—29日）推翻查理十世。'), W + ';' + WS_FR, cert='certain')
ST(JULY, 1, (
    'The July Revolution (27–29 July 1830) brought Louis Philippe of Orléans to the throne as King of the French under a revised Charter (9 August '
    '1830): a new regime and constitutional order (R1). The conquest of Algeria went on from Algiers (1830) to the surrender of Abd al-Qadir (1847). '
    'Ends 1848: the February Revolution forced Louis Philippe to abdicate (24 February 1848).'), (
    '七月革命（1830年7月27—29日）使奥尔良的路易-菲利普依修订之宪章登位为法国人的国王（1830年8月9日）：新政权与宪政秩序（R1）。自阿尔及尔（1830年）起征服阿尔及利亚，'
    '至阿卜杜·卡迪尔投降（1847年）。1848年终：二月革命迫使路易-菲利普退位（1848年2月24日）。'), W + ';' + WS_FR, cert='certain')
ST(FR2, 1, (
    'The provisional government proclaimed the republic during the February Revolution (24–25 February 1848); constitution of 4 November 1848, a '
    'presidential republic (the president\'s ministers, Barrot, d\'Hautpoul and Faucher, are not entered, A.3). Louis-Napoléon Bonaparte was elected '
    'president (10 December 1848) and seized power in the coup of 2 December 1851; the constitution of 14 January 1852 gave him a ten-year term. '
    'Ends 1852: a plebiscite approved the restoration of the empire, proclaimed on 2 December 1852 (R1).'), (
    '二月革命中临时政府宣布成立共和国（1848年2月24—25日）；1848年11月4日宪法，为总统共和制（总统之部长巴罗、多普尔与福歇不录，A.3）。路易-拿破仑·波拿巴当选总统'
    '（1848年12月10日），于1851年12月2日政变中夺权；1852年1月14日宪法授其十年任期。1852年终：公民投票批准恢复帝制，1852年12月2日宣布成立帝国（R1）。'), W + ';' + WS_FR, cert='certain')
ST(SEMP, 1, (
    'Napoleon III proclaimed the Second Empire (2 December 1852), an authoritarian empire that liberalised from 1860; the elections of 1869 and the '
    'senatus-consulte of September 1869 gave the legislature the initiative, and Émile Ollivier formed a government responsible to it (2 January '
    '1870) under the constitution of May 1870 (the Liberal Empire). Savoy and Nice were annexed (1860), Cochinchina and Cambodia added (1862, 1863). '
    'Ends 1870: Napoleon III was captured at Sedan and the republic was proclaimed in Paris (4 September 1870).'), (
    '拿破仑三世宣布成立第二帝国（1852年12月2日），为威权帝制，1860年起渐趋自由化；1869年选举与同年9月元老院决议赋予立法机关创议权，埃米尔·奥利维耶依1870年5月宪法组成对之负责之'
    '政府（1870年1月2日）（自由帝国）。兼并萨伏依与尼斯（1860年），增交趾支那与柬埔寨（1862、1863年）。1870年终：拿破仑三世于色当被俘，巴黎宣布成立共和国（1870年9月4日）。'), W + ';' + WS_FR, cert='certain')
ST(FR3, 1, (
    'The Government of National Defence proclaimed the republic at the Hôtel de Ville (4 September 1870); Thiers was chief of the executive power '
    '(February 1871) and president (August 1871); constitutional laws of 1875. The Paris Commune (1871) is recorded (X0973); Alsace-Lorraine was '
    'ceded to Germany (1871) and recovered (1918). The colonial empire, with its protectorates and mandates, counts to the republic (§7b D2). Ends '
    '1940: after the defeat of 1940 the National Assembly gave Pétain full powers (10 July 1940) and the French State (' + VIC + ') replaced the republic; '
    'Free France (from October 1940) is the start of P01115 (S249 D1 a).'), (
    '国防政府于巴黎市政厅宣布成立共和国（1870年9月4日）；梯也尔任行政权力首长（1871年2月）与总统（1871年8月）；1875年宪法性法律。巴黎公社（1871年）另作记录（X0973）；'
    '阿尔萨斯-洛林割让予德国（1871年），1918年收复。殖民帝国连同保护国与委任统治地计入共和国（§7b D2）。1940年终：1940年战败后国民议会授贝当全权（1940年7月10日），法兰西国'
    '（' + VIC + '）取代共和国；自由法国（1940年10月起）为P01115之始（S249 D1 a）。'), W + ';' + WS_FR, cert='certain')
ST(FR4, 1, (
    'S239 C105; D1 a. French Republic from Free France: de Gaulle\'s Empire Defence Council, announced in the Brazzaville Manifesto (27 October 1940), '
    'governed French Equatorial Africa and Cameroon (rallied 26–28 August 1940; Gabon taken in November), French India, the New Hebrides share, New '
    'Caledonia and French Polynesia, with its own administration, courts and Free French Forces: a proclaimed government holding a populated, '
    'bounded territory for years (the v1.57 I3 note; as the Dutch and Belgian governments in London with their colonies, S248). The United Kingdom '
    'recognised it as a de facto government (6 January 1941). It became the French National Committee (24 September 1941), added Syria and Lebanon '
    '(1941), Madagascar and Réunion (1942), and merged with Giraud\'s command at Algiers as the French Committee of National Liberation (3 June 1943; '
    'the Algiers High Commissariat of 1942–1943 is recorded, X1006), which governed Algeria, North and West Africa and the Antilles and became the '
    'Provisional Government (3 June 1944), in Paris from late August 1944. It did not restore the constitutional laws of 1875 (rejected by '
    'referendum, October 1945), so it does not continue the Third Republic (§3.3 criterion 3); the constitution of 27 October 1946 created the '
    'Fourth Republic, a phase of the same polity (v1.9). From 1940 to 1942 the French State (' + VIC + ') existed beside it. Ends 1958: the '
    'constitution of 4 October 1958 founded the Fifth Republic.'), (
    'S239 C105；D1 a。法兰西共和国，始于自由法国：戴高乐于《布拉柴维尔宣言》（1940年10月27日）宣布成立之帝国防务委员会，治理法属赤道非洲与喀麦隆（1940年8月26—28日归附；'
    '加蓬于11月攻取）、法属印度、新赫布里底法方份额、新喀里多尼亚与法属波利尼西亚，自有行政、法院与自由法国部队：为据有有人口、有边界之领土达数年之宣告政府（v1.57 I3注；'
    '与携殖民地在伦敦之荷兰与比利时政府同，S248）。英国承认其为事实政府（1941年1月6日）。其后改为法兰西民族委员会（1941年9月24日），增叙利亚与黎巴嫩（1941年）、马达加斯加'
    '与留尼汪（1942年），并与吉罗之阿尔及尔司令部合并为法兰西民族解放委员会（1943年6月3日；1942—1943年阿尔及尔高级专员公署另作记录，X1006），治理阿尔及利亚、北非与西非'
    '及安的列斯，1944年6月3日成为临时政府，同年8月底迁入巴黎。临时政府未恢复1875年宪法性法律（1945年10月公投否决），故不延续第三共和国（§3.3第3条）；1946年10月27日宪法建立'
    '第四共和国，为同一政权之阶段（v1.9）。1940—1942年法兰西国（' + VIC + '）与之并存。1958年终：1958年10月4日宪法建立第五共和国。'), W + ';' + CDM_FF + ';' + CAM_FFA, cert='probable', start=1940)
ST(FR5, 1, (
    'French Republic under the constitution of 4 October 1958 (Fifth Republic), drafted by de Gaulle\'s government after the crisis of May 1958; '
    'semi-presidential: president only while the president has a majority (A.3, president-parliamentary), the prime minister also during the '
    'cohabitations of 1986–1988, 1993–1995 and 1997–2002 (S249 D2 a). René Coty remained president until 8 January 1959. Algeria (to 1962) and the '
    'member states of the French Community (1958–1960) count to it (§7b D2); the overseas departments and collectivities are part of the republic.'), (
    '法兰西共和国，依1958年10月4日宪法（第五共和国），由1958年5月危机后之戴高乐政府起草；半总统制：总统拥有多数时仅录总统（A.3，总统—议会制），1986—1988年、1993—1995年'
    '与1997—2002年之左右共治期间并录总理（S249 D2 a）。勒内·科蒂留任总统至1959年1月8日。阿尔及利亚（至1962年）与法兰西共同体成员国（1958—1960年）计入（§7b D2）；海外省与海外集体为共和国之一部。'),
   W + ';' + WS_FR, cert='certain', ep='')

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words)
rp(FR1, [P(1792, 1795, 'National Convention', '国民公会时期',
           'From the abolition of the monarchy (1792): the execution of Louis XVI (1793), the First Coalition and the levée en masse, the Vendée, the Terror, Thermidor (1794), until the Constitution of the Year III (1795).',
           '自废除君主制（1792年）起：处决路易十六（1793年），第一次反法同盟与全民征兵，旺代，恐怖统治，热月政变（1794年），至共和三年宪法（1795年）止。'),
         P(1795, 1799, 'Directory', '督政府时期',
           'From the Constitution of the Year III (1795): the five directors, Bonaparte\'s Italian campaign and Campo Formio (1797), the coup of Fructidor (1797), the Egyptian expedition (1798), until the coup of 18 Brumaire (1799).',
           '自共和三年宪法（1795年）起：五人督政，波拿巴之意大利战役与坎波福米奥条约（1797年），果月政变（1797年），埃及远征（1798年），至雾月十八日政变（1799年）止。'),
         P(1799, 1804, 'Consulate', '执政府时期',
           'From the coup of 18 Brumaire (1799): Bonaparte as First Consul, Marengo (1800), the Concordat (1801), the Peace of Amiens and the life consulate (1802), the Civil Code (1804), until the proclamation of the Empire (1804).',
           '自雾月十八日政变（1799年）起：波拿巴任第一执政，马伦戈之役（1800年），政教协定（1801年），亚眠和约与终身执政（1802年），民法典（1804年），至宣布成立帝国（1804年）止。')], W + ';' + WS_FR)
rp(FEMP, [P(1804, 1812, 'Imperial apogee', '帝国鼎盛',
            'From the proclamation of the Empire (1804): Trafalgar and Austerlitz (1805), Jena (1806), Tilsit (1807), the Continental System and the Peninsular War, Wagram (1809) and the annexations of 1810, until the invasion of Russia (1812).',
            '自宣布成立帝国（1804年）起：特拉法加与奥斯特利茨之役（1805年），耶拿之役（1806年），提尔西特条约（1807年），大陆封锁与半岛战争，瓦格拉姆之役（1809年）与1810年之兼并，至入侵俄国（1812年）止。'),
          P(1812, 1814, 'Russian campaign and the Sixth Coalition', '俄国战役与第六次反法同盟',
            'From the invasion of Russia (1812): the retreat from Moscow, the German campaign and Leipzig (1813), the campaign of France, until Napoleon\'s abdication at Fontainebleau (1814).',
            '自入侵俄国（1812年）起：自莫斯科撤退，德意志战役与莱比锡之役（1813年），法国本土战役，至拿破仑于枫丹白露退位（1814年）止。')], W + ';' + WS_FR)
rp(REST, [P(1814, 1824, 'Louis XVIII', '路易十八时期',
            'From Napoleon\'s abdication and the Charter (1814): the Hundred Days spent at Ghent (1815), the White Terror and the chambre introuvable, the end of the Allied occupation (1818), the murder of the duke of Berry (1820), the Spanish expedition (1823), until Louis XVIII\'s death (1824).',
            '自拿破仑退位与宪章（1814年）起：流亡根特度过百日王朝（1815年），白色恐怖与“无双议会”，盟军占领结束（1818年），贝里公爵遇刺（1820年），西班牙远征（1823年），至路易十八卒（1824年）止。'),
          P(1824, 1830, 'Charles X', '查理十世时期',
            'From Charles X\'s accession (1824): the coronation at Reims and the law against sacrilege, Navarino (1827), the ministries of Martignac and Polignac, the capture of Algiers (July 1830), until the July Revolution (1830).',
            '自查理十世即位（1824年）起：兰斯加冕与亵渎圣物法，纳瓦里诺之役（1827年），马蒂尼亚克与波利尼亚克内阁，攻占阿尔及尔（1830年7月），至七月革命（1830年）止。')], W + ';' + WS_FR)
rp(JULY, [P(1830, 1840, 'Resistance and movement', '抵抗派与运动派时期',
            'From the July Revolution (1830): the revised Charter, the Lyon silk-workers\' revolts (1831, 1834), Guizot\'s school law (1833), Fieschi\'s attempt and the September laws (1835), the war in Algeria, until the Eastern crisis and Thiers\'s fall (1840).',
            '自七月革命（1830年）起：修订宪章，里昂丝织工人起义（1831、1834年），基佐初等教育法（1833年），菲耶斯基行刺与九月法令（1835年），阿尔及利亚战争，至东方危机与梯也尔下台（1840年）止。'),
          P(1840, 1848, 'Soult and Guizot', '苏尔特与基佐时期',
            'From the Soult–Guizot ministry (1840): the railway law (1842), Bugeaud\'s conquest of Algeria and Isly (1844), the Tahiti protectorate (1842), the crisis of 1846–1847 and the banquet campaign, until the February Revolution (1848).',
            '自苏尔特—基佐内阁（1840年）起：铁路法（1842年），比若征服阿尔及利亚与伊斯利之役（1844年），塔希提保护国（1842年），1846—1847年危机与宴会运动，至二月革命（1848年）止。')], W + ';' + WS_FR)
rp(FR2, [P(1848, 1851, 'Second Republic', '第二共和国时期',
           'From the February Revolution (1848): universal male suffrage and the abolition of slavery, the national workshops and the June Days, the constitution and Louis-Napoléon\'s election (December 1848), the Falloux law and the electoral law of 1850, until the coup of 2 December 1851.',
           '自二月革命（1848年）起：男子普选与废除奴隶制，国家工场与六月起义，宪法与路易-拿破仑当选（1848年12月），法卢法与1850年选举法，至1851年12月2日政变止。'),
         P(1851, 1852, 'Prince-President', '亲王总统时期',
           'From the coup of 2 December 1851: the plebiscite of December 1851, the constitution of January 1852 with a ten-year presidency, until the proclamation of the Empire (2 December 1852).',
           '自1851年12月2日政变起：1851年12月公民投票，1852年1月宪法定十年总统任期，至宣布成立帝国（1852年12月2日）止。')], W + ';' + WS_FR)
rp(SEMP, [P(1852, 1860, 'Authoritarian Empire', '威权帝国时期',
            'From the proclamation of the Empire (1852): Haussmann\'s Paris and the Crédit mobilier, the Crimean War and the Congress of Paris (1856), Orsini\'s attempt (1858), the Italian war (1859), until the annexation of Savoy and Nice and the Cobden–Chevalier treaty (1860).',
            '自宣布成立帝国（1852年）起：奥斯曼改造巴黎与动产信贷银行，克里米亚战争与巴黎和会（1856年），奥尔西尼行刺（1858年），意大利战争（1859年），至兼并萨伏依与尼斯及科布登—谢瓦利埃条约（1860年）止。'),
          P(1860, 1870, 'Liberal Empire', '自由帝国时期',
            'From the annexation of Savoy and Nice (1860): free trade, Cochinchina (1862) and Cambodia (1863), the Mexican expedition (1861–1867), the Universal Exposition (1867), the elections of 1869, until Ollivier\'s ministry (January 1870).',
            '自兼并萨伏依与尼斯（1860年）起：自由贸易，交趾支那（1862年）与柬埔寨（1863年），墨西哥远征（1861—1867年），万国博览会（1867年），1869年选举，至奥利维耶内阁（1870年1月）止。'),
          P(1870, 1870, 'Parliamentary Empire', '议会帝国时期',
            'From Ollivier\'s ministry (2 January 1870): the constitution of May 1870 approved by plebiscite, the Ems dispatch and the declaration of war on Prussia, until Sedan and the fall of the Empire (September 1870).',
            '自奥利维耶内阁（1870年1月2日）起：1870年5月宪法经公民投票批准，埃姆斯电报与对普宣战，至色当之役与帝国倾覆（1870年9月）止。')], W + ';' + WS_FR)
rp(FR3, [P(1870, 1879, 'National Defence and the Moral Order', '国防政府与道德秩序时期',
           'From the proclamation of the republic (4 September 1870): the siege of Paris, the Treaty of Frankfurt and the Commune (1871), Thiers and MacMahon, the constitutional laws of 1875 and the crisis of 16 May 1877, until MacMahon\'s resignation (1879).',
           '自宣布成立共和国（1870年9月4日）起：巴黎之围，法兰克福条约与巴黎公社（1871年），梯也尔与麦克马洪，1875年宪法性法律与1877年5月16日危机，至麦克马洪辞职（1879年）止。'),
         P(1879, 1899, 'Opportunist Republic', '机会主义共和国时期',
           'From MacMahon\'s resignation (1879): Ferry\'s school laws (1881–1882), Tunisia (1881) and Tonkin, Boulanger (1886–1889), the Panama scandal (1892), the Russian alliance (1894), Madagascar (1896) and the Dreyfus affair, until Waldeck-Rousseau\'s government (1899).',
           '自麦克马洪辞职（1879年）起：费里教育法（1881—1882年），突尼斯（1881年）与东京，布朗热（1886—1889年），巴拿马丑闻（1892年），法俄同盟（1894年），马达加斯加（1896年）与德雷福斯事件，至瓦尔代克-卢梭政府（1899年）止。'),
         P(1899, 1914, 'Radical Republic and the Belle Époque', '激进共和国与美好时代',
           'From Waldeck-Rousseau\'s government of republican defence (1899): the Exposition of 1900, the Entente Cordiale (1904), the separation of church and state (1905), Dreyfus rehabilitated (1906), the Moroccan crises and the protectorate (1912), until the outbreak of war (1914).',
           '自瓦尔代克-卢梭之共和保卫政府（1899年）起：1900年博览会，英法协约（1904年），政教分离（1905年），德雷福斯平反（1906年），摩洛哥危机与保护国（1912年），至大战爆发（1914年）止。'),
         P(1914, 1919, 'Great War', '第一次世界大战时期',
           'From the German invasion (August 1914): the Marne, Verdun and the Somme (1916), the mutinies and Clemenceau\'s government (1917), the victory of 1918, until the Treaty of Versailles (1919).',
           '自德国入侵（1914年8月）起：马恩河、凡尔登与索姆河之役（1916年），兵变与克列孟梭政府（1917年），1918年之胜利，至凡尔赛条约（1919年）止。'),
         P(1919, 1936, 'Interwar Republic', '两次大战之间之共和国',
           'From the Treaty of Versailles (1919): Alsace-Lorraine recovered, the occupation of the Ruhr (1923), the Cartel des gauches and Locarno (1925), the Poincaré franc (1928), the Depression and the riots of 6 February 1934, until the Popular Front\'s victory (1936).',
           '自凡尔赛条约（1919年）起：收复阿尔萨斯-洛林，占领鲁尔（1923年），左翼联盟与洛迦诺公约（1925年），普恩加莱法郎（1928年），大萧条与1934年2月6日骚乱，至人民阵线胜选（1936年）止。'),
         P(1936, 1940, 'Popular Front and the fall of France', '人民阵线与法国沦陷',
           'From the Popular Front\'s victory (1936): the Matignon agreements, Munich (1938), the declaration of war (September 1939) and the Phoney War, the German offensive of May 1940 and the armistice, until the vote of full powers to Pétain (10 July 1940).',
           '自人民阵线胜选（1936年）起：马提尼翁协议，慕尼黑协定（1938年），宣战（1939年9月）与假战，1940年5月德军攻势与停战，至授予贝当全权（1940年7月10日）止。')], W + ';' + WS_FR)
rp(FR4, [P(1940, 1943, 'Free France', '自由法国时期',
           'From the Brazzaville Manifesto and the Empire Defence Council (27 October 1940): Free French Africa and the Pacific settlements, the French National Committee (1941), Syria and Lebanon (1941), Bir Hakeim (1942), Madagascar and Réunion (1942), until the French Committee of National Liberation (June 1943).',
           '自《布拉柴维尔宣言》与帝国防务委员会（1940年10月27日）起：自由法属非洲与太平洋诸属地，法兰西民族委员会（1941年），叙利亚与黎巴嫩（1941年），比尔哈凯姆之役（1942年），马达加斯加与留尼汪（1942年），至法兰西民族解放委员会（1943年6月）止。'),
         P(1943, 1944, 'French Committee of National Liberation', '法兰西民族解放委员会时期',
           'From the committee\'s formation at Algiers (3 June 1943): the union of the Gaullist and Giraudist forces, North and West Africa and the Antilles, Corsica liberated (October 1943), the Italian campaign and the Brazzaville Conference (1944), until the Provisional Government (3 June 1944).',
           '自委员会于阿尔及尔成立（1943年6月3日）起：戴高乐派与吉罗派部队合一，北非、西非与安的列斯，科西嘉解放（1943年10月），意大利战役与布拉柴维尔会议（1944年），至临时政府（1944年6月3日）止。'),
         P(1944, 1946, 'Provisional Government', '临时政府时期',
           'From the Provisional Government (3 June 1944): Normandy, the liberation of Paris (August 1944), women\'s suffrage and the nationalisations, the referendums of 1945–1946, until the constitution of the Fourth Republic (October 1946).',
           '自临时政府（1944年6月3日）起：诺曼底登陆，巴黎解放（1944年8月），妇女选举权与国有化，1945—1946年诸公投，至第四共和国宪法（1946年10月）止。'),
         P(1946, 1954, 'Fourth Republic and the Indochina War', '第四共和国与印度支那战争',
           'From the constitution of 27 October 1946: tripartism and the Third Force, the Monnet Plan, the Indochina War, NATO (1949) and the Schuman Plan (1950), the French Union, until Dien Bien Phu and the Geneva Conference (1954).',
           '自1946年10月27日宪法起：三党联合与第三力量，莫内计划，印度支那战争，北约（1949年）与舒曼计划（1950年），法兰西联邦，至奠边府之役与日内瓦会议（1954年）止。'),
         P(1954, 1958, 'Algerian War and the end of the Fourth Republic', '阿尔及利亚战争与第四共和国之终结',
           'From the Geneva Conference (1954): Mendès France, the Algerian War (from November 1954), Tunisian and Moroccan independence (1956), Suez (1956), the Treaty of Rome (1957), until the crisis of May 1958 and the new constitution (1958).',
           '自日内瓦会议（1954年）起：孟戴斯-弗朗斯，阿尔及利亚战争（1954年11月起），突尼斯与摩洛哥独立（1956年），苏伊士运河危机（1956年），罗马条约（1957年），至1958年5月危机与新宪法（1958年）止。')], W + ';' + CDM_FF)
rp(FR5, [P(1958, 1969, 'De Gaulle', '戴高乐时期',
           'From the constitution of 4 October 1958: the Évian Accords and Algerian independence (1962), the direct election of the president (1962), the nuclear deterrent, the withdrawal from NATO\'s command (1966), May 1968, until de Gaulle\'s resignation (1969).',
           '自1958年10月4日宪法起：埃维昂协议与阿尔及利亚独立（1962年），总统直选（1962年），核威慑力量，退出北约军事指挥（1966年），1968年五月风暴，至戴高乐辞职（1969年）止。'),
         P(1969, 1981, 'Pompidou and Giscard d\'Estaing', '蓬皮杜与吉斯卡尔·德斯坦时期',
           'From Pompidou\'s election (1969): industrial modernisation, Concorde and the TGV, the oil shocks, Giscard d\'Estaing\'s reforms (1974–1981), until Mitterrand\'s election (1981).',
           '自蓬皮杜当选（1969年）起：工业现代化，协和式客机与高速列车，石油危机，吉斯卡尔·德斯坦之改革（1974—1981年），至密特朗当选（1981年）止。'),
         P(1981, 1995, 'Mitterrand', '密特朗时期',
           'From Mitterrand\'s election (1981): the nationalisations and the turn of 1983, decentralisation, the cohabitations of 1986–1988 and 1993–1995, the Maastricht Treaty (1992), until Chirac\'s election (1995).',
           '自密特朗当选（1981年）起：国有化与1983年转向，地方分权，1986—1988年与1993—1995年左右共治，马斯特里赫特条约（1992年），至希拉克当选（1995年）止。'),
         P(1995, 2007, 'Chirac', '希拉克时期',
           'From Chirac\'s election (1995): the end of conscription, the cohabitation with Jospin (1997–2002), the euro (1999–2002), the five-year term (2000), the rejection of the European constitution (2005), until Sarkozy\'s election (2007).',
           '自希拉克当选（1995年）起：废除征兵制，与若斯潘共治（1997—2002年），欧元（1999—2002年），总统五年任期（2000年），否决欧洲宪法条约（2005年），至萨科齐当选（2007年）止。'),
         P(2007, '', 'Since 2007', '2007年以来',
           'From Sarkozy\'s election (2007): the financial crisis, Hollande and the attacks of 2015, Macron, the pandemic and the hung parliaments after 2024, to the present.',
           '自萨科齐当选（2007年）起：金融危机，奥朗德与2015年恐怖袭击，马克龙，疫情与2024年后之无多数议会，至今。')], W + ';' + WS_FR)

# ------------------------------------------------------------------ 4. RULERS (every legacy row against the enwiki lists and WorldStatesmen; a source on every row)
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
MON, HOS, HOG = 'monarch', 'head_of_state', 'head_of_government'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, en, zh, s, e, ti, ro, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        src_ = kw.pop('src', src)
        R(pid, rid, en, zh, s, e, ti, ro, cert=cert, x_en=xe, x_zh=xz, src=src_, lst=lst, alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
C, PR = 'certain', 'probable'
WSF = W + ';' + WS_FR

# ---- First Republic: enwiki "List of presidents of France" (the Directory and the Consulate)
L1 = ('enwiki "List of presidents of France" (Directory, Consulate)', '英文维基“法国总统列表”（督政府、执政府）')
RUN(FR1, [
    ('R016659', None, None, 1795, 1797, DIR, HOS, C, '2 November 1795 – 20 May 1797 (left by lot)', '1795年11月2日—1797年5月20日（抽签离任）'),
    ('R016660', None, None, 1795, 1797, DIR, HOS, C, '2 November 1795 – 4 September 1797 (proscribed after Fructidor)', '1795年11月2日—1797年9月4日（果月政变后被放逐）'),
    ('R016661', None, None, 1795, 1799, DIR, HOS, C, '2 November 1795 – 9 November 1799', '1795年11月2日—1799年11月9日'),
    ('R016662', None, None, 1795, 1799, DIR, HOS, C, '2 November 1795 – 16 May 1799 (left by lot)', '1795年11月2日—1799年5月16日（抽签离任）'),
    ('R016663', None, None, 1795, 1799, DIR, HOS, C, '2 November 1795 – 18 June 1799 (forced to resign)', '1795年11月2日—1799年6月18日（被迫辞职）'),
    ('R016664', None, None, 1797, 1797, DIR, HOS, C, '20 May – 4 September 1797 (proscribed after Fructidor)', '1797年5月20日—9月4日（果月政变后被放逐）'),
    ('R016665', None, None, 1797, 1798, DIR, HOS, C, '4 September 1797 – 15 May 1798 (left by lot)', '1797年9月4日—1798年5月15日（抽签离任）'),
    ('R016666', None, None, 1797, 1799, DIR, HOS, C, '4 September 1797 – 18 June 1799 (forced to resign)', '1797年9月4日—1799年6月18日（被迫辞职）'),
    ('R016667', None, None, 1798, 1799, DIR, HOS, C, '15 May 1798 – 17 June 1799 (election annulled)', '1798年5月15日—1799年6月17日（选举被宣布无效）'),
    ('R016668', None, None, 1799, 1799, DIR, HOS, C, '16 May – 9 November 1799', '1799年5月16日—11月9日'),
    ('R016669', None, None, 1799, 1799, DIR, HOS, C, '17 June – 10 November 1799', '1799年6月17日—11月10日'),
    ('R016670', None, None, 1799, 1799, DIR, HOS, C, '18 June – 10 November 1799', '1799年6月18日—11月10日'),
    ('R016671', None, None, 1799, 1799, DIR, HOS, C, '18 June – 9 November 1799', '1799年6月18日—11月9日'),
    ('R016672', None, None, 1799, 1804, FCON, HOS, C, 'provisional consul from 10 November 1799, First Consul from 25 December 1799 (for life from 1802) to 18 May 1804', '1799年11月10日起为临时执政，1799年12月25日起为第一执政（1802年起终身）至1804年5月18日'),
], WSF, L1)

# ---- First Empire
RUN(FEMP, [
    ('R016774', None, None, 1804, 1814, EMP, MON, C, '18 May 1804 – 6 April 1814 (abdicated at Fontainebleau); ruled again in the Hundred Days (20 March – 22 June 1815), not a span', '1804年5月18日—1814年4月6日（于枫丹白露退位）；百日王朝（1815年3月20日—6月22日）复位，不另立时段', 'Napoleon I', '拿破仑一世'),
], WSF, ('enwiki "List of French monarchs"', '英文维基“法国君主列表”'))

# ---- Restoration: enwiki "List of French monarchs" and "List of prime ministers of France" (presidents of the council added, A.3: constitutional monarchy)
LR = ('enwiki "List of French monarchs" and "List of prime ministers of France"', '英文维基“法国君主列表”与“法国总理列表”')
RUN(REST, [
    ('R017125', None, None, 1814, 1824, KING, MON, C, 'from 6 April 1814 (called by the Senate) to 16 September 1824; at Ghent during the Hundred Days (1815)', '1814年4月6日（元老院迎立）至1824年9月16日；百日王朝期间在根特（1815年）'),
    ('R017126', None, None, 1824, 1830, KING, MON, C, '16 September 1824 – 2 August 1830 (abdicated)', '1824年9月16日—1830年8月2日（退位）'),
    (None, 'Charles Maurice de Talleyrand-Périgord', '夏尔·莫里斯·德塔列朗-佩里戈尔', 1815, 1815, PCO, HOG, C, '9 July – 26 September 1815, the first president of the council; head of the provisional government in April 1814', '1815年7月9日—9月26日，首任部长会议主席；1814年4月曾任临时政府首脑', 'Talleyrand', '塔列朗'),
    (None, 'Armand-Emmanuel du Plessis, duc de Richelieu', '阿尔芒-埃马纽埃尔·迪普莱西·德·黎塞留', 1815, 1818, PCO, HOG, C, 'first ministry, 26 September 1815 – 29 December 1818', '第一次组阁，1815年9月26日—1818年12月29日', 'Duke of Richelieu', '黎塞留公爵'),
    (None, 'Jean-Joseph Dessolles', '让-约瑟夫·德索勒', 1818, 1819, PCO, HOG, C, '29 December 1818 – 19 November 1819', '1818年12月29日—1819年11月19日'),
    (None, 'Élie Decazes', '埃利·德卡兹', 1819, 1820, PCO, HOG, C, '19 November 1819 – 20 February 1820 (fell after the murder of the duke of Berry)', '1819年11月19日—1820年2月20日（贝里公爵遇刺后下台）'),
    (None, 'Armand-Emmanuel du Plessis, duc de Richelieu', '阿尔芒-埃马纽埃尔·迪普莱西·德·黎塞留', 1820, 1821, PCO, HOG, C, 'second ministry, 20 February 1820 – 14 December 1821', '第二次组阁，1820年2月20日—1821年12月14日', 'Duke of Richelieu', '黎塞留公爵'),
    (None, 'Joseph de Villèle', '约瑟夫·德·维莱勒', 1821, 1828, PCO, HOG, C, '14 December 1821 – 4 January 1828', '1821年12月14日—1828年1月4日'),
    (None, 'Jean-Baptiste de Martignac', '让-巴蒂斯特·德马蒂尼亚克', 1828, 1829, PCO, HOG, C, '4 January 1828 – 8 August 1829 (minister of the interior leading the ministry)', '1828年1月4日—1829年8月8日（以内政大臣主持内阁）'),
    (None, 'Jules de Polignac', '朱尔·德·波利尼亚克', 1829, 1830, PCO, HOG, C, '8 August 1829 – 29 July 1830 (president of the council from 17 November 1829); Mortemart, named on 29 July 1830, never took office', '1829年8月8日—1830年7月29日（1829年11月17日起为部长会议主席）；7月29日受命之莫特马尔未就职'),
], WSF, LR)

# ---- July Monarchy
LJ = ('enwiki "List of French monarchs" and "List of prime ministers of France"', '英文维基“法国君主列表”与“法国总理列表”')
RUN(JULY, [
    ('R017442', None, None, 1830, 1848, KING, MON, C, 'King of the French from 9 August 1830 to 24 February 1848 (abdicated)', '1830年8月9日至1848年2月24日为法国人的国王（退位）', 'Louis Philippe of Orléans', '奥尔良的路易-菲利普'),
    ('R017441', None, None, 1830, 1831, PCO, HOG, C, '2 November 1830 – 13 March 1831; the king led the first ministry himself (August–November 1830)', '1830年11月2日—1831年3月13日；首届内阁由国王亲自主持（1830年8—11月）'),
    ('R017443', None, None, 1831, 1832, PCO, HOG, C, '13 March 1831 – 16 May 1832 (died of cholera)', '1831年3月13日—1832年5月16日（死于霍乱）'),
    ('R017444', None, None, 1832, 1834, PCO, HOG, C, 'first ministry, 11 October 1832 – 18 July 1834', '第一次组阁，1832年10月11日—1834年7月18日'),
    ('R017445', None, None, 1834, 1834, PCO, HOG, C, '18 July – 10 November 1834', '1834年7月18日—11月10日'),
    (None, 'Hugues-Bernard Maret', '于格-贝尔纳·马雷', 1834, 1834, PCO, HOG, C, '10–18 November 1834', '1834年11月10—18日', 'Duke of Bassano', '巴萨诺公爵'),
    ('R017446', None, None, 1834, 1835, PCO, HOG, C, '18 November 1834 – 12 March 1835', '1834年11月18日—1835年3月12日'),
    ('R017447', None, None, 1835, 1836, PCO, HOG, C, '12 March 1835 – 22 February 1836', '1835年3月12日—1836年2月22日'),
    ('R017448', None, None, 1836, 1836, PCO, HOG, C, 'first ministry, 22 February – 6 September 1836', '第一次组阁，1836年2月22日—9月6日'),
    ('R017449', None, None, 1836, 1839, PCO, HOG, C, '6 September 1836 – 31 March 1839', '1836年9月6日—1839年3月31日'),
    ('R017450', None, None, 1839, 1840, PCO, HOG, C, 'second ministry, 12 May 1839 – 1 March 1840', '第二次组阁，1839年5月12日—1840年3月1日'),
    ('R017451', None, None, 1840, 1840, PCO, HOG, C, 'second ministry, 1 March – 29 October 1840', '第二次组阁，1840年3月1日—10月29日'),
    ('R017452', None, None, 1840, 1847, PCO, HOG, C, 'third ministry, 29 October 1840 – 19 September 1847, Guizot leading it as foreign minister', '第三次组阁，1840年10月29日—1847年9月19日，基佐以外交大臣主导'),
    ('R017453', None, None, 1847, 1848, PCO, HOG, C, '19 September 1847 – 23 February 1848; Molé, named on 23 February, never formed a ministry', '1847年9月19日—1848年2月23日；2月23日受命之莫莱未组成内阁'),
], WSF, LJ)

# ---- Second Republic (presidential republic from December 1848: president only, A.3)
L2 = ('enwiki "List of presidents of France"', '英文维基“法国总统列表”')
RUN(FR2, [
    ('R018320', None, None, 1848, 1848, 'title.president_of_the_provisional_government_linshizhengfuzongtong', HOS, C, '24 February – 9 May 1848', '1848年2月24日—5月9日'),
    ('R018321', None, None, 1848, 1848, 'title.president_of_the_executive_commission', HOS, C, '9 May – 24 June 1848, with Lamartine, Garnier-Pagès, Ledru-Rollin and Marie', '1848年5月9日—6月24日，与拉马丁、加尼耶-帕热斯、赖德律-洛兰与马里共事'),
    ('R018322', None, None, 1848, 1848, 'title.chief_of_the_executive_power', HOS, C, '28 June – 20 December 1848', '1848年6月28日—12月20日'),
    ('R018323', 'Louis-Napoléon Bonaparte', None, 1848, 1852, PRES, HOS, C, 'elected 10 December 1848, in office from 20 December 1848 to 2 December 1852 (emperor as Napoleon III)', '1848年12月10日当选，1848年12月20日至1852年12月2日在任（其后称帝为拿破仑三世）', 'Napoleon III', '拿破仑三世'),
], WSF, L2)

# ---- Second Empire (constitutional from 1870: Ollivier added)
LS = ('enwiki "List of French monarchs" and "List of prime ministers of France"', '英文维基“法国君主列表”与“法国总理列表”')
RUN(SEMP, [
    ('R018544', None, None, 1852, 1870, EMP, MON, C, '2 December 1852 – 4 September 1870 (deposed after Sedan)', '1852年12月2日—1870年9月4日（色当之役后被废）'),
    (None, 'Émile Ollivier', '埃米尔·奥利维耶', 1870, 1870, PCO, HOG, C, '2 January – 9 August 1870, minister of justice leading the first government responsible to the legislature', '1870年1月2日—8月9日，以司法部长主持首届对立法机关负责之政府'),
    (None, 'Charles Cousin-Montauban', '夏尔·库赞-蒙托邦', 1870, 1870, PCO, HOG, C, '9 August – 4 September 1870', '1870年8月9日—9月4日', 'Count of Palikao', '八里桥伯爵'),
], WSF, LS)

# ---- Third Republic: enwiki "List of presidents of France" and "List of prime ministers of France"
L3 = ('enwiki "List of presidents of France" and "List of prime ministers of France"', '英文维基“法国总统列表”与“法国总理列表”')
RUN(FR3, [
    ('R019008', None, None, 1870, 1871, 'title.president_of_the_government_of_national_defense', HOS, C, '4 September 1870 – 13 February 1871', '1870年9月4日—1871年2月13日'),
    ('R019009', None, None, 1871, 1873, PRES, HOS, C, 'chief of the executive power from 17 February 1871, president from 31 August 1871 to 24 May 1873', '1871年2月17日起为行政权力首长，1871年8月31日至1873年5月24日为总统'),
    ('R019010', None, None, 1871, 1873, PCO, HOG, C, 'first and second ministries, 19 February 1871 – 24 May 1873, as vice-president of the council under Thiers', '第一、二次组阁，1871年2月19日—1873年5月24日，在梯也尔之下为部长会议副主席'),
    ('R019011', 'Albert de Broglie', None, 1873, 1874, PCO, HOG, C, '25 May 1873 – 22 May 1874', '1873年5月25日—1874年5月22日'),
    ('R019012', None, None, 1873, 1879, PRES, HOS, C, '24 May 1873 – 30 January 1879 (resigned)', '1873年5月24日—1879年1月30日（辞职）'),
    ('R019013', None, None, 1874, 1875, PCO, HOG, C, '22 May 1874 – 10 March 1875', '1874年5月22日—1875年3月10日'),
    ('R019014', None, None, 1875, 1876, PCO, HOG, C, '10 March 1875 – 23 February 1876', '1875年3月10日—1876年2月23日'),
    ('R019015', None, None, 1876, 1876, PCO, HOG, C, '23 February – 12 December 1876', '1876年2月23日—12月12日'),
    ('R019016', None, None, 1876, 1877, PCO, HOG, C, '12 December 1876 – 17 May 1877', '1876年12月12日—1877年5月17日'),
    ('R019017', 'Albert de Broglie', None, 1877, 1877, PCO, HOG, C, '17 May – 23 November 1877', '1877年5月17日—11月23日'),
    (None, 'Gaëtan de Rochebouët', '加埃唐·德·罗什布埃', 1877, 1877, PCO, HOG, C, '23 November – 13 December 1877', '1877年11月23日—12月13日'),
    ('R019018', None, None, 1877, 1879, PCO, HOG, C, '13 December 1877 – 4 February 1879', '1877年12月13日—1879年2月4日'),
    ('R019021', None, None, 1879, 1887, PRES, HOS, C, '30 January 1879 – 2 December 1887 (resigned)', '1879年1月30日—1887年12月2日（辞职）'),
    ('R019019', None, None, 1879, 1879, PCO, HOG, C, '4 February – 28 December 1879', '1879年2月4日—12月28日'),
    ('R019020', None, None, 1879, 1880, PCO, HOG, C, '28 December 1879 – 23 September 1880', '1879年12月28日—1880年9月23日'),
    ('R019022', None, None, 1880, 1881, PCO, HOG, C, '23 September 1880 – 14 November 1881', '1880年9月23日—1881年11月14日'),
    ('R019023', None, None, 1881, 1882, PCO, HOG, C, '14 November 1881 – 30 January 1882', '1881年11月14日—1882年1月30日'),
    ('R019024', None, None, 1882, 1882, PCO, HOG, C, '30 January – 7 August 1882', '1882年1月30日—8月7日'),
    ('R019025', None, None, 1882, 1883, PCO, HOG, C, '7 August 1882 – 29 January 1883', '1882年8月7日—1883年1月29日'),
    (None, 'Armand Fallières', '阿尔芒·法利埃', 1883, 1883, PCO, HOG, C, '29 January – 21 February 1883', '1883年1月29日—2月21日'),
    ('R019026', None, None, 1883, 1885, PCO, HOG, C, '21 February 1883 – 6 April 1885', '1883年2月21日—1885年4月6日'),
    ('R019027', None, None, 1885, 1886, PCO, HOG, C, '6 April 1885 – 7 January 1886', '1885年4月6日—1886年1月7日'),
    ('R019028', None, None, 1886, 1886, PCO, HOG, C, '7 January – 16 December 1886', '1886年1月7日—12月16日'),
    ('R019029', None, None, 1886, 1887, PCO, HOG, C, '16 December 1886 – 30 May 1887', '1886年12月16日—1887年5月30日'),
    ('R019030', None, None, 1887, 1887, PCO, HOG, C, '30 May – 12 December 1887', '1887年5月30日—12月12日'),
    ('R019032', None, None, 1887, 1894, PRES, HOS, C, '3 December 1887 – 25 June 1894 (assassinated)', '1887年12月3日—1894年6月25日（遇刺）'),
    ('R019031', None, None, 1887, 1888, PCO, HOG, C, '12 December 1887 – 3 April 1888', '1887年12月12日—1888年4月3日'),
    ('R019033', None, None, 1888, 1889, PCO, HOG, C, '3 April 1888 – 22 February 1889', '1888年4月3日—1889年2月22日'),
    ('R019034', None, None, 1889, 1890, PCO, HOG, C, '22 February 1889 – 17 March 1890', '1889年2月22日—1890年3月17日'),
    ('R019035', None, None, 1890, 1892, PCO, HOG, C, '17 March 1890 – 27 February 1892', '1890年3月17日—1892年2月27日'),
    ('R019036', None, None, 1892, 1892, PCO, HOG, C, '27 February – 6 December 1892', '1892年2月27日—12月6日'),
    ('R019037', None, None, 1892, 1893, PCO, HOG, C, '6 December 1892 – 4 April 1893', '1892年12月6日—1893年4月4日'),
    ('R019038', None, None, 1893, 1893, PCO, HOG, C, '4 April – 3 December 1893', '1893年4月4日—12月3日'),
    ('R019039', 'Jean Casimir-Perier', None, 1893, 1894, PCO, HOG, C, '3 December 1893 – 30 May 1894', '1893年12月3日—1894年5月30日'),
    ('R019040', 'Jean Casimir-Perier', None, 1894, 1895, PRES, HOS, C, '27 June 1894 – 16 January 1895 (resigned)', '1894年6月27日—1895年1月16日（辞职）'),
    ('R019041', None, None, 1894, 1895, PCO, HOG, C, '30 May 1894 – 26 January 1895', '1894年5月30日—1895年1月26日'),
    ('R019044', None, None, 1895, 1899, PRES, HOS, C, '17 January 1895 – 16 February 1899 (died in office)', '1895年1月17日—1899年2月16日（卒于任上）'),
    ('R019042', None, None, 1895, 1895, PCO, HOG, C, '26 January – 1 November 1895', '1895年1月26日—11月1日'),
    ('R019043', None, None, 1895, 1896, PCO, HOG, C, '1 November 1895 – 29 April 1896', '1895年11月1日—1896年4月29日'),
    ('R019045', None, None, 1896, 1898, PCO, HOG, C, '29 April 1896 – 28 June 1898', '1896年4月29日—1898年6月28日'),
    ('R019046', None, None, 1898, 1898, PCO, HOG, C, '28 June – 1 November 1898', '1898年6月28日—11月1日'),
    ('R019047', None, None, 1898, 1899, PCO, HOG, C, '1 November 1898 – 22 June 1899', '1898年11月1日—1899年6月22日'),
    ('R019049', None, None, 1899, 1906, PRES, HOS, C, '18 February 1899 – 18 February 1906', '1899年2月18日—1906年2月18日'),
    ('R019048', None, None, 1899, 1902, PCO, HOG, C, '22 June 1899 – 7 June 1902', '1899年6月22日—1902年6月7日'),
    ('R019050', None, None, 1902, 1905, PCO, HOG, C, '7 June 1902 – 24 January 1905', '1902年6月7日—1905年1月24日'),
    ('R019051', None, None, 1905, 1906, PCO, HOG, C, '24 January 1905 – 12 March 1906', '1905年1月24日—1906年3月12日'),
    ('R019054', None, None, 1906, 1913, PRES, HOS, C, '18 February 1906 – 18 February 1913', '1906年2月18日—1913年2月18日'),
    ('R019052', None, None, 1906, 1906, PCO, HOG, C, '12 March – 25 October 1906', '1906年3月12日—10月25日'),
    ('R019053', None, None, 1906, 1909, PCO, HOG, C, '25 October 1906 – 24 July 1909', '1906年10月25日—1909年7月24日'),
    ('R019055', None, None, 1909, 1911, PCO, HOG, C, '24 July 1909 – 2 March 1911', '1909年7月24日—1911年3月2日'),
    ('R019056', None, None, 1911, 1911, PCO, HOG, C, '2 March – 27 June 1911', '1911年3月2日—6月27日'),
    ('R019057', None, None, 1911, 1912, PCO, HOG, C, '27 June 1911 – 21 January 1912', '1911年6月27日—1912年1月21日'),
    ('R019058', None, None, 1912, 1913, PCO, HOG, C, '21 January 1912 – 21 January 1913', '1912年1月21日—1913年1月21日'),
    ('R019062', None, None, 1913, 1920, PRES, HOS, C, '18 February 1913 – 18 February 1920', '1913年2月18日—1920年2月18日'),
    ('R019059', None, None, 1913, 1913, PCO, HOG, C, '21 January – 22 March 1913', '1913年1月21日—3月22日'),
    ('R019060', None, None, 1913, 1913, PCO, HOG, C, '22 March – 9 December 1913', '1913年3月22日—12月9日'),
    ('R019061', None, None, 1913, 1914, PCO, HOG, C, '9 December 1913 – 9 June 1914', '1913年12月9日—1914年6月9日'),
    (None, 'Alexandre Ribot', '亚历山大·里博', 1914, 1914, PCO, HOG, C, '9–13 June 1914', '1914年6月9—13日'),
    ('R019063', None, None, 1914, 1915, PCO, HOG, C, '13 June 1914 – 29 October 1915', '1914年6月13日—1915年10月29日'),
    ('R019064', None, None, 1915, 1917, PCO, HOG, C, '29 October 1915 – 20 March 1917', '1915年10月29日—1917年3月20日'),
    ('R019065', None, None, 1917, 1917, PCO, HOG, C, '20 March – 12 September 1917', '1917年3月20日—9月12日'),
    ('R019066', None, None, 1917, 1917, PCO, HOG, C, '12 September – 16 November 1917', '1917年9月12日—11月16日'),
    ('R019067', None, None, 1917, 1920, PCO, HOG, C, '16 November 1917 – 20 January 1920', '1917年11月16日—1920年1月20日'),
    ('R019068', None, None, 1920, 1920, PRES, HOS, C, '18 February – 21 September 1920 (resigned)', '1920年2月18日—9月21日（辞职）'),
    ('R019069', None, None, 1920, 1920, PCO, HOG, C, '20 January – 24 September 1920', '1920年1月20日—9月24日'),
    ('R019071', None, None, 1920, 1924, PRES, HOS, C, '23 September 1920 – 11 June 1924 (resigned)', '1920年9月23日—1924年6月11日（辞职）'),
    ('R019070', None, None, 1920, 1921, PCO, HOG, C, '24 September 1920 – 16 January 1921', '1920年9月24日—1921年1月16日'),
    ('R019072', None, None, 1921, 1922, PCO, HOG, C, '16 January 1921 – 15 January 1922', '1921年1月16日—1922年1月15日'),
    ('R019073', None, None, 1922, 1924, PCO, HOG, C, '15 January 1922 – 8 June 1924', '1922年1月15日—1924年6月8日'),
    (None, 'Frédéric François-Marsal', '弗雷德里克·弗朗索瓦-马萨尔', 1924, 1924, PCO, HOG, C, '8–15 June 1924', '1924年6月8—15日'),
    ('R019075', None, None, 1924, 1931, PRES, HOS, C, '13 June 1924 – 13 June 1931', '1924年6月13日—1931年6月13日'),
    ('R019074', None, None, 1924, 1925, PCO, HOG, C, '15 June 1924 – 17 April 1925', '1924年6月15日—1925年4月17日'),
    ('R019076', None, None, 1925, 1925, PCO, HOG, C, '17 April – 28 November 1925', '1925年4月17日—11月28日'),
    ('R019077', None, None, 1925, 1926, PCO, HOG, C, '28 November 1925 – 20 July 1926', '1925年11月28日—1926年7月20日'),
    (None, 'Édouard Herriot', '爱德华·赫里欧', 1926, 1926, PCO, HOG, C, 'second ministry, 20–23 July 1926', '第二次组阁，1926年7月20—23日'),
    ('R019078', None, None, 1926, 1929, PCO, HOG, C, '23 July 1926 – 29 July 1929', '1926年7月23日—1929年7月29日'),
    ('R019079', None, None, 1929, 1929, PCO, HOG, C, '29 July – 2 November 1929', '1929年7月29日—11月2日'),
    ('R019080', None, None, 1929, 1930, PCO, HOG, C, 'first ministry, 2 November 1929 – 21 February 1930', '第一次组阁，1929年11月2日—1930年2月21日'),
    (None, 'Camille Chautemps', '卡米尔·肖当', 1930, 1930, PCO, HOG, C, 'first ministry, 21 February – 2 March 1930', '第一次组阁，1930年2月21日—3月2日'),
    ('R019081', None, None, 1930, 1930, PCO, HOG, C, 'second ministry, 2 March – 13 December 1930', '第二次组阁，1930年3月2日—12月13日'),
    ('R019082', None, None, 1930, 1931, PCO, HOG, C, '13 December 1930 – 27 January 1931', '1930年12月13日—1931年1月27日'),
    ('R019083', None, None, 1931, 1932, PRES, HOS, C, '13 June 1931 – 7 May 1932 (assassinated)', '1931年6月13日—1932年5月7日（遇刺）'),
    ('R019084', None, None, 1931, 1932, PCO, HOG, C, '27 January 1931 – 20 February 1932', '1931年1月27日—1932年2月20日'),
    ('R019085', None, None, 1932, 1932, PCO, HOG, C, 'third ministry, 20 February – 3 June 1932', '第三次组阁，1932年2月20日—6月3日'),
    ('R019088', None, None, 1932, 1940, PRES, HOS, C, '10 May 1932 – 11 July 1940', '1932年5月10日—1940年7月11日'),
    ('R019086', None, None, 1932, 1932, PCO, HOG, C, 'third ministry, 3 June – 18 December 1932', '第三次组阁，1932年6月3日—12月18日'),
    ('R019087', None, None, 1932, 1933, PCO, HOG, C, '18 December 1932 – 31 January 1933', '1932年12月18日—1933年1月31日'),
    ('R019089', None, None, 1933, 1933, PCO, HOG, C, 'first ministry, 31 January – 26 October 1933', '第一次组阁，1933年1月31日—10月26日'),
    ('R019090', None, None, 1933, 1933, PCO, HOG, C, 'first ministry, 26 October – 26 November 1933', '第一次组阁，1933年10月26日—11月26日'),
    ('R019091', None, None, 1933, 1934, PCO, HOG, C, 'second ministry, 26 November 1933 – 30 January 1934', '第二次组阁，1933年11月26日—1934年1月30日'),
    (None, 'Édouard Daladier', '爱德华·达拉第', 1934, 1934, PCO, HOG, C, 'second ministry, 30 January – 9 February 1934 (resigned after the riots of 6 February)', '第二次组阁，1934年1月30日—2月9日（2月6日骚乱后辞职）'),
    ('R019092', None, None, 1934, 1934, PCO, HOG, C, '9 February – 8 November 1934', '1934年2月9日—11月8日'),
    ('R019093', None, None, 1934, 1935, PCO, HOG, C, '8 November 1934 – 1 June 1935', '1934年11月8日—1935年6月1日'),
    (None, 'Fernand Bouisson', '费尔南·布伊松', 1935, 1935, PCO, HOG, C, '1–7 June 1935', '1935年6月1—7日'),
    ('R019094', None, None, 1935, 1936, PCO, HOG, C, '7 June 1935 – 24 January 1936', '1935年6月7日—1936年1月24日'),
    ('R019095', None, None, 1936, 1936, PCO, HOG, C, 'second ministry, 24 January – 4 June 1936', '第二次组阁，1936年1月24日—6月4日'),
    ('R019096', None, None, 1936, 1937, PCO, HOG, C, 'first ministry, 4 June 1936 – 22 June 1937 (Popular Front)', '第一次组阁，1936年6月4日—1937年6月22日（人民阵线）'),
    ('R019097', None, None, 1937, 1938, PCO, HOG, C, 'third ministry, 22 June 1937 – 13 March 1938', '第三次组阁，1937年6月22日—1938年3月13日'),
    (None, 'Léon Blum', '莱昂·布鲁姆', 1938, 1938, PCO, HOG, C, 'second ministry, 13 March – 10 April 1938', '第二次组阁，1938年3月13日—4月10日'),
    ('R019098', None, None, 1938, 1940, PCO, HOG, C, 'third ministry, 10 April 1938 – 21 March 1940', '第三次组阁，1938年4月10日—1940年3月21日'),
    ('R019099', None, None, 1940, 1940, PCO, HOG, C, '21 March – 16 June 1940', '1940年3月21日—6月16日'),
    ('R019100', None, None, 1940, 1940, PCO, HOG, C, '16 June – 10 July 1940; then Chief of the French State (' + VIC + ')', '1940年6月16日—7月10日；其后为法兰西国元首（' + VIC + '）'),
], WSF, L3)

# ---- French State (added, R4 a): enwiki "List of presidents of France" and "List of prime ministers of France"
RUN(VIC, [
    (None, 'Philippe Pétain', '菲利普·贝当', 1940, 1942, COS, HOS, C, 'Chief of the French State from 11 July 1940; the polity ends at the occupation of 11 November 1942, he kept the title until 20 August 1944', '1940年7月11日起为法兰西国元首；政权止于1942年11月11日之占领，其称号保留至1944年8月20日'),
    (None, 'Pierre Laval', '皮埃尔·赖伐尔', 1940, 1940, VPC, HOG, C, '11 July – 13 December 1940 (dismissed)', '1940年7月11日—12月13日（被免）'),
    (None, 'Pierre-Étienne Flandin', '皮埃尔-艾蒂安·弗朗丹', 1940, 1941, VPC, HOG, C, '13 December 1940 – 9 February 1941', '1940年12月13日—1941年2月9日'),
    (None, 'François Darlan', '弗朗索瓦·达尔朗', 1941, 1942, VPC, HOG, C, '9 February 1941 – 18 April 1942', '1941年2月9日—1942年4月18日'),
    (None, 'Pierre Laval', '皮埃尔·赖伐尔', 1942, 1942, CGOV, HOG, C, 'Chief of the Government from 18 April 1942; the polity ends on 11 November 1942, he stayed in office until 19 August 1944', '1942年4月18日起为政府首脑；政权止于1942年11月11日，其在任至1944年8月19日'),
], WSF, L3)

# ---- Fourth Republic with Free France and the CFLN (D1 a)
L4 = ('enwiki "List of presidents of France" and "List of prime ministers of France"', '英文维基“法国总统列表”与“法国总理列表”')
RUN(FR4, [
    (None, 'Charles de Gaulle', '夏尔·戴高乐', 1940, 1943, LFF, HOS, C, 'leader of the Free French from the appeal of 18 June 1940; head of the Empire Defence Council from 27 October 1940 and president of the French National Committee from 24 September 1941 to 3 June 1943', '自1940年6月18日号召起为自由法国领袖；1940年10月27日起主持帝国防务委员会，1941年9月24日至1943年6月3日为法兰西民族委员会主席', {'src': WSF + ';' + CDM_FF}),
    (None, 'Charles de Gaulle', '夏尔·戴高乐', 1943, 1944, PCFLN, HOS, C, 'co-president with Giraud from 3 June 1943, sole president from 9 November 1943 to 3 June 1944', '1943年6月3日起与吉罗共任主席，1943年11月9日至1944年6月3日独任主席'),
    (None, 'Henri Giraud', '亨利·吉罗', 1943, 1943, PCFLN, HOS, C, 'co-president of the CFLN, 3 June – 9 November 1943 (commander-in-chief until April 1944)', '法兰西民族解放委员会共任主席，1943年6月3日—11月9日（总司令至1944年4月）'),
    ('R024017', None, None, 1944, 1946, CPG, HOS, C, '3 June 1944 – 26 January 1946; head of state and of government of the Provisional Government', '1944年6月3日—1946年1月26日；临时政府之国家元首兼政府首脑'),
    ('R024018', None, None, 1946, 1946, CPG, HOS, C, '26 January – 24 June 1946', '1946年1月26日—6月24日'),
    ('R024019', None, None, 1946, 1946, CPG, HOS, C, '24 June – 28 November 1946; Vincent Auriol\'s interim of 18 days (28 November – 16 December) not entered', '1946年6月24日—11月28日；樊尚·奥里奥尔18日之临时任期不录'),
    ('R020705', None, None, 1946, 1947, CPG, HOS, C, '16 December 1946 – 16 January 1947 as chairman of the Provisional Government; president of the council until 22 January 1947', '1946年12月16日—1947年1月16日为临时政府主席；部长会议主席至1947年1月22日'),
    ('R020708', None, None, 1947, 1954, PRES, HOS, C, '16 January 1947 – 16 January 1954', '1947年1月16日—1954年1月16日'),
    ('R020706', None, None, 1947, 1947, PCO, HOG, C, '22 January – 24 November 1947', '1947年1月22日—11月24日'),
    ('R020707', None, None, 1947, 1948, PCO, HOG, C, 'first ministry, 24 November 1947 – 24 July 1948', '第一次组阁，1947年11月24日—1948年7月24日'),
    ('R020709', None, None, 1948, 1948, PCO, HOG, C, '24 July – 2 September 1948', '1948年7月24日—9月2日'),
    (None, 'Robert Schuman', '罗贝尔·舒曼', 1948, 1948, PCO, HOG, C, 'second ministry, 2–11 September 1948', '第二次组阁，1948年9月2—11日'),
    ('R020710', None, None, 1948, 1949, PCO, HOG, C, 'first ministry, 11 September 1948 – 28 October 1949', '第一次组阁，1948年9月11日—1949年10月28日'),
    ('R020711', None, None, 1949, 1950, PCO, HOG, C, '28 October 1949 – 2 July 1950', '1949年10月28日—1950年7月2日'),
    (None, 'Henri Queuille', '亨利·奎耶', 1950, 1950, PCO, HOG, C, 'second ministry, 2–12 July 1950', '第二次组阁，1950年7月2—12日'),
    ('R020712', None, None, 1950, 1951, PCO, HOG, C, 'first ministry, 12 July 1950 – 10 March 1951', '第一次组阁，1950年7月12日—1951年3月10日'),
    ('R020713', None, None, 1951, 1951, PCO, HOG, C, 'third ministry, 10 March – 11 August 1951', '第三次组阁，1951年3月10日—8月11日'),
    ('R020714', None, None, 1951, 1952, PCO, HOG, C, 'second ministry, 11 August 1951 – 20 January 1952', '第二次组阁，1951年8月11日—1952年1月20日'),
    ('R020715', None, None, 1952, 1952, PCO, HOG, C, 'first ministry, 20 January – 8 March 1952', '第一次组阁，1952年1月20日—3月8日'),
    ('R020716', None, None, 1952, 1953, PCO, HOG, C, '8 March 1952 – 8 January 1953', '1952年3月8日—1953年1月8日'),
    ('R020717', None, None, 1953, 1953, PCO, HOG, C, '8 January – 28 June 1953', '1953年1月8日—6月28日'),
    ('R020718', None, None, 1953, 1954, PCO, HOG, C, '28 June 1953 – 19 June 1954', '1953年6月28日—1954年6月19日'),
    ('R020720', None, None, 1954, 1958, PRES, HOS, C, '16 January 1954 – 8 January 1959; clipped at the Fifth Republic (4 October 1958)', '1954年1月16日—1959年1月8日；截至第五共和国（1958年10月4日）'),
    ('R020719', None, None, 1954, 1955, PCO, HOG, C, '19 June 1954 – 17 February 1955', '1954年6月19日—1955年2月17日'),
    ('R020721', None, None, 1955, 1956, PCO, HOG, C, 'second ministry, 17 February 1955 – 1 February 1956', '第二次组阁，1955年2月17日—1956年2月1日'),
    ('R020722', None, None, 1956, 1957, PCO, HOG, C, '1 February 1956 – 13 June 1957', '1956年2月1日—1957年6月13日'),
    ('R020723', None, None, 1957, 1957, PCO, HOG, C, '13 June – 6 November 1957', '1957年6月13日—11月6日'),
    ('R020724', None, None, 1957, 1958, PCO, HOG, C, '6 November 1957 – 14 May 1958', '1957年11月6日—1958年5月14日'),
    (None, 'Pierre Pflimlin', '皮埃尔·弗林姆兰', 1958, 1958, PCO, HOG, C, '14 May – 1 June 1958 (during the Algiers crisis)', '1958年5月14日—6月1日（阿尔及尔危机期间）'),
    ('R020725', None, None, 1958, 1958, PCO, HOG, C, 'the last president of the council, from 1 June 1958; clipped at the Fifth Republic, in office until 8 January 1959', '末任部长会议主席，1958年6月1日起；截至第五共和国，在任至1959年1月8日'),
], WSF, L4)

# ---- Fifth Republic (president; prime ministers of the cohabitations, D2 a)
L5 = ('enwiki "List of presidents of France" and "List of prime ministers of France"', '英文维基“法国总统列表”与“法国总理列表”')
RUN(FR5, [
    ('R024016', None, None, 1958, 1959, PRES, HOS, C, 'elected under the Fourth Republic; stayed in office under the new constitution until 8 January 1959', '依第四共和国当选；新宪法下留任至1959年1月8日'),
    ('R021415', None, None, 1959, 1969, PRES, HOS, C, '8 January 1959 – 28 April 1969 (resigned)', '1959年1月8日—1969年4月28日（辞职）'),
    ('R021416', None, None, 1969, 1969, PRES, HOS, C, 'interim president as president of the Senate, 28 April – 20 June 1969', '以参议院议长身份任临时总统，1969年4月28日—6月20日', {'acting': 'true'}),
    ('R021417', None, None, 1969, 1974, PRES, HOS, C, '20 June 1969 – 2 April 1974 (died in office)', '1969年6月20日—1974年4月2日（卒于任上）'),
    ('R021418', None, None, 1974, 1974, PRES, HOS, C, 'interim president as president of the Senate, 2 April – 27 May 1974', '以参议院议长身份任临时总统，1974年4月2日—5月27日', {'acting': 'true'}),
    ('R021419', None, None, 1974, 1981, PRES, HOS, C, '27 May 1974 – 21 May 1981', '1974年5月27日—1981年5月21日'),
    ('R021420', None, None, 1981, 1995, PRES, HOS, C, '21 May 1981 – 17 May 1995', '1981年5月21日—1995年5月17日'),
    (None, 'Jacques Chirac', '雅克·希拉克', 1986, 1988, PM, HOG, C, 'prime minister of the first cohabitation, 20 March 1986 – 10 May 1988 (D2 a)', '首次左右共治之总理，1986年3月20日—1988年5月10日（D2 a）'),
    (None, 'Édouard Balladur', '爱德华·巴拉迪尔', 1993, 1995, PM, HOG, C, 'prime minister of the second cohabitation, 29 March 1993 – 17 May 1995 (D2 a)', '第二次左右共治之总理，1993年3月29日—1995年5月17日（D2 a）'),
    ('R021421', None, None, 1995, 2007, PRES, HOS, C, '17 May 1995 – 16 May 2007', '1995年5月17日—2007年5月16日'),
    (None, 'Lionel Jospin', '利昂内尔·若斯潘', 1997, 2002, PM, HOG, C, 'prime minister of the third cohabitation, 2 June 1997 – 6 May 2002 (D2 a)', '第三次左右共治之总理，1997年6月2日—2002年5月6日（D2 a）'),
    ('R021422', None, None, 2007, 2012, PRES, HOS, C, '16 May 2007 – 15 May 2012', '2007年5月16日—2012年5月15日'),
    ('R021423', None, None, 2012, 2017, PRES, HOS, C, '15 May 2012 – 14 May 2017', '2012年5月15日—2017年5月14日'),
    ('R021424', None, None, 2017, '', PRES, HOS, C, 'from 14 May 2017 (re-elected 2022); still in office in November 2026', '2017年5月14日起（2022年连任）；2026年11月仍在任'),
], WSF, L5)
assert USED == LEG_RIDS, sorted(LEG_RIDS - USED)

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, nen='', nzh='', cert='probable', src=W, primary=None):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    E = lambda x: int(x) if x != '' else 9999
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else E(sps[-1]['end'])
    pieces = [(max(lo, int(x['start'])), min(hi, E(x['end']))) for x in sps if max(lo, int(x['start'])) <= min(hi, E(x['end']))]
    longest = max(pieces, key=lambda p: p[1] - p[0])
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    has_primary = any(r['polity_id'] == pid and r['attribute'] == attr and r['is_primary'] == T for r in d.t['polity_attributes'])
    pr = primary if primary is not None else (F if has_primary else T)
    for p in pieces:
        d.add_attribute(pid, attr, val, role, start=p[0], end='' if p[1] == 9999 else p[1], is_primary=pr if p == longest else F, source=src, **kw)
CATH, OFF, GT, REL, LANG, ETH, CAP = 'rel.catholicism', 'official', 'government_type', 'religion', 'language', 'ethnic_group', 'capital'
FRE, FREN, PARIS = 'lang.french', 'eth.french', 'place.paris'
CONC = ('Catholicism a recognised and salaried cult under the Concordat of 1801, with the Reformed and Lutheran churches (and Judaism from 1831)',
        '依1801年政教协定，天主教为受承认并领国家薪俸之宗教，与归正宗及路德宗教会并列（1831年起含犹太教）')
for pid in LEG + NEWP:
    A(pid, LANG, FRE, OFF, N_, N_, 'French, the language of the state (the Villers-Cotterêts ordinance; the constitution since 1992)', '法语，国家语言（维莱科特雷敕令；1992年起载入宪法）', cert='certain')
    A(pid, ETH, FREN, 'ruling', N_, N_, 'The French political class', '法国政治阶层', cert='certain')
# First Republic
A(FR1, GT, 'gov.rep', '', N_, 1795, 'Assembly government of the National Convention and its committees (Public Safety, General Security)', '国民公会及其委员会（救国委员会、治安委员会）之议会政府', cert='certain', primary=F)
A(FR1, GT, 'gov.rep.directorial', '', 1795, 1799, 'The Directory of five beside the Council of Five Hundred and the Council of Ancients (Constitution of the Year III)', '五人督政府与五百人院及元老院并立（共和三年宪法）', cert='certain', primary=T)
A(FR1, GT, 'gov.personalist', '', 1799, N_, 'Bonaparte\'s personal rule as First Consul under the Constitution of the Year VIII (for life from 1802)', '波拿巴依共和八年宪法以第一执政身份个人统治（1802年起终身）', cert='certain', primary=F)
A(FR1, REL, CATH, OFF, 1801, N_, *CONC, cert='certain')
A(FR1, CAP, PARIS, OFF, N_, N_, 'Paris', '巴黎', cert='certain')
# First Empire
A(FEMP, GT, 'gov.mon.absolute', '', N_, N_, 'Napoleon\'s autocratic empire under the Constitution of the Year XII, with a Senate, a Council of State and a Legislative Body without initiative', '依共和十二年宪法之拿破仑专制帝国，设元老院、参政院与无创议权之立法院', cert='certain')
A(FEMP, REL, CATH, OFF, N_, N_, *CONC, cert='certain')
A(FEMP, CAP, PARIS, OFF, N_, N_, 'Paris', '巴黎', cert='certain')
# Restoration
A(REST, GT, 'gov.mon.constitutional', '', N_, N_, 'Constitutional monarchy under the Charter of 1814, with a Chamber of Peers and an elected Chamber of Deputies on a narrow franchise', '依1814年宪章之君主立宪制，设贵族院与依狭窄选举权产生之众议院', cert='certain')
A(REST, REL, CATH, OFF, N_, N_, 'Catholicism the religion of the state (Charter of 1814, art. 6), other cults free and the Protestant churches salaried', '天主教为国教（1814年宪章第6条），其他宗教自由，新教教会领薪俸', cert='certain')
A(REST, CAP, PARIS, OFF, N_, N_, 'Paris', '巴黎', cert='certain')
# July Monarchy
A(JULY, GT, 'gov.mon.constitutional', '', N_, N_, 'Constitutional monarchy under the revised Charter of 1830, the king governing with ministries backed by a census-based chamber', '依1830年修订宪章之君主立宪制，国王与获财产资格选举议会支持之内阁共治', cert='certain')
A(JULY, REL, CATH, OFF, N_, N_, 'Catholicism "the religion professed by the majority" (Charter of 1830), the Concordat regime kept; Judaism salaried from 1831', '天主教为“多数人所信奉之宗教”（1830年宪章），维持政教协定体制；1831年起犹太教领薪俸', cert='certain')
A(JULY, CAP, PARIS, OFF, N_, N_, 'Paris', '巴黎', cert='certain')
# Second Republic
A(FR2, GT, 'gov.provisional', '', N_, 1848, 'The provisional government, the Executive Commission and Cavaignac\'s executive power (February–December 1848)', '临时政府、行政委员会与卡芬雅克之行政权力（1848年2—12月）', cert='certain', primary=F)
A(FR2, GT, 'gov.rep.presidential', '', 1848, 1851, 'Presidential republic under the constitution of 4 November 1848: a president elected by universal male suffrage beside a single assembly', '依1848年11月4日宪法之总统共和制：男子普选产生之总统与一院制议会并立', cert='certain', primary=T)
A(FR2, GT, 'gov.personalist', '', 1851, N_, 'Louis-Napoléon\'s personal rule after the coup of 2 December 1851 (constitution of January 1852)', '1851年12月2日政变后路易-拿破仑之个人统治（1852年1月宪法）', cert='certain', primary=F)
A(FR2, REL, CATH, OFF, N_, N_, *CONC, cert='certain')
A(FR2, CAP, PARIS, OFF, N_, N_, 'Paris', '巴黎', cert='certain')
# Second Empire
A(SEMP, GT, 'gov.mon.absolute', '', N_, 1870, 'Authoritarian empire (constitution of 1852), with the official candidacies; liberalised from 1860 but ministers answered to the emperor alone', '威权帝国（1852年宪法），实行官方候选人制度；1860年起渐趋自由化，然部长仅对皇帝负责', cert='certain', primary=T)
A(SEMP, GT, 'gov.mon.constitutional', '', 1870, N_, 'The Liberal Empire: Ollivier\'s government responsible to the legislature, the constitution of May 1870', '自由帝国：奥利维耶政府对立法机关负责，1870年5月宪法', cert='certain', primary=F)
A(SEMP, REL, CATH, OFF, N_, N_, *CONC, cert='certain')
A(SEMP, CAP, PARIS, OFF, N_, N_, 'Paris', '巴黎', cert='certain')
# Third Republic
A(FR3, GT, 'gov.rep.parliamentary', '', N_, N_, 'Parliamentary republic: the Government of National Defence (1870–1871), then the National Assembly\'s provisional regime and the constitutional laws of 1875 (president elected by the chambers, ministries responsible to them)', '议会共和制：国防政府（1870—1871年），其后为国民议会之临时体制与1875年宪法性法律（总统由两院选出，内阁对两院负责）', cert='certain')
A(FR3, REL, CATH, OFF, N_, 1905, CONC[0] + '; ended by the law separating the churches and the state (9 December 1905)', CONC[1] + '；1905年12月9日政教分离法废止之', cert='certain')
A(FR3, CAP, PARIS, OFF, N_, N_, 'Paris', '巴黎', cert='certain', primary=T)
A(FR3, CAP, 'place.versailles', 'seat', 1871, 1879, 'Versailles, seat of the National Assembly, the chambers and the government from March 1871 until 1879', '凡尔赛，1871年3月至1879年为国民议会、两院与政府驻地', cert='certain')
# French State
A(VIC, GT, 'gov.personalist', '', N_, N_, 'Pétain\'s personal authority as Chief of the French State under the constitutional acts of July 1940, the parliament adjourned, no party', '贝当依1940年7月宪法性法令以法兰西国元首身份个人掌权，议会休会，无政党', cert='certain')
A(VIC, CAP, PARIS, OFF, N_, N_, 'Paris, the capital in law, in the occupied zone', '巴黎，法律上之首都，位于占领区', cert='certain', primary=F)
A(VIC, CAP, 'place.vichy', 'seat', N_, N_, 'Vichy, seat of the head of state and the government in the free zone', '维希，自由区内国家元首与政府之驻地', cert='certain', primary=T)
# Fourth Republic with Free France (D1 a)
A(FR4, GT, 'gov.provisional', '', N_, 1946, 'Free France\'s Empire Defence Council and French National Committee, the CFLN and the Provisional Government, ruling by ordinance (the consultative assemblies of 1943–1945, the constituent assemblies of 1945–1946)', '自由法国之帝国防务委员会与法兰西民族委员会、法兰西民族解放委员会及临时政府，以法令治理（1943—1945年咨询议会，1945—1946年制宪议会）', cert='certain', primary=F)
A(FR4, GT, 'gov.rep.parliamentary', '', 1946, N_, 'Parliamentary republic under the constitution of 27 October 1946, the National Assembly dominant', '依1946年10月27日宪法之议会共和制，国民议会居主导地位', cert='certain', primary=T)
A(FR4, CAP, 'place.brazzaville', OFF, N_, 1943, 'Brazzaville, capital of Free French Africa and of Free France (Brazzaville Manifesto); de Gaulle and the French National Committee sat in London', '布拉柴维尔，自由法属非洲与自由法国之首都（布拉柴维尔宣言）；戴高乐与法兰西民族委员会驻伦敦', cert='certain', primary=F)
A(FR4, CAP, 'place.algiers', OFF, 1943, 1944, 'Algiers, seat of the CFLN and of the Provisional Government until August 1944', '阿尔及尔，法兰西民族解放委员会及临时政府之驻地至1944年8月', cert='certain', primary=F)
A(FR4, CAP, PARIS, OFF, 1944, N_, 'Paris, from the liberation (August 1944)', '巴黎，自解放（1944年8月）起', cert='certain', primary=T)
# Fifth Republic
A(FR5, GT, 'gov.rep.semi_presidential', '', N_, N_, 'Semi-presidential republic under the constitution of 1958 (president elected by universal suffrage from 1965): president-parliamentary under a presidential majority, the prime minister governing during the cohabitations (A.3 v1.45; S249 D2 a)', '依1958年宪法之半总统共和制（1965年起总统普选）：总统拥有多数时为总统—议会制，左右共治期间由总理执政（A.3 v1.45；S249 D2 a）', cert='certain')
A(FR5, CAP, PARIS, OFF, N_, N_, 'Paris', '巴黎', cert='certain')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase (Cliopatria v0.21, cloned 2026-11-20); colonies count (§7b D2)
for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def M(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, aen + ' ' + pen, azh + pzh)
E_, CL, DV = 'estimate', CLIO, 'derived'
def DA(name, yrs, a, extra, tot, xe, xz):
    return (f'Area: Cliopatria "{name}" {yrs} ({a:g}) and about {extra:g} for the colonies not drawn ({xe}), about {tot:g} thousand km².',
            f'面积：Cliopatria“{name}”{yrs}年（{a:g}）加未绘入之殖民地约{extra:g}（{xz}），约{tot:g}千平方公里。')
PO = lambda yr, v, en, zh: (f'Population: about {v:g} million in {yr} ({en}); rough estimate.', f'人口：{yr}年约{v:g}百万（{zh}）；粗略估计。')
COL1 = ('Saint-Domingue, Guadeloupe, Martinique, Guiana, the Mascarenes, Senegal', '圣多明各、瓜德罗普、马提尼克、圭亚那、马斯克林群岛、塞内加尔')
COL2 = ('Guiana, the Antilles, Réunion, Senegal, French India, Saint-Pierre', '圭亚那、安的列斯、留尼汪、塞内加尔、法属印度、圣皮埃尔')
COL3 = ('Guiana, the Antilles, Réunion, French India, New Caledonia, the Pacific', '圭亚那、安的列斯、留尼汪、法属印度、新喀里多尼亚、太平洋诸岛')
DA1915 = DA('(French Third Republic)', '1915', 11850.8, 105, 11956, *COL3)
MEAS = {
    FR1: [M(688, 1794, DV, CL, 'probable', *DA('(French First Republic)', '1794–1795', 648.1, 40, 688, *COL1),
            29, 1794, E_, W, 'disputed', *PO(1794, 29, 'France about 28 million and the colonies about 1 million', '法国约2800万，殖民地约100万')),
          M(699, 1797, DV, CL, 'probable', *DA('(French Directory)', '1797–1798', 659.0, 40, 699, *COL1),
            32, 1797, E_, W, 'disputed', *PO(1797, 32, 'France with the Belgian departments about 31 million and the colonies about 1 million', '法国连同比利时诸省约3100万，殖民地约100万')),
          M(715, 1801, DV, CL, 'probable', *DA('(French Consulate)', '1800–1802', 675.2, 40, 715, *COL1),
            34, 1801, E_, W, 'disputed', *PO(1801, 34, 'the departments with the Rhineland about 33 million and the colonies about 0.6 million; Louisiana, ceded by Spain in 1800 but handed over only in 1803 and sold, is not counted', '连同莱茵兰之诸省约3300万，殖民地约60万；路易斯安那1800年由西班牙割让、1803年方交接即出售，不计'))],
    FEMP: [M(1243.6, 1811, 'gis', CL, 'probable', 'Area: Cliopatria "(First French Empire)" 1811 (1,243.6 thousand km²), the 130 departments with the Illyrian Provinces and French India; the client kingdoms are not counted.',
             '面积：Cliopatria“(First French Empire)”1811年（1,243.6千平方公里），130省连同伊利里亚诸省与法属印度；附庸王国不计。',
             44, 1811, E_, W, 'disputed', *PO(1811, 44, 'the 130 departments about 42 million and the Illyrian Provinces about 1.5 million', '130省约4200万，伊利里亚诸省约150万')),
           M(1068, 1812, 'gis', CL, 'probable', 'Area: Cliopatria "(First French Empire)" 1812–1813 (1,068.0 thousand km²).', '面积：Cliopatria“(First French Empire)”1812—1813年（1,068.0千平方公里）。',
             43, 1812, E_, W, 'disputed', *PO(1812, 43, 'before the losses of 1813', '1813年丧地之前'))],
    REST: [M(719, 1820, DV, CL, 'probable', *DA('(Bourbon Kingdom of France)', '1820–1829', 629.1, 90, 719, *COL2),
             30.9, 1821, 'census', W, 'probable', 'Population: about 30.9 million in 1821 (the census of 1821, about 30.5 million, and the colonies about 0.4 million).', '人口：1821年约3090万（1821年普查约3050万，殖民地约40万）。'),
           M(719, 1829, DV, CL, 'probable', *DA('(Bourbon Kingdom of France)', '1820–1829', 629.1, 90, 719, *COL2),
             32.3, 1826, 'census', W, 'probable', 'Population: about 32.3 million in 1826 (the census of 1826, about 31.9 million, and the colonies).', '人口：1826年约3230万（1826年普查约3190万，加殖民地）。')],
    JULY: [M(735, 1836, DV, CL, 'probable', *DA('(Bourbon Kingdom of France)', '1836–1839', 644.6, 90, 735, *COL2),
             34.4, 1836, E_, W, 'disputed', *PO(1836, 34.4, 'the census of 1836, 33.5 million, the coast of Algeria under French control and the colonies', '1836年普查3350万，法国所控之阿尔及利亚沿海与殖民地')),
           M(947, 1846, DV, CL, 'probable', *DA('(Bourbon Kingdom of France)', '1846–1847', 856.8, 90, 947, *COL2),
             37.8, 1846, E_, W, 'disputed', *PO(1846, 37.8, 'the census of 1846, 35.4 million, Algeria about 2 million and the colonies', '1846年普查3540万，阿尔及利亚约200万，加殖民地'))],
    FR2: [M(956, 1850, DV, CL, 'probable', *DA('(French Second Republic)', '1849–1852', 865.7, 90, 956, *COL2),
            38.5, 1851, E_, W, 'disputed', *PO(1851, 38.5, 'the census of 1851, 35.8 million, Algeria about 2.3 million and the colonies', '1851年普查3580万，阿尔及利亚约230万，加殖民地')),
          M(956, 1852, DV, CL, 'probable', *DA('(French Second Republic)', '1849–1852', 865.7, 90, 956, *COL2),
            38.6, 1852, E_, W, 'disputed', *PO(1852, 38.6, 'as in 1851', '同1851年'))],
    SEMP: [M(994, 1859, DV, CL, 'probable', *DA('(Second French Empire)', '1859', 888.9, 105, 994, *COL3),
             39.1, 1856, E_, W, 'disputed', *PO(1856, 39.1, 'the census of 1856, 36.0 million, Algeria about 2.5 million and the colonies', '1856年普查3600万，阿尔及利亚约250万，加殖民地')),
           M(1241, 1868, DV, CL, 'probable', *DA('(Second French Empire)', '1868–1869', 1135.9, 105, 1241, *COL3),
             43.2, 1866, E_, W, 'disputed', *PO(1866, 43.2, 'the census of 1866, 38.1 million, Algeria about 2.9 million, Cochinchina and Cambodia about 1.5 million and the colonies', '1866年普查3810万，阿尔及利亚约290万，交趾支那与柬埔寨约150万，加殖民地')),
           M(1407, 1870, DV, CL, 'probable', *DA('(Second French Empire)', '1870', 1301.6, 105, 1407, *COL3),
             43.5, 1870, E_, W, 'disputed', *PO(1870, 43.5, 'France about 38.4 million and the overseas territories, about 1 million km² with more than 5 million people (enwiki "French colonial empire")', '法国约3840万，海外领土约100万平方公里、逾500万人（英文维基“法兰西殖民帝国”）'))],
    FR3: [M(1470, 1875, DV, CL, 'probable', *DA('(French Third Republic)', '1873–1879', 1364.5, 105, 1470, *COL3),
            43.3, 1876, E_, W, 'disputed', *PO(1876, 43.3, 'the census of 1876, 36.9 million without Alsace-Lorraine, Algeria about 2.9 million, Cochinchina and Cambodia about 2.5 million and the colonies', '1876年普查3690万（不含阿尔萨斯-洛林），阿尔及利亚约290万，交趾支那与柬埔寨约250万，加殖民地')),
          M(5679, 1898, DV, CL, 'probable', *DA('(French Third Republic)', '1898–1899', 5573.8, 105, 5679, *COL3),
            78, 1896, E_, W, 'disputed', *PO(1896, 78, 'France 38.5 million and the colonies and protectorates perhaps 40 million (Indochina about 18, North Africa about 6.5, West and Equatorial Africa and Madagascar)', '法国3850万，殖民地与保护国或约4000万（印度支那约1800万，北非约650万，西非、赤道非洲与马达加斯加）')),
          M(11915, 1913, DV, CL, 'probable', *DA('(French Third Republic)', '1912–1914', 11810.0, 105, 11915, *COL3),
            95, 1911, E_, W, 'disputed', *PO(1911, 95, 'France 39.6 million and the colonies and protectorates about 55 million, with Morocco from 1912', '法国3960万，殖民地与保护国约5500万，1912年起含摩洛哥')),
          M(11956, 1915, DV, CL, 'probable', DA1915[0] + ' Togo and Cameroon, occupied in 1914–1916, count only as mandates from 1922 (§7b).',
            DA1915[1] + '多哥与喀麦隆1914—1916年被占，1922年起方以委任统治地计入（§7b）。',
            95, 1914, E_, W, 'disputed', *PO(1914, 95, 'France 39.8 million and the colonies and protectorates about 55 million', '法国3980万，殖民地与保护国约5500万')),
          M(12858, 1920, DV, CL, 'probable', *DA('(French Third Republic)', '1920–1921', 12752.6, 105, 12858, *COL3),
            106, 1931, E_, W, 'disputed', *PO(1931, 106, 'the census of 1931, 41.8 million, and the colonies, protectorates and mandates about 64 million', '1931年普查4180万，殖民地、保护国与委任统治地约6400万')),
          M(12836, 1936, DV, CL, 'probable', *DA('(French Third Republic)', '1936–1937', 12731.0, 105, 12836, *COL3),
            111, 1936, 'census', W, 'probable', 'Population: about 111 million in 1936 (the census of 1936: France 41.9 million and the empire outside it 69.1 million, enwiki "French colonial empire").',
            '人口：1936年约1.11亿（1936年普查：法国4190万，本土以外之帝国6910万，英文维基“法兰西殖民帝国”）。')],
    VIC: [M(12800, 1940, E_, CL, 'probable', 'Area: about 12,800 thousand km² in July 1940, before the rallies of August to Free France: the Third Republic\'s empire (Cliopatria "(French Third Republic)" 1939, 12,725.9, and about 105 for the colonies not drawn) less Alsace-Moselle (about 14.5, annexed de facto by Germany); the occupied zone counts, its French administration answering to the French State. By 1941 Cliopatria "(Vichy France)" draws 9,856.8 (without Free French Africa and the Levant).',
            '面积：1940年7月、8月诸地归附自由法国之前约12,800千平方公里：第三共和国之帝国（Cliopatria“(French Third Republic)”1939年12,725.9，加未绘入之殖民地约105），减去阿尔萨斯-摩泽尔（约14.5，事实上为德国吞并）；占领区计入，其法国行政机构仍对法兰西国负责。至1941年Cliopatria“(Vichy France)”绘为9,856.8（不含自由法属非洲与黎凡特）。',
            106, 1940, E_, W, 'disputed', *PO(1940, 106, 'France without Alsace-Moselle about 38 million (with about 1.8 million prisoners of war in Germany) and the empire about 68 million', '不含阿尔萨斯-摩泽尔之法国约3800万（另约180万战俘在德国），帝国约6800万'))],
    FR4: [M(3770, 1943, E_, W, 'disputed', 'Area: about 3,770 thousand km² early in 1943: French Equatorial Africa (about 2,510), Cameroon (430), Syria and Lebanon (195), Madagascar (587), Djibouti, Réunion, New Caledonia, French Polynesia, French India and Saint-Pierre; Cliopatria "Free French" 1942–1943 draws 2,377.9 (without Madagascar); estimate.',
            '面积：1943年初约3,770千平方公里：法属赤道非洲（约2,510）、喀麦隆（430）、叙利亚与黎巴嫩（195）、马达加斯加（587）、吉布提、留尼汪、新喀里多尼亚、法属波利尼西亚、法属印度与圣皮埃尔；Cliopatria“Free French”1942—1943年绘为2,377.9（不含马达加斯加）；估计。',
            15, 1943, E_, W, 'disputed', *PO(1943, 15, 'Equatorial Africa about 4 million, Cameroon 2.8, the Levant 3.8, Madagascar 4 and the rest', '赤道非洲约400万，喀麦隆280万，黎凡特380万，马达加斯加400万，及其余')),
          M(11450, 1944, E_, CL, 'probable', 'Area: about 11,450 thousand km² in 1944: the empire without Indochina (Cliopatria "(French Third Republic)" 1939, 12,725.9, less metropolitan France, 644.2, and Indochina, about 740; with about 105 for the colonies not drawn) and Corsica (8.7), liberated in October 1943; estimate.',
            '面积：1944年约11,450千平方公里：不含印度支那之帝国（Cliopatria“(French Third Republic)”1939年12,725.9，减本土644.2与印度支那约740，加未绘入之殖民地约105）与1943年10月解放之科西嘉（8.7）；估计。',
            48, 1944, E_, W, 'disputed', *PO(1944, 48, 'the empire without Indochina, about 46 million in 1936, and Corsica', '不含印度支那之帝国，1936年约4600万，加科西嘉')),
          M(12527, 1945, DV, CL, 'probable', *DA('(French Fourth Republic)', '1945', 12422.3, 105, 12527, *COL3),
            105.5, 1946, E_, W, 'disputed', *PO(1946, 105.5, 'the census of 1946, 40.5 million, and the empire about 65 million', '1946年普查4050万，帝国约6500万')),
          M(13262, 1947, DV, CL, 'probable', *DA('(French Fourth Republic)', '1947', 13157.1, 105, 13262, *COL3),
            110, 1947, E_, W, 'disputed', *PO(1947, 110, 'France about 40.7 million and the French Union about 69 million, before the Indochinese states became associated states (1949)', '法国约4070万，法兰西联邦约6900万，在印度支那诸国成为联系邦（1949年）之前')),
          M(12636, 1954, DV, CL, 'probable', *DA('(French Fourth Republic)', '1953–1955', 12531.1, 105, 12636, *COL3),
            95, 1954, E_, W, 'disputed', *PO(1954, 95, 'the census of 1954, 42.8 million, and Africa, Madagascar and the other territories about 52 million', '1954年普查4280万，非洲、马达加斯加及其他领土约5200万'))],
    FR5: [M(11258.1, 1958, 'gis', CL, 'probable', 'Area: Cliopatria "French Fifth Republic" 1958–1959 (11,258.1 thousand km²), with Algeria and the member states of the French Community.',
            '面积：Cliopatria“French Fifth Republic”1958—1959年（11,258.1千平方公里），含阿尔及利亚与法兰西共同体成员国。',
            88, 1958, E_, W, 'disputed', *PO(1958, 88, 'France 44.8 million, Algeria about 10.5 million, the Community states about 31 million and the overseas departments and territories', '法国4480万，阿尔及利亚约1050万，共同体诸国约3100万，加海外省与领地')),
          M(690, 1970, E_, W, 'probable', 'Area: about 690 thousand km² in 1970: metropolitan France (551.7) with the overseas departments (Guiana 83.5, the Antilles, Réunion) and territories (New Caledonia, French Polynesia, the Comoros to 1975, the Afars and Issas to 1977, Saint-Pierre, Wallis and Futuna).',
            '面积：1970年约690千平方公里：本土（551.7）连同海外省（圭亚那83.5、安的列斯、留尼汪）与海外领地（新喀里多尼亚、法属波利尼西亚、科摩罗至1975年、阿法尔和伊萨至1977年、圣皮埃尔、瓦利斯和富图纳）。',
            52.6, 1970, 'census', W, 'probable', 'Population: about 52.6 million in 1970 (metropolitan France 50.8 million and the overseas departments and territories about 1.8 million).', '人口：1970年约5260万（本土5080万，海外省与领地约180万）。'),
          M(643.8, 1990, 'published', W, 'probable', 'Area: about 643.8 thousand km² (France with its overseas departments and collectivities, without Adélie Land).', '面积：约643.8千平方公里（法国连同海外省与海外集体，不含阿德利地）。',
            58.5, 1990, 'census', W, 'probable', 'Population: about 58.5 million in 1990 (the census of 1990: metropolitan France 56.6 million, the overseas departments 1.5 million, and the territories).', '人口：1990年约5850万（1990年普查：本土5660万，海外省150万，加领地）。'),
          M(643.8, 2005, 'published', W, 'probable', 'Area: about 643.8 thousand km² (D15).', '面积：约643.8千平方公里（D15）。',
            63.6, 2005, 'published', W, 'probable', 'Population: about 63.6 million in 2005 with the overseas departments and collectivities.', '人口：2005年连同海外省与海外集体约6360万。'),
          M(643.8, 2025, 'published', W, 'probable', 'Area: about 643.8 thousand km² (D15).', '面积：约643.8千平方公里（D15）。',
            69.2, 2025, 'published', W, 'probable', 'Population: about 69.2 million in 2025 (INSEE: 68.6 million with the five overseas departments on 1 January 2025; the overseas collectivities about 0.6 million).', '人口：2025年约6920万（法国国家统计局：2025年1月1日连同五个海外省6860万；海外集体约60万）。')]}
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
d.add_relation(FR3, VIC, 'succeeded_by', start=1940, certainty='certain', source=W + ';' + B_VICHY, note_en='The vote of full powers to Pétain (10 July 1940) and the constitutional acts of 11 July', note_zh='授贝当全权（1940年7月10日）与7月11日之宪法性法令')
for r in [x for x in d.t['relations'] if x['from_id'] == FR3 and x['to_id'] == FR4 and x['type'] == 'succeeded_by']:
    d._note('set_relation', f'{FR3};{FR4}', 'start ∅ -> 1940; note: Free France from October 1940 (S249 D1 a)', W)
    r['start'] = '1940'; r['certainty'] = 'probable'
    r['note_en'] = 'Free France from October 1940, beside the French State (S249 D1 a); the Provisional Government did not restore the laws of 1875'
    r['note_zh'] = '1940年10月起之自由法国，与法兰西国并存（S249 D1 a）；临时政府未恢复1875年宪法性法律'
    d._touch('relations')

# ------------------------------------------------------------------ 8. events (§4a): starts, ends and phase boundaries; existing events linked, not duplicated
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
mark('E03841', FEMP, PH_)                                        # French invasion of Russia (1812)
mark('E04225', REST, '')                                         # Congress of Vienna (1814–1815)
mark('E04440', REST, '', 'affected')                             # Battle of Waterloo (1815)
mark('E03843', SEMP, '')                                         # Crimean War (1853–1856)
mark('E04582', FR3, '')                                          # Armistice of 11 November 1918
mark('E04317', FR4, '')                                          # German Instrument of Surrender (1945)
mark('E04070', FR4, '')                                          # Founding of NATO (1949)
mark('E01568', FR4, PH_)                                         # 1954 Geneva Conference
mark('E04586', FR4, '')                                          # Treaty of Rome (1957)
EVS = [
    ('Constitution of the Year III', '共和三年宪法', 'evt.constitution', 1795, 1795, [(FR1, 'party', PH_)],
     'The Convention adopted a constitution with a Directory of five and two councils (22 August 1795), in force from November 1795.', '国民公会通过设五人督政府与两院之宪法（1795年8月22日），1795年11月起施行。', {'start_month': '8', 'start_day': '22'}),
    ('Coup of 18 Brumaire', '雾月十八日政变', 'evt.coup', 1799, 1799, [(FR1, 'party', PH_)],
     'Bonaparte, with Sieyès and Ducos, overthrew the Directory (9–10 November 1799) and set up the Consulate.', '波拿巴联合西耶斯与迪科推翻督政府（1799年11月9—10日），建立执政府。', {'start_month': '11', 'start_day': '9'}),
    ('Proclamation of the French Empire', '宣布成立法兰西帝国', 'evt.constitution', 1804, 1804, [(FR1, 'party', 'end'), (FEMP, 'party', 'start')],
     'The Senate proclaimed Napoleon Emperor of the French (organic senatus-consulte of the Year XII, 18 May 1804); he was crowned at Notre-Dame on 2 December 1804.', '元老院宣布拿破仑为法国人的皇帝（共和十二年组织法元老院决议，1804年5月18日）；1804年12月2日于巴黎圣母院加冕。', {'start_month': '5', 'start_day': '18'}),
    ('Battle of Austerlitz', '奥斯特利茨之役', 'evt.battle', 1805, 1805, [(FEMP, 'party', ''), (AUS, 'party', '')],
     'Napoleon defeated the Russian and Austrian armies (2 December 1805); Austria left the Third Coalition at Pressburg.', '拿破仑击败俄奥联军（1805年12月2日）；奥地利依普雷斯堡和约退出第三次反法同盟。', {'start_month': '12', 'start_day': '2', 'source': W + ';' + B_NAPW}),
    ('First abdication of Napoleon', '拿破仑第一次退位', 'evt.succession', 1814, 1814, [(FEMP, 'party', 'end'), (REST, 'party', 'start')],
     'After the Allies took Paris, the Senate deposed Napoleon and called Louis XVIII to the throne; Napoleon abdicated at Fontainebleau (6 April 1814) and was sent to Elba.', '联军攻占巴黎后，元老院废黜拿破仑并迎立路易十八；拿破仑于枫丹白露退位（1814年4月6日），被流放厄尔巴岛。', {'start_month': '4', 'start_day': '6'}),
    ('Hundred Days', '百日王朝', 'evt.restoration', 1815, 1815, [(REST, 'affected', '')],
     'Napoleon returned from Elba and ruled again from 20 March to 22 June 1815 while Louis XVIII waited at Ghent; under a year, not a span of the Empire (§3.3a).', '拿破仑自厄尔巴岛返回，1815年3月20日至6月22日复位，路易十八避居根特；不足一年，不为帝国另立时段（§3.3a）。', {'start_month': '3', 'start_day': '20'}),
    ('July Revolution', '七月革命', 'evt.revolution', 1830, 1830, [(REST, 'party', 'end'), (JULY, 'party', 'start')],
     'Three days of rising in Paris (27–29 July 1830) against the ordinances of Saint-Cloud deposed Charles X; Louis Philippe became King of the French (9 August).', '巴黎针对圣克卢敕令之三日起义（1830年7月27—29日）推翻查理十世；路易-菲利普成为法国人的国王（8月9日）。', {'start_month': '7', 'start_day': '27'}),
    ('Convention of London (1840)', '伦敦公约（1840年）', 'evt.treaty', 1840, 1840, [(JULY, 'affected', PH_), (UK, 'party', ''), (AUS, 'party', '')],
     'Britain, Austria, Prussia and Russia settled the Eastern crisis against Muhammad Ali without France (15 July 1840); Thiers\'s war policy failed and the Soult–Guizot ministry took office (29 October).', '英奥普俄四国撇开法国，以对付穆罕默德·阿里之方式解决东方危机（1840年7月15日）；梯也尔之主战政策失败，苏尔特—基佐内阁上台（10月29日）。', {'start_month': '7', 'start_day': '15'}),
    ('February Revolution', '二月革命', 'evt.revolution', 1848, 1848, [(JULY, 'party', 'end'), (FR2, 'party', 'start')],
     'The banning of a reform banquet led to a rising in Paris (22–24 February 1848); Louis Philippe abdicated and the provisional government proclaimed the republic.', '改革宴会遭禁引发巴黎起义（1848年2月22—24日）；路易-菲利普退位，临时政府宣布成立共和国。', {'start_month': '2', 'start_day': '22'}),
    ('French coup d\'état of 1851', '1851年法国政变', 'evt.coup', 1851, 1851, [(FR2, 'party', PH_)],
     'President Louis-Napoléon Bonaparte dissolved the National Assembly (2 December 1851) and had a new constitution approved by plebiscite.', '总统路易-拿破仑·波拿巴解散国民议会（1851年12月2日），并以公民投票通过新宪法。', {'start_month': '12', 'start_day': '2'}),
    ('Proclamation of the Second French Empire', '宣布成立法兰西第二帝国', 'evt.constitution', 1852, 1852, [(FR2, 'party', 'end'), (SEMP, 'party', 'start')],
     'After the plebiscite of November 1852 Louis-Napoléon was proclaimed Emperor Napoleon III (2 December 1852).', '1852年11月公民投票后，路易-拿破仑被宣布为皇帝拿破仑三世（1852年12月2日）。', {'start_month': '12', 'start_day': '2'}),
    ('Annexation of Savoy and Nice', '兼并萨伏依与尼斯', 'evt.annexation', 1860, 1860, [(SEMP, 'party', PH_), (ITA, 'party', '')],
     'By the Treaty of Turin (24 March 1860) Sardinia ceded Savoy and Nice to France, confirmed by plebiscites in April.', '依都灵条约（1860年3月24日）撒丁将萨伏依与尼斯割让予法国，4月经公民投票确认。', {'start_month': '3', 'start_day': '24'}),
    ('French constitutional referendum of 1870', '1870年法国宪法公投', 'evt.election', 1870, 1870, [(SEMP, 'party', PH_)],
     'The plebiscite of 8 May 1870 approved the liberal constitution of the Empire under Ollivier\'s government.', '1870年5月8日公民投票通过奥利维耶政府下之帝国自由主义宪法。', {'start_month': '5', 'start_day': '8'}),
    ('Proclamation of the Third Republic', '宣布成立第三共和国', 'evt.revolution', 1870, 1870, [(SEMP, 'party', 'end'), (FR3, 'party', 'start')],
     'Two days after Sedan, Gambetta and the Paris deputies proclaimed the republic at the Hôtel de Ville and formed the Government of National Defence (4 September 1870).', '色当之役两日后，甘必大与巴黎议员于市政厅宣布成立共和国并组成国防政府（1870年9月4日）。', {'start_month': '9', 'start_day': '4'}),
    ('Treaty of Frankfurt (1871)', '法兰克福条约（1871年）', 'evt.treaty', 1871, 1871, [(FR3, 'party', ''), (GER2, 'party', '')],
     'France ceded Alsace and part of Lorraine to the German Empire and paid an indemnity of five billion francs (10 May 1871).', '法国将阿尔萨斯与洛林一部割让予德意志帝国，并赔款五十亿法郎（1871年5月10日）。', {'start_month': '5', 'start_day': '10'}),
    ('Paris Commune', '巴黎公社', 'evt.revolt', 1871, 1871, [(FR3, 'affected', '')],
     'Paris rose against the National Assembly and the Thiers government (18 March 1871) and was retaken in the Bloody Week (21–28 May); recorded X0973.', '巴黎起而反抗国民议会与梯也尔政府（1871年3月18日），于“流血周”（5月21—28日）被收复；另作记录X0973。', {'start_month': '3', 'start_day': '18'}),
    ('Law on the Separation of the Churches and the State', '政教分离法', 'evt.reform', 1905, 1905, [(FR3, 'party', '')],
     'The law of 9 December 1905 ended the Concordat regime: the republic recognises and pays no cult.', '1905年12月9日之法律终结政教协定体制：共和国不承认亦不资助任何宗教。', {'start_month': '12', 'start_day': '9'}),
    ('France in the First World War', '第一次世界大战中之法国', 'evt.war', 1914, 1918, [(FR3, 'party', PH_)],
     'From the German declaration of war (3 August 1914) to the armistice: the Marne, Verdun and the Somme; about 1.4 million French soldiers died.', '自德国宣战（1914年8月3日）至停战：马恩河、凡尔登与索姆河之役；法军阵亡约140万。', {'start_month': '8', 'start_day': '3'}),
    ('Treaty of Versailles', '凡尔赛条约', 'evt.treaty', 1919, 1919, [(FR3, 'party', PH_), (GER3, 'party', ''), (UK, 'party', '')],
     'The peace with Germany (28 June 1919) returned Alsace-Lorraine to France, placed the Saar under the League and gave France mandates over parts of Togo and Cameroon.', '对德和约（1919年6月28日）将阿尔萨斯-洛林归还法国，萨尔交国际联盟管理，并使法国获多哥与喀麦隆部分地区之委任统治权。', {'start_month': '6', 'start_day': '28'}),
    ('1936 French legislative election', '1936年法国议会选举', 'evt.election', 1936, 1936, [(FR3, 'party', PH_)],
     'The Popular Front of Socialists, Radicals and Communists won the elections of 26 April and 3 May 1936; Léon Blum formed a government (4 June).', '社会党、激进党与共产党之人民阵线赢得1936年4月26日与5月3日之选举；莱昂·布鲁姆组阁（6月4日）。', {'start_month': '4', 'start_day': '26'}),
    ('Battle of France', '法国战役', 'evt.invasion', 1940, 1940, [(FR3, 'party', ''), (GER3, 'party', ''), (NL, 'affected', ''), (BE, 'affected', '')],
     'The German offensive of 10 May 1940 broke through the Ardennes, took Paris (14 June) and forced the French government to seek an armistice.', '1940年5月10日德军攻势突破阿登，攻占巴黎（6月14日），迫使法国政府请求停战。', {'start_month': '5', 'start_day': '10'}),
    ('Armistice of 22 June 1940', '1940年6月22日停战协定', 'evt.treaty', 1940, 1940, [(FR3, 'party', ''), (GER3, 'party', '')],
     'Signed at Compiègne: Germany occupied the north and the Atlantic coast with "all rights of an occupying power" (art. 3), the free zone and the empire stayed under the French government with an armistice army.', '于贡比涅签订：德国以“占领国之一切权利”占领北部与大西洋沿岸（第3条），自由区与帝国仍归法国政府并保留停战军。', {'start_month': '6', 'start_day': '22', 'source': W + ';' + B_VICHY}),
    ('Vote of full powers to Philippe Pétain', '授予菲利普·贝当全权', 'evt.constitution', 1940, 1940, [(FR3, 'party', 'end'), (VIC, 'party', 'start')],
     'The National Assembly at Vichy voted Pétain full powers to promulgate a new constitution (10 July 1940, 569 votes to 80); the constitutional acts of 11 July created the French State.', '维希国民议会以569票对80票授贝当全权颁布新宪法（1940年7月10日）；7月11日之宪法性法令建立法兰西国。', {'start_month': '7', 'start_day': '10', 'source': W + ';' + B_VICHY}),
    ('Attack on Mers-el-Kébir', '米尔斯克比尔事件', 'evt.battle', 1940, 1940, [(FR3, 'party', ''), (UK, 'party', '')],
     'The Royal Navy attacked the French fleet at Mers-el-Kébir (3 July 1940) to keep it from Germany; the French government broke off relations with Britain.', '英国皇家海军攻击米尔斯克比尔之法国舰队（1940年7月3日）以免其落入德国之手；法国政府与英国断交。', {'start_month': '7', 'start_day': '3'}),
    ('Brazzaville Manifesto', '布拉柴维尔宣言', 'evt.constitution', 1940, 1940, [(FR4, 'party', 'start')],
     'De Gaulle declared at Brazzaville that there was no longer a properly French government and created the Empire Defence Council to exercise power in the name of France (27 October 1940).', '戴高乐于布拉柴维尔宣布已无真正之法国政府，并成立帝国防务委员会以法国之名行使权力（1940年10月27日）。', {'start_month': '10', 'start_day': '27', 'source': W + ';' + CDM_FF + ';' + CAM_FFA}),
    ('Operation Torch', '火炬行动', 'evt.invasion', 1942, 1942, [(VIC, 'affected', ''), (USA, 'party', ''), (UK, 'party', '')],
     'Allied landings in Morocco and Algeria (8 November 1942); after brief resistance Admiral Darlan ordered a ceasefire and took power at Algiers with Allied backing (X1006).', '盟军登陆摩洛哥与阿尔及利亚（1942年11月8日）；短暂抵抗后达尔朗海军上将下令停火，并在盟军支持下于阿尔及尔掌权（X1006）。', {'start_month': '11', 'start_day': '8'}),
    ('Case Anton', '安东行动', 'evt.invasion', 1942, 1942, [(VIC, 'party', 'end'), (GER3, 'party', ''), (ITA, 'party', '')],
     'Germany and Italy occupied the free zone (11 November 1942); the armistice army was disbanded and the fleet scuttled at Toulon (27 November), ending the French State as a nominally independent state.', '德意占领自由区（1942年11月11日）；停战军解散，舰队于土伦自沉（11月27日），法兰西国名义上之独立就此终结。', {'start_month': '11', 'start_day': '11', 'source': W + ';' + B_VICHY}),
    ('Formation of the French Committee of National Liberation', '法兰西民族解放委员会成立', 'evt.reform', 1943, 1943, [(FR4, 'party', PH_)],
     'De Gaulle\'s French National Committee and Giraud\'s command at Algiers merged into one committee under their joint chairmanship (3 June 1943).', '戴高乐之法兰西民族委员会与吉罗之阿尔及尔司令部合并为一委员会，由二人共任主席（1943年6月3日）。', {'start_month': '6', 'start_day': '3'}),
    ('Proclamation of the Provisional Government of the French Republic', '法兰西共和国临时政府成立', 'evt.constitution', 1944, 1944, [(FR4, 'party', PH_)],
     'The CFLN took the name of Provisional Government of the French Republic (3 June 1944), three days before the Normandy landings.', '法兰西民族解放委员会改称法兰西共和国临时政府（1944年6月3日），诺曼底登陆前三日。', {'start_month': '6', 'start_day': '3'}),
    ('Liberation of Paris', '巴黎解放', 'evt.restoration', 1944, 1944, [(FR4, 'party', ''), (GER3, 'party', '')],
     'Leclerc\'s division and the Resistance freed Paris (25 August 1944); de Gaulle installed the Provisional Government there.', '勒克莱尔师与抵抗运动解放巴黎（1944年8月25日）；戴高乐将临时政府迁至巴黎。', {'start_month': '8', 'start_day': '25'}),
    ('Constitution of the French Fourth Republic', '法兰西第四共和国宪法', 'evt.constitution', 1946, 1946, [(FR4, 'party', PH_)],
     'Approved by referendum (13 October 1946) and promulgated on 27 October 1946.', '经公投通过（1946年10月13日），1946年10月27日颁布。', {'start_month': '10', 'start_day': '27'}),
    ('Algerian War', '阿尔及利亚战争', 'evt.war', 1954, 1962, [(FR4, 'party', ''), (FR5, 'party', '')],
     'From the FLN\'s rising of 1 November 1954 to the Évian Accords and Algerian independence (1962).', '自民族解放阵线1954年11月1日起义至埃维昂协议与阿尔及利亚独立（1962年）。', {'start_month': '11', 'start_day': '1'}),
    ('Constitution of the French Fifth Republic', '法兰西第五共和国宪法', 'evt.constitution', 1958, 1958, [(FR4, 'party', 'end'), (FR5, 'party', 'start')],
     'Drafted by de Gaulle\'s government after the crisis of May 1958, approved by referendum (28 September) and promulgated on 4 October 1958.', '1958年5月危机后由戴高乐政府起草，经公投通过（9月28日），1958年10月4日颁布。', {'start_month': '10', 'start_day': '4'}),
    ('Évian Accords', '埃维昂协议', 'evt.treaty', 1962, 1962, [(FR5, 'party', '')],
     'France and the Algerian provisional government agreed a ceasefire and a referendum on independence (18 March 1962); Algeria became independent on 5 July 1962.', '法国与阿尔及利亚临时政府商定停火与独立公投（1962年3月18日）；阿尔及利亚于1962年7月5日独立。', {'start_month': '3', 'start_day': '18'}),
    ('May 68', '1968年五月风暴', 'evt.revolt', 1968, 1968, [(FR5, 'affected', '')],
     'Student revolts and a general strike of about ten million workers (May–June 1968), ended by de Gaulle\'s dissolution and electoral victory.', '学生起事与约一千万工人之总罢工（1968年5—6月），以戴高乐解散议会并赢得选举告终。', {'start_month': '5'}),
    ('Maastricht Treaty', '马斯特里赫特条约', 'evt.treaty', 1992, 1992, [(FR5, 'party', ''), (NL, 'party', ''), (BE, 'party', ''), (LU, 'party', ''), (UK, 'party', '')],
     'The Treaty on European Union (7 February 1992), approved in France by referendum (20 September 1992), created the Union and the path to the euro.', '欧洲联盟条约（1992年2月7日），法国经公投批准（1992年9月20日），建立欧洲联盟并开启欧元之路。', {'start_month': '2', 'start_day': '7'})]
EV_IDS = []
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))

# ------------------------------------------------------------------ 9. flags (§7c, strict; notes in s249_flag_check.py)
TRI = 'Flag of France (1794–1815, 1830–1974).svg'
d.add_flag(FR1, start=1792, end=1794, commons_file='Flag of France (1790–1794).svg', evidence='attested', source=W, name_en='Tricolour (red, white, blue)', name_zh='三色旗（红白蓝）', certainty='probable',
           note_en='The tricolour adopted for the navy by the Constituent Assembly (24 October 1790), with the red at the hoist, used as the republic\'s flag until the decree of 1794.', note_zh='制宪议会定为海军旗之三色旗（1790年10月24日），红色靠旗杆，为共和国所用至1794年法令。')
for pid, s_, e_ in [(FR1, 1794, 1804), (FEMP, 1804, 1814)]:
    d.add_flag(pid, start=s_, end=e_, commons_file=TRI, evidence='official', source=W, name_en='Tricolour', name_zh='三色旗', certainty='certain',
               note_en='Blue, white and red in vertical bands, by the decree of 15 February 1794 (design by Jacques-Louis David).', note_zh='蓝白红三色竖条，依1794年2月15日法令（雅克-路易·大卫设计）。')
d.add_flag(REST, start=1814, end=1830, commons_file='Flag of the Kingdom of France (1814-1830).svg', evidence='official', source=W, name_en='White flag', name_zh='白旗', certainty='certain',
           note_en='The plain white flag of the Bourbons, the pre-revolutionary naval flag, restored with the king (1814–1815, 1815–1830).', note_zh='波旁家族之纯白旗，即革命前之海军旗，随国王复辟而恢复（1814—1815年、1815—1830年）。')
for pid, s_, e_, xe, xz in [(JULY, 1830, 1848, 'Restored by Louis Philippe after the July Revolution (1830).', '七月革命后路易-菲利普恢复使用（1830年）。'),
                            (FR2, 1848, 1852, 'Kept by the provisional government (the red flag was refused, February 1848).', '临时政府保留（拒用红旗，1848年2月）。'),
                            (SEMP, 1852, 1870, 'The tricolour of the Empire.', '帝国之三色旗。'),
                            (FR3, 1870, 1940, 'The tricolour; the royalist demand for the white flag (1873) blocked a restoration.', '三色旗；保王派坚持白旗（1873年）阻止了复辟。'),
                            (VIC, 1940, 1942, 'The French State kept the tricolour; Pétain\'s personal standard bore the francisque in the white band (not recorded as a national flag).', '法兰西国沿用三色旗；贝当之个人旗于白色条带中饰以法兰克斧（不录为国旗）。')]:
    d.add_flag(pid, start=s_, end=e_, commons_file=TRI, evidence='official', source=W, name_en='Tricolour', name_zh='三色旗', certainty='certain', note_en=xe, note_zh=xz)
d.add_flag(FR4, start=1940, end=1944, commons_file='Flag of Free France (1940-1944).svg', evidence='attested', source=W, name_en='Tricolour with the Cross of Lorraine', name_zh='洛林十字三色旗', certainty='probable',
           note_en='The tricolour with a red Cross of Lorraine in the white band, used by the Free French Forces and in the territories they held.', note_zh='白色条带中饰红色洛林十字之三色旗，为自由法国部队及其所据领土所用。')
d.add_flag(FR4, start=1944, end=1958, commons_file=TRI, evidence='official', source=W, name_en='Tricolour', name_zh='三色旗', certainty='certain',
           note_en='The national emblem under the constitution of 1946 (art. 2).', note_zh='1946年宪法（第2条）所定之国家标志。')
d.add_flag(FR5, start=1958, commons_file='Flag of France.svg', evidence='official', source=W, name_en='Tricolour', name_zh='三色旗', certainty='certain',
           note_en='"The national emblem is the tricolour flag, blue, white, red" (constitution of 1958, art. 2); a lighter blue was used beside the navy blue from 1976 until 2020.', note_zh='“国家标志为蓝白红三色旗”（1958年宪法第2条）；1976年至2020年间浅蓝色版本与深蓝色版本并用。')

# ------------------------------------------------------------------ 10. administrations (W10)
AD = []
def ADM(**kw):
    AD.append(d.add_administration(source=kw.pop('source', W), **kw))
ADM(name_en='Metropolitan France under German and Italian occupation (1942–1944)', name_zh='德意占领下之法国本土（1942—1944年）', type='military_occupation', start=1942, end=1944,
    admin_polity_ids=f'{GER3};{ITA}', native_polity_id=VIC, present_day_codes='FRA', certainty='certain', source=W + ';' + B_VICHY,
    note_en='From Case Anton (11 November 1942) Germany occupied the whole country and Italy the south-east and Corsica (to September 1943); the Vichy government administered under the occupying powers\' supreme authority, without an army, until the liberation (summer 1944): T2 (S239 R4 a); counted to nobody.',
    note_zh='自安东行动（1942年11月11日）起德国占领全境，意大利占领东南部与科西嘉（至1943年9月）；维希政府在占领国最高权力下维持行政，无军队，至解放（1944年夏）：T2（S239 R4 a）；不计入任何政权。')
ADM(name_en='Alsace-Moselle under German civil administration (1940–1944)', name_zh='德国民政管理下之阿尔萨斯-摩泽尔（1940—1944年）', type='military_occupation', start=1940, end=1944,
    admin_polity_ids=GER3, present_day_codes='FRA', certainty='certain',
    note_en='Alsace and Moselle under the Gauleiters of Baden and the Saar-Palatinate from 1940, annexed de facto to the German Reich (conscription from 1942), until the liberation (1944–1945); counted to nobody.',
    note_zh='阿尔萨斯与摩泽尔自1940年起由巴登与萨尔-普法尔茨大区长管辖，事实上并入德国（1942年起征兵），至解放（1944—1945年）；不计入任何政权。')
def ADMSET(aid, ids, oe, ne, oz, nz):
    a = next(r for r in d.t['administrations'] if r['admin_id'] == aid)
    assert (oe in a['note_en']) and (oz in a['note_zh']), aid
    d._note('set_administration', aid, f'admin_polity_ids {a["admin_polity_ids"]} -> {ids}; note: the French State (S249 R4 a) and Free France (D1 a)', W)
    a['admin_polity_ids'] = ids; a['note_en'] = a['note_en'].replace(oe, ne); a['note_zh'] = a['note_zh'].replace(oz, nz); d._touch('administrations')
ADMSET('A0011', f'P01008;P01033;{VIC};P01115', 'the Third Republic (Vichy French State 1940–1944, not a polity)', f'the Third Republic, the French State ({VIC}, 1940–1942; then Vichy under occupation)',
       '第三共和国（1940—1944年维希法国政府，非政权）', f'第三共和国、法兰西国（{VIC}，1940—1942年；其后为占领下之维希）')
ADMSET('A0052', f'P01033;{VIC}', '(under the Vichy French State 1940–1944, not a polity)', f'(under the French State, {VIC}, from 1940; the enwiki "Free France" article says it stayed under Free French administration until February 1943, sources differ)',
       '（1940—1944年属维希法国政府，非政权）', f'（1940年起属法兰西国，{VIC}；英文维基“自由法国”条目称其至1943年2月由自由法国管理，说法不一）')
ADMSET('A0178', f'P01033;{VIC};P01115;P01157', 'Vichy France (1940–1942) is not a polity in the data: the Third Republic is listed to 1940, then the Fourth (from 1944) and the Fifth (from 1958).',
       f'Wallis stayed with the French State ({VIC}) until Free France took it in May 1942; then the Fourth Republic\'s line (P01115, from Free France) and the Fifth (from 1958).',
       '维希法国（1940—1942年）在数据中非政权：列第三共和国至1940年，其后为第四（1944年起）与第五共和国（1958年起）。', f'瓦利斯归法兰西国（{VIC}）至1942年5月自由法国取得；其后为第四共和国一系（P01115，始于自由法国）与第五共和国（1958年起）。')
ADMSET('A0181', 'P01033;P01115', 'Free France held the colony from 1940 (not a polity in the data): the Third Republic is listed to 1940, the Fourth from 1944.',
       'Free France held the colony from September 1940: the start of P01115 (S249 D1 a).', '1940年起自由法国据有该殖民地（数据中非政权）：列第三共和国至1940年，第四共和国自1944年。', '1940年9月起自由法国据有该殖民地：即P01115之始（S249 D1 a）。')
ADMSET('A0212', 'P00859;P01033;P01115;P01157', 'Free France held the French share from 1940 (not a polity: the Third Republic is listed to 1940, the Fourth from 1946).',
       'Free France held the French share from July 1940: the start of P01115 (S249 D1 a).', '1940年起自由法国持有法方份额（非政权：第三共和国列至1940年，第四共和国自1946年）。', '1940年7月起自由法国持有法方份额：即P01115之始（S249 D1 a）。')
ADMSET('A0358', f'P01033;{VIC};P01115', 'Vichy France held it until the Allied campaign of 1941, then Free France.', f'the French State ({VIC}) held it until the Allied campaign of 1941, then Free France (P01115).',
       '1941年盟军战役前由维希法国掌握，此后为自由法国。', f'1941年盟军战役前由法兰西国（{VIC}）掌握，此后为自由法国（P01115）。')
for aid in ('A0012', 'A0013', 'A0014', 'A0015'):
    a = next(r for r in d.t['administrations'] if r['admin_id'] == aid)
    ids = a['admin_polity_ids'].split(';'); ids.insert(ids.index('P01033') + 1, VIC)
    d._note('set_administration', aid, f'admin_polity_ids {a["admin_polity_ids"]} -> {";".join(ids)} (the French State, S249 R4 a)', W)
    a['admin_polity_ids'] = ';'.join(ids); d._touch('administrations')
a = next(r for r in d.t['administrations'] if r['admin_id'] == 'A0322')
ids = a['admin_polity_ids'].split(';')
assert ids[-1] == 'P01115'
d._note('set_administration', 'A0322', 'note: French India rallied to Free France in September 1940 (S249 D1 a)', W)
a['note_en'] += ' French India rallied to Free France in September 1940 (P01115, S249 D1 a).'
a['note_zh'] += ' 法属印度于1940年9月归附自由法国（P01115，S249 D1 a）。'; d._touch('administrations')
a = next(r for r in d.t['administrations'] if r['admin_id'] == 'A0016')
d._note('set_administration', 'A0016', 'note: the French State named (S249 R4 a)', W)
a['note_en'] = a['note_en'].replace('agreements with the Vichy administration', f'agreements with the French State ({VIC}; after November 1942 the Vichy administration)')
a['note_zh'] = a['note_zh'].replace('依与维希当局之协定', f'依与法兰西国（{VIC}；1942年11月后为维希当局）之协定'); d._touch('administrations')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-20)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(FR1, 'French First Republic', 'same', 'Q58296', 'Snapshots 1792–1795 (571.2 to 644.9 thousand km²); 1796–1804 drawn as "French Directory" and "French Consulate"', '快照1792—1795年（571.2至644.9千平方公里）；1796—1804年绘为“French Directory”与“French Consulate”')
CW(FR1, '(French First Republic)', 'composite', 'Q58296', 'Composite with French India, 1791–1795 (1791 is French India alone, date_check)', '连同法属印度之合成实体，1791—1795年（1791年仅法属印度，date_check）')
CW(FR1, 'French Directory', 'part', 'Q219817', 'Snapshots 1796–1799: the Directory phase of the republic (S239 C097)', '快照1796—1799年：共和国之督政府阶段（S239 C097）')
CW(FR1, '(French Directory)', 'composite', 'Q219817', 'Composite with French India, 1796–1799', '连同法属印度之合成实体，1796—1799年')
CW(FR1, 'French Consulate', 'part', 'Q877619', 'Snapshots 1800–1804: the Consulate phase of the republic (S239 C097)', '快照1800—1804年：共和国之执政府阶段（S239 C097）')
CW(FR1, '(French Consulate)', 'composite', 'Q877619', 'Composite with French India, 1800–1804', '连同法属印度之合成实体，1800—1804年')
CW(FEMP, 'First French Empire', 'same', 'Q71084', 'Snapshots 1805–1814 (504.0 to 1,240.3 thousand km²)', '快照1805—1814年（504.0至1,240.3千平方公里）')
CW(FEMP, '(First French Empire)', 'composite', 'Q71084', 'Composite with French India, 1805–1814', '连同法属印度之合成实体，1805—1814年')
CW(REST, 'Bourbon Kingdom of France', 'same', 'Q207162', 'Snapshots 1815–1847 (625.6 to 645.0 thousand km²); the rows from 1830 are the July Monarchy (P00972; date_check)', '快照1815—1847年（625.6至645.0千平方公里）；1830年起各行为七月王朝（P00972；date_check）')
CW(REST, '(Bourbon Kingdom of France)', 'composite', 'Q207162', 'Composite with Algeria from 1830, 1815–1848; the rows from 1830 are the July Monarchy (P00972; date_check)', '1830年起连同阿尔及利亚之合成实体，1815—1848年；1830年起各行为七月王朝（P00972；date_check）')
CW(JULY, 'Bourbon Kingdom of France', 'part', 'Q207162', 'Snapshots 1830–1847 drawn under the Bourbon name: the July Monarchy (date_check)', '快照1830—1847年以波旁之名绘制：七月王朝（date_check）')
CW(JULY, '(Bourbon Kingdom of France)', 'composite', 'Q207162', 'Composite with Algeria, 1830–1848, counted to the July Monarchy (§7b D2)', '连同阿尔及利亚之合成实体，1830—1848年，计入七月王朝（§7b D2）')
CW(FR2, 'French Second Republic', 'same', 'Q58326', 'Snapshots 1848–1852 (629.6 to 629.8 thousand km²)', '快照1848—1852年（629.6至629.8千平方公里）')
CW(FR2, '(French Second Republic)', 'composite', 'Q58326', 'Composite with Algeria and Senegal ("French Africa"), 1848–1852', '连同阿尔及利亚与塞内加尔（“French Africa”）之合成实体，1848—1852年')
CW(SEMP, 'Second French Empire', 'same', 'Q71092', 'Snapshots 1853–1870 (565.8 to 671.3 thousand km²; Savoy and Nice from 1860)', '快照1853—1870年（565.8至671.3千平方公里；1860年起含萨伏依与尼斯）')
CW(SEMP, '(Second French Empire)', 'composite', 'Q71092', 'Composite with French Africa and Indochina, 1853–1870 (up to 1,301.6 thousand km²), counted to it (§7b D2)', '连同法属非洲与印度支那之合成实体，1853—1870年（至1,301.6千平方公里），计入本国（§7b D2）')
CW(FR3, 'French Third Republic', 'same', 'Q70802', 'Snapshots 1871–1939 (525.4 to 673.8 thousand km²; Alsace-Lorraine from 1919)', '快照1871—1939年（525.4至673.8千平方公里；1919年起含阿尔萨斯-洛林）')
CW(FR3, '(French Third Republic)', 'composite', 'Q70802', 'Composite with French Africa, Indochina and the Levant mandate, 1871–1939 (up to 12,752.6 thousand km²), counted to it (§7b D2)', '连同法属非洲、印度支那与黎凡特委任统治地之合成实体，1871—1939年（至12,752.6千平方公里），计入本国（§7b D2）')
CW(VIC, 'Vichy France', 'same', 'Q69808', 'Snapshots 1940–1943 (356.7 and 89.0 thousand km², the free zone; date_check: ours ends 1942, T2 from Case Anton)', '快照1940—1943年（356.7与89.0千平方公里，自由区；date_check：本库止于1942年，安东行动后为T2）')
CW(VIC, '(Vichy France)', 'composite', 'Q69808', 'Composite with the empire loyal to Vichy, 1940–1944 (date_check: from 1943 North and West Africa were the CFLN\'s, P01115)', '连同效忠维希之帝国之合成实体，1940—1944年（date_check：1943年起北非与西非属法兰西民族解放委员会，P01115）')
CW(FR4, 'Free French', 'part', 'Q152582', 'Snapshots 1940–1944 (1,654.3 to 2,377.9 thousand km²): the Free France phase of P01115 (S249 D1 a; 1944 is a remnant)', '快照1940—1944年（1,654.3至2,377.9千平方公里）：P01115之自由法国阶段（S249 D1 a；1944年为残余）')
CW(FR4, 'French Fourth Republic', 'same', 'Q69829', 'Snapshots 1945–1957 (648.2 to 711.5 thousand km²)', '快照1945—1957年（648.2至711.5千平方公里）')
CW(FR4, '(French Fourth Republic)', 'composite', 'Q69829', 'Composite with French Africa and Indochina, 1945–1957 (up to 13,157.3 thousand km²), counted to it (§7b D2)', '连同法属非洲与印度支那之合成实体，1945—1957年（至13,157.3千平方公里），计入本国（§7b D2）')
CW(FR5, 'French Fifth Republic', 'same', 'Q200686', 'Snapshots 1958–2024 (11,258.1 in 1958–1959 with Algeria and the Community; the 1961–2023 row, 3,029.3, is too large for the republic with its overseas departments, about 644)', '快照1958—2024年（1958—1959年连同阿尔及利亚与共同体为11,258.1；1961—2023年之行3,029.3，大于连同海外省之共和国面积约644）')

# ------------------------------------------------------------------ 12. records (exclusions.csv)
XR = []
XR.append(d.add_exclusion(name_en='High Commissariat in French North and West Africa (Darlan and Giraud at Algiers)', name_zh='法属北非与西非高级专员公署（阿尔及尔之达尔朗与吉罗）', start=1942, end=1943,
                          start_precision='exact', end_precision='exact', region_id=WE, outcome='i3', related_polity_id=FR4, source=W,
                          reason_en=('Tested (S249, with S239 C105): after Operation Torch Admiral Darlan, the French State\'s commander-in-chief, ordered a ceasefire and took '
                                     'power at Algiers as High Commissioner with Allied backing (13 November 1942); North and West Africa followed him. After his murder '
                                     '(24 December 1942) General Giraud led the Civil and Military High Command, which merged with de Gaulle\'s French National Committee into '
                                     'the CFLN (3 June 1943). It governed for about seven months under the Allied armies and claimed to act in the marshal\'s name at first: '
                                     'under a year (I3); its territory and army pass to P01115 from June 1943. Under S249 D1 b/c the dates of Free France change, not this record.'),
                          reason_zh=('经检验（S249，连同S239 C105）：火炬行动后，法兰西国三军总司令达尔朗海军上将下令停火，并在盟军支持下以高级专员身份于阿尔及尔掌权（1942年11月13日）；'
                                     '北非与西非随之。其遇刺（1942年12月24日）后，吉罗将军领导民事与军事最高司令部，后与戴高乐之法兰西民族委员会合并为法兰西民族解放委员会（1943年6月3日）。'
                                     '其在盟军之下治理约七个月，初时声称奉元帅之名：不足一年（I3）；其领土与军队自1943年6月归入P01115。依S249 D1 b/c改变者为自由法国之起讫，而非本记录。')))

# ------------------------------------------------------------------ 12b. lineage L0041
lin = next(r for r in d.t['lineages'] if r['lineage_id'] == 'L0041')
oe, oz = 'Vichy France (1940–1944) is not in the data.', '维希法国（1940—1944年）未收录。'
assert oe in lin['note_en'] and oz in lin['note_zh']
d._note('set_lineage', 'L0041', 'note: the French State and Free France (S249)', W)
lin['note_en'] = lin['note_en'].replace(oe, f'The French State ({VIC}, 1940–1942, nominally to 1944) is a member; the Fourth Republic\'s polity begins with Free France (1940; S249 D1 a).').replace('Fourth Republic (1944/1946)', 'Fourth Republic (from Free France, 1940; the republic from 1946)')
lin['note_zh'] = lin['note_zh'].replace(oz, f'法兰西国（{VIC}，1940—1942年，名义上至1944年）为成员；第四共和国一系始于自由法国（1940年；S249 D1 a）。').replace('第四共和国（1944/1946年）', '第四共和国（始于1940年自由法国；1946年起为共和国）')
d._touch('lineages')

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the United Kingdom 1816–1870 (rubric §5 no. 23), the Dutch Republic 1649–1713 (no. 22), the Republic of Ghana (no. 26, a typical
# current state), with the B4 United Kingdom and B8 Netherlands and Belgium phases for consistency.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TA = g('A', 'Among the leading scientific and engineering nations of its time.', '同时代领先之科学与工程国家之一。')
RT = {}
RT[FR1] = [
    CC(g('C', 'Assignats collapsed; requisitions and the maximum.', '指券崩溃；征用与限价令。'), g('A', 'The levée en masse beat the First Coalition (Fleurus, 1794).', '全民征兵击败第一次反法同盟（弗勒吕斯，1794年）。'),
       g('A', 'Revolutionary festivals, David and the metric system.', '革命节庆、大卫与米制。'), g('A', 'Metric system, semaphore telegraph and the École polytechnique (1794).', '米制、信号塔电报与综合理工学院（1794年）。'),
       g('C', 'Terror and civil war in the Vendée.', '恐怖统治与旺代内战。'), g('D', 'The Terror and the Vendée cost hundreds of thousands of lives.', '恐怖统治与旺代战争夺去数十万人性命。')),
    CC(g('C', 'Bankruptcy of two-thirds (1797) and war finance.', '三分之二破产（1797年）与战争财政。'), g('A', 'Bonaparte\'s Italian campaign and Campo Formio.', '波拿巴之意大利战役与坎波福米奥条约。'),
       g('A', 'The Institut de France and the Egyptian expedition\'s scholars.', '法兰西学会与埃及远征之学者。'), TA,
       g('C', 'Coups of Fructidor and Floréal; a weak executive.', '果月与花月政变；行政软弱。'), g('C', 'Inflation and brigandage.', '通货膨胀与盗匪横行。')),
    CC(g('B', 'The Bank of France (1800) and the franc germinal (1803).', '法兰西银行（1800年）与芽月法郎（1803年）。'), g('A', 'Marengo (1800) and peace with Austria and Britain.', '马伦戈之役（1800年）与对奥、英之和平。'),
       g('A', 'The Concordat and the lycées (1802).', '政教协定与国立中学（1802年）。'), TA,
       g('A', 'Prefects, the Council of State and the Civil Code.', '省长制、参政院与民法典。'), g('B', 'Order restored; the Civil Code\'s equality before the law.', '秩序恢复；民法典之法律面前平等。'))]
RT[FEMP] = [
    CC(g('B', 'Continental System; industry grew behind the blockade.', '大陆封锁；工业于封锁之后增长。'), g('S', 'The Grande Armée dominated the Continent from Austerlitz to Wagram.', '大军团自奥斯特利茨至瓦格拉姆称霸欧陆。'),
       g('A', 'Empire style, the Louvre\'s collections and the Imperial University.', '帝政风格、卢浮宫藏品与帝国大学。'), TA,
       g('A', 'A centralised state of prefects and codes across 130 departments.', '覆盖130省之省长与法典之中央集权国家。'), g('B', 'Conscription weighed heavily; the Civil Code spread equality.', '征兵负担沉重；民法典推广平等。')),
    CC(g('C', 'Blockade, crisis of 1811 and war levies.', '封锁、1811年危机与战争征敛。'), g('B', 'Lost the Grande Armée in Russia and at Leipzig.', '大军团覆没于俄国与莱比锡。'),
       g('A', 'Imperial culture at its height.', '帝国文化臻于鼎盛。'), TA, g('B', 'The administration held until the invasion.', '行政机构维持至外敌入侵。'), g('C', 'Mass conscription and invasion.', '大规模征兵与外敌入侵。'))]
RT[REST] = [
    CC(g('B', 'Recovery and the indemnity paid by 1818.', '复苏，1818年付清赔款。'), g('C', 'Occupied to 1818; the Spanish expedition (1823).', '被占至1818年；西班牙远征（1823年）。'),
       g('A', 'Romanticism: Chateaubriand, Géricault and Lamartine.', '浪漫主义：夏多布里昂、席里柯与拉马丁。'), TA,
       g('B', 'The Charter and a working parliament on a narrow franchise.', '宪章与狭窄选举权下运作之议会。'), g('C', 'White Terror and rural poverty.', '白色恐怖与乡村贫困。')),
    CC(g('B', 'Early mechanisation in textiles; the indemnity to the émigrés.', '纺织业早期机械化；对流亡贵族之赔偿。'), g('B', 'Navarino and the capture of Algiers.', '纳瓦里诺之役与攻占阿尔及尔。'),
       g('A', 'Hugo, Delacroix and Berlioz.', '雨果、德拉克罗瓦与柏辽兹。'), g('A', 'Champollion, Fresnel and Ampère.', '商博良、菲涅耳与安培。'),
       g('C', 'Ultra-royalist policy ended in revolution.', '极端保王政策以革命告终。'), g('C', 'Poor harvests and unemployment (1827–1830).', '歉收与失业（1827—1830年）。'))]
RT[JULY] = [
    CC(g('B', 'Banking and early industry under the "juste milieu".', '“中庸之道”下之银行与早期工业。'), g('B', 'War of conquest in Algeria.', '阿尔及利亚征服战争。'),
       g('A', 'Balzac, Hugo, Daumier and photography (1839).', '巴尔扎克、雨果、杜米埃与摄影术（1839年）。'), g('A', 'Daguerreotype and the first railways.', '达盖尔银版法与最早之铁路。'),
       g('B', 'A constitutional monarchy with revolts suppressed.', '镇压起义之君主立宪国。'), g('C', 'The Lyon silk-workers\' revolts; cholera (1832).', '里昂丝织工人起义；霍乱（1832年）。')),
    CC(g('A', 'Railway building and the Paris financiers.', '铁路建设与巴黎金融家。'), g('B', 'Bugeaud\'s conquest of Algeria; Isly (1844).', '比若征服阿尔及利亚；伊斯利之役（1844年）。'),
       g('A', 'Romantic Paris, capital of letters and music.', '浪漫主义巴黎，文学与音乐之都。'), TA, g('B', 'Stable ministries, but a franchise of 240,000.', '内阁稳定，然选民仅24万。'),
       g('C', 'Child labour law (1841) but the crisis of 1846–1847.', '童工法（1841年），然有1846—1847年危机。'))]
RT[FR2] = [
    CC(g('C', 'Crisis of 1848 and the national workshops closed.', '1848年危机与国家工场关闭。'), g('B', 'The Roman expedition (1849).', '罗马远征（1849年）。'),
       g('A', 'Lamartine, Hugo and the realism of Courbet.', '拉马丁、雨果与库尔贝之现实主义。'), TA,
       g('B', 'Universal male suffrage, then repression.', '男子普选，继而镇压。'), g('B', 'Abolition of slavery; the June Days crushed.', '废除奴隶制；六月起义遭镇压。')),
    CC(g('B', 'Recovery and the first public works.', '复苏与最早之公共工程。'), g('C', 'The army used against the republic.', '军队被用以对付共和国。'),
       g('A', 'Hugo in exile; the realist painters.', '流亡中之雨果；现实主义画家。'), TA, g('C', 'Coup, arrests and deportations.', '政变、逮捕与流放。'), g('C', 'Repression of the resistance to the coup.', '镇压反政变之抵抗。'))]
RT[SEMP] = [
    CC(g('A', 'Railways, the Crédit mobilier and Haussmann\'s Paris.', '铁路、动产信贷银行与奥斯曼之巴黎。'), g('A', 'Victories in the Crimea and at Solferino.', '克里米亚与索尔费里诺之胜利。'),
       g('A', 'Flaubert, Baudelaire and the Exposition of 1855.', '福楼拜、波德莱尔与1855年博览会。'), TA,
       g('B', 'An efficient authoritarian state with managed elections.', '操纵选举之高效威权国家。'), g('B', 'Rising wages and public health works.', '工资上涨与公共卫生工程。')),
    CC(g('A', 'Free trade, the Suez Canal and the Exposition of 1867.', '自由贸易、苏伊士运河与1867年博览会。'), g('B', 'Cochinchina won, the Mexican venture failed.', '取得交趾支那，墨西哥冒险失败。'),
       g('A', 'Manet, Offenbach and the new Opéra.', '马奈、奥芬巴赫与新歌剧院。'), g('A', 'Pasteur, the Martin furnace and ironclads.', '巴斯德、马丁炉与铁甲舰。'),
       g('B', 'Liberalisation within the authoritarian frame.', '威权框架内之自由化。'), g('B', 'Right to strike (1864) and primary schools.', '罢工权（1864年）与初等学校。')),
    CC(g('A', 'A leading industrial and financial power.', '领先之工业与金融强国。'), g('D', 'Routed by Prussia; the emperor captured at Sedan.', '为普鲁士所败；皇帝于色当被俘。'),
       g('A', 'Impressionism forming in Paris.', '印象派于巴黎形成。'), TA, g('B', 'A parliamentary empire, briefly.', '短暂之议会帝国。'), g('B', 'As before the war.', '同战前。'))]
RT[FR3] = [
    CC(g('A', 'The indemnity paid within three years.', '三年内付清赔款。'), g('C', 'Defeat, the Commune and rebuilding the army.', '战败、公社与重建军队。'),
       g('A', 'The first Impressionist exhibition (1874).', '首届印象派画展（1874年）。'), TA,
       g('B', 'A republic founded amid monarchist crises.', '于保王派危机中建立之共和国。'), g('C', 'The Bloody Week and deportations.', '流血周与流放。')),
    CC(g('A', 'Second industrial revolution and colonial trade.', '第二次工业革命与殖民贸易。'), g('A', 'Built Africa\'s and Indochina\'s largest European empire.', '建立非洲与印度支那最大之欧洲帝国。'),
       g('A', 'Paris as the art capital: the Impressionists, Rodin, Zola; a candidate for S.', '巴黎为艺术之都：印象派、罗丹、左拉；可考虑S。'), g('A', 'Pasteur\'s vaccines, the Eiffel Tower and the cinema (1895).', '巴斯德疫苗、埃菲尔铁塔与电影（1895年）。'),
       g('A', 'Free, secular schooling and stable republican institutions.', '免费世俗教育与稳定之共和制度。'), g('B', 'Union rights (1884); harsh colonial rule.', '工会权（1884年）；严酷之殖民统治。')),
    CC(g('A', 'Belle Époque prosperity; the second-largest capital exporter.', '美好时代之繁荣；第二大资本输出国。'), g('A', 'The Entente and the conquest of Morocco.', '协约与征服摩洛哥。'),
       g('A', 'Belle Époque Paris: Picasso, Debussy, Proust; a candidate for S.', '美好时代之巴黎：毕加索、德彪西、普鲁斯特；可考虑S。'), g('A', 'Aviation, the motor car and the Curies.', '航空、汽车与居里夫妇。'),
       g('A', 'Separation of church and state; the Dreyfus affair settled.', '政教分离；德雷福斯事件解决。'), g('B', 'Workers\' pensions (1910); the colonies excluded.', '工人养老金（1910年）；殖民地不在其列。')),
    CC(g('B', 'War economy; the north occupied.', '战时经济；北部被占。'), g('A', 'Held the Western Front and won in 1918.', '坚守西线，1918年获胜。'),
       g('B', 'War literature and art.', '战争文学与艺术。'), TA, g('A', 'Union sacrée and Clemenceau\'s war government.', '神圣联盟与克列孟梭之战时政府。'),
       g('C', 'About 1.4 million soldiers dead.', '约140万士兵阵亡。')),
    CC(g('A', 'Reconstruction and the franc stabilised (1928); hit late by the Depression.', '重建与法郎稳定（1928年）；较晚受大萧条冲击。'), g('A', 'Europe\'s largest army and the Maginot Line.', '欧洲最大之陆军与马其诺防线。'),
       g('A', 'Surrealism, Le Corbusier and Paris of the 1920s.', '超现实主义、勒·柯布西耶与1920年代之巴黎。'), TA,
       g('B', 'Unstable cabinets; the riots of February 1934.', '内阁不稳；1934年2月骚乱。'), g('B', 'Social insurance (1928–1930).', '社会保险（1928—1930年）。')),
    CC(g('B', 'Popular Front reforms amid stagnation.', '停滞中之人民阵线改革。'), g('C', 'Defeated in six weeks (1940).', '六周战败（1940年）。'),
       g('A', 'Renoir, Malraux and the Exposition of 1937.', '雷诺阿、马尔罗与1937年博览会。'), TA,
       g('C', 'Divided politics and collapse in 1940.', '政治分裂，1940年崩溃。'), g('B', 'Paid holidays and the 40-hour week (1936).', '带薪假期与每周40小时工作制（1936年）。'))]
RT[VIC] = [
    CC(g('C', 'Occupation costs and requisitions drained the economy.', '占领费与征用耗竭经济。'), g('C', 'An armistice army of 100,000; fought the Allies in the colonies.', '十万停战军；于殖民地对盟军作战。'),
       g('B', 'Censored culture under the National Revolution.', '国民革命下受审查之文化。'), g('B', 'Industry run for German orders.', '工业为德国订单运转。'),
       g('D', 'A dictatorship collaborating with the occupier.', '与占领者合作之独裁政权。'), g('D', 'Anti-Jewish laws and deportations (Vel\' d\'Hiv, 1942).', '反犹法律与驱逐（冬季自行车场，1942年）。'))]
RT[FR4] = [
    CC(g('C', 'Colonial economies cut off and financed by British loans.', '殖民地经济被隔绝，依赖英国贷款。'), g('B', 'Free French Forces at Kufra, Bir Hakeim and in the Levant.', '自由法国部队于库夫拉、比尔哈凯姆与黎凡特作战。'),
       g('C', 'Radio London and the Free French press.', '伦敦电台与自由法国报刊。'), g('C', 'The usual technology of its colonies.', '其殖民地之一般技术。'),
       g('C', 'Government by ordinance of a leader without elections.', '无选举之领袖以法令治理。'), g('C', 'Poor colonies at war.', '战时之贫困殖民地。')),
    CC(g('C', 'North Africa\'s war economy with Allied aid.', '盟军援助下之北非战时经济。'), g('A', 'The re-armed Army of Africa in Italy (Monte Cassino).', '重新武装之非洲军团于意大利作战（卡西诺山）。'),
       g('B', 'Algiers as the capital of free French culture.', '阿尔及尔为自由法国文化之都。'), g('C', 'Dependent on American equipment.', '依赖美国装备。'),
       g('B', 'A committee with a consultative assembly.', '设咨询议会之委员会。'), g('C', 'War and colonial hardship.', '战争与殖民地困苦。')),
    CC(g('C', 'Ruined economy, rationing and nationalisations.', '经济凋敝、配给与国有化。'), g('B', 'Fought into Germany in 1945.', '1945年攻入德国。'),
       g('A', 'Sartre, Camus and liberated Paris.', '萨特、加缪与解放后之巴黎。'), TA,
       g('B', 'Purges, women\'s suffrage and new institutions.', '清洗、妇女选举权与新制度。'), g('A', 'Social security (1945) and family allowances.', '社会保障（1945年）与家庭补助。')),
    CC(g('A', 'Monnet Plan, Marshall aid and rapid growth.', '莫内计划、马歇尔援助与快速增长。'), g('B', 'Lost the war in Indochina; NATO founder.', '印度支那战争失利；北约创始国。'),
       g('A', 'Existentialism, the New Look and French cinema.', '存在主义、新风貌与法国电影。'), TA,
       g('C', 'Short-lived cabinets of the Fourth Republic.', '第四共和国之短命内阁。'), g('A', 'The welfare state of the Liberation.', '解放后之福利国家。')),
    CC(g('A', 'Trente Glorieuses growth and the Common Market.', '辉煌三十年之增长与共同市场。'), g('B', 'The Algerian War and Suez; nuclear programme begun.', '阿尔及利亚战争与苏伊士；启动核计划。'),
       g('A', 'The nouveau roman and the New Wave beginning.', '新小说与新浪潮兴起。'), TA,
       g('C', 'Collapse of the Fourth Republic in May 1958.', '第四共和国于1958年5月崩溃。'), g('B', 'Welfare at home; torture in Algeria.', '国内福利；阿尔及利亚之酷刑。'))]
RT[FR5] = [
    CC(g('A', 'Rapid growth, planning and the franc stabilised.', '快速增长、计划经济与法郎稳定。'), g('A', 'Independent nuclear deterrent (1960).', '独立核威慑力量（1960年）。'),
       g('A', 'The New Wave, Malraux\'s ministry of culture.', '新浪潮、马尔罗之文化部。'), g('A', 'Nuclear power, Caravelle and the space programme.', '核电、快帆客机与航天计划。'),
       g('A', 'Strong presidential institutions after 1958.', '1958年后强有力之总统制度。'), g('A', 'Comprehensive welfare state; May 1968 reforms.', '全面福利国家；1968年五月后之改革。')),
    CC(g('A', 'Industrial modernisation; growth slowed after 1973.', '工业现代化；1973年后增长放缓。'), g('A', 'A nuclear power with forces in Africa.', '驻军非洲之核大国。'),
       g('A', 'The Centre Pompidou (1977).', '蓬皮杜中心（1977年）。'), g('A', 'Concorde, Ariane, the TGV and Minitel.', '协和式客机、阿丽亚娜火箭、高速列车与迷你电传。'),
       g('A', 'Stable institutions and peaceful alternation.', '稳定之制度与和平之政党轮替。'), g('A', 'Abortion legalised (1975), majority at 18.', '堕胎合法化（1975年），18岁成年。')),
    CC(g('A', 'Single market and the franc fort.', '单一市场与强势法郎。'), g('A', 'Nuclear forces and the Gulf War.', '核力量与海湾战争。'),
       g('A', 'The Grands Projets: the Louvre Pyramid and the Opéra Bastille.', '大工程：卢浮宫金字塔与巴士底歌剧院。'), g('A', 'TGV, Airbus and nuclear electricity.', '高速列车、空客与核电。'),
       g('A', 'Peaceful cohabitations and decentralisation.', '和平之左右共治与地方分权。'), g('A', 'Death penalty abolished; minimum income (1988).', '废除死刑；最低收入（1988年）。')),
    CC(g('A', 'The euro and a large services economy.', '欧元与庞大之服务业经济。'), g('A', 'A professional army after 1996; nuclear deterrent.', '1996年后之职业军队；核威慑。'),
       g('A', 'World-leading tourism and French cinema.', '领先世界之旅游与法国电影。'), g('A', 'Airbus, nuclear power and space.', '空客、核电与航天。'),
       g('A', 'Stable democracy through cohabitation.', '历经共治之稳定民主。'), g('A', '35-hour week and universal health cover (1999).', '35小时工作制与全民医保（1999年）。')),
    CC(g('A', 'A leading world economy (about the seventh largest).', '世界领先之经济体（约第七位）。'), g('A', 'Operations in Mali and the Sahel; a nuclear power.', '马里与萨赫勒之行动；核大国。'),
       g('A', 'Cultural reach through language, cinema and fashion.', '借语言、电影与时尚之文化影响力。'), g('A', 'Nuclear, aerospace and high-speed rail.', '核能、航空航天与高速铁路。'),
       g('A', 'Stable institutions despite hung parliaments since 2024.', '2024年后虽无多数议会，制度仍稳定。'), g('A', 'Human Development Index about 0.92.', '人类发展指数约0.92。'))]
RSRC = {FR1: W + ';' + WS_FR, FEMP: W + ';' + B_NAPW, REST: W, JULY: W, FR2: W, SEMP: W, FR3: W, VIC: W + ';' + B_VICHY, FR4: W + ';' + CDM_FF, FR5: W}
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

# ------------------------------------------------------------------ 14. G10 close: short warning cleanup of the closed regions' residue (Xuhui, 2026-11-20)
# V10: rows across gaps cut at the gaps (closed regions only; South Europe, Africa and the Americas wait for their batches)
r_ = row('R008630')
d.set_ruler('R008630', source=r_['source'] or W, start='1174', start_precision='exact', reason='cut at the gap 1170–1174 (V10)',
            note_en=r_['note_en'] + '; this row from 1174 (span 2), the row of 1170 before the gap', note_zh=r_['note_zh'] + '；本行自1174年起（第二时段），1170年一行在中断之前')
d.add_ruler('P01911', role=r_['role'], title_id=r_['title_id'], name_en=r_['name_en'], name_zh=r_['name_zh'], start='1170', end='1170', start_precision='exact', end_precision='exact',
            certainty=r_['certainty'] or 'probable', source=r_['source'] or W, note_en='enwiki "Zengid dynasty": emir from 1170 until Nur al-Din took Mosul (1171) (V10 split, S249)',
            note_zh='英文维基“赞吉王朝”：1170年起为埃米尔，至努尔丁取摩苏尔（1171年）止（V10拆分，S249）', alt_name_en=r_['alt_name_en'], alt_name_zh=r_['alt_name_zh'])
r_ = row('R025354')
d.set_ruler('R025354', source=r_['source'] or W, start='1787', start_precision='exact', reason='cut at the gap 1785–1787 (V10)',
            note_en=r_['note_en'] + '; this row from his return (1787), the row of 1780–1785 before the exile', note_zh=r_['note_zh'] + '；本行自其返回（1787年）起，1780—1785年一行在流亡之前')
d.add_ruler('P00917', role=r_['role'], title_id=r_['title_id'], name_en=r_['name_en'], name_zh=r_['name_zh'], start='1780', end='1785', start_precision=r_['start_precision'] or 'exact', end_precision='exact',
            certainty=r_['certainty'] or 'probable', source=r_['source'] or W, note_en='Nguyễn vương from 1780 until his flight to Siam (1785) (V10 split, S249)',
            note_zh='1780年起为阮王，至其逃往暹罗（1785年）止（V10拆分，S249）', alt_name_en=r_['alt_name_en'], alt_name_zh=r_['alt_name_zh'])
def cut_name(pid, start, last, resume):
    n = next(x for x in d.t['polity_names'] if x['polity_id'] == pid and x['start'] == start)
    new = dict(n); new['start'] = str(resume)
    if new['end'] == '':
        new['end'] = max(d.spans(pid), key=lambda x: int(x['start']))['end']
    d._note('set_name', f'{pid};{n["name_en"]}', f'end {n["end"] or "∅"} -> {last}; a second row from {resume} (cut at the gap, V10)', W)
    n['end'] = str(last); d.t['polity_names'].append(new); d._touch('polity_names')
cut_name('P00153', '877', 1203, 1220)
cut_name('P00327', '1431', 1834, 1841)
rel = next(x for x in d.t['relations'] if x['from_id'] == 'P00460' and x['to_id'] == 'P01948' and x['type'] == 'succeeded_by')
d._note('set_relation', 'P00460;P01948', 'start 1159 -> ∅ (across the gap after the Najahid end, V10)', W); rel['start'] = ''; d._touch('relations')
# V12: vocabulary left unused by closed regions (the Yap, Kedah, Mysore, Pereiaslav and East German terms); terms for open regions kept
for voc, tid in [('ethnic_groups', 'eth.yapese'), ('languages', 'lang.yapese'), ('religions', 'rel.yapese_animism'), ('places', 'place.gagil'),
                 ('places', 'place.bujang_valley'), ('places', 'place.keladi'), ('places', 'place.mysore'), ('places', 'place.pereiaslav'),
                 ('titles', 'title.chairman_of_sed'), ('titles', 'title.queen_huanghou')]:
    d.delete_term(voc, tid, reason='unused after the closed region\'s batches (V12, G10 close cleanup)', source=W)
# V29 (D3 a): checked pairs noted; validate.py skips a pair whose note says "V29: checked"
V29 = [('P00095-05', 'P00038-07', 'commandery-count estimate and the Cliopatria–Seshat median coincide'), ('P00096-04', 'P00094-05', 'Cliopatria polygon and commandery-count estimate coincide'),
       ('P00144-01', 'P00124-08', 'the same territory and the census of 2 CE, by design'), ('P00522-01', 'P00169-03', 'independent order-of-magnitude estimates'),
       ('P01362-03', 'P00165-05', 'the same mountain territory, independent estimates'), ('P01365-01', 'P00411-07', 'the same Cliopatria polygon (Dali), by design'),
       ('P01549-01', 'P00345-01', 'independent estimates that coincide'), ('P01842-02', 'P01825-02', 'independent order-of-magnitude estimates'),
       ('P01982-02', 'P01817-01', 'independent order-of-magnitude estimates')]
for a_, b_, why in V29:
    m = next(r for r in d.t['measures'] if r['scope_id'] == a_)
    d.set_measure(a_, note_en=m['note_en'] + f' V29: checked against {b_} ({why}).', note_zh=m['note_zh'] + f'V29：已与{b_}核对（{why}）。', source=m['area_source'] or W,
                  reason='identical figures checked (V29, S249 D3 a)')
# V35: phase boundaries aligned with the ruler rows that mark them, or marked by an event
def shift(pid, a_id, b_id, y, ne_a=None, ne_b=None):
    pa = next(p for p in d.t['phases'] if p['phase_id'] == a_id); pb = next(p for p in d.t['phases'] if p['phase_id'] == b_id)
    kw_a = {'end': y}; kw_b = {'start': y}
    for ne, pp, kw in ((ne_a, pa, kw_a), (ne_b, pb, kw_b)):
        if ne:
            assert ne[0][0] in pp['note_en'] and ne[1][0] in pp['note_zh'], (pp['phase_id'], ne)
            kw.update(note_en=pp['note_en'].replace(*ne[0]), note_zh=pp['note_zh'].replace(*ne[1]))
    d.set_phase(a_id, source=W, reason='boundary on the ruler row that marks it (V35)', **kw_a)
    d.set_phase(b_id, source=W, reason='boundary on the ruler row that marks it (V35)', **kw_b)
    for sid in (a_id, b_id):
        p = next(x for x in d.t['phases'] if x['phase_id'] == sid); m = next((r for r in d.t['measures'] if r['scope_id'] == sid), None)
        if m:
            for c in ('area_year', 'population_year'):
                assert int(p['start']) <= int(m[c]) <= d._end(p['end']), (sid, c, m[c])
shift('P00057', 'P00057-07', 'P00057-08', -697, (('until Manasseh\'s sole rule (687 BCE)', 'until Manasseh became co-regent (c. 697 BCE)'), ('至玛拿西独治（前687年）', '至玛拿西为共治王（约前697年）')),
      (('From Manasseh (687 BCE)', 'From Manasseh (co-regent c. 697, sole king c. 687 BCE)'), ('自玛拿西（前687年）', '自玛拿西（约前697年为共治王，约前687年独治）')))
shift('P01845', 'P01845-02', 'P01845-03', -750, None,
      (('From the end of Pygmalion\'s reign (785 BCE): a gap in the king list, Hiram II', 'From Ithobaal II (c. 750 BCE), after a gap in the king list from Pygmalion\'s death (785): Hiram II'),
       ('自皮格马利翁统治终（前785年）起：王表有缺，希兰二世', '自谒巴力二世（约前750年）起（皮格马利翁卒后（前785年）王表有缺）：希兰二世')))
shift('P01848', 'P01848-03', 'P01848-04', -738, None,
      (('From Shipitbaal II (c. 740 BCE)', 'From Shipitbaal II (attested 738 BCE)'), ('自希皮特巴阿尔二世（约前740年）', '自希皮特巴阿尔二世（前738年见于记载）')))
shift('P01861', 'P01861-01', 'P01861-02', -800, None,
      (('From Qarli (c. 815 BCE)', 'From Qarli (attested c. 800 BCE, after Kilamuwa, c. 815)'), ('自卡尔利（约前815年）', '自卡尔利（约前800年见于记载，继基拉穆瓦约前815年之后）')))
shift('P01861', 'P01861-02', 'P01861-03', -743,
      (('until his murder by a usurper (c. 745 BCE)', 'until his murder by a usurper (c. 745 BCE) and the usurpation'), ('至其为篡位者所弑（约前745年）', '至其为篡位者所弑（约前745年）及篡位时期')),
      (('From the usurpation (c. 745 BCE): Panamuwa II restored by Tiglath-Pileser III', 'From Panamuwa II\'s restoration by Tiglath-Pileser III (c. 743 BCE)'),
       ('自篡位（约前745年）起：提格拉-帕拉萨尔三世复立帕纳穆瓦二世', '自提格拉-帕拉萨尔三世复立帕纳穆瓦二世（约前743年）起')))
def rerate(sid):
    old = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    f = {k: old[k] for k in old if k not in ('scope_id', 'dur', 'area', 'pop', 'method', 'rubric_version', 'prompt_version', 'rated_on') and old[k] != ''}
    d.set_rating(sid, source=W, rubric_version=old['rubric_version'], prompt_version=old['prompt_version'], method=old['method'], rated_on=old['rated_on'], **f)
for sid in ('P00057-07', 'P00057-08', 'P01845-02', 'P01845-03', 'P01848-03', 'P01848-04', 'P01861-01', 'P01861-02', 'P01861-03'):
    rerate(sid)                                                  # duration follows the moved boundary (V15)
mark('E03814', 'P00651', PH_, 'affected')                         # Accession of Ivan III (1462): Pskov's governor imposed in the same year
EV_X = [ev('Novgorod\'s right to choose its prince (1196)', '诺夫哥罗德自择王公之权（1196年）', 'evt.reform', 1196, 1196, [('P00525', 'party', PH_)],
           'The princes of Rus\' recognised Novgorod\'s freedom to invite and dismiss its princes (1196), the basis of the republic\'s constitution.', '罗斯诸王公承认诺夫哥罗德自行延请与驱逐王公之自由（1196年），为共和国体制之基础。'),
        ev('Death of Andrey of Gorodets (1304)', '戈罗杰茨的安德烈之死（1304年）', 'evt.succession', 1304, 1304, [('P00525', 'affected', PH_), ('P00589', 'party', PH_)],
           'The grand prince of Vladimir died (27 July 1304); Mikhail of Tver won the Horde\'s patent for Vladimir against Yury of Moscow, opening the long Tver–Moscow contest.', '弗拉基米尔大公卒（1304年7月27日）；特维尔的米哈伊尔击败莫斯科的尤里取得金帐汗国之弗拉基米尔册封，开启特维尔与莫斯科之长期争夺。', start_month='7', start_day='27')]

# ------------------------------------------------------------------ 15. nominal years asserted (standards v1.44, V46); rulers inside spans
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
print('records:', XR, 'administrations:', AD, 'events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), EV_X)
