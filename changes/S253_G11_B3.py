"""S253 — S3-G11-B3: Italy and Sicily to 264 BCE (standards v1.58, R2 a; S250 screening). Re-dates and re-phases the Roman Kingdom
(P00068) from the Tarquins (D1 a), checks its ruler rows against enwiki "Roman Kingdom" and the king articles; adds Syracuse in three
as one span from Gelon to the Roman capture (D2 a) and, as the tests recommend, Sybaris (D3 a), Croton (D4 a), Rhegium under the Anaxilids (D5 a),
Taras (D6 a) and Italia, the confederation of the Social War (D8 a); records the Etruscan and Latin cities (`i4`, R2 a), the Samnite
League (`non_polity`, D7 a), Acragas under Theron and Gela under Hippocrates (`filter`); Pyrrhus' kingship of Epirus and Syracuse as a
personal union; dated attributes, per-phase measures, events, flags (none attested), administrations (W10), crosswalk (Cliopatria
v0.21, cloned 2026-11-20) and ratings (rubric v2.1).
PROPOSED 2026-11-20 (S253). Report notes/sessions/2026-11-20-S253-G11-B3.md. Template: changes/S252_G11_B2.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Roman Kingdom start: 'a' c. 616 BCE (Tarquinius Priscus; Rome an urban state from c. 625), the first four kings legendary and
     not entered (S49 rule 2; traditional (nominal) start 753) | 'b' 753 kept with all seven kings as disputed rows.
  D2 Syracuse: 'a' one span 485–212 (the Athens reading: a polis counted once it passes F3 keeps its span while independent; the lapses
     466–c. 440, 357–317 and 289–275 are phases) | 'b' only the periods with dependants: 485–466 and c. 440–357, with 317–212 a second
     polity (a lapse of 40 years, §3.3).
  D3 Sybaris (c. 600–510): 'a' added (F3: four peoples and 25 cities) | 'b' `filter`.
  D4 Croton (510–c. 450): 'a' added (F3: the Sybarite lands and the alliance coinage) | 'b' `filter`.
  D5 Rhegium under the Anaxilids (494–461): 'a' added (F3: Zancle–Messana held c. 489–461) | 'b' `filter`.
  D6 Taras (c. 380–272): 'a' added (F3: leader of the Italiote League with its seat at its colony Heraclea) | 'b' `filter`.
  D7 Samnite League: 'a' recorded `non_polity` (no standing common institutions; the toutos `i4`) | 'b' added c. 354–290, tier B.
  D8 Italia (91–88 BCE): 'a' added (proclaimed state, capital Corfinium, senate, consuls, coins; I3 met) | 'b' recorded `i3`.

Run from the repo root:  python changes/S253_G11_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S253')
DATE = '2026-11-20'
W = 'enwiki'
SE = 'reg.south_europe'
CLIO = 'cliopatria'
ROMK, ROM, REM, WRE, EPI = 'P00068', 'P00089', 'P00142', 'P00191', 'P02112'
LEG = [ROMK]
TAG = ('S3-G11-B3 (S253): ', 'S3-G11-B3（S253）：')

# ------------------------------------------------------------------ sources (2026-11-20)
BR_ROME, SCH_ROME, WH_SYR, HOW_TRI, LEI_SYR, GIA_SYB, OLY_SYB, CRO_COIN, EBS_MES, RE_ANAX, WH_TAR, LIV_TAR, HOW_SOC, ANS_ITA = (
    'britannica_rome_foundation', 'schultz_early_rome', 'worldhistory_syracuse', 'historyofwar_trinacie', 'leiden_syracusan_imperialism',
    'giangiulio_sybaris_serdaioi', 'olympia_sybaris_treaty', 'deamoneta_kroton_alliance', 'ebsco_messana', 're_anaxilaos', 'worldhistory_tarentum',
    'livius_tarentum', 'historyofwar_social_war', 'ans_first_italia')
for args in [
        (BR_ROME, 'Encyclopaedia Britannica, "ancient Rome: Rome\'s foundation myth" (read through a search extract, S253)', 'https://www.britannica.com/place/ancient-Rome/Romes-foundation-myth', DATE,
         'Roman historians knew the republic began about 500 BCE from their list of magistrates; by Greek genealogical reckoning they gave the seven kings about 250 years, which put the foundation in the mid-8th century; the 753/509 dates were accepted by the end of the republic.'),
        (SCH_ROME, 'C. E. Schultz, A. M. Ward, F. M. Heichelheim and C. A. Yeo, A History of the Roman People (7th ed., 2019), ch. 3 "Early Rome to 500 B.C.E." (Claremont Pressbooks; read through a search extract, S253)', 'https://pressbooks.claremont.edu/clas112pomonavalentine/?p=63', DATE,
         'By 625 BCE Rome had reached a significant level of urbanisation; the stories of the foundation and the regal period present many problems; Dionysius\' "biographies" of the supposed early kings Romulus and Numa.'),
        (WH_SYR, 'worldhistory.org (M. Cartwright), "Syracuse" (read through a search extract, S253)', 'https://www.worldhistory.org/Syracuse/', DATE,
         'Founded by Corinth (734 BCE); after Hieron\'s death democracy was restored at the cost of the territorial gains; wars with Athens (427–424, 415–413); under Dionysius I walls of 27 km and control of most of Sicily and parts of southern Italy.'),
        (HOW_TRI, 'historyofwar.org, "Siege of Trinacie, c. 440 BC" (on Diodorus 12.29–30; read through a search extract, S253)', 'https://www.historyofwar.org/articles/siege_trinacie.html', DATE,
         'By c. 440 BCE Syracuse had gained control of all the Sicel towns except Trinacie, which it then took: one of the final stages of the Greek conquest of the Sicels.'),
        (LEI_SYR, 'Leiden University student thesis, "Syracusan Imperialism (431–367 BC): An Analysis of Syracusan Foreign Policy in Sicily, South Italy, and Greece" (read through a search extract, S253)', 'https://studenttheses.universiteitleiden.nl/access/item%3A3186298/view', DATE,
         'Treats democratic Syracuse (431–405) and Dionysius I (405–367) as one imperial policy in Sicily and South Italy.'),
        (GIA_SYB, 'M. Giangiulio, "La philotēs tra Sibariti e Serdaioi (Meiggs–Lewis 10)", ZPE 93 (1992) 31–44 (read through a search extract, S253); with magnagraecia.nl, "Sybarite \'Empire\'"', 'https://www.uni-koeln.de/phil-fak/ifa/zpe/downloads/1992/093pdf/093031.pdf', DATE,
         'The bronze treaty from Olympia between "the Sybarites and their allies" and the Serdaioi (ML 10, Kunze 1961) shows a network of alliances under Sybaris; before 510 Sybaris ruled four peoples and held 25 cities subject (Strabo 6.1.13).'),
        (OLY_SYB, 'Antike Olympia in München 1972–2022 (Heidelberg: Propylaeum 2022), 166–171, cat. 2.77 "Vertrag von Sybaris" (read through a search extract, S253)', 'https://books.ub.uni-heidelberg.de/propylaeum/catalog/view/988/1683/98312', DATE,
         'The treaty of friendship between the Sybarites and their allies, found at Olympia in 1960, dates before the destruction of Sybaris by Croton (510/9 BCE, Diodorus).'),
        (CRO_COIN, 'Numismatica Ars Classica / Dea Moneta catalogue note on the Kroton–Sybaris "alliance" stater (HN Italy 2098), c. 500–400 BCE (read through a search extract, S253)', 'https://www.deamoneta.com/auctions/view/1137/75', DATE,
         'The "alliance" coinage of Croton may more accurately reflect Croton\'s dominance over neighbouring communities after it defeated Sybaris (c. 510).'),
        (EBS_MES, 'EBSCO Research Starters, "Messana"; lex.dk, "Anaxilaos" (read through search extracts, S253)', 'https://ebsco.com/research-starters/history/messana', DATE,
         'In 490/489 Anaxilas, tyrant of Rhegium from 494, had Zancle captured and renamed it Messene; tyrant of Zancle from 489; the Anaxilids were expelled in 461.'),
        (RE_ANAX, 'Pauly–Wissowa, RE "Anaxilaos 1" (de.wikisource); W. Smith, Dictionary of Greek and Roman Biography, "Anaxilaus" (Perseus) (read through search extracts, S253)', 'https://de.wikisource.org/wiki/RE:Anaxilaos_1', DATE,
         'Anaxilas overthrew the oligarchy of Rhegium and ruled 494–476 (Diodorus 11.48); Micythus guardian of his sons to 467; the sons deprived of power by the people (461).'),
        (WH_TAR, 'worldhistory.org (M. Cartwright), "Tarentum"; EBSCO Research Starters, "Taras" (read through search extracts, S253)', 'https://www.worldhistory.org/tarentum/', DATE,
         'Controlling a large area of Magna Graecia and heading the Italiote League; its colony Heraclea (433) became the seat of the league, dominated by Tarentum; Archytas\' rule in the early 4th century; Rome took the city in 272.'),
        (LIV_TAR, 'livius.org, "Tarentum" (read through a search extract, S253)', 'https://livius.org/articles/place/tarentum', DATE,
         'When Dionysius I captured Croton, the leader of the South-Italian league, Tarentum became the new leader; under Archytas the first city of Magna Graecia after Syracuse; democracy from 466.'),
        (HOW_SOC, 'historyofwar.org, "Italian Social war (91–88 BC)"; T. Mommsen, History of Rome IV ch. 7 (Elpenor) (read through search extracts, S253)', 'https://www.historyofwar.org/articles/wars_italian_social_war.html', DATE,
         'The allies made Corfinium their capital as Italia, chose two consuls (Poppaedius Silo, Papius Mutilus), twelve praetors and a senate of 500, and issued their own coinage.'),
        (ANS_ITA, 'L. Carbone (American Numismatic Society), "The First ITALIA on Coinage" (Pocket Change; read through a search extract, S253)', 'https://numismatics.org/pocketchange/italia/', DATE,
         'The name Italia and its Oscan form Viteliu appear on coins only during the Social War; the "morroni" of Corfinium, capital of the ephemeral Italic state; the rebellion lasted two more years after the Roman citizenship laws.')]:
    d.add_source(*args)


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
def SP(s, e, sp, ep, cert, src, en, zh):
    return {'start': str(s), 'end': str(e), 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': TAG[0] + en, 'note_zh': TAG[1] + zh}
def SP2(s, e, sp, ep, cert, src, en, zh):
    return {'start': str(s), 'end': str(e), 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': en + ' (' + TAG[0].strip() + ')', 'note_zh': zh + '（' + TAG[1].rstrip('：') + '）'}
def ST(pid, no, en, zh, src, cert='probable', sp='exact', ep='exact', **kw):
    d.set_span(pid, no, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + en, note_zh=TAG[1] + zh, **kw)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the English Wikipedia API, 2026-11-20)
R_API = 'coordinates and QID from the English Wikipedia API (S253)'
d.set_term('places', 'place.rome', lat='41.8933', lon='12.4828', wikidata='Q220', source=W, reason=R_API)
for pid_, en, zh, nen, nzh, men, mzh, cc, lat, lon, q in [
        ('place.syracuse', 'Syracuse', '叙拉古', 'Corinthian colony (733 BCE) on Ortygia and the mainland; seat of the Deinomenids, the Dionysii, Agathocles and Hiero II', '科林斯殖民城（前733年），据奥提伽岛及对岸；狄诺墨涅斯家族、狄奥尼修斯父子、阿加托克利斯与希耶罗二世之都', 'Syracuse', '锡拉库萨', 'ITA', '37.0692', '15.2875', 'Q13670'),
        ('place.sybaris', 'Sybaris', '锡巴里斯', 'Achaean colony on the Gulf of Taranto (c. 720 BCE), destroyed by Croton (510 BCE)', '塔兰托湾之亚该亚殖民城（约前720年），前510年为克罗顿所毁', 'Sibari', '锡巴里', 'ITA', '39.7167', '16.4939', 'Q220583'),
        ('place.croton', 'Croton', '克罗顿', 'Achaean colony (c. 710 BCE); Pythagoras\' school; leader of the Achaean cities after 510 BCE', '亚该亚殖民城（约前710年）；毕达哥拉斯学派所在；前510年后为亚该亚诸城之首', 'Crotone', '克罗托内', 'ITA', '39.0833', '17.1167', 'Q6681'),
        ('place.rhegium', 'Rhegium', '利基翁', 'Chalcidian colony on the Strait of Messina; seat of Anaxilas', '墨西拿海峡之卡尔基斯殖民城；阿纳克西拉斯之都', 'Reggio Calabria', '雷焦卡拉布里亚', 'ITA', '38.1114', '15.6619', 'Q8471'),
        ('place.taras', 'Taras', '塔拉斯', 'Spartan colony (706 BCE), Latin Tarentum; leader of the Italiote League in the 4th century BCE', '斯巴达殖民城（前706年），拉丁名塔伦图姆；前4世纪为意大利希腊人同盟之首', 'Taranto', '塔兰托', 'ITA', '40.4711', '17.2431', 'Q13498'),
        ('place.corfinium', 'Corfinium', '科菲尼乌姆', 'Town of the Paeligni, renamed Italia as the capital of the allies in the Social War (90–89 BCE)', '佩利尼人之城，同盟战争中更名意大利亚为同盟诸邦之都（前90—前89年）', 'Corfinio', '科尔菲尼奥', 'ITA', '42.1174', '13.8352', 'Q2428630')]:
    d.add_term('places', id=pid_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=q, source=W)
d.add_term('languages', id='lang.oscan', en='Oscan', zh='奥斯坎语', parent='lang.italic',
           note_en='The Sabellic language of the Samnites and their neighbours, written in its own alphabet, Greek and Latin letters; the language of the Italian coins of the Social War',
           note_zh='萨莫奈人及其邻族之萨贝利语，以本族字母、希腊与拉丁字母书写；同盟战争意大利钱币所用之语言', level='language', iso639_3='osc', glottocode='osca1245', source=W)
d.add_term('religions', id='rel.italic_polytheism', en='Italic religion', zh='古意大利宗教', parent='rel.ancient_mediterranean',
           note_en='The cults of the Oscan and Umbrian peoples (Mamers, Jupiter, Hercules; the sanctuary of Pietrabbondante)', note_zh='奥斯坎与翁布里亚诸族之祭祀（马梅尔斯、朱庇特、赫拉克勒斯；彼得拉邦丹泰圣所）',
           level='tradition', source=W)
KING, TYR, BAS, STR, REG, CONS = 'title.king', 'title.tyrant', 'title.basileus', 'title.strategos', 'title.regent', 'title.consul'
MON, HOS, EFF, RGT = 'monarch', 'head_of_state', 'effective_ruler', 'regent'
C, PR, DI = 'certain', 'probable', 'disputed'

# ------------------------------------------------------------------ 1. adds (tests in the report, §3; D2–D6, D8 a)
NEWP = []
def ADD(fields, spans, phases, src, why):
    f = {'qualifier_en': '', 'qualifier_zh': '', 'lineage_id': '', 'region_id': SE, 'present_day_codes': 'ITA', 'founder_en': '', 'founder_zh': ''}
    f.update(fields)
    pid = d.add_polity(fields=f, spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
    NEWP.append(pid)
    return pid

# ---- Syracuse (screening C015; D2 a)
W_SYR = W + ';' + WH_SYR + ';' + LEI_SYR + ';' + HOW_TRI
SYR = ADD({'name_en': 'Syracuse', 'name_zh': '叙拉古', 'qualifier_en': 'ancient city-state', 'qualifier_zh': '古代城邦', 'evidence_tier': 'A', 'founder_en': 'Gelon', 'founder_zh': '盖隆'},
          [SP(-485, -212, 'exact', 'exact', 'certain', W_SYR, (
              'S250 C015; D2 a. Greek poleis count by F3 alone (I6, v1.33). Syracuse passes from 485 BCE, when Gelon, tyrant of Gela, took it at the call of its exiled '
              'landowners, made it his seat and, with his brother Hiero I, held Gela, Kamarina, Leontini, Catana (refounded as Aetna) and Naxos, beat Carthage at Himera '
              '(480) and the Etruscans at Cumae (474). It held dependants again from c. 440, when the democracy subdued the Sicel towns (Diodorus 12.29–30), annexed '
              'Leontini (422) and defeated Athens (415–413); Dionysius I and II ruled most of Greek Sicily with Rhegium, Croton and Adriatic colonies (405–357); Agathocles '
              'made the Greek cities east of the Halycus subject (313), invaded Africa and took the title of king (304); Hiero II, general from 275 and king from about 269, '
              'ruled south-eastern Sicily to Tauromenium as Rome\'s ally by the treaty of 263. D2 a (the Athens reading: a polis counted once it passes F3 keeps one span '
              'while it stays independent, as Athens 683–322): the lapses without dependants (466–c. 440 after the Deinomenids; 357–317, when the Dionysian empire broke '
              'up and Timoleon freed the cities as autonomous allies; 289–275) are phases, not gaps. Pyrrhus was accepted as king in 278–276 (§3.2; a personal union with '
              'Epirus). Ends 212: after Hieronymus\' alliance with Carthage Marcellus took the city. Under D2 b only the periods with dependants count, and 317–212 becomes '
              'a second polity (a lapse of 40 years, §3.3).'), (
              'S250 C015；D2 a。希腊城邦仅以F3计（I6，v1.33）。叙拉古自前485年起达标：其年杰拉僭主盖隆应叙拉古流亡地主之召取之，以之为都，并与其弟希耶罗一世据有杰拉、卡马里纳、'
              '伦蒂尼、卡塔尼亚（重建为埃特纳）与纳克索斯，于希梅拉败迦太基（前480年），于库迈败伊特鲁里亚人（前474年）。约前440年起复有属地：民主政体征服西凯尔诸城'
              '（狄奥多罗斯12.29—30），并伦蒂尼（前422年），挫败雅典（前415—前413年）；狄奥尼修斯一世与二世统治希腊西西里大部，连同利基翁、克罗顿与亚得里亚海殖民地（前405—前357年）；'
              '阿加托克利斯使哈利库斯河以东希腊诸城臣服（前313年），入侵阿非利加并称王（前304年）；希耶罗二世自前275年为将军、约前269年称王，依前263年条约为罗马盟友，统治西西里东南至陶罗米尼乌姆。'
              'D2 a（雅典之读法：城邦一经达到F3，在保持独立期间即为一段，如雅典前683—前322年）：无属地之中落期（狄诺墨涅斯家族之后前466—约前440年；前357—前317年，狄奥尼修斯帝国瓦解，'
              '提摩勒昂使诸城成为自治盟邦；前289—前275年）作阶段，不作中断。前278—前276年皮洛士被奉为王（§3.2；与伊庇鲁斯为君合国）。前212年终：希耶罗尼穆斯与迦太基结盟后马塞卢斯攻陷该城。'
              '依D2 b仅计有属地之时期，前317—前212年另为一政权（中落40年，§3.3）。'))],
          [P(-485, -466, 'Deinomenid tyranny', '狄诺墨涅斯家族僭主统治',
             'From Gelon\'s seizure of Syracuse (485): the resettlement of Kamarina, Gela and Megara, Himera (480), Hiero I, Aetna and Cumae (474), Pindar and Aeschylus at court, until Thrasybulus\' expulsion (466).',
             '自盖隆取叙拉古（前485年）起：迁徙卡马里纳、杰拉与墨伽拉之民，希梅拉之役（前480年），希耶罗一世，建埃特纳与库迈之役（前474年），品达与埃斯库罗斯在宫廷，至色拉西布洛斯被逐（前466年）止。'),
           P(-466, -405, 'Second democracy', '第二次民主',
             'From Thrasybulus\' expulsion (466): the subject cities freed, the war with Ducetius, the conquest of the Sicel towns (c. 440), Leontini annexed (422), the Athenian expedition defeated (415–413), Diocles\' laws, the Carthaginian invasion (409–405), until Dionysius took power (405).',
             '自色拉西布洛斯被逐（前466年）起：属邦获释，与杜凯提乌斯之战，征服西凯尔诸城（约前440年），并伦蒂尼（前422年），挫败雅典远征（前415—前413年），狄奥克莱斯之法，迦太基入侵（前409—前405年），至狄奥尼修斯掌权（前405年）止。'),
           P(-405, -367, 'Reign of Dionysius I', '狄奥尼修斯一世统治时期',
             'From Dionysius\' election as general with full powers (405): the fortress of Ortygia and the walls of Epipolae, the catapult (399), the wars with Carthage, the Elleporus (389) and Rhegium (387), the Adriatic colonies, until his death (367).',
             '自狄奥尼修斯当选全权将军（前405年）起：奥提伽要塞与埃皮波莱城墙，发明投石机（前399年），与迦太基之战，埃勒波鲁斯之役（前389年）与利基翁（前387年），亚得里亚海殖民地，至其卒（前367年）止。'),
           P(-367, -357, 'Dionysius II', '狄奥尼修斯二世',
             'From Dionysius II\'s accession (367): Plato\'s visits, the exile of Dion, peace with Carthage, until Dion took the city (357).',
             '自狄奥尼修斯二世即位（前367年）起：柏拉图之访，放逐狄翁，与迦太基媾和，至狄翁取城（前357年）止。'),
           P(-357, -344, 'Dion and the tyrants', '狄翁与诸僭主',
             'From Dion\'s seizure of the city (357): his murder (354), Callippus, the sons of Dionysius I, Dionysius II\'s return (346), Hicetas of Leontini and the Carthaginians in the harbour, until Timoleon\'s arrival (344).',
             '自狄翁取城（前357年）起：其遇刺（前354年），卡利普斯，狄奥尼修斯一世诸子，狄奥尼修斯二世复位（前346年），伦蒂尼之希克塔斯与港中之迦太基人，至提摩勒昂抵达（前344年）止。'),
           P(-344, -317, 'Timoleon and the Six Hundred', '提摩勒昂与六百人',
             'From Timoleon\'s arrival (344): Dionysius II\'s surrender, the Crimissus (339) and the treaty of 338, new settlers, the tyrants expelled from the other cities, the oligarchy of the Six Hundred, until Agathocles\' coup (317).',
             '自提摩勒昂抵达（前344年）起：狄奥尼修斯二世投降，克里米苏斯河之役（前339年）与前338年条约，新移民，逐他城僭主，六百人寡头，至阿加托克利斯政变（前317年）止。'),
           P(-317, -289, 'Reign of Agathocles', '阿加托克利斯统治时期',
             'From Agathocles\' coup and election (317): the treaty of 313, the African expedition (310–307), the royal title (304), Corcyra and Croton, until his death (289).',
             '自阿加托克利斯政变并当选（前317年）起：前313年条约，阿非利加远征（前310—前307年），称王（前304年），据科西拉与克罗顿，至其卒（前289年）止。'),
           P(-289, -275, 'Hicetas and Pyrrhus', '希克塔斯与皮洛士',
             'From Agathocles\' death (289): the Mamertines at Messana, Hicetas\' wars with Phintias and Carthage, Thoenon and Sosistratus, Pyrrhus king of Sicily (278–276), until Hiero was elected general (275).',
             '自阿加托克利斯之死（前289年）起：马麦丁人据墨西拿，希克塔斯与菲恩提亚斯及迦太基之战，托埃农与索西斯特拉图斯，皮洛士为西西里王（前278—前276年），至希耶罗当选将军（前275年）止。'),
           P(-275, -214, 'Reign of Hiero II', '希耶罗二世统治时期',
             'From Hiero\'s election as general (275): the victory over the Mamertines and the royal title, the treaty with Rome (263), the grain law (lex Hieronica), Archimedes, Gelon II as co-king, Hieronymus\' alliance with Carthage, until his murder (214).',
             '自希耶罗当选将军（前275年）起：击败马麦丁人并称王，与罗马之条约（前263年），谷物法（希耶罗法），阿基米德，格隆二世共治，希耶罗尼穆斯与迦太基结盟，至其遇刺（前214年）止。'),
           P(-214, -212, 'Restored democracy and the Roman siege', '恢复民主与罗马之围',
             'From Hieronymus\' murder (214): the restored republic under the generals Hippocrates and Epicydes, Marcellus\' siege and Archimedes\' engines, until the fall of the city (212).',
             '自希耶罗尼穆斯遇刺（前214年）起：将军希波克拉底与埃皮库德斯治下之恢复共和国，马塞卢斯之围与阿基米德之器械，至城陷（前212年）止。',
             short=('a change of government type at Hieronymus\' murder and the end of the polity (Ph2)', '希耶罗尼穆斯遇刺时之政体改变与政权终结（Ph2）'))],
          W_SYR, 'Syracuse 485–212 BCE (D2 a)')

# ---- Sybaris (screening C011; D3 a)
W_SYB = W + ';' + GIA_SYB + ';' + OLY_SYB
SYB = ADD({'name_en': 'Sybaris', 'name_zh': '锡巴里斯', 'evidence_tier': 'B'},
          [SP(-600, -510, 'circa', 'exact', 'disputed', W_SYB, (
              'S250 C011; D3 a. Greek poleis count by F3 alone (I6): the Achaean colony of the Gulf of Taranto (c. 720 BCE) ruled four peoples and held 25 cities subject '
              '(Strabo 6.1.13), with colonies across the peninsula at Poseidonia (c. 600), Laus and Scidrus; the bronze treaty from Olympia between "the Sybarites and their '
              'allies" and the Serdaioi (Meiggs–Lewis 10) shows the alliance system it led. Dated from Poseidonia\'s foundation (c. 600), when its rule across the peninsula '
              'is first attested. Contemporary records (the treaty, coins from c. 530) fall in the second half, so tier B. Ends 510: under the demagogue or tyrant Telys it '
              'attacked Croton, which destroyed it. Under D3 b recorded `filter`.'), (
              'S250 C011；D3 a。希腊城邦仅以F3计（I6）：塔兰托湾之亚该亚殖民城（约前720年）统治四族，臣属二十五城（斯特拉波6.1.13），横跨半岛殖民于波塞冬尼亚（约前600年）、'
              '劳斯与斯基德罗斯；奥林匹亚所出“锡巴里斯人及其盟邦”与塞尔达约伊人之青铜条约（梅格斯—刘易斯10）显示其所领之同盟体系。自波塞冬尼亚建城（约前600年）起算，'
              '其横跨半岛之统治始见于此时。同时代记载（条约、约前530年起之钱币）在后半段，故为B级。前510年终：于民众领袖或僭主忒吕斯治下进攻克罗顿，为其所毁。依D3 b录为`filter`。'))],
          [P(-600, -510, 'Sybarite hegemony', '锡巴里斯之霸权',
             'From the colonies across the peninsula (c. 600): the four peoples and 25 subject cities, the destruction of Siris with Croton and Metapontum (c. 550), the treaty with the Serdaioi, the first coins (c. 530), until Croton destroyed the city (510).',
             '自横跨半岛殖民（约前600年）起：四族与二十五属城，与克罗顿及梅塔蓬图姆共灭西里斯（约前550年），与塞尔达约伊人之条约，首批钱币（约前530年），至克罗顿毁城（前510年）止。')],
          W_SYB, 'Sybaris c. 600–510 BCE (D3 a)')

# ---- Croton (screening C011; D4 a)
W_CRO = W + ';' + CRO_COIN
CRO = ADD({'name_en': 'Croton', 'name_zh': '克罗顿', 'evidence_tier': 'A'},
          [SP(-510, -450, 'exact', 'circa', 'probable', W_CRO, (
              'S250 C011; D4 a. Greek poleis count by F3 alone (I6): after destroying Sybaris (510 BCE) Croton, ruled by its council of a thousand under Pythagorean '
              'influence, took over the Sybarite lands and led the Achaean cities; its "alliance" coins with Sybaris, Temesa, Pandosia and others (c. 510–460) reflect its '
              'dominance over neighbouring communities, and it founded Terina (480–470). Ends c. 450: the risings against the Pythagoreans (Cylon) broke its government '
              'and its hold on the other cities; it later led the Italiote League (c. 430–379) as first among allies. Under D4 b recorded `filter`.'), (
              'S250 C011；D4 a。希腊城邦仅以F3计（I6）：克罗顿毁锡巴里斯（前510年）后，在毕达哥拉斯学派影响下之千人议事会治理下，取锡巴里斯之地并领导亚该亚诸城；'
              '其与锡巴里斯、忒梅萨、潘多西亚等之“同盟”钱币（约前510—前460年）反映其对邻近诸邦之支配，并建特里纳（前480—前470年）。约前450年终：反毕达哥拉斯派之乱（库隆）'
              '摧毁其政府及对他城之控制；其后作为盟邦之首领导意大利希腊人同盟（约前430—前379年）。依D4 b录为`filter`。'))],
          [P(-510, -450, 'Crotoniate hegemony', '克罗顿之霸权',
             'From the destruction of Sybaris (510): the Sybarite lands and the alliance coinage, Phayllus\' ship at Salamis (480), Terina founded, until the risings against the Pythagoreans (c. 450).',
             '自毁锡巴里斯（前510年）起：锡巴里斯之地与同盟钱币，法宇洛斯之船参加萨拉米斯海战（前480年），建特里纳，至反毕达哥拉斯派之乱（约前450年）止。')],
          W_CRO, 'Croton 510–c. 450 BCE (D4 a)')

# ---- Rhegium under the Anaxilids (screening C014; D5 a)
W_RHE = W + ';' + EBS_MES + ';' + RE_ANAX
RHE = ADD({'name_en': 'Rhegium', 'name_zh': '利基翁', 'qualifier_en': 'Anaxilid tyranny', 'qualifier_zh': '阿纳克西拉斯家族僭主政权', 'evidence_tier': 'A',
           'founder_en': 'Anaxilas', 'founder_zh': '阿纳克西拉斯'},
          [SP(-494, -461, 'exact', 'exact', 'probable', W_RHE, (
              'S250 C014; D5 a. Greek poleis count by F3 alone (I6): Anaxilas, of Messenian descent, overthrew the oligarchy of Rhegium (by 494 BCE), prompted the Samian '
              'refugees to seize Zancle (494) and then took it himself (c. 489), renaming it Messene after his settlers: Rhegium held the city across the strait for about '
              '28 years, with the coins of both cities struck for him. Allied to Terillus of Himera and Carthage (480), he was checked by Hiero I at Locri. After his death '
              '(476) Micythus governed both cities as guardian of his sons and founded Pyxus (471); the sons ruled from 467. Ends 461: a popular rising in Rhegium and '
              'Messana expelled them. Rhegium before and after is below the filter. Under D5 b recorded `filter`.'), (
              'S250 C014；D5 a。希腊城邦仅以F3计（I6）：美塞尼亚后裔阿纳克西拉斯推翻利基翁之寡头（前494年以前），唆使萨摩斯流亡者夺赞克勒（前494年），旋自取之（约前489年），'
              '以其移民之故更名美塞涅：利基翁据有海峡对岸之城约28年，两城钱币皆为其铸造。其与希梅拉之忒里洛斯及迦太基结盟（前480年），于洛克里受阻于希耶罗一世。其卒（前476年）后'
              '米库托斯以其诸子监护人身份治理两城，并建皮克苏斯（前471年）；诸子自前467年亲政。前461年终：利基翁与墨西拿民众起事逐之。此前此后之利基翁未达筛选。依D5 b录为`filter`。'))],
          [P(-494, -476, 'Reign of Anaxilas', '阿纳克西拉斯统治时期',
             'From Anaxilas\' tyranny and the Samian seizure of Zancle (494): Zancle taken and renamed Messene (c. 489), the alliance with Terillus and Carthage (480), the Olympic mule-cart victory on the coins, until his death (476).',
             '自阿纳克西拉斯僭主统治与萨摩斯人夺赞克勒（前494年）起：取赞克勒并更名美塞涅（约前489年），与忒里洛斯及迦太基结盟（前480年），钱币上之奥林匹亚骡车竞技之胜，至其卒（前476年）止。'),
           P(-476, -461, 'Micythus and the sons of Anaxilas', '米库托斯与阿纳克西拉斯诸子',
             'From Anaxilas\' death (476): Micythus\' guardianship and Pyxus (471), the defeat by the Iapygians with Taras (473), the sons\' rule from 467, until the popular rising (461).',
             '自阿纳克西拉斯之死（前476年）起：米库托斯之监护与皮克苏斯（前471年），与塔拉斯同败于伊阿皮吉亚人（前473年），诸子自前467年亲政，至民众起事（前461年）止。')],
          W_RHE, 'Rhegium under the Anaxilids 494–461 BCE (D5 a)')

# ---- Taras (screening C018; D6 a)
W_TAR = W + ';' + WH_TAR + ';' + LIV_TAR
TAR = ADD({'name_en': 'Taras', 'name_zh': '塔拉斯', 'evidence_tier': 'A'},
          [SP(-380, -272, 'circa', 'exact', 'probable', W_TAR, (
              'S250 C018; D6 a. Greek poleis count by F3 alone (I6): when Dionysius I took Croton, Taras (Latin Tarentum), a democracy since its defeat by the Iapygians '
              '(473/466 BCE), took over the leadership of the Italiote League and held it for more than a century, with the league\'s seat and festival at its colony '
              'Heraclea (433): "controlling a large area of Magna Graecia and heading the Italiote League" (worldhistory). Archytas was elected strategos seven years in a row. '
              'The league itself, an alliance under a hegemon, is not a polity (I5 v1.12; the Peloponnesian League reading). From 343 Taras fought the Lucanians and '
              'Messapians with condottieri it hired (Archidamus III, Alexander of Epirus, Cleonymus) and in 282 began the war with Rome, calling in Pyrrhus (280–275), '
              'whose garrison stayed in the citadel. Ends 272: Milo surrendered the citadel and the city became a Roman ally with a garrison. Under D6 b recorded `filter`.'), (
              'S250 C018；D6 a。希腊城邦仅以F3计（I6）：狄奥尼修斯一世取克罗顿后，自败于伊阿皮吉亚人（前473/466年）即行民主之塔拉斯（拉丁名塔伦图姆）接掌意大利希腊人同盟之领导，'
              '历百余年，同盟之会所与节庆设于其殖民城赫拉克利亚（前433年）：“控制大希腊之大片地区并领导意大利希腊人同盟”（worldhistory）。阿尔库塔斯连续七年当选将军。'
              '同盟本身为霸主领导之联盟，非政权（I5 v1.12；伯罗奔尼撒同盟之读法）。前343年起塔拉斯雇佣统帅（阿希达穆斯三世、伊庇鲁斯之亚历山大、克莱奥尼穆斯）抗卢卡尼亚人与梅萨皮亚人，'
              '前282年与罗马开战，迎皮洛士（前280—前275年），其驻军留守卫城。前272年终：米洛交出卫城，该城成为驻有罗马守军之盟邦。依D6 b录为`filter`。'))],
          [P(-380, -343, 'Archytas and the Italiote League', '阿尔库塔斯与意大利希腊人同盟',
             'From the leadership of the Italiote League after the fall of Croton (c. 380): the league at Heraclea, Archytas\' seven generalships and undefeated campaigns, Plato\'s visit (361), until Archidamus III was called in (343).',
             '自克罗顿陷落后领导意大利希腊人同盟（约前380年）起：赫拉克利亚之同盟，阿尔库塔斯七任将军且未尝败绩，柏拉图之访（前361年），至迎阿希达穆斯三世（前343年）止。'),
           P(-343, -282, 'Condottieri against the Lucanians and Messapians', '雇佣统帅抗卢卡尼亚人与梅萨皮亚人',
             'From Archidamus III\'s arrival (343): his death at Manduria (338), Alexander of Epirus (334–331), Cleonymus of Sparta (303), the treaty limiting Roman ships, until the Roman fleet entered the gulf (282).',
             '自阿希达穆斯三世抵达（前343年）起：其战死于曼杜里亚（前338年），伊庇鲁斯之亚历山大（前334—前331年），斯巴达之克莱奥尼穆斯（前303年），限制罗马船只之条约，至罗马舰队驶入海湾（前282年）止。'),
           P(-282, -272, 'War with Rome', '与罗马之战',
             'From the attack on the Roman fleet (282): Pyrrhus\' campaigns from Taras (280–275), his garrison in the citadel, until Milo surrendered it to Rome (272).',
             '自攻击罗马舰队（前282年）起：皮洛士自塔拉斯出兵（前280—前275年），其驻军据卫城，至米洛交卫城于罗马（前272年）止。')],
          W_TAR, 'Taras c. 380–272 BCE (D6 a)')

# ---- Italia, the confederation of the Social War (screening C035; D8 a)
W_ITA = W + ';' + HOW_SOC + ';' + ANS_ITA
ITA = ADD({'name_en': 'Italia', 'name_zh': '意大利亚', 'qualifier_en': 'Social War confederation', 'qualifier_zh': '同盟战争之联盟', 'evidence_tier': 'A',
           'founder_en': 'Quintus Poppaedius Silo', 'founder_zh': '昆图斯·波派狄乌斯·西洛'},
          [SP(-91, -88, 'exact', 'exact', 'probable', W_ITA, (
              'S250 C035; D8 a. After the murder of Drusus (91 BCE) the Marsi, Paeligni, Vestini, Marrucini, Picentes, Frentani, Samnites, Hirpini and Lucanians rose '
              'at Asculum and proclaimed a state of their own: Corfinium, renamed Italia, was given a forum and a senate house; a senate of 500 chose two consuls '
              '(Quintus Poppaedius Silo for the Marsic group, Gaius Papius Mutilus for the Samnite group) and twelve praetors, granted its citizenship to every community '
              'in arms and struck silver coins with ITALIA and Oscan VITELIU. It held central and southern Apennine Italy with its own armies for more than two years '
              '(I3; I3 does not ask for recognition, S184 R8 a). Corfinium fell in 89 and the seat moved to Bovianum and Aesernia. Ends 88: Silo fell and the last '
              'rebels were reduced; the Samnite holdouts settled with Cinna (87, noted). Under D8 b recorded `i3`.'), (
              'S250 C035；D8 a。德鲁苏斯遇刺（前91年）后，马尔西人、佩利尼人、维斯蒂尼人、马鲁奇尼人、皮森特人、弗伦塔尼人、萨莫奈人、希尔皮尼人与卢卡尼亚人于阿斯库路姆起事，'
              '建立自身之国家：科菲尼乌姆更名意大利亚，设广场与元老院；五百人元老院选出两名执政官（马尔西一路之昆图斯·波派狄乌斯·西洛，萨莫奈一路之盖乌斯·帕皮乌斯·穆提卢斯）'
              '与十二名裁判官，授其公民权于所有举兵之社群，并铸刻有ITALIA与奥斯坎文VITELIU之银币。其以自身军队据有亚平宁中南部意大利逾两年（I3；I3不要求承认，S184 R8 a）。'
              '前89年科菲尼乌姆陷落，政府迁至博维亚努姆与埃塞尔尼亚。前88年终：西洛战死，残余起事者被平定；萨莫奈残部与秦纳议和（前87年，附记）。依D8 b录为`i3`。'))],
          [P(-91, -88, 'Italian confederation of the Social War', '同盟战争之意大利联盟',
             'From the rising at Asculum (91): the senate and consuls at Corfinium, the victories of 90 over Rutilius Lupus and in Campania, the loss of Corfinium (89) and Asculum, until Silo\'s death (88).',
             '自阿斯库路姆起事（前91年）起：科菲尼乌姆之元老院与执政官，前90年胜鲁提利乌斯·卢普斯及于坎帕尼亚之胜，失科菲尼乌姆（前89年）与阿斯库路姆，至西洛战死（前88年）止。',
             short=('the whole polity (a single phase, Ph5)', '政权之全部（单一阶段，Ph5）'))],
          W_ITA, 'Italia, the confederation of the Social War, 91–88 BCE (D8 a)')

# ------------------------------------------------------------------ 2. legacy polity: fields and span (D1 a)
W_ROMK = W + ';' + BR_ROME + ';' + SCH_ROME
d.set_polity(ROMK, source=W_ROMK, enwiki='Roman Kingdom', wikidata='Q201038', founder_en='Lucius Tarquinius Priscus', founder_zh='卢基乌斯·塔克文·普里斯库斯')
ST(ROMK, 1, (
    'D1 a. Rome under kings, dated from Lucius Tarquinius Priscus (traditional accession 616 BCE), when Rome had become an urban state: the Forum drained and paved and the '
    'Comitium laid out (Schultz et al. date its urbanisation by 625), and the Lapis Niger inscribed with the word rex (c. 570–550). The kings were elected by the curiate assembly '
    'on the nomination of an interrex (§3.2: the Etruscan-born Tarquins entered by election, not conquest). No records of the regal period survive and Livy\'s dates are '
    'a later construction (seven reigns spread over 244 years by genealogical reckoning, Britannica); Romulus, Numa Pompilius, Tullus Hostilius and Ancus Marcius are '
    'legendary and not entered (S49 rule 2, as the kings of Athens). Traditional (nominal) start: 753 BCE (Varro\'s date for Romulus\' foundation of the city). '
    'Evidence tier B (I4 v1.24): no contemporary written record of the kings; the Lapis Niger names a rex without a name. Ends 509: the expulsion of Tarquinius '
    'Superbus and the first consuls (the Roman Republic, P00089). Under D1 b the start stays 753 with all seven kings as disputed rows.'), (
    'D1 a。王政之罗马，自卢基乌斯·塔克文·普里斯库斯（传统即位年前616年）起算，其时罗马已成城市国家：广场排水并铺砌，辟公民会场（舒尔茨等定其城市化于前625年以前），'
    '黑石铭文刻有rex（王）一词（约前570—前550年）。国王由临时摄政提名、库里亚大会选举（§3.2：出身伊特鲁里亚之塔克文家族经选举而非征服入主）。王政时期无记录传世，'
    '李维之纪年乃后人推算（以谱系法将七王分配于244年，不列颠百科）；罗慕路斯、努马·庞皮利乌斯、图卢斯·霍斯提利乌斯与安库斯·马尔基乌斯属传说而不录（S49规则2，同雅典诸王）。'
    '传统（名义）起始：前753年（瓦罗所定罗慕路斯建城之年）。证据等级B（I4 v1.24）：诸王无同时代文字记录；黑石铭文载rex而无名。前509年终：逐塔克文·苏佩布斯并选首任执政官'
    '（罗马共和国，P00089）。依D1 b起始仍作前753年，七王皆为存疑行。'), W_ROMK, cert='disputed', sp='circa', ep='exact', start=-616)

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words)
PH = {}
PH[ROMK] = d.rephase(ROMK, [
    P(-616, -535, 'Tarquinius Priscus and Servius Tullius', '塔克文·普里斯库斯与塞尔维乌斯·图利乌斯',
      'From Tarquinius Priscus\' election (616): the draining of the Forum and the Cloaca, the Capitoline temple begun, Servius Tullius\' census, classes and tribes, the temple of Diana on the Aventine, until Servius\' murder (535).',
      '自塔克文·普里斯库斯当选（前616年）起：广场排水与大下水道，始建卡皮托利山神庙，塞尔维乌斯·图利乌斯之人口普查、等级与部落，阿文丁山之狄安娜神庙，至塞尔维乌斯遇害（前535年）止。'),
    P(-535, -509, 'Reign of Tarquinius Superbus', '塔克文·苏佩布斯统治时期',
      'From Tarquinius Superbus\' seizure of the throne (535): Rome\'s leadership of the Latins, the capture of Gabii, the Capitoline temple, until his expulsion (509).',
      '自塔克文·苏佩布斯夺位（前535年）起：罗马领导拉丁人，取加比伊，卡皮托利山神庙，至其被逐（前509年）止。')], source=W_ROMK)

# ------------------------------------------------------------------ 4. RULERS (every legacy row against enwiki "Roman Kingdom" and the king articles; a source on every row)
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
        ep = 'exact' if e != '' else 'unknown'
    if s == '':
        sp = 'unknown'
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp,
             end_precision=ep, is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED and rid in LEG_RIDS and row(rid)['polity_id'] == pid, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)

# ---- Roman Kingdom (D1 a): the four legendary kings deleted, the three Tarquinian-era kings checked
for rid, en in [('R001273', 'Romulus'), ('R001274', 'Numa Pompilius'), ('R001275', 'Tullus Hostilius'), ('R001276', 'Ancus Marcius')]:
    assert row(rid)['name_en'] == en
    d.delete_ruler(rid, reason=f'D1 a: {en} is a legendary king (enwiki "the legendary … king of Rome"; the regal chronology a later genealogical construction, Britannica); '
                                'S49 rule 2 (rulers known only from legend are not entered); named in the span note', source=W_ROMK)
LR = ('enwiki "Roman Kingdom" and the king\'s article (Livy\'s chronology)', '英文维基“罗马王国”及该王条目（李维纪年）')
R(ROMK, 'R001277', 'Lucius Tarquinius Priscus', None, -616, -579, KING, MON, cert=DI, sp='circa', ep='circa', src=W_ROMK, lst=LR, alt_en='Tarquin the Elder', alt_zh='老塔克文',
  x_en='Etruscan-born immigrant elected king; murdered by the sons of Ancus Marcius; his reign of 38 years is the traditional figure', x_zh='出身伊特鲁里亚之移民，当选为王；为安库斯·马尔基乌斯诸子所杀；在位三十八年为传统之数')
R(ROMK, 'R001278', 'Servius Tullius', None, -578, -535, KING, MON, cert=DI, sp='circa', ep='circa', src=W_ROMK, lst=LR,
  x_en='enwiki 578–535; identified by Claudius with the Etruscan Mastarna (François Tomb); census, classes and centuriate assembly attributed to him', x_zh='英文维基作前578—前535年；克劳狄乌斯以之为伊特鲁里亚人马斯塔尔纳（弗朗索瓦墓）；人口普查、等级与百人团大会归之于其')
R(ROMK, 'R001279', 'Lucius Tarquinius Superbus', None, -535, -509, KING, MON, cert=PR, sp='circa', src=W_ROMK, lst=LR, alt_en='Tarquin the Proud', alt_zh='骄傲者塔克文',
  x_en='seized the throne by murdering Servius; expelled in 509, died at Cumae in 495', x_zh='弑塞尔维乌斯而夺位；前509年被逐，前495年卒于库迈')

# ---- Syracuse: enwiki "List of tyrants of Syracuse" with the tyrants' articles, worldhistory and the Leiden thesis
LS = ('enwiki "List of tyrants of Syracuse"', '英文维基“叙拉古僭主列表”')
def S_(en, zh, s, e, cert, title=TYR, role=MON, sp='exact', ep='exact', xe='', xz='', alt=('', '')):
    R(SYR, None, en, zh, s, e, title, role, cert=cert, sp=sp, ep=ep, x_en=xe, x_zh=xz, src=W_SYR, lst=LS, alt_en=alt[0], alt_zh=alt[1])
S_('Gelon', '盖隆', -485, -478, C, xe='tyrant of Gela from 491; took Syracuse in 485 and left Gela to Hiero; victor at Himera (480); Pindar calls the Deinomenids kings', xz='自前491年为杰拉僭主；前485年取叙拉古，以杰拉付希耶罗；希梅拉之役胜者（前480年）；品达称狄诺墨涅斯家族为王', alt=('Gelo', '格隆'))
S_('Hiero I', '希耶罗一世', -478, -467, C, xe='victor at Cumae (474); patron of Pindar, Bacchylides and Aeschylus; died 467 (the list gives 466)', xz='库迈之役胜者（前474年）；品达、巴库利德斯与埃斯库罗斯之赞助人；卒于前467年（列表作前466年）')
S_('Thrasybulus', '色拉西布洛斯', -467, -466, PR, xe='expelled after less than a year (the list gives 466–465)', xz='在位不足一年即被逐（列表作前466—前465年）')
S_('Dionysius I', '狄奥尼修斯一世', -405, -367, C, xe='elected general with full powers (405); styled archon of Sicily in Athenian decrees', xz='当选全权将军（前405年）；雅典法令称之为西西里执政官', alt=('Dionysius the Elder', '老狄奥尼修斯'))
S_('Dionysius II', '狄奥尼修斯二世', -367, -357, C, xe='first reign; lost the city to Dion (357; the list gives 356) but held Ortygia to 355 and Locri to 346', xz='第一次在位；前357年失城于狄翁（列表作前356年），然据奥提伽至前355年、洛克里至前346年', alt=('Dionysius the Younger', '小狄奥尼修斯'))
S_('Dion', '狄翁', -357, -354, C, xe='brother-in-law of Dionysius I and pupil of Plato; ruled as general with full powers; murdered by Callippus (the list gives 357–355)', xz='狄奥尼修斯一世之内弟，柏拉图之弟子；以全权将军身份统治；为卡利普斯所杀（列表作前357—前355年）')
S_('Callippus', '卡利普斯', -354, -353, PR, xe='Athenian, Dion\'s murderer; expelled by Hipparinus', xz='雅典人，杀狄翁者；为希帕里努斯所逐')
S_('Hipparinus', '希帕里努斯', -353, -350, PR, ep='circa', xe='son of Dionysius I; murdered when drunk', xz='狄奥尼修斯一世之子；醉中遇害')
S_('Nysaeus', '尼塞奥斯', -350, -346, PR, sp='circa', xe='son of Dionysius I; expelled by Dionysius II', xz='狄奥尼修斯一世之子；为狄奥尼修斯二世所逐')
S_('Dionysius II', '狄奥尼修斯二世', -346, -344, C, xe='second reign from Ortygia; surrendered to Timoleon and retired to Corinth', xz='第二次在位，据奥提伽；向提摩勒昂投降，退居科林斯', alt=('Dionysius the Younger', '小狄奥尼修斯'))
S_('Timoleon', '提摩勒昂', -344, -337, C, title=STR, role=HOS, xe='Corinthian general sent at the Syracusans\' request; restored the democracy and retired (the list gives 345–337)', xz='应叙拉古人之请而来之科林斯将军；恢复民主后引退（列表作前345—前337年）')
S_('Agathocles', '阿加托克利斯', -317, -289, C, xe='elected general with full powers (317); took the title basileus in 304; restored the democracy on his deathbed', xz='当选全权将军（前317年）；前304年称王（巴西琉斯）；临终恢复民主')
S_('Hicetas', '希克塔斯', -289, -280, PR, sp='circa', ep='circa', xe='the coins suggest a short democracy after Agathocles (289–287?); defeated by Carthage and expelled', xz='钱币显示阿加托克利斯之后或有短暂民主（前289—前287年？）；为迦太基所败而被逐')
S_('Thoenon', '托埃农', -279, -278, PR, xe='held Ortygia against Sosistratus until both handed the city to Pyrrhus', xz='据奥提伽与索西斯特拉图斯相持，至二人同将该城交予皮洛士', alt=('Thinion', '提尼翁'))
S_('Sosistratus', '索西斯特拉图斯', -279, -278, PR, xe='held the rest of the city against Thoenon', xz='据城之其余部分与托埃农相持')
S_('Pyrrhus', '皮洛士', -278, -276, C, title=BAS, xe='king of Epirus (P02112), called in by the Syracusans and accepted as king of Sicily (§3.2; personal union)', xz='伊庇鲁斯国王（P02112），应叙拉古人之召并被奉为西西里王（§3.2；君合国）')
S_('Hiero II', '希耶罗二世', -275, -215, C, title=BAS, xe='elected general (275); king after his victory over the Mamertines (c. 269; 265 in enwiki); ally of Rome from 263', xz='当选将军（前275年）；击败马麦丁人后称王（约前269年；英文维基作前265年）；前263年起为罗马盟友')
S_('Gelon II', '格隆二世', '', -216, PR, title=BAS, xe='co-king with his father Hiero II; died before him (216)', xz='与其父希耶罗二世共治；先其父而卒（前216年）', alt=('Gelo', '格隆'))
S_('Hieronymus', '希耶罗尼穆斯', -215, -214, C, title=BAS, xe='grandson of Hiero II; allied with Hannibal; murdered at Leontini', xz='希耶罗二世之孙；与汉尼拔结盟；于伦蒂尼遇刺')
S_('Hippocrates', '希波克拉底', -214, -212, PR, title=STR, role=HOS, xe='elected general with his brother Epicydes; led the defence against Marcellus', xz='与其弟埃皮库德斯同当选将军；领导抵御马塞卢斯')
S_('Epicydes', '埃皮库德斯', -214, -212, PR, title=STR, role=HOS, xe='Hannibal\'s envoy, elected general; fled to Acragas when the city fell', xz='汉尼拔之使者，当选将军；城陷时逃往阿克拉加斯')

# ---- Rhegium
LRH = ('enwiki "Anaxilas", "Micythus", "Leophron"', '英文维基“阿纳克西拉斯”“米库托斯”“勒奥弗隆”')
R(RHE, None, 'Anaxilas', '阿纳克西拉斯', -494, -476, TYR, MON, cert=C, src=W_RHE, lst=LRH, alt_en='Anaxilaus', alt_zh='阿纳克西拉奥斯',
  x_en='tyrant of Rhegium 494–476 (Diodorus 11.48) and of Zancle–Messana from c. 489', x_zh='前494—前476年为利基翁僭主（狄奥多罗斯11.48），约前489年起兼为赞克勒—墨西拿僭主')
R(RHE, None, 'Micythus', '米库托斯', -476, -467, REG, RGT, cert=PR, src=W_RHE, lst=LRH,
  x_en='a former slave of Anaxilas, guardian of his sons, ruling both cities; founded Pyxus (471); retired to Tegea when Hiero I backed the sons', x_zh='阿纳克西拉斯之旧奴，为其诸子之监护人，治理两城；建皮克苏斯（前471年）；希耶罗一世支持诸子后退居泰耶阿')
R(RHE, None, 'Leophron', '勒奥弗隆', -467, -461, TYR, MON, cert=PR, src=W_RHE, lst=LRH,
  x_en='elder son of Anaxilas, ruling with his brother; expelled by a popular rising in both cities', x_zh='阿纳克西拉斯之长子，与其弟共治；两城民众起事逐之')

# ---- Italia
LIT = ('enwiki "Social War (91–87 BC)", "Quintus Poppaedius Silo", "Gaius Papius Mutilus"', '英文维基“同盟战争（前91—前87年）”“昆图斯·波派狄乌斯·西洛”“盖乌斯·帕皮乌斯·穆提卢斯”')
R(ITA, None, 'Quintus Poppaedius Silo', '昆图斯·波派狄乌斯·西洛', -90, -88, CONS, HOS, cert=C, src=W_ITA, lst=LIT,
  x_en='Marsian leader, consul of the Italians for the northern (Marsic) group; killed in battle against Mamercus Aemilius (88)', x_zh='马尔西领袖，意大利人北路（马尔西一路）执政官；前88年战死于对马墨库斯·埃米利乌斯之役')
R(ITA, None, 'Gaius Papius Mutilus', '盖乌斯·帕皮乌斯·穆提卢斯', -90, -88, CONS, HOS, cert=C, src=W_ITA, lst=LIT,
  x_en='Samnite leader, consul of the Italians for the southern group; on the coins with the Oscan title embratur; wounded 89, died 80', x_zh='萨莫奈领袖，意大利人南路执政官；钱币上冠奥斯坎称号embratur（统帅）；前89年负伤，前80年卒')

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, nen='', nzh='', cert='probable', src=W, primary=None):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else int(sps[-1]['end'])
    pieces = [(max(lo, int(x['start'])), min(hi, int(x['end']))) for x in sps if max(lo, int(x['start'])) <= min(hi, int(x['end']))]
    longest = max(pieces, key=lambda p: p[1] - p[0])
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    has_primary = any(r['polity_id'] == pid and r['attribute'] == attr and r['is_primary'] == T for r in d.t['polity_attributes'])
    pr = primary if primary is not None else (F if has_primary else T)
    for p in pieces:
        d.add_attribute(pid, attr, val, role, start=p[0], end=p[1], is_primary=pr if p == longest else F, source=src, **kw)
GT, REL, LANG, ETH, CAP, OFF = 'government_type', 'religion', 'language', 'ethnic_group', 'capital', 'official'
GRK, AGR, GRR = 'eth.greek', 'lang.ancient_greek', 'rel.ancient_greek_polytheism'
RSRC = {ROMK: W_ROMK, SYR: W_SYR, SYB: W_SYB, CRO: W_CRO, RHE: W_RHE, TAR: W_TAR, ITA: W_ITA}
for pid, (en, zh, len_, lzh, ren, rzh) in {
        SYR: ('Dorian Greeks of Corinthian descent, with enfranchised mercenaries; Sicels as subjects', '科林斯后裔之多利斯希腊人，并入籍之雇佣兵；西凯尔人为属民', 'Doric Greek (Syracusan)', '多利斯希腊语（叙拉古方言）', 'The cults of the Greek gods (Zeus Olympios, Athena, Apollo; Demeter and Kore of the Deinomenids)', '希腊诸神之祭祀（奥林匹亚宙斯、雅典娜、阿波罗；狄诺墨涅斯家族之德墨忒尔与科瑞）'),
        SYB: ('Achaean Greeks with enfranchised Oenotrians', '亚该亚希腊人与入籍之奥伊诺特利亚人', 'Achaean Doric Greek', '亚该亚多利斯希腊语', 'The cults of the Greek gods (Athena on the Timpone della Motta)', '希腊诸神之祭祀（廷波内·德拉·莫塔之雅典娜）'),
        CRO: ('Achaean Greeks', '亚该亚希腊人', 'Achaean Doric Greek', '亚该亚多利斯希腊语', 'The cults of the Greek gods (Hera Lacinia); Pythagorean brotherhoods', '希腊诸神之祭祀（拉基尼亚之赫拉）；毕达哥拉斯派团体'),
        RHE: ('Chalcidian Greeks and Messenian settlers', '卡尔基斯希腊人与美塞尼亚移民', 'Ionic (Chalcidian) Greek', '伊奥尼亚（卡尔基斯）希腊语', 'The cults of the Greek gods (Apollo Archegetes)', '希腊诸神之祭祀（始祖阿波罗）'),
        TAR: ('Laconian Greeks', '拉科尼亚希腊人', 'Laconian Doric Greek', '拉科尼亚多利斯希腊语', 'The cults of the Greek gods (Poseidon and the hero Taras)', '希腊诸神之祭祀（波塞冬与英雄塔拉斯）')}.items():
    A(pid, ETH, GRK, 'ruling', N_, N_, en, zh, cert='certain', src=RSRC[pid])
    A(pid, LANG, AGR, OFF, N_, N_, len_, lzh, cert='certain', src=RSRC[pid])
    A(pid, REL, GRR, OFF, N_, N_, ren, rzh, cert='certain', src=RSRC[pid])
A(ROMK, ETH, 'eth.latin', 'ruling', N_, N_, 'Latins, with Sabine and Etruscan elements; Etruscan-born kings', '拉丁人，兼有萨宾与伊特鲁里亚成分；国王出身伊特鲁里亚', cert='certain', src=W_ROMK)
A(ROMK, LANG, 'lang.latin', OFF, N_, N_, 'Old Latin (the Lapis Niger and the Duenos inscription); Etruscan at court and in trade', '古拉丁语（黑石铭文与杜埃诺斯铭文）；宫廷与贸易兼用伊特鲁里亚语', cert='certain', src=W_ROMK)
A(ROMK, REL, 'rel.roman_polytheism', OFF, N_, N_, 'Roman religion with the king as chief augur; the Capitoline triad', '罗马宗教，国王为首席占卜官；卡皮托利三神', cert='certain', src=W_ROMK)
A(ITA, ETH, 'eth.italic', 'ruling', N_, N_, 'The Italic allies: Marsi, Paeligni, Vestini, Marrucini, Picentes, Frentani, Samnites, Hirpini and Lucanians', '意大利同盟诸族：马尔西、佩利尼、维斯蒂尼、马鲁奇尼、皮森特、弗伦塔尼、萨莫奈、希尔皮尼与卢卡尼亚人', cert='certain', src=W_ITA)
A(ITA, LANG, 'lang.oscan', OFF, N_, N_, 'Oscan in the southern group (VITELIU on the coins)', '南路用奥斯坎语（钱币刻VITELIU）', cert='certain', src=W_ITA)
A(ITA, LANG, 'lang.latin', OFF, N_, N_, 'Latin in the northern group (ITALIA on the coins)', '北路用拉丁语（钱币刻ITALIA）', cert='certain', src=W_ITA, primary=F)
A(ITA, REL, 'rel.italic_polytheism', OFF, N_, N_, 'Italic cults (the bull of Italy goring the Roman wolf on the coins)', '古意大利宗教（钱币上意大利之公牛抵罗马之狼）', cert='probable', src=W_ITA)
# capitals
A(ROMK, CAP, 'place.rome', 'seat', N_, N_, 'Rome', '罗马', cert='certain', src=W_ROMK)
A(SYR, CAP, 'place.syracuse', 'seat', N_, N_, 'Syracuse (Ortygia and Achradina)', '叙拉古（奥提伽与阿克拉迪纳）', cert='certain', src=W_SYR)
A(SYB, CAP, 'place.sybaris', 'seat', N_, N_, 'Sybaris on the Crathis', '克拉提斯河畔之锡巴里斯', cert='certain', src=W_SYB)
A(CRO, CAP, 'place.croton', 'seat', N_, N_, 'Croton', '克罗顿', cert='certain', src=W_CRO)
A(RHE, CAP, 'place.rhegium', 'seat', N_, N_, 'Rhegium (Messana the second city)', '利基翁（墨西拿为第二城）', cert='certain', src=W_RHE)
A(TAR, CAP, 'place.taras', 'seat', N_, N_, 'Taras', '塔拉斯', cert='certain', src=W_TAR)
A(ITA, CAP, 'place.corfinium', 'seat', -91, -89, 'Corfinium, renamed Italia; the seat moved to Bovianum and Aesernia after its fall (89)', '科菲尼乌姆，更名意大利亚；其陷落（前89年）后政府迁至博维亚努姆与埃塞尔尼亚', cert='certain', src=W_ITA)
# government types (V24: changes only at phase starts)
A(ROMK, GT, 'gov.mon', '', N_, N_, 'Elective kingship: the king nominated by an interrex and elected by the curiate assembly, with the senate as council', '选举王权：国王由临时摄政提名、库里亚大会选举，元老院为咨议', cert='probable', src=W_ROMK)
for s, e, v, en, zh in [(-485, -466, 'gov.personalist', 'Tyranny of the Deinomenids over the assembly and council', '狄诺墨涅斯家族凌驾于公民大会与议事会之僭主统治'),
                        (-466, -405, 'gov.rep', 'Democracy with an assembly and elected generals (how far democratic in the Athenian sense is debated); Diocles\' laws (412)', '设公民大会与民选将军之民主（其民主程度能否比于雅典有争议）；狄奥克莱斯之法（前412年）'),
                        (-405, -357, 'gov.personalist', 'Tyranny of the Dionysii as generals with full powers, the assembly kept', '狄奥尼修斯父子以全权将军之名行僭主统治，保留公民大会'),
                        (-357, -344, 'gov.personalist', 'Rival tyrants and generals with full powers (Dion, Callippus, the sons of Dionysius I)', '对立之僭主与全权将军（狄翁、卡利普斯、狄奥尼修斯一世诸子）'),
                        (-344, -317, 'gov.rep', 'Timoleon\'s democracy under the amphipolos of Zeus; later the oligarchy of the Six Hundred', '提摩勒昂所立以宙斯司祭为首之民主；其后为六百人寡头'),
                        (-317, -275, 'gov.personalist', 'Agathocles as general with full powers, king from 304; Hicetas\' tyranny; Pyrrhus as invited king (278–276)', '阿加托克利斯任全权将军，前304年起称王；希克塔斯之僭主统治；皮洛士为受邀之王（前278—前276年）'),
                        (-275, -214, 'gov.mon', 'Hiero II\'s kingship within the laws, acknowledging the assemblies (enwiki)', '希耶罗二世依法而治之王权，承认公民大会（英文维基）'),
                        (-214, -212, 'gov.rep', 'Restored republic under elected generals', '民选将军治下之恢复共和国')]:
    A(SYR, GT, v, '', s, e, en, zh, cert='probable', src=W_SYR, primary=T if (s, e) == (-275, -214) else F)
A(SYB, GT, 'gov.rep.oligarchic', '', N_, N_, 'Oligarchy; overthrown by the demagogue Telys (510)', '寡头政体；为民众领袖忒吕斯所推翻（前510年）', cert='probable', src=W_SYB)
A(CRO, GT, 'gov.rep.oligarchic', '', N_, N_, 'Oligarchy of the council of a thousand under Pythagorean influence', '毕达哥拉斯学派影响下之千人议事会寡头政体', cert='probable', src=W_CRO)
A(RHE, GT, 'gov.personalist', '', N_, N_, 'Tyranny of Anaxilas and his house over Rhegium and Messana', '阿纳克西拉斯家族对利基翁与墨西拿之僭主统治', cert='certain', src=W_RHE)
A(TAR, GT, 'gov.rep', '', N_, N_, 'Moderate democracy with an assembly and annually elected strategoi', '设公民大会与年选将军之温和民主', cert='probable', src=W_TAR)
A(ITA, GT, 'gov.rep', '', N_, N_, 'Federal republic modelled on Rome: a senate of 500, two consuls and twelve praetors', '仿罗马之联邦共和国：五百人元老院、两名执政官与十二名裁判官', cert='certain', src=W_ITA)

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
G = dict(am='gis', ac='probable', asrc=CLIO)
MEAS = {
    ROMK: [M(0.6, -560, 'the ager Romanus before the conquests of Tarquinius Superbus', '塔克文·苏佩布斯征服以前之罗马领土', 0.025, -560, 'the city and its territory', '城市及其领土', asrc=W_ROMK, psrc=W_ROMK),
           M(0.859, -510, 'Cliopatria "Roman Kingdom" 700–481 BCE; about 780–822 km² in the modern estimates (Beloch, Cornell)', 'Cliopatria“Roman Kingdom”前700—前481年；今人估计约780—822平方公里（贝洛赫、康奈尔）', 0.035, -510, 'Cornell: perhaps as high as 35,000', '康奈尔：或高达三万五千', **G)],
    SYR: [M(12, -475, 'Syracuse with Gela, Kamarina, Leontini, Catana–Aetna and Naxos', '叙拉古连同杰拉、卡马里纳、伦蒂尼、卡塔尼亚—埃特纳与纳克索斯', 0.5, -475, 'eastern Greek Sicily', '西西里东部希腊人地区', asrc=W_SYR, psrc=W_SYR),
          M(6, -420, 'Syracuse, its chora, Leontini and the subject Sicel towns (from c. 440; its own chora alone before)', '叙拉古、其本土、伦蒂尼及臣属之西凯尔诸城（约前440年起；此前仅其本土）', 0.3, -420, 'Syracuse and its subjects', '叙拉古及属民', asrc=W_SYR, psrc=W_SYR),
          M(22, -385, 'Sicily east of the Halycus with Rhegium, Croton and the Adriatic posts', '哈利库斯河以东之西西里，连同利基翁、克罗顿与亚得里亚海据点', 1.0, -385, 'the Dionysian empire', '狄奥尼修斯帝国', asrc=W_SYR, psrc=W_SYR),
          M(18, -362, 'the Dionysian empire without the Italian conquests given up by Dionysius II', '狄奥尼修斯帝国，去除狄奥尼修斯二世放弃之意大利征服地', 0.8, -362, 'the Dionysian empire', '狄奥尼修斯帝国', asrc=W_SYR, psrc=W_SYR),
          M(4, -350, 'Syracuse and its chora, the other cities under their own tyrants', '叙拉古及其本土，他城各由其僭主统治', 0.15, -350, 'the depopulated city', '人口锐减之城', asrc=W_SYR, psrc=W_SYR),
          M(5.5, -330, 'Syracuse and its chora with new settlers; the other cities autonomous allies', '叙拉古及其本土与新移民；他城为自治盟邦', 0.2, -330, 'Syracuse with Timoleon\'s settlers', '叙拉古连同提摩勒昂之移民', asrc=W_SYR, psrc=W_SYR),
          M(15, -305, 'Greek Sicily east of the Halycus under Agathocles (Africa not counted)', '阿加托克利斯治下哈利库斯河以东之希腊西西里（阿非利加不计）', 0.7, -305, 'Greek Sicily', '希腊西西里', asrc=W_SYR, psrc=W_SYR),
          M(5, -283, 'Syracuse and its chora with a few dependent towns', '叙拉古及其本土，连同少数附属城镇', 0.25, -283, 'Syracuse', '叙拉古', asrc=W_SYR, psrc=W_SYR),
          M(4.43, -265, 'Cliopatria "Greek Colonies" 271–257 BCE, the Sicilian piece (Hiero\'s kingdom to Tauromenium)', 'Cliopatria“Greek Colonies”前271—前257年之西西里部分（希耶罗至陶罗米尼乌姆之王国）', 0.3, -265, 'Hiero\'s kingdom', '希耶罗之王国', **G),
          M(2.85, -213, 'Cliopatria "Greek Colonies" 256–226 BCE, the Sicilian piece; the polygon then smaller than Hiero\'s treaty lands', 'Cliopatria“Greek Colonies”前256—前226年之西西里部分；其多边形小于希耶罗条约所定之地', 0.25, -213, 'the besieged city and its territory', '被围之城及其领土', **G)],
    SYB: [M(10, -550, 'the plain of Sybaris and the four peoples and 25 cities across to the Tyrrhenian coast', '锡巴里斯平原及横至第勒尼安海岸之四族二十五城', 0.3, -550, 'ancient figures of 100,000–300,000 for the city are exaggerated', '古人所称该城十万至三十万人之数系夸大', asrc=W_SYB, psrc=W_SYB)],
    CRO: [M(8, -480, 'Croton with the Sybarite lands, Temesa and Terina', '克罗顿连同锡巴里斯之地、忒梅萨与特里纳', 0.2, -480, 'enwiki 50,000–80,000 for the city about 500, with the subject territory', '英文维基称约前500年该城五万至八万人，另加属地', asrc=W_CRO, psrc=W_CRO)],
    RHE: [M(1.5, -485, 'the chora of Rhegium with Zancle–Messana', '利基翁本土连同赞克勒—墨西拿', 0.07, -485, 'the two cities', '两城', asrc=W_RHE, psrc=W_RHE),
          M(1.7, -470, 'the two cities with Pyxus', '两城连同皮克苏斯', 0.075, -470, 'the two cities', '两城', asrc=W_RHE, psrc=W_RHE)],
    TAR: [M(4, -360, 'the Tarentine chora with Heraclea', '塔拉斯本土连同赫拉克利亚', 0.2, -360, 'Taras and Heraclea', '塔拉斯与赫拉克利亚', asrc=W_TAR, psrc=W_TAR),
          M(4.5, -310, 'the chora, Heraclea and the Messapian frontier', '本土、赫拉克利亚与梅萨皮亚边地', 0.22, -310, 'Taras and Heraclea', '塔拉斯与赫拉克利亚', asrc=W_TAR, psrc=W_TAR),
          M(4.2, -278, 'the chora and Heraclea at war with Rome', '与罗马交战时之本土与赫拉克利亚', 0.21, -278, 'Taras and Heraclea', '塔拉斯与赫拉克利亚', asrc=W_TAR, psrc=W_TAR)],
    ITA: [M(36.1, -90, 'Cliopatria "Italian City-States" 91–88 BCE', 'Cliopatria“Italian City-States”前91—前88年', 1.5, -90, 'the insurgent peoples of the central and southern Apennines', '亚平宁中南部之起事诸族', psrc=W_ITA, **G)]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
for pid in NEWP + LEG:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)
OURS = {sid for pid in NEWP + LEG for sid, _, _ in ph_rows(pid)}
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] not in OURS and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (independent rough estimates that coincide).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（独立之粗略估计恰巧相同）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. relations and the personal union
d.add_relation(SYB, CRO, 'merged_into', start=-510, certainty='probable', source=W_SYB, note_en='Croton destroyed Sybaris and took over its lands', note_zh='克罗顿毁锡巴里斯并取其地')
d.add_relation(SYR, ROM, 'merged_into', start=-212, certainty='certain', source=W_SYR, note_en='Marcellus took Syracuse; its kingdom joined the province of Sicily', note_zh='马塞卢斯攻陷叙拉古；其王国并入西西里行省')
d.add_relation(SYR, ROM, 'vassal_of', start=-263, end=-215, certainty='disputed', source=W_SYR, note_en='Hiero II ruled as Rome\'s ally by the treaty of 263, keeping his own army, fleet and diplomacy (I2 limits, not T1)', note_zh='希耶罗二世依前263年条约为罗马盟友，保有自身之陆军、舰队与外交（属I2之限制，非T1）')
d.add_relation(TAR, ROM, 'merged_into', start=-272, certainty='certain', source=W_TAR, note_en='Taras surrendered and became a Roman ally with a garrison', note_zh='塔拉斯投降，成为驻有罗马守军之盟邦')
d.add_relation(ITA, ROM, 'merged_into', start=-88, certainty='certain', source=W_ITA, note_en='The insurgent communities were reduced or received Roman citizenship', note_zh='起事诸社群或被平定，或获罗马公民权')
UN = d.add_union('Pyrrhus\' kingship of Epirus and Syracuse', '皮洛士兼领伊庇鲁斯与叙拉古',
                 [(EPI, -278, -276), (SYR, -278, -276)], source=W + ';' + W_SYR,
                 note_en='Called in by the Syracusans against Carthage (278 BCE), Pyrrhus was accepted as king (hegemon and king of Sicily) while he remained king of Epirus; he left Sicily in 276 (§3.2: a king by invitation).',
                 note_zh='皮洛士应叙拉古人之召抗迦太基（前278年），被奉为王（西西里之盟主与王），同时仍为伊庇鲁斯国王；前276年离开西西里（§3.2：受邀为王）。')

# ------------------------------------------------------------------ 8. events (§4a): starts, ends and phase boundaries; existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def mark(eid, pid, marks, role='party'):
    rows = [x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid]
    if rows:
        if rows[0]['marks'] != marks:
            d._note('set_event_polity', f'{eid};{pid}', f'marks {rows[0]["marks"] or "∅"} -> {marks}', W)
            rows[0]['marks'] = marks; d._touch('event_polities')
    else:
        d.link_event(eid, pid, role, marks, source=W)
PH_, ST_, EN_ = 'phase', 'start', 'end'
mark('E04660', SYR, '')          # the Pyrrhic War: Pyrrhus in Sicily (278–276) inside the phase 289–275
mark('E04660', TAR, '')
EVS = [
    ('Accession of Tarquinius Priscus', '塔克文·普里斯库斯即位', 'evt.succession', -616, -616, [(ROMK, 'party', ST_)],
     'After the death of Ancus Marcius the Etruscan-born Lucius Tarquinius was elected king by the curiate assembly (traditional date 616 BCE).', '安库斯·马尔基乌斯死后，出身伊特鲁里亚之卢基乌斯·塔克文为库里亚大会选为国王（传统年代前616年）。', {'source': W_ROMK, 'certainty': 'disputed', 'start_precision': 'circa', 'end_precision': 'circa'}),
    ('Tarquinius Superbus seizes the throne', '塔克文·苏佩布斯夺位', 'evt.coup', -535, -535, [(ROMK, 'party', PH_)],
     'Lucius Tarquinius and Tullia had Servius Tullius murdered and Tarquinius took the throne without election (traditional date 535 BCE).', '卢基乌斯·塔克文与图利娅谋杀塞尔维乌斯·图利乌斯，塔克文未经选举而即位（传统年代前535年）。', {'source': W_ROMK, 'certainty': 'disputed', 'start_precision': 'circa', 'end_precision': 'circa'}),
    ('Overthrow of the Roman monarchy', '罗马王政之覆灭', 'evt.revolution', -509, -509, [(ROMK, 'party', EN_), (ROM, 'party', ST_)],
     'After the rape of Lucretia, Lucius Junius Brutus and Collatinus led the expulsion of Tarquinius Superbus; two annual consuls replaced the king (509 BCE).', '鲁克蕾蒂娅受辱后，卢基乌斯·尤尼乌斯·布鲁图斯与科拉提努斯领导驱逐塔克文·苏佩布斯；两名年任执政官取代国王（前509年）。', {'source': W_ROMK, 'certainty': 'probable'}),
    ('Gelon takes Syracuse', '盖隆取叙拉古', 'evt.coup', -485, -485, [(SYR, 'party', ST_)],
     'Called in by the exiled landowners (gamoroi), Gelon, tyrant of Gela, took Syracuse, made it his capital and left Gela to his brother Hiero (485 BCE).', '杰拉僭主盖隆应流亡之地主（加摩罗伊）之召取叙拉古，以之为都，以杰拉付其弟希耶罗（前485年）。', {'source': W_SYR}),
    ('Battle of Himera (480 BC)', '希梅拉之役（前480年）', 'evt.battle', -480, -480, [(SYR, 'party', ''), (RHE, 'affected', '')],
     'Gelon and Theron of Acragas destroyed the Carthaginian army of Hamilcar, called in by Terillus of Himera and Anaxilas of Rhegium (480 BCE).', '盖隆与阿克拉加斯之塞隆歼灭应希梅拉之忒里洛斯与利基翁之阿纳克西拉斯所召之迦太基哈米尔卡之军（前480年）。', {'source': W_SYR}),
    ('Battle of Cumae (474 BC)', '库迈之役（前474年）', 'evt.battle', -474, -474, [(SYR, 'party', '')],
     'Hiero I\'s fleet defeated the Etruscans off Cumae; he dedicated captured helmets at Olympia ("Hiero son of Deinomenes and the Syracusans").', '希耶罗一世之舰队于库迈外海击败伊特鲁里亚人；其以所获头盔献于奥林匹亚（“狄诺墨涅斯之子希耶罗与叙拉古人”）。', {'source': W_SYR}),
    ('Fall of the Deinomenids', '狄诺墨涅斯家族之覆灭', 'evt.revolution', -466, -466, [(SYR, 'party', PH_)],
     'The Syracusans expelled Thrasybulus; the cities ruled by the Deinomenids regained their freedom and Syracuse became a democracy (466 BCE).', '叙拉古人逐色拉西布洛斯；狄诺墨涅斯家族所统之诸城复得自由，叙拉古行民主（前466年）。', {'source': W_SYR}),
    ('Syracusan conquest of the Sicels', '叙拉古征服西凯尔人', 'evt.war', -440, -439, [(SYR, 'party', '')],
     'After Ducetius\' death Syracuse took Trinacie, the last free Sicel town, raised the tribute of the subject Sicels, built 100 triremes and doubled its cavalry (Diodorus 12.29–30).', '杜凯提乌斯死后，叙拉古取最后一座自由之西凯尔城特里纳基亚，增臣属西凯尔人之贡赋，造三列桨战船百艘，骑兵倍增（狄奥多罗斯12.29—30）。', {'source': W_SYR + ';' + HOW_TRI, 'certainty': 'probable', 'start_precision': 'circa', 'end_precision': 'circa'}),
    ('Sicilian Expedition', '西西里远征', 'evt.war', -415, -413, [(SYR, 'party', '')],
     'Athens besieged Syracuse; with Spartan help under Gylippus the Syracusans destroyed the Athenian fleet and army at the Assinarus (413 BCE).', '雅典围攻叙拉古；叙拉古人在斯巴达人古利波斯之助下于阿西纳鲁斯河歼灭雅典之舰队与陆军（前413年）。', {'source': W_SYR}),
    ('Dionysius I takes power at Syracuse', '狄奥尼修斯一世于叙拉古掌权', 'evt.coup', -405, -405, [(SYR, 'party', PH_)],
     'During the Carthaginian invasion Dionysius was elected general with full powers and made himself tyrant; his peace with Himilco left the west to Carthage (405 BCE).', '迦太基入侵期间狄奥尼修斯当选全权将军并自立为僭主；其与希米尔科之和约以西部归迦太基（前405年）。', {'source': W_SYR}),
    ('Accession of Dionysius II', '狄奥尼修斯二世即位', 'evt.succession', -367, -367, [(SYR, 'party', PH_)],
     'Dionysius I died and his son Dionysius II succeeded, with Dion as adviser (367 BCE).', '狄奥尼修斯一世卒，其子狄奥尼修斯二世继位，狄翁为辅（前367年）。', {'source': W_SYR}),
    ('Dion takes Syracuse', '狄翁取叙拉古', 'evt.coup', -357, -357, [(SYR, 'party', PH_)],
     'Dion landed with mercenaries and took Syracuse while Dionysius II was in Italy; the Dionysian empire broke up (357 BCE).', '狄翁率雇佣兵登陆，趁狄奥尼修斯二世在意大利时取叙拉古；狄奥尼修斯帝国瓦解（前357年）。', {'source': W_SYR}),
    ('Timoleon\'s expedition to Sicily', '提摩勒昂远征西西里', 'evt.war', -344, -338, [(SYR, 'party', PH_)],
     'Sent by Corinth at the Syracusans\' request, Timoleon received Dionysius II\'s surrender (344), defeated Carthage at the Crimissus (339) and expelled the tyrants of the other cities (338).', '提摩勒昂应叙拉古人之请由科林斯派出，受狄奥尼修斯二世投降（前344年），于克里米苏斯河败迦太基（前339年），并逐他城之僭主（前338年）。', {'source': W_SYR}),
    ('Agathocles\' coup', '阿加托克利斯之政变', 'evt.coup', -317, -317, [(SYR, 'party', PH_)],
     'Agathocles massacred the oligarchs of the Six Hundred and was elected general with full powers (317 BCE).', '阿加托克利斯屠戮六百人寡头，当选全权将军（前317年）。', {'source': W_SYR}),
    ('Agathocles\' African expedition', '阿加托克利斯之阿非利加远征', 'evt.war', -310, -307, [(SYR, 'party', '')],
     'Besieged in Syracuse by Carthage, Agathocles crossed to Africa and campaigned near Carthage for three years before returning (310–307 BCE).', '阿加托克利斯被迦太基围于叙拉古，渡海至阿非利加，于迦太基附近转战三年而后返回（前310—前307年）。', {'source': W_SYR}),
    ('Death of Agathocles', '阿加托克利斯之死', 'evt.succession', -289, -289, [(SYR, 'party', PH_)],
     'Agathocles died, restoring the democracy rather than naming an heir; his Campanian mercenaries seized Messana as the Mamertines (289 BCE).', '阿加托克利斯卒，未立继承人而恢复民主；其坎帕尼亚雇佣兵以马麦丁人之名夺墨西拿（前289年）。', {'source': W_SYR}),
    ('Election of Hiero II', '希耶罗二世当选', 'evt.election', -275, -275, [(SYR, 'party', PH_)],
     'When Pyrrhus left Sicily the Syracusan army and citizens appointed Hiero commander-in-chief (275 BCE).', '皮洛士离开西西里后，叙拉古军队与公民推希耶罗为统帅（前275年）。', {'source': W_SYR}),
    ('Treaty of Hiero II with Rome', '希耶罗二世与罗马之条约', 'evt.treaty', -263, -263, [(SYR, 'party', ''), (ROM, 'party', '')],
     'Pressed by the Roman consuls, Hiero made peace and alliance with Rome, keeping south-eastern Sicily to Tauromenium (263 BCE).', '希耶罗受罗马执政官所迫，与罗马议和结盟，保有西西里东南至陶罗米尼乌姆之地（前263年）。', {'source': W_SYR}),
    ('Murder of Hieronymus', '希耶罗尼穆斯遇刺', 'evt.assassination', -214, -214, [(SYR, 'party', PH_)],
     'Hieronymus, allied with Hannibal, was murdered at Leontini; the Syracusans restored the republic and elected Hippocrates and Epicydes generals (214 BCE).', '与汉尼拔结盟之希耶罗尼穆斯于伦蒂尼遇刺；叙拉古人恢复共和国，选希波克拉底与埃皮库德斯为将军（前214年）。', {'source': W_SYR}),
    ('Siege of Syracuse (213–212 BC)', '叙拉古之围（前213—前212年）', 'evt.siege', -213, -212, [(SYR, 'party', EN_), (ROM, 'party', '')],
     'Marcellus besieged Syracuse, held off by Archimedes\' engines, and took the city in 212 BCE; Archimedes was killed in the sack.', '马塞卢斯围攻叙拉古，为阿基米德之器械所阻，前212年攻陷该城；阿基米德死于劫掠之中。', {'source': W_SYR}),
    ('Destruction of Sybaris', '锡巴里斯之毁灭', 'evt.war', -510, -510, [(SYB, 'party', EN_), (CRO, 'party', ST_)],
     'Sybaris under Telys attacked Croton, which had sheltered its exiles; the Crotoniates under Milo won on the Traeis and razed the city (510 BCE).', '忒吕斯治下之锡巴里斯进攻收容其流亡者之克罗顿；米洛率克罗顿人胜于特拉埃斯河并夷平该城（前510年）。', {'source': W_SYB + ';' + CRO_COIN}),
    ('Risings against the Pythagoreans', '反毕达哥拉斯派之乱', 'evt.revolt', -450, -450, [(CRO, 'party', EN_)],
     'Led by Cylon, the opponents of the Pythagoreans burned their meeting houses at Croton and in other Italiote cities, ending the Pythagorean governments (c. 450 BCE).', '库隆领导反毕达哥拉斯派者焚毁其于克罗顿及其他意大利希腊城市之会所，毕达哥拉斯派之统治由此终结（约前450年）。', {'source': W_CRO, 'certainty': 'probable', 'start_precision': 'circa', 'end_precision': 'circa'}),
    ('Samian seizure of Zancle', '萨摩斯人夺赞克勒', 'evt.invasion', -494, -494, [(RHE, 'party', ST_)],
     'Anaxilas, tyrant of Rhegium, prompted the Samian and Milesian refugees to seize Zancle while its army was away (494 BCE).', '利基翁僭主阿纳克西拉斯唆使萨摩斯与米利都流亡者趁赞克勒军队在外时夺取该城（前494年）。', {'source': W_RHE}),
    ('Anaxilas takes Zancle', '阿纳克西拉斯取赞克勒', 'evt.annexation', -489, -489, [(RHE, 'party', '')],
     'Anaxilas drove out the Samians, settled Messenians in Zancle and renamed it Messene (490/489 BCE).', '阿纳克西拉斯逐萨摩斯人，移美塞尼亚人于赞克勒，更名美塞涅（前490/489年）。', {'source': W_RHE, 'certainty': 'probable', 'start_precision': 'circa', 'end_precision': 'circa'}),
    ('Death of Anaxilas', '阿纳克西拉斯之死', 'evt.succession', -476, -476, [(RHE, 'party', PH_)],
     'Anaxilas died, leaving Micythus guardian of his sons (476 BCE).', '阿纳克西拉斯卒，以米库托斯为其诸子之监护人（前476年）。', {'source': W_RHE}),
    ('Expulsion of the Anaxilids', '阿纳克西拉斯家族被逐', 'evt.revolution', -461, -461, [(RHE, 'party', EN_)],
     'A popular rising expelled the sons of Anaxilas from Rhegium and Messana (461 BCE).', '民众起事将阿纳克西拉斯诸子逐出利基翁与墨西拿（前461年）。', {'source': W_RHE}),
    ('Taras takes the lead of the Italiote League', '塔拉斯接掌意大利希腊人同盟', 'evt.treaty', -380, -380, [(TAR, 'party', ST_)],
     'After Dionysius I captured Croton, its leader, the Italiote League passed under the leadership of Taras, with its seat at Heraclea (c. 380 BCE).', '狄奥尼修斯一世攻取同盟首领克罗顿后，意大利希腊人同盟转由塔拉斯领导，会所设于赫拉克利亚（约前380年）。', {'source': W_TAR, 'certainty': 'probable', 'start_precision': 'circa', 'end_precision': 'circa'}),
    ('Archidamus III in Italy', '阿希达穆斯三世在意大利', 'evt.war', -343, -338, [(TAR, 'party', PH_), (P_SPA := 'P00058', 'party', '')],
     'Called in by Taras against the Lucanians and Messapians, the Spartan king Archidamus III fought in Italy until he was killed at Manduria (338 BCE).', '斯巴达国王阿希达穆斯三世应塔拉斯之召抗卢卡尼亚人与梅萨皮亚人，转战意大利，至前338年战死于曼杜里亚。', {'source': W_TAR, 'certainty': 'probable'}),
    ('Tarentine War', '塔伦图姆战争', 'evt.war', -282, -272, [(TAR, 'party', PH_), (ROM, 'party', '')],
     'Taras sank Roman ships that had entered the gulf against the treaty and expelled the Roman garrison of Thurii; after Pyrrhus\' campaigns his commander Milo surrendered the citadel (272 BCE).', '塔拉斯击沉违约驶入海湾之罗马船只并逐图里伊之罗马守军；皮洛士征战之后，其部将米洛交出卫城（前272年）。', {'source': W_TAR}),
    ('Surrender of Taras to Rome', '塔拉斯降于罗马', 'evt.annexation', -272, -272, [(TAR, 'party', EN_), (ROM, 'party', '')],
     'After Pyrrhus\' death Milo, his commander, handed the citadel of Taras to the consul Papirius Cursor; the city became a Roman ally (272 BCE).', '皮洛士死后，其部将米洛将塔拉斯卫城交予执政官帕皮里乌斯·库尔索尔；该城成为罗马盟邦（前272年）。', {'source': W_TAR}),
    ('Social War (91–88 BC)', '同盟战争（前91—前88年）', 'evt.war', -91, -88, [(ITA, 'party', ST_), (ROM, 'party', '')],
     'The Italian allies rose at Asculum, formed the confederation of Italia and fought Rome until 88 BCE; the Roman citizenship laws (90–89) drained their support and the last holdouts settled in 87.', '意大利盟邦于阿斯库路姆起事，组成意大利亚联盟，与罗马作战至前88年；罗马之公民权法（前90—前89年）瓦解其支持，最后之残部于前87年议和。', {'source': W_ITA})]
EV_IDS = []
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    kw = {k: v for k, v in kw.items() if v != ''}
    src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested for these polities (notes in s253_flag_check.py)

# ------------------------------------------------------------------ 10. administrations (W10)
AD = []
def ADM(**kw):
    AD.append(d.add_administration(source=kw.pop('source', W), **kw))
ADM(name_en='Roman province of Sicily with Syracuse (212 BCE – 468)', name_zh='含叙拉古之罗马西西里行省（前212—468年）', type='colony', start=-212, end=468, end_precision='circa',
    admin_polity_ids=f'{ROM};{REM};{WRE}', native_polity_id=SYR, present_day_codes='ITA', certainty='probable', source=W_SYR,
    note_en='Syracuse and Hiero\'s kingdom joined the province formed in the west of the island after the First Punic War (241); Syracuse was the governor\'s seat until the Vandal raids and Odoacer (end set at the Vandal conquest, c. 468).',
    note_zh='叙拉古与希耶罗之王国并入第一次布匿战争后于岛西所设之行省（前241年）；叙拉古为总督驻地，至汪达尔人侵袭与奥多亚克（终点定于汪达尔征服，约468年）。')
ADM(name_en='Tarentum as a Roman ally (272–89 BCE)', name_zh='作为罗马盟邦之塔伦图姆（前272—前89年）', type='client_state', start=-272, end=-89,
    admin_polity_ids=ROM, native_polity_id=TAR, present_day_codes='ITA', certainty='probable', source=W_TAR,
    note_en='After the surrender Tarentum kept its own institutions as an allied city with a Roman garrison in the citadel, its foreign relations and war bound to Rome; it went over to Hannibal (212–209) and became a Roman municipium after the Social War (89); counted to nobody.',
    note_zh='投降后塔伦图姆作为盟邦保有自身制度，卫城驻罗马守军，其外交与和战受制于罗马；曾投汉尼拔（前212—前209年），同盟战争后成为罗马自治市（前89年）；不计入任何政权。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-20)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(ROMK, 'Roman Kingdom', 'same', 'Q201038', 'Snapshots 750–481 BCE (0.86 thousand km² throughout; date_check: the kingdom c. 616–509, D1 a)', '快照前750—前481年（始终为0.86千平方公里；date_check：王国约前616—前509年，D1 a）')
CW(SYR, 'Greek Colonies', 'part', '', 'Composite of Greek cities 271–226 BCE (68.9 to 82.6 thousand km²); its Sicilian piece (4.43 thousand km² to 257, 2.85 after) is Hiero II\'s kingdom; no layer for Syracuse before 271', '希腊诸城之复合条目，前271—前226年（68.9至82.6千平方公里）；其西西里部分（前257年以前4.43千平方公里，其后2.85）即希耶罗二世之王国；前271年以前无叙拉古图层')
CW(ITA, 'Italian City-States', 'same', '', 'Snapshot 91–88 BCE (36.1 thousand km²): the insurgent allies of the Social War', '快照前91—前88年（36.1千平方公里）：同盟战争之起事盟邦')

# ------------------------------------------------------------------ 12. records (exclusions.csv)
XR = []
def X(**kw):
    kw.setdefault('region_id', SE)
    XR.append(d.add_exclusion(**kw))
X(name_en='Etruscan and Latin city-states and leagues (c. 700–264 BCE)', name_zh='伊特鲁里亚与拉丁城邦及同盟（约前700—前264年）', start=-700, end=-264, start_precision='circa', end_precision='exact', outcome='i4', related_polity_id=ROMK, source=W,
  reason_en='Recorded (S253, screening C007; R2 a, standards v1.58): Veii, Caere, Tarquinii, Vulci, Volsinii, Clusium and the other cities of the Etruscan dodecapolis, and the Latin cities (Tusculum, Praeneste, Tibur, Aricia and about 30 others), are known as states, but the record names only isolated rulers (Porsenna of Clusium, Thefarie Velianas of Caere in the Pyrgi tablets, Lars Tolumnius of Veii, Mezentius), never two successive rulers or chief magistrates of one city (I4, the Levant reading). The Etruscan league at Fanum Voltumnae and the Latin League at the grove of Ferentina met without a standing body acting for their members and are not polities.',
  reason_zh='记录（S253，筛查C007；R2 a，标准v1.58）：维伊、卡厄瑞、塔尔奎尼、武尔奇、沃尔西尼、克卢西乌姆等伊特鲁里亚十二城，以及拉丁诸城（图斯库卢姆、普雷内斯特、提布尔、阿里基亚等约三十城）虽为国家，然记载仅有零星之统治者（克卢西乌姆之波尔塞纳、皮尔吉金板之卡厄瑞王忒法里耶·维利亚纳斯、维伊之拉尔斯·托卢姆尼乌斯、梅曾提乌斯），从未有一城相继之两位统治者或最高长官（I4，黎凡特读法）。沃尔图姆纳圣所之伊特鲁里亚同盟与费伦蒂纳圣林之拉丁同盟集会而无代表成员行事之常设机构，非政权。')
X(name_en='Samnite League (c. 354–290 BCE)', name_zh='萨莫奈同盟（约前354—前290年）', start=-354, end=-290, start_precision='circa', end_precision='exact', outcome='non_polity', related_polity_id=ROM, source=W,
  reason_en='Tested (S253, screening C026; D7 a): the four toutos of the Samnites (Pentri, Caudini, Hirpini, Carricini), each under an annual meddix tuticus, made treaties with Rome (354, 341, 304) and fought the three Samnite Wars together under commanders such as Gaius Pontius (321) and Gellius Egnatius (296); but each touto functioned independently and the union, formed only occasionally for war, had no standing council or magistrate acting for the members (enwiki "Samnites": "a union similar to the Latin League would occasionally form"), so it is an alliance (I5 v1.12). The toutos themselves are `i4`: the meddices tutici are named only in inscriptions of the 2nd century BCE, after the conquest. Under D7 b the league is added c. 354–290, tier B.',
  reason_zh='经检验（S253，筛查C026；D7 a）：萨莫奈四部（彭特里、考迪尼、希尔皮尼、卡里奇尼）各由年任最高长官（meddix tuticus）治理，与罗马立约（前354、前341、前304年），并在盖乌斯·蓬提乌斯（前321年）、盖利乌斯·埃格纳提乌斯（前296年）等统帅下共同进行三次萨莫奈战争；然各部独立行事，联合仅于战时偶然结成，无代表成员行事之常设议事会或长官（英文维基“萨莫奈人”：“偶尔结成类似拉丁同盟之联合”），故为同盟（I5 v1.12）。各部本身为`i4`：其最高长官仅见于征服以后之前2世纪铭文。依D7 b则增为约前354—前290年之政权，B级。')
X(name_en='Acragas under Theron (488–472 BCE)', name_zh='塞隆治下之阿克拉加斯（前488—前472年）', start=-488, end=-472, start_precision='exact', end_precision='exact', outcome='filter', related_polity_id=SYR, source=W,
  reason_en='Tested (S253, screening C014): Theron took Himera (483) and held it, with his son Thrasydaeus as governor, until his death (472); about 16 years of rule beyond its chora, below F3 (I6). Acragas before and after (Phalaris; the 5th-century democracy) held no dependants for about 25 years.',
  reason_zh='经检验（S253，筛查C014）：塞隆取希梅拉（前483年），以其子特拉叙代奥斯为总督据之，至其卒（前472年）；其于本土以外之统治约16年，未达F3（I6）。此前此后之阿克拉加斯（法拉里斯；5世纪之民主）未有约25年据有附属。')
X(name_en='Gela under Cleander, Hippocrates and Gelon (505–485 BCE)', name_zh='克利安德罗斯、希波克拉底与盖隆治下之杰拉（前505—前485年）', start=-505, end=-485, start_precision='exact', end_precision='exact', outcome='filter', related_polity_id=SYR, source=W,
  reason_en='Tested (S253, screening C014): Hippocrates (498–491) conquered Callipolis, Naxos, Zancle, Leontini and Kamarina and Gelon (491–485) kept them, about 14 years of hegemony, below F3 (I6); Gelon then moved his seat to Syracuse (485), where the Deinomenid state is counted (P02122).',
  reason_zh='经检验（S253，筛查C014）：希波克拉底（前498—前491年）征服卡利波利斯、纳克索斯、赞克勒、伦蒂尼与卡马里纳，盖隆（前491—前485年）保有之，霸权约14年，未达F3（I6）；其后盖隆移都叙拉古（前485年），狄诺墨涅斯国家计于该处（P02122）。')

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Athens 479–404 BCE (rubric §5 no. 19, P00041-02), Western Qin (no. 6, a typical small state).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The ordinary bronze and iron technology of the region.', '本地区一般之青铜与铁器技术。')
OG = g('C', 'Ordinary for Greek states.', '与希腊诸国相当。')
RT = {}
RT[ROMK] = [
    CC(g('C', 'Farming, salt and Tiber trade; Greek and Etruscan imports.', '农业、盐与台伯河贸易；希腊与伊特鲁里亚输入品。'), g('C', 'Wars with Latin and Etruscan neighbours.', '与拉丁及伊特鲁里亚邻邦之战。'),
       g('C', 'Early temples and the Lapis Niger.', '早期神庙与黑石铭文。'), g('C', 'The Cloaca drained the Forum.', '大下水道排干广场。'), g('C', 'Elective kingship with senate and curiae.', '有元老院与库里亚之选举王权。'), g('C', 'Census classes attributed to Servius.', '归于塞尔维乌斯之普查等级。')),
    CC(g('C', 'Trade with Carthage (treaty of 509) and Latium.', '与迦太基（前509年条约）及拉丁姆之贸易。'), g('C', 'Led the Latins; took Gabii.', '领导拉丁人；取加比伊。'),
       g('B', 'The great Capitoline temple.', '宏伟之卡皮托利山神庙。'), TC, g('D', 'A usurping king overthrown.', '篡位之王被推翻。'), g('C', 'Forced labour on public works.', '公共工程之强制劳役。'))]
RT[SYR] = [
    CC(g('B', 'Grain, silver coinage and booty from Himera.', '谷物、银币与希梅拉之战利品。'), g('A', 'Won Himera and Cumae.', '胜希梅拉与库迈。'), g('A', 'Pindar, Bacchylides, Aeschylus and Simonides at court.', '品达、巴库利德斯、埃斯库罗斯与西摩尼得斯在宫廷。'),
       g('B', 'Temples and a large fleet.', '神庙与庞大舰队。'), g('C', 'Tyranny over resettled cities.', '统治被迁徙诸城之僭主政权。'), g('D', 'Mass deportations of whole cities.', '整城强制迁徙。')),
    CC(g('B', 'Tribute of the Sicels; trade.', '西凯尔人之贡赋；贸易。'), g('A', 'Destroyed the Athenian expedition.', '歼灭雅典远征军。'), g('B', 'Corax and Tisias founded rhetoric.', '科拉克斯与提西阿斯创修辞学。'), TC,
       g('B', 'Democracy with Diocles\' laws.', '有狄奥克莱斯之法之民主。'), OG),
    CC(g('B', 'Booty, tribute and Adriatic trade.', '战利品、贡赋与亚得里亚海贸易。'), g('A', 'The largest army and fleet of the Greek world.', '希腊世界最大之陆军与舰队。'), g('B', 'Plato\'s first visit; Philistus.', '柏拉图首访；菲利斯托斯。'),
       g('A', 'Catapult and quinquereme developed at Syracuse.', '叙拉古研制投石机与五列桨战船。'), g('C', 'Military tyranny.', '军事僭主政权。'), g('C', 'Land redistributed to mercenaries and freed slaves.', '土地分予雇佣兵与被释奴。')),
    CC(g('B', 'The wealth of the Dionysian treasury.', '狄奥尼修斯国库之财富。'), g('C', 'Peace with Carthage; no great war.', '与迦太基媾和；无大战。'), g('B', 'Plato\'s later visits.', '柏拉图之后续访问。'), TC,
       g('C', 'Court intrigue and Dion\'s exile.', '宫廷倾轧与狄翁之放逐。'), OG),
    CC(g('D', 'Depopulation and civil war.', '人口锐减与内战。'), g('D', 'Carthaginian fleet in the harbour.', '迦太基舰队入港。'), g('C', 'Plato\'s Seventh Letter on Dion.', '柏拉图第七书信论狄翁。'), TC,
       g('D', 'Five rulers in thirteen years.', '十三年间五易其主。'), g('D', 'Exiles and massacres.', '流放与屠杀。')),
    CC(g('B', 'Recovery with 60,000 new settlers.', '六万新移民带来复苏。'), g('B', 'Timoleon won at the Crimissus.', '提摩勒昂胜于克里米苏斯河。'), g('C', 'Timoleonteum and rebuilt cities.', '提摩勒昂纪念馆与重建诸城。'), TC,
       g('B', 'Restored laws and democracy.', '恢复法治与民主。'), g('B', 'Land for settlers and freed exiles.', '移民与归国流亡者获地。')),
    CC(g('B', 'Booty from Sicily and Africa.', '西西里与阿非利加之战利品。'), g('A', 'First Greek invasion of Carthaginian Africa.', '希腊人首次入侵迦太基之阿非利加。'), g('C', 'Little cultural output.', '文化产出甚少。'), TC,
       g('C', 'Personal rule, king from 304.', '个人统治，前304年起称王。'), g('D', 'Massacres of oligarchs and of rebel cities.', '屠戮寡头与叛城。')),
    CC(g('C', 'Trade hit by Mamertine raids.', '马麦丁人之劫掠损及贸易。'), g('C', 'Besieged by Carthage; relieved by Pyrrhus.', '为迦太基所围；皮洛士解围。'), g('C', 'Little cultural output.', '文化产出甚少。'), TC,
       g('D', 'Rival tyrants held parts of the city.', '对立僭主分据城区。'), g('C', 'Civil strife.', '内乱。')),
    CC(g('A', 'Grain exports and the lex Hieronica tithe.', '谷物出口与希耶罗法之什一税。'), g('B', 'Beat the Mamertines; Rome\'s ally.', '击败马麦丁人；罗马之盟友。'), g('A', 'Archimedes and Theocritus.', '阿基米德与忒奥克里托斯。'),
       g('A', 'Archimedes\' engines and the great ship Syracusia.', '阿基米德之器械与巨舰叙拉古号。'), g('B', 'Lawful kingship respecting the assemblies.', '尊重公民大会之依法王权。'), g('B', 'Long peace and orderly taxation.', '长期和平与有序课税。')),
    CC(g('C', 'Economy under siege.', '被围之经济。'), g('B', 'Held Marcellus off for two years.', '抵御马塞卢斯两年。'), g('B', 'Archimedes\' last works.', '阿基米德之晚年著作。'), g('A', 'Archimedes\' defensive engines.', '阿基米德之守城器械。'),
       g('D', 'Factional murders and a besieged republic.', '派系仇杀与被围之共和国。'), g('D', 'Massacres and the sack of the city.', '屠杀与城陷遭劫。'))]
RT[SYB] = [CC(g('A', 'The richest Greek city in Italy; overland trade with Etruria and Miletus.', '意大利最富之希腊城市；与伊特鲁里亚及米利都之陆路贸易。'), g('B', 'Destroyed Siris with its allies.', '与盟邦共灭西里斯。'),
              g('B', 'Poseidonia\'s temples; proverbial luxury.', '波塞冬尼亚之神庙；以奢华著称。'), TC, g('C', 'Oligarchy overthrown by a demagogue.', '寡头为民众领袖所推翻。'), g('C', 'Admitted aliens to citizenship.', '接纳外人入籍。'))]
RT[CRO] = [CC(g('B', 'The Sybarite plain and alliance coinage.', '锡巴里斯平原与同盟钱币。'), g('B', 'Destroyed Sybaris.', '毁锡巴里斯。'), g('A', 'Pythagoras, Alcmaeon and the medical school; Milo.', '毕达哥拉斯、阿尔克迈翁与医学学派；米洛。'), TC,
              g('C', 'Council of a thousand under the Pythagoreans.', '毕达哥拉斯派影响下之千人议事会。'), OG)]
RT[RHE] = [
    CC(g('B', 'Control of the Strait\'s traffic.', '控制海峡交通。'), g('C', 'Took Zancle; checked by Hiero.', '取赞克勒；受阻于希耶罗。'), g('C', 'Olympic victory on the coins.', '钱币纪念奥林匹亚之胜。'), TC,
       g('C', 'Tyranny over two cities.', '统治两城之僭主政权。'), OG),
    CC(g('C', 'Strait trade; Pyxus founded.', '海峡贸易；建皮克苏斯。'), g('C', 'Defeated with Taras by the Iapygians.', '与塔拉斯同败于伊阿皮吉亚人。'), g('C', 'Micythus\' dedications at Olympia.', '米库托斯于奥林匹亚之献礼。'), TC,
       g('C', 'Regency, then the sons\' rule.', '摄政，继而诸子统治。'), OG)]
RT[TAR] = [
    CC(g('B', 'Wool, purple dye, pottery and the best harbour of the region.', '羊毛、紫染料、陶器与本地区最佳港口。'), g('B', 'Archytas undefeated as general.', '阿尔库塔斯为将未尝败绩。'), g('A', 'Archytas\' mathematics; Apulian vase painting.', '阿尔库塔斯之数学；阿普利亚瓶画。'),
       g('B', 'Archytas\' mechanics.', '阿尔库塔斯之力学。'), g('B', 'Moderate democracy led by Archytas.', '阿尔库塔斯领导之温和民主。'), OG),
    CC(g('B', 'Wealth paid for mercenary armies.', '以财富供养雇佣军。'), g('C', 'Relied on hired commanders.', '倚赖雇佣统帅。'), g('B', 'Aristoxenus; Tarentine pottery.', '阿里斯托克塞努斯；塔拉斯陶器。'), TC, g('C', 'Democracy dependent on condottieri.', '倚赖雇佣统帅之民主。'), OG),
    CC(g('C', 'War with Rome.', '与罗马之战。'), g('B', 'Pyrrhus won at Heraclea and Asculum.', '皮洛士胜于赫拉克利亚与阿斯库路姆。'), g('C', 'Little cultural output.', '文化产出甚少。'), TC,
       g('D', 'Pyrrhus\' garrison ruled the city.', '皮洛士之驻军控制该城。'), g('C', 'Citizens conscripted by Pyrrhus.', '公民为皮洛士所征。'))]
RT[ITA] = [CC(g('C', 'War economy of mountain peoples.', '山地诸族之战时经济。'), g('B', 'Killed two Roman consuls in battle.', '战场上击杀两名罗马执政官。'), g('C', 'Coins proclaiming Italia.', '宣示意大利亚之钱币。'), TC,
              g('C', 'A federal senate and consuls copied from Rome.', '仿罗马之联邦元老院与执政官。'), g('C', 'Citizenship for every community in arms.', '授公民权于所有举兵社群。'))]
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
print('records:', XR, 'administrations:', AD, 'union:', UN, 'events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS))
