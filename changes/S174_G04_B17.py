"""S174 — S3-G04-B17: Sri Lanka, c. 437 BCE–present. PROPOSED 2026-11-16.
Report notes/sessions/2026-11-16-S174-G04-B17.md. Template: changes/S172_G04_B16a.py. South Asia Rules R1–R7 a (standards v1.49).

Batch (S151 plan): Kingdom of Tambapanni (P00088), Anuradhapura (P00091), Polonnaruwa (P00483), Dambadeniya (P00569), Jaffna (P00565),
Kotte (P00699), Sitawaka (P01383), Kandy (P00737), Ceylon (P01129), Sri Lanka (P01240); tests: Ruhuna (C023), Maya Rata (C024), the Vanni
chieftaincies (C160); records: Upatissa Nuwara (C025), Tamil Eelam (C197, R6 a); names C159; crosswalk C187; administrations (W10, C180).

Switches (recommendation first; see the report):
  D1 Tambapanni: 'a' Vijaya and his four successors are legend (I4 v1.16 no. 2): the kingdom is recorded `i4` and its traditional date
     543 BCE becomes the traditional start of the Sinhalese kingdom of Anuradhapura | 'b' kept as a tier B polity (543–437 BCE).
  D2 Foreign kings at Anuradhapura: 'a' by R2 (external house) and §3.3 (England 1016–1042 precedent) the conquerors' periods are polities
     of their own (Sena and Guttika 237–215 BCE, Elara 205–161 BCE, the Five Dravidians 103–89 BCE, the Six Dravidians 429–455); the early
     kingdom (c. 437–205 BCE) and the kingdom restored by Dutugemunu (161 BCE) are two polities, since Elara's 44 years exceed the 25-year
     limit | 'b' one polity from c. 437 BCE, the conquerors stored as its kings (legacy).
  D3 The kings in Ruhuna after the Chola conquest: 'a' a second span of Anuradhapura 1029–1070 (Kassapa VI, son of Mahinda V, to
     Vijayabahu I), after a gap 1017–1029; Polonnaruwa from 1070 | 'b' Anuradhapura ends 1017, Polonnaruwa from 1055 (legacy).
  D4 Dambadeniya and Kotte: 'a' one polity 1220–1551 (capital moves without collapse, §3.2; Vira Alakesvara an internal usurper; the Ming
     choice of Parakramabahu VI, a prince of the house, is investiture) | 'b' two polities (legacy, 1220–1408 and 1412–1551).
  D5 Kingdom of Raigama: 'a' added, 1521–1538 | 'b' recorded `defer`.
  D6 Jaffna: 'a' from c. 1323 (independence from the Pandyas; the Aryacakravarti installed as Pandyan feudatories in 1277, R1 a), with
     Kalinga Magha's kingdom (1215–1255) added and the Javaka rule (1255–1277) recorded | 'b' from 1215 (legacy).

Run from the repo root:  python changes/S174_G04_B17.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')
SW = {k: os.environ.get(f'S174_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S174')
DATE = '2026-11-16'
W = 'enwiki'
SA = 'reg.south_asia'
TAM, ANU, POL, DAM, JAF, KOT, SIT, KAN, CEY, SRL = ('P00088', 'P00091', 'P00483', 'P00569', 'P00565', 'P00699', 'P01383', 'P00737',
                                                    'P01129', 'P01240')
CHOLA, PANDYA1, PANDYA2, TAMBRA, PORT, DUTCH, BATAV, UK, VIJN, EGANGA = ('P00342', 'P01370', 'P01371', 'P01602', 'P00528', 'P00812',
                                                                        'P00905', 'P00859', 'P00640', 'P00494')
TAG = ('S3-G04-B17 (S174): ', 'S3-G04-B17（S174）：')
EBC = 'eb1911_ceylon'
CLIO = 'cliopatria'
FOTW = 'fotw_sri_lanka'
SESH = 'seshat_jaffna'
COD = 'codrington_chronology'
POL_S = 1070 if A3 else 1055
ANU_E = 1070 if A3 else 1017

# ------------------------------------------------------------------ sources
EBU = 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/'
d.add_source(EBC, 'Encyclopaedia Britannica, 11th ed. (1911), "Ceylon" (History), "Anuradhapura", "Polonnaruwa", "Kandy", "Jaffna" (read at en.wikisource)',
             EBU + 'Ceylon', DATE,
             'Read: Ceylon — the Sinhalese inscriptional records "extend from the 2nd century B.C. onwards" (the oldest on the rock cells of the Vessagiri Vihara at Anuradhapura); the authentic history "begins with the landing in 543 B.C. of Vijaya" (the chronicle date); conversion to Buddhism by Mahinda in the 3rd century B.C.; 237 B.C. two officers revolted with the king\'s Tamil mercenaries and reigned jointly as Sena and Guptika until 215; Asela till 205, overthrown by Elala, a Tamil from Tanjore, who held power 44 years; 161 B.C. Elala slain by Dutegemunu (died 137 B.C.); A.D. 477 Datu Sen murdered by his son Kasyapa I, who ruled from Sigiri until 495; the Chola Rajaraja annexed the island in 1005; 1071 Vijaya Bahu re-established the Sinhalese dynasty; Parakrama Bahu I (1155–1180 in EB; 1153–1186 in Polonnaruwa); the capital moved south until it was established at Kotta by 1410; a Chinese army carried the king into captivity (1408 in EB) and the Sinhalese kings were tributary to China for thirty years; Almeida (1505) found seven kingdoms; the Dutch alliance with Kandy, Negombo 1644, Colombo 1656, Jaffna 1658; the British took the Dutch forts 1795–1796 and governed from Madras until 1798; the convention of 2 March 1815 passed the sovereignty of the island to the British. Anuradhapura — capital from the 5th century B.C., the Brazen Palace of Datagamana about 164 B.C. Polonnaruwa — a royal residence from A.D. 368, the principal ruins of Prakrama Bahu (1153–1186). Kandy — occupied by the Portuguese in the 16th century and by the Dutch in 1763, but "in both instances the native kings succeeded in shaking off the foreign yoke"; the king dethroned 1814–1815. Jaffna — Tamil rajahs of Jaffna till 1617, when the Portuguese took the place; the Dutch drove them out in 1658.')
d.add_source(FOTW, 'Flags of the World, "Sri Lanka – History of the Flag" (fotw/flags/lk_his.html; search extracts read)', 'https://www.crwflags.com/fotw/flags/lk_his.html', DATE,
             'The Kandy kingdom flag (lion) hoisted officially on 4 February 1948; the flag with green and saffron stripes recommended by the special committee was presented to Parliament by D. S. Senanayake on 2 March 1951 and adopted; on 22 May 1972 the corner ornaments (Sinhalese pinnacles) were replaced by bo leaves.')
d.add_source(SESH, 'Seshat Global History Databank, polity "Jaffna kingdom" (seshat-db.com/core/polity/634; search extract read)', 'https://seshat-db.com/core/polity/634', DATE,
             'The Pandyans dominated the north of Sri Lanka in the second half of the 13th century under Jatavarman Sundara Pandya (1251–1272); Malik Kafur raided Madurai in 1310 and the last Pandyan ruler of Madurai was expelled in 1323; "the upheaval enabled the Tamil rulers of northern Sri Lanka to establish their independence"; a Pandyan general called Aryachakravarti invaded about 1284 and may have remained in the north.')
d.add_source(COD, 'H. W. Codrington, "Note on the chronology of Lanka", in A Short History of Ceylon (1926; lakdiva.org.lk/codrington/notes.html, search extract read)', 'https://lakdiva.org.lk/codrington/notes.html', DATE,
             'Codrington takes 247 B.C., as given in Geiger\'s Mahavamsa (p. xxxiii), as the date of Devanampiya Tissa\'s first coronation (the chronicle reckoning gives 307 B.C.); the reigns back to Vijaya Bahu I can be dated within a year; the chronology between Sena I and the Chola conquest is approximate.')
if not any(s['source_id'] == CLIO for s in d.t['sources']):
    d.add_source(CLIO, 'Cliopatria (Seshat Global History Databank), polities-only release v0.21, CC BY 4.0', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE, '')

def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
for pid_, lat, lon, qid, title in [('place.anuradhapura', '8.335', '80.41083', 'Q5724', 'Anuradhapura'),
                                   ('place.colombo', '6.93444', '79.84278', 'Q35381', 'Colombo'),
                                   ('place.dambadeniya', '7.36667', '80.15', 'Q1021154', 'Dambadeniya'),
                                   ('place.gampola', '7.16472', '80.57667', 'Q8264065', 'Gampola'),
                                   ('place.kandy', '7.2931', '80.635', 'Q203197', 'Kandy'),
                                   ('place.kotte', '6.91083', '79.88784', 'Q41963', 'Sri Jayawardenepura Kotte'),
                                   ('place.nallur', '9.66667', '80.03333', 'Q6960987', 'Nallur, Jaffna'),
                                   ('place.vijayarajapura', '7.93333', '81', 'Q394443', 'Polonnaruwa')]:
    d.set_term('places', pid_, source=W, reason=f'coordinates and QID from the enwiki API ("{title}")', lat=lat, lon=lon, wikidata=qid, country='LKA')
d.set_term('places', 'place.vijayarajapura', source=W, reason='the legacy place is Polonnaruwa (Vijayarajapura, Pulatthinagara)', modern_en='Polonnaruwa', modern_zh='波隆纳鲁沃',
           note_en='Polonnaruwa (Pulatthinagara, Vijayarajapura), capital from Vijayabahu I', note_zh='波隆纳鲁沃（布拉提城、毗阇耶王城），自毗阇耶跋呼一世起为都城')
for pid_, en, zh, men, mzh, lat, lon, qid, nen, nzh in [
        ('place.yapahuwa', 'Yapahuwa', '亚帕胡瓦', 'Yapahuwa', '亚帕胡瓦', '7.81678', '80.31075', 'Q3522473', 'Rock fortress, capital of Bhuvanekabahu I (from 1273)', '岩堡，婆婆那迦跋呼一世之都城（1273年起）'),
        ('place.kurunegala', 'Kurunegala', '库鲁内格勒', 'Kurunegala', '库鲁内格勒', '7.48333', '80.36667', 'Q776887', 'Capital of the Sinhalese kings c. 1293–1341', '约1293—1341年僧伽罗诸王之都城'),
        ('place.sigiriya', 'Sigiriya', '锡吉里耶', 'Sigiriya', '锡吉里耶', '7.95694', '80.75972', 'Q272153', 'Rock palace of Kashyapa I (477–495)', '迦叶一世之岩宫（477—495年）'),
        ('place.kelaniya', 'Kelaniya', '凯拉尼亚', 'Kelaniya', '凯拉尼亚', '6.95667', '79.92056', 'Q3522428', 'Seat of the kings of Kotte 1509–1528', '1509—1528年科提诸王之驻地'),
        ('place.sitawaka', 'Sitawaka', '悉达瓦卡', 'Avissawella', '阿维萨韦拉', '6.95306', '80.21833', 'Q3537406', 'Capital of the kingdom of Sitawaka (modern Avissawella)', '悉达瓦卡王国之都城（今阿维萨韦拉）'),
        ('place.magama', 'Magama', '摩伽摩', 'Tissamaharama', '蒂瑟默哈拉默', '6.28333', '81.28333', 'Q1729871', 'Magama (Tissamaharama), seat of the kings of Ruhuna', '摩伽摩（蒂瑟默哈拉默），卢呼纳诸王之驻地')]:
    if pid_ == 'place.magama' and not A3:
        continue
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='LKA', source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, wikidata=qid)

# ------------------------------------------------------------------ 1. polity fields and names
d.set_polity(ANU, enwiki='Anuradhapura kingdom', wikidata='Q1965597', source=W)
d.set_polity(POL, enwiki='Kingdom of Polonnaruwa', wikidata='Q3167772', source=W)
d.set_polity(DAM, enwiki='Kingdom of Dambadeniya', wikidata='Q3136869', source=W)
d.set_polity(JAF, enwiki='Jaffna kingdom', wikidata='Q1311219', source=W, name_en='Jaffna Kingdom')
d.set_polity(KOT, enwiki='Kingdom of Kotte', wikidata='Q1589163', source=W)
d.set_polity(SIT, enwiki='Kingdom of Sitawaka', wikidata='Q3136850', source=W)
d.set_polity(KAN, enwiki='Kingdom of Kandy', wikidata='Q1530762', source=W)
d.set_polity(CEY, enwiki='Dominion of Ceylon', wikidata='Q2670092', source=W)
d.set_polity(SRL, enwiki='Sri Lanka', wikidata='Q854', source=W)
d.add_name(JAF, 'alternative', 'Kingdom of Aryacakravarti', '圣王（阿利耶转轮王）王国', source=W, note_en='After the ruling house (enwiki "Jaffna kingdom")', note_zh='得名于统治家族（英文维基“贾夫纳王国”）')
d.add_name(JAF, 'conventional', 'Yalpanam', '亚尔帕南', source=W + ';' + EBC, note_en='The Tamil name of Jaffna (EB 1911: Yalpannan)', note_zh='贾夫纳之泰米尔语名（《大英百科全书》1911年版：Yalpannan）')
d.add_name(SRL, 'official', 'Republic of Sri Lanka', '斯里兰卡共和国', start=1972, end=1978, source=W, note_en='Under the constitution of 22 May 1972', note_zh='依1972年5月22日宪法')
d.add_name(SRL, 'official', 'Democratic Socialist Republic of Sri Lanka', '斯里兰卡民主社会主义共和国', start=1978, source=W, note_en='Under the constitution of 7 September 1978', note_zh='依1978年9月7日宪法')
d.add_name(CEY, 'official', 'Ceylon', '锡兰', source=W, note_en='The official name of the dominion (enwiki "Dominion of Ceylon")', note_zh='该自治领之正式名称（英文维基“锡兰自治领”）')
d.add_name(KAN, 'alternative', 'Kingdom of Senkadagala', '僧伽陀伽罗王国', source=W, note_en='After Senkadagalapura, the city of Kandy', note_zh='得名于康提城僧伽陀伽罗城')
# names of the successive capitals (C159): the Dambadeniya row is cut to its own capital years
for r in d.t['polity_names']:
    if r['polity_id'] == DAM and r['name_en'] == 'Kingdom of Dambadeniya' and r['end'] == '1341':
        r['end'] = '1272'; d._touch('polity_names'); d._note('set_name', DAM, 'Kingdom of Dambadeniya: end 1341 -> 1272 (C159: Yapahuwa and Kurunegala named separately)', W)
    if r['polity_id'] == DAM and r['name_en'] == 'Kingdom of Gampola' and A4:
        r['end'] = '1412'; d._touch('polity_names'); d._note('set_name', DAM, 'Kingdom of Gampola: end 1408 -> 1412 (D4 a)', W)
d.add_name(DAM, 'conventional', 'Kingdom of Yapahuwa', '亚帕胡瓦王国', start=1272, end=1287, source=W, note_en='Bhuvanekabahu I\'s capital (C159)', note_zh='婆婆那迦跋呼一世之都城（C159）')
d.add_name(DAM, 'conventional', 'Kingdom of Kurunegala', '库鲁内格勒王国', start=1293, end=1341, source=W, note_en='The capital of five kings from Bhuvanekabahu II (C159)', note_zh='自婆婆那迦跋呼二世起五王之都城（C159）')
if A4:
    d.add_name(DAM, 'conventional', 'Kingdom of Kotte', '科提王国', start=1412, end=1551, source=W, note_en='Parakramabahu VI\'s capital from 1412 (D4 a)', note_zh='波罗迦罗摩跋呼六世自1412年起之都城（D4 a）')

# ------------------------------------------------------------------ 2. spans and polity structure
def snote(pid, no, src, en, zh, cert='probable', sp=None, ep=None, tag=True, **kw):
    if sp is not None:
        kw['start_precision'] = sp
    if ep is not None:
        kw['end_precision'] = ep
    d.set_span(pid, no, certainty=cert, source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), **kw)
ADDS = {}
def ADD(key, en, zh, cc, src, wiki, qid, founder, spans, phases, tier='A', reason='added', qual=('', '')):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'qualifier_en': qual[0], 'qualifier_zh': qual[1],
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=spans, phases=phases, ratings={}, source=src, reason_en='S3-G04-B17 (S174): ' + reason)
    ADDS[key] = pid
    return pid
def SP(s, e, src, en, zh, cert='probable', sp='', ep='', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': ((TAG[0] if tag else '') + en).strip(), 'note_zh': ((TAG[1] if tag else '') + zh).strip()}
def PH1(s, e, en, zh):
    return [P(s, e, en, zh, 'placeholder', '占位')]
CHRON = ('Reign dates follow the chronicle reckoning of the enwiki list (the Buddha\'s death in 543 BCE); Geiger\'s corrected reckoning puts the reigns before the Common Era about 60 years later (Devanampiya Tissa 247–207 BCE instead of 307–267 BCE; Codrington).',
         '在位年代从英文维基列表之编年传统（佛灭于前543年）；盖格之修订编年将公元前诸王约推后60年（天爱帝须为前247—前207年，而非前307—前267年；科德林顿）。')
TRAD_EN = 'Traditional (nominal) start: 543 BCE (the landing of Vijaya and the kingdom of Tambapanni and Upatissa Nuwara in the Mahavamsa, legend under I4 v1.16; S174 D1 a).'
TRAD_ZH = '传统（名义）起始：前543年（《大史》所载毗阇耶登岸及坦巴潘尼与优波帝沙城王国，依I4 v1.16属传说；S174 D1 a）。'
EARLY_T = TIER('B', 'no contemporary written record of its kings: the earliest Brahmi inscriptions date from the 2nd century BCE (EB 1911) and Ashoka\'s edicts (c. 260 BCE) name Tambapanni only as a land; the reigns are known from the Dipavamsa and Mahavamsa (4th–6th centuries CE), with the archaeology of early Anuradhapura.',
                '其诸王无同时代文字记载：最早之婆罗米铭文属前2世纪（《大英百科全书》1911年版），阿育王敕令（约前260年）仅以坦巴潘尼为地名；诸王见于《岛史》与《大史》（公元4—6世纪），并有早期阿努拉德普勒之考古。')
ANU_T = TIER('A', 'first contemporary record in the 2nd century BCE (the Brahmi cave inscriptions of the Vessagiri Vihara and other donors\' records naming kings; EB 1911: the inscriptions "extend from the 2nd century B.C. onwards"), in the first half of its years; the reigns are dated by the Mahavamsa and Culavamsa.',
              '最早同时代记载为前2世纪（韦萨吉里寺岩窟等婆罗米施主铭文载有诸王；《大英百科全书》1911年版：铭文“自前2世纪以降”），在其存续期之前半；诸王年代据《大史》与《小史》。')
ANU_T_B = TIER('A', 'first contemporary record in the 2nd century BCE (the Brahmi inscriptions of the Vessagiri Vihara and other donors\' records naming kings; EB 1911), in the first half of its years (midpoint c. 290 CE); the reigns are dated by the Mahavamsa and Culavamsa.',
               '最早同时代记载为前2世纪（韦萨吉里寺等婆罗米施主铭文载有诸王；《大英百科全书》1911年版），在其存续期之前半（中点约290年）；诸王年代据《大史》与《小史》。')
RUH2_EN = ('After a gap (1017–1029: the Chola conquest of the whole island; Mahinda V a captive in India), Mahinda V\'s son Kassapa VI (Vikramabahu) assumed the kingship in Ruhuna on his father\'s death (1029) and the Sinhalese monarchy continued from the south as the "kingdom of Anuradhapura in exile" (enwiki "Kassapa VI", "Vijayabahu I"; §3.3: the same house, 12 years; S174 D3 a): Kassapa VI died in the Chola war (1040), the short reigns of Mahalana-Kitti and three princes of Pandyan descent were followed by Loka (1048–1054) and Kassapa VII, and Vijayabahu I (Prince Kitti), king in Ruhuna from 1055, drove the Cholas from Anuradhapura and Polonnaruwa, to 1070, when he made Polonnaruwa his capital (EB 1911: 1071) and the Kingdom of Polonnaruwa begins.')
RUH2_ZH = ('经中断（1017—1029年：朱罗征服全岛；摩醯陀五世被俘于印度）后，摩醯陀五世之子迦叶六世（毗迦罗摩跋呼）于父卒时（1029年）在卢呼纳即王位，僧伽罗王统自南方延续，称“流亡之阿努拉德普勒王国”（英文维基“迦叶六世”“毗阇耶跋呼一世”；§3.3：同一家族，12年；S174 D3 a）：迦叶六世死于朱罗之战（1040年），摩诃拉那吉帝及三位潘地亚裔王子短暂在位后，有洛迦（1048—1054年）与迦叶七世，1055年起为卢呼纳王之毗阇耶跋呼一世（吉帝王子）逐朱罗于阿努拉德普勒与波隆纳鲁沃，至1070年以波隆纳鲁沃为都（《大英百科全书》1911年版作1071年），波隆纳鲁沃王国自此始。')
ANU_END17_EN = 'to 1017, when Rajendra Chola I took Ruhuna and carried Mahinda V captive to India (Culavamsa, Karandai plates; EB 1911: annexed in 1005)'
ANU_END17_ZH = '至1017年拉金德拉·朱罗一世取卢呼纳并俘摩醯陀五世入印度止（《小史》、卡兰代铜板；《大英百科全书》1911年版：1005年被吞并）'
if A2:
    # --- the kingdom restored by Dutugemunu (P00091 from 161 BCE)
    d.set_span(ANU, 1, start=-161, end=ANU_E, start_precision='circa', end_precision='', source=W, drop_phases=True)
    d.add_gap(ANU, last_year=-103, resume_year=-89, source=W, reason_en='the Five Dravidians at Anuradhapura (R2 external house; S174 D2 a)', reason_zh='五达罗毗荼王据阿努拉德普勒（R2外来家族；S174 D2 a）')
    d.add_gap(ANU, last_year=429, resume_year=455, source=W, reason_en='the Six Dravidians (Pandyan kings) at Anuradhapura (S174 D2 a)', reason_zh='六达罗毗荼王（潘地亚诸王）据阿努拉德普勒（S174 D2 a）')
    if A3:
        d.add_gap(ANU, last_year=1017, resume_year=1029, source=W, reason_en='the Chola conquest (S174 D3 a)', reason_zh='朱罗征服（S174 D3 a）')
    snote(ANU, 1, W + ';' + EBC,
          'the Sinhalese kingdom of Anuradhapura as restored by Dutugemunu, counted from 161 BCE (chronicle date; EB 1911), when Dutugemunu, son of Kavan Tissa, king of Ruhuna and a descendant of Devanampiya Tissa\'s brother Mahanaga, defeated and killed Elara and united the island under Anuradhapura for the first time (enwiki "Anuradhapura kingdom"), to the overthrow of his nephew Vattagamani Abhaya by the Five Dravidians (103 BCE). Elara\'s rule of 44 years (205–161 BCE) exceeds the 25-year limit of §3.3, so the earlier kingdom (c. 437–205 BCE) is a separate polity (S174 D2 a). Nominal start: c. 200 BCE (the kingdom of Ruhuna under Kavan Tissa, the base of Dutugemunu\'s war). ' + CHRON[0] + ' ' + ANU_T[0],
          '杜多伽摩尼所复兴之阿努拉德普勒僧伽罗王国，自前161年起计（编年年代；《大英百科全书》1911年版）：卢呼纳王迦湾帝须之子、天爱帝须之弟摩诃那伽之后裔杜多伽摩尼击杀埃拉拉，首次以阿努拉德普勒统一全岛（英文维基“阿努拉德普勒王国”）；至其侄瓦陀伽摩尼·阿跋耶为五达罗毗荼王所推翻（前103年）止。埃拉拉统治44年（前205—前161年），逾§3.3之25年限，故前期王国（约前437—前205年）另为一政权（S174 D2 a）。名义起始：约前200年（迦湾帝须治下之卢呼纳王国，杜多伽摩尼起兵之根据地）。' + CHRON[1] + ANU_T[1],
          cert='disputed', sp='circa', ep='')
    snote(ANU, 2, W + ';' + EBC,
          'After a gap (103–89 BCE: the Five Dravidians at Anuradhapura), Vattagamani Abhaya himself regained the throne from Dathika (89 BCE; §3.3: the same king, 14 years), through the writing down of the Tipitaka at Aluvihara, Queen Anula\'s reign, the Lambakanna kings from Vasabha (67) with Gajabahu I\'s raid on the Chola country, Mahasena\'s Jetavana (274–301), the arrival of the Tooth Relic under Sirimeghavanna and the embassies to China, to Mittasena\'s overthrow by Pandu, the first of the Pandyan kings (429). ' + CHRON[0],
          '经中断（前103—前89年：五达罗毗荼王据阿努拉德普勒）后，瓦陀伽摩尼·阿跋耶本人自达提迦手中复位（前89年；§3.3：同一君主，14年）；经阿卢寺写定三藏，阿努拉女王之治，自瓦萨巴（67年）起之兰巴甘那诸王及伽阇跋呼一世袭朱罗，摩诃犀那之祇园寺（274—301年），悉利迷伽梵那时佛牙东来与遣使中国，至弥多犀那为潘地亚诸王之首潘度所推翻（429年）止。' + CHRON[1],
          cert='probable', sp='', ep='', tag=False)
    snote(ANU, 3, W + ';' + EBC,
          'After a gap (429–455: the Six Dravidians, Pandyan kings at Anuradhapura), Dhatusena, son of Sangha, daughter of King Mahanama, defeated Pithiya and restored the Sinhalese kingship (455; §3.3: Mahanama\'s heir through his mother, 26 years, as England 1016–1042), through Kashyapa I\'s rule from Sigiriya (477–495; EB 1911), the Moriya and second Lambakanna houses, Manavamma\'s accession with Pallava help (691), the Pandyan sack of Anuradhapura under Sena I and Sena II\'s sack of Madurai (862), and Rajaraja I\'s conquest of Rajarata (993), when Mahinda V withdrew to Ruhuna, ' + ANU_END17_EN + ('. ' if not A3 else ', when the span breaks (S174 D3 a). ') + ('' if A3 else 'The kings who ruled in Ruhuna from 1029 (Kassapa VI to Vijayabahu I) are counted with Polonnaruwa from 1055 (S174 D3 b). '),
          '经中断（429—455年：六达罗毗荼王，即潘地亚诸王据阿努拉德普勒）后，摩诃那摩王之女僧伽之子驮都犀那击败毗提亚，复僧伽罗王统（455年；§3.3：摩诃那摩之外孙继承人，26年，同英格兰1016—1042年）；经迦叶一世据锡吉里耶统治（477—495年；《大英百科全书》1911年版），摩利耶与后兰巴甘那两家，摩那婆摩借帕拉瓦之助即位（691年），犀那一世时潘地亚洗劫阿努拉德普勒与犀那二世洗劫马杜赖（862年），至罗阇罗阇一世征服王国地（993年），摩醯陀五世退守卢呼纳，' + ANU_END17_ZH + ('。' if not A3 else '，区间中断（S174 D3 a）。') + ('' if A3 else '1029年起于卢呼纳之诸王（迦叶六世至毗阇耶跋呼一世）计入1055年起之波隆纳鲁沃（S174 D3 b）。'),
          cert='probable', sp='', ep='', tag=False)
    if A3:
        snote(ANU, 4, W + ';' + EBC, RUH2_EN, RUH2_ZH, cert='disputed', sp='', ep='', tag=False)
else:
    d.set_span(ANU, 1, start=-437, end=ANU_E, start_precision='circa', end_precision='', source=W, drop_phases=True)
    if A3:
        d.add_gap(ANU, last_year=1017, resume_year=1029, source=W, reason_en='the Chola conquest (S174 D3 a)', reason_zh='朱罗征服（S174 D3 a）')
    snote(ANU, 1, W + ';' + EBC,
          'the Sinhalese kingdom of Anuradhapura, counted from c. 437 BCE, when Pandukabhaya, of the house of Vijaya, made Anuradhapura his capital (Mahavamsa; v1.16 no. 1: a narrative tradition about a founder whom the references treat as possibly historical, with the archaeology of early Anuradhapura), through Devanampiya Tissa\'s conversion to Buddhism, the foreign kings at Anuradhapura (Sena and Guttika 237–215 BCE, Elara 205–161 BCE, the Five Dravidians 103–89 BCE, the Six Dravidians 429–455), who ruled the same kingdom from its capital and are counted as its kings (S174 D2 b), Dutugemunu\'s unification (161 BCE), the Lambakanna, Moriya and second Lambakanna houses, and Rajaraja I\'s conquest of Rajarata (993), ' + ANU_END17_EN + '. ' + (TRAD_EN + ' ' if A1 else 'Before it: the Kingdom of Tambapanni (P00088; S174 D1 b). ') + CHRON[0] + ' ' + ANU_T_B[0],
          '阿努拉德普勒僧伽罗王国，自约前437年起计：毗阇耶家族之般度迦跋耶以阿努拉德普勒为都（《大史》；v1.16第1条：关于创立者之叙事传统，参考书视其或为史实，并有早期阿努拉德普勒之考古）；经天爱帝须皈依佛教，阿努拉德普勒之外来诸王（塞那与古帝迦前237—前215年，埃拉拉前205—前161年，五达罗毗荼王前103—前89年，六达罗毗荼王429—455年）据其都城统治同一王国，计为其国王（S174 D2 b），杜多伽摩尼统一（前161年），兰巴甘那、摩利耶与后兰巴甘那诸家，至罗阇罗阇一世征服王国地（993年），' + ANU_END17_ZH + '。' + (TRAD_ZH if A1 else '其前：坦巴潘尼王国（P00088；S174 D1 b）。') + CHRON[1] + ANU_T_B[1],
          cert='disputed', sp='circa', ep='')
    if A3:
        snote(ANU, 2, W + ';' + EBC, RUH2_EN, RUH2_ZH, cert='disputed', sp='', ep='', tag=False)

# --- the early kingdom (D2 a) and Tambapanni (D1)
EARLY_EN1 = ('the early Sinhalese kingdom of Anuradhapura, counted from c. 437 BCE, when Pandukabhaya, of the house of Vijaya, founded Anuradhapura as his capital (Mahavamsa; v1.16 no. 1: a narrative tradition about a founder whom the references treat as possibly historical; EB 1911: capital from the 5th century B.C.), through Mutasiva and Devanampiya Tissa, in whose reign Buddhism came from Ashoka\'s empire (Mahinda), to 237 BCE, when Suratissa was killed by Sena and Guttika (EB 1911: two officers who revolted with the king\'s Tamil mercenaries). ')
EARLY_ZH1 = ('前期阿努拉德普勒僧伽罗王国，自约前437年起计：毗阇耶家族之般度迦跋耶建阿努拉德普勒为都（《大史》；v1.16第1条：关于创立者之叙事传统，参考书视其或为史实；《大英百科全书》1911年版：前5世纪起为都）；经牟陀悉婆与天爱帝须，后者时佛教自阿育王之国传入（摩哂陀），至前237年须罗帝须为塞那与古帝迦所杀止（《大英百科全书》1911年版：二将官借王之泰米尔雇佣军叛乱）。')
EARLY_EN2 = 'After a gap (237–215 BCE: Sena and Guttika at Anuradhapura), Asela, a son of Mutasiva, defeated them and restored the house of Vijaya (215 BCE; §3.3: the same house, 22 years), to 205 BCE, when Elara, a Chola prince, took Anuradhapura and ruled it for 44 years (EB 1911); the kingdom restored by Dutugemunu in 161 BCE is the next polity (P00091; S174 D2 a). '
EARLY_ZH2 = '经中断（前237—前215年：塞那与古帝迦据阿努拉德普勒）后，牟陀悉婆之子阿色罗击败之，复毗阇耶家族（前215年；§3.3：同一家族，22年）；至前205年朱罗王子埃拉拉取阿努拉德普勒并统治44年止（《大英百科全书》1911年版）；前161年杜多伽摩尼所复兴之王国为下一政权（P00091；S174 D2 a）。'
EARLY = None
if A2:
    if A1:
        EARLY = TAM
        d.set_polity(TAM, name_en='Kingdom of Anuradhapura', name_zh='阿努拉德普勒王国', qualifier_en='early', qualifier_zh='早期', enwiki='', wikidata='',
                     founder_en='Pandukabhaya', founder_zh='般度迦跋耶', evidence_tier='B', source=W)
        d.set_span(TAM, 1, start=-437, end=-205, start_precision='circa', end_precision='', source=W, drop_phases=True)
        d.add_gap(TAM, last_year=-237, resume_year=-215, source=W, reason_en='Sena and Guttika at Anuradhapura (S174 D2 a)', reason_zh='塞那与古帝迦据阿努拉德普勒（S174 D2 a）')
        snote(TAM, 1, W + ';' + EBC, EARLY_EN1 + TRAD_EN + ' ' + CHRON[0] + ' ' + EARLY_T[0], EARLY_ZH1 + TRAD_ZH + CHRON[1] + EARLY_T[1], cert='disputed', sp='circa', ep='')
        snote(TAM, 2, W + ';' + EBC, EARLY_EN2 + CHRON[0], EARLY_ZH2 + CHRON[1], cert='disputed', sp='', ep='', tag=False)
    else:
        EARLY = ADD('EARLY', 'Kingdom of Anuradhapura', '阿努拉德普勒王国', 'LKA', W + ';' + EBC, '', '', ('Pandukabhaya', '般度迦跋耶'),
                    [SP(-437, -237, W + ';' + EBC, EARLY_EN1 + 'Before it: the Kingdom of Tambapanni (P00088; S174 D1 b). ' + CHRON[0] + ' ' + EARLY_T[0],
                        EARLY_ZH1 + '其前：坦巴潘尼王国（P00088；S174 D1 b）。' + CHRON[1] + EARLY_T[1], cert='disputed', sp='circa'),
                     SP(-215, -205, W + ';' + EBC, EARLY_EN2 + CHRON[0], EARLY_ZH2 + CHRON[1], cert='disputed', tag=False)],
                    PH1(-437, -205, 'early kingdom', '前期王国'), tier='B', reason='the early kingdom split from P00091 (S174 D2 a, D1 b)', qual=('early', '早期'))
if A1 and not A2:
    d.remove_polity(TAM, reason_en='S174 D1 a: the kingdom of Vijaya and his successors at Tambapanni and Upatissa Nuwara (543–437 BCE) is known only from the Mahavamsa legend (I4 v1.16 no. 2); recorded as an exclusion; its traditional date is the traditional start of P00091',
                    reason_zh='S174 D1 a：毗阇耶及其后继者于坦巴潘尼与优波帝沙城之王国（前543—前437年）仅见于《大史》传说（I4 v1.16第2条）；记为排除记录；其传统年代为P00091之传统起始', source=W)
if not A1:
    snote(TAM, 1, W + ';' + EBC,
          'the kingdom of Vijaya and his successors at Tambapanni and Upatissa Nuwara (C025, §3.2: one Sinhalese line with a capital move), counted from the landing of Vijaya in 543 BCE (Mahavamsa; EB 1911 gives the chronicle date), to Pandukabhaya\'s founding of Anuradhapura (437 BCE). The story is legend in part (Kuveni, the lion ancestry; Mendis treats it as myth), and the date was set to coincide with the Buddha\'s death (Geiger); kept as tier B (S174 D1 b). ' + CHRON[0] + ' ' + TIER('B', 'no contemporary written record; known from the Dipavamsa and Mahavamsa (4th–6th centuries CE) with the grave sites and settlements of the early Iron Age.', '无同时代文字记载；见于《岛史》与《大史》（公元4—6世纪），并有早期铁器时代之墓地与聚落。')[0],
          '毗阇耶及其后继者于坦巴潘尼与优波帝沙城之王国（C025，§3.2：同一僧伽罗王统，迁都），自毗阇耶于前543年登岸起计（《大史》；《大英百科全书》1911年版取编年年代），至般度迦跋耶建阿努拉德普勒（前437年）止。其事部分为传说（俱吠尼、狮子血统；门迪斯视为神话），其年代系为与佛灭同年而定（盖格）；保留为B级（S174 D1 b）。' + CHRON[1] + TIER('B', '', '无同时代文字记载；见于《岛史》与《大史》（公元4—6世纪），并有早期铁器时代之墓地与聚落。')[1],
          cert='disputed', sp='circa', ep='circa')

# --- the conquerors' polities (D2 a)
CONQ = {}
if A2:
    CONQ['SG'] = ADD('SG', 'Kingdom of Sena and Guttika', '塞那与古帝迦王国', 'LKA', W + ';' + EBC, 'Sena and Guttika', 'Q7449928', ('Sena and Guttika', '塞那与古帝迦'),
                     [SP(-237, -215, W + ';' + EBC, 'the joint rule at Anuradhapura of Sena and Guttika, horse traders (enwiki) or officers of the cavalry and the fleet (EB 1911) of South Indian origin, who killed King Suratissa and reigned together for 22 years (237–215 BCE), until Asela, a son of Mutasiva, defeated them (R2: a house from outside, S174 D2 a). ' + CHRON[0] + ' ' + TIER('B', 'no contemporary written record; known from the Mahavamsa.', '无同时代文字记载；见于《大史》。')[0],
                         '南印度出身之马商（英文维基）或骑兵与水师将官（《大英百科全书》1911年版）塞那与古帝迦于阿努拉德普勒之共治：二人杀须罗帝须王，共治22年（前237—前215年），至牟陀悉婆之子阿色罗击败之止（R2：外来家族，S174 D2 a）。' + CHRON[1] + TIER('B', '', '无同时代文字记载；见于《大史》。')[1], cert='disputed', sp='circa')],
                     PH1(-237, -215, 'x', 'x'), tier='B', reason='conquerors at Anuradhapura (S174 D2 a)')
    CONQ['EL'] = ADD('EL', 'Kingdom of Elara', '埃拉拉王国', 'LKA', W + ';' + EBC, 'Ellalan', 'Q540008', ('Elara', '埃拉拉'),
                     [SP(-205, -161, W + ';' + EBC, 'the rule of Elara (Ellalan), a Chola prince (EB 1911: a Tamil from Tanjore), who took Anuradhapura from Asela and ruled Rajarata, the land north of the Mahaweli, for 44 years (205–161 BCE), remembered in the Mahavamsa as a just king, while the Vijayan princes held Ruhuna (Kavan Tissa) and Maya Rata (Kelani Tissa), until Dutugemunu defeated and killed him (161 BCE; R2: a house from outside, S174 D2 a). ' + CHRON[0] + ' ' + TIER('B', 'no contemporary written record; known from the Mahavamsa.', '无同时代文字记载；见于《大史》。')[0],
                         '朱罗王子埃拉拉（埃拉兰；《大英百科全书》1911年版：来自坦焦尔之泰米尔人）之统治：其自阿色罗手中取阿努拉德普勒，统治马哈韦利河以北之王国地44年（前205—前161年），《大史》称其为公正之王；其时毗阇耶系王子据卢呼纳（迦湾帝须）与摩耶国（凯拉尼帝须）；至杜多伽摩尼击杀之止（前161年；R2：外来家族，S174 D2 a）。' + CHRON[1] + TIER('B', '', '无同时代文字记载；见于《大史》。')[1], cert='disputed', sp='circa')],
                     PH1(-205, -161, 'x', 'x'), tier='B', reason='conquerors at Anuradhapura (S174 D2 a)')
    CONQ['FD'] = ADD('FD', 'Five Dravidians', '五达罗毗荼王', 'LKA', W + ';' + EBC, '', '', ('Pulahatta', '普拉哈塔'),
                     [SP(-103, -89, W + ';' + EBC, 'the five Tamil chiefs from South India who overthrew Vattagamani Abhaya five months into his reign and ruled at Anuradhapura in turn, each deposed by the next (Pulahatta, Bahiya, Panya Mara, Pilaya Mara, Dathika), for 14 years (103–89 BCE), until Vattagamani regained the throne (enwiki "Valagamba"; R2: a house from outside, S174 D2 a). ' + CHRON[0] + ' ' + TIER('B', 'no contemporary written record; known from the Mahavamsa.', '无同时代文字记载；见于《大史》。')[0],
                         '来自南印度之五名泰米尔首领：其于瓦陀伽摩尼·阿跋耶即位五月后推翻之，相继统治阿努拉德普勒，每人为后者所废（普拉哈塔、巴希亚、潘亚玛拉、皮拉亚玛拉、达提卡），凡14年（前103—前89年），至瓦陀伽摩尼复位止（英文维基“瓦拉甘巴”；R2：外来家族，S174 D2 a）。' + CHRON[1] + TIER('B', '', '无同时代文字记载；见于《大史》。')[1], cert='disputed', sp='circa')],
                     PH1(-103, -89, 'x', 'x'), tier='B', reason='conquerors at Anuradhapura (S174 D2 a)')
    CONQ['SD'] = ADD('SD', 'Six Dravidians', '六达罗毗荼王', 'LKA', W + ';' + EBC, '', '', ('Pandu', '潘度'),
                     [SP(429, 455, W + ';' + EBC, 'the rule at Anuradhapura of Pandu, a Pandyan invader who overthrew Mittasena, and his successors Parindu, Khudda Parinda, Tiritara, Dathiya and Pithiya, for 26 years (429–455), until Dhatusena defeated Pithiya (enwiki "Dhatusena": "twenty-six years of anarchy"; R2: a house from outside, S174 D2 a). ' + TIER('B', 'no contemporary written record; known from the Culavamsa (the Mahavamsa continuation).', '无同时代文字记载；见于《小史》（《大史》之续编）。')[0],
                         '潘地亚入侵者潘度推翻弥多犀那后及其后继者帕林度、库达帕林达、底里陀罗、达提亚与毗提亚于阿努拉德普勒之统治，凡26年（429—455年），至驮都犀那击败毗提亚止（英文维基“驮都犀那”：“二十六年之乱世”；R2：外来家族，S174 D2 a）。' + TIER('B', '', '无同时代文字记载；见于《小史》（《大史》之续编）。')[1], cert='disputed', sp='circa')],
                     PH1(429, 455, 'x', 'x'), tier='B', reason='conquerors at Anuradhapura (S174 D2 a)')

# --- Polonnaruwa
d.set_span(POL, 1, start=POL_S, end=1215, start_precision='', end_precision='', source=W, drop_phases=True)
snote(POL, 1, W + ';' + EBC,
      ('the Sinhalese kingdom of Polonnaruwa, counted from 1070, when Vijayabahu I, king in Ruhuna since 1055 (P00091, S174 D3 a), drove the Cholas from Anuradhapura and Polonnaruwa and made Polonnaruwa his capital (enwiki: the kingdom 1070–1232; EB 1911: 1071), '
       if A3 else 'the Sinhalese kingdom of Polonnaruwa, counted from 1055, when Vijayabahu I (Prince Kitti) became king in Ruhuna and led the resistance that drove the Cholas from the island and made Polonnaruwa the capital (1070; EB 1911: 1071) (S174 D3 b), ') +
      'through the succession war after his death, when Vikramabahu I and Gajabahu II held only Rajarata while their kinsmen held Ruhuna and Dakkhinadesa (Maya Rata) (a civil war within the house, title rule v1.10; C023, C024), Parakramabahu I\'s reunification (1153; Ruhuna subdued 1158–1160), his irrigation works and his wars in the Pandya country and Ramanna, and the House of Kalinga from Nissanka Malla (1187), with Queen Lilavati\'s three reigns and generals as kingmakers, and Parakrama Pandya (1212–1215), to 1215, when Kalinga Magha took Polonnaruwa and the kingdom collapsed (' + ('his kingdom is a polity of its own, S174 D6 a' if A6 else 'his rule is recorded under the Jaffna Kingdom, S174 D6 b') + '). ' + TIER('A', 'Vijayabahu I is named in contemporary Chola inscriptions and his own inscriptions, in the first half of its years.', '毗阇耶跋呼一世见于同时代朱罗铭文及其自身铭文，在其存续期之前半。')[0],
      ('波隆纳鲁沃僧伽罗王国，自1070年起计：1055年起为卢呼纳王之毗阇耶跋呼一世（P00091，S174 D3 a）逐朱罗于阿努拉德普勒与波隆纳鲁沃，以波隆纳鲁沃为都（英文维基：该王国1070—1232年；《大英百科全书》1911年版：1071年）；'
       if A3 else '波隆纳鲁沃僧伽罗王国，自1055年起计：毗阇耶跋呼一世（吉帝王子）于卢呼纳为王，领导抗战，逐朱罗出岛并以波隆纳鲁沃为都（1070年；《大英百科全书》1911年版：1071年）（S174 D3 b）；') +
      '经其卒后之继承战争，毗迦罗摩跋呼一世与伽阇跋呼二世仅据王国地，其宗亲据卢呼纳与南国（摩耶国）（家族内战，称号规则v1.10；C023、C024），波罗迦罗摩跋呼一世重新统一（1153年；1158—1160年平卢呼纳），其水利工程及于潘地亚与罗曼那之战，尼萨迦摩罗起之羯陵伽家族（1187年），利罗婆底女王三度在位与诸将拥立，以及波罗迦罗摩潘迪亚（1212—1215年），至1215年迦陵伽·摩伽取波隆纳鲁沃、王国崩溃止（' + ('其王国另录，S174 D6 a' if A6 else '其统治录于贾夫纳王国，S174 D6 b') + '）。' + TIER('A', '', '毗阇耶跋呼一世见于同时代朱罗铭文及其自身铭文，在其存续期之前半。')[1],
      cert='probable', sp='', ep='')

# --- Dambadeniya and Kotte (D4)
KT_T = TIER('A', 'Vijayabahu III and Parakramabahu II are named in their own inscriptions and in the Culavamsa, whose 13th-century part was written at the time; Parakramabahu VI in the Ming records (1411) and his own grants.',
            '毗阇耶跋呼三世与波罗迦罗摩跋呼二世见于其自身铭文及《小史》，后者13世纪部分系当时所撰；波罗迦罗摩跋呼六世见于明代记载（1411年）及其自身敕令。')
DAM_EN1 = ('the Sinhalese kingdom after the fall of Polonnaruwa, counted from 1220, when Vijayabahu III, a Sinhalese prince holding the fortress of Dambadeniya, began to unite Maya Rata against Kalinga Magha (enwiki "Kingdom of Dambadeniya": 1220; the list dates his reign 1232–1236), through Parakramabahu II (1236–1270), Bhuvanekabahu I at Yapahuwa (1272–1284), the Pandyan seizure of the Tooth Relic (1284) and its recovery by Parakramabahu III at Polonnaruwa (1287–1293), the kings at Kurunegala (c. 1293–1341) and at Gampola (from 1341), the rise of the Alagakkonara ministers who repelled the Jaffna king (c. 1369) and built the fortress of Kotte, ')
DAM_ZH1 = ('波隆纳鲁沃陷落后之僧伽罗王国，自1220年起计：据丹巴德尼亚堡之僧伽罗王子毗阇耶跋呼三世开始联合摩耶国以抗迦陵伽·摩伽（英文维基“丹巴德尼亚王国”：1220年；列表定其在位为1232—1236年）；经波罗迦罗摩跋呼二世（1236—1270年），亚帕胡瓦之婆婆那迦跋呼一世（1272—1284年），潘地亚夺佛牙（1284年）及波罗迦罗摩跋呼三世于波隆纳鲁沃收回（1287—1293年），库鲁内格勒诸王（约1293—1341年）与甘波拉诸王（1341年起），阿罗吉湿伐罗家族诸大臣之兴起，彼等击退贾夫纳王（约1369年）并筑科提堡，')
if A4:
    d.set_span(DAM, 1, end=1412, end_precision='', source=W)
    d.merge(DAM, KOT, reason_en='S174 D4 a: one Sinhalese kingdom 1220–1551; the capital moved from Gampola to Kotte without a collapse (§3.2); Vira Alakesvara (1408–1411) was an internal usurper (R2 internal) and Parakramabahu VI, a prince of the house chosen at the Ming court, was invested (I5 V1 reading, S134)',
            reason_zh='S174 D4 a：1220—1551年为同一僧伽罗王国；都城自甘波拉迁至科提而无崩溃（§3.2）；毗罗阿罗吉湿伐罗（1408—1411年）为内部篡位者（R2内部），波罗迦罗摩跋呼六世为明廷所选之本家族王子，属册封（I5 V1解读，S134）', source=W)
    d.join_spans(DAM, source=W, reason='S174 D4 a')
    snote(DAM, 1, W + ';' + EBC + ';' + CLIO,
          DAM_EN1 + 'the usurpation of Vira Alakesvara (1408–1411), his capture by Zheng He\'s fleet (1411) and the choice of Parakramabahu VI, of the royal house, by the Sinhalese envoys at the Ming court with the emperor\'s nomination (enwiki "Ming–Kotte War"; EB 1911: tributary to China for thirty years), Kotte as capital from 1412, Parakramabahu VI\'s conquest of the Vanni and Jaffna (1450) and rule over the whole island, the secession of Kandy (1469), the Portuguese at Colombo (1505, 1518), the "Spoiling of Vijayabahu" (1521) that left Bhuvanekabahu VII the throne of Kotte while his brothers took Sitawaka and Raigama, to 1551, when Bhuvanekabahu VII was shot and the Portuguese placed his grandson Dharmapala on the throne as their client (I2, V1; S174 D4 a: Kotte merged into this polity). Nominal end: 1597 (Dharmapala bequeathed the kingdom to the King of Portugal). ' + KT_T[0],
          DAM_ZH1 + '毗罗阿罗吉湿伐罗篡位（1408—1411年），郑和舰队俘之（1411年），在明廷之僧伽罗使臣经皇帝提名选出王族之波罗迦罗摩跋呼六世（英文维基“明—科提之战”；《大英百科全书》1911年版：朝贡中国三十年），1412年起以科提为都，波罗迦罗摩跋呼六世征服万尼与贾夫纳（1450年）并统治全岛，康提分立（1469年），葡萄牙人至科伦坡（1505、1518年），“毗阇耶跋呼之劫”（1521年）后婆婆那迦跋呼七世得科提王位而其兄弟取悉达瓦卡与赖加马，至1551年婆婆那迦跋呼七世中枪身亡、葡萄牙人立其外孙达摩波罗为附庸止（I2，V1；S174 D4 a：科提并入本政权）。名义终止：1597年（达摩波罗将王国遗赠葡萄牙国王）。' + KT_T[1],
          cert='probable', sp='', ep='')
else:
    d.set_span(DAM, 1, end=1408, end_precision='', source=W)
    snote(DAM, 1, W + ';' + EBC + ';' + CLIO,
          DAM_EN1 + 'to 1408, the end of Bhuvanekabahu V\'s reign, when Vira Alakesvara of the Alagakkonara family ruled as regent until Zheng He\'s fleet captured him (1411) and Parakramabahu VI was chosen with Ming backing (enwiki "Ming–Kotte War"); Kotte is counted as a separate polity from 1412 (S174 D4 b). ' + KT_T[0],
          DAM_ZH1 + '至1408年婆婆那迦跋呼五世之治终止，阿罗吉湿伐罗家族之毗罗阿罗吉湿伐罗摄政，至郑和舰队俘之（1411年）、波罗迦罗摩跋呼六世借明之支持被选立（英文维基“明—科提之战”）；科提自1412年起另计为一政权（S174 D4 b）。' + KT_T[1],
          cert='probable', sp='', ep='')
    snote(KOT, 1, W + ';' + EBC,
          'the kingdom of Kotte, counted from 1412, when Parakramabahu VI, of the royal house, chosen by the Sinhalese envoys at the Ming court with the emperor\'s nomination after Zheng He captured Vira Alakesvara (1411), made Kotte his capital (S174 D4 b), through his conquest of the Vanni and Jaffna (1450), the secession of Kandy (1469), the Portuguese at Colombo (1505, 1518) and the "Spoiling of Vijayabahu" (1521), to 1551, when Bhuvanekabahu VII was shot and the Portuguese placed his grandson Dharmapala on the throne as their client (I2, V1). Nominal end: 1597 (Dharmapala bequeathed the kingdom to the King of Portugal). ' + KT_T[0],
          '科提王国，自1412年起计：郑和俘毗罗阿罗吉湿伐罗（1411年）后，在明廷之僧伽罗使臣经皇帝提名选出之王族波罗迦罗摩跋呼六世以科提为都（S174 D4 b）；经其征服万尼与贾夫纳（1450年），康提分立（1469年），葡萄牙人至科伦坡（1505、1518年）及“毗阇耶跋呼之劫”（1521年），至1551年婆婆那迦跋呼七世中枪身亡、葡萄牙人立其外孙达摩波罗为附庸止（I2，V1）。名义终止：1597年（达摩波罗将王国遗赠葡萄牙国王）。' + KT_T[1],
          cert='probable', sp='', ep='')
KOTTE = DAM if A4 else KOT

# --- Jaffna (D6) and Kalinga Magha's kingdom
JT = TIER('A', 'Ibn Battuta\'s account of the king of Jaffna (1344), within the first half of its years; the Aryacakravarti kings are named in the Kotagama inscription and the Jaffna chronicles (Yalpana Vaipava Malai, 18th century).',
          '伊本·白图泰关于贾夫纳王之记述（1344年），在其存续期之前半；阿利耶转轮王诸王见于科塔伽摩铭文及贾夫纳编年（《贾夫纳王统志》，18世纪）。')
JAF_MID_EN = ('the Aryacakravarti kings\' ascendancy in the 14th century, when Ibn Battuta found the king of Jaffna with a fleet at Puttalam (1344) and the southern kingdoms paid him tribute, their vassalage to Vijayanagara (from the 1380s; Cliopatria), to 1450, when Prince Sapumal conquered Jaffna for Kotte. ')
JAF_MID_ZH = ('14世纪阿利耶转轮王诸王之鼎盛，伊本·白图泰见贾夫纳王拥舰队于普塔勒姆（1344年），南方诸王国向其纳贡，其臣属毗奢耶那伽罗（1380年代起；Cliopatria），至1450年萨普马尔王子为科提征服贾夫纳止。')
if A6:
    d.set_span(JAF, 1, start=1323, end=1450, start_precision='circa', end_precision='', source=W, drop_phases=True)
    snote(JAF, 1, W + ';' + SESH + ';' + CLIO,
          'the Tamil kingdom of the Aryacakravarti dynasty in Jaffna, counted from c. 1323, when the expulsion of the last Pandyan ruler of Madurai by the Delhi Sultanate (after Malik Kafur\'s raid of 1310) let the kings of Jaffna establish their independence (Seshat; enwiki infobox: independence from the Pandyas 1323). The first Aryacakravarti, a Pandyan general or minister, was installed by the Pandyas in 1277 after the defeat of Savakanmaindan, and his successors were Pandyan feudatories (R1 a; S174 D6 a). Nominal start: 1277 (the Pandyan installation of Kulasekara Cinkaiariyan). Through ' + JAF_MID_EN + JT[0],
          '贾夫纳阿利耶转轮王朝之泰米尔王国，自约1323年起计：德里苏丹国逐马杜赖末代潘地亚统治者（继马利克·卡富尔1310年之袭击之后），贾夫纳诸王得以自立（Seshat；英文维基信息框：1323年脱离潘地亚独立）。首位阿利耶转轮王为潘地亚将领或大臣，1277年击败萨瓦坎马因丹后由潘地亚所立，其后继者为潘地亚之封臣（R1 a；S174 D6 a）。名义起始：1277年（潘地亚立俱罗塞迦罗·辛凯阿利扬）。经' + JAF_MID_ZH + JT[1],
          cert='disputed', sp='circa', ep='')
    MAG = ADD('MAG', 'Kingdom of Kalinga Magha', '迦陵伽·摩伽王国', 'LKA', W + ';' + EBC, 'Kalinga Magha', '', ('Kalinga Magha', '迦陵伽·摩伽'),
              [SP(1215, 1255, W + ';' + EBC,
                  'the kingdom of Kalinga Magha, an invader from Kalinga (claimed for the Eastern Gangas), who with soldiers from Kalinga, Kerala and the Tamil country deposed Parakrama Pandya at Polonnaruwa (1215), was consecrated king as Gangaraja Kalinga Vijayabahu (Gomarankadawala inscription, under Kulottunga III\'s overlordship), ruled Rajarata and the north, the traditional founder of the Jaffna kingdom in the Tamil chronicles, and fought the kings of Dambadeniya, to 1255, when Chandrabhanu of Tambralinga took the north (S174 D6 a: a house from outside, R2; the Pandyan-backed Aryacakravarti kings of Jaffna are counted from their independence, c. 1323). ' + TIER('A', 'the Tamil inscription of Gomarankadawala recording his consecration, and the Culavamsa\'s 13th-century account written at the time.', '戈马兰卡达瓦拉泰米尔铭文记其灌顶，及《小史》当时所撰之13世纪记述。')[0],
                  '来自羯陵伽之入侵者迦陵伽·摩伽（据称属东恒伽）之王国：其率羯陵伽、喀拉拉与泰米尔地区之兵废波隆纳鲁沃之波罗迦罗摩潘迪亚（1215年），以恒伽王羯陵伽毗阇耶跋呼之号灌顶为王（戈马兰卡达瓦拉铭文，在俱卢同伽三世宗主之下），统治王国地与北方，泰米尔编年奉为贾夫纳王国之传统创立者，与丹巴德尼亚诸王交战，至1255年单马令之旃陀罗婆奴取北方止（S174 D6 a：外来家族，R2；潘地亚扶立之贾夫纳阿利耶转轮王诸王自其约1323年独立起计）。' + TIER('A', '', '戈马兰卡达瓦拉泰米尔铭文记其灌顶，及《小史》当时所撰之13世纪记述。')[1], cert='disputed', sp='', ep='')],
              PH1(1215, 1255, 'x', 'x'), tier='A', reason='Kalinga Magha\'s kingdom split from the Jaffna Kingdom (S174 D6 a)')
else:
    MAG = None
    snote(JAF, 1, W + ';' + SESH + ';' + CLIO,
          'the Jaffna kingdom, counted from 1215, when Kalinga Magha took Polonnaruwa and, in the mainstream view (de Silva, Pathmanathan, Indrapala), founded the kingdom later ruled by the Aryacakravarti dynasty; through Chandrabhanu of Tambralinga and his son Savakanmaindan (1255–1277) under Pandyan suzerainty from 1258, the Aryacakravarti kings installed by the Pandyas (1277) and independent from c. 1323 (Seshat) (S174 D6 b: legacy start), ' + JAF_MID_EN + JT[0],
          '贾夫纳王国，自1215年起计：迦陵伽·摩伽取波隆纳鲁沃，主流观点（席尔瓦、帕特马纳坦、因德拉帕拉）以其建立后由阿利耶转轮王朝统治之王国；经单马令之旃陀罗婆奴及其子萨瓦坎马因丹（1255—1277年，1258年起受潘地亚宗主），潘地亚所立之阿利耶转轮王诸王（1277年）及约1323年独立（Seshat）（S174 D6 b：旧版起始），' + JAF_MID_ZH + JT[1],
          cert='probable', sp='', ep='')
snote(JAF, 2, W + ';' + EBC,
      'After a gap (1450–1467: conquered by Kotte, Prince Sapumal ruling Jaffna), Kanakasooriya Cinkaiariyan and his two sons returned from Madurai with mercenaries and restored the Aryacakravarti kingship (1467; §3.3), through Pararasasegaram and Cankili I, the Portuguese capture of Mannar (1560) and tribute to the Portuguese (by 1582), to 1591, when André Furtado de Mendonça\'s expedition killed Puviraja Pandaram and the Portuguese installed his son Ethirimana Cinkam as their client (I2, V1). Nominal end: 1619 (Cankili II defeated and the kingdom annexed by Portugal; EB 1911: 1617).',
      '经中断（1450—1467年：为科提所征服，萨普马尔王子治贾夫纳）后，迦那迦苏利耶·辛凯阿利扬及其二子率雇佣军自马杜赖返回，复阿利耶转轮王位（1467年；§3.3）；经波罗罗沙塞迦罗与旃吉利一世，葡萄牙取曼纳尔（1560年）及向葡萄牙纳贡（至1582年），至1591年安德烈·富尔塔多·德·门多萨远征杀布维罗阇·潘达拉姆、葡萄牙立其子埃提里马纳·辛甘为附庸止（I2，V1）。名义终止：1619年（旃吉利二世败亡，王国为葡萄牙吞并；《大英百科全书》1911年版：1617年）。',
      cert='probable', sp='', ep='', tag=False)

# --- Raigama (D5)
RAI = None
if A5:
    RAI = ADD('RAI', 'Kingdom of Raigama', '赖加马王国', 'LKA', W, '', '', ('Pararajasinha', '波罗罗阇僧诃'),
              [SP(1521, 1538, W, 'the kingdom of Raigama of Pararajasinha (Raigam Bandara), son of Vijayabahu VI of Kotte, who after the "Spoiling of Vijayabahu" (1521) ruled the part of Kotte around Raigama as its own realm beside his brothers\' Kotte and Sitawaka (enwiki "Kingdom of Sitawaka", "Pararajasinha"; the enwiki list of monarchs gives it a section), to his death in 1538, when Mayadunne of Sitawaka annexed it (S174 D5 a). No capital row: the seat at Raigama was not located in the sources read. ' + TIER('A', 'the Portuguese reports on the brothers\' partition and wars (from the 1520s), within the first half of its years.', '葡萄牙人关于兄弟分国与交战之报告（1520年代起），在其存续期之前半。')[0],
                  '波罗罗阇僧诃（赖甘班达罗）之赖加马王国：科提毗阇耶跋呼六世之子，“毗阇耶跋呼之劫”（1521年）后以赖加马一带之科提领地自立为国，与其兄弟之科提及悉达瓦卡并立（英文维基“悉达瓦卡王国”“波罗罗阇僧诃”；英文维基君主列表单列一节），至1538年其卒、悉达瓦卡之摩耶杜奈吞并之止（S174 D5 a）。无都城行：所读资料未能确定赖加马之驻地位置。' + TIER('A', '', '葡萄牙人关于兄弟分国与交战之报告（1520年代起），在其存续期之前半。')[1], cert='disputed')],
              PH1(1521, 1538, 'x', 'x'), tier='A', reason='S151 C159 era; tested in B17 (S174 D5 a)')

# --- Sitawaka, Kandy, Ceylon, Sri Lanka
snote(SIT, 1, W + ';' + EBC,
      'the kingdom of Sitawaka, counted from the "Spoiling of Vijayabahu" (1521), when Mayadunne, a son of Vijayabahu VI, took the hill country around Sitawaka as his share of Kotte, through his wars on Kotte with the Zamorin\'s help (1537–1543), the annexation of Raigama (1538), the victory at Mulleriyawa (1562), the conquest of most of Kotte (1565), Rajasinha I\'s conquest of Kandy (1582) and the siege of Colombo (1587–1588), to 1594, when Rajasinha I had died (1593), his successor Rajasuriya was killed and the kingdom broke up. ' + TIER('A', 'the Portuguese chronicles and reports (Couto, Queyroz) from the 1520s, within the first half of its years.', '葡萄牙编年与报告（科托、凯罗斯）自1520年代起，在其存续期之前半。')[0],
      '悉达瓦卡王国，自“毗阇耶跋呼之劫”（1521年）起计：毗阇耶跋呼六世之子摩耶杜奈取悉达瓦卡一带山地为其科提份地；经其借扎莫林之助攻科提（1537—1543年），吞并赖加马（1538年），穆莱里亚瓦之胜（1562年），征服科提大部（1565年），拉贾辛哈一世征服康提（1582年）及围科伦坡（1587—1588年），至1594年止：拉贾辛哈一世已卒（1593年），继位之罗阇苏利耶被杀，王国瓦解。' + TIER('A', '', '葡萄牙编年与报告（科托、凯罗斯）自1520年代起，在其存续期之前半。')[1],
      cert='probable', sp='', ep='')
d.set_span(KAN, 1, end=1815, end_precision='', source=W)
d.add_gap(KAN, last_year=1582, resume_year=1592, source=W, reason_en='conquered and annexed by Rajasinha I of Sitawaka (S174)', reason_zh='为悉达瓦卡之拉贾辛哈一世所征服并吞并（S174）')
KAN_T = TIER('A', 'Portuguese reports on the king of Kandy from the 1520s (Portuguese protection sought in 1522), within the first half of its years.', '葡萄牙人自1520年代起关于康提王之报告（1522年求葡萄牙保护），在其存续期之前半。')
snote(KAN, 1, W + ';' + EBC,
      'the kingdom of Kandy (Senkadagala), counted from 1469, when Senasammata Vikramabahu, of the royal house of Kotte, led the hill country\'s successful rebellion against Kotte and founded his own line at Kandy (enwiki "Kingdom of Kotte", "Senasammata Vikramabahu"; nominal homage to Kotte is no failure of I5: the succession and wars were his own), through the alliance with the Portuguese against Sitawaka (1522) and the Portuguese and Kotte invasion of 1546, to 1582, when Rajasinha I of Sitawaka conquered and annexed Kandy and its king fled to the Portuguese. Nominal start: 1521 (Kandy asserted its full independence after the "Spoiling of Vijayabahu", enwiki "Kingdom of Kandy"). ' + KAN_T[0],
      '康提王国（僧伽陀伽罗），自1469年起计：科提王族之犀那三摩多毗迦罗摩跋呼领导山地反科提成功，于康提开创己系（英文维基“科提王国”“犀那三摩多毗迦罗摩跋呼”；对科提之名义臣服不违I5：继承与战争皆由己出）；经与葡萄牙结盟抗悉达瓦卡（1522年）及1546年葡萄牙与科提之入侵，至1582年悉达瓦卡之拉贾辛哈一世征服并吞并康提、其王投奔葡萄牙人止。名义起始：1521年（“毗阇耶跋呼之劫”后康提宣告完全独立，英文维基“康提王国”）。' + KAN_T[1],
      cert='probable', sp='', ep='')
snote(KAN, 2, W + ';' + EBC,
      'After a gap (1582–1592: annexed by Sitawaka under a viceroy), Konappu Bandara, son of Rajasinha I\'s rebel viceroy Wirasundara, returned with Portuguese support, seized the throne as Vimaladharmasuriya I (1592) and married Kusumasana Devi (Dona Catherina), the daughter of the last king (§3.3: the heiress\'s husband, jure uxoris, 10 years; the kingdom\'s title and order restored), through the wars with the Portuguese (Danture 1594, Randeniwela 1630, Gannoruwa 1638), the alliance with the Dutch (1638) and the expulsion of the Portuguese (1656–1658), the Dutch seizure of the ports (1665), the Nayak kings from 1739, the war of 1761–1765 and the treaty of 1766, which gave the Dutch the whole coast, and the First Kandyan War (1803–1805), to 1815, when the British took Kandy with the help of Kandyan chiefs, captured Sri Vikrama Rajasinha and concluded the Kandyan Convention (2 March 1815), which passed the sovereignty of the island to the British crown (EB 1911).',
      '经中断（1582—1592年：为悉达瓦卡吞并，置总督）后，拉贾辛哈一世之叛变总督维拉孙达拉之子科纳普·班达拉借葡萄牙之助返回，夺位为毗摩罗达摩苏利耶一世（1592年），并娶末代国王之女俱苏摩沙那提毗（多娜·卡塔琳娜）（§3.3：女继承人之夫，依妻权，10年；王国名号与秩序恢复）；经与葡萄牙之战（丹图雷1594年、兰德尼韦拉1630年、甘诺鲁瓦1638年），与荷兰结盟（1638年）及逐葡萄牙人（1656—1658年），荷兰夺诸港（1665年），1739年起之纳亚克诸王，1761—1765年之战及1766年条约将全部海岸让予荷兰，及第一次康提战争（1803—1805年），至1815年英国借康提诸首领之助取康提、俘室利毗迦罗摩罗阇僧诃并缔结《康提协定》（1815年3月2日），全岛主权归英国王室止（《大英百科全书》1911年版）。',
      cert='probable', sp='', ep='', tag=False)
snote(CEY, 1, W,
      'the Dominion of Ceylon, counted from independence on 4 February 1948 under the Ceylon Independence Act 1947, a Commonwealth realm with a parliamentary constitution (the Soulbury constitution) and British bases kept by the defence agreement until 1957, through the premierships of D. S. Senanayake, the Sinhala Only Act (1956), the nationalisations of the 1960s and the JVP insurrection (1971), to the republican constitution of 22 May 1972 (R1: monarchy to republic). ' + TIER('A', 'contemporary records throughout.', '全程有同时代记载。')[0],
      '锡兰自治领，自1947年《锡兰独立法》下1948年2月4日独立起计：为英联邦王国，行议会制宪法（索尔伯里宪法），依防务协定英国基地保留至1957年；经斯蒂芬·塞纳纳亚克等任总理，《唯僧伽罗语法》（1956年），1960年代之国有化与人民解放阵线起义（1971年），至1972年5月22日共和宪法止（R1：君主制改共和制）。' + TIER('A', '', '全程有同时代记载。')[1],
      cert='probable', sp='', ep='')
snote(SRL, 1, W,
      'Sri Lanka, counted from the republican constitution of 22 May 1972 (Republic of Sri Lanka), through the constitution of 7 September 1978 with an executive presidency and the name Democratic Socialist Republic of Sri Lanka (a phase, v1.9), the civil war with the LTTE (1983–2009; the LTTE-held areas are recorded under R6 a, C197), the Indian peacekeeping force (1987–1990) and the JVP insurrection (1987–1989), the ceasefire of 2002 and the tsunami of 2004, to the present. ' + TIER('A', 'contemporary records throughout.', '全程有同时代记载。')[0],
      '斯里兰卡，自1972年5月22日共和宪法（斯里兰卡共和国）起计；经1978年9月7日宪法设行政总统制并改名斯里兰卡民主社会主义共和国（阶段，v1.9），与猛虎组织之内战（1983—2009年；猛虎组织控制区依R6 a记录，C197），印度维和部队（1987—1990年）与人民解放阵线起义（1987—1989年），2002年停火与2004年海啸，至今。' + TIER('A', '', '全程有同时代记载。')[1],
      cert='probable', sp='', ep='')

# ------------------------------------------------------------------ 3. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
LIM = g('C', 'Limited evidence; ordinary for the region and time.', '证据有限；本地区当时一般水平。')
SOC_C = g('C', 'Ordinary for the time: village communities, tank farming, dearth in war.', '同时代一般水平：村社与水塘农业，战时饥馑。')
T_IRR = g('C', 'Village tanks and channels of the dry zone.', '旱区之村塘与水渠。')
def M(a, y, asrc, nen, nzh, p, dens=None, amethod='estimate', acert='disputed', pmethod='estimate', psrc=W, pcert='disputed', pnote=None):
    pe = pnote or ('Population: estimate from an assumed density of {d}/km² over the stored area (order of magnitude; disputed).'.format(d=dens),
                   '人口：按所存面积与每平方公里{d}人之假定密度估计（数量级；有争议）。'.format(d=dens))
    return (a, y, amethod, asrc, acert, p, y, pmethod, psrc, pcert, 'Area: ' + nen + ' ' + pe[0], '面积：' + nzh + pe[1])
def EST(a, y, en, zh, p, src=W):
    return M(a, y, src, f'estimate for {en} (order of magnitude).', f'据{zh}估计（数量级）。', p, dens=round(p * 1000 / a, 1))
def CLI(a, y, en, zh, p):
    return M(a, y, CLIO, f'Cliopatria v0.21 polygon ({en}).', f'Cliopatria v0.21多边形（{zh}）。', p, dens=round(p * 1000 / a, 1), amethod='gis', acert='probable')
def MOD(y, p, py, pnote_en, pnote_zh):
    return (65.61, y, 'published', 'cia_wfb', 'certain', p, py, 'census', W, 'probable',
            'Area: 65.61 thousand km² (CIA World Factbook), one figure for every phase (D15). Population: ' + pnote_en,
            '面积：65.61千平方公里（CIA《世界概况》），各阶段取同一数值（D15）。人口：' + pnote_zh)
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)
SPEC = {}
ISL = ('the whole island', '全岛')
# --- the early kingdom phases (used by EARLY under D2 a, by ANU under D2 b)
E_1 = X3(-437, -307, 'Pandukabhaya and Mutasiva', '般度迦跋耶与牟陀悉婆',
         'From Pandukabhaya\'s founding of Anuradhapura (c. 437 BCE, chronicle date): the city laid out with tanks, quarters and cemeteries (Mahavamsa), Mutasiva\'s Mahamegha garden, until Devanampiya Tissa\'s accession (307 BCE).',
         '自般度迦跋耶建阿努拉德普勒（约前437年，编年年代）起：城中设水塘、街区与墓地（《大史》），牟陀悉婆之大云园，至天爱帝须即位（前307年）止。',
         EST(7.5, -350, 'the core of Rajarata around Anuradhapura', '阿努拉德普勒周边王国地核心区', 0.14),
         CC(LIM, LIM, LIM, g('C', 'Abhaya and Jaya tanks at Anuradhapura (Mahavamsa).', '阿努拉德普勒之阿跋耶塘与阇耶塘（《大史》）。'), LIM, LIM))
E_2 = X3(-307, -237, 'Devanampiya Tissa and the coming of Buddhism', '天爱帝须与佛教传入',
         'From Devanampiya Tissa\'s accession (307 BCE; Geiger 247 BCE): Mahinda\'s mission from Ashoka\'s empire, the Mahavihara, the Thuparama and the Bodhi tree, and his brothers\' reigns, until Suratissa was killed by Sena and Guttika (237 BCE).',
         '自天爱帝须即位（前307年；盖格作前247年）起：阿育王之国遣摩哂陀传法，大寺、塔园寺与菩提树，及其诸弟之治，至须罗帝须为塞那与古帝迦所杀（前237年）止。',
         EST(11.5, -280, 'Rajarata under Devanampiya Tissa', '天爱帝须治下之王国地', 0.24),
         CC(LIM, LIM, g('B', 'Mahinda\'s mission; the Mahavihara and Thuparama founded; the Bodhi sapling planted.', '摩哂陀传法；创大寺与塔园寺；植菩提树枝。'), LIM, LIM, LIM))
E_3 = X3(-215, -205, 'Asela', '阿色罗',
         'Short phase: the whole of the later span. From Asela\'s defeat of Sena and Guttika (215 BCE) until Elara took Anuradhapura (205 BCE).',
         '短阶段：后一存续区间之全部。自阿色罗击败塞那与古帝迦（前215年）起，至埃拉拉取阿努拉德普勒（前205年）止。',
         EST(9.5, -210, 'Rajarata under Asela', '阿色罗治下之王国地', 0.21), CC(LIM, LIM, LIM, LIM, LIM, LIM))
B_1 = X3(-161, -103, 'Dutugemunu and his brothers', '杜多伽摩尼及其诸弟',
         'From Dutugemunu\'s victory over Elara (161 BCE): the Ruwanwelisaya and the Lovamahapaya, Saddha Tissa and his sons, until the Five Dravidians overthrew Vattagamani Abhaya (103 BCE).',
         '自杜多伽摩尼胜埃拉拉（前161年）起：大塔与铜殿，萨陀帝须及其诸子，至五达罗毗荼王推翻瓦陀伽摩尼·阿跋耶（前103年）止。',
         CLI(73.53, -150, 'Anurādhapura, -291–77, the whole island', '阿努拉德普勒，前291—77年，全岛', 0.8),
         CC(ORD, g('B', 'Dutugemunu defeated 32 chiefs and Elara, uniting the island (161 BCE).', '杜多伽摩尼败三十二首领及埃拉拉，统一全岛（前161年）。'),
            g('B', 'Ruwanwelisaya and the Lovamahapaya (Brazen Palace) built; eleven Mahavamsa chapters on Dutugemunu.', '建大塔与铜殿；《大史》以十一章记杜多伽摩尼。'),
            g('B', 'Ruwanwelisaya, one of the largest brick stupas of its age.', '大塔，当时最大砖塔之一。'),
            g('C', 'First rule over the whole island; relatives as sub-kings of the provinces.', '首次统治全岛；宗亲任各地副王。'), SOC_C))
B_2a = X3(-89, -44, 'Vattagamani\'s restoration', '瓦陀伽摩尼复位',
          'After the gap: Vattagamani Abhaya\'s return (89 BCE), the Abhayagiri monastery, the Tipitaka written down at Aluvihara, his successors and Queen Anula, until her death at Kutakanna Tissa\'s hands (44 BCE).',
          '中断之后：瓦陀伽摩尼·阿跋耶复位（前89年），无畏山寺，阿卢寺写定三藏，其后继者与阿努拉女王，至其为库塔坎纳帝须所杀（前44年）止。',
          CLI(73.53, -80, 'Anurādhapura, -291–77, the whole island', '阿努拉德普勒，前291—77年，全岛', 0.85),
          CC(ORD, g('C', 'Vattagamani regained the throne after fourteen years in hiding.', '瓦陀伽摩尼隐匿十四年后复位。'),
             g('B', 'Pali Tipitaka first written down at Aluvihara; Abhayagiri monastery founded.', '巴利三藏首次于阿卢寺写定；建无畏山寺。'), T_IRR,
             g('D', 'Six rulers in 48–44 BCE amid Queen Anula\'s poisonings.', '前48—前44年间六主更迭，阿努拉女王毒杀诸夫。'), SOC_C))
B_2b = X3(-103, -44, 'The Five Dravidians and Vattagamani', '五达罗毗荼王与瓦陀伽摩尼',
          'From the Five Dravidians\' seizure of Anuradhapura (103 BCE): their rule in turn, Vattagamani Abhaya\'s return (89 BCE), the Tipitaka written down at Aluvihara and Queen Anula, until her death (44 BCE).',
          '自五达罗毗荼王据阿努拉德普勒（前103年）起：其相继统治，瓦陀伽摩尼·阿跋耶复位（前89年），阿卢寺写定三藏与阿努拉女王，至其卒（前44年）止。',
          CLI(73.53, -80, 'Anurādhapura, -291–77, the whole island', '阿努拉德普勒，前291—77年，全岛', 0.85),
          CC(ORD, g('C', 'Vattagamani regained the throne after fourteen years in hiding.', '瓦陀伽摩尼隐匿十四年后复位。'),
             g('B', 'Pali Tipitaka first written down at Aluvihara; Abhayagiri monastery founded.', '巴利三藏首次于阿卢寺写定；建无畏山寺。'), T_IRR,
             g('D', 'Five Dravidian rulers deposing each other; six rulers in 48–44 BCE.', '五达罗毗荼王相互废立；前48—前44年间六主更迭。'), SOC_C))
B_3 = X3(-44, 67, 'Kutakanna Tissa to Subharaja', '库塔坎纳帝须至须跋罗阇',
         'From Kutakanna Tissa\'s accession (44 BCE): Bhatika Abhaya and Mahadathika Mahanaga, the whole island held to Amandagamani (enwiki), until Subharaja, a palace porter, ended the Vijayan line (67).',
         '自库塔坎纳帝须即位（前44年）起：跋提迦跋耶与摩诃达提迦摩诃那伽，至阿曼达伽摩尼仍据全岛（英文维基），至宫门守卫须跋罗阇终结毗阇耶王统（67年）止。',
         CLI(73.53, 1, 'Anurādhapura, -291–77, the whole island', '阿努拉德普勒，前291—77年，全岛', 0.9),
         CC(ORD, g('C', 'Whole island held from Kutakanna Tissa to Amandagamani (enwiki).', '自库塔坎纳帝须至阿曼达伽摩尼据有全岛（英文维基）。'), ORD, T_IRR,
            g('C', 'A palace usurpation ended the Vijayan line (Subharaja, 60).', '宫廷篡位终结毗阇耶王统（须跋罗阇，60年）。'), SOC_C))
B_4 = X3(67, 143, 'Vasabha and Gajabahu I', '瓦萨巴与伽阇跋呼一世',
         'From Vasabha\'s accession, the first Lambakanna king (67): his tanks, canals and fortifications of Anuradhapura, Gajabahu I\'s raid on the Chola country, until Bhatika Tissa\'s accession (143).',
         '自兰巴甘那家族首王瓦萨巴即位（67年）起：其水塘、水渠与阿努拉德普勒城防，伽阇跋呼一世袭朱罗，至跋提迦帝须即位（143年）止。',
         CLI(73.53, 120, 'Anurādhapura, 78–438, the whole island', '阿努拉德普勒，78—438年，全岛', 1.0),
         CC(g('B', 'Vasabha\'s eleven tanks and twelve canals; trade at the port of Mantai.', '瓦萨巴之十一水塘与十二水渠；曼泰港贸易。'),
            g('B', 'Gajabahu I raided the Chola country and brought back 12,000 captives (Mahavamsa).', '伽阇跋呼一世袭朱罗，掳回一万二千人（《大史》）。'), ORD,
            g('B', 'Large reservoirs and canals of Vasabha in the dry zone.', '瓦萨巴于旱区所建之大型水库与水渠。'),
            g('C', 'Vasabha\'s edicts and the fortified capital.', '瓦萨巴之敕令与设防都城。'), SOC_C))
B_5 = X3(143, 274, 'Later Lambakanna kings', '后期兰巴甘那诸王',
         'From Bhatika Tissa\'s accession (143): Voharika Tissa\'s laws and the Vaitulya controversy, the short reigns and palace coups of the 240s, until Mahasena\'s accession (274).',
         '自跋提迦帝须即位（143年）起：毗诃利迦帝须之律法与方广派之争，240年代之短促在位与宫廷政变，至摩诃犀那即位（274年）止。',
         CLI(73.53, 200, 'Anurādhapura, 78–438, the whole island', '阿努拉德普勒，78—438年，全岛', 1.05),
         CC(ORD, ORD, g('C', 'Vaitulya (Mahayana) controversy under Voharika Tissa.', '毗诃利迦帝须时之方广派（大乘）之争。'), T_IRR,
            g('C', 'Short reigns and palace coups in the 240s.', '240年代在位短促、宫廷政变。'), SOC_C))
B_6 = X3(274, 365, 'Mahasena to Buddhadasa', '摩诃犀那至佛陀达沙',
         'From Mahasena\'s accession (274): the Jetavana monastery and his tanks, the Tooth Relic brought from Kalinga under Sirimeghavanna, Buddhadasa\'s physicians, until Upatissa I\'s accession (365).',
         '自摩诃犀那即位（274年）起：祇园寺及其水塘，悉利迷伽梵那时佛牙自羯陵伽传入，佛陀达沙之医者，至邬波帝须一世即位（365年）止。',
         CLI(73.53, 300, 'Anurādhapura, 78–438, the whole island', '阿努拉德普勒，78—438年，全岛', 1.1),
         CC(g('B', 'Mahasena\'s sixteen tanks, Minneriya among them, and a great canal.', '摩诃犀那之十六水塘（含明内日耶）与大水渠。'), ORD,
            g('B', 'Jetavana monastery; the Tooth Relic enshrined as a palladium of kingship.', '祇园寺；佛牙供奉为王权之护符。'),
            g('B', 'Jetavanaramaya, among the tallest structures of the ancient world.', '祇园寺塔，古代世界最高建筑之一。'), ORD,
            g('B', 'Buddhadasa\'s physicians and hospitals in the villages (Culavamsa).', '佛陀达沙于各村置医者与医院（《小史》）。')))
B_7a = X3(365, 429, 'Upatissa I to Mittasena', '邬波帝须一世至弥多犀那',
          'From Upatissa I\'s accession (365): Faxian\'s stay at the Abhayagiri (c. 410), embassies to the Chinese court, Buddhaghosa\'s commentaries under Mahanama, until Pandu overthrew Mittasena (429).',
          '自邬波帝须一世即位（365年）起：法显驻无畏山寺（约410年），遣使中国，摩诃那摩时觉音之注释，至潘度推翻弥多犀那（429年）止。',
          CLI(73.53, 410, 'Anurādhapura, 78–438, the whole island', '阿努拉德普勒，78—438年，全岛', 1.15),
          CC(ORD, ORD, g('B', 'Buddhaghosa\'s Pali commentaries at the Mahavihara; Faxian\'s stay (c. 410).', '觉音于大寺作巴利注释；法显驻锡（约410年）。'), T_IRR,
             g('C', 'Embassies to the Chinese court from the early 5th century.', '5世纪初起遣使中国朝廷。'), SOC_C))
B_7b = X3(365, 455, 'Upatissa I to the Pandyan kings', '邬波帝须一世至潘地亚诸王',
          'From Upatissa I\'s accession (365): Faxian\'s stay (c. 410), Buddhaghosa\'s commentaries, and the six Pandyan kings at Anuradhapura (429–455), until Dhatusena defeated Pithiya (455).',
          '自邬波帝须一世即位（365年）起：法显驻锡（约410年），觉音之注释，及潘地亚六王据阿努拉德普勒（429—455年），至驮都犀那击败毗提亚（455年）止。',
          CLI(73.53, 410, 'Anurādhapura, 78–438, the whole island', '阿努拉德普勒，78—438年，全岛', 1.15),
          CC(ORD, ORD, g('B', 'Buddhaghosa\'s Pali commentaries at the Mahavihara; Faxian\'s stay (c. 410).', '觉音于大寺作巴利注释；法显驻锡（约410年）。'), T_IRR,
             g('C', 'Embassies to China; twenty-six years of Pandyan rule (429–455).', '遣使中国；潘地亚统治二十六年（429—455年）。'), SOC_C))
B_8 = X3(455, 564, 'Dhatusena and the Moriya house', '驮都犀那与摩利耶家族',
         'From Dhatusena\'s restoration (455): the Kalawewa and its canal, Kashyapa I at Sigiriya (477–495), Moggallana I\'s return with Indian troops and his successors, until Aggabodhi I\'s accession (564).',
         '自驮都犀那复国（455年）起：卡拉塘及其水渠，迦叶一世据锡吉里耶（477—495年），目犍连一世率印度兵返回及其后继者，至阿伽菩提一世即位（564年）止。',
         CLI(73.53, 480, 'Anurādhapura, 439–616, the whole island', '阿努拉德普勒，439—616年，全岛', 1.2),
         CC(g('B', 'Dhatusena\'s Kalawewa with the 87 km Jaya Ganga canal.', '驮都犀那之卡拉塘及长87公里之阇耶恒河渠。'),
            g('C', 'Moggallana I won the throne with Indian troops (495).', '目犍连一世借印度兵夺位（495年）。'),
            g('B', 'Sigiriya frescoes and mirror-wall verses; the Mahavamsa composed.', '锡吉里耶壁画与镜壁诗；《大史》撰成。'),
            g('B', 'Sigiriya rock palace with its water gardens.', '锡吉里耶岩宫及其水园。'),
            g('C', 'Parricide (477) and fratricidal succession.', '弑父（477年）与兄弟相残之继承。'), SOC_C))
B_9 = X3(564, 691, 'Aggabodhi I to the seventh-century wars', '阿伽菩提一世至七世纪之战',
         'From Aggabodhi I\'s accession (564): Aggabodhi II, the civil wars of the 7th century with Tamil and Pallava mercenaries, the plundering of monasteries, until Manavamma\'s accession (691).',
         '自阿伽菩提一世即位（564年）起：阿伽菩提二世，7世纪借泰米尔与帕拉瓦雇佣军之内战，寺院遭劫，至摩那婆摩即位（691年）止。',
         CLI(73.53, 600, 'Anurādhapura, 439–616, the whole island', '阿努拉德普勒，439—616年，全岛', 1.25),
         CC(ORD, g('C', 'Civil wars fought with Tamil and Pallava mercenaries.', '借泰米尔与帕拉瓦雇佣军之内战。'), ORD, T_IRR,
            g('D', 'Frequent usurpations; monasteries plundered by Dathopa Tissa I and Kassapa II.', '篡位频仍；达多波帝须一世与迦叶二世劫掠寺院。'), SOC_C))
B_10 = X3(691, 846, 'Manavamma and the Pallava alliance', '摩那婆摩与帕拉瓦联盟',
          'Long phase: no turning point between Manavamma\'s accession and Sena I\'s reign is recorded in the sources read. From Manavamma\'s accession with Pallava help (691): the second Lambakanna house, Arab merchants at the ports, until Sena I\'s accession (846).',
          '长阶段：所读资料未载摩那婆摩即位至犀那一世之间之转折点。自摩那婆摩借帕拉瓦之助即位（691年）起：后兰巴甘那家族，阿拉伯商人聚于诸港，至犀那一世即位（846年）止。',
          CLI(73.53, 750, 'Anurādhapura, 617–1014, the whole island', '阿努拉德普勒，617—1014年，全岛', 1.3),
          CC(g('C', 'Arab merchants settled at the ports by the 9th century.', '至9世纪阿拉伯商人定居诸港。'), ORD, ORD, T_IRR,
             g('C', 'Pallava patronage of the throne from Manavamma.', '自摩那婆摩起王位受帕拉瓦扶持。'), SOC_C))
B_11 = X3(846, 993, 'Sena I to Mahinda V', '犀那一世至摩醯陀五世',
          'From Sena I\'s accession (846): the Pandyan sack of Anuradhapura, Sena II\'s sack of Madurai (862), Udaya I\'s recorded judgments, the wars with the Cholas over the Pandyan regalia, until Rajaraja I took Rajarata (993).',
          '自犀那一世即位（846年）起：潘地亚洗劫阿努拉德普勒，犀那二世洗劫马杜赖（862年），优陀耶一世录判例，为潘地亚王器与朱罗交战，至罗阇罗阇一世取王国地（993年）止。',
          CLI(73.53, 900, 'Anurādhapura, 617–1014, the whole island', '阿努拉德普勒，617—1014年，全岛', 1.35),
          CC(ORD, g('B', 'Sena II\'s army sacked Madurai (862) and placed a Pandyan prince on the throne.', '犀那二世之军洗劫马杜赖（862年）并立潘地亚王子。'), ORD, T_IRR,
             g('C', 'Udaya I kept judgments in the royal library as precedents.', '优陀耶一世将判例存于王室图书馆。'), SOC_C))
B_12 = X3(993, 1017, 'The Chola conquest of Rajarata', '朱罗征服王国地',
          'From Rajaraja I\'s conquest of Rajarata (993): Mahinda V in Ruhuna with an unpaid army, until Rajendra I took Ruhuna and carried him to India (1017).',
          '自罗阇罗阇一世征服王国地（993年）起：摩醯陀五世据卢呼纳，军饷不继，至拉金德拉一世取卢呼纳并掳其入印度（1017年）止。',
          EST(35, 1000, 'Ruhuna and the hill country after the loss of Rajarata', '失王国地后之卢呼纳与山地', 0.6),
          CC(g('D', 'Taxes could not be collected; the army unpaid (Culavamsa).', '赋税无法征收；军饷不继（《小史》）。'),
             g('D', 'Rajarata lost to Rajaraja I (993).', '王国地失于罗阇罗阇一世（993年）。'), ORD, ORD,
             g('D', 'A mercenary revolt drove Mahinda V to Ruhuna.', '雇佣军叛变迫摩醯陀五世退守卢呼纳。'),
             g('D', 'Anuradhapura sacked; flight to the south.', '阿努拉德普勒遭劫；民众南逃。')))
B_13 = X3(1029, 1070, 'Kings in Ruhuna', '卢呼纳诸王',
          'After the gap: Kassapa VI in Ruhuna (1029–1040), the short reigns to Loka and Kassapa VII, Vijayabahu I\'s seventeen-year war, until the Cholas withdrew and he made Polonnaruwa his capital (1070).',
          '中断之后：迦叶六世据卢呼纳（1029—1040年），至洛迦与迦叶七世之短促在位，毗阇耶跋呼一世十七年之战，至朱罗撤离、其以波隆纳鲁沃为都（1070年）止。',
          EST(23, 1060, 'Ruhuna and Dakkhinadesa', '卢呼纳与南国', 0.43),
          CC(g('D', 'Ruhuna\'s small settlements raided by Chola armies.', '卢呼纳之小聚落屡遭朱罗军袭掠。'),
             g('C', 'Vijayabahu I\'s war of attrition drove out the Cholas (1070).', '毗阇耶跋呼一世之消耗战逐出朱罗（1070年）。'), LIM, LIM,
             g('D', 'Eight rulers in forty-one years; chiefs changing sides.', '四十一年间八主；诸首领反复。'),
             g('D', 'Raids and sieges across Rohana and Dakkhinadesa.', '卢呼纳与南国之间袭掠与围城不断。')))
if A2:
    SPEC[EARLY] = [E_1, E_2, E_3]
    SPEC[ANU] = [B_1, B_2a, B_3, B_4, B_5, B_6, B_7a, B_8, B_9, B_10, B_11, B_12] + ([B_13] if A3 else [])
    SPEC[CONQ['SG']] = [X3(-237, -215, 'Sena and Guttika at Anuradhapura', '塞那与古帝迦据阿努拉德普勒', 'The whole polity (tier B): the joint reign from the killing of Suratissa (237 BCE) until Asela defeated them (215 BCE).', '整个政权（B级）：自杀须罗帝须（前237年）起之共治，至阿色罗击败之（前215年）止。',
                                EST(8.5, -225, 'Rajarata under Sena and Guttika', '塞那与古帝迦治下之王国地', 0.19), CC(LIM, LIM, LIM, LIM, LIM, LIM))]
    SPEC[CONQ['EL']] = [X3(-205, -161, 'Elara at Anuradhapura', '埃拉拉据阿努拉德普勒', 'The whole polity (tier B): from Elara\'s capture of Anuradhapura (205 BCE) until his death in battle with Dutugemunu (161 BCE).', '整个政权（B级）：自埃拉拉取阿努拉德普勒（前205年）起，至其与杜多伽摩尼交战阵亡（前161年）止。',
                                EST(24, -180, 'Pihiti Rata, the land north of the Mahaweli', '马哈韦利河以北之毗湿底国', 0.38),
                                CC(LIM, g('C', 'Held Rajarata for 44 years against the princes of Ruhuna.', '据王国地四十四年以抗卢呼纳诸王子。'), LIM, LIM,
                                   g('C', 'Remembered in the Mahavamsa for even-handed justice.', '《大史》称其断案公正。'), LIM))]
    SPEC[CONQ['FD']] = [X3(-103, -89, 'The Five Dravidians', '五达罗毗荼王', 'Short phase: the whole polity (tier B). From the overthrow of Vattagamani Abhaya (103 BCE) until his return (89 BCE).', '短阶段：整个政权（B级）。自推翻瓦陀伽摩尼·阿跋耶（前103年）起，至其复位（前89年）止。',
                                EST(26, -95, 'Rajarata under the Five Dravidians', '五达罗毗荼王治下之王国地', 0.45),
                                CC(LIM, LIM, LIM, LIM, g('D', 'Five rulers in fourteen years, each deposed by the next.', '十四年间五主，相继废立。'), LIM))]
    SPEC[CONQ['SD']] = [X3(429, 455, 'The Six Dravidians', '六达罗毗荼王', 'The whole polity (tier B): from Pandu\'s overthrow of Mittasena (429) until Dhatusena defeated Pithiya (455).', '整个政权（B级）：自潘度推翻弥多犀那（429年）起，至驮都犀那击败毗提亚（455年）止。',
                                EST(27, 440, 'Rajarata under the Pandyan kings', '潘地亚诸王治下之王国地', 0.5),
                                CC(LIM, LIM, LIM, LIM, g('D', 'Six kings in twenty-six years; resistance in Ruhuna.', '二十六年间六王；卢呼纳持续抵抗。'), LIM))]
else:
    B_3x = X3(-237, -161, 'Foreign kings at Anuradhapura', '阿努拉德普勒之外来诸王',
              'From the killing of Suratissa by Sena and Guttika (237 BCE): their joint reign, Asela (215–205 BCE) and Elara\'s 44 years, while the Vijayan princes held Ruhuna, until Dutugemunu defeated Elara (161 BCE).',
              '自塞那与古帝迦杀须罗帝须（前237年）起：二人共治，阿色罗（前215—前205年）及埃拉拉四十四年，毗阇耶系王子据卢呼纳，至杜多伽摩尼败埃拉拉（前161年）止。',
              EST(14.5, -190, 'Rajarata under the foreign kings', '外来诸王治下之王国地', 0.29),
              CC(LIM, LIM, LIM, LIM, g('C', 'Elara remembered for justice; the island divided among principalities.', '埃拉拉以公正见称；全岛分为诸公国。'), LIM))
    SPEC[ANU] = [E_1, E_2, B_3x, B_1, B_2b, B_3, B_4, B_5, B_6, B_7b, B_8, B_9, B_10, B_11, B_12] + ([B_13] if A3 else [])
    if not A1:
        pass
if not A1:
    SPEC[TAM] = [X3(-543, -437, 'Vijaya and his successors', '毗阇耶及其后继者', 'The whole polity (tier B): from the landing of Vijaya (543 BCE, chronicle date) through Upatissa, Panduvasdeva, Abhaya and Tissa at Tambapanni and Upatissa Nuwara, until Pandukabhaya founded Anuradhapura (437 BCE).',
                        '整个政权（B级）：自毗阇耶登岸（前543年，编年年代）起，经邬波帝须、般度婆须提婆、阿跋耶与帝须据坦巴潘尼与优波帝沙城，至般度迦跋耶建阿努拉德普勒（前437年）止。',
                        EST(4.5, -500, 'the north-west coast around Tambapanni and Upatissa Nuwara', '坦巴潘尼与优波帝沙城一带之西北海岸', 0.075), CC(LIM, LIM, LIM, LIM, LIM, LIM))]
# --- Polonnaruwa
P_1 = X3(POL_S, 1111, 'Vijayabahu I', '毗阇耶跋呼一世',
         ('From Vijayabahu I\'s capture of Polonnaruwa (1070): ' if A3 else 'From Vijayabahu I\'s accession in Ruhuna (1055): the war that expelled the Cholas (1070), ') + 'the restoration of the tanks and of the sangha with monks from Pagan, the embassy to Burma, until his death and Jayabahu I\'s brief reign (1111).',
         ('自毗阇耶跋呼一世取波隆纳鲁沃（1070年）起：' if A3 else '自毗阇耶跋呼一世于卢呼纳即位（1055年）起：逐朱罗之战（1070年），') + '修复水塘，自蒲甘请僧重建僧团，遣使缅甸，至其卒与阇耶跋呼一世短暂在位（1111年）止。',
         CLI(73.51, 1080, 'Kingdom of Polonnaruwa, 1072–1249, the whole island', '波隆纳鲁沃王国，1072—1249年，全岛', 1.4),
         CC(g('C', 'The irrigation network restored after the Chola war.', '朱罗战后修复灌溉网络。'), g('B', 'Expelled the Cholas from the island (1070).', '逐朱罗出岛（1070年）。'),
            g('C', 'The sangha restored with ordination from Pagan.', '借蒲甘授戒重建僧团。'), T_IRR, g('C', 'Reunited the island; Rohana under a sub-king.', '重新统一全岛；卢呼纳置副王。'), SOC_C))
P_2 = X3(1111, 1153, 'The divided realm', '分裂之王国',
         'From Vikramabahu I\'s seizure of Polonnaruwa (1111): Vikramabahu I and Gajabahu II holding Rajarata while their kinsmen held Ruhuna and Dakkhinadesa, Parakramabahu\'s rise in Dakkhinadesa, until he took Polonnaruwa (1153).',
         '自毗迦罗摩跋呼一世夺波隆纳鲁沃（1111年）起：毗迦罗摩跋呼一世与伽阇跋呼二世据王国地，其宗亲据卢呼纳与南国，波罗迦罗摩跋呼崛起于南国，至其取波隆纳鲁沃（1153年）止。',
         EST(24.5, 1130, 'Rajarata under Vikramabahu I and Gajabahu II', '毗迦罗摩跋呼一世与伽阇跋呼二世治下之王国地', 0.59),
         CC(ORD, ORD, ORD, T_IRR, g('D', 'Rajarata, Ruhuna and Dakkhinadesa under rival kings of one house.', '王国地、卢呼纳与南国分属同族之敌对诸王。'), SOC_C))
P_3 = X3(1153, 1186, 'Parakramabahu I', '波罗迦罗摩跋呼一世',
         'From Parakramabahu I\'s capture of Polonnaruwa (1153): Ruhuna subdued (1158–1160), the Parakrama Samudra and the irrigation works, the council of the sangha, the wars in the Pandya country and against Ramanna, until his death (1186).',
         '自波罗迦罗摩跋呼一世取波隆纳鲁沃（1153年）起：平卢呼纳（1158—1160年），波罗迦罗摩海与诸水利工程，僧团结集，于潘地亚与罗曼那之战，至其卒（1186年）止。',
         CLI(73.51, 1170, 'Kingdom of Polonnaruwa, 1072–1249, the whole island', '波隆纳鲁沃王国，1072—1249年，全岛', 1.5),
         CC(g('B', 'Parakrama Samudra built and 165 dams repaired; coins struck in the Pandya country.', '建波罗迦罗摩海，修复一百六十五坝；于潘地亚地区铸币。'),
            g('B', 'Campaigns in the Pandyan civil war and a naval raid on Ramanna.', '介入潘地亚内战，并以水师袭罗曼那。'),
            g('B', 'Gal Vihara rock images; a council united the sangha.', '伽尔寺岩雕佛像；结集统一僧团。'),
            g('B', 'Parakrama Samudra, the largest irrigation work of medieval Sri Lanka.', '波罗迦罗摩海，中世纪斯里兰卡最大之水利工程。'),
            g('B', 'Centralised rule; Rohana\'s autonomy abolished after 1160.', '中央集权；1160年后废卢呼纳自治。'),
            g('C', 'Rebellions in Rohana (1160) and Rajarata (1168) crushed severely.', '严厉镇压卢呼纳（1160年）与王国地（1168年）之叛乱。')))
P_4 = X3(1186, 1215, 'The House of Kalinga', '羯陵伽家族',
         'From Parakramabahu I\'s death (1186): Vijayabahu II and Mahinda VI, Nissanka Malla (1187–1196) and his inscriptions, the generals\' puppets and Queen Lilavati\'s three reigns, Parakrama Pandya, until Kalinga Magha took Polonnaruwa (1215).',
         '自波罗迦罗摩跋呼一世卒（1186年）起：毗阇耶跋呼二世与摩醯陀六世，尼萨迦摩罗（1187—1196年）及其铭文，诸将所立傀儡与利罗婆底女王三度在位，波罗迦罗摩潘迪亚，至迦陵伽·摩伽取波隆纳鲁沃（1215年）止。',
         CLI(73.51, 1190, 'Kingdom of Polonnaruwa, 1072–1249, the whole island', '波隆纳鲁沃王国，1072—1249年，全岛', 1.45),
         CC(ORD, ORD, g('C', 'Nissanka Malla\'s inscriptions, the Galpota among them.', '尼萨迦摩罗之铭文，含石书。'), T_IRR,
            g('D', 'Generals installed puppet rulers; Lilavati thrice queen.', '诸将拥立傀儡；利罗婆底三度为女王。'), SOC_C))
SPEC[POL] = [P_1, P_2, P_3, P_4]
MAG_PH = X3(1215, 1255, 'Kalinga Magha', '迦陵伽·摩伽',
            'From Magha\'s capture of Polonnaruwa (1215): his rule of Rajarata and the north, the flight of the Sinhalese to the south-west, the wars with Dambadeniya, until Chandrabhanu took the north (1255).',
            '自摩伽取波隆纳鲁沃（1215年）起：其统治王国地与北方，僧伽罗人南迁西南，与丹巴德尼亚之战，至旃陀罗婆奴取北方（1255年）止。',
            CLI(26.79, 1250, 'Kingdom of Polonnaruwa, 1250–1259, the north under Magha', '波隆纳鲁沃王国，1250—1259年，摩伽治下之北方', 0.5),
            CC(g('D', 'Lands given to his followers; heavy exactions (Culavamsa).', '分地予部众；横征暴敛（《小史》）。'),
               g('C', 'Held Rajarata against the Dambadeniya kings for four decades.', '据王国地四十年以抗丹巴德尼亚诸王。'),
               g('D', 'Buddhist monasteries despoiled (Culavamsa).', '佛寺遭劫（《小史》）。'), LIM, LIM,
               g('D', 'Mass flight of the Sinhalese to the south-west.', '僧伽罗人大规模南迁西南。')))
if A6:
    SPEC[MAG] = [MAG_PH]
# --- Dambadeniya and Kotte
D_1 = X3(1220, 1272, 'Dambadeniya', '丹巴德尼亚',
         'From Vijayabahu III\'s rise at Dambadeniya (1220): the sangha council of 1226, Parakramabahu II\'s reign and the repulse of Chandrabhanu (1247), until Vijayabahu IV was murdered (1272).',
         '自毗阇耶跋呼三世崛起于丹巴德尼亚（1220年）起：1226年僧团结集，波罗迦罗摩跋呼二世之治与击退旃陀罗婆奴（1247年），至毗阇耶跋呼四世遇害（1272年）止。',
         EST(19, 1250, 'Maya Rata and the south-west', '摩耶国与西南', 0.58),
         CC(ORD, g('C', 'Repelled Chandrabhanu\'s Javaka invasion (1247).', '击退旃陀罗婆奴之爪哇卡入侵（1247年）。'),
            g('B', 'Parakramabahu II\'s Kavsilumina; the Dambadeniya age of Sinhala literature.', '波罗迦罗摩跋呼二世之《诗冠》；丹巴德尼亚僧伽罗文学时代。'), ORD,
            g('C', 'A council reunited the sangha (1226).', '结集重新统一僧团（1226年）。'), SOC_C))
D_2 = X3(1272, 1341, 'Yapahuwa and Kurunegala', '亚帕胡瓦与库鲁内格勒',
         'From Bhuvanekabahu I\'s accession (1272): Yapahuwa, the Pandyan seizure of the Tooth Relic (1284) and its recovery, the kings at Polonnaruwa and Kurunegala, until the move to Gampola (1341).',
         '自婆婆那迦跋呼一世即位（1272年）起：亚帕胡瓦，潘地亚夺佛牙（1284年）及其收回，波隆纳鲁沃与库鲁内格勒诸王，至迁甘波拉（1341年）止。',
         EST(29, 1310, 'the Sinhalese kingdom from Yapahuwa and Kurunegala', '以亚帕胡瓦与库鲁内格勒为中心之僧伽罗王国', 0.62),
         CC(ORD, g('D', 'A Pandyan invasion carried off the Tooth Relic (1284).', '潘地亚入侵掳去佛牙（1284年）。'),
            g('C', 'Dalada Sirita; Jataka tales translated into Sinhala.', '《佛牙传》；本生经译为僧伽罗语。'), g('C', 'Yapahuwa rock fortress with its ornamental stairway.', '亚帕胡瓦岩堡及其雕饰阶梯。'),
            g('C', 'Capital moved four times in seventy years.', '七十年间四度迁都。'), SOC_C))
D_3 = X3(1341, 1412 if A4 else 1408, 'Gampola and the Alagakkonaras', '甘波拉与阿罗吉湿伐罗家族',
         'From the move to Gampola (1341): rival kings at Gampola and Dedigama, the Alagakkonara ministers, the repulse of the Jaffna army and the fortress of Kotte, ' + ('Vira Alakesvara\'s usurpation and his capture by Zheng He (1411), until Parakramabahu VI\'s accession (1412).' if A4 else 'until the end of Bhuvanekabahu V\'s reign (1408).'),
         '自迁甘波拉（1341年）起：甘波拉与德迪伽摩之敌对诸王，阿罗吉湿伐罗家族诸大臣，击退贾夫纳军并筑科提堡，' + ('毗罗阿罗吉湿伐罗篡位及其为郑和所俘（1411年），至波罗迦罗摩跋呼六世即位（1412年）止。' if A4 else '至婆婆那迦跋呼五世之治终止（1408年）止。'),
         CLI(50.71, 1345, 'Ceylon, 1314–1351, the Sinhalese part of the island', '锡兰，1314—1351年，岛之僧伽罗部分', 0.75),
         CC(ORD, g('C', 'The Alagakkonara minister repelled the Jaffna army (c. 1369).', '阿罗吉湿伐罗大臣击退贾夫纳军（约1369年）。'),
            g('C', 'Lankatilaka and Gadaladeniya temples.', '兰卡蒂拉卡寺与伽达拉德尼耶寺。'), ORD,
            g('D', 'Alagakkonara ministers overshadowed the kings.', '阿罗吉湿伐罗诸大臣权倾诸王。'), SOC_C))
K_1 = X3(1412, 1467, 'Parakramabahu VI', '波罗迦罗摩跋呼六世',
         'From Parakramabahu VI\'s accession at Kotte (1412): the conquest of the Vanni and Jaffna (1450), the raid on Adirampet, the literary renaissance of Kotte, until his death (1467).',
         '自波罗迦罗摩跋呼六世即位于科提（1412年）起：征服万尼与贾夫纳（1450年），袭阿迪拉姆佩特，科提文学复兴，至其卒（1467年）止。',
         CLI(62.33, 1460, 'Ceylon, 1352–1501, the Sinhalese part of the island', '锡兰，1352—1501年，岛之僧伽罗部分', 0.9),
         CC(g('B', 'Pearl fisheries won with Jaffna; cinnamon and gem trade through Colombo.', '取贾夫纳而得采珠场；经科伦坡之肉桂与宝石贸易。'),
            g('B', 'Conquered the Vanni and Jaffna (1450).', '征服万尼与贾夫纳（1450年）。'),
            g('B', 'Sandesha poems and Sri Rahula\'s Kotte literary renaissance.', '信使诗与室利罗睺罗之科提文学复兴。'), ORD,
            g('B', 'The last king to rule the whole island; Tamil a court language.', '末代统治全岛之王；泰米尔语为宫廷语言之一。'),
            g('C', 'Pirivena colleges founded at Kotte and Thotagamuwa.', '于科提与托塔伽穆瓦创立佛学院。')))
K_2 = X3(1467, 1521, 'Kotte after the secession of Kandy', '康提分立后之科提',
         'From Parakramabahu VI\'s death (1467): the loss of Jaffna (1467) and Kandy (1469), Kelaniya as capital (1509–1528), the first Portuguese (1505) and their fort at Colombo (1518), until the "Spoiling of Vijayabahu" (1521).',
         '自波罗迦罗摩跋呼六世卒（1467年）起：失贾夫纳（1467年）与康提（1469年），以凯拉尼亚为都（1509—1528年），葡萄牙人初至（1505年）及其于科伦坡筑堡（1518年），至“毗阇耶跋呼之劫”（1521年）止。',
         EST(34, 1490, 'Kotte after the secessions of Jaffna and Kandy', '贾夫纳与康提分立后之科提', 0.68),
         CC(g('C', 'Portuguese trade agreement (1505); Moorish merchants at Colombo.', '与葡萄牙之贸易协定（1505年）；科伦坡之摩尔商人。'),
            g('C', 'Lost Jaffna (1467) and Kandy (1469).', '失贾夫纳（1467年）与康提（1469年）。'), ORD, ORD, ORD, SOC_C))
K_3 = X3(1521, 1551, 'Kotte after the Spoiling of Vijayabahu', '“毗阇耶跋呼之劫”后之科提',
         'From the "Spoiling of Vijayabahu" (1521): Bhuvanekabahu VII between Sitawaka and the Portuguese, the Portuguese agent at Kotte (1524), his grandson Dharmapala named heir (1543), until Bhuvanekabahu VII was shot (1551).',
         '自“毗阇耶跋呼之劫”（1521年）起：婆婆那迦跋呼七世处于悉达瓦卡与葡萄牙人之间，葡萄牙代理人驻科提（1524年），立其外孙达摩波罗为嗣（1543年），至婆婆那迦跋呼七世中枪身亡（1551年）止。',
         EST(11, 1540, 'Kotte after the partition', '分国后之科提', 0.33),
         CC(g('C', 'Cinnamon trade increasingly in Portuguese hands.', '肉桂贸易日益为葡萄牙人所控。'),
            g('D', 'Sitawakan invasions repelled only with Portuguese troops.', '仅赖葡萄牙兵击退悉达瓦卡之入侵。'), ORD,
            g('C', 'Firearms adopted from the Portuguese.', '自葡萄牙人引进火器。'),
            g('D', 'The throne upheld by Portuguese captains.', '王位靠葡萄牙军官维持。'), SOC_C))
if A4:
    SPEC[DAM] = [D_1, D_2, D_3, K_1, K_2, K_3]
else:
    SPEC[DAM] = [D_1, D_2, D_3]
    SPEC[KOT] = [K_1, K_2, K_3]
# --- Jaffna
J_1 = X3(1323 if A6 else 1323, 1380, 'The ascendancy of the Aryacakravartis', '阿利耶转轮王之鼎盛',
         ('From independence (c. 1323): ' if A6 else 'From independence from the Pandyas (c. 1323): ') + 'the pearl fisheries and the fleet seen by Ibn Battuta (1344), tribute from the southern kingdoms, until the Jaffna army was repelled by the Alagakkonaras and the kings became vassals of Vijayanagara (c. 1380).',
         ('自独立（约1323年）起：' if A6 else '自脱离潘地亚独立（约1323年）起：') + '采珠场与伊本·白图泰所见之舰队（1344年），南方诸王国纳贡，至贾夫纳军为阿罗吉湿伐罗家族所阻、诸王臣属毗奢耶那伽罗（约1380年）止。',
         CLI(22.78, 1340, 'Jaffna kingdom, 1314–1351', '贾夫纳王国，1314—1351年', 0.3),
         CC(g('B', 'Pearl fisheries; a hundred ships seen by Ibn Battuta (1344).', '采珠场；伊本·白图泰见其船百艘（1344年）。'),
            g('B', 'The southern Sinhalese kingdoms paid it tribute.', '南方僧伽罗诸王国向其纳贡。'), ORD, ORD,
            g('C', 'Two capitals, Nallur and Puttalam in the pearling season.', '两都：纳卢尔与采珠季之普塔勒姆。'), SOC_C))
J_2 = X3(1380, 1450, 'Vassals of Vijayanagara', '臣属毗奢耶那伽罗',
         'From the vassalage to Vijayanagara (c. 1380): Jeyaveera, Gunaveera and Kanakasooriya Cinkaiariyan, the loss of the Vanni, until Prince Sapumal conquered Jaffna for Kotte (1450).',
         '自臣属毗奢耶那伽罗（约1380年）起：阇耶毗罗、瞿那毗罗与迦那迦苏利耶·辛凯阿利扬，失万尼，至萨普马尔王子为科提征服贾夫纳（1450年）止。',
         CLI(11.78, 1400, 'Jaffna kingdom, 1352–1587', '贾夫纳王国，1352—1587年', 0.28),
         CC(ORD, g('D', 'Tributary to Vijayanagara; conquered by Kotte (1450).', '向毗奢耶那伽罗纳贡；为科提所征服（1450年）。'), ORD, ORD, ORD, SOC_C))
J_3 = X3(1467, 1519, 'The restored kingdom', '复国之王国',
         'After the gap: Kanakasooriya Cinkaiariyan\'s return (1467), Pararasasegaram\'s reign, the revenue from pearls, elephants and land, Hindu temples and Tamil letters, until Cankili I\'s accession (1519).',
         '中断之后：迦那迦苏利耶·辛凯阿利扬返国（1467年），波罗罗沙塞迦罗之治，采珠、象与田土之收入，印度教寺庙与泰米尔文学，至旃吉利一世即位（1519年）止。',
         EST(11, 1480, 'the Jaffna peninsula and the northern Vanni', '贾夫纳半岛与北万尼', 0.27),
         CC(g('C', 'Revenue from pearls, elephant exports and land.', '采珠、象出口与田土之收入。'), ORD, g('C', 'Hindu temples and Tamil and Sanskrit literature.', '印度教寺庙与泰米尔及梵文文学。'), ORD, ORD, SOC_C))
J_4 = X3(1519, 1591, 'Cankili I and the Portuguese', '旃吉利一世与葡萄牙人',
         'From Cankili I\'s accession (1519): the massacre of the Mannar Catholics (1544), the Portuguese capture of Mannar (1560), tribute to the Portuguese (by 1582), until Furtado de Mendonça\'s expedition (1591).',
         '自旃吉利一世即位（1519年）起：曼纳尔天主教徒遭屠（1544年），葡萄牙取曼纳尔（1560年），向葡萄牙纳贡（至1582年），至富尔塔多·德·门多萨远征（1591年）止。',
         EST(10, 1550, 'the Jaffna peninsula', '贾夫纳半岛', 0.26),
         CC(ORD, g('C', 'Repelled the Portuguese expedition of 1560 but lost Mannar.', '击退1560年葡萄牙远征，然失曼纳尔。'), ORD, ORD, ORD,
            g('D', 'Massacre of 600–700 Catholic Paravas at Mannar.', '于曼纳尔屠杀六七百名天主教帕拉瓦人。')))
if A6:
    SPEC[JAF] = [J_1, J_2, J_3, J_4]
else:
    SPEC[JAF] = [X3(1215, 1255, 'Kalinga Magha', '迦陵伽·摩伽', MAG_PH[0]['note_en'], MAG_PH[0]['note_zh'],
                    EST(26, 1240, 'Rajarata and the north under Magha', '摩伽治下之王国地与北方', 0.48), MAG_PH[2]),
                 X3(1255, 1277, 'Chandrabhanu and Savakanmaindan', '旃陀罗婆奴与萨瓦坎马因丹',
                    'From Chandrabhanu\'s capture of the north (1255): Pandyan suzerainty (1258), the defeat of his second invasion of the south and his death, Savakanmaindan\'s reign, until the Pandyas installed the Aryacakravarti (1277).',
                    '自旃陀罗婆奴取北方（1255年）起：受潘地亚宗主（1258年），其二次南侵失败身亡，萨瓦坎马因丹之治，至潘地亚立阿利耶转轮王（1277年）止。',
                    EST(14, 1265, 'the Jaffna peninsula and the north', '贾夫纳半岛与北方', 0.29),
                    CC(LIM, g('C', 'Javaka invasions of the south defeated by the Pandyas.', '爪哇卡南侵为潘地亚所败。'), LIM, LIM, g('D', 'Under Pandyan suzerainty from 1258.', '1258年起受潘地亚宗主。'), LIM)),
                 X3(1277, 1323, 'Aryacakravarti feudatories', '阿利耶转轮王封臣',
                    'From the Pandyan installation of Kulasekara Cinkaiariyan (1277): Pandyan feudatory kings, until the fall of the Pandyas of Madurai (c. 1323).',
                    '自潘地亚立俱罗塞迦罗·辛凯阿利扬（1277年）起：潘地亚之封臣诸王，至马杜赖潘地亚衰亡（约1323年）止。',
                    EST(19, 1300, 'the north under the Aryacakravarti feudatories', '阿利耶转轮王封臣治下之北方', 0.31),
                    CC(LIM, LIM, LIM, LIM, g('C', 'Pandyan feudatories installed in 1277.', '1277年所立之潘地亚封臣。'), LIM)),
                 J_1, J_2, J_3, J_4]
# --- Sitawaka, Raigama, Kandy, Ceylon, Sri Lanka
SPEC[SIT] = [X3(1521, 1581, 'Mayadunne', '摩耶杜奈',
                'From the "Spoiling of Vijayabahu" (1521): Mayadunne\'s wars on Kotte with the Zamorin, the annexation of Raigama (1538), the victory at Mulleriyawa (1562) and the conquest of most of Kotte (1565), until his death (1581).',
                '自“毗阇耶跋呼之劫”（1521年）起：摩耶杜奈借扎莫林之助攻科提，吞并赖加马（1538年），穆莱里亚瓦之胜（1562年）及征服科提大部（1565年），至其卒（1581年）止。',
                EST(26, 1570, 'Sitawaka with Raigama and most of Kotte', '悉达瓦卡兼赖加马与科提大部', 0.41),
                CC(ORD, g('B', 'Routed the Portuguese at Mulleriyawa (1562); took most of Kotte (1565).', '于穆莱里亚瓦大败葡萄牙人（1562年）；取科提大部（1565年）。'), ORD,
                   g('C', 'Firearms made locally and bought from Calicut.', '火器本地自造并购自卡利卡特。'), ORD, SOC_C)),
             X3(1581, 1594, 'Rajasinha I', '拉贾辛哈一世',
                'From Rajasinha I\'s accession (1581): the conquest of Kandy (1582), his turn to Shaivism, the siege of Colombo (1587–1588), until his death (1593) and the breakup of the kingdom (1594).',
                '自拉贾辛哈一世即位（1581年）起：征服康提（1582年），改宗湿婆派，围科伦坡（1587—1588年），至其卒（1593年）与王国瓦解（1594年）止。',
                EST(41, 1585, 'Sitawaka with Kandy and most of Kotte', '悉达瓦卡兼康提与科提大部', 0.56),
                CC(ORD, g('B', 'Conquered Kandy (1582); 50,000 men besieged Colombo for 22 months.', '征服康提（1582年）；五万之众围科伦坡二十二个月。'),
                   g('D', 'Temples destroyed and Sri Pada given to Shaiva priests.', '毁寺，以圣足山予湿婆派祭司。'), g('C', 'Locally manufactured cannon.', '本地铸造火炮。'),
                   g('D', 'Executions of nobles; rebellions in the Kandyan lands.', '处决贵族；康提诸地叛乱。'), SOC_C))]
if A5:
    SPEC[RAI] = [X3(1521, 1538, 'Raigam Bandara', '赖甘班达罗', 'The whole polity: from the partition of 1521 until Pararajasinha\'s death and the annexation by Sitawaka (1538).', '整个政权：自1521年分国起，至波罗罗阇僧诃卒、为悉达瓦卡吞并（1538年）止。',
                     EST(2, 1530, 'the Raigama country south of Kotte', '科提以南之赖加马地区', 0.06), CC(LIM, LIM, LIM, LIM, LIM, LIM))]
SPEC[KAN] = [X3(1469, 1521, 'Senasammata Vikramabahu', '犀那三摩多毗迦罗摩跋呼',
                'From Senasammata Vikramabahu\'s rebellion against Kotte (1469): the founding of the city of Kandy and his reign of four decades, Jayavira, until the "Spoiling of Vijayabahu" (1521).',
                '自犀那三摩多毗迦罗摩跋呼反科提（1469年）起：建康提城及其四十年之治，阇耶毗罗，至“毗阇耶跋呼之劫”（1521年）止。',
                EST(6.5, 1500, 'the hill country around Kandy', '康提周边山地', 0.12),
                CC(LIM, g('C', 'Successful revolt against Kotte (1469).', '反科提成功（1469年）。'), LIM, LIM, g('C', 'Founded Kandy; a stable reign of four decades.', '建康提；四十年之稳定治理。'), LIM)),
             X3(1521, 1582, 'Between Sitawaka and the Portuguese', '处于悉达瓦卡与葡萄牙之间',
                'From the "Spoiling of Vijayabahu" (1521): Portuguese protection against Sitawaka (1522), the Portuguese and Kotte invasion (1546), aid to Jaffna (1560), until Rajasinha I conquered Kandy (1582).',
                '自“毗阇耶跋呼之劫”（1521年）起：求葡萄牙保护以抗悉达瓦卡（1522年），葡萄牙与科提之入侵（1546年），援贾夫纳（1560年），至拉贾辛哈一世征服康提（1582年）止。',
                EST(14, 1550, 'the Kandyan highlands', '康提高地', 0.21),
                CC(ORD, g('C', 'Invaded by Portugal and Kotte (1546); conquered by Sitawaka (1582).', '遭葡萄牙与科提入侵（1546年）；为悉达瓦卡所征服（1582年）。'), ORD, ORD, ORD, SOC_C)),
             X3(1592, 1658, 'The wars with the Portuguese', '与葡萄牙之战',
                'After the gap: Vimaladharmasuriya I (1592), the Tooth Relic at Kandy (1595), Danture (1594), Senarat and Randeniwela (1630), Rajasinha II\'s victory at Gannoruwa and the Dutch alliance (1638), until the Portuguese were expelled from Jaffna (1658).',
                '中断之后：毗摩罗达摩苏利耶一世（1592年），佛牙移至康提（1595年），丹图雷（1594年），犀那罗多与兰德尼韦拉（1630年），拉贾辛哈二世于甘诺鲁瓦之胜与荷兰结盟（1638年），至葡萄牙人被逐出贾夫纳（1658年）止。',
                EST(37, 1640, 'the island outside the Portuguese coast', '葡萄牙沿海领地以外之岛域', 0.4),
                CC(ORD, g('B', 'Destroyed Portuguese armies at Danture (1594), Randeniwela (1630) and Gannoruwa (1638).', '于丹图雷（1594年）、兰德尼韦拉（1630年）与甘诺鲁瓦（1638年）歼灭葡萄牙军。'),
                   g('C', 'The Tooth Relic brought to Kandy (1595).', '佛牙移至康提（1595年）。'), ORD,
                   g('C', 'Treaties with the Dutch (1612, 1638) and Danish diplomacy.', '与荷兰订约（1612、1638年）并与丹麦交涉。'), SOC_C)),
             X3(1658, 1739, 'Rajasinha II and his successors', '拉贾辛哈二世及其后继者',
                'From the end of Portuguese rule (1658): the Dutch seizure of the ports (1665), Rajasinha II\'s campaigns, Robert Knox\'s captivity, Vimaladharmasuriya II and Vira Narendra Sinha, until the latter\'s death (1739).',
                '自葡萄牙统治终结（1658年）起：荷兰夺诸港（1665年），拉贾辛哈二世之征战，罗伯特·诺克斯被拘，毗摩罗达摩苏利耶二世与毗罗那连陀罗僧诃，至后者卒（1739年）止。',
                EST(31.5, 1700, 'the interior kingdom inside the Dutch coast', '荷兰沿海领地内之内陆王国', 0.45),
                CC(g('C', 'Trade through Dutch ports; the areca trade war of 1701.', '经荷兰港口贸易；1701年槟榔贸易战。'), g('C', 'The Dutch took Sabaragamuwa and the eastern ports (1665).', '荷兰取萨伯勒格穆沃与东部诸港（1665年）。'), ORD, ORD,
                   g('C', 'Adigars and disavas over the provinces; rebellions of 1664 and 1671.', '阿迪伽尔与迪萨瓦分治诸省；1664与1671年叛乱。'), SOC_C)),
             X3(1739, 1766, 'The first Nayak kings', '纳亚克初期诸王',
                'From Sri Vijaya Rajasinha\'s accession (1739): the Nayak house from Madurai, Kirti Sri Rajasinha and the Siamese ordination (1753), the invasion of the lowlands (1761) and the Dutch burning of Kandy (1765), until the treaty of 1766.',
                '自室利毗阇耶罗阇僧诃即位（1739年）起：来自马杜赖之纳亚克家族，吉帝室利罗阇僧诃与暹罗授戒（1753年），入侵低地（1761年）与荷兰焚康提（1765年），至1766年条约止。',
                EST(30.5, 1750, 'the interior kingdom with its eastern and western coasts', '兼有东西海岸之内陆王国', 0.47),
                CC(ORD, g('D', 'The 1761 offensive ended with the Dutch burning Kandy (1765).', '1761年攻势以荷兰焚康提告终（1765年）。'),
                   g('B', 'Upasampada ordination restored with Siamese monks (1753).', '借暹罗僧恢复具足戒（1753年）。'), ORD,
                   g('C', 'Nayak kings from Madurai; a conspiracy for a Siamese prince (1760).', '来自马杜赖之纳亚克诸王；拥立暹罗王子之密谋（1760年）。'),
                   g('D', 'Near-famine after the Dutch devastation (1764).', '荷兰蹂躏后几至饥荒（1764年）。'))),
             X3(1766, 1815, 'Kandy cut off from the sea', '与海隔绝之康提',
                'From the treaty of 1766: the whole coast Dutch, then British (1796), Sri Rajadhi Rajasinha and Sri Vikrama Rajasinha, the First Kandyan War (1803–1805), until the British capture of Kandy and the Kandyan Convention (1815).',
                '自1766年条约起：全部海岸归荷兰，后归英国（1796年），室利罗阇地罗阇僧诃与室利毗迦罗摩罗阇僧诃，第一次康提战争（1803—1805年），至英国取康提与《康提协定》（1815年）止。',
                EST(24.5, 1790, 'the landlocked interior kingdom', '内陆王国', 0.49),
                CC(g('D', 'All coasts ceded (1766); trade only through Dutch, then British, territory.', '尽割海岸（1766年）；贸易仅能经荷兰、继而英国领地。'),
                   g('C', 'Destroyed the British force on the Mahaweli (1803).', '于马哈韦利河歼灭英军（1803年）。'), ORD, ORD,
                   g('D', 'Rebellions (1808, 1810) and executions under Sri Vikrama Rajasinha.', '室利毗迦罗摩罗阇僧诃时叛乱（1808、1810年）与处决。'),
                   g('D', 'Ehelepola\'s family executed; temple lands seized.', '埃赫莱波拉家人被处决；寺田被夺。')))]
SPEC[CEY] = [X3(1948, 1956, 'The dominion under the UNP', '统一国民党执政之自治领',
                'Short phase: the UNP governments before the "1956 revolution", a period of its own in the historiography. From independence (1948): D. S. Senanayake, Dudley Senanayake and Kotelawala, the Gal Oya scheme and the Colombo Plan (1950), until the election of 1956.',
                '短阶段：“1956年革命”前之统一国民党执政期，史学上自成一期。自独立（1948年）起：斯蒂芬·塞纳纳亚克、达德利·塞纳纳亚克与科特拉瓦拉，加尔奥亚工程与科伦坡计划（1950年），至1956年选举止。',
                MOD(1950, 8.10, 1953, '8.10 million (1953 census, as given in enwiki "Demographics of Sri Lanka" and the census series).', '810万（1953年普查，据英文维基“斯里兰卡人口”与普查序列）。'),
                CC(g('B', 'Tea, rubber and coconut earned 90% of exports; Central Bank founded (1950).', '茶、橡胶与椰子占出口九成；设中央银行（1950年）。'),
                   g('D', 'A small army with British officers; British bases until 1957.', '小规模军队由英国军官统领；英国基地留至1957年。'), ORD,
                   g('C', 'Gal Oya irrigation and settlement scheme.', '加尔奥亚灌溉与移民工程。'),
                   g('B', 'Parliamentary government with orderly changes of premier.', '议会政府，总理更替有序。'),
                   g('B', 'Free education (from 1945) and malaria control.', '免费教育（1945年起）与疟疾防治。'))),
             X3(1956, 1972, 'Sinhala Only and the Bandaranaikes', '唯僧伽罗语与班达拉奈克家族',
                'From the election of 1956: the Sinhala Only Act, the removal of the British bases (1957), Sirimavo Bandaranaike, the first woman prime minister (1960), the nationalisations, the JVP insurrection (1971), until the republic (1972).',
                '自1956年选举起：《唯僧伽罗语法》，撤除英国基地（1957年），世界首位女总理西丽玛沃·班达拉奈克（1960年），国有化，人民解放阵线起义（1971年），至共和（1972年）止。',
                MOD(1965, 12.69, 1971, '12.69 million (1971 census).', '1269万（1971年普查）。'),
                CC(g('C', 'Nationalisations (1962) and falling tea and rubber prices.', '国有化（1962年）与茶及橡胶价格下跌。'),
                   g('C', 'British bases removed (1957); the 1971 insurrection put down with foreign aid.', '撤除英国基地（1957年）；借外援平定1971年起义。'), ORD, ORD,
                   g('C', 'Alternations of government by election; riots of 1958.', '选举轮替执政；1958年骚乱。'),
                   g('B', 'Free schooling and health care; subsidised rice ration.', '免费教育与医疗；大米配给补贴。')))]
SPEC[SRL] = [X3(1972, 1978, 'The first republic', '第一共和',
                'Short phase: the parliamentary republic under the 1972 constitution, ended by the change of government type in 1978 (mandatory boundary). From the constitution of 1972: the land reform, the election of 1977 and the open economy, until the constitution of 1978.',
                '短阶段：1972年宪法下之议会制共和国，以1978年政府类型之变更告终（必要分界）。自1972年宪法起：土地改革，1977年选举与经济开放，至1978年宪法止。',
                MOD(1973, 13.39, 1975, '13.39 million (1975, interpolated between the 1971 and 1981 censuses; disputed).', '1339万（1975年，据1971与1981年普查内插；有争议）。'),
                CC(g('C', 'A closed, state-led economy until the opening of 1977.', '1977年开放前为封闭之国家主导经济。'), ORD, ORD, T_IRR,
                   g('C', 'Parliamentary government under emergency rule from 1971.', '1971年起紧急状态下之议会政府。'),
                   g('B', 'High literacy and life expectancy for its income level.', '就其收入水平而言识字率与预期寿命较高。'))),
             X3(1978, 1983, 'The executive presidency and the open economy', '行政总统制与开放经济',
                'Short phase: from the constitution of 1978 to the riots of July 1983, which began the civil war (mandatory boundaries). The executive presidency of J. R. Jayewardene, the free-trade zone and the accelerated Mahaweli programme.',
                '短阶段：自1978年宪法至1983年7月骚乱（内战之始）（必要分界）。贾亚瓦德纳之行政总统制，自由贸易区与加速马哈韦利计划。',
                MOD(1980, 14.85, 1981, '14.85 million (1981 census, the last full census before 2012).', '1485万（1981年普查，2012年前最后一次全面普查）。'),
                CC(g('C', 'Liberalised trade and the Katunayake free-trade zone (1978).', '开放贸易与卡图纳亚克自由贸易区（1978年）。'), ORD, ORD,
                   g('C', 'Accelerated Mahaweli irrigation and hydropower programme.', '加速马哈韦利灌溉与水电计划。'),
                   g('C', 'Executive presidency (1978); a referendum extended parliament (1982).', '行政总统制（1978年）；公投延长议会任期（1982年）。'),
                   g('B', 'High literacy and life expectancy for its income level.', '就其收入水平而言识字率与预期寿命较高。'))),
             X3(1983, 2009, 'The civil war', '内战',
                'From the riots of July 1983: the war with the LTTE, the Indian peacekeeping force (1987–1990), the JVP insurrection (1987–1989), the ceasefire of 2002, the tsunami (2004), until the defeat of the LTTE (May 2009).',
                '自1983年7月骚乱起：与猛虎组织之战，印度维和部队（1987—1990年），人民解放阵线起义（1987—1989年），2002年停火，海啸（2004年），至击败猛虎组织（2009年5月）止。',
                MOD(2000, 18.80, 2001, '18.80 million (2001 census; the northern and eastern districts estimated).', '1880万（2001年普查；北部与东部诸区为估计）。'),
                CC(g('C', 'Garment exports and remittances grew despite the war.', '战时成衣出口与侨汇仍有增长。'),
                   g('C', 'Defeated the LTTE in 2009 after a 26-year war.', '经二十六年之战于2009年击败猛虎组织。'), ORD, ORD,
                   g('D', 'The north and east held by the LTTE; insurrection in the south (1987–1989).', '北部与东部为猛虎组织所据；南方起义（1987—1989年）。'),
                   g('C', 'Tens of thousands killed; the 2004 tsunami.', '数万人死亡；2004年海啸。'))),
             X3(2009, '', 'Postwar Sri Lanka', '战后斯里兰卡',
                'From the end of the civil war (2009): the Easter bombings (2019), the sovereign default and protests of 2022, to the present.',
                '自内战结束（2009年）起：复活节爆炸（2019年），2022年主权违约与抗议，至今。',
                MOD(2015, 21.78, 2024, '21.78 million (2024 census, enwiki "Sri Lanka").', '2178万（2024年普查，英文维基“斯里兰卡”）。'),
                CC(g('C', 'Sovereign default and economic crisis (2022).', '主权违约与经济危机（2022年）。'), ORD, ORD, ORD,
                   g('C', 'Peaceful transfers of power by election (2015, 2019, 2024).', '经选举和平交接权力（2015、2019、2024年）。'),
                   g('B', 'Literacy above 90%; life expectancy about 77 years.', '识字率逾九成；预期寿命约77岁。')))]

BATCH = [p for p in SPEC]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
for pid, lst in SPEC.items():
    d.rephase(pid, [x[0] for x in lst], source=W, reason='S174 re-phasing (§1a)')
MEAS = {pid: [x[1] for x in SPEC[pid]] for pid in SPEC}
RATE = {pid: [x[2] for x in SPEC[pid]] for pid in SPEC}
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows)
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= max(e, 2024), (sid, v[1])
        srcs = ';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x))
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=srcs)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 4. RULERS (enwiki lists checked row by row)
USED = set()
MAXR = max(x['ruler_id'] for x in d.t['rulers'])
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else '', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def VER(rid, lst, *, cert='probable', x_en='', x_zh='', src=W, **chg):
    """Check a legacy row against the list: keep its names, dates and title unless changed in `chg`; set source and note."""
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    f = {k: r[k] for k in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role', 'alt_name_en', 'alt_name_zh')}
    f.update(chg)
    return R(r['polity_id'], rid, f['name_en'], f['name_zh'], f['start'], f['end'], f['title_id'], f['role'], cert=cert, x_en=x_en, x_zh=x_zh,
             alt_en=f['alt_name_en'], alt_zh=f['alt_name_zh'], src=src, lst=lst,
             sp=chg.get('sp', r['start_precision'] or 'exact'), ep=chg.get('ep', r['end_precision'] or 'exact'))
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
KING, QUEEN, CHAK = 'title.king', 'title.queen', 'title.chakravarti'
LL = ('enwiki "List of Sri Lankan monarchs"', '英文维基“斯里兰卡君主列表”')
LJ = ('enwiki "List of Jaffna monarchs"', '英文维基“贾夫纳君主列表”')
GEI = ('chronicle reckoning; Geiger\'s corrected chronology about 60 years later', '编年传统；盖格修订编年约推后60年')
# --- Tambapanni rows (D1)
TAM_ROWS = ['R001397', 'R001398', 'R001399', 'R001400', 'R001401']
if A1 and A2:
    for rid in TAM_ROWS:
        DEL(rid, 'S174 D1 a: a king of Tambapanni and Upatissa Nuwara known only from the Mahavamsa legend (I4 v1.16 no. 3: rulers known only from legend are not entered)')
elif not A1:
    for rid in TAM_ROWS:
        if rid in ('R001398', 'R001401'):
            VER(rid, LL, cert='disputed', role='regent', title_id='title.regent', x_en='regent in the list (was stored as king); Mahavamsa tradition (S174 D1 b); ' + GEI[0], x_zh='列表作摄政（原存为国王）；《大史》传说（S174 D1 b）；' + GEI[1], sp='circa', ep='circa')
        else:
            VER(rid, LL, cert='disputed', x_en='Mahavamsa tradition (S174 D1 b); ' + GEI[0], x_zh='《大史》传说（S174 D1 b）；' + GEI[1], sp='circa', ep='circa')
# --- Anuradhapura rows
EARLY_ROWS = ['R002370', 'R002371', 'R002372', 'R002373', 'R002374', 'R002375', 'R002377']
if A2:
    d.move_rulers(EARLY_ROWS, EARLY, reason='the early kingdom (S174 D2 a)', source=W)
    d.move_rulers(['R002376'], CONQ['SG'], reason='S174 D2 a', source=W)
    d.move_rulers(['R002378'], CONQ['EL'], reason='S174 D2 a', source=W)
    d.move_rulers(['R002385', 'R002386', 'R002387', 'R002388', 'R002389'], CONQ['FD'], reason='S174 D2 a', source=W)
    d.move_rulers(['R002436', 'R002437', 'R002438', 'R002439', 'R002440', 'R002441'], CONQ['SD'], reason='S174 D2 a', source=W)
for r in sorted([x for x in d.t['rulers'] if x['ruler_id'] >= 'R002370' and x['ruler_id'] <= 'R002493'], key=lambda x: x['ruler_id']):
    rid = r['ruler_id']
    early = int(r['start']) < 67
    if rid == 'R002372':
        VER(rid, LL, src=W + ';' + COD, cert='disputed', x_en='Geiger and Codrington: 247–207 BCE (first coronation 247 BCE); Buddhism brought by Mahinda in his reign', x_zh='盖格与科德林顿：前247—前207年（首次灌顶前247年）；其时摩哂陀传入佛教')
    elif rid == 'R002370':
        VER(rid, LL, cert='disputed', x_en='founder of Anuradhapura (Mahavamsa); ' + GEI[0], x_zh='阿努拉德普勒之创建者（《大史》）；' + GEI[1], sp='circa')
    elif rid == 'R002376':
        VER(rid, LL, src=W + ';' + EBC, cert='disputed', x_en='two South Indian horse traders (EB 1911: officers of the cavalry and fleet, "Sena I. and Guptika") reigning jointly; ' + GEI[0], x_zh='二南印度马商（《大英百科全书》1911年版：骑兵与水师将官）共治；' + GEI[1])
    elif rid == 'R002378':
        VER(rid, LL, src=W + ';' + EBC, cert='disputed', x_en='Ellalan, a Chola prince (EB 1911: Elala, a Tamil from Tanjore, 44 years); ' + GEI[0], x_zh='埃拉兰，朱罗王子（《大英百科全书》1911年版：来自坦焦尔之泰米尔人，在位44年）；' + GEI[1])
    elif rid == 'R002379':
        VER(rid, LL, src=W + ';' + EBC, cert='disputed', x_en='son of Kavan Tissa of Ruhuna; defeated Elara (161 BCE; EB 1911), died 137 BCE; ' + GEI[0], x_zh='卢呼纳迦湾帝须之子；败埃拉拉（前161年；《大英百科全书》1911年版），卒于前137年；' + GEI[1])
    elif rid == 'R002384':
        VER(rid, LL, cert='disputed', x_en='first reign of five months, overthrown by the Five Dravidians; ' + GEI[0], x_zh='首次在位五个月，为五达罗毗荼王所推翻；' + GEI[1])
    elif rid == 'R002390':
        VER(rid, LL, cert='disputed', x_en='second reign after fourteen years; ' + GEI[0], x_zh='十四年后再度在位；' + GEI[1])
    elif rid == 'R002400':
        VER(rid, LL, cert='disputed', name_en='Bhatika Abhaya', x_en='name as in the list (was Bhatikabhaya Abhaya); ' + GEI[0], x_zh='名从列表（原作跋提迦跋耶·阿跋耶）；' + GEI[1])
    elif rid == 'R002443':
        VER(rid, LL, src=W + ';' + EBC, cert='disputed', x_en='ruled from Sigiriya; the list gives 479–497, EB 1911 477–495', x_zh='据锡吉里耶统治；列表作479—497年，《大英百科全书》1911年版作477—495年')
    elif rid == 'R002493':
        VER(rid, LL, x_en='fled to Ruhuna after the Chola conquest of Rajarata (993); captured in 1017 and died a prisoner in India (1029)', x_zh='朱罗征服王国地（993年）后逃往卢呼纳；1017年被俘，卒于印度囚所（1029年）')
    elif early:
        VER(rid, LL, cert='disputed', x_en=GEI[0], x_zh=GEI[1])
    else:
        VER(rid, LL)
if A3:
    for en, zh, s, e, xe, xz, alt in [('Kassapa VI', '迦叶六世', 1029, 1040, 'son of Mahinda V; king in Ruhuna, killed in the Chola war (Chola inscriptions; the Mahavamsa: died of disease in 1041)', '摩醯陀五世之子；卢呼纳王，死于朱罗之战（朱罗铭文；《大史》：1041年病卒）', ('Vikramabahu', '毗迦罗摩跋呼')),
                                      ('Mahalana-Kitti', '摩诃拉那吉帝', 1040, 1042, 'led an unsuccessful revolt against the Cholas', '领导反朱罗起事未果', None),
                                      ('Vikrama Pandu', '毗迦罗摩潘度', 1042, 1043, '', '', None), ('Jagatipala', '阇伽底波罗', 1043, 1046, '', '', None),
                                      ('Parakrama Pandu', '波罗迦罗摩潘度', 1046, 1048, '', '', None), ('Loka', '洛迦', 1048, 1054, 'ruled Ruhuna from Kataragama', '据迦多罗伽摩统治卢呼纳', None),
                                      ('Kassapa VII', '迦叶七世', 1054, 1055, '', '', None),
                                      ('Vijayabahu I', '毗阇耶跋呼一世', 1055, 1070, 'Prince Kitti, king in Ruhuna ("king of Anuradhapura-in-exile", enwiki) until he made Polonnaruwa his capital (1070); king of Polonnaruwa to 1110/1111', '吉帝王子，卢呼纳王（英文维基：“流亡之阿努拉德普勒王”），至以波隆纳鲁沃为都（1070年）；其后为波隆纳鲁沃王至1110/1111年', None)]:
        R(ANU, None, en, zh, s, e, KING, cert='probable' if en in ('Kassapa VI', 'Vijayabahu I') else 'disputed', x_en=xe or 'king in Ruhuna under the Chola occupation', x_zh=xz or '朱罗占领时期之卢呼纳王',
          alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', lst=('enwiki "List of Sri Lankan monarchs" (Chola-occupied Anuradhapura)', '英文维基“斯里兰卡君主列表”（朱罗占领时期）'))
# --- Polonnaruwa
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == POL], key=lambda x: x['ruler_id']):
    if r['ruler_id'] == 'R008038':
        VER('R008038', LL, src=W + ';' + EBC, start=str(POL_S), end='1111',
            x_en=('king of Polonnaruwa from 1070 (EB 1911: 1071); king in Ruhuna from 1055 (counted with Anuradhapura, S174 D3 a); the list ends his reign in 1111, his article in 1110' if A3 else 'king in Ruhuna from 1055 and of Polonnaruwa from 1070 (EB 1911: 1071); the list ends his reign in 1111, his article in 1110'),
            x_zh=('1070年起为波隆纳鲁沃王（《大英百科全书》1911年版：1071年）；1055年起为卢呼纳王（计入阿努拉德普勒，S174 D3 a）；列表终于1111年，其条目作1110年' if A3 else '1055年起为卢呼纳王，1070年起为波隆纳鲁沃王（《大英百科全书》1911年版：1071年）；列表终于1111年，其条目作1110年'))
    elif r['ruler_id'] == 'R008042':
        VER('R008042', LL, src=W + ';' + EBC, x_en='EB 1911 gives 1155–1180 in one article and 1153–1186 in another', x_zh='《大英百科全书》1911年版一处作1155—1180年，另一处作1153—1186年')
    elif r['ruler_id'] in ('R008055', 'R008057'):
        VER(r['ruler_id'], LL, x_en='leader of a Tamil army' if r['ruler_id'] == 'R008055' else 'a Pandyan prince who took the throne with Pandyan help', x_zh='泰米尔军首领' if r['ruler_id'] == 'R008055' else '借潘地亚之助夺位之潘地亚王子')
    else:
        VER(r['ruler_id'], LL)
# --- Dambadeniya and Kotte
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] in (DAM, KOT)], key=lambda x: x['ruler_id']):
    rid = r['ruler_id']
    if rid == 'R009402':
        VER(rid, LL, x_en='ruler of Dambadeniya from 1220 (enwiki "Kingdom of Dambadeniya"); the list dates his reign 1232–1236', x_zh='1220年起为丹巴德尼亚之主（英文维基“丹巴德尼亚王国”）；列表定其在位为1232—1236年', cert='disputed')
    elif rid == 'R009406':
        VER(rid, LL, x_en='ruled from Polonnaruwa; recovered the Tooth Relic (1288); enwiki "Kingdom of Dambadeniya" gives 1287–1293', x_zh='据波隆纳鲁沃统治；收回佛牙（1288年）；英文维基“丹巴德尼亚王国”作1287—1293年')
    elif rid == 'R013968':
        VER(rid, LL, src=W + ';' + EBC, x_en='chosen at the Ming court with the emperor\'s nomination after Zheng He captured Vira Alakesvara (enwiki "Ming–Kotte War"); the list gives 1411–1466, his article 1410–1467', x_zh='郑和俘毗罗阿罗吉湿伐罗后，于明廷经皇帝提名被选立（英文维基“明—科提之战”）；列表作1411—1466年，其条目作1410—1467年')
    elif rid == 'R013975':
        VER(rid, LL, x_en='shot by a Portuguese soldier (1551); the Portuguese placed his grandson Dharmapala on the throne', x_zh='为葡萄牙士兵射杀（1551年）；葡萄牙人立其外孙达摩波罗')
    else:
        VER(rid, LL)
if A4:
    R(DAM, None, 'Vira Alakesvara', '毗罗阿罗吉湿伐罗', 1408, 1411, KING, cert='disputed', alt_en='Vijayabahu VI', alt_zh='毗阇耶跋呼六世',
      x_en='of the Alagakkonara family; the list shows an interregnum under him (1408–1411), his article a reign 1397–1411 at Gampola and Raigama; captured by Zheng He (1411)', x_zh='阿罗吉湿伐罗家族；列表作其主政之空位期（1408—1411年），其条目作1397—1411年在位于甘波拉与赖加马；为郑和所俘（1411年）',
      lst=('enwiki "List of Sri Lankan monarchs"; "Vira Alakesvara"', '英文维基“斯里兰卡君主列表”；“毗罗阿罗吉湿伐罗”'))
# --- Jaffna and Kalinga Magha
if A6:
    d.move_rulers(['R009367'], MAG, reason='S174 D6 a', source=W)
    VER('R009367', LJ, src=W + ';' + EBC, title_id=KING, alt_name_en='Gangaraja Kalinga Vijayabahu', alt_name_zh='恒伽王羯陵伽毗阇耶跋呼',
        x_en='consecrated under that name (Gomarankadawala inscription); Kalinga Chodaganga in the list; stored as chakravarti before', x_zh='以此名灌顶（戈马兰卡达瓦拉铭文）；列表又作羯陵伽·朱罗恒伽；原存为转轮王')
    for rid, why in [('R009368', 'Chandrabhanu of Tambralinga: his rule in the north (1255–1262) belongs to Tambralinga\'s conquest and was under Pandyan suzerainty from 1258 (recorded i5_v3; S174 D6 a)'),
                     ('R009369', 'Savakanmaindan ruled under Pandyan suzerainty (1262–1277) (recorded with the Javaka rule, i5_v3; S174 D6 a)'),
                     ('R009370', 'Pandyan feudatory installed in 1277, before the kingdom\'s independence (c. 1323; R1 a, S174 D6 a)'),
                     ('R009371', 'Pandyan feudatory years before c. 1323 (R1 a, S174 D6 a)'), ('R009372', 'Pandyan feudatory years before c. 1323 (R1 a, S174 D6 a)')]:
        DEL(rid, why)
    VER('R009373', LJ, start='1323', sp='circa', x_en='reigned from 1302 as a Pandyan feudatory; counted from independence (c. 1323; S174 D6 a)', x_zh='1302年起以潘地亚封臣在位；自独立（约1323年）起计（S174 D6 a）')
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == JAF and x['ruler_id'] not in USED], key=lambda x: x['ruler_id']):
    rid = r['ruler_id']
    if rid == 'R009367':
        VER(rid, LJ, x_en='Kalinga Chodaganga in the list; consecrated as Gangaraja Kalinga Vijayabahu (Gomarankadawala inscription)', x_zh='列表又作羯陵伽·朱罗恒伽；以恒伽王羯陵伽毗阇耶跋呼之名灌顶（戈马兰卡达瓦拉铭文）')
    elif rid == 'R009368':
        VER(rid, LJ, x_en='king of Tambralinga; under Pandyan suzerainty from 1258', x_zh='单马令王；1258年起受潘地亚宗主')
    elif rid == 'R009370':
        VER(rid, LJ, src=W + ';' + SESH, x_en='installed by the Pandyas (1277)', x_zh='为潘地亚所立（1277年）')
    elif rid == 'R009387':
        VER(rid, LJ, x_en='killed by the Portuguese expedition (1591), which installed his son Ethirimana Cinkam', x_zh='为葡萄牙远征军所杀（1591年），其子埃提里马纳·辛甘被立')
    else:
        VER(rid, LJ)
# --- Sitawaka, Raigama, Kandy
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == SIT], key=lambda x: x['ruler_id']):
    VER(r['ruler_id'], LL, x_en='conquered Kandy (1582); died 1593' if r['ruler_id'] == 'R023633' else '', x_zh='征服康提（1582年）；卒于1593年' if r['ruler_id'] == 'R023633' else '')
R(SIT, None, 'Rajasuriya', '罗阇苏利耶', 1593, 1594, KING, cert='disputed', lst=LL, x_en='the last king of Sitawaka; the kingdom disintegrated (1594)', x_zh='悉达瓦卡末代国王；王国瓦解（1594年）')
if A5:
    R(RAI, None, 'Pararajasinha', '波罗罗阇僧诃', 1521, 1538, KING, alt_en='Raigam Bandara', alt_zh='赖甘班达罗', lst=LL, x_en='son of Vijayabahu VI of Kotte; died 1538', x_zh='科提毗阇耶跋呼六世之子；卒于1538年')
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == KAN], key=lambda x: x['ruler_id']):
    rid = r['ruler_id']
    if rid == 'R014560':
        VER(rid, LL, end='1581', x_en='fled to Jaffna and the Portuguese after Rajasinha I\'s conquest (end corrected from 1582)', x_zh='拉贾辛哈一世征服后逃往贾夫纳与葡萄牙人处（终年由1582年更正）')
    elif rid == 'R014561':
        VER(rid, LL, start='1581', end='1581', cert='disputed', x_en='a child, nominally queen in 1581 (dates corrected from 1582); later wife of Vimaladharmasuriya I and Senarat (Dona Catherina)', x_zh='幼女，1581年名义为女王（年代由1582年更正）；后为毗摩罗达摩苏利耶一世与犀那罗多之妻（多娜·卡塔琳娜）')
    elif rid == 'R014562':
        DEL(rid, 'Rajasinha I of Sitawaka ruled Kandy by conquest (1582–1592), the gap of this polity; his reign is stored under Sitawaka (S174)')
    elif rid == 'R014563':
        VER(rid, LL, start='1592', x_en='Konappu Bandara; seized Kandy and married Kusumasana Devi (start corrected from 1590 to the list\'s 1592)', x_zh='科纳普·班达拉；夺康提并娶俱苏摩沙那提毗（起年由1590年改为列表之1592年）')
    elif rid == 'R014571':
        VER(rid, LL, src=W + ';' + EBC, x_en='captured by the British (18 February 1815) and exiled to India; died at Vellore (1832)', x_zh='为英军所俘（1815年2月18日），流放印度；卒于韦洛尔（1832年）')
    else:
        VER(rid, LL)
# --- Ceylon and Sri Lanka (Appendix A.3: Commonwealth realm, then parliamentary republic 1972–1978, then executive presidency)
LPM = ('enwiki "List of prime ministers of Sri Lanka"', '英文维基“斯里兰卡总理列表”')
LCY = ('enwiki "Dominion of Ceylon"', '英文维基“锡兰自治领”')
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == CEY], key=lambda x: x['ruler_id']):
    if r['title_id'] == 'title.prime_minister':
        VER(r['ruler_id'], LPM, role='head_of_government', x_en='role corrected from head of state', x_zh='角色由国家元首更正为政府首脑')
    else:
        VER(r['ruler_id'], LCY)
for r in sorted([x for x in d.t['rulers'] if x['polity_id'] == SRL], key=lambda x: x['ruler_id']):
    VER(r['ruler_id'], ('enwiki "President of Sri Lanka"', '英文维基“斯里兰卡总统”'),
        x_en='ceremonial president under the 1972 constitution, executive from the 1978 constitution' if r['ruler_id'] == 'R022134' else ('executive president from 4 February 1978' if r['ruler_id'] == 'R022135' else ''),
        x_zh='1972年宪法下之礼仪性总统，1978年宪法起为行政总统' if r['ruler_id'] == 'R022134' else ('1978年2月4日起为行政总统' if r['ruler_id'] == 'R022135' else ''))
R(SRL, None, 'Sirimavo Bandaranaike', '西里玛沃·班达拉奈克', 1972, 1977, 'title.prime_minister', 'head_of_government', lst=LPM, x_en='prime minister from 1970; under the parliamentary constitution of 1972', x_zh='1970年起任总理；1972年议会制宪法下')
R(SRL, None, 'J. R. Jayewardene', '朱尼厄斯·理查德·贾亚瓦德纳', 1977, 1978, 'title.prime_minister', 'head_of_government', lst=LPM, x_en='prime minister until he became executive president (4 February 1978); prime ministers after 1978 are subordinate to the president and not listed (A.3)', x_zh='任总理至其成为行政总统（1978年2月4日）；1978年后之总理从属总统，不列（A.3）')
left = [x['ruler_id'] for x in d.t['rulers'] if x['polity_id'] in set(BATCH) and x['ruler_id'] <= MAXR and x['ruler_id'] not in USED]
assert not left, left

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
LEGACY = [p for p in (TAM, ANU, POL, DAM, JAF, KOT, SIT, KAN, CEY, SRL) if any(x['polity_id'] == p for x in d.t['polities'])]
for pid in LEGACY:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
for pid in BATCH:
    d.set_polity(pid, present_day_codes='LKA', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W):
    first = True
    for sp_ in d.spans(pid):
        a, b = max(int(s), int(sp_['start'])), min(int(e), int(sp_['end'] or 2026))
        if a > b:
            continue
        kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision='circa', end_precision='circa').items() if v}
        bb = '' if (not sp_['end'] and int(e) >= 2026) else b
        if bb == '':
            kw.pop('end_precision', None)
        d.add_attribute(pid, attr, val, role, start=a, end=bb, is_primary=primary if first else 'false', source=src, **kw)
        first = False
def span_all(pid):
    sp_ = d.spans(pid)
    return int(sp_[0]['start']), int(sp_[-1]['end'] or 2026)
ABS = 'gov.mon.absolute'
THE, HIN = 'rel.theravada_buddhism', 'rel.hinduism'
SIN_L, TAM_L = 'lang.sinhala', 'lang.tamil'
def basic(pid, govs, seats, rels, langs, eths):
    s0, e0 = span_all(pid)
    for i, (val, a, b, nen, nzh) in enumerate(govs):
        att(pid, 'government_type', val, '', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh)
    for kind, lst in (('capital', seats), ('religion', rels), ('language', langs), ('ethnic_group', eths)):
        for i, x in enumerate(lst):
            val, a, b, nen, nzh = x[:5]
            cert = x[5] if len(x) > 5 else 'probable'
            role = x[6] if len(x) > 6 else {'capital': 'seat', 'religion': 'official', 'language': 'official', 'ethnic_group': 'ruling'}[kind]
            att(pid, kind, val, role, a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
SINH_K = (ABS, None, None, 'King with ministers, sub-kings and provincial governors', '国王与大臣、副王及地方长官')
SIN_RL = [(THE, None, None, 'Theravada Buddhism, the sangha closely tied to the crown', '上座部佛教，僧团与王权紧密相连')]
SIN_LG = [(SIN_L, None, None, 'Sinhala (Elu) in inscriptions; Pali for the scriptures', '铭文用僧伽罗语（埃卢语）；经典用巴利语')]
SIN_ET = [('eth.sinhala', None, None, 'Sinhalese royal houses', '僧伽罗诸王室')]
TAMIL_RULE = ([(TAM_L, None, None, 'Tamil, the language of the conquerors (disputed)', '泰米尔语，征服者之语（有争议）', 'disputed')],
              [('eth.tamil', None, None, 'South Indian Tamil rulers', '南印度泰米尔统治者', 'disputed')])
if EARLY:
    basic(EARLY, [SINH_K], [('place.anuradhapura', None, None, 'Anuradhapura, from Pandukabhaya', '阿努拉德普勒，自般度迦跋耶起')],
          [(THE, -307, None, 'Theravada Buddhism from Devanampiya Tissa (chronicle date)', '自天爱帝须起上座部佛教（编年年代）')], SIN_LG, SIN_ET)
if not A1:
    basic(TAM, [(ABS, None, None, 'King with ministers (tradition)', '国王与大臣（传说）')], [('place.tambapanni', None, None, 'Tambapanni, then Upatissa Nuwara (tradition)', '坦巴潘尼，后优波帝沙城（传说）', 'disputed')],
          [], [(SIN_L, None, None, 'Old Sinhala Prakrit (tradition)', '古僧伽罗俗语（传说）', 'disputed')], [('eth.sinhala', None, None, 'the followers of Vijaya (tradition)', '毗阇耶之随从（传说）', 'disputed')])
if A1:
    d.delete_term('places', 'place.tambapanni', reason='unused after S174 D1 a (the kingdom of Tambapanni recorded i4)', source=W)
ANU_SEATS = [('place.anuradhapura', None, ANU_E if not A3 else 1017, 'Anuradhapura', '阿努拉德普勒'),
             ('place.sigiriya', 477, 495, 'Sigiriya, Kashyapa I\'s rock palace', '锡吉里耶，迦叶一世之岩宫')]
if A3:
    ANU_SEATS.append(('place.magama', 1029, 1070, 'Ruhuna (Magama region; the kings\' seats are uncertain)', '卢呼纳（摩伽摩一带；诸王驻地不详）', 'disputed'))
basic(ANU, [SINH_K], ANU_SEATS, SIN_RL + ([] if A2 else []), SIN_LG, SIN_ET)
if A2:
    basic(CONQ['SG'], [(ABS, None, None, 'Joint rule of two kings', '二王共治')], [('place.anuradhapura', None, None, 'Anuradhapura', '阿努拉德普勒')], [], *TAMIL_RULE)
    basic(CONQ['EL'], [(ABS, None, None, 'King ruling Rajarata', '统治王国地之国王')], [('place.anuradhapura', None, None, 'Anuradhapura', '阿努拉德普勒')], [], *TAMIL_RULE)
    basic(CONQ['FD'], [(ABS, None, None, 'Successive usurping chiefs', '相继篡位之首领')], [('place.anuradhapura', None, None, 'Anuradhapura', '阿努拉德普勒')], [], *TAMIL_RULE)
    basic(CONQ['SD'], [(ABS, None, None, 'Pandyan kings at Anuradhapura', '据阿努拉德普勒之潘地亚诸王')], [('place.anuradhapura', None, None, 'Anuradhapura', '阿努拉德普勒')], [], *TAMIL_RULE)
basic(POL, [SINH_K], [('place.vijayarajapura', None, None, 'Polonnaruwa', '波隆纳鲁沃')], SIN_RL,
      [(SIN_L, None, None, 'Sinhala; Pali; Sanskrit and Tamil in some inscriptions', '僧伽罗语；巴利语；部分铭文用梵语与泰米尔语')], SIN_ET)
DAM_SEATS = [('place.dambadeniya', None, 1272, 'Dambadeniya', '丹巴德尼亚'), ('place.yapahuwa', 1272, 1284, 'Yapahuwa', '亚帕胡瓦'),
             ('place.vijayarajapura', 1287, 1293, 'Polonnaruwa, under Parakramabahu III', '波隆纳鲁沃，波罗迦罗摩跋呼三世时'),
             ('place.kurunegala', 1293, 1341, 'Kurunegala', '库鲁内格勒'), ('place.gampola', 1341, 1412 if A4 else 1408, 'Gampola', '甘波拉')]
KOT_SEATS = [('place.kotte', 1412, 1509, 'Kotte', '科提'), ('place.kelaniya', 1509, 1528, 'Kelaniya', '凯拉尼亚'), ('place.kotte', 1528, 1551, 'Kotte', '科提')]
basic(DAM, [SINH_K], DAM_SEATS + (KOT_SEATS if A4 else []), SIN_RL,
      [(SIN_L, None, None, 'Sinhala, the age of its classical literature' + ('; Tamil also a court language at Kotte' if A4 else ''), '僧伽罗语，其古典文学时代' + ('；科提时泰米尔语亦为宫廷语言' if A4 else ''))], SIN_ET)
if not A4:
    basic(KOT, [SINH_K], KOT_SEATS, SIN_RL, [(SIN_L, None, None, 'Sinhala; Tamil also a court language', '僧伽罗语；泰米尔语亦为宫廷语言')], SIN_ET)
basic(JAF, [(ABS, None, None, 'Aryacakravarti king with adikaris and mudaliyars', '阿利耶转轮王与阿迪卡里及穆达利亚尔')], [('place.nallur', None, None, 'Nallur; Puttalam in the pearling season (Ibn Battuta)', '纳卢尔；采珠季居普塔勒姆（伊本·白图泰）')],
      [(HIN, None, None, 'Shaiva Hinduism', '湿婆派印度教')], [(TAM_L, None, None, 'Tamil', '泰米尔语')], [('eth.tamil', None, None, 'Tamil Aryacakravarti house', '泰米尔阿利耶转轮王家族')])
if A6:
    basic(MAG, [(ABS, None, None, 'Conqueror king with South Indian soldiers', '率南印度兵之征服者国王')], [('place.vijayarajapura', None, None, 'Polonnaruwa (a move to Jaffna is disputed)', '波隆纳鲁沃（迁贾夫纳之说有争议）', 'disputed')],
          [(HIN, None, None, 'Hindu; Buddhist monasteries despoiled (Culavamsa)', '印度教；佛寺遭劫（《小史》）')], [(TAM_L, None, None, 'Tamil, the language of his inscription', '泰米尔语，其铭文之语言')],
          [('eth.odia', None, None, 'a prince from Kalinga (claimed Eastern Ganga)', '来自羯陵伽之王子（据称属东恒伽）', 'disputed')])
basic(SIT, [SINH_K], [('place.sitawaka', None, None, 'Sitawaka (Avissawella)', '悉达瓦卡（阿维萨韦拉）')],
      [(THE, None, 1581, 'Theravada Buddhism', '上座部佛教'), (HIN, 1581, None, 'Shaiva Hinduism, to which Rajasinha I converted', '湿婆派印度教，拉贾辛哈一世所改宗')], [(SIN_L, None, None, 'Sinhala', '僧伽罗语')], SIN_ET)
if A5:
    basic(RAI, [SINH_K], [], SIN_RL, [(SIN_L, None, None, 'Sinhala', '僧伽罗语')], SIN_ET)
basic(KAN, [SINH_K], [('place.kandy', None, None, 'Kandy (Senkadagala)', '康提（僧伽陀伽罗）')], SIN_RL,
      [(SIN_L, None, None, 'Sinhala', '僧伽罗语'), (TAM_L, 1739, None, 'Tamil at the court of the Nayak kings', '纳亚克诸王宫廷用泰米尔语', 'probable', 'official')],
      [('eth.sinhala', None, 1739, 'Sinhalese royal house', '僧伽罗王室'), ('eth.telugu', 1739, None, 'the Nayak house from Madurai', '来自马杜赖之纳亚克家族')])
basic(CEY, [('gov.mon.realm', None, None, 'Commonwealth realm with a parliament under the Soulbury constitution', '英联邦王国，依索尔伯里宪法设议会')],
      [('place.colombo', None, None, 'Colombo', '科伦坡')],
      [(THE, None, None, 'Buddhist majority, about two-thirds; no state religion', '佛教徒占多数，约三分之二；无国教', 'probable', 'majority')],
      [('lang.english', None, 1956, 'English in government', '政府用英语'), (SIN_L, 1956, None, 'Sinhala the sole official language (Official Language Act 1956)', '僧伽罗语为唯一官方语言（1956年《官方语言法》）')],
      [('eth.sinhala', None, None, 'Sinhalese majority, about 70%', '僧伽罗人占多数，约七成', 'probable', 'majority')])
basic(SRL, [('gov.rep.parliamentary', None, 1978, 'Parliamentary republic under the 1972 constitution', '1972年宪法下之议会制共和国'),
            ('gov.rep.semi_presidential', 1978, None, 'Executive presidency under the 1978 constitution', '1978年宪法下之行政总统制')],
      [('place.colombo', None, None, 'Colombo, the executive and commercial capital', '科伦坡，行政与商业首都'), ('place.kotte', 1982, None, 'Sri Jayawardenepura Kotte, seat of Parliament from 1982', '斯里贾亚瓦德纳普拉科特，1982年起为议会驻地', 'probable', 'secondary')],
      [(THE, None, None, 'Buddhism given "the foremost place" (1972 and 1978 constitutions)', '佛教居“首要地位”（1972年与1978年宪法）')],
      [(SIN_L, None, None, 'Sinhala official', '僧伽罗语为官方语言'), (TAM_L, 1987, None, 'Tamil an official language from the 13th Amendment (1987)', '自第十三修正案（1987年）起泰米尔语为官方语言')],
      [('eth.sinhala', None, None, 'Sinhalese majority, about 74% (2024 census)', '僧伽罗人占多数，约74%（2024年普查）', 'probable', 'majority')])

# ------------------------------------------------------------------ 6. events (§4a)
def _in(pid, s, e):
    return any(not (e < int(x['start']) or s > int(x['end'] or 9999)) for x in d.spans(pid))
def _ok_mark(pid, mark, s, e):
    if mark == 'start':
        return any(s <= int(x['start']) <= e for x in d.spans(pid))
    if mark == 'end':
        return any(s <= int(x['end']) <= e for x in d.spans(pid) if x['end'])
    if mark == 'phase':
        return any(s <= int(x['start']) <= e for x in d.phases(pid))
    return True
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = []
    for pid, role, mark in links:
        if not pid or not any(p['polity_id'] == pid for p in d.t['polities']) or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        if any(o[0] == pid for o in out):
            continue
        out.append((pid, role, mark))
    if not any(p in BATCH for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable'); kw.setdefault('start_precision', 'exact'); kw.setdefault('end_precision', 'exact')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def lk(eid, pid, role, mark):
    if not pid or not any(p['polity_id'] == pid for p in d.t['polities']):
        return
    s_, e_ = int(d.event(eid)['start']), int(d.event(eid)['end'] or d.event(eid)['start'])
    if _in(pid, s_, e_) and not any(x['event_id'] == eid and x['polity_id'] == pid for x in d.t['event_polities']):
        if mark and not _ok_mark(pid, mark, s_, e_):
            mark = ''
        d.link_event(eid, pid, role, mark, source=W)
EVS = []
def E(x):
    if x:
        EVS.append(x)
OLD = EARLY if A2 else ANU
SG_, EL_, FD_, SD_ = (CONQ.get(k) for k in ('SG', 'EL', 'FD', 'SD'))
E(ev('Usurpation of Sena and Guttika', '塞那与古帝迦篡位', 'evt.coup', -237, -237, [(OLD, 'affected', 'end' if A2 else 'phase'), (SG_, 'party', 'start')],
     'Two South Indian horse traders (EB 1911: officers who revolted with the king\'s Tamil mercenaries) killed King Suratissa and reigned jointly (chronicle date).', '二南印度马商（《大英百科全书》1911年版：借王之泰米尔雇佣军叛乱之将官）杀须罗帝须王并共治（编年年代）。',
     src=W + ';' + EBC, certainty='disputed', start_precision='circa', end_precision='circa'))
E(ev('Elara\'s conquest of Anuradhapura', '埃拉拉征服阿努拉德普勒', 'evt.invasion', -205, -205, [(EL_, 'party', 'start'), (OLD, 'affected', 'end' if A2 else '')],
     'Elara, a Chola prince, defeated Asela and took Anuradhapura, ruling Rajarata for 44 years (chronicle date; EB 1911).', '朱罗王子埃拉拉击败阿色罗，取阿努拉德普勒，统治王国地四十四年（编年年代；《大英百科全书》1911年版）。',
     src=W + ';' + EBC, certainty='disputed', start_precision='circa', end_precision='circa'))
E(ev('Dutugemunu\'s war against Elara', '杜多伽摩尼讨埃拉拉之战', 'evt.war', -161, -161, [(ANU, 'party', 'start' if A2 else 'phase'), (EL_, 'party', 'end')],
     'Dutugemunu of Ruhuna defeated thirty-two chiefs north of the Mahaweli and killed Elara in single combat at Anuradhapura, uniting the island (chronicle date; EB 1911).', '卢呼纳之杜多伽摩尼败马哈韦利河以北三十二首领，于阿努拉德普勒单骑击杀埃拉拉，统一全岛（编年年代；《大英百科全书》1911年版）。',
     src=W + ';' + EBC, certainty='disputed', start_precision='circa', end_precision='circa'))
E(ev('Invasion of the Five Dravidians', '五达罗毗荼王入侵', 'evt.invasion', -103, -103, [(FD_, 'party', 'start'), (ANU, 'affected', 'end' if A2 else 'phase')],
     'Tamil chiefs from South India overthrew Vattagamani Abhaya five months into his reign; five of them ruled Anuradhapura in turn (chronicle date).', '南印度泰米尔首领于瓦陀伽摩尼·阿跋耶即位五月后推翻之；其中五人相继统治阿努拉德普勒（编年年代）。',
     certainty='disputed', start_precision='circa', end_precision='circa'))
E(ev('Restoration of Vattagamani Abhaya', '瓦陀伽摩尼·阿跋耶复位', 'evt.restoration', -89, -89, [(ANU, 'party', 'start' if A2 else ''), (FD_, 'affected', 'end')],
     'Vattagamani Abhaya defeated Dathika, the last of the five, and regained the throne after fourteen years (chronicle date).', '瓦陀伽摩尼·阿跋耶击败五王之末达提迦，十四年后复位（编年年代）。',
     certainty='disputed', start_precision='circa', end_precision='circa'))
E(ev('Pandyan conquest of Anuradhapura (429)', '潘地亚征服阿努拉德普勒（429年）', 'evt.invasion', 429, 429, [(SD_, 'party', 'start'), (ANU, 'affected', 'end' if A2 else '')],
     'Pandu, a Pandyan invader, overthrew Mittasena and began twenty-six years of rule by six South Indian kings (Culavamsa).', '潘地亚入侵者潘度推翻弥多犀那，开始六位南印度王二十六年之统治（《小史》）。', certainty='disputed'))
E(ev('Restoration of Dhatusena', '驮都犀那复国', 'evt.restoration', 455, 455, [(ANU, 'party', 'start' if A2 else 'phase'), (SD_, 'affected', 'end')],
     'Dhatusena, a grandson of King Mahanama through his mother, defeated Pithiya and restored Sinhalese rule (Culavamsa).', '摩诃那摩王之外孙驮都犀那击败毗提亚，恢复僧伽罗统治（《小史》）。', certainty='disputed'))
E(ev('Parricide of Kashyapa I', '迦叶一世弑父', 'evt.coup', 477, 477, [(ANU, 'party', '')],
     'Kashyapa I put his father Dhatusena to death and ruled from the rock fortress of Sigiriya until his brother Moggallana defeated him (495; EB 1911).', '迦叶一世弑其父驮都犀那，据锡吉里耶岩堡统治，至其弟目犍连击败之（495年；《大英百科全书》1911年版）。', src=W + ';' + EBC))
for eid, pid, role, mark in [('E01885', ANU, 'party', 'end'), ('E01885', POL, 'party', 'start')]:
    lk(eid, pid, role, mark)
d.link_event('E01883', ANU, 'affected', 'phase', source=W)   # marks the phase boundary of 993
E(ev('Parakramabahu I\'s expedition to Ramanna', '波罗迦罗摩跋呼一世远征罗曼那', 'evt.invasion', 1164, 1164, [(POL, 'party', ''), ('P00344', 'affected', '')],
     'A Sinhalese fleet raided the coast of Ramanna (Lower Burma) in reprisal for the seizure of envoys and trade (Culavamsa).', '僧伽罗舰队袭罗曼那（下缅甸）沿海，以报扣押使臣与阻断贸易（《小史》）。', certainty='disputed'))
E(ev('Kalinga Magha\'s invasion', '迦陵伽·摩伽入侵', 'evt.invasion', 1215, 1215, [(MAG if A6 else JAF, 'party', 'start'), (POL, 'affected', 'end')],
     'Magha of Kalinga, with soldiers from Kalinga, Kerala and the Tamil country, took Polonnaruwa and deposed Parakrama Pandya; the Sinhalese moved south-west (Culavamsa).', '羯陵伽之摩伽率羯陵伽、喀拉拉与泰米尔之兵取波隆纳鲁沃，废波罗迦罗摩潘迪亚；僧伽罗人南迁西南（《小史》）。'))
E(ev('Chandrabhanu\'s invasions of Sri Lanka', '旃陀罗婆奴入侵斯里兰卡', 'evt.invasion', 1247, 1262, [(TAMBRA, 'party', ''), (DAM, 'affected', ''), (MAG if A6 else JAF, 'affected', 'end' if A6 else 'phase')],
     'Chandrabhanu of Tambralinga invaded in 1247 and was repulsed by Parakramabahu II; he took the north from Magha (1255), submitted to the Pandyas (1258) and was killed in a second invasion of the south (1262).', '单马令之旃陀罗婆奴于1247年入侵，为波罗迦罗摩跋呼二世击退；1255年自摩伽取北方，1258年降潘地亚，1262年二次南侵时被杀。',
     certainty='probable'))
E(ev('Ming–Kotte War', '明—科提之战', 'evt.war', 1411, 1411, [(KOTTE, 'party', ''), ('P00664', 'party', '')],
     'Zheng He\'s fleet captured Vira Alakesvara and took him to Nanjing; Parakramabahu VI was chosen at the Ming court and installed (enwiki "Ming–Kotte War"; EB 1911 dates the captivity 1408).', '郑和舰队俘毗罗阿罗吉湿伐罗至南京；波罗迦罗摩跋呼六世于明廷被选立（英文维基“明—科提之战”；《大英百科全书》1911年版作1408年）。',
     src=W + ';' + EBC))
E(ev('Independence of the Jaffna kingdom', '贾夫纳王国独立', 'evt.independence', 1323, 1323, [(JAF, 'party', 'start' if A6 else 'phase'), (PANDYA2, 'affected', '')],
     'With the Pandyas of Madurai overthrown by the Delhi Sultanate (the last Pandyan ruler expelled in 1323, after Malik Kafur\'s raid of 1310), the Aryacakravarti kings of Jaffna became independent (Seshat; enwiki infobox).', '马杜赖潘地亚为德里苏丹国所推翻（继马利克·卡富尔1310年之袭击，末代潘地亚统治者于1323年被逐），贾夫纳阿利耶转轮王诸王遂独立（Seshat；英文维基信息框）。',
     src=W + ';' + SESH, certainty='disputed', start_precision='circa', end_precision='circa'))
E(ev('Kotte conquest of Jaffna', '科提征服贾夫纳', 'evt.invasion', 1450, 1450, [(KOTTE, 'party', ''), (JAF, 'affected', 'end')],
     'Prince Sapumal, Parakramabahu VI\'s adopted son, took Jaffna after subduing the Vanni chiefs; Kanakasooriya Cinkaiariyan fled to South India.', '波罗迦罗摩跋呼六世之养子萨普马尔王子先平万尼诸首领，后取贾夫纳；迦那迦苏利耶·辛凯阿利扬逃往南印度。'))
E(ev('Restoration of the Jaffna kingdom', '贾夫纳王国复国', 'evt.restoration', 1467, 1467, [(JAF, 'party', 'start'), (KOTTE, 'affected', 'phase')],
     'Kanakasooriya Cinkaiariyan and his sons returned from Madurai with mercenaries and retook Jaffna from Kotte.', '迦那迦苏利耶·辛凯阿利扬及其诸子率雇佣军自马杜赖返回，自科提手中收复贾夫纳。'))
E(ev('Kandyan revolt against Kotte', '康提反科提', 'evt.revolt', 1469, 1469, [(KAN, 'party', 'start'), (KOTTE, 'affected', '')],
     'Senasammata Vikramabahu led a successful rebellion of the hill country against Kotte and founded his line at Kandy.', '犀那三摩多毗迦罗摩跋呼领导山地反科提成功，于康提开创己系。'))
E(ev('First Portuguese agreement with Kotte', '葡萄牙与科提之首次协定', 'evt.treaty', 1505, 1505, [(KOTTE, 'party', ''), (PORT, 'party', '')],
     'Lourenço de Almeida\'s ships reached Galle and Colombo and secured a trade agreement with the king of Kotte on the first visit.', '洛伦索·德·阿尔梅达之船至加勒与科伦坡，首次访问即与科提王订立贸易协定。', certainty='probable'))
E(ev('Spoiling of Vijayabahu', '毗阇耶跋呼之劫', 'evt.partition', 1521, 1521, [(KOTTE, 'party', 'phase'), (SIT, 'party', 'start'), (RAI, 'party', 'start'), (KAN, 'affected', 'phase')],
     'Three sons of Vijayabahu VI of Kotte killed their father in a palace coup; the eldest took Kotte as Bhuvanekabahu VII, Mayadunne Sitawaka and Pararajasinha Raigama.', '科提毗阇耶跋呼六世之三子于宫廷政变中弑父；长子以婆婆那迦跋呼七世之名得科提，摩耶杜奈得悉达瓦卡，波罗罗阇僧诃得赖加马。'))
E(ev('Battle of Mulleriyawa', '穆莱里亚瓦之战', 'evt.battle', 1562, 1562, [(SIT, 'party', ''), (PORT, 'party', '')],
     'Tikiri Banda (later Rajasinha I) of Sitawaka routed a Portuguese and Kotte army on the Kelani river.', '悉达瓦卡之提基里·班达（后之拉贾辛哈一世）于凯拉尼河畔大败葡萄牙与科提联军。'))
E(ev('Sitawaka conquest of Kandy', '悉达瓦卡征服康提', 'evt.invasion', 1582, 1582, [(SIT, 'party', ''), (KAN, 'affected', 'end')],
     'Rajasinha I invaded and annexed Kandy; Karalliyadde Bandara fled with his daughter Kusumasana Devi to the Portuguese.', '拉贾辛哈一世入侵并吞并康提；迦罗利耶德班达罗携其女俱苏摩沙那提毗投奔葡萄牙人。'))
E(ev('Portuguese expedition to Jaffna (1591)', '葡萄牙远征贾夫纳（1591年）', 'evt.invasion', 1591, 1591, [(PORT, 'party', ''), (JAF, 'affected', 'end')],
     'André Furtado de Mendonça\'s expedition killed Puviraja Pandaram and installed his son Ethirimana Cinkam as a client king.', '安德烈·富尔塔多·德·门多萨远征杀布维罗阇·潘达拉姆，立其子埃提里马纳·辛甘为附庸王。'))
E(ev('Campaign of Danture', '丹图雷之役', 'evt.battle', 1594, 1594, [(KAN, 'party', ''), (PORT, 'party', '')],
     'Vimaladharmasuriya I destroyed the Portuguese army of Pedro Lopes de Sousa, which had come to enthrone Dona Catherina.', '毗摩罗达摩苏利耶一世歼灭为扶立多娜·卡塔琳娜而来之佩德罗·洛佩斯·德·索萨之葡萄牙军。'))
E(ev('Battle of Randeniwela', '兰德尼韦拉之战', 'evt.battle', 1630, 1630, [(KAN, 'party', ''), (PORT, 'party', '')],
     'The Kandyans destroyed the Portuguese army and killed the captain-general Constantino de Sá de Noronha (2 August 1630).', '康提军歼灭葡萄牙军，杀总司令康斯坦丁诺·德·萨·德·诺罗尼亚（1630年8月2日）。', start_month=8, start_day=2))
E(ev('Battle of Gannoruwa', '甘诺鲁瓦之战', 'evt.battle', 1638, 1638, [(KAN, 'party', ''), (PORT, 'party', '')],
     'Rajasinha II defeated the Portuguese near Kandy (28 March 1638), the last major Kandyan victory over them.', '拉贾辛哈二世于康提附近击败葡萄牙人（1638年3月28日），为康提对其最后之大捷。', start_month=3, start_day=28))
E(ev('Kandyan–Dutch treaty of 1638', '1638年康提—荷兰条约', 'evt.treaty', 1638, 1638, [(KAN, 'party', ''), (DUTCH, 'party', '')],
     'Rajasinha II and the Dutch East India Company concluded an alliance against the Portuguese (May 1638).', '拉贾辛哈二世与荷兰东印度公司结盟以抗葡萄牙（1638年5月）。', start_month=5))
E(ev('Siege of Colombo (1655–1656)', '科伦坡之围（1655—1656年）', 'evt.siege', 1655, 1656, [(DUTCH, 'party', ''), (PORT, 'party', ''), (KAN, 'party', '')],
     'The Dutch took Colombo from the Portuguese after a six-month siege, with Kandyan help, and then refused to hand it to Rajasinha II (EB 1911: 1656).', '荷兰借康提之助围科伦坡六月后自葡萄牙人手中取之，随即拒绝交予拉贾辛哈二世（《大英百科全书》1911年版：1656年）。', src=W + ';' + EBC))
E(ev('Dutch conquest of Jaffna (1658)', '荷兰征服贾夫纳（1658年）', 'evt.invasion', 1658, 1658, [(DUTCH, 'party', ''), (PORT, 'affected', ''), (KAN, 'affected', 'phase')],
     'The Dutch took Jaffna, the last Portuguese stronghold in Ceylon (EB 1911), and kept the coasts that Kandy had hoped to recover.', '荷兰取葡萄牙在锡兰之最后据点贾夫纳（《大英百科全书》1911年版），并保有康提原望收复之海岸。', src=W + ';' + EBC))
E(ev('Kandyan–Dutch treaty of 1766', '1766年康提—荷兰条约', 'evt.treaty', 1766, 1766, [(KAN, 'party', 'phase'), (DUTCH, 'party', '')],
     'After the war of 1761–1765 Kirti Sri Rajasinha ceded all the coastal provinces to the Dutch, cutting Kandy off from the sea.', '1761—1765年之战后吉帝室利罗阇僧诃将全部沿海诸省割予荷兰，康提与海隔绝。'))
E(ev('First Kandyan War', '第一次康提战争', 'evt.war', 1803, 1805, [(KAN, 'party', ''), (UK, 'party', '')],
     'A British force occupied Kandy and installed Muttusami; the Kandyans destroyed the garrison on the Mahaweli; an uneasy truce by 1805.', '英军占康提并立穆图萨米；康提军于马哈韦利河歼灭守军；至1805年勉强休战。'))
E(ev('Kandyan Convention', '康提协定', 'evt.treaty', 1815, 1815, [(KAN, 'affected', 'end'), (UK, 'party', '')],
     'After the capture of Sri Vikrama Rajasinha, the British and the Kandyan chiefs signed the convention of 2 March 1815, passing the sovereignty of the island to the British crown (EB 1911).', '俘室利毗迦罗摩罗阇僧诃后，英国与康提诸首领签订1815年3月2日协定，全岛主权归英国王室（《大英百科全书》1911年版）。',
     src=W + ';' + EBC, start_month=3, start_day=2))
E(ev('Independence of Ceylon', '锡兰独立', 'evt.independence', 1948, 1948, [(CEY, 'party', 'start'), (UK, 'party', '')],
     'Ceylon became an independent dominion under the Ceylon Independence Act 1947 (4 February 1948).', '依1947年《锡兰独立法》，锡兰成为独立之自治领（1948年2月4日）。', start_month=2, start_day=4))
E(ev('Official Language Act 1956', '1956年官方语言法', 'evt.reform', 1956, 1956, [(CEY, 'party', 'phase')],
     'S. W. R. D. Bandaranaike\'s government made Sinhala the sole official language ("Sinhala Only").', '班达拉奈克政府定僧伽罗语为唯一官方语言（“唯僧伽罗语”）。'))
E(ev('1971 JVP insurrection', '1971年人民解放阵线起义', 'evt.revolt', 1971, 1971, [(CEY, 'party', '')],
     'The Janatha Vimukthi Peramuna rose against the government (April 1971) and was put down with foreign aid.', '人民解放阵线起事反政府（1971年4月），在外援下被镇压。', start_month=4))
E(ev('Constitution of Sri Lanka (1972)', '斯里兰卡宪法（1972年）', 'evt.constitution', 1972, 1972, [(CEY, 'affected', 'end'), (SRL, 'party', 'start')],
     'The first republican constitution made Ceylon the Republic of Sri Lanka (22 May 1972).', '首部共和宪法使锡兰成为斯里兰卡共和国（1972年5月22日）。', start_month=5, start_day=22))
E(ev('Constitution of Sri Lanka (1978)', '斯里兰卡宪法（1978年）', 'evt.constitution', 1978, 1978, [(SRL, 'party', 'phase')],
     'The second republican constitution created the executive presidency and the Democratic Socialist Republic of Sri Lanka (7 September 1978).', '第二部共和宪法设行政总统制并定国名为斯里兰卡民主社会主义共和国（1978年9月7日）。', start_month=9, start_day=7))
E(ev('Black July', '黑色七月', 'evt.mass_atrocity', 1983, 1983, [(SRL, 'affected', 'phase')],
     'Anti-Tamil riots across the island after an LTTE ambush (July 1983), the start of the civil war.', '猛虎组织伏击后全岛发生反泰米尔人骚乱（1983年7月），内战由此开始。', start_month=7))
E(ev('Sri Lankan Civil War', '斯里兰卡内战', 'evt.civil_war', 1983, 2009, [(SRL, 'party', '')],
     'The war between the government and the Liberation Tigers of Tamil Eelam, ended by the LTTE\'s defeat in May 2009.', '政府与泰米尔伊拉姆猛虎解放组织之战，以2009年5月猛虎组织战败告终。'))
E(ev('Final offensive against the LTTE (2009)', '对猛虎组织之最后攻势（2009年）', 'evt.battle', 2009, 2009, [(SRL, 'party', 'phase')],
     'The army took the last LTTE-held strip at Mullivaikkal and the LTTE leader Prabhakaran was killed (May 2009), ending the civil war.', '军队攻取猛虎组织据守之最后地带穆利瓦伊卡尔，其领袖普拉巴卡兰被击毙（2009年5月），内战结束。', start_month=5))
E(ev('Indo–Sri Lanka Accord', '印斯和平协定', 'evt.treaty', 1987, 1987, [(SRL, 'party', ''), ('P01142', 'party', '')],
     'Rajiv Gandhi and J. R. Jayewardene signed the accord (29 July 1987): provincial councils (13th Amendment) and an Indian peacekeeping force (to 1990).', '拉吉夫·甘地与贾亚瓦德纳签订协定（1987年7月29日）：设省议会（第十三修正案）并派印度维和部队（至1990年）。', start_month=7, start_day=29))
E(ev('2004 Indian Ocean tsunami in Sri Lanka', '2004年印度洋海啸（斯里兰卡）', 'evt.natural_disaster', 2004, 2004, [(SRL, 'affected', '')],
     'The tsunami of 26 December 2004 struck the eastern and southern coasts, killing over 30,000 people in Sri Lanka.', '2004年12月26日海啸袭击东部与南部海岸，斯里兰卡逾三万人遇难。', start_month=12, start_day=26))
E(ev('2022 Sri Lankan economic crisis', '2022年斯里兰卡经济危机', 'evt.economic_crisis', 2022, 2022, [(SRL, 'affected', '')],
     'Sri Lanka defaulted on its foreign debt (April 2022); mass protests led President Gotabaya Rajapaksa to resign (July 2022).', '斯里兰卡外债违约（2022年4月）；大规模抗议迫使戈塔巴亚·拉贾帕克萨总统辞职（2022年7月）。', start_month=4))

# ------------------------------------------------------------------ 7. records (exclusions.csv)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
if A1:
    XC('Kingdom of Tambapanni and Upatissa Nuwara (Vijaya and his successors)', '坦巴潘尼与优波帝沙城王国（毗阇耶及其后继者）', -543, -437, 'i4', EARLY or ANU,
       'The kingdom of Vijaya, his minister Upatissa, Panduvasdeva, Abhaya and Tissa (C025: the capital Upatissa Nuwara), known only from the Dipavamsa and Mahavamsa: the landing was dated to the day of the Buddha\'s death, the story has mythical elements (Kuveni, the lion ancestry) and historians such as G. C. Mendis treat it as myth (enwiki "List of Sri Lankan monarchs"); the references do not treat the founder as historical (I4 v1.16 no. 2). Removed as a polity (was P00088 with three phases and five rulers); the date is the traditional start of the Sinhalese kingdom (S174 D1 a).',
       '毗阇耶、其大臣邬波帝须、般度婆须提婆、阿跋耶与帝须之王国（C025：都城优波帝沙城），仅见于《岛史》与《大史》：登岸日被定为佛灭之日，其事含神话成分（俱吠尼、狮子血统），门迪斯等史家视为神话（英文维基“斯里兰卡君主列表”）；参考书不视其创立者为史实（I4 v1.16第2条）。不再列为政权（原P00088，三阶段、五君主）；其年代为僧伽罗王国之传统起始（S174 D1 a）。', src=W + ';' + EBC)
XC('Principality of Ruhuna', '卢呼纳公国', -200, 1158, 'i5_v1', ANU,
   'The southern province (C023 test). Its princes were mostly sub-kings or governors appointed by the Anuradhapura and Polonnaruwa kings (apa, mapa; V1). Its independent periods are counted elsewhere: Kavan Tissa\'s kingdom before 161 BCE is the nominal start of the Anuradhapura kingdom (S174 D2 a) or within it (D2 b); the kings of 1029–1070 are Anuradhapura\'s second span (D3 a) or Polonnaruwa\'s start (D3 b); the rival kings of 1111–1158 (Manabharana, Sri Vallabha, Queen Sugala) belong to the civil war within the royal house (title rule v1.10).',
   '南部之省（C023测试）。其诸王子多为阿努拉德普勒与波隆纳鲁沃诸王所任之副王或长官（阿波、摩波；V1）。其独立时期另有归属：前161年以前迦湾帝须之王国为阿努拉德普勒王国之名义起始（S174 D2 a）或在其内（D2 b）；1029—1070年诸王为阿努拉德普勒之第二区间（D3 a）或波隆纳鲁沃之起始（D3 b）；1111—1158年之敌对诸王（摩那跋罗那、室利婆罗婆、须伽罗女王）属王室内战（称号规则v1.10）。')
XC('Maya Rata (Dakkhinadesa)', '摩耶国（南国）', 1111, 1153, 'i5_v1', POL,
   'The south-western province (C024 test), governed by a mapa appointed by the king; in 1111–1153 held by Kitti Sri Megha and then Parakramabahu, princes of the royal house, against Vikramabahu I and Gajabahu II: a civil war within the house (title rule v1.10), not a separate state; Parakramabahu took Polonnaruwa in 1153.',
   '西南之省（C024测试），由国王所任之摩波治理；1111—1153年王族王子吉帝室利迷伽及波罗迦罗摩跋呼据之以抗毗迦罗摩跋呼一世与伽阇跋呼二世：属家族内战（称号规则v1.10），非另一国家；波罗迦罗摩跋呼于1153年取波隆纳鲁沃。')
XC('Vanni chieftaincies', '万尼诸酋长领', 1250, 1803, 'i5_v3', JAF,
   'The Vanniar chiefs of the forest belt between Jaffna and the Sinhalese kingdoms (C160 test), feudal lords who paid tribute in turn to Jaffna, Kotte and Kandy and served their wars; some were appointees of the Sinhalese kings (enwiki "Vanni chieftaincies"). No chief made war and treaties on his own account for long (V3); the Dutch subdued the last (Pandara Vanniyan, 1803).',
   '贾夫纳与僧伽罗诸王国之间森林地带之万尼亚尔首领（C160测试），为封建领主，先后向贾夫纳、科提与康提纳贡并随其征战；部分为僧伽罗诸王所任（英文维基“万尼诸酋长领”）。无首领长期自主征战缔约（V3）；荷兰平定其末（潘达拉·万尼扬，1803年）。')
XC('Tamil Eelam (LTTE-held north and east)', '泰米尔伊拉姆（猛虎组织控制区）', 1990, 2009, 'i3', SRL,
   'The LTTE\'s de facto administration (police, courts, revenue, a bank) of the Vanni and, to 1995, Jaffna (C197 record). Under R6 a it fails I3: no state was proclaimed, and the LTTE\'s own proposal of 2003 sought an interim self-governing authority within Sri Lanka (standards v1.49).',
   '猛虎组织对万尼及（至1995年）贾夫纳之事实管治（警察、法院、税收、银行）（C197记录）。依R6 a不符I3：未宣告建国，猛虎组织2003年之方案寻求在斯里兰卡境内之临时自治机构（标准v1.49）。')
if A6:
    XC('Javaka rule at Jaffna (Chandrabhanu and Savakanmaindan)', '贾夫纳之爪哇卡统治（旃陀罗婆奴与萨瓦坎马因丹）', 1255, 1277, 'i5_v3', TAMBRA,
       'Chandrabhanu, king of Tambralinga, took the north from Magha (1255) and submitted to the Pandyas (1258); his son Savakanmaindan ruled under Pandyan suzerainty and joined their wars until he was removed (1277). The years to 1258 are Tambralinga\'s conquest; afterwards a Pandyan feudatory (S174 D6 a).',
       '单马令王旃陀罗婆奴自摩伽手中取北方（1255年），1258年降潘地亚；其子萨瓦坎马因丹在潘地亚宗主下统治并随其征战，至1277年被废。1258年以前属单马令之征服；其后为潘地亚封臣（S174 D6 a）。')
if not A5:
    XC('Kingdom of Raigama', '赖加马王国', 1521, 1538, 'defer', KOTTE,
       'Pararajasinha (Raigam Bandara)\'s share of Kotte after the "Spoiling of Vijayabahu" (1521), annexed by Sitawaka on his death (1538): a possible polity; its separate wars and the extent of his realm were not read in a source (S174 D5 b).',
       '“毗阇耶跋呼之劫”（1521年）后波罗罗阇僧诃（赖甘班达罗）之科提份地，其卒时为悉达瓦卡吞并（1538年）：或为一政权；所读资料未见其自主征战及其领地范围（S174 D5 b）。')

# ------------------------------------------------------------------ 8. relations
if A2:
    d.add_relation(ANU, EARLY, 'restoration_of', certainty='disputed', source=W + ';' + EBC, note_en='Dutugemunu of the Vijayan house restored the kingship after Elara\'s 44 years', note_zh='毗阇耶家族之杜多伽摩尼于埃拉拉四十四年后恢复王统')
if not A1:
    d.add_relation(TAM, EARLY or ANU, 'succeeded_by', start='-437', certainty='disputed', source=W, note_en='Pandukabhaya\'s new capital at Anuradhapura', note_zh='般度迦跋耶于阿努拉德普勒建新都')
d.add_relation(ANU, POL, 'succeeded_by', start=str(POL_S) if A3 else '', certainty='probable', source=W, note_en='Vijayabahu I\'s capital at Polonnaruwa', note_zh='毗阇耶跋呼一世以波隆纳鲁沃为都')
d.add_relation(POL, DAM, 'succeeded_by', certainty='probable', source=W, note_en='The Sinhalese kingship re-established at Dambadeniya after Magha\'s conquest', note_zh='摩伽征服后僧伽罗王统重建于丹巴德尼亚')
if not A4:
    d.add_relation(DAM, KOT, 'succeeded_by', certainty='probable', source=W, note_en='Parakramabahu VI at Kotte', note_zh='波罗迦罗摩跋呼六世据科提')
d.add_relation(KAN, KOTTE, 'split_from', start='1469', certainty='probable', source=W, note_en='Senasammata Vikramabahu\'s rebellion', note_zh='犀那三摩多毗迦罗摩跋呼之叛')
if A5:
    d.add_relation(RAI, KOTTE, 'split_from', start='1521', certainty='probable', source=W, note_en='The "Spoiling of Vijayabahu"', note_zh='“毗阇耶跋呼之劫”')
d.add_relation(CEY, SRL, 'succeeded_by', start='1972', certainty='certain', source=W, note_en='The republican constitution', note_zh='共和宪法')

# ------------------------------------------------------------------ 9. flags (§7c, strict; see notes/scripts/s174_flag_check.py)
d.add_flag(KAN, start=1798, end=1815, commons_file='King of Kandy.svg', evidence='attested', source=W + ';' + FOTW, name_en='Standard of Sri Vikrama Rajasinha', name_zh='室利毗迦罗摩罗阇僧诃之王旗', certainty='probable',
           note_en='The lion standard of the last king, used as the flag of the kingdom; taken to England in 1815 and kept at the Royal Hospital Chelsea (enwiki "Flag of Sri Lanka"; FOTW). Earlier designs are not dated (the Dambulla mural of Dutugemunu\'s banner is a later painting).',
           note_zh='末代国王之狮旗，用作王国之旗；1815年携往英国，存于切尔西皇家医院（英文维基“斯里兰卡国旗”；FOTW）。更早之样式无年代（丹布勒壁画中杜多伽摩尼之旗为后世所绘）。')
d.add_flag(CEY, start=1948, end=1951, commons_file='Flag of Ceylon (1948–1951).svg', evidence='official', source=W + ';' + FOTW, name_en='Lion Flag of Ceylon', name_zh='锡兰狮旗', certainty='probable',
           note_en='The Kandyan lion flag hoisted on 4 February 1948 (FOTW).', note_zh='1948年2月4日升起之康提狮旗（FOTW）。')
d.add_flag(CEY, start=1951, end=1972, commons_file='Flag of Ceylon (1951–1972).svg', evidence='official', source=W + ';' + FOTW, name_en='Flag of Ceylon', name_zh='锡兰国旗', certainty='disputed',
           note_en='Green and saffron stripes added on the special committee\'s recommendation, adopted by Parliament on 2 March 1951 (FOTW); enwiki\'s text gives 1953.', note_zh='依特别委员会之建议加绿、橙二条，1951年3月2日经议会通过（FOTW）；英文维基正文作1953年。')
d.add_flag(SRL, start=1972, commons_file='Flag of Sri Lanka.svg', evidence='official', source=W + ';' + FOTW, name_en='Flag of Sri Lanka', name_zh='斯里兰卡国旗', certainty='certain',
           note_en='Bo leaves replaced the corner pinnacles on 22 May 1972 (FOTW).', note_zh='1972年5月22日以菩提叶取代四角之尖饰（FOTW）。')

# ------------------------------------------------------------------ 10. administrations (W10)
ADM = [('Kotte under Portuguese protection', '葡萄牙保护下之科提', 'client_state', 1551, 1597, PORT, KOTTE, 'probable',
        'Dharmapala, placed on the throne by the Portuguese (1551), baptised (1557), driven from Kotte to Colombo (1565) and kept by the Portuguese until his death and bequest of the kingdom to Philip I of Portugal (1597) (S174).',
        '葡萄牙人所立之达摩波罗（1551年），受洗（1557年），自科提被逐至科伦坡（1565年），由葡萄牙人维持至其卒并将王国遗赠葡萄牙国王腓力一世（1597年）（S174）。'),
       ('Jaffna under Portuguese protection', '葡萄牙保护下之贾夫纳', 'client_state', 1591, 1619, PORT, JAF, 'probable',
        'Ethirimana Cinkam, installed by Furtado de Mendonça\'s expedition (1591), and the usurper Cankili II, until the Portuguese conquest (1619) (S174).',
        '富尔塔多·德·门多萨远征所立之埃提里马纳·辛甘（1591年）及篡位者旃吉利二世，至葡萄牙征服（1619年）（S174）。'),
       ('Portuguese Ceylon', '葡属锡兰', 'colony', 1597, 1658, PORT, '', 'certain',
        'The Portuguese possessions in Ceylon: Kotte\'s lands from Dharmapala\'s bequest (1597; the coast held from Colombo since the 1550s), Jaffna from 1619, until the Dutch took Colombo (1656) and Jaffna (1658) (S174).',
        '葡萄牙在锡兰之属地：自达摩波罗遗赠（1597年；自1550年代起据科伦坡沿海）之科提领地，1619年起之贾夫纳，至荷兰取科伦坡（1656年）与贾夫纳（1658年）（S174）。'),
       ('Dutch Ceylon', '荷属锡兰', 'colony', 1658, 1796, DUTCH + ';' + BATAV, '', 'certain',
        'The Dutch East India Company\'s coastal provinces from the expulsion of the Portuguese (1658), with all the coasts from the treaty with Kandy (1766), until the British took them (1796) (S174).',
        '自逐葡萄牙人（1658年）起荷兰东印度公司之沿海诸省，1766年与康提订约后据全部海岸，至英国取之（1796年）（S174）。'),
       ('British Ceylon', '英属锡兰', 'colony', 1796, 1948, UK, '', 'certain',
        'The former Dutch provinces under the East India Company (1796–1798) and the Crown (ceded at Amiens, 1802), with the Kandyan provinces from the Kandyan Convention (1815), until independence (1948) (S174).',
        '原荷兰诸省先后在东印度公司（1796—1798年）与王室之下（1802年《亚眠条约》割让），1815年《康提协定》后兼康提诸省，至独立（1948年）（S174）。')]
for name_en, name_zh, typ, s, e, adm, native, cert, note_en, note_zh in ADM:
    kw = dict(native_polity_id=native) if native else {}
    d.add_administration(name_en=name_en, name_zh=name_zh, type=typ, start=s, end=e, admin_polity_ids=adm, present_day_codes='LKA', certainty=cert,
                         source=W + ';' + EBC, note_en=note_en, note_zh=note_zh, **kw)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16)
CW = [(ANU, 'Anurādhapura', 'part' if A2 else 'same', 'Q5724', 'Snapshots −291 to 1017, the whole island (73.5 thousand km²); this polity ' + ('161 BCE–' + str(ANU_E) + ' with gaps (date_check)' if A2 else 'c. 437 BCE–' + str(ANU_E) + ' (date_check)'), '快照前291—1017年，全岛（7.35万平方公里）；本政权' + ('前161—' + str(ANU_E) + '年，含中断（date_check）' if A2 else '约前437—' + str(ANU_E) + '年（date_check）')),
      (POL, 'Kingdom of Polonnaruwa', 'same', 'Q3167772', 'Snapshots 1072–1259 (73.5 thousand km² to 1249, 26.8 thousand in 1250–1259, the north after Magha); this polity ' + str(POL_S) + '–1215 (date_check)', '快照1072—1259年（至1249年7.35万平方公里，1250—1259年2.68万，摩伽之后之北方）；本政权' + str(POL_S) + '—1215年（date_check）'),
      (DAM, 'Kingdom of Dambadeniya', 'contains', 'Q3136869', 'Snapshots 1236–1293 (5.2 thousand km², Dambadeniya alone)', '快照1236—1293年（5.2千平方公里，仅丹巴德尼亚）'),
      (DAM, 'Ceylon', 'same' if A4 else 'part', 'Q918153', 'Snapshots 1236–1506 of the Sinhalese kingdom (41.5–73.5 thousand km²); this polity 1220–' + ('1551 (date_check)' if A4 else '1408'), '1236—1506年僧伽罗王国之快照（4.15—7.35万平方公里）；本政权1220—' + ('1551年（date_check）' if A4 else '1408年')),
      (JAF, 'Jaffna kingdom', 'same', 'Q1311219', 'Snapshots 1314–1594 (22.8 thousand km² in 1314–1351, 11.8 thousand after); this polity ' + ('c. 1323' if A6 else '1215') + '–1591', '快照1314—1594年（1314—1351年2.28万平方公里，其后1.18万）；本政权' + ('约1323' if A6 else '1215') + '—1591年'),
      (JAF, '(Vassalage of Jaffna kingdom to Vijayanagara Empire)', 'composite', 'Q1311219', 'Composite of Jaffna with the Vijayanagara Empire, 1385–1501', '贾夫纳与毗奢耶那伽罗帝国之组合，1385—1501年'),
      (CEY, 'Sri Lanka', 'part', 'Q854', 'Snapshots 1948–2024 (73.5 thousand km²); this polity 1948–1972', '快照1948—2024年（7.35万平方公里）；本政权1948—1972年'),
      (SRL, 'Sri Lanka', 'part', 'Q854', 'Snapshots 1948–2024; this polity from 1972', '快照1948—2024年；本政权1972年起')]
if A2:
    CW.append((EARLY, 'Anurādhapura', 'part', 'Q5724', 'Snapshots from −291; this polity c. 437–205 BCE (date_check)', '快照自前291年起；本政权约前437—前205年（date_check）'))
if not A4:
    CW.append((KOT, 'Ceylon', 'part', 'Q918153', 'Snapshots 1236–1506 of the Sinhalese kingdom; this polity 1412–1551', '1236—1506年僧伽罗王国之快照；本政权1412—1551年'))
for pid, name, rel, qid, en, zh in CW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=en, note_zh=zh, source=CLIO)

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state); no S or A grade
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(RATE[pid]), (pid, len(rows), len(RATE[pid]))
    for (sid, s, e), gr in zip(rows, RATE[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=W, rated_on=DATE, **f)
for pid in BATCH:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in BATCH:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
