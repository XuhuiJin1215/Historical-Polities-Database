"""S242 — S3-G10-B3: Wales, Dumnonia and Pictland (standards v1.56). Re-phases Gwynedd (P00215, relabelled Kingdom of Gwynedd), Powys
(P00209), Gwent (P00214), Deheubarth (P00394), Powys Fadog (P00536) and Powys Wenwynwyn (P00537); checks every legacy ruler row against the
enwiki lists ("List of rulers of Gwynedd", "List of monarchs of Powys", "Deheubarth", "Kingdom of Gwent", "Glywysing") and the Tacitus
Historical Atlas; adds Glywysing (D1 a), Dyfed (D4 a), Dumnonia (D3 a), the Kingdom of the Picts and Owain Glyndŵr's Wales; records the
tests that fail (Ceredigion–Seisyllwg, Brycheiniog); personal unions of the Welsh kings; dated attributes, per-phase measures, events,
crosswalk and ratings.
PROPOSED 2026-11-20 (S242). Report notes/sessions/2026-11-20-S242-G10-B3.md. Template: changes/S241_G10_B2.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Glywysing and Gwent (S239 C027): 'a' Glywysing added from the division at Ithel ap Morgan's death (c. 745) to Iestyn ap Gwrgant's fall
     (1091), gap 1055–1063; Gwent (P00214) keeps the united kingdom before 745 and ends 1075 when Caradog ap Gruffydd took it; the joint
     reigns (Morgan Hen 942–974, Meurig ap Hywel 1045–1055, Cadwgan ap Meurig 1063–1075) are personal unions |
     'b' one polity of south-east Wales (Glywysing and Gwent, called Morgannwg), c. 560–1091, the divisions as phases.
  D2 Powys 855–1063: 'a' one polity (legacy): Rhodri Mawr inherited Powys through his mother Nest, Merfyn's line held it to 942, and the
     kings of Gwynedd and Deheubarth who held it are personal unions; Bleddyn ap Cynfyn inherited through Angharad (1063) |
     'b' Powys ends 855 (Cyngen's death; held by Gwynedd's kings) and the Mathrafal principality is a new polity 1063–1160.
  D3 Dumnonia (S239 C031): 'a' added c. 540–838 (Constantine in Gildas; Geraint and the wars with Wessex in the Chronicle; ends at Hingston
     Down; nominal end 875, Dungarth) | 'b' recorded i4 (three isolated kings, no recorded succession).
  D4 Dyfed and Deheubarth (S239 C032): 'a' Dyfed added c. 540–905, ended by Hywel Dda's conquest (Llywarch and Rhodri ap Hyfaidd killed);
     Deheubarth (P00394) starts 905, nominal start 920 | 'b' one polity: Deheubarth extended back to Dyfed's start (Hywel acquired Dyfed
     by marriage to Elen, §3.2), the 920 union with Seisyllwg as growth.
  D5 Pictland's end: 'a' 843 (Kenneth MacAlpin, of the Dál Riatan house in tradition, took the kingdom; Scotland P00341 starts 843 as now) |
     'b' c. 900 (the kings of Kenneth's line were kings of the Picts until Donald II; P00341's start moved in B5).
  D6 Powys under the Prince of Wales: 'a' Powys Fadog ends 1258 (Gruffudd ap Madog's submission to Llywelyn ap Gruffudd; his homage granted
     to Llywelyn at Montgomery, 1267; nominal end 1277); Powys Wenwynwyn ends 1257 (seized by Llywelyn), its spans 1263–1274 (Llywelyn's
     vassal) and 1277–1283 (Edward I's) dropped, nominal end 1283 | 'b' the legacy spans (Fadog to 1277; Wenwynwyn to 1283).

Run from the repo root:  python changes/S242_G10_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S242')
DATE = '2026-11-20'
W = 'enwiki'
WE = 'reg.west_europe'
CLIO = 'cliopatria'
POW, GWE, GWY, DEH, FAD, WEN = 'P00209', 'P00214', 'P00215', 'P00394', 'P00536', 'P00537'
WES, ENG, SCO = 'P00235', 'P00487', 'P00341'
TAG = ('S3-G10-B3 (S242): ', 'S3-G10-B3（S242）：')

# ------------------------------------------------------------------ sources
TWL, TSC, BWL, BGL, BPI, OCD = ('tacitus_wales', 'tacitus_scotland', 'britannica_wales_middle_ages', 'britannica_glyn_dwr', 'britannica_pict',
                                'oxford_companion_dumnonia')
for args in [
        (TWL, 'Ö. Martinsson, Tacitus Historical Atlas, "Regents of Wales" (tacitus.nu; read with the web fetch tool, S242)',
         'https://tacitus.nu/historical-atlas/regents/british/wales.htm', DATE,
         'The kings of Gwynedd (Cunedda c. 450 to Dafydd ap Gruffydd 1282–1283), Seisyllwg (Gwgon to 872, Cadell ap Rhodri 878–909) and Deheubarth (Hywel Dda to Rhys ap Maredudd), with the years "united with Gwynedd" (942–950, 986–999, 999–1005, 1018–1023, 1044–1045, 1055–1063) and "conquered by England" (1093–1116).'),
        (TSC, 'Ö. Martinsson, Tacitus Historical Atlas, "Kings of Scotland" (tacitus.nu; read with the web fetch tool, S242)',
         'https://www.tacitus.nu/historical-atlas/regents/british/scotland.htm', DATE,
         'The kings of Pictland from the Pictish Chronicle (Bruide son of Mailcon 553–584 onwards) and of Dalriada; the union under Kenneth mac Alpin "in the middle of the ninth century".'),
        (BWL, 'Encyclopaedia Britannica, "Wales: Wales in the Middle Ages" (read through a search extract, S242)',
         'https://www.britannica.com/place/Wales/Wales-in-the-Middle-Ages', DATE,
         'Search extract: after 1093 Gwynedd and Powys were recovered from Norman rule and reconstituted as major political entities; by the third quarter of the 12th century the three kingdoms of Gwynedd, Powys and Deheubarth formed a well-defined sphere of Welsh political influence (Pura Wallia).'),
        (BGL, 'Encyclopaedia Britannica, "Owain Glyn Dŵr" (read through search extracts, S242)', 'https://www.britannica.com/EBchecked/topic/235266', DATE,
         'Search extracts: the self-proclaimed prince of Wales, whose feud with Lord Grey of Ruthin touched off an uprising in northern Wales in September 1400; by 1404 he controlled most of Wales, styled himself prince, set up an independent parliament and his own foreign and church policy; by 1408–09 Prince Henry had taken his main strongholds; guerrilla fighting to 1412.'),
        (BPI, 'Encyclopaedia Britannica, "Pict" (read through a search extract, S242)', 'https://www.britannica.com/topic/Pict', DATE,
         'Search extract: by the 7th century there was a united Pict-land, already penetrated by Christianity; in 843 Kenneth I MacAlpin, king of the Scots, became also king of the Picts, uniting their two lands in a new kingdom of Alba.'),
        (OCD, 'J. A. Cannon (ed.), The Oxford Companion to British History, "Dumnonia, kingdom of" (encyclopedia.com; read through a search extract, S242)',
         'https://encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/dumnonia-kingdom', DATE,
         'Search extract: after the Roman withdrawal Cornwall was part of the kingdom of Dumnonia with Devon and west Somerset; Aldhelm wrote to its king Geraint c. 705; Geraint was defeated by Ine c. 710 but the kingdom survived; Egbert completed the conquest in 814; rebellions in 825 and 838 were crushed, the second at Hingston Down.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    n = abs(int(e) - int(s))
    if n < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
def ST(pid, no, en, zh, src, cert='probable', sp='exact', ep='exact', **kw):
    gap = en.startswith(('After a gap', 'After a dependency gap'))
    d.set_span(pid, no, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=('' if gap else TAG[0]) + en,
               note_zh=('' if gap else TAG[1]) + zh, **kw)
def DROP_SPAN(pid, no, why):
    """Remove a whole span with its phases (their ratings and measures rows go too; all logged)."""
    sp = next(s for s in d.spans(pid) if s['span_no'] == str(no))
    a, b = int(sp['start']), d._end(sp['end'])
    for p in [p for p in d.phases(pid) if int(p['start']) >= a and d._end(p['end']) <= b]:
        d._note('delete_row', p['phase_id'], f'phases: {p} ({why})', W)
        d.t['phases'].remove(p); d._drop_scope(p['phase_id'], why)
    d._note('delete_row', f'{pid}#{no}', f'spans: {sp} ({why})', W)
    d.t['spans'].remove(sp); d._renumber_spans(pid); d._touch('phases', 'spans'); d._recompute_dur(pid)

# ------------------------------------------------------------------ 0. vocabulary (coordinates, QIDs and zh titles from the English Wikipedia API, 2026-11-20)
for pl, lat, lon, qid in [('place.aberffraw', '53.188', '-4.463', 'Q319576'), ('place.caerwent', '51.6114', '-2.7686', 'Q1010177'),
                          ('place.dinefwr_castle', '51.8768', '-4.0184', 'Q2713117'),
                          ('place.garth_celyn', '53.234', '-4.019', 'Q3396898'), ('place.welshpool', '52.6597', '-3.1473', 'Q1024911')]:
    d.set_term('places', pl, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S242)')
for tid, en, zh, men, mzh, lat, lon, qid, nen, nzh in [
        ('place.mathrafal', 'Mathrafal', '马斯拉法尔', 'Meifod', '梅沃德', '52.6881', '-3.2875', 'Q3399905',
         'Royal seat of the kings of Powys in the Vyrnwy valley from the 8th century', '8世纪起波伊斯诸王位于弗恩威河谷之王廷'),
        ('place.craig_phadrig', 'Craig Phadrig', '克雷格法德里格', 'Inverness', '因弗内斯', '57.477', '-4.269', 'Q5181319',
         'Hillfort by Inverness, identified with the fortress near the Ness where Columba visited Bridei son of Maelchon', '因弗内斯旁之山堡，被认为即科伦巴拜访迈尔孔之子布里代之尼斯河畔要塞'),
        ('place.forteviot', 'Forteviot', '福蒂维奥特', 'Forteviot', '福蒂维奥特', '56.3394', '-3.5351', 'Q3776543',
         'Royal centre of the 9th-century Pictish kings in Strathearn', '9世纪皮克特诸王位于斯特拉森之王家中心'),
        ('place.harlech_castle', 'Harlech Castle', '哈勒克城堡', 'Harlech', '哈勒克', '52.86', '-4.11', 'Q540964',
         'Edward I\'s castle, taken by Owain Glyndŵr in 1404 and his court until 1409', '爱德华一世所筑城堡，1404年为欧文·格林杜尔所取，至1409年为其宫廷所在')]:
    d.add_term('places', id=tid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='GBR', lat=lat, lon=lon, wikidata=qid, note_en=nen, note_zh=nzh, source=W)
d.add_term('languages', id='lang.pictish', en='Pictish', zh='皮克特语', parent='lang.celtic', level='language', iso639_3='xpi', wikidata='Q856383',
           note_en='Insular Celtic language of the Picts, known from ogham and Latin inscriptions and names', note_zh='皮克特人之岛屿凯尔特语，见于欧甘与拉丁铭文及人名地名', source=W)
d.add_term('ethnic_groups', id='eth.pict', en='Pict', zh='皮克特', parent='eth.celtic_peoples', level='people', wikidata='Q102891', source=W)
KING, PRINCE, LORD = 'title.king', 'title.prince', 'title.lord'

# ------------------------------------------------------------------ 1. polity fields, names and spans (QIDs and titles from the English Wikipedia API, 2026-11-20)
for pid, art, qid in [(GWY, 'Kingdom of Gwynedd', 'Q816814'), (POW, 'Kingdom of Powys', 'Q769782'), (GWE, 'Kingdom of Gwent', 'Q2594661'),
                      (DEH, 'Deheubarth', 'Q837136'), (FAD, 'Powys Fadog', 'Q2564694'), (WEN, 'Powys Wenwynwyn', 'Q2670639')]:
    d.set_polity(pid, source=W, enwiki=art, wikidata=qid)
d.set_polity(GWY, source=W, name_en='Kingdom of Gwynedd', name_zh='格温内斯王国')       # §8 label rule 2: Gwynedd 450–1216 covers two-thirds of the years
d.set_polity(POW, source=W, founder_en='Cynan Garwyn', founder_zh='基南·加尔文')
d.set_polity(GWE, source=W, founder_en='Tewdrig', founder_zh='泰夫德里格')
for r in [x for x in d.t['polity_names'] if x['polity_id'] == GWY and x['name_en'] == 'Kingdom of Gwynedd']:
    d._note('delete_row', GWY, f'polity_names: {r} (now the label, S242)', W); d.t['polity_names'].remove(r); d._touch('polity_names')
d.add_name(GWY, 'historiographic', 'Principality of Wales', '威尔士亲王国', start=1216, end=1283, source=W,
           note_en='From the homage of the Welsh princes at Aberdyfi (1216); recognised by the Treaty of Montgomery (1267)', note_zh='自阿伯迪菲威尔士诸侯臣服（1216年）起；蒙哥马利条约（1267年）承认')
d.add_name(GWE, 'alternative', 'Morgannwg', '莫根努格', start=942, end=974, source=W,
           note_en='Name of the realm of Gwent and Glywysing under Morgan Hen (D1 a: a personal union)', note_zh='摩根·亨统治格温特与格利维辛时之国名（D1 a：君合国）')

# Gwynedd
ST(GWY, 1, (
    'Kingdom of Gwynedd from Cunedda, who by the Historia Brittonum (c. 829) came from Manaw Gododdin with his sons and expelled the Irish; '
    'the start rests on that narrative tradition, whose founder the references treat as possibly historical (S49 case note 1, the example '
    'given there), hence circa and disputed. Maelgwn (d. 547) is the first king named by a contemporary, Gildas. The Merfynion (from 825) '
    'and their Aberffraw line ruled to 942; kings of Deheubarth and others who took Gwynedd\'s throne (Hywel Dda 942–950, Maredudd ab Owain '
    '986–999, Llywelyn ap Seisyll 1018–1023, Gruffudd ap Llywelyn 1039–1063, the Mathrafal brothers 1063–1075, Trahaearn ap Caradog 1075–1081) '
    'are phases, their joint reigns over other kingdoms personal unions (§3.2). Ends 1081: Gruffudd ap Cynan, victor at Mynydd Carn, was '
    'seized at Rhug and imprisoned at Chester, and Hugh of Avranches and Robert of Rhuddlan held Gwynedd. Evidence tier A (I4 v1.24): first '
    'contemporary record c. 540 (Gildas on Maelgwn), before the midpoint (c. 865).'), (
    '格温内斯王国自库内达起：据《不列颠人史》（约829年），其率诸子自马诺·戈多丁南来，逐爱尔兰人；起始依据此叙事传统，参考文献视始祖或为史实（S49案例第1条即举此例），故作约数且有争议。'
    '马尔贡（547年卒）为首位见于同时代人吉尔达斯记载之王。梅尔芬王系（825年起）及其阿伯夫劳支系统治至942年；德赫巴思诸王及他人夺取格温内斯王位者（海威尔·达942—950年、'
    '马雷杜德·阿布·欧文986—999年、卢埃林·阿普·塞西尔1018—1023年、格鲁菲德·阿普·卢埃林1039—1063年、马斯拉法尔兄弟1063—1075年、特拉海恩·阿普·卡拉多格1075—1081年）'
    '作阶段处理，其兼领他国者为君合国（§3.2）。止于1081年：米尼斯卡恩之役胜者格鲁菲德·阿普·基南于鲁格被擒，囚于切斯特，阿夫朗什的休与鲁德兰的罗伯特据格温内斯。'
    '证据等级A（I4 v1.24）：最早同时代记载约为540年（吉尔达斯记马尔贡），早于中点（约865年）。'), W + ';' + TWL, cert='disputed', sp='circa')
ST(GWY, 2, (
    'After a gap (1081–1094: Gruffudd ap Cynan imprisoned at Chester; the earls of Chester and Robert of Rhuddlan held Gwynedd), Gruffudd, of '
    'the Aberffraw line, escaped and recovered the kingdom in the Welsh revolt of 1094 (secure by 1099): the same house and title within 25 '
    'years (§3.3). Owain Gwynedd styled himself prince; Llywelyn ab Iorwerth received the homage of the Welsh princes at Aberdyfi (1216) and '
    'Llywelyn ap Gruffudd was recognised as Prince of Wales by the Treaty of Montgomery (1267): one polity (v1.7, v1.19). The Treaty of '
    'Aberconwy (1277) cut the principality back to Gwynedd west of the Conwy. Ends 1283: Edward I\'s conquest; Llywelyn was killed at Cilmeri '
    '(11 December 1282) and Dafydd ap Gruffudd captured (June 1283) and executed.'), (
    '经中断（1081—1094年：格鲁菲德·阿普·基南囚于切斯特，切斯特伯爵与鲁德兰的罗伯特据格温内斯）后，阿伯夫劳支系之格鲁菲德脱逃，于1094年威尔士起义中收复王国（1099年稳固）：'
    '同一王室与称号于25年内恢复（§3.3）。欧文·格温内斯自称亲王；卢埃林·阿布·约尔韦思于阿伯迪菲受威尔士诸侯臣服（1216年），卢埃林·阿普·格鲁菲兹经蒙哥马利条约（1267年）'
    '获认威尔士亲王：同一政权（v1.7、v1.19）。阿伯康威条约（1277年）使亲王国退缩至康威河以西之格温内斯。止于1283年：爱德华一世征服；卢埃林战死于基尔梅里（1282年12月11日），'
    '达菲兹·阿普·格鲁菲兹被擒（1283年6月）处死。'), W + ';' + TWL + ';' + BWL)

# Powys (D2 a)
ST(POW, 1, (
    'Kingdom of Powys from Cynan Garwyn (fl. c. 600), praised in a poem attributed to Taliesin; his son Selyf fell at Chester (613). '
    'Traditional (nominal) start: c. 430 (the house of Gwrtheyrn, Vortigern); Cadeyrn, Cadell Ddyrnllwg and their successors are known from '
    'the Historia Brittonum\'s miracle story, genealogies and the Pillar of Eliseg (S49 case note 2). Elisedd ap Gwylog fought the Mercians and '
    'moved the court to Mathrafal. D2 a: at Cyngen\'s death in Rome (855) Powys passed to Rhodri Mawr of Gwynedd, heir through his mother Nest, '
    'and to Rhodri\'s son Merfyn and grandson Llywelyn (to 942); Hywel Dda, his line and their heirs held it with Deheubarth or Gwynedd '
    '(personal unions, §3.2), and Bleddyn ap Cynfyn inherited it from his half-brother Gruffudd ap Llywelyn through their mother Angharad '
    '(1063), founding the Mathrafal line. Henry I granted, withdrew and restored the princes\' lands (1102–1116) among the house (investiture). '
    'Ends 1160: Madog ap Maredudd died and his heir Llywelyn was killed; the kingdom was divided among his sons and nephew (an equal '
    'partition, S170), as Powys Fadog and Powys Wenwynwyn. Evidence tier A (I4 v1.24): first contemporary record c. 808 (the Annales Cambriae on '
    'Cadell ap Brochfael\'s death), before the midpoint (c. 880).'), (
    '波伊斯王国自基南·加尔文（约600年在位）起，见于托名塔列辛之颂诗；其子塞利夫战死于切斯特（613年）。传统（名义）起始：约430年（古尔希尔恩即沃蒂根家族）；'
    '卡代尔恩、卡德尔·迪尔恩鲁格及其后继者见于《不列颠人史》之神迹故事、谱系与埃利塞格石柱（S49案例第2条）。埃利塞德·阿普·格威洛格与麦西亚人交战，迁宫廷至马斯拉法尔。'
    'D2 a：基恩根卒于罗马（855年），波伊斯归经其母奈丝继承之格温内斯国王罗德里大王，再传其子梅尔芬与孙卢埃林（至942年）；海威尔·达、其后裔与继承人以德赫巴思或格温内斯之王兼领之'
    '（君合国，§3.2），布莱迪恩·阿普·基恩芬经其母安加拉德自同母兄格鲁菲德·阿普·卢埃林继承之（1063年），开创马斯拉法尔王系。亨利一世于王室成员间授予、收回并恢复诸侯领地'
    '（1102—1116年；属册封）。止于1160年：马多格·阿普·马雷杜德卒，其继承人卢埃林被杀；王国分予其诸子与侄（均分，S170），即北波伊斯与南波伊斯。'
    '证据等级A（I4 v1.24）：最早同时代记载约为808年（《坎布里亚年代记》记卡德尔·阿普·布罗赫法尔之卒），早于中点（约880年）。'), W, cert='disputed', sp='circa')

# Gwent (D1 a; Gruffudd ap Llywelyn's conquest a gap)
ST(GWE, 1, (
    'Kingdom of Gwent (with Glywysing) from Tewdrig (late 6th century) and his son Meurig, kings in the Book of Llandaff, whose charters '
    'are later copies of records of the 7th–8th centuries. Traditional (nominal) start: c. 450 (Ynyr Gwent; Ynyr, Caradog Freichfras and Erb '
    'are known from pedigrees and 11th-century lives, S49 case note 2). Meurig and his descendants Morgan ab Athrwys and Ithel ap Morgan held '
    'Gwent and Glywysing together. D1 a: at Ithel\'s death (c. 745) his sons divided the realm; Gwent stayed with Ffernfael ab Ithel and his '
    'line, and Glywysing became a kingdom of its own (added in S242), whose king had the higher status (Asser names "Brochfael and Ffernfael, '
    'sons of Meurig and kings of Gwent" beside Hywel ap Rhys of Glywysing). Morgan Hen held Gwent from c. 930 and Glywysing from 942 '
    '(Morgannwg, a personal union to 974). Ends 1055: Gruffudd ap Llywelyn took Gwent and Morgannwg. Evidence tier A (I4 v1.24): first '
    'contemporary record c. 600 (the Llandaff charters of Meurig, as later copies of contemporary records, rule 2), at the start; borderline '
    'in that the copies were reworked in the 12th century.'), (
    '格温特王国（兼格利维辛）自泰夫德里格（6世纪末）及其子默里格起，二人为《兰达夫书》所载之王，其特许状为7至8世纪记录之后世抄本。传统（名义）起始：约450年'
    '（伊尼尔·格温特；伊尼尔、卡拉多格·弗莱赫弗拉斯与埃尔布见于谱系与11世纪圣徒传，S49案例第2条）。默里格及其后裔摩根·阿普·阿斯里斯、伊塞尔·阿普·摩根兼领格温特与格利维辛。'
    'D1 a：伊塞尔卒（约745年），诸子分国；格温特归费恩法尔·阿普·伊塞尔一系，格利维辛自成一国（S242增列），其王地位较高（阿瑟尔称“默里格之子、格温特诸王布罗赫法尔与费恩法尔”，'
    '另有格利维辛之霍威尔·阿普·里斯）。摩根·亨约930年起领格温特，942年起兼领格利维辛（莫根努格，君合国至974年）。止于1055年：格鲁菲德·阿普·卢埃林取格温特与莫根努格。'
    '证据等级A（I4 v1.24）：最早同时代记载约为600年（默里格之兰达夫特许状，属同时代记录之后世抄本，第2条），即在开端；抄本经12世纪改写，属边缘情形。'), W, cert='disputed', sp='circa', end=1055)
d.add_span(GWE, start=1063, end=1075, start_precision='exact', end_precision='exact', certainty='probable', source=W,
           phase={'name_en': 'Cadwgan ap Meurig', 'name_zh': '卡德瓦根·阿普·默里格'},
           note_en=('After a gap (1055–1063: Gruffudd ap Llywelyn\'s conquest; he ruled Gwent from Gwynedd as king of the Welsh), Cadwgan ap Meurig, '
                    'grandson of Hywel ab Owain of Glywysing, was king in Gwent and Morgannwg at Gruffudd\'s death: the native house returned under '
                    'the same title within 25 years (§3.3). Earl Harold\'s hunting lodge at Portskewett was razed by Caradog ap Gruffydd (1065); '
                    'William FitzOsbern defeated "Caducan" (c. 1070) and the Normans held lowland Gwent. Ends 1075: Caradog ap Gruffydd took what '
                    'was left of Gwent from Cadwgan and joined it to his Glywysing; Gwent was not again a kingdom (marcher lordships by 1081).'),
           note_zh=('经中断（1055—1063年：格鲁菲德·阿普·卢埃林征服；其以威尔士人之王自格温内斯统治格温特）后，格利维辛之霍威尔·阿布·欧文之孙卡德瓦根·阿普·默里格于格鲁菲德卒时'
                    '为格温特与莫根努格之王：本土王室于25年内以同一称号恢复（§3.3）。卡拉多格·阿普·格鲁菲德焚毁哈罗德伯爵于波特斯丘伊特之猎舍（1065年）；威廉·菲茨奥斯本击败“卡杜坎”'
                    '（约1070年），诺曼人据格温特低地。止于1075年：卡拉多格·阿普·格鲁菲德自卡德瓦根手中夺取格温特残余并入其格利维辛；格温特此后不复为王国（1081年前已成边区领地）。'))

# Deheubarth (D4 a: from Hywel Dda's conquest of Dyfed, 905)
ST(DEH, 1, (
    'Deheubarth ("the right-hand part", the south) from Hywel Dda\'s conquest of Dyfed (905): Hywel and his father Cadell ap Rhodri, king of '
    'Seisyllwg, killed Llywarch ap Hyfaidd (904) and his brother Rhodri (905), and Hywel took Dyfed, later said to be by marriage to Llywarch\'s '
    'daughter Elen (D4 a: a conquest by a house from outside, R2, so a new polity). Hywel shared Seisyllwg with his brother Clydog from 909 and '
    'held it alone from 920, the usual date for Deheubarth\'s formation. Nominal start: 920 (Hywel joined Seisyllwg and Dyfed). He held Gwynedd '
    'and Powys from 942 (personal union) and his laws were later ascribed to an assembly at Whitland. The kingship was often contested: kings '
    'of Gwynedd (Cynan ap Hywel, Llywelyn ap Seisyll, Gruffudd ap Llywelyn) and of Glywysing (Rhydderch ab Iestyn, Gruffudd ap Rhydderch) '
    'who took Deheubarth\'s throne are phases and personal unions (the reading of Stage 2). Ends 1093: Rhys ap Tewdwr was killed near Brecon '
    'and the Normans overran Dyfed and Ystrad Tywi. Evidence tier A (I4 v1.24): first contemporary record c. 928 (Hywel attests Æthelstan\'s '
    'charters as subregulus), at the start.'), (
    '德赫巴思（“右手之地”，即南方）自海威尔·达征服戴费德（905年）起：海威尔与其父塞西尔威格国王卡德尔·阿普·罗德里杀卢瓦赫·阿普·海法伊德（904年）及其弟罗德里（905年），'
    '海威尔取戴费德，后世称系娶卢瓦赫之女埃伦而得（D4 a：外来王室之征服，R2，故为新政权）。海威尔自909年与其弟克莱多格共领塞西尔威格，920年起独领之，为德赫巴思形成之通行年份。'
    '名义起始：920年（海威尔合并塞西尔威格与戴费德）。其942年起兼领格温内斯与波伊斯（君合国），其法典后世托为惠特兰会议所定。王位屡遭争夺：格温内斯诸王（基南·阿普·霍威尔、'
    '卢埃林·阿普·塞西尔、格鲁菲德·阿普·卢埃林）与格利维辛诸王（里泽尔赫·阿布·伊斯廷、格鲁菲德·阿普·里泽尔赫）夺取德赫巴思王位者作阶段及君合国处理（第二阶段之读法）。'
    '止于1093年：里斯·阿普·图德尔战死于布雷肯附近，诺曼人席卷戴费德与伊斯特拉德图伊。证据等级A（I4 v1.24）：最早同时代记载约为928年（海威尔以副王身份署埃塞尔斯坦之特许状），即在开端。'),
    W + ';' + TWL, start=905, sp='exact')
ST(DEH, 2, (
    'After a gap (1093–1116: Norman conquest after Rhys ap Tewdwr fell near Brecon), his son Gruffudd ap Rhys recovered part of the kingdom '
    '(Cantref Mawr) in the revolt of 1116 and held it, at times with Henry I\'s leave; his sons Anarawd, Cadell and Maredudd rebuilt it after '
    'Crug Mawr (1136), and the Lord Rhys (1155–1197), dominant in Wales after 1171, held the title Justice of South Wales from Henry II (§3.3: '
    'the same house, 23 years). Ends 1197: the Lord Rhys died and his sons divided Deheubarth (an equal partition, S170); Llywelyn ab Iorwerth '
    'apportioned it among them at Aberdyfi (1216).'), (
    '经中断（1093—1116年：里斯·阿普·图德尔战死于布雷肯附近后诺曼人征服）后，其子格鲁菲德·阿普·里斯于1116年起义中收复王国一部（大坎特雷夫）并据之，时得亨利一世许可；'
    '其子阿纳拉乌德、卡德尔与马雷杜德于克鲁格马尔之役（1136年）后重建王国，里斯勋爵（1155—1197年）1171年后称雄威尔士，受亨利二世封南威尔士政法官（§3.3：同一王室，相隔23年）。'
    '止于1197年：里斯勋爵卒，诸子分裂德赫巴思（均分，S170）；1216年大卢埃林于阿伯迪菲为之分地。'), W + ';' + TWL + ';' + BWL)

# Powys Fadog (D6 a)
ST(FAD, 1, (
    'Northern Powys (Powys Fadog) under Gruffudd Maelor I after the division of Powys (1160); named after Madog ap Gruffudd Maelor (1191–1236), '
    'founder of Valle Crucis, who sided with King John against Llywelyn ab Iorwerth (1211–1212) and with Llywelyn after it. Gruffudd ap Madog '
    'took Henry III\'s side in the 1240s. D6 a: ends 1258, when he submitted to Llywelyn ap Gruffudd with the other Welsh lords; from then he '
    'held Bromfield as Llywelyn\'s vassal, and Henry III granted Llywelyn the homage of the Welsh lords at Montgomery (1267): a vassal who made '
    'war only in his lord\'s wars fails V3. Nominal end: 1277 (Madog ap Gruffudd died; his sons\' lands passed into Edward I\'s wardship after the '
    'Treaty of Aberconwy). Its later seat, Castell Dinas Brân, was built in the 1260s.'), (
    '北波伊斯1160年波伊斯分裂后归格鲁菲兹·梅洛尔一世；以瓦莱克鲁西斯修道院之创建者马多格·阿普·格鲁菲兹·梅洛尔（1191—1236年）得名，其曾助约翰王攻大卢埃林（1211—1212年），'
    '此后附从卢埃林。格鲁菲兹·阿普·马多格于1240年代附从亨利三世。D6 a：止于1258年，是年其与其他威尔士领主臣服卢埃林·阿普·格鲁菲兹；此后其以卢埃林之封臣领布罗姆菲尔德，'
    '亨利三世于蒙哥马利将威尔士领主之效忠授予卢埃林（1267年）：仅随宗主作战之封臣不合V3。名义终止：1277年（马多格·阿普·格鲁菲兹卒；阿伯康威条约后其诸子领地归爱德华一世监护）。'
    '其后之驻地迪纳斯布兰城堡建于1260年代。'), W, cert='disputed', end=1258, drop_phases=True)

# Powys Wenwynwyn (D6 a): spans 4 (1263–1274) and 5 (1277–1283) dropped
DROP_SPAN(WEN, 5, 'D6 a: Gruffudd ap Gwenwynwyn restored as Edward I\'s vassal (1277–1283), not a polity of his own')
DROP_SPAN(WEN, 4, 'D6 a: Gruffudd ap Gwenwynwyn restored as Llywelyn ap Gruffudd\'s vassal (1263–1274), not a polity of his own')
ST(WEN, 1, (
    'Southern Powys (Powys Wenwynwyn) under Owain Cyfeiliog after the division of Powys (1160); named after his son Gwenwynwyn (1195–1216), the '
    'chief rival of Llywelyn ab Iorwerth, who annexed Arwystli (1197) and led the Welsh against the marcher lords (Painscastle, 1198). The seat '
    'was Pool (Welshpool). Ends 1208: King John held Gwenwynwyn at Shrewsbury and Llywelyn seized Southern Powys.'), (
    '南波伊斯1160年波伊斯分裂后归欧文·基菲利奥格；以其子格温温温（1195—1216年）得名，后者为大卢埃林之主要对手，吞并阿威斯特利（1197年），率威尔士人攻边区领主（佩恩斯城堡，1198年）。'
    '驻地为浦尔（威尔士浦）。止于1208年：约翰王于什鲁斯伯里扣押格温温温，卢埃林夺取南波伊斯。'), W)
ST(WEN, 3, (
    'After a gap (1216–1241: Llywelyn ab Iorwerth drove out Gwenwynwyn, who died in exile, and ruled Southern Powys), his son Gruffudd ap '
    'Gwenwynwyn was restored by Henry III when Dafydd ap Llywelyn submitted (Gwerneigron, 1241): the same house within 25 years (§3.3); he made '
    'war on Gwynedd as Henry\'s ally. D6 a: ends 1257, when Llywelyn ap Gruffudd drove Gruffudd into exile and took his land; Gruffudd returned '
    'in 1263 as Llywelyn\'s vassal and in 1277 as Edward I\'s (after his plot against Llywelyn, 1274), neither a polity of his own. Nominal end: '
    '1283 (the Parliament of Shrewsbury; the de la Pole family held the marcher lordship of Powis).'), (
    '经中断（1216—1241年：大卢埃林逐格温温温（卒于流亡），自领南波伊斯）后，达菲兹·阿普·卢埃林臣服时（格温奈格伦，1241年），亨利三世复立其子格鲁菲兹·阿普·格温温温：'
    '同一王室于25年内恢复（§3.3）；其以亨利之盟友身份攻格温内斯。D6 a：止于1257年，是年卢埃林·阿普·格鲁菲兹逐格鲁菲兹流亡并取其地；格鲁菲兹1263年以卢埃林之封臣、'
    '1277年（1274年谋刺卢埃林事败后）以爱德华一世之封臣复归，皆非自主政权。名义终止：1283年（什鲁斯伯里议会；德拉波尔家族领波伊斯边区领地）。'), W)

# ------------------------------------------------------------------ 2. adds (D1 a, D3 a, D4 a; Pictland and Glyndŵr's Wales from the screening)
def ADD(fields, spans, phases, src, why):
    base = {'region_id': WE, 'lineage_id': '', 'qualifier_en': '', 'qualifier_zh': '', 'present_day_codes': 'GBR'}
    base.update(fields)
    return d.add_polity(fields=base, spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)

GLY = ADD({'name_en': 'Kingdom of Glywysing', 'name_zh': '格利维辛王国', 'enwiki': 'Glywysing', 'wikidata': 'Q2253783', 'evidence_tier': 'A',
           'founder_en': 'Rhys ab Ithel', 'founder_zh': '里斯·阿普·伊塞尔'},
          [{'start': 745, 'end': 1055, 'start_precision': 'circa', 'end_precision': 'exact', 'certainty': 'disputed', 'source': W, 'note_en': TAG[0] + (
              'S239 C027; D1 a. The kingdom of south-east Wales between the Usk and the Neath (later Glamorgan), held with Gwent by Meurig ap '
              'Tewdrig\'s descendants until Ithel ap Morgan died (c. 745), when his sons divided the realm: Rhys ab Ithel and his brothers took '
              'Glywysing, and Gwent stayed with Ffernfael ab Ithel (P00214); an equal partition ends the united realm\'s claim on both (S170), and '
              'Gwent kept the older line\'s name. Asser (c. 893) names Hywel ap Rhys, king of Glywysing, who with the kings of Gwent sought Alfred\'s '
              'lordship against Ealdorman Æthelred; Glywysing "had the higher status". Morgan Hen held Glywysing and Gwent together as Morgannwg '
              '(942–974, a personal union), and the name Morgannwg stayed with Glywysing. Its kings Rhydderch ab Iestyn and Gruffudd ap Rhydderch '
              'also took Deheubarth (1023–1033, 1045–1055). Ends 1055: Gruffudd ap Llywelyn killed Gruffudd ap Rhydderch and took Morgannwg. Evidence '
              'tier A (I4 v1.24): first contemporary record c. 893 (Asser on Hywel ap Rhys), before the midpoint (c. 915); the earlier kings are '
              'known from the Llandaff charters (later copies).'),
            'note_zh': TAG[1] + (
              'S239 C027；D1 a。乌斯克河与尼思河间之东南威尔士王国（后之格拉摩根），默里格·阿普·泰夫德里格之后裔兼领之以格温特，至伊塞尔·阿普·摩根卒（约745年），诸子分国：'
              '里斯·阿普·伊塞尔及其兄弟得格利维辛，格温特归费恩法尔·阿普·伊塞尔（P00214）；均分终结统一王国（S170），格温特保留旧国名。阿瑟尔（约893年）记格利维辛国王霍威尔·阿普·里斯'
              '与格温特诸王同求阿尔弗雷德庇护以抗郡长埃塞尔雷德；格利维辛“地位较高”。摩根·亨兼领格利维辛与格温特，称莫根努格（942—974年，君合国），莫根努格之名此后归格利维辛。'
              '其王里泽尔赫·阿布·伊斯廷与格鲁菲德·阿普·里泽尔赫亦夺德赫巴思（1023—1033年、1045—1055年）。止于1055年：格鲁菲德·阿普·卢埃林杀格鲁菲德·阿普·里泽尔赫，取莫根努格。'
              '证据等级A（I4 v1.24）：最早同时代记载约为893年（阿瑟尔记霍威尔·阿普·里斯），早于中点（约915年）；此前诸王见于兰达夫特许状（后世抄本）。')},
           {'start': 1063, 'end': 1091, 'start_precision': 'exact', 'end_precision': 'circa', 'certainty': 'probable', 'source': W, 'note_en': (
              'After a gap (1055–1063: Gruffudd ap Llywelyn\'s conquest), Cadwgan ap Meurig, grandson of Hywel ab Owain, was king in Morgannwg and '
              'Gwent at Gruffudd\'s death, with Caradog ap Gruffydd (son of Gruffudd ap Rhydderch) under him: the native house returned under the same '
              'title within 25 years (§3.3). Caradog deposed Cadwgan (1075), joined Gwent to Glywysing and claimed Deheubarth; he was killed at '
              'Mynydd Carn (1081). Ends c. 1091: Iestyn ap Gwrgant, the last native king, was overthrown by Robert Fitzhamon, who made Morgannwg the '
              'Norman lordship of Glamorgan; Iestyn\'s sons kept Afan and Caradog\'s son Owain Caerleon.'),
            'note_zh': (
              '经中断（1055—1063年：格鲁菲德·阿普·卢埃林征服）后，霍威尔·阿布·欧文之孙卡德瓦根·阿普·默里格于格鲁菲德卒时为莫根努格与格温特之王，格鲁菲德·阿普·里泽尔赫之子'
              '卡拉多格·阿普·格鲁菲德居其下：本土王室于25年内以同一称号恢复（§3.3）。卡拉多格废卡德瓦根（1075年），并格温特入格利维辛，并争德赫巴思；战死于米尼斯卡恩（1081年）。'
              '约1091年终：末代本土国王伊斯廷·阿普·格温特为罗伯特·菲茨哈蒙所推翻，莫根努格成为诺曼之格拉摩根领地；伊斯廷诸子保有阿凡，卡拉多格之子欧文保有卡利恩。')}],
          [P(745, 840, 'Rhys ab Ithel to Rhys ab Arthfael', '自里斯·阿普·伊塞尔至里斯·阿普·阿斯法尔',
             'From the division at Ithel ap Morgan\'s death (c. 745): Rhys ab Ithel and his brothers, Arthfael Hen, the Llandaff grants, until Hywel ap Rhys (c. 840).',
             '自伊塞尔·阿普·摩根卒时分国（约745年）起：里斯·阿普·伊塞尔及其兄弟，老阿斯法尔，兰达夫赐地，至霍威尔·阿普·里斯（约840年）止。'),
           P(840, 942, 'Hywel ap Rhys and his sons', '霍威尔·阿普·里斯及其诸子',
             'From Hywel ap Rhys (c. 840): the submission to Alfred against Mercia, Owain ap Hywel and his sons, until Morgan Hen joined Glywysing to Gwent (942).',
             '自霍威尔·阿普·里斯（约840年）起：为抗麦西亚臣服阿尔弗雷德，欧文·阿普·霍威尔及其诸子，至摩根·亨合格利维辛与格温特（942年）止。'),
           P(942, 1055, 'Morgannwg', '莫根努格',
             'From Morgan Hen\'s union of Glywysing and Gwent (942): the separation at his death (974), Hywel ab Owain, Rhydderch ab Iestyn and Gruffudd ap Rhydderch in Deheubarth, until Gruffudd ap Llywelyn\'s conquest (1055).',
             '自摩根·亨合格利维辛与格温特（942年）起：其卒后复分（974年），霍威尔·阿布·欧文，里泽尔赫·阿布·伊斯廷与格鲁菲德·阿普·里泽尔赫据德赫巴思，至格鲁菲德·阿普·卢埃林征服（1055年）止。'),
           P(1063, 1091, 'Cadwgan ap Meurig to Iestyn ap Gwrgant', '自卡德瓦根·阿普·默里格至伊斯廷·阿普·格温特',
             'From the restoration at Gruffudd ap Llywelyn\'s death (1063): the Norman advance into Gwent, Caradog ap Gruffydd\'s union with Gwent and his death at Mynydd Carn, until Robert Fitzhamon\'s conquest (c. 1091).',
             '自格鲁菲德·阿普·卢埃林卒后复国（1063年）起：诺曼人进入格温特，卡拉多格·阿普·格鲁菲德并格温特及其战死于米尼斯卡恩，至罗伯特·菲茨哈蒙征服（约1091年）止。')],
          W, 'S239 C027 add (D1 a)')

DYF = ADD({'name_en': 'Kingdom of Dyfed', 'name_zh': '戴费德王国', 'enwiki': 'Kingdom of Dyfed', 'wikidata': 'Q956451', 'evidence_tier': 'A',
           'founder_en': 'Vortiporius', 'founder_zh': '沃蒂波里乌斯'},
          [{'start': 540, 'end': 905, 'start_precision': 'circa', 'end_precision': 'exact', 'certainty': 'disputed', 'source': W, 'note_en': TAG[0] + (
              'S239 C032; D4 a. The kingdom of south-west Wales on the land of the Demetae (Pembrokeshire and west Carmarthenshire), ruled by a '
              'line of Irish (Déisi) origin. Starts with Vortiporius, the first attested king: Gildas (c. 540) rebukes him as "tyrant of the '
              'Demetae", and the Castelldwyran stone names him protictor (S49 case note 2). Traditional (nominal) start: 5th century (Triffyn Farfog '
              'and Aergol Lawhir, known from the Harleian genealogies and the Expulsion of the Déisi). The kings to the late 8th century are known '
              'only from the genealogies (not entered); the Annales Cambriae record Maredudd ap Tewdws (d. 797) and his successors; Coenwulf of '
              'Mercia ravaged Dyfed (818), and Asser names King Hyfaidd, who sought Alfred\'s lordship against the sons of Rhodri Mawr. Ends 905: '
              'Hywel Dda and his father Cadell, kings in Seisyllwg, killed Llywarch ap Hyfaidd (904) and Rhodri ap Hyfaidd (905), and Hywel took the '
              'kingdom (P00394), later said to be by marriage to Llywarch\'s daughter Elen. Evidence tier A (I4 v1.24): first contemporary record '
              'c. 540 (Gildas on Vortiporius), at the start.'),
            'note_zh': TAG[1] + (
              'S239 C032；D4 a。德米泰人故地（彭布罗克郡与卡马森郡西部）之西南威尔士王国，由爱尔兰（德伊西人）裔王室统治。始于首位有据可考之王沃蒂波里乌斯：吉尔达斯（约540年）'
              '斥其为“德米泰人之暴君”，卡斯特尔德威兰石碑称其为“护卫官”（S49案例第2条）。传统（名义）起始：5世纪（特里芬·法尔沃格与艾尔戈尔·劳希尔，见于哈利谱系与《德伊西人之放逐》）。'
              '至8世纪末诸王仅见于谱系（不列入）；《坎布里亚年代记》载马雷杜德·阿普·图德斯（797年卒）及其后继者；麦西亚之琴伍尔夫蹂躏戴费德（818年），阿瑟尔记海法伊德王为抗罗德里大王诸子'
              '求阿尔弗雷德庇护。止于905年：塞西尔威格诸王海威尔·达及其父卡德尔杀卢瓦赫·阿普·海法伊德（904年）与罗德里·阿普·海法伊德（905年），海威尔取其国（P00394），后世称系娶卢瓦赫之女埃伦而得。'
              '证据等级A（I4 v1.24）：最早同时代记载约为540年（吉尔达斯记沃蒂波里乌斯），即在开端。')}],
          [P(540, 797, 'Vortiporius and the genealogical kings', '沃蒂波里乌斯与谱系诸王',
             'Long phase: no Ph2 or Ph3 turning point is datable; the kings are known only from the genealogies. From Vortiporius (c. 540): the union with Brycheiniog under Cloten and Rhain ap Cadwgan, the loss of Ystrad Tywi to Seisyll of Ceredigion, until Maredudd ap Tewdws\'s death (797).',
             '长阶段：无可定年之Ph2或Ph3转折点；诸王仅见于谱系。自沃蒂波里乌斯（约540年）起：克洛滕与莱因·阿普·卡德瓦根时与布里赫尼奥格联合，伊斯特拉德图伊失于锡尔迪金之塞西尔，至马雷杜德·阿普·图德斯卒（797年）止。'),
           P(797, 905, 'Rhain ap Maredudd to Rhodri ap Hyfaidd', '自莱因·阿普·马雷杜德至罗德里·阿普·海法伊德',
             'From Rhain ap Maredudd\'s accession (797): Viking raids, Coenwulf\'s ravaging (818), Hyfaidd\'s submission to Alfred, until Hywel Dda\'s conquest (905).',
             '自莱因·阿普·马雷杜德即位（797年）起：维京侵扰，琴伍尔夫之蹂躏（818年），海法伊德臣服阿尔弗雷德，至海威尔·达征服（905年）止。')],
          W, 'S239 C032 add (D4 a)')

DUM = ADD({'name_en': 'Kingdom of Dumnonia', 'name_zh': '杜姆诺尼亚王国', 'enwiki': 'Dumnonia', 'wikidata': 'Q313136', 'evidence_tier': 'A',
           'founder_en': 'Constantine', 'founder_zh': '君士坦丁'},
          [{'start': 540, 'end': 838, 'start_precision': 'circa', 'end_precision': 'exact', 'certainty': 'disputed', 'source': W + ';' + OCD, 'note_en': TAG[0] + (
              'S239 C031; D3 a. The Brittonic kingdom of the south-western peninsula (Devon, Cornwall and west Somerset; to the English "West '
              'Wales"). Starts with Constantine, the first attested king: Gildas (c. 540) rebukes "the tyrant whelp of the unclean lioness of '
              'Damnonia" (S49 case note 2). Traditional (nominal) start: 5th century (Erbin and Geraint son of Erbin of the genealogies and poetry). '
              'Only two kings are named before the conquest, Constantine and Geraint, to whom Aldhelm wrote on Easter (c. 705) and whom Ine defeated '
              '(710); the kingdom\'s wars with Wessex are recorded in the Anglo-Saxon Chronicle (Peonnum 658, 682, 710, Hehil 722, 753, 815, Gafulford '
              '825, Hingston Down 838), so a standing kingdom acted for itself across three centuries (I1–I3) though its kings are mostly unknown; '
              'the references treat it as one kingdom, shrinking to Cornwall (§3.3: no break is recorded). Ends 838: the Cornish and their Danish '
              'allies were routed by Ecgberht at Hingston Down, and Cornwall came under West Saxon lordship. Nominal end: 875 (Dungarth, "king of '
              'Cerniu", drowned; probably an under-king of Wessex). Evidence tier A (I4 v1.24): first contemporary record c. 540 (Gildas on '
              'Constantine), at the start.'),
            'note_zh': TAG[1] + (
              'S239 C031；D3 a。西南半岛（德文、康沃尔与萨默塞特西部；英格兰人称“西威尔士”）之布立吞王国。始于首位有据可考之王君士坦丁：吉尔达斯（约540年）斥“达姆诺尼亚不洁母狮之暴君幼崽”'
              '（S49案例第2条）。传统（名义）起始：5世纪（谱系与诗歌中之埃尔宾与埃尔宾之子杰兰特）。被征服前仅有二王留名：君士坦丁与杰兰特，奥尔德海姆曾致书杰兰特论复活节（约705年），'
              '伊内败之（710年）；其与威塞克斯之战事载于《盎格鲁-撒克逊编年史》（佩奥纳姆658年、682年、710年、赫希尔722年、753年、815年、加弗尔福德825年、亨斯顿丘838年），'
              '故一常设王国三个世纪间自主行动（I1—I3），虽其王多不可考；参考文献视为同一王国，逐渐退缩至康沃尔（§3.3：无中断记载）。止于838年：康沃尔人及其丹麦盟军于亨斯顿丘为埃格伯特所败，'
              '康沃尔归西撒克逊宗主。名义终止：875年（“凯尔纽国王”敦加斯溺亡；或为威塞克斯之附庸王）。证据等级A（I4 v1.24）：最早同时代记载约为540年（吉尔达斯记君士坦丁），即在开端。')}],
          [P(540, 658, 'Constantine to Peonnum', '自君士坦丁至佩奥纳姆',
             'From Constantine (c. 540): the kingdom from the Parrett to Land\'s End, its links with Brittany and Wales, Dyrham (577) and Bradford-on-Avon (652), until the West Saxon victory at Peonnum (658).',
             '自君士坦丁（约540年）起：自帕雷特河至兰兹角之王国，与布列塔尼及威尔士之联系，戴勒姆之役（577年）与埃文河畔布拉德福德之役（652年），至西撒克逊人胜于佩奥纳姆（658年）止。'),
           P(658, 710, 'Devon and Cornwall to Geraint', '杰兰特时之德文与康沃尔',
             'From the loss of the land east of the Parrett (658): the West Saxon advance into Devon, Aldhelm\'s letter to Geraint, until Ine\'s victory over Geraint (710).',
             '自失帕雷特河以东之地（658年）起：西撒克逊人推进至德文，奥尔德海姆致杰兰特之信，至伊内败杰兰特（710年）止。'),
           P(710, 838, 'West Wales', '西威尔士',
             'From Ine\'s war with Geraint (710): the British victory at Hehil (722), Ecgberht\'s harrying (815), the war of 825, until Hingston Down (838).',
             '自伊内攻杰兰特（710年）起：布立吞人胜于赫希尔（722年），埃格伯特之蹂躏（815年），825年之战，至亨斯顿丘之役（838年）止。')],
          W + ';' + OCD, 'S239 C031 add (D3 a)')

PIC = ADD({'name_en': 'Kingdom of the Picts', 'name_zh': '皮克特王国', 'enwiki': 'Fortriu', 'wikidata': 'Q567986', 'evidence_tier': 'A',
           'founder_en': 'Bridei I', 'founder_zh': '布里代一世'},
          [{'start': 554, 'end': 843, 'start_precision': 'circa', 'end_precision': 'exact', 'certainty': 'probable', 'source': W + ';' + TSC + ';' + BPI, 'note_en': TAG[0] + (
              'S239 C035. The over-kingdom of the Picts north of the Forth, led by Fortriu (Moray and Easter Ross). Starts with Bridei son of '
              'Maelchon, the first king recorded in several early sources: Bede and Adomnán place Columba\'s visit to his fortress by the Ness '
              '(c. 565), and the Irish annals record his battles and death (c. 584) (S49 case note 2). Traditional (nominal) start: 5th century '
              '(the Pictish Chronicle\'s earlier kings from Drest son of Erp, entries in a list compiled c. 724). Northumbria held the southern Picts '
              'tributary until Bridei son of Bili destroyed Ecgfrith\'s army at Nechtansmere (685); Nechtan son of Der-Ilei wrote to Ceolfrith of '
              'Jarrow and adopted the Roman Easter (c. 710); Óengus son of Fergus conquered Dál Riata (741) and fought Strathclyde and Northumbria; '
              'his house held the kingdom until the Vikings killed Eógan son of Óengus (839). D5 a: ends 843, when Kenneth son of Alpín, of the Dál '
              'Riatan house in tradition, took the kingship (Scotland, P00341); rival kings held out to c. 848. The Irish annals still call his '
              'successors kings of the Picts until Donald II (d. 900). Evidence tier A (I4 v1.24): first contemporary record c. 600 (the Iona '
              'chronicle in the Annals of Ulster), before the midpoint (c. 698).'),
            'note_zh': TAG[1] + (
              'S239 C035。福斯湾以北之皮克特人霸主王国，以福特留（马里与东罗斯）为首。始于迈尔孔之子布里代，为首位见于多种早期史料之王：比德与阿多姆南记科伦巴访其尼斯河畔要塞（约565年），'
              '爱尔兰年代记载其征战与卒年（约584年）（S49案例第2条）。传统（名义）起始：5世纪（《皮克特编年史》中自埃尔普之子德雷斯特起之早期诸王，属约724年编成之王表条目）。'
              '诺森布里亚令南皮克特人纳贡，至比利之子布里代于内克坦斯米尔歼埃格弗里斯之军（685年）；德尔-伊莱之子内赫坦致书贾罗之切奥尔弗里思，采用罗马复活节（约710年）；'
              '弗格斯之子厄恩古斯征服达尔里亚达（741年），与斯特拉斯克莱德及诺森布里亚交战；其家族据王国至维京人杀厄恩古斯之子埃奥甘（839年）。D5 a：止于843年，是年传统上出自达尔里亚达王室之'
              '阿尔平之子肯尼思取得王位（苏格兰，P00341）；对立诸王坚持至约848年。爱尔兰年代记仍称其继承者为皮克特人之王，至唐纳德二世（900年卒）。'
              '证据等级A（I4 v1.24）：最早同时代记载约为600年（《阿尔斯特年代记》中之爱奥那编年），早于中点（约698年）。')}],
          [P(554, 653, 'Bridei son of Maelchon to Talorc', '自迈尔孔之子布里代至塔洛尔克',
             'From Bridei son of Maelchon (c. 554): Columba\'s mission, the kings of the Pictish Chronicle\'s later list, until Talorgan son of Eanfrith (653).',
             '自迈尔孔之子布里代（约554年）起：科伦巴传教，《皮克特编年史》后期王表诸王，至埃恩弗里思之子塔洛尔根（653年）止。'),
           P(653, 685, 'Northumbrian overlordship', '诺森布里亚宗主时期',
             'From Talorgan son of Eanfrith (653): Oswiu\'s and Ecgfrith\'s overlordship of the southern Picts and the revolt of 672, until Nechtansmere (685).',
             '自埃恩弗里思之子塔洛尔根（653年）起：奥斯维乌与埃格弗里斯对南皮克特人之宗主权及672年之反抗，至内克坦斯米尔之役（685年）止。'),
           P(685, 729, 'Bridei son of Bili and the sons of Der-Ilei', '比利之子布里代与德尔-伊莱诸子',
             'From Nechtansmere (685): the Verturian hegemony, Nechtan\'s Easter reform and churches, the civil war of 724–729, until Óengus son of Fergus took the kingship (729).',
             '自内克坦斯米尔之役（685年）起：福特留霸权，内赫坦之复活节改革与建堂，724—729年内战，至弗格斯之子厄恩古斯得王位（729年）止。'),
           P(729, 789, 'Óengus son of Fergus and his successors', '弗格斯之子厄恩古斯及其继承者',
             'From Óengus\'s accession (729): the conquest of Dál Riata (741), wars with Strathclyde and Northumbria, Ciniod and his successors, until Caustantín son of Fergus (789).',
             '自厄恩古斯即位（729年）起：征服达尔里亚达（741年），与斯特拉斯克莱德及诺森布里亚交战，奇尼奥德及其继承者，至弗格斯之子考斯坦丁（789年）止。'),
           P(789, 843, 'The house of Caustantín son of Fergus', '弗格斯之子考斯坦丁家族',
             'From Caustantín\'s accession (789): Dunkeld and Forteviot, kings in Dál Riata too, the Viking defeat of 839 and the rival kings, until Kenneth son of Alpín (843).',
             '自考斯坦丁即位（789年）起：邓凯尔德与福蒂维奥特，兼为达尔里亚达之王，839年败于维京人与诸王并立，至阿尔平之子肯尼思（843年）止。')],
          W + ';' + TSC, 'S239 C035 add')

OGL = ADD({'name_en': 'Principality of Wales', 'name_zh': '威尔士亲王国', 'qualifier_en': 'Owain Glyndŵr', 'qualifier_zh': '欧文·格林杜尔',
           'enwiki': '', 'wikidata': '', 'evidence_tier': 'A', 'founder_en': 'Owain Glyndŵr', 'founder_zh': '欧文·格林杜尔'},
          [{'start': 1401, 'end': 1409, 'start_precision': 'exact', 'end_precision': 'exact', 'certainty': 'probable', 'source': W + ';' + BGL, 'note_en': TAG[0] + (
              'S239 C081. Owain Glyndŵr, lord of Glyndyfrdwy and heir of the princes of Powys Fadog and Deheubarth, was proclaimed Prince of Wales '
              'at Glyndyfrdwy (16 September 1400) and raided the north-east; much of northern and central Wales went over to him in 1401 (Conwy '
              'taken by the Tudurs, the victory of Mynydd Hyddgen), so he held territory from then (I3, S32 case note). Nominal start: 1400 (the '
              'proclamation, before he held territory). He held most of Wales by 1403–1404, took Harlech and Aberystwyth, was crowned and called '
              'parliaments at Machynlleth (1404) and Harlech (1405), made a treaty with France (1404), divided England with Mortimer and Percy in the '
              'Tripartite Indenture (1405) and set out his church policy in the Pennal letter (1406): a state that acted for itself (I1). Not a '
              'restoration of the principality of 1283 (§3.3: 117 years). Ends 1409: Aberystwyth (1408) and Harlech (February 1409) fell to Prince '
              'Henry. Nominal end: 1415 (Owain disappeared, after guerrilla fighting to 1412; his son Maredudd accepted a pardon in 1421).'),
            'note_zh': TAG[1] + (
              'S239 C081。格林迪弗德威领主、北波伊斯与德赫巴思诸侯之继承人欧文·格林杜尔于格林迪弗德威被拥立为威尔士亲王（1400年9月16日），袭扰东北；1401年北威尔士与中威尔士多归之'
              '（都铎兄弟夺康威，米尼斯海德根之胜），自此据有领土（I3，S32案例）。名义起始：1400年（拥立，尚未据有领土）。至1403—1404年据威尔士大部，取哈勒克与阿伯里斯特威斯，'
              '于马汉莱斯（1404年）与哈勒克（1405年）加冕并召开议会，与法国缔约（1404年），以《三方契约》与莫蒂默及珀西瓜分英格兰（1405年），并于《彭纳尔书》中阐述其教会政策（1406年）：'
              '自主行动之国家（I1）。非1283年亲王国之复辟（§3.3：相隔117年）。止于1409年：阿伯里斯特威斯（1408年）与哈勒克（1409年2月）为亨利王子攻陷。'
              '名义终止：1415年（欧文于1412年前尚有游击战，此后下落不明；其子马雷杜德1421年接受赦免）。')}],
          [P(1401, 1409, 'Owain Glyndŵr\'s principality', '欧文·格林杜尔之亲王国',
             'The whole polity. From the rising\'s spread (1401): Hyddgen, the captures of Grey and Mortimer, the parliaments of Machynlleth and Harlech, the French landing (1405), the defeats at Grosmont and Usk (1405), until the fall of Harlech (1409).',
             '整个政权。自起义蔓延（1401年）起：海德根之役，俘格雷与莫蒂默，马汉莱斯与哈勒克议会，法军登陆（1405年），格罗斯蒙特与乌斯克之败（1405年），至哈勒克陷落（1409年）止。')],
          W + ';' + BGL, 'S239 C081 add')
ADDS = [GLY, DYF, DUM, PIC, OGL]
assert ADDS == ['P02073', 'P02074', 'P02075', 'P02076', 'P02077'], ADDS

for a, b, typ, s, e, cert, nen, nzh in [
        (GLY, GWE, 'split_from', 745, '', 'disputed', 'The division of Ithel ap Morgan\'s realm among his sons', '伊塞尔·阿普·摩根之国分予诸子'),
        (GWE, GLY, 'merged_into', 1075, '', 'probable', 'Caradog ap Gruffydd took Gwent from Cadwgan ap Meurig', '卡拉多格·阿普·格鲁菲德自卡德瓦根·阿普·默里格手中取格温特'),
        (GLY, ENG, 'merged_into', 1091, '', 'probable', 'Robert Fitzhamon\'s conquest: the marcher lordship of Glamorgan', '罗伯特·菲茨哈蒙征服：格拉摩根边区领地'),
        (DYF, DEH, 'merged_into', 905, '', 'probable', 'Hywel Dda took Dyfed', '海威尔·达取戴费德'),
        (DUM, WES, 'merged_into', 838, '', 'probable', 'Cornwall under West Saxon lordship after Hingston Down; Devon annexed earlier', '亨斯顿丘之役后康沃尔归西撒克逊宗主；德文此前已被并'),
        (PIC, SCO, 'succeeded_by', 843, '', 'probable', 'Kenneth son of Alpín took the kingship of the Picts', '阿尔平之子肯尼思得皮克特王位'),
        (OGL, GWY, 'claims_succession_of', '', '', 'certain', 'Owain claimed the title Prince of Wales as heir of the Welsh princes', '欧文以威尔士诸侯继承人身份自称威尔士亲王'),
        (OGL, ENG, 'merged_into', 1409, '', 'certain', 'English reconquest; Harlech fell in February 1409', '英格兰收复；哈勒克1409年2月陷落'),
        (FAD, GWY, 'merged_into', 1258, '', 'disputed', 'Gruffudd ap Madog became the vassal of Llywelyn ap Gruffudd (D6 a)', '格鲁菲兹·阿普·马多格成为卢埃林·阿普·格鲁菲兹之封臣（D6 a）'),
        (WEN, GWY, 'merged_into', 1257, '', 'probable', 'Llywelyn ap Gruffudd drove out Gruffudd ap Gwenwynwyn (D6 a)', '卢埃林·阿普·格鲁菲兹逐格鲁菲兹·阿普·格温温温（D6 a）')]:
    d.add_relation(a, b, typ, start=s, end=e, certainty=cert, source=W, note_en=nen, note_zh=nzh)
for a, b, typ, s, why in [(FAD, ENG, 'merged_into', '1277', 'replaced: Powys Fadog ends 1258 as Llywelyn ap Gruffudd\'s vassal, D6 a'),
                          (WEN, ENG, 'merged_into', '1283', 'replaced: Powys Wenwynwyn ends 1257, D6 a')]:
    d.delete_relation(a, b, typ, s, reason=why, source=W)

for pid, typ, en, zh, s, e, nen, nzh in [
        (PIC, 'alternative', 'Pictland', '皮克特兰', '', '', 'The modern historians\' name for the land', '今之史家对其地之称呼'),
        (PIC, 'alternative', 'Fortriu', '福特留', '', '', 'The leading Pictish kingdom, used by the Irish annals for the whole', '居首之皮克特王国，爱尔兰年代记以之指代全体'),
        (GLY, 'alternative', 'Morgannwg', '莫根努格', 974, 1055, 'The name of Morgan Hen\'s realm, kept by Glywysing after his death', '摩根·亨之国名，其卒后为格利维辛所沿用'),
        (GLY, 'alternative', 'Morgannwg', '莫根努格', 1063, 1091, 'The name of the restored kingdom', '复国后之国名'),
        (DUM, 'alternative', 'Kingdom of Cornwall', '康沃尔王国', 710, 838, 'The remnant west of the Tamar; to the English "West Wales"', '塔马河以西之残余；英格兰人称“西威尔士”'),
        (DEH, 'alternative', 'Kingdom of South Wales', '南威尔士王国', '', '', 'The Latin dextralis pars, "the southern part"', '拉丁文dextralis pars，即“南部”')]:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words)
rp(GWY, [P(450, 547, 'Cunedda to Maelgwn', '自库内达至马尔贡',
           'From Cunedda\'s traditional coming (c. 450): the expulsion of the Irish, Cadwallon Lawhir, Maelgwn\'s rule at Deganwy rebuked by Gildas, until Maelgwn\'s death in the plague (547).',
           '自库内达之传统南来（约450年）起：逐爱尔兰人，长手卡德瓦隆，吉尔达斯所斥马尔贡于德甘威之统治，至马尔贡死于瘟疫（547年）止。'),
         P(547, 634, 'Rhun to Cadwallon ap Cadfan', '自伦至卡德瓦隆·阿普·卡德凡',
           'From Rhun\'s accession (547): the war with the men of the North, Cadfan\'s stone at Llangadwaladr, Cadwallon\'s alliance with Penda and his overthrow of Edwin at Hatfield Chase (633), until his death at Heavenfield (634).',
           '自伦即位（547年）起：与北方人之战，兰加德瓦拉德之卡德凡石碑，卡德瓦隆与彭达结盟、于哈特菲尔德之役推翻埃德温（633年），至其战死于天野（634年）止。'),
         P(634, 754, 'Cadafael to Rhodri Molwynog', '自卡达法尔至罗德里·莫尔温诺格',
           'From Cadafael\'s accession (634): the withdrawal before the Winwaed (655), Cadwaladr and the plague, Idwal Iwrch, until Rhodri Molwynog\'s death (754).',
           '自卡达法尔即位（634年）起：温维德河之役前撤军（655年），卡德瓦拉德与瘟疫，伊德瓦尔·伊乌尔赫，至罗德里·莫尔温诺格卒（754年）止。'),
         P(754, 825, 'Caradog ap Meirion to Hywel ap Caradog', '自卡拉多格·阿普·迈里昂至霍威尔·阿普·卡拉多格',
           'From Caradog ap Meirion of Rhos (754): Mercian invasions, the war between Cynan Dindaethwy and Hywel (813–816), until Hywel\'s death (825).',
           '自罗斯之卡拉多格·阿普·迈里昂（754年）起：麦西亚之入侵，基南·丁代斯威与霍威尔之战（813—816年），至霍威尔卒（825年）止。'),
         P(825, 942, 'The Merfynion', '梅尔芬王系',
           'From Merfyn Frych\'s accession (825): Rhodri Mawr\'s rule over Powys and Seisyllwg and his wars with the Vikings, Anarawd\'s alliance with Alfred, until Idwal Foel\'s death (942).',
           '自雀斑梅尔芬即位（825年）起：罗德里大王兼领波伊斯与塞西尔威格及其抗击维京人，阿纳拉乌德与阿尔弗雷德结盟，至秃头伊德瓦尔卒（942年）止。'),
         P(942, 1081, 'Contested kingship', '王位之争',
           'From Hywel Dda\'s seizure (942): the Aberffraw kings and the kings of Deheubarth, Aeddan and Llywelyn ap Seisyll, Gruffudd ap Llywelyn\'s kingdom of all Wales (1055–1063), the Mathrafal brothers and Trahaearn, until Mynydd Carn and the Norman seizure (1081).',
           '自海威尔·达夺位（942年）起：阿伯夫劳诸王与德赫巴思诸王，艾丹与卢埃林·阿普·塞西尔，格鲁菲德·阿普·卢埃林之全威尔士王国（1055—1063年），马斯拉法尔兄弟与特拉海恩，至米尼斯卡恩之役与诺曼人夺取（1081年）止。'),
         P(1094, 1195, 'Gruffudd ap Cynan and Owain Gwynedd', '格鲁菲德·阿普·基南与欧文·格温内斯',
           'From the revolt of 1094: the recovery of Gwynedd, Owain Gwynedd\'s wars with Henry II and his style of prince, the strife among his sons, until Llywelyn ab Iorwerth\'s victory (1195).',
           '自1094年起义起：收复格温内斯，欧文·格温内斯与亨利二世之战及其亲王称号，其诸子之争，至卢埃林·阿布·约尔韦思之胜（1195年）止。'),
         P(1195, 1246, 'Llywelyn ab Iorwerth and Dafydd', '卢埃林·阿布·约尔韦思与达菲兹',
           'From Llywelyn\'s rise (1195): the homage at Aberdyfi (1216), the Peace of Middle (1234), Dafydd\'s title of Prince of Wales and his war with Henry III, until Dafydd\'s death (1246).',
           '自卢埃林崛起（1195年）起：阿伯迪菲之臣服（1216年），米德尔和约（1234年），达菲兹之威尔士亲王称号及其与亨利三世之战，至达菲兹卒（1246年）止。'),
         P(1246, 1283, 'Llywelyn ap Gruffudd', '卢埃林·阿普·格鲁菲兹',
           'From the Treaty of Woodstock\'s heirs (1246): the Treaty of Montgomery (1267), the war of 1276–1277 and the Treaty of Aberconwy, the war of 1282, until the Edwardian conquest (1283).',
           '自伍德斯托克条约所涉诸继承人（1246年）起：蒙哥马利条约（1267年），1276—1277年之战与阿伯康威条约，1282年之战，至爱德华征服（1283年）止。')], W + ';' + TWL)
rp(POW, [P(600, 725, 'Cynan Garwyn to Gwylog', '自基南·加尔文至格威洛格',
           'From Cynan Garwyn (c. 600): Selyf\'s death at Chester (613), the wars with Mercia, Beli and Gwylog, until Elisedd\'s accession (c. 725).',
           '自基南·加尔文（约600年）起：塞利夫战死于切斯特（613年），与麦西亚之战，贝利与格威洛格，至埃利塞德即位（约725年）止。'),
         P(725, 855, 'Elisedd to Cyngen', '自埃利塞德至基恩根',
           'From Elisedd\'s accession (c. 725): Wat\'s Dyke and Offa\'s Dyke, Mathrafal, the Pillar of Eliseg raised by Cyngen, until Cyngen\'s death in Rome (855).',
           '自埃利塞德即位（约725年）起：瓦特堤与奥法堤，马斯拉法尔，基恩根所立埃利塞格石柱，至基恩根卒于罗马（855年）止。'),
         P(855, 942, 'Rhodri Mawr and his line', '罗德里大王及其后裔',
           'From Rhodri Mawr\'s inheritance (855): Powys held with Gwynedd, Merfyn ap Rhodri and Llywelyn ap Merfyn, until Hywel Dda took it (942).',
           '自罗德里大王继承（855年）起：波伊斯与格温内斯同主，梅尔芬·阿普·罗德里与卢埃林·阿普·梅尔芬，至海威尔·达取之（942年）止。'),
         P(942, 1063, 'Held with Deheubarth and Gwynedd', '与德赫巴思及格温内斯同主',
           'From Hywel Dda (942): Powys under Hywel\'s line, Llywelyn ap Seisyll, Rhydderch ab Iestyn and Gruffudd ap Llywelyn, until Gruffudd\'s death (1063).',
           '自海威尔·达（942年）起：海威尔一系、卢埃林·阿普·塞西尔、里泽尔赫·阿布·伊斯廷与格鲁菲德·阿普·卢埃林治下之波伊斯，至格鲁菲德卒（1063年）止。'),
         P(1063, 1160, 'The house of Mathrafal', '马斯拉法尔王室',
           'From Bleddyn ap Cynfyn\'s inheritance (1063): the war with the Normans, the revolt of 1094, Henry I\'s grants, Madog ap Maredudd, until Madog\'s death and the division (1160).',
           '自布莱迪恩·阿普·基恩芬继承（1063年）起：与诺曼人之战，1094年起义，亨利一世之授地，马多格·阿普·马雷杜德，至马多格卒而分国（1160年）止。')], W)
rp(GWE, [P(560, 665, 'Tewdrig and Meurig', '泰夫德里格与默里格',
           'From Tewdrig (late 6th century): the battle at Pont y Saeson and Tewdrig\'s burial at Mathern, Meurig\'s union of Gwent and Glywysing, until Morgan ab Athrwys (c. 665).',
           '自泰夫德里格（6世纪末）起：萨克森桥之役与泰夫德里格葬于马瑟恩，默里格合格温特与格利维辛，至摩根·阿普·阿斯里斯（约665年）止。'),
         P(665, 745, 'Morgan ab Athrwys and Ithel', '摩根·阿普·阿斯里斯与伊塞尔',
           'From Morgan ab Athrwys (c. 665): the Llandaff grants of Morgan and Ithel ap Morgan over Gwent, Glywysing and Ergyng, until Ithel\'s death and the division (c. 745).',
           '自摩根·阿普·阿斯里斯（约665年）起：摩根与伊塞尔·阿普·摩根于格温特、格利维辛与埃尔金之兰达夫赐地，至伊塞尔卒而分国（约745年）止。'),
         P(745, 930, 'Ffernfael ab Ithel to the sons of Meurig', '自费恩法尔·阿普·伊塞尔至默里格诸子',
           'Long phase: the kings of Gwent between 775 and 848 are unknown, so no turning point can be dated. From the division (c. 745): Ffernfael ab Ithel, the treachery of the men of Brycheiniog (848), Brochfael and Ffernfael under Alfred\'s protection, until Morgan Hen (c. 930).',
           '长阶段：775至848年间格温特诸王不可考，故无可定年之转折点。自分国（约745年）起：费恩法尔·阿普·伊塞尔，布里赫尼奥格人之背叛（848年），阿尔弗雷德庇护下之布罗赫法尔与费恩法尔，至摩根·亨（约930年）止。'),
         P(930, 1055, 'Morgan Hen to Meurig ap Hywel', '自摩根·亨至默里格·阿普·霍威尔',
           'From Morgan Hen (c. 930): the submission to Æthelstan at Hereford, Morgannwg (942–974), Edwyn ap Gwriad and Cnut\'s invasion (1034), until Gruffudd ap Llywelyn\'s conquest (1055).',
           '自摩根·亨（约930年）起：于赫里福德臣服埃塞尔斯坦，莫根努格（942—974年），埃德温·阿普·格里亚德与克努特入侵（1034年），至格鲁菲德·阿普·卢埃林征服（1055年）止。'),
         P(1063, 1075, 'Cadwgan ap Meurig', '卡德瓦根·阿普·默里格',
           'From the restoration at Gruffudd ap Llywelyn\'s death (1063): Portskewett, William FitzOsbern\'s invasion, until Caradog ap Gruffydd took Gwent (1075).',
           '自格鲁菲德·阿普·卢埃林卒后复国（1063年）起：波特斯丘伊特，威廉·菲茨奥斯本入侵，至卡拉多格·阿普·格鲁菲德取格温特（1075年）止。')], W)
rp(DEH, [P(905, 950, 'Hywel Dda', '海威尔·达',
           'From the conquest of Dyfed (905): Hywel\'s union with Seisyllwg (920), his submission to Edward and Æthelstan, the pilgrimage to Rome (928), Gwynedd and Powys (942), until his death (950).',
           '自征服戴费德（905年）起：海威尔合塞西尔威格（920年），臣服爱德华与埃塞尔斯坦，赴罗马朝圣（928年），兼领格温内斯与波伊斯（942年），至其卒（950年）止。'),
         P(950, 999, 'Owain ap Hywel and Maredudd ab Owain', '欧文·阿普·霍威尔与马雷杜德·阿布·欧文',
           'From Hywel\'s death (950): his sons\' joint rule and the loss of Gwynedd, Einion\'s campaigns, Maredudd ab Owain\'s reunion of Wales (986) and the Viking ransoms, until Maredudd\'s death (999).',
           '自海威尔卒（950年）起：其诸子共治与失格温内斯，埃尼恩之征战，马雷杜德·阿布·欧文重新统一威尔士（986年）与赎回维京俘虏，至马雷杜德卒（999年）止。'),
         P(999, 1063, 'Contested kingship', '王位之争',
           'From Maredudd\'s death (999): Cynan ap Hywel, the sons of Einion, Llywelyn ap Seisyll, the kings of Glywysing, Hywel ab Edwin and Gruffudd ap Llywelyn, until Gruffudd\'s death (1063).',
           '自马雷杜德卒（999年）起：基南·阿普·霍威尔，埃尼恩诸子，卢埃林·阿普·塞西尔，格利维辛诸王，霍威尔·阿布·埃德温与格鲁菲德·阿普·卢埃林，至格鲁菲德卒（1063年）止。'),
         P(1063, 1093, 'Maredudd ab Owain ab Edwin to Rhys ap Tewdwr', '自马雷杜德·阿布·欧文·阿布·埃德温至里斯·阿普·图德尔',
           'From the return of Hywel Dda\'s line (1063): the Norman marches, Caradog ap Gruffydd\'s claims, Mynydd Carn (1081) and William I\'s visit to St Davids, until Rhys ap Tewdwr\'s death (1093).',
           '自海威尔·达一系复位（1063年）起：诺曼边区，卡拉多格·阿普·格鲁菲德之争夺，米尼斯卡恩之役（1081年）与威廉一世访圣戴维兹，至里斯·阿普·图德尔卒（1093年）止。'),
         P(1116, 1197, 'Gruffudd ap Rhys and the Lord Rhys', '格鲁菲德·阿普·里斯与里斯勋爵',
           'From the revolt of 1116: Crug Mawr (1136), the sons of Gruffudd, the Lord Rhys\'s wars and accord with Henry II, the eisteddfod at Cardigan (1176), until his death (1197).',
           '自1116年起义起：克鲁格马尔之役（1136年），格鲁菲德诸子，里斯勋爵之战事及与亨利二世之和解，卡迪根之诗歌大会（1176年），至其卒（1197年）止。')], W + ';' + TWL)
rp(FAD, [P(1160, 1236, 'Gruffudd Maelor I and Madog', '格鲁菲兹·梅洛尔一世与马多格',
           'From the division of Powys (1160): Gruffudd Maelor\'s marriage alliance with Owain Gwynedd, Madog ap Gruffudd and Valle Crucis, until Madog\'s death (1236).',
           '自波伊斯分裂（1160年）起：格鲁菲兹·梅洛尔与欧文·格温内斯联姻，马多格·阿普·格鲁菲兹与瓦莱克鲁西斯，至马多格卒（1236年）止。'),
         P(1236, 1258, 'Gruffudd ap Madog', '格鲁菲兹·阿普·马多格',
           'From Gruffudd ap Madog\'s accession (1236): Maelor and Iâl, his alliance with Henry III in the 1240s, until his submission to Llywelyn ap Gruffudd (1258).',
           '自格鲁菲兹·阿普·马多格即位（1236年）起：梅洛尔与亚尔，1240年代与亨利三世结盟，至其臣服卢埃林·阿普·格鲁菲兹（1258年）止。')], W)
rp(WEN, [P(1160, 1208, 'Owain Cyfeiliog and Gwenwynwyn', '欧文·基菲利奥格与格温温温',
           'From the division of Powys (1160): Owain Cyfeiliog the poet-prince, Gwenwynwyn\'s annexation of Arwystli and his siege of Painscastle (1198), until his arrest at Shrewsbury (1208).',
           '自波伊斯分裂（1160年）起：诗人诸侯欧文·基菲利奥格，格温温温吞并阿威斯特利及围佩恩斯城堡（1198年），至其于什鲁斯伯里被扣（1208年）止。'),
         P(1210, 1216, 'Gwenwynwyn\'s restoration', '格温温温复位',
           'From his release (1210): Gwenwynwyn\'s alliance with King John against Llywelyn, until Llywelyn drove him out (1216).',
           '自其获释（1210年）起：格温温温与约翰王结盟攻卢埃林，至卢埃林逐之（1216年）止。'),
         P(1241, 1257, 'Gruffudd ap Gwenwynwyn', '格鲁菲兹·阿普·格温温温',
           'From Henry III\'s restoration (1241): Gruffudd ap Gwenwynwyn as the king\'s ally against Gwynedd, until Llywelyn ap Gruffudd drove him out (1257).',
           '自亨利三世复立（1241年）起：格鲁菲兹·阿普·格温温温为国王之盟友对抗格温内斯，至卢埃林·阿普·格鲁菲兹逐之（1257年）止。')], W)

# ------------------------------------------------------------------ 4. RULERS (every legacy row checked; enwiki lists with the Tacitus Historical Atlas)
ALL_LEG = [GWY, POW, GWE, DEH, FAD, WEN]
USED = set()
LEG_RIDS = {r['ruler_id'] for pid in ALL_LEG for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基'),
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
MON = 'monarch'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, en, zh, s, e, ti, ro, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        src_ = kw.pop('src', src)
        R(pid, rid, en, zh, s, e, ti, ro, cert=cert, x_en=xe, x_zh=xz, src=src_, lst=lst, alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
def DEL(rid, why_en, src=W):
    assert rid in LEG_RIDS and rid not in USED, rid
    d.delete_ruler(rid, reason=why_en, source=src); USED.add(rid)
C_ = {'sp': 'circa'}
CC_ = {'sp': 'circa', 'ep': 'circa'}
E_ = {'ep': 'circa'}
U_ = {'ep': 'unknown'}
FL_ = {'sp': 'floruit', 'ep': 'floruit'}

LGWY = ('enwiki "List of rulers of Gwynedd"', '英文维基“格温内斯统治者列表”')
RUN(GWY, [
    ('R004168', 'Cunedda', '库内达', 450, 460, KING, MON, 'disputed', 'traditional founder (Historia Brittonum, c. 829); c. 450 – c. 460; dates conjectural', '传统始祖（《不列颠人史》，约829年）；约450—约460年；年代系推测', CC_),
    ('R004170', 'Cadwallon Lawhir', '长手卡德瓦隆', 500, 534, KING, MON, 'disputed', 'c. 500 – c. 534; Maelgwn\'s father, credited with the final expulsion of the Irish; known from genealogies and tradition', '约500—约534年；马尔贡之父，传为最终驱逐爱尔兰人者；见于谱系与传说', CC_),
    ('R004171', 'Maelgwn Gwynedd', '马尔贡·格温内斯', 520, 547, KING, MON, 'probable', 'c. 520 – 547; rebuked by Gildas as Maglocunus; died in the plague (Annales Cambriae)', '约520—547年；吉尔达斯斥之为马格洛库努斯；死于瘟疫（《坎布里亚年代记》）', C_),
    ('R004172', 'Rhun Hir ap Maelgwn', '高个伦·阿普·马尔贡', 547, 580, KING, MON, 'disputed', '547 – c. 580; his war with the men of the North is a later tale', '547—约580年；其与北方人之战为后世传说', E_),
    ('R004173', 'Beli ap Rhun', '贝利·阿普·伦', 580, 599, KING, MON, 'disputed', 'c. 580 – c. 599; known from the genealogies', '约580—约599年；见于谱系', CC_),
    ('R004174', 'Iago ap Beli', '亚戈·阿普·贝利', 599, 616, KING, MON, 'probable', 'c. 599 – 616 (Annales Cambriae; 613 in some reckonings)', '约599—616年（《坎布里亚年代记》；或作613年）', C_),
    ('R004175', 'Cadfan ap Iago', '卡德凡·阿普·亚戈', 616, 625, KING, MON, 'probable', '616 – c. 625; commemorated as "wisest and most renowned of kings" on the Llangadwaladr stone', '616—约625年；兰加德瓦拉德石碑颂其为“诸王中最智慧最著名者”', E_),
    ('R004176', 'Cadwallon ap Cadfan', '卡德瓦隆·阿普·卡德凡', 625, 634, KING, MON, 'probable', 'c. 625 – 634; killed Edwin at Hatfield Chase (633), killed at Heavenfield (Bede)', '约625—634年；于哈特菲尔德之役杀埃德温（633年），战死于天野（比德）', C_),
    ('R004177', 'Cadafael', '卡达法尔', 634, 655, KING, MON, 'probable', '634 – c. 655; "the battle-shirker", who withdrew before the Winwaed', '634—约655年；“避战者”，温维德河之役前撤军', 'Cadafael Cadomedd', '避战者卡达法尔', E_),
    ('R004178', 'Cadwaladr', '卡德瓦拉德', 655, 682, KING, MON, 'disputed', 'c. 655 – 664 or 682 (the plague of 664 or 682)', '约655—664或682年（死于664或682年之瘟疫）', 'Cadwaladr Fendigaid', '神圣卡德瓦拉德', CC_),
    ('R004179', 'Idwal Iwrch', '伊德瓦尔·伊乌尔赫', 682, 720, KING, MON, 'disputed', 'c. 682 – c. 720; known from the genealogies', '约682—约720年；见于谱系', CC_),
    ('R004180', 'Rhodri Molwynog', '罗德里·莫尔温诺格', 720, 754, KING, MON, 'probable', 'c. 720 – 754 (Annales Cambriae)', '约720—754年（《坎布里亚年代记》）', C_),
    ('R004181', 'Caradog ap Meirion', '卡拉多格·阿普·迈里昂', 754, 798, KING, MON, 'probable', 'c. 754 – 798, of Rhos; killed by the Saxons (Annales Cambriae)', '约754—798年，出自罗斯；为撒克逊人所杀（《坎布里亚年代记》）', C_),
    ('R004182', 'Cynan Dindaethwy', '基南·丁代斯威', 798, 816, KING, MON, 'probable', '798 – 816; at war with Hywel ap Caradog from 813', '798—816年；813年起与霍威尔·阿普·卡拉多格交战'),
    ('R004183', 'Hywel ap Caradog', '霍威尔·阿普·卡拉多格', 816, 825, KING, MON, 'probable', '816 – 825 (Annales Cambriae)', '816—825年（《坎布里亚年代记》）'),
    ('R004184', 'Merfyn Frych', '雀斑梅尔芬', 825, 844, KING, MON, 'probable', '825 – 844; of Manaw, founder of the Merfynion', '825—844年；出自马诺，梅尔芬王系之始祖'),
    ('R004185', 'Rhodri Mawr', '罗德里大王', 844, 878, KING, MON, 'probable', '844 – 878; also king of Powys from 855 and ruler of Seisyllwg; killed by the Mercians', '844—878年；855年起兼波伊斯国王并统治塞西尔威格；为麦西亚人所杀', 'Rhodri the Great', '罗德里大王'),
    ('R004186', 'Anarawd ap Rhodri', '阿纳拉乌德·阿普·罗德里', 878, 916, KING, MON, 'probable', '878 – 916; allied with Alfred (Asser)', '878—916年；与阿尔弗雷德结盟（阿瑟尔）'),
    ('R004187', 'Idwal Foel', '秃头伊德瓦尔', 916, 942, KING, MON, 'probable', '916 – 942; killed by the English', '916—942年；为英格兰人所杀'),
    ('R004188', 'Hywel Dda', '海威尔·达', 942, 950, KING, MON, 'probable', '942 – 950; king of Deheubarth, seized Gwynedd (personal union)', '942—950年；德赫巴思国王，夺取格温内斯（君合国）'),
    ('R004189', 'Ieuaf ab Idwal', '耶瓦夫·阿布·伊德瓦尔', 950, 969, KING, MON, 'probable', '950 – 969, jointly with Iago; imprisoned by him (969)', '950—969年，与亚戈共治；为其所囚（969年）'),
    ('R004190', 'Iago ab Idwal', '亚戈·阿布·伊德瓦尔', 950, 979, KING, MON, 'probable', '950 – 979; captured by his nephew Hywel ab Ieuaf', '950—979年；为其侄霍威尔·阿布·耶瓦夫所擒'),
    ('R004191', 'Hywel ab Ieuaf', '霍威尔·阿布·耶瓦夫', 979, 985, KING, MON, 'probable', '979 – 985 (974 in the Tacitus Historical Atlas); killed by the English', '979—985年（塔西佗历史地图集作974年）；为英格兰人所杀'),
    ('R004192', 'Cadwallon ab Ieuaf', '卡德瓦隆·阿布·耶瓦夫', 985, 986, KING, MON, 'probable', '985 – 986; killed by Maredudd ab Owain', '985—986年；为马雷杜德·阿布·欧文所杀'),
    ('R004193', 'Maredudd ab Owain', '马雷杜德·阿布·欧文', 986, 999, KING, MON, 'probable', '986 – 999; king of Deheubarth (personal union)', '986—999年；德赫巴思国王（君合国）'),
    ('R004194', 'Cynan ap Hywel', '基南·阿普·霍威尔', 999, 1005, KING, MON, 'probable', '999 – 1005; also took Deheubarth (personal union)', '999—1005年；兼取德赫巴思（君合国）'),
    ('R004195', 'Aeddan ap Blegywryd', '艾丹·阿普·布莱格维里德', 1005, 1018, KING, MON, 'probable', '1005 – 1018; killed with his sons by Llywelyn ap Seisyll', '1005—1018年；与其诸子为卢埃林·阿普·塞西尔所杀'),
    ('R004196', 'Llywelyn ap Seisyll', '卢埃林·阿普·塞西尔', 1018, 1023, KING, MON, 'probable', '1018 – 1023; also king of Powys and Deheubarth (personal union)', '1018—1023年；兼波伊斯与德赫巴思国王（君合国）'),
    ('R004197', 'Iago ab Idwal ap Meurig', '亚戈·阿布·伊德瓦尔·阿普·默里格', 1023, 1039, KING, MON, 'probable', '1023 – 1039, of the Aberffraw line; killed by his men', '1023—1039年，出自阿伯夫劳支系；为其部下所杀'),
    ('R004198', 'Gruffudd ap Llywelyn', '格鲁菲德·阿普·卢埃林', 1039, 1063, KING, MON, 'probable', '1039 – 5 August 1063; king of all Wales from 1055; killed by his own men after Harold\'s campaign', '1039—1063年8月5日；1055年起为全威尔士之王；哈罗德征讨后为部下所杀'),
    ('R004199', 'Rhiwallon ap Cynfyn', '里瓦隆·阿普·基恩芬', 1063, 1070, KING, MON, 'probable', '1063 – 1070, jointly with Bleddyn; killed at Mechain', '1063—1070年，与布莱迪恩共治；战死于梅亨'),
    ('R004200', 'Bleddyn ap Cynfyn', '布莱迪恩·阿普·基恩芬', 1063, 1075, KING, MON, 'probable', '1063 – 1075; also king of Powys (personal union); killed by Rhys ab Owain', '1063—1075年；兼波伊斯国王（君合国）；为里斯·阿布·欧文所杀'),
    ('R004201', 'Trahaearn ap Caradog', '特拉海恩·阿普·卡拉多格', 1075, 1081, KING, MON, 'probable', '1075 – 1081, of Arwystli; killed at Mynydd Carn', '1075—1081年，出自阿威斯特利；战死于米尼斯卡恩'),
    ('R004202', 'Gruffudd ap Cynan', '格鲁菲德·阿普·基南', 1081, 1081, KING, MON, 'probable', 'victor at Mynydd Carn (1081), seized at Rhug the same year and imprisoned at Chester; an earlier attempt in 1075', '米尼斯卡恩之役胜者（1081年），同年于鲁格被擒，囚于切斯特；1075年曾一度起事'),
    ('R023929', 'Gruffudd ap Cynan', '格鲁菲德·阿普·基南', 1094, 1137, KING, MON, 'probable', 'restored 1094 – 1137; escaped from Chester and recovered Gwynedd in the revolt of 1094 (secure by 1099)', '1094—1137年复位；自切斯特脱逃，于1094年起义中收复格温内斯（1099年稳固）'),
    ('R004203', 'Owain Gwynedd', '欧文·格温内斯', 1137, 1170, KING, MON, 'probable', '1137 – 1170; styled himself prince (princeps Wallensium) from c. 1165', '1137—1170年；约1165年起自称亲王（威尔士人之亲王）', 'Owain ap Gruffudd', '欧文·阿普·格鲁菲德'),
    ('R004204', 'Hywel ab Owain Gwynedd', '霍威尔·阿布·欧文·格温内斯', 1170, 1170, KING, MON, 'probable', '1170; killed by his half-brothers at Pentraeth', '1170年；为其异母兄弟杀于彭特雷斯'),
    ('R004205', 'Maelgwn ab Owain Gwynedd', '马尔贡·阿布·欧文·格温内斯', 1170, 1173, KING, MON, 'probable', '1170 – 1173, in Anglesey; expelled by Dafydd', '1170—1173年，据安格尔西；为达菲兹所逐'),
    ('R004206', 'Dafydd ab Owain Gwynedd', '达菲兹·阿布·欧文·格温内斯', 1170, 1195, KING, MON, 'probable', '1170 – 1195, east of the Conwy; deposed by Llywelyn ab Iorwerth', '1170—1195年，据康威河以东；为卢埃林·阿布·约尔韦思所废'),
    ('R004207', 'Rhodri ab Owain Gwynedd', '罗德里·阿布·欧文·格温内斯', 1175, 1195, KING, MON, 'probable', '1175 – 1195, west of the Conwy (1170 – 1190 in the Tacitus Historical Atlas)', '1175—1195年，据康威河以西（塔西佗历史地图集作1170—1190年）'),
    ('R004208', 'Llywelyn ab Iorwerth', '卢埃林·阿布·约尔韦思', 1195, 1240, PRINCE, MON, 'probable', '1195 – 11 April 1240; prince of Aberffraw and lord of Snowdon; received the homage of the Welsh princes (1216)', '1195—1240年4月11日；阿伯夫劳亲王、斯诺登领主；受威尔士诸侯臣服（1216年）', 'Llywelyn the Great', '大卢埃林'),
    ('R004209', 'Dafydd ap Llywelyn', '达菲兹·阿普·卢埃林', 1240, 1246, PRINCE, MON, 'probable', '1240 – 25 February 1246; the first to style himself Prince of Wales (1244)', '1240—1246年2月25日；首位自称威尔士亲王者（1244年）'),
    ('R004210', 'Owain Goch ap Gruffudd', '红发欧文·阿普·格鲁菲兹', 1246, 1255, PRINCE, MON, 'probable', '1246 – 1255, jointly with Llywelyn; defeated and imprisoned at Bryn Derwin', '1246—1255年，与卢埃林共治；于布林德温战败被囚'),
    ('R004211', 'Llywelyn ap Gruffudd', '卢埃林·阿普·格鲁菲兹', 1246, 1282, PRINCE, MON, 'probable', '1246 – 11 December 1282; sole ruler from 1255; Prince of Wales by the Treaty of Montgomery (1267); killed at Cilmeri', '1246—1282年12月11日；1255年起独治；经蒙哥马利条约获认威尔士亲王（1267年）；战死于基尔梅里', 'Llywelyn the Last', '末代卢埃林'),
    ('R009393', 'Dafydd ap Gruffudd', '达菲兹·阿普·格鲁菲兹', 1282, 1283, PRINCE, MON, 'probable', 'December 1282 – June 1283; captured and executed at Shrewsbury (October 1283)', '1282年12月—1283年6月；被擒，于什鲁斯伯里处死（1283年10月）')],
    W + ';' + TWL, LGWY)

LPOW = ('enwiki "List of monarchs of Powys"', '英文维基“波伊斯君主列表”')
RUN(POW, [
    ('R004116', 'Cynan Garwyn', '基南·加尔文', 600, 610, KING, MON, 'disputed', 'fl. c. 600 – c. 610; praised in a poem attributed to Taliesin', '约600—约610年在位；见于托名塔列辛之颂诗', CC_),
    ('R004117', 'Selyf ap Cynan', '塞利夫·阿普·基南', 610, 613, KING, MON, 'probable', 'c. 610 – 613; killed at the battle of Chester (Annales Cambriae)', '约610—613年；战死于切斯特之役（《坎布里亚年代记》）', C_),
    ('R004118', 'Manwgan ap Selyf', '曼乌根·阿普·塞利夫', 613, 613, KING, MON, 'disputed', 'c. 613; known from the genealogies', '约613年；见于谱系', FL_),
    ('R004119', 'Eiludd Powys', '埃伊利兹·波伊斯', 613, '', KING, MON, 'disputed', 'from c. 613, end unknown; known from the genealogies', '约613年起，终年不明；见于谱系', {'sp': 'circa', 'ep': 'unknown'}),
    ('R004120', 'Beli ap Eiludd', '贝利·阿普·埃伊利兹', 655, 695, KING, MON, 'disputed', 'c. 655 – c. 695', '约655—约695年', CC_),
    ('R004121', 'Gwylog ap Beli', '格威洛格·阿普·贝利', 695, 725, KING, MON, 'disputed', 'c. 695 – c. 725', '约695—约725年', CC_),
    ('R004122', 'Elisedd ap Gwylog', '埃利塞德·阿普·格威洛格', 725, 755, KING, MON, 'probable', 'c. 725 – c. 755; his wars with the English are recorded on the Pillar of Eliseg', '约725—约755年；其与英格兰人之战载于埃利塞格石柱', CC_),
    ('R004123', 'Brochfael ab Elisedd', '布罗赫法尔·阿布·埃利塞德', 755, 773, KING, MON, 'disputed', 'c. 755 – 773', '约755—773年', C_),
    ('R004124', 'Cadell ap Brochfael', '卡德尔·阿普·布罗赫法尔', 773, 808, KING, MON, 'probable', '773 – 808 (Annales Cambriae)', '773—808年（《坎布里亚年代记》）'),
    ('R004125', 'Cyngen ap Cadell', '基恩根·阿普·卡德尔', 808, 855, KING, MON, 'probable', '808 – 854/855; raised the Pillar of Eliseg; died on pilgrimage in Rome', '808—854/855年；立埃利塞格石柱；朝圣中卒于罗马'),
    ('R004126', 'Rhodri Mawr', '罗德里大王', 855, 878, KING, MON, 'probable', '855 – 878; king of Gwynedd, heir through his mother Nest (D2 a; personal union)', '855—878年；格温内斯国王，经其母奈丝继承（D2 a；君合国）', 'Rhodri the Great', '罗德里大王'),
    ('R004127', 'Merfyn ap Rhodri', '梅尔芬·阿普·罗德里', 878, 900, KING, MON, 'disputed', 'c. 878 – c. 900; Powys as his share of Rhodri\'s realm rests on later tradition', '约878—约900年；以波伊斯为其所分罗德里遗国之说出自后世传说', CC_),
    ('R004128', 'Llywelyn ap Merfyn', '卢埃林·阿普·梅尔芬', 900, 942, KING, MON, 'disputed', 'c. 900 – 942; later tradition', '约900—942年；后世传说', C_),
    ('R004129', 'Hywel Dda', '海威尔·达', 942, 950, KING, MON, 'probable', '942 – 950; king of Deheubarth (personal union)', '942—950年；德赫巴思国王（君合国）'),
    ('R004130', 'Owain ap Hywel', '欧文·阿普·霍威尔', 950, 986, KING, MON, 'probable', '950 – 986; king of Deheubarth (personal union)', '950—986年；德赫巴思国王（君合国）'),
    ('R004131', 'Maredudd ab Owain', '马雷杜德·阿布·欧文', 986, 999, KING, MON, 'probable', '986 – 999; king of Deheubarth and Gwynedd (personal union)', '986—999年；德赫巴思与格温内斯国王（君合国）'),
    ('R004132', 'Llywelyn ap Seisyll', '卢埃林·阿普·塞西尔', 999, 1023, KING, MON, 'probable', '999 – 1023, through his wife Angharad, Maredudd\'s daughter; Gwynedd from 1018', '999—1023年，经其妻马雷杜德之女安加拉德；1018年起兼格温内斯'),
    ('R004133', 'Rhydderch ab Iestyn', '里泽尔赫·阿布·伊斯廷', 1023, 1033, KING, MON, 'disputed', '1023 – 1033; king of Deheubarth, of Glywysing\'s house (personal union)', '1023—1033年；德赫巴思国王，出自格利维辛王室（君合国）'),
    ('R004134', 'Iago ab Idwal ap Meurig', '亚戈·阿布·伊德瓦尔·阿普·默里格', 1033, 1039, KING, MON, 'disputed', '1033 – 1039; king of Gwynedd (personal union)', '1033—1039年；格温内斯国王（君合国）'),
    ('R004135', 'Gruffudd ap Llywelyn', '格鲁菲德·阿普·卢埃林', 1039, 1063, KING, MON, 'probable', '1039 – 1063; king of Gwynedd, heir of Llywelyn ap Seisyll (personal union)', '1039—1063年；格温内斯国王，卢埃林·阿普·塞西尔之继承人（君合国）'),
    ('R004136', 'Bleddyn ap Cynfyn', '布莱迪恩·阿普·基恩芬', 1063, 1075, KING, MON, 'probable', '1063 – 1075; Gruffudd\'s half-brother, founder of the Mathrafal line; also king of Gwynedd (personal union)', '1063—1075年；格鲁菲德之同母弟，马斯拉法尔王系始祖；兼格温内斯国王（君合国）'),
    ('R004137', 'Iorwerth ap Bleddyn', '约尔韦思·阿普·布莱迪恩', 1075, 1103, KING, MON, 'probable', '1075 – 1103 (part of Powys); imprisoned by Henry I (1103–1110)', '1075—1103年（领波伊斯一部）；为亨利一世所囚（1103—1110年）'),
    (None, 'Iorwerth ap Bleddyn', '约尔韦思·阿普·布莱迪恩', 1110, 1111, KING, MON, 'probable', 'restored by Henry I 1110 – 1111; killed by his nephew Madog ap Rhiryd', '1110—1111年为亨利一世复立；为其侄马多格·阿普·里里德所杀'),
    ('R004138', 'Cadwgan ap Bleddyn', '卡德瓦根·阿普·布莱迪恩', 1075, 1111, KING, MON, 'probable', '1075 – 1111 (part of Powys); leader of the revolt of 1094; killed by Madog ap Rhiryd', '1075—1111年（领波伊斯一部）；1094年起义之领袖；为马多格·阿普·里里德所杀'),
    ('R004139', 'Owain ap Cadwgan', '欧文·阿普·卡德瓦根', 1111, 1116, KING, MON, 'probable', '1111 – 1116; abducted Nest (1109); killed by Gerald of Windsor', '1111—1116年；劫掠奈丝（1109年）；为温莎的杰拉尔德所杀'),
    ('R004140', 'Maredudd ap Bleddyn', '马雷杜德·阿普·布莱迪恩', 1116, 1132, KING, MON, 'probable', '1116 – 1132', '1116—1132年'),
    ('R004141', 'Madog ap Maredudd', '马多格·阿普·马雷杜德', 1132, 1160, KING, MON, 'probable', '1132 – 1160; the last king of all Powys', '1132—1160年；全波伊斯末代国王')],
    W, LPOW)

LGWE = ('enwiki "Kingdom of Gwent", "List of rulers of Wales" and the kings\' articles', '英文维基“格温特王国”“威尔士统治者列表”及诸王条目')
DEL('R004166', 'Gruffudd ap Llywelyn (1055–1063): his conquest of Gwent is a gap of the polity (1055–1063, §3.3a); a foreign king during a gap is not its ruler (A.3, S242)')
DEL('R004167', 'Caradog ap Gruffudd (1074–1075): he took Gwent from Cadwgan ap Meurig and joined it to Glywysing, where he is entered (D1 a, S242)')
RUN(GWE, [
    ('R004154', 'Tewdrig', None, 560, 595, KING, MON, 'disputed', 'late 6th century; king in Gwent and Glywysing in the Book of Llandaff; mortally wounded at Pont y Saeson', '6世纪末；《兰达夫书》中之格温特与格利维辛国王；于萨克森桥之役受致命伤', 'Tewdrig ap Teithfallt', '泰夫德里格·阿普·泰斯瓦尔特', CC_),
    ('R004155', 'Meurig ap Tewdrig', None, 595, 665, KING, MON, 'disputed', 'c. 595 – c. 665 (the Llandaff chronology); joined Gwent and Glywysing', '约595—约665年（兰达夫年表）；合格温特与格利维辛', CC_),
    ('R004156', 'Morgan ab Athrwys', None, 665, 710, KING, MON, 'disputed', 'c. 665 – c. 710; "the Generous" (Mwynfawr) of the Llandaff grants', '约665—约710年；兰达夫赐地中之“慷慨者”', 'Morgan Mwynfawr', '慷慨者摩根', CC_),
    ('R004157', 'Ithel ap Morgan', None, 710, 745, KING, MON, 'disputed', 'c. 710 – c. 745; the last king of the undivided realm (D1 a)', '约710—约745年；未分之国之末代国王（D1 a）', CC_),
    ('R004158', 'Ffernfael ab Ithel', '费恩法尔·阿普·伊塞尔', 745, 775, KING, MON, 'disputed', 'c. 745 – 775 (death in the Annales Cambriae); king of Gwent after the division', '约745—775年（卒年见《坎布里亚年代记》）；分国后之格温特国王', C_),
    ('R004159', 'Ithel ap Hywel', None, 848, 848, KING, MON, 'probable', 'fl. 848, killed through the treachery of the men of Brycheiniog (Annales Cambriae; 843 in the Chronicle of the Princes)', '848年在位，因布里赫尼奥格人之背叛被杀（《坎布里亚年代记》；《诸侯编年史》作843年）', FL_),
    (None, 'Meurig ap Hywel', '默里格·阿普·霍威尔', 849, 849, KING, MON, 'disputed', 'fl. 849, killed by the Saxons (Annales Cambriae; 843 in the Chronicle of the Princes)', '849年在位，为撒克逊人所杀（《坎布里亚年代记》；《诸侯编年史》作843年）', FL_),
    ('R004160', 'Brochfael ap Meurig', None, 872, 910, KING, MON, 'probable', 'c. 872 – c. 910, jointly with Ffernfael; sought Alfred\'s lordship (Asser)', '约872—约910年，与费恩法尔共治；求阿尔弗雷德庇护（阿瑟尔）', CC_),
    ('R004161', 'Ffernfael ap Meurig', None, 872, 910, KING, MON, 'probable', 'c. 872 – c. 910, jointly with Brochfael (fl. 880s, Asser)', '约872—约910年，与布罗赫法尔共治（880年代在位，阿瑟尔）', CC_),
    ('R004162', 'Arthfael ap Noe', None, 930, 930, KING, MON, 'disputed', 'fl. c. 930 (Bartrum); place in the succession uncertain', '约930年在位（巴特鲁姆）；其于世系中之位置不明', FL_),
    ('R004163', 'Morgan ab Owain', None, 930, 974, KING, MON, 'probable', 'c. 930 – 974; submitted to Æthelstan (931); king of Glywysing too from 942 (personal union)', '约930—974年；臣服埃塞尔斯坦（931年）；942年起兼格利维辛国王（君合国）', 'Morgan Hen', '老摩根', C_),
    ('R004164', 'Edwyn ap Gwriad', None, 1015, 1045, KING, MON, 'probable', '1015 – 1045; blinded and deposed by Meurig ap Hywel', '1015—1045年；为默里格·阿普·霍威尔刺瞎并废黜'),
    (None, 'Meurig ap Hywel', '默里格·阿普·霍威尔', 1045, 1055, KING, MON, 'probable', '1045 – 1055; son of Hywel ab Owain of Glywysing (personal union); dispossessed Edwyn', '1045—1055年；格利维辛之霍威尔·阿布·欧文之子（君合国）；夺埃德温之位'),
    ('R004165', 'Cadwgan ap Meurig', None, 1063, 1075, KING, MON, 'probable', '1063 – c. 1075 in Gwent and Morgannwg (personal union); defeated by William FitzOsbern (c. 1070); deposed by Caradog ap Gruffydd', '1063—约1075年领格温特与莫根努格（君合国）；为威廉·菲茨奥斯本所败（约1070年）；为卡拉多格·阿普·格鲁菲德所废', E_)],
    W, LGWE)

LDEH = ('enwiki "Deheubarth" (list of rulers)', '英文维基“德赫巴思”（统治者列表）')
RUN(DEH, [
    ('R006886', 'Hywel Dda', None, 905, 950, KING, MON, 'probable', '905 – 950; took Dyfed (905), Seisyllwg alone from 920, Gwynedd and Powys from 942', '905—950年；取戴费德（905年），920年起独领塞西尔威格，942年起兼领格温内斯与波伊斯', 'Hywel the Good', '好人海威尔'),
    ('R006887', 'Owain ap Hywel Dda', None, 950, 986, KING, MON, 'probable', '950 – 986; jointly with his brothers until 954', '950—986年；954年前与诸弟共治'),
    (None, 'Rhodri ap Hywel', '罗德里·阿普·霍威尔', 950, 953, KING, MON, 'probable', '950 – 953, jointly with Owain and Edwin', '950—953年，与欧文及埃德温共治'),
    (None, 'Edwin ap Hywel', '埃德温·阿普·霍威尔', 950, 954, KING, MON, 'probable', '950 – 954, jointly with Owain and Rhodri', '950—954年，与欧文及罗德里共治'),
    ('R006888', 'Maredudd ab Owain', None, 986, 999, KING, MON, 'probable', '986 – 999; king of Gwynedd and Powys too (personal union)', '986—999年；兼格温内斯与波伊斯国王（君合国）'),
    (None, 'Cynan ap Hywel', '基南·阿普·霍威尔', 999, 1005, KING, MON, 'disputed', '999 – 1005; king of Gwynedd (personal union; "united with Gwynedd" in the Tacitus Historical Atlas)', '999—1005年；格温内斯国王（君合国；塔西佗历史地图集作“与格温内斯联合”）'),
    (None, 'Edwin ab Einion', '埃德温·阿布·埃尼恩', 1005, 1018, KING, MON, 'disputed', '1005 – 1018, jointly with his brother Cadell; grandsons of Owain ap Hywel', '1005—1018年，与其弟卡德尔共治；欧文·阿普·霍威尔之孙'),
    (None, 'Cadell ab Einion', '卡德尔·阿布·埃尼恩', 1005, 1018, KING, MON, 'disputed', '1005 – 1018, jointly with Edwin', '1005—1018年，与埃德温共治'),
    ('R006889', 'Llywelyn ap Seisyll', None, 1018, 1023, KING, MON, 'probable', '1018 – 1023; took Deheubarth by killing the pretender Rhain (1022); king of Gwynedd and Powys (personal union); the legacy start 999 is his Powys reign', '1018—1023年；杀冒称者莱因而得德赫巴思（1022年）；兼格温内斯与波伊斯国王（君合国）；旧数据之999年为其波伊斯在位起年'),
    ('R006890', 'Rhydderch ab Iestyn', None, 1023, 1033, KING, MON, 'probable', '1023 – 1033, of Glywysing (personal union); killed by the Irish', '1023—1033年，出自格利维辛（君合国）；为爱尔兰人所杀'),
    ('R006891', 'Hywel ab Edwin', None, 1033, 1044, KING, MON, 'probable', '1033 – 1044 (jointly with his brother Maredudd to 1035); expelled by Gruffudd ap Llywelyn (1044) and killed', '1033—1044年（1035年前与其弟马雷杜德共治）；为格鲁菲德·阿普·卢埃林所逐（1044年）后被杀'),
    ('R006892', 'Gruffudd ap Llywelyn', '格鲁菲德·阿普·卢埃林', 1044, 1045, KING, MON, 'probable', '1044 – 1045; king of Gwynedd (personal union); expelled by Gruffudd ap Rhydderch', '1044—1045年；格温内斯国王（君合国）；为格鲁菲德·阿普·里泽尔赫所逐'),
    ('R006893', 'Gruffudd ap Rhydderch', '格鲁菲德·阿普·里泽尔赫', 1045, 1055, KING, MON, 'probable', '1045 – 1055 (1047 in the enwiki list); king in Glywysing (personal union); killed by Gruffudd ap Llywelyn', '1045—1055年（英文维基列表作1047年）；兼格利维辛国王（君合国）；为格鲁菲德·阿普·卢埃林所杀'),
    ('R006894', 'Gruffudd ap Llywelyn', '格鲁菲德·阿普·卢埃林', 1055, 1063, KING, MON, 'probable', '1055 – 1063; king of all Wales, Maredudd ab Owain\'s grandson through his mother (personal union)', '1055—1063年；全威尔士之王，经其母为马雷杜德·阿布·欧文之外孙（君合国）'),
    ('R006895', 'Maredudd ab Owain ab Edwin', None, 1063, 1072, KING, MON, 'probable', '1063 – 1072; killed by Caradog ap Gruffydd and the Normans', '1063—1072年；为卡拉多格·阿普·格鲁菲德与诺曼人所杀'),
    ('R006896', 'Rhys ab Owain', None, 1072, 1078, KING, MON, 'probable', '1072 – 1078; killed by Caradog ap Gruffydd', '1072—1078年；为卡拉多格·阿普·格鲁菲德所杀'),
    ('R006897', 'Rhys ap Tewdwr', None, 1078, 1093, KING, MON, 'probable', '1078 – 1093; won Mynydd Carn (1081) with Gruffudd ap Cynan; killed near Brecon', '1078—1093年；与格鲁菲德·阿普·基南共胜于米尼斯卡恩（1081年）；战死于布雷肯附近'),
    ('R006898', 'Gruffydd ap Rhys', None, 1116, 1137, PRINCE, MON, 'probable', '1116 – 1137, over part of Deheubarth (Cantref Mawr)', '1116—1137年，领德赫巴思一部（大坎特雷夫）'),
    ('R006899', 'Anarawd ap Gruffydd', None, 1137, 1143, PRINCE, MON, 'probable', '1137 – 1143; killed by the men of Cadwaladr ap Gruffudd', '1137—1143年；为卡德瓦拉德·阿普·格鲁菲德之部下所杀'),
    ('R006900', 'Cadell ap Gruffydd', None, 1143, 1151, PRINCE, MON, 'probable', '1143 – 1151; crippled in an ambush (1151; 1153 in the Tacitus Historical Atlas, when he left on pilgrimage)', '1143—1151年；遭伏击致残（1151年；塔西佗历史地图集作1153年，是年其赴朝圣）'),
    ('R006901', 'Maredudd ap Gruffydd', None, 1151, 1155, PRINCE, MON, 'probable', '1151 – 1155', '1151—1155年'),
    ('R006902', 'Rhys ap Gruffydd', None, 1155, 1197, PRINCE, MON, 'probable', '1155 – 28 April 1197; Justice of South Wales under Henry II', '1155—1197年4月28日；亨利二世治下之南威尔士政法官', 'The Lord Rhys', '里斯勋爵')],
    W + ';' + TWL, LDEH)

LFAD = ('enwiki "Powys Fadog" and the princes\' articles', '英文维基“北波伊斯”及诸侯条目')
DEL('R009038', 'Madog ap Gruffudd (1269–1277): after the end of the polity (1258, D6 a); a vassal of Llywelyn ap Gruffudd, then of Edward I (S242)')
RUN(FAD, [
    ('R009035', 'Gruffudd Maelor I', None, 1160, 1191, PRINCE, MON, 'probable', '1160 – 1191; married a daughter of Owain Gwynedd', '1160—1191年；娶欧文·格温内斯之女'),
    ('R009036', 'Madog ap Gruffudd Maelor', None, 1191, 1236, PRINCE, MON, 'probable', '1191 – 1236; founder of Valle Crucis', '1191—1236年；瓦莱克鲁西斯修道院之创建者'),
    ('R009037', 'Gruffudd ap Madog', '格鲁菲兹·阿普·马多格', 1236, 1258, PRINCE, MON, 'probable', '1236 – 1258 as a prince of his own; Llywelyn ap Gruffudd\'s vassal 1258 – 1269 (D6 a)', '1236—1258年为自主诸侯；1258—1269年为卢埃林·阿普·格鲁菲兹之封臣（D6 a）', 'Gruffudd Maelor II', '格鲁菲兹·梅洛尔二世')],
    W, LFAD)
LWEN = ('enwiki "Powys Wenwynwyn" and the princes\' articles', '英文维基“南波伊斯”及诸侯条目')
DEL('R023987', 'Gruffudd ap Gwenwynwyn (1263–1274): Llywelyn ap Gruffudd\'s vassal, not a ruler of a polity (span dropped, D6 a, S242)')
DEL('R023988', 'Gruffudd ap Gwenwynwyn (1277–1283): Edward I\'s vassal, not a ruler of a polity (span dropped, D6 a, S242)')
RUN(WEN, [
    ('R009039', 'Owain Cyfeiliog', None, 1160, 1195, PRINCE, MON, 'probable', '1160 – 1195; poet; abdicated to Strata Marcella', '1160—1195年；诗人；退位入斯特拉塔马塞拉修道院'),
    ('R009040', 'Gwenwynwyn ab Owain', None, 1195, 1208, PRINCE, MON, 'probable', '1195 – 1208; arrested by King John at Shrewsbury', '1195—1208年；于什鲁斯伯里为约翰王所扣'),
    ('R023986', 'Gwenwynwyn ab Owain', None, 1210, 1216, PRINCE, MON, 'probable', 'restored 1210 – 1216; driven out by Llywelyn ab Iorwerth, died in exile', '1210—1216年复位；为大卢埃林所逐，卒于流亡'),
    ('R009041', 'Gruffudd ap Gwenwynwyn', None, 1241, 1257, PRINCE, MON, 'probable', '1241 – 1257 as a prince of his own; later Llywelyn\'s (1263–1274) and Edward I\'s (1277–1283) vassal, lord of Powis to his death (1286)', '1241—1257年为自主诸侯；后为卢埃林（1263—1274年）与爱德华一世（1277—1283年）之封臣，至卒（1286年）为波伊斯领主')],
    W, LWEN)
left = sorted(LEG_RIDS - USED)
assert not left, left

LGLY = ('enwiki "Glywysing" (list of rulers) and the kings\' articles', '英文维基“格利维辛”（统治者列表）及诸王条目')
RUN(GLY, [
    (None, 'Rhys ab Ithel', '里斯·阿普·伊塞尔', 745, 785, KING, MON, 'disputed', 'c. 745 – c. 785, with his brothers Meurig and Rhodri (Llandaff charters)', '约745—约785年，与其弟默里格及罗德里共治（兰达夫特许状）', CC_),
    (None, 'Meurig ab Ithel', '默里格·阿布·伊塞尔', 745, 775, KING, MON, 'disputed', 'c. 745 – c. 775, king of part of Glywysing', '约745—约775年，领格利维辛一部', CC_),
    (None, 'Arthfael Hen ap Rhys', '老阿斯法尔·阿普·里斯', 785, 825, KING, MON, 'disputed', 'c. 785 – c. 825 (Bartrum c. 760)', '约785—约825年（巴特鲁姆作约760年）', CC_),
    (None, 'Rhys ab Arthfael', '里斯·阿布·阿斯法尔', 830, 840, KING, MON, 'disputed', 'c. 830 – c. 840', '约830—约840年', CC_),
    (None, 'Hywel ap Rhys', '霍威尔·阿普·里斯', 840, 886, KING, MON, 'probable', 'c. 840 – 886; sought Alfred\'s lordship (Asser); death in the Annales Cambriae', '约840—886年；求阿尔弗雷德庇护（阿瑟尔）；卒年见《坎布里亚年代记》', C_),
    (None, 'Owain ap Hywel', '欧文·阿普·霍威尔', 886, 930, KING, MON, 'probable', '886 – c. 930', '886—约930年', E_),
    (None, 'Gruffydd ab Owain', '格鲁菲德·阿布·欧文', 930, 935, KING, MON, 'probable', 'c. 930 – c. 935, king of Gower; killed by the men of Ceredigion', '约930—约935年，高尔国王；为锡尔迪金人所杀', CC_),
    (None, 'Cadwgan ab Owain', '卡德瓦根·阿布·欧文', 930, 950, KING, MON, 'probable', 'c. 930 – 949/951, king in western Glywysing; "murdered by the Saxons"', '约930—949/951年，领格利维辛西部；“为撒克逊人所杀”', CC_),
    (None, 'Morgan Hen', '老摩根', 942, 974, KING, MON, 'probable', '942 – 974; king of Gwent from c. 930 (personal union, Morgannwg)', '942—974年；约930年起为格温特国王（君合国，莫根努格）', 'Morgan ab Owain', '摩根·阿布·欧文'),
    (None, 'Owain ap Morgan', '欧文·阿普·摩根', 974, 983, KING, MON, 'disputed', '974 – c. 983', '974—约983年', E_),
    (None, 'Rhys ab Owain', '里斯·阿布·欧文', 990, 1000, KING, MON, 'disputed', 'c. 990 – c. 1000, jointly with his brothers', '约990—约1000年，与诸弟共治', CC_),
    (None, 'Iestyn ab Owain', '伊斯廷·阿布·欧文', 990, 1015, KING, MON, 'disputed', 'c. 990 – c. 1015, jointly with his brothers', '约990—约1015年，与诸兄弟共治', CC_),
    (None, 'Hywel ab Owain', '霍威尔·阿布·欧文', 990, 1043, KING, MON, 'probable', 'c. 990 – 1043, king of part of Glywysing; also a poet', '约990—1043年，领格利维辛一部；亦为诗人', C_),
    (None, 'Rhydderch ab Iestyn', '里泽尔赫·阿布·伊斯廷', 1015, 1033, KING, MON, 'probable', 'c. 1015 – 1033; king of Deheubarth from 1023 (personal union)', '约1015—1033年；1023年起为德赫巴思国王（君合国）', C_),
    (None, 'Gruffudd ap Rhydderch', '格鲁菲德·阿普·里泽尔赫', 1033, 1055, KING, MON, 'probable', '1033 – 1055; king of Deheubarth from 1045 (personal union); killed by Gruffudd ap Llywelyn', '1033—1055年；1045年起为德赫巴思国王（君合国）；为格鲁菲德·阿普·卢埃林所杀'),
    (None, 'Meurig ap Hywel', '默里格·阿普·霍威尔', 1043, 1055, KING, MON, 'disputed', '1043 – 1055, Hywel ab Owain\'s son in part of Glywysing; king of Gwent from 1045 (personal union)', '1043—1055年，霍威尔·阿布·欧文之子，领格利维辛一部；1045年起为格温特国王（君合国）'),
    (None, 'Cadwgan ap Meurig', '卡德瓦根·阿普·默里格', 1063, 1075, KING, MON, 'probable', '1063 – 1075, king in Morgannwg and Gwent (personal union); deposed by Caradog ap Gruffydd', '1063—1075年，莫根努格与格温特之王（君合国）；为卡拉多格·阿普·格鲁菲德所废'),
    (None, 'Caradog ap Gruffydd', '卡拉多格·阿普·格鲁菲德', 1075, 1081, KING, MON, 'probable', '1075 – 1081 (under Cadwgan from 1063); joined Gwent to Glywysing; killed at Mynydd Carn', '1075—1081年（1063年起居卡德瓦根之下）；并格温特入格利维辛；战死于米尼斯卡恩'),
    (None, 'Iestyn ap Gwrgant', '伊斯廷·阿普·格温特', 1081, 1091, KING, MON, 'probable', '1081 – c. 1091, the last king of Morgannwg; overthrown by Robert Fitzhamon', '1081—约1091年，莫根努格末代国王；为罗伯特·菲茨哈蒙所推翻', E_)],
    W, LGLY)

LDYF = ('enwiki "Kingdom of Dyfed" and the kings\' articles', '英文维基“戴费德王国”及诸王条目')
RUN(DYF, [
    (None, 'Vortiporius', '沃蒂波里乌斯', 540, 540, KING, MON, 'probable', 'fl. c. 540; "tyrant of the Demetae" in Gildas; the Castelldwyran stone', '约540年在位；吉尔达斯所称“德米泰人之暴君”；卡斯特尔德威兰石碑', 'Vortipor', '沃蒂波尔', FL_),
    (None, 'Maredudd ap Tewdws', '马雷杜德·阿普·图德斯', 797, 797, KING, MON, 'probable', 'd. 797 (Annales Cambriae, Phillimore\'s reckoning); reign before then unknown', '797年卒（《坎布里亚年代记》，菲利莫尔推算）；此前在位年不明', FL_),
    (None, 'Rhain ap Maredudd', '莱因·阿普·马雷杜德', 797, 808, KING, MON, 'probable', '797 – 808 (Annales Cambriae)', '797—808年（《坎布里亚年代记》）'),
    (None, 'Owain ap Maredudd', '欧文·阿普·马雷杜德', 808, 811, KING, MON, 'probable', '808 – 810/811 (Annales Cambriae)', '808—810/811年（《坎布里亚年代记》）'),
    (None, 'Triffyn ap Rhain', '特里芬·阿普·莱因', 811, 814, KING, MON, 'probable', '811 – 814 (Annales Cambriae)', '811—814年（《坎布里亚年代记》）'),
    (None, 'Hyfaidd ap Bleddri', '海法伊德·阿普·布莱德里', 885, 892, KING, MON, 'probable', 'fl. c. 885 (Asser) – 892/893; sought Alfred\'s lordship', '约885年在位（阿瑟尔）—892/893年；求阿尔弗雷德庇护', {'sp': 'floruit'}),
    (None, 'Llywarch ap Hyfaidd', '卢瓦赫·阿普·海法伊德', 892, 904, KING, MON, 'probable', '892 – 904', '892—904年'),
    (None, 'Rhodri ap Hyfaidd', '罗德里·阿普·海法伊德', 904, 905, KING, MON, 'probable', '904 – 905; beheaded in Arwystli after defeat by Hywel Dda and Cadell', '904—905年；败于海威尔·达与卡德尔后于阿威斯特利被斩')],
    W, LDYF)

LDUM = ('enwiki "Dumnonia" and "List of kings of Dumnonia"', '英文维基“杜姆诺尼亚”与“杜姆诺尼亚国王列表”')
RUN(DUM, [
    (None, 'Constantine', '君士坦丁', 540, 540, KING, MON, 'probable', 'fl. c. 540, rebuked by Gildas; later remembered as Custennin Gorneu', '约540年在位，为吉尔达斯所斥；后世称康沃尔的库斯滕宁', 'Custennin', '库斯滕宁', FL_),
    (None, 'Geraint', '杰兰特', 705, 710, KING, MON, 'probable', 'fl. c. 705 – 710; Aldhelm\'s letter on Easter; defeated by Ine (710; killed, John of Worcester)', '约705—710年在位；奥尔德海姆论复活节之信；为伊内所败（710年；伍斯特的约翰记其战死）', 'Gerontius', '格隆提乌斯', {'sp': 'floruit'})],
    W + ';' + OCD, LDUM)

LPIC = ('enwiki "List of kings of the Picts"', '英文维基“皮克特国王列表”')
RUN(PIC, [(None, en, zh, s, e, KING, MON, c, xe, xz, *rest) for en, zh, s, e, c, xe, xz, *rest in [
    ('Galam Cennalath', '加拉姆·肯纳拉思', 554, 555, 'disputed', 'c. 554 – 555 (the king lists); perhaps jointly with Bridei; his death as "king of the Picts" is in the Irish annals', '约554—555年（王表）；或与布里代共治；爱尔兰年代记载其以“皮克特人之王”卒', CC_),
    ('Bridei I', '布里代一世', 554, 584, 'probable', 'c. 554 – c. 584; Columba visited his fortress by the Ness (Adomnán, Bede)', '约554—约584年；科伦巴访其尼斯河畔要塞（阿多姆南、比德）', 'Bridei son of Maelchon', '迈尔孔之子布里代', C_),
    ('Gartnait II', '加特奈特二世', 584, 595, 'probable', 'c. 584 – c. 595', '约584—约595年', 'Gartnait son of Domelch', '多梅尔赫之子加特奈特', CC_),
    ('Nechtan II', '内赫坦二世', 595, 616, 'probable', 'c. 595 – c. 616; in the time of Pope Boniface IV', '约595—约616年；当教宗卜尼法斯四世之时', 'Nechtan grandson of Uerb', '乌尔布之孙内赫坦', CC_),
    ('Cinioch', '奇尼奥赫', 616, 631, 'probable', 'c. 616 – 631', '约616—631年', 'Cinioch son of Lutrin', '卢特林之子奇尼奥赫', C_),
    ('Gartnait III', '加特奈特三世', 631, 635, 'probable', '631 – 635', '631—635年', 'Gartnait son of Uuid', '乌伊德之子加特奈特'),
    ('Bridei II', '布里代二世', 635, 641, 'probable', '635 – 641', '635—641年', 'Bridei son of Uuid', '乌伊德之子布里代'),
    ('Talorc III', '塔洛尔克三世', 641, 653, 'probable', '641 – 653', '641—653年', 'Talorc son of Uuid', '乌伊德之子塔洛尔克'),
    ('Talorgan I', '塔洛尔根一世', 653, 657, 'probable', '653 – 657; son of Eanfrith of Bernicia and a Pictish princess', '653—657年；伯尼西亚之埃恩弗里思与皮克特公主之子', 'Talorgan son of Eanfrith', '埃恩弗里思之子塔洛尔根'),
    ('Gartnait IV', '加特奈特四世', 657, 663, 'probable', '657 – 663', '657—663年', 'Gartnait son of Donnel', '唐内尔之子加特奈特'),
    ('Drest VI', '德雷斯特六世', 663, 672, 'probable', '663 – 672; expelled after the revolt against Ecgfrith', '663—672年；反抗埃格弗里斯失败后被逐'),
    ('Bridei III', '布里代三世', 672, 693, 'probable', '672 – 693; victor at Nechtansmere (685)', '672—693年；内克坦斯米尔之役胜者（685年）', 'Bridei son of Bili', '比利之子布里代'),
    ('Taran', '塔兰', 693, 697, 'probable', '693 – 697; expelled', '693—697年；被逐', 'Taran son of Ainftech', '艾因夫特赫之子塔兰'),
    ('Bridei IV', '布里代四世', 697, 706, 'probable', '697 – 706; a guarantor of the Cáin Adomnáin', '697—706年；《阿多姆南法》之担保人', 'Bridei son of Der-Ilei', '德尔-伊莱之子布里代'),
    ('Nechtan III', '内赫坦三世', 706, 724, 'probable', '706 – 724; adopted the Roman Easter (c. 710); abdicated to a monastery', '706—724年；采用罗马复活节（约710年）；退位入修道院', 'Nechtan son of Der-Ilei', '德尔-伊莱之子内赫坦'),
    ('Drest VII', '德雷斯特七世', 724, 726, 'probable', '724 – 726; imprisoned Nechtan (726); deposed', '724—726年；囚内赫坦（726年）；被废'),
    ('Alpín I', '阿尔平一世', 726, 728, 'probable', '726 – 728, removing Drest (Annals of Tigernach)', '726—728年，取代德雷斯特（《蒂格尔纳赫年代记》）'),
    ('Nechtan III', '内赫坦三世', 728, 729, 'probable', 'restored 728 – 729', '728—729年复位', 'Nechtan son of Der-Ilei', '德尔-伊莱之子内赫坦'),
    ('Óengus I', '厄恩古斯一世', 729, 761, 'probable', '729 – 761; conquered Dál Riata (741)', '729—761年；征服达尔里亚达（741年）', 'Onuist son of Uurguist', '乌尔吉斯特之子奥努伊斯特'),
    ('Bridei V', '布里代五世', 761, 763, 'probable', '761 – 763; brother of Óengus', '761—763年；厄恩古斯之弟', 'Bridei son of Fergus', '弗格斯之子布里代'),
    ('Ciniod I', '奇尼奥德一世', 763, 775, 'probable', '763 – 775; sheltered the deposed Alhred of Northumbria', '763—775年；收容被废之诺森布里亚国王阿尔雷德', 'Ciniod son of Uuredech', '乌雷德赫之子奇尼奥德'),
    ('Alpín II', '阿尔平二世', 775, 778, 'probable', '775 – 778', '775—778年', 'Alpín son of Uuroid', '乌罗伊德之子阿尔平'),
    ('Talorc son of Drest', '德雷斯特之子塔洛尔克', 778, 782, 'probable', '778 – 782 (Annals of Ulster)', '778—782年（《阿尔斯特年代记》）'),
    ('Drest VIII', '德雷斯特八世', 782, 783, 'probable', '782 – 783', '782—783年', 'Drest son of Talorgan', '塔洛尔根之子德雷斯特'),
    ('Talorgan son of Óengus', '厄恩古斯之子塔洛尔根', 783, 785, 'probable', '783 – 785', '783—785年', 'Dub Tholarg', '杜布·托拉格'),
    ('Conall mac Taidg', '康纳尔·麦克泰格', 785, 789, 'disputed', '785 – 789; perhaps rather a king in Dál Riata', '785—789年；或实为达尔里亚达之王'),
    ('Caustantín', '考斯坦丁', 789, 820, 'probable', '789 – 820; also king in Dál Riata', '789—820年；兼达尔里亚达之王', 'Caustantín son of Fergus', '弗格斯之子考斯坦丁'),
    ('Óengus II', '厄恩古斯二世', 820, 834, 'probable', '820 – 834; brother of Caustantín', '820—834年；考斯坦丁之弟', 'Óengus son of Fergus', '弗格斯之子厄恩古斯'),
    ('Drest IX', '德雷斯特九世', 834, 837, 'probable', '834 – 837, son of Caustantín, beside Talorc', '834—837年，考斯坦丁之子，与塔洛尔克并立', 'Drest son of Caustantín', '考斯坦丁之子德雷斯特'),
    ('Talorc son of Uuthoil', '乌索伊尔之子塔洛尔克', 834, 837, 'probable', '834 – 837, beside Drest', '834—837年，与德雷斯特并立'),
    ('Eógan son of Óengus', '厄恩古斯之子埃奥甘', 837, 839, 'probable', '837 – 839; killed with his brother Bran in battle against the Vikings', '837—839年；与其弟布兰战死于对维京人之役', 'Uuen', '乌恩'),
    ('Uurad son of Bargoit', '巴尔戈伊特之子乌拉德', 839, 842, 'probable', '839 – 842; probably named on the Drosten Stone', '839—842年；或见于德罗斯滕石碑'),
    ('Bridei VI', '布里代六世', 842, 843, 'probable', '842 – 843; said to have reigned one year', '842—843年；传在位一年', 'Bridei son of Uurad', '乌拉德之子布里代'),
    ('Ciniod II', '奇尼奥德二世', 843, 843, 'disputed', '843; said to have reigned one year in some lists; the rivals Bridei VII and Drest X (843–848) are not entered (D5 a)', '843年；部分王表称其在位一年；对立之布里代七世与德雷斯特十世（843—848年）未列入（D5 a）', 'Ciniod son of Uurad', '乌拉德之子奇尼奥德')]],
    W + ';' + TSC, LPIC)

RUN(OGL, [(None, 'Owain Glyndŵr', '欧文·格林杜尔', 1401, 1409, PRINCE, MON, 'probable',
           'Prince of Wales, proclaimed 16 September 1400, held territory 1401 – February 1409; disappeared after 1412, died c. 1415', '威尔士亲王，1400年9月16日被拥立，1401年—1409年2月据有领土；1412年后下落不明，约1415年卒',
           'Owain ap Gruffudd Fychan', '欧文·阿普·格鲁菲兹·维臣')], W + ';' + BGL, ('enwiki "Owain Glyndŵr"', '英文维基“欧文·格林杜尔”'))

# ------------------------------------------------------------------ 4b. personal unions (§3.2 v1.15): Welsh kings holding two or more kingdoms by inheritance or seizure of their thrones
UN = []
for en, zh, mem, nen, nzh in [
        ('Gwynedd and Powys under Rhodri Mawr', '罗德里大王治下之格温内斯与波伊斯', [(GWY, 855, 878), (POW, 855, 878)],
         'Rhodri Mawr, king of Gwynedd, inherited Powys through his mother Nest (D2 a).', '格温内斯国王罗德里大王经其母奈丝继承波伊斯（D2 a）。'),
        ('Deheubarth, Gwynedd and Powys under Hywel Dda', '海威尔·达治下之德赫巴思、格温内斯与波伊斯', [(DEH, 942, 950), (GWY, 942, 950), (POW, 942, 950)],
         'Hywel Dda of Deheubarth took Gwynedd and Powys at Idwal Foel\'s death; at his death Gwynedd returned to the Aberffraw line.', '德赫巴思之海威尔·达于秃头伊德瓦尔卒时取格温内斯与波伊斯；其卒后格温内斯归还阿伯夫劳支系。'),
        ('Deheubarth and Powys under Owain ap Hywel', '欧文·阿普·霍威尔治下之德赫巴思与波伊斯', [(DEH, 950, 986), (POW, 950, 986)],
         'Hywel\'s son Owain kept Deheubarth and Powys.', '海威尔之子欧文保有德赫巴思与波伊斯。'),
        ('Deheubarth, Gwynedd and Powys under Maredudd ab Owain', '马雷杜德·阿布·欧文治下之德赫巴思、格温内斯与波伊斯', [(DEH, 986, 999), (GWY, 986, 999), (POW, 986, 999)],
         'Maredudd ab Owain killed Cadwallon ab Ieuaf and took Gwynedd.', '马雷杜德·阿布·欧文杀卡德瓦隆·阿布·耶瓦夫而取格温内斯。'),
        ('Gwynedd and Deheubarth under Cynan ap Hywel', '基南·阿普·霍威尔治下之格温内斯与德赫巴思', [(GWY, 999, 1005), (DEH, 999, 1005)],
         'Cynan ap Hywel of the Aberffraw line held Deheubarth too (enwiki list of the rulers of Deheubarth; the Tacitus Historical Atlas).', '阿伯夫劳支系之基南·阿普·霍威尔兼领德赫巴思（英文维基德赫巴思统治者列表；塔西佗历史地图集）。'),
        ('Gwynedd, Powys and Deheubarth under Llywelyn ap Seisyll', '卢埃林·阿普·塞西尔治下之格温内斯、波伊斯与德赫巴思', [(GWY, 1018, 1023), (POW, 1018, 1023), (DEH, 1018, 1023)],
         'Llywelyn ap Seisyll, king of Powys through his wife, defeated Aeddan for Gwynedd and killed the pretender Rhain in Deheubarth.', '经其妻为波伊斯国王之卢埃林·阿普·塞西尔败艾丹而得格温内斯，杀冒称者莱因而得德赫巴思。'),
        ('Deheubarth, Powys and Glywysing under Rhydderch ab Iestyn', '里泽尔赫·阿布·伊斯廷治下之德赫巴思、波伊斯与格利维辛', [(DEH, 1023, 1033), (POW, 1023, 1033), ('GLY', 1023, 1033)],
         'Rhydderch ab Iestyn of Glywysing seized Deheubarth at Llywelyn ap Seisyll\'s death and controlled Powys.', '格利维辛之里泽尔赫·阿布·伊斯廷于卢埃林·阿普·塞西尔卒时夺德赫巴思，并控制波伊斯。'),
        ('Gwynedd and Powys under Iago ab Idwal ap Meurig', '亚戈·阿布·伊德瓦尔·阿普·默里格治下之格温内斯与波伊斯', [(GWY, 1033, 1039), (POW, 1033, 1039)],
         'Iago held Powys after Rhydderch\'s death (enwiki list of the monarchs of Powys).', '里泽尔赫卒后亚戈领波伊斯（英文维基波伊斯君主列表）。'),
        ('Wales under Gruffudd ap Llywelyn', '格鲁菲德·阿普·卢埃林治下之威尔士', [(GWY, 1039, 1063), (POW, 1039, 1063), (DEH, 1044, 1045), (DEH, 1055, 1063)],
         'Gruffudd ap Llywelyn, king of Gwynedd and Powys, held Deheubarth in 1044–1045 and from 1055, as Maredudd ab Owain\'s grandson; his conquest of Gwent and Glywysing (1055–1063) is a gap of those kingdoms.', '格温内斯与波伊斯国王格鲁菲德·阿普·卢埃林以马雷杜德·阿布·欧文外孙之身份于1044—1045年及1055年起领德赫巴思；其征服格温特与格利维辛（1055—1063年）为二国之中断。'),
        ('Glywysing and Deheubarth under Gruffudd ap Rhydderch', '格鲁菲德·阿普·里泽尔赫治下之格利维辛与德赫巴思', [('GLY', 1045, 1055), (DEH, 1045, 1055)],
         'Gruffudd ap Rhydderch of Glywysing expelled Gruffudd ap Llywelyn from Deheubarth.', '格利维辛之格鲁菲德·阿普·里泽尔赫逐格鲁菲德·阿普·卢埃林出德赫巴思。'),
        ('Gwynedd and Powys under Bleddyn ap Cynfyn', '布莱迪恩·阿普·基恩芬治下之格温内斯与波伊斯', [(GWY, 1063, 1075), (POW, 1063, 1075)],
         'Bleddyn ap Cynfyn and his brother Rhiwallon took Gwynedd and Powys at their half-brother Gruffudd\'s death, with Edward the Confessor\'s assent.', '布莱迪恩·阿普·基恩芬与其弟里瓦隆于其同母兄格鲁菲德卒时得格温内斯与波伊斯，获忏悔者爱德华认可。'),
        ('Gwent and Glywysing under Morgan Hen', '老摩根治下之格温特与格利维辛', [(GWE, 942, 974), ('GLY', 942, 974)],
         'Morgan Hen, king of Gwent from c. 930, joined Glywysing to it as Morgannwg (D1 a); they parted at his death.', '约930年起为格温特国王之老摩根并格利维辛称莫根努格（D1 a）；其卒后复分。'),
        ('Gwent and Glywysing under Meurig ap Hywel', '默里格·阿普·霍威尔治下之格温特与格利维辛', [(GWE, 1045, 1055), ('GLY', 1045, 1055)],
         'Meurig ap Hywel, Hywel ab Owain\'s son in Glywysing, dispossessed Edwyn of Gwent.', '格利维辛之霍威尔·阿布·欧文之子默里格·阿普·霍威尔夺格温特之埃德温之位。'),
        ('Gwent and Glywysing under Cadwgan ap Meurig', '卡德瓦根·阿普·默里格治下之格温特与格利维辛', [(GWE, 1063, 1075), ('GLY', 1063, 1075)],
         'Cadwgan ap Meurig was king in Gwent and Morgannwg from Gruffudd ap Llywelyn\'s death until Caradog ap Gruffydd deposed him.', '卡德瓦根·阿普·默里格自格鲁菲德·阿普·卢埃林卒至被卡拉多格·阿普·格鲁菲德所废，为格温特与莫根努格之王。')]:
    UN.append(d.add_union(en, zh, [(GLY if p == 'GLY' else p, s, e) for p, s, e in mem], source=W, note_en=nen, note_zh=nzh))

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
ALL = ALL_LEG + ADDS
for pid in ALL_LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else (int(sps[-1]['end']) if sps[-1]['end'] else 9999)
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    parts = []
    for x in sps:
        a_, b_ = max(lo, int(x['start'])), min(hi, int(x['end']) if x['end'] else 9999)
        if a_ < b_ or (a_ == b_ and lo == hi):
            parts.append((a_, b_))
    best = max(parts, key=lambda q: q[1] - q[0])
    for a_, b_ in parts:
        d.add_attribute(pid, attr, val, role, start=a_, end='' if b_ == 9999 else b_, is_primary=primary if (a_, b_) == best else F, source=src, **kw)
CATH, OFF, GT, REL, LANG, ETH, CAP = 'rel.catholicism', 'official', 'government_type', 'religion', 'language', 'ethnic_group', 'capital'
GMON, OW, MW, LAT, WEL, BRI = 'gov.mon', 'lang.old_welsh', 'lang.middle_welsh', 'lang.latin', 'eth.welsh', 'eth.celtic_briton'
def welsh(pid, gt_en, gt_zh, mw_from=1100, eth_en='The Welsh (Cymry), the Britons of Wales', eth_zh='威尔士人（基姆利人），威尔士之布立吞人'):
    A(pid, GT, GMON, '', N_, N_, T, gt_en, gt_zh)
    A(pid, REL, CATH, OFF, N_, N_, T, 'Christian (the British church, Roman Easter from 768, under Canterbury from the 12th century)', '基督教（不列颠教会，768年起行罗马复活节，12世纪起归坎特伯雷）')
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    s0, e0 = int(sps[0]['start']), int(sps[-1]['end'])
    ol = min(mw_from, e0) - s0 if s0 < mw_from else -1
    ml = e0 - max(mw_from, s0) if e0 > mw_from else -1
    if ol >= 0:
        A(pid, LANG, OW, OFF, N_, min(mw_from, e0), T if ol >= ml else F, 'Welsh (Primitive and Old Welsh), the language of the laws and poetry', '威尔士语（原始与古威尔士语），法律与诗歌之语言')
    if ml >= 0:
        A(pid, LANG, MW, OFF, max(mw_from, s0), N_, T if ml > ol else F, 'Middle Welsh, the language of the law books and the court poets', '中古威尔士语，法书与宫廷诗人之语言')
    A(pid, LANG, LAT, 'liturgical', N_, N_, F, 'Latin, the language of the Church and the charters', '拉丁语，教会与特许状之语言')
    A(pid, ETH, WEL, 'ruling', N_, N_, T, eth_en, eth_zh)
welsh(GWY, 'Kings of Cunedda\'s line, the Merfynion and the Aberffraw house; princes from Owain Gwynedd, Prince of Wales from 1267', '库内达世系、梅尔芬王系与阿伯夫劳王室诸王；欧文·格温内斯起称亲王，1267年起为威尔士亲王')
A(GWY, CAP, 'place.aberffraw', 'seat', N_, 1216, T, 'Aberffraw on Anglesey, the royal llys, with an itinerant court (Deganwy in Maelgwn\'s time)', '安格尔西岛之阿伯夫劳王廷，宫廷巡行（马尔贡时在德甘威）', cert='disputed')
A(GWY, CAP, 'place.garth_celyn', 'seat', 1216, N_, F, 'Abergwyngregyn (Garth Celyn), the court of the Llywelyns', '阿伯格温格雷根（加思·凯林），两卢埃林之宫廷', cert='disputed')
welsh(POW, 'Kings of the house of Gwrtheyrn, then of Rhodri Mawr\'s and Hywel Dda\'s lines, then of Mathrafal', '古尔希尔恩家族诸王，继为罗德里大王与海威尔·达之后裔，再为马斯拉法尔王室')
A(POW, CAP, 'place.mathrafal', 'seat', 725, N_, T, 'Mathrafal in the Vyrnwy valley, the royal seat from the 8th century; Pengwern (Shrewsbury?) earlier is a later tradition', '弗恩威河谷之马斯拉法尔，8世纪起为王廷；此前之彭格温（什鲁斯伯里？）出自后世传说', cert='disputed')
welsh(GWE, 'Kings of Meurig ap Tewdrig\'s line, sharing the kingship among brothers', '默里格·阿普·泰夫德里格一系诸王，兄弟分享王权')
A(GWE, CAP, 'place.caerwent', 'seat', N_, N_, T, 'Caerwent (Venta Silurum), traditionally the court, with Portskewett', '卡尔文特（西卢尔人之市），传统上为宫廷所在，兼有波特斯丘伊特', cert='disputed')
welsh(GLY, 'Kings of Rhys ab Ithel\'s line, often several at once over the cantrefs', '里斯·阿普·伊塞尔一系诸王，常数王分领诸坎特雷夫')
welsh(DEH, 'Kings of Hywel Dda\'s line (the Cadelling) and kings from Gwynedd and Glywysing; princes after 1116', '海威尔·达一系（卡德尔林家族）诸王及来自格温内斯与格利维辛之诸王；1116年后称亲王')
A(DEH, CAP, 'place.dinefwr_castle', 'seat', N_, N_, T, 'Dinefwr, the traditional chief court of the south (the stone castle is the Lord Rhys\'s)', '迪内弗尔，南方之传统首要王廷（石堡为里斯勋爵所筑）', cert='disputed')
welsh(FAD, 'Princes of the Mathrafal line', '马斯拉法尔一系诸侯')
welsh(WEN, 'Princes of the Mathrafal line', '马斯拉法尔一系诸侯')
A(WEN, CAP, 'place.welshpool', 'seat', N_, N_, T, 'Pool (Welshpool), by the later Powis Castle', '浦尔（威尔士浦），近后来之波伊斯城堡', cert='disputed')
welsh(DYF, 'Kings of an Irish (Déisi) line, later Hyfaidd\'s', '爱尔兰（德伊西人）裔诸王，后为海法伊德一系', eth_en='Britons of the Demetae with Irish settlers', eth_zh='德米泰布立吞人与爱尔兰定居者')
A(DUM, GT, GMON, '', N_, N_, T, 'Kings, perhaps with an itinerant court (Tintagel, Cadbury, Liskeard)', '诸王，宫廷或巡行（廷塔哲、卡德伯里、利斯卡德）')
A(DUM, REL, CATH, OFF, N_, N_, T, 'Sub-Roman British Christianity, with Celtic saints; the bishop of Cornwall acknowledged Canterbury in the 9th century', '罗马后布立吞基督教，凯尔特圣徒；康沃尔主教9世纪归附坎特伯雷')
A(DUM, LANG, 'lang.common_brittonic', OFF, N_, N_, T, 'Brittonic, becoming South-Western Brittonic (Cornish)', '布立吞语，渐成西南布立吞语（康沃尔语）')
A(DUM, LANG, LAT, 'liturgical', N_, N_, F, 'Latin, on inscribed stones and in the Church', '拉丁语，见于铭石与教会')
A(DUM, ETH, BRI, 'ruling', N_, N_, T, 'Britons (the Defnas to the English)', '布立吞人（英格兰人称德夫纳斯人）')
A(PIC, GT, GMON, '', N_, N_, T, 'Over-kings of the Picts from Fortriu, with subject kings; succession among several kin groups, at times through the female line (Bede)', '出自福特留之皮克特霸主诸王，下有附属诸王；王位于数个亲族间传承，时经女系（比德）')
A(PIC, REL, 'rel.celtic_polytheism', OFF, N_, 565, F, 'Pictish paganism before Columba\'s mission', '科伦巴传教前之皮克特多神教')
A(PIC, REL, CATH, OFF, 565, N_, T, 'Christian from Columba\'s mission to Bridei (c. 565); the Roman Easter under Nechtan (c. 710)', '自科伦巴向布里代传教（约565年）起为基督教；内赫坦时行罗马复活节（约710年）')
A(PIC, LANG, 'lang.pictish', OFF, N_, N_, T, 'Pictish, on ogham and Latin inscriptions; Gaelic gained ground in the 9th century', '皮克特语，见于欧甘与拉丁铭文；9世纪盖尔语渐盛')
A(PIC, LANG, LAT, 'liturgical', 565, N_, F, 'Latin, the language of the Church', '拉丁语，教会之语言')
A(PIC, ETH, 'eth.pict', 'ruling', N_, N_, T, 'Picts (the Verturiones of Fortriu and the southern Picts)', '皮克特人（福特留之维尔图里人与南皮克特人）')
A(PIC, CAP, 'place.craig_phadrig', 'seat', N_, 685, T, 'The fortress by the Ness where Columba met Bridei (perhaps Craig Phadrig); Burghead was another royal centre', '科伦巴会见布里代之尼斯河畔要塞（或即克雷格法德里格）；伯格黑德为另一王家中心', cert='disputed')
A(PIC, CAP, 'place.forteviot', 'seat', 789, N_, F, 'Forteviot in Strathearn, the palace of the 9th-century kings', '斯特拉森之福蒂维奥特，9世纪诸王之宫', cert='disputed')
welsh(OGL, 'Prince of Wales with a council, a chancellor (Gruffydd Young) and parliaments', '威尔士亲王，设御前会议、大法官（格鲁菲兹·扬）与议会')
A(OGL, CAP, 'place.harlech_castle', 'seat', 1404, N_, T, 'Harlech Castle, Owain\'s court and family seat 1404–1409', '哈勒克城堡，1404—1409年为欧文之宫廷与家族驻地')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
for pid in ALL_LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def MS(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, aen + ' ' + pen, azh + pzh)
GA = lambda name, yrs, a: (f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².', f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。')
def G(a, ay, name, yrs, p, py, pen, pzh, aen='', azh=''):
    e_, z_ = GA(name, yrs, a)
    return MS(a, ay, 'gis', CLIO, 'probable', e_ + (' ' + aen if aen else ''), z_ + azh, p, py, 'estimate', W, 'disputed', pen, pzh)
def E(a, ay, aen, azh, p, py, pen, pzh):
    return MS(a, ay, 'estimate', W, 'disputed', aen, azh, p, py, 'estimate', W, 'disputed', pen, pzh)
EST = lambda yr, v, b_en, b_zh: (f'Population: estimate for {yr}, about {v} million ({b_en}).', f'人口：{yr}年估计，约{v}百万（{b_zh}）。')
AE_ = lambda yr, v, b_en, b_zh: (float(v), yr, f'Area: estimate for {yr}, about {v} thousand km² ({b_en}).', f'面积：{yr}年估计，约{v}千平方公里（{b_zh}）。')
RW = ('rough order of magnitude; Wales had perhaps 0.15–0.3 million people around 1100–1300', '粗略量级；威尔士约1100—1300年或有15万至30万人')
RS = ('rough order of magnitude; early medieval Scotland north of the Forth is unrecorded', '粗略量级；中世纪早期福斯湾以北之苏格兰人口无记载')
MEAS = {
    GWY: [G(8.09, 545, 'Kingdom of Gwynedd', '540–591', 0.03, 545, *EST(545, '0.03', RW[0], RW[1])),
          G(7.98, 610, 'Kingdom of Gwynedd', '592–625', 0.032, 610, *EST(610, '0.032', RW[0], RW[1])),
          G(7.98, 680, 'Kingdom of Gwynedd', '661–704', 0.034, 680, *EST(680, '0.034', RW[0], RW[1])),
          G(6.36, 780, 'Kingdom of Gwynedd', '705–859', 0.036, 780, *EST(780, '0.036', RW[0], RW[1])),
          G(10.72, 872, 'Kingdom of Gwynedd', '870–874', 0.05, 872, *EST(872, '0.05', RW[0], RW[1]), aen='Gwynedd with Rhodri\'s Ceredigion conquests; Powys is drawn apart.', azh='格温内斯连同罗德里所得锡尔迪金；波伊斯另绘。'),
          G(10.72, 1050, 'Kingdom of Gwynedd', '1046–1055', 0.06, 1050, *EST(1050, '0.06', RW[0], RW[1])),
          G(5.72, 1130, 'Kingdom of Gwynedd', '1099–1168', 0.055, 1130, *EST(1130, '0.055', RW[0], RW[1])),
          G(12.56, 1225, 'Kingdom of Gwynedd', '1216–1235', 0.09, 1225, *EST(1225, '0.09', RW[0], RW[1])),
          G(14.54, 1260, 'Kingdom of Gwynedd', '1236–1278', 0.11, 1260, *EST(1260, '0.11', RW[0], RW[1]), aen='The principality of 1267 also held the homage of most Welsh lords.', azh='1267年之亲王国另受多数威尔士领主之效忠。')],
    POW: [G(5.79, 650, 'Kingdom of Powys', '633–704', 0.03, 650, *EST(650, '0.03', RW[0], RW[1])),
          G(4.36, 780, 'Kingdom of Powys', '705–859', 0.031, 780, *EST(780, '0.031', RW[0], RW[1])),
          G(4.36, 890, 'Kingdom of Powys', '878–899', 0.032, 890, *EST(890, '0.032', RW[0], RW[1])),
          G(4.36, 1000, 'Kingdom of Powys', '960–1039', 0.035, 1000, *EST(1000, '0.035', RW[0], RW[1])),
          G(4.46, 1120, 'Kingdom of Powys', '1099–1151', 0.04, 1120, *EST(1120, '0.04', RW[0], RW[1]))],
    GWE: [E(*AE_(600, '2.9', 'Gwent and Glywysing together: Cliopatria\'s polygons of 1.4 and 1.5 thousand km²', '格温特与格利维辛合计：Cliopatria多边形1.4与1.5千平方公里'), 0.03, 600, *EST(600, '0.03', RW[0], RW[1])),
          E(*AE_(700, '2.95', 'Gwent, Glywysing and Ergyng under Morgan and Ithel', '摩根与伊塞尔治下之格温特、格利维辛与埃尔金'), 0.032, 700, *EST(700, '0.032', RW[0], RW[1])),
          G(1.36, 860, 'Kingdom of Gwent', '840–883', 0.015, 860, *EST(860, '0.015', RW[0], RW[1])),
          G(1.27, 1000, 'Kingdom of Gwent', '960–1045', 0.017, 1000, *EST(1000, '0.017', RW[0], RW[1])),
          E(*AE_(1068, '1.0', 'Gwent less the lowlands taken by the Normans', '格温特减去诺曼人所取之低地'), 0.012, 1068, *EST(1068, '0.012', RW[0], RW[1]))],
    DEH: [G(14.21, 930, 'Kingdom of Seisyllwg', '922–946', 0.07, 930, *EST(930, '0.07', RW[0], RW[1]), aen='Cliopatria\'s "Seisyllwg" of 922–959 is Hywel\'s Deheubarth (Dyfed with Seisyllwg).', azh='Cliopatria 922—959年之“塞西尔威格”即海威尔之德赫巴思（戴费德连同塞西尔威格）。'),
          G(18.35, 955, 'Kingdom of Seisyllwg', '947–959', 0.08, 955, *EST(955, '0.08', RW[0], RW[1])),
          E(*AE_(1030, '12', 'Dyfed, Ceredigion and Ystrad Tywi', '戴费德、锡尔迪金与伊斯特拉德图伊'), 0.068, 1030, *EST(1030, '0.068', RW[0], RW[1])),
          E(*AE_(1080, '11', 'Deheubarth less the Norman marches of the south-east', '德赫巴思减去东南之诺曼边区'), 0.065, 1080, *EST(1080, '0.065', RW[0], RW[1])),
          E(*AE_(1170, '7', 'Cantref Mawr, Ceredigion and the western lands of the Lord Rhys', '大坎特雷夫、锡尔迪金与里斯勋爵之西部领地'), 0.05, 1170, *EST(1170, '0.05', RW[0], RW[1]))],
    FAD: [G(1.29, 1190, 'Kingdom of Powys Fadog', '1169–1209', 0.012, 1190, *EST(1190, '0.012', RW[0], RW[1])),
          E(*AE_(1245, '1.3', 'Maelor, Iâl and the other northern commotes', '梅洛尔、亚尔与北部其他康莫特'), 0.013, 1245, *EST(1245, '0.013', RW[0], RW[1]))],
    WEN: [G(3.12, 1190, 'Kingdom of Powys Wenwynwyn', '1169–1205', 0.02, 1190, *EST(1190, '0.02', RW[0], RW[1])),
          E(*AE_(1212, '3.1', 'as before 1208, with Arwystli', '同1208年前，连同阿威斯特利'), 0.021, 1212, *EST(1212, '0.021', RW[0], RW[1])),
          E(*AE_(1250, '3.0', 'Cyfeiliog, Caereinion, Arwystli and Cedewain', '基菲利奥格、凯雷尼昂、阿威斯特利与凯德温'), 0.022, 1250, *EST(1250, '0.022', RW[0], RW[1]))],
    GLY: [G(1.51, 800, 'Kingdom of Morgannwg', '540–946', 0.018, 800, *EST(800, '0.018', RW[0], RW[1])),
          G(1.51, 900, 'Kingdom of Morgannwg', '540–946', 0.02, 900, *EST(900, '0.02', RW[0], RW[1])),
          G(2.89, 950, 'Kingdom of Morgannwg', '947–959', 0.035, 950, *EST(950, '0.035', RW[0], RW[1]), aen='Morgan Hen\'s realm with Gwent (to 974).', azh='摩根·亨连同格温特之国（至974年）。'),
          E(*AE_(1078, '2.5', 'Morgannwg with what was left of Gwent from 1075', '莫根努格连同1075年起所得格温特残余'), 0.028, 1078, *EST(1078, '0.028', RW[0], RW[1]))],
    DYF: [E(*AE_(650, '4.0', 'Dyfed with Ystrad Tywi before its loss to Ceredigion', '失伊斯特拉德图伊于锡尔迪金前之戴费德'), 0.022, 650, *EST(650, '0.022', RW[0], RW[1])),
          E(*AE_(850, '2.3', 'the seven cantrefi of Dyfed, about 2,284 km² (enwiki)', '戴费德七坎特雷夫，约2284平方公里（英文维基）'), 0.015, 850, *EST(850, '0.015', RW[0], RW[1]))],
    DUM: [E(*AE_(600, '20', 'Devon, Cornwall and west Somerset to the Parrett', '德文、康沃尔与帕雷特河以西之萨默塞特'), 0.085, 600, *EST(600, '0.085', 'rough order of magnitude', '粗略量级')),
          G(14.35, 680, 'Dumnonia', '602–709', 0.06, 680, *EST(680, '0.06', 'rough order of magnitude', '粗略量级')),
          G(4.54, 760, 'Cornwall', '710–935', 0.03, 760, *EST(760, '0.03', 'rough order of magnitude; Devon passed to Wessex during the phase', '粗略量级；德文于本阶段归威塞克斯'), aen='Devon (part of the kingdom early in the phase) is not in the polygon.', azh='本阶段初仍属本国之德文不在多边形内。')],
    PIC: [E(*AE_(600, '55', 'Scotland north of the Forth less Dál Riata, the Isles and Caithness', '福斯湾以北之苏格兰减去达尔里亚达、群岛与凯斯内斯'), 0.095, 600, *EST(600, '0.095', RS[0], RS[1])),
          E(*AE_(670, '50', 'the southern Picts tributary to Northumbria', '南皮克特人纳贡于诺森布里亚'), 0.09, 670, *EST(670, '0.09', RS[0], RS[1])),
          E(*AE_(700, '58', 'Pictland under the Verturian hegemony', '福特留霸权下之皮克特兰'), 0.1, 700, *EST(700, '0.1', RS[0], RS[1])),
          E(*AE_(750, '68', 'with Dál Riata after 741', '741年后连同达尔里亚达'), 0.12, 750, *EST(750, '0.12', RS[0], RS[1])),
          E(*AE_(820, '60', 'Pictland, with kings in Dál Riata', '皮克特兰，兼领达尔里亚达'), 0.105, 820, *EST(820, '0.105', RS[0], RS[1]))],
    OGL: [E(*AE_(1404, '15', 'most of Wales at the height of the rising, less the English towns and castles', '起义鼎盛时之威尔士大部，减去英格兰人之城镇与城堡'), 0.17, 1404, *EST(1404, '0.17', 'rough order of magnitude after the Black Death', '黑死病后之粗略量级'))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= (e if e < 9000 else 2026), (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 7. events (§4a): phase boundaries explained (V35); existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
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
mark('E04391', GWY, '')                                         # Battle of Hatfield Chase (633): Cadwallon ap Cadfan
mark('E04381', GWY, '')                                         # Battle of the Winwaed (655): Cadafael's withdrawal
mark('E04392', PIC, PH_)                                        # Battle of Nechtansmere (685)
EVS = [
    ('Battle of Chester', '切斯特之役', 'evt.battle', 613, 613, [(POW, 'party', '')],
     'Æthelfrith of Northumbria defeated the Britons at Chester, killing the monks of Bangor-on-Dee and Selyf ap Cynan of Powys (613 in the Annales Cambriae; Bede).',
     '诺森布里亚之埃塞尔弗里思于切斯特击败布立吞人，杀班戈伊斯科伊德之修士与波伊斯之塞利夫·阿普·基南（《坎布里亚年代记》作613年；比德）。', {'certainty': 'disputed'}),
    ('Battle of Mynydd Carn', '米尼斯卡恩之役', 'evt.battle', 1081, 1081, [(GWY, 'party', ''), (DEH, 'party', ''), (GLY, 'party', '')],
     'Gruffudd ap Cynan and Rhys ap Tewdwr defeated and killed Trahaearn ap Caradog of Gwynedd and Caradog ap Gruffydd of Glywysing.',
     '格鲁菲德·阿普·基南与里斯·阿普·图德尔击败并杀死格温内斯之特拉海恩·阿普·卡拉多格与格利维辛之卡拉多格·阿普·格鲁菲德。'),
    ('Norman seizure of Gwynedd', '诺曼人夺取格温内斯', 'evt.invasion', 1081, 1081, [(GWY, 'party', 'end')],
     'Gruffudd ap Cynan was seized at Rhug and imprisoned at Chester; Hugh of Avranches and Robert of Rhuddlan held Gwynedd with castles at Caernarfon, Bangor and Aberlleiniog.',
     '格鲁菲德·阿普·基南于鲁格被擒，囚于切斯特；阿夫朗什的休与鲁德兰的罗伯特以卡那封、班戈与阿伯莱尼奥格诸堡据格温内斯。'),
    ('Welsh revolt of 1094', '1094年威尔士起义', 'evt.revolt', 1094, 1094, [(GWY, 'party', 'start'), (POW, 'party', '')],
     'After William II\'s campaigns the Welsh rose under Cadwgan ap Bleddyn and Gruffudd ap Cynan, destroyed the Norman castles of the north and west and recovered Gwynedd and Powys.',
     '威廉二世征讨后，威尔士人在卡德瓦根·阿普·布莱迪恩与格鲁菲德·阿普·基南率领下起义，摧毁北部与西部诺曼城堡，收复格温内斯与波伊斯。'),
    ('Council of Aberdyfi', '阿伯迪菲会议', 'evt.congress', 1216, 1216, [(GWY, 'party', '')],
     'Llywelyn ab Iorwerth apportioned Deheubarth among the sons of the Lord Rhys and received the homage of the Welsh princes.',
     '卢埃林·阿布·约尔韦思将德赫巴思分予里斯勋爵诸子，并受威尔士诸侯臣服。'),
    ('Treaty of Montgomery', '蒙哥马利条约', 'evt.treaty', 1267, 1267, [(GWY, 'party', '')],
     'Henry III recognised Llywelyn ap Gruffudd as Prince of Wales with the homage of the Welsh lords, for a payment of 25,000 marks.',
     '亨利三世承认卢埃林·阿普·格鲁菲兹为威尔士亲王并享威尔士领主之效忠，代价二万五千马克。'),
    ('Treaty of Aberconwy', '阿伯康威条约', 'evt.treaty', 1277, 1277, [(GWY, 'party', '')],
     'After Edward I\'s campaign Llywelyn ap Gruffudd kept Gwynedd west of the Conwy and the title of prince, but lost the homage of the other Welsh lords.',
     '爱德华一世征讨后，卢埃林·阿普·格鲁菲兹保有康威河以西之格温内斯与亲王称号，然失去其他威尔士领主之效忠。'),
    ('Edwardian conquest of Wales', '爱德华征服威尔士', 'evt.invasion', 1282, 1283, [(GWY, 'party', 'end')],
     'Edward I crushed the rising of 1282; Llywelyn ap Gruffudd was killed at Cilmeri and Dafydd ap Gruffudd captured (1283); the Statute of Rhuddlan (1284) annexed the principality.',
     '爱德华一世平定1282年起事；卢埃林·阿普·格鲁菲兹战死于基尔梅里，达菲兹·阿普·格鲁菲兹被擒（1283年）；《鲁德兰法令》（1284年）吞并亲王国。'),
    ('Division of Powys', '波伊斯分裂', 'evt.partition', 1160, 1160, [(POW, 'party', 'end'), (FAD, 'party', 'start'), (WEN, 'party', 'start')],
     'At Madog ap Maredudd\'s death and the killing of his heir Llywelyn, Powys was divided along the Rhaeadr among Madog\'s sons and his nephew Owain Cyfeiliog.',
     '马多格·阿普·马雷杜德卒、其继承人卢埃林被杀，波伊斯沿雷亚德河分予马多格诸子及其侄欧文·基菲利奥格。'),
    ('Division of Gwent and Glywysing', '格温特与格利维辛分国', 'evt.partition', 745, 745, [(GWE, 'party', PH_), (GLY, 'party', 'start')],
     'At Ithel ap Morgan\'s death his sons divided his realm: Ffernfael ab Ithel kept Gwent, and Rhys ab Ithel and his brothers took Glywysing (Llandaff charters).',
     '伊塞尔·阿普·摩根卒，诸子分其国：费恩法尔·阿普·伊塞尔保有格温特，里斯·阿普·伊塞尔及其兄弟取格利维辛（兰达夫特许状）。', {'certainty': 'disputed', 'start_precision': 'circa'}),
    ('Gruffudd ap Llywelyn\'s conquest of Morgannwg', '格鲁菲德·阿普·卢埃林征服莫根努格', 'evt.invasion', 1055, 1055, [(GWE, 'party', 'end'), (GLY, 'party', 'end'), (DEH, 'party', '')],
     'Gruffudd ap Llywelyn killed Gruffudd ap Rhydderch and took Deheubarth, Gwent and Glywysing, ruling all Wales until 1063.',
     '格鲁菲德·阿普·卢埃林杀格鲁菲德·阿普·里泽尔赫，取德赫巴思、格温特与格利维辛，统治全威尔士至1063年。'),
    ('Caradog ap Gruffydd\'s seizure of Gwent', '卡拉多格·阿普·格鲁菲德夺取格温特', 'evt.annexation', 1075, 1075, [(GWE, 'party', 'end'), (GLY, 'party', '')],
     'Caradog ap Gruffydd deposed Cadwgan ap Meurig and joined what remained of Gwent to his Glywysing.',
     '卡拉多格·阿普·格鲁菲德废卡德瓦根·阿普·默里格，并格温特残余入其格利维辛。', {'certainty': 'disputed'}),
    ('Norman conquest of Glamorgan', '诺曼征服格拉摩根', 'evt.invasion', 1091, 1091, [(GLY, 'party', 'end')],
     'Robert Fitzhamon overthrew Iestyn ap Gwrgant and made Morgannwg the marcher lordship of Glamorgan, centred on Cardiff.',
     '罗伯特·菲茨哈蒙推翻伊斯廷·阿普·格温特，以莫根努格为以加的夫为中心之格拉摩根边区领地。', {'certainty': 'disputed', 'start_precision': 'circa'}),
    ('Hywel Dda\'s conquest of Dyfed', '海威尔·达征服戴费德', 'evt.invasion', 904, 905, [(DYF, 'party', 'end'), (DEH, 'party', 'start')],
     'Hywel Dda and his father Cadell ap Rhodri killed Llywarch ap Hyfaidd and his brother Rhodri, who was beheaded in Arwystli, and Hywel took Dyfed.',
     '海威尔·达及其父卡德尔·阿普·罗德里杀卢瓦赫·阿普·海法伊德及其弟罗德里（于阿威斯特利被斩），海威尔取戴费德。'),
    ('Battle of Brecon (1093)', '布雷肯之役（1093年）', 'evt.battle', 1093, 1093, [(DEH, 'party', 'end')],
     'Rhys ap Tewdwr was killed fighting Bernard de Neufmarché near Brecon; the Normans overran Deheubarth.',
     '里斯·阿普·图德尔于布雷肯附近与贝尔纳·德诺夫马尔谢交战而死；诺曼人席卷德赫巴思。'),
    ('Revolt of Gruffudd ap Rhys', '格鲁菲德·阿普·里斯起义', 'evt.revolt', 1116, 1116, [(DEH, 'party', 'start')],
     'Gruffudd ap Rhys, returned from Ireland, attacked the Norman castles of Deheubarth and won Cantref Mawr.',
     '自爱尔兰归来之格鲁菲德·阿普·里斯攻德赫巴思之诺曼城堡，取大坎特雷夫。'),
    ('Battle of Crug Mawr', '克鲁格马尔之役', 'evt.battle', 1136, 1136, [(DEH, 'party', ''), (GWY, 'party', '')],
     'Owain and Cadwaladr of Gwynedd with Gruffudd ap Rhys routed the Normans near Cardigan, opening the recovery of Ceredigion.',
     '格温内斯之欧文与卡德瓦拉德偕格鲁菲德·阿普·里斯于卡迪根附近击溃诺曼人，开启收复锡尔迪金。'),
    ('Division of Deheubarth', '德赫巴思分裂', 'evt.partition', 1197, 1197, [(DEH, 'party', 'end')],
     'At the Lord Rhys\'s death his sons Gruffudd, Maelgwn and Rhys Gryg fought over and divided Deheubarth.',
     '里斯勋爵卒，其子格鲁菲德、马尔贡与里斯·格里格争夺并分裂德赫巴思。'),
    ('Battle of Peonnum', '佩奥纳姆之役', 'evt.battle', 658, 658, [(DUM, 'party', PH_), (WES, 'party', '')],
     'Cenwalh of Wessex defeated the Britons at Peonnum (perhaps Penselwood) and drove them "as far as the Parrett" (Anglo-Saxon Chronicle).',
     '威塞克斯之肯瓦尔赫于佩奥纳姆（或即彭塞尔伍德）击败布立吞人，驱之“至帕雷特河”（《盎格鲁-撒克逊编年史》）。'),
    ('Ine\'s war with Geraint', '伊内与杰兰特之战', 'evt.war', 710, 710, [(DUM, 'party', PH_), (WES, 'party', '')],
     'Ine of Wessex and Nothhelm of Sussex fought Geraint, king of the Britons (Anglo-Saxon Chronicle); the West Saxons advanced into Devon, with a fort at Taunton.',
     '威塞克斯之伊内与萨塞克斯之诺斯赫尔姆攻布立吞人之王杰兰特（《盎格鲁-撒克逊编年史》）；西撒克逊人推进至德文，筑汤顿要塞。'),
    ('Battle of Hingston Down', '亨斯顿丘之役', 'evt.battle', 838, 838, [(DUM, 'party', 'end'), (WES, 'party', '')],
     'Ecgberht of Wessex routed the Cornish and their Danish allies at Hingston Down, ending Cornish independence.',
     '威塞克斯之埃格伯特于亨斯顿丘击溃康沃尔人及其丹麦盟军，终结康沃尔之独立。'),
    ('Óengus I\'s conquest of Dál Riata', '厄恩古斯一世征服达尔里亚达', 'evt.invasion', 741, 741, [(PIC, 'party', '')],
     'Óengus son of Fergus "smote" Dál Riata (Annals of Ulster) after taking Dunadd (736).',
     '弗格斯之子厄恩古斯取敦纳德（736年）后“击溃”达尔里亚达（《阿尔斯特年代记》）。'),
    ('Viking victory over the men of Fortriu', '维京人大败福特留人', 'evt.battle', 839, 839, [(PIC, 'party', '')],
     'The heathens defeated the men of Fortriu, killing Eógan son of Óengus, his brother Bran and Áed son of Boanta of Dál Riata (Annals of Ulster).',
     '异教徒大败福特留人，杀厄恩古斯之子埃奥甘、其弟布兰与达尔里亚达之博安塔之子艾德（《阿尔斯特年代记》）。'),
    ('Kenneth MacAlpin\'s conquest of Pictland', '肯尼思·麦克阿尔平征服皮克特兰', 'evt.annexation', 843, 848, [(PIC, 'party', 'end'), (SCO, 'party', '')],
     'Kenneth son of Alpín took the kingship of the Picts (843), defeating the rival kings by c. 848; tradition (the Scottish king lists) calls it a conquest by the Scots.',
     '阿尔平之子肯尼思取得皮克特王位（843年），约848年前击败对立诸王；传统（苏格兰王表）称之为苏格兰人之征服。', {'certainty': 'disputed'}),
    ('Battle of Mynydd Hyddgen', '米尼斯海德根之役', 'evt.battle', 1401, 1401, [(OGL, 'party', 'start')],
     'Owain Glyndŵr\'s small force defeated a larger army of English and Flemish settlers from Pembrokeshire near Pumlumon.',
     '欧文·格林杜尔之小军于普姆卢蒙附近击败彭布罗克郡英格兰与佛兰德定居者之大军。'),
    ('Parliament of Machynlleth', '马汉莱斯议会', 'evt.congress', 1404, 1404, [(OGL, 'party', '')],
     'Owain Glyndŵr was crowned and held a parliament with four men from every commote, in the presence of envoys from France, Scotland and Castile.',
     '欧文·格林杜尔加冕，召开每康莫特四人之议会，法国、苏格兰与卡斯蒂利亚使节在场。'),
    ('Tripartite Indenture', '三方契约', 'evt.treaty', 1405, 1405, [(OGL, 'party', '')],
     'Owain Glyndŵr, Edmund Mortimer and Henry Percy agreed to divide England and Wales among them.',
     '欧文·格林杜尔、埃德蒙·莫蒂默与亨利·珀西约定三分英格兰与威尔士。', {'certainty': 'disputed'}),
    ('Fall of Harlech Castle', '哈勒克城堡陷落', 'evt.siege', 1408, 1409, [(OGL, 'party', 'end'), (ENG, 'party', '')],
     'Prince Henry\'s forces took Aberystwyth (1408) and Harlech (February 1409), capturing Owain\'s wife and family.',
     '亨利王子之军攻取阿伯里斯特威斯（1408年）与哈勒克（1409年2月），俘欧文之妻与家人。'),
    ('Submission of the Welsh lords to Llywelyn ap Gruffudd', '威尔士领主臣服卢埃林·阿普·格鲁菲兹', 'evt.treaty', 1258, 1258, [(FAD, 'party', 'end'), (GWY, 'party', '')],
     'The Welsh lords, Gruffudd ap Madog of northern Powys among them, swore fealty to Llywelyn ap Gruffudd, who took the title Prince of Wales.',
     '威尔士诸领主（包括北波伊斯之格鲁菲兹·阿普·马多格）宣誓效忠卢埃林·阿普·格鲁菲兹，后者自称威尔士亲王。', {'certainty': 'disputed'}),
    ('Llywelyn ap Gruffudd\'s conquest of Southern Powys', '卢埃林·阿普·格鲁菲兹征服南波伊斯', 'evt.invasion', 1257, 1257, [(WEN, 'party', 'end'), (GWY, 'party', '')],
     'Llywelyn ap Gruffudd drove Gruffudd ap Gwenwynwyn into exile in England and took Southern Powys.',
     '卢埃林·阿普·格鲁菲兹逐格鲁菲兹·阿普·格温温温流亡英格兰，取南波伊斯。')]
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    links = [(p, r or 'affected', m) for p, r, m in links]
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 8. administrations (W10): none — the lands passed straight between polities in the data
#   (Gwynedd 1081–1094 and Deheubarth 1093–1116 were Norman marches of the Kingdom of England, P00487; Gwent and Glywysing 1055–1063 Gruffudd
#    ap Llywelyn's, in Gwynedd's union; Wales 1409–1415 English)

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21, cloned 2026-11-20)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(GWY, 'Kingdom of Gwynedd', 'same', 'Q816814', 'Snapshots 540–1284 (5.7 to 23.3 thousand km²; 23.3 in 1056–1065 is Gruffudd ap Llywelyn\'s Wales); none 922–959 and 1094–1098 (date_check: ours c. 450–1081, 1094–1283)', '快照540—1284年（5.7至23.3千平方公里；1056—1065年之23.3为格鲁菲德·阿普·卢埃林之威尔士）；922—959年与1094—1098年无图（date_check：本库约为450—1081、1094—1283年）')
CW(GWY, '(Brythonic Kingdoms)', 'composite', 'Q849967', 'Composite of the British kingdoms, 439–1284; Powys, Gwent, Glywysing (Morgannwg), Deheubarth (Seisyllwg), Dumnonia, Powys Fadog and Powys Wenwynwyn are members too', '布立吞诸王国之合成实体，439—1284年；波伊斯、格温特、格利维辛（莫根努格）、德赫巴思（塞西尔威格）、杜姆诺尼亚、北波伊斯与南波伊斯亦为其成员')
CW(POW, 'Kingdom of Powys', 'same', 'Q769782', 'Snapshots 540–1168 (2.5 to 5.9 thousand km²); none 860–877, 900–910, 947–959 and 1040–1084, when Cliopatria gives Powys to Gwynedd or Deheubarth (D2 a: personal unions here)', '快照540—1168年（2.5至5.9千平方公里）；860—877、900—910、947—959与1040—1084年无图，Cliopatria将波伊斯归入格温内斯或德赫巴思（D2 a：本库作君合国）')
CW(GWE, 'Kingdom of Gwent', 'same', 'Q2594661', 'Snapshots 540–1055 (1.3 to 1.4 thousand km²; Gwent alone, Glywysing drawn as "Kingdom of Morgannwg") (date_check: ours c. 560–1055, 1063–1075)', '快照540—1055年（1.3至1.4千平方公里；仅格温特，格利维辛另绘为“莫根努格王国”）（date_check：本库约为560—1055、1063—1075年）')
CW(GLY, 'Kingdom of Morgannwg', 'same', 'Q13131807', 'Snapshots 540–1055 (1.5 thousand km²; 2.9 in 947–959 with Gwent) (date_check: ours c. 745–1055, 1063–1091; D1 a)', '快照540—1055年（1.5千平方公里；947—959年连同格温特为2.9）（date_check：本库约为745—1055、1063—1091年；D1 a）')
CW(DEH, 'Kingdom of Seisyllwg', 'part', 'Q2456191', 'Snapshots 878–959 (4.5 to 18.4 thousand km²): the 878–904 rows are Cadell ap Rhodri\'s Seisyllwg (X0987), the 905–959 rows Hywel Dda\'s Deheubarth; no polygon after 959', '快照878—959年（4.5至18.4千平方公里）：878—904年各行为卡德尔·阿普·罗德里之塞西尔威格（X0987），905—959年各行为海威尔·达之德赫巴思；959年后无图')
CW(DUM, 'Dumnonia', 'same', 'Q313136', 'Snapshots 602–709 (14.4 thousand km²) (date_check: ours c. 540–838)', '快照602—709年（14.4千平方公里）（date_check：本库约为540—838年）')
CW(DUM, 'Cornwall', 'part', 'Q23148', 'Snapshots 710–946 (4.5 thousand km²): the Cornish remnant of the kingdom; the years after 838 are under West Saxon lordship (D3 a)', '快照710—946年（4.5千平方公里）：本国之康沃尔残余；838年后属西撒克逊宗主（D3 a）')
CW(FAD, 'Kingdom of Powys Fadog', 'same', 'Q2564694', 'Snapshots 1169–1215 (1.3 thousand km²); none after 1215 (date_check: ours 1160–1258, D6 a)', '快照1169—1215年（1.3千平方公里）；1215年后无图（date_check：本库为1160—1258年，D6 a）')
CW(WEN, 'Kingdom of Powys Wenwynwyn', 'same', 'Q2670639', 'Snapshots 1169–1209 (3.1 thousand km²); none after 1209 (date_check: ours 1160–1208, 1210–1216, 1241–1257, D6 a)', '快照1169—1209年（3.1千平方公里）；1209年后无图（date_check：本库为1160—1208、1210—1216、1241—1257年，D6 a）')

# ------------------------------------------------------------------ 10. flags (§7c): none recorded (the dragon of Cadwaladr and the arms of the princes are later heraldry; the flag check lists each polity)

# ------------------------------------------------------------------ 11. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=WE, **kw))
X(name_en='Kingdom of Ceredigion and Seisyllwg', name_zh='锡尔迪金与塞西尔威格王国', start=450, end=920, start_precision='circa', end_precision='exact', outcome='i4', related_polity_id=DEH, source=W + ';' + TWL,
  reason_en=('Tested (S239 C019): Ceredigion\'s kings from Ceredig son of Cunedda to Clydog are known only from the genealogies and the Historia Brittonum\'s tale '
             'of Cunedda\'s sons; Seisyll (7th or 8th century), eponym of Seisyllwg, from the genealogies; the Annales Cambriae record only the deaths of Arthen '
             '"king of Ceredigion" (807) and of Gwgon (871/872), drowned. Two obituaries 64 years apart and no recorded war, treaty or succession do not meet I4 '
             '(v1.56 row for Britain: minor British kingdoms known only from genealogies or poetry). Seisyllwg under Rhodri Mawr\'s son Cadell (878–909) and his '
             'sons is the nominal start of Deheubarth (P00394); its Cliopatria snapshots of 878–904 are noted in the crosswalk.'),
  reason_zh=('经检验（S239 C019）：自库内达之子凯雷迪格至克莱多格之锡尔迪金诸王仅见于谱系与《不列颠人史》库内达诸子之传说；塞西尔威格之名祖塞西尔（7或8世纪）仅见于谱系；'
             '《坎布里亚年代记》仅载“锡尔迪金国王”阿森之卒（807年）与格温之溺亡（871/872年）。相隔64年之两条卒年记载，而无战争、条约或继承之记录，不合I4'
             '（v1.56不列颠一行：仅见于谱系或诗歌之小布立吞王国）。罗德里大王之子卡德尔（878—909年）及其诸子治下之塞西尔威格为德赫巴思（P00394）之名义起始；其878—904年Cliopatria快照记于对照表。'))
X(name_en='Kingdom of Brycheiniog', name_zh='布里赫尼奥格王国', start=500, end=944, start_precision='circa', end_precision='circa', outcome='i4', source=W,
  reason_en=('Tested (S239 C026): the kings from Brychan to Rhiwallon, the union with Dyfed under Cloten and the division under Rhain\'s sons are known from '
             'genealogies that the references call "vague" and "quite inconsistent with one another"; the only contemporary records are the killing of Ithel of Gwent '
             'by the men of Brycheiniog (848, no king named), Asser on King Elisedd ap Tewdwr, who sought Alfred\'s lordship (c. 885), Æthelflæd\'s destruction of a '
             'royal crannog at Llangorse (916) and Tewdwr ab Elisedd\'s attestations of Æthelstan\'s charters (c. 934). Two kings in about 50 years, with no '
             'recorded start, extent or end of the kingdom, do not meet I4 (v1.56 row for Britain); the Normans conquered the land in 1088–1095.'),
  reason_zh=('经检验（S239 C026）：自布里坎至里瓦隆诸王、克洛滕时与戴费德之联合及莱因诸子之分国，见于参考文献称为“模糊”且“彼此颇不一致”之谱系；同时代记载仅有布里赫尼奥格人杀格温特之伊塞尔'
             '（848年，未记王名）、阿瑟尔记求阿尔弗雷德庇护之埃利塞德·阿普·图德尔王（约885年）、埃塞尔弗莱德毁兰戈斯王家湖居（916年）及图德尔·阿布·埃利塞德署埃塞尔斯坦之特许状（约934年）。'
             '约50年间仅二王，而王国之起止与疆域皆无记载，不合I4（v1.56不列颠一行）；诺曼人于1088—1095年征服其地。'))
assert XR == ['X0987', 'X0988'], XR

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# No S grade. Anchors compared: Western Qin (rubric §5 no. 6, typical small state), Kamakura (no. 5); the Anglo-Saxon kingdoms of S241
# (Mercia, Wessex, Northumbria) and Strathclyde for the neighbourhood.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
SW = g('C', 'Kin-based society with bondmen; galanas (blood-price) law.', '以亲族为本之社会，有隶农；偿命金法。')
SP = g('C', 'Kin-based society with slaves; succession among kin groups.', '以亲族为本之社会，有奴隶；王位于亲族间传承。')
EP = g('D', 'Pastoral and subsistence farming; limited evidence.', '畜牧与自给农业；证据有限。')
EC = g('C', 'Cattle-based farming with little coinage.', '以牛为本之农业，铸币甚少。')
LE = g('D', 'Limited evidence; kings known from genealogies.', '证据有限；诸王见于谱系。')
RT = {}
RT[GWY] = [
    CC(EP, g('C', 'Tradition of driving out the Irish.', '驱逐爱尔兰人之传说。'), g('C', 'Gildas\'s Maelgwn; early saints.', '吉尔达斯所记马尔贡；早期圣徒。'), TC, LE, SW),
    CC(EP, g('B', 'Cadwallon killed Edwin and ravaged Northumbria (633).', '卡德瓦隆杀埃德温，蹂躏诺森布里亚（633年）。'), OC, TC, g('C', 'Kingship with an overlordship claim over the Britons.', '对布立吞人宣称宗主之王权。'), SW),
    CC(EP, g('C', 'Allied with Penda; withdrew before the Winwaed.', '与彭达结盟；温维德河之役前撤军。'), OC, TC, LE, SW),
    CC(EP, g('C', 'Defended against Mercian invasions.', '抵御麦西亚入侵。'), OC, TC, g('D', 'Civil war between Cynan and Hywel.', '基南与霍威尔之内战。'), SW),
    CC(EC, g('B', 'Rhodri Mawr defeated the Danes (856); held Powys.', '罗德里大王败丹麦人（856年）；兼领波伊斯。'), g('B', 'Historia Brittonum compiled at Merfyn\'s court.', '《不列颠人史》编成于梅尔芬宫廷。'), TC,
       g('C', 'Royal court with officers; kingdoms held by inheritance.', '设官之王廷；以继承兼领诸国。'), SW),
    CC(EC, g('B', 'Gruffudd ap Llywelyn ruled all Wales and raided England.', '格鲁菲德·阿普·卢埃林统治全威尔士并袭扰英格兰。'), OC, TC, g('D', 'Throne repeatedly seized by outsiders.', '王位屡为外人所夺。'), SW),
    CC(EC, g('B', 'Recovered Gwynedd; Owain held off Henry II (1165).', '收复格温内斯；欧文抵挡亨利二世（1165年）。'), g('B', 'Court poets (Gogynfeirdd); the Life of Gruffudd ap Cynan.', '宫廷诗人（古格因菲尔兹）；《格鲁菲德·阿普·基南传》。'), TC,
       g('C', 'Princely court; strife among Owain\'s sons.', '亲王宫廷；欧文诸子之争。'), SW),
    CC(g('C', 'Cattle, wool and princely dues; little coinage.', '牛、羊毛与诸侯赋役；铸币甚少。'), g('B', 'Hegemony over the Welsh princes; held off John.', '对威尔士诸侯之霸权；抵挡约翰王。'), g('B', 'Poets and the law books of Gwynedd.', '诗人与格温内斯法书。'), TC,
       g('B', 'Princely administration: seneschal, charters, commotes.', '亲王政务：总管、特许状、康莫特。'), SW),
    CC(g('C', 'Princely dues raised to pay 25,000 marks.', '加征诸侯赋役以付二万五千马克。'), g('B', 'Won the Welsh lords; defeated by Edward I.', '收服威尔士领主；为爱德华一世所败。'), g('B', 'The court poets; Welsh law codified.', '宫廷诗人；威尔士法编纂。'), TC,
       g('B', 'A principality recognised by treaty (1267).', '经条约承认之亲王国（1267年）。'), SW)]
RT[POW] = [
    CC(EP, g('C', 'Fought Mercia; lost at Chester (613).', '与麦西亚交战；败于切斯特（613年）。'), g('C', 'Taliesin\'s praise of Cynan Garwyn.', '塔列辛颂基南·加尔文。'), TC, LE, SW),
    CC(EP, g('C', 'Elisedd\'s wars on the English (Pillar of Eliseg).', '埃利塞德对英格兰人之战（埃利塞格石柱）。'), g('C', 'The Pillar of Eliseg inscription.', '埃利塞格石柱铭文。'), TC, LE, SW),
    CC(EP, OC, OC, TC, g('D', 'Held by the kings of Gwynedd or their kin.', '为格温内斯诸王或其亲族所领。'), SW),
    CC(EP, OC, OC, TC, g('D', 'Held with Deheubarth or Gwynedd by outside kings.', '由外来诸王与德赫巴思或格温内斯同领。'), SW),
    CC(EC, g('C', 'Revolt of 1094; Normans held off.', '1094年起义；抵挡诺曼人。'), g('C', 'Court poets of Madog ap Maredudd.', '马多格·阿普·马雷杜德之宫廷诗人。'), TC, g('C', 'Princes of one house; Henry I\'s interference.', '同一王室诸侯；亨利一世之干预。'), SW)]
RT[GWE] = [
    CC(EP, g('C', 'Tewdrig\'s victory over the Saxons (tradition).', '泰夫德里格胜撒克逊人（传说）。'), g('C', 'Llandaff church and the saints of the south-east.', '兰达夫教会与东南诸圣徒。'), TC, LE, SW),
    CC(EC, OC, g('C', 'Charters of land grants to Llandaff.', '赐地兰达夫之特许状。'), TC, g('C', 'Kings granting land by charter.', '诸王以特许状赐地。'), SW),
    CC(EP, g('D', 'Sought Alfred\'s protection against Mercia.', '求阿尔弗雷德庇护以抗麦西亚。'), OC, TC, g('D', 'Joint kings; little recorded.', '共治诸王；记载甚少。'), SW),
    CC(EC, g('D', 'Submitted to Æthelstan; raided by Cnut.', '臣服埃塞尔斯坦；遭克努特侵扰。'), OC, TC, g('C', 'Kings of one house, at times with Glywysing.', '同一王室诸王，时兼格利维辛。'), SW),
    CC(EP, g('D', 'Overrun by William FitzOsbern.', '为威廉·菲茨奥斯本所败。'), OC, TC, g('D', 'Shrinking kingship under Norman pressure.', '诺曼压力下之王权日蹙。'), SW)]
RT[DEH] = [
    CC(g('C', 'Hywel\'s penny struck at Chester.', '海威尔于切斯特铸便士。'), g('C', 'Peaceful reign; allied with Æthelstan.', '和平之治；与埃塞尔斯坦结盟。'), g('B', 'The laws of Hywel Dda.', '海威尔·达之法典。'), TC,
       g('B', 'Laws ascribed to Hywel; rule over most of Wales.', '托名海威尔之法；统治威尔士大部。'), SW),
    CC(EC, g('C', 'Maredudd took Gwynedd; paid Viking ransoms.', '马雷杜德取格温内斯；赎回维京俘虏。'), OC, TC, g('C', 'Joint rule of Hywel\'s sons.', '海威尔诸子共治。'), SW),
    CC(EC, OC, OC, TC, g('D', 'Throne repeatedly seized by outsiders.', '王位屡为外人所夺。'), SW),
    CC(EC, g('C', 'Won Mynydd Carn (1081); lost to the Normans.', '胜于米尼斯卡恩（1081年）；败于诺曼人。'), OC, TC, g('C', 'Native line restored; Norman marches advancing.', '本土王系复位；诺曼边区推进。'), SW),
    CC(EC, g('B', 'Crug Mawr; the Lord Rhys took Norman castles.', '克鲁格马尔之役；里斯勋爵夺诺曼城堡。'), g('B', 'The Cardigan eisteddfod (1176); Strata Florida.', '卡迪根诗歌大会（1176年）；斯特拉塔弗洛里达。'), TC,
       g('C', 'Lord Rhys as Justice of South Wales.', '里斯勋爵任南威尔士政法官。'), SW)]
RT[FAD] = [
    CC(EC, OC, g('C', 'Valle Crucis Abbey founded (1201).', '创建瓦莱克鲁西斯修道院（1201年）。'), TC, g('C', 'Princes of the Mathrafal line.', '马斯拉法尔一系诸侯。'), SW),
    CC(EC, g('D', 'Between Gwynedd and the English crown.', '处格温内斯与英格兰王室之间。'), OC, TC, g('C', 'One prince over the northern commotes.', '一诸侯统辖北部诸康莫特。'), SW)]
RT[WEN] = [
    CC(EC, g('C', 'Gwenwynwyn annexed Arwystli; besieged Painscastle.', '格温温温吞并阿威斯特利；围佩恩斯城堡。'), g('C', 'Owain Cyfeiliog\'s poetry; Strata Marcella.', '欧文·基菲利奥格之诗；斯特拉塔马塞拉。'), TC, g('C', 'Princes of the Mathrafal line.', '马斯拉法尔一系诸侯。'), SW),
    CC(EC, g('D', 'Driven out by Llywelyn ab Iorwerth.', '为大卢埃林所逐。'), OC, TC, g('D', 'Brief restoration by King John\'s favour.', '借约翰王之助短暂复位。'), SW),
    CC(EC, g('D', 'Henry III\'s ally; driven out (1257).', '亨利三世之盟友；被逐（1257年）。'), OC, TC, g('D', 'Prince restored by the English king.', '英格兰国王复立之诸侯。'), SW)]
RT[GLY] = [
    CC(EP, OC, g('C', 'Llandaff grants; the church of Llancarfan.', '兰达夫赐地；兰卡尔万教会。'), TC, LE, SW),
    CC(EC, g('D', 'Sought Alfred\'s protection against Mercia.', '求阿尔弗雷德庇护以抗麦西亚。'), g('C', 'The inscribed crosses of Llantwit Major.', '兰特威特梅杰之铭文十字架。'), TC, g('C', 'Kings over the cantrefs, often jointly.', '诸王分领诸坎特雷夫，常共治。'), SW),
    CC(EC, g('C', 'Its kings took Deheubarth twice.', '其王两度夺取德赫巴思。'), OC, TC, g('C', 'Morgan Hen\'s union; later divided rule.', '摩根·亨之联合；其后分治。'), SW),
    CC(EC, g('D', 'Caradog killed at Mynydd Carn; Normans conquered it.', '卡拉多格战死于米尼斯卡恩；诺曼人征服之。'), OC, TC, g('D', 'Short reigns under Norman pressure.', '诺曼压力下之短暂统治。'), SW)]
RT[DYF] = [
    CC(EP, OC, g('C', 'Ogham and Latin stones; St David\'s monastery.', '欧甘与拉丁铭石；圣戴维修道院。'), TC, LE, SW),
    CC(EP, g('D', 'Ravaged by Coenwulf (818); sought Alfred\'s protection.', '遭琴伍尔夫蹂躏（818年）；求阿尔弗雷德庇护。'), g('C', 'St Davids; Asser came from it.', '圣戴维兹；阿瑟尔出自此地。'), TC, g('C', 'Kings recorded in the annals.', '诸王见于年代记。'), SW)]
RT[DUM] = [
    CC(g('C', 'Tin trade with the Mediterranean (imported pottery).', '与地中海之锡贸易（输入陶器）。'), g('C', 'Held the Saxons east of Selwood for a century.', '一个世纪间阻撒克逊人于塞尔伍德以东。'), g('C', 'Celtic saints; inscribed stones; Tintagel.', '凯尔特圣徒；铭石；廷塔哲。'), TC, LE, SW),
    CC(EC, g('D', 'Lost the land east of the Parrett (658).', '失帕雷特河以东之地（658年）。'), g('C', 'Aldhelm\'s correspondence with Geraint.', '奥尔德海姆与杰兰特之通信。'), TC, g('D', 'Limited evidence; one king known.', '证据有限；仅知一王。'), SW),
    CC(EP, g('D', 'Won at Hehil (722); lost Devon and Hingston Down.', '胜于赫希尔（722年）；失德文并败于亨斯顿丘。'), OC, TC, g('D', 'Limited evidence; no king known.', '证据有限；无王可考。'), SW)]
RT[PIC] = [
    CC(EP, g('C', 'Wars with Dál Riata and the Orkneys.', '与达尔里亚达及奥克尼交战。'), g('C', 'Class I symbol stones; Columba\'s mission.', '第一类符号石；科伦巴传教。'), TC, g('C', 'Over-kings of Fortriu with subject kings.', '福特留霸主统辖附属诸王。'), SP),
    CC(EP, g('D', 'Southern Picts tributary to Northumbria.', '南皮克特人纳贡于诺森布里亚。'), OC, TC, g('C', 'Kings under Northumbrian overlordship.', '受诺森布里亚宗主之诸王。'), SP),
    CC(EC, g('A', 'Destroyed Ecgfrith\'s army at Nechtansmere (685).', '于内克坦斯米尔歼埃格弗里斯之军（685年）。'), g('B', 'Cross-slabs; Nechtan\'s churches and Easter reform.', '十字石板；内赫坦建堂与复活节改革。'), TC,
       g('C', 'Verturian hegemony over the Pictish kingdoms.', '福特留对皮克特诸国之霸权。'), SP),
    CC(EC, g('A', 'Óengus conquered Dál Riata; fought Strathclyde and Northumbria.', '厄恩古斯征服达尔里亚达；与斯特拉斯克莱德及诺森布里亚交战。'), g('B', 'Pictish sculpture; St Andrews founded.', '皮克特雕刻；创建圣安德鲁斯。'), TC,
       g('B', 'Overlordship of Pictland and Dál Riata.', '统辖皮克特兰与达尔里亚达之宗主权。'), SP),
    CC(EC, g('C', 'Ruled Dál Riata; crushed by the Vikings (839).', '统治达尔里亚达；为维京人所破（839年）。'), g('B', 'Dupplin Cross; St Andrews Sarcophagus.', '达普林十字；圣安德鲁斯石棺。'), TC,
       g('C', 'One house over Picts and Gaels; disputed succession.', '一族统辖皮克特人与盖尔人；继承有争议。'), SP)]
RT[OGL] = [CC(g('D', 'War economy; English blockade and devastation.', '战争经济；英格兰封锁与破坏。'), g('B', 'Took most of Wales and its castles; lost them by 1409.', '取威尔士大部及其城堡；1409年前尽失。'),
              g('C', 'Plans for two universities and a Welsh church.', '筹建两所大学与威尔士教会。'), TC, g('C', 'Parliaments, chancellor, French alliance.', '议会、大法官、法国同盟。'), SW)]
RSRC = {GWY: W + ';' + TWL + ';' + BWL, POW: W, GWE: W, DEH: W + ';' + TWL, FAD: W, WEN: W, GLY: W, DYF: W, DUM: W + ';' + OCD,
        PIC: W + ';' + TSC + ';' + BPI, OGL: W + ';' + BGL}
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

# ------------------------------------------------------------------ 13. vocabulary left unused (V12), nominal years asserted (standards v1.44, V46)
used_places = {r['value_id'] for r in d.t['polity_attributes'] if r['attribute'] == 'capital'} | {r.get('place_id', '') for r in d.t['events']}
for pl_ in ('place.castell_dinas_bran', 'place.wroxeter'):
    if pl_ not in used_places:
        d.delete_term('places', pl_, reason='unused after the legacy capital rows of Powys and Powys Fadog were replaced (S242)', source=W)
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('phases:', {p: PH.get(p) for p in ALL_LEG})
print('adds:', ADDS, 'records:', XR, 'unions:', UN)
