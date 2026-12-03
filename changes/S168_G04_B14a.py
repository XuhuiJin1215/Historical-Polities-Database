"""S168 — S3-G04-B14a: the Tamil and Karnataka successor states of Vijayanagara, 1565–1799. PROPOSED 2026-11-16.
Report notes/sessions/2026-11-16-S168-G04-B14a.md. Template: changes/S167_G04_B13.py. South Asia Rules R1–R7 a (standards v1.49).

B14 was measured over the W1 limit (about 47 estimated phases) and split by Xuhui (W6, 2026-11-16): B14a (this script) takes the
Tamil and Karnataka states, B14b the Kerala kingdoms (Kozhikode, Venad–Travancore, Cochin, Kolathunadu, the Arakkal test).

Batch: the Keladi Nayak dynasty (P00756), the Gingee Nayak dynasty (P00765), the Madurai Nayak dynasty (P00786), the Thanjavur Nayak
dynasty (P00789), the Kingdom of Mysore (P00690), the Thanjavur Maratha Kingdom (P00848), the Carnatic Sultanate (P00864);
adds from the S151 screening: the Kingdom of Coorg (C149), the Nayakas of Chitradurga (C155), the Kingdom of Ramnad (C157);
records: the Tenkasi Pandyas (S159 test), Pudukkottai and Sivaganga (C158), the Deccan nawabs (C174), the other palegars (C156);
administrations (W10).

Switches (recommendation first; see the report):
  D1 Mysore, start: 'a' 1610 (Raja Wodeyar I takes Srirangapatna from the Vijayanagara viceroy; EB 1911 "laid the foundation of the
     present state"; the palegar filter R3 a, F3: before 1610 a chiefdom of 33 villages; "Nominal start: 1399") | 'b' 1565 (the fall of
     Vijayanagara at Talikota; Bola Chamaraja IV withheld tribute; zhwiki: independent c. 1565).
  D2 Nayak kingdoms, start: 'a' 1565 for Keladi, Gingee, Madurai and Thanjavur (Talikota: the emperor no longer appointed or moved the
     nayakas, I5 V1; their years as amaranayakas are recorded as nominal starts, as X0485) | 'b' the legacy foundation years
     (Keladi 1499, Gingee 1509, Madurai 1529, Thanjavur 1532), the nayakships read as hereditary governments under tribute.
  D3 Thanjavur Maratha, end: 'a' 1773 (the Nawab's and the Company's troops took Thanjavur and deposed Thuljaji; the restoration of
     1776 by the Court of Directors with a subsidiary garrison, and the treaty of 10 April 1787, are no real recovery, R7 a; "Nominal
     end: 1799") | 'b' 1799 (the treaty ceding the administration), with a gap 1773–1776.
  D4 Carnatic, end: 'a' 1787 (Campbell's treaty of 24 February 1787: the Company takes the defence of the Carnatic for nine lakhs of
     pagodas a year and conducts the negotiations touching it, R7 a T1) | 'b' 1792 (Cornwallis's treaty of 12 July 1792).
  D5 Ramnad, start: 'a' 1702 (Kilavan Sethupathi defeats Rani Mangammal's army and throws off Madurai; "Nominal start: 1605") |
     'b' 1678 (Kilavan's accession, the "independent kings" of the enwiki list).
  D6 Ramnad, end: 'a' 1772 (the Nawab's and the Company's capture of Ramnad; the restoration of 1781 by the Nawab is no real
     recovery; "Nominal end: 1795") | 'b' 1795, with a gap 1772–1781.

Run from the repo root:  python changes/S168_G04_B14a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')
SW = {k: os.environ.get(f'S168_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S168')
DATE = '2026-11-16'
W = 'enwiki'
SA = 'reg.south_asia'
KEL, GIN, MAD, TNY, MYS, TMR, CAR = 'P00756', 'P00765', 'P00786', 'P00789', 'P00690', 'P00848', 'P00864'
LEGACY = [KEL, GIN, MAD, TNY, MYS, TMR, CAR]
VIJ, BIJ, GOL, MUG, MRT, HYD, UK, DOM, PAN2 = 'P00640', 'P00751', 'P00775', 'P00782', 'P00847', 'P00874', 'P00859', 'P01122', 'P01371'
TAG = ('S3-G04-B14a (S168): ', 'S3-G04-B14a（S168）：')
EX = dict(start_precision='exact', end_precision='exact')
EBS = 'eb1911_south'
BLS = 'bl_ior_arcot'
EB2 = 'enwiki;' + EBS
MYS_S = 1610 if A1 else 1565
NY = A2   # nayak starts at 1565
TMR_E = 1773 if A3 else 1799
CAR_E = 1787 if A4 else 1792
RAM_S = 1702 if A5 else 1678

# ------------------------------------------------------------------ sources
EB = 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/'
if not any(s['source_id'] == EBS for s in d.t['sources']):
    d.add_source(EBS, 'Encyclopaedia Britannica, 11th ed. (1911), "Mysore (state)", "Madura (India)", "Tanjore", "Carnatic", "Arcot", "Coorg", "Chitaldrug", "Gingi", "Hyder Ali", "Tippoo Sahib", "Nagar", "Ramnad", "Pudukkottai", "Sivaganga", "Kurnool", "Cuddapah", "Banganapalle" (read at en.wikisource)',
                 EB + 'Mysore_(state)', DATE,
                 'Read: Mysore — after Talikota the petty local chiefs (palegars) asserted their independence; the most important was the wodeyar of Mysore, who in 1610 seized the fort of Seringapatam and so laid the foundation of the present state; Chikka Deva Raja (34 years) made it one of the most powerful kingdoms of southern India; Hyder Ali usurped the throne in the middle of the 18th century; his dynasty ended with Tippoo at Seringapatam (1799). Madura — the governor Viswanath established the Nayak dynasty in the middle of the 16th century; Tirumala Nayak (1623–1659) extended his rule over Tinnevelly, Travancore, Coimbatore, Salem and Trichinopoly; his repudiation of the nominal allegiance to Vijayanagar brought him into collision with Bijapur; about 1736 the district fell to the nawab of the Carnatic and the line of the Nayaks was extinguished. Tanjore — taken by the Mahrattas in 1674 under Venkaji; ceded to the Company in October 1799 by Raja Sharabhoji. Carnatic — the nawab Saadet-allah of Arcot (1710–1732) established his independence; Dost Ali annexed Madura (1736); his successors confirmed by the nizam; the victory of the British established Mahommed Ali; in 1801 all the possessions of the nawab were transferred to the Company. Coorg — a prince of the Ikkeri family brought the country under his sway; the capital moved to Mercara in 1681 by Muddu Raja; in 1770 Hyder Ali placed Linga Raja on the throne on his ceding territory and paying tribute; in 1780 Hyder interned his sons and installed a Brahman governor; in 1788 Vira Raja escaped and drove out the forces of Tippoo; a treaty with the British followed; Coorg 1582 sq. m. Nagar — the seat of the rajas of Keladi moved there about 1640; taken by Hyder Ali in 1763. Chitaldrug district 4022 sq. m. Ramnad estate 2104 sq. m.; Sivaganga estate 1680 sq. m.; Pudukkottai 1100 sq. m. (its chiefs received a grant for loyal services to the British in the Carnatic wars). Banganapalle and Kurnool under Pathan nawabs.')
if not any(s['source_id'] == BLS for s in d.t['sources']):
    d.add_source(BLS, 'British Library, India Office Records, catalogue descriptions of the Home Miscellaneous series (IOR/H/290, H/341–344, H/634–637): treaties with the Nawab of Arcot (1768, 1781, 24 February 1787, 12 July 1792, 31 July 1801) and with the Raja of Tanjore (10 April 1787) (found by web search)',
                 'https://searcharchives.bl.uk/catalog/040-000004728', DATE,
                 'Read: Agreement with the Nawab of Arcot to pay nine lakhs of pagodas annually for the defence of his territories, concluded by Sir Archibald Campbell 24 February 1787; Sir Archibald Campbell\'s Treaty with the Raja of Tanjore 10 April 1787; Lord Cornwallis\'s treaty with the Nawab of Arcot 12 July 1792; treaty for settling the Arcot succession 31 July 1801. A petition of the Nawab (Tamil Digital Library scan) cites the 1787 treaty clause that the Company shall communicate to the Nawab all negotiations in which the interest of the Carnatic is concerned.')
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
for pid_, lat, lon, qid, men, mzh, nen, nzh in [
        ('place.mysore', '12.309', '76.653', 'Q10086', 'Mysuru', '迈索尔', 'Seat of the Wodeyars before Srirangapatna (1610) and the princely capital after 1799', '1610年斯里兰加帕特南以前及1799年以后沃德亚尔之驻地'),
        ('place.keladi', '14.224', '75.016', 'Q2340123', 'Keladi', '凯拉迪', 'First seat of the Keladi Nayakas', '凯拉迪纳亚卡之最初驻地'),
        ('place.arcot', '12.905', '79.324', 'Q589185', 'Arcot', '阿尔果德', 'Seat of the nawabs of the Carnatic from Saadatullah Khan', '自萨阿达图拉汗起卡纳蒂克诸纳瓦布之驻地'),
        ('place.gingee_fort', '12.25', '79.4', 'Q3536493', 'Gingee Fort', '金吉堡', 'Rock fortress of the Gingee Nayakas (hand point, approximate: the enwiki API gives no coordinates)', '金吉纳亚克之岩堡（手定坐标，约略：英文维基API未给坐标）')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, modern_en=men, modern_zh=mzh, note_en=nen, note_zh=nzh, source=W,
               reason='coordinates and QID from the English Wikipedia API (S168)' if pid_ != 'place.gingee_fort' else 'hand point; QID from the API (S168)')
NEWPL = [('place.ikkeri', 'Ikkeri', '伊克里', 'Ikkeri, near Sagar', '伊克里（近萨加尔）', '14.14', '75.03', '', 'Capital of the Keladi Nayakas from Sadashiva Nayaka until Bidanur (c. 1640) (hand point, approximate)', '自萨达湿婆·纳亚卡起凯拉迪纳亚卡之都，至比达努尔（约1640年）（手定坐标，约略）'),
         ('place.bidanur', 'Bidanur (Bednur)', '比达努尔（贝德努尔）', 'Nagara, Shimoga district', '纳加拉（希莫加县）', '13.824', '75.034', 'Q6958515', 'Capital of the Keladi Nayakas from about 1640 until Hyder Ali took it (1763)', '约1640年起凯拉迪纳亚卡之都，至海德尔·阿里取之（1763年）'),
         ('place.srirangapatna', 'Srirangapatna (Seringapatam)', '斯里兰加帕特南', 'Srirangapatna', '斯里兰加帕特南', '12.414', '76.704', 'Q653988', 'Island fortress on the Kaveri: seat of the Vijayanagara viceroy, then capital of Mysore from 1610 to 1799', '高韦里河中之岛堡：毗奢耶那伽罗总督驻地，1610至1799年为迈索尔之都'),
         ('place.tiruchirappalli', 'Tiruchirappalli (Trichinopoly)', '蒂鲁吉拉帕利', 'Tiruchirappalli', '蒂鲁吉拉帕利', '10.806', '78.689', 'Q207754', 'Capital of the Madurai Nayakas 1616–1634 and 1665–1736', '1616—1634年及1665—1736年马杜赖纳亚克之都'),
         ('place.madikeri', 'Madikeri (Mercara)', '马迪凯里', 'Madikeri', '马迪凯里', '12.421', '75.74', 'Q298416', 'Capital of the rajas of Coorg from Muddu Raja (1681)', '自穆杜·拉贾（1681年）起库尔格诸罗阇之都'),
         ('place.haleri', 'Haleri', '哈莱里', 'Haleri, Kodagu district', '哈莱里（科达古县）', '12.47', '75.73', '', 'First seat of the rajas of Coorg (hand point, approximate)', '库尔格诸罗阇之最初驻地（手定坐标，约略）'),
         ('place.chitradurga', 'Chitradurga', '奇特拉杜尔加', 'Chitradurga', '奇特拉杜尔加', '14.23', '76.4', '', 'Hill fort and capital of the Chitradurga Nayakas (hand point, approximate: the enwiki API gives no coordinates)', '奇特拉杜尔加纳亚卡之山堡与都城（手定坐标，约略：英文维基API未给坐标）'),
         ('place.madras', 'Madras', '马德拉斯', 'Chennai', '金奈', '13.083', '80.271', 'Q1352', 'Fort St George of the East India Company; the nawabs of the Carnatic lived at Chepauk from about 1765', '东印度公司之圣乔治堡；约1765年起卡纳蒂克诸纳瓦布居切保克'),
         ('place.ramanathapuram', 'Ramanathapuram (Ramnad)', '拉马纳塔普拉姆', 'Ramanathapuram', '拉马纳塔普拉姆', '9.364', '78.84', 'Q775255', 'Seat of the Sethupathis from Kilavan Sethupathi', '自基拉万·塞图帕蒂起塞图帕蒂之驻地')]
for pid_, en, zh, men, mzh, lat, lon, qid, nen, nzh in NEWPL:
    kw = dict(wikidata=qid) if qid else {}
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='IND', source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, **kw)
d.request_wikidata('places', 'place.ikkeri', 'Ikkeri')
d.request_wikidata('places', 'place.chitradurga', 'Chitradurga')
d.add_term('titles', id='title.sethupathi', en='Sethupathi', zh='塞图帕蒂', note_en='"Lord of the causeway" (Adam\'s Bridge): title of the Maravar rulers of Ramnad', note_zh='“堤道之主”（亚当桥）：拉姆纳德马拉瓦尔统治者之称号', gender='m', source=W)
for eid, en, zh, nen, nzh in [
        ('eth.navayat', 'Navayat', '纳瓦亚特', 'Muslims of the Konkan and Kanara coast (Bhatkal) claiming Arab descent; the house of Saadatullah Khan', '自称阿拉伯后裔之康坎与卡纳拉沿海（巴特卡尔）穆斯林；萨阿达图拉汗之家族'),
        ('eth.hindustani', 'Hindustani Muslims', '印度斯坦穆斯林', 'Urdu-speaking Muslims of northern India (Gopamau in Awadh, the home of Anwaruddin Khan\'s house)', '北印度操乌尔都语之穆斯林（阿瓦德之戈帕茂，安瓦鲁丁汗家族之籍）')]:
    d.add_term('ethnic_groups', id=eid, en=en, zh=zh, parent='eth.indo_aryan', note_en=nen, note_zh=nzh, level='people', source=W)

# ------------------------------------------------------------------ 1. names and polity fields
d.set_polity(KEL, enwiki='Nayakas of Keladi', wikidata='Q1587991', present_day_codes='IND', founder_en='Chaudappa Nayaka', founder_zh='乔达帕·纳亚卡', source=EB2)
d.set_polity(GIN, enwiki='Nayaks of Gingee', wikidata='Q1529905', present_day_codes='IND', founder_en='Tubaki Krishnappa Nayaka', founder_zh='杜巴基·克里希纳帕·纳亚卡', source=EB2)
d.set_polity(MAD, enwiki='Madurai Nayak dynasty', wikidata='Q1530838', present_day_codes='IND', founder_en='Viswanatha Nayaka', founder_zh='维什瓦纳特·纳亚卡', source=EB2)
d.set_polity(TNY, enwiki='Thanjavur Nayak kingdom', wikidata='Q1588434', present_day_codes='IND', founder_en='Sevappa Nayaka', founder_zh='塞瓦帕·纳亚卡', source=EB2)
d.set_polity(MYS, enwiki='Kingdom of Mysore', wikidata='Q266923', present_day_codes='IND', founder_en='Raja Wodeyar I' if A1 else 'Yaduraya Wodeyar', founder_zh='拉贾·沃德亚尔一世' if A1 else '亚杜拉亚·沃德亚尔', source='enwiki;zhwiki;' + EBS)
d.set_polity(TMR, enwiki='Thanjavur Maratha kingdom', wikidata='Q3530610', present_day_codes='IND', founder_en='Venkoji (Ekoji I)', founder_zh='文科吉（伊科吉一世）', source=EB2)
d.set_polity(CAR, enwiki='Carnatic Sultanate', wikidata='Q3277580', present_day_codes='IND', founder_en="Saadatullah Khan I", founder_zh='萨阿达图拉汗一世', source=EB2)
for pid, ty, en, zh, s, e, nen, nzh in [
        (KEL, 'alternative', 'Ikkeri Nayakas', '伊克里纳亚卡', '', '', 'Name after the capital Ikkeri', '依都城伊克里之称'),
        (KEL, 'alternative', 'Nayakas of Bednur', '贝德努尔纳亚卡', 1640, 1763, 'Name after the capital Bidanur (Bednur)', '依都城比达努尔（贝德努尔）之称'),
        (GIN, 'alternative', 'Senji Nayakas', '森吉纳亚卡', '', '', 'Tamil name of Gingee', '金吉之泰米尔语名'),
        (MYS, 'historiographic', 'Wadiyar dynasty', '瓦迪亚尔王朝', '', '', 'The ruling house (Wodeyars)', '统治家族（沃德亚尔）'),
        (TMR, 'alternative', 'Tanjore Maratha kingdom', '坦焦尔马拉塔王国', '', '', 'Older English form of the name', '较旧之英文名形式'),
        (CAR, 'alternative', 'Nawabs of Arcot', '阿尔果德纳瓦布', '', '', 'Name after the capital Arcot', '依都城阿尔果德之称'),
        (CAR, 'historiographic', 'Navayat nawabs', '纳瓦亚特纳瓦布', 1710, 1744, 'The house of Saadatullah Khan', '萨阿达图拉汗之家族'),
        (CAR, 'historiographic', 'Wallajah dynasty', '瓦拉贾王朝', 1744, CAR_E, 'The house of Anwaruddin Khan and Muhammad Ali Khan Wallajah', '安瓦鲁丁汗与穆罕默德·阿里汗·瓦拉贾之家族')]:
    d.add_name(pid, ty, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans of the legacy polities
def note(pid, no, src, en, zh, cert='probable', sp=None, ep=None, tag=True):
    kw = {}
    if sp is not None:
        kw['start_precision'] = sp
    if ep is not None:
        kw['end_precision'] = ep
    d.set_span(pid, no, certainty=cert, source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), **kw)
TALI = ('the fall of Vijayanagara at Talikota (1565), after which the emperor no longer appointed or moved the nayakas (I5 V1; the amaranayakas recorded as X0485; S168 D2 a)',
        '毗奢耶那伽罗于塔利科塔之败（1565年）——此后皇帝不再任免调动诸纳亚卡（I5 V1；阿马拉纳亚卡记录为X0485；S168 D2 a）')
NOM2 = ('the years before 1565 are those of a Vijayanagara amaranayaka', '1565年以前为毗奢耶那伽罗之阿马拉纳亚卡时期')
# --- Keladi
KT = TIER('A', 'the Keladi copper plates and inscriptions (16th century), the Sivatattva Ratnakara of Basavappa Nayaka and Pietro della Valle\'s account of Ikkeri (1623).', '凯拉迪铜板与铭文（16世纪）、巴萨瓦帕·纳亚卡之《湿婆真宝藏》及彼得罗·德拉·瓦莱之伊克里记述（1623年）。')
KEL1 = ('through Hiriya Venkatappa\'s victories over Bijapur and the Portuguese and his refusal of tribute to the Aravidu court (by 1613), the move of the capital from Ikkeri to Bidanur (c. 1640; EB 1911), Shivappa Nayaka\'s conquests of the Kanara coast and the Portuguese forts, Rani Chennamma\'s shelter to the Maratha Rajaram, and the pressure of Mysore, Chitradurga and the Marathas, to Hyder Ali\'s capture of Bidanur (1763; EB 1911), after which the kingdom was absorbed into Mysore. ',
        '经希里亚·文卡塔帕胜比贾布尔与葡萄牙人并拒向阿拉维杜朝廷纳贡（1613年前），自伊克里迁都比达努尔（约1640年；《大英百科全书》1911年版），湿婆帕·纳亚卡征服卡纳拉海岸与葡萄牙诸堡，钦纳玛王后庇护马拉塔之罗阇拉姆，及迈索尔、奇特拉杜尔加与马拉塔之压力，至海德尔·阿里取比达努尔（1763年；《大英百科全书》1911年版）、王国并入迈索尔止。')
if NY:
    d.set_span(KEL, 1, start=1565, start_precision='exact', source=EB2, drop_phases=True)
    note(KEL, 1, EB2, 'the kingdom of the Keladi (Ikkeri, Bednur) Nayakas in the Malnad and on the Kanara coast, counted from ' + TALI[0] + ', when Sadashiva Nayaka held the coastal provinces, ' + KEL1[0]
         + 'Nominal start: 1499 (Chaudappa Nayaka, a chief under Vijayanagara; ' + NOM2[0] + '). ' + KT[0],
         '马尔纳德与卡纳拉海岸之凯拉迪（伊克里、贝德努尔）纳亚卡王国，自' + TALI[1] + '起计，时萨达湿婆·纳亚卡领沿海诸省，' + KEL1[1]
         + '名义起始：1499年（乔达帕·纳亚卡，毗奢耶那伽罗下之首领；' + NOM2[1] + '）。' + KT[1], sp='exact', ep='exact')
else:
    note(KEL, 1, EB2, 'the kingdom of the Keladi (Ikkeri, Bednur) Nayakas, counted from 1499 (S168 D2 b), when Chaudappa Nayaka rose as a chief under Vijayanagara (the nayakship read as a hereditary government under tribute), through Sadashiva Nayaka\'s service at Kalyani and Talikota (1565), ' + KEL1[0] + KT[0],
         '凯拉迪（伊克里、贝德努尔）纳亚卡王国，自1499年起计（S168 D2 b）：时乔达帕·纳亚卡兴起为毗奢耶那伽罗下之首领（视纳亚卡职为纳贡之世袭政府），经萨达湿婆·纳亚卡效力于卡利亚尼与塔利科塔（1565年），' + KEL1[1] + KT[1], cert='disputed', sp='exact', ep='exact')
# --- Gingee
GT = TIER('A', 'the copper-plate grants of the Gingee nayakas cited by Srinivasachari and the Jesuit and Dutch records of the Coromandel coast (from the 1600s).', '斯里尼瓦萨查里所引金吉纳亚克之铜板赐文及科罗曼德尔海岸之耶稣会与荷兰记录（17世纪初起）。')
GIN1 = ('through the wars with the Aravidu emperors and Thanjavur (Krishnappa Nayaka\'s captivity and release; Gingee on Madurai\'s side at Toppur, 1616), the revenue farmers and merchants of the coast who dealt with the Dutch Company, to the capture of Gingee by the Bijapur army (1649), which ended the line. ',
        '经与阿拉维杜诸帝及坦贾武尔之战（克里希纳帕·纳亚卡之被俘与获释；托普尔之战中金吉站在马杜赖一方，1616年），与荷兰公司往来之沿海包税人与商人，至比贾布尔军攻取金吉（1649年）、世系断绝止。')
if NY:
    d.set_span(GIN, 1, start=1565, start_precision='exact', source=W, drop_phases=True)
    note(GIN, 1, W, 'the Nayak kingdom of Gingee (Senji) in the northern Tamil country, counted from ' + TALI[0] + ', ' + GIN1[0]
         + 'Nominal start: 1509 (Tubaki Krishnappa Nayaka set over Gingee by Krishnadevaraya; ' + NOM2[0] + '). ' + GT[0],
         '泰米尔北部金吉（森吉）之纳亚克王国，自' + TALI[1] + '起计，' + GIN1[1]
         + '名义起始：1509年（克里希纳德瓦拉亚以杜巴基·克里希纳帕·纳亚卡领金吉；' + NOM2[1] + '）。' + GT[1], cert='disputed', sp='exact', ep='exact')
else:
    note(GIN, 1, W, 'the Nayak kingdom of Gingee (Senji), counted from 1509 (S168 D2 b), when Krishnadevaraya set Tubaki Krishnappa Nayaka over the Gingee country after Vaiyappa Nayaka\'s campaign, ' + GIN1[0] + GT[0],
         '金吉（森吉）之纳亚克王国，自1509年起计（S168 D2 b）：时克里希纳德瓦拉亚于瓦亚帕·纳亚卡出征后以杜巴基·克里希纳帕·纳亚卡领金吉之地，' + GIN1[1] + GT[1], cert='disputed', sp='exact', ep='exact')
# --- Madurai
MT = TIER('A', 'the Dalavay Agraharam plates and other copper plates of the Nayakas, and the annual letters of the Jesuit Madurai Mission (from 1606).', '达拉瓦伊·阿格拉哈拉姆铜板等纳亚克铜板，及耶稣会马杜赖传教团之年度书信（1606年起）。')
MAD1 = ('through the palayam system of 72 palegars, Krishnappa I\'s expedition to Kandy, Muttu Virappa I\'s refusal of tribute to the emperor (after 1614) and the battle of Toppur (1616), Tirumala Nayaka\'s rule from Madurai over Tinnevelly, Coimbatore, Salem and Trichinopoly and his repudiation of the nominal allegiance to Vijayanagara, which brought Bijapur\'s armies and a tribute (EB 1911), Chokkanatha\'s capture of Thanjavur (1673), the Mysore wars, and Rani Mangammal\'s tribute to the Mughals, to the conquest of the kingdom by Chanda Sahib for the nawab of the Carnatic (1736; EB 1911: about 1736 the line of the Nayaks was extinguished). ',
        '经七十二波利加尔之帕拉亚姆制，克里希纳帕一世远征康提，穆图·毗罗帕一世拒向皇帝纳贡（1614年后）及托普尔之战（1616年），提卢摩罗·纳亚卡以马杜赖统治蒂鲁内尔维利、哥印拜陀、塞勒姆与蒂鲁吉拉帕利并否认对毗奢耶那伽罗之名义效忠——由此招致比贾布尔军队与纳贡（《大英百科全书》1911年版），乔卡那陀取坦贾武尔（1673年），迈索尔诸战，及曼伽玛尔王后向莫卧儿纳贡，至钱达·萨希布为卡纳蒂克纳瓦布征服王国（1736年；《大英百科全书》1911年版：约1736年纳亚克世系断绝）止。')
if NY:
    d.set_span(MAD, 1, start=1565, start_precision='exact', source=EB2, drop_phases=True)
    note(MAD, 1, EB2, 'the Nayak kingdom of Madurai, counted from ' + TALI[0] + ', under Krishnappa Nayaka I, crowned in 1564 on Viswanatha\'s abdication, ' + MAD1[0]
         + 'Nominal start: 1529 (Viswanatha Nayaka sent to Madurai as governor; ' + NOM2[0] + '). ' + MT[0],
         '马杜赖之纳亚克王国，自' + TALI[1] + '起计，时为1564年维什瓦纳特逊位后加冕之克里希纳帕·纳亚卡一世在位，' + MAD1[1]
         + '名义起始：1529年（维什瓦纳特·纳亚卡受遣为马杜赖总督；' + NOM2[1] + '）。' + MT[1], sp='exact', ep='exact')
else:
    note(MAD, 1, EB2, 'the Nayak kingdom of Madurai, counted from 1529 (S168 D2 b), when Viswanatha Nayaka was sent as governor and founded the dynasty (EB 1911: the governor Viswanath established the Nayak dynasty), ' + MAD1[0] + MT[0],
         '马杜赖之纳亚克王国，自1529年起计（S168 D2 b）：时维什瓦纳特·纳亚卡受遣为总督并开创王朝（《大英百科全书》1911年版：总督维什瓦纳特建立纳亚克王朝），' + MAD1[1] + MT[1], cert='disputed', sp='exact', ep='exact')
# --- Thanjavur Nayak
TT = TIER('A', 'the Telugu and Sanskrit works of Raghunatha Nayaka\'s court and the Portuguese and Danish records of Nagapattinam and Tranquebar (1620).', '罗伽那陀·纳亚卡宫廷之泰卢固语与梵语著作及纳加帕蒂南与特兰奎巴尔之葡萄牙与丹麦记录（1620年）。')
TNY1 = ('through Achyutappa\'s temple works and Raghunatha Nayaka\'s rule (his support of the Aravidu claimant at Toppur, 1616, his expedition to Jaffna, the Danish grant of Tranquebar, 1620), to Vijaya Raghava\'s death in the capture of Thanjavur by Chokkanatha Nayaka of Madurai (1673). ',
        '经阿遮多帕之神庙营建及罗伽那陀·纳亚卡之治（于托普尔支持阿拉维杜继位者，1616年；远征贾夫纳；以特兰奎巴尔予丹麦，1620年），至马杜赖之乔卡那陀·纳亚卡攻取坦贾武尔、毗阇耶·罗伽婆战死（1673年）止。')
if NY:
    d.set_span(TNY, 1, start=1565, start_precision='exact', source=W, drop_phases=True)
    note(TNY, 1, W, 'the Nayak kingdom of Thanjavur in the Kaveri delta, counted from ' + TALI[0] + ', under Sevappa Nayaka and his son Achyutappa, associated from about 1560, ' + TNY1[0]
         + 'Nominal start: 1532 (Sevappa Nayaka made governor of Thanjavur by Achyuta Deva Raya; ' + NOM2[0] + '). ' + TT[0],
         '高韦里河三角洲坦贾武尔之纳亚克王国，自' + TALI[1] + '起计，时为塞瓦帕·纳亚卡及约自1560年同治之其子阿遮多帕在位，' + TNY1[1]
         + '名义起始：1532年（阿遮多·德瓦·拉亚任塞瓦帕·纳亚卡为坦贾武尔总督；' + NOM2[1] + '）。' + TT[1], sp='exact', ep='exact')
else:
    note(TNY, 1, W, 'the Nayak kingdom of Thanjavur, counted from 1532 (S168 D2 b), when Achyuta Deva Raya made Sevappa Nayaka governor of the Thanjavur country, ' + TNY1[0] + TT[0],
         '坦贾武尔之纳亚克王国，自1532年起计（S168 D2 b）：时阿遮多·德瓦·拉亚任塞瓦帕·纳亚卡为坦贾武尔总督，' + TNY1[1] + TT[1], cert='disputed', sp='exact', ep='exact')
# --- Mysore
YT = TIER('A', 'the earliest inscription of the Wodeyars (Timmaraja II, 1551), the Mysore grants of Raja Wodeyar and Chikka Devaraja, and the Mughal, Maratha and Company records.', '沃德亚尔最早之铭文（蒂马拉贾二世，1551年）、拉贾·沃德亚尔与奇卡·德瓦拉贾之迈索尔赐文及莫卧儿、马拉塔与公司记录。')
MYS1 = ('through the repulse of Bijapur at Srirangapatna (1638), the conquests of Kanthirava Narasaraja I and Dodda Devaraja in the south, Chikka Devaraja\'s reign (1673–1704), which made it one of the most powerful kingdoms of southern India (EB 1911), the tribute claimed by the Mughals of Sira and Arcot, the regime of the Dalavai brothers, Hyder Ali\'s seizure of power (1761) with the Wodeyars kept as nominal kings, his conquests of Bidanur, Chitradurga, Coorg and Malabar, the four Anglo-Mysore wars and the Treaty of Seringapatam (1792), which cost Tipu Sultan half of his dominions, to Tipu\'s death in the storming of Srirangapatna (4 May 1799); the Company then restored the Wodeyar house under a subsidiary alliance (R7 a). Nominal end: 1947 (the princely state). ',
        '经比贾布尔于斯里兰加帕特南被击退（1638年），坎提拉瓦·纳拉萨拉贾一世与多达·德瓦拉贾南征，奇卡·德瓦拉贾之治（1673—1704年）使其成为南印度最强王国之一（《大英百科全书》1911年版），锡拉与阿尔果德之莫卧儿官员索贡，达拉瓦伊兄弟当政，海德尔·阿里夺权（1761年）而保留沃德亚尔为名义国王，其征服比达努尔、奇特拉杜尔加、库尔格与马拉巴尔，四次英迈战争及使提普苏丹失其半壁之《塞林伽巴丹条约》（1792年），至提普于斯里兰加帕特南城破时战死（1799年5月4日）止；其后公司在附属同盟下复立沃德亚尔家族（R7 a）。名义终止：1947年（土邦）。')
d.set_span(MYS, 1, start=MYS_S, start_precision='exact', source='enwiki;zhwiki;' + EBS, drop_phases=True)
if A1:
    note(MYS, 1, 'enwiki;zhwiki;' + EBS, 'the kingdom of the Wodeyars of Mysore, counted from 1610 (S168 D1 a), when Raja Wodeyar I wrested Srirangapatna from the Vijayanagara viceroy (EB 1911: the most important of the palegars, the wodeyar of Mysore, who in 1610 seized the fort of Seringapatam, and so laid the foundation of the present state; by 1612–1613 tribute to Chandragiri stopped, enwiki); before 1610 the house held a chiefdom of about 33 villages and 300 soldiers, below the palegar filter (R3 a, F3), ' + MYS1[0]
         + 'Traditional (nominal) start: 1399 (Yaduraya, the founder in the family tradition; the earliest inscription of the house is of Timmaraja II, 1551). ' + YT[0],
         '迈索尔沃德亚尔之王国，自1610年起计（S168 D1 a）：时拉贾·沃德亚尔一世自毗奢耶那伽罗总督手中夺取斯里兰加帕特南（《大英百科全书》1911年版：诸波利加尔中最重要者迈索尔沃德亚尔于1610年夺取塞林伽巴丹堡，由此奠定今邦之基；英文维基：至1612—1613年停止向钱德拉吉里纳贡）；1610年以前该家族仅领约三十三村、三百兵之酋邦，未达波利加尔筛选（R3 a，F3），' + MYS1[1]
         + '传统（名义）起始：1399年（家族传说中之始祖亚杜拉亚；该家族最早之铭文属蒂马拉贾二世，1551年）。' + YT[1], sp='exact', ep='exact')
else:
    note(MYS, 1, 'enwiki;zhwiki;' + EBS, 'the kingdom of the Wodeyars of Mysore, counted from 1565 (S168 D1 b), the fall of Vijayanagara at Talikota, after which Bola Chamaraja IV withheld tribute from the nominal emperor (enwiki; zhwiki: independent about 1565), through Raja Wodeyar I\'s capture of Srirangapatna (1610), ' + MYS1[0]
         + 'Traditional (nominal) start: 1399 (Yaduraya, the founder in the family tradition; the earliest inscription of the house is of Timmaraja II, 1551). ' + YT[0],
         '迈索尔沃德亚尔之王国，自1565年起计（S168 D1 b）：毗奢耶那伽罗于塔利科塔之败，此后博拉·查马拉贾四世不再向名义皇帝纳贡（英文维基；中文维基：约1565年独立），经拉贾·沃德亚尔一世取斯里兰加帕特南（1610年），' + MYS1[1]
         + '传统（名义）起始：1399年（家族传说中之始祖亚杜拉亚；该家族最早之铭文属蒂马拉贾二世，1551年）。' + YT[1], cert='disputed', sp='exact', ep='exact')
# --- Thanjavur Maratha
MRT_T = TIER('A', 'the Marathi records (modi documents) of the Thanjavur court, Venkoji\'s inscriptions and the Danish and Company records.', '坦贾武尔宫廷之马拉地语（莫迪体）档案、文科吉之铭文及丹麦与公司记录。')
TM1 = ('the Bhonsle kingdom of Thanjavur, counted from 1676 (S168), when Venkoji (Ekoji I), the Bijapur general and half-brother of Shivaji, who had taken Thanjavur from the Madurai nominee in 1674 (EB 1911), proclaimed himself king after his break with Bijapur, through the wars with Madurai, Ramnad and Mysore, the succession struggles after Tukkoji (1736–1739), Pratapsingh\'s part in the Carnatic Wars and the tripartite treaty of 1762, which imposed a fixed tribute to the Nawab of Arcot, ',
       '坦贾武尔之博斯莱王国，自1676年起计（S168）：时比贾布尔将领、希瓦吉之异母兄弟文科吉（伊科吉一世）于1674年自马杜赖所立者手中取坦贾武尔（《大英百科全书》1911年版），与比贾布尔决裂后自立为王；经与马杜赖、拉姆纳德及迈索尔之战，图科吉死后之继承纷争（1736—1739年），普拉塔普辛格参与卡纳蒂克战争及1762年三方条约——定其向阿尔果德纳瓦布缴纳定额贡赋，')
if A3:
    d.set_span(TMR, 1, start=1676, end=1773, start_precision='exact', end_precision='exact', source=EB2 + ';' + BLS, drop_phases=True)
    note(TMR, 1, EB2 + ';' + BLS, TM1[0] + 'to 1773, when the troops of the Nawab of Arcot and the Company took Thanjavur and deposed Thuljaji (S168 D3 a). The Court of Directors restored him in 1776 on condition of housing a Company subsidiary garrison, the treaty of 10 April 1787 made the kingdom pay for the Company\'s protection, and the treaty of 25 October 1799 ceded the administration: no real recovery after 1773 (R7 a). Nominal start: 1674 (Venkoji\'s capture of Thanjavur for Bijapur). Nominal end: 1799 (the cession of the administration; the house became extinct in 1855). ' + MRT_T[0],
         TM1[1] + '至1773年阿尔果德纳瓦布与公司之军攻取坦贾武尔、废图尔贾吉止（S168 D3 a）。1776年董事会以其接纳公司附属驻军为条件复其位，1787年4月10日条约使王国为公司之保护付费，1799年10月25日条约让渡行政：1773年后无真正恢复（R7 a）。名义起始：1674年（文科吉为比贾布尔攻取坦贾武尔）。名义终止：1799年（让渡行政；家族1855年绝嗣）。' + MRT_T[1], sp='exact', ep='exact')
else:
    d.set_span(TMR, 1, start=1676, start_precision='exact', source=EB2 + ';' + BLS, drop_phases=True)
    d.add_gap(TMR, last_year=1773, resume_year=1776, source=EB2, reason_en='the Nawab\'s and the Company\'s occupation of Thanjavur (1773–1776) (S168 D3 b)')
    note(TMR, 1, EB2 + ';' + BLS, TM1[0] + 'to 1773, when the troops of the Nawab of Arcot and the Company took Thanjavur and deposed Thuljaji. Nominal start: 1674 (Venkoji\'s capture of Thanjavur for Bijapur). ' + MRT_T[0],
         TM1[1] + '至1773年阿尔果德纳瓦布与公司之军攻取坦贾武尔、废图尔贾吉止。名义起始：1674年（文科吉为比贾布尔攻取坦贾武尔）。' + MRT_T[1], cert='disputed', sp='exact', ep='exact')
    note(TMR, 2, EB2 + ';' + BLS, 'After a gap (1773–1776: the Nawab\'s and the Company\'s occupation), the Court of Directors restored Thuljaji (1776), the restoration of the house\'s own king read as a recovery (S168 D3 b), through the treaty of 10 April 1787, Amar Singh\'s rule and Serfoji II\'s confirmation (1798), to the treaty of 25 October 1799, by which Serfoji II ceded the civil and military administration to the Company (I2). Nominal end: 1855 (the house extinct; lapse).',
         '经中断（1773—1776年：纳瓦布与公司之占领）后，董事会复立图尔贾吉（1776年），视为本家族国王之复位（S168 D3 b），经1787年4月10日条约、阿马尔·辛格之治及塞尔福吉二世获确认（1798年），至1799年10月25日塞尔福吉二世将民政与军事让予公司止（I2）。名义终止：1855年（家族绝嗣；依失权原则并入）。', cert='disputed', tag=False, sp='exact', ep='exact')
# --- Carnatic
CT = TIER('A', 'the Persian chronicles of the nawabs and the Madras and French records of the Carnatic Wars.', '诸纳瓦布之波斯语编年史及卡纳蒂克战争之马德拉斯与法国记录。')
d.set_span(CAR, 1, end=CAR_E, end_precision='exact', source=EB2 + ';' + BLS)
CAR1 = ('the nawabdom of the Carnatic (Arcot), counted from 1710, when Saadatullah Khan I, the Mughal governor, moved his court from Gingee to Arcot and established his independence (EB 1911: the nawab Saadet-allah of Arcot (1710–1732) established his independence), the nizams of Hyderabad confirming the nawabs as a formality (investiture), through Dost Ali\'s conquest of Madurai (1736), the Maratha invasion and Damalcherry (1740), the murder of the last Navayat heir and the Nizam\'s appointment of Anwaruddin Khan (1744; the house of a new nawab installed by the overlord of the province: a phase, Ph2 b, not a new polity, v1.11), the Carnatic Wars between Chanda Sahib with the French and Muhammad Ali Khan Wallajah with the Company, the Treaty of Paris (1763) and the emperor\'s recognition of Muhammad Ali (1765), and the conquests of Thanjavur (1773) and Ramnad (1772) with Company troops, ',
        '卡纳蒂克（阿尔果德）纳瓦布国，自1710年起计：时莫卧儿总督萨阿达图拉汗一世自金吉迁廷阿尔果德并确立其独立（《大英百科全书》1911年版：阿尔果德纳瓦布萨阿达图拉（1710—1732年）确立其独立），海得拉巴尼扎姆之确认仅为形式（册封）；经多斯特·阿里征服马杜赖（1736年），马拉塔入侵与达马尔切里之战（1740年），纳瓦亚特末代继承人被杀及尼扎姆任命安瓦鲁丁汗（1744年；本省宗主所立之新纳瓦布家族：依v1.11为阶段（Ph2 b），非新政权），钱达·萨希布与法国人同穆罕默德·阿里汗·瓦拉贾与公司间之卡纳蒂克战争，《巴黎条约》（1763年）及皇帝承认穆罕默德·阿里（1765年），以公司军队征服坦贾武尔（1773年）与拉姆纳德（1772年），')
if A4:
    note(CAR, 1, EB2 + ';' + BLS, CAR1[0] + 'to Sir Archibald Campbell\'s treaty of 24 February 1787 (S168 D4 a), by which the Nawab paid nine lakhs of pagodas a year for the Company\'s defence of his territories and the Company conducted the negotiations touching the Carnatic, communicating them to him (R7 a: I2 T1). Nominal end: 1855 (the nawabship ended by the Company on the death of the last nawab; the country transferred by the treaty of 31 July 1801). ' + CT[0],
         CAR1[1] + '至1787年2月24日阿奇博尔德·坎贝尔爵士之条约止（S168 D4 a）：纳瓦布每年付九拉克帕戈达以由公司防卫其领土，凡涉卡纳蒂克之交涉由公司进行而告知之（R7 a：I2 T1）。名义终止：1855年（末代纳瓦布卒后公司废纳瓦布位；1801年7月31日条约移交其地）。' + CT[1], cert='disputed', sp='exact', ep='exact')
else:
    note(CAR, 1, EB2 + ';' + BLS, CAR1[0] + 'through Campbell\'s treaty of 24 February 1787 (the Company\'s defence of the Carnatic for nine lakhs of pagodas, read as an alliance), to Lord Cornwallis\'s treaty of 12 July 1792 (S168 D4 b), which gave the Company the management of the country in time of war (R7 a). Nominal end: 1855 (the nawabship ended by the Company on the death of the last nawab; the country transferred by the treaty of 31 July 1801). ' + CT[0],
         CAR1[1] + '经1787年2月24日坎贝尔之条约（公司以九拉克帕戈达防卫卡纳蒂克，视为同盟），至1792年7月12日康沃利斯勋爵之条约止（S168 D4 b）：该约予公司战时管理其地之权（R7 a）。名义终止：1855年（末代纳瓦布卒后公司废纳瓦布位；1801年7月31日条约移交其地）。' + CT[1], cert='disputed', sp='exact', ep='exact')

# ------------------------------------------------------------------ 3. adds
ADDS = {}
def ADD(key, en, zh, cc, src, wiki, qid, founder, spans, phases, tier='A', reason='added'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=spans, phases=phases, ratings={}, source=src, reason_en='S3-G04-B14a (S168): ' + reason)
    ADDS[key] = pid
    return pid
def SP(s, e, src, en, zh, cert='probable', sp='', ep='', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
# --- Coorg (C149)
CGT = TIER('A', 'the move of the capital to Mercara by Muddu Raja (1681; EB 1911) and the Mysore records of the wars of Chikka Devaraja\'s reign, inside the first half of the span; the royal genealogy Rajendraname (1808) is late.', '穆杜·拉贾迁都默卡拉（1681年；《大英百科全书》1911年版）及奇卡·德瓦拉贾时期战事之迈索尔记录，均在存续期前半；王室谱系《拉金德拉纳梅》（1808年）晚出。')
COO = ADD('COO', 'Kingdom of Coorg', '库尔格王国', 'IND', EB2, 'Kingdom of Coorg', 'Q19892830', ('Vira Raja (Haleri dynasty)', '维拉·拉贾（哈莱里王朝）'),
          [SP(1600, 1780, EB2,
              'the kingdom of the Haleri rajas of Coorg (Kodagu), counted from c. 1600, when a prince of the Ikkeri (Keladi) family, settled at Haleri, brought the Kodava chiefs under his rule (EB 1911; enwiki: from the early 17th century, after the Rajendraname of 1808 as read by Lewis Rice), through Muddu Raja\'s move of the capital to Mercara (1681), Dodda Virappa\'s defeat of Chikka Devaraja\'s army at Palupare and the long border war with Mysore, the disputed succession of 1770, when Hyder Ali placed Linga Raja on the throne on his ceding territory and paying tribute (EB 1911; the backing of a prince of the house read as investiture), to 1780, when Hyder interned Linga Raja\'s sons and installed a Brahman governor with a Muslim garrison at Mercara (EB 1911). '
              + CGT[0],
              '库尔格（科达古）哈莱里诸罗阇之王国，自约1600年起计：时定居哈莱里之伊克里（凯拉迪）家族一王子统辖科达瓦诸首领（《大英百科全书》1911年版；英文维基：17世纪初起，据刘易斯·赖斯所读1808年之《拉金德拉纳梅》），经穆杜·拉贾迁都默卡拉（1681年），多达·维拉帕于帕卢帕雷败奇卡·德瓦拉贾之军及与迈索尔之长期边境战争，1770年继承之争——海德尔·阿里以林伽·拉贾割地纳贡为条件立之（《大英百科全书》1911年版；扶持本家族王子视为册封），至1780年海德尔拘禁林伽·拉贾诸子并于默卡拉设婆罗门总督与穆斯林驻军止（《大英百科全书》1911年版）。'
              + CGT[1], cert='disputed', sp='circa', ep='exact'),
           SP(1788, 1790, EB2,
              'After a gap (1780–1788: Mysore rule; risings of 1782 and 1785 put down by Tipu Sultan), Vira Rajendra (Dodda Vira Rajendra) escaped from captivity at Periyapatna with his brothers, placed himself at the head of a Coorg rising and drove the forces of Tipu out of the country (1788; EB 1911), to the treaty with the Company of 26 October 1790, by which Coorg came under British protection (enwiki; R7 a). Nominal end: 1834 (the Coorg War and annexation).',
              '经中断（1780—1788年：迈索尔统治；1782年与1785年之起事为提普苏丹镇压）后，维拉·拉金德拉（多达·维拉·拉金德拉）偕诸弟自佩里亚帕特纳之囚中出逃，领导库尔格起事并将提普之军逐出国境（1788年；《大英百科全书》1911年版），至1790年10月26日与公司订约、库尔格受英国保护止（英文维基；R7 a）。名义终止：1834年（库尔格战争与吞并）。',
              cert='probable', sp='exact', ep='exact', tag=False)],
          [P(1600, 1687, 'Haleri rajas to Muddu Raja I', '哈莱里诸罗阇至穆杜·拉贾一世', 'From the Haleri prince\'s conquest of Coorg (c. 1600): the subjection of the Kodava chiefs, the fall of the Changalvas of Piriyapatna to Mysore (1644) and the move to Mercara (1681), until the death of Muddu Raja I (1687).',
             '自哈莱里王子征服库尔格（约1600年）起：科达瓦诸首领之臣服，皮里亚帕特纳之昌加尔瓦为迈索尔所灭（1644年）及迁都默卡拉（1681年），至穆杜·拉贾一世卒（1687年）止。'),
           P(1687, 1736, 'Reign of Dodda Virappa', '多达·维拉帕时期', 'From the accession of Dodda Virappa (1687): the ambush of the Mysore army at Palupare and two decades of border war with Mysore, ending in a sharing of the revenue of Yelusavira, until his death (1736).',
             '自多达·维拉帕即位（1687年）起：于帕卢帕雷伏击迈索尔军及与迈索尔二十年之边境战争，以分享叶卢萨维拉税收告终，至其卒（1736年）止。'),
           P(1736, 1780, 'Chikka Virappa to Linga Raja I', '奇卡·维拉帕至林伽·拉贾一世', 'From the accession of Chikka Virappa (1736): Hyder Ali\'s pressure on the Mysore border, the disputed succession of 1770 and Linga Raja\'s rule as Hyder\'s nominee and tributary, until Hyder\'s annexation (1780).',
             '自奇卡·维拉帕即位（1736年）起：海德尔·阿里对迈索尔边境之压力，1770年继承之争及林伽·拉贾以海德尔所立者与纳贡者身份统治，至海德尔吞并（1780年）止。'),
           P(1788, 1790, 'Vira Rajendra\'s rising', '维拉·拉金德拉起事', 'Short phase: the span after the gap (Ph2 c). From Vira Rajendra\'s escape and the expulsion of Tipu\'s garrisons (1788) until the treaty with the Company (1790).',
             '短阶段：中断后之存续期（Ph2 c）。自维拉·拉金德拉出逃并逐出提普驻军（1788年）起，至与公司订约（1790年）止。')],
          reason='added (S151 C149)')
# --- Chitradurga (C155)
CHT = TIER('A', 'the Kannada inscriptions of the Chitradurga nayakas (Epigraphia Carnatica, known through Barry Lewis\'s survey cited by enwiki) and the Mughal and Maratha records of the Battle of Dodderi (1695).', '奇特拉杜尔加纳亚卡之卡纳达语铭文（《卡纳塔克铭文集》，经英文维基所引巴里·刘易斯之调查得知）及多德里之战（1695年）之莫卧儿与马拉塔记录。')
CHI = ADD('CHI', 'Nayakas of Chitradurga', '奇特拉杜尔加纳亚卡', 'IND', W, 'Nayakas of Chitradurga', 'Q609288', ('Obanna Nayaka (Madakari Nayaka I)', '奥班纳·纳亚卡（马达卡里·纳亚卡一世）'),
          [SP(1588, 1779, W,
              'the Nayaka principality of Chitradurga, counted from 1588, when Timmanna Nayaka, a Vijayanagara governor of the Davangere and Chitradurga country, died in the custody of the Vijayanagara authorities and his son Obanna Nayaka (Madakari Nayaka I) ruled the fort on his own (a palegar holding lesser palegars: R3 a, F3), through Kasturi Rangappa I\'s conquests from neighbouring chiefs in the wars with Bijapur, Madakari Nayaka II\'s victory near the fort (1671), the murders of 1675–1676, Bharamappa Nayaka\'s alliance with the Marathas at Dodderi (1695) against the Mughals, tribute in turn to the Mughal subahdar of Sira, the Marathas and Mysore, to Hyder Ali\'s capture of Chitradurga after the siege of 1779 and the death of Madakari Nayaka V in captivity. Nominal start: c. 1500 (the first Nayaka chiefs as Vijayanagara governors). '
              + CHT[0],
              '奇特拉杜尔加之纳亚卡公国，自1588年起计：时毗奢耶那伽罗之达瓦纳格雷与奇特拉杜尔加总督蒂曼纳·纳亚卡死于毗奢耶那伽罗当局羁押中，其子奥班纳·纳亚卡（马达卡里·纳亚卡一世）自领该堡（统辖较小波利加尔之波利加尔：R3 a，F3）；经卡斯图里·兰加帕一世于对比贾布尔诸战中自邻近首领处夺地，马达卡里·纳亚卡二世于堡附近之胜（1671年），1675—1676年之谋杀，巴拉马帕·纳亚卡于多德里联合马拉塔抗莫卧儿（1695年），先后向锡拉之莫卧儿总督、马拉塔与迈索尔纳贡，至海德尔·阿里于1779年围攻后取奇特拉杜尔加、马达卡里·纳亚卡五世死于囚中止。名义起始：约1500年（最初之纳亚卡首领为毗奢耶那伽罗总督）。'
              + CHT[1], cert='disputed', sp='exact', ep='exact')],
          [P(1588, 1689, 'Obanna Nayaka to Donne Rangappa', '奥班纳·纳亚卡至唐内·兰加帕', 'From the accession of Obanna Nayaka (1588): the expansion under Kasturi Rangappa I and Madakari Nayaka II against Bijapur and the neighbouring chiefs, and the murders and short reigns of 1674–1689, until the accession of Bharamappa Nayaka (1689).',
             '自奥班纳·纳亚卡即位（1588年）起：卡斯图里·兰加帕一世与马达卡里·纳亚卡二世对比贾布尔与邻近首领之扩张，及1674—1689年之谋杀与短促诸朝，至巴拉马帕·纳亚卡即位（1689年）止。'),
           P(1689, 1721, 'Reign of Bharamappa Nayaka', '巴拉马帕·纳亚卡时期', 'From the accession of Bharamappa Nayaka (1689): the alliance with the Marathas at Dodderi (1695), resistance to the Mughal incursions, temples and irrigation works, until his death (1721).',
             '自巴拉马帕·纳亚卡即位（1689年）起：于多德里与马拉塔结盟（1695年），抵御莫卧儿入侵，营建神庙与水利，至其卒（1721年）止。'),
           P(1721, 1779, 'Madakari Nayaka IV to V', '马达卡里·纳亚卡四世至五世', 'From the accession of Madakari Nayaka IV (1721): the wars with Davangere and Mysore, the Maratha-backed Kasturi Rangappa II, the interregnum after 1754 and Madakari Nayaka V\'s shifts between Hyder Ali and the Marathas, until the fall of the fort (1779).',
             '自马达卡里·纳亚卡四世即位（1721年）起：与达瓦纳格雷及迈索尔之战，马拉塔扶持之卡斯图里·兰加帕二世，1754年后之空位，马达卡里·纳亚卡五世于海德尔·阿里与马拉塔间之反复，至城堡陷落（1779年）止。')],
          reason='added (S151 C155)')
# --- Ramnad (C157)
RMT = TIER('A', 'the annual letters of the Jesuit Madurai Mission, which name Kilavan Sethupathi (the execution of John de Britto at Oriyur, 1693), and the Dutch records of the pearl fishery.', '耶稣会马杜赖传教团之年度书信（记基拉万·塞图帕蒂之名：1693年于奥里尤尔处决约翰·德·布里托）及荷兰之采珠业记录。')
RAM1 = ('through Kilavan\'s move of the seat from Pogalur to Ramanathapuram and his creation of the Nalkottai palayam (later Sivaganga), the succession wars after 1710, the secession of Sivaganga with two-fifths of the kingdom (1730), the wars with Thanjavur and the Carnatic Wars, ',
        '经基拉万自波加卢尔迁驻拉马纳塔普拉姆并设纳尔科泰帕拉亚姆（后之锡瓦甘加），1710年后之继承战争，锡瓦甘加携五分之二国土分立（1730年），与坦贾武尔之战及卡纳蒂克战争，')
if A5:
    RS_EN = 'the Maravar kingdom of Ramnad under the Sethupathis, counted from 1702 (S168 D5 a), when Raghunatha Kilavan Sethupathi defeated the army of Rani Mangammal of Madurai and threw off the Nayaks\' suzerainty (enwiki: full independence in 1702), ' + RAM1[0]
    RS_ZH = '塞图帕蒂治下拉姆纳德之马拉瓦尔王国，自1702年起计（S168 D5 a）：时罗古纳塔·基拉万·塞图帕蒂败马杜赖曼伽玛尔王后之军，摆脱纳亚克之宗主（英文维基：1702年完全独立），' + RAM1[1]
    RS_NOM = ('Nominal start: 1605 (Sadaikka Thevar installed as Sethupathi by the Madurai Nayak). ', '名义起始：1605年（马杜赖纳亚克立萨代卡·特瓦尔为塞图帕蒂）。')
else:
    RS_EN = 'the Maravar kingdom of Ramnad under the Sethupathis, counted from 1678 (S168 D5 b), the accession of Raghunatha Kilavan Sethupathi, who crowned himself king as the power of Madurai declined (the first of the "independent kings" in the enwiki list), through his victory over Rani Mangammal\'s army (1702), ' + RAM1[0]
    RS_ZH = '塞图帕蒂治下拉姆纳德之马拉瓦尔王国，自1678年起计（S168 D5 b）：罗古纳塔·基拉万·塞图帕蒂即位，乘马杜赖势衰自行加冕（英文维基王表之首位“独立国王”），经其败曼伽玛尔王后之军（1702年），' + RAM1[1]
    RS_NOM = ('Nominal start: 1605 (Sadaikka Thevar installed as Sethupathi by the Madurai Nayak). ', '名义起始：1605年（马杜赖纳亚克立萨代卡·特瓦尔为塞图帕蒂）。')
if A6:
    RSP = [SP(RAM_S, 1772, W, RS_EN + 'to 1772, when the troops of the Nawab of Arcot and the Company took Ramnad and carried off the young Muthuramalinga Sethupathi (S168 D6 a); the Nawab restored him in 1781 and the Company deposed him in 1795: no real recovery after 1772. ' + RS_NOM[0] + 'Nominal end: 1795 (deposed by the Company; a zamindari from 1803). ' + RMT[0],
              RS_ZH + '至1772年阿尔果德纳瓦布与公司之军攻取拉姆纳德、掳年幼之穆图拉马林伽·塞图帕蒂止（S168 D6 a）；1781年纳瓦布复其位，1795年公司废之：1772年后无真正恢复。' + RS_NOM[1] + '名义终止：1795年（为公司所废；1803年起为柴明达尔领地）。' + RMT[1],
              cert='disputed', sp='exact', ep='exact')]
else:
    RSP = [SP(RAM_S, 1772, W, RS_EN + 'to 1772, when the troops of the Nawab of Arcot and the Company took Ramnad and carried off the young Muthuramalinga Sethupathi. ' + RS_NOM[0] + RMT[0],
              RS_ZH + '至1772年阿尔果德纳瓦布与公司之军攻取拉姆纳德、掳年幼之穆图拉马林伽·塞图帕蒂止。' + RS_NOM[1] + RMT[1], cert='disputed', sp='exact', ep='exact'),
           SP(1781, 1795, W, 'After a gap (1772–1781: the Nawab\'s occupation), Muthuramalinga Sethupathi was restored (1781), read as the house\'s recovery (S168 D6 b), to 1795, when the Company deposed him after an heir dispute and took the country (a zamindari by the sanad of 1803).',
              '经中断（1772—1781年：纳瓦布占领）后，穆图拉马林伽·塞图帕蒂复位（1781年），视为家族之恢复（S168 D6 b），至1795年公司因继承纠纷废之并接管其地止（1803年依敕令为柴明达尔领地）。', cert='disputed', sp='exact', ep='exact', tag=False)]
RPH = [P(RAM_S, 1730, 'Kilavan Sethupathi and his successors' if A5 else 'Reign of Kilavan Sethupathi to 1730', '基拉万·塞图帕蒂及其继承者' if A5 else '基拉万·塞图帕蒂至1730年',
         ('From Kilavan\'s defeat of Madurai (1702)' if A5 else 'From the accession of Kilavan Sethupathi (1678)') + ': the Marava country at its widest, Kilavan\'s capital at Ramanathapuram and the succession wars after 1710, until the secession of Sivaganga (1730).',
         ('自基拉万败马杜赖（1702年）起' if A5 else '自基拉万·塞图帕蒂即位（1678年）起') + '：马拉瓦地区疆域最广，基拉万之都拉马纳塔普拉姆及1710年后之继承战争，至锡瓦甘加分立（1730年）止。'),
       P(1730, 1772, 'After the partition of Ramnad', '拉姆纳德分立以后', 'From the secession of Sivaganga (1730): the reduced kingdom, wars with Thanjavur and the Carnatic Wars, until the Nawab\'s and the Company\'s capture of Ramnad (1772).',
         '自锡瓦甘加分立（1730年）起：疆域缩小之王国，与坦贾武尔之战及卡纳蒂克战争，至纳瓦布与公司攻取拉姆纳德（1772年）止。')]
if not A6:
    RPH.append(P(1781, 1795, 'Restored Sethupathi', '复位之塞图帕蒂', 'From the restoration of Muthuramalinga Sethupathi (1781): rule under the Nawab and the Company, until his deposition (1795).',
                 '自穆图拉马林伽·塞图帕蒂复位（1781年）起：处纳瓦布与公司之下，至其被废（1795年）止。'))
RAM = ADD('RAM', 'Kingdom of Ramnad', '拉姆纳德王国', 'IND', W, 'Kingdom of Ramnad', 'Q7289758', ('Raghunatha Kilavan Sethupathi', '罗古纳塔·基拉万·塞图帕蒂'), RSP, RPH,
          reason='added (S151 C157)')
ADD_IDS = [COO, CHI, RAM]
BATCH = LEGACY + ADD_IDS

# ------------------------------------------------------------------ 4. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
T_STD = g('C', 'Standard Deccan arms: cavalry, matchlocks and hill forts.', '德干通行之兵器：骑兵、火绳枪与山堡。')
AGR = g('C', 'Agrarian revenue under tribute and war levies.', '纳贡与战争征敛下之农业税收。')
KG = g('C', 'Nayaka rule through palegars and ministers.', '依靠波利加尔与大臣之纳亚卡统治。')
SC = g('C', 'Ordinary for the time: caste strata, recurrent famine.', '同时代一般水平：种姓分层，时有饥荒。')
DEN = ('Population: estimate from an assumed density of {d}/km² over the stored area (order of magnitude; disputed).', '人口：按所存面积与每平方公里{d}人之假定密度估计（数量级；有争议）。')
def J(a, y, nen, nzh, p, dens=40):
    return (a, y, 'derived', EBS, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived from EB 1911 district areas; order of magnitude). ' + DEN[0].format(d=dens),
            '面积：' + nzh + '（据《大英百科全书》1911年版之县面积推算；数量级）。' + DEN[1].format(d=dens))
def JC(a, y, snap, p, dens=40):
    return (a, y, 'gis', 'cliopatria', 'probable', p, y, 'estimate', W, 'disputed', f'Cliopatria (gis): its snapshot of {snap} (the largest in the phase). ' + DEN[0].format(d=dens),
            f'Cliopatria（gis）：其{snap}之快照（本阶段最大）。' + DEN[1].format(d=dens))
def JZ(a, y, p, dens=25):
    return (a, y, 'published', 'zhwiki', 'disputed', p, y, 'estimate', W, 'disputed', 'Area: 205,000 km² in 1779 (zhwiki; no independent figure read; Cliopatria keeps the pre-Hyder shape, 91,000 km²). ' + DEN[0].format(d=dens),
            '面积：1779年205,000平方公里（中文维基；未读到独立数据；Cliopatria沿用海德尔以前之形状，91,000平方公里）。' + DEN[1].format(d=dens))
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)
# --- Keladi
KS = []
if not NY:
    KS.append(X3(1499, 1565, 'Chaudappa and Sadashiva Nayaka', '乔达帕与萨达湿婆·纳亚卡', 'From Chaudappa Nayaka\'s rise (1499): Keladi and Ikkeri under Vijayanagara, Sadashiva\'s service at Kalyani and his rule over the coastal provinces, until Talikota (1565).',
                 '自乔达帕·纳亚卡兴起（1499年）起：毗奢耶那伽罗下之凯拉迪与伊克里，萨达湿婆效力卡利亚尼并统治沿海诸省，至塔利科塔（1565年）止。',
                 J(16, 1540, 'Keladi, Ikkeri and the coastal provinces', '凯拉迪、伊克里与沿海诸省', 0.56, 35),
                 CC(AGR, g('C', 'Served Vijayanagara at Kalyani.', '效力毗奢耶那伽罗于卡利亚尼。'), ORD, T_STD, KG, SC)))
KS += [
    X3(1565, 1645, 'Dodda Sankanna to Virabhadra', '多达·桑坎纳至毗罗跋陀罗', ('From Talikota (1565)' if NY else 'From Talikota (1565)') + ': wars with Bijapur, Hiriya Venkatappa\'s victories over the Portuguese (1618–1619) and refusal of tribute, the move to Bidanur (c. 1640), until the accession of Shivappa Nayaka (1645).',
       '自塔利科塔（1565年）起：与比贾布尔之战，希里亚·文卡塔帕胜葡萄牙人（1618—1619年）并拒纳贡，迁都比达努尔（约1640年），至湿婆帕·纳亚卡即位（1645年）止。',
       J(28, 1620, 'the Malnad and the Kanara coast from Ikkeri', '以伊克里为中心之马尔纳德与卡纳拉海岸', 0.98, 35),
       CC(g('B', 'Pepper and rice trade with the Portuguese on Keladi\'s terms.', '按凯拉迪条件与葡萄牙人进行胡椒与稻米贸易。'), g('B', 'Beat the Portuguese (1618–1619) and Bijapur at Hanagal.', '败葡萄牙人（1618—1619年）并于哈纳加尔败比贾布尔。'), ORD, T_STD, KG, SC)),
    X3(1645, 1672, 'Shivappa Nayaka to Somashekara I', '湿婆帕·纳亚卡至苏摩塞卡罗一世', 'From the accession of Shivappa Nayaka (1645): conquests from Bijapur, Mysore and the Portuguese forts of Kanara, his revenue settlement (shist), until the accession of Rani Chennamma (1672).',
       '自湿婆帕·纳亚卡即位（1645年）起：自比贾布尔、迈索尔及卡纳拉之葡萄牙诸堡夺地，其田赋定额（希斯特），至钦纳玛王后即位（1672年）止。',
       J(38, 1660, 'Keladi at its widest under Shivappa Nayaka', '湿婆帕·纳亚卡时疆域最广之凯拉迪', 1.33, 35),
       CC(g('B', 'Shivappa\'s revenue settlement, praised by later British officials.', '湿婆帕之田赋定额，为后世英国官员称道。'), g('B', 'Took all the Portuguese forts of the Kanara coast.', '尽取卡纳拉海岸之葡萄牙诸堡。'), ORD, T_STD, g('B', 'An able administration with a new tax system.', '干练之行政与新税制。'), SC)),
    X3(1672, 1714, 'Chennamma and Basavappa', '钦纳玛与巴萨瓦帕', 'From the accession of Rani Chennamma (1672): the defence against rival claimants, the shelter given to Rajaram (1689) against the Mughals, Basavappa Nayaka\'s Sivatattva Ratnakara, until the accession of Somashekara II (1714).',
       '自钦纳玛王后即位（1672年）起：抵御诸觊觎者，庇护罗阇拉姆（1689年）以抗莫卧儿，巴萨瓦帕·纳亚卡之《湿婆真宝藏》，至苏摩塞卡罗二世即位（1714年）止。',
       J(35, 1700, 'the Bidanur kingdom', '比达努尔王国', 1.22, 35),
       CC(AGR, g('C', 'Held off the Mughals while sheltering Rajaram.', '庇护罗阇拉姆时抵住莫卧儿。'), g('B', 'Basavappa\'s Sanskrit encyclopaedia, the Sivatattva Ratnakara.', '巴萨瓦帕之梵语百科《湿婆真宝藏》。'), T_STD, KG, SC)),
    X3(1714, 1763, 'Somashekara II to Virammaji', '苏摩塞卡罗二世至维拉玛吉', 'From the accession of Somashekara II (1714): wars with Chitradurga and the Marathas, the pepper trade of Bidanur, court factions under Virammaji\'s regency, until Hyder Ali took Bidanur (1763).',
       '自苏摩塞卡罗二世即位（1714年）起：与奇特拉杜尔加及马拉塔之战，比达努尔之胡椒贸易，维拉玛吉摄政时之宫廷派系，至海德尔·阿里取比达努尔（1763年）止。',
       J(32, 1740, 'Bidanur under Maratha and Mysore pressure', '马拉塔与迈索尔压力下之比达努尔', 1.12, 35),
       CC(g('B', 'The pepper trade of Bidanur with European companies.', '比达努尔与欧洲公司之胡椒贸易。'), g('D', 'Lost Bidanur to Hyder Ali (1763).', '比达努尔失于海德尔·阿里（1763年）。'), ORD, T_STD, g('D', 'Court factions weakened the central authority.', '宫廷派系削弱中央权威。'), SC))]
SPEC[KEL] = KS
# --- Gingee
GS = []
if not NY:
    GS.append(X3(1509, 1565, 'Tubaki Krishnappa and his successors', '杜巴基·克里希纳帕及其继承者', 'From the appointment of Tubaki Krishnappa Nayaka (1509): the fortress of Gingee built under Vijayanagara, until Talikota (1565).',
                 '自杜巴基·克里希纳帕·纳亚卡受任（1509年）起：毗奢耶那伽罗下所筑之金吉要塞，至塔利科塔（1565年）止。',
                 J(17, 1540, 'Gingee with South Arcot', '金吉兼南阿尔果德', 0.77, 45), CC(AGR, ORD, g('B', 'The fortifications and temples of Gingee.', '金吉之城防与神庙。'), T_STD, KG, SC)))
GS += [
    X3(1565, 1616, 'Gingee after Talikota', '塔利科塔后之金吉', 'From Talikota (1565): wars with the Aravidu emperors and with Thanjavur, the Muslim captivity and release of Krishnappa Nayaka, until the battle of Toppur (1616).',
       '自塔利科塔（1565年）起：与阿拉维杜诸帝及坦贾武尔之战，克里希纳帕·纳亚卡为穆斯林所俘及获释，至托普尔之战（1616年）止。',
       J(18, 1590, 'Gingee with South Arcot and part of Chingleput', '金吉兼南阿尔果德及钦格尔普特之一部', 0.83, 45),
       CC(g('B', 'Coromandel trade through the Achyutappa family of merchants.', '经阿遮多帕商人家族之科罗曼德尔贸易。'), g('C', 'Wars with the emperor and Thanjavur.', '与皇帝及坦贾武尔之战。'), ORD, T_STD, KG, SC)),
    X3(1616, 1649, 'From Toppur to the fall of Gingee', '自托普尔至金吉陷落', 'From the battle of Toppur (1616): the poligar factions of Gingee and Chingleput, the revenue farmers who dealt with the Dutch Company, until the Bijapur army took Gingee (1649).',
       '自托普尔之战（1616年）起：金吉与钦格尔普特之波利加尔派系，与荷兰公司往来之包税人，至比贾布尔军取金吉（1649年）止。',
       J(15, 1630, 'Gingee after Toppur', '托普尔后之金吉', 0.68, 45),
       CC(g('B', 'Rice and cloth for the Dutch Company.', '为荷兰公司供应稻米与布匹。'), g('D', 'Defeated at Toppur; Gingee lost to Bijapur (1649).', '败于托普尔；金吉失于比贾布尔（1649年）。'), ORD, T_STD, g('D', 'Factional wars among the poligars of Gingee.', '金吉诸波利加尔之派系战争。'), SC))]
SPEC[GIN] = GS
# --- Madurai
MS = []
if not NY:
    MS.append(X3(1529, 1565, 'Viswanatha and Krishnappa I', '维什瓦纳特与克里希纳帕一世', 'From Viswanatha Nayaka\'s arrival as governor (1529): the palayam system and the subjection of the southern chiefs under Vijayanagara, until Talikota (1565).',
                 '自维什瓦纳特·纳亚卡以总督身份到任（1529年）起：毗奢耶那伽罗下之帕拉亚姆制与南方诸首领之臣服，至塔利科塔（1565年）止。',
                 JC(47.7, 1550, '1534–1571', 1.9, 40), CC(AGR, g('C', 'Subdued the southern chiefs for the emperor.', '为皇帝平定南方诸首领。'), ORD, T_STD, KG, SC)))
MS += [
    X3(1565, 1623, 'Krishnappa I to Muttu Virappa I', '克里希纳帕一世至穆图·毗罗帕一世', 'From Talikota (1565): Krishnappa I\'s expedition to Kandy, the Pandya claimants put down by Virappa, Muttu Virappa I\'s refusal of tribute and the battle of Toppur (1616), until the accession of Tirumala Nayaka (1623).',
       '自塔利科塔（1565年）起：克里希纳帕一世远征康提，毗罗帕镇压潘地亚之觊觎者，穆图·毗罗帕一世拒纳贡及托普尔之战（1616年），至提卢摩罗·纳亚卡即位（1623年）止。',
       JC(48.15, 1600, '1572–1712', 1.93, 40),
       CC(g('B', 'Pearl fishery and Coromandel trade.', '采珠业与科罗曼德尔贸易。'), g('B', 'Won at Toppur (1616) and campaigned in Ceylon.', '胜于托普尔（1616年）并出征锡兰。'), ORD, T_STD, KG, SC)),
    X3(1623, 1659, 'Reign of Tirumala Nayaka', '提卢摩罗·纳亚卡时期', 'From the accession of Tirumala Nayaka (1623): the capital back at Madurai (1635), his buildings, the wars with Mysore and the repudiation of Vijayanagara\'s allegiance, the Bijapur invasions and tribute, until his death (1659).',
       '自提卢摩罗·纳亚卡即位（1623年）起：迁回马杜赖（1635年），其营建，与迈索尔之战及否认对毗奢耶那伽罗之效忠，比贾布尔入侵与纳贡，至其卒（1659年）止。',
       JC(48.2, 1640, '1572–1712', 1.95, 40),
       CC(g('B', 'Coromandel trade; revenues for great works.', '科罗曼德尔贸易；足供大型营建之税收。'), g('C', 'Beat Mysore but paid Bijapur tribute.', '败迈索尔，然向比贾布尔纳贡。'), g('A', 'Tirumala Nayak Mahal and the Meenakshi temple works.', '提卢摩罗·纳亚克宫与米纳克希神庙营建。'), T_STD, g('B', 'The palayam system gave stable provincial rule.', '帕拉亚姆制带来稳定之地方统治。'), SC)),
    X3(1659, 1682, 'Reign of Chokkanatha Nayaka', '乔卡那陀·纳亚卡时期', 'From the death of Tirumala (1659): Muttu Alakadri\'s short reign, Chokkanatha\'s mutinous ministers, the capture of Thanjavur (1673) and its loss to the Marathas, the Mysore wars, until his death (1682).',
       '自提卢摩罗卒（1659年）起：穆图·阿拉卡德里之短促统治，乔卡那陀之叛臣，攻取坦贾武尔（1673年）及其失于马拉塔，与迈索尔之战，至其卒（1682年）止。',
       JC(48.1, 1670, '1572–1712', 1.92, 40),
       CC(AGR, g('C', 'Took Thanjavur but lost it to the Marathas.', '取坦贾武尔然失于马拉塔。'), ORD, T_STD, g('D', 'Ministerial mutinies and lost provinces.', '大臣叛乱与失地。'), SC)),
    X3(1682, 1736, 'Muttu Virappa III to Meenakshi', '穆图·毗罗帕三世至米纳克希', 'From the accession of Muttu Virappa III (1682): border recoveries, Rani Mangammal\'s regency and tribute to the Mughals (1689–1704), Vijaya Ranga Chokkanatha\'s rule through ministers, until Chanda Sahib\'s conquest (1736).',
       '自穆图·毗罗帕三世即位（1682年）起：收复边地，曼伽玛尔王后摄政并向莫卧儿纳贡（1689—1704年），毗阇耶·朗伽·乔卡那陀假手大臣之治，至钱达·萨希布征服（1736年）止。',
       JC(48.19, 1720, '1713–1733', 1.96, 40),
       CC(AGR, g('D', 'Lost Ramnad (1702) and fell to Chanda Sahib (1736).', '失拉姆纳德（1702年）并亡于钱达·萨希布（1736年）。'), g('B', 'Mangammal\'s roads, choultries and temple grants.', '曼伽玛尔之道路、驿舍与神庙赐地。'), T_STD, g('D', 'Rule by palace ministers; breakaway palegars.', '宫廷大臣专政；波利加尔离心。'), SC))]
SPEC[MAD] = MS
# --- Thanjavur Nayak
TS = []
if not NY:
    TS.append(X3(1532, 1565, 'Sevappa Nayaka as governor', '塞瓦帕·纳亚卡任总督', 'From Sevappa Nayaka\'s appointment (1532): the delta under Vijayanagara, until Talikota (1565).',
                 '自塞瓦帕·纳亚卡受任（1532年）起：毗奢耶那伽罗下之三角洲，至塔利科塔（1565年）止。',
                 JC(14.61, 1550, '1534–1571', 0.86, 60), CC(g('B', 'The rich Kaveri delta.', '富庶之高韦里三角洲。'), ORD, ORD, T_STD, KG, SC)))
TS += [
    X3(1565, 1614, 'Sevappa and Achyutappa', '塞瓦帕与阿遮多帕', 'From Talikota (1565): Sevappa and Achyutappa\'s irrigation and temple works and their loyalty to the Aravidu court, until the accession of Raghunatha Nayaka (1614).',
       '自塔利科塔（1565年）起：塞瓦帕与阿遮多帕之水利与神庙营建及其对阿拉维杜朝廷之效忠，至罗伽那陀·纳亚卡即位（1614年）止。',
       JC(14.69, 1590, '1572–1672', 0.87, 60),
       CC(g('B', 'Irrigation of the delta and Nagapattinam trade.', '三角洲水利与纳加帕蒂南贸易。'), ORD, g('B', 'Temple building at Srirangam and Thanjavur.', '斯里兰甘与坦贾武尔之神庙营建。'), T_STD, KG, SC)),
    X3(1614, 1634, 'Reign of Raghunatha Nayaka', '罗伽那陀·纳亚卡时期', 'From the accession of Raghunatha Nayaka (1614): his support of the Aravidu claimant at Toppur (1616), the expedition to Jaffna and the Danish grant of Tranquebar (1620), his court of Telugu and Sanskrit letters and music, until his death (1634).',
       '自罗伽那陀·纳亚卡即位（1614年）起：于托普尔支持阿拉维杜继位者（1616年），远征贾夫纳及予丹麦特兰奎巴尔（1620年），其泰卢固语与梵语文学及音乐之宫廷，至其卒（1634年）止。',
       JC(14.7, 1625, '1572–1672', 0.88, 60),
       CC(g('B', 'Delta revenues; Danish and Portuguese trade.', '三角洲税收；丹麦与葡萄牙贸易。'), g('C', 'Defeated at Toppur; intervened in Jaffna.', '败于托普尔；干预贾夫纳。'), g('A', 'Raghunatha\'s court: Telugu poetry and music theory.', '罗伽那陀之宫廷：泰卢固诗歌与乐理。'), T_STD, KG, SC)),
    X3(1634, 1673, 'Reign of Vijaya Raghava', '毗阇耶·罗伽婆时期', 'From the accession of Vijaya Raghava (1634): Bijapur and Golconda invasions, the quarrel with Madurai, until his death when Chokkanatha took Thanjavur (1673).',
       '自毗阇耶·罗伽婆即位（1634年）起：比贾布尔与戈尔康达入侵，与马杜赖之争，至乔卡那陀取坦贾武尔、其战死（1673年）止。',
       JC(14.64, 1650, '1572–1672', 0.86, 59),
       CC(AGR, g('D', 'Invaded by Bijapur and conquered by Madurai.', '遭比贾布尔入侵，为马杜赖所灭。'), g('B', 'Vaishnava patronage and Telugu literature.', '护持毗湿奴派与泰卢固文学。'), T_STD, KG, SC))]
SPEC[TNY] = TS
# --- Mysore
YS = []
if not A1:
    YS.append(X3(1565, 1610, 'Bola Chamaraja to Raja Wodeyar', '博拉·查马拉贾至拉贾·沃德亚尔', 'From Talikota (1565): the Wodeyar chiefdom near Mysore, the tribute withheld by Bola Chamaraja IV, until the capture of Srirangapatna (1610).',
                 '自塔利科塔（1565年）起：迈索尔附近之沃德亚尔酋邦，博拉·查马拉贾四世停止纳贡，至取斯里兰加帕特南（1610年）止。',
                 J(3, 1590, 'about 33 villages around Mysore', '迈索尔周围约三十三村', 0.11, 35), CC(AGR, g('D', 'A force of about 300 soldiers.', '约三百兵。'), ORD, T_STD, KG, SC)))
YS += [
    X3(1610, 1638, 'Raja Wodeyar I and Chamaraja VI', '拉贾·沃德亚尔一世与查马拉贾六世', 'From the capture of Srirangapatna (1610): the new capital, the end of tribute to Chandragiri, the northward wars checked by Bijapur, until the accession of Kanthirava Narasaraja I (1638).',
       '自取斯里兰加帕特南（1610年）起：新都，停止向钱德拉吉里纳贡，北进为比贾布尔所阻，至坎提拉瓦·纳拉萨拉贾一世即位（1638年）止。',
       JC(18.1, 1625, '1572–1672', 0.63, 35),
       CC(AGR, g('C', 'Took Srirangapatna; checked by Bijapur.', '取斯里兰加帕特南；为比贾布尔所阻。'), ORD, T_STD, g('B', 'Raja Wodeyar\'s orderly administration; taxes held down.', '拉贾·沃德亚尔之有序行政；赋税不增。'), SC)),
    X3(1638, 1673, 'Kanthirava Narasaraja and Dodda Devaraja', '坎提拉瓦·纳拉萨拉贾与多达·德瓦拉贾', 'From the accession of Kanthirava Narasaraja I (1638): the repulse of Bijapur at Srirangapatna (1638), the conquests to the south in the Tamil country and over the Keladi borders, until the accession of Chikka Devaraja (1673).',
       '自坎提拉瓦·纳拉萨拉贾一世即位（1638年）起：于斯里兰加帕特南击退比贾布尔（1638年），南向泰米尔地区及凯拉迪边境之征服，至奇卡·德瓦拉贾即位（1673年）止。',
       JC(18.13, 1660, '1572–1672', 0.64, 35),
       CC(AGR, g('B', 'Repulsed Bijapur (1638); conquests in the south.', '击退比贾布尔（1638年）；南方之征服。'), ORD, T_STD, KG, SC)),
    X3(1673, 1704, 'Reign of Chikka Devaraja', '奇卡·德瓦拉贾时期', 'From the accession of Chikka Devaraja (1673): alliances with the Marathas and the Mughals, the purchase of Bangalore (1689), postal and revenue reforms, the war with Coorg (Palupare), until his death (1704).',
       '自奇卡·德瓦拉贾即位（1673年）起：与马拉塔及莫卧儿结盟，购得班加罗尔（1689年），驿传与田赋改革，与库尔格之战（帕卢帕雷），至其卒（1704年）止。',
       JC(91.04, 1690, '1673–1690', 2.37, 26),
       CC(g('B', 'Revenue reform and a state postal service.', '田赋改革与官办驿传。'), g('B', 'Expanded in all directions; one defeat at Palupare.', '四向扩张；于帕卢帕雷一败。'), g('B', 'Kannada literature at Chikka Devaraja\'s court.', '奇卡·德瓦拉贾宫廷之卡纳达文学。'), T_STD, g('B', 'Eighteen departments of government (attavana).', '十八行政部门（阿塔瓦纳）。'), SC)),
    X3(1704, 1761, 'From the Mute King to the Dalavais', '自哑王至达拉瓦伊', 'From the accession of Kanthirava Narasaraja II (1704): the Mughal tribute claims from Sira and Arcot, alliance and subordination in turn, power passing to the Dalavai Devaraja and the Sarvadhikari Nanjaraja, until Hyder Ali seized power (1761).',
       '自坎提拉瓦·纳拉萨拉贾二世即位（1704年）起：锡拉与阿尔果德之莫卧儿索贡，结盟与臣服相间，权力移于达拉瓦伊德瓦拉贾与总管南贾拉贾，至海德尔·阿里夺权（1761年）止。',
       JC(91.0, 1730, '1709–1798', 2.6, 28),
       CC(AGR, g('C', 'Held its ground among Marathas, Mughals and Arcot.', '于马拉塔、莫卧儿与阿尔果德间自保。'), ORD, T_STD, g('D', 'Kings set aside by the Dalavai brothers.', '国王为达拉瓦伊兄弟所架空。'), SC)),
    X3(1761, 1782, 'Hyder Ali', '海德尔·阿里时期', 'From Hyder Ali\'s seizure of power (1761): the Wodeyars kept as nominal kings, the conquests of Bidanur (1763), Calicut (1766), Chitradurga (1779) and Coorg (1780), the first two Anglo-Mysore wars, until his death (1782).',
       '自海德尔·阿里夺权（1761年）起：保留沃德亚尔为名义国王，征服比达努尔（1763年）、卡利卡特（1766年）、奇特拉杜尔加（1779年）与库尔格（1780年），前两次英迈战争，至其卒（1782年）止。',
       JZ(205, 1779, 5.13, 25),
       CC(g('B', 'State monopolies and a centralised revenue system.', '国家专卖与集中之税收制度。'), g('A', 'Beat the Company at Pollilur (1780); European-drilled army.', '于波利卢尔败公司（1780年）；欧式操练之军队。'), ORD, g('B', 'Iron-cased rockets and modern artillery.', '铁壳火箭与新式火炮。'), g('B', 'Centralised rule through appointed officials.', '以委任官员实行集中统治。'), g('C', 'Forced levies and war devastation in conquered lands.', '被征服地区之强征与战祸。'))),
    X3(1782, 1799, 'Tipu Sultan', '提普苏丹时期', 'From the death of Hyder Ali (1782): Tipu\'s Treaty of Mangalore (1784), his embassies to France and the Ottomans, the Third Anglo-Mysore War and the Treaty of Seringapatam (1792), until his death in the storming of Srirangapatna (1799).',
       '自海德尔·阿里卒（1782年）起：提普之《门格洛尔条约》（1784年），其遣使法国与奥斯曼，第三次英迈战争及《塞林伽巴丹条约》（1792年），至其于斯里兰加帕特南城破时战死（1799年）止。',
       JZ(200, 1785, 5.0, 25),
       CC(g('B', 'Silk, state trading houses and a new coinage.', '丝业、官营商馆与新币制。'), g('B', 'Won to 1784; lost half his realm in 1792 and fell in 1799.', '至1784年获胜；1792年失半壁，1799年败亡。'), ORD, g('B', 'Mysorean rockets; a planned navy.', '迈索尔火箭；规划中之海军。'), g('B', 'Codified regulations and new departments.', '编订规章，新设部门。'), g('D', 'Forced conversions and deportations (Coorg, Malabar).', '强迫改宗与驱徙（库尔格、马拉巴尔）。')))]
SPEC[MYS] = YS
# --- Thanjavur Maratha
RS = [
    X3(1676, 1736, 'Venkoji to Tukkoji', '文科吉至图科吉', 'From Venkoji\'s coronation (1676): Shahuji\'s and Serfoji I\'s wars with Madurai, Ramnad and Mysore, the Telugu, Marathi and Sanskrit court, until the death of Tukkoji (1736).',
       '自文科吉加冕（1676年）起：沙胡吉与塞尔福吉一世与马杜赖、拉姆纳德及迈索尔之战，泰卢固语、马拉地语与梵语之宫廷，至图科吉卒（1736年）止。',
       JC(14.69, 1690, '1677–1699', 1.03, 70),
       CC(g('B', 'The Kaveri delta, the richest rice land of the south.', '高韦里三角洲，南方最富之稻米之地。'), g('C', 'Wars with Madurai and Ramnad.', '与马杜赖及拉姆纳德之战。'), g('B', 'Shahuji\'s court of many languages; Tyagaraja\'s precursors.', '沙胡吉之多语宫廷；蒂亚加拉贾之先驱。'), T_STD, KG, SC)),
    X3(1736, 1763, 'Succession wars and Pratapsingh', '继承之争与普拉塔普辛格', 'From the death of Tukkoji (1736): the succession struggles, Chanda Sahib\'s and the Company\'s interventions (1749), Pratapsingh\'s alliance with Muhammad Ali, until his death (1763).',
       '自图科吉卒（1736年）起：继承之争，钱达·萨希布与公司之干预（1749年），普拉塔普辛格与穆罕默德·阿里结盟，至其卒（1763年）止。',
       JC(14.61, 1750, '1713–1737', 0.99, 68),
       CC(AGR, g('C', 'Survived the Company\'s expedition of 1749.', '挺过公司1749年之远征。'), ORD, T_STD, g('D', 'Five rulers in three years; usurpation.', '三年五君；篡位。'), SC)),
    X3(1763, 1773, 'Reign of Thuljaji', '图尔贾吉时期', 'From the accession of Thuljaji (1763): the tribute to the Nawab under the treaty of 1762, the Nawab\'s and the Company\'s sieges (1771, 1773), until the capture of Thanjavur (1773).',
       '自图尔贾吉即位（1763年）起：依1762年条约向纳瓦布纳贡，纳瓦布与公司之围城（1771年、1773年），至坦贾武尔陷落（1773年）止。',
       JC(14.31, 1765, '1738–1798', 0.96, 67),
       CC(g('D', 'Fixed tribute to the Nawab of Arcot.', '向阿尔果德纳瓦布缴纳定额贡赋。'), g('D', 'Taken by the Nawab\'s and the Company\'s troops (1773).', '为纳瓦布与公司之军所破（1773年）。'), ORD, T_STD, KG, SC))]
if not A3:
    RS += [X3(1776, 1787, 'Thuljaji restored', '图尔贾吉复位', 'From the restoration of Thuljaji (1776): the Company\'s subsidiary garrison, the Danish mission of Schwarz and the treaty of 1787, until his death (1787).',
              '自图尔贾吉复位（1776年）起：公司之附属驻军，施瓦茨之丹麦传教团及1787年条约，至其卒（1787年）止。',
              JC(14.3, 1780, '1738–1798', 0.94, 66),
              CC(g('D', 'Subsidy for the Company\'s garrison.', '为公司驻军缴纳补助。'), g('D', 'Defended by the Company\'s garrison.', '由公司驻军守卫。'), ORD, T_STD, KG, SC)),
           X3(1787, 1799, 'Amar Singh and Serfoji II', '阿马尔·辛格与塞尔福吉二世', 'From the death of Thuljaji (1787): Amar Singh\'s rule over his nephew Serfoji II, Serfoji\'s confirmation (1798), until the cession of the administration (1799).',
              '自图尔贾吉卒（1787年）起：阿马尔·辛格压制其侄塞尔福吉二世，塞尔福吉获确认（1798年），至让渡行政（1799年）止。',
              JC(14.32, 1795, '1738–1798', 0.95, 66),
              CC(g('D', 'Revenues pledged to the Company.', '税收抵押予公司。'), g('D', 'No army of its own beyond the Company\'s.', '除公司之军外无己方军队。'), g('B', 'Serfoji II\'s learning and the Saraswathi Mahal library.', '塞尔福吉二世之学识与萨拉斯瓦蒂宫图书馆。'), T_STD, g('D', 'A disputed throne settled by the Company.', '由公司裁定之争位。'), SC))]
SPEC[TMR] = RS
# --- Carnatic
CS = [
    X3(1710, 1744, 'Navayat nawabs', '纳瓦亚特诸纳瓦布', 'From Saadatullah Khan I\'s move to Arcot (1710): Dost Ali\'s conquest of Madurai (1736), the Maratha invasion and Damalcherry (1740), the murders of Safdar Ali and Saadatullah II, until the Nizam installed Anwaruddin Khan (1744).',
       '自萨阿达图拉汗一世迁驻阿尔果德（1710年）起：多斯特·阿里征服马杜赖（1736年），马拉塔入侵与达马尔切里之战（1740年），萨夫达尔·阿里与萨阿达图拉二世被杀，至尼扎姆立安瓦鲁丁汗（1744年）止。',
       JC(124.28, 1740, '1738–1799', 4.35, 35),
       CC(AGR, g('C', 'Took Madurai but beaten by the Marathas (1740).', '取马杜赖，然败于马拉塔（1740年）。'), ORD, T_STD, g('D', 'Two nawabs murdered in four years.', '四年内两位纳瓦布被杀。'), SC)),
    X3(1744, 1763, 'Anwaruddin and the Carnatic Wars', '安瓦鲁丁与卡纳蒂克战争', 'From the appointment of Anwaruddin Khan (1744): the battles of Ambur (1749) and Arcot (1751), the war of succession between Chanda Sahib and Muhammad Ali with the French and the Company, until the Treaty of Paris (1763).',
       '自安瓦鲁丁汗受任（1744年）起：安布尔之战（1749年）与阿尔果德之围（1751年），钱达·萨希布与穆罕默德·阿里分借法国与公司之力争位，至《巴黎条约》（1763年）止。',
       JC(124.27, 1755, '1738–1799', 4.1, 33),
       CC(g('D', 'War debts to the Company and its servants.', '欠公司及其职员之战债。'), g('D', 'Depended on Company troops in the succession war.', '继承战争中依赖公司军队。'), ORD, T_STD, g('D', 'Rival nawabs backed by France and Britain.', '法英各自扶持之对立纳瓦布。'), g('D', 'Devastation of two decades of war.', '二十年战乱之破坏。'))),
    X3(1763, CAR_E, 'Muhammad Ali Khan Wallajah', '穆罕默德·阿里汗·瓦拉贾', 'From the Treaty of Paris (1763): the emperor\'s recognition (1765), the cession of the diwani to the Company (1768), the conquests of Ramnad and Thanjavur, the Mysore invasion of 1780, the debts to Paul Benfield, until ' + ('Campbell\'s treaty (1787).' if A4 else 'Cornwallis\'s treaty (1792).'),
       '自《巴黎条约》（1763年）起：皇帝承认（1765年），将迪瓦尼权让予公司（1768年），征服拉姆纳德与坦贾武尔，1780年迈索尔入侵，欠保罗·本菲尔德之债，至' + ('坎贝尔之条约（1787年）止。' if A4 else '康沃利斯之条约（1792年）止。'),
       JC(124.26, 1775, '1738–1799', 4.2, 34),
       CC(g('D', 'Revenues assigned to the Company and creditors.', '税收转让予公司与债主。'), g('C', 'Took Ramnad and Thanjavur with Company troops.', '借公司军队取拉姆纳德与坦贾武尔。'), g('B', 'Arcot and Chepauk palace; Persian and Urdu letters.', '阿尔果德与切保克宫；波斯语与乌尔都语文学。'), T_STD, g('D', 'A nawab ruling through the Company\'s arms and loans.', '依赖公司武力与贷款统治之纳瓦布。'), SC))]
SPEC[CAR] = CS
for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=EB2)

ADDSPEC = {}
ADDSPEC[COO] = [(J(3.9, 1650, 'the Coorg plateau (EB 1911: 1582 square miles, 4,097 km²) less the eastern Changalva lands before 1644', '库尔格高原（《大英百科全书》1911年版：1582平方英里，4,097平方公里），1644年前不含东部昌加尔瓦之地', 0.08, 20),
                 CC(AGR, g('C', 'Subdued the Kodava chiefs.', '平定科达瓦诸首领。'), ORD, T_STD, KG, SC)),
                (J(4.2, 1710, 'Coorg (1582 square miles) with the Yelusavira border lands', '库尔格（1582平方英里）兼叶卢萨维拉边地', 0.085, 20),
                 CC(AGR, g('B', 'Destroyed a Mysore army at Palupare.', '于帕卢帕雷全歼一支迈索尔军。'), ORD, T_STD, KG, SC)),
                (J(4.1, 1760, 'Coorg, 1582 square miles', '库尔格，1582平方英里', 0.082, 20),
                 CC(AGR, g('D', 'Ceded land and tribute to Hyder Ali (1770).', '向海德尔·阿里割地纳贡（1770年）。'), ORD, T_STD, g('D', 'A disputed succession settled by Hyder Ali.', '由海德尔·阿里裁定之继承之争。'), SC)),
                (J(4.15, 1789, 'Coorg cleared of Tipu\'s garrisons', '肃清提普驻军之库尔格', 0.07, 17),
                 CC(AGR, g('B', 'Drove out Tipu\'s forces; allied with the Company.', '逐出提普之军；与公司结盟。'), ORD, T_STD, KG, g('D', 'Deportations by Tipu had emptied the country.', '提普之驱徙使国中空虚。')))]
ADDSPEC[CHI] = [(J(8.5, 1650, 'Chitradurga and the conquests of Kasturi Rangappa I', '奇特拉杜尔加及卡斯图里·兰加帕一世之征服', 0.3, 35),
                 CC(AGR, g('C', 'Conquests from neighbours; victory of 1671.', '自邻邦夺地；1671年之胜。'), ORD, T_STD, KG, SC)),
                (J(10.4, 1700, 'Chitaldrug district (EB 1911: 4022 square miles)', '奇塔尔德鲁格县（《大英百科全书》1911年版：4022平方英里）', 0.36, 35),
                 CC(AGR, g('C', 'Fought the Mughals with the Marathas at Dodderi (1695).', '于多德里联合马拉塔抗莫卧儿（1695年）。'), g('B', 'Temples and irrigation works of Bharamappa.', '巴拉马帕之神庙与水利。'), T_STD, KG, SC)),
                (J(9.6, 1760, 'Chitradurga with its tributary chiefs', '奇特拉杜尔加及其纳贡首领', 0.34, 35),
                 CC(AGR, g('D', 'Taken by Hyder Ali after three sieges (1779).', '经三次围攻为海德尔·阿里所取（1779年）。'), ORD, T_STD, KG, SC))]
RAMSPEC = [(J(9.8, 1720, 'Ramnad with Sivaganga (EB 1911: 2104 and 1680 square miles)', '拉姆纳德兼锡瓦甘加（《大英百科全书》1911年版：2104与1680平方英里）', 0.39, 40),
            CC(g('B', 'Pearl fishery and the Rameswaram pilgrim road.', '采珠业与拉梅斯沃勒姆朝圣之路。'), g('B', 'Beat the Madurai army (1702).', '败马杜赖军（1702年）。'), ORD, T_STD, KG, SC)),
           (J(5.45, 1750, 'Ramnad estate (EB 1911: 2104 square miles)', '拉姆纳德领地（《大英百科全书》1911年版：2104平方英里）', 0.22, 40),
            CC(AGR, g('D', 'Lost two-fifths of the kingdom to Sivaganga; taken in 1772.', '五分之二国土失于锡瓦甘加；1772年被攻取。'), ORD, T_STD, g('D', 'Succession wars and a partition.', '继承战争与分裂。'), SC))]
if not A6:
    RAMSPEC.append((J(5.44, 1790, 'Ramnad estate restored (2104 square miles)', '复位之拉姆纳德领地（2104平方英里）', 0.21, 39),
                    CC(AGR, g('D', 'No army beyond the Nawab\'s and the Company\'s leave.', '军队须经纳瓦布与公司许可。'), ORD, T_STD, g('D', 'A restored raja under the Nawab and the Company.', '处纳瓦布与公司之下之复位罗阇。'), SC)))
ADDSPEC[RAM] = RAMSPEC
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
MEAS = {pid: [x[1] for x in SPEC[pid]] for pid in LEGACY}
RATE = {pid: [x[2] for x in SPEC[pid]] for pid in LEGACY}
for pid, lst in ADDSPEC.items():
    MEAS[pid] = [x[0] for x in lst]; RATE[pid] = [x[1] for x in lst]
SRCMAP = {EBS: 'enwiki;' + EBS, 'cliopatria': 'cliopatria;enwiki', 'zhwiki': 'zhwiki;enwiki'}
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows)
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=SRCMAP[v[3]])
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row)
USED = set()
MAXR = max(int(x['ruler_id'][1:]) for x in d.t['rulers'])
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        if row(rid)['polity_id'] != pid:
            d.move_rulers([rid], pid, reason='belongs to this polity (S168)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DROP(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
RAJ, RANI, NAY, MRJ, NAW, SUL, SET, REG, EFF, RIV = ('title.raja', 'title.rani', 'title.nayak', 'title.maharaja', 'title.nawab', 'title.sultan', 'title.sethupathi',
                                                    'title.regent_shezheng', 'effective_ruler', 'rival_claimant')
TAL = ('reigning from {y}; the row starts at the start of the polity (1565, S168 D2 a)', '自{y}年在位；本行始于政权起始（1565年，S168 D2 a）')
# Keladi (enwiki "Nayakas of Keladi", section Nayaka clan)
LK = ('enwiki "Nayakas of Keladi"', '英文维基“凯拉迪纳亚卡”')
if NY:
    DROP('R014810', 'Chaudappa Nayaka (1499–1530): before the start of the polity (1565, S168 D2 a); in the span note as the nominal start')
    R(KEL, 'R014811', 'Sadashiva Nayaka', '萨达湿婆·纳亚卡', 1565, 1566, RAJ, lst=LK, x_en=TAL[0].format(y=1530) + '; title Kotekolahala from Aliya Rama Raya', x_zh=TAL[1].format(y=1530) + '；阿利亚·罗摩·拉亚授“科特科拉哈拉”号')
else:
    R(KEL, 'R014810', 'Chaudappa Nayaka', '乔达帕·纳亚卡', 1499, 1530, RAJ, lst=LK, cert='disputed', x_en='originally Chauda Gowda, a feudatory of Vijayanagara', x_zh='原名乔达·高达，毗奢耶那伽罗之藩属')
    R(KEL, 'R014811', 'Sadashiva Nayaka', '萨达湿婆·纳亚卡', 1530, 1566, RAJ, lst=LK, x_en='title Kotekolahala from Aliya Rama Raya; moved the capital to Ikkeri', x_zh='阿利亚·罗摩·拉亚授“科特科拉哈拉”号；迁都伊克里')
for rid, en, zh, s, e, t, xe, xz in [
        ('R014812', 'Dodda Sankanna Nayaka', '多达·桑坎纳·纳亚卡', 1566, 1570, RAJ, 'abdicated to become a Jangama mendicant', '逊位为游方僧'),
        ('R014813', 'Chikka Sankanna Nayaka', '奇卡·桑坎纳·纳亚卡', 1570, 1580, RAJ, 'co-ruler with his brother Rama Raja', '与其弟罗摩·拉贾共治'),
        ('R014814', 'Rama Raja Nayaka', '罗摩·拉贾·纳亚卡', 1570, 1582, RAJ, 'co-ruler with Chikka Sankanna', '与奇卡·桑坎纳共治'),
        ('R014815', 'Hiriya Venkatappa Nayaka', '希里亚·文卡塔帕·纳亚卡', 1582, 1629, RAJ, 'stopped tribute to Penukonda by 1613; Pietro della Valle at Ikkeri (1623)', '1613年前停止向佩努贡达纳贡；彼得罗·德拉·瓦莱访伊克里（1623年）'),
        ('R014816', 'Virabhadra Nayaka', '毗罗跋陀罗·纳亚卡', 1629, 1645, RAJ, 'deposed by his uncle Shivappa', '为其叔湿婆帕所废'),
        ('R014817', 'Shivappa Nayaka', '湿婆帕·纳亚卡', 1645, 1660, RAJ, '', ''),
        ('R014818', 'Chikka Venkatappa Nayaka', '奇卡·文卡塔帕·纳亚卡', 1660, 1662, RAJ, '', ''),
        ('R014819', 'Bhadrappa Nayaka', '跋陀罗帕·纳亚卡', 1662, 1664, RAJ, '', ''),
        ('R014820', 'Somashekara Nayaka I', '苏摩塞卡罗·纳亚卡一世', 1664, 1672, RAJ, 'poisoned', '遇毒身亡'),
        ('R014821', 'Keladi Chennamma', '科拉迪·钦纳玛', 1672, 1697, RANI, 'queen regnant', '在位女王'),
        ('R014822', 'Basavappa Nayaka', '巴萨瓦帕·纳亚卡', 1697, 1714, RAJ, 'adopted son of Chennamma; author of the Sivatattva Ratnakara', '钦纳玛之养子；《湿婆真宝藏》之作者'),
        ('R014823', 'Somashekara Nayaka II', '苏摩塞卡罗·纳亚卡二世', 1714, 1739, RAJ, '', ''),
        ('R014824', 'Kiriya Basavappa Nayaka', '基里亚·巴萨瓦帕·纳亚卡', 1739, 1754, RAJ, '', ''),
        ('R014825', 'Chenna Basappa Nayaka', '钦纳·巴萨帕·纳亚卡', 1754, 1757, RAJ, 'under the regency of his adoptive mother Virammaji', '处其养母维拉玛吉摄政之下'),
        ('R014826', 'Virammaji', '维拉玛吉', 1757, 1763, RANI, 'queen; Bidanur taken by Hyder Ali (1763)', '女王；比达努尔为海德尔·阿里所取（1763年）')]:
    R(KEL, rid, en, zh, s, e, t, lst=LK, x_en=xe, x_zh=xz)
# Gingee (enwiki "Nayaks of Gingee": the copper-plate list after Srinivasachari)
LG = ('enwiki "Nayaks of Gingee" (Srinivasachari\'s list from the copper plates)', '英文维基“金吉纳亚克”（斯里尼瓦萨查里据铜板所列王表）')
if NY:
    DROP('R014951', 'Tubaki Krishnappa Nayak (1509–1521): before the start of the polity (1565, S168 D2 a); in the span note')
else:
    R(GIN, 'R014951', 'Tubaki Krishnappa Nayaka', '杜巴基·克里希纳帕·纳亚卡', 1509, 1521, NAY, lst=LG, cert='disputed', x_en='Srinivasachari: 1490–1520', x_zh='斯里尼瓦萨查里：1490—1520年')
    R(GIN, None, 'Achyuta Vijaya Ramachandra Nayaka', '阿遮多·毗阇耶·罗摩旃陀罗·纳亚卡', 1520, 1540, NAY, sp='circa', ep='circa', cert='disputed', lst=LG)
    R(GIN, None, 'Muthialu Nayaka', '穆蒂亚卢·纳亚卡', 1540, 1550, NAY, sp='circa', ep='circa', cert='disputed', lst=LG)
R(GIN, None, 'Venkatappa Nayaka', '文卡塔帕·纳亚卡', 1570, 1600, NAY, sp='circa', ep='circa', cert='disputed', lst=LG, x_en='the ruler between 1550 and 1570 is not known', x_zh='1550至1570年间之统治者不详')
R(GIN, None, 'Varadappa Nayaka', '瓦拉达帕·纳亚卡', 1600, 1620, NAY, sp='circa', ep='circa', cert='disputed', lst=LG)
R(GIN, None, 'Appa Nayaka', '阿帕·纳亚卡', 1620, 1649, NAY, sp='circa', ep='exact', cert='disputed', lst=LG, x_en='to the Muslim (Bijapur) conquest', x_zh='至穆斯林（比贾布尔）征服')
# Madurai (enwiki "Madurai Nayak dynasty")
LM = ('enwiki "Madurai Nayak dynasty"', '英文维基“马杜赖纳亚克王朝”')
if NY:
    DROP('R015319', 'Viswanatha Nayak (1529–1563): before the start of the polity (1565, S168 D2 a); in the span note')
    R(MAD, 'R015320', 'Krishnappa Nayaka I', '克里希纳帕·纳亚卡一世', 1565, 1572, NAY, lst=LM, x_en=TAL[0].format(y=1564) + ' (crowned on Viswanatha\'s abdication); legacy name "Kumara Krishnappa", end 1573 corrected to 1572', x_zh=TAL[1].format(y=1564) + '（维什瓦纳特逊位后加冕）；旧数据名“鸠摩罗·克里希纳帕”，止年1573更正为1572')
else:
    R(MAD, 'R015319', 'Viswanatha Nayaka', '维什瓦纳特·纳亚卡', 1529, 1564, NAY, lst=LM, x_en='governor; abdicated in 1564 (legacy end 1563)', x_zh='总督；1564年逊位（旧数据止于1563年）')
    R(MAD, 'R015320', 'Krishnappa Nayaka I', '克里希纳帕·纳亚卡一世', 1564, 1572, NAY, lst=LM, x_en='legacy name "Kumara Krishnappa", end 1573 corrected to 1572', x_zh='旧数据名“鸠摩罗·克里希纳帕”，止年1573更正为1572')
R(MAD, None, 'Virappa Nayaka', '毗罗帕·纳亚卡', 1572, 1595, NAY, lst=LM, x_en='possibly with a brother as yuvaraja', x_zh='或与一弟以储君身份共治')
R(MAD, None, 'Krishnappa Nayaka II', '克里希纳帕·纳亚卡二世', 1595, 1601, NAY, lst=LM)
for rid, en, zh, s, e, role, t, xe, xz in [
        ('R015321', 'Muttu Krishnappa Nayaka', '穆图·克里希纳帕·纳亚卡', 1601, 1609, 'monarch', NAY, 'after Kasturi Rangappa\'s week-long usurpation; legacy start 1602', '继卡斯图里·兰加帕一周之篡位后；旧数据起于1602年'),
        ('R015322', 'Muttu Virappa Nayaka I', '穆图·毗罗帕·纳亚卡一世', 1609, 1623, 'monarch', NAY, 'withheld tribute from the emperor', '停止向皇帝纳贡'),
        ('R015323', 'Tirumala Nayaka', '提卢摩罗·纳亚卡', 1623, 1659, 'monarch', NAY, '', ''),
        ('R015324', 'Muttu Alakadri Nayaka', '穆图·阿拉卡德里·纳亚卡', 1659, 1659, 'monarch', NAY, 'reigned four months (legacy end 1662)', '在位四个月（旧数据止于1662年）'),
        ('R015325', 'Chokkanatha Nayaka', '乔卡那陀·纳亚卡', 1659, 1682, 'monarch', NAY, 'legacy start 1662', '旧数据起于1662年'),
        ('R015326', 'Muttu Virappa Nayaka III', '穆图·毗罗帕·纳亚卡三世', 1682, 1689, 'monarch', NAY, 'also called Rangakrishna Muttu Virappa', '亦称朗伽·克里希纳·穆图·毗罗帕'),
        ('R015327', 'Rani Mangammal', '曼伽玛尔王后', 1689, 1704, 'regent', REG, 'regent for her grandson Vijaya Ranga Chokkanatha', '为其孙毗阇耶·朗伽·乔卡那陀摄政'),
        ('R015328', 'Vijaya Ranga Chokkanatha Nayaka', '毗阇耶·朗伽·乔卡那陀·纳亚卡', 1704, 1731, 'monarch', NAY, 'king from 1689; direct rule from 1704', '1689年起为王；1704年起亲政'),
        ('R015329', 'Meenakshi', '米纳克希', 1731, 1736, 'regent', REG, 'queen, regent for an adopted heir; deposed by Chanda Sahib (1736)', '王后，为养子摄政；为钱达·萨希布所废（1736年）')]:
    R(MAD, rid, en, zh, s, e, t, role, lst=LM, x_en=xe, x_zh=xz)
# Thanjavur Nayak (enwiki "Thanjavur Nayak kingdom")
LT = ('enwiki "Thanjavur Nayak kingdom"', '英文维基“坦贾武尔纳亚克王国”')
if NY:
    R(TNY, 'R015360', 'Sevappa Nayaka', '塞瓦帕·纳亚卡', 1565, 1580, NAY, lst=LT, x_en=TAL[0].format(y=1532), x_zh=TAL[1].format(y=1532))
else:
    R(TNY, 'R015360', 'Sevappa Nayaka', '塞瓦帕·纳亚卡', 1532, 1580, NAY, lst=LT, x_en='governor under Achyuta Deva Raya', x_zh='阿遮多·德瓦·拉亚下之总督')
R(TNY, 'R015361', 'Achyutappa Nayaka', '阿遮多帕·纳亚卡', 1580, 1614, NAY, lst=LT, x_en='associated with his father from about 1560', x_zh='约自1560年与其父共治')
R(TNY, 'R015362', 'Raghunatha Nayaka', '罗伽那陀·纳亚卡', 1614, 1634, NAY, lst=LT, x_en='associated from 1600 (enwiki: 1600–1634); legacy title maharaja replaced by nayak', x_zh='自1600年共治（英文维基：1600—1634年）；旧数据称号摩诃罗阇改为纳亚克')
R(TNY, 'R015363', 'Vijaya Raghava Nayaka', '毗阇耶·罗伽婆·纳亚卡', 1634, 1673, NAY, lst=LT, x_en='killed when Madurai took Thanjavur; legacy title maharaja replaced by nayak', x_zh='马杜赖取坦贾武尔时被杀；旧数据称号摩诃罗阇改为纳亚克')
# Mysore (enwiki "Kingdom of Mysore", "Wadiyar dynasty")
LY = ('enwiki "Kingdom of Mysore" and "Wadiyar dynasty"', '英文维基“迈索尔王国”与“瓦迪亚尔王朝”')
for rid, nm in [('R013886', 'Yaduraya Wodeyar'), ('R013887', 'Chamaraja Wodeyar I'), ('R013888', 'Timmaraja Wodeyar I'), ('R013889', 'Chamaraja Wodeyar II'), ('R013890', 'Chamaraja Wodeyar III')]:
    DROP(rid, f'{nm}: before the start of the polity ({MYS_S}, S168 D1) and known only from the family genealogy (v1.16); the earliest inscription is of Timmaraja II (1551)')
if A1:
    for rid, nm in [('R013891', 'Timmaraja Wodeyar II'), ('R013892', 'Chamaraja Wodeyar IV'), ('R013893', 'Chamaraja Wodeyar V')]:
        DROP(rid, f'{nm}: a chief before the start of the polity (1610, S168 D1 a)')
    R(MYS, 'R013894', 'Raja Wodeyar I', '拉贾·沃德亚尔一世', 1610, 1617, RAJ, lst=LY, src=EB2, x_en='reigning from 1578; the row starts at the start of the polity (1610, S168 D1 a); took Srirangapatna (1610); legacy title maharaja replaced by raja', x_zh='自1578年在位；本行始于政权起始（1610年，S168 D1 a）；取斯里兰加帕特南（1610年）；旧数据称号摩诃罗阇改为罗阇')
else:
    R(MYS, 'R013891', 'Timmaraja Wodeyar II', '蒂马拉贾·沃德亚尔二世', 1565, 1572, RAJ, lst=LY, x_en='reigning from 1553; the row starts at the start of the polity (1565, S168 D1 b); the earliest inscription of the house (1551)', x_zh='自1553年在位；本行始于政权起始（1565年，S168 D1 b）；家族最早之铭文（1551年）')
    R(MYS, 'R013892', 'Chamaraja Wodeyar IV', '查马拉贾·沃德亚尔四世', 1572, 1576, RAJ, lst=LY, x_en='Bola ("Bald") Chamaraja; withheld tribute from Aravidu Ramaraya', x_zh='博拉（“秃头”）查马拉贾；停止向阿拉维杜罗摩拉亚纳贡')
    R(MYS, 'R013893', 'Chamaraja Wodeyar V', '查马拉贾·沃德亚尔五世', 1576, 1578, RAJ, lst=LY)
    R(MYS, 'R013894', 'Raja Wodeyar I', '拉贾·沃德亚尔一世', 1578, 1617, RAJ, lst=LY, src=EB2, x_en='took Srirangapatna (1610); legacy title maharaja replaced by raja', x_zh='取斯里兰加帕特南（1610年）；旧数据称号摩诃罗阇改为罗阇')
for rid, en, zh, s, e, xe, xz in [
        ('R013895', 'Chamaraja Wodeyar VI', '查马拉贾·沃德亚尔六世', 1617, 1637, '', ''),
        ('R013896', 'Raja Wodeyar II', '拉贾·沃德亚尔二世', 1637, 1638, '', ''),
        ('R013897', 'Kanthirava Narasaraja Wodeyar I', '坎提拉瓦·纳拉萨拉贾·沃德亚尔一世', 1638, 1659, 'repulsed Bijapur at Srirangapatna (1638)', '于斯里兰加帕特南击退比贾布尔（1638年）'),
        ('R013898', 'Dodda Devaraja Wodeyar', '多达·德瓦拉贾·沃德亚尔', 1659, 1673, 'Devaraja Wodeyar I', '提婆拉贾·沃德亚尔一世'),
        ('R013899', 'Chikka Devaraja Wodeyar', '奇卡·德瓦拉贾·沃德亚尔', 1673, 1704, 'Devaraja Wodeyar II; enwiki r. 1672–1704', '提婆拉贾·沃德亚尔二世；英文维基作1672—1704年在位'),
        ('R013900', 'Kanthirava Narasaraja Wodeyar II', '坎提拉瓦·纳拉萨拉贾·沃德亚尔二世', 1704, 1714, 'the "Mute King" (Mukarasu)', '“哑王”（穆卡拉苏）'),
        ('R013901', 'Krishnaraja Wodeyar I', '克里希纳拉贾·沃德亚尔一世', 1714, 1732, '', ''),
        ('R013902', 'Chamaraja Wodeyar VII', '查马拉贾·沃德亚尔七世', 1732, 1734, 'power passed to the Dalavai brothers', '权力移于达拉瓦伊兄弟'),
        ('R013903', 'Krishnaraja Wodeyar II', '克里希纳拉贾·沃德亚尔二世', 1734, 1766, 'nominal king under Hyder Ali from 1761', '1761年起为海德尔·阿里下之名义国王'),
        ('R013904', 'Nanjaraja Wodeyar', '南贾拉贾·沃德亚尔', 1766, 1770, 'nominal king under Hyder Ali', '海德尔·阿里下之名义国王'),
        ('R013905', 'Chamaraja Wodeyar VIII', '查马拉贾·沃德亚尔八世', 1770, 1776, 'nominal king under Hyder Ali', '海德尔·阿里下之名义国王'),
        ('R013906', 'Chamaraja Wodeyar IX', '查马拉贾·沃德亚尔九世', 1776, 1796, 'nominal king under Hyder Ali and Tipu Sultan; no successor installed until 1799', '海德尔·阿里与提普苏丹下之名义国王；至1799年未立继承人')]:
    R(MYS, rid, en, zh, s, e, MRJ, lst=LY, x_en=xe, x_zh=xz)
R(MYS, 'R023641', 'Hyder Ali', '海德尔·阿里', 1761, 1782, SUL, EFF, lst=LY, src=EB2, x_en='Sarvadhikari and effective ruler with the Wodeyars as nominal kings (title rule v1.10: Mysore one polity to 1799, S25); styled nawab, not sultan, in his lifetime', x_zh='总管与实际统治者，沃德亚尔为名义国王（v1.10称号规则：迈索尔至1799年为同一政权，S25）；生前称纳瓦布而非苏丹')
R(MYS, 'R023642', 'Tipu Sultan', '提普苏丹', 1782, 1796, SUL, EFF, lst=LY, src=EB2, x_en='effective ruler while Chamaraja IX lived; styled padshah from 1786', x_zh='查马拉贾九世在世时为实际统治者；1786年起称帕迪沙')
R(MYS, None, 'Tipu Sultan', '提普苏丹', 1796, 1799, SUL, lst=LY, src=EB2, x_en='sole ruler after the death of Chamaraja IX (no Wodeyar installed); killed at Srirangapatna (4 May 1799)', x_zh='查马拉贾九世卒后（未立沃德亚尔）独自统治；于斯里兰加帕特南战死（1799年5月4日）')
# Thanjavur Maratha (enwiki "Thanjavur Maratha kingdom", list of rulers)
LR = ('enwiki "Thanjavur Maratha kingdom"', '英文维基“坦贾武尔马拉塔王国”')
R(TMR, 'R016071', 'Venkoji', '文科吉', 1676, 1684, RAJ, lst=LR, src=EB2, x_en='Ekoji I; took Thanjavur for Bijapur in 1674, king from 1676 (the start of the polity)', x_zh='伊科吉一世；1674年为比贾布尔取坦贾武尔，1676年起为王（政权起始）')
for rid, en, zh, s, e, t, xe, xz in [
        ('R016072', 'Shahuji I', '沙胡吉一世', 1684, 1712, RAJ, '', ''), ('R016073', 'Serfoji I', '塞尔福吉一世', 1712, 1728, RAJ, '', ''),
        ('R016074', 'Tukkoji', '图科吉', 1728, 1736, RAJ, '', ''), ('R016075', 'Ekoji II', '伊科吉二世', 1736, 1737, RAJ, '', ''),
        ('R016076', 'Sujana Bai', '苏贾纳·白', 1737, 1738, RANI, 'queen, widow of Ekoji II', '王后，伊科吉二世之遗孀'), ('R016077', 'Shahuji II', '沙胡吉二世', 1738, 1739, RAJ, 'usurper, deposed', '篡位者，被废'),
        ('R016078', 'Pratapsingh', '普拉塔普辛格', 1739, 1763, RAJ, '', '')]:
    R(TMR, rid, en, zh, s, e, t, lst=LR, x_en=xe, x_zh=xz)
R(TMR, 'R016079', 'Thuljaji', '图尔贾吉', 1763, 1773, RAJ, lst=LR, src=EB2, x_en='deposed by the Nawab and the Company (1773), restored 1776–1787', x_zh='为纳瓦布与公司所废（1773年），1776—1787年复位')
if A3:
    for rid, nm in [('R016080', 'Thuljaji (restored, 1776–1787)'), ('R016081', 'Serfoji II (1787–1793)'), ('R016082', 'Amar Singh (1793–1798)'), ('R016083', 'Serfoji II (1798–1799)')]:
        DROP(rid, f'{nm}: after the end of the polity (1773, S168 D3 a); in the span note')
else:
    R(TMR, 'R016080', 'Thuljaji', '图尔贾吉', 1776, 1787, RAJ, lst=LR, x_en='restored by the Court of Directors (S168 D3 b)', x_zh='为董事会复立（S168 D3 b）')
    R(TMR, 'R016081', 'Serfoji II', '塞尔福吉二世', 1787, 1793, RAJ, lst=LR, x_en='adopted son of Thuljaji, set aside by his uncle Amar Singh', x_zh='图尔贾吉之养子，为其叔阿马尔·辛格所排挤')
    R(TMR, 'R016082', 'Amar Singh', '阿马尔·辛格', 1793, 1798, RAJ, lst=LR)
    R(TMR, 'R016083', 'Serfoji II', '塞尔福吉二世', 1798, 1799, RAJ, lst=LR, x_en='confirmed by the Company (1798); ceded the administration (1799); raja to 1832', x_zh='为公司确认（1798年）；让渡行政（1799年）；为罗阇至1832年')
# Carnatic (enwiki "Carnatic Sultanate"; EB 1911 "Carnatic", "Arcot")
LC = ('enwiki "Carnatic Sultanate"; EB 1911 "Carnatic"', '英文维基“卡纳蒂克苏丹国”；《大英百科全书》1911年版“卡纳蒂克”')
for rid, en, zh, s, e, role, xe, xz in [
        ('R016219', 'Saadatullah Khan I', '萨阿达图拉汗一世', 1710, 1732, 'monarch', 'EB 1911: 1710–1732', '《大英百科全书》1911年版：1710—1732年'),
        ('R016220', 'Dost Ali Khan', '多斯特·阿里汗', 1732, 1740, 'monarch', 'killed at Damalcherry (1740)', '战死于达马尔切里（1740年）'),
        ('R016221', 'Safdar Ali Khan', '萨夫达尔·阿里汗', 1740, 1742, 'monarch', 'murdered', '被杀'),
        ('R016222', 'Murtaza Ali Khan', '穆尔塔扎·阿里汗', 1742, 1742, 'rival_claimant', 'murderer of Safdar Ali, briefly proclaimed at Vellore; legacy name "Muruza Ali Khan", role monarch', '杀萨夫达尔·阿里者，曾短暂于韦洛尔称位；旧数据名“穆鲁扎·阿里汗”，角色为君主'),
        ('R016223', 'Saadatullah Khan II', '萨阿达图拉汗二世', 1742, 1744, 'monarch', 'a boy, murdered (1744)', '幼主，被杀（1744年）'),
        ('R016224', 'Anwaruddin Khan', '安瓦鲁丁汗', 1744, 1749, 'monarch', 'appointed by the Nizam; killed at Ambur (1749)', '尼扎姆所任；战死于安布尔（1749年）'),
        ('R016225', 'Chanda Sahib', '钱达·萨希布', 1749, 1752, 'rival_claimant', 'French-backed claimant, killed after the siege of Trichinopoly (1752); legacy role monarch', '法国扶持之觊觎者，蒂鲁吉拉帕利之围后被杀（1752年）；旧数据角色为君主')]:
    R(CAR, rid, en, zh, s, e, NAW, role, lst=LC, src=EB2, x_en=xe, x_zh=xz)
R(CAR, 'R016226', 'Muhammad Ali Khan Wallajah', '穆罕默德·阿里汗·瓦拉贾', 1749, CAR_E, NAW, lst=LC, src=EB2 + ';' + BLS, x_en=f'nawab to 1795; the row ends at the end of the polity ({CAR_E}, S168 D4); crowned 1752, recognised by the emperor 1765', x_zh=f'为纳瓦布至1795年；本行止于政权终止（{CAR_E}年，S168 D4）；1752年加冕，1765年获皇帝承认')
DROP('R016227', 'Umdat ul-Umara (1795–1801): after the end of the polity (S168 D4); in the span note')
DROP('R016228', 'Azim-ud-Daula (1801): after the end of the polity (S168 D4); a Company pensioner from the treaty of 31 July 1801')
# Coorg (enwiki "Kingdom of Coorg", after the Rajendraname; EB 1911 "Coorg")
LO = ('enwiki "Kingdom of Coorg" (the Rajendraname of 1808); EB 1911 "Coorg"', '英文维基“库尔格王国”（1808年之《拉金德拉纳梅》）；《大英百科全书》1911年版“库尔格”')
for en, zh, s, e, sp, ep, cert, xe, xz in [
        ('Vira Raja', '维拉·拉贾', 1600, 1620, 'circa', 'circa', 'disputed', 'founder of the Haleri house; enwiki c. 1580–1620', '哈莱里家族之始祖；英文维基作约1580—1620年'),
        ('Appaji Raja', '阿帕吉·拉贾', 1620, 1633, 'circa', 'exact', 'disputed', '', ''),
        ('Muddu Raja I', '穆杜·拉贾一世', 1633, 1687, 'exact', 'exact', 'probable', 'moved the capital to Mercara (1681)', '迁都默卡拉（1681年）'),
        ('Dodda Virappa', '多达·维拉帕', 1687, 1736, 'exact', 'exact', 'probable', '', ''),
        ('Chikka Virappa', '奇卡·维拉帕', 1736, 1766, 'exact', 'exact', 'probable', '', ''),
        ('Muddu Raja II', '穆杜·拉贾二世', 1766, 1770, 'exact', 'exact', 'probable', '', ''),
        ('Devappa Raja', '德瓦帕·拉贾', 1770, 1774, 'exact', 'exact', 'disputed', 'defeated by Hyder Ali; EB 1911 puts Linga Raja\'s installation in 1770', '为海德尔·阿里所败；《大英百科全书》1911年版以林伽·拉贾受立在1770年'),
        ('Linga Raja I', '林伽·拉贾一世', 1774, 1780, 'exact', 'exact', 'disputed', 'placed on the throne by Hyder Ali as a tributary', '为海德尔·阿里立为纳贡之君')]:
    R(COO, None, en, zh, s, e, RAJ, sp=sp, ep=ep, cert=cert, lst=LO, src=EB2, x_en=xe, x_zh=xz)
R(COO, None, 'Vira Rajendra', '维拉·拉金德拉', 1788, 1790, RAJ, lst=LO, src=EB2, x_en='Dodda Vira Rajendra (Vira Raja), heir from 1780 in captivity; the row starts at the resumption (1788); raja under British protection to 1809', x_zh='多达·维拉·拉金德拉（维拉·拉贾），1780年起为在囚之继承人；本行始于恢复（1788年）；受英国保护为罗阇至1809年')
# Chitradurga (enwiki "Nayakas of Chitradurga")
LH = ('enwiki "Nayakas of Chitradurga"', '英文维基“奇特拉杜尔加纳亚卡”')
for en, zh, s, e, xe, xz in [
        ('Obanna Nayaka', '奥班纳·纳亚卡', 1588, 1602, 'Madakari Nayaka I', '马达卡里·纳亚卡一世'),
        ('Kasturi Rangappa Nayaka I', '卡斯图里·兰加帕·纳亚卡一世', 1602, 1652, '', ''),
        ('Madakari Nayaka II', '马达卡里·纳亚卡二世', 1652, 1674, '', ''),
        ('Obanna Nayaka II', '奥班纳·纳亚卡二世', 1674, 1675, 'assassinated by his chiefs', '为其首领所刺'),
        ('Shoora Kantha Nayaka', '舒拉·坎塔·纳亚卡', 1675, 1676, 'assassinated by his chiefs', '为其首领所刺'),
        ('Chikkanna Nayaka', '奇坎纳·纳亚卡', 1676, 1686, '', ''),
        ('Madakari Nayaka III', '马达卡里·纳亚卡三世', 1686, 1688, '', ''),
        ('Donne Rangappa Nayaka', '唐内·兰加帕·纳亚卡', 1688, 1689, '', ''),
        ('Bharamappa Nayaka', '巴拉马帕·纳亚卡', 1689, 1721, 'Bichchugatti Bharamanna Nayaka', '比楚加蒂·巴拉曼纳·纳亚卡'),
        ('Madakari Nayaka IV', '马达卡里·纳亚卡四世', 1721, 1748, '', ''),
        ('Kasturi Rangappa Nayaka II', '卡斯图里·兰加帕·纳亚卡二世', 1748, 1754, 'died without an heir; interregnum 1754–1758', '无嗣而卒；1754—1758年空位'),
        ('Madakari Nayaka V', '马达卡里·纳亚卡五世', 1758, 1779, 'died in Hyder Ali\'s captivity', '死于海德尔·阿里之囚中')]:
    R(CHI, None, en, zh, s, e, NAY, lst=LH, x_en=xe, x_zh=xz)
# Ramnad (enwiki "Kingdom of Ramnad", list of Sethupathi rulers; "Sethupathi" list differs)
LA = ('enwiki "Kingdom of Ramnad" (the "Sethupathi" list differs by a few years)', '英文维基“拉姆纳德王国”（“塞图帕蒂”王表相差数年）')
R(RAM, None, 'Raghunatha Kilavan Sethupathi', '罗古纳塔·基拉万·塞图帕蒂', RAM_S, 1710, SET, lst=LA, cert='disputed', x_en=('reigning from 1678; the row starts at the start of the polity (1702, S168 D5 a)' if A5 else 'the "Sethupathi" list: 1670–1708'), x_zh=('自1678年在位；本行始于政权起始（1702年，S168 D5 a）' if A5 else '“塞图帕蒂”王表：1670—1708年'))
for en, zh, s, e, xe, xz in [
        ('Muthu Vairavanatha Sethupathi I', '穆图·瓦伊拉瓦纳塔·塞图帕蒂一世', 1710, 1712, '', ''),
        ('Vijaya Raghunatha Sethupathi', '毗阇耶·罗古纳塔·塞图帕蒂', 1713, 1725, '', ''),
        ('Sundaresvara Raghunatha Sethupathi', '孙达雷斯瓦拉·罗古纳塔·塞图帕蒂', 1725, 1725, '', ''),
        ('Bavani Sangara Sethupathi', '巴瓦尼·桑加拉·塞图帕蒂', 1725, 1727, 'took the throne with Thanjavur\'s help', '借坦贾武尔之助得位'),
        ('Kumara Muthu Vijaya Raghunatha Sethupathi', '鸠摩罗·穆图·毗阇耶·罗古纳塔·塞图帕蒂', 1728, 1735, '', ''),
        ('Sivakumara Muthu Vijaya Raghunatha Sethupathi', '湿婆鸠摩罗·穆图·毗阇耶·罗古纳塔·塞图帕蒂', 1735, 1747, '', ''),
        ('Rakka Thevar Sethupathi', '拉卡·特瓦尔·塞图帕蒂', 1748, 1748, '', ''),
        ('Sella Muthu Vijaya Raghunatha Sethupathi', '塞拉·穆图·毗阇耶·罗古纳塔·塞图帕蒂', 1749, 1762, '', '')]:
    R(RAM, None, en, zh, s, e, SET, lst=LA, cert='disputed', x_en=xe, x_zh=xz)
R(RAM, None, 'Muthuramalinga Sethupathi', '穆图拉马林伽·塞图帕蒂', 1762, 1772, SET, lst=LA, cert='disputed', x_en='captured by the Nawab\'s and the Company\'s troops (1772); restored 1781–1795', x_zh='为纳瓦布与公司之军所俘（1772年）；1781—1795年复位')
if not A6:
    R(RAM, None, 'Muthuramalinga Sethupathi', '穆图拉马林伽·塞图帕蒂', 1781, 1795, SET, lst=LA, cert='disputed', x_en='restored (S168 D6 b); deposed by the Company (1795)', x_zh='复位（S168 D6 b）；为公司所废（1795年）')
for pid in BATCH:
    left = [r['ruler_id'] for r in d.rulers(pid) if r['ruler_id'] not in USED and int(r['ruler_id'][1:]) <= MAXR]
    assert not left, (pid, left)

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W):
    first = True
    for sp_ in d.spans(pid):
        a, b = max(int(s), int(sp_['start'])), min(int(e), int(sp_['end']))
        if a > b:
            continue
        kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision='circa', end_precision='circa').items() if v}
        d.add_attribute(pid, attr, val, role, start=a, end=b, is_primary=primary if first else 'false', source=src, **kw)
        first = False
def span_all(pid):
    sp_ = d.spans(pid)
    return int(sp_[0]['start']), int(sp_[-1]['end'])
ABS, DUAL = 'gov.mon.absolute', 'gov.mon.dual'
HIN, SUN = 'rel.hinduism', 'rel.sunni_islam'
KAN, TAM, TEL, MAR, PER, SKT = 'lang.kannada', 'lang.tamil', 'lang.telugu', 'lang.marathi', 'lang.persian', 'lang.sanskrit'
def basic(pid, seats, rels, langs, eths, gnote=('Hereditary kings', '世袭国王'), gov=None):
    s0, e0 = span_all(pid)
    for i, (gv, a, b, nen, nzh) in enumerate(gov or [(ABS, s0, e0, gnote[0], gnote[1])]):
        att(pid, 'government_type', gv, '', a, b, 'true' if i == 0 else 'false', nen, nzh)
    for kind, lst in (('capital', seats), ('religion', rels), ('language', langs), ('ethnic_group', eths)):
        for i, x in enumerate(lst):
            val, a, b, nen, nzh = x[:5]
            cert = x[5] if len(x) > 5 else 'probable'
            role = x[6] if len(x) > 6 else {'capital': 'seat', 'religion': 'official', 'language': 'official', 'ethnic_group': 'ruling'}[kind]
            att(pid, kind, val, role, a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
basic(KEL, ([('place.keladi', None, 1530, 'Keladi', '凯拉迪')] if not NY else []) + [('place.ikkeri', 1530 if not NY else None, 1640, 'Ikkeri', '伊克里'), ('place.bidanur', 1640, None, 'Bidanur (Bednur), from about 1640', '比达努尔（贝德努尔），约1640年起')],
      [(HIN, None, None, 'Virashaiva (Lingayat) Hindu kings who also endowed Vaishnava, Jain and Sringeri institutions', '维拉湿婆派（林伽派）印度教诸王，亦资助毗湿奴派、耆那教与斯林格里之机构')],
      [(KAN, None, None, 'Kannada', '卡纳达语'), (SKT, None, None, 'Sanskrit court literature', '梵语宫廷文学')], [('eth.kannadiga', None, None, 'the Keladi house (Vokkaliga, later Banajiga)', '凯拉迪家族（沃卡利加，后为巴纳吉加）')],
      gnote=('Hereditary nayakas (raja)', '世袭纳亚卡（罗阇）'))
basic(GIN, [('place.gingee_fort', None, None, 'Gingee', '金吉')], [(HIN, None, None, 'Hindu (Vaishnava) nayakas', '印度教（毗湿奴派）纳亚克')],
      [(TEL, None, None, 'Telugu court', '泰卢固语宫廷'), (TAM, None, None, 'Tamil, the language of the country', '泰米尔语，本地语言')], [('eth.telugu', None, None, 'the Balija house of Tubaki Krishnappa', '杜巴基·克里希纳帕之巴利加家族')],
      gnote=('Hereditary nayakas', '世袭纳亚克'))
basic(MAD, ([('place.madurai', None, 1616, 'Madurai', '马杜赖')] if True else []) + [('place.tiruchirappalli', 1616, 1634, 'Tiruchirappalli', '蒂鲁吉拉帕利'), ('place.madurai', 1635, 1665, 'Madurai (again from 1635)', '马杜赖（1635年起再为都）'), ('place.tiruchirappalli', 1665, None, 'Tiruchirappalli (again from 1665)', '蒂鲁吉拉帕利（1665年起再为都）')],
      [(HIN, None, None, 'Hindu nayakas (Meenakshi temple)', '印度教纳亚克（米纳克希神庙）')], [(TEL, None, None, 'Telugu court', '泰卢固语宫廷'), (TAM, None, None, 'Tamil', '泰米尔语')],
      [('eth.telugu', None, None, 'the Balija Nayaka house', '巴利加纳亚克家族')], gnote=('Hereditary nayakas', '世袭纳亚克'))
basic(TNY, [('place.thanjavur', None, None, 'Thanjavur', '坦贾武尔')], [(HIN, None, None, 'Hindu (Vaishnava) nayakas', '印度教（毗湿奴派）纳亚克')],
      [(TEL, None, None, 'Telugu court', '泰卢固语宫廷'), (SKT, None, None, 'Sanskrit', '梵语'), (TAM, None, None, 'Tamil', '泰米尔语')], [('eth.telugu', None, None, 'the Balija Nayaka house', '巴利加纳亚克家族')],
      gnote=('Hereditary nayakas', '世袭纳亚克'))
basic(MYS, ([('place.mysore', None, 1610, 'Mysore', '迈索尔')] if not A1 else []) + [('place.srirangapatna', 1610, None, 'Srirangapatna, from 1610', '斯里兰加帕特南，1610年起')],
      [(HIN, None, None, 'Hindu Wodeyar kings (Vaishnava and Shaiva); temples endowed under Hyder and Tipu too', '印度教沃德亚尔诸王（毗湿奴派与湿婆派）；海德尔与提普时亦资助神庙'),
       (SUN, 1761, None, 'Hyder Ali and Tipu Sultan', '海德尔·阿里与提普苏丹', 'probable', 'ruling')],
      [(KAN, None, None, 'Kannada', '卡纳达语'), (PER, 1761, None, 'Persian under Hyder Ali and Tipu Sultan', '海德尔·阿里与提普苏丹时之波斯语')],
      [('eth.kannadiga', None, None, 'the Wodeyar house', '沃德亚尔家族')],
      gov=[(ABS, MYS_S, 1761, 'Hereditary Wodeyar kings', '世袭沃德亚尔诸王'), (DUAL, 1761, 1799, 'Hyder Ali and Tipu Sultan ruling with Wodeyar kings as figureheads (to 1796)', '海德尔·阿里与提普苏丹以沃德亚尔诸王为傀儡统治（至1796年）')])
basic(TMR, [('place.thanjavur', None, None, 'Thanjavur', '坦贾武尔')], [(HIN, None, None, 'Hindu Bhonsle rajas', '印度教博斯莱诸罗阇')],
      [(MAR, None, None, 'Marathi (modi records)', '马拉地语（莫迪体档案）'), (TEL, None, None, 'Telugu court literature', '泰卢固语宫廷文学'), (TAM, None, None, 'Tamil', '泰米尔语')],
      [('eth.marathi', None, None, 'the Bhonsle house', '博斯莱家族')], gnote=('Hereditary rajas', '世袭罗阇'))
basic(CAR, [('place.arcot', None, 1765, 'Arcot', '阿尔果德'), ('place.madras', 1765, None, 'Chepauk palace, Madras, from about 1765', '马德拉斯切保克宫，约1765年起', 'disputed')],
      [(SUN, None, None, 'Sunni nawabs', '逊尼派纳瓦布')], [(PER, None, None, 'Persian', '波斯语'), ('lang.urdu', 1744, None, 'Urdu (Dakhni) at the Wallajah court', '瓦拉贾宫廷之乌尔都语（德干尼）', 'disputed')],
      [('eth.navayat', None, 1744, 'the Navayat house of Saadatullah Khan', '萨阿达图拉汗之纳瓦亚特家族'), ('eth.hindustani', 1744, None, 'the Wallajah house of Anwaruddin Khan', '安瓦鲁丁汗之瓦拉贾家族')],
      gnote=('Hereditary nawabs, confirmed by the Nizam', '世袭纳瓦布，经尼扎姆确认'))
basic(COO, [('place.haleri', None, 1681, 'Haleri', '哈莱里', 'disputed'), ('place.madikeri', 1681, None, 'Madikeri (Mercara), from 1681', '马迪凯里（默卡拉），1681年起')],
      [(HIN, None, None, 'Lingayat Hindu rajas over the Kodavas', '统治科达瓦人之林伽派印度教罗阇')], [(KAN, None, None, 'Kannada', '卡纳达语')],
      [('eth.kannadiga', None, None, 'the Haleri house, a branch of the Keladi family', '哈莱里家族，凯拉迪家族之一支')], gnote=('Hereditary rajas', '世袭罗阇'))
basic(CHI, [('place.chitradurga', None, None, 'Chitradurga', '奇特拉杜尔加')], [(HIN, None, None, 'Hindu nayakas', '印度教纳亚卡')], [(KAN, None, None, 'Kannada', '卡纳达语')],
      [('eth.kannadiga', None, None, 'the Bedar (Beda) Nayaka house', '贝达尔（贝达）纳亚卡家族')], gnote=('Hereditary nayakas', '世袭纳亚卡'))
basic(RAM, [('place.ramanathapuram', None, None, 'Ramanathapuram (from Kilavan Sethupathi; Pogalur before)', '拉马纳塔普拉姆（自基拉万·塞图帕蒂起；此前为波加卢尔）')],
      [(HIN, None, None, 'Hindu Sethupathis, guardians of the Rameswaram pilgrimage', '印度教塞图帕蒂，拉梅斯沃勒姆朝圣之守护者')], [(TAM, None, None, 'Tamil', '泰米尔语')],
      [('eth.tamil', None, None, 'the Maravar house of the Sethupathis', '塞图帕蒂之马拉瓦尔家族')], gnote=('Hereditary Sethupathis', '世袭塞图帕蒂'))

# ------------------------------------------------------------------ 7. events (§4a)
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
        out.append((pid, role, mark))
    if not any(p in BATCH for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable'); kw.setdefault('start_precision', 'circa'); kw.setdefault('end_precision', 'circa')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def lk(eid, pid, role, mark):
    s_, e_ = int(d.event(eid)['start']), int(d.event(eid)['end'] or d.event(eid)['start'])
    if _in(pid, s_, e_):
        d.link_event(eid, pid, role, mark if (not mark or _ok_mark(pid, mark, s_, e_)) else '', source=W)
EVS = []
E = EVS.append
# existing events checked and linked: E02094 (Talikota: the start of the nayak kingdoms under D2 a), E02095 (Toppur)
for pid in (KEL, GIN, MAD, TNY) + ((MYS,) if not A1 else ()):
    lk('E02094', pid, 'affected', 'start')
lk('E02095', MAD, 'party', '')
lk('E02095', GIN, 'party', 'phase')
lk('E02095', TNY, 'party', '')
E(ev('Raja Wodeyar\'s capture of Srirangapatna', '拉贾·沃德亚尔取斯里兰加帕特南', 'evt.invasion', 1610, 1610, [(MYS, 'party', 'start' if A1 else 'phase'), (VIJ, 'affected', '')],
     'Raja Wodeyar I of Mysore ousted Tirumala, the Vijayanagara viceroy at Srirangapatna, and made the island fortress his capital (EB 1911: the foundation of the present state).', '迈索尔之拉贾·沃德亚尔一世逐毗奢耶那伽罗驻斯里兰加帕特南总督提卢摩罗，以此岛堡为都（《大英百科全书》1911年版：今邦之奠基）。', src=EB2))
E(ev('Bijapur siege of Srirangapatna (1638)', '比贾布尔围攻斯里兰加帕特南（1638年）', 'evt.siege', 1638, 1638, [(MYS, 'party', ''), (BIJ, 'party', '')],
     'The Bijapur army under Ranadullah Khan, with its Maratha subordinates, besieged Srirangapatna and was repulsed by Kanthirava Narasaraja I.', '拉纳杜拉汗所率比贾布尔军及其马拉塔部属围攻斯里兰加帕特南，为坎提拉瓦·纳拉萨拉贾一世击退。'))
E(ev('Bijapur conquest of Gingee', '比贾布尔征服金吉', 'evt.invasion', 1649, 1649, [(GIN, 'affected', 'end'), (BIJ, 'party', '')],
     'The Bijapur army took the fortress of Gingee, ending the line of the Gingee Nayakas.', '比贾布尔军攻取金吉要塞，金吉纳亚克世系告终。', certainty='disputed'))
E(ev('Shivappa Nayaka\'s conquest of the Kanara forts', '湿婆帕·纳亚卡征服卡纳拉诸堡', 'evt.war', 1652, 1654, [(KEL, 'party', '')],
     'Shivappa Nayaka captured the Portuguese forts of the Kanara coast (Mangalore, Honnavar, Basrur and others), ending Portuguese political power there.', '湿婆帕·纳亚卡攻取卡纳拉海岸之葡萄牙诸堡（门格洛尔、霍纳瓦尔、巴斯鲁尔等），终结葡萄牙人在此之政治势力。', certainty='disputed'))
E(ev('Madurai conquest of Thanjavur (1673)', '马杜赖征服坦贾武尔（1673年）', 'evt.invasion', 1673, 1673, [(TNY, 'affected', 'end'), (MAD, 'party', '')],
     'Chokkanatha Nayaka of Madurai took Thanjavur; Vijaya Raghava Nayaka and his family died in the fall of the city, and a Madurai nominee was installed.', '马杜赖之乔卡那陀·纳亚卡取坦贾武尔；毗阇耶·罗伽婆·纳亚卡及其家族死于城破，马杜赖所举者被立。', **EX))
E(ev('Maratha conquest of Thanjavur', '马拉塔征服坦贾武尔', 'evt.invasion', 1674, 1676, [(TMR, 'party', 'start'), (MAD, 'affected', ''), (BIJ, 'party', '')],
     'Venkoji, the Bijapur general, expelled Madurai\'s nominee from Thanjavur (1674) and, breaking with Bijapur, crowned himself king (1676) (EB 1911).', '比贾布尔将领文科吉逐马杜赖所立者出坦贾武尔（1674年），并与比贾布尔决裂，自行加冕为王（1676年）（《大英百科全书》1911年版）。', src=EB2))
E(ev('Battle of Dodderi', '多德里之战', 'evt.battle', 1695, 1695, [(CHI, 'party', ''), (MRT, 'party', ''), (MUG, 'affected', '')],
     'Bharamappa Nayaka of Chitradurga joined the Maratha generals Santaji Ghorpade and Dhanaji Jadhav against the Mughal army of Qasim Khan at Dodderi.', '奇特拉杜尔加之巴拉马帕·纳亚卡联合马拉塔将领桑塔吉·戈尔帕德与丹纳吉·贾达夫，于多德里对抗卡西姆汗之莫卧儿军。', certainty='disputed', **EX))
E(ev('Kilavan Sethupathi\'s war with Madurai (1702)', '基拉万·塞图帕蒂与马杜赖之战（1702年）', 'evt.war', 1702, 1702, [(RAM, 'party', 'start' if A5 else ''), (MAD, 'affected', '')],
     'Raghunatha Kilavan Sethupathi defeated the army sent by Rani Mangammal and threw off the suzerainty of the Madurai Nayaks over the Marava country.', '罗古纳塔·基拉万·塞图帕蒂击败曼伽玛尔王后所遣之军，摆脱马杜赖纳亚克对马拉瓦地区之宗主权。', certainty='disputed'))
E(ev('Secession of Sivaganga', '锡瓦甘加分立', 'evt.partition', 1730, 1730, [(RAM, 'affected', 'phase')],
     'The palegar of Nalkottai, Sasivarna Thevar, took two-fifths of the kingdom of Ramnad and founded the separate Sivaganga kingdom (1730; enwiki gives 1725 for the invasion).', '纳尔科泰之波利加尔萨西瓦尔纳·特瓦尔取拉姆纳德王国五分之二，建立独立之锡瓦甘加王国（1730年；英文维基作1725年入侵）。', certainty='disputed'))
E(ev('Chanda Sahib\'s conquest of Madurai', '钱达·萨希布征服马杜赖', 'evt.invasion', 1736, 1736, [(MAD, 'affected', 'end'), (CAR, 'party', '')],
     'Chanda Sahib, for the nawab Dost Ali, took Tiruchirappalli and Madurai from Rani Meenakshi, ending the Madurai Nayak dynasty (EB 1911: about 1736).', '钱达·萨希布为纳瓦布多斯特·阿里自米纳克希王后手中取蒂鲁吉拉帕利与马杜赖，马杜赖纳亚克王朝告终（《大英百科全书》1911年版：约1736年）。', src=EB2))
E(ev('Battle of Damalcherry', '达马尔切里之战', 'evt.battle', 1740, 1740, [(CAR, 'affected', ''), (MRT, 'party', '')],
     'The Maratha army under Raghoji Bhonsle defeated and killed the nawab Dost Ali Khan in the Damalcherry pass, then took Arcot and Tiruchirappalli.', '拉戈吉·博斯莱所率马拉塔军于达马尔切里山口败杀纳瓦布多斯特·阿里汗，继取阿尔果德与蒂鲁吉拉帕利。', **EX))
E(ev('Battle of Ambur', '安布尔之战', 'evt.battle', 1749, 1749, [(CAR, 'affected', '')],
     'Chanda Sahib and Muzaffar Jang, with French troops, defeated and killed the nawab Anwaruddin Khan, opening the Second Carnatic War.', '钱达·萨希布与穆扎法尔·詹格借法军败杀纳瓦布安瓦鲁丁汗，揭开第二次卡纳蒂克战争。', **EX))
E(ev('Siege of Arcot', '阿尔果德之围', 'evt.siege', 1751, 1751, [(CAR, 'party', '')],
     'Robert Clive seized Arcot for Muhammad Ali and held it for fifty days against Chanda Sahib\'s son, turning the war of succession.', '罗伯特·克莱武为穆罕默德·阿里夺取阿尔果德，抵御钱达·萨希布之子五十日，扭转继承战争。', **EX))
E(ev('Treaty of Paris (1763)', '《巴黎条约》（1763年）', 'evt.treaty', 1763, 1763, [(CAR, 'affected', 'phase')],
     'The peace that ended the Seven Years\' War recognised Muhammad Ali Khan Wallajah as nawab of the Carnatic.', '结束七年战争之和约承认穆罕默德·阿里汗·瓦拉贾为卡纳蒂克纳瓦布。', **EX))
E(ev('Hyder Ali\'s seizure of power in Mysore', '海德尔·阿里于迈索尔夺权', 'evt.coup', 1761, 1761, [(MYS, 'party', 'phase')],
     'Hyder Ali, the commander of the Mysore army, overthrew the minister Khande Rao and the Dalavai Nanjaraja and took control of the state, keeping the Wodeyar king as a figurehead.', '迈索尔军统帅海德尔·阿里推翻大臣坎德·拉奥与达拉瓦伊南贾拉贾，控制国家，保留沃德亚尔国王为傀儡。', certainty='disputed'))
E(ev('Hyder Ali\'s capture of Bidanur', '海德尔·阿里取比达努尔', 'evt.invasion', 1763, 1763, [(KEL, 'affected', 'end'), (MYS, 'party', '')],
     'Hyder Ali took Bidanur (Bednur), the capital of the Keladi kingdom, with a plunder said to be twelve millions (EB 1911), and annexed the kingdom.', '海德尔·阿里取凯拉迪王国之都比达努尔（贝德努尔），所掠据称达一千二百万（《大英百科全书》1911年版），并吞并其国。', src=EB2, **EX))
E(ev('First Anglo-Mysore War', '第一次英迈战争', 'evt.war', 1767, 1769, [(MYS, 'party', ''), (CAR, 'party', '')],
     'Hyder Ali fought the Company, the Nizam and the nawab of the Carnatic, reached the outskirts of Madras and dictated the Treaty of Madras (1769).', '海德尔·阿里与公司、尼扎姆及卡纳蒂克纳瓦布交战，兵临马德拉斯城郊，迫订《马德拉斯条约》（1769年）。', **EX))
E(ev('Capture of Ramnad (1772)', '攻取拉姆纳德（1772年）', 'evt.invasion', 1772, 1772, [(RAM, 'affected', 'end' if A6 else ''), (CAR, 'party', '')],
     'The troops of the Nawab of Arcot and the Company took Ramnad and carried off the young Muthuramalinga Sethupathi; Sivaganga was taken in the same campaign.', '阿尔果德纳瓦布与公司之军攻取拉姆纳德，掳年幼之穆图拉马林伽·塞图帕蒂；同一战役中锡瓦甘加亦被攻取。', certainty='disputed'))
E(ev('Siege of Thanjavur (1773)', '坦贾武尔之围（1773年）', 'evt.siege', 1773, 1773, [(TMR, 'affected', 'end'), (CAR, 'party', '')],
     'The Nawab\'s and the Company\'s troops besieged and took Thanjavur and deposed Thuljaji; the Court of Directors ordered his restoration in 1776.', '纳瓦布与公司之军围攻并取坦贾武尔，废图尔贾吉；1776年董事会令其复位。', **EX))
E(ev('Hyder Ali\'s capture of Chitradurga', '海德尔·阿里取奇特拉杜尔加', 'evt.siege', 1779, 1779, [(CHI, 'affected', 'end'), (MYS, 'party', '')],
     'After earlier sieges (1760, 1770), Hyder Ali took Chitradurga and imprisoned Madakari Nayaka V at Srirangapatna, where he died.', '经此前之围攻（1760年、1770年），海德尔·阿里取奇特拉杜尔加，囚马达卡里·纳亚卡五世于斯里兰加帕特南，其卒于囚中。', **EX))
E(ev('Mysore annexation of Coorg (1780)', '迈索尔吞并库尔格（1780年）', 'evt.annexation', 1780, 1780, [(COO, 'affected', 'end'), (MYS, 'party', '')],
     'On Linga Raja\'s death Hyder Ali interned his sons and installed a Brahman governor with a Muslim garrison at Mercara (EB 1911).', '林伽·拉贾卒，海德尔·阿里拘禁其诸子，于默卡拉设婆罗门总督与穆斯林驻军（《大英百科全书》1911年版）。', src=EB2, **EX))
E(ev('Battle of Pollilur (1780)', '波利卢尔之战（1780年）', 'evt.battle', 1780, 1780, [(MYS, 'party', ''), (CAR, 'affected', '')],
     'Hyder Ali and Tipu destroyed Colonel Baillie\'s Company force at Pollilur in the Second Anglo-Mysore War, the Company\'s worst defeat in India to that time.', '第二次英迈战争中，海德尔·阿里与提普于波利卢尔全歼贝利上校之公司军，为公司在印度迄当时最惨重之败。', **EX))
E(ev('Campbell\'s treaty with the Nawab of Arcot', '坎贝尔与阿尔果德纳瓦布之条约', 'evt.treaty', 1787, 1787, [(CAR, 'party', 'end' if A4 else '')],
     'Sir Archibald Campbell\'s treaty of 24 February 1787: the Nawab paid nine lakhs of pagodas a year for the Company\'s defence of his territories, and the Company conducted the negotiations touching the Carnatic (BL IOR catalogue).', '1787年2月24日阿奇博尔德·坎贝尔爵士之条约：纳瓦布每年付九拉克帕戈达以由公司防卫其领土，凡涉卡纳蒂克之交涉由公司进行（大英图书馆印度事务部档案目录）。', src=W + ';' + BLS, **EX))
E(ev('Coorg rising of 1788', '1788年库尔格起事', 'evt.revolt', 1788, 1788, [(COO, 'party', 'start'), (MYS, 'affected', '')],
     'Vira Rajendra escaped from Periyapatna with his family, led the Coorgs in revolt and drove Tipu\'s garrisons out of Coorg (EB 1911).', '维拉·拉金德拉携家人自佩里亚帕特纳出逃，率库尔格人起事，将提普之驻军逐出库尔格（《大英百科全书》1911年版）。', src=EB2))
E(ev('Coorg treaty with the Company (1790)', '库尔格与公司之条约（1790年）', 'evt.treaty', 1790, 1790, [(COO, 'party', 'end')],
     'On 26 October 1790 Vira Rajendra made a treaty with the Company, which brought Coorg under British protection; Coorg was included in the cessions forced on Tipu in 1792 (EB 1911).', '1790年10月26日维拉·拉金德拉与公司订约，库尔格受英国保护；1792年库尔格列入迫令提普割让之地（《大英百科全书》1911年版）。', src=EB2, start_month=10, start_day=26, **EX))
E(ev('Third Anglo-Mysore War', '第三次英迈战争', 'evt.war', 1790, 1792, [(MYS, 'party', ''), (CAR, 'party', ''), (COO, 'party', '')],
     'Cornwallis, with the Marathas and the Nizam, besieged Srirangapatna; by the Treaty of Seringapatam (1792) Tipu ceded half of his dominions.', '康沃利斯联合马拉塔与尼扎姆围攻斯里兰加帕特南；依《塞林伽巴丹条约》（1792年）提普割让其半壁。', **EX))
E(ev('Siege of Srirangapatna (1799)', '斯里兰加帕特南之围（1799年）', 'evt.siege', 1799, 1799, [(MYS, 'affected', 'end')],
     'In the Fourth Anglo-Mysore War the Company\'s army stormed Srirangapatna on 4 May 1799; Tipu Sultan was killed and the Wodeyar house was restored under a subsidiary alliance.', '第四次英迈战争中公司之军于1799年5月4日攻破斯里兰加帕特南；提普苏丹战死，沃德亚尔家族在附属同盟下复位。', src=EB2, start_month=5, start_day=4, **EX))
if not A3:
    E(ev('Restoration of Thuljaji (1776)', '图尔贾吉复位（1776年）', 'evt.restoration', 1776, 1776, [(TMR, 'party', 'start')],
         'The Court of Directors ordered the restoration of Thuljaji, on condition of housing a Company subsidiary garrison.', '董事会令图尔贾吉复位，以其接纳公司附属驻军为条件。', **EX))
if not A6:
    E(ev('Restoration of Muthuramalinga Sethupathi (1781)', '穆图拉马林伽·塞图帕蒂复位（1781年）', 'evt.restoration', 1781, 1781, [(RAM, 'party', 'start')],
         'Muthuramalinga Sethupathi was restored to Ramnad under the Nawab and the Company.', '穆图拉马林伽·塞图帕蒂在纳瓦布与公司之下复位拉姆纳德。', certainty='disputed'))
if not A4:
    E(ev('Cornwallis\'s treaty with the Nawab of Arcot', '康沃利斯与阿尔果德纳瓦布之条约', 'evt.treaty', 1792, 1792, [(CAR, 'party', 'end')],
         'Lord Cornwallis\'s treaty of 12 July 1792 gave the Company the management of the Carnatic in time of war (BL IOR catalogue).', '1792年7月12日康沃利斯勋爵之条约予公司战时管理卡纳蒂克之权（大英图书馆印度事务部档案目录）。', src=W + ';' + BLS, **EX))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Tenkasi Pandyas', '滕卡西潘地亚', 1422, 1618, 'i5_v3', VIJ,
   'The later Pandya princes at Tenkasi and Tirunelveli from Sadaavarman Parakrama Pandya (1422) to Varagunarama Pandya (to 1618): enwiki calls them independent from 1422 to 1499 but also says that all of them were under the Vijayanagara Empire and paid it tribute; their reigns overlap as co-rulers and no war or treaty of their own can be dated from the sources read (S159 test; S168)',
   '自萨达瓦尔曼·帕拉克拉马·潘地亚（1422年）至瓦拉古纳拉马·潘地亚（至1618年）之滕卡西与蒂鲁内尔维利后期潘地亚诸王：英文维基称其1422至1499年独立，然亦称彼等皆处毗奢耶那伽罗帝国之下并向其纳贡；其在位年代以共治而重叠，据所读资料无法确定其自主战和之年代（S159检验；S168）')
XC('Pudukkottai (Tondaiman)', '普杜科泰（通代曼）', 1686, 1801, 'filter', RAM,
   'The Tondaiman chiefs of Pudukkottai, a feudatory of Ramnad from Raghunatha Raya Tondaiman (1686), allies of the Company in the Carnatic Wars rewarded with a grant of territory (EB 1911): a palegar holding no lesser palegars, below the palegar filter (R3 a, F3) (S151 C158 test; S168)',
   '普杜科泰之通代曼首领：自罗古纳塔·拉亚·通代曼（1686年）起为拉姆纳德之藩属，卡纳蒂克战争中为公司盟友并获赐地（《大英百科全书》1911年版）：未统辖较小波利加尔之波利加尔，未达波利加尔筛选（R3 a，F3）（S151 C158检验；S168）', src=EB2)
XC('Sivaganga', '锡瓦甘加', 1730, 1801, 'filter', RAM,
   'The Marava kingdom of Sivaganga, carved out of Ramnad by the palegar of Nalkottai (1730), taken by the Nawab and the Company (1772–1773), recovered by Rani Velu Nachiyar with Hyder Ali (1780) and annexed after the Marudu rising (1801): a palegar house holding no lesser palegars (R3 a, F3), and from 1780 a client of Mysore (S151 C158 test; S168)',
   '锡瓦甘加之马拉瓦王国，纳尔科泰波利加尔自拉姆纳德析出（1730年），为纳瓦布与公司所取（1772—1773年），韦卢·纳奇亚尔王后借海德尔·阿里之力收复（1780年），马鲁杜起事后被吞并（1801年）：未统辖较小波利加尔之波利加尔家族（R3 a，F3），1780年起为迈索尔之附庸（S151 C158检验；S168）')
XC('Nawabs of Kurnool, Cuddapah, Savanur and Banganapalle', '库尔努尔、卡达帕、萨瓦努尔与班加纳帕莱之纳瓦布', 1686, 1800, 'i5_v3', HYD,
   'Afghan and Pathan nawabs of the Mughal Deccan: Kurnool and Cuddapah under the Nizam of Hyderabad, Savanur between Bijapur\'s successors, the Marathas and Mysore (attacked by Hyder Ali in 1763 and Tipu in 1786), Banganapalle an estate granted by Aurangzeb and regranted by the Nizam (1764); none made war and treaties on its own account in the sources read (S151 C174 test; S168)',
   '莫卧儿德干之阿富汗与帕坦纳瓦布：库尔努尔与卡达帕处海得拉巴尼扎姆之下，萨瓦努尔处比贾布尔之后继者、马拉塔与迈索尔之间（1763年遭海德尔·阿里、1786年遭提普攻击），班加纳帕莱为奥朗则布所赐、尼扎姆重赐（1764年）之领地；据所读资料皆无自主战和（S151 C174检验；S168）', src=EB2)
XC('Other Karnataka and Tamil palegars', '卡纳塔克与泰米尔其他波利加尔', 1565, 1801, 'filter', MAD,
   'The 72 palayams of the Madurai Nayaks (Panchalankurichi, Ettayapuram and others) and the Karnataka chiefs of the Vijayanagara successor age (Belur, Ummattur, Yelahanka, Sugatur, Harati and others): F1 applies, and only Mysore, Chitradurga and Ramnad pass F3 by holding lesser palegars (R3 a) (S151 C156; S168)',
   '马杜赖纳亚克之七十二帕拉亚姆（潘查兰库里奇、埃泰亚普拉姆等）及毗奢耶那伽罗后继时代之卡纳塔克首领（贝卢尔、乌马图尔、耶拉汉卡、苏加图尔、哈拉蒂等）：适用F1，仅迈索尔、奇特拉杜尔加与拉姆纳德以统辖较小波利加尔而通过F3（R3 a）（S151 C156；S168）')

# ------------------------------------------------------------------ 9. flags (§7c, strict): none recorded (see notes/scripts/s168_flag_check.py)

# ------------------------------------------------------------------ 10. administrations (W10)
AD = [('Mysore under British protection', '英国保护下之迈索尔', 'protectorate', 1799, 1947, UK, MYS, 'probable',
       'The Kingdom of Mysore\'s nominal continuation (native polity P00690): Krishnaraja Wodeyar III restored by the Company under a subsidiary alliance (1799), under British commissioners 1831–1881, the princely state to Indian independence (S168).',
       '迈索尔王国之名义延续（本土政权P00690）：公司在附属同盟下复立克里希纳拉贾·沃德亚尔三世（1799年），1831—1881年由英国专员治理，至印度独立为土邦（S168）。'),
      ('Mysore State under the Dominion of India', '印度自治领下之迈索尔邦', 'protectorate', 1947, 1950, DOM, MYS, 'probable',
       'The princely state between its accession to the Dominion of India (1947) and the Constitution of India (26 January 1950) (S168).', '加入印度自治领（1947年）至印度宪法生效（1950年1月26日）间之土邦（S168）。'),
      ('Coorg under British protection', '英国保护下之库尔格', 'protectorate', 1790, 1834, UK, COO, 'probable',
       'The Kingdom of Coorg\'s nominal continuation (native polity ' + COO + '): the rajas under the treaty of 1790 until the Coorg War (1834) (S168).', '库尔格王国之名义延续（本土政权' + COO + '）：依1790年条约之诸罗阇，至库尔格战争（1834年）（S168）。'),
      ('Coorg Province (British India)', '库尔格省（英属印度）', 'colony', 1834, 1947, UK, '', 'probable',
       'Coorg annexed after the Coorg War (1834) and governed as a chief commissioner\'s province until Indian independence (S168).', '库尔格战争（1834年）后被吞并，作为首席专员省治理至印度独立（S168）。'),
      ('Madras Presidency', '马德拉斯管区', 'colony', 1795, 1947, UK, '', 'probable',
       'The East India Company\'s and then the Crown\'s presidency of Fort St George, here from the Company\'s takeover of Ramnad (1795), with the Tanjore district (1799) and the Carnatic (1801), to Indian independence (S168; older Company lands in B14b and later batches).',
       '东印度公司及其后英王之圣乔治堡管区，此处自公司接管拉姆纳德（1795年）起计，并入坦焦尔县（1799年）与卡纳蒂克（1801年），至印度独立（S168；更早之公司领地见B14b及后续批次）。'),
      ('Carnatic under British protection', '英国保护下之卡纳蒂克', 'protectorate', CAR_E, 1801, UK, CAR, 'probable',
       'The Carnatic Sultanate\'s nominal continuation (native polity P00864): the nawab under the treaty of ' + ('1787' if A4 else '1792') + ' until the transfer of the country by the treaty of 31 July 1801 (S168 D4).',
       '卡纳蒂克苏丹国之名义延续（本土政权P00864）：依' + ('1787' if A4 else '1792') + '年条约之纳瓦布，至1801年7月31日条约移交其地（S168 D4）。')]
if A3:
    AD += [('Tanjore under the Nawab of Arcot', '阿尔果德纳瓦布治下之坦焦尔', 'military_occupation', 1773, 1776, CAR + ';' + UK, TMR, 'probable',
            'Thanjavur held by the Nawab of Arcot with the Company\'s troops after the siege of 1773 (S168 D3 a).', '1773年之围后阿尔果德纳瓦布以公司军队据有坦贾武尔（S168 D3 a）。'),
           ('Tanjore under British protection', '英国保护下之坦焦尔', 'protectorate', 1776, 1799, UK, TMR, 'disputed',
            'The Thanjavur Maratha Kingdom\'s nominal continuation (native polity P00848): Thuljaji restored with a Company subsidiary garrison (1776), the treaty of 1787, until the cession of 1799 (S168 D3 a).',
            '坦贾武尔马拉塔王国之名义延续（本土政权P00848）：图尔贾吉以公司附属驻军为条件复位（1776年），1787年条约，至1799年让渡（S168 D3 a）。')]
else:
    AD.append(('Tanjore under the Nawab of Arcot', '阿尔果德纳瓦布治下之坦焦尔', 'military_occupation', 1773, 1776, CAR + ';' + UK, TMR, 'probable',
               'The gap of the Thanjavur Maratha Kingdom: Thanjavur held by the Nawab of Arcot with the Company\'s troops (S168 D3 b).', '坦贾武尔马拉塔王国之中断：阿尔果德纳瓦布以公司军队据有坦贾武尔（S168 D3 b）。'))
if A6:
    AD.append(('Ramnad under the Nawab of Arcot', '阿尔果德纳瓦布治下之拉姆纳德', 'protectorate', 1781, 1795, CAR + ';' + UK, RAM, 'disputed',
               'The Kingdom of Ramnad\'s nominal continuation (native polity ' + RAM + '): Muthuramalinga Sethupathi restored by the Nawab (1781) until the Company deposed him (1795); 1772–1781 the land was held by the Carnatic itself (S168 D6 a).',
               '拉姆纳德王国之名义延续（本土政权' + RAM + '）：纳瓦布复立穆图拉马林伽·塞图帕蒂（1781年），至公司废之（1795年）；1772—1781年其地由卡纳蒂克直接据有（S168 D6 a）。'))
for name_en, name_zh, typ, s, e, adm, native, cert, note_en, note_zh in AD:
    kw = dict(native_polity_id=native) if native else {}
    d.add_administration(name_en=name_en, name_zh=name_zh, type=typ, start=s, end=e, admin_polity_ids=adm, present_day_codes='IND', certainty=cert,
                         source=EB2, note_en=note_en, note_zh=note_zh, **kw)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16)
for pid, nm, qid, en, zh in [
        (MAD, 'Nayaks of Madurai', 'Q1530838', 'Snapshots 1529–1737 (about 48,000 km² throughout)', '快照1529—1737年（始终约48,000平方公里）'),
        (TNY, 'Nayaks of Thanjavur', 'Q1588434', 'Snapshots 1534–1676 (about 14,700 km²)', '快照1534—1676年（约14,700平方公里）'),
        (MYS, 'Kingdom of Mysore', 'Q266923', 'Snapshots 1572–1799 (18,000 km² to 1672, about 91,000 km² from 1673; Hyder Ali\'s conquests not drawn)', '快照1572—1799年（1672年前18,000平方公里，1673年起约91,000平方公里；未绘海德尔·阿里之征服）'),
        (TMR, 'Thanjavur Maratha Kingdom', 'Q3530610', 'Snapshots 1677–1799 (about 14,300–14,700 km²)', '快照1677—1799年（约14,300—14,700平方公里）'),
        (CAR, 'Carnatic Sultanate', 'Q3277580', 'Snapshots 1713–1802 (84,000 km² to 1737, 124,000 km² 1738–1799)', '快照1713—1802年（1737年前84,000平方公里，1738—1799年124,000平方公里）')]:
    d.set_crosswalk(pid, nm, relation='same', wikidata=qid, note_en=en, note_zh=zh, source='cliopatria')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchor compared: #6 Western Qin (typical small state)
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(RATE[pid]), (pid, len(rows), len(RATE[pid]))
    for (sid, s, e), gr in zip(rows, RATE[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=EB2, rated_on=DATE, **f)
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
