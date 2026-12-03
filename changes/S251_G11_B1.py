"""S251 — S3-G11-B1: the Aegean Bronze Age and Greece to 338 BCE (standards v1.58; S250 screening). Re-phases Athens (P00041) and
Sparta (P00058); checks every legacy ruler row against the enwiki lists ("Eponymous archon", "List of kings of Sparta") with an
independent list (Cadoux 1948 for the archons; the University of Vermont list and Cartledge for the kings), a source on every row;
adds the Boeotian and Chalcidian leagues (I5 v1.12) and, as the tests recommend, the Arcadian League, Corinth under the Cypselids
(F3), Pherae under its tyrants (F3), the Mycenaean palace states of Pylos, Mycenae and Thebes (T-C7) and Knossos (Neopalatial,
tier C; Mycenaean, tier A); records Argos, the Thessalian koinon, the minor Mycenaean and Minoan centres and Corinth outside the
tyranny; dated attributes, per-phase measures, events, flags (none attested), administrations (W10), crosswalk (Cliopatria
v0.21, cloned 2026-11-20) and ratings (rubric v2.1; the anchor P00041-02 keeps its ID and grades on 479–404 BCE, D2 a).
PROPOSED 2026-11-20 (S251); APPLIED 2026-11-20 with D1–D8 a (Xuhui: "All approved"). Report notes/sessions/2026-11-20-S251-G11-B1.md. Template: changes/S249_G10_B9.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Athenian tyrants: 'a' Peisistratus and Hippias as effective rulers beside the eponymous archons (A.3 "any type") | 'b' monarch rows (legacy).
  D2 Athens' rubric anchor (rubric §5 no. 19): 'a' P00041-02 moves to the new phase 479–404 BCE with the anchor grades A B S B S B | 'b' on 510–404 (one phase from Cleisthenes).
  D3 Knossos: 'a' two polities, Neopalatial Knossos c. 1700–1450 (tier C) and Mycenaean Knossos c. 1450–1375 (tier A, Linear B) |
     'b' Mycenaean Knossos only, Neopalatial Crete recorded `defer` | 'c' neither (both `defer`).
  D4 Mycenaean palace states: 'a' Pylos, Mycenae and Thebes added (tier A by T-C7: each has its own Linear B archive); Tiryns, Midea,
     Orchomenos–Gla, Dimini and Ayios Vasilios recorded `i4` | 'b' Pylos only; Mycenae and Thebes also `i4`.
  D5 Corinth under the Cypselids (657–584 BCE): 'a' added (F3: colonies held under the tyrant's sons for about 75 years) | 'b' `filter`.
  D6 Thessaly: 'a' Pherae under its tyrants added, c. 404–352 (F3: Pagasae and the Pheraean dependants for about 50 years; Jason's
     tageia of all Thessaly a phase); the Thessalian koinon recorded `non_polity` | 'b' both recorded (`filter`, `non_polity`).
  D7 Arcadian League: 'a' added, 370–362 BCE (federal state with the Ten Thousand, a standing army and Megalopolis) | 'b' recorded `i3` (split within eight years).
  D8 Eurypontid kings c. 675–575 BCE: 'a' Herodotus' line (VIII.131: Anaxandridas I, Archidamus I, Anaxilas, Leotychidas I, Hippocratidas) |
     'b' Pausanias' line (III.7.5–6: Zeuxidamus, Anaxidamus, Archidamus I), the legacy order.

Run from the repo root:  python changes/S251_G11_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S251')
DATE = '2026-11-20'
W = 'enwiki'
SE = 'reg.south_europe'
CLIO = 'cliopatria'
ATH, SPA, MAC = 'P00041', 'P00058', 'P00078'
LEG = [ATH, SPA]
TAG = ('S3-G11-B1 (S251): ', 'S3-G11-B1（S251）：')

# ------------------------------------------------------------------ sources (2026-11-20)
CAD, UVM, BR_BOE, BR_CHA, BR_ARC, BR_CYP, PAL, KEL, SPR, CHS, CAMB_BOE = (
    'cadoux_1948_archons', 'uvm_spartan_kings', 'britannica_boeotian_league', 'britannica_chalcidian_league', 'britannica_arcadian_league',
    'britannica_cypselus', 'palaima_2004_pylos', 'kelder_linear_b', 'sprawski_pherae', 'chs_arcadia', 'politeia_hell_oxy')
for args in [
        (CAD, 'T. J. Cadoux, "The Athenian Archons from Kreon to Hypsichides", Journal of Hellenic Studies 68 (1948) 70–123 (read through search extracts: Cambridge Core abstract; Hesperia, "The Fifth-Century Archon List"; R. Develin, Athenian Officials 684–321 BC, Cambridge 1989, section I; S251)',
         'https://www.cambridge.org/core/journals/journal-of-hellenic-studies/article/athenian-archons-from-kreon-to-hypsichides/9CC803CFADF59734EB7A7B6AD55F68C8', DATE,
         'The standard reconstruction of the archon list to 481/0, on which the enwiki list rests; the list was inscribed about 425 BCE (Agora I 4120). Develin notes that the Marmor Parium gives 683/2 for the first annual archon, Cadoux 682/1.'),
        (UVM, 'B. Saylor, University of Vermont, "Some Spartan Kings: one version of a list" (read through a search extract, S251)', 'https://www.uvm.edu/~bsaylor/classics/spartankings.html', DATE,
         'Dated list of the Agiad and Eurypontid kings (Anaxandridas II c. 560–520, Agasicles c. 575–550, Cleomenes I c. 520–490, Ariston c. 550–515, Leonidas I 490–480 …), used as the independent check of the king list.'),
        (BR_BOE, 'Encyclopaedia Britannica, "Boeotian League" (read through a search extract, S251); with the Hellenica Oxyrhynchia as presented by the Politeia database (Università di Milano) and H. Beck and Cambridge chapters on the boeotarchia',
         'https://www.britannica.com/topic/Boeotian-League', DATE,
         'Each district sent a boeotarch, judges and 60 counsellors to a federal council of 660 at Thebes; the vote was given only to the propertied classes; the system of 446 lasted until Agesilaus dissolved the league under the King\'s Peace (386); re-established in 378.'),
        (BR_CHA, 'Encyclopaedia Britannica, "Chalcidian League" and "Olynthus" (read through search extracts, S251)', 'https://www.britannica.com/topic/Chalcidian-League', DATE,
         'Confederacy of the Greek cities of Chalcidice, 432–348 BCE, founded by Olynthus and directed against Athens, later against Macedonia; conquered by Philip II in 348.'),
        (BR_ARC, 'Encyclopaedia Britannica, "Arcadian League" and "Megalopolis" (read through search extracts, S251); with E. Robinson and M. Pretzler in the Harvard CHS volume on the Peloponnese 401–362 BCE',
         'https://www.britannica.com/topic/Arcadian-League', DATE,
         'Epaminondas founded Megalopolis (371–368) as the seat of the Arcadian League; the Arcadians formed one sunteleia with federal officials and the Ten Thousand as their decision-making body (370).'),
        (BR_CYP, 'Encyclopaedia Britannica, "Cypselus", "Periander" and "Cypselid family" (read through search extracts, S251)', 'https://www.britannica.com/biography/Cypselus', DATE,
         'Cypselus, tyrant of Corinth c. 657–c. 628 BCE, founded colonies in north-western Greece and administered them through his natural sons; Periander (c. 627–587) founded Potidaea and Apollonia, conquered Epidaurus and annexed Corcyra.'),
        (PAL, 'T. G. Palaima, "Sacrificial feasting in the Linear B documents" and related papers (University of Texas, PASP; read through search extracts, S251), with J. T. Killen, "The two provinces of Pylos revisited" (Faventia Suppl. 1, 2008)',
         'https://sites.utexas.edu/scripts/files/2016/07/palaima_2004.pdf', DATE,
         'The Pylos tablets show an administrative reach over two provinces divided into 16 districts with about 240 sites; the tablets from Mycenae, Tiryns and Thebes disclose the same sort of organisation.'),
        (KEL, 'J. M. Kelder, chapter on the Linear B archives (Leiden University repository; read through a search extract, S251)', 'https://scholarlypublications.universiteitleiden.nl/access/item%3A3721608/download', DATE,
         'The largest collections of Linear B tablets come from Knossos (about 4,105) and Pylos (1,056); Mycenae has yielded 78 and Tiryns 25.'),
        (SPR, 'S. Sprawski, "The Maritime Policy of the Tyrants of Pherae" (Electrum, Jagiellonian University; read through a search extract, S251), with W. Smith\'s Dictionary, "Lycophron" (Perseus)',
         'https://ejournals.eu/en/journal_article_files/full_text/018ecede-8266-721f-a0b0-2e727fa0ba8b/download', DATE,
         'For more than 50 years from the close of the 5th century the rulers of Pherae held Pagasae, Thessaly\'s only true port; the oldest record is Lycophron\'s battle of 404 for power over all Thessaly; in 352 Lycophron and Peitholaus surrendered Pherae to Philip.'),
        (CHS, 'Harvard Center for Hellenic Studies, Peloponnese 401–362 BCE (chapters by E. Robinson and M. Pretzler; read through search extracts, S251)', 'https://chs.harvard.edu/chapter/viii-eric-robinson-ethnicity-and-democracy-in-the-peloponnese-401-362-bce', DATE,
         'The foundation of an Arcadian state in 370 BCE; federal officials and the Ten Thousand.'),
        (CAMB_BOE, 'Politeia (Università di Milano), "Hell. Oxy. 16.2–3: Organisation of the Boiotian League (between 446 and 387 BC)" (read through a search extract, S251)', 'https://politeia.unimi.it/en/?p=2106', DATE,
         'The federal structure adopted in 446 after Coronea (447), with a 660-member federal council and proportional representation, remained in force until the dissolution of 386.')]:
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
def ST(pid, no, en, zh, src, cert='probable', sp='exact', ep='exact', **kw):
    d.set_span(pid, no, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + en, note_zh=TAG[1] + zh, **kw)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the English Wikipedia API, 2026-11-20)
d.set_term('places', 'place.athens', lat='37.9842', lon='23.7281', wikidata='Q1524', source=W, reason='coordinates and QID from the English Wikipedia API (S251)')
d.set_term('places', 'place.sparta', lat='37.0819', lon='22.4236', wikidata='Q5690', source=W, reason='coordinates and QID from the English Wikipedia API (S251)')
for pid_, en, zh, nen, nzh, men, mzh, lat, lon, q in [
        ('place.thebes_boeotia', 'Thebes (Boeotia)', '底比斯（彼奥提亚）', 'Leading city of Boeotia; seat of the Mycenaean palace (the Kadmeion) and of the Boeotian League', '彼奥提亚之首邑；迈锡尼宫殿（卡德墨亚）与彼奥提亚同盟之驻地', 'Thiva', '底瓦', '38.3208', '23.3178', 'Q5760'),
        ('place.corinth', 'Corinth', '科林斯', 'Ancient city on the Isthmus (hand point at the ancient city; the API gives no coordinates for "Ancient Corinth")', '地峡上之古城（古城址手点；英文维基API未给“古科林斯”坐标）', 'Archaia Korinthos', '古科林斯', '37.9058', '22.8786', 'Q1363688'),
        ('place.olynthus', 'Olynthus', '奥林索斯', 'Chief city of the Chalcidian League, destroyed by Philip II (348 BCE)', '卡尔基狄克同盟之首邑，前348年为腓力二世所毁', 'Olynthos', '奥林索斯', '40.296', '23.354', 'Q1141669'),
        ('place.megalopolis', 'Megalopolis', '大城（麦加洛波利斯）', 'Federal capital of the Arcadian League, founded 371–368 BCE', '阿卡迪亚同盟之联邦首府，建于前371—前368年', 'Megalopoli', '迈加洛波利', '37.4', '22.1333', 'Q823721'),
        ('place.pylos_palace', 'Palace of Nestor (Pylos)', '涅斯托尔宫（皮洛斯）', 'Mycenaean palace at Ano Englianos, seat of the kingdom of Pylos (hand point; the API gives no coordinates)', '位于阿诺恩格利亚诺斯之迈锡尼宫殿，皮洛斯王国之驻地（手点；API未给坐标）', 'Ano Englianos', '阿诺恩格利亚诺斯', '37.0277', '21.6948', 'Q2047396'),
        ('place.mycenae', 'Mycenae', '迈锡尼', 'Mycenaean citadel in the Argolid', '阿尔戈利斯之迈锡尼卫城', 'Mykines', '米基尼斯', '37.7303', '22.7575', 'Q132564'),
        ('place.knossos', 'Knossos', '克诺索斯', 'Minoan and Mycenaean palace centre near Heraklion', '伊拉克利翁附近之米诺斯与迈锡尼宫殿中心', 'Knossos', '克诺索斯', '35.2981', '25.1631', 'Q173527'),
        ('place.pherae', 'Pherae', '斐赖', 'City of eastern Thessaly, seat of the Pheraean tyrants (hand point at Velestino; the API gives no coordinates)', '色萨利东部城市，斐赖僭主驻地（于韦莱斯蒂诺手点；API未给坐标）', 'Velestino', '韦莱斯蒂诺', '39.3833', '22.75', 'Q1330631')]:
    d.add_term('places', id=pid_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country='GRC', lat=lat, lon=lon, wikidata=q, source=W)
d.add_term('languages', id='lang.mycenaean_greek', en='Mycenaean Greek', zh='迈锡尼希腊语', parent='lang.hellenic', note_en='The earliest attested Greek, written in Linear B (c. 1400–1200 BCE)',
           note_zh='最早见于记载之希腊语，以线形文字B书写（约前1400—前1200年）', level='language', iso639_3='gmy', source=W)
d.add_term('languages', id='lang.minoan', en='Minoan', zh='米诺斯语', note_en='The undeciphered language of Linear A and the Cretan hieroglyphs; unclassified',
           note_zh='线形文字A与克里特象形文字所记之未释读语言；系属未明', level='language', source=W)
d.add_term('religions', id='rel.minoan', en='Minoan religion', zh='米诺斯宗教', note_en='Bronze Age religion of Crete (peak sanctuaries, the double axe, female deities)',
           note_zh='青铜时代克里特宗教（山顶圣所、双面斧、女神）', level='tradition', source=W)
d.add_term('ethnic_groups', id='eth.minoan', en='Minoans', zh='米诺斯人', note_en='The Bronze Age people of Crete', note_zh='克里特之青铜时代居民', level='people', source=W)
KING, TYR, ARCH = 'title.king', 'title.tyrant', 'title.archon'
d.add_term('titles', id='title.tagus', en='Tagus', zh='塔戈斯', gender='m', note_en='Chief magistrate and war leader of the Thessalians (Jason of Pherae, c. 374–370 BCE); kept untranslated (A.4)',
           note_zh='色萨利人之最高长官与军事首领（斐赖之伊阿宋，约前374—前370年）；保留原称（A.4）', source=W)
TAG_T = 'title.tagus'

# ------------------------------------------------------------------ 1. adds (tests in the report, §3; D3–D7 a)
NEWP = []
def SP2(s, e, sp, ep, cert, src, en, zh):
    return {'start': str(s), 'end': str(e), 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src, 'note_en': en + ' (' + TAG[0].strip() + ')', 'note_zh': zh + '（' + TAG[1].rstrip('：') + '）'}
def ADD(fields, spans, phases, src, why):
    f = {'qualifier_en': '', 'qualifier_zh': '', 'lineage_id': '', 'region_id': SE, 'present_day_codes': 'GRC', 'founder_en': '', 'founder_zh': ''}
    f.update(fields)
    pid = d.add_polity(fields=f, spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
    NEWP.append(pid)
    return pid

# ---- Boeotian League (I5 v1.12; screening C016)
W_BOE = W + ';' + BR_BOE + ';' + CAMB_BOE
BOE = ADD({'name_en': 'Boeotian League', 'name_zh': '彼奥提亚同盟', 'evidence_tier': 'A', 'wikidata': 'Q833665'},
          [SP(-447, -386, 'exact', 'exact', 'probable', W_BOE, (
              'S250 C016; a federal state under I5 v1.12 (the Greek-poleis row of the I6 table: leagues with standing common institutions are judged as '
              'confederations). After the Boeotians defeated Athens at Coronea (447 BCE) and ended ten years of Athenian control (an administration, '
              '457–447), they adopted the federal constitution described by the Hellenica Oxyrhynchia: eleven districts, each electing a boeotarch and 60 '
              'members of a federal council of 660 at Thebes, with a federal army of about 11,000 hoplites and 1,100 cavalry, common revenue and one '
              'foreign policy (Delium 424, the Corinthian War 395–387). Ends 386: Agesilaus II used the autonomy clause of the King\'s Peace to '
              'dissolve the league. No ruler rows: the boeotarchs were a board of seven to eleven elected yearly, whose lists are incomplete (A.3). '
              'Enwiki has no article of its own ("Boeotian League" redirects to "Boeotia").'), (
              'S250 C016；依I5 v1.12为联邦国家（I6表之希腊城邦行：具常设共同机构之同盟按邦联判断）。彼奥提亚人于科罗尼亚击败雅典（前447年），结束雅典十年之控制'
              '（前457—前447年，属非政权领土），采行《奥克西林库斯希腊志》所述之联邦宪制：十一区各选一名彼奥提亚长与六十名联邦议员，组成驻底比斯之660人联邦议会；'
              '联邦军约重装步兵11,000、骑兵1,100，财政共有，外交统一（前424年德利翁之役，前395—前387年科林斯战争）。前386年终：阿格西劳斯二世援《大王和约》之自治条款'
              '解散同盟。不录统治者：彼奥提亚长为每年选出之七至十一人委员会，名录残缺（A.3）。英文维基无专条（“Boeotian League”重定向至“Boeotia”）。')),
           SP2(-379, -338, 'exact', 'exact', 'probable', W_BOE, (
              'After a gap (386–379 BCE: dissolution under the King\'s Peace, Spartan garrison in the Cadmea from 382), the exiles under Pelopidas freed '
              'Thebes (winter 379/8) and the league was re-founded (378) as a more democratic and centralised state: a federal assembly (damos) of all '
              'Boeotian citizens elected seven boeotarchs. It defeated Sparta at Leuctra (371) and led Greece until Mantinea (362; the Theban hegemony, a '
              'phase), destroyed Orchomenus (364) and fought the Third Sacred War (356–346). Ends 338: after Chaeronea Philip II put a Macedonian garrison '
              'in the Cadmea and an oligarchy of his partisans in Thebes (I2 T2; an administration, 338–335); Alexander destroyed Thebes in 335. The '
              'league re-formed under Cassander (316) and lasted to 171 as a member of others\' alliances: tested in S3-G11-B2 with the Hellenistic leagues.'), (
              '经中断（前386—前379年：依《大王和约》解散，前382年起斯巴达驻军卡德墨亚）后，流亡者在佩洛皮达斯率领下光复底比斯（前379/8年冬），同盟于前378年重建，'
              '更趋民主与集中：全体彼奥提亚公民之联邦大会（damos）选出七名彼奥提亚长。于留克特拉击败斯巴达（前371年），领导希腊至曼丁尼亚之役（前362年；底比斯霸权，为阶段），'
              '毁奥尔霍迈诺斯（前364年），参与第三次神圣战争（前356—前346年）。前338年终：喀罗尼亚之役后腓力二世驻军卡德墨亚，并在底比斯扶立其党羽之寡头政权（I2 T2；'
              '前338—前335年属非政权领土）；前335年亚历山大毁底比斯。同盟于卡山德时（前316年）重组，至前171年为他国同盟之成员：于S3-G11-B2与希腊化诸同盟一并检验。'))],
          [P(-447, -386, 'League of the eleven districts', '十一区同盟时期',
             'From Coronea (447): the federal council of 660 and the eleven boeotarchs, Delium (424), the Peloponnesian War on Sparta\'s side, the Corinthian War (395–387), until the dissolution under the King\'s Peace (386).',
             '自科罗尼亚之役（前447年）起：660人联邦议会与十一名彼奥提亚长，德利翁之役（前424年），伯罗奔尼撒战争中助斯巴达，科林斯战争（前395—前387年），至依《大王和约》解散（前386年）止。'),
           P(-379, -371, 'Re-founded league', '同盟重建时期',
             'From the liberation of the Cadmea (379): the federal assembly and seven boeotarchs, the Sacred Band, the war with Sparta and Tegyra (375), until Leuctra (371).',
             '自光复卡德墨亚（前379年）起：联邦大会与七名彼奥提亚长，圣队，对斯巴达之战与特吉拉之役（前375年），至留克特拉之役（前371年）止。',
             short=('a span after a gap (Ph2)', '中断后之时段（Ph2）')),
           P(-371, -362, 'Theban hegemony', '底比斯霸权',
             'From Leuctra (371): Epaminondas\' invasions of the Peloponnese, the freeing of Messenia and the founding of Megalopolis, Pelopidas in Thessaly and Macedon, the fleet of 364, until Mantinea and Epaminondas\' death (362).',
             '自留克特拉之役（前371年）起：伊巴密浓达入侵伯罗奔尼撒，解放美塞尼亚并建大城，佩洛皮达斯经略色萨利与马其顿，前364年之舰队，至曼丁尼亚之役与伊巴密浓达之死（前362年）止。',
             short=('the period historiography names the Theban hegemony (Ph5, rare short phase), from Leuctra to Mantinea', '史学称为底比斯霸权之时期（Ph5罕见短阶段），自留克特拉至曼丁尼亚')),
           P(-362, -338, 'From Mantinea to Chaeronea', '曼丁尼亚至喀罗尼亚',
             'From Mantinea (362): the Third Sacred War against Phocis (356–346), alliance with Philip II and then with Athens (339), until Chaeronea (338).',
             '自曼丁尼亚之役（前362年）起：对福基斯之第三次神圣战争（前356—前346年），先与腓力二世结盟、后与雅典结盟（前339年），至喀罗尼亚之役（前338年）止。')],
          W_BOE, 'Boeotian League 447–386 and 379–338 BCE (I5 v1.12)')

# ---- Chalcidian League (I5 v1.12; screening C017)
W_CHA = W + ';' + BR_CHA
CHA = ADD({'name_en': 'Chalcidian League', 'name_zh': '卡尔基狄克同盟', 'evidence_tier': 'A', 'wikidata': 'Q2042616', 'enwiki': 'Chalcidian League'},
          [SP(-432, -379, 'exact', 'exact', 'probable', W_CHA, (
              'S250 C017; a federal state under I5 v1.12. In spring 432 BCE several cities of Chalcidice left the Delian League and moved to Olynthus in a '
              'synoecism, forming one state of the "Chalcidians in Thrace" with federal citizenship, common laws, coinage, army and foreign policy, an '
              'assembly and an eponymous official; Argilus, Acanthus and Stageira joined after 421, and Amyntas III ceded Macedonian land including Pella '
              '(383). Ends 379: after the Olynthian War (382–379) Sparta dissolved the league and its cities became "autonomous" allies of Sparta. No ruler '
              'rows (no list of its officials survives).'), (
              'S250 C017；依I5 v1.12为联邦国家。前432年春，卡尔基狄克数城脱离提洛同盟，迁居奥林索斯合并，成为“色雷斯之卡尔基狄克人”之单一国家，有联邦公民权、共同法律、'
              '钱币、军队与外交，设公民大会与名年官；前421年后阿尔吉洛斯、阿堪托斯与斯塔吉拉加入，阿敏塔斯三世割让含佩拉在内之马其顿土地（前383年）。前379年终：奥林索斯战争'
              '（前382—前379年）后斯巴达解散同盟，诸城成为斯巴达之“自治”盟邦。不录统治者（其官员名录无存）。')),
           SP2(-375, -348, 'circa', 'exact', 'probable', W_CHA, (
              'After a gap (379–375 BCE: dissolution by Sparta after the Olynthian War), the Chalcidians threw off Spartan control and re-established the league, joining the Second Athenian '
              'League (c. 375); they fell out with Athens over Amphipolis, lost Torone and Potidaea, then allied with Philip II (357), who gave them Potidaea '
              '(356); the league grew to 34 cities. Ends 348: Philip captured and destroyed Olynthus and annexed Chalcidice to Macedon.'), (
              '经中断（前379—前375年：奥林索斯战争后为斯巴达解散）后，卡尔基狄克人摆脱斯巴达控制并重建同盟，加入第二次雅典同盟（约前375年）；因安菲波利斯与雅典失和，失托罗涅与波提狄亚，'
              '后与腓力二世结盟（前357年），腓力以波提狄亚相予（前356年）；同盟扩至34城。前348年终：腓力攻陷并毁奥林索斯，将卡尔基狄克并入马其顿。'))],
          [P(-432, -379, 'Federal state of Olynthus', '奥林索斯联邦时期',
             'From the synoecism at Olynthus (432): the revolt from Athens, Brasidas\' campaign (424–422), the Peace of Nicias, the growth to Acanthus and Pella, until the Olynthian War and the dissolution (379).',
             '自奥林索斯合并（前432年）起：叛离雅典，伯拉西达之战役（前424—前422年），尼西阿斯和约，扩及阿堪托斯与佩拉，至奥林索斯战争与解散（前379年）止。'),
           P(-375, -348, 'Re-founded league', '同盟重建时期',
             'From the re-founding (c. 375): membership of the Second Athenian League, the war with Athens over Amphipolis, the alliance with Philip II (357) and Potidaea (356), until the fall of Olynthus (348).',
             '自同盟重建（约前375年）起：加入第二次雅典同盟，为安菲波利斯与雅典交战，与腓力二世结盟（前357年）并得波提狄亚（前356年），至奥林索斯陷落（前348年）止。')],
          W_CHA, 'Chalcidian League 432–379 and c. 375–348 BCE (I5 v1.12)')

# ---- Arcadian League (D7 a; screening C023)
W_ARC = W + ';' + BR_ARC + ';' + CHS
ARC = ADD({'name_en': 'Arcadian League', 'name_zh': '阿卡迪亚同盟', 'evidence_tier': 'A', 'wikidata': 'Q1913865', 'enwiki': 'Arcadian League', 'founder_en': 'Lycomedes', 'founder_zh': '吕科墨德斯'},
          [SP(-370, -362, 'exact', 'exact', 'probable', W_ARC, (
              'S250 C023; D7 a: a federal state under I5 v1.12. After Leuctra, Mantinea re-formed and the Arcadian communities, led by Lycomedes of '
              'Mantinea, formed one state (370 BCE): the cities surrendered much of their autonomy to a federal assembly of the Ten Thousand, a council '
              'and fifty demiourgoi, with a strategos, a standing army of 5,000 paid eparitoi and the new capital Megalopolis; it made its own alliances '
              '(Thebes; Athens, 366) and war (Elis, 365). Ends 362: the league split over the Theban alliance and its cities fought on both sides at '
              'Mantinea. A smaller league round Megalopolis lasted into the 3rd century: tested in S3-G11-B2 with the Hellenistic leagues. No ruler rows '
              '(the strategoi are not listed). Under D7 b it would be recorded `i3`.'), (
              'S250 C023；D7 a：依I5 v1.12为联邦国家。留克特拉之役后曼丁尼亚重建，阿卡迪亚诸共同体在曼丁尼亚人吕科墨德斯领导下结为一国（前370年）：诸城将大部分自治权让予'
              '万人大会、议事会与五十名德米乌尔戈伊，设将军，常备军为5,000名领饷之精兵，新都为大城；自行结盟（底比斯；前366年雅典）与作战（前365年对埃利斯）。前362年终：'
              '同盟因底比斯同盟问题分裂，诸城于曼丁尼亚之役分属两方。以大城为中心之较小同盟延续至前3世纪：于S3-G11-B2与希腊化诸同盟一并检验。不录统治者（将军名录不存）。'
              '依D7 b则录为`i3`。'))],
          [P(-370, -362, 'Arcadian League', '阿卡迪亚同盟',
             'From the union of the Arcadians (370): Megalopolis founded, war with Sparta and the Tearless Battle (368), war with Elis and the seizure of Olympia (365–364), until the split at Mantinea (362).',
             '自阿卡迪亚人联合（前370年）起：建大城，对斯巴达之战与“无泪之役”（前368年），对埃利斯之战与夺取奥林匹亚（前365—前364年），至曼丁尼亚之役分裂（前362年）止。',
             short=('the whole polity', '政权之全部'))],
          W_ARC, 'Arcadian League 370–362 BCE (D7 a)')

# ---- Corinth under the Cypselids (D5 a; screening C006)
W_COR = W + ';' + BR_CYP
COR = ADD({'name_en': 'Corinth', 'name_zh': '科林斯', 'qualifier_en': 'Cypselid tyranny', 'qualifier_zh': '基普塞卢斯家族僭主政权', 'evidence_tier': 'B',
           'wikidata': 'Q1363688', 'enwiki': 'Ancient Corinth', 'founder_en': 'Cypselus', 'founder_zh': '库普塞鲁斯'},
          [SP(-657, -584, 'circa', 'circa', 'probable', W_COR, (
              'S250 C006; D5 a. Greek poleis count by F3 alone (I6, v1.33): Corinth passes while the Cypselid tyrants held other communities. Cypselus, '
              'polemarch, expelled the Bacchiad oligarchy (c. 657 BCE) and founded Leucas, Anactorium and Ambracia, ruled by his natural sons; Periander '
              'founded Potidaea and Apollonia, conquered Epidaurus and annexed Corcyra, ruled by his son Lycophron: about 75 years of rule well beyond '
              'the Corinthia (F3). Ends c. 584: Psammetichus was killed after about three years and an oligarchy of the wealthy took power; Corinth before '
              'and after does not pass F3 (recorded). Tier B by the midpoint test: the tyranny is known from Herodotus, Nicolaus of Damascus and Aristotle '
              '(Politics: 73½ years), with Delphic and Olympian dedications. Dates follow enwiki (Cypselus 657–627, Periander 627–585); Britannica gives '
              'c. 628 and c. 587. Under D5 b it would be recorded `filter`.'), (
              'S250 C006；D5 a。希腊城邦仅以F3计（I6，v1.33）：科林斯于基普塞卢斯家族僭主据有他邦期间入选。库普塞鲁斯以军事执政官身份逐巴基斯寡头（约前657年），建琉卡斯、'
              '阿那克托里翁与安布拉基亚，由其庶子治理；佩里安德建波提狄亚与阿波罗尼亚，征服埃皮道鲁斯并兼并科西拉，由其子吕科弗隆治理：约75年统治远逾科林斯本土（F3）。'
              '约前584年终：普萨美提科斯约三年后被杀，富人寡头掌权；此前此后之科林斯不符F3（另作记录）。依中点检验为B级：僭主政权见于希罗多德、大马士革的尼古拉与亚里士多德'
              '（《政治学》：73年半），并有德尔斐与奥林匹亚之献祭物。年代从英文维基（库普塞鲁斯前657—前627年，佩里安德前627—前585年）；不列颠百科作约前628年与约前587年。'
              '依D5 b则录为`filter`。'))],
          [P(-657, -584, 'Cypselid tyranny', '基普塞卢斯家族僭主统治',
             'From Cypselus\' coup (c. 657): the colonies of Leucas, Anactorium and Ambracia, Periander\'s reign with Potidaea, Apollonia, Corcyra and Epidaurus, the diolkos and Corinthian pottery, until Psammetichus\' fall (c. 584).',
             '自库普塞鲁斯政变（约前657年）起：琉卡斯、阿那克托里翁与安布拉基亚诸殖民地，佩里安德治下之波提狄亚、阿波罗尼亚、科西拉与埃皮道鲁斯，拖船道与科林斯陶器，至普萨美提科斯倒台（约前584年）止。')],
          W_COR, 'Corinth under the Cypselids c. 657–584 BCE (D5 a, F3)')

# ---- Pherae under its tyrants (D6 a; screening C013)
W_PHE = W + ';' + SPR
PHE = ADD({'name_en': 'Pherae', 'name_zh': '斐赖', 'qualifier_en': 'tyranny', 'qualifier_zh': '僭主政权', 'evidence_tier': 'A', 'wikidata': 'Q1330631', 'enwiki': 'Pherae',
           'founder_en': 'Lycophron I', 'founder_zh': '吕科弗隆一世'},
          [SP(-404, -352, 'circa', 'exact', 'probable', W_PHE, (
              'S250 C013; D6 a. Greek poleis count by F3 alone (I6): the tyrants of Pherae held Pagasae, the only true port of Thessaly, and the '
              'Pheraean dependants for more than 50 years and fought for power over all Thessaly from Lycophron\'s battle of 404 BCE (Xenophon, Hellenica '
              '2.3.4). Jason was elected tagus of the Thessalians (c. 374) and ruled all Thessaly with dependants in Macedon and Epirus, an army of about '
              '8,000 cavalry and 20,000 hoplites and alliances with Thebes and Amyntas III, until his murder (370): a phase. Alexander (369–358) kept Pherae, '
              'Pagasae and Magnesia against the Thessalian koinon and Thebes. Ends 352: after the Battle of the Crocus Field Lycophron II and Peitholaus '
              'surrendered Pherae to Philip II, elected archon of the Thessalians. Under D6 b it would be recorded `filter`.'), (
              'S250 C013；D6 a。希腊城邦仅以F3计（I6）：斐赖僭主自吕科弗隆前404年之战（色诺芬《希腊史》2.3.4）起据有色萨利唯一良港帕加塞及斐赖之属邦逾50年，并争夺全色萨利之权。'
              '伊阿宋约前374年当选色萨利人之塔戈斯，统治全色萨利，于马其顿与伊庇鲁斯有属邦，拥骑兵约8,000、重装步兵20,000，与底比斯及阿敏塔斯三世结盟，至前370年遇刺：为一阶段。'
              '亚历山大（前369—前358年）据斐赖、帕加塞与马格尼西亚，对抗色萨利同盟与底比斯。前352年终：番红花原之役后，吕科弗隆二世与佩托劳斯以斐赖降于当选色萨利人执政之腓力二世。'
              '依D6 b则录为`filter`。'))],
          [P(-404, -374, 'Lycophron and Jason at Pherae', '斐赖之吕科弗隆与伊阿宋',
             'From Lycophron\'s war for Thessaly (404): the tyranny at Pherae with Pagasae, the war with Larissa and Medius, Jason\'s mercenary army and the alliance with Polydamas of Pharsalus, until Jason\'s election as tagus (c. 374).',
             '自吕科弗隆争夺色萨利之战（前404年）起：据帕加塞之斐赖僭主政权，与拉里萨及墨狄乌斯之战，伊阿宋之雇佣军及与法萨卢斯之波吕达马斯结盟，至伊阿宋当选塔戈斯（约前374年）止。'),
           P(-374, -370, 'Jason as tagus of Thessaly', '伊阿宋任色萨利塔戈斯',
             'From Jason\'s election as tagus (c. 374): Thessaly united under one ruler with Macedonian and Epirote dependants, the alliance with Thebes and the mediation after Leuctra (371), until his murder at the Pythian festival (370).',
             '自伊阿宋当选塔戈斯（约前374年）起：色萨利统一于一人之下，马其顿与伊庇鲁斯为其属邦，与底比斯结盟并于留克特拉之役后居间调停（前371年），至其于皮提亚节前遇刺（前370年）止。',
             short=('Jason\'s rule of all Thessaly, a period of its own in historiography (Ph5, rare short phase)', '伊阿宋统治全色萨利，史学视为独立时期（Ph5罕见短阶段）')),
           P(-370, -352, 'Alexander and his successors', '亚历山大及其继承者',
             'From Jason\'s murder (370): Polydorus and Polyphron, Alexander\'s tyranny against the koinon and Thebes, Cynoscephalae (364), his piracy against Attica, Tisiphonus, Lycophron II and Peitholaus allied with Phocis, until the Crocus Field and the surrender to Philip II (352).',
             '自伊阿宋遇刺（前370年）起：波吕多鲁斯与波吕弗隆，亚历山大与色萨利同盟及底比斯为敌之僭主统治，库诺斯克法莱之役（前364年），劫掠阿提卡，提西弗努斯、吕科弗隆二世与佩托劳斯结盟福基斯，至番红花原之役与降腓力二世（前352年）止。')],
          W_PHE, 'Pherae under its tyrants c. 404–352 BCE (D6 a, F3)')

# ---- Mycenaean palace states (D4 a; screening C003) and Knossos (D3 a; screening C002)
MYC_NOTE = ('S250 C003; D4 a. Tier A by T-C7: a readable script decides tier A, and the palace has its own Linear B archive recording the administration of a '
            'territory, though no ruler is named with dates (the wanax and lawagetas appear as offices; no ruler rows, A.2). Fewer than ten palace states '
            'existed at once, so each is tested singly on I1–I4 (no filter). ')
MYC_NOTE_ZH = ('S250 C003；D4 a。依T-C7为A级：可释读之文字决定A级，该宫殿有自身之线形文字B档案，记录对一片领土之管理，惟未载有年代之统治者（瓦纳克斯与拉瓦格塔斯仅见为职位；'
               '不录统治者，A.2）。同时并存之宫殿国家不足十个，故逐一以I1—I4检验（不适用筛选）。')
W_MYC = W + ';' + PAL + ';' + KEL
PYL = ADD({'name_en': 'Pylos', 'name_zh': '皮洛斯', 'qualifier_en': 'Mycenaean kingdom', 'qualifier_zh': '迈锡尼王国', 'evidence_tier': 'A', 'wikidata': 'Q2047396', 'enwiki': 'Palace of Nestor'},
          [SP(-1400, -1180, 'circa', 'circa', 'disputed', W_MYC, MYC_NOTE + (
              'The Palace of Nestor at Ano Englianos governed Messenia: the archive of about 1,100 tablets, baked in the fire that destroyed the palace, records '
              'two provinces (the Hither and Further, of nine and seven districts) with about 240 sites, taxation, the bronze collection of tablet Jn 829, '
              'craftsmen, land tenure and coastal watchers. Dates are archaeological (the palace from LH IIIA, about 1400 BCE, to its destruction at the end '
              'of LH IIIB, about 1200–1180; some accounts give earlier fires). Under D4 b Pylos is the only Mycenaean palace state added.'),
              MYC_NOTE_ZH + ('阿诺恩格利亚诺斯之涅斯托尔宫统治美塞尼亚：约1,100块泥板为焚毁宫殿之大火烧成，记有两省（近省与远省，分九区与七区）及约240处地点、赋税、Jn 829号板之青铜征集、'
                             '工匠、土地占有与海岸守望。年代据考古（宫殿始于晚期希腊青铜IIIA期，约前1400年，毁于IIIB期末，约前1200—前1180年；亦有更早火灾之说）。依D4 b则仅增皮洛斯。'))],
          [P(-1400, -1180, 'Palace of Nestor', '涅斯托尔宫时期',
             'From the palace state of LH IIIA (c. 1400 BCE): the two provinces and sixteen districts of the Linear B archive, the wanax and lawagetas, the Griffin Warrior and tholos tombs, until the burning of the palace (c. 1180).',
             '自晚期希腊青铜IIIA期之宫殿国家（约前1400年）起：线形文字B档案所载之两省十六区，瓦纳克斯与拉瓦格塔斯，狮鹫武士墓与圆顶墓，至宫殿焚毁（约前1180年）止。',
             long_=('the palace period, dated only by archaeological phases (T-C3 for the dates)', '宫殿时期，仅能以考古分期断代（年代依T-C3）'))],
          W_MYC, 'Mycenaean kingdom of Pylos c. 1400–1180 BCE (D4 a, T-C7)')
MYK = ADD({'name_en': 'Mycenae', 'name_zh': '迈锡尼', 'evidence_tier': 'A', 'wikidata': 'Q132564', 'enwiki': 'Mycenae'},
          [SP(-1400, -1200, 'circa', 'circa', 'disputed', W_MYC, MYC_NOTE + (
              'The largest Mycenaean citadel, with the Lion Gate, the shaft graves and tholoi, a lower town and roads radiating to the Argolid, and 78 Linear B '
              'tablets with sealings from houses inside and outside the walls. Its king is often identified with the great king of Ahhiyawa of the Hittite '
              'letters (an alternative identification is Thebes; disputed, not entered). Tiryns and Midea may have been its dependants (recorded). Dates: the '
              'palace from about 1400 BCE to the destructions of about 1200. Under D4 b recorded `i4`.'),
              MYC_NOTE_ZH + ('最大之迈锡尼卫城，有狮子门、竖穴墓与圆顶墓、下城及辐射阿尔戈利斯之道路，并于城墙内外宅邸出土78块线形文字B泥板与封泥。其王常被比定为赫梯书信中阿希亚瓦之大王'
                             '（另说为底比斯；有争议，不录）。梯林斯与米狄亚或为其属邑（另作记录）。年代：宫殿约前1400年至约前1200年之毁坏。依D4 b则录为`i4`。'))],
          [P(-1400, -1200, 'Palatial Mycenae', '宫殿时期之迈锡尼',
             'From the palace of LH IIIA (c. 1400 BCE): the Treasury of Atreus, the Lion Gate and the enlarged citadel (c. 1250), the roads of the Argolid and contacts with Hatti (Ahhiyawa), until the destructions of about 1200.',
             '自晚期希腊青铜IIIA期之宫殿（约前1400年）起：阿特柔斯宝库，狮子门与扩建之卫城（约前1250年），阿尔戈利斯之道路及与赫梯之往来（阿希亚瓦），至约前1200年之毁坏止。',
             long_=('the palace period, dated only by archaeological phases (T-C3 for the dates)', '宫殿时期，仅能以考古分期断代（年代依T-C3）'))],
          W_MYC, 'Mycenae c. 1400–1200 BCE (D4 a, T-C7)')
THB = ADD({'name_en': 'Thebes', 'name_zh': '底比斯', 'qualifier_en': 'Mycenaean palace state', 'qualifier_zh': '迈锡尼宫殿国家', 'evidence_tier': 'A', 'wikidata': '', 'enwiki': ''},
          [SP(-1400, -1200, 'circa', 'circa', 'disputed', W_MYC, MYC_NOTE + (
              'The Kadmeion, the palace on the Cadmea, has yielded about 300 Linear B tablets and fragments (some 5% of the corpus; Pelopidou Street and the '
              'Arsenal) and inscribed stirrup jars; the place names show the palace controlled much of Boeotia and Euboea, with a harbour at Aulis. Dates: '
              'the palace from about 1400 BCE (the earliest mainland tablets) to the destruction of the Kadmeion about 1200. No article of its own in enwiki '
              '(the tablets have one: "Thebes tablets"). Under D4 b recorded `i4`.'),
              MYC_NOTE_ZH + ('卡德墨亚山上之宫殿卡德墨翁出土线形文字B泥板及残片约300件（约占全部文献5%；佩洛皮杜街与兵器库），并有带铭文之马镫罐；地名显示该宫殿控制彼奥提亚大部与优卑亚，'
                             '以奥利斯为港。年代：宫殿约前1400年（本土最早之泥板）至卡德墨翁约前1200年毁坏。英文维基无专条（泥板有专条“Thebes tablets”）。依D4 b则录为`i4`。'))],
          [P(-1400, -1200, 'Kadmeion', '卡德墨翁时期',
             'From the palace of LH IIIA (c. 1400 BCE): the Kadmeion\'s workshops and archive, control of Euboea and the harbour of Aulis, until the destruction of the palace (c. 1200).',
             '自晚期希腊青铜IIIA期之宫殿（约前1400年）起：卡德墨翁之作坊与档案，控制优卑亚与奥利斯港，至宫殿毁坏（约前1200年）止。',
             long_=('the palace period, dated only by archaeological phases (T-C3 for the dates)', '宫殿时期，仅能以考古分期断代（年代依T-C3）'))],
          W_MYC, 'Mycenaean Thebes c. 1400–1200 BCE (D4 a, T-C7)')
KNN = ADD({'name_en': 'Knossos', 'name_zh': '克诺索斯', 'qualifier_en': 'Neopalatial', 'qualifier_zh': '新宫殿期', 'evidence_tier': 'C', 'wikidata': 'Q173527', 'enwiki': 'Knossos'},
          [SP(-1700, -1450, 'circa', 'circa', 'disputed', W + ';' + KEL, (
              'S250 C002; D3 a. Evidence tier C (I4 v1.24): no readable contemporary record; hierarchy: the Knossos palace and town (the largest centre of '
              'Crete), the secondary palaces and the country houses (villas) and villages of north-central Crete; monuments: the rebuilt Palace of Minos with '
              'its central court, the Little Palace and the Royal Road; administration: Linear A tablets and sealings, standard weights and the palace '
              'magazines. The literature identifies centre-states on Crete (Knossos, Phaistos, Malia, Zakros) and most accounts of the Neopalatial period '
              '(MM III–LM IB) make Knossos the dominant one (T-C1); the other palaces are recorded. Ends c. 1450 with the LM IB destructions across the island; '
              'Knossos then passed to a Mycenaean Greek administration (the next polity). Under D3 b/c recorded `defer`.'), (
              'S250 C002；D3 a。证据等级C（I4 v1.24）：无可释读的同时代记载；聚落层级：克诺索斯宫殿与城镇（克里特最大中心）、次级宫殿及克里特中北部之乡间宅邸（别墅）与村落；'
              '纪念性建筑：重建之米诺斯宫及其中庭、小宫殿与王家大道；中央管理：线形文字A泥板与封泥、标准砝码与宫殿库房。学界识别出克里特之中心国家（克诺索斯、费斯托斯、马利亚、扎克罗斯），'
              '多数新宫殿期（中期米诺斯III—晚期米诺斯IB期）论述以克诺索斯为主导（T-C1）；其他宫殿另作记录。约前1450年终于全岛晚期米诺斯IB期之毁坏；克诺索斯其后归迈锡尼希腊人管理'
              '（下一政权）。依D3 b/c则录为`defer`。'))],
          [P(-1700, -1450, 'Neopalatial Knossos', '新宫殿期之克诺索斯',
             'From the rebuilding of the palaces (c. 1700 BCE): the Palace of Minos at its largest, Linear A administration and the villas, the Thera eruption, until the destructions of LM IB (c. 1450).',
             '自诸宫殿重建（约前1700年）起：规模最大之米诺斯宫，线形文字A行政与别墅，锡拉火山喷发，至晚期米诺斯IB期之毁坏（约前1450年）止。',
             long_=('the palace period, dated only by archaeological phases (T-C3)', '宫殿时期，仅能以考古分期断代（T-C3）'))],
          W + ';' + KEL, 'Neopalatial Knossos c. 1700–1450 BCE (D3 a, tier C)')
KNM = ADD({'name_en': 'Knossos', 'name_zh': '克诺索斯', 'qualifier_en': 'Mycenaean', 'qualifier_zh': '迈锡尼时期', 'evidence_tier': 'A', 'wikidata': '', 'enwiki': ''},
          [SP(-1450, -1375, 'circa', 'circa', 'disputed', W + ';' + KEL, (
              'S250 C002; D3 a. After the LM IB destructions (c. 1450 BCE) Knossos alone kept a palace, run in Mycenaean Greek: its archive of about 4,100 '
              'Linear B tablets, the largest, records a territory over central and western Crete (Phaistos, Kydonia and about a hundred place names), flocks '
              'of some 100,000 sheep, chariots and armour, and the wanax as an office (no ruler rows). A Greek administration replaced the Minoan one, so it is '
              'a new polity (§3.1, an outside takeover), tier A by T-C7. Ends with the fire that destroyed the palace, dated about 1375 BCE (LM IIIA1–2) by most; '
              'a minority dates the tablets to LM IIIB (c. 1200). Under D3 c recorded `defer`.'), (
              'S250 C002；D3 a。晚期米诺斯IB期毁坏（约前1450年）后，唯克诺索斯保有宫殿，以迈锡尼希腊语管理：其约4,100块线形文字B泥板为最大档案，记载克里特中部与西部之领土'
              '（费斯托斯、基多尼亚等约百处地名）、约十万只羊、战车与甲胄，瓦纳克斯仅见为职位（不录统治者）。希腊人管理取代米诺斯人管理，故为新政权（§3.1，外来接管），依T-C7为A级。'
              '终于焚毁宫殿之大火，多数学者定为约前1375年（晚期米诺斯IIIA1—2期）；少数将泥板定于IIIB期（约前1200年）。依D3 c则录为`defer`。'))],
          [P(-1450, -1375, 'Mycenaean Knossos', '迈锡尼时期之克诺索斯',
             'From the Mycenaean takeover after the LM IB destructions (c. 1450 BCE): the Linear B archive, the Room of the Chariot Tablets and the Throne Room, the warrior graves, until the burning of the palace (c. 1375).',
             '自晚期米诺斯IB期毁坏后之迈锡尼接管（约前1450年）起：线形文字B档案，战车泥板室与王座室，武士墓，至宫殿焚毁（约前1375年）止。')],
          W + ';' + KEL, 'Mycenaean Knossos c. 1450–1375 BCE (D3 a)')

for pid, en, zh, s, e, t, nen, nzh in [
        (BOE, 'Boeotian Confederacy', '彼奥提亚联邦', -447, -386, 'alternative', 'Koinon of the Boeotians', '彼奥提亚人共同体'),
        (BOE, 'Boeotian Confederacy', '彼奥提亚联邦', -379, -338, 'alternative', 'Koinon of the Boeotians', '彼奥提亚人共同体'),
        (CHA, 'Chalcidians in Thrace', '色雷斯之卡尔基狄克人', -432, -379, 'official', 'Koinon of the Chalcidians; also called the Olynthians', '卡尔基狄克人共同体；亦称奥林索斯人'),
        (CHA, 'Chalcidians in Thrace', '色雷斯之卡尔基狄克人', -375, -348, 'official', 'Koinon of the Chalcidians; also called the Olynthians', '卡尔基狄克人共同体；亦称奥林索斯人'),
        (ARC, 'Koinon of the Arcadians', '阿卡迪亚人共同体', -370, -362, 'official', 'Κοινὸν τῶν Ἀρκάδων', '阿卡迪亚人共同体'),
        (SPA, 'Lacedaemon', '拉刻代蒙', -930, -192, 'official', 'The state\'s own name; Sparta was its capital', '该国自称；斯巴达为其都城'),
        (KNN, 'Minoan Crete', '米诺斯克里特', -1700, -1450, 'historiographic', 'The culture\'s name (T-C2)', '文化名称（T-C2）')]:
    d.add_name(pid, t, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. legacy polities: fields and spans
d.set_polity(ATH, source=W, enwiki='Classical Athens', wikidata='Q844930')
d.set_polity(SPA, source=W, enwiki='Sparta', wikidata='Q5690', founder_en='Agis I', founder_zh='阿吉斯一世')
ST(ATH, 1, (
    'Dated from the first annual archon, Kreon: 683 BCE in the Marmor Parium and the tradition (683/2), 682/1 in Cadoux\'s reconstruction, which the '
    'ruler rows follow; the kings and the life and decennial archons listed from 1068 BCE are legendary (§3, rule 2). Athens governed Attica with '
    'Salamis (from about 600), and in the 5th century cleruchies and Lemnos, Imbros and Skyros; the allies of the Delian League (478–404) and the Second '
    'Athenian League (378–338) are not counted (alliances under a hegemon, I6). The Thirty, installed under Spartan arms (404–403), ruled eight months: '
    'not a gap (§3.3a). Ends 322: after the Lamian War Antipater imposed an oligarchy with a property qualification and a Macedonian garrison in '
    'Munychia (I2 T2). Athens was free again at times (287–262); the Hellenistic city is not a polity in the data.'), (
    '自首位年任执政官克瑞翁起算：帕罗斯石碑与传统作前683年（683/2），卡杜克斯之重建作682/1，统治者行从之；前1068年以来之国王及终身、十年任执政官属传说（§3规则2）。'
    '雅典治理阿提卡及萨拉米斯（约前600年起），前5世纪并有殖民屯田地及利姆诺斯、伊姆罗兹与斯基罗斯；提洛同盟（前478—前404年）与第二次雅典同盟（前378—前338年）之盟邦不计'
    '（霸主下之同盟，I6）。斯巴达武力扶立之三十人（前404—前403年）统治八个月：不计为中断（§3.3a）。前322年终：拉米亚战争后安提帕特强设有财产资格之寡头政体，并驻军穆尼基亚'
    '（I2 T2）。雅典其后时有自由（前287—前262年）；希腊化时代之城邦不收录。'), W + ';' + CAD, cert='probable', sp='exact', ep='exact')
ST(SPA, 1, (
    'Dated from Agis I (c. 930 BCE), eponym of the Agiad house, whom some modern scholars treat as possibly the first historical king (Huxley); the '
    'Heraclid kings before him are mythical (§3, rule 1: the traditional start kept, circa and disputed). Many early Eurypontids are probably later '
    'insertions (Soos, Prytanis, Eunomus; Cartledge), and there is little evidence for any king before the mid-6th century, so the rows before c. 560 '
    'are disputed. Two hereditary kings (Agiad and Eurypontid) ruled with the gerousia, the ephors and the assembly. Sparta held Laconia and, from the '
    'Messenian Wars, Messenia with its helots until 370/369; the allies of the Peloponnesian League (c. 550–366) are not counted (I6). After Sellasia '
    '(222) Antigonus III restored the ephors and left within days; Sparta joined his alliance and from 220 fought Macedon with the Aetolians (no gap). '
    'Ends 192: after Nabis\' murder by the Aetolians, Philopoemen forced Sparta into the Achaean League (I5: a member).'), (
    '自亚基斯家族之名祖亚基斯一世（约前930年）起算，部分今人视其或为首位史实国王（赫胥黎）；此前赫拉克勒斯后裔诸王属神话（§3规则1：保留传统起点，标约数与有争议）。'
    '早期欧里庞家族诸王多为后来插入（苏斯、普律塔尼斯、欧诺穆斯；卡特利奇），6世纪中叶以前之国王证据甚少，故约前560年以前各行均为有争议。两位世袭国王（亚基斯家族与欧里庞家族）'
    '与长老会、监察官及公民大会共治。斯巴达据有拉科尼亚，自美塞尼亚战争起并有美塞尼亚及其希洛人，至前370/369年；伯罗奔尼撒同盟（约前550—前366年）之盟邦不计（I6）。'
    '塞拉西亚之役（前222年）后安提柯三世恢复监察官，数日后离去；斯巴达加入其同盟，前220年起与埃托利亚人共抗马其顿（不计中断）。前192年终：纳比斯为埃托利亚人所杀后，'
    '菲洛波门迫斯巴达加入亚该亚同盟（I5：成员）。'), W + ';' + UVM, cert='disputed', sp='circa', ep='exact')

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words); Athens' anchor (D2 a)
PH = {}
PH[ATH] = d.rephase(ATH, [
    P(-683, -594, 'Eupatrid archonship', '贵族执政官时期',
      'From the first annual archon (683): the Eupatrid archons and the Areopagus, Cylon\'s attempted tyranny (632), Draco\'s laws (621/0), the war with Megara over Salamis, until Solon\'s archonship (594).',
      '自首位年任执政官（前683年）起：贵族执政官与战神山议事会，库隆谋僭主未遂（前632年），德拉古立法（前621/0年），与墨伽拉争夺萨拉米斯，至梭伦任执政官（前594年）止。'),
    P(-594, -546, 'From Solon to Peisistratus', '梭伦至庇西特拉图',
      'From Solon\'s archonship and reforms (594): the shaking-off of burdens, the property classes and the Council of Four Hundred, the years without archons (590, 586) and Damasias (582–580), Peisistratus\' two short tyrannies (561, c. 557), until his return after Pallene (546).',
      '自梭伦任执政官与改革（前594年）起：解负令、财产等级与四百人议事会，无执政官之年（前590、前586年）与达马西亚斯（前582—前580年），庇西特拉图两度短暂僭政（前561年、约前557年），至其于帕勒涅之役后复归（前546年）止。'),
    P(-546, -510, 'Peisistratid tyranny', '庇西特拉图家族僭主统治',
      'From Peisistratus\' victory at Pallene (546): the tyranny of Peisistratus and, from 527, Hippias, with the archonship kept and filled by their allies, the Panathenaea and the Dionysia, Hipparchus\' murder (514), until Hippias\' expulsion by Cleomenes I of Sparta (510).',
      '自庇西特拉图于帕勒涅之役获胜（前546年）起：庇西特拉图及前527年起希庇阿斯之僭主统治，保留执政官职而由其党羽出任，泛雅典娜节与酒神节，希帕库斯遇刺（前514年），至斯巴达之克莱奥美涅斯一世逐希庇阿斯（前510年）止。'),
    P(-510, -479, 'Cleisthenes and the Persian Wars', '克里斯提尼改革与希波战争',
      'From Hippias\' expulsion (510): Cleisthenes\' reforms (508/7) and the ten tribes, victory over Boeotia and Chalcis (506), the ten strategoi (501), the Ionian Revolt, Marathon (490), ostracism and Themistocles\' fleet from Laurion silver (483), the Persian sack of Athens and Salamis (480), until Plataea and Mycale (479).',
      '自逐希庇阿斯（前510年）起：克里斯提尼改革（前508/7年）与十部落，胜彼奥提亚与卡尔基斯（前506年），十将军（前501年），伊奥尼亚起事，马拉松之役（前490年），陶片放逐与地米斯托克利以劳里昂银建舰队（前483年），波斯焚雅典与萨拉米斯海战（前480年），至普拉提亚与米卡勒之役（前479年）止。'),
    P(-479, -404, 'Delian League and the Peloponnesian War', '提洛同盟与伯罗奔尼撒战争',
      'From Plataea and Mycale (479): the Delian League (478) and its treasury moved to Athens (454), Ephialtes\' reforms (462), Pericles and the Parthenon, the Peloponnesian War (431), the plague, the Sicilian expedition (415–413), the Four Hundred (411, four months), until the surrender of Athens (404).',
      '自普拉提亚与米卡勒之役（前479年）起：提洛同盟（前478年）及其金库迁至雅典（前454年），埃菲阿尔特改革（前462年），伯里克利与帕特农神庙，伯罗奔尼撒战争（前431年），瘟疫，西西里远征（前415—前413年），四百人政权（前411年，四个月），至雅典投降（前404年）止。'),
    P(-404, -378, 'Restored democracy', '民主制恢复时期',
      'From the surrender (404): the Thirty under Spartan arms (eight months), the democracy restored in Eucleides\' archonship (403), Socrates\' trial (399), the Corinthian War and the Long Walls rebuilt, the King\'s Peace (387), until the Second Athenian League (378).',
      '自投降（前404年）起：斯巴达武力下之三十人政权（八个月），欧克莱德斯任执政官时恢复民主（前403年），苏格拉底受审（前399年），科林斯战争与重建长墙，《大王和约》（前387年），至第二次雅典同盟（前378年）止。'),
    P(-378, -338, 'Second Athenian League', '第二次雅典同盟时期',
      'From the charter of the Second Athenian League (378): the naval victory at Naxos (376), the Samos cleruchy (365), the Social War (357–355) that broke the league, Eubulus\' finances, the wars with Philip II and the Peace of Philocrates (346), until Chaeronea (338).',
      '自第二次雅典同盟宪章（前378年）起：纳克索斯海战胜利（前376年），萨摩斯殖民屯田（前365年），瓦解同盟之同盟战争（前357—前355年），欧布卢斯之财政，与腓力二世之战及菲洛克拉底和约（前346年），至喀罗尼亚之役（前338年）止。'),
    P(-338, -322, 'From Chaeronea to the Lamian War', '喀罗尼亚之役至拉米亚战争',
      'From Chaeronea (338): Athens in the League of Corinth, Lycurgus\' finances, buildings and the ephebeia, Oropos regained, the Harpalus affair (324), until the Lamian War and Antipater\'s oligarchy and garrison (322).',
      '自喀罗尼亚之役（前338年）起：雅典加入科林斯同盟，吕库古之财政、建筑与青年军训，收复奥罗波斯，哈帕卢斯事件（前324年），至拉米亚战争与安提帕特之寡头政体及驻军（前322年）止。')], source=W + ';' + CAD)
# D2 a: the rubric anchor no. 19 (P00041-02, 593–404 BCE) keeps its ID on the classical democratic core, 479–404 BCE (S195 precedent: an anchor phase keeps its ID)
anchor_new = PH[ATH][4]
assert anchor_new != 'P00041-02' and not any(p['phase_id'] == 'P00041-02' for p in d.t['phases'])
row_ = next(p for p in d.t['phases'] if p['phase_id'] == anchor_new)
row_['phase_id'] = 'P00041-02'
d._note('set_phase', anchor_new, f'phase_id {anchor_new} -> P00041-02: rubric anchor no. 19 kept on the new phase 479–404 BCE (D2 a; S195 precedent)', W)
d._touch('phases')
PH[ATH][4] = 'P00041-02'
PH[SPA] = d.rephase(SPA, [
    P(-930, -743, 'Early kings', '早期诸王时期',
      'From Agis I (c. 930): the Agiad and Eurypontid kings of the tradition, the union of the four villages and the conquest of Amyclae, the Lycurgan order of the tradition, until the First Messenian War (c. 743).',
      '自亚基斯一世（约前930年）起：传统所载之亚基斯与欧里庞两家诸王，四村联合与征服阿米克莱，传统所载之吕库古体制，至第一次美塞尼亚战争（约前743年）止。',
      long_=('the tradition gives no datable turning point before the First Messenian War', '第一次美塞尼亚战争之前传统未载可确定年代之转折')),
    P(-743, -668, 'Messenian Wars', '美塞尼亚战争时期',
      'From the First Messenian War (c. 743–724): the conquest of Messenia and the helots, the founding of Taras (c. 706), Tyrtaeus and the Second Messenian War, until the fall of Eira (c. 668).',
      '自第一次美塞尼亚战争（约前743—前724年）起：征服美塞尼亚与希洛人，建塔拉斯（约前706年），提尔泰奥斯与第二次美塞尼亚战争，至埃拉陷落（约前668年）止。'),
    P(-668, -550, 'After the Messenian Wars', '美塞尼亚战争之后',
      'From the fall of Eira (c. 668): the Great Rhetra and the ephorate, the agoge and the common messes, Chilon, the wars with Argos and Tegea (the Battle of the Fetters), until the alliance with Tegea (c. 550).',
      '自埃拉陷落（约前668年）起：大瑞特拉与监察官制，公民教育与共餐，喀隆，与阿尔戈斯及泰耶阿之战（锁链之役），至与泰耶阿结盟（约前550年）止。'),
    P(-550, -479, 'Peloponnesian League and the Persian Wars', '伯罗奔尼撒同盟与希波战争',
      'From the alliance with Tegea (c. 550): the Peloponnesian League, the Battle of the Champions (c. 546), Cleomenes I at Athens (510–506) and Sepeia (494), Thermopylae (480), until Plataea (479).',
      '自与泰耶阿结盟（约前550年）起：伯罗奔尼撒同盟，三百勇士之战（约前546年），克莱奥美涅斯一世干预雅典（前510—前506年）与塞佩亚之役（前494年），温泉关之役（前480年），至普拉提亚之役（前479年）止。'),
    P(-479, -404, 'Rivalry with Athens', '与雅典争衡',
      'From Plataea (479): Pausanias and the Hellenic League, the earthquake and the helot revolt (464), the First Peloponnesian War and the Thirty Years\' Peace (446/5), the Peloponnesian War (431), Lysander and Persian gold, until the surrender of Athens (404).',
      '自普拉提亚之役（前479年）起：鲍萨尼阿斯与希腊同盟，地震与希洛人起事（前464年），第一次伯罗奔尼撒战争与三十年和约（前446/5年），伯罗奔尼撒战争（前431年），吕山德与波斯金钱，至雅典投降（前404年）止。'),
    P(-404, -371, 'Spartan hegemony', '斯巴达霸权',
      'From the surrender of Athens (404): harmosts and decarchies, Agesilaus II in Asia, the Corinthian War and the King\'s Peace (387), the seizure of the Cadmea (382) and the Olynthian War, until Leuctra (371).',
      '自雅典投降（前404年）起：驻防官与十人团，阿格西劳斯二世出征亚洲，科林斯战争与《大王和约》（前387年），夺取卡德墨亚（前382年）与奥林索斯战争，至留克特拉之役（前371年）止。'),
    P(-371, -338, 'From Leuctra', '留克特拉之役以后',
      'From Leuctra (371): the Theban invasions, Messenia freed (370/369) and Megalopolis founded, the end of the Peloponnesian League, Mantinea (362), Archidamus III, until Philip II ravaged Laconia after Chaeronea (338).',
      '自留克特拉之役（前371年）起：底比斯入侵，美塞尼亚获解放（前370/369年）与大城建立，伯罗奔尼撒同盟终结，曼丁尼亚之役（前362年），阿尔基达穆斯三世，至喀罗尼亚之役后腓力二世蹂躏拉科尼亚（前338年）止。'),
    P(-338, -245, 'Sparta beside the Macedonian kingdoms', '马其顿诸王国之侧的斯巴达',
      'From Chaeronea (338): Agis III\'s war and defeat at Megalopolis (331), Areus I\'s monarchy and coinage, Pyrrhus at Sparta (272), the Chremonidean War (267–261), until Agis IV\'s accession (245).',
      '自喀罗尼亚之役（前338年）起：阿吉斯三世之战与大城之败（前331年），阿雷乌斯一世之君权与铸币，皮洛士攻斯巴达（前272年），克瑞摩尼德斯战争（前267—前261年），至亚基斯四世即位（前245年）止。'),
    P(-245, -227, 'Agis IV and Cleomenes III', '亚基斯四世与克里昂米尼三世',
      'From Agis IV\'s accession (245): his programme of debt cancellation and land redistribution and his execution (241), Leonidas II\'s return, Cleomenes III\'s war with the Achaean League (229), until his coup against the ephors (227).',
      '自亚基斯四世即位（前245年）起：其免债与重分土地之计划及被处死（前241年），列奥尼达斯二世复位，克里昂米尼三世与亚该亚同盟之战（前229年），至其对监察官发动政变（前227年）止。'),
    P(-227, -222, 'Cleomenean revolution', '克里昂米尼革命',
      'From Cleomenes III\'s coup (227): the ephors killed, debts cancelled, land redistributed and perioikoi enrolled, Eucleidas made co-king, victories over the Achaeans and Argos taken (225), until Sellasia (222).',
      '自克里昂米尼三世政变（前227年）起：杀监察官，免债、重分土地并吸收庇里阿西人入籍，立欧克莱达斯为共治王，屡败亚该亚人并取阿尔戈斯（前225年），至塞拉西亚之役（前222年）止。',
      short=('a change of government type (Ph2)', '政体类型改变（Ph2）')),
    P(-222, -210, 'From Sellasia', '塞拉西亚之役以后',
      'From Sellasia (222): Antigonus III in Sparta and the ephors restored, no kings until 219, then Agesipolis III and Lycurgus, war against Macedon with the Aetolians (220–217), until Machanidas took power (210).',
      '自塞拉西亚之役（前222年）起：安提柯三世入斯巴达并恢复监察官，至前219年无王，其后阿格西波利斯三世与吕库古，与埃托利亚人共抗马其顿（前220—前217年），至马卡尼达斯掌权（前210年）止。'),
    P(-210, -192, 'Machanidas and Nabis', '马卡尼达斯与纳比斯',
      'From Machanidas\' rule as regent for Pelops (210): his death at Mantinea (207), Nabis\' revolution and new citizens, Argos held (197–195), the war with Rome (195), until Nabis\' murder and Sparta\'s enrolment in the Achaean League (192).',
      '自马卡尼达斯以佩洛普斯摄政身份掌权（前210年）起：其死于曼丁尼亚之役（前207年），纳比斯之革命与新公民，据阿尔戈斯（前197—前195年），对罗马之战（前195年），至纳比斯遇刺与斯巴达被纳入亚该亚同盟（前192年）止。')], source=W + ';' + UVM)

# ------------------------------------------------------------------ 4. RULERS (every legacy row against the enwiki lists and an independent list; a source on every row)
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
MON, HOS, EFF = 'monarch', 'head_of_state', 'effective_ruler'
C, PR, DI = 'certain', 'probable', 'disputed'

# ---- Athens: the eponymous archons, enwiki "Eponymous archon" (list of archons of Athens; to 481/0 after Cadoux 1948), years written y/y−1 BCE as start −y, end −(y−1)
LA = ('enwiki "Eponymous archon" (list of archons of Athens)', '英文维基“名年执政官”（雅典执政官列表）')
W_AR = W + ';' + CAD
ENW = ('682:Creon;681:Lysiades;680:Tlesias;671:Leostratus;669:Pisistratus;668:Autosthenes;664:Miltiades;659:Miltiades;645:Dropides;639:Damasias;'
       '634:Epaenetus;632:Megacles;624:Aristaechmus;615:Heniochides;605:Aristocles;600:Critias;597:Cypselus;596:Telecles;595:Philombrotus;594:Solon;'
       '593:Dropides;592:Eucrates;591:Simon;589:Phormion;588:Philippus;582:Damasias;581:Damasias;577:Archestratidas;570:Aristomenes;566:Hippocleides;'
       '561:Comeas;560:Hegestratus;556:Hegesias;555:Euthidemus;548:Erxicleides;547:Thespius;546:Phormion;533:Thericles;528:Philoneus;527:Onetor;'
       '526:Hippias;525:Cleisthenes;524:Miltiades;523:Calliades;522:Pisistratus;518:Hebron;511:Harpactides;510:Scamandrius;509:Lysagoras;508:Isagoras;'
       '507:Alcmeon;504:Acestorides;501:Hermocreon;500:Smyrus;497:Archias;496:Hipparchus;495:Philippus;494:Pythocritus;493:Themistocles;492:Diognetus;'
       '491:Hybrilides;490:Phaenippus;489:Aristides;488:Anchises;487:Telesinus;485:Philocrates;484:Leostratus;483:Nicodemus;481:Hypsichides;'
       '480:Calliades;479:Xanthippus;478:Timosthenes;477:Adimantus;476:Phaedon;475:Dromoclides;474:Acestorides;473:Menon;472:Chares;471:Praxiergus;'
       '470:Demotion;469:Apsephion;468:Theagenides;467:Lysistratus;466:Lysanias;465:Lysitheus;464:Archedemides;463:Tlepolemus;462:Conon;461:Euthippus;'
       '460:Phrasicles;459:Philocles;458:Habron;457:Mnesitheides;456:Callias;455:Sosistratus;454:Ariston;453:Lysicrates;452:Chairephanes;451:Antidotus;'
       '450:Euthydemus;449:Pedieus;448:Philiscus;447:Timarchides;446:Callimachus;445:Lysimachides;444:Praxiteles;443:Lysanias;442:Diphilus;441:Timocles;'
       '440:Morychides;439:Glaucinus;438:Theodorus;437:Euthymenes;436:Lysimachus;435:Antiochides;434:Crates;433:Apseudes;432:Pythodorus;431:Euthydemus;'
       '430:Apollodorus;429:Epameinon;428:Diotimus;427:Eucles;426:Euthynos;425:Stratocles;424:Isarchus;423:Amynias;422:Alcaeus;421:Aristion;420:Astyphilus;'
       '419:Archias;418:Antiphon;417:Euphemus;416:Arimnestus;415:Charias;414:Tisandrus;413:Cleocritus;412:Callias Scambonides;411:Mnasilochus;'
       '410:Glaucippus;409:Diocles;408:Euctemon;407:Antigenes;406:Callias Angelides;405:Alexias;404:Pythodorus;403:Eucleides;402:Micon;401:Xenaenetus;'
       '400:Laches;399:Aristocrates;398:Euthycles;397:Souniades;396:Phormion;395:Diophantus;394:Eubulides;393:Demostratus;392:Philocles;391:Nicoteles;'
       '390:Demostratus;389:Antipater;388:Pyrgion;387:Theodotus;386:Mystichides;385:Dexitheus;384:Dieitrephes;383:Phanostratus;382:Euandrus;381:Demophilus;'
       '380:Pytheas;379:Nicon;378:Nausinicus;377:Calleas;376:Charisander;375:Hippodamas;374:Socratides;373:Asteius;372:Alcisthenes;371:Phrasicleides;'
       '370:Dysnicetus;369:Lysistratus;368:Nausigenes;367:Polyzelus;366:Cephisodorus;365:Chion;364:Timocrates;363:Charicleides;362:Molon;361:Nicophemus;'
       '360:Callimedes;359:Eucharistus;358:Cephisodotus;357:Agathocles;356:Elpines;355:Callistratus;354:Diotimus;353:Thudemus;352:Aristodemus;351:Theellus;'
       '350:Apollodorus;349:Callimachus;348:Theophilus;347:Themistocles;346:Archias;345:Eubulus;344:Lyciscus;343:Pythodotus;342:Sosigenes;341:Nicomachus;'
       '340:Theophrastus;339:Lysimachides;338:Chaerondas;337:Phrynichus;336:Pythodelus;335:Euaenetus;334:Ctesicles;333:Nicocrates;332:Nicetes;331:Aristophanes;'
       '330:Aristophon;329:Cephisophon;328:Euthycritus;327:Hegemon;326:Chremes;325:Anticles;324:Hegesias;323:Cephisodorus;322:Philocles')
ENW = [(int(y), n) for y, n in (x.split(':') for x in ENW.split(';'))]
# Spellings: the enwiki list's Latinised forms, with these regularisations (the list's own variants are noted on the rows): Ciphisodorus → Cephisodorus,
# Callimides → Callimedes, Diotemus → Diotimus, Euthicritus → Euthycritus, Pythodelos → Pythodelus, Demostratos → Demostratus, Komeas → Comeas,
# "Aristides the Just" → Aristides (A.5: no epithet; the epithet as alternative name).
ZH_NEW = {(681, 'Lysiades'): '吕西亚德斯', (659, 'Miltiades'): '米尔提亚德斯', (591, 'Simon'): '西蒙', (589, 'Phormion'): '弗尔米翁', (560, 'Hegestratus'): '赫格斯特拉图斯',
          (556, 'Hegesias'): '赫格西亚斯', (555, 'Euthidemus'): '欧提德穆斯', (548, 'Erxicleides'): '厄尔克西克莱德斯', (547, 'Thespius'): '忒斯皮乌斯', (546, 'Phormion'): '弗尔米翁',
          (533, 'Thericles'): '忒里克勒斯', (518, 'Hebron'): '赫布隆', (510, 'Scamandrius'): '斯卡曼德里乌斯', (509, 'Lysagoras'): '吕萨戈拉斯', (508, 'Isagoras'): '伊萨戈拉斯',
          (507, 'Alcmeon'): '阿尔克迈翁', (504, 'Acestorides'): '阿刻斯托里德斯', (501, 'Hermocreon'): '赫尔莫克瑞翁', (500, 'Smyrus'): '斯密鲁斯'}
XN = {682: ('Creon (Kreon), the first annual archon; 682/1 in Cadoux, 683/2 in the Marmor Parium and Develin (the span start)', '克瑞翁，首位年任执政官；卡杜克斯作682/1，帕罗斯石碑与德夫林作683/2（时段起点）'),
      634: ('Cadoux doubts the entry, which rests on an obscure passage of Hippys of Rhegion (the legacy row had 636)', '卡杜克斯疑此条，其据为利吉翁之希皮斯一段晦涩文字（原行作636年）'),
      624: ('Draco\'s laws are dated to his archonship in the Athenian Constitution (the legacy row had 621)', '《雅典政制》将德拉古立法系于其任内（原行作621年）'),
      594: ('Solon\'s reforms', '梭伦改革'), 592: ('the legacy row had 591', '原行作591年'), 582: ('Damasias held the archonship two years and two months (582/1–580), then was expelled; the years 580/79 and 579/8 had a board of ten', '达马西亚斯任执政官两年零两月（582/1—580年）后被逐；580/79与579/8年由十人委员会共任'),
      581: ('second year of Damasias\' archonship', '达马西亚斯任期第二年'), 561: ('Peisistratus first seized the tyranny in his year (Athenian Constitution); the legacy row had 562', '《雅典政制》载庇西特拉图于其任内首次僭政；原行作562年'),
      518: ('reading uncertain (Cadoux)', '读法不确（卡杜克斯）'), 500: ('reading uncertain (Cadoux)', '读法不确（卡杜克斯）'),
      489: ('Aristides the Just', '公正者阿里斯泰德斯'), 411: ('archon of the Four Hundred for about two months, then replaced by Theopompus', '四百人政权之执政官，约两个月后由忒奥庞普斯接替'),
      404: ('archon under the Thirty; the year was later called a year of anarchy', '三十人政权下之执政官；此年后称无政府之年'), 403: ('the democracy restored', '民主制恢复'),
      322: ('archon when the Lamian War ended; Antipater\'s oligarchy began in his year (row clipped to the span, A.7)', '拉米亚战争结束时之执政官；安提帕特之寡头政体始于其任内（依A.7截至时段）')}
VAR = {397: 'Suniades', 384: 'Diotrephes', 411: 'Mnesilochus', 366: 'Ciphisodorus', 360: 'Callimides', 354: 'Diotemus', 328: 'Euthicritus', 336: 'Pythodelos', 393: 'Demostratos', 561: 'Komeas'}
def norm(s):
    s = s.lower().replace('k', 'c').replace('os', 'us').replace('ph', 'f').replace('ai', 'ae').replace('ei', 'i').replace('y', 'i')
    return s[:4]
leg_arch = sorted([r for r in d.rulers(ATH) if r['title_id'] == ARCH], key=lambda r: -int(r['start']))
ALIAS = {'R000583': 'Souniades', 'R000596': 'Dieitrephes', 'R000569': 'Mnasilochus'}
FIX = {'R000444': 682, 'R000445': 681, 'R000453': 634, 'R000455': 624, 'R000465': 592, 'R000472': 561}
taken = set()
for r in leg_arch:
    y = FIX.get(r['ruler_id'], -int(r['start']))
    if r['ruler_id'] == 'R000457':          # Phrynon (607/6): not an archon in Cadoux's list or the enwiki list (an Olympic victor and general of the 630s–600s)
        d.delete_ruler('R000457', reason='Phrynon is not in the archon list (Cadoux 1948; enwiki "Eponymous archon"): an Olympic victor (636) and general against Mytilene, not an archon', source=W_AR)
        continue
    cand = [n for yy, n in ENW if yy == y and (norm(n) == norm(r['name_en']) or ALIAS.get(r['ruler_id']) == n)]
    assert len(cand) == 1, (r['ruler_id'], r['name_en'], y, cand)
    taken.add((y, cand[0]))
    xe, xz = XN.get(y, ('', ''))
    var = VAR.get(y)
    if var:
        xe, xz = (xe + '; ' if xe else '') + f'also spelled {var}', (xz + '；' if xz else '') + f'亦拼作{var}'
    e = -322 if y == 322 else (-411 if y == 411 else -(y - 1))
    cert = C if y <= 480 else (DI if y in (634, 518, 500) else PR)
    alt = ('Aristides the Just', '公正者阿里斯泰德斯') if y == 489 else ('', '')
    R(ATH, r['ruler_id'], 'Aristides' if y == 489 else cand[0], None, -y, e, ARCH, HOS, cert=cert, x_en=(f'archon {y}/{y - 1} BCE' + (f'; {xe}' if xe else '')),
      x_zh=(f'前{y}/{y - 1}年执政官' + (f'；{xz}' if xz else '')), alt_en=alt[0], alt_zh=alt[1], src=W_AR, lst=LA)
for y, n in ENW:
    if (y, n) in taken:
        continue
    zh = ZH_NEW.get((y, n))
    assert zh, (y, n)
    xe, xz = XN.get(y, ('', ''))
    cert = DI if y in (634, 518, 500) else PR
    R(ATH, None, n, zh, -y, -(y - 1), ARCH, HOS, cert=cert, x_en=f'archon {y}/{y - 1} BCE (added: in the list, missing from the legacy rows)' + (f'; {xe}' if xe else ''),
      x_zh=f'前{y}/{y - 1}年执政官（补入：见于列表而原数据缺）' + (f'；{xz}' if xz else ''), src=W_AR, lst=LA)
R(ATH, None, 'Theopompus', '忒奥庞普斯', -411, -410, ARCH, HOS, cert=PR, x_en='archon 411/0 BCE after Mnasilochus was deposed with the Four Hundred (added)',
  x_zh='四百人政权倒台、姆纳西洛科斯被免后之前411/0年执政官（补入）', src=W_AR, lst=LA)
# the tyrants (D1 a: effective rulers beside the archons, who were still appointed; enwiki "Pisistratus", "Hippias (tyrant)")
LT = ('enwiki "Pisistratus" and "Hippias (tyrant)"; Athenian Constitution 14–19', '英文维基“庇西特拉图”与“希庇阿斯（僭主）”；《雅典政制》14—19')
R(ATH, 'R000473', 'Pisistratus', None, -561, -560, TYR, EFF, cert=PR, sp='circa', ep='circa', x_en='first tyranny in Comeas\' archonship (561/0), expelled about five years later in most reconstructions (the "late 560s")',
  x_zh='首度僭政于科美亚斯任执政官时（561/0年），多数重建认为约五年后被逐（“560年代后期”）', src=W_AR, lst=LT)
R(ATH, 'R000474', 'Pisistratus', None, -557, -556, TYR, EFF, cert=DI, sp='circa', ep='circa', x_en='second short tyranny after the marriage alliance with Megacles (the "early 550s"); the legacy row had 559–556; the chronology of Athenian Constitution 14–15 is disputed',
  x_zh='与麦伽克勒斯联姻后之第二次短暂僭政（“550年代初”）；原行作559—556年；《雅典政制》14—15之年代有争议', src=W_AR, lst=LT)
R(ATH, 'R000475', 'Pisistratus', None, -546, -527, TYR, EFF, cert=PR, x_en='third tyranny from the victory at Pallene (546) to his death in Philoneus\' archonship (528/7)',
  x_zh='自帕勒涅之役获胜（前546年）至其卒于菲洛涅乌斯任执政官时（528/7年）之第三次僭政', src=W_AR, lst=LT)
R(ATH, 'R000478', 'Hippias', None, -527, -510, TYR, EFF, cert=C, x_en='tyrant from his father\'s death to his expulsion by Cleomenes I (510); his brother Hipparchus, murdered 514, may have shared power',
  x_zh='自其父卒至为克莱奥美涅斯一世所逐（前510年）为僭主；其弟希帕库斯（前514年遇刺）或曾共掌权力', src=W_AR, lst=LT)

# ---- Sparta: enwiki "List of kings of Sparta" (dates c.; the early kings after Apollodorus) with the University of Vermont list (UVM) for the 6th century on
LS = ('enwiki "List of kings of Sparta"', '英文维基“斯巴达国王列表”')
W_SP = W + ';' + UVM
AG, EU = ('Agiad', '亚基斯家族'), ('Eurypontid', '欧里庞家族')
def K(rid, en, zh, s, e, h, cert, sp='circa', ep='circa', xe='', xz='', role=MON, title=KING, alt=('', '')):
    R(SPA, rid, en, zh, s, e, title, role, cert=cert, sp=sp, ep=ep, x_en=f'{h[0]}' + (f'; {xe}' if xe else ''), x_zh=f'{h[1]}' + (f'；{xz}' if xz else ''),
      src=W_SP, lst=LS, alt_en=alt[0], alt_zh=alt[1])
LEGEND = ('the reign dates are those of the tradition (Apollodorus via Eusebius), not historical', '在位年代系传统所载（阿波罗多鲁斯经尤西比乌斯），非史实')
FICT = ('likely a later insertion in the Eurypontid list (Cartledge)', '可能为后来插入欧里庞家族王表者（卡特利奇）')
K('R001057', 'Agis I', None, -930, -900, AG, DI, xe='eponym of the Agiad house; ' + LEGEND[0], xz='亚基斯家族之名祖；' + LEGEND[1])
K('R001058', 'Soos', None, '', -890, EU, DI, xe='son of Procles, father of Eurypon (enwiki gives only c. 890); ' + FICT[0], xz='普罗克勒斯之子、欧里庞之父（英文维基仅作约前890年）；' + FICT[1])
K('R001059', 'Echestratus', None, -900, -870, AG, DI, xe=LEGEND[0], xz=LEGEND[1])
K('R001060', 'Eurypon', None, -890, -860, EU, DI, xe='eponym of the Eurypontid house; ' + FICT[0], xz='欧里庞家族之名祖；' + FICT[1])
K('R001061', 'Labotas', None, -870, -840, AG, DI, xe=LEGEND[0], xz=LEGEND[1])
K('R001062', 'Prytanis', None, -860, -830, EU, DI, xe=FICT[0], xz=FICT[1])
K('R001063', 'Doryssus', None, -840, -820, AG, DI, xe=LEGEND[0], xz=LEGEND[1])
K('R001064', 'Polydectes', None, -830, -800, EU, DI, xe=LEGEND[0], xz=LEGEND[1])
K('R001065', 'Agesilaus I', None, -820, -790, AG, DI, xe=LEGEND[0], xz=LEGEND[1])
K('R001066', 'Eunomus', None, -800, -780, EU, DI, xe=FICT[0], xz=FICT[1])
K('R001067', 'Archelaus', None, -790, -760, AG, DI, xe=LEGEND[0], xz=LEGEND[1])
K('R001068', 'Charilaus', None, -780, -750, EU, DI, xe='perhaps the first historical Eurypontid (Cartledge)', xz='或为首位史实之欧里庞家族国王（卡特利奇）')
K('R001069', 'Teleclus', None, -760, -740, AG, DI, xe='killed by the Messenians', xz='为美塞尼亚人所杀')
K('R001070', 'Nicander', None, -750, -725, EU, DI, xe='the legacy row ended 720', xz='原行止于前720年')
K('R001071', 'Alcamenes', None, -740, -700, AG, DI, xe='the First Messenian War begins', xz='第一次美塞尼亚战争开始')
K('R001072', 'Theopompus', None, -725, -675, EU, DI, xe='the First Messenian War; named by Tyrtaeus; the legacy row began 720', xz='第一次美塞尼亚战争；见于提尔泰奥斯诗；原行始于前720年')
K('R001073', 'Polydorus', None, -700, -665, AG, DI, xe='the First Messenian War ends', xz='第一次美塞尼亚战争结束')
K('R001074', 'Anaxandridas I', None, -675, -660, EU, DI, xe='Herodotus VIII.131 (D8 a; Pausanias omits him); the legacy row ended 645', xz='希罗多德VIII.131（D8 a；鲍萨尼阿斯未载）；原行止于前645年')
K('R001075', 'Eurycrates', None, -665, -640, AG, DI)
K('R001080', 'Archidamus I', None, -660, -645, EU, DI, xe='Herodotus\' order (D8 a); Pausanias places him c. 600–575 after Zeuxidamus and Anaxidamus', xz='依希罗多德之序（D8 a）；鲍萨尼阿斯置于约前600—前575年，在宙克西达穆斯与阿那克西达穆斯之后')
d.delete_ruler('R001076', reason='Zeuxidamus belongs to Pausanias\' Eurypontid line (III.7.5–6); Herodotus\' line is followed (D8 a; enwiki gives both)', source=W_SP)
d.delete_ruler('R001078', reason='Anaxidamus belongs to Pausanias\' Eurypontid line (III.7.5–6); Herodotus\' line is followed (D8 a; enwiki gives both)', source=W_SP)
K(None, 'Anaxilas', '阿那克西拉斯', -645, -625, EU, DI, xe='Herodotus VIII.131 (D8 a; added)', xz='希罗多德VIII.131（D8 a；补入）')
K('R001077', 'Anaxander', None, -640, -615, AG, DI)
K(None, 'Leotychidas I', '列奥图基达斯一世', -625, -600, EU, DI, xe='Herodotus VIII.131 (D8 a; added)', xz='希罗多德VIII.131（D8 a；补入）')
K('R001079', 'Eurycratides', None, -615, -590, AG, DI, xe='the legacy spelling was Eurycratidas', xz='原拼写作Eurycratidas')
K(None, 'Hippocratidas', '希波克拉提达斯', -600, -575, EU, DI, xe='Herodotus VIII.131 (D8 a; added); great-grandfather of Leotychidas II', xz='希罗多德VIII.131（D8 a；补入）；列奥图基达斯二世之曾祖')
K('R001081', 'Leon', None, -590, -560, AG, DI)
K('R001082', 'Agasicles', None, -575, -550, EU, PR, xe='contemporary with Leon; c. 575–550 also in UVM', xz='与列昂同时；UVM亦作约前575—前550年')
K('R001083', 'Anaxandridas II', None, -560, -520, AG, PR, xe='the Battle of the Fetters; c. 560–520 also in UVM', xz='锁链之役；UVM亦作约前560—前520年')
K('R001084', 'Ariston', None, -550, -515, EU, PR, xe='c. 550–515 also in UVM', xz='UVM亦作约前550—前515年')
K('R001085', 'Cleomenes I', None, -520, -490, AG, PR, xe='c. 520–490 also in UVM', xz='UVM亦作约前520—前490年')
K('R001086', 'Demaratus', None, -515, -491, EU, PR, ep='exact', xe='deposed (491), fled to Persia', xz='被废黜（前491年），逃往波斯')
K('R001087', 'Leotychidas II', None, -491, -469, EU, C, sp='exact', xe='commander at Mycale (479); exiled', xz='米卡勒之役统帅（前479年）；遭放逐')
K('R001088', 'Leonidas I', None, -490, -480, AG, C, sp='exact', ep='exact', xe='killed at Thermopylae', xz='战死温泉关')
K('R001089', 'Pleistarchus', None, -480, -459, AG, C, sp='exact', xe='son of Leonidas, under the regency of Pausanias the victor of Plataea; the legacy row ended 458', xz='列奥尼达斯之子，由普拉提亚之役胜者鲍萨尼阿斯摄政；原行止于前458年')
K('R001090', 'Archidamus II', None, -469, -427, EU, C, sp='exact', ep='exact', xe='the Archidamian War (431–421)', xz='阿希达穆斯战争（前431—前421年）')
K('R001091', 'Pleistoanax', None, -459, -445, AG, C, sp='circa', ep='exact', xe='first reign, exiled after the invasion of Attica (445); the legacy row had 458–446', xz='第一次在位，入侵阿提卡后遭放逐（前445年）；原行作前458—前446年')
K(None, 'Pausanias', '鲍萨尼阿斯', -445, -426, AG, PR, sp='exact', ep='circa', xe='first reign, as a minor during his father\'s exile (added; enwiki lists 445–426 and 409–395)', xz='第一次在位，其父流亡期间以幼年即位（补入；英文维基列前445—前426年与前409—前395年）')
K('R001092', 'Pleistoanax', None, -426, -409, AG, C, sp='circa', ep='exact', xe='second reign after his recall; the legacy row began 427', xz='召回后第二次在位；原行始于前427年')
K('R001093', 'Agis II', None, -427, -401, EU, C, sp='exact', ep='circa', xe='Decelea and the Spartan hegemony; died 401 or 400', xz='德凯莱亚与斯巴达霸权；卒于前401或前400年')
K('R001094', 'Pausanias', None, -409, -395, AG, C, sp='exact', ep='exact', xe='second reign; helped restore the Athenian democracy (403); exiled after Haliartus', xz='第二次在位；助雅典恢复民主（前403年）；哈利亚图斯之役后遭放逐')
K('R001095', 'Agesilaus II', None, -401, -360, EU, C, sp='circa', ep='exact', xe='the Corinthian War; the legacy row began 400', xz='科林斯战争；原行始于前400年')
K('R001096', 'Agesipolis I', None, -395, -380, AG, C, sp='exact', ep='exact', xe='died of fever in the Olynthian War', xz='于奥林索斯战争中病卒')
K('R001097', 'Cleombrotus I', None, -380, -371, AG, C, sp='exact', ep='exact', xe='killed at Leuctra', xz='战死留克特拉')
K('R001098', 'Agesipolis II', None, -371, -369, AG, C, sp='exact', ep='exact')
K('R001099', 'Cleomenes II', None, -369, -309, AG, C, sp='exact', ep='exact')
K('R001100', 'Archidamus III', None, -360, -338, EU, C, sp='exact', ep='exact', xe='killed in Italy fighting for Taras', xz='为塔拉斯作战，殁于意大利')
K('R001101', 'Agis III', None, -338, -331, EU, C, sp='exact', ep='exact', xe='killed at Megalopolis in his war against Macedon', xz='于对马其顿之战中战死大城')
K('R001102', 'Eudamidas I', None, -331, -305, EU, PR, sp='exact', ep='circa')
K('R001103', 'Areus I', None, -309, -265, AG, C, sp='exact', ep='exact', xe='the first king to strike coins; killed near Corinth in the Chremonidean War', xz='首位铸币之国王；于克瑞摩尼德斯战争中战死科林斯附近')
K('R001104', 'Archidamus IV', None, -305, -275, EU, PR, sp='circa', ep='circa')
K('R001105', 'Eudamidas II', None, -275, -245, EU, PR, sp='circa', ep='circa', xe='the legacy row ended 244', xz='原行止于前244年')
K('R001106', 'Acrotatus', None, -265, -262, AG, PR, sp='exact', ep='exact', alt=('Acrotatus II', '阿克罗塔图斯二世'), xe='killed by Aristodemus of Megalopolis', xz='为大城之阿里斯托德穆斯所杀')
K('R001107', 'Areus II', None, -262, -254, AG, PR, sp='exact', ep='exact', xe='died aged eight', xz='八岁而卒')
K('R001108', 'Leonidas II', None, -254, -242, AG, PR, sp='exact', ep='exact', xe='first reign, deposed and fled to avoid trial during Agis IV\'s reforms; the legacy row ran to 235', xz='第一次在位，亚基斯四世改革时为避审判逃亡而被废；原行至前235年')
K(None, 'Cleombrotus II', '克莱奥姆布罗图斯二世', -242, -241, AG, PR, sp='exact', ep='exact', xe='son-in-law of Leonidas II, made king in his place (added)', xz='列奥尼达斯二世之婿，代其为王（补入）')
K(None, 'Leonidas II', '列奥尼达斯二世', -241, -235, AG, PR, sp='exact', ep='exact', xe='second reign after his return; had Agis IV executed (added)', xz='返回后第二次在位；处死亚基斯四世（补入）')
K('R001109', 'Agis IV', None, -245, -241, EU, C, sp='circa', ep='exact', xe='reformer, executed (241); the legacy row began 244', xz='改革者，被处死（前241年）；原行始于前244年')
K('R001110', 'Eudamidas III', None, -241, -228, EU, PR, sp='exact', ep='exact', xe='a child, son of Agis IV', xz='亚基斯四世之幼子')
K('R001111', 'Cleomenes III', None, -235, -222, AG, C, sp='exact', ep='exact', xe='fled to Egypt after Sellasia and died there (219); the legacy row ran to 219', xz='塞拉西亚之役后逃往埃及，卒于彼（前219年）；原行至前219年')
K('R001112', 'Archidamus V', None, -228, -227, EU, PR, sp='exact', ep='exact', xe='murdered on his return from exile', xz='流亡归国即遇害')
K('R001113', 'Eucleidas', None, -227, -222, AG, C, sp='exact', ep='exact', xe='an Agiad, brother of Cleomenes III, installed in the Eurypontid place; killed at Sellasia', xz='亚基斯家族人，克里昂米尼三世之弟，被立于欧里庞家族之位；战死塞拉西亚')
K('R001114', 'Agesipolis III', None, -219, -215, AG, PR, sp='exact', ep='circa', xe='the last Agiad, deposed by Lycurgus', xz='亚基斯家族末王，为吕库古所废')
K('R001115', 'Lycurgus', None, -219, -210, EU, PR, sp='exact', ep='circa', xe='of obscure, perhaps non-royal descent, ruled alone after deposing Agesipolis III; the legacy row ended 212', xz='出身不明，或非王族，废阿格西波利斯三世后独治；原行止于前212年')
K('R001116', 'Pelops', None, -210, -206, EU, PR, sp='circa', ep='circa', xe='son of Lycurgus, a minor under Machanidas and then Nabis; the legacy row had 212–200', xz='吕库古之子，幼年由马卡尼达斯继而纳比斯摄政；原行作前212—前200年')
K('R001117', 'Machanidas', None, -210, -207, ('regent for Pelops', '佩洛普斯之摄政'), PR, sp='circa', ep='exact', role=EFF, title=TYR, xe='tyrant, killed by Philopoemen at Mantinea (207)', xz='僭主，于曼丁尼亚之役为菲洛波门所杀（前207年）')
K('R001118', 'Nabis', None, -207, -192, ('first regent for Pelops, then king', '先为佩洛普斯摄政，后称王'), C, sp='exact', ep='exact', xe='styled king on his coins; claimed descent from Demaratus; murdered by the Aetolians (192)', xz='钱币上称王；自称德马拉图斯之后；为埃托利亚人所杀（前192年）')
K(None, 'Laconicus', '拉科尼库斯', -192, -192, ('of royal descent', '王族后裔'), DI, sp='floruit', ep='floruit', xe='briefly king after Nabis\' murder (Livy 35.36); even his name is uncertain (added)', xz='纳比斯遇刺后短暂为王（李维35.36）；其名亦不确（补入）')
assert USED == LEG_RIDS - {'R000457', 'R001076', 'R001078'}, sorted(LEG_RIDS - USED)

# ---- Corinth (D5 a): enwiki "Cypselus", "Periander"; Britannica "Cypselus", "Periander"
LC = ('enwiki "Cypselus", "Periander"; Aristotle, Politics 1315b', '英文维基“库普塞鲁斯”“佩里安德”；亚里士多德《政治学》1315b')
for en, zh, s, e, sp, ep, cert, xe, xz in [
        ('Cypselus', '库普塞鲁斯', -657, -627, 'circa', 'circa', PR, 'expelled the Bacchiads as polemarch; 30 years (Aristotle); Britannica c. 657–c. 628', '以军事执政官身份逐巴基斯家族；在位30年（亚里士多德）；不列颠百科作约前657—约前628年'),
        ('Periander', '佩里安德', -627, -585, 'circa', 'circa', PR, 'one of the Seven Sages; 44 years (Aristotle); Britannica died c. 587', '七贤之一；在位44年（亚里士多德）；不列颠百科作约前587年卒'),
        ('Psammetichus', '普萨美提科斯', -585, -584, 'circa', 'circa', DI, 'nephew of Periander, killed after about three years (Aristotle: three years)', '佩里安德之侄，约三年后被杀（亚里士多德：三年）')]:
    R(COR, None, en, zh, s, e, TYR, MON, cert=cert, sp=sp, ep=ep, x_en=xe, x_zh=xz, src=W_COR, lst=LC)
# ---- Pherae (D6 a): enwiki "Pherae", "Jason of Pherae", "Alexander of Pherae", "Polyphron of Pherae", "Tisiphonus of Pherae", "Lycophron II of Pherae"
LP = ('enwiki "Jason of Pherae" and the articles on the Pheraean tyrants', '英文维基“斐赖之伊阿宋”及斐赖僭主诸条')
for en, zh, s, e, ti, sp, ep, cert, xe, xz in [
        ('Lycophron I', '吕科弗隆一世', -404, -390, TYR, 'floruit', 'floruit', PR, 'attested from his battle for Thessaly (404, Xenophon) to his war with Medius of Larissa (395/4, Diodorus 14.82)', '自其争夺色萨利之战（前404年，色诺芬）至与拉里萨之墨狄乌斯之战（前395/4年，狄奥多罗斯14.82）见于记载'),
        ('Jason', '伊阿宋', '', -374, TYR, 'unknown', 'circa', PR, 'tyrant of Pherae, probably Lycophron\'s son, from an unknown year', '斐赖僭主，可能为吕科弗隆之子，即位年份不详'),
        ('Jason', '伊阿宋', -374, -370, TAG_T, 'circa', 'exact', C, 'elected tagus of the Thessalians (c. 374), murdered (370)', '当选色萨利人之塔戈斯（约前374年），遇刺（前370年）'),
        ('Polydorus', '波吕多鲁斯', -370, -370, TAG_T, 'exact', 'exact', PR, 'brother of Jason, co-ruler with Polyphron, killed within the year', '伊阿宋之弟，与波吕弗隆共治，当年被杀'),
        ('Polyphron', '波吕弗隆', -370, -369, TAG_T, 'exact', 'exact', PR, 'brother of Jason, killed by Alexander (369)', '伊阿宋之弟，为亚历山大所杀（前369年）'),
        ('Alexander', '亚历山大', -369, -358, TYR, 'exact', 'circa', C, 'tagus at first, tyrant of Pherae; murdered by his wife Thebe\'s brothers (358; 356 in some accounts)', '初为塔戈斯，斐赖僭主；为其妻底比之兄弟所杀（前358年；或作前356年）'),
        ('Tisiphonus', '提西弗努斯', -358, -355, TYR, 'circa', 'circa', PR, 'son of Jason, chief of the brothers who killed Alexander', '伊阿宋之子，弑亚历山大诸兄弟之首'),
        ('Lycophron II', '吕科弗隆二世', -355, -352, TYR, 'circa', 'exact', C, 'co-tyrant with Peitholaus; surrendered Pherae to Philip II (352)', '与佩托劳斯共为僭主；以斐赖降于腓力二世（前352年）'),
        ('Peitholaus', '佩托劳斯', -355, -352, TYR, 'circa', 'exact', PR, 'co-tyrant with Lycophron II', '与吕科弗隆二世共为僭主')]:
    R(PHE, None, en, zh, s, e, ti, MON, cert=cert, sp=sp, ep=ep, x_en=xe, x_zh=xz, src=W_PHE, lst=LP)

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
for pid in [ATH, SPA, BOE, CHA, ARC, COR, PHE]:
    A(pid, ETH, GRK, 'ruling', N_, N_, 'Greek citizens', '希腊公民', cert='certain')
    A(pid, REL, GRR, OFF, N_, N_, 'The civic cults of the Greek gods', '希腊诸神之城邦祭祀', cert='certain')
DIAL = {ATH: ('Attic Greek', '阿提卡希腊语'), SPA: ('Laconian (Doric) Greek', '拉科尼亚（多利斯）希腊语'), BOE: ('Boeotian (Aeolic) Greek', '彼奥提亚（伊奥利斯）希腊语'),
        CHA: ('Ionic Greek of the Chalcidian colonies', '卡尔基狄克殖民地之伊奥尼亚希腊语'), ARC: ('Arcadian Greek', '阿卡迪亚希腊语'), COR: ('Corinthian (Doric) Greek', '科林斯（多利斯）希腊语'),
        PHE: ('Thessalian (Aeolic) Greek', '色萨利（伊奥利斯）希腊语')}
for pid, (en, zh) in DIAL.items():
    A(pid, LANG, AGR, OFF, N_, N_, en, zh, cert='certain')
for pid in [PYL, MYK, THB, KNM]:
    A(pid, ETH, GRK, 'ruling', N_, N_, 'Mycenaean Greeks', '迈锡尼希腊人', cert='probable')
    A(pid, LANG, 'lang.mycenaean_greek', OFF, N_, N_, 'The language of the Linear B tablets', '线形文字B泥板之语言', cert='certain', src=W + ';' + KEL)
    A(pid, REL, GRR, OFF, N_, N_, 'Mycenaean cults of Zeus, Poseidon, Potnia and others named in the tablets', '泥板所载宙斯、波塞冬、波特尼亚等之迈锡尼祭祀', cert='probable')
A(KNN, ETH, 'eth.minoan', 'ruling', N_, N_, 'Minoans', '米诺斯人', cert='probable')
A(KNN, LANG, 'lang.minoan', OFF, N_, N_, 'The language of the Linear A documents (undeciphered)', '线形文字A文书之语言（未释读）', cert='probable')
A(KNN, REL, 'rel.minoan', OFF, N_, N_, 'Palace and peak-sanctuary cults', '宫殿与山顶圣所祭祀', cert='probable')
for pid, plc, en, zh in [(ATH, 'place.athens', 'Athens', '雅典'), (SPA, 'place.sparta', 'Sparta, the union of four villages and Amyclae', '斯巴达，四村与阿米克莱之联合'),
                         (BOE, 'place.thebes_boeotia', 'Thebes, seat of the federal council and assembly', '底比斯，联邦议会与大会所在'), (CHA, 'place.olynthus', 'Olynthus', '奥林索斯'),
                         (COR, 'place.corinth', 'Corinth', '科林斯'), (PHE, 'place.pherae', 'Pherae', '斐赖'), (PYL, 'place.pylos_palace', 'The Palace of Nestor at Ano Englianos', '阿诺恩格利亚诺斯之涅斯托尔宫'),
                         (MYK, 'place.mycenae', 'Mycenae', '迈锡尼'), (THB, 'place.thebes_boeotia', 'The Kadmeion at Thebes', '底比斯之卡德墨翁'), (KNN, 'place.knossos', 'Knossos', '克诺索斯'),
                         (KNM, 'place.knossos', 'Knossos', '克诺索斯')]:
    A(pid, CAP, plc, 'seat', N_, N_, en, zh, cert='certain' if pid not in (KNN,) else 'probable')
A(ARC, CAP, 'place.megalopolis', 'seat', -368, -362, 'Megalopolis, the federal capital from its foundation (371–368)', '大城，自其建成（前371—前368年）起为联邦首府', cert='probable')
# government types (V24: changes only at phase starts)
A(ATH, GT, 'gov.rep.oligarchic', '', -683, -546, 'The Eupatrid archons and the Areopagus; from 594 Solon\'s timocracy (offices by property class); Peisistratus\' short tyrannies of 561 and c. 557 noted', '贵族执政官与战神山议事会；前594年起梭伦之财产等级制；前561年与约前557年庇西特拉图短暂僭政另注', cert='probable', primary=F)
A(ATH, GT, 'gov.personalist', '', -546, -510, 'Tyranny of Peisistratus and Hippias; the archonship and the courts kept', '庇西特拉图与希庇阿斯之僭主统治；保留执政官与法庭', cert='certain', primary=F)
A(ATH, GT, 'gov.rep.classical_democracy', '', -510, -322, 'From Hippias\' expulsion and Cleisthenes\' reforms (508/7): the assembly sovereign, the Council of 500 and the courts; the oligarchies of 411 (four months) and 404/3 (eight months) noted', '自逐希庇阿斯与克里斯提尼改革（前508/7年）起：公民大会为最高权力，五百人议事会与法庭；前411年（四个月）与前404/3年（八个月）之寡头政权另注', cert='certain', primary=T)
A(SPA, GT, 'gov.mon', '', -930, -227, 'Dual kingship of the Agiads and Eurypontids with the gerousia, the five ephors and the assembly (a mixed constitution in Aristotle\'s and Polybius\' terms)', '亚基斯与欧里庞两家之双王制，并有长老会、五监察官与公民大会（亚里士多德与波利比乌斯所称之混合政体）', cert='probable', primary=T)
A(SPA, GT, 'gov.mon.absolute', '', -227, -222, 'Cleomenes III abolished the ephorate and ruled with his brother as co-king', '克里昂米尼三世废监察官，与其弟共治', cert='probable', primary=F)
A(SPA, GT, 'gov.mon', '', -222, -210, 'Ephors restored by Antigonus III; no kings 222–219, then Agesipolis III and Lycurgus', '安提柯三世恢复监察官；前222—前219年无王，其后为阿格西波利斯三世与吕库古', cert='probable', primary=F)
A(SPA, GT, 'gov.personalist', '', -210, -192, 'Tyranny of Machanidas and Nabis (Nabis styled himself king)', '马卡尼达斯与纳比斯之僭主统治（纳比斯自称国王）', cert='probable', primary=F)
A(BOE, GT, 'gov.rep.oligarchic', '', -447, -386, 'Federal council of 660 drawn from the propertied classes of the eleven districts', '由十一区有产阶级产生之660人联邦议会', cert='certain', src=W_BOE)
A(BOE, GT, 'gov.rep.classical_democracy', '', -379, -338, 'Federal assembly of all Boeotian citizens electing seven boeotarchs', '全体彼奥提亚公民之联邦大会，选出七名彼奥提亚长', cert='probable', src=W_BOE)
A(CHA, GT, 'gov.rep.oligarchic', '', N_, N_, 'Federal assembly with political rights probably limited by a property qualification; an eponymous official', '联邦大会，政治权利或有财产资格限制；名年官', cert='disputed', src=W_CHA)
A(ARC, GT, 'gov.rep.classical_democracy', '', N_, N_, 'The Ten Thousand, a council and fifty demiourgoi; a strategos', '万人大会、议事会与五十名德米乌尔戈伊；将军', cert='probable', src=W_ARC)
A(COR, GT, 'gov.personalist', '', N_, N_, 'Tyranny of the Cypselids', '基普塞卢斯家族之僭主统治', cert='certain', src=W_COR)
A(PHE, GT, 'gov.personalist', '', N_, N_, 'Tyranny at Pherae; Jason ruled Thessaly as its elected tagus (c. 374–370)', '斐赖之僭主统治；伊阿宋以当选之塔戈斯身份统治色萨利（约前374—前370年）', cert='certain', src=W_PHE)
for pid in [PYL, MYK, THB, KNM]:
    A(pid, GT, 'gov.mon.absolute', '', N_, N_, 'A palace administration under the wanax, with the lawagetas and district officials (Linear B)', '瓦纳克斯之下之宫殿管理，设拉瓦格塔斯与各区官员（线形文字B）', cert='probable', src=W_MYC if pid != KNM else W + ';' + KEL)
A(KNN, GT, 'gov.mon', '', N_, N_, 'A palace-centred authority; its form (priest-king, queen or council) is unknown', '以宫殿为中心之权力；其形式（祭司王、女王或议事会）不明', cert='disputed', src=W + ';' + KEL)

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase; allies of the hegemonic leagues not counted
for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
MEAS = {
    ATH: [M(2.4, -600, 'Attica without Salamis', '阿提卡，不含萨拉米斯', 0.1, -600, 'archaic Attica', '古风时代之阿提卡'),
          M(2.55, -560, 'Attica with Salamis', '阿提卡连同萨拉米斯', 0.15, -560, 'Attica', '阿提卡'),
          M(2.6, -530, 'Attica with Salamis; Sigeion and the Chersonese were Peisistratid holdings, not counted', '阿提卡连同萨拉米斯；西格伊翁与克森尼索为庇西特拉图家族私属，不计', 0.2, -530, 'Attica', '阿提卡'),
          M(2.75, -490, 'Attica, Salamis and the Chalcis cleruchy (506)', '阿提卡、萨拉米斯与卡尔基斯殖民屯田地（前506年）', 0.25, -490, 'Attica', '阿提卡'),
          M(3.9, -431, 'Attica with Salamis, Lemnos, Imbros, Skyros and the cleruchies; the Delian League allies not counted (rubric: Athens c. 2,500–4,000)', '阿提卡连同萨拉米斯、利姆诺斯、伊姆罗兹、斯基罗斯与殖民屯田地；提洛同盟盟邦不计（评级标准：雅典约2,500—4,000）',
            0.3, -431, 'Attica before the plague; enwiki cites estimates up to 360,000–610,000 from Thucydides\' figures', '瘟疫前之阿提卡；英文维基引据修昔底德数字之估计至36万—61万'),
          M(2.9, -395, 'Attica with Salamis; Lemnos, Imbros and Skyros regained (392/386)', '阿提卡连同萨拉米斯；收复利姆诺斯、伊姆罗兹与斯基罗斯（前392/386年）', 0.2, -395, 'Attica after the war and the plague', '战争与瘟疫后之阿提卡'),
          M(3.4, -350, 'Attica, Salamis, Lemnos, Imbros, Skyros and the Samos cleruchy (365); the league allies not counted', '阿提卡、萨拉米斯、利姆诺斯、伊姆罗兹、斯基罗斯与萨摩斯殖民屯田地（前365年）；同盟盟邦不计', 0.25, -350, 'Attica', '阿提卡'),
          M(3.5, -330, 'as before, with Oropos (338)', '同前，加奥罗波斯（前338年）', 0.26, -330, 'Attica; the census of Demetrius of Phalerum (21,000 citizens, 10,000 metics) belongs to 317', '阿提卡；法勒鲁姆的德米特里乌斯之普查（公民21,000、外邦人10,000）属前317年')],
    SPA: [M(3.0, -800, 'central Laconia', '拉科尼亚中部', 0.04, -800, 'Laconia', '拉科尼亚'),
          M(6.0, -700, 'Laconia and eastern Messenia', '拉科尼亚与美塞尼亚东部', 0.11, -700, 'with the first helots of Messenia', '连同美塞尼亚之初批希洛人'),
          M(8.0, -600, 'Laconia and Messenia', '拉科尼亚与美塞尼亚', 0.16, -600, 'Spartiates, perioikoi and helots', '斯巴达公民、庇里阿西人与希洛人'),
          M(8.5, -500, 'Laconia, Messenia and Cynuria (Thyreatis); Hansen\'s Inventory gives Lakedaimon about 8,400 km²', '拉科尼亚、美塞尼亚与库努里亚（提瑞亚提斯）；汉森《清单》作拉刻代蒙约8,400平方公里', 0.2, -500, 'about 8,000 Spartiates in 480 with perioikoi and seven helots each (Herodotus)', '前480年斯巴达公民约8,000，加庇里阿西人及每人七名希洛人（希罗多德）'),
          M(8.4, -431, 'Laconia, Messenia and Cynuria; allies not counted', '拉科尼亚、美塞尼亚与库努里亚；盟邦不计', 0.18, -431, 'after the earthquake of 464', '前464年地震后'),
          M(8.45, -390, 'as before; harmosts\' cities not counted', '同前；驻防官所驻诸城不计', 0.15, -390, 'fewer Spartiates (about 2,500)', '斯巴达公民减至约2,500'),
          M(4.5, -360, 'Laconia without Messenia (freed 370/369)', '拉科尼亚，不含美塞尼亚（前370/369年获解放）', 0.1, -360, 'Laconia', '拉科尼亚'),
          M(3.5, -300, 'Laconia without the borderlands Philip II gave its neighbours (338)', '拉科尼亚，不含腓力二世划予邻邦之边地（前338年）', 0.08, -300, 'about 700 Spartiates by 245 (Plutarch)', '至前245年斯巴达公民约700人（普鲁塔克）'),
          M(3.4, -240, 'Laconia', '拉科尼亚', 0.07, -240, 'Laconia', '拉科尼亚'),
          M(3.8, -225, 'Laconia with border districts retaken from Megalopolis and the Achaeans', '拉科尼亚连同自大城与亚该亚人夺回之边区', 0.09, -225, 'with 4,000 new citizens', '连同4,000名新公民'),
          M(3.3, -215, 'Laconia', '拉科尼亚', 0.065, -215, 'after the losses at Sellasia', '塞拉西亚之役损失后'),
          M(4.2, -197, 'Laconia with Argos (197–195) and the coastal towns', '拉科尼亚连同阿尔戈斯（前197—前195年）与沿海诸镇', 0.1, -197, 'with the freed helots enrolled by Nabis', '连同纳比斯吸收入籍之获释希洛人')],
    BOE: [M(2.6, -400, 'Boeotia', '彼奥提亚', 0.19, -400, 'Hansen: a free population of at least 144,000 in the early 4th century, with slaves', '汉森：4世纪初自由人口至少144,000，另有奴隶', asrc=W_BOE, psrc=W_BOE),
          M(2.55, -375, 'Boeotia without Orchomenus, held by Sparta until 375', '彼奥提亚，不含斯巴达据守至前375年之奥尔霍迈诺斯', 0.16, -375, 'Boeotia', '彼奥提亚', asrc=W_BOE, psrc=W_BOE),
          M(2.9, -365, 'Boeotia with Oropos (366)', '彼奥提亚连同奥罗波斯（前366年）', 0.18, -365, 'Boeotia', '彼奥提亚', asrc=W_BOE, psrc=W_BOE),
          M(2.75, -350, 'Boeotia after Oropos was lost', '失奥罗波斯后之彼奥提亚', 0.175, -350, 'Boeotia', '彼奥提亚', asrc=W_BOE, psrc=W_BOE)],
    CHA: [M(3.5, -383, 'western Chalcidice with Macedonian land ceded by Amyntas III, including Pella', '卡尔基狄克西部连同阿敏塔斯三世所割含佩拉在内之马其顿土地', 0.11, -383, 'the Chalcidian cities', '卡尔基狄克诸城', asrc=W_CHA, psrc=W_CHA),
          M(3.0, -352, 'Chalcidice, 34 cities, with Potidaea (356)', '卡尔基狄克34城，连同波提狄亚（前356年）', 0.09, -352, 'the Chalcidian cities', '卡尔基狄克诸城', asrc=W_CHA, psrc=W_CHA)],
    ARC: [M(4.4, -368, 'Arcadia without Orchomenus and Heraea at first', '阿卡迪亚，初不含奥尔霍迈诺斯与赫雷亚', 0.15, -368, 'Arcadia', '阿卡迪亚', asrc=W_ARC, psrc=W_ARC)],
    COR: [M(2.3, -600, 'the Corinthia (about 900 km²) with Corcyra, Leucas, Anactorium, Ambracia, Potidaea and Epidaurus', '科林斯本土（约900平方公里）连同科西拉、琉卡斯、阿那克托里翁、安布拉基亚、波提狄亚与埃皮道鲁斯', 0.1, -600, 'Corinth and its colonies', '科林斯及其殖民地', asrc=W_COR, psrc=W_COR)],
    PHE: [M(1.5, -390, 'Pherae, Pagasae and dependent districts', '斐赖、帕加塞及属地', 0.04, -390, 'eastern Thessaly', '色萨利东部', asrc=W_PHE, psrc=W_PHE),
          M(14, -372, 'Thessaly with Perrhaebia and Magnesia under the tagus', '塔戈斯治下之色萨利连同佩赖比亚与马格尼西亚', 0.35, -372, 'Thessaly; Jason\'s army of 8,000 cavalry and 20,000 hoplites', '色萨利；伊阿宋军骑兵8,000、重装步兵20,000', asrc=W_PHE, psrc=W_PHE),
          M(2.1, -362, 'Pherae, Pagasae and Magnesia', '斐赖、帕加塞与马格尼西亚', 0.06, -362, 'eastern Thessaly', '色萨利东部', asrc=W_PHE, psrc=W_PHE)],
    PYL: [M(2.0, -1200, 'Messenia, the two provinces of the tablets', '美塞尼亚，泥板所载两省', 0.045, -1200, 'Chadwick\'s estimate of about 50,000 from the tablets', '查德威克据泥板估计约5万', asrc=W_MYC, psrc=W_MYC)],
    MYK: [M(2.5, -1250, 'the Argolid and Corinthia (rough; Tiryns and Midea perhaps dependants)', '阿尔戈利斯与科林斯地区（粗略；梯林斯与米狄亚或为属邑）', 0.07, -1250, 'enwiki: 30,000 in the citadel and lower town about 1350', '英文维基：约前1350年卫城与下城3万', asrc=W_MYC, psrc=W_MYC)],
    THB: [M(3.0, -1250, 'eastern Boeotia and Euboea named in the tablets', '泥板所载彼奥提亚东部与优卑亚', 0.055, -1250, 'Boeotia and Euboea', '彼奥提亚与优卑亚', asrc=W_MYC, psrc=W_MYC)],
    KNN: [M(5.5, -1500, 'Cliopatria "Minoan civilization" 1600–1401 BCE (5.5 thousand km², the Seshat polity "Crete – New Palace"): north-central and eastern Crete', 'Cliopatria“Minoan civilization”前1600—前1401年（5.5千平方公里，Seshat政权“克里特新宫殿”）：克里特中北部与东部',
            0.12, -1500, 'Knossos town 14,000–18,000 and its hinterland', '克诺索斯城1.4万—1.8万及腹地', am='gis', asrc=CLIO, ac='probable')],
    KNM: [M(5.2, -1400, 'central and western Crete named in the Linear B tablets', '线形文字B泥板所载克里特中部与西部', 0.08, -1400, 'central and western Crete', '克里特中部与西部', asrc=W + ';' + KEL, psrc=W + ';' + KEL)]}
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

# V29 (S249 D3 a): rough estimates that coincide with another polity's figures are checked and noted, not nudged
OURS = {sid for pid in NEWP + LEG for sid, _, _ in ph_rows(pid)}
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] not in OURS and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (independent rough estimates that coincide).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（独立之粗略估计恰巧相同）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. relations
d.add_relation(CHA, MAC, 'merged_into', start=-348, certainty='certain', source=W_CHA, note_en='Philip II destroyed Olynthus and annexed Chalcidice', note_zh='腓力二世毁奥林索斯并吞并卡尔基狄克')
d.add_relation(PHE, MAC, 'merged_into', start=-352, certainty='probable', source=W_PHE, note_en='Pherae surrendered to Philip II, archon of the Thessalians', note_zh='斐赖降于色萨利人之执政腓力二世')
d.add_relation(KNN, KNM, 'succeeded_by', start=-1450, certainty='disputed', source=W + ';' + KEL, note_en='A Mycenaean Greek administration took over Knossos after the LM IB destructions', note_zh='晚期米诺斯IB期毁坏后迈锡尼希腊人接管克诺索斯')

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
# Xerxes' invasion (E02886, S185) ends in 479: Athens and Sparta phase boundaries
mark('E02886', ATH, PH_)
mark('E02886', SPA, PH_)
EVS = [
    ('First Messenian War', '第一次美塞尼亚战争', 'evt.war', -743, -724, [(SPA, 'party', PH_)],
     'Sparta conquered Messenia after a long war under Theopompus (traditional dates c. 743–724 BCE); the Messenians became helots.', '斯巴达在忒奥庞普斯率领下经长期战争征服美塞尼亚（传统年代约前743—前724年）；美塞尼亚人沦为希洛人。', {'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed'}),
    ('Second Messenian War', '第二次美塞尼亚战争', 'evt.war', -685, -668, [(SPA, 'party', PH_)],
     'The Messenian revolt under Aristomenes, sung by Tyrtaeus, ended with the fall of Eira (c. 668 BCE, dated by Pausanias to Autosthenes\' archonship).', '阿里斯托美涅斯领导之美塞尼亚起事，见于提尔泰奥斯之诗，以埃拉陷落告终（约前668年，鲍萨尼阿斯系于奥托斯忒涅斯任执政官时）。', {'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed'}),
    ('Alliance of Sparta and Tegea', '斯巴达与泰耶阿结盟', 'evt.treaty', -550, -550, [(SPA, 'party', PH_)],
     'After the Battle of the Fetters and its later victory, Sparta made Tegea an ally rather than a subject (c. 550 BCE), the beginning of the Peloponnesian League.', '经锁链之役及其后之胜利，斯巴达以泰耶阿为盟邦而非臣属（约前550年），伯罗奔尼撒同盟由此开始。', {'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable'}),
    ('Cypselus\' coup at Corinth', '库普塞鲁斯于科林斯之政变', 'evt.coup', -657, -657, [(COR, 'party', ST_)],
     'Cypselus, polemarch, overthrew the Bacchiad oligarchy and made himself tyrant (c. 657 BCE).', '军事执政官库普塞鲁斯推翻巴基斯寡头，自立为僭主（约前657年）。', {'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': W_COR}),
    ('Fall of the Cypselids', '基普塞卢斯家族倒台', 'evt.revolt', -584, -584, [(COR, 'party', EN_)],
     'Psammetichus, Periander\'s nephew, was killed and an oligarchy took power at Corinth (c. 584 BCE).', '佩里安德之侄普萨美提科斯被杀，科林斯由寡头掌权（约前584年）。', {'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': W_COR}),
    ('Reforms of Solon', '梭伦改革', 'evt.reform', -594, -594, [(ATH, 'party', PH_)],
     'As archon (594/3 BCE) Solon cancelled debts and debt bondage, set up four property classes for office and wrote a new code of law.', '梭伦任执政官（前594/3年）时废除债务与债务奴役，按四个财产等级分配官职，并制定新法典。', {'source': W_AR}),
    ('Reforms of Cleisthenes', '克里斯提尼改革', 'evt.reform', -508, -507, [(ATH, 'party', '')],
     'Cleisthenes reorganised the citizens into ten tribes and the demes and created the Council of 500 (508/7 BCE), the foundation of the Athenian democracy.', '克里斯提尼将公民重组为十部落与德莫，设五百人议事会（前508/7年），奠定雅典民主之基础。'),
    ('Battle of Marathon', '马拉松之役', 'evt.battle', -490, -490, [(ATH, 'party', '')],
     'The Athenians and Plataeans under Miltiades defeated the Persian expedition of Datis and Artaphernes at Marathon (490 BCE).', '米尔提亚德斯所率雅典人与普拉提亚人于马拉松击败达提斯与阿尔塔弗涅斯之波斯远征军（前490年）。', {'place_id': ''}),
    ('Battle of Coronea (447 BC)', '科罗尼亚之役（前447年）', 'evt.battle', -447, -447, [(BOE, 'party', ST_), (ATH, 'party', '')],
     'The Boeotian exiles defeated the Athenians under Tolmides, ending Athenian control of Boeotia (447 BCE).', '彼奥提亚流亡者击败托尔米德斯所率雅典军，结束雅典对彼奥提亚之控制（前447年）。', {'source': W_BOE}),
    ('Peloponnesian War', '伯罗奔尼撒战争', 'evt.war', -431, -404, [(ATH, 'party', PH_), (SPA, 'party', PH_), (BOE, 'party', ''), (CHA, 'party', '')],
     'War between Athens with the Delian League and Sparta with the Peloponnesian League (431–404 BCE), ended by Athens\' surrender after Aegospotami.', '雅典及提洛同盟与斯巴达及伯罗奔尼撒同盟之战争（前431—前404年），以羊河之役后雅典投降告终。'),
    ('Corinthian War', '科林斯战争', 'evt.war', -395, -387, [(SPA, 'party', ''), (ATH, 'party', ''), (BOE, 'party', '')],
     'Thebes, Athens, Corinth and Argos, backed by Persia, fought Sparta (395–387 BCE).', '底比斯、雅典、科林斯与阿尔戈斯在波斯支持下与斯巴达作战（前395—前387年）。'),
    ('King\'s Peace', '大王和约', 'evt.treaty', -387, -386, [(BOE, 'party', EN_), (SPA, 'party', ''), (ATH, 'party', '')],
     'The peace dictated by Artaxerxes II (387/6 BCE) gave the Asian Greeks to Persia and declared the other cities autonomous; Sparta used it to dissolve the Boeotian League (386).', '阿尔塔薛西斯二世所定之和约（前387/6年）将亚洲希腊人划归波斯，宣布其余诸城自治；斯巴达借此解散彼奥提亚同盟（前386年）。', {'source': W_BOE}),
    ('Olynthian War', '奥林索斯战争', 'evt.war', -382, -379, [(CHA, 'party', EN_), (SPA, 'party', '')],
     'Sparta, appealed to by Amyntas III, Acanthus and Apollonia, fought the Chalcidian League until it was dissolved (382–379 BCE).', '斯巴达应阿敏塔斯三世、阿堪托斯与阿波罗尼亚之请，与卡尔基狄克同盟交战至其解散（前382—前379年）。', {'source': W_CHA}),
    ('Liberation of the Cadmea', '光复卡德墨亚', 'evt.revolt', -379, -379, [(BOE, 'party', ST_), (SPA, 'affected', '')],
     'Theban exiles under Pelopidas killed the pro-Spartan polemarchs and forced the Spartan garrison out of the Cadmea (winter 379/8 BCE).', '佩洛皮达斯所率底比斯流亡者杀亲斯巴达之军事执政官，迫使斯巴达驻军撤出卡德墨亚（前379/8年冬）。', {'source': W_BOE}),
    ('Foundation of the Second Athenian League', '第二次雅典同盟成立', 'evt.treaty', -378, -377, [(ATH, 'party', PH_)],
     'The decree of Aristoteles (378/7 BCE) set out the league of autonomous allies with their own synedrion beside the Athenian assembly.', '阿里斯托特勒斯法令（前378/7年）确立自治盟邦之同盟，盟邦议事会与雅典公民大会并立。'),
    ('Battle of Leuctra', '留克特拉之役', 'evt.battle', -371, -371, [(BOE, 'party', PH_), (SPA, 'party', PH_)],
     'The Boeotians under Epaminondas defeated Sparta at Leuctra (6 July 371 BCE), killing King Cleombrotus I and ending the Spartan hegemony.', '伊巴密浓达所率彼奥提亚人于留克特拉击败斯巴达（前371年7月6日），国王克莱奥姆布罗图斯一世战死，斯巴达霸权告终。'),
    ('Jason of Pherae elected tagus', '斐赖之伊阿宋当选塔戈斯', 'evt.unification', -374, -374, [(PHE, 'party', PH_)],
     'With Polydamas of Pharsalus won over, Jason was elected tagus of the Thessalians and united Thessaly (c. 374 BCE).', '伊阿宋争取到法萨卢斯之波吕达马斯后，当选色萨利人之塔戈斯，统一色萨利（约前374年）。', {'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': W_PHE}),
    ('Battle of Mantinea (362 BC)', '曼丁尼亚之役（前362年）', 'evt.battle', -362, -362, [(BOE, 'party', PH_), (ARC, 'party', EN_), (SPA, 'party', ''), (ATH, 'party', '')],
     'Epaminondas defeated Sparta, Athens, Mantinea and their allies but was killed (362 BCE); the Arcadian League fought on both sides and broke apart.', '伊巴密浓达击败斯巴达、雅典、曼丁尼亚及其盟邦，但阵亡（前362年）；阿卡迪亚同盟分属两方而瓦解。', {'source': W_ARC}),
    ('Siege of Olynthus', '奥林索斯之围', 'evt.siege', -348, -348, [(CHA, 'party', EN_), (MAC, 'party', '')],
     'Philip II took Olynthus by treachery and destroyed it, selling its people and annexing Chalcidice (348 BCE).', '腓力二世借内应攻取奥林索斯并毁之，卖其居民为奴，吞并卡尔基狄克（前348年）。', {'source': W_CHA}),
    ('Battle of Crocus Field', '番红花原之役', 'evt.battle', -352, -352, [(PHE, 'affected', EN_), (MAC, 'party', '')],
     'Philip II and the Thessalian League defeated the Phocians under Onomarchus (352 BCE); the tyrants of Pherae, their allies, surrendered the city.', '腓力二世与色萨利同盟击败奥诺马库斯所率福基斯人（前352年）；其盟友斐赖僭主献城投降。', {'source': W_PHE}),
    ('Battle of Chaeronea (338 BC)', '喀罗尼亚之役（前338年）', 'evt.battle', -338, -338, [(ATH, 'party', PH_), (BOE, 'party', EN_), (SPA, 'affected', PH_), (MAC, 'party', '')],
     'Philip II defeated Athens and Thebes (338 BCE); he garrisoned the Cadmea, invaded Laconia and gave Sparta\'s borderlands to its neighbours, and founded the League of Corinth.', '腓力二世击败雅典与底比斯（前338年）；驻军卡德墨亚，入侵拉科尼亚并将斯巴达边地划予邻邦，创立科林斯同盟。'),
    ('Lamian War', '拉米亚战争', 'evt.war', -323, -322, [(ATH, 'party', EN_), (MAC, 'party', '')],
     'Athens and its allies rose against Macedon after Alexander\'s death; defeated at Crannon and Amorgos (322 BCE), Athens accepted Antipater\'s oligarchy and garrison.', '亚历山大死后雅典及其盟邦起兵反马其顿；于克兰农与阿莫尔戈斯战败（前322年）后，雅典接受安提帕特之寡头政体与驻军。'),
    ('Coup of Cleomenes III', '克里昂米尼三世政变', 'evt.coup', -227, -227, [(SPA, 'party', PH_)],
     'Cleomenes III killed four ephors, abolished the ephorate, cancelled debts and redistributed land (227 BCE).', '克里昂米尼三世杀四名监察官，废监察官制，免债并重分土地（前227年）。'),
    ('Battle of Sellasia', '塞拉西亚之役', 'evt.battle', -222, -222, [(SPA, 'party', PH_), (MAC, 'party', '')],
     'Antigonus III and the Achaean League defeated Cleomenes III (222 BCE) and entered Sparta, which an enemy took for the first time.', '安提柯三世与亚该亚同盟击败克里昂米尼三世（前222年），入斯巴达，此为斯巴达首次为敌所占。'),
    ('Assassination of Nabis', '纳比斯遇刺', 'evt.assassination', -192, -192, [(SPA, 'party', EN_)],
     'Aetolian troops sent as allies murdered Nabis (192 BCE); Philopoemen then enrolled Sparta in the Achaean League.', '作为盟军而来之埃托利亚部队杀纳比斯（前192年）；菲洛波门随即将斯巴达纳入亚该亚同盟。')]
EV_IDS = []
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    kw = {k: v for k, v in kw.items() if v != ''}
    src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested for these polities (notes in s251_flag_check.py)

# ------------------------------------------------------------------ 10. administrations (W10)
AD = []
def ADM(**kw):
    AD.append(d.add_administration(source=kw.pop('source', W), **kw))
ADM(name_en='Boeotia under Athenian control (457–447 BCE)', name_zh='雅典控制下之彼奥提亚（前457—前447年）', type='client_state', start=-457, end=-447,
    admin_polity_ids=ATH, native_polity_id=BOE, present_day_codes='GRC', certainty='probable', source=W_BOE,
    note_en='After Oenophyta (457) Athens controlled Boeotia (except Thebes in part) through democracies it installed, until Coronea (447); the territory counts to nobody (§7b).',
    note_zh='奥诺斐塔之役（前457年）后雅典借其扶立之民主政权控制彼奥提亚（底比斯部分除外），至科罗尼亚之役（前447年）；该领土不计入任何政权（§7b）。')
ADM(name_en='Thebes under a Macedonian garrison (338–335 BCE)', name_zh='马其顿驻军下之底比斯（前338—前335年）', type='military_occupation', start=-338, end=-335,
    admin_polity_ids=MAC, native_polity_id=BOE, present_day_codes='GRC', certainty='probable', source=W_BOE,
    note_en='After Chaeronea Philip II garrisoned the Cadmea and set up an oligarchy of his partisans; Thebes revolted on the rumour of Alexander\'s death and was destroyed (335).',
    note_zh='喀罗尼亚之役后腓力二世驻军卡德墨亚，扶立其党羽之寡头政权；底比斯闻亚历山大死讯而起事，前335年被毁。')
ADM(name_en='Greek cities under Spartan harmosts (404–394 BCE)', name_zh='斯巴达驻防官治下之希腊诸城（前404—前394年）', type='client_state', start=-404, end=-394,
    admin_polity_ids=SPA, present_day_codes='GRC;TUR', certainty='probable',
    note_en='Lysander placed harmosts and boards of ten (decarchies) in the former cities of the Athenian empire after 404; most were lost after the naval defeat at Cnidus (394). Counted to nobody (§7b).',
    note_zh='前404年后吕山德于原雅典帝国诸城设驻防官与十人团；前394年克尼多斯海战失败后多数丧失。不计入任何政权（§7b）。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-20)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(ATH, 'Second Athenian League', 'part', 'Q2338980', 'Snapshots 366–338 BCE (35.0 and 11.6 thousand km²): Athens with its league allies, who are not counted here (date_check: Athens 683–322)', '快照前366—前338年（35.0与11.6千平方公里）：雅典连同同盟盟邦，本库不计盟邦（date_check：雅典前683—前322年）')
CW(ATH, 'Athenian Coalition', 'part', 'Q33745', 'Snapshots 323–319 and 264–257 BCE (the Lamian and Chremonidean coalitions; date_check: after 322 Athens is not a polity in the data)', '快照前323—前319年与前264—前257年（拉米亚与克瑞摩尼德斯联盟；date_check：前322年后雅典不收录）')
CW(SPA, 'Peloponnesian League', 'part', 'Q208742', 'Snapshots 550–338 BCE (9.0 to 22.5 thousand km²): Sparta with its allies, who are not counted here (date_check: Sparta c. 930–192)', '快照前550—前338年（9.0至22.5千平方公里）：斯巴达连同盟邦，本库不计盟邦（date_check：斯巴达约前930—前192年）')
CW(BOE, 'Sacred Band of Thebes', 'same', 'Q5760', 'Snapshot 366–351 BCE (33.8 thousand km², Boeotia with its allies; the Wikidata item is Thebes)', '快照前366—前351年（33.8千平方公里，彼奥提亚连同盟邦；Wikidata条目为底比斯）')
CW(BOE, 'Thebans', 'same', 'Q7777597', 'Snapshot 350–338 BCE (5.2 thousand km²)', '快照前350—前338年（5.2千平方公里）')
CW(KNN, 'Minoan civilization', 'same', 'Q134178', 'Snapshots 1600–1401 BCE (5.5 thousand km²; Seshat "Crete – New Palace"; date_check: Neopalatial Knossos ends c. 1450, then Mycenaean Knossos)', '快照前1600—前1401年（5.5千平方公里；Seshat“克里特新宫殿”；date_check：新宫殿期克诺索斯约前1450年终，其后为迈锡尼时期克诺索斯）')
for pid, nm in [(PYL, 'Pylos'), (MYK, 'Mycenae'), (THB, 'Thebes'), (KNM, 'Knossos')]:
    CW(pid, 'Mycenaean Greece', 'part', 'Q181264', f'Snapshots 1500–1101 BCE (45.7 to 71.1 thousand km²): the Mycenaean world as one layer; {nm} is one of its palace states', f'快照前1500—前1101年（45.7至71.1千平方公里）：迈锡尼世界合为一层；{nm}为其宫殿国家之一')

# ------------------------------------------------------------------ 12. records (exclusions.csv)
XR = []
def X(**kw):
    kw.setdefault('region_id', SE)
    XR.append(d.add_exclusion(**kw))
X(name_en='Argos under Pheidon (7th century BCE)', name_zh='菲冬治下之阿尔戈斯（前7世纪）', start=-680, end=-660, start_precision='circa', end_precision='circa', outcome='filter', related_polity_id=SPA, source=W,
  reason_en='Tested (S251, screening C008): Greek poleis count by F3 alone. Pheidon consolidated the Argolid, presided over the Olympic games and gave his name to weights and measures, but his date is disputed by a century and his hegemony beyond the Argolid is not attested for about 25 years; later Argos held only its plain. Below F3 (I6).',
  reason_zh='经检验（S251，筛查C008）：希腊城邦仅以F3计。菲冬整合阿尔戈利斯，主持奥林匹亚竞技会，度量衡以其名命名，但其年代相差一世纪而有争议，其于阿尔戈利斯以外之霸权未见持续约25年之记载；后来之阿尔戈斯仅据其平原。未达F3（I6）。')
X(name_en='Thessalian koinon (to 352 BCE)', name_zh='色萨利共同体（至前352年）', start=-511, end=-352, start_precision='circa', end_precision='exact', outcome='non_polity', related_polity_id=PHE, source=W,
  reason_en='Tested (S251, screening C013; D6 a): a loose confederacy of the cities and tribes of the four tetrads with its seat at Larissa, which chose a tagus only for wars; Jason of Pherae\'s tageia (c. 374–370) is a phase of Pherae (added); Pelopidas\' reform (364) put an archon in place of the tagus and from 352 the archon was Philip II (I5). Not a confederation with standing institutions acting for its members (I5 v1.12). Under D6 b Pherae is recorded `filter` too.',
  reason_zh='经检验（S251，筛查C013；D6 a）：以拉里萨为驻地之四区诸城与部落之松散联盟，仅于战时推选塔戈斯；斐赖之伊阿宋任塔戈斯（约前374—前370年）为斐赖（新增）之阶段；佩洛皮达斯改革（前364年）以执政取代塔戈斯，前352年起执政为腓力二世（I5）。非具代表成员对外行事之常设机构之邦联（I5 v1.12）。依D6 b斐赖亦录为`filter`。')
X(name_en='Minor Mycenaean centres (Tiryns, Midea, Orchomenos and Gla, Dimini, Ayios Vasilios)', name_zh='迈锡尼次级中心（梯林斯、米狄亚、奥尔霍迈诺斯与格拉、迪米尼、阿约斯瓦西里奥斯）', start=-1400, end=-1200, start_precision='century', end_precision='century', outcome='i4', related_polity_id=MYK, source=W + ';' + KEL,
  reason_en='Tested (S251, screening C003; D4 a): citadels and palaces with few or no tablets (Tiryns 25; inscribed jars elsewhere); no record shows an administration of their own, and Tiryns and Midea may have depended on Mycenae, Gla on Orchomenos (I4). Under D4 b Mycenae and Thebes join this record.',
  reason_zh='经检验（S251，筛查C003；D4 a）：泥板甚少或全无之卫城与宫殿（梯林斯25块；他处有带铭文之罐）；无记载显示其自有之管理，梯林斯与米狄亚或附属迈锡尼，格拉附属奥尔霍迈诺斯（I4）。依D4 b迈锡尼与底比斯亦并入本记录。')
X(name_en='Neopalatial palaces of Crete other than Knossos (Phaistos, Malia, Zakros, Galatas)', name_zh='克诺索斯以外之克里特新宫殿期诸宫殿（费斯托斯、马利亚、扎克罗斯、加拉塔斯）', start=-1700, end=-1450, start_precision='century', end_precision='century', outcome='i4', related_polity_id=KNN, source=W + ';' + KEL,
  reason_en='Tested (S251, screening C002; D3 a): the secondary palaces of the Neopalatial period, which most accounts place under Knossian dominance; no readable record separates their administration from Knossos (T-C1, I4).',
  reason_zh='经检验（S251，筛查C002；D3 a）：新宫殿期之次级宫殿，多数论述置于克诺索斯主导之下；无可释读之记载可将其管理与克诺索斯分开（T-C1、I4）。')
X(name_en='Corinth under the Bacchiads and after the tyranny (c. 747–657, 584–146 BCE)', name_zh='巴基斯家族治下及僭主政权后之科林斯（约前747—前657年、前584—前146年）', start=-747, end=-146, start_precision='circa', end_precision='exact', outcome='filter', related_polity_id=COR, source=W_COR,
  reason_en='Tested (S251, screening C006; D5 a): before the tyranny the Bacchiad oligarchy founded Corcyra and Syracuse (733) but did not hold them; after it Corinth ruled only the Corinthia and fought for its colonies (Corcyra 435) as an ally of Sparta. Below F3 (I6).',
  reason_zh='经检验（S251，筛查C006；D5 a）：僭主政权前巴基斯寡头建科西拉与叙拉古（前733年）而未据有之；其后科林斯仅治本土，并以斯巴达盟邦身份为其殖民地而战（前435年科西拉）。未达F3（I6）。')

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Athens 593–404 BCE (rubric §5 no. 19, kept on P00041-02 under D2 a), the Achaemenid Empire 521–404 BCE (no. 9), Western Qin (no. 6,
# a typical small state), the Old Kingdom (no. 14) for the Bronze Age palaces; tier C graded under G5 (limited evidence: C by default).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The ordinary bronze and iron technology of the Greek cities.', '希腊诸城一般之青铜与铁器技术。')
RT = {}
RT[ATH] = [
    CC(g('C', 'Agrarian Attica with debt crisis among small farmers.', '阿提卡以农业为主，小农陷债务危机。'), g('C', 'Lost and contested Salamis against Megara.', '与墨伽拉争夺萨拉米斯，互有得失。'),
       g('B', 'Protoattic pottery; Draco\'s written law.', '原阿提卡陶器；德拉古成文法。'), TC,
       g('C', 'Narrow Eupatrid oligarchy; Cylon\'s coup attempt.', '狭隘之贵族寡头；库隆政变未遂。'), g('D', 'Debt bondage of citizens (the hektemoroi).', '公民之债务奴役（六一汉）。')),
    CC(g('B', 'Olive-oil exports and Attic black-figure ware abroad.', '橄榄油外销与阿提卡黑绘陶器远销。'), g('C', 'Took Salamis; otherwise a minor land power.', '取萨拉米斯；此外仅为次要陆上力量。'),
       g('B', 'Black-figure vase painting led the Greek market.', '黑绘陶画领先希腊市场。'), TC,
       g('B', 'Solon\'s laws and courts, despite factional strife.', '梭伦之法律与法庭，虽有党争。'), g('C', 'Debt slavery abolished; deep inequality remained.', '废除债务奴役；不平等仍深。')),
    CC(g('B', 'Laurion silver and the first Athenian coinage.', '劳里昂银矿与雅典最早之钱币。'), g('C', 'Mercenaries and Sigeion; no great wars.', '雇佣兵与西格伊翁；无大战。'),
       g('B', 'Panathenaea, tragedy at the Dionysia and new temples.', '泛雅典娜节、酒神节悲剧与新神庙。'), g('B', 'Fountain houses and the Olympieion begun.', '泉屋与奥林匹亚宙斯神庙动工。'),
       g('C', 'Stable tyranny keeping Solon\'s laws.', '保留梭伦法律之稳定僭政。'), g('B', 'Loans and work for small farmers.', '向小农贷款并提供工役。')),
    CC(g('B', 'Silver from Laurion paid for a fleet of 200 triremes.', '劳里昂银矿资助200艘三列桨战船。'), g('A', 'Won at Marathon and Salamis against Persia.', '于马拉松与萨拉米斯击败波斯。'),
       g('A', 'Red-figure painting and Aeschylus\' first tragedies.', '红绘陶画与埃斯库罗斯早期悲剧。'), g('B', 'The trireme fleet and Themistocles\' Piraeus.', '三列桨战船舰队与地米斯托克利之比雷埃夫斯港。'),
       g('A', 'Cleisthenes created the first democracy.', '克里斯提尼创立首个民主制。'), g('B', 'Citizen rights widened to all classes.', '公民权扩及各阶层。')),
    CC(g('A', 'Laurion silver made the Athenian owl a leading Mediterranean currency; Piraeus was a major trade hub.', '劳里昂银矿使雅典猫头鹰币通行地中海；比雷埃夫斯为重要贸易枢纽。'),
       g('B', 'Naval hegemony over the Aegean through the Delian League; defeated in the Peloponnesian War.', '借提洛同盟称霸爱琴海；伯罗奔尼撒战争败北。'),
       g('S', 'Drama, philosophy and the Parthenon became founding models of Western civilisation.', '戏剧、哲学与帕特农神庙成为西方文明的奠基范式。'),
       g('B', 'Advanced shipbuilding (the trireme) and architecture of regional importance.', '三列桨战船与建筑技术具区域意义。'),
       g('S', 'Cleisthenes\' democracy was installed in allied cities (Erythrae, Miletus) and became a lasting model of government.', '克里斯提尼民主推行于盟邦（埃律特莱、米利都），成为后世持久的政体典范。'),
       g('B', 'Pay for jurors and office-holders opened politics to poor citizens; women, metics and slaves excluded.', '陪审与公职津贴使贫穷公民得以参政；妇女、外邦人与奴隶除外。')),
    CC(g('C', 'Recovery from defeat; the empire\'s tribute lost.', '战败后之恢复；帝国贡赋丧失。'), g('B', 'Conon\'s fleet won at Cnidus; Long Walls rebuilt.', '科农舰队胜于克尼多斯；重建长墙。'),
       g('A', 'Socrates, Plato\'s Academy (387), Aristophanes and Lysias.', '苏格拉底、柏拉图学园（前387年）、阿里斯托芬与吕西亚斯。'), g('B', 'Shipyards and walls of a leading naval power.', '海上强国之船坞与城墙。'),
       g('A', 'Democracy restored with an amnesty and a revised law code.', '恢复民主，颁布大赦并修订法典。'), g('B', 'Assembly pay introduced about 400.', '约前400年设公民大会津贴。')),
    CC(g('B', 'Piraeus trade and Eubulus\' theoric fund.', '比雷埃夫斯贸易与欧布卢斯之观剧基金。'), g('B', 'Second League fleet; defeated by Philip at Chaeronea.', '第二次同盟舰队；喀罗尼亚败于腓力。'),
       g('A', 'Plato, Aristotle at the Academy, Isocrates, Demosthenes, Praxiteles.', '柏拉图、学园中之亚里士多德、伊索克拉底、德摩斯梯尼、普拉克西特列斯。'), g('B', 'Naval arsenal and the largest fleet in Greece.', '海军军械库与希腊最大舰队。'),
       g('A', 'Stable democracy with courts and assembly.', '具法庭与公民大会之稳定民主。'), g('B', 'Theoric payments and grain supply.', '观剧津贴与粮食供应。')),
    CC(g('B', 'Lycurgus raised revenues to 1,200 talents a year.', '吕库古使岁入增至每年1,200塔兰特。'), g('C', 'Lost the Lamian War at Crannon and Amorgos.', '于克兰农与阿莫尔戈斯输掉拉米亚战争。'),
       g('A', 'Aristotle\'s Lyceum (335) and the stone Theatre of Dionysus.', '亚里士多德之吕克昂（前335年）与石砌酒神剧场。'), g('B', 'Skeuotheke arsenal and stadium.', '军械库与体育场。'),
       g('A', 'Democracy under Lycurgus\' financial administration.', '吕库古财政管理下之民主。'), g('B', 'The ephebeia trained all young citizens.', '青年军训培养全体青年公民。'))]
RT[SPA] = [
    CC(g('C', 'Agrarian villages of central Laconia.', '拉科尼亚中部之农村。'), g('C', 'Wars with Amyclae and neighbours in tradition.', '传统所载与阿米克莱及邻邦之战。'), g('C', 'Geometric Laconian pottery.', '几何纹拉科尼亚陶器。'), TC,
       g('C', 'Dual kingship of the tradition; little evidence.', '传统所载之双王制；证据甚少。'), g('C', 'Little known.', '所知甚少。')),
    CC(g('C', 'Helot labour on the conquered Messenian land.', '征服之美塞尼亚土地上之希洛人劳动。'), g('B', 'Conquered Messenia in two long wars.', '经两次长期战争征服美塞尼亚。'), g('B', 'Tyrtaeus\' war elegies.', '提尔泰奥斯之战争哀歌。'), TC,
       g('B', 'The Great Rhetra fixed kings, elders and assembly.', '大瑞特拉确立国王、长老与公民大会。'), g('D', 'Messenians reduced to helots.', '美塞尼亚人沦为希洛人。')),
    CC(g('C', 'Helot agriculture; iron spits instead of coin.', '希洛人农业；以铁签代钱币。'), g('B', 'The hoplite army dominated the Peloponnese.', '重装步兵称雄伯罗奔尼撒。'), g('B', 'Alcman\'s choral poetry and Laconian bronzes.', '阿尔克曼之合唱诗与拉科尼亚青铜器。'), TC,
       g('B', 'Ephors and the agoge built a stable order.', '监察官与公民教育建立稳定秩序。'), g('D', 'Helots far outnumbered citizens.', '希洛人远多于公民。')),
    CC(g('C', 'No coinage; helot-worked estates.', '无钱币；希洛人耕作之份地。'), g('A', 'Leading land power: Thermopylae and Plataea.', '首要陆上强国：温泉关与普拉提亚。'), g('C', 'Austere; few arts after 550.', '崇尚简朴；550年后少有艺术。'), TC,
       g('B', 'Stable mixed constitution of kings, gerousia and ephors.', '国王、长老会与监察官之稳定混合政体。'), g('D', 'Helotage and the krypteia.', '希洛人制度与秘密警察。')),
    CC(g('C', 'Persian gold financed the late war fleet.', '波斯金钱资助战争后期之舰队。'), g('A', 'Won the Peloponnesian War at Aegospotami.', '于羊河之役赢得伯罗奔尼撒战争。'), g('C', 'Little art or literature of its own.', '少有本国之艺术与文学。'), TC,
       g('B', 'Stable institutions; kings tried by the ephors.', '制度稳定；国王受监察官审判。'), g('D', 'Helot revolt after the earthquake of 464.', '前464年地震后希洛人起事。')),
    CC(g('C', 'War booty and tribute strained the system.', '战利品与贡赋冲击旧制。'), g('A', 'Hegemon of Greece, campaigns in Asia.', '希腊霸主，出征亚洲。'), g('C', 'Xenophon wrote on Sparta; little native culture.', '色诺芬著述斯巴达；本土文化甚少。'), TC,
       g('B', 'Harmosts and decarchies abroad; old order at home.', '在外设驻防官与十人团；国内维持旧制。'), g('D', 'Shrinking citizen body; the conspiracy of Cinadon.', '公民日减；基那顿之谋。')),
    CC(g('D', 'Loss of Messenia\'s land and helots.', '丧失美塞尼亚之土地与希洛人。'), g('C', 'Defeated at Leuctra; held Sparta itself.', '败于留克特拉；仅保斯巴达本城。'), g('C', 'Little cultural output.', '文化产出甚少。'), TC,
       g('C', 'Old institutions with too few citizens.', '旧制犹存而公民过少。'), g('D', 'About 1,500 Spartiates; helots in Laconia.', '斯巴达公民约1,500人；拉科尼亚仍有希洛人。')),
    CC(g('C', 'Land concentrated in few hands; mercenary service.', '土地集中于少数人；出佣为兵。'), g('C', 'Defeated at Megalopolis (331) and Corinth (265).', '败于大城（前331年）与科林斯（前265年）。'), g('C', 'Areus I\'s coins and Hellenistic court style.', '阿雷乌斯一世之钱币与希腊化宫廷风格。'), TC,
       g('C', 'Kingship gaining power over the ephors.', '王权渐凌驾监察官。'), g('D', 'About 700 citizens; most landless.', '公民约700人；多数无地。')),
    CC(g('C', 'Debts and land concentration; reforms attempted.', '债务与土地集中；尝试改革。'), g('C', 'Small army against the Achaeans.', '以小军对抗亚该亚人。'), g('C', 'Stoic influence on the reformers.', '斯多葛学派影响改革者。'), TC,
       g('C', 'Kings, ephors and reformers in conflict.', '国王、监察官与改革者相争。'), g('C', 'Debt cancellation and land redistribution proposed.', '提出免债与重分土地。')),
    CC(g('C', 'Debts cancelled and land redistributed.', '免债并重分土地。'), g('B', 'Beat the Achaean League and took Argos.', '击败亚该亚同盟并取阿尔戈斯。'), g('C', 'Revival of the agoge.', '恢复公民教育。'), TC,
       g('C', 'Autocracy without ephors.', '无监察官之专制。'), g('C', '4,000 new citizens enrolled.', '吸收4,000名新公民。')),
    CC(g('D', 'War losses after Sellasia.', '塞拉西亚之役后之战争损失。'), g('C', 'Raids with the Aetolians against Macedon.', '与埃托利亚人共同袭扰马其顿。'), g('D', 'No notable culture.', '无显著文化。'), TC,
       g('D', 'Kingless years and usurpation by Lycurgus.', '无王之年与吕库古篡位。'), g('D', 'Reforms reversed.', '改革被推翻。')),
    CC(g('C', 'Confiscations and Cretan piracy alliances.', '没收财产并与克里特海盗结盟。'), g('C', 'Lost Mantinea (207) and the war with Rome (195).', '输掉曼丁尼亚之役（前207年）与对罗马之战（前195年）。'), g('D', 'No notable culture.', '无显著文化。'),
       g('C', 'Sparta walled for the first time.', '斯巴达首次筑城墙。'), g('D', 'Violent tyranny and exiles.', '暴虐之僭政与流放。'), g('C', 'Helots freed and enrolled as citizens.', '解放希洛人并吸收为公民。'))]
RT[BOE] = [
    CC(g('C', 'Farming plain with federal coinage.', '农业平原，铸联邦钱币。'), g('B', 'Beat Athens at Delium (424).', '于德利翁击败雅典（前424年）。'), g('C', 'Boeotian vase painting; Pindar\'s heirs.', '彼奥提亚陶画；品达之后继者。'), TC,
       g('B', 'An early representative federal council.', '早期之代议制联邦议会。'), g('C', 'Vote only for the propertied.', '仅有产者有投票权。')),
    CC(g('C', 'Farming plain recovering from Spartan rule.', '摆脱斯巴达统治后恢复之农业平原。'), g('B', 'The Sacred Band beat Sparta at Tegyra (375).', '圣队于特吉拉击败斯巴达（前375年）。'), g('C', 'Little literature.', '少有文学。'), TC,
       g('B', 'Federal assembly and seven boeotarchs.', '联邦大会与七名彼奥提亚长。'), g('C', 'Wider citizen rights.', '公民权扩大。')),
    CC(g('C', 'Thebes rich in booty, weak in trade.', '底比斯富于战利品，弱于贸易。'), g('A', 'Leuctra and four invasions of the Peloponnese.', '留克特拉之役与四次入侵伯罗奔尼撒。'), g('C', 'Epaminondas as a model leader; little art.', '伊巴密浓达为典范领袖；艺术甚少。'),
       g('B', 'The oblique phalanx of Epaminondas.', '伊巴密浓达之斜线阵。'), g('B', 'Federal democracy leading Greece.', '领导希腊之联邦民主。'), g('C', 'Helots of Messenia freed by its armies.', '其军队解放美塞尼亚之希洛人。')),
    CC(g('C', 'War with Phocis drained resources.', '对福基斯之战耗尽资源。'), g('B', 'Fought the Third Sacred War; lost at Chaeronea.', '参与第三次神圣战争；败于喀罗尼亚。'), g('C', 'Little cultural output.', '文化产出甚少。'), TC,
       g('C', 'Theban dominance; Orchomenus destroyed (364).', '底比斯主导；毁奥尔霍迈诺斯（前364年）。'), g('C', 'Enslavement of rival cities.', '奴役敌对城市居民。'))]
RT[CHA] = [
    CC(g('B', 'Timber, mines and the port trade of Chalcidice.', '卡尔基狄克之木材、矿产与港口贸易。'), g('C', 'Held off Athens, then lost to Sparta.', '抵御雅典，后败于斯巴达。'), g('C', 'Lyre coinage of the Chalcidians.', '卡尔基狄克人之竖琴纹钱币。'),
       g('B', 'Olynthus\' grid plan and courtyard houses.', '奥林索斯之网格规划与庭院住宅。'), g('B', 'Federal citizenship and common laws.', '联邦公民权与共同法律。'), g('C', 'Membership forced on some cities.', '部分城市被迫加入。')),
    CC(g('B', 'Prosperous Olynthus with mint and harbour.', '繁荣之奥林索斯，有铸币厂与港口。'), g('C', 'Lost cities to Athens; destroyed by Philip.', '失诸城于雅典；为腓力所毁。'), g('C', 'Demosthenes\' Olynthiacs were about it.', '德摩斯梯尼之《奥林索斯演说》以之为题。'),
       g('B', 'Planned town of 6,000 houses at Olynthus.', '奥林索斯有约6,000宅之规划城镇。'), g('B', 'A league of 34 cities.', '34城之同盟。'), g('C', 'Ordinary for Greek cities.', '与希腊诸城相当。'))]
RT[ARC] = [CC(g('C', 'Upland farming and herding.', '高地农牧。'), g('B', 'A standing force of 5,000 eparitoi.', '常备精兵5,000。'), g('C', 'The Thersilion assembly hall.', '特西利翁会堂。'), TC,
              g('B', 'Federal democracy of the Ten Thousand.', '万人大会之联邦民主。'), g('C', 'Ordinary for Greek cities.', '与希腊诸城相当。'))]
RT[COR] = [CC(g('A', 'The richest archaic polis: pottery exported across the Mediterranean, the diolkos.', '最富之古风城邦：陶器远销地中海，拖船道。'), g('B', 'Fleet and colonies from Corcyra to Potidaea.', '舰队与自科西拉至波提狄亚之殖民地。'),
              g('A', 'Corinthian pottery, the Temple of Apollo and Arion\'s dithyramb.', '科林斯陶器、阿波罗神庙与阿里翁之酒神颂。'), g('B', 'Early triremes and tiled roofs (Thucydides).', '早期三列桨战船与瓦屋顶（修昔底德）。'),
              g('C', 'Tyranny; Periander\'s harsh later rule.', '僭主政治；佩里安德后期统治严苛。'), g('C', 'Public works; laws against idleness.', '公共工程；惩治游惰之法。'))]
RT[PHE] = [
    CC(g('C', 'Pagasae\'s trade and Thessalian grain.', '帕加塞之贸易与色萨利谷物。'), g('B', 'Mercenary army fighting for Thessaly.', '争夺色萨利之雇佣军。'), g('D', 'No notable culture.', '无显著文化。'), TC,
       g('D', 'Tyranny against the Thessalian aristocrats.', '与色萨利贵族为敌之僭政。'), g('D', 'Rule by mercenaries.', '依雇佣兵统治。')),
    CC(g('C', 'Thessalian grain and horses under one ruler.', '色萨利谷物与马匹归于一人。'), g('B', 'Army of 8,000 cavalry and 20,000 hoplites.', '骑兵8,000、重装步兵20,000之军队。'), g('C', 'Jason entertained Gorgias and Isocrates.', '伊阿宋款待高尔吉亚与伊索克拉底。'), TC,
       g('C', 'Elected tagus ruling the koinon.', '当选塔戈斯统治共同体。'), g('C', 'Ordinary for Greek cities.', '与希腊诸城相当。')),
    CC(g('C', 'Piracy and tribute from subjects.', '海盗劫掠与属邦贡赋。'), g('C', 'Defeated at Cynoscephalae (364).', '败于库诺斯克法莱（前364年）。'), g('D', 'No notable culture.', '无显著文化。'), TC,
       g('D', 'Alexander\'s cruelty and murders.', '亚历山大之残暴与杀戮。'), g('D', 'Massacres at Scotussa and Melibea.', '斯科图萨与梅利贝亚之屠杀。'))]
RT[PYL] = [CC(g('B', 'Palace economy of flax, perfumed oil and bronze.', '亚麻、香油与青铜之宫殿经济。'), g('C', 'Rowers and coastal watchers before the fall.', '陷落前之桨手与海岸守望。'), g('B', 'Palace frescoes and Linear B records.', '宫殿壁画与线形文字B记录。'),
              g('B', 'Writing, tholos tombs and palace architecture.', '文字、圆顶墓与宫殿建筑。'), g('B', 'Bureaucracy of two provinces and 16 districts.', '两省十六区之官僚体系。'), g('C', 'Rations for dependent workers and slaves.', '依附劳工与奴隶之口粮。'))]
RT[MYK] = [CC(g('B', 'Wealth of the shaft graves and Aegean trade.', '竖穴墓之财富与爱琴海贸易。'), g('B', 'Cyclopean citadel; the great king of Ahhiyawa perhaps.', '巨石卫城；或即阿希亚瓦之大王。'), g('B', 'Lion Gate and the Treasury of Atreus.', '狮子门与阿特柔斯宝库。'),
              g('B', 'Cyclopean masonry, tholoi and roads.', '巨石砌筑、圆顶墓与道路。'), g('B', 'Palace administration with Linear B.', '使用线形文字B之宫殿管理。'), g('C', 'Little known beyond the elite.', '精英以外所知甚少。'))]
RT[THB] = [CC(g('B', 'Workshops and trade reaching the Near East.', '作坊与远及近东之贸易。'), g('C', 'Little known of its wars.', '其战事所知甚少。'), g('C', 'Cylinder seals and Linear B archive.', '圆筒印章与线形文字B档案。'),
              g('B', 'Palace workshops and writing.', '宫殿作坊与文字。'), g('B', 'Administration over Boeotia and Euboea.', '对彼奥提亚与优卑亚之管理。'), g('C', 'Little known beyond the elite.', '精英以外所知甚少。'))]
RT[KNN] = [CC(g('B', 'Aegean trade in crafts and textiles.', '爱琴海之手工艺品与纺织品贸易。'), g('C', 'Little evidence of war.', '战争证据甚少。'), g('A', 'Minoan frescoes and crafts influenced the Aegean and Egypt.', '米诺斯壁画与工艺影响爱琴海与埃及。'),
              g('B', 'Multi-storey palace with drains and light wells.', '多层宫殿，有排水与采光井。'), g('C', 'Palace administration in Linear A; form unknown.', '以线形文字A管理之宫殿；形式不明。'), g('C', 'Little known (G5).', '所知甚少（G5）。'))]
RT[KNM] = [CC(g('B', 'A wool industry of about 100,000 sheep.', '约十万只羊之羊毛产业。'), g('B', 'Chariots and armour listed in the tablets.', '泥板所列战车与甲胄。'), g('B', 'Throne Room frescoes and Linear B.', '王座室壁画与线形文字B。'),
              g('B', 'Writing and palace workshops.', '文字与宫殿作坊。'), g('B', 'Largest Linear B bureaucracy.', '最大之线形文字B官僚体系。'), g('C', 'Dependent labour recorded in rations.', '口粮记录所见之依附劳动。'))]
RSRC = {ATH: W + ';' + CAD, SPA: W + ';' + UVM, BOE: W_BOE, CHA: W_CHA, ARC: W_ARC, COR: W_COR, PHE: W_PHE, PYL: W_MYC, MYK: W_MYC, THB: W_MYC, KNN: W + ';' + KEL, KNM: W + ';' + KEL}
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
an = next(r for r in d.t['ratings'] if r['scope_id'] == 'P00041-02')
assert [an[k] for k in ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')] == ['A', 'B', 'S', 'B', 'S', 'B'], 'anchor grades (D2 a)'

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
print('records:', XR, 'administrations:', AD, 'events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS))
