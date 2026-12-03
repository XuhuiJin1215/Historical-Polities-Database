"""S241 — S3-G10-B2: Anglo-Saxon and Danish England to 1066 and the Brittonic north (standards v1.56). Re-phases Kent (P00217),
Sussex (P00223), Wessex–England (P00235), Essex (P00236), Mercia (P00237), Northumbria (P00242), East Anglia (P00259), the Kingdom
of York (P01426), Danish East Anglia (P01427) and Anglo-Danish England (P01428); checks every legacy ruler row against the enwiki
lists and the Tacitus Historical Atlas; adds Deira (D1 a); records the tests that fail (Lindsey, Rheged, Elmet, Bamburgh); dated
attributes, per-phase measures, events, crosswalk and ratings.
PROPOSED 2026-11-20 (S241). Report notes/sessions/2026-11-20-S241-G10-B2.md. Template: changes/S240_G10_B1.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Deira (S239 C036): 'a' added for c. 560–604 (Ælla and Æthelric), ended by Æthelfrith's conquest; the later Deiran kings (Osric,
     Oswine, Œthelwald, 633–655) are kings in a divided Northumbria (P00242), as the Merovingian partitions are phases of Francia |
     'b' two kingdoms until 654/655: Deira added c. 560–655 with the Bernician and Deiran kings of the unions in both lists.
  D2 Ricsige, Ecgberht II and the rulers of Bamburgh (S239 C049): 'a' recorded (i1): Northumbria (P00242) ends 867 as now |
     'b' a second span of Northumbria 872–927 (Ricsige to Ealdred's submission at Eamont).
  D3 Rheged and Elmet (S239 C025, C033): 'a' both recorded (i4) | 'b' both added, tier B.
  D4 Sussex and Essex reduced to ealdormanries: 'a' Sussex ends 772 (nominal end 791), Essex 812 (nominal end 825), when their
     rulers appear as duces of the Mercian king | 'b' the legacy ends (791, 825).
  D5 Kent's second span (Eadberht Præn): 'a' a span 796–798 after Offa's direct rule (785–796) | 'b' Kent ends 785.
  D6 Mercia's end: 'a' 874 (Burgred's flight; nominal end 918) — Ceolwulf II was set up by the Danes and the Lords of the Mercians
     held under Alfred's and Edward's lordship | 'b' 918 kept (Ælfwynn deposed).

Run from the repo root:  python changes/S241_G10_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S241')
DATE = '2026-11-20'
W = 'enwiki'
WE = 'reg.west_europe'
CLIO = 'cliopatria'
KEN, SUS, WES, ESS, MER, NOR, EAN, YOR, DEA, ADK = ('P00217', 'P00223', 'P00235', 'P00236', 'P00237', 'P00242', 'P00259', 'P01426',
                                                   'P01427', 'P01428')
DEN, ENG = 'P00409', 'P00487'
TAG = ('S3-G10-B2 (S241): ', 'S3-G10-B2（S241）：')

# ------------------------------------------------------------------ sources
TSX, TWX, TMC, TNB, TEA, TEN = ('tacitus_anglo_saxons', 'tacitus_wessex', 'tacitus_mercia', 'tacitus_northumbria', 'tacitus_east_anglia',
                                'tacitus_england')
BNB = 'britannica_northumbria'
for args in [
        (TSX, 'Ö. Martinsson, Tacitus Historical Atlas, "Anglo-Saxon Kings" (tacitus.nu; read with the web fetch tool, S241)',
         'https://tacitus.nu/historical-atlas/regents/british/saxons.htm', DATE,
         'The kings of Kent (Hengest 455 to Ealhmund; Offa\'s direct rule 785–796; Eadbert Praen 796–798; the Mercian and West Saxon sub-kings), Sussex (Ælle 477; the ealdormen of c. 772; part of Mercia from 771) and Essex (Sæberht 604 to Sigered, ealdorman 812–825).'),
        (TWX, 'Ö. Martinsson, Tacitus Historical Atlas, "Regents of Wessex" (tacitus.nu; read with the web fetch tool, S241)',
         'https://www.tacitus.nu/historical-atlas/regents/british/wessex.htm', DATE,
         'The kings of Wessex from Cerdic (519) to Edward the Elder, with Penda 645–648, Seaxburh 672–674 and Cenfus 674.'),
        (TMC, 'Ö. Martinsson, Tacitus Historical Atlas, "Regents of Mercia" (tacitus.nu; read with the web fetch tool, S241)',
         'https://www.tacitus.nu/historical-atlas/regents/british/mercia.htm', DATE,
         'The kings of Mercia from Creoda; "occupied by Northumbria" 655–658 and "by Wessex" 828–830; Ceolwulf II a "Viking sub-king" 874–c. 881; the remainder of Mercia a vassal state of Wessex (Æthelred II, Æthelflæd, Ælfwynn).'),
        (TNB, 'Ö. Martinsson, Tacitus Historical Atlas, "Regents of Northumbria" (tacitus.nu; read with the web fetch tool, S241)',
         'https://www.tacitus.nu/historical-atlas/regents/british/northumbria.htm', DATE,
         'Bernicia, Deira (Ælle 559–589, Æthelric 589–604; Osric, Oswine, Æthelwald), Northumbria to 867, Ecgberht I, Ricsige and Ecgberht II as sub-kings to the Vikings, the kings of York (876–954) and the earls of Bamburgh.'),
        (TEA, 'Ö. Martinsson, Tacitus Historical Atlas, "Regents of East Anglia" (tacitus.nu; read with the web fetch tool, S241)',
         'https://www.tacitus.nu/historical-atlas/regents/british/eastanglia.htm', DATE,
         'The Wuffing kings, the Mercian kings 794–826, the East Anglian kings from 827 and the Viking kings (Guthrum, Eohric) to 918.'),
        (TEN, 'Ö. Martinsson, Tacitus Historical Atlas, "Kings of England" (tacitus.nu; read with the web fetch tool, S241)',
         'https://tacitus.nu/historical-atlas/regents/british/england.htm', DATE,
         'The kings of England 802–1066: the House of Wessex, Sven Forkbeard 1013–1014, Edmund Ironside 1016, Canute, Harold Harefoot, Hardicanute, Edward the Confessor and Harold II.'),
        (BNB, 'Encyclopaedia Britannica, "Northumbria" (read through a search extract, S241)', 'https://www.britannica.com/place/Northumbria', DATE,
         'Search extract: Northumbria\'s most significant contribution was made in the late 7th and the 8th century, in the religious, artistic and intellectual achievements of what has often been called a golden age; the Lindisfarne Gospels epitomise its writing and illumination, and the Bewcastle and Ruthwell crosses its sculpture.')]:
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
    gap = en.startswith('After a gap')                    # V6: a note after a gap opens with the gap (no session tag)
    d.set_span(pid, no, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=('' if gap else TAG[0]) + en,
               note_zh=('' if gap else TAG[1]) + zh, **kw)

# ------------------------------------------------------------------ 0. vocabulary (coordinates, QIDs and zh titles from the English Wikipedia API, 2026-11-20)
for pl, lat, lon, qid in [('place.bamburgh', '55.604', '-1.722', 'Q805983'), ('place.cantwareburh', '51.28', '1.08', 'Q29303'),
                          ('place.eoforwic', '53.96', '-1.08', 'Q42462'), ('place.selsey', '50.735', '-0.7898', 'Q2439624'),
                          ('place.tamworth', '52.6339', '-1.695', 'Q704864')]:
    d.set_term('places', pl, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S241)')
for tid, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.rendlesham', 'Rendlesham', '伦德尔沙姆', 'Rendlesham', '伦德尔沙姆', 'GBR', '52.13', '1.4136', 'Q2402451',
         'Royal vill of the East Angles named by Bede (HE 3.22), near Sutton Hoo', '比德所记东盎格利亚人之王室庄园（《英吉利教会史》3.22），近萨顿胡'),
        ('place.thetford', 'Thetford', '塞特福德', 'Thetford', '塞特福德', 'GBR', '52.41', '0.74', 'Q237250',
         'Winter camp of the Great Heathen Army (869–870) and later the chief town of Danish East Anglia', '异教徒大军之冬营（869—870年），后为丹麦东盎格利亚之主要城镇')]:
    d.add_term('places', id=tid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, note_en=nen, note_zh=nzh, source=W)
KING, QUEEN, EALD, REGT = 'title.king', 'title.queen', 'title.ealdorman', 'title.regent'

# ------------------------------------------------------------------ 1. polity fields and spans (QIDs and titles from the English Wikipedia API, 2026-11-20)
for pid, art, qid in [(KEN, 'Kingdom of Kent', 'Q328818'), (SUS, 'Kingdom of Sussex', 'Q676184'), (ESS, 'Kingdom of Essex', 'Q110888'),
                      (WES, 'Wessex', 'Q105313'), (MER, 'Mercia', 'Q105092'), (NOR, 'Northumbria', 'Q107299'),
                      (EAN, 'Kingdom of East Anglia', 'Q837998'), (YOR, 'Scandinavian York', 'Q889970')]:
    d.set_polity(pid, source=W, enwiki=art, wikidata=qid)
d.set_polity(ESS, source=W, founder_en='Sæberht', founder_zh='萨伯尔赫特')
d.set_polity(MER, source=W, founder_en='Cearl', founder_zh='凯尔')
d.set_polity(EAN, source=W, founder_en='Rædwald', founder_zh='雷德瓦尔德')
d.set_polity(SUS, source=W + ';' + TSX, evidence_tier='B')

# Kent (D5 a)
ST(KEN, 1, (
    'Kingdom of Kent from Hengest, who by the Anglo-Saxon Chronicle took the kingdom after the battle of Aylesford (455) and was '
    'followed by his son Oisc (488), eponym of the Oiscingas; the start rests on a narrative tradition (Bede, the Chronicle) whose '
    'founder the references treat as possibly historical (S49 case note 1), hence circa and disputed. Æthelberht I (c. 590–616) '
    'received Augustine (597) and issued the first English law code. Kings shared the kingdom from Wihtred\'s death (725) and stood '
    'under Mercian overlordship from c. 764; after Otford (776) they held it until Offa took it into his own hands. Ends 785: Offa '
    'ruled Kent directly (Ealhmund, fl. 784, is the last native king before the revolt of 796). Evidence tier A (I4 v1.24): first '
    'contemporary record c. 589 (Gregory of Tours on Bertha\'s marriage to the son of a king in Kent), before the midpoint (c. 621).'), (
    '肯特王国自亨吉斯特起：据《盎格鲁-撒克逊编年史》，其于艾尔斯福德之役（455年）后得国，其子奥伊斯克（488年）继之，为奥伊斯金加家族之名祖；起始依据叙事传统（比德、编年史），'
    '参考文献视始祖或为史实（S49案例第1条），故作约数且有争议。埃塞尔贝特一世（约590—616年）接待奥古斯丁（597年），颁布最早之英格兰法典。威特雷德卒（725年）后诸王分治王国，'
    '约764年起受麦西亚宗主；奥特福德之役（776年）后诸王复自主，至奥法亲政止。止于785年：奥法直接统治肯特（伊阿尔蒙德，784年在位，为796年起事前最后之本土国王）。'
    '证据等级A（I4 v1.24）：最早同时代记载约为589年（图尔的格雷戈里记贝尔塔嫁肯特某王之子），早于中点（约621年）。'), W + ';' + TSX, cert='disputed', sp='circa')
d.add_span(KEN, start=796, end=798, start_precision='exact', end_precision='exact', certainty='probable', source=W + ';' + TSX,
           phase={'name_en': 'Eadberht Præn', 'name_zh': '伊德贝尔赫特·普伦'},
           note_en=('After a gap (785–796: Offa of Mercia\'s direct rule of Kent), D5 a: at Offa\'s death the Kentish men took Eadberht, '
                    '"who by another name was called Præn", as king; he had been in exile in Francia under Charlemagne\'s protection, and '
                    'his coins read EADBEARHT REX. The kingship of Kent returned under the same title within 25 years (§3.3; the royal '
                    'line of Kent is not known to have been his, as for Eadwald of East Anglia in 796, P00259). Ends 798: Coenwulf of '
                    'Mercia, with the pope\'s approval, ravaged Kent, captured Eadberht and set his brother Cuthred over it.'),
           note_zh=('经中断（785—796年：麦西亚国王奥法直接统治肯特）后，D5 a：奥法卒，肯特人立“又名普伦”之伊德贝尔赫特为王；其曾流亡法兰克，受查理曼庇护，钱文作EADBEARHT REX。'
                    '肯特王位于25年内以同一称号恢复（§3.3；其是否出自肯特王室不明，同796年东盎格利亚之埃德瓦尔德，P00259）。止于798年：麦西亚国王琴伍尔夫经教宗准许蹂躏肯特，'
                    '俘伊德贝尔赫特，以其弟库斯雷德领之。'))

# Sussex (D4 a; the West Saxon conquest of 686 a gap)
ST(SUS, 1, (
    'Kingdom of Sussex from Ælle, who landed in 477 by the Anglo-Saxon Chronicle and is named by Bede as the first to hold imperium '
    'over the southern English; historians are divided whether he existed (S49 case note 1: narrative tradition, circa and disputed). '
    'No South Saxon king is recorded from after 491 until Æthelwealh (fl. c. 660), baptised in Mercia; Wilfrid converted the kingdom '
    'from 681. Cædwalla of Wessex killed Æthelwealh (c. 685); the ealdormen Berthun and Andhun drove him out, but he returned, killed '
    'Berthun and "reduced the province to a worse slavery" (Bede, HE 4.15), and Ine continued the oppression. Evidence tier B (I4 '
    'v1.24): first contemporary record c. 715 (Stephen of Ripon\'s Life of Wilfrid, on Æthelwealh), in the second half; the earlier '
    'kingdom is known from the Chronicle (compiled c. 890) and Bede.'), (
    '萨塞克斯王国自埃尔起：据《盎格鲁-撒克逊编年史》其于477年登陆，比德称其为首位统领南方英格兰人之霸主；其存在与否史家有分歧（S49案例第1条：叙事传统，作约数且有争议）。'
    '491年后至埃塞尔韦阿尔赫（约660年在位，于麦西亚受洗）无可考之南撒克逊国王；威尔弗里德自681年起使其国皈依。威塞克斯之卡德瓦拉杀埃塞尔韦阿尔赫（约685年）；'
    '贝尔苏恩与安德胡恩二郡长逐之，然其复归，杀贝尔苏恩，“使该省陷于更深之奴役”（比德《英吉利教会史》4.15），伊内继续压迫。证据等级B（I4 v1.24）：最早同时代记载约为715年'
    '（里彭的斯蒂芬《威尔弗里德传》记埃塞尔韦阿尔赫），在后半段；此前之王国见于编年史（约890年编成）与比德。'), W + ';' + TSX, cert='disputed', sp='circa')
d.set_span(SUS, 1, end=772, end_precision='exact', source=W + ';' + TSX)
d.add_gap(SUS, last_year=686, resume_year=692, source=W + ';' + TSX, reason_en='West Saxon direct rule after Cædwalla\'s conquest (686).',
          note_en=('After a gap (686–692: Cædwalla\'s and Ine\'s direct rule of Sussex), Nothhelm (Nunna), a kinsman of Ine, appears as king of '
                   'the South Saxons in his own charters (692, granting land to his sister); the kingship returned under the same title within 25 '
                   'years, and the descent of the South Saxon kings is unknown throughout, so the references treat the kingdom as one (§3.3). Kings '
                   'ruled jointly (Nothhelm with Watt and Æthelstan; Osmund, Oslac, Ælfwald and Ealdwulf in the 760s). D4 a: ends 772, when Offa '
                   'of Mercia, having subdued the Hæstingas (771), took Sussex: in his charter of 772 (S 108) Osmund, Oslac, Ælfwald and Oswald '
                   'witness as duces, and Ealdwulf styles himself dux Suthsaxonum under Offa\'s confirmation. Nominal end: 791 (Ealdwulf, last '
                   'attested as dux). Annexed by Wessex by 827.'),
          note_zh=('经中断（686—692年：卡德瓦拉与伊内直接统治萨塞克斯）后，伊内之亲族诺斯赫尔姆（努纳）于其本人特许状中称南撒克逊国王（692年，赐地予其妹）；王位于25年内以同一称号恢复，'
                   '南撒克逊诸王世系始终不明，故参考文献视为同一王国（§3.3）。诸王共治（诺斯赫尔姆与瓦特、埃塞尔斯坦；760年代奥斯穆恩德、奥斯拉克、埃尔夫瓦尔德与伊阿尔德乌尔夫）。'
                   'D4 a：止于772年：麦西亚国王奥法平黑斯廷斯人（771年）后取萨塞克斯：其772年特许状（S 108）中奥斯穆恩德、奥斯拉克、埃尔夫瓦尔德与奥斯瓦尔德皆以公爵身份署名，'
                   '伊阿尔德乌尔夫经奥法确认自称南撒克逊公爵。名义终止：791年（伊阿尔德乌尔夫，最后见于记载之公爵）。827年前并入威塞克斯。'))

# Essex (D4 a)
ST(ESS, 1, (
    'Kingdom of Essex from Sæberht (c. 604), the first king tied to a dated event: Mellitus became bishop of the East Saxons in London '
    'under him (Bede, HE 2.3). Traditional (nominal) start: 527 (Æscwine and his son Sledd, husband of Æthelberht\'s sister Ricula, known '
    'only from the East Saxon genealogy; S49 case note 2). Sæberht\'s sons returned to paganism (616) and fell against the West Saxons; '
    'Cedd reconverted the kingdom under Sigeberht the Good (653). Kings ruled jointly, under Kentish, Mercian and East Anglian overlords. '
    'D4 a: ends 812, when Sigered, rex in 798–811, appears as subregulus (811) and then dux (812) in the charters of Coenwulf of Mercia. '
    'Nominal end: 825 (Sigered, dux, ceded Essex to Ecgberht of Wessex after Ellendun). Evidence tier A (I4 v1.24): first contemporary '
    'record c. 604 (Gregory the Great\'s mission; Bede quotes the papal letters on London), at the start.'), (
    '埃塞克斯王国自萨伯尔赫特（约604年）起，为首位可系于确年之国王：其时梅利图斯于伦敦任东撒克逊主教（比德《英吉利教会史》2.3）。传统（名义）起始：527年（埃斯克温及其子斯莱德，'
    '斯莱德娶埃塞尔贝特之妹里库拉，仅见于东撒克逊王室谱系；S49案例第2条）。萨伯尔赫特诸子复归多神教（616年），战死于西撒克逊人之手；塞德于善者西格伯尔赫特时使其国再度皈依（653年）。'
    '诸王共治，先后受肯特、麦西亚与东盎格利亚宗主。D4 a：止于812年：798—811年称国王之西格雷德，于麦西亚国王琴伍尔夫之特许状中先称副王（811年）后称公爵（812年）。'
    '名义终止：825年（公爵西格雷德于埃伦敦之战后将埃塞克斯让予威塞克斯之埃格伯特）。证据等级A（I4 v1.24）：最早同时代记载约为604年（大格雷戈里之传教；比德引教宗书信论伦敦），即在开端。'),
    W + ';' + TSX, end=812, sp='circa')

# Wessex and England (gap 645–648)
ST(WES, 1, (
    'Kingdom of Wessex (the Gewisse) from Cerdic, who by the Anglo-Saxon Chronicle landed in 495 and took the kingdom in 519; his dates '
    'are disputed (Dumville\'s revision puts his reign in 538–554) and he may have had a British name (S49 case note 1: circa and '
    'disputed). Ceawlin won at Dyrham (577) and Cynegils was baptised in 635. Ends 645: Penda of Mercia drove out Cenwalh. Evidence '
    'tier A (I4 v1.24): first contemporary record c. 694 (the laws of Ine), before the midpoint (c. 780).'), (
    '威塞克斯王国（格维塞人）自彻迪克起：据《盎格鲁-撒克逊编年史》其于495年登陆、519年得国；其年代有争议（杜姆维尔修订为538—554年），名或出自布立吞语（S49案例第1条：作约数且有争议）。'
    '凯武林胜于戴勒姆（577年），辛内吉尔斯于635年受洗。止于645年：麦西亚之彭达逐肯瓦尔赫。证据等级A（I4 v1.24）：最早同时代记载约为694年（伊内法典），早于中点（约780年）。'),
    W + ';' + TWX + ';' + TEN, cert='disputed', sp='circa')
d.add_gap(WES, last_year=645, resume_year=648, source=W + ';' + TWX, reason_en='Penda of Mercia expelled Cenwalh (645); Cenwalh in exile in East Anglia.',
          note_en=('After a gap (645–648: Penda of Mercia expelled Cenwalh, who spent three years in exile with Anna of East Anglia; Bede, HE 3.7; '
                   'the Tacitus Historical Atlas lists Penda as ruler of Wessex), Cenwalh returned to his kingdom (648) and granted land near Ashdown '
                   'to his kinsman Cuthred: the same king and house (§3.3). Seaxburh ruled after him (672–674), the only queen regnant of the '
                   'Anglo-Saxon kingdoms. Alfred and Edward the Elder were kings of the Anglo-Saxons (from c. 886); Æthelstan took York (927) and '
                   'the title king of the English: one kingdom (§3.2, v1.7). Sweyn Forkbeard\'s conquest (December 1013 – February 1014) lasted '
                   'under a year and is not a gap (§3.3a). Ends 1016: Edmund Ironside died (30 November) and Cnut took the whole kingdom (P01428).'),
          note_zh=('经中断（645—648年：麦西亚之彭达逐肯瓦尔赫，后者流亡东盎格利亚安纳处三年；比德《英吉利教会史》3.7；塔西佗历史地图集列彭达为威塞克斯统治者）后，肯瓦尔赫复国（648年），'
                   '赐阿什当附近之地予其亲族库斯雷德：同一国王与王室（§3.3）。其后萨克斯伯尔赫执政（672—674年），为盎格鲁-撒克逊诸国唯一之女王。阿尔弗雷德与长者爱德华称盎格鲁-撒克逊人之王'
                   '（约886年起）；埃塞尔斯坦取约克（927年）并称英格兰人之王：同一王国（§3.2、v1.7）。斯韦恩·叉须之征服（1013年12月—1014年2月）不足一年，不构成中断（§3.3a）。'
                   '止于1016年：铁臂埃德蒙卒（11月30日），克努特据有全国（P01428）。'))
ST(WES, 3, (
    'After a gap (1016–1042: Danish rule: Cnut and his sons, P01428), Edward the Confessor, son of Æthelred II, was chosen king (June '
    '1042) and crowned at Winchester (1043): the House of Wessex returned under the same title and law within 25 years (§3.3). Ends 1066: '
    'Harold Godwinson, chosen by the witan, was killed at Hastings (14 October) and William of Normandy was crowned (P00487).'), (
    '经中断（1016—1042年：丹麦统治：克努特及其诸子，P01428）后，埃塞尔雷德二世之子忏悔者爱德华被推为王（1042年6月），于温切斯特加冕（1043年）：威塞克斯王室于25年内以同一称号与法律复辟（§3.3）。'
    '止于1066年：贤人会议所推之哈罗德·戈德温森战死于黑斯廷斯（10月14日），诺曼底之威廉加冕（P00487）。'), W + ';' + TEN)

# Mercia (D6 a; span 1 ends with Penda's death in 655)
ST(MER, 1, (
    'Kingdom of Mercia from Cearl, the first king named by Bede (early 7th century; the kingdom existed by the end of the 6th). '
    'Traditional (nominal) start: 527 (Icel; Icel, Cnebba, Cynewald, Creoda and Pybba are known from the royal genealogy, and Creoda\'s '
    'dates are later conjecture; S49 case note 2). Penda (c. 626–655), the last pagan king, killed Edwin (633), Oswald (642) and Anna of '
    'East Anglia. Ends 655: Penda fell at the Winwaed (15 November) and Oswiu of Northumbria took Mercia, giving its south to Penda\'s '
    'son Peada as a client king (656). Evidence tier A (I4 v1.24): first contemporary record c. 670s (the charters of Wulfhere and '
    'Æthelred), before the midpoint (c. 740).'), (
    '麦西亚王国自比德所载首位国王凯尔（7世纪初；王国于6世纪末已存在）起。传统（名义）起始：527年（伊切尔；伊切尔、克内巴、辛内瓦尔德、克雷奥达与皮巴见于王室谱系，克雷奥达之年代为后世推测；S49案例第2条）。'
    '末代异教国王彭达（约626—655年）先后杀埃德温（633年）、奥斯瓦尔德（642年）与东盎格利亚之安纳。止于655年：彭达战死于温维德河（11月15日），诺森布里亚之奥斯维乌取麦西亚，'
    '以其南部予彭达之子皮亚达为附庸王（656年）。证据等级A（I4 v1.24）：最早同时代记载约为670年代（伍尔夫希尔与埃塞尔雷德之特许状），早于中点（约740年）。'), W + ';' + TMC, cert='disputed', sp='circa', end=655)
ST(MER, 2, (
    'After a gap (655–658: Oswiu of Northumbria\'s direct rule), the Mercian nobles Immin, Eafa and Eadberht raised Penda\'s son Wulfhere '
    'and drove out the Northumbrians (Bede, HE 3.24). Under Æthelbald and Offa Mercia held the overlordship of the southern English; '
    'Ecgberht of Wessex took the kingdom for about a year (829–830), too short for a gap (§3.3a). D6 a: ends 874, when the Great Heathen '
    'Army wintered at Repton and drove Burgred out to Rome; the Danes gave the kingdom to Ceolwulf II, "a foolish king\'s thegn", on '
    'oath and hostages, and took its eastern half in 877 (I2 T3: installed by the patron). Western Mercia passed by 883 under '
    'Æthelred, Lord of the Mercians, who accepted Alfred\'s lordship and is called ealdorman in West Saxon sources (V3); his widow '
    'Æthelflæd (911–918) campaigned with her brother Edward the Elder. Nominal end: 918 (Edward deposed her daughter Ælfwynn).'), (
    '经中断（655—658年：诺森布里亚之奥斯维乌直接统治）后，麦西亚贵族伊明、伊阿法与伊德贝尔赫特拥立彭达之子伍尔夫希尔，逐诺森布里亚人（比德《英吉利教会史》3.24）。'
    '埃塞尔鲍尔德与奥法时麦西亚为南方英格兰诸国之宗主；威塞克斯之埃格伯特据其国约一年（829—830年），不足以构成中断（§3.3a）。D6 a：止于874年：异教徒大军冬驻雷普顿，逐伯格雷德往罗马；'
    '丹麦人以誓言与人质为条件将王国予“愚笨之王室侍从”琴伍尔夫二世，877年取其东半（I2 T3：宗主所立）。麦西亚西部至883年归麦西亚领主埃塞尔雷德，其奉阿尔弗雷德为主，西撒克逊史料称之为郡长（V3）；'
    '其遗孀埃塞尔弗拉德（911—918年）与其弟长者爱德华协同作战。名义终止：918年（爱德华废其女埃尔夫温）。'), W + ';' + TMC, end=874)

# Northumbria (D1 a, D2 a)
ST(NOR, 1, (
    'Bernicia from Ida (547, Bede), ruled from Bamburgh. Æthelfrith, king from c. 593, conquered Deira (c. 604; P02072, D1 a) and drove '
    'out Edwin of the Deiran house, who in turn killed him on the Idle (616) and ruled both: from 604 one kingdom of the Northumbrians '
    'under kings of either house (§3.2). After Hatfield Chase (633) Deira had its own kings again at times (Osric 633–634, Oswine 644–651, '
    'Œthelwald 651–655), as the Merovingian partitions of Francia (S12); Oswiu reunited the kingdom after the Winwaed (655). Ends 867: '
    'the Great Heathen Army took York (November 866) and killed Osberht and Ælla there (21 March 867); Ecgberht I was set up by the Danes, '
    'and Ricsige, Ecgberht II and the rulers of Bamburgh in the north are recorded (D2 a). Evidence tier A (I4 v1.24): first contemporary '
    'record c. 700 (the anonymous Life of Cuthbert and Adomnán\'s Life of Columba on Oswald), before the midpoint (c. 707).'), (
    '伯尼西亚自伊达（547年，比德）起，治于班堡。约593年即位之埃塞尔弗里思征服德伊勒（约604年；P02072，D1 a），逐德伊勒王室之埃德温；埃德温后于艾德尔河杀之（616年）并兼领二国：'
    '自604年起为诺森布里亚人之同一王国，二王室之王相继（§3.2）。哈特菲尔德之役（633年）后德伊勒时有本国之王（奥斯里克633—634年、奥斯温644—651年、埃塞尔瓦尔德651—655年），'
    '同法兰克之墨洛温分国（S12）；温维德河之役（655年）后奥斯维乌重新统一。止于867年：异教徒大军取约克（866年11月），于该地杀奥斯伯特与埃拉（867年3月21日）；埃格伯特一世为丹麦人所立，'
    '北方之里克西格、埃格伯特二世与班堡统治者另行记录（D2 a）。证据等级A（I4 v1.24）：最早同时代记载约为700年（佚名《卡斯伯特传》与阿多姆南《科伦巴传》记奥斯瓦尔德），早于中点（约707年）。'),
    W + ';' + TNB, cert='disputed', sp='circa')

# East Anglia
ST(EAN, 1, (
    'Kingdom of East Anglia from Rædwald (c. 599), the first king known to have ruled; Bede names him as the fourth to hold imperium, '
    'and the Sutton Hoo ship burial is usually taken as his. Traditional (nominal) start: 571 (Wuffa; Wehha, Wuffa and Tytila are named '
    'by Bede and the Historia Brittonum only as Rædwald\'s ancestors, and their dates are 13th-century guesses; S49 case note 2). Ends 794: '
    'Offa of Mercia had Æthelberht II beheaded and ruled East Anglia directly. Evidence tier A (I4 v1.24): first contemporary record c. 650 '
    '(the Life of St Fursey on Sigeberht and Anna), before the midpoint (c. 734).'), (
    '东盎格利亚王国自首位确知在位之雷德瓦尔德（约599年）起；比德称其为第四位统领霸权者，萨顿胡船葬一般被视为其墓。传统（名义）起始：571年（吴法；韦哈、吴法与提蒂拉仅见于比德与《不列颠人史》所记雷德瓦尔德之先祖，'
    '其年代为13世纪之推测；S49案例第2条）。止于794年：麦西亚之奥法斩埃塞尔伯尔赫特二世，直接统治东盎格利亚。证据等级A（I4 v1.24）：最早同时代记载约为650年（《圣富尔西传》记西格伯尔赫特与安纳），早于中点（约734年）。'),
    W + ';' + TEA, sp='circa')

# York
ST(YOR, 1, (
    'The Scandinavian kingdom of York (Jórvík), between the Tees and the Humber, from Halfdan\'s settlement: "Halfdan shared out the land '
    'of the Northumbrians, and they were ploughing and providing for themselves" (Anglo-Saxon Chronicle, 876). After Halfdan\'s expulsion '
    '(877) York had no king until the Danes and the community of St Cuthbert raised Guthred (c. 883). The Danish army of Northumbria was '
    'destroyed at Tettenhall (910); Rægnald of the Uí Ímair took York (918/919). Ends 927: Æthelstan expelled Guthfrith and took York. '
    'Evidence tier A (I4 v1.24): first contemporary record 876 (the Anglo-Saxon Chronicle), at the start.'), (
    '提斯河与亨伯河间之斯堪的纳维亚约克王国（约维克），自哈夫丹定居起：“哈夫丹分诺森布里亚人之地，彼等耕作自给”（《盎格鲁-撒克逊编年史》876年）。哈夫丹被逐（877年）后约克无王，'
    '至丹麦人与圣卡斯伯特教团拥立古斯雷德（约883年）。诺森布里亚之丹麦军覆没于泰特诺尔（910年）；伊瓦尔家族之拉格纳尔德取约克（918/919年）。止于927年：埃塞尔斯坦逐古斯弗里斯，取约克。'
    '证据等级A（I4 v1.24）：最早同时代记载为876年（《盎格鲁-撒克逊编年史》），即在开端。'), W + ';' + TNB)
ST(DEA, 1, (
    'Guthrum\'s Danish army, defeated by Alfred at Edington (878), was baptised (Guthrum as Æthelstan) and "went from Cirencester into East '
    'Anglia, and settled there, and shared out the land" (Anglo-Saxon Chronicle, 880); the treaty of Alfred and Guthrum (c. 886) set the '
    'frontier, and the kingdom probably included Essex. Guthrum minted coins as king. Ends 917: after Tempsford, where the Danish king '
    'was killed, the army of East Anglia submitted to Edward the Elder. Evidence tier A (I4 v1.24): first contemporary record 880 (the '
    'Anglo-Saxon Chronicle), at the start.'), (
    '于埃丁顿为阿尔弗雷德所败（878年）之古斯鲁姆丹麦军受洗（古斯鲁姆取名埃塞尔斯坦），“自赛伦塞斯特入东盎格利亚，定居并分配土地”（《盎格鲁-撒克逊编年史》880年）；阿尔弗雷德与古斯鲁姆之约（约886年）划定边界，'
    '王国或包括埃塞克斯。古斯鲁姆以国王之名铸币。止于917年：坦普斯福德之役丹麦国王战死，东盎格利亚之丹麦军臣服长者爱德华。证据等级A（I4 v1.24）：最早同时代记载为880年（《盎格鲁-撒克逊编年史》），即在开端。'), W + ';' + TEA)
ST(ADK, 1, (
    'Cnut of Denmark, who had fought Edmund Ironside to a partition at Alney (1016), took the whole kingdom after Edmund\'s death (30 '
    'November 1016) and was crowned in 1017: an external conquest by a Danish house (R2), as in 1066; his father Sweyn Forkbeard\'s rule '
    '(December 1013 – February 1014) lasted under a year (§3.3a) and is entered in P00235. Cnut ruled England with Denmark (from 1018/1019) '
    'and Norway (1028–1035) in the North Sea Empire (U0021), keeping English law and the witan. At his death Harold Harefoot was regent '
    'for the absent Harthacnut and was chosen king in 1037; Harthacnut followed in 1040 (U0022). Ends 1042: Harthacnut died (8 June) and '
    'Edward the Confessor of the House of Wessex was chosen king. Evidence tier A (I4 v1.24): first contemporary record 1016 (the '
    'Anglo-Saxon Chronicle), at the start.'), (
    '丹麦之克努特与铁臂埃德蒙战至阿尔尼分国（1016年），埃德蒙卒（1016年11月30日）后据有全国，1017年加冕：丹麦王室之外部征服（R2），同1066年；其父斯韦恩·叉须之统治（1013年12月—1014年2月）'
    '不足一年（§3.3a），列于P00235。克努特兼领丹麦（1018/1019年起）与挪威（1028—1035年），构成北海帝国（U0021），沿用英格兰法律与贤人会议。其卒后飞毛腿哈罗德为不在国内之哈德克努特摄政，'
    '1037年被推为王；哈德克努特于1040年继之（U0022）。止于1042年：哈德克努特卒（6月8日），威塞克斯王室之忏悔者爱德华被推为王。证据等级A（I4 v1.24）：最早同时代记载为1016年（《盎格鲁-撒克逊编年史》），即在开端。'),
    W + ';' + TEN)
for pid, typ, en, zh, s, e, nen, nzh in [
        (WES, 'historiographic', 'Kingdom of the Anglo-Saxons', '盎格鲁-撒克逊人王国', '886', '927', 'Alfred\'s and Edward the Elder\'s kingdom of the West Saxons and the English Mercians (Keynes)', '阿尔弗雷德与长者爱德华统治西撒克逊人与英格兰麦西亚人之王国（凯恩斯）'),
        (WES, 'historiographic', 'Kingdom of the English', '英格兰人王国', '927', '1016', 'From Æthelstan\'s title rex Anglorum; again 1042–1066', '自埃塞尔斯坦之“英格兰人之王”称号；1042—1066年亦然'),
        (KEN, 'alternative', 'Cantware', '坎特瓦尔', '', '', 'The people of Kent (rex Cantuariorum)', '肯特之民（“肯特人之王”）'),
        (DEA, 'historiographic', 'Danish East Anglia', '丹麦东盎格利亚', '', '', 'The Danish kingdom of Guthrum and Eohric', '古斯鲁姆与伊奥赫里克之丹麦王国')]:
    if not any(n['polity_id'] == pid and n['name_en'] == en for n in d.t['polity_names']):
        d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)
for r in d.t['polity_names']:
    if r['polity_id'] == WES and r['name_en'] == 'Kingdom of Wessex' and r['start'] == '519':
        d._note('set_name', WES, 'polity_names Kingdom of Wessex 519–927 -> years empty, note 519–927 (the span breaks 645–648; V10)', W)
        r['start'], r['end'], r['note_en'], r['note_zh'] = '', '', 'The kingdom before 927 (519–927)', '927年前之王国（519—927年）'; d._touch('polity_names')
    if r['polity_id'] == NOR and r['name_en'] == 'Bernicia' and r['end'] == '654':
        d._note('set_name', NOR, 'polity_names Bernicia end 654 -> 604 (D1 a: united with Deira under Æthelfrith)', W); r['end'] = '604'; d._touch('polity_names')

# ------------------------------------------------------------------ 2. adds (D1 a)
DEI = d.add_polity(fields={'region_id': WE, 'lineage_id': '', 'qualifier_en': '', 'qualifier_zh': '', 'evidence_tier': 'B', 'present_day_codes': 'GBR',
                           'name_en': 'Kingdom of Deira', 'name_zh': '德伊勒王国', 'enwiki': 'Deira', 'wikidata': 'Q506008',
                           'founder_en': 'Ælla', 'founder_zh': '埃勒'},
                   spans=[{'start': 560, 'end': 604, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed',
                           'source': W + ';' + TNB, 'note_en': TAG[0] + (
                               'S239 C036; D1 a. The Anglian kingdom between the Humber and the Tees: Bede names Ælla as king of the Deiri when Pope '
                               'Gregory met the Deiran slave boys in Rome (HE 2.1), and the Anglo-Saxon Chronicle gives his accession in 560 and his death '
                               'in 588; his kinsman Æthelric followed. Ends c. 604: Æthelfrith of Bernicia took Deira, married Ælla\'s daughter Acha and '
                               'drove out her brother Edwin; from then Deira belongs to the one kingdom of the Northumbrians (P00242), in which its own kings '
                               'reappeared at times (Edwin 616–633 over both, Osric 633–634, Oswine 644–651, Œthelwald 651–655). Evidence tier B (I4 v1.24): no '
                               'contemporary written record (Bede wrote in 731, the Whitby Life of Gregory c. 710); the Anglian cemeteries of the Wolds '
                               '(Sancton) and the royal centre at Catterick support the kingdom.'),
                           'note_zh': TAG[1] + (
                               'S239 C036；D1 a。亨伯河与提斯河间之盎格利亚王国：比德记教宗格雷戈里于罗马见德伊勒奴童时，埃勒为德伊勒人之王（《英吉利教会史》2.1），'
                               '《盎格鲁-撒克逊编年史》载其560年即位、588年卒；其亲族埃塞尔里克继之。约604年终：伯尼西亚之埃塞尔弗里思取德伊勒，娶埃勒之女阿查，逐其弟埃德温；'
                               '此后德伊勒属诺森布里亚人之同一王国（P00242），其中时有本国之王（埃德温616—633年兼领二国、奥斯里克633—634年、奥斯温644—651年、埃塞尔瓦尔德651—655年）。'
                               '证据等级B（I4 v1.24）：无同时代文字记载（比德成书于731年，惠特比《格雷戈里传》约710年）；沃尔兹之盎格利亚墓地（桑克顿）与卡特里克之王家中心支持其存在。')}],
                   phases=[P(560, 604, 'Ælla and Æthelric', '埃勒与埃塞尔里克',
                             'From Ælla\'s accession (c. 560): the Anglian kingdom of the Deiri around York and the Wolds, Gregory\'s encounter with the Deiran slaves, until Æthelfrith\'s conquest (c. 604).',
                             '自埃勒即位（约560年）起：约克与沃尔兹一带德伊勒人之盎格利亚王国，格雷戈里遇德伊勒奴童，至埃塞尔弗里思征服（约604年）止。')],
                   ratings={}, source=W + ';' + TNB, reason_en=TAG[0] + 'S239 C036 add (D1 a)')
ADDS = [DEI]
assert ADDS == ['P02072'], ADDS
for a, b, typ, s, e, cert, nen, nzh in [
        (DEI, NOR, 'merged_into', 604, '', 'probable', 'Æthelfrith of Bernicia took Deira and drove out Edwin', '伯尼西亚之埃塞尔弗里思取德伊勒，逐埃德温'),
        (KEN, MER, 'merged_into', 798, '', 'certain', 'Coenwulf captured Eadberht Præn and set his brother Cuthred over Kent; Wessex from 825', '琴伍尔夫俘伊德贝尔赫特·普伦，以其弟库斯雷德领肯特；825年起属威塞克斯'),
        (SUS, MER, 'merged_into', 772, '', 'probable', 'Its rulers became duces of Offa (S 108); annexed by Wessex by 827', '其统治者成为奥法之公爵（S 108）；827年前并入威塞克斯'),
        (ESS, MER, 'merged_into', 812, '', 'probable', 'Sigered reduced to dux under Coenwulf; ceded to Wessex in 825', '西格雷德于琴伍尔夫治下降为公爵；825年让予威塞克斯'),
        (MER, WES, 'merged_into', 874, '', 'probable', 'Burgred driven out by the Danes; western Mercia under Alfred\'s lordship by 883, absorbed in 918', '伯格雷德为丹麦人所逐；麦西亚西部至883年归阿尔弗雷德宗主，918年并入')]:
    d.add_relation(a, b, typ, start=s, end=e, certainty=cert, source=W, note_en=nen, note_zh=nzh)
for a, b, typ, s, why in [(KEN, WES, 'merged_into', '785', 'replaced: Kent passed to Mercia (798), D5 a'),
                          (SUS, WES, 'merged_into', '791', 'replaced: Sussex passed to Mercia (772), D4 a'),
                          (ESS, WES, 'merged_into', '825', 'replaced: Essex passed to Mercia (812), D4 a'),
                          (MER, WES, 'merged_into', '918', 'replaced by the row for 874, D6 a')]:
    d.delete_relation(a, b, typ, s, reason=why, source=W)

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words)
rp(KEN, [P(455, 597, 'Jutish kingdom', '朱特人王国',
           'From Hengest\'s traditional start (455): Oisc and the Oiscingas, Eormenric, Æthelberht I\'s Frankish marriage to Bertha, until Augustine\'s arrival (597).',
           '自亨吉斯特之传统起始（455年）起：奥伊斯克与奥伊斯金加家族，埃奥门里克，埃塞尔贝特一世与法兰克公主贝尔塔联姻，至奥古斯丁抵达（597年）止。'),
         P(597, 725, 'Christian kingdom of the Oiscingas', '奥伊斯金加家族之基督教王国',
           'From the Gregorian mission (597): the see of Canterbury, the law codes of Æthelberht, Hlothhere and Eadric, and Wihtred, the West Saxon and East Saxon interventions (686–692), until Wihtred\'s death (725).',
           '自格雷戈里传教团（597年）起：坎特伯雷主教座，埃塞尔贝特、洛思赫雷与伊德里克及威特雷德之法典，西撒克逊与东撒克逊之干预（686—692年），至威特雷德卒（725年）止。'),
         P(725, 785, 'Joint kings and Mercian overlordship', '共治诸王与麦西亚宗主',
           'From the division among Wihtred\'s sons (725): joint kings in east and west Kent, Offa\'s overlordship (c. 764) and the battle of Otford (776), until Offa\'s direct rule (785).',
           '自威特雷德诸子分治（725年）起：东西肯特共治诸王，奥法之宗主权（约764年）与奥特福德之役（776年），至奥法直接统治（785年）止。'),
         P(796, 798, 'Eadberht Præn', '伊德贝尔赫特·普伦',
           'From the revolt at Offa\'s death (796): Eadberht Præn\'s kingship with Frankish backing and the flight of Archbishop Æthelhard, until Coenwulf\'s reconquest (798).',
           '自奥法卒后之起事（796年）起：伊德贝尔赫特·普伦得法兰克支持而称王，大主教埃塞尔哈德出奔，至琴伍尔夫收复（798年）止。')], W + ';' + TSX)
rp(SUS, [P(477, 660, 'Ælle and the unrecorded kingdom', '埃尔及无记载之王国',
           'Long phase: no South Saxon king is recorded for more than a century and a half. From Ælle\'s traditional landing (477): the battles of Mearcredesburna (485) and Andredesceaster (491), until Æthelwealh appears (c. 660).',
           '长阶段：逾一个半世纪无可考之南撒克逊国王。自埃尔之传统登陆（477年）起：米尔克雷德斯伯纳之役（485年）与安德雷德斯切斯特之役（491年），至埃塞尔韦阿尔赫出现（约660年）止。'),
         P(660, 686, 'Æthelwealh and the conversion', '埃塞尔韦阿尔赫与皈依',
           'From Æthelwealh (c. 660): his baptism in Mercia and the gift of Wight, Wilfrid\'s mission and Selsey (681), until Cædwalla\'s conquest (686).',
           '自埃塞尔韦阿尔赫（约660年）起：其于麦西亚受洗并获赐怀特岛，威尔弗里德传教与塞尔西（681年），至卡德瓦拉征服（686年）止。'),
         P(692, 772, 'Nothhelm and the joint kings', '诺斯赫尔姆与共治诸王',
           'From Nothhelm\'s charters (692): joint kings under West Saxon and then Mercian pressure, the see of Selsey, until Offa\'s conquest (772).',
           '自诺斯赫尔姆之特许状（692年）起：于西撒克逊继而麦西亚压力下之共治诸王，塞尔西主教座，至奥法征服（772年）止。')], W + ';' + TSX)
rp(ESS, [P(604, 653, 'Sæberht and his sons', '萨伯尔赫特及其诸子',
           'From Mellitus\'s see in London (604): Sæberht under Æthelberht of Kent, the return to paganism (616) and the war with the West Saxons, Sigeberht the Little, until Cedd\'s mission (653).',
           '自梅利图斯于伦敦设主教座（604年）起：萨伯尔赫特从属肯特之埃塞尔贝特，复归多神教（616年）与对西撒克逊人之战，小西格伯尔赫特，至塞德传教（653年）止。'),
         P(653, 709, 'Reconversion and joint kings', '再度皈依与共治诸王',
           'From Cedd\'s mission (653): Sigeberht the Good, Sighere\'s apostasy in the plague of 664, Sæbbi and his sons, the East Saxon kings in Kent, until Offa\'s pilgrimage to Rome (709).',
           '自塞德传教（653年）起：善者西格伯尔赫特，664年瘟疫中西格尔背教，萨比及其诸子，东撒克逊诸王于肯特，至奥法赴罗马朝圣（709年）止。'),
         P(709, 812, 'Under Mercian overlordship', '麦西亚宗主下',
           'From Saelred\'s accession (c. 709): the loss of London and Middlesex to Mercia, Swithred, Sigeric and Sigered, until Sigered appears as dux of Coenwulf (812).',
           '自萨尔雷德即位（约709年）起：伦敦与米德尔塞克斯失于麦西亚，斯维斯雷德、西格里克与西格雷德，至西格雷德以琴伍尔夫之公爵身份出现（812年）止。')], W + ';' + TSX)
rp(WES, [P(519, 645, 'The Gewisse', '格维塞人',
           'From Cerdic\'s traditional start (519): Ceawlin\'s wars at Dyrham (577) and Fethanleag, Cynegils\'s baptism at Dorchester (635), until Penda expelled Cenwalh (645).',
           '自彻迪克之传统起始（519年）起：凯武林于戴勒姆（577年）与费塔恩利之战，辛内吉尔斯于多切斯特受洗（635年），至彭达逐肯瓦尔赫（645年）止。'),
         P(648, 688, 'Cenwalh to Cædwalla', '自肯瓦尔赫至卡德瓦拉',
           'From Cenwalh\'s return (648): Winchester\'s church, Seaxburh\'s reign, the Mercian wars, Cædwalla\'s conquest of Sussex, Surrey, Kent and Wight, until his abdication (688).',
           '自肯瓦尔赫复国（648年）起：温切斯特教堂，萨克斯伯尔赫之治，与麦西亚之战，卡德瓦拉征服萨塞克斯、萨里、肯特与怀特岛，至其退位（688年）止。'),
         P(688, 802, 'Ine to Beorhtric', '自伊内至贝奥尔赫特里克',
           'From Ine\'s accession (688): his laws and the wars with Dumnonia, the Mercian overlordship of Æthelbald and Offa, the first Viking landing at Portland (c. 789), until Ecgberht\'s accession (802).',
           '自伊内即位（688年）起：伊内法典与对杜姆诺尼亚之战，埃塞尔鲍尔德与奥法之麦西亚宗主，维京人首次登陆波特兰（约789年），至埃格伯特即位（802年）止。'),
         P(802, 871, 'Ecgberht and his sons', '埃格伯特及其诸子',
           'From Ecgberht\'s accession (802): Ellendun (825) and the submission of Kent, Sussex, Essex and East Anglia, the conquest of Mercia (829–830), the Viking wars, until Alfred\'s accession (871).',
           '自埃格伯特即位（802年）起：埃伦敦之役（825年）与肯特、萨塞克斯、埃塞克斯及东盎格利亚之归附，征服麦西亚（829—830年），对维京人之战，至阿尔弗雷德即位（871年）止。'),
         P(871, 927, 'Kingdom of the Anglo-Saxons', '盎格鲁-撒克逊人王国',
           'From Alfred\'s accession (871): Edington (878), the burhs and the treaty with Guthrum, Edward the Elder\'s conquest of the southern Danelaw, until Æthelstan took York (927).',
           '自阿尔弗雷德即位（871年）起：埃丁顿之役（878年），堡垒体系与对古斯鲁姆之约，长者爱德华征服南部丹麦法区，至埃塞尔斯坦取约克（927年）止。'),
         P(927, 978, 'Kingdom of the English', '英格兰人王国',
           'From Æthelstan\'s conquest of York (927): Brunanburh (937), the struggle for York to 954, Edgar\'s reign and the Benedictine reform, until Æthelred II\'s accession (978).',
           '自埃塞尔斯坦取约克（927年）起：布鲁南堡之役（937年），至954年之约克争夺，埃德加之治与本笃会改革，至埃塞尔雷德二世即位（978年）止。'),
         P(978, 1016, 'Æthelred II and the Danish wars', '埃塞尔雷德二世与丹麦战争',
           'From Æthelred II\'s accession (978): Maldon (991) and the Danegeld, Sweyn Forkbeard\'s conquest (1013–1014), Edmund Ironside\'s war with Cnut, until Edmund\'s death (1016).',
           '自埃塞尔雷德二世即位（978年）起：莫尔登之役（991年）与丹麦金，斯韦恩·叉须之征服（1013—1014年），铁臂埃德蒙与克努特之战，至埃德蒙卒（1016年）止。'),
         P(1042, 1066, 'Edward the Confessor and Harold II', '忏悔者爱德华与哈罗德二世',
           'From Edward\'s election (1042): the house of Godwin, Westminster Abbey, Harold\'s election, Stamford Bridge, until Hastings (1066).',
           '自爱德华被推为王（1042年）起：戈德温家族，威斯敏斯特修道院，哈罗德被推为王，斯坦福桥之役，至黑斯廷斯之役（1066年）止。')], W + ';' + TWX + ';' + TEN)
rp(MER, [P(606, 626, 'Cearl', '凯尔',
           'From Cearl, the first king named by Bede (early 7th century): the Mercian kingdom on the upper Trent, his daughter\'s marriage to Edwin, until Penda\'s accession (c. 626).',
           '自比德所载首位国王凯尔（7世纪初）起：特伦特河上游之麦西亚王国，其女嫁埃德温，至彭达即位（约626年）止。'),
         P(626, 655, 'Penda', '彭达',
           'From Penda\'s accession (c. 626): Hatfield Chase (633), Maserfield (642), the expulsion of Cenwalh and the war on East Anglia, until the Winwaed (655).',
           '自彭达即位（约626年）起：哈特菲尔德之役（633年），马瑟菲尔德之役（642年），逐肯瓦尔赫与对东盎格利亚之战，至温维德河之役（655年）止。'),
         P(658, 716, 'Wulfhere to Ceolred', '自伍尔夫希尔至凯奥尔雷德',
           'From the revolt against Oswiu (658): Wulfhere\'s overlordship of the south, the battle of the Trent (679), Æthelred\'s abdication, until Ceolred\'s death (716).',
           '自反抗奥斯维乌（658年）起：伍尔夫希尔对南方之宗主权，特伦特河之役（679年），埃塞尔雷德退位，至凯奥尔雷德卒（716年）止。'),
         P(716, 796, 'Æthelbald and Offa', '埃塞尔鲍尔德与奥法',
           'From Æthelbald\'s accession (716): the overlordship of the southern English, the archbishopric of Lichfield, Offa\'s Dyke and the new penny, until Offa\'s death (796).',
           '自埃塞尔鲍尔德即位（716年）起：对南方英格兰人之宗主权，利奇菲尔德大主教区，奥法堤与新便士，至奥法卒（796年）止。'),
         P(796, 874, 'Coenwulf to Burgred', '自琴伍尔夫至伯格雷德',
           'From Coenwulf\'s accession (796): the reconquest of Kent, Ellendun (825) and the loss of the south-east, Ecgberht\'s year in Mercia (829–830), the Viking wars, until Burgred\'s flight (874).',
           '自琴伍尔夫即位（796年）起：收复肯特，埃伦敦之役（825年）与失去东南，埃格伯特据麦西亚一年（829—830年），对维京人之战，至伯格雷德出奔（874年）止。')], W + ';' + TMC)
rp(NOR, [P(547, 604, 'Bernicia', '伯尼西亚',
           'From Ida\'s accession (547): the coastal kingdom at Bamburgh, the wars with the Britons of Rheged and the siege of Lindisfarne, Degsastan (603), until Æthelfrith took Deira (c. 604).',
           '自伊达即位（547年）起：班堡之沿海王国，与雷吉德布立吞人之战及围林迪斯法恩，德格萨斯坦之役（603年），至埃塞尔弗里思取德伊勒（约604年）止。'),
         P(604, 633, 'Æthelfrith and Edwin', '埃塞尔弗里思与埃德温',
           'From the union with Deira (c. 604): Chester (c. 616), Edwin\'s victory on the Idle (616), his overlordship and baptism at York (627), until Hatfield Chase (633).',
           '自与德伊勒合一（约604年）起：切斯特之役（约616年），埃德温胜于艾德尔河（616年），其宗主权与于约克受洗（627年），至哈特菲尔德之役（633年）止。'),
         P(633, 655, 'Oswald and Oswiu', '奥斯瓦尔德与奥斯维乌',
           'From Hatfield Chase (633): the kings in Deira and Bernicia, Heavenfield (634) and Aidan at Lindisfarne, Maserfield (642), Oswine\'s murder (651), until the Winwaed (655).',
           '自哈特菲尔德之役（633年）起：德伊勒与伯尼西亚诸王，天野之役（634年）与艾丹于林迪斯法恩，马瑟菲尔德之役（642年），奥斯温遇害（651年），至温维德河之役（655年）止。'),
         P(655, 685, 'Oswiu and Ecgfrith', '奥斯维乌与埃格弗里斯',
           'From the Winwaed (655): the reunited kingdom, the Synod of Whitby (664), Ecgfrith\'s wars with Mercia and the Picts, until Nechtansmere (685).',
           '自温维德河之役（655年）起：重新统一之王国，惠特比宗教会议（664年），埃格弗里斯与麦西亚及皮克特人之战，至内克坦斯米尔之役（685年）止。'),
         P(685, 758, 'Aldfrith to Eadberht', '自阿尔德弗里思至埃德贝尔赫特',
           'From Nechtansmere (685): Aldfrith\'s learned court, the Lindisfarne Gospels, Bede at Jarrow, Eadberht\'s coinage, until his abdication (758).',
           '自内克坦斯米尔之役（685年）起：阿尔德弗里思之博学宫廷，《林迪斯法恩福音书》，比德于贾罗，埃德贝尔赫特之铸币，至其退位（758年）止。'),
         P(758, 867, 'Contested succession and the Viking raids', '王位之争与维京侵扰',
           'From Oswulf\'s accession (758): kings deposed and killed, the sack of Lindisfarne (793), Eanred\'s long reign, until the fall of York (867).',
           '自奥斯伍尔夫即位（758年）起：诸王屡遭废杀，林迪斯法恩遭劫（793年），恩雷德长期在位，至约克陷落（867年）止。')], W + ';' + TNB)
rp(EAN, [P(599, 654, 'Rædwald and his successors', '雷德瓦尔德及其继承者',
           'From Rædwald (c. 599): the victory on the Idle (616), Sutton Hoo, Sigeberht\'s conversion and Felix\'s see at Dommoc, until Anna\'s death (654).',
           '自雷德瓦尔德（约599年）起：艾德尔河之胜（616年），萨顿胡，西格伯尔赫特皈依与费利克斯于多莫克设主教座，至安纳卒（654年）止。'),
         P(654, 749, 'Æthelhere to Ælfwald', '自埃塞尔希尔至埃尔夫瓦尔德',
           'From Æthelhere\'s accession (654): the Winwaed, Ealdwulf\'s long reign, Ipswich\'s trade, until Ælfwald\'s death (749).',
           '自埃塞尔希尔即位（654年）起：温维德河之役，埃尔德武尔夫长期在位，伊普斯威奇之贸易，至埃尔夫瓦尔德卒（749年）止。'),
         P(749, 794, 'Beonna to Æthelberht II', '自贝奥纳至埃塞尔伯尔赫特二世',
           'From the joint kings of 749: Beonna\'s silver pennies, Mercian overlordship, Æthelberht II\'s coins, until his execution by Offa (794).',
           '自749年之共治诸王起：贝奥纳之银便士，麦西亚之宗主权，埃塞尔伯尔赫特二世之钱币，至其为奥法所斩（794年）止。'),
         P(796, 799, 'Eadwald', '埃德瓦尔德',
           'From Eadwald\'s revival of the kingship after Offa\'s death (796), until Coenwulf suppressed him (c. 799).',
           '自奥法卒后埃德瓦尔德恢复王位（796年）起，至琴伍尔夫平之（约799年）止。'),
         P(825, 869, 'Æthelstan to Edmund', '自埃塞尔斯坦至埃德蒙',
           'From the revolt against Mercia (825): the killing of Beornwulf and Ludeca, Ecgberht\'s overlordship, Æthelweard, until the Danes killed Edmund (869).',
           '自反抗麦西亚（825年）起：杀贝奥恩伍尔夫与卢德卡，埃格伯特之宗主权，埃塞尔维尔德，至丹麦人杀埃德蒙（869年）止。')], W + ';' + TEA)
rp(YOR, [P(876, 910, 'Danish kings', '丹麦诸王',
           'From Halfdan\'s settlement (876): the interregnum, Guthred and the community of St Cuthbert, Sigefrith, Cnut and Æthelwold, until the defeat at Tettenhall (910).',
           '自哈夫丹定居（876年）起：空位期，古斯雷德与圣卡斯伯特教团，西格弗里思、克努特与埃塞尔沃尔德，至泰特诺尔之败（910年）止。'),
         P(910, 927, 'Rægnald and Sigtrygg', '拉格纳尔德与西格特里格',
           'From Tettenhall (910): York without a known king, Rægnald\'s seizure of York (918/919), Sigtrygg\'s alliance with Æthelstan (926), until Æthelstan took York (927).',
           '自泰特诺尔之役（910年）起：约克无已知之王，拉格纳尔德取约克（918/919年），西格特里格与埃塞尔斯坦结盟（926年），至埃塞尔斯坦取约克（927年）止。'),
         P(939, 944, 'Olaf Guthfrithson and Olaf Sihtricson', '奥拉夫·古斯弗里松与奥拉夫·西赫特里克松',
           'From Olaf Guthfrithson\'s return (939): the Five Boroughs regained (940), Olaf Sihtricson and Ragnall, until Edmund took York (944).',
           '自奥拉夫·古斯弗里松返回（939年）起：收复五镇（940年），奥拉夫·西赫特里克松与拉格纳尔，至埃德蒙取约克（944年）止。'),
         P(947, 954, 'Eric Bloodaxe and Olaf Sihtricson', '血斧埃里克与奥拉夫·西赫特里克松',
           'From Eric\'s election (947): Eadred\'s harrying of Northumbria (948), Olaf\'s return (949–952), until Eric\'s expulsion (954).',
           '自埃里克被推为王（947年）起：伊德雷德蹂躏诺森布里亚（948年），奥拉夫复位（949—952年），至埃里克被逐（954年）止。')], W + ';' + TNB)
rp(DEA, [P(880, 917, 'Guthrum and Eohric', '古斯鲁姆与伊奥赫里克',
           'From the settlement of East Anglia (880): the treaty with Alfred, Eohric\'s alliance with Æthelwold and the battle of the Holme (902), until the submission to Edward the Elder (917).',
           '自定居东盎格利亚（880年）起：与阿尔弗雷德之约，伊奥赫里克与埃塞尔沃尔德结盟及霍姆之役（902年），至臣服长者爱德华（917年）止。')], W + ';' + TEA)
rp(ADK, [P(1016, 1035, 'Cnut', '克努特',
           'From Cnut\'s accession (1016): the earldoms, the Danegeld of 1018, the North Sea Empire with Denmark and Norway, until his death (1035).',
           '自克努特即位（1016年）起：诸伯爵领，1018年之丹麦金，与丹麦及挪威构成之北海帝国，至其卒（1035年）止。'),
         P(1035, 1042, 'Harold Harefoot and Harthacnut', '飞毛腿哈罗德与哈德克努特',
           'From Cnut\'s death (1035): Harold\'s regency and kingship (1037), Harthacnut\'s return with a Danish fleet (1040), until his death (1042).',
           '自克努特卒（1035年）起：哈罗德摄政与称王（1037年），哈德克努特率丹麦舰队返回（1040年），至其卒（1042年）止。')], W + ';' + TEN)

# ------------------------------------------------------------------ 4. RULERS (every legacy row checked; enwiki lists with the Tacitus Historical Atlas)
ALL_LEG = [KEN, SUS, WES, ESS, MER, NOR, EAN, YOR, DEA, ADK]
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
MON, REG = 'monarch', 'regent'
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

LKEN = ('enwiki "List of monarchs of Kent"', '英文维基“肯特君主列表”')
DEL('R004217', 'Horsa: the Anglo-Saxon Chronicle (455) has him killed at Aylesford, "and after that Hengest succeeded to the kingdom"; a war leader, not a king (S241)')
RUN(KEN, [
    ('R004218', 'Hengest', None, 455, 488, KING, MON, 'disputed', 'traditional, from the Anglo-Saxon Chronicle (455 – 488); scholars disagree whether he existed', '传统所记，据《盎格鲁-撒克逊编年史》（455—488年）；其存在与否学界有分歧', C_),
    ('R004219', 'Oisc', None, 488, 512, KING, MON, 'disputed', '488 – 512/516 (Chronicle; Bede); eponym of the Oiscingas; his son Octa is known only from the genealogy and is not entered (S49)', '488—512/516年（编年史；比德）；奥伊斯金加家族之名祖；其子奥克塔仅见于谱系，未列入（S49）', 'Æsc', '埃斯克', E_),
    ('R004221', 'Eormenric', None, 534, 590, KING, MON, 'disputed', '534/540 – c. 590; father of Æthelberht I; probably the king in Kent whose son married Bertha (Gregory of Tours)', '534/540—约590年；埃塞尔贝特一世之父；或即图尔的格雷戈里所记其子娶贝尔塔之肯特国王', CC_),
    ('R004222', 'Æthelberht I', None, 590, 616, KING, MON, 'probable', 'c. 590 – 24 February 616 (Bede); received Augustine (597); first English law code', '约590—616年2月24日（比德）；接待奥古斯丁（597年）；颁布最早之英格兰法典', C_),
    ('R004223', 'Eadbald', None, 616, 640, KING, MON, 'probable', 'February 616 – 20 January 640 (Bede)', '616年2月—640年1月20日（比德）'),
    ('R004224', 'Eorcenberht', None, 640, 664, KING, MON, 'probable', 'January 640 – 14 July 664 (Bede)', '640年1月—664年7月14日（比德）'),
    ('R004225', 'Ecgberht I', None, 664, 673, KING, MON, 'probable', 'July 664 – 4 July 673 (Bede)', '664年7月—673年7月4日（比德）'),
    ('R004226', 'Hlothhere', None, 674, 685, KING, MON, 'probable', 'acceded 673/674, killed fighting Eadric and the South Saxons (6 February 685); the law code of Hlothhere and Eadric', '673/674年即位，与伊德里克及南撒克逊人交战而死（685年2月6日）；洛思赫雷与伊德里克法典', C_),
    ('R004227', 'Eadric', None, 685, 686, KING, MON, 'probable', '685 – 686 (Bede); son of Ecgberht I; reigned jointly with Hlothhere before 685', '685—686年（比德）；埃克格贝尔赫特一世之子；685年前与洛思赫雷共治'),
    ('R004228', 'Mul', None, 686, 687, KING, MON, 'probable', 'brother of Cædwalla of Wessex, set over Kent after the West Saxon conquest (686), burnt by the men of Kent (687)', '威塞克斯之卡德瓦拉之弟，西撒克逊征服（686年）后领肯特，687年为肯特人所焚杀'),
    ('R004229', 'Swæfheard', None, 687, 692, KING, MON, 'probable', 'acceded 687/688, still reigning 692; son of Sæbbi of Essex; jointly with Oswine and then Wihtred', '687/688年即位，692年仍在位；埃塞克斯之萨比之子；先后与奥斯温及威特雷德共治', CC_),
    ('R004230', 'Swæfberht', None, 689, 689, KING, MON, 'probable', 'fl. 689 (charter), jointly with Oswine', '689年见于特许状，与奥斯温共治', FL_),
    ('R004231', 'Oswine', None, 689, 690, KING, MON, 'probable', 'fl. 689–690 (charters), jointly with Swæfberht and Swæfheard', '689—690年见于特许状，与斯韦夫贝尔赫特及斯韦夫黑尔德共治', FL_),
    ('R004232', 'Wihtred', None, 693, 725, KING, MON, 'probable', 'c. 690/693 – 23 April 725; son of Ecgberht I; law code of 695', '约690/693—725年4月23日；埃克格贝尔赫特一世之子；695年之法典', C_),
    ('R004233', 'Alric', None, 725, '', KING, MON, 'disputed', 'succeeded jointly with his brothers in 725 (Bede); no charters; end unknown', '725年与诸兄弟共同继位（比德）；无特许状；终年不明', U_),
    ('R004234', 'Eadberht I', None, 725, 748, KING, MON, 'probable', '725 – 748; son of Wihtred, king of half the kingdom (rex Cantuariorum terram dimidii)', '725—748年；威特雷德之子，领半国（“半部肯特人之王”）'),
    ('R004235', 'Æthelberht II', None, 725, 762, KING, MON, 'probable', '725 – 762; son of Wihtred', '725—762年；威特雷德之子'),
    ('R004236', 'Eardwulf', None, 747, 762, KING, MON, 'disputed', 'fl. c. 747 – 762 in charters; son of Eadberht I, jointly with Æthelberht II; contemporary with Archbishop Cuthbert (740–760)', '约747—762年见于特许状；伊德贝尔赫特一世之子，与埃塞尔贝特二世共治；与卡斯伯特大主教（740—760年）同时', FL_),
    ('R004237', 'Eadberht II', None, 762, 762, KING, MON, 'probable', 'fl. 762, jointly with Sigered', '762年在位，与西格雷德共治', FL_),
    ('R004238', 'Sigered', None, 762, 762, KING, MON, 'probable', 'fl. 762, king of half the province of Kent', '762年在位，领半个肯特省', FL_),
    ('R004239', 'Eanmund', None, 762, 764, KING, MON, 'probable', 'c. 762 – 764; contemporary with Archbishop Bregowine (761–764)', '约762—764年；与布雷戈温大主教（761—764年）同时', C_),
    ('R004240', 'Heaberht', None, 764, 765, KING, MON, 'probable', 'fl. 764–765, jointly with Ecgberht II, under Offa\'s overlordship', '764—765年在位，与埃克格贝尔赫特二世共治，受奥法宗主', FL_),
    ('R004241', 'Ecgberht II', None, 765, 779, KING, MON, 'probable', 'fl. 765–779; victor at Otford (776), after which he ruled without reference to Offa', '765—779年在位；奥特福德之役胜者（776年），此后不再提及奥法', FL_),
    ('R004242', 'Ealhmund', None, 784, 784, KING, MON, 'probable', 'fl. 784 (charter); father of Ecgberht of Wessex', '784年见于特许状；威塞克斯之埃格伯特之父', FL_),
    (None, 'Eadberht III Præn', '伊德贝尔赫特三世·普伦', 796, 798, KING, MON, 'probable', 'D5 a: 796 – 798; coins EADBEARHT REX; captured by Coenwulf (798)', 'D5 a：796—798年；钱文EADBEARHT REX；为琴伍尔夫所俘（798年）')],
    W + ';' + TSX, LKEN)

LSUS = ('enwiki "List of monarchs of Sussex"', '英文维基“萨塞克斯君主列表”')
DEL('R004297', 'Cissa: named only as Ælle\'s son in the Chronicle\'s account of the landing (477); his reign (514–567?) is a 12th-century tradition (Henry of Huntingdon), not entered (S49)')
DEL('R004309', 'Oswald: attested only as one of Offa\'s four South Saxon duces in 772 (S 108), not as king (S241)')
RUN(SUS, [
    ('R004296', 'Ælle', None, 477, 491, KING, MON, 'disputed', '477 – after 491 (Chronicle); first to hold imperium (Bede); existence disputed', '477—491年后（编年史）；首位霸主（比德）；其存在有争议', E_),
    ('R004298', 'Æthelwealh', None, 660, 685, KING, MON, 'probable', 'fl. c. 660 – c. 685; first Christian king of Sussex; killed by Cædwalla', '约660—约685年在位；萨塞克斯首位基督教国王；为卡德瓦拉所杀', CC_),
    ('R004299', 'Berthun', None, 685, 686, EALD, MON, 'probable', 'ealdorman who with Andhun drove out Cædwalla (685, Bede); killed by him (686)', '与安德胡恩逐卡德瓦拉之郡长（685年，比德）；为卡德瓦拉所杀（686年）'),
    ('R004300', 'Andhun', None, 685, 686, EALD, MON, 'probable', 'ealdorman with Berthun (685–686, Bede)', '与贝尔苏恩同为郡长（685—686年，比德）'),
    ('R004301', 'Watt', None, 692, 700, KING, MON, 'probable', 'fl. 692 – c. 700, attests charters of Nothhelm', '692—约700年见于记载，署诺斯赫尔姆之特许状', FL_),
    ('R004302', 'Nothhelm', None, 692, 714, KING, MON, 'probable', 'fl. 692 – after 714; a kinsman of Ine of Wessex; also called Nunna', '692—714年后见于记载；威塞克斯之伊内之亲族；又名努纳', 'Nunna', '努纳', FL_),
    ('R004303', 'Æthelstan', None, 714, 714, KING, MON, 'probable', 'fl. 714, attests charters of Nothhelm', '714年见于记载，署诺斯赫尔姆之特许状', FL_),
    ('R004304', 'Æthelberht', None, 740, 740, KING, MON, 'probable', 'fl. c. 740; contemporary with Æthelbald of Mercia and Bishop Sigeferth', '约740年在位；与麦西亚之埃塞尔鲍尔德及西格弗斯主教同时', FL_),
    ('R004305', 'Osmund', None, 760, 772, KING, MON, 'probable', 'fl. 760s as king; one of Offa\'s four South Saxon duces (772)', '760年代为王；772年为奥法之四南撒克逊公爵之一', FL_),
    ('R004306', 'Ælfwald', None, 765, 772, KING, MON, 'probable', 'fl. c. 765 as king with Oslac and Ealdwulf; dux under Offa (772)', '约765年与奥斯拉克及伊阿尔德乌尔夫共为王；772年为奥法之公爵', FL_),
    ('R004307', 'Oslac', None, 765, 772, KING, MON, 'probable', 'fl. c. 765 as king; dux under Offa from 772 (last attested c. 780)', '约765年为王；772年起为奥法之公爵（最后见于记载约780年）', FL_),
    ('R004308', 'Ealdwulf', None, 765, 772, KING, MON, 'probable', 'fl. c. 765 as king; dux Suthsaxonum under Offa from 772 (last attested c. 791; D4 a)', '约765年为王；772年起为奥法治下之南撒克逊公爵（最后见于记载约791年；D4 a）', FL_)],
    W + ';' + TSX, LSUS)

LESS = ('enwiki "Kingdom of Essex" (list of kings)', '英文维基“埃塞克斯王国”（国王列表）')
RUN(ESS, [
    ('R004471', 'Sæberht', None, 604, 616, KING, MON, 'probable', 'before 604 – 616/617; nephew of Æthelberht of Kent; baptised by Mellitus', '604年前—616/617年；肯特之埃塞尔贝特之甥；受梅利图斯洗礼', C_),
    ('R004472', 'Sexred', None, 616, 623, KING, MON, 'disputed', '616/617 – c. 623?, jointly with his brothers Sæward and a third; killed against the West Saxons', '616/617—约623年？与其弟萨瓦德及另一兄弟共治；战死于西撒克逊人之手', E_),
    ('R004473', 'Sæward', None, 616, 623, KING, MON, 'disputed', '616/617 – c. 623?, jointly with Sexred; killed against the West Saxons', '616/617—约623年？与萨克斯雷德共治；战死于西撒克逊人之手', E_),
    ('R004474', 'Sigeberht I', None, 623, 653, KING, MON, 'disputed', 'c. 623 – before c. 653', '约623—约653年前', 'Sigeberht the Little', '小西格伯尔赫特', CC_),
    ('R004475', 'Sigeberht II', None, 653, 660, KING, MON, 'probable', 'c. 653 – 660; baptised by Finan at Oswiu\'s court; brought Cedd; murdered by his kinsmen', '约653—660年；于奥斯维乌宫廷受菲南洗礼；迎塞德；为亲族所杀', 'Sigeberht the Good', '善者西格伯尔赫特', C_),
    ('R004476', 'Swithhelm', None, 660, 664, KING, MON, 'probable', '660 – 664; baptised by Cedd', '660—664年；受塞德洗礼'),
    ('R004477', 'Sighere', None, 664, 683, KING, MON, 'probable', '664 – 683, jointly with Sæbbi; apostatised in the plague of 664', '664—683年，与萨比共治；664年瘟疫中背教'),
    ('R004478', 'Sæbbi', None, 664, 694, KING, MON, 'probable', '664 – c. 694, jointly with Sighere; abdicated and became a monk', '664—约694年，与西格尔共治；退位为修士', E_),
    ('R004479', 'Sigeheard', None, 694, 709, KING, MON, 'probable', 'c. 694 – c. 709, jointly with his brother Swæfred', '约694—约709年，与其弟斯韦弗雷德共治', CC_),
    ('R004480', 'Swæfred', None, 695, 709, KING, MON, 'probable', 'c. 695 – c. 709, jointly with Sigeheard', '约695—约709年，与西格希尔德共治', CC_),
    ('R004481', 'Offa', None, 709, 709, KING, MON, 'probable', 'c. 709; son of Sighere; abdicated and went to Rome with Cœnred of Mercia (Bede)', '约709年；西格尔之子；退位，与麦西亚之科恩雷德同赴罗马（比德）', CC_),
    ('R004482', 'Saelred', None, 709, 746, KING, MON, 'probable', 'c. 709 – 746 (killed); of a line descended from Sledd', '约709—746年（被杀）；出自斯莱德一系', C_),
    ('R004483', 'Swæfberht', None, 715, 738, KING, MON, 'probable', 'c. 715 – 738, probably jointly with Saelred', '约715—738年，或与萨尔雷德共治', C_),
    ('R004484', 'Swithred', None, 746, 758, KING, MON, 'probable', '746 – 758; grandson of Sigeheard', '746—758年；西格希尔德之孙'),
    ('R004485', 'Sigeric I', None, 758, 798, KING, MON, 'probable', '758 – 798; abdicated and went to Rome', '758—798年；退位赴罗马'),
    ('R004486', 'Sigered', None, 798, 812, KING, MON, 'probable', '798 – 812 as king; subregulus (811) and dux (812–825) under Coenwulf (D4 a)', '798—812年为王；于琴伍尔夫治下为副王（811年）与公爵（812—825年）（D4 a）')],
    W + ';' + TSX, LESS)

LWES = ('enwiki "List of monarchs of Wessex" and "List of English monarchs"', '英文维基“威塞克斯君主列表”与“英格兰君主列表”')
DEL('R004449', 'Penda of Mercia (645–648): the expulsion of Cenwalh is a gap of the polity (645–648, §3.3a); a foreign king during a gap is not its ruler (A.3, S241)')
RUN(WES, [
    ('R004441', 'Cerdic', None, 519, 534, KING, MON, 'disputed', 'Chronicle: landed 495, king 519 – 534; Dumville\'s revision 538 – 554', '编年史：495年登陆，519—534年为王；杜姆维尔修订作538—554年', C_),
    ('R004442', 'Cynric', None, 534, 560, KING, MON, 'disputed', 'Chronicle: 534 – 560; son or grandson of Cerdic; revised 554 – 581', '编年史：534—560年；彻迪克之子或孙；修订作554—581年'),
    ('R004443', 'Ceawlin', None, 560, 591, KING, MON, 'disputed', 'Chronicle: 560 – 591/592 (expelled); revised 581 – 588; Dyrham (577); second holder of imperium (Bede)', '编年史：560—591/592年（被逐）；修订作581—588年；戴勒姆之役（577年）；第二位霸主（比德）'),
    ('R004444', 'Ceol', None, 591, 597, KING, MON, 'probable', '591 – 597; nephew of Ceawlin', '591—597年；凯武林之侄'),
    ('R004445', 'Ceolwulf', None, 597, 611, KING, MON, 'probable', '597 – 611; brother of Ceol', '597—611年；凯奥尔之弟'),
    ('R004446', 'Cynegils', None, 611, 643, KING, MON, 'probable', '611 – 643 (or 642); baptised by Birinus at Dorchester (635), with Oswald as sponsor', '611—643年（或642年）；635年于多切斯特受比里努斯洗礼，奥斯瓦尔德为教父'),
    ('R004447', 'Cwichelm', None, 626, 636, KING, MON, 'probable', 'c. 626 – 636, co-ruler with Cynegils; sent the assassin against Edwin (626)', '约626—636年，与辛内吉尔斯共治；遣刺客刺埃德温（626年）', C_),
    ('R004448', 'Cenwalh', None, 643, 645, KING, MON, 'probable', '643 – 645, expelled by Penda (gap 645–648)', '643—645年，为彭达所逐（645—648年中断）'),
    ('R004450', 'Cenwalh', None, 648, 672, KING, MON, 'probable', 'restored 648 – 672', '648—672年复位'),
    ('R004451', 'Seaxburh', None, 672, 674, QUEEN, MON, 'probable', '672 – 674 (Bede: sub-kings ruled; the Chronicle and the regnal list give her a year)', '672—674年（比德：诸副王分治；编年史与王表记其在位一年）'),
    (None, 'Cenfus', '肯弗斯', 674, 674, KING, MON, 'disputed', 'disputed: perhaps reigned in 674 between Seaxburh and his son Æscwine (the regnal lists; Tacitus Historical Atlas)', '有争议：或于674年在萨克斯伯尔赫与其子埃斯奎因之间在位（王表；塔西佗历史地图集）'),
    ('R004452', 'Æscwine', None, 674, 676, KING, MON, 'probable', '674 – 676; son of Cenfus', '674—676年；肯弗斯之子'),
    ('R004453', 'Centwine', None, 676, 685, KING, MON, 'probable', '676 – 685; deposed by Cædwalla', '676—685年；为卡德瓦拉所废'),
    ('R004454', 'Cædwalla', None, 685, 688, KING, MON, 'probable', '685 – 688; conquered Sussex, Surrey, Kent and Wight; abdicated and died in Rome', '685—688年；征服萨塞克斯、萨里、肯特与怀特岛；退位，卒于罗马'),
    ('R004455', 'Ine', None, 688, 726, KING, MON, 'probable', '688 – 726; laws of Ine; abdicated', '688—726年；伊内法典；退位'),
    ('R004456', 'Æthelheard', None, 726, 740, KING, MON, 'probable', '726 – 740', '726—740年'),
    ('R004457', 'Cuthred', None, 740, 756, KING, MON, 'probable', '740 – 756', '740—756年'),
    ('R004458', 'Sigeberht', None, 756, 757, KING, MON, 'probable', '756 – 757; deposed by Cynewulf and the witan', '756—757年；为辛内武尔夫与贤人会议所废'),
    ('R004459', 'Cynewulf', None, 757, 786, KING, MON, 'probable', '757 – 786; killed by Cyneheard', '757—786年；为辛内希尔德所杀'),
    ('R004460', 'Beorhtric', None, 786, 802, KING, MON, 'probable', '786 – 802; son-in-law of Offa', '786—802年；奥法之婿'),
    ('R004461', 'Ecgberht', None, 802, 839, KING, MON, 'probable', '802 – 839; also king of Mercia 829–830 (P00237)', '802—839年；829—830年兼麦西亚国王（P00237）'),
    ('R004462', 'Æthelwulf', None, 839, 858, KING, MON, 'probable', '839 – 858; his son Æthelbald held Wessex from his return from Rome (856), Æthelwulf the east', '839—858年；其子埃塞尔鲍尔德自其由罗马返回时（856年）起据威塞克斯，埃塞尔武尔夫据东部'),
    ('R004463', 'Æthelbald', None, 858, 860, KING, MON, 'probable', '858 – 860 (in Wessex from 855/856)', '858—860年（855/856年起据威塞克斯）'),
    ('R004464', 'Æthelberht', None, 860, 865, KING, MON, 'probable', '860 – 865', '860—865年'),
    ('R004465', 'Æthelred I', None, 865, 871, KING, MON, 'probable', '865 – 871', '865—871年'),
    ('R004466', 'Alfred the Great', None, 871, 899, KING, MON, 'probable', '871 – 899; king of the West Saxons, from c. 886 of the Anglo-Saxons', '871—899年；西撒克逊人之王，约886年起称盎格鲁-撒克逊人之王'),
    ('R004467', 'Edward the Elder', None, 899, 924, KING, MON, 'probable', '899 – 17 July 924', '899—924年7月17日'),
    ('R004468', 'Æthelstan', None, 924, 939, KING, MON, 'probable', '924/925 – 27 October 939; king of the English from 927', '924/925—939年10月27日；927年起称英格兰人之王'),
    ('R006927', 'Edmund I', None, 939, 946, KING, MON, 'probable', '939 – 26 May 946', '939—946年5月26日'),
    ('R006928', 'Eadred', None, 946, 955, KING, MON, 'probable', '946 – 23 November 955', '946—955年11月23日'),
    ('R006929', 'Eadwig', None, 955, 959, KING, MON, 'probable', '955 – 1 October 959; Mercia and Northumbria went to Edgar in 957', '955—959年10月1日；957年麦西亚与诺森布里亚归埃德加'),
    ('R006930', 'Edgar', None, 959, 975, KING, MON, 'probable', '959 – 8 July 975 (king north of the Thames from 957)', '959—975年7月8日（957年起为泰晤士河以北之王）', 'Edgar the Peaceful', '和平者埃德加'),
    ('R006931', 'Edward the Martyr', None, 975, 978, KING, MON, 'probable', '975 – 18 March 978, murdered at Corfe', '975—978年3月18日，于科夫遇害'),
    ('R006932', 'Æthelred the Unready', None, 978, 1013, KING, MON, 'probable', '978 – December 1013, fled to Normandy', '978—1013年12月，出奔诺曼底', 'Æthelred II', '埃塞尔雷德二世'),
    ('R006933', 'Sweyn Forkbeard', None, 1013, 1014, KING, MON, 'probable', 'acknowledged king December 1013 – 3 February 1014, also king of Denmark; under a year, not a gap (§3.3a)', '1013年12月—1014年2月3日被承认为王，兼丹麦国王；不足一年，不构成中断（§3.3a）'),
    ('R006934', 'Æthelred the Unready', None, 1014, 1016, KING, MON, 'probable', 'recalled 1014 – 23 April 1016', '1014年被召回—1016年4月23日', 'Æthelred II', '埃塞尔雷德二世'),
    ('R006935', 'Edmund Ironside', None, 1016, 1016, KING, MON, 'probable', '23 April – 30 November 1016; Wessex only after Alney', '1016年4月23日—11月30日；阿尔尼之约后仅领威塞克斯'),
    ('R006939', 'Edward the Confessor', None, 1042, 1066, KING, MON, 'probable', '8 June 1042 – 5 January 1066', '1042年6月8日—1066年1月5日'),
    ('R006940', 'Harold Godwinson', None, 1066, 1066, KING, MON, 'probable', '6 January – 14 October 1066, killed at Hastings; Edgar Ætheling, chosen after him, was never crowned', '1066年1月6日—10月14日，战死于黑斯廷斯；其后被推举之埃德加·艾特林未曾加冕', 'Harold II', '哈罗德二世')],
    W + ';' + TWX + ';' + TEN, LWES)

LMER = ('enwiki "List of monarchs of Mercia"', '英文维基“麦西亚君主列表”')
DEL('R004495', 'Peada: sub-king of the Middle Angles under Penda (653) and client king of southern Mercia under Oswiu (655–656), inside the gap (§3.3a, A.3)')
for rid, nm in [('R004514', 'Ceolwulf II'), ('R004515', 'Æthelred, Lord of the Mercians'), ('R004516', 'Æthelflæd'), ('R004517', 'Ælfwynn')]:
    DEL(rid, f'{nm}: after the end of the polity in 874 (D6 a); named in the span note')
RUN(MER, [
    ('R004492', 'Cearl', None, 606, 626, KING, MON, 'disputed', 'c. 606 – c. 626; named as king by Bede, not in the regnal lists', '约606—约626年；比德称其为王，不见于王表', CC_),
    ('R004493', 'Penda', None, 626, 655, KING, MON, 'probable', 'c. 626 – 15 November 655, killed at the Winwaed', '约626—655年11月15日，战死于温维德河', C_),
    ('R004494', 'Eowa', None, 635, 642, KING, MON, 'probable', 'c. 635 – 5 August 642, co-ruler, killed at Maserfield', '约635—642年8月5日，共治者，战死于马瑟菲尔德', C_),
    ('R004497', 'Wulfhere', None, 658, 675, KING, MON, 'probable', '658 – 675', '658—675年'),
    ('R004498', 'Æthelred I', None, 675, 704, KING, MON, 'probable', '675 – 704; abdicated to Bardney', '675—704年；退隐巴德尼'),
    ('R004499', 'Cœnred', None, 704, 709, KING, MON, 'probable', '704 – 709; abdicated and went to Rome', '704—709年；退位赴罗马'),
    ('R004500', 'Ceolred', None, 709, 716, KING, MON, 'probable', '709 – 716; Ceolwald (716), who may not have existed, is not entered', '709—716年；或不存在之凯奥尔瓦尔德（716年）未列入'),
    ('R004501', 'Æthelbald', None, 716, 757, KING, MON, 'probable', '716 – 757, murdered by his bodyguards', '716—757年，为其侍卫所杀'),
    ('R004502', 'Beornred', None, 757, 757, KING, MON, 'probable', '757, deposed by Offa', '757年，为奥法所废'),
    ('R004503', 'Offa', None, 757, 796, KING, MON, 'probable', '757 – 29 July 796', '757—796年7月29日'),
    ('R004504', 'Ecgfrith', None, 796, 796, KING, MON, 'probable', '29 July – December 796; consecrated co-king in 787', '796年7月29日—12月；787年已受膏为共治王'),
    ('R004505', 'Cœnwulf', None, 796, 821, KING, MON, 'probable', '796 – 821', '796—821年'),
    ('R004506', 'Ceolwulf I', None, 821, 823, KING, MON, 'probable', '821 – 823, deposed by Beornwulf', '821—823年，为贝奥恩伍尔夫所废'),
    ('R004507', 'Beornwulf', None, 823, 826, KING, MON, 'probable', '823 – 826, killed fighting the East Angles', '823—826年，与东盎格利亚人交战而死'),
    ('R004508', 'Ludeca', None, 826, 827, KING, MON, 'probable', '826 – 827, killed fighting the East Angles', '826—827年，与东盎格利亚人交战而死'),
    ('R004509', 'Wiglaf', None, 827, 829, KING, MON, 'probable', 'first reign 827 – 829, driven out by Ecgberht of Wessex', '第一次在位827—829年，为威塞克斯之埃格伯特所逐'),
    ('R004510', 'Ecgberht of Wessex', None, 829, 830, KING, MON, 'probable', 'king of Wessex, minted as king of Mercia at London 829 – 830; under a year, not a gap (§3.3a)', '威塞克斯国王，829—830年于伦敦以麦西亚国王之名铸币；不足一年，不构成中断（§3.3a）'),
    ('R004511', 'Wiglaf', None, 830, 839, KING, MON, 'probable', 'restored 830 – 839', '830—839年复位'),
    ('R004512', 'Beorhtwulf', None, 840, 852, KING, MON, 'probable', '840 – 852; Wigmund (c. 839–840, probably a co-ruler) and Wigstan (840, declined the kingship) are not entered', '840—852年；或为共治者之维格蒙德（约839—840年）与辞王位之维格斯坦（840年）未列入'),
    ('R004513', 'Burgred', None, 852, 874, KING, MON, 'probable', '852 – 874, driven out by the Danes, died in Rome', '852—874年，为丹麦人所逐，卒于罗马')],
    W + ';' + TMC, LMER)

LNOR = ('enwiki "List of monarchs of Northumbria"', '英文维基“诺森布里亚君主列表”')
RUN(NOR, [
    ('R004539', 'Ida', None, 547, 559, KING, MON, 'probable', '547 – 559 (Bede, Historia Brittonum: the first king of Bernicia)', '547—559年（比德；《不列颠人史》：伯尼西亚首位国王）'),
    ('R004540', 'Glappa', None, 559, 560, KING, MON, 'disputed', 'order and dates uncertain (559 – 560)', '次序与年代不确定（559—560年）', 'Clappa', '克拉帕'),
    ('R004541', 'Adda', None, 560, 568, KING, MON, 'disputed', 'order and dates uncertain (560 – 568); son of Ida', '次序与年代不确定（560—568年）；伊达之子'),
    ('R004542', 'Æthelric', None, 568, 572, KING, MON, 'disputed', 'order and dates uncertain (568 – 572); son of Ida', '次序与年代不确定（568—572年）；伊达之子'),
    ('R004543', 'Theodric', None, 572, 579, KING, MON, 'disputed', 'order and dates uncertain (572 – 579); fought Urien of Rheged (Historia Brittonum)', '次序与年代不确定（572—579年）；与雷吉德之尤里恩交战（《不列颠人史》）'),
    ('R004544', 'Frithuwald', None, 579, 585, KING, MON, 'disputed', 'order and dates uncertain (579 – 585)', '次序与年代不确定（579—585年）'),
    ('R004545', 'Hussa', None, 585, 593, KING, MON, 'disputed', 'order and dates uncertain (585 – 592/593)', '次序与年代不确定（585—592/593年）'),
    ('R004546', 'Æthelfrith', None, 593, 616, KING, MON, 'probable', 'c. 593 – 616; took Deira c. 604; killed on the Idle by Rædwald', '约593—616年；约604年取德伊勒；于艾德尔河为雷德瓦尔德所杀', C_),
    ('R004547', 'Edwin', None, 616, 633, KING, MON, 'probable', '616 – 12 October 633 (Bede; 632 in some reckonings), killed at Hatfield Chase; of the Deiran house, king of both', '616—633年10月12日（比德；一说632年），战死于哈特菲尔德；出自德伊勒王室，兼领二国'),
    ('R004548', 'Eanfrith', None, 633, 634, KING, MON, 'probable', 'late 633 – 634, in Bernicia; killed by Cadwallon', '633年末—634年，治伯尼西亚；为卡德瓦隆所杀'),
    (None, 'Osric', '奥斯里克', 633, 634, KING, MON, 'probable', 'late 633 – summer 634, in Deira; son of Æthelric of Deira; killed by Cadwallon', '633年末—634年夏，治德伊勒；德伊勒之埃塞尔里克之子；为卡德瓦隆所杀'),
    ('R004549', 'Oswald', None, 634, 642, KING, MON, 'probable', '634 – 5 August 642, killed at Maserfield by Penda', '634—642年8月5日，于马瑟菲尔德为彭达所杀'),
    ('R004550', 'Oswiu', None, 642, 670, KING, MON, 'probable', 'late 642 – 15 February 670; in Bernicia, over all Northumbria from 654/655', '642年末—670年2月15日；治伯尼西亚，654/655年起统治全诺森布里亚'),
    (None, 'Oswine', '奥斯温', 644, 651, KING, MON, 'probable', '644 – 20 August 651, in Deira; son of Osric; murdered on Oswiu\'s orders', '644—651年8月20日，治德伊勒；奥斯里克之子；奉奥斯维乌之命遇害'),
    (None, 'Œthelwald', '埃塞尔瓦尔德', 651, 655, KING, MON, 'disputed', '651 – 654/655, in Deira; son of Oswald; sided with Penda and withdrew before the Winwaed', '651—654/655年，治德伊勒；奥斯瓦尔德之子；附彭达，温维德河之役前撤离', E_),
    ('R005020', 'Ecgfrith', None, 670, 685, KING, MON, 'probable', 'February 670 – 20 May 685, killed at Nechtansmere', '670年2月—685年5月20日，战死于内克坦斯米尔'),
    ('R005021', 'Aldfrith', None, 685, 704, KING, MON, 'probable', 'May 685 – 14 December 704', '685年5月—704年12月14日'),
    ('R005022', 'Eadwulf I', None, 704, 705, KING, MON, 'probable', 'late 704 – early 705, usurper', '704年末—705年初，篡位者'),
    ('R005023', 'Osred I', None, 705, 716, KING, MON, 'probable', '705 – 716, killed', '705—716年，被杀'),
    ('R005024', 'Coenred', None, 716, 718, KING, MON, 'probable', '716 – 718', '716—718年'),
    ('R005025', 'Osric', None, 718, 729, KING, MON, 'probable', '718 – 9 May 729; son of Aldfrith', '718—729年5月9日；阿尔德弗里思之子'),
    ('R005026', 'Ceolwulf', None, 729, 731, KING, MON, 'probable', 'first reign 729 – 731, briefly deposed; Bede dedicated his History to him', '第一次在位729—731年，曾短暂被废；比德以其史献之'),
    (None, 'Ceolwulf', '凯奥尔武尔夫', 732, 737, KING, MON, 'probable', 'restored 732 – 737/738, abdicated to Lindisfarne', '732—737/738年复位，退隐林迪斯法恩'),
    ('R005027', 'Eadberht', None, 737, 758, KING, MON, 'probable', '737 – 758, abdicated to become a monk', '737—758年，退位为修士'),
    ('R005028', 'Oswulf', None, 758, 759, KING, MON, 'probable', '758 – 759, murdered by his household', '758—759年，为家仆所杀'),
    ('R005029', 'Æthelwald Moll', None, 759, 765, KING, MON, 'probable', '759 – 765, deposed', '759—765年，被废'),
    ('R005030', 'Alhred', None, 765, 774, KING, MON, 'probable', '765 – 774, deposed and exiled', '765—774年，被废流亡'),
    ('R005031', 'Æthelred I', None, 774, 779, KING, MON, 'probable', 'first reign 774 – 779, deposed', '第一次在位774—779年，被废'),
    ('R005032', 'Ælfwald I', None, 779, 788, KING, MON, 'probable', '779 – 23 September 788, murdered', '779—788年9月23日，遇害'),
    ('R005033', 'Osred II', None, 788, 790, KING, MON, 'probable', '788 – 790, deposed and exiled', '788—790年，被废流亡'),
    ('R005034', 'Æthelred I', None, 790, 796, KING, MON, 'probable', 'restored 790 – 18 April 796, murdered', '790—796年4月18日复位，遇害'),
    (None, 'Osbald', '奥斯鲍尔德', 796, 796, KING, MON, 'probable', '796, exiled after a reign of 27 days', '796年，在位27日后流亡'),
    ('R005035', 'Eardwulf', None, 796, 806, KING, MON, 'probable', 'first reign 14 May 796 – 806/808, deposed', '第一次在位796年5月14日—806/808年，被废', E_),
    ('R005036', 'Ælfwald II', None, 806, 808, KING, MON, 'probable', '806/808 – 808/810', '806/808—808/810年', CC_),
    ('R005037', 'Eardwulf', None, 808, 810, KING, MON, 'probable', 'restored 808 – 810 with Frankish and papal support', '808—810年借法兰克与教宗之助复位'),
    ('R005038', 'Eanred', None, 810, 841, KING, MON, 'probable', '810 – 840/841', '810—840/841年', E_),
    ('R005039', 'Æthelred II', None, 841, 844, KING, MON, 'probable', 'first reign 840/841 – 844, deposed', '第一次在位840/841—844年，被废', C_),
    ('R005040', 'Rædwulf', None, 844, 844, KING, MON, 'probable', '844, usurper, killed fighting the Vikings', '844年，篡位者，与维京人交战而死'),
    ('R005041', 'Æthelred II', None, 844, 849, KING, MON, 'probable', 'restored 844 – c. 848/849, murdered', '844—约848/849年复位，遇害', E_),
    ('R005042', 'Osberht', None, 849, 863, KING, MON, 'probable', 'c. 848/849 – 862/863, deposed in favour of Ælla', '约848/849—862/863年，被废而立埃拉', CC_),
    ('R005043', 'Ælla', None, 863, 867, KING, MON, 'probable', '862/863 – 21 March 867, killed by the Danes at York', '862/863—867年3月21日，于约克为丹麦人所杀', C_),
    (None, 'Osberht', '奥斯贝尔赫特', 867, 867, KING, MON, 'probable', 'joined Ælla against the Danes and was killed with him at York (21 March 867)', '与埃拉联合抗丹麦人，同死于约克（867年3月21日）')],
    W + ';' + TNB, LNOR)
RUN(DEI, [
    (None, 'Ælla', '埃勒', 560, 588, KING, MON, 'disputed', 'c. 560 – 588 (Chronicle); king of the Deiri in Bede\'s story of Gregory and the slaves (HE 2.1)', '约560—588年（编年史）；比德所记格雷戈里与奴童故事中之德伊勒人之王（《英吉利教会史》2.1）', C_),
    (None, 'Æthelric', '埃塞尔里克', 588, 604, KING, MON, 'disputed', 'c. 588 – 604; brother or kinsman of Ælla; father of Osric', '约588—604年；埃勒之弟或亲族；奥斯里克之父', CC_)],
    W + ';' + TNB, ('enwiki "List of monarchs of Northumbria" (Deira)', '英文维基“诺森布里亚君主列表”（德伊勒）'))

LEAN = ('enwiki "List of monarchs of East Anglia"', '英文维基“东盎格利亚君主列表”')
RUN(EAN, [
    ('R004724', 'Rædwald', None, 599, 624, KING, MON, 'probable', 'c. 599 – c. 624; imperium over the southern English (Bede)', '约599—约624年；统领南方英格兰人之霸权（比德）', CC_),
    ('R004725', 'Eorpwald', None, 624, 627, KING, MON, 'probable', 'c. 624 – 627/628, baptised, then murdered by Ricberht', '约624—627/628年，受洗，后为里克贝尔赫特所杀', CC_),
    ('R004726', 'Ricberht', None, 627, 630, KING, MON, 'disputed', 'c. 627 – c. 630, possible ruler, a pagan', '约627—约630年，或为统治者，信奉多神教', CC_),
    ('R004727', 'Sigeberht', None, 630, 634, KING, MON, 'probable', 'c. 629/630 – c. 634, abdicated to a monastery; later killed in battle with Penda', '约629/630—约634年，退隐修道院；后于对彭达之战中被杀', CC_),
    ('R004728', 'Ecgric', None, 630, 636, KING, MON, 'probable', 'c. 630 – c. 636, jointly with Sigeberht until c. 634; killed by Penda', '约630—约636年，约634年前与西格伯尔赫特共治；为彭达所杀', CC_),
    ('R004729', 'Anna', None, 636, 654, KING, MON, 'probable', 'c. 636 – 654, killed by Penda at Bulcamp; sheltered Cenwalh of Wessex', '约636—654年，于布尔坎普为彭达所杀；曾收容威塞克斯之肯瓦尔赫', C_),
    ('R004730', 'Æthelhere', None, 654, 655, KING, MON, 'probable', '654 – 15 November 655, killed at the Winwaed fighting for Penda', '654—655年11月15日，助彭达战死于温维德河'),
    ('R004731', 'Æthelwold', None, 655, 663, KING, MON, 'probable', '655 – 663/664', '655—663/664年', E_),
    ('R004732', 'Ealdwulf', None, 663, 713, KING, MON, 'probable', '663/664 – 713', '663/664—713年', C_),
    ('R004733', 'Ælfwald', None, 713, 749, KING, MON, 'probable', '713 – 749', '713—749年'),
    ('R004734', 'Beonna', None, 749, 760, KING, MON, 'probable', '749 – c. 760; minted silver pennies; joint king, of unknown origin', '749—约760年；铸银便士；共治之王，出身不明', E_),
    ('R004735', 'Alberht', None, 749, '', KING, MON, 'disputed', 'joint king in 749 (also called Æthelberht I); end unknown', '749年为共治之王（又称埃塞尔伯尔赫特一世）；终年不明', U_),
    ('R004736', 'Æthelberht II', None, 779, 794, KING, MON, 'probable', 'c. 779 – 20 May 794, beheaded on Offa\'s orders', '约779—794年5月20日，奉奥法之命被斩', C_),
    ('R004738', 'Eadwald', None, 796, 799, KING, MON, 'probable', 'c. 796 – c. 799, of unknown ancestry', '约796—约799年，世系不明', CC_),
    ('R004742', 'Æthelstan', None, 825, 845, KING, MON, 'probable', 'c. 825 – c. 845; led the revolt against Mercia', '约825—约845年；领导反抗麦西亚', CC_),
    ('R004743', 'Æthelweard', None, 845, 855, KING, MON, 'probable', 'c. 845 – 855', '约845—855年', C_),
    ('R004744', 'Edmund the Martyr', None, 855, 869, KING, MON, 'probable', '855 – 20 November 869, killed by the Danes', '855—869年11月20日，为丹麦人所杀')],
    W + ';' + TEA, LEAN)

LYOR = ('enwiki "List of monarchs of Northumbria" (Scandinavian kings) and "Scandinavian York"', '英文维基“诺森布里亚君主列表”（斯堪的纳维亚诸王）与“斯堪的纳维亚约克”')
RUN(YOR, [
    ('R005046', 'Halfdan Ragnarsson', None, 876, 877, KING, MON, 'probable', 'c. 875/876 – 877, expelled', '约875/876—877年，被逐'),
    ('R005047', 'Guthred', None, 883, 895, KING, MON, 'probable', 'c. 883 – 24 August 895; raised by the Danes and the community of St Cuthbert', '约883—895年8月24日；为丹麦人与圣卡斯伯特教团所立', C_),
    ('R005048', 'Sigefrith', None, 895, 900, KING, MON, 'probable', 'c. 895 – c. 900, known from coins and the Annals of St Neots', '约895—约900年，见于钱币与《圣尼茨年代记》', CC_),
    (None, 'Æthelwold', '埃塞尔沃尔德', 900, 902, KING, MON, 'disputed', 'c. 899/900 – 902; son of Æthelred I of Wessex, accepted as king by the Northumbrian Danes; killed at the Holme (December 902)', '约899/900—902年；威塞克斯之埃塞尔雷德一世之子，为诺森布里亚丹麦人奉为王；战死于霍姆（902年12月）', CC_),
    ('R005049', 'Cnut', None, 900, 905, KING, MON, 'disputed', 'c. 900 – c. 905, known from coins (CNVT REX)', '约900—约905年，见于钱币（CNVT REX）', CC_),
    (None, 'Halfdan II', '哈夫丹二世', 902, 910, KING, MON, 'disputed', 'c. 902 – 910, jointly with Eowils; killed at Tettenhall', '约902—910年，与埃奥维尔斯共治；战死于泰特诺尔', C_),
    (None, 'Eowils', '埃奥维尔斯', 902, 910, KING, MON, 'disputed', 'c. 902 – 910, jointly with Halfdan II; killed at Tettenhall', '约902—910年，与哈夫丹二世共治；战死于泰特诺尔', C_),
    ('R005050', 'Rægnald', None, 918, 921, KING, MON, 'probable', '918/919 – 921, of the Uí Ímair; victor at Corbridge', '918/919—921年，伊瓦尔家族；科布里奇之役胜者', 'Ragnall ua Ímair', '拉格纳尔·乌伊瓦尔', C_),
    ('R005051', 'Sigtrygg', None, 921, 927, KING, MON, 'probable', '921 – 927; married Æthelstan\'s sister (926)', '921—927年；娶埃塞尔斯坦之妹（926年）', 'Sihtric Cáech', '西赫特里克·卡厄赫'),
    (None, 'Guthfrith', '古斯弗里斯', 927, 927, KING, MON, 'probable', '927, king of Dublin, expelled from York by Æthelstan after a few months', '927年，都柏林国王，数月后为埃塞尔斯坦逐出约克'),
    ('R005053', 'Olaf Guthfrithson', None, 939, 941, KING, MON, 'probable', '939 – 941; also king of Dublin; regained the Five Boroughs', '939—941年；兼都柏林国王；收复五镇'),
    ('R005054', 'Olaf Sihtricson', None, 941, 944, KING, MON, 'probable', 'first reign 941 – 943/944, with Ragnall from 943; expelled by Edmund', '第一次在位941—943/944年，943年起与拉格纳尔并立；为埃德蒙所逐', 'Amlaíb Cuarán', '阿姆莱布·夸兰'),
    (None, 'Ragnall Guthfrithson', '拉格纳尔·古斯弗里松', 943, 944, KING, MON, 'probable', '943 – 944, expelled by Edmund', '943—944年，为埃德蒙所逐'),
    ('R005055', 'Eric Bloodaxe', None, 947, 948, KING, MON, 'probable', 'first reign 947 – 948, chosen by the Northumbrians and Archbishop Wulfstan', '第一次在位947—948年，为诺森布里亚人与伍尔夫斯坦大主教所推'),
    ('R005056', 'Olaf Sihtricson', None, 949, 952, KING, MON, 'probable', 'restored 949 – 952', '949—952年复位', 'Amlaíb Cuarán', '阿姆莱布·夸兰'),
    ('R005057', 'Eric Bloodaxe', None, 952, 954, KING, MON, 'probable', 'restored 952 – 954, expelled and killed at Stainmore', '952—954年复位，被逐，殁于斯坦莫尔')],
    W + ';' + TNB, LYOR)
RUN(DEA, [
    ('R004747', 'Guthrum', None, 880, 890, KING, MON, 'probable', '880 – 890; baptised Æthelstan (878); minted coins as king', '880—890年；受洗名埃塞尔斯坦（878年）；以国王之名铸币', 'Æthelstan', '埃塞尔斯坦'),
    ('R004748', 'Eohric', None, 890, 902, KING, MON, 'probable', '890 – December 902, killed at the Holme', '890—902年12月，战死于霍姆'),
    ('R004749', 'Æthelwold', None, 902, 902, KING, MON, 'disputed', '902, the West Saxon ætheling accepted as king by the Danes; killed at the Holme', '902年，为丹麦人奉为王之西撒克逊王子；战死于霍姆'),
    ('R004750', 'Guthrum II', None, 902, 917, KING, MON, 'disputed', '902 – 917; known only from later sources; the Danish king killed at Tempsford (917) is unnamed in the Chronicle', '902—917年；仅见于后世史料；编年史未记战死于坦普斯福德（917年）之丹麦国王之名', CC_)],
    W + ';' + TEA, LEAN)
RUN(ADK, [
    ('R006936', 'Cnut', None, 1016, 1035, KING, MON, 'probable', '30 November 1016 – 12 November 1035; also king of Denmark and Norway', '1016年11月30日—1035年11月12日；兼丹麦与挪威国王', 'Cnut the Great', '克努特大帝'),
    ('R006937', 'Harold Harefoot', None, 1035, 1037, REGT, REG, 'probable', 'regent for the absent Harthacnut, 1035 – 1037', '1035—1037年为不在国内之哈德克努特摄政'),
    (None, 'Harold Harefoot', '飞毛腿哈罗德', 1037, 1040, KING, MON, 'probable', 'king 1037 – 17 March 1040', '1037—1040年3月17日为王', 'Harold I', '哈罗德一世'),
    (None, 'Harthacnut', '哈德克努特', 1035, 1037, KING, MON, 'probable', 'recognised as king in Wessex 1035 – 1037 while he stayed in Denmark; set aside for Harold', '1035—1037年于威塞克斯被承认为王而身在丹麦；被弃而立哈罗德', 'Hardicanute', '哈撒克努特'),
    ('R006938', 'Harthacnut', '哈德克努特', 1040, 1042, KING, MON, 'probable', '17 March 1040 – 8 June 1042; also king of Denmark (U0022)', '1040年3月17日—1042年6月8日；兼丹麦国王（U0022）', 'Hardicanute', '哈撒克努特')],
    W + ';' + TEN, ('enwiki "List of English monarchs"', '英文维基“英格兰君主列表”'))
left = sorted(LEG_RIDS - USED)
assert not left, left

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
CATH, PAG, NPAG, OFF, GT, REL, LANG, ETH, CAP = ('rel.catholicism', 'rel.anglo_saxon_paganism', 'rel.germanic_paganism', 'official', 'government_type',
                                               'religion', 'language', 'ethnic_group', 'capital')
GMON, OE, ON, LAT, AS_, DAN, NOR_ = 'gov.mon', 'lang.old_english', 'lang.old_norse', 'lang.latin', 'eth.anglo_saxon', 'eth.dane', 'eth.norse'
def common(pid, gt_en, gt_zh, conv=None, conv_en='', conv_zh='', lat=True):
    A(pid, GT, GMON, '', N_, N_, T, gt_en, gt_zh)
    if conv:
        A(pid, REL, PAG, OFF, N_, conv, F, 'Anglo-Saxon paganism before the royal conversion', '王室皈依前之盎格鲁-撒克逊多神教')
        A(pid, REL, CATH, OFF, conv, N_, T, conv_en, conv_zh)
    A(pid, LANG, OE, OFF, N_, N_, T, 'Old English, the language of the laws and charters', '古英语，法律与特许状之语言')
    if lat:
        A(pid, LANG, LAT, 'liturgical', conv, N_, F, 'Latin, the language of the Church and of most charters', '拉丁语，教会与多数特许状之语言')
common(KEN, 'Kings of the Oiscingas, at times two at once in east and west Kent', '奥伊斯金加家族诸王，时有东西肯特二王并立', 597, 'Catholic from Æthelberht I\'s baptism by Augustine (c. 597)', '自埃塞尔贝特一世受奥古斯丁洗礼（约597年）起为天主教')
A(KEN, ETH, AS_, 'ruling', N_, N_, T, 'Jutes and Saxons, with Frankish ties', '朱特人与撒克逊人，与法兰克有联系')
A(KEN, CAP, 'place.cantwareburh', 'seat', N_, N_, T, 'Canterbury, Æthelberht\'s seat and the archbishopric', '坎特伯雷，埃塞尔贝特之驻地与大主教座')
common(SUS, 'Kings, mostly ruling jointly, and ealdormen (685–686)', '诸王多共治，另有郡长（685—686年）', 681, 'Catholic from Wilfrid\'s mission (681); Æthelwealh was baptised in Mercia before', '自威尔弗里德传教（681年）起为天主教；埃塞尔韦阿尔赫此前已于麦西亚受洗')
A(SUS, ETH, AS_, 'ruling', N_, N_, T, 'South Saxons', '南撒克逊人')
A(SUS, CAP, 'place.selsey', 'seat', 681, N_, T, 'Selsey, Wilfrid\'s see; the royal residence (perhaps Kingsham by Chichester) is unrecorded', '塞尔西，威尔弗里德之主教座；王室驻地（或为奇切斯特旁之金舍姆）无记载', cert='disputed')
A(ESS, GT, GMON, '', N_, N_, T, 'Kings ruling jointly, under Kentish, Mercian and East Anglian overlords', '诸王共治，受肯特、麦西亚与东盎格利亚宗主')
A(ESS, REL, CATH, OFF, N_, 616, F, 'Catholic under Sæberht and Mellitus', '萨伯尔赫特与梅利图斯时为天主教')
A(ESS, REL, PAG, OFF, 616, 653, F, 'Sæberht\'s sons returned to paganism and expelled Mellitus (616)', '萨伯尔赫特诸子复归多神教并逐梅利图斯（616年）')
A(ESS, REL, CATH, OFF, 653, N_, T, 'Catholic again from Cedd\'s mission (653); Sighere\'s apostasy in 664–665 was brief', '自塞德传教（653年）起复为天主教；西格尔于664—665年背教为时甚短')
A(ESS, LANG, OE, OFF, N_, N_, T, 'Old English', '古英语')
A(ESS, LANG, LAT, 'liturgical', N_, N_, F, 'Latin, the language of the Church and the charters', '拉丁语，教会与特许状之语言')
A(ESS, ETH, AS_, 'ruling', N_, N_, T, 'East Saxons', '东撒克逊人')
A(ESS, CAP, 'place.london', 'seat', N_, N_, T, 'London, the see of Mellitus and a royal centre until Mercia took it in the 8th century', '伦敦，梅利图斯之主教座，8世纪归麦西亚前为王家中心', cert='disputed')
common(WES, 'Kings of the house of Cerdic (the Gewisse), from 927 kings of the English with the witan, shires and ealdormen', '彻迪克王室（格维塞人）诸王，927年起为英格兰人之王，设贤人会议、郡与郡长', 635, 'Catholic from Cynegils\'s baptism at Dorchester (635)', '自辛内吉尔斯于多切斯特受洗（635年）起为天主教')
A(WES, ETH, AS_, 'ruling', N_, 927, T, 'West Saxons', '西撒克逊人')
A(WES, ETH, 'eth.english', 'ruling', 927, N_, F, 'The English (Angelcynn) of the united kingdom', '统一王国之英格兰人')
A(WES, CAP, 'place.winchester', 'seat', N_, N_, T, 'Winchester, the West Saxon see from c. 660 and the chief royal centre, with an itinerant court (Dorchester-on-Thames the first see; London and Westminster under Edward the Confessor)', '温切斯特，约660年起为西撒克逊主教座及主要王家中心，宫廷巡行（泰晤士河畔多切斯特为最早之主教座；忏悔者爱德华时为伦敦与威斯敏斯特）', cert='disputed')
common(MER, 'Kings of the Iclingas and later of rival lines (the B-, C- and W-kings)', '伊克林加家族诸王及其后诸支（B、C、W诸王）', 658, 'Catholic from Wulfhere (658); Peada had been baptised in 653', '自伍尔夫希尔（658年）起为天主教；皮亚达已于653年受洗')
A(MER, ETH, AS_, 'ruling', N_, N_, T, 'Mercians (the Angles of the Middle Trent)', '麦西亚人（特伦特河中游之盎格鲁人）')
A(MER, CAP, 'place.tamworth', 'seat', N_, N_, T, 'Tamworth, the chief royal residence (Offa\'s palace); Lichfield the see', '塔姆沃思，主要王室驻地（奥法之宫）；利奇菲尔德为主教座')
common(NOR, 'Kings of the Bernician and Deiran houses, often deposed or killed after 758', '伯尼西亚与德伊勒王室诸王，758年后屡遭废杀', 627, 'Catholic from Edwin\'s baptism at York (627); a pagan reaction in 633–634; Irish monks from Iona at Lindisfarne (635) until Whitby (664)', '自埃德温于约克受洗（627年）起为天主教；633—634年多神教回潮；635年起爱奥那之爱尔兰修士驻林迪斯法恩，至惠特比（664年）')
A(NOR, ETH, AS_, 'ruling', N_, N_, T, 'Angles of Bernicia and Deira over a Brittonic population', '伯尼西亚与德伊勒之盎格鲁人统治布立吞居民')
A(NOR, CAP, 'place.bamburgh', 'seat', N_, 627, T, 'Bamburgh (Bebbanburh), the Bernician royal fortress', '班堡，伯尼西亚王室要塞')
A(NOR, CAP, 'place.eoforwic', 'seat', 627, N_, F, 'York, Edwin\'s baptismal church and the see, with Bamburgh still a royal fortress', '约克，埃德温受洗之教堂与主教座，班堡仍为王室要塞', cert='disputed')
common(DEI, 'Kings of the Deiri (Ælla\'s house)', '德伊勒人诸王（埃勒王室）', None, lat=False)
A(DEI, REL, PAG, OFF, N_, N_, T, 'Anglo-Saxon paganism (Edwin\'s high priest Coifi at Goodmanham)', '盎格鲁-撒克逊多神教（埃德温之大祭司科伊菲于古德曼汉姆）')
A(DEI, ETH, AS_, 'ruling', N_, N_, T, 'Angles over a Brittonic population', '盎格鲁人统治布立吞居民')
A(DEI, CAP, 'place.eoforwic', 'seat', N_, N_, T, 'York, perhaps with Catterick', '约克，或兼卡特里克', cert='disputed')
common(EAN, 'Kings of the Wuffingas, later of unknown descent', '乌芬加家族诸王，其后世系不明', 630, 'Catholic from Sigeberht and Bishop Felix (c. 630); Rædwald kept a pagan and a Christian altar', '自西格伯尔赫特与费利克斯主教（约630年）起为天主教；雷德瓦尔德兼设多神教与基督教祭坛')
A(EAN, ETH, AS_, 'ruling', N_, N_, T, 'East Angles', '东盎格利亚人')
A(EAN, CAP, 'place.rendlesham', 'seat', N_, N_, T, 'Rendlesham, the royal vill named by Bede', '伦德尔沙姆，比德所记之王室庄园', cert='disputed')
A(YOR, GT, GMON, '', N_, N_, T, 'Scandinavian kings chosen by the army and the Northumbrians, with the archbishop of York', '由军队与诺森布里亚人推举之斯堪的纳维亚诸王，约克大主教参与其间')
A(YOR, REL, CATH, OFF, N_, N_, T, 'Christian archbishopric and population; Guthred and later kings were Christian, with pagan Norse practice among the settlers', '基督教大主教区与居民；古斯雷德及其后诸王信基督教，定居者中仍有北欧多神教习俗')
A(YOR, REL, NPAG, 'minor', N_, N_, F, 'Norse paganism among the settlers and some kings (Sigtrygg, Olaf Guthfrithson)', '定居者与部分国王（西格特里格、奥拉夫·古斯弗里松）之北欧多神教', cert='disputed')
A(YOR, LANG, OE, OFF, N_, N_, T, 'Old English, the language of the majority and the Church', '古英语，多数居民与教会之语言')
A(YOR, LANG, ON, 'minor', N_, N_, F, 'Old Norse, spoken by the settlers and the kings', '古诺斯语，定居者与诸王所操')
A(YOR, ETH, DAN, 'ruling', N_, 910, T, 'Danish kings and army', '丹麦诸王与军队')
A(YOR, ETH, 'eth.norse_gael', 'ruling', 918, N_, F, 'Norse-Gaelic kings of the Uí Ímair from Dublin (and the Norwegian Eric)', '来自都柏林之伊瓦尔家族诺斯-盖尔诸王（及挪威人埃里克）')
A(YOR, CAP, 'place.eoforwic', 'seat', N_, N_, T, 'York (Jórvík)', '约克（约维克）')
A(DEA, GT, GMON, '', N_, N_, T, 'Danish kings over the army and the settled land', '丹麦诸王统领军队与定居之地')
A(DEA, REL, CATH, OFF, N_, N_, T, 'Guthrum was baptised (878); pagan practice among the settlers', '古斯鲁姆受洗（878年）；定居者中仍有多神教习俗')
A(DEA, LANG, OE, OFF, N_, N_, T, 'Old English, the language of the majority', '古英语，多数居民之语言')
A(DEA, LANG, ON, 'minor', N_, N_, F, 'Old Norse, spoken by the Danish settlers', '古诺斯语，丹麦定居者所操')
A(DEA, ETH, DAN, 'ruling', N_, N_, T, 'Danish kings and army over the East Angles', '丹麦诸王与军队统治东盎格利亚人')
A(DEA, CAP, 'place.thetford', 'seat', N_, N_, T, 'Thetford, the Danish winter camp of 869–870 and chief town', '塞特福德，869—870年丹麦冬营与主要城镇', cert='disputed')
A(ADK, GT, GMON, '', N_, N_, T, 'Danish kings ruling through English law, the witan and earls (Godwin, Leofric, Siward)', '丹麦诸王依英格兰法律、贤人会议与伯爵（戈德温、利奥弗里克、西沃德）治理')
A(ADK, REL, CATH, OFF, N_, N_, T, 'Catholic; Cnut\'s pilgrimage to Rome (1027)', '天主教；克努特赴罗马朝圣（1027年）')
A(ADK, LANG, OE, OFF, N_, N_, T, 'Old English, the language of law and writs', '古英语，法律与令状之语言')
A(ADK, LANG, ON, 'minor', N_, N_, F, 'Old Norse at court and among the housecarls', '宫廷与亲兵中之古诺斯语')
A(ADK, ETH, DAN, 'ruling', N_, N_, T, 'Danish kings over the English', '丹麦诸王统治英格兰人')
A(ADK, CAP, 'place.winchester', 'seat', N_, N_, T, 'Winchester, where Cnut and Harthacnut were buried', '温切斯特，克努特与哈德克努特葬于此')
for pl in ('place.dunwich', 'place.londinium', 'place.wintanceaster'):
    if not any(pl in (x.get('value_id', ''), x.get('place_id', '')) for t in ('polity_attributes', 'events') for x in d.t[t]):
        d.delete_term('places', pl, reason='left unused after the B2 attributes (V12)', source=W)
if not any(r['title_id'] == 'title.lady' for r in d.t['rulers']):
    d.delete_term('titles', 'title.lady', reason='left unused after the Lady of the Mercians rows went with D6 a (V12)', source=W)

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
RO = ('rough order of magnitude; England had perhaps 1–1.5 million people around 700 and about 2 million in 1086', '粗略量级；英格兰约700年或有100万至150万人，1086年约200万人')
MEAS = {
    KEN: [G(4.3, 520, 'Kingdom of Kent', '490–533', 0.05, 550, *EST(550, '0.05', RO[0], RO[1])),
          G(4.1, 650, 'Kingdom of Kent', '534–691', 0.07, 650, *EST(650, '0.07', RO[0], RO[1])),
          G(4.2, 750, 'Kingdom of Kent', '741–754', 0.075, 750, *EST(750, '0.075', RO[0], RO[1])),
          E(*AE_(797, '4.2', 'Kent as in the 750s; no Cliopatria polygon after 762', '同750年代之肯特；762年后Cliopatria无图'), 0.09, 797, *EST(797, '0.09', RO[0], RO[1]))],
    SUS: [G(5.7, 500, 'Kingdom of Sussex', '490–691', 0.03, 550, *EST(550, '0.03', RO[0], RO[1])),
          E(*AE_(680, '6.3', 'Sussex with the Isle of Wight given to Æthelwealh by Wulfhere', '萨塞克斯连同伍尔夫希尔赐予埃塞尔韦阿尔赫之怀特岛'), 0.04, 680, *EST(680, '0.04', 'Bede counts 7,000 hides; ' + RO[0], '比德计7000海德；' + RO[1])),
          G(5.7, 740, 'Kingdom of Sussex', '718–762', 0.045, 740, *EST(740, '0.045', RO[0], RO[1]))],
    ESS: [G(4.0, 610, 'Kingdom of Essex', '534–627', 0.048, 610, *EST(610, '0.048', RO[0], RO[1])),
          G(4.05, 662, 'Kingdom of Essex', '661–665', 0.055, 670, *EST(670, '0.055', RO[0], RO[1]), aen='Cliopatria draws the same 4.0 polygon throughout; London and Middlesex were often held by others.', azh='Cliopatria始终绘同一4.0多边形；伦敦与米德尔塞克斯常为他国所据。'),
          E(*AE_(750, '3.6', 'Essex without London and Middlesex, taken by Mercia; no Cliopatria polygon after 665', '失伦敦与米德尔塞克斯于麦西亚后之埃塞克斯；665年后Cliopatria无图'), 0.05, 750, *EST(750, '0.05', RO[0], RO[1]))],
    WES: [G(16.0, 600, 'Kingdom of Wessex', '587–627', 0.1, 600, *EST(600, '0.1', RO[0], RO[1])),
          G(15.9, 660, 'Kingdom of Wessex', '628–665', 0.12, 660, *EST(660, '0.12', RO[0], RO[1])),
          G(26.2, 730, 'Kingdom of Wessex', '718–740', 0.25, 730, *EST(730, '0.25', RO[0], RO[1])),
          G(36.0, 850, 'Kingdom of Wessex', '840–874', 0.45, 850, *EST(850, '0.45', 'with Kent, Sussex, Surrey and Essex; ' + RO[0], '含肯特、萨塞克斯、萨里与埃塞克斯；' + RO[1])),
          G(58.7, 900, 'Kingdom of Wessex', '899–910', 0.75, 900, *EST(900, '0.75', 'with English Mercia; ' + RO[0], '含英格兰麦西亚；' + RO[1])),
          G(123.9, 955, 'Kingdom of England', '947–959', 1.3, 955, *EST(955, '1.3', RO[0], RO[1])),
          G(132.9, 1000, 'Kingdom of England', '980–1014', 1.6, 1000, *EST(1000, '1.6', RO[0], RO[1])),
          G(132.8, 1060, 'Kingdom of England', '1056–1065', 1.9, 1060, *EST(1060, '1.9', 'Domesday Book (1086) suggests 1.7–2.25 million', '末日审判书（1086年）示约170万至225万'))],
    MER: [G(23.9, 610, 'Kingdom of Mercia', '577–616', 0.15, 610, *EST(610, '0.15', RO[0], RO[1])),
          G(37.6, 650, 'Kingdom of Mercia', '647–655', 0.22, 650, *EST(650, '0.22', 'with Penda\'s tributaries; ' + RO[0], '含彭达之附庸；' + RO[1])),
          G(41.4, 675, 'Kingdom of Mercia', '666–681', 0.28, 675, *EST(675, '0.28', RO[0], RO[1])),
          G(56.2, 775, 'Kingdom of Mercia', '772–782', 0.45, 775, *EST(775, '0.45', 'with Lindsey, the Hwicce, Middlesex and Kent under direct rule at times; ' + RO[0], '时直接统治林齐、赫威赛、米德尔塞克斯与肯特；' + RO[1])),
          G(48.4, 850, 'Kingdom of Mercia', '840–859', 0.4, 850, *EST(850, '0.4', RO[0], RO[1]))],
    NOR: [G(10.5, 580, 'Kingdom of Bernicia', '555–611', 0.055, 580, *EST(580, '0.055', RO[0], RO[1])),
          G(30.8, 630, 'Kingdom of Northumbria', '626–632', 0.17, 630, *EST(630, '0.17', 'Bernicia and Deira; ' + RO[0], '伯尼西亚与德伊勒；' + RO[1])),
          G(35.8, 645, 'Kingdom of Northumbria', '644–646', 0.18, 645, *EST(645, '0.18', RO[0], RO[1]), aen='The kingdom was divided between Bernicia and Deira for part of the phase.', azh='本阶段部分时期王国分为伯尼西亚与德伊勒。'),
          G(47.8, 670, 'Kingdom of Northumbria', '661–681', 0.24, 670, *EST(670, '0.24', 'with Lothian, Rheged and Elmet; ' + RO[0], '含洛锡安、雷吉德与埃尔梅特；' + RO[1]), aen='The 656–660 polygon (85.4) includes Mercia under Oswiu.', azh='656—660年多边形（85.4）含奥斯维乌治下之麦西亚。'),
          G(44.1, 720, 'Kingdom of Northumbria', '705–749', 0.26, 720, *EST(720, '0.26', RO[0], RO[1])),
          G(43.7, 800, 'Kingdom of Northumbria', '750–865', 0.27, 800, *EST(800, '0.27', RO[0], RO[1]))],
    DEI: [G(13.0, 580, 'Kingdom of Deira', '555–591', 0.06, 580, *EST(580, '0.06', RO[0], RO[1]))],
    EAN: [G(12.4, 620, 'Kingdom of East Anglia', '534–665', 0.1, 620, *EST(620, '0.1', RO[0], RO[1])),
          G(12.5, 700, 'Kingdom of East Anglia', '666–799', 0.12, 700, *EST(700, '0.12', 'Bede counts 7,000 hides; ' + RO[0], '比德计7000海德；' + RO[1])),
          E(*AE_(770, '12.45', 'as Cliopatria\'s 666–799 polygon (12.5) less the Mercian-held fens', '同Cliopatria 666—799年多边形（12.5），除去麦西亚所据之沼泽地'), 0.13, 770, *EST(770, '0.13', RO[0], RO[1])),
          E(*AE_(797, '12.3', 'the kingdom as before Offa\'s conquest', '同奥法征服前之王国'), 0.125, 797, *EST(797, '0.125', RO[0], RO[1])),
          G(12.5, 850, 'Kingdom of East Anglia', '840–865', 0.14, 850, *EST(850, '0.14', RO[0], RO[1]))],
    YOR: [E(*AE_(890, '24.5', 'Yorkshire between the Tees and the Humber; Cliopatria\'s "Danelaw" (54.5) covers all the Danish lands', '提斯河与亨伯河间之约克郡；Cliopatria之“Danelaw”（54.5）涵盖全部丹麦领地'), 0.14, 890, *EST(890, '0.14', RO[0], RO[1])),
          E(*AE_(920, '26', 'York with lands west of the Pennines under Rægnald', '拉格纳尔德时约克连同奔宁山以西之地'), 0.16, 920, *EST(920, '0.16', RO[0], RO[1])),
          G(16.5, 940, 'Danelaw', '936–946', 0.13, 940, *EST(940, '0.13', 'the Five Boroughs held 940–942; ' + RO[0], '940—942年据五镇；' + RO[1]), aen='Cliopatria\'s "Danelaw" from 922 draws the kingdom of York.', azh='Cliopatria 922年起之“Danelaw”所绘为约克王国。'),
          G(16.6, 950, 'Danelaw', '947–959', 0.11, 950, *EST(950, '0.11', RO[0], RO[1]))],
    DEA: [E(*AE_(895, '14', 'East Anglia, probably with Essex; part of Cliopatria\'s "Danelaw" (54.5)', '东盎格利亚，或含埃塞克斯；Cliopatria“Danelaw”（54.5）之一部'), 0.16, 895, *EST(895, '0.16', RO[0], RO[1]))],
    ADK: [G(132.95, 1020, 'Kingdom of England', '980–1014', 1.75, 1020, *EST(1020, '1.75', RO[0], RO[1]), aen='Cliopatria draws the North Sea Empire (215.6 with Denmark) for 1018–1039; England alone is taken from the 980–1014 polygon.', azh='Cliopatria 1018—1039年绘北海帝国（含丹麦215.6）；英格兰单独之面积取980—1014年多边形。'),
          E(*AE_(1040, '133', 'England alone; Cliopatria\'s "Denmark-England" (215.7) includes Denmark', '仅英格兰；Cliopatria之“Denmark-England”（215.7）含丹麦'), 1.8, 1040, *EST(1040, '1.8', RO[0], RO[1]))]}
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
mark('E04014', WES, 'end')                                      # Danish conquest of England (1013–1016)
EVS = [
    ('Gregorian mission to Kent', '格雷戈里传教团至肯特', 'evt.conversion', 597, 597, [(KEN, 'party', PH_)],
     'Augustine and some forty monks sent by Pope Gregory I landed in Thanet and were received by Æthelberht I, who was baptised and gave them Canterbury.',
     '教宗格雷戈里一世所遣奥古斯丁及约四十名修士登陆萨尼特，为埃塞尔贝特一世接待；国王受洗，并以坎特伯雷予之。'),
    ('Battle of Otford', '奥特福德之役', 'evt.battle', 776, 776, [(KEN, 'party', ''), (MER, 'party', '')],
     'The men of Kent fought the Mercians at Otford; Ecgberht II afterwards issued charters without reference to Offa until c. 785.',
     '肯特人与麦西亚人战于奥特福德；此后至约785年埃克格贝尔赫特二世颁特许状不再提及奥法。', {'certainty': 'disputed'}),
    ('Mercian annexation of Kent', '麦西亚并吞肯特', 'evt.annexation', 785, 785, [(KEN, 'party', 'end'), (MER, 'party', '')],
     'Offa of Mercia set aside the Kentish kings and ruled Kent directly, granting land there in his own name (785–796).',
     '麦西亚之奥法废黜肯特诸王，直接统治肯特，以己名于该地赐地（785—796年）。'),
    ('Revolt of Eadberht Præn', '伊德贝尔赫特·普伦之起事', 'evt.revolt', 796, 796, [(KEN, 'party', 'start'), (MER, 'party', '')],
     'At Offa\'s death the men of Kent took the exile Eadberht Præn as king; Archbishop Æthelhard fled.',
     '奥法卒，肯特人立流亡者伊德贝尔赫特·普伦为王；大主教埃塞尔哈德出奔。'),
    ('Mercian reconquest of Kent', '麦西亚收复肯特', 'evt.invasion', 798, 798, [(KEN, 'party', 'end'), (MER, 'party', '')],
     'Coenwulf of Mercia, with Pope Leo III\'s approval, ravaged Kent, captured Eadberht Præn and led him bound into Mercia; his brother Cuthred was made king of Kent.',
     '麦西亚之琴伍尔夫经教宗利奥三世准许蹂躏肯特，俘伊德贝尔赫特·普伦缚归麦西亚；以其弟库斯雷德为肯特国王。'),
    ('West Saxon conquest of Sussex', '西撒克逊征服萨塞克斯', 'evt.invasion', 685, 686, [(SUS, 'party', 'end'), (WES, 'party', '')],
     'Cædwalla killed Æthelwealh (c. 685), was driven out by the ealdormen Berthun and Andhun, then returned as king of Wessex, killed Berthun and subjected the province (Bede, HE 4.15).',
     '卡德瓦拉杀埃塞尔韦阿尔赫（约685年），为郡长贝尔苏恩与安德胡恩所逐，后以威塞克斯国王身份复来，杀贝尔苏恩并征服该省（比德《英吉利教会史》4.15）。'),
    ('Mercian subjection of Sussex', '麦西亚征服萨塞克斯', 'evt.annexation', 771, 772, [(SUS, 'party', 'end'), (MER, 'party', '')],
     'Offa subdued the Hæstingas (771); in 772 the South Saxon kings attest his charter as duces (S 108).',
     '奥法平黑斯廷斯人（771年）；772年南撒克逊诸王以公爵身份署其特许状（S 108）。'),
    ('Mission of Cedd to the East Saxons', '塞德向东撒克逊人传教', 'evt.conversion', 653, 653, [(ESS, 'party', PH_)],
     'Sigeberht the Good, baptised at Oswiu\'s court, brought Cedd from Northumbria; Cedd founded churches at Bradwell and Tilbury and was consecrated bishop of the East Saxons.',
     '于奥斯维乌宫廷受洗之善者西格伯尔赫特自诺森布里亚迎塞德；塞德于布拉德韦尔与蒂尔伯里建堂，受祝圣为东撒克逊主教。'),
    ('Reduction of Essex to a Mercian ealdormanry', '埃塞克斯降为麦西亚之郡', 'evt.annexation', 811, 812, [(ESS, 'party', 'end'), (MER, 'party', '')],
     'Sigered of Essex, styled king in 798–811, appears as subregulus (811) and dux (812) in Coenwulf\'s charters.',
     '798—811年称王之埃塞克斯的西格雷德，于琴伍尔夫之特许状中称副王（811年）与公爵（812年）。'),
    ('Battle of the Winwaed', '温维德河之役', 'evt.battle', 655, 655, [(MER, 'party', 'end'), (NOR, 'party', PH_), (EAN, 'party', '')],
     'Oswiu of Bernicia defeated and killed Penda of Mercia and his ally Æthelhere of East Anglia (15 November 655) and took Mercia.',
     '伯尼西亚之奥斯维乌击杀麦西亚之彭达及其盟友东盎格利亚之埃塞尔希尔（655年11月15日），并取麦西亚。'),
    ('Mercian revolt against Oswiu', '麦西亚反抗奥斯维乌', 'evt.revolt', 658, 658, [(MER, 'party', 'start'), (NOR, 'party', '')],
     'The Mercian ealdormen Immin, Eafa and Eadberht rebelled, drove out Oswiu\'s officials and raised Wulfhere as king (Bede, HE 3.24).',
     '麦西亚郡长伊明、伊阿法与伊德贝尔赫特起事，逐奥斯维乌之官吏，拥立伍尔夫希尔为王（比德《英吉利教会史》3.24）。'),
    ('Battle of Ellendun', '埃伦敦之役', 'evt.battle', 825, 825, [(WES, 'party', ''), (MER, 'party', '')],
     'Ecgberht of Wessex defeated Beornwulf of Mercia at Ellendun (Wroughton); Kent, Surrey, Sussex and Essex submitted to Wessex.',
     '威塞克斯之埃格伯特于埃伦敦（劳顿）击败麦西亚之贝奥恩伍尔夫；肯特、萨里、萨塞克斯与埃塞克斯归附威塞克斯。'),
    ('East Anglian revolt against Mercia', '东盎格利亚反抗麦西亚', 'evt.revolt', 825, 827, [(EAN, 'party', 'start'), (MER, 'party', '')],
     'After Ellendun the East Angles sought Ecgberht\'s protection and killed Beornwulf (826) and Ludeca (827) of Mercia; Æthelstan minted as king.',
     '埃伦敦之役后东盎格利亚人求埃格伯特保护，杀麦西亚之贝奥恩伍尔夫（826年）与卢德卡（827年）；埃塞尔斯坦以国王之名铸币。'),
    ('West Saxon conquest of Mercia', '西撒克逊征服麦西亚', 'evt.annexation', 829, 830, [(MER, 'party', ''), (WES, 'party', '')],
     'Ecgberht drove out Wiglaf and minted as king of Mercia at London; the Northumbrians submitted at Dore; Wiglaf regained Mercia in 830.',
     '埃格伯特逐维格拉夫，于伦敦以麦西亚国王之名铸币；诺森布里亚人于多尔归附；830年维格拉夫收复麦西亚。'),
    ('Invasion of the Great Heathen Army', '异教徒大军入侵', 'evt.invasion', 865, 878, [(NOR, 'party', ''), (EAN, 'party', ''), (MER, 'party', ''), (WES, 'party', '')],
     'A Danish army landed in East Anglia (865), took York (866), killed Edmund (869), drove Burgred from Mercia (874) and was stopped by Alfred at Edington (878).',
     '丹麦军登陆东盎格利亚（865年），取约克（866年），杀埃德蒙（869年），逐伯格雷德于麦西亚（874年），终为阿尔弗雷德阻于埃丁顿（878年）。'),
    ('Fall of York to the Danes', '约克陷于丹麦人', 'evt.battle', 866, 867, [(NOR, 'party', 'end')],
     'The Great Heathen Army took York (1 November 866); Osberht and Ælla attacked it together and were killed (21 March 867).',
     '异教徒大军取约克（866年11月1日）；奥斯伯特与埃拉合攻之，皆战死（867年3月21日）。'),
    ('Danish conquest of East Anglia', '丹麦征服东盎格利亚', 'evt.invasion', 869, 869, [(EAN, 'party', 'end')],
     'The army wintered at Thetford and killed King Edmund (20 November 869), venerated as a martyr.',
     '丹麦军冬驻塞特福德，杀埃德蒙王（869年11月20日），后奉为殉道者。'),
    ('Danish occupation of Repton', '丹麦人占领雷普顿', 'evt.invasion', 873, 874, [(MER, 'party', 'end')],
     'The army wintered at Repton and drove Burgred out of Mercia (874); the Danes gave the kingdom to Ceolwulf II on oath and hostages.',
     '丹麦军冬驻雷普顿，逐伯格雷德出麦西亚（874年）；丹麦人以誓言与人质为条件将王国予琴伍尔夫二世。'),
    ('Union of Deira and Bernicia', '德伊勒与伯尼西亚合一', 'evt.unification', 604, 604, [(NOR, 'party', PH_), (DEI, 'party', 'end')],
     'Æthelfrith of Bernicia took Deira, married Ælla\'s daughter Acha and drove out her brother Edwin (c. 604).',
     '伯尼西亚之埃塞尔弗里思取德伊勒，娶埃勒之女阿查，逐其弟埃德温（约604年）。', {'certainty': 'disputed'}),
    ('Battle of Hatfield Chase', '哈特菲尔德之役', 'evt.battle', 633, 633, [(NOR, 'party', PH_), (MER, 'party', '')],
     'Cadwallon of Gwynedd and Penda of Mercia defeated and killed Edwin (12 October 633); Northumbria fell apart into Bernicia and Deira.',
     '格温内斯之卡德瓦隆与麦西亚之彭达击杀埃德温（633年10月12日）；诺森布里亚分裂为伯尼西亚与德伊勒。'),
    ('Battle of Nechtansmere', '内克坦斯米尔之役', 'evt.battle', 685, 685, [(NOR, 'party', PH_)],
     'The Picts under Bridei son of Beli defeated and killed Ecgfrith (20 May 685), ending Northumbrian rule north of the Forth.',
     '别利之子布里代率皮克特人击杀埃格弗里斯（685年5月20日），诺森布里亚在福斯湾以北之统治告终。'),
    ('Execution of Æthelberht II of East Anglia', '东盎格利亚之埃塞尔伯尔赫特二世被斩', 'evt.annexation', 794, 794, [(EAN, 'party', 'end'), (MER, 'party', '')],
     'Offa had Æthelberht II beheaded (20 May 794) and ruled East Anglia directly.',
     '奥法斩埃塞尔伯尔赫特二世（794年5月20日），直接统治东盎格利亚。'),
    ('Mercian reconquest of East Anglia', '麦西亚收复东盎格利亚', 'evt.annexation', 799, 800, [(EAN, 'party', 'end'), (MER, 'party', '')],
     'Coenwulf suppressed Eadwald (c. 799–800) and Mercian kings again struck coins for East Anglia.',
     '琴伍尔夫平埃德瓦尔德（约799—800年），麦西亚诸王复为东盎格利亚铸币。', {'certainty': 'disputed'}),
    ('Expulsion of Cenwalh', '肯瓦尔赫被逐', 'evt.invasion', 645, 645, [(WES, 'party', 'end'), (MER, 'party', '')],
     'Penda of Mercia, whose sister Cenwalh had repudiated, drove him from Wessex; Cenwalh spent three years with Anna of East Anglia (Bede, HE 3.7).',
     '肯瓦尔赫弃彭达之妹，麦西亚之彭达遂逐之出威塞克斯；肯瓦尔赫于东盎格利亚之安纳处居三年（比德《英吉利教会史》3.7）。'),
    ('West Saxon conquest of York (927)', '西撒克逊取约克（927年）', 'evt.annexation', 927, 927, [(WES, 'party', PH_), (YOR, 'party', 'end')],
     'After Sigtrygg\'s death Æthelstan expelled Guthfrith and took York; at Eamont (12 July 927) the kings of Scots and Strathclyde and Ealdred of Bamburgh submitted to him.',
     '西格特里格卒后埃塞尔斯坦逐古斯弗里斯，取约克；927年7月12日于伊蒙特，苏格兰与斯特拉斯克莱德诸王及班堡之伊尔德雷德向其臣服。'),
    ('Battle of Tettenhall', '泰特诺尔之役', 'evt.battle', 910, 910, [(YOR, 'party', PH_), (WES, 'party', '')],
     'The West Saxons and Mercians destroyed the Northumbrian Danish army returning from a raid; the kings Halfdan and Eowils were killed (5 August 910).',
     '西撒克逊人与麦西亚人歼灭劫掠归来之诺森布里亚丹麦军；哈夫丹与埃奥维尔斯二王战死（910年8月5日）。'),
    ('West Saxon conquest of York (944)', '西撒克逊取约克（944年）', 'evt.annexation', 944, 944, [(YOR, 'party', 'end'), (WES, 'party', '')],
     'Edmund I expelled Olaf Sihtricson and Ragnall Guthfrithson and took York.',
     '埃德蒙一世逐奥拉夫·西赫特里克松与拉格纳尔·古斯弗里松，取约克。'),
    ('Expulsion of Eric Bloodaxe', '血斧埃里克被逐', 'evt.annexation', 954, 954, [(YOR, 'party', 'end'), (WES, 'party', '')],
     'The Northumbrians expelled Eric Bloodaxe, who was killed at Stainmore; Eadred made Oswulf earl of all Northumbria.',
     '诺森布里亚人逐血斧埃里克，其殁于斯坦莫尔；伊德雷德任奥斯伍尔夫为全诺森布里亚伯爵。'),
    ('Danish settlement of East Anglia', '丹麦人定居东盎格利亚', 'evt.annexation', 880, 880, [(DEA, 'party', 'start')],
     'Guthrum\'s army went from Cirencester into East Anglia, settled there and shared out the land (Anglo-Saxon Chronicle).',
     '古斯鲁姆之军自赛伦塞斯特入东盎格利亚，定居并分配土地（《盎格鲁-撒克逊编年史》）。'),
    ('Submission of the East Anglian Danes', '东盎格利亚丹麦人臣服', 'evt.annexation', 917, 917, [(DEA, 'party', 'end'), (WES, 'party', '')],
     'After Tempsford, where the Danish king was killed, and the fall of Colchester, the army of East Anglia accepted Edward the Elder as lord and protector.',
     '坦普斯福德之役丹麦国王战死，科尔切斯特陷落，东盎格利亚之丹麦军奉长者爱德华为主君与保护者。'),
    ('Battle of Assandun', '阿桑登之役', 'evt.battle', 1016, 1016, [(WES, 'party', ''), (ADK, 'party', 'start')],
     'Cnut defeated Edmund Ironside at Assandun (18 October 1016); at Alney they divided the kingdom, and at Edmund\'s death (30 November) Cnut took it all.',
     '克努特于阿桑登击败铁臂埃德蒙（1016年10月18日）；二人于阿尔尼分国，埃德蒙卒（11月30日）后克努特尽得之。')]
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    links = [(p, r or 'affected', m) for p, r, m in links]
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 8. administrations (W10): none — every land passed straight between polities in the data
#   (the Danish lands outside York and East Anglia, the Five Boroughs, are covered by the Danelaw record X0962)

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21, cloned 2026-11-20)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(KEN, 'Kingdom of Kent', 'same', 'Q328818', 'Snapshots 490–762 (4.1 to 4.3 thousand km²); none after 762 (date_check: ours 455–785, 796–798)', '快照490—762年（4.1至4.3千平方公里）；762年后无图（date_check：本库为455—785、796—798年）')
CW(SUS, 'Kingdom of Sussex', 'same', 'Q676184', 'Snapshots 490–771 (5.7 thousand km²); none 692–717', '快照490—771年（5.7千平方公里）；692—717年无图')
CW(ESS, 'Kingdom of Essex', 'same', 'Q110888', 'Snapshots 534–665 (4.0 thousand km²); none after 665 (date_check: ours 604–812)', '快照534—665年（4.0千平方公里）；665年后无图（date_check：本库为604—812年）')
CW(WES, 'Kingdom of Wessex', 'same', 'Q105313', 'Snapshots 534–935 (9.6 to 96.4 thousand km²); the 830–839 and 922–935 rows include Mercia', '快照534—935年（9.6至96.4千平方公里）；830—839年与922—935年各行含麦西亚')
CW(WES, 'Kingdom of England', 'part', 'Q179876', 'The 936–1017 and 1046–1065 snapshots (69.1 to 139.8 thousand km²) are this polity; from 1066 the Norman kingdom (P00487, B4)', '936—1017年与1046—1065年快照（69.1至139.8千平方公里）即本政权；1066年起为诺曼王国（P00487，B4）')
CW(WES, 'Anglo-Saxon England', 'part', 'Q784963', 'Composite of the early Anglo-Saxon kingdoms, 441–533 (S239 C017)', '早期盎格鲁-撒克逊诸王国之合成实体，441—533年（S239 C017）')
CW(WES, '(Anglo-Saxon England)', 'composite', 'Q784963', 'Composite of the Anglo-Saxon kingdoms, 441–935 (S239 C017); Kent, Sussex, Essex, Mercia, Northumbria and East Anglia are members too', '盎格鲁-撒克逊诸王国之合成实体，441—935年（S239 C017）；肯特、萨塞克斯、埃塞克斯、麦西亚、诺森布里亚与东盎格利亚亦为其成员')
CW(MER, 'Kingdom of Mercia', 'same', 'Q105092', 'Snapshots 534–883 (21.7 to 96.9 thousand km²); the 884–925 rows have no area (date_check: ours 606–655, 658–874)', '快照534—883年（21.7至96.9千平方公里）；884—925年各行无面积（date_check：本库为606—655、658—874年）')
CW(NOR, 'Kingdom of Northumbria', 'same', 'Q107299', 'Snapshots 612–935 (15.8 to 85.4 thousand km²); the 870–935 rows (15.8) are Bamburgh and Ecgberht\'s north (date_check: ours ends 867; D2 a)', '快照612—935年（15.8至85.4千平方公里）；870—935年各行（15.8）为班堡与埃格伯特之北部（date_check：本库止于867年；D2 a）')
CW(NOR, 'Kingdom of Bernicia', 'part', 'Q623751', 'Snapshots 555–611 and 633 (10.5 thousand km²): Bernicia before the union with Deira and in the division of 633', '快照555—611年与633年（10.5千平方公里）：与德伊勒合一前及633年分裂时之伯尼西亚')
CW(DEI, 'Kingdom of Deira', 'same', 'Q506008', 'Snapshots 534–611 (13.0 to 13.7) and 633 (18.5 thousand km²) (date_check: ours c. 560–604; the 633 row is Osric\'s Deira, inside Northumbria, D1 a)', '快照534—611年（13.0至13.7）与633年（18.5千平方公里）（date_check：本库约为560—604年；633年一行为诺森布里亚内奥斯里克之德伊勒，D1 a）')
CW(EAN, 'Kingdom of East Anglia', 'same', 'Q837998', 'Snapshots 534–869 (10.4 to 12.5 thousand km²); none 800–839', '快照534—869年（10.4至12.5千平方公里）；800—839年无图')
CW(YOR, 'Danelaw', 'part', 'Q339271', 'The 922–959 snapshots (16.5 to 16.6 thousand km²) draw the kingdom of York; the 878–921 rows (45.8 to 55.3) all the Danish lands (the Danelaw recorded X0962)', '922—959年快照（16.5至16.6千平方公里）所绘为约克王国；878—921年各行（45.8至55.3）为全部丹麦领地（丹麦法区已记录为X0962）')
CW(DEA, 'Danelaw', 'part', 'Q339271', 'Part of the 880–921 snapshots (54.5 to 55.3 thousand km²); no separate polygon', '880—921年快照（54.5至55.3千平方公里）之一部；无单独多边形')
CW(ADK, 'North Sea Empire', 'part', 'Q3281269', 'Snapshots 1018–1039 (215.6 and 484.6 thousand km²): England with Denmark and, from 1028, Norway (U0021)', '快照1018—1039年（215.6与484.6千平方公里）：英格兰连同丹麦及1028年起之挪威（U0021）')
CW(ADK, 'Denmark-England', 'part', 'Q111953993', 'Snapshot 1040–1045 (215.7 thousand km²): Harthacnut\'s union (U0022); the England part to 1042', '快照1040—1045年（215.7千平方公里）：哈德克努特之联合（U0022）；英格兰部分至1042年')

# ------------------------------------------------------------------ 10. flags (§7c): none recorded (banners of kings only; the flag check lists each polity)

# ------------------------------------------------------------------ 11. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=WE, **kw))
X(name_en='Kingdom of Lindsey', name_zh='林齐王国', start=600, end=796, start_precision='circa', end_precision='circa', outcome='i5_v3', related_polity_id=MER, source=W,
  reason_en=('Tested (S239 C038): the Anglian collection gives a king list from Critta to Aldfrith, who attests a charter of Offa (c. 786–796) as '
             'king of Lindsey, but no war or treaty of its own is recorded: Bede shows Lindsey taken by Edwin and Oswald, by Wulfhere, by Ecgfrith '
             '(674) and by Æthelred of Mercia after the Trent (679), its kings attending overlords; a sub-kingdom without external action of its '
             'own fails I5 V3 (v1.56 row for Britain).'),
  reason_zh=('经检验（S239 C038）：盎格利亚谱系集载自克里塔至阿尔德弗里思之王表，后者约786—796年以林齐国王身份署奥法之特许状，然未见其自主之战争或条约：'
             '比德记林齐先后为埃德温与奥斯瓦尔德、伍尔夫希尔、埃格弗里斯（674年）及特伦特河之役（679年）后之麦西亚的埃塞尔雷德所取，其王侍奉诸宗主；'
             '无自主对外行动之附属王国不合I5 V3（v1.56不列颠一行）。'))
X(name_en='Rheged (Urien and Owain)', name_zh='雷吉德（尤里恩与欧文）', start=550, end=630, start_precision='circa', end_precision='circa', outcome='i4', source=W,
  reason_en=('Tested (S239 C033; D3 a): Urien and his sons are known from the Historia Brittonum (c. 829), which has him besiege Lindisfarne '
             'against Theodric of Bernicia and be murdered at Morcant\'s instigation, and from the Taliesin poems preserved in 13th–14th-century '
             'manuscripts; no contemporary record names Rheged or its kings, its borders are described nowhere, and the excavators\' reading of '
             'Trusty\'s Hill (Galloway) as a royal centre of Rheged is an interpretation, not an attestation. The legacy and Cliopatria '
             '(592–646) keep it; I4 (v1.56 row for Britain: minor British kingdoms known only from genealogies or poetry).'),
  reason_zh=('经检验（S239 C033；D3 a）：尤里恩及其诸子见于《不列颠人史》（约829年）——记其于林迪斯法恩围攻伯尼西亚之西奥德里克，后因莫尔坎特之唆使遇害——及13至14世纪抄本所存之塔列辛诗篇；'
             '无同时代记载提及雷吉德或其王，其疆界无处记述，发掘者将特拉斯蒂丘（加洛韦）解读为雷吉德王家中心乃属阐释而非实证。旧数据与Cliopatria（592—646年）收录之；'
             'I4（v1.56不列颠一行：仅见于谱系或诗歌之小布立吞王国）。'))
X(name_en='Kingdom of Elmet (Ceretic)', name_zh='埃尔梅特王国（凯雷迪克）', start=500, end=617, start_precision='circa', end_precision='circa', outcome='i4', related_polity_id=NOR, source=W,
  reason_en=('Tested (S239 C025; D3 a): Bede names only the silva Elmete (HE 2.14); the Historia Brittonum (c. 829) and the Annales Cambriae '
             '(compiled in the 10th century, s.a. 616) record that Edwin seized Elmet and expelled its king Ceretic, the only king named; the '
             'Aliortus stone at Llanaelhaearn commemorates a man "of Elmet", not a ruler. One king known from compilations two to three centuries '
             'later fails I4 (v1.56 row for Britain).'),
  reason_zh=('经检验（S239 C025；D3 a）：比德仅提及“埃尔梅特之林”（《英吉利教会史》2.14）；《不列颠人史》（约829年）与《坎布里亚年代记》（10世纪编成，616年条）记埃德温取埃尔梅特、逐其王凯雷迪克，'
             '为唯一有名之王；兰埃尔海亚恩之阿利奥图斯石碑纪念一位“埃尔梅特人”，非统治者。仅一王见于晚两三个世纪之汇编，不合I4（v1.56不列颠一行）。'))
X(name_en='Northern Northumbria after 867: Ricsige, Ecgberht II and the rulers of Bamburgh', name_zh='867年后之北诺森布里亚：里克西格、埃格伯特二世与班堡统治者', start=872, end=954,
  start_precision='exact', end_precision='exact', outcome='i1', related_polity_id=WES, source=W + ';' + TNB,
  reason_en=('Tested (S239 C049; D2 a): Ricsige (872–876) and Ecgberht II (876–c. 878) followed the Danes\' client Ecgberht I and held Northumbria '
             'beyond the Tyne; the Tacitus Historical Atlas lists all three as sub-kings to the Vikings, and Symeon of Durham, the main source, '
             'wrote in the 12th century. Eadwulf (d. 913) is "king of the northern English" in the Annals of Ulster but "actor (reeve) of the town '
             'called Bamburgh" in Æthelweard and a favourite of Alfred; his son Ealdred was driven out by Rægnald (914) and submitted to Edward '
             '(920) and Æthelstan at Eamont (927); Osulf ruled from 946 as high-reeve under Eadred, and from 954 as earl of all Northumbria. '
             'Independence from both York and the West Saxon kings is not established for any stretch of about 25 years (I1).'),
  reason_zh=('经检验（S239 C049；D2 a）：里克西格（872—876年）与埃格伯特二世（876—约878年）继丹麦人所立之埃格伯特一世据泰恩河以北之诺森布里亚；塔西佗历史地图集列三人皆为维京人之附庸王，'
             '主要史料达勒姆的西米恩成书于12世纪。伊德武尔夫（913年卒）于《阿尔斯特年代记》称“北方英格兰人之王”，而埃塞尔维尔德称之为“班堡镇之管事（总管）”，且为阿尔弗雷德之宠臣；'
             '其子伊尔德雷德为拉格纳尔德所逐（914年），先后臣服爱德华（920年）与伊蒙特之埃塞尔斯坦（927年）；奥斯伍尔夫946年起为伊德雷德治下之高级总管，954年起为全诺森布里亚伯爵。'
             '未见其于任何约25年之期间内同时独立于约克与西撒克逊诸王（I1）。'))
assert XR == ['X0983', 'X0984', 'X0985', 'X0986'], XR

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# One S grade: Northumbria 685–758, Culture (Bede, the Lindisfarne Gospels, the Codex Amiatinus; Britannica "Northumbria": a golden age).
# Anchors compared: Kamakura (rubric §5 no. 5), Western Qin (no. 6, typical small state), the Roman Principate (no. 20); Francia and
# Agilolfing Bavaria (S240, S231) for the early medieval West; the HRE phases of S231 for the 10th–11th centuries.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
SOC_C = g('C', 'Kin-based society with slaves; wergild law.', '以亲族为本之社会，存在奴隶；偿命金法。')
RT = {}
RT[KEN] = [
    CC(g('C', 'Rich graves with Frankish imports; limited evidence.', '富墓随葬法兰克输入品；证据有限。'), OC, OC, TC, g('C', 'Limited evidence; tradition-based kingship.', '证据有限；传统所记之王权。'), SOC_C),
    CC(g('B', 'Canterbury and Fordwich trade; early gold and silver coinage.', '坎特伯雷与福德威奇贸易；早期金银币。'), g('C', 'Small kingdom; lost Wihtred\'s peace to Wessex raids (686–694).', '小国；遭西撒克逊侵扰（686—694年）。'),
       g('B', 'Canterbury\'s school under Theodore and Hadrian; first English laws.', '西奥多与哈德良主持之坎特伯雷学校；最早之英格兰法律。'), TC,
       g('B', 'Written law codes of Æthelberht, Hlothhere and Eadric, Wihtred.', '埃塞尔贝特、洛思赫雷与伊德里克、威特雷德之成文法典。'), SOC_C),
    CC(g('B', 'Sceatta coinage and London trade; Canterbury mint.', '银币与伦敦贸易；坎特伯雷铸币所。'), g('D', 'Under Mercian overlordship; won only at Otford (776).', '受麦西亚宗主；仅胜于奥特福德（776年）。'), OC, TC,
       g('C', 'Kingdom split among joint kings.', '王国分属共治诸王。'), SOC_C),
    CC(OC, g('D', 'Overrun by Coenwulf within two years.', '两年内为琴伍尔夫所灭。'), OC, TC, g('D', 'A revolt kingship; the archbishop fled.', '起事所立之王权；大主教出奔。'), SOC_C)]
RT[SUS] = [
    CC(g('D', 'Limited evidence; a coastal farming people.', '证据有限；沿海农耕之民。'), g('C', 'Tradition of Ælle\'s battles; little else known.', '埃尔征战之传说；余皆不详。'), g('D', 'No record of its own for over 150 years.', '逾150年无本国记载。'), TC,
       g('D', 'Limited evidence; no known king for 150 years.', '证据有限；150年无已知之王。'), SOC_C),
    CC(g('C', 'Wilfrid taught fishing in a famine (Bede).', '饥荒中威尔弗里德教民捕鱼（比德）。'), g('D', 'Overrun by Cædwalla (685–686).', '为卡德瓦拉所灭（685—686年）。'), g('C', 'Wilfrid\'s mission; Selsey monastery.', '威尔弗里德传教；塞尔西修道院。'), TC,
       g('C', 'Kingship with ealdormen.', '王权与郡长。'), SOC_C),
    CC(OC, g('D', 'Dominated by Wessex, then conquered by Offa.', '先受威塞克斯支配，后为奥法所征服。'), g('C', 'Selsey see; charters.', '塞尔西主教座；特许状。'), TC, g('C', 'Joint kings granting by charter.', '共治诸王以特许状赐地。'), SOC_C)]
RT[ESS] = [
    CC(g('B', 'London\'s port (Lundenwic) and trade.', '伦敦港（伦登威克）与贸易。'), g('D', 'Kings killed against the West Saxons.', '诸王战死于西撒克逊人之手。'), g('C', 'St Paul\'s founded; reverted to paganism (616).', '建圣保罗堂；复归多神教（616年）。'), TC,
       g('C', 'Kings under Kentish overlordship.', '诸王受肯特宗主。'), SOC_C),
    CC(g('B', 'London trade under East Saxon kings.', '东撒克逊诸王治下之伦敦贸易。'), OC, g('C', 'Cedd\'s churches; Barking and Chertsey founded.', '塞德所建诸堂；巴金与切特西修道院创立。'), TC,
       g('C', 'Joint kings; East Saxons ruled Kent briefly (690s).', '共治诸王；东撒克逊人一度统治肯特（690年代）。'), SOC_C),
    CC(OC, g('D', 'Lost London; no recorded wars of its own.', '失伦敦；无自主战争之记载。'), OC, TC, g('D', 'Kings subordinate to Mercia, then duces.', '诸王从属麦西亚，后降为公爵。'), SOC_C)]
RT[WES] = [
    CC(g('C', 'Upper Thames farming; limited evidence.', '泰晤士河上游农耕；证据有限。'), g('B', 'Ceawlin won Dyrham (577), taking Gloucester, Cirencester, Bath.', '凯武林胜于戴勒姆（577年），取格洛斯特、赛伦塞斯特与巴斯。'), OC, TC,
       g('C', 'Co-kings of the Gewisse; dates tradition-based.', '格维塞人共治诸王；年代依传统。'), SOC_C),
    CC(OC, g('B', 'Cædwalla conquered Sussex, Kent and Wight.', '卡德瓦拉征服萨塞克斯、肯特与怀特岛。'), g('C', 'Winchester church and Malmesbury (Aldhelm).', '温切斯特教堂与马姆斯伯里（奥尔德海姆）。'), TC,
       g('C', 'Sub-kings beside the king (Bede).', '国王之侧有诸副王（比德）。'), SOC_C),
    CC(g('B', 'Hamwic, a major emporium; sceatta coinage.', '汉姆威克大商埠；银币。'), g('C', 'Fought Dumnonia and Mercia; often under Mercia.', '与杜姆诺尼亚及麦西亚交战；常受麦西亚宗主。'), g('B', 'Aldhelm, Boniface\'s mission from Nursling.', '奥尔德海姆；卜尼法斯自纳斯林出发传教。'), TC,
       g('B', 'Ine\'s laws; shires and ealdormen emerging.', '伊内法典；郡与郡长渐成。'), SOC_C),
    CC(g('B', 'Silver pennies; control of Kent and London mints.', '银便士；掌控肯特与伦敦铸币所。'), g('A', 'Ellendun (825); conquered Mercia briefly; fought Vikings.', '埃伦敦之役（825年）；一度征服麦西亚；抗击维京人。'), OC, TC,
       g('B', 'Shires and ealdormen; sub-kingdom of Kent for heirs.', '郡与郡长；肯特副王国授予王储。'), SOC_C),
    CC(g('B', 'Burhs as markets; reformed coinage.', '堡垒兼作市集；改良铸币。'), g('A', 'Edington (878); burh system; reconquered the southern Danelaw.', '埃丁顿之役（878年）；堡垒体系；收复南部丹麦法区。'),
       g('A', 'Alfred\'s translations; the Anglo-Saxon Chronicle begun.', '阿尔弗雷德之翻译；《盎格鲁-撒克逊编年史》开始编纂。'), g('B', 'Burghal Hidage fortifications and a navy.', '《堡垒海德表》之城防与海军。'),
       g('A', 'Burhs, fyrd rota and Alfred\'s law code.', '堡垒、民军轮值与阿尔弗雷德法典。'), SOC_C),
    CC(g('A', 'Unified silver currency with reminting (973).', '统一银币与重铸（973年）。'), g('A', 'Brunanburh (937); won York and the north.', '布鲁南堡之役（937年）；取约克与北方。'), g('A', 'Benedictine reform: Dunstan, Æthelwold; Winchester school.', '本笃会改革：邓斯坦、埃塞尔沃尔德；温切斯特学派。'), TC,
       g('A', 'Shires, hundreds, writs and a single coinage.', '郡、百户区、令状与统一铸币。'), g('C', 'Thegns and slaves; manorial obligations growing.', '塞恩与奴隶；庄园义务渐增。')),
    CC(g('A', 'Wealthy enough to pay vast Danegeld.', '富足至可支付巨额丹麦金。'), g('C', 'Repeated Viking defeats; Maldon (991); conquered 1013.', '屡败于维京人；莫尔登之役（991年）；1013年被征服。'), g('A', 'Ælfric and Wulfstan; vernacular prose.', '埃尔夫里克与伍尔夫斯坦；本土散文。'), TC,
       g('B', 'Effective tax (geld) collection despite military failure.', '军事失利而征税（丹麦金）有效。'), g('C', 'Thegns and slaves; manorial obligations growing.', '塞恩与奴隶；庄园义务渐增。')),
    CC(g('A', 'Rich silver economy; London a major port.', '富庶之银币经济；伦敦为大港。'), g('B', 'Stamford Bridge won; Hastings lost (1066).', '胜于斯坦福桥；败于黑斯廷斯（1066年）。'), g('B', 'Westminster Abbey; manuscript art.', '威斯敏斯特修道院；手抄本艺术。'), TC,
       g('B', 'Writ-based government; powerful earls.', '令状治国；伯爵权重。'), g('C', 'Thegns and slaves; manorial obligations growing.', '塞恩与奴隶；庄园义务渐增。'))]
RT[MER] = [
    CC(OC, OC, OC, TC, g('C', 'Limited evidence; one king named by Bede.', '证据有限；比德仅记一王。'), SOC_C),
    CC(g('C', 'Tribute from subject peoples (Tribal Hidage).', '附属诸族之贡赋（《部族海德表》）。'), g('A', 'Killed Edwin, Oswald and Anna; Penda dominated the south.', '杀埃德温、奥斯瓦尔德与安纳；彭达称霸南方。'), OC, TC,
       g('C', 'Overlord of tributary peoples and sub-kings.', '统领附庸诸族与副王之宗主。'), SOC_C),
    CC(g('B', 'Control of London trade from Wulfhere.', '自伍尔夫希尔起掌控伦敦贸易。'), g('B', 'Won the Trent (679); overlord of the south.', '胜于特伦特河（679年）；为南方宗主。'), g('C', 'Monasteries at Medeshamstede and Lichfield.', '梅德斯汉姆斯特德与利奇菲尔德修道院。'), TC,
       g('C', 'Overlordship over sub-kingdoms (Hwicce, Magonsæte).', '统辖诸副王国（赫威赛、马贡赛特）。'), SOC_C),
    CC(g('A', 'Offa\'s penny, a new broad silver coinage; London.', '奥法便士，新式宽银币；伦敦。'), g('A', 'Overlord of the south; Offa\'s Dyke.', '南方宗主；奥法堤。'), g('B', 'Lichfield archbishopric; Brixworth; Mercian art.', '利奇菲尔德大主教区；布里克斯沃思；麦西亚艺术。'), g('B', 'Offa\'s Dyke, the largest earthwork in Britain.', '奥法堤，不列颠最大之土木工程。'),
       g('A', 'Charters, common burdens, Ecgfrith\'s consecration.', '特许状、公共义务、埃格弗里斯受膏。'), SOC_C),
    CC(g('B', 'Coinage and London trade until 825.', '825年前之铸币与伦敦贸易。'), g('C', 'Lost at Ellendun (825) and to the Vikings.', '败于埃伦敦（825年）及维京人。'), OC, TC,
       g('C', 'Rival royal lines; disputed successions.', '王室诸支相争；继承有争议。'), SOC_C)]
RT[NOR] = [
    CC(g('D', 'Limited evidence; a coastal war band.', '证据有限；沿海亲兵集团。'), g('C', 'Fought Rheged; Degsastan won (603).', '与雷吉德交战；胜于德格萨斯坦（603年）。'), OC, TC, g('D', 'Limited evidence; dates and order uncertain.', '证据有限；年代与次序不确定。'), SOC_C),
    CC(g('C', 'Royal estates (Yeavering).', '王室庄园（伊弗林）。'), g('A', 'Chester (c. 616); Edwin overlord of the English.', '切斯特之役（约616年）；埃德温为英格兰人之宗主。'), g('C', 'Paulinus\'s mission; York church.', '保利努斯传教；约克教堂。'), TC,
       g('C', 'Kingship with royal townships.', '设王家村镇之王权。'), SOC_C),
    CC(OC, g('B', 'Heavenfield won; Maserfield lost.', '胜于天野；败于马瑟菲尔德。'), g('B', 'Aidan\'s Lindisfarne; Irish learning.', '艾丹之林迪斯法恩；爱尔兰学术。'), TC, g('C', 'Divided between Bernicia and Deira.', '分属伯尼西亚与德伊勒。'), SOC_C),
    CC(OC, g('A', 'Winwaed (655); ruled Mercia; Picts subdued until 685.', '温维德河之役（655年）；统治麦西亚；685年前臣服皮克特人。'), g('A', 'Whitby (664); Wearmouth-Jarrow founded.', '惠特比宗教会议（664年）；创立韦尔茅斯-贾罗。'), TC,
       g('B', 'Strong kingship with bishoprics.', '强有力之王权与诸主教区。'), SOC_C),
    CC(g('B', 'Silver sceattas and stycas.', '银币与斯泰卡铜币。'), g('C', 'Defended its borders.', '守其疆界。'), g('S', 'Bede, the Lindisfarne Gospels, the Codex Amiatinus.', '比德、《林迪斯法恩福音书》、《阿米亚提努斯抄本》。'), TC,
       g('B', 'Stable successions to 758.', '758年前继承稳定。'), SOC_C),
    CC(g('C', 'Debased styca coinage.', '贬值之斯泰卡铜币。'), g('D', 'Lindisfarne sacked (793); fell to the Danes (867).', '林迪斯法恩遭劫（793年）；亡于丹麦人（867年）。'), g('B', 'Alcuin and the York school.', '阿尔昆与约克学校。'), TC,
       g('D', 'Kings repeatedly deposed and murdered.', '诸王屡遭废杀。'), SOC_C)]
RT[DEI] = [CC(g('D', 'Limited evidence; Anglian cemeteries on the Wolds.', '证据有限；沃尔兹之盎格利亚墓地。'), OC, OC, TC, g('D', 'Limited evidence; two kings known.', '证据有限；仅知二王。'), SOC_C)]
RT[EAN] = [
    CC(g('B', 'Ipswich emporium; Sutton Hoo wealth.', '伊普斯威奇商埠；萨顿胡之财富。'), g('B', 'Rædwald won on the Idle (616).', '雷德瓦尔德胜于艾德尔河（616年）。'), g('A', 'Sutton Hoo treasure; Felix and Fursey.', '萨顿胡宝藏；费利克斯与富尔西。'), g('B', 'Sutton Hoo metalwork and ship-building.', '萨顿胡之金属工艺与造船。'),
       g('C', 'Wuffing kingship with an imperium (Rædwald).', '乌芬加王权，雷德瓦尔德掌霸权。'), SOC_C),
    CC(g('B', 'Ipswich ware and sceatta coinage.', '伊普斯威奇陶器与银币。'), OC, g('C', 'Monasteries (Ely, Iken).', '诸修道院（伊利、伊肯）。'), TC, g('C', 'Long stable reigns.', '长期稳定之治。'), SOC_C),
    CC(g('B', 'Beonna\'s silver pennies.', '贝奥纳之银便士。'), g('D', 'Under Mercian overlordship.', '受麦西亚宗主。'), OC, TC, g('C', 'Joint kings of unknown origin.', '出身不明之共治诸王。'), SOC_C),
    CC(OC, g('D', 'Suppressed by Coenwulf.', '为琴伍尔夫所平。'), OC, TC, g('D', 'Short revolt kingship.', '短暂之起事王权。'), SOC_C),
    CC(g('B', 'Large royal coinage.', '大量王家铸币。'), g('B', 'Killed two Mercian kings (826–827).', '杀麦西亚二王（826—827年）。'), OC, TC, g('C', 'Kingship under West Saxon protection.', '受西撒克逊保护之王权。'), SOC_C)]
RT[YOR] = [
    CC(g('B', 'York revived as a trading town; St Peter coins.', '约克复兴为商镇；圣彼得钱币。'), g('C', 'Raided south; destroyed at Tettenhall (910).', '南下劫掠；覆没于泰特诺尔（910年）。'), OC, TC,
       g('C', 'Kings chosen by army and church.', '国王由军队与教会推举。'), SOC_C),
    CC(g('B', 'Coppergate crafts; Irish Sea trade.', '科珀盖特手工业；爱尔兰海贸易。'), g('B', 'Won Corbridge (918); took York.', '胜于科布里奇（918年）；取约克。'), OC, TC, g('C', 'Norse kings with the archbishop.', '北欧诸王与大主教并存。'), SOC_C),
    CC(g('B', 'Coinage and Dublin–York trade.', '铸币与都柏林—约克贸易。'), g('C', 'Took the Five Boroughs, lost them.', '取五镇，复失之。'), OC, TC, g('D', 'Rival kings; brief reigns.', '诸王相争；在位短暂。'), SOC_C),
    CC(g('B', 'Coinage and Dublin–York trade.', '铸币与都柏林—约克贸易。'), g('D', 'Harried by Eadred; Eric expelled.', '遭伊德雷德蹂躏；埃里克被逐。'), OC, TC, g('D', 'Kings changing every few years.', '国王数年一换。'), SOC_C)]
RT[DEA] = [CC(g('C', 'Danish settlement; coins in Edmund\'s memory.', '丹麦定居；纪念埃德蒙之钱币。'), g('C', 'Raided Wessex; lost at the Holme and Tempsford.', '侵扰威塞克斯；败于霍姆与坦普斯福德。'), OC, TC,
              g('C', 'Kings and jarls over army settlements.', '诸王与雅尔统领军屯。'), SOC_C)]
RT[ADK] = [
    CC(g('A', 'Large heregeld; North Sea trade.', '巨额军税；北海贸易。'), g('A', 'Conquered England; ruled Denmark and Norway.', '征服英格兰；统治丹麦与挪威。'), g('B', 'Cnut\'s laws by Wulfstan; church patronage.', '伍尔夫斯坦所拟克努特法典；赞助教会。'), TC,
       g('A', 'Earldoms, writs and English law kept.', '伯爵领、令状，沿用英格兰法律。'), g('C', 'Thegns and slaves; manorial obligations growing.', '塞恩与奴隶；庄园义务渐增。')),
    CC(g('B', 'Heavy fleet tax (1041).', '沉重之舰队税（1041年）。'), g('C', 'No major wars; fleet kept.', '无大战；保留舰队。'), OC, TC, g('C', 'Disputed succession; regency.', '继承有争议；摄政。'), g('C', 'Thegns and slaves; manorial obligations growing.', '塞恩与奴隶；庄园义务渐增。'))]
RSRC = {KEN: W + ';' + TSX, SUS: W + ';' + TSX, ESS: W + ';' + TSX, WES: W + ';' + TWX + ';' + TEN, MER: W + ';' + TMC, NOR: W + ';' + TNB + ';' + BNB,
        DEI: W + ';' + TNB, EAN: W + ';' + TEA, YOR: W + ';' + TNB, DEA: W + ';' + TEA, ADK: W + ';' + TEN}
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

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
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
print('adds:', ADDS, 'records:', XR)
