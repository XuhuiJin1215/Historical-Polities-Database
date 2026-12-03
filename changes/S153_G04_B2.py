"""S153 — S3-G04-B2: western janapadas, Kalinga, the Satavahanas and the Tamil crowns. PROPOSED 2026-11-14.
Report notes/sessions/2026-11-14-S153-G04-B2.md. Template: changes/S152_G04_B1.py. South Asia Rules R1–R7 a (standards v1.49).

Batch (14 legacy polities, no adds under the recommendations): Matsya (P00025), Kuru (P00032), Cedī (P00034), Panchala (P00036),
Gandhara (P00072), Asmaka (P00074), Avanti (P00075), Surasena (P00076), Kamboja (P00086), the Mahameghavahana dynasty
(P00132), the Satavahana dynasty (P00134), the Early Pandyan kingdom (P00099), the Early Cholas (P00110) and the Early Cheras
(P00115). Record: the Kalabhra dynasty (i4, S151 C049). Fetch fix (W8): place.kosambi (S152 request hit a disambiguation page).
No administrations (W10): the batch's land passes from polity to polity, and the Achaemenid satrapies are counted to the empire.

Switches (recommendation first; see the report):
  D1 Janapada spans: 'a' the S152 D1 reading: start at the earliest date the sources give for the first datable king (or for
                  the text naming him), else at the Aṅguttara list (c. 600 BCE); end at the conquest: Matsya c. 600–345, Cedī
                  c. 600–400, Panchala c. 900–345, Asmaka c. 600–345, Avanti c. 546–400, Surasena c. 600–345, Kamboja c. 600–530
                  (Kuru c. 1200–345 and Gandhara c. 700–518 unchanged) | 'b' the same ends, the legacy starts kept.
  D2 Kuru:        'a' one polity from the Vedic kingdom to the Nanda conquest (c. 1200–345) | 'b' split: the Vedic Kuru kingdom
                  added (c. 1200–800, to its defeat by the Śālvas and the shift to Pañcāla), P00032 kept as the Kuru of the
                  Mahājanapada list (c. 600–345, a gaṇa under a king-consul).
  D3 Kalinga end: 'a' the Mahameghavahana dynasty ends c. 100 CE (after Kudepasiri and the Sada kings, before Kalinga appears in
                  Gautamiputra Satakarni's realm) | 'b' legacy end 350 (the Meghas of South Kosala treated as a continuation).
  D4 Satavahana chronology: 'a' the early kings by Ray (before 100 – c. 25 BCE) and Gautamiputra 106–130 onward (Nahapana's
                  Saka-era year 46 = 124 CE his 18th year: Raychaudhuri), i.e. the legacy rows | 'b' Ray's list throughout
                  (Gautamiputra c. 86–110, Yajna Sri c. 152–181).
  D5 Tamil crowns' tier: 'a' B → A by the midpoint test (Ashoka's Rock Edicts II and XIII, c. 257 BCE, name the Cholas, Pandyas
                  and Keralaputras; Megasthenes the Pandyan kingdom) | 'b' keep tier B.

Run from the repo root:  python changes/S153_G04_B2.py   then  python scripts/validate.py
"""
import os, sys, csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5')
SW = {k: os.environ.get(f'S153_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4, A5 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S153')
DATE = '2026-11-14'
W = 'enwiki'
SA = 'reg.south_asia'
MAT, KUR, CED, PCH, GAN, ASM, AVA, SUR, KAM = ('P00025', 'P00032', 'P00034', 'P00036', 'P00072', 'P00074', 'P00075', 'P00076', 'P00086')
KAL, SAT, PDY, CHO, CHE = 'P00132', 'P00134', 'P00099', 'P00110', 'P00115'
LEGACY14 = (MAT, KUR, CED, PCH, GAN, ASM, AVA, SUR, KAM, KAL, SAT, PDY, CHO, CHE)
JAN = (MAT, KUR, CED, PCH, GAN, ASM, AVA, SUR, KAM)
TAMIL = (PDY, CHO, CHE)
ACH, SHA, NAN, VAT, KSH, WSA, ROM = 'P00085', 'P00092', 'P00102', 'P00081', 'P01372', 'P00149', 'P00142'

# ------------------------------------------------------------------ sources
for args in [
        ('raychaudhuri_avanti', 'H. Raychaudhuri, Political History of Ancient India (University of Calcutta, 1950 ed., read at jainqq.org): Avanti, the Pradyotas and Śiśunāga (pp. 145–146, 220–221), the Nanda dominions (p. 234), the date of Gautamiputra Satakarni (p. 524)', 'https://jainqq.org/explore/032292/249', DATE,
         'Read: Pulika placed his son Pradyota on the throne of Avanti; in the fourth century BCE Avanti formed an integral part of the Magadhan Empire; Śiśunāga destroyed the glory of the Pradyota dynasty in the time of Avantivardhana (successors Gopāla, Pālaka, Viśākha, Āryaka); the Purāṇas name the Kurus, Pañcālas, Śūrasenas and Aśmakas among the peoples subdued by Mahāpadma Nanda; the conquest of Nāsik by Gautamiputra took place some time after 78 + 46 = 124 CE and his accession after 124 − 18 = 106 CE'),
        ('ashoka_re2', 'Ashoka, Rock Edicts II and XIII (Girnar, Shahbazgarhi and other versions; E. Hultzsch, Inscriptions of Asoka, 1925; Epigraphia Indica translations read at jainqq.org and puratattva.in)', 'https://jainqq.org/explore/032586/34', DATE,
         'Read: Rock Edict II names among the king\'s frontier neighbours the Choḍas, the Pāṃḍiyas, the Satiyaputa and the Keralaputa, as far as Tambapaṃni; Rock Edict XIII names the Cholas and Pandyas among the lands of the victory of dhamma (c. 257–256 BCE)'),
        ('mahadevan2003', 'I. Mahadevan, Early Tamil Epigraphy from the Earliest Times to the Sixth Century A.D. (Cre-A and Harvard, 2003; 2nd ed. 2014): the Mangulam Tamil-Brāhmī inscriptions (read through search extracts and the Tamil Nadu Archaeology Department\'s Mankulam excavation report)', 'https://www.tamildigitallibrary.in/admin/assets/book/TVA_BOK_0010631_Mankulam_Excavation.pdf', DATE,
         'Read through extracts: the six Mangulam inscriptions name Neṭuñceḻiyaṉ and his officer Kaṭalaṉ Vaḻuti; Mahadevan dates them to the 2nd century BCE (the Tamil Nadu department: 3rd century BCE); Neṭuñceḻiyaṉ was most probably the reigning Pandya king, though the dynastic name is not written'),
        ('witzel1995', 'M. Witzel, "Early Sanskritization: Origins and Development of the Kuru State", Electronic Journal of Vedic Studies 1.4 (1995); long version "The Realm of the Kuru: Origins and Development of the First State in India", EJVS 30.2 (2025) (read through the abstracts and contents)', 'https://hasp.ub.uni-heidelberg.de/journals/ejvs/article/view/823', DATE,
         'Read: the Kuru realm formed at the end of the Ṛgvedic period around Kurukṣetra; its emergence is of extraordinary importance, since its civilisation shaped later Indian ritual, society and political formations; Parīkṣit is the post-battle Kuru king of the epic frame')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (places; coordinates and QIDs from the enwiki API, 2026-11-14)
for pid_, lat, lon, qid, extra in [
        ('place.viratanagara', '27.433', '76.182', 'Q2544533', {}),
        ('place.hastinapura', '29.17', '78.02', 'Q459714', {}),
        ('place.kampilya', '27.62', '79.28', 'Q2544221', {'zh': '劫比罗'}),
        ('place.taksasila', '33.746', '72.788', 'Q156093', {}),
        ('place.podana', '18.67', '77.9', 'Q859167', {}),
        ('place.ujjayini', '23.17', '75.79', 'Q200119', {}),
        ('place.mathura', '27.493', '77.674', 'Q200311', {}),
        ('place.toshali', '20.227', '85.853', 'Q7827550', {'modern_en': 'Sisupalgarh (Bhubaneswar)', 'modern_zh': '西苏帕尔加尔（布巴内什瓦尔）', 'note_en': 'Tosali, identified with the fortified city of Sisupalgarh; Kalinganagara of the Hathigumpha inscription', 'note_zh': '托萨利，比定为西苏帕尔加尔设防城址；即象窟铭文之羯陵伽城'}),
        ('place.pratishthana', '19.48', '75.38', 'Q2445534', {}),
        ('place.madurai', '9.925', '78.12', 'Q228405', {}),
        ('place.uraiyur', '10.831', '78.68', 'Q3535189', {})]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S153)', **extra)
d.set_term('places', 'place.vanchi', en='Muchiri-Vanchi', zh='穆吉里斯-万吉', modern_en='Pattanam (Kodungallur)', modern_zh='帕塔南（戈登格阿卢尔）',
           note_en='Muziris, the Chera port and western capital on the Periyar; probably Pattanam near Kodungallur', note_zh='穆吉里斯，哲罗王朝位于佩里亚尔河畔之港口与西都；或即戈登格阿卢尔附近之帕塔南',
           source=W, reason='legacy term renamed: the early Cheras\' capital was Vanchi-Karuvur (Karur); this term is the coastal Muchiri-Vanchi (S153)')
d.request_wikidata('places', 'place.vanchi', 'Muziris')
# fetch fix carried from S152 (W8): "Kaushambi" is a disambiguation page; the city's article is "Kosambi"
d.set_term('places', 'place.kosambi', lat='25.339', lon='81.393', wikidata='Q1194868', source=W,
           reason='S152 Wikidata request for "Kaushambi" hit a disambiguation page; coordinates and QID of the enwiki article "Kosambi" set by hand (S153, W8)')
d.request_wikidata('places', 'place.champa', 'Champapuri')   # no-op if already done; keeps the S152 list intact
if hasattr(d, '_requests'):
    for r in d._requests:
        if r['table'] == 'places' and r['id'] == 'place.kosambi' and r['status'] == 'disambiguation':
            r['status'] = 'superseded'; r['note'] = (r['note'] + '; ' if r['note'] else '') + 'fixed by hand in S153 (Kosambi, Q1194868)'
            d.dirty.add('_requests')
NEWPLACES = [('place.ahichchhatra', 'Ahichchhatra', '阿希奇切特拉', 'Ahichchhatra (Ramnagar)', '阿希奇切特拉（拉姆纳加尔）', 'IND', '28.371', '79.136', 'Q2827417', 'Capital of northern Pañcāla, later of the Pañcāla coin kings', '北般遮罗之都，后为般遮罗钱币诸王之都'),
             ('place.indraprastha', 'Indraprastha', '天帝城', 'Purana Qila (Delhi)', '旧堡（德里）', 'IND', '28.609', '77.244', 'Q1975540', 'Indapatta of the Jātakas, the Kuru capital of the Buddha\'s time', '本生经之因陀波特，佛陀时代俱卢之都'),
             ('place.dhanyakataka', 'Dhānyakaṭaka', '驮那羯磔迦', 'Dharanikota (Amaravati)', '达拉尼科塔（阿马拉瓦蒂）', 'IND', '16.578', '80.348', 'Q3634620', 'The Satavahana city by the Amaravati stupa on the lower Krishna', '克里希纳河下游阿马拉瓦蒂大塔旁之百乘王朝城市'),
             ('place.korkai', 'Korkai', '科凯', 'Korkai', '科凯', 'IND', '8.633', '78.067', 'Q3523812', 'The early Pandyan capital and pearl port at the mouth of the Tamraparni', '早期潘地亚之都与塔姆拉帕尔尼河口之采珠港'),
             ('place.puhar', 'Kaveripattinam (Puhar)', '高韦里帕蒂纳姆（普哈尔）', 'Poompuhar', '普姆普哈尔', 'IND', '11.144', '79.855', 'Q19895332', 'The Chola port at the mouth of the Kaveri, the capital of the Paṭṭiṉappālai', '高韦里河口之朱罗港口，《港口之歌》所咏之都'),
             ('place.karur', 'Vanchi-Karuvur', '万吉-卡鲁武尔', 'Karur', '格鲁尔', 'IND', '10.96', '78.075', 'Q817218', 'The early Chera capital on the Amaravati river in the Kongu country (Pugalur inscriptions nearby)', '孔古地区阿马拉瓦蒂河畔之早期哲罗都城（附近有布格卢尔铭文）')]
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in NEWPLACES:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 1. names and polity fields
for pid, en_, q in [(MAT, 'Matsya (kingdom)', 'Q113100727'), (KUR, 'Kuru kingdom', 'Q1068408'), (CED, 'Chedi kingdom', 'Q1329944'),
                    (PCH, 'Panchala', 'Q558603'), (GAN, 'Gandhara', 'Q213651'), (ASM, 'Asmaka', 'Q1194906'), (AVA, 'Avanti (region)', 'Q4827705'),
                    (SUR, 'Surasena', 'Q1330149'), (KAM, 'Kambojas', 'Q2586782'), (KAL, 'Mahameghavahana dynasty', 'Q6733051'),
                    (SAT, 'Satavahana dynasty', 'Q5257'), (PDY, 'Early Pandyan kingdom', 'Q3532152'), (CHO, 'Early Cholas', 'Q3532146'),
                    (CHE, 'Chera dynasty', 'Q877155')]:
    d.set_polity(pid, enwiki=en_, wikidata=q, source=W)
for pid in (MAT, KUR, CED, PCH, GAN, ASM, SUR, KAM, CHO, CHE):   # epic, Puranic or eponymous founders; Chera and Chola first names are not founders
    d.set_polity(pid, founder_en='', founder_zh='', source=W)
d.set_polity(PDY, name_en='Early Pandyan kingdom', founder_en='Netunceliyan', founder_zh='内顿切利扬', source=W)
d.set_polity(CHO, name_en='Early Cholas', name_zh='早期朱罗王朝', source=W)
d.set_polity(CHE, name_en='Early Cheras', name_zh='早期哲罗王朝', source=W)
d.set_polity(GAN, present_day_codes='PAK;AFG', source=W)
d.set_polity(KAM, present_day_codes='AFG', source=W)
if A5:
    for pid in TAMIL:
        d.set_polity(pid, evidence_tier='A', source='enwiki;ashoka_re2')
NAMES = [(MAT, 'alternative', 'Maccha', '摩差（巴利文Maccha）', 'Pali form', '巴利文形式'),
         (CED, 'alternative', 'Chedi', '支提', 'Common spelling; also Ceti', '常见拼法；亦作Ceti'),
         (PCH, 'alternative', 'Pañcāla', '般阇罗', 'Sanskrit form', '梵文形式'),
         (ASM, 'alternative', 'Assaka', '阿湿波（巴利文Assaka）', 'Pali form', '巴利文形式'),
         (AVA, 'alternative', 'Pradyota dynasty', '钵罗殊陀王朝', 'The ruling house from Pradyota to Avantivardhana', '自钵罗殊陀至阿槃提伐弹那之统治王族'),
         (SUR, 'alternative', 'Śūrasena', '首罗犀那', 'Sanskrit form', '梵文形式'),
         (KAM, 'alternative', 'Kamboja', '甘菩遮', 'The country of the Kambojas in the Mahājanapada list', '列国名录中剑浮沙人之国'),
         (KAL, 'alternative', 'Kingdom of Kalinga', '羯陵伽王国', 'The kingdom ruled by the house (Kalingādhipati, "lord of Kalinga")', '该王族所治之国（称“羯陵伽之主”）'),
         (SAT, 'alternative', 'Andhra dynasty', '案达罗王朝', 'The Puranic name (Andhra, Andhra-bhṛtya)', '往世书之称（安达罗、安达罗仆从）'),
         (PDY, 'alternative', 'Pandya kingdom', '潘地亚王国', 'Sangam-age Pandyas of Korkai and Madurai', '桑伽姆时代科凯与马杜赖之潘地亚'),
         (CHO, 'alternative', 'Chola kingdom', '朱罗王国', 'Sangam-age Cholas of Uraiyur and Puhar', '桑伽姆时代乌拉尤尔与普哈尔之朱罗'),
         (CHE, 'alternative', 'Chera dynasty', '哲罗王朝', 'The enwiki title; the later Chera Perumals are a separate polity', '英文维基标题；后期哲罗佩鲁马尔为另一政权'),
         (CHE, 'alternative', 'Keralaputra', '盖拉拉补多罗', 'Ketalaputo of Ashoka\'s edicts; Kerobothros of the Greeks', '阿育王敕令之Ketalaputo；希腊人之Kerobothros')]
for pid, typ, en, zh, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans (D1–D5; notes restated; nominal years in the standard form)
MJ_S = ('no contemporary written record; the state is known from the Vedic texts and from the Buddhist and Jain canon and the Purāṇas, written down centuries later.',
        '无同时代文字记载；其国见于吠陀文献及佛教、耆那教经典与往世书（成书于数百年后）。')
END_NANDA = ('Ends c. 345 BCE: subdued by Mahāpadma Nanda of Magadha, whom the Purāṇas make the destroyer of the Kurus, Pañcālas, Śūrasenas, Aśmakas and other Kshatriya peoples (Raychaudhuri); ',
             '约前345年终：为摩揭陀摩诃帕德摩·难陀所征服，往世书称其灭俱卢、般遮罗、苏罗娑、阿湿波等刹帝利诸族（乔度里）；')
def jspan(pid, s_a, e, src, en, zh, cert='disputed'):
    """Tier B janapada span: start s_a under D1 a (None = unchanged), end e under both."""
    kw = dict(certainty=cert, start_precision='circa', end_precision='circa', source=src, drop_phases=True,
              note_en='S3-G04-B2 (S153): ' + en + ' ' + T_B[0] + MJ_S[0], note_zh='S3-G04-B2（S153）：' + zh + T_B[1] + MJ_S[1])
    if A1 and s_a is not None:
        d.set_span(pid, 1, start=s_a, end=e, **kw)
    else:
        d.set_span(pid, 1, end=e, **kw)
jspan(MAT, -600, -345, 'enwiki;raychaudhuri_avanti;cliopatria',
      'the kingdom of the Matsyas south of the Kurus and west of the Yamunā, with its capital at Virāṭanagara (Bairat). ' + ('Start c. 600 BCE (S153 D1 a): no king of Matsya is known outside the epic (Virāṭa of the Mahābhārata), so the state is counted from the Aṅguttara Nikāya\'s list of the sixteen great realms (6th century BCE; Cliopatria −600). Traditional (nominal) start: 1400 (the legacy start, the epic kingdom of Virāṭa). ' if A1 else 'Start c. 1400 BCE kept (S153 D1 b): the epic kingdom of Virāṭa. ')
      + END_NANDA[0] + 'Matsya is not named in that list, but Cliopatria\'s Nanda polygon (333 BCE) covers it; the Matsyas had "not much political importance" in the Buddha\'s time.',
      '摩差人之王国，位于俱卢之南、亚穆纳河之西，都毗罗城（拜拉特）。' + ('约前600年为始（S153 D1 a）：史诗以外不知摩差有王（《摩诃婆罗多》之毗罗吒），故自《增支部》所列十六大国（前6世纪；Cliopatria作前600年）起算。传统（名义）起始：1400年（旧起始年，史诗中毗罗吒之国）。' if A1 else '保留约前1400年为始（S153 D1 b）：史诗中毗罗吒之国。')
      + END_NANDA[1] + '该列表未及摩差，然Cliopatria前333年难陀多边形覆盖其地；佛陀时代摩差“政治地位不高”。')
if A2:
    jspan(KUR, None, -345, 'enwiki;witzel1995;raychaudhuri_avanti',
          'the Kuru kingdom of the Bharata and Pūru tribes in Kurukṣetra and the upper Doab, the first state-level society of the subcontinent (Witzel), counted as one polity from the Vedic kingdom to the Nanda conquest (S153 D2 a). Start c. 1200 BCE kept: the Middle Vedic period (c. 1200–900 BCE), to which enwiki dates Parīkṣit and Janamejaya, who consolidated the state, and Dhṛtarāṣṭra Vaicitravīrya of the Kāṭhaka Saṃhitā; the capitals were Āsandīvat, then Hastinapura. The Kurus declined after a defeat by the Śālvas and the centre of Vedic culture moved to Pañcāla; the main line is said to have moved to Kauśāmbī. By the Buddha\'s time Kuru was a small state under the king-consul Koravya and followed the rājaśabdopajīvin (king-consul) constitution (Arthaśāstra). '
          + END_NANDA[0] + 'the legacy end is kept.',
          '婆罗多与补卢两部之俱卢王国，据俱卢之野与上河间地，次大陆首个国家级社会（维策尔）；自吠陀王国至难陀征服计为一个政权（S153 D2 a）。保留约前1200年为始：中吠陀时期（约前1200—前900年），英文维基将巩固国家之继绝王与镇群王，以及《羯陀本集》之持国·毗质多罗毗尔耶定于此期；都城先为阿桑迪瓦特，后为象城。俱卢为沙鲁瓦人所败后衰落，吠陀文化中心东移般遮罗；相传其主系迁往憍赏弥。佛陀时代俱卢为小国，由称王之执政官俱卢耶统治，行“以王号为生”（王—执政官）之制（《政事论》）。'
          + END_NANDA[1] + '保留旧终年。')
else:
    d.set_span(KUR, 1, start=-600, end=-345, certainty='disputed', start_precision='circa', end_precision='circa', source='enwiki;raychaudhuri_avanti;cliopatria', drop_phases=True,
               note_en='S3-G04-B2 (S153): the Kuru of the Mahājanapada list, a small state of the upper Doab with its capital at Indapatta (Indraprastha), under the king-consul Koravya of the Yudhiṭṭhila gotta in the Buddhist sources and the rājaśabdopajīvin constitution of the Arthaśāstra (S153 D2 b). Start c. 600 BCE: the Aṅguttara list (Cliopatria −600); the Vedic Kuru kingdom (c. 1200–800 BCE) is a separate polity, since the Buddhist sources report its break-up into several small states before the gaṇa. '
               + END_NANDA[0] + 'the legacy end is kept. ' + T_B[0] + MJ_S[0],
               note_zh='S3-G04-B2（S153）：列国名录中之俱卢，上河间地小国，都因陀波特（天帝城），佛教文献载其由坚战族姓之执政官俱卢耶统治，《政事论》载其行“以王号为生”之制（S153 D2 b）。约前600年为始：《增支部》名录（Cliopatria作前600年）；吠陀时代俱卢王国（约前1200—前800年）为另一政权，因佛教文献载其在伽那以前已分裂为数个小国。'
               + END_NANDA[1] + '保留旧终年。' + T_B[1] + MJ_S[1])
jspan(CED, -600, -400, 'enwiki;cliopatria',
      'the kingdom of the Cedis in Bundelkhand on the Ken, with its capital at Suktimatī (Sotthivatīnagara; near Banda or Itaha near Rewa). ' + ('Start c. 600 BCE (S153 D1 a): the Rigveda names a Cedi king, Kaśu Caidya, but nothing links that Early Vedic people to the Mahājanapada of the 6th century BCE, so the state is counted from the Aṅguttara list (Cliopatria −600). Traditional (nominal) start: 1150 (the legacy start, the Cedis of the Rigveda). ' if A1 else 'Start c. 1150 BCE kept (S153 D1 b): the Cedis and their king Kaśu Caidya in the Rigveda. ')
      + 'Ends c. 400 BCE: Cliopatria places Cedī inside the realm of Śiśunāga of Magadha, who conquered neighbouring Avanti and Vatsa; no source dates its fall exactly. The legacy end (c. 250 BCE) fell inside the Maurya Empire and had no source.',
      '车底人之王国，位于本德尔肯德肯河流域，都苏克蒂马提（今班达附近，或雷瓦附近之伊塔哈）。' + ('约前600年为始（S153 D1 a）：《梨俱吠陀》载车底王迦苏·吠底耶，然无从将此早期吠陀部族与前6世纪之列国相连，故自《增支部》名录起算（Cliopatria作前600年）。传统（名义）起始：1150年（旧起始年，《梨俱吠陀》之车底人）。' if A1 else '保留约前1150年为始（S153 D1 b）：《梨俱吠陀》之车底人及其王迦苏·吠底耶。')
      + '约前400年终：Cliopatria将车底置于摩揭陀悉输那伽之疆域内，悉输那伽征服其邻阿槃提与跋蹉；无确切年代记载。旧终年（约前250年）已在孔雀帝国之内，且无出处。')
jspan(PCH, -900, -345, 'enwiki;raychaudhuri_avanti;cliopatria',
      'the kingdom of Pañcāla in the Doab and Rohilkhand, divided into northern Pañcāla (capital Ahichchhatra) and southern Pañcāla (capital Kāmpilya). ' + ('Start c. 900 BCE (S153 D1 a): its first datable king is Keśin Dālbhya (c. 900–750 BCE, enwiki), nephew of the last Kuru king, under whom Pañcāla became the centre of Vedic culture; Pravāhaṇa Jaivali followed in the 8th–7th centuries BCE. Traditional (nominal) start: 1100 (the legacy start). ' if A1 else 'Start c. 1100 BCE kept (S153 D1 b): the late Vedic period. ')
      + 'Around 500 BCE the Pañcālas became an oligarchic confederacy under a king-consul (rājaśabdopajīvin, Arthaśāstra). ' + END_NANDA[0] + 'the legacy end (c. 340) is moved to the conquest. The post-Mauryan coin kings of Ahichchhatra (Vaṅgapāla to Achyuta) are tested as a separate polity under R4 in B3.',
      '般遮罗王国，据河间地与罗希尔坎德，分北般遮罗（都阿希奇切特拉）与南般遮罗（都劫比罗）。' + ('约前900年为始（S153 D1 a）：首位有年代可考之王为盖辛·达尔比亚（约前900—前750年，英文维基），末代俱卢王之甥，在其治下般遮罗成为吠陀文化中心；其后有钵罗婆诃那·耆婆利（前8—前7世纪）。传统（名义）起始：1100年（旧起始年）。' if A1 else '保留约前1100年为始（S153 D1 b）：晚期吠陀时期。')
      + '约前500年般遮罗成为以王—执政官为首之寡头联盟（“以王号为生”，《政事论》）。' + END_NANDA[1] + '旧终年（约前340年）移至征服之年。阿希奇切特拉之后孔雀时代钱币诸王（梵伽波罗至阿周陀）于B3按R4另行检验。')
jspan(GAN, None, -518, 'enwiki;raychaudhuri_avanti;cliopatria',
      'the kingdom of Gandhāra in the Peshawar valley and the north-western Punjab, with its capitals at Takṣaśilā and Puṣkalāvatī; at times it included Kashmir. Start c. 700 BCE kept: its first datable kings, Nagnajit and his son Svarajit, appear in the Śatapatha and Aitareya Brāhmaṇas (the S152 dating of these texts, c. 700 BCE); Takṣaśilā was already a seat of learning. Pukkusāti (Puṣkarasārin), a contemporary of Bimbisāra, defeated Pradyota of Avanti. Ends c. 518 BCE: annexed by the Achaemenid Empire under Darius I, which made Gandhāra a satrapy (Cyrus had taken the land west of the Indus c. 535 BCE).',
      '健驮逻王国，据白沙瓦河谷与旁遮普西北，都呾叉始罗与布色羯逻伐底；时兼有迦湿弥罗。保留约前700年为始：首位有年代可考之王为那揭尼耆及其子娑婆罗耆，见于《百道梵书》与《爱达罗氏梵书》（依S152之年代，约前700年）；呾叉始罗时已为学术之地。布色羯逻娑利与频毗娑罗同时，曾败阿槃提之钵罗殊陀。约前518年终：为大流士一世之阿契美尼德帝国所并，设为行省（居鲁士约前535年已取印度河以西之地）。')
jspan(ASM, -600, -345, 'enwiki;raychaudhuri_avanti;cliopatria',
      'the kingdom of the Aśmakas on the Godāvarī, the only Mahājanapada south of the Vindhyas, with its capital at Potana (Bodhan); at one time it held Mūlaka and bordered Avanti. ' + ('Start c. 600 BCE (S153 D1 a): no king is known outside the Jātakas, so the state is counted from the Aṅguttara list (Cliopatria −600); enwiki\'s c. 700 BCE rests on the same texts. Traditional (nominal) start: 700 (the legacy start). ' if A1 else 'Start c. 700 BCE kept (S153 D1 b). ')
      + END_NANDA[0] + 'the legacy end is kept (enwiki: 425 or 345 BCE; Cliopatria shows it inside the Maurya Empire from 291 BCE).',
      '阿湿波人之王国，位于戈达瓦里河畔，为温迪亚山以南唯一之列国，都褒怛那（博丹）；一度兼有慕罗迦，与阿槃提接壤。' + ('约前600年为始（S153 D1 a）：本生经以外不知其王，故自《增支部》名录起算（Cliopatria作前600年）；英文维基之约前700年所据亦为此类文献。传统（名义）起始：700年（旧起始年）。' if A1 else '保留约前700年为始（S153 D1 b）。')
      + END_NANDA[1] + '保留旧终年（英文维基：前425或前345年；Cliopatria自前291年起将其置于孔雀帝国之内）。')
jspan(AVA, -546, -400, 'enwiki;raychaudhuri_avanti;cliopatria',
      'the kingdom of Avanti in Malwa and the Narmadā valley, with its capital at Ujjayinī (Māhiṣmatī the southern centre), under the Pradyota dynasty. ' + ('Start c. 546 BCE (S153 D1 a): the minister Pulika (Puṇika) killed the last Vītihotra king and placed his son Pradyota on the throne; Pradyota, the Buddha\'s contemporary, is the first datable king (the Vītihotras and Vessabhu are known only from the Purāṇas and the Dīgha Nikāya). Traditional (nominal) start: 700 (the legacy start, the Haihaya-Vītihotra kings of the Purāṇas). ' if A1 else 'Start c. 700 BCE kept (S153 D1 b): the Haihaya-Vītihotra kings of the Purāṇas. ')
      + 'Pradyota made Avanti one of the four great powers, held the port of Bharukaccha, took Udayana of Vatsa captive and threatened Rājagṛha; under Pālaka Avanti annexed Vatsa. Ends c. 400 BCE: Śiśunāga of Magadha destroyed the power of the Pradyotas in the time of Avantivardhana and annexed Avanti (Raychaudhuri; enwiki\'s Puranic total of 138 years gives 546–408 BCE). The legacy end (c. 300 BCE) fell inside the Nanda and Maurya empires.',
      '阿槃提王国，据摩腊婆与讷尔默达河谷，都邬阇衍那（南部中心为摩酰湿摩蒂），由钵罗殊陀王朝统治。' + ('约前546年为始（S153 D1 a）：大臣布利迦杀末代毗底诃特罗王，立其子钵罗殊陀为王；钵罗殊陀与佛陀同时，为首位有年代可考之王（毗底诃特罗诸王与毗舍浮仅见于往世书与《长部》）。传统（名义）起始：700年（旧起始年，往世书之海诃耶—毗底诃特罗诸王）。' if A1 else '保留约前700年为始（S153 D1 b）：往世书之海诃耶—毗底诃特罗诸王。')
      + '钵罗殊陀使阿槃提跻身四强，据有婆楼羯车港，俘跋蹉优填王，威胁王舍城；波罗迦时阿槃提吞跋蹉。约前400年终：摩揭陀悉输那伽于阿槃提伐弹那在位时摧毁钵罗殊陀王朝之势并吞阿槃提（乔度里；英文维基按往世书合计138年作前546—前408年）。旧终年（约前300年）已在难陀与孔雀帝国之内。')
jspan(SUR, -600, -345, 'enwiki;raychaudhuri_avanti;cliopatria',
      'the kingdom of the Śūrasenas on the Yamunā, with its capital at Mathurā, a trading city where the northern route met the roads to Malwa and the west coast; the Sourasenoi of Megasthenes. ' + ('Start c. 600 BCE (S153 D1 a): its only datable king is Avantiputra (Subāhu), contemporary of Mahākaccāna after the Buddha\'s death, and the state is counted from the Aṅguttara list (Cliopatria −600). Traditional (nominal) start: 700 (the legacy start, the Yādava kings of the epics). ' if A1 else 'Start c. 700 BCE kept (S153 D1 b): the Yādava kings of the epics. ')
      + END_NANDA[0] + 'the legacy end (c. 300 BCE) fell inside the Maurya Empire.',
      '苏罗娑人之王国，位于亚穆纳河畔，都秣菟罗，为北道与通往摩腊婆及西海岸诸路交汇之商城；即麦加斯梯尼之Sourasenoi。' + ('约前600年为始（S153 D1 a）：唯一有年代可考之王为阿槃提子（苏跋护），与佛灭后之摩诃迦旃延同时，故自《增支部》名录起算（Cliopatria作前600年）。传统（名义）起始：700年（旧起始年，史诗之耶陀婆诸王）。' if A1 else '保留约前700年为始（S153 D1 b）：史诗之耶陀婆诸王。')
      + END_NANDA[1] + '旧终年（约前300年）已在孔雀帝国之内。')
jspan(KAM, -600, -530, 'enwiki;cliopatria',
      'the country of the Kambojas, an Iranian people of the north-west (east Afghanistan between Kabul and Kandahar in Benveniste\'s and Schmitt\'s reading; Rājapura, perhaps Rajouri, as capital in the Indian tradition), a republic under a king-consul according to Pāṇini and the Arthaśāstra. ' + ('Start c. 600 BCE (S153 D1 a): the Aṅguttara list (Cliopatria −600); the grammarians knew their dialect by c. 500 BCE (Witzel). ' if A1 else 'Start c. 550 BCE kept (S153 D1 b). ')
      + 'Ends c. 530 BCE: conquered by Cyrus II of Persia, who destroyed the Kamboja city of Kāpiśī (Mahājanapadas, enwiki; Cliopatria −501); the Kambojas appear again as subjects in Ashoka\'s edicts. The legacy end (c. 250 BCE) fell inside the Maurya Empire.',
      '剑浮沙人之国，西北之伊朗人部族（按本维尼斯特与施密特之说在喀布尔与坎大哈之间之阿富汗东部；印度传统以罗阇补罗——或即拉焦里——为都），据波你尼与《政事论》为以王—执政官为首之共和国。' + ('约前600年为始（S153 D1 a）：《增支部》名录（Cliopatria作前600年）；约前500年语法家已知其方言（维策尔）。' if A1 else '保留约前550年为始（S153 D1 b）。')
      + '约前530年终：为波斯居鲁士二世所征服，其毁剑浮沙城迦毕试（英文维基“列国时代”；Cliopatria作前501年）；阿育王敕令中剑浮沙人复见为臣民。旧终年（约前250年）已在孔雀帝国之内。')
# Kalinga (D3)
KAL_END = 100 if A3 else 350
d.set_span(KAL, 1, end=KAL_END, certainty='disputed', start_precision='circa', end_precision='circa', source='enwiki;cliopatria', drop_phases=True,
           note_en='S3-G04-B2 (S153): Kalinga under the Mahāmeghavāhana kings (Kalingādhipati, "lords of Kalinga") after the Maurya rule, with its capital at Kalinganagara (Tosali, Sisupalgarh). Start c. 150 BCE kept ("2nd or 1st century BCE", enwiki): Khāravela, the third king of the line, campaigned against Satakarni in his second year; the inscription is dated palaeographically to the middle of the 1st century BCE to the early 1st century CE, and in the data\'s Satavahana chronology Satakarni I reigned c. 70–60 BCE. Khāravela\'s Hāthigumphā inscription records his campaigns against the Satavahanas, Magadha and the Tamil confederacy and his public works; Kudepasiri (Vakradeva) and Vaḍukha followed, and the Sada kings of the Guntupalli inscriptions styled themselves Mahāmeghavāhanas. '
           + ('Ends c. 100 CE (S153 D3 a): no record of the line survives after the Sada kings, and Kalinga and South Kosala then appear in the Satavahana realm (Gautamiputra Satakarni\'s Nasik prashasti; enwiki). The legacy end (c. 350) rested on the Meghas of South Kosala of the 2nd–3rd centuries and on Mahendra of Kosala, defeated by Samudragupta, whom enwiki connects with the Meghas "according to a speculation"; after a Satavahana interruption of more than 25 years they would be a new polity (S130), and no line connects them with Khāravela. ' if A3 else
              'Legacy end c. 350 kept (S153 D3 b): the Meghas of South Kosala, who regained their power in the 2nd–3rd centuries, are treated as a continuation of the line until Samudragupta defeated Mahendra of Kosala. ')
           + T_A[0] + 'the Hāthigumphā inscription of Khāravela (mid-1st century BCE) is a contemporary record within the first half of its years.',
           note_zh='S3-G04-B2（S153）：孔雀统治之后摩诃美伽婆诃那诸王（称“羯陵伽之主”）治下之羯陵伽，都羯陵伽城（托萨利，西苏帕尔加尔）。保留约前150年为始（英文维基作“前2或前1世纪”）：该系第三王卡拉维拉在位第二年出兵指向娑多迦尼；其铭文据字体定于前1世纪中叶至公元1世纪初，按本数据之百乘纪年娑多迦尼一世在位约前70—前60年。卡拉维拉之象窟铭文载其征百乘、摩揭陀与泰米尔联盟之役及其公共工程；其后有库德帕西里（瓦克拉德瓦）与瓦杜卡，贡图帕利铭文之萨达诸王亦自称摩诃美伽婆诃那。'
           + ('约公元100年终（S153 D3 a）：萨达诸王之后再无该系记载，羯陵伽与南憍萨罗随即见于百乘王朝版图（乔达弥子·娑多迦尼之纳西克颂文；英文维基）。旧终年（约350年）系据2—3世纪南憍萨罗之美伽诸王及为沙摩陀罗笈多所败之憍萨罗王摩亨德拉，英文维基称其与美伽诸王之关系“系推测”；经百乘王朝逾二十五年之中断后，其应为新政权（S130），且无从与卡拉维拉一系相连。' if A3 else
              '保留旧终年约350年（S153 D3 b）：2—3世纪复兴之南憍萨罗美伽诸王视为该系之延续，至沙摩陀罗笈多击败憍萨罗王摩亨德拉止。')
           + T_A[1] + '卡拉维拉之象窟铭文（前1世纪中叶）为本政权年代前半段之同时代记载。')
# Satavahana (D4)
d.set_span(SAT, 1, certainty='disputed', source='enwiki;raychaudhuri_avanti;cliopatria',
           note_en='S3-G04-B2 (S153): the Satavahana (Andhra) kingdom of the Deccan, with its capital at Pratiṣṭhāna (Paithan) and later at Dhānyakaṭaka (Amaravati) in the east, from Simuka (before 100 BCE; the Kanaganahalli inscription of his year 16 is dated c. 110 BCE) to the division of the kingdom after Pulumavi IV (c. 224 CE) among the Abhiras, the Andhra Ikshvakus, the Chutus and the Pallavas. The short chronology of most modern scholars (enwiki) is used; the Puranic long chronology (Simuka from c. 228 BCE, 30 kings in about 450 years) is largely discredited. '
           + ('The early kings follow Himanshu Prabha Ray\'s archaeological list (Sinopoli 2001, via enwiki) and the later kings the chronology anchored on Nahapana\'s Saka-era year 46 (124 CE), Gautamiputra\'s 18th year: Gautamiputra 106–130 CE (Raychaudhuri; S153 D4 a). ' if A4 else
              'All kings follow Himanshu Prabha Ray\'s archaeological list (Sinopoli 2001, via enwiki): Gautamiputra c. 86–110 CE (S153 D4 b); the Saka-era reading of Nahapana\'s dates (Gautamiputra 106–130) is the alternative. ')
           + 'The Western Kshatrapas held the north-western Deccan in the 1st century CE (Ray: a Kshatrapa interregnum with vassal Satavahana kings, c. 25 BCE–86 CE); the Satavahanas kept their eastern lands and the dependence of their kings is not shown, so it is not recorded as a gap (legacy reading kept). '
           + T_A[0] + 'contemporary inscriptions and coin legends from Simuka and Kanha onward.',
           note_zh='S3-G04-B2（S153）：德干之百乘（安达罗）王国，都普拉提须萨纳（派坦），后东都驮那羯磔迦（阿马拉瓦蒂），自西牟迦（前100年以前；其在位第十六年之卡纳加纳哈利铭文定于约前110年）至补卢摩维四世（约公元224年）后王国为阿毗罗、安达罗甘蔗、楚图与帕拉瓦诸家瓜分止。采多数现代学者之短纪年（英文维基）；往世书之长纪年（西牟迦始于约前228年，三十王约四百五十年）已基本被否定。'
           + ('早期诸王依希曼舒·普拉巴·雷依考古所列（辛诺波利2001年，转引自英文维基），后期诸王依以那哈帕纳塞种纪元46年（公元124年）为乔达弥子第十八年之纪年：乔达弥子在位106—130年（乔度里；S153 D4 a）。' if A4 else
              '诸王均依希曼舒·普拉巴·雷依考古所列（辛诺波利2001年，转引自英文维基）：乔达弥子约86—110年（S153 D4 b）；以塞种纪元解那哈帕纳年份（乔达弥子106—130年）为另一说。')
           + '公元1世纪西部总督据德干西北（雷依：约前25—公元86年为总督空位期，百乘诸王为其附庸）；百乘王朝仍保有东部之地，其王之附庸地位未经证实，故不计为间断（保留旧说）。'
           + T_A[1] + '自西牟迦、甘诃起即有同时代铭文与钱币铭文。')
# Tamil crowns (D5)
def tamil_tier():
    return (T_A[0] + 'Ashoka\'s Rock Edicts II and XIII (c. 257 BCE) name the Choḍas, Pāṃḍiyas and Keralaputa as independent neighbours, a contemporary record within the first half of the polity\'s years (S153 D5 a).',
            T_A[1] + '阿育王第二与第十三摩崖敕令（约前257年）载朱罗、潘地亚与盖拉拉补多罗为独立之邻国，为本政权年代前半段之同时代记载（S153 D5 a）。') if A5 else \
           (T_B[0] + 'tier kept (S153 D5 b): the kings are known mainly from the Sangam poems, compiled later, although Ashoka\'s edicts name the kingdom.',
            T_B[1] + '保留原等级（S153 D5 b）：诸王主要见于后世编集之桑伽姆诗歌，虽阿育王敕令已载其国。')
TT = tamil_tier()
SANGAM = ('The Sangam poems cannot be put into an internal chronology; the Gajabahu–Chenguttuvan synchronism dates their central events to the 1st–2nd centuries CE. ',
          '桑伽姆诗歌无法排定内部年代；以加贾巴胡—森古图万同时之说，其中心事件定于公元1—2世纪。')
d.set_span(PDY, 1, certainty='disputed', source='enwiki;ashoka_re2;mahadevan2003',
           note_en='S3-G04-B2 (S153): the Sangam-age kingdom of the Pandyas, first at Korkai, the pearl port on the Tamraparni, then at Madurai, the centre of Tamil learning. Start c. 400 BCE kept: enwiki dates the dynasty "since at least the 5th to 3rd centuries BCE"; Megasthenes (c. 300 BCE) reported a Pandaean kingdom ruled by a queen, and Ashoka\'s edicts name the Pandyas. The Mangulam Tamil-Brāhmī inscriptions name the king Neṭuñceḻiyaṉ (2nd century BCE, Mahadevan); Kharavela received the Pandyan king\'s tribute; a Pandyan embassy reached Augustus. ' + SANGAM[0]
           + 'Ends c. 300 CE: the Pandyas faded into obscurity under the Kalabhras (the Kalabhra interregnum, c. 300–590); the Pandyas of Kadungon (c. 560) are a new polity. ' + TT[0],
           note_zh='S3-G04-B2（S153）：桑伽姆时代之潘地亚王国，初都塔姆拉帕尔尼河上之采珠港科凯，后都泰米尔学术中心马杜赖。保留约前400年为始：英文维基称该王朝“至迟自前5至前3世纪已存在”；麦加斯梯尼（约前300年）载有女王统治之潘地亚国，阿育王敕令亦载潘地亚。曼古拉姆泰米尔婆罗米铭文载国王内顿切利扬（前2世纪，马哈德万）；卡拉维拉受潘地亚王之贡；潘地亚使节曾至奥古斯都处。' + SANGAM[1]
           + '约公元300年终：卡拉布拉兴起后潘地亚湮没无闻（卡拉布拉空位期，约300—590年）；卡敦冈（约560年）之潘地亚为新政权。' + TT[1])
d.set_span(CHO, 1, certainty='disputed', source='enwiki;ashoka_re2',
           note_en='S3-G04-B2 (S153): the Sangam-age kingdom of the Cholas in the Kaveri valley, with its capital at Uraiyur and its port at Kaveripattinam (Puhar). Start c. 300 BCE kept: the Cholas are named in Ashoka\'s edicts (c. 257 BCE) and by Kātyāyana; the Periplus (1st century CE) and Ptolemy describe their ports. Karikala, the most famous early Chola, defeated the Chera and the Pandya at Venni; Nalankilli and Nedunkilli fought a civil war. ' + SANGAM[0]
           + 'Ends c. 300 CE: displaced by the Kalabhras; the Cholas reappear as Pallava subordinates and rose again only under Vijayalaya (c. 850), a new polity. ' + TT[0],
           note_zh='S3-G04-B2（S153）：高韦里河流域之桑伽姆时代朱罗王国，都乌拉尤尔，港口高韦里帕蒂纳姆（普哈尔）。保留约前300年为始：朱罗见于阿育王敕令（约前257年）与迦旃延之书；《厄立特里亚海周航志》（1世纪）与托勒密记其港口。早期朱罗最著名之王卡里卡拉于文尼击败哲罗与潘地亚；纳兰吉利与内敦吉利曾内战。' + SANGAM[1]
           + '约公元300年终：为卡拉布拉所取代；其后朱罗为帕拉瓦之附庸，至毗阇耶罗阇（约850年）始复兴，为新政权。' + TT[1])
d.set_span(CHE, 1, certainty='disputed', source='enwiki;ashoka_re2',
           note_en='S3-G04-B2 (S153): the early historic Chera kingdom of central Kerala and the Kongu country, with branches at Muchiri-Vanchi (Muziris) on the Malabar coast and at Vanchi-Karuvur (Karur), ruled by the "Keralaputras" of Ashoka\'s edicts, the Kerobothros of the Greeks. Start c. 250 BCE kept: Ashoka\'s Rock Edict II (c. 257 BCE). The Pathitrupathu names the kings of the western branch (Uthiyan Cheralathan to Adu Kottu Pattu Cheralathan) and of the Irumporai branch at Karur, three generations of whom appear in the Pugalur Tamil-Brāhmī inscriptions (2nd century CE); silver portrait coins carry their names. ' + SANGAM[0]
           + 'Ends c. 450 CE (legacy end kept): enwiki dates the decline of the early Cheras between the 3rd and 5th centuries CE; the Chera Perumals of Mahodayapuram (from c. 800) are a separate polity. ' + TT[0],
           note_zh='S3-G04-B2（S153）：早期历史时期之哲罗王国，据喀拉拉中部与孔古地区，西支驻马拉巴尔海岸之穆吉里斯-万吉，伊伦波莱支驻万吉-卡鲁武尔（格鲁尔），即阿育王敕令之“盖拉拉补多罗”、希腊人之Kerobothros。保留约前250年为始：阿育王第二摩崖敕令（约前257年）。《十首十组》载西支诸王（乌提延·哲罗拉坦至阿杜·科图·帕图·哲罗拉坦）与格鲁尔伊伦波莱支诸王，后者三代见于布格卢尔泰米尔婆罗米铭文（2世纪）；银质肖像钱币载其名号。' + SANGAM[1]
           + '约公元450年终（保留旧终年）：英文维基定早期哲罗之衰落于公元3至5世纪间；摩诃陀耶补罗之哲罗佩鲁马尔（约800年起）为另一政权。' + TT[1])

# D2 b: the Vedic Kuru kingdom as a polity of its own
VKU = None
if not A2:
    VKU = d.add_polity(fields={'region_id': SA, 'evidence_tier': 'B', 'present_day_codes': 'IND', 'name_en': 'Kuru kingdom', 'name_zh': '俱卢王国',
                               'qualifier_en': 'Vedic', 'qualifier_zh': '吠陀时代', 'enwiki': 'Kuru kingdom'},
                       spans=[{'start': -1200, 'end': -800, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;witzel1995',
                               'note_en': 'S3-G04-B2 (S153 D2 b): the Kuru kingdom of the Middle Vedic period, formed by the union of the Bharatas and Pūrus after the Ten Kings\' Battle, the first state-level society of the subcontinent (Witzel), with its capital at Āsandīvat and later Hastinapura; Parīkṣit and Janamejaya consolidated it and the Vedic hymns were collected and the śrauta ritual developed under them. Counted from c. 1200 BCE (the Middle Vedic period of enwiki) to c. 800 BCE, when the Kurus declined after a defeat by the Śālvas and the centre of Vedic culture moved to Pañcāla under Keśin Dālbhya, nephew of the last Kuru king (Witzel: Kuru dominance c. 1200–800 BCE). The Kuru of the Mahājanapada list is P00032. ' + T_B[0] + 'the Vedic texts are close to the period but are not datable records of a ruler; the kingdom is dated by their relative chronology and the Painted Grey Ware.',
                               'note_zh': 'S3-G04-B2（S153 D2 b）：中吠陀时期之俱卢王国，由十王之战后婆罗多与补卢两部联合而成，为次大陆首个国家级社会（维策尔），都阿桑迪瓦特，后都象城；继绝王与镇群王巩固之，吠陀颂诗之编集与天启祭之发展皆在其时。自约前1200年（英文维基之中吠陀时期）起，至约前800年俱卢为沙鲁瓦人所败而衰落、吠陀文化中心东移至末代俱卢王之甥盖辛·达尔比亚治下之般遮罗止（维策尔：俱卢称盛约前1200—前800年）。列国名录中之俱卢为P00032。' + T_B[1] + '吠陀文献接近其时代，然非统治者之可定年记载；王国年代据其相对年代与彩绘灰陶而定。'}],
                       phases=[P(-1200, -800, 'Vedic Kuru kingdom', '吠陀时代俱卢王国', 'The whole polity (tier B, §1a Ph5): the Kuru realm of Kurukṣetra and the upper Doab under Parīkṣit and Janamejaya, the collection of the Vedas and the śrauta ritual, until the decline after the Śālva defeat.', '政权全期（B级，§1a Ph5）：继绝王与镇群王治下据俱卢之野与上河间地之俱卢王国，吠陀之编集与天启祭，至败于沙鲁瓦人后衰落止。')],
                       ratings={}, source='enwiki;witzel1995', reason_en='S3-G04-B2 (S153 D2 b): the Vedic Kuru kingdom split from P00032')
    d.set_polity(VKU, wikidata='Q1068408', source=W)
    d.add_name(VKU, 'alternative', 'Kuru realm', '俱卢国', source='witzel1995', note_en='Witzel\'s term for the Middle Vedic state', note_zh='维策尔对中吠陀国家之称')
    d.set_polity(KUR, qualifier_en='Mahājanapada', qualifier_zh='列国时代', source=W)   # enwiki 'Kuru kingdom' covers both polities
B2 = list(LEGACY14) + ([VKU] if VKU else [])

# ------------------------------------------------------------------ 3. re-phasing (§1a): tier B one phase; tier A by datable turning points
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
def span_of(pid):
    s = d.spans(pid)[0]
    return int(s['start']), int(s['end'])
JPH = {
    MAT: ('Kingdom of Matsya', '摩差王国', 'the kingdom of Virāṭanagara south of the Kurus, until the Nanda conquest.', '俱卢以南之毗罗城王国，至难陀征服止。'),
    CED: ('Kingdom of Cedī', '车底王国', 'the kingdom of Suktimatī in Bundelkhand, until it passed into Śiśunāga\'s realm.', '本德尔肯德之苏克蒂马提王国，至并入悉输那伽疆域止。'),
    GAN: ('Kingdom of Gandhāra', '健驮逻王国', 'the kingdom of Takṣaśilā under Nagnajit and Pukkusāti, until the Achaemenid conquest.', '那揭尼耆与布色羯逻娑利治下之呾叉始罗王国，至阿契美尼德征服止。'),
    ASM: ('Kingdom of Aśmaka', '阿湿波王国', 'the kingdom of Potana on the Godāvarī, until the Nanda conquest.', '戈达瓦里河畔之褒怛那王国，至难陀征服止。'),
    AVA: ('Avanti under the Pradyotas', '钵罗殊陀王朝时之阿槃提', 'Pradyota\'s seizure of the throne, the wars with Vatsa, Gandhāra and Magadha, the annexation of Vatsa, until Śiśunāga\'s conquest.', '钵罗殊陀夺位，与跋蹉、健驮逻、摩揭陀之战，吞并跋蹉，至悉输那伽征服止。'),
    SUR: ('Kingdom of Śūrasena', '苏罗娑王国', 'the kingdom of Mathurā under Avantiputra, until the Nanda conquest.', '阿槃提子治下之秣菟罗王国，至难陀征服止。'),
    KAM: ('Country of the Kambojas', '剑浮沙国', 'the republic of the Kambojas in the north-west, until the conquest by Cyrus II.', '西北之剑浮沙共和国，至居鲁士二世征服止。'),
}
if not A2:
    JPH[KUR] = ('Kuru republic', '俱卢共和国', 'the Kuru of the Mahājanapada list at Indapatta under the king-consul Koravya, until the Nanda conquest.', '列国名录中因陀波特之俱卢，由王—执政官俱卢耶统治，至难陀征服止。')
for pid, (en, zh, nen, nzh) in JPH.items():
    s0, e0 = span_of(pid)
    rp(pid, [P(s0, e0, en, zh, 'The whole polity (tier B, §1a Ph5): ' + nen, '政权全期（B级，§1a Ph5）：' + nzh)], src='enwiki;raychaudhuri_avanti')
s0, e0 = span_of(PCH)
rp(PCH, [P(s0, -500, 'Kingdom of Pañcāla', '般遮罗王国', 'From the first datable king: the Vedic kingdom of Keśin Dālbhya and Pravāhaṇa Jaivali, the centre of Vedic culture after the Kurus, until the change to an oligarchic confederacy (c. 500 BCE).', '自首位有年代可考之王起：盖辛·达尔比亚与钵罗婆诃那·耆婆利之吠陀王国，俱卢之后之吠陀文化中心，至改行寡头联盟（约前500年）止。'),
         P(-500, e0, 'Pañcāla confederacy', '般遮罗联盟', 'From the change of government (c. 500 BCE): the oligarchic confederacy under a king-consul of the Mahājanapada list, until the Nanda conquest.', '自政体改变（约前500年）起：列国名录中以王—执政官为首之寡头联盟，至难陀征服止。')], src='enwiki;raychaudhuri_avanti')
if A2:
    s0, e0 = span_of(KUR)
    rp(KUR, [P(s0, -550, 'Vedic Kuru kingdom', '吠陀时代俱卢王国', 'From c. 1200 BCE: the Kuru realm of Parīkṣit and Janamejaya, the collection of the Vedas and the śrauta ritual, the decline after the Śālva defeat, until the change to a republic under a king-consul (c. 550 BCE).', '自约前1200年起：继绝王与镇群王之俱卢国，吠陀之编集与天启祭，败于沙鲁瓦人后之衰落，至改行王—执政官共和制（约前550年）止。'),
             P(-550, e0, 'Kuru republic', '俱卢共和国', 'From the change of government (c. 550 BCE): the Kuru of the Mahājanapada list at Indapatta under the king-consul Koravya, until the Nanda conquest.', '自政体改变（约前550年）起：列国名录中因陀波特之俱卢，由王—执政官俱卢耶统治，至难陀征服止。')], src='enwiki;witzel1995')
s0, e0 = span_of(KAL)
rp(KAL, [P(s0, e0, 'Mahāmeghavāhana Kalinga', '摩诃美伽婆诃那时之羯陵伽',
           f'Long phase: no datable turning point divides the line, since Khāravela\'s reign is dated only by palaeography and synchronism. The whole polity: the kings of Kalinganagara after the Maurya rule, Khāravela\'s campaigns and works recorded in the Hāthigumphā inscription, his successors Kudepasiri and Vaḍukha and the Sada kings{" and the Meghas of South Kosala" if not A3 else ""}.',
           f'长时段：该系无可定年之转折点，卡拉维拉之在位仅能据字体与同时性推定。政权全期：孔雀统治后之羯陵伽城诸王，象窟铭文所载卡拉维拉之征伐与工程，其后继者库德帕西里、瓦杜卡与萨达诸王{"及南憍萨罗之美伽诸王" if not A3 else ""}。')], src='enwiki')
G1, G2 = (106, 172) if A4 else (86, 152)
rp(SAT, [P(-120, 15, 'Early Satavahanas', '早期百乘王朝',
           'From Simuka (before 100 BCE): Kanha\'s rule to Nashik, Satakarni I\'s conquests of western Malwa, Anupa and Vidarbha and his Vedic sacrifices (Naneghat), Kharavela\'s campaign, Satakarni II\'s capture of eastern Malwa and the Sanchi gateways, and the obscure successors listed in the Purāṇas, until the Western Kshatrapas began to take the north-western Deccan (c. 15 CE).',
           '自西牟迦（前100年以前）起：甘诃拓地至纳西克，娑多迦尼一世征服西摩腊婆、阿努帕与毗陀婆并行吠陀祭（那内加特），卡拉维拉之出兵，娑多迦尼二世取东摩腊婆及桑奇门楼，及往世书所列事迹不详之继承者，至西部总督开始夺取德干西北（约公元15年）止。'),
         P(15, G1, 'Satavahanas under Kshatrapa pressure', '西部总督压力下之百乘王朝',
           f'From the Western Kshatrapas\' advance into the north-western Deccan (c. 15–40 CE, Nahapana): a succession of short reigns (Hāla, author of the Gāhā Sattasaī, c. 20–24 CE in Ray\'s list), the loss of Nashik and the northern Konkan, until the accession of Gautamiputra Satakarni ({G1} CE).',
           f'自西部总督进入德干西北（约公元15—40年，那哈帕纳）起：诸王在位短暂（《七百咏》作者哈拉，雷依列为约公元20—24年），失纳西克与北孔坎，至乔达弥子·娑多迦尼即位（公元{G1}年）止。'),
         P(G1, G2, 'Satavahana revival under Gautamiputra', '乔达弥子之百乘复兴',
           f'From the accession of Gautamiputra Satakarni ({G1} CE): his destruction of the Kshaharatas (the Nasik prashasti), Vasishthiputra Pulumavi\'s rule from Paithan (Ptolemy\'s Siro Polemaios) and the Amaravati stupa, Rudradaman I\'s two victories over "Satakarni, lord of the Deccan", until the accession of Yajna Sri Satakarni ({G2} CE).',
           f'自乔达弥子·娑多迦尼即位（公元{G1}年）起：灭克沙哈拉塔（纳西克颂文），婆悉什蒂子·补卢摩维都派坦（托勒密之Siro Polemaios）与阿马拉瓦蒂大塔，楼陀罗达曼一世两败“德干之主娑多迦尼”，至耶若室利·娑多迦尼即位（公元{G2}年）止。'),
         P(G2, 224, 'Yajna Sri and the last Satavahanas', '耶若室利与末代百乘诸王',
           f'From the accession of Yajna Sri Satakarni ({G2} CE): the recovery of the western lands, his ship coins and silver issues, the Abhiras\' seizure of Nashik, the last kings Vijaya, Chandra Sri and Pulumavi IV in the east, until the division of the kingdom (c. 224 CE).',
           f'自耶若室利·娑多迦尼即位（公元{G2}年）起：收复西部之地，其船纹钱与银币，阿毗罗取纳西克，末代诸王毗阇耶、旃陀罗室利与补卢摩维四世退据东部，至王国分裂（约公元224年）止。')], src='enwiki;raychaudhuri_avanti;cliopatria')
LONG_T = ('Long phase: no datable turning point divides the period, since the Sangam works have no internal chronology. ', '长时段：此期无可定年之转折点，因桑伽姆文献无内部年代。')
for pid, en, zh, nen, nzh in [
        (PDY, 'Early Pandyan kingdom', '早期潘地亚王国', 'the kings of Korkai and Madurai, Neṭuñceḻiyaṉ of the Mangulam inscriptions, Mudukudumi Peruvaludhi\'s coins, Kharavela\'s tribute, the embassy to Augustus, the Roman trade at Alagankulam and Korkai, Nedunjeliyan II\'s victory at Talaiyalanganam, until the Kalabhras.',
         '科凯与马杜赖诸王，曼古拉姆铭文之内顿切利扬，穆杜古迪米·佩鲁瓦卢提之钱币，卡拉维拉所受之贡，遣使奥古斯都，阿拉甘古拉姆与科凯之罗马贸易，内顿切利扬二世塔莱亚兰加南之捷，至卡拉布拉止。'),
        (CHO, 'Early Cholas', '早期朱罗王朝', 'the kings of Uraiyur and Puhar, Karikala\'s victory at Venni, the civil war of Nalankilli and Nedunkilli, the trade described by the Periplus and Ptolemy, until the Kalabhras.',
         '乌拉尤尔与普哈尔诸王，卡里卡拉文尼之捷，纳兰吉利与内敦吉利之内战，《周航志》与托勒密所述之贸易，至卡拉布拉止。'),
        (CHE, 'Early Cheras', '早期哲罗王朝', 'the western branch at Muchiri-Vanchi and the Irumporai branch at Karur, the kings of the Pathitrupathu and the Pugalur inscriptions, the pepper trade of Muziris, until the decline of the 3rd–5th centuries.',
         '穆吉里斯-万吉之西支与格鲁尔之伊伦波莱支，《十首十组》与布格卢尔铭文所载诸王，穆吉里斯之胡椒贸易，至3—5世纪之衰落止。')]:
    s0, e0 = span_of(pid)
    rp(pid, [P(s0, e0, en, zh, (LONG_T[0] if A5 else '') + 'The whole polity' + ('' if A5 else ' (tier B, §1a Ph5)') + ': ' + nen,
               (LONG_T[1] if A5 else '') + '政权全期' + ('' if A5 else '（B级，§1a Ph5）') + '：' + nzh)], src='enwiki;ashoka_re2')
if VKU:
    PH[VKU] = [x['phase_id'] for x in d.phases(VKU)]

# ------------------------------------------------------------------ 4. RULERS (enwiki lists checked row by row; zhwiki cross-check; dates disputed throughout)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGACY14}
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role, *, sp='', ep='', cert='disputed', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MON, HOS = 'monarch', 'head_of_state'
RAJA, MAHA, CONS, KO = 'title.raja', 'title.maharaja', 'title.consul', 'title.ko'
# Avanti: the Pradyota dynasty (enwiki "Pradyota dynasty", the Puranic list of five kings, 138 years; Raychaudhuri for the order and the
# alternative names)
LA = ('enwiki "Pradyota dynasty" (Puranic list; reigns from the Puranic 138 years counted from 546 BCE); Raychaudhuri pp. 220–221', '英文维基“钵罗殊陀王朝”（往世书列表；在位年由往世书合计138年自前546年推算）；乔度里第220—221页')
R(AVA, None, 'Pradyota', '钵罗殊陀', -546, -523, RAJA, MON, sp='circa', ep='circa', alt_en='Chanda Pradyota Mahasena', alt_zh='暴恶钵罗殊陀大军',
  x_en='placed on the throne by his father, the minister Pulika; the Buddha\'s contemporary; captured Udayana of Vatsa; died on the day of Mahāvīra\'s passing (Jain tradition)', x_zh='其父大臣布利迦立之为王；与佛陀同时；俘跋蹉优填王；耆那教传说卒于大雄涅槃之日', lst=LA, src='enwiki;raychaudhuri_avanti')
R(AVA, None, 'Pālaka', '波罗迦', -523, -499, RAJA, MON, sp='circa', ep='circa',
  x_en='son of Pradyota, after the abdication of his brother Gopāla; Vatsa annexed in his reign; overthrown by a popular revolt (Mṛcchakaṭika)', x_zh='钵罗殊陀之子，其兄瞿波罗让位后即位；在位时吞跋蹉；为民变所推翻（《小泥车》）', lst=LA, src='enwiki;raychaudhuri_avanti')
R(AVA, None, 'Viśākhayūpa', '毗舍佉逾波', -499, -449, RAJA, MON, sp='circa', ep='circa',
  x_en='perhaps a son of Pālaka who ruled only at Māhiṣmatī (Raychaudhuri); not in the non-Puranic accounts', x_zh='或为波罗迦之子，仅治摩酰湿摩蒂（乔度里）；非往世书文献未载', lst=LA, src='enwiki;raychaudhuri_avanti')
R(AVA, None, 'Ajaka', '阿阇迦', -449, -428, RAJA, MON, sp='circa', ep='circa', alt_en='Āryaka', alt_zh='阿哩耶迦',
  x_en='Āryaka of the Mṛcchakaṭika, raised to the throne of Ujjayinī by the revolt against Pālaka', x_zh='即《小泥车》之阿哩耶迦，因反波罗迦之民变而登邬阇衍那王位', lst=LA, src='enwiki;raychaudhuri_avanti')
R(AVA, None, 'Nandivardhana', '难提伐弹那', -428, -408, RAJA, MON, sp='circa', ep='circa', alt_en='Avantivardhana', alt_zh='阿槃提伐弹那',
  x_en='probably a corruption of Avantivardhana; defeated by Śiśunāga of Magadha, who annexed Avanti (c. 400 BCE in the data)', x_zh='或为阿槃提伐弹那之讹；为摩揭陀悉输那伽所败，阿槃提遂亡（本数据作约前400年）', lst=LA, src='enwiki;raychaudhuri_avanti')
# Gandhara, Surasena, Panchala, Kuru
R(GAN, None, 'Nagnajit', '那揭尼耆', -700, '', RAJA, MON, sp='floruit', ep='unknown',
  x_en='named with his son Svarajit in the Śatapatha and Aitareya Brāhmaṇas; a Jain and Buddhist exemplar king', x_zh='与其子娑婆罗耆并见于《百道梵书》与《爱达罗氏梵书》；耆那教与佛教所称之模范王', lst=('enwiki "Gandhara" (late Vedic period)', '英文维基“健驮逻”（晚期吠陀时期）'))
R(GAN, None, 'Pukkusāti', '弗迦沙王', -540, '', RAJA, MON, sp='floruit', ep='unknown', alt_en='Pushkarasarin', alt_zh='布色羯逻娑利',
  x_en='contemporary of Bimbisāra (544–492 BCE in the data); repelled Pradyota of Avanti; known only from Buddhist texts written centuries later', x_zh='与频毗娑罗同时（本数据作前544—前492年）；击退阿槃提之钵罗殊陀；仅见于数百年后成书之佛教文献', lst=('enwiki "Pushkarasarin", "Mahajanapadas"', '英文维基“布色羯逻娑利”“列国时代”'))
R(SUR, None, 'Avantiputra', '阿槃提子', -480, '', RAJA, MON, sp='floruit', ep='unknown', alt_en='Subāhu', alt_zh='苏跋护',
  x_en='king of the Śūrasenas in the time of Mahākaccāna after the Buddha\'s death (the Madhura Sutta); son of an Avanti princess or of Pradyota', x_zh='佛灭后摩诃迦旃延时之苏罗娑王（《摩偷罗经》）；为阿槃提公主或钵罗殊陀之子', lst=('enwiki "Surasena", "Pradyota dynasty"', '英文维基“苏罗娑”“钵罗殊陀王朝”'))
LP = ('enwiki "Panchala" (Vedic period)', '英文维基“般遮罗”（吠陀时期）')
R(PCH, None, 'Keśin Dālbhya', '盖辛·达尔比亚', -850, '', RAJA, MON, sp='floruit', ep='unknown',
  x_en='approximately 900–750 BCE; nephew of the last Kuru king, under whom Pañcāla became the centre of Vedic culture', x_zh='约前900—前750年；末代俱卢王之甥，在其治下般遮罗成为吠陀文化中心', lst=LP)
R(PCH, None, 'Pravāhaṇa Jaivali', '钵罗婆诃那·耆婆利', -700, '', RAJA, MON, sp='floruit', ep='unknown',
  x_en='a philosopher-king of the Upaniṣads, contemporary of Janaka of Videha and Uddālaka Āruṇi (8th–7th centuries BCE)', x_zh='奥义书中之哲人王，与毗提诃之遮那迦及优陀罗迦·阿卢尼同时（前8—前7世纪）', lst=LP)
VK = VKU or KUR
LKU = ('enwiki "Parikshit", "Janamejaya" (Middle Vedic period, 12th–9th centuries BCE; the floruit is the middle of that range)', '英文维基“继绝王”“镇群王”（中吠陀时期，前12—前9世纪；在位年取该范围之中）')
R(VK, None, 'Parīkṣit', '继绝王', -1000, '', RAJA, MON, sp='floruit', ep='unknown',
  x_en='praised in the Atharvaveda (XX.127) as king of the Kurus; with his son he consolidated the Kuru state', x_zh='《阿闼婆吠陀》（XX.127）称颂之俱卢王；与其子巩固俱卢国家', lst=LKU, src='enwiki;witzel1995')
R(VK, None, 'Janamejaya', '镇群王', -1000, '', RAJA, MON, sp='floruit', ep='unknown',
  x_en='son of Parīkṣit; performed the aśvamedha as a great conqueror (Śatapatha Brāhmaṇa)', x_zh='继绝王之子；以大征服者身份行马祭（《百道梵书》）', lst=LKU, src='enwiki;witzel1995')
R(KUR, None, 'Koravya', '俱卢耶', -500, '', CONS, HOS, sp='floruit', ep='unknown',
  x_en='titular chieftain (king-consul) of the Kurus in the Buddha\'s time, of the Yudhiṭṭhila gotta (Raṭṭhapāla Sutta)', x_zh='佛陀时代俱卢之名义首领（王—执政官），属坚战族姓（《赖吒和罗经》）', lst=('enwiki "Kuru kingdom", "Mahajanapadas"', '英文维基“俱卢王国”“列国时代”'))
# Kalinga
LK = ('enwiki "Kharavela", "Mahameghavahana dynasty"', '英文维基“卡拉维拉”“摩诃美伽婆诃那王朝”')
R(KAL, None, 'Khāravela', '卡拉维拉', -60, '', MAHA, MON, sp='floruit', ep='unknown', alt_en='Kalinga-chakravartin', alt_zh='羯陵伽转轮王',
  x_en='third king of the line, crowned at 24; the Hāthigumphā inscription records the first 13 years of his reign; dated variously from the 2nd century BCE to the early 1st century CE (the floruit follows the data\'s date of Satakarni I, whom his second year names)', x_zh='该系第三王，二十四岁即位；象窟铭文载其在位前十三年；年代诸说自前2世纪至公元1世纪初不等（在位年依本数据中其第二年所及之娑多迦尼一世之年代）', lst=LK)
R(KAL, None, 'Kudepasiri', '库德帕西里', -50, '', MAHA, MON, sp='century', ep='unknown', alt_en='Vakradeva', alt_zh='瓦克拉德瓦',
  x_en='successor of Khāravela, styled Aira Mahārāja Kaliṅgādhipati Mahāmeghavāhana in the Mañcapurī cave inscription', x_zh='卡拉维拉之继承者，曼恰普里窟铭文称其为“圣大王、羯陵伽之主、摩诃美伽婆诃那”', lst=LK)
R(KAL, None, 'Siri Sada', '室利·萨达', 50, '', MAHA, MON, sp='century', ep='unknown',
  x_en='a Sada king of the Amaravati region named as Mahāmeghavāhana, Mahārāja of Kalinga and Mahisaka, in a Guntupalli inscription', x_zh='阿马拉瓦蒂地区之萨达王，贡图帕利铭文称其为摩诃美伽婆诃那、羯陵伽与摩希沙迦之大王', lst=LK)
# Satavahana (D4)
LSa = ('enwiki "List of Satavahana kings" (H. P. Ray\'s archaeological list, Sinopoli 2001)', '英文维基“百乘王朝君主列表”（雷依考古列表，辛诺波利2001年）')
LSb = (('enwiki "List of Satavahana kings" (S. Nagaraju\'s reigns from Gautamiputra on, matching the Saka-era anchor: Raychaudhuri p. 524)', '英文维基“百乘王朝君主列表”（乔达弥子以下用纳加拉朱之在位年，与塞种纪元定点相合：乔度里第524页）') if A4 else LSa)
R(SAT, 'R023569', 'Simuka', '西牟迦', -120, -100, RAJA, MON, sp='circa', ep='circa', x_en='"before 100 BCE" (Ray); the Kanaganahalli inscription of his year 16 is dated c. 110 BCE; founder named at Naneghat', x_zh='“前100年以前”（雷依）；其在位第十六年之卡纳加纳哈利铭文定于约前110年；那内加特铭文称为开国者', lst=LSa)
R(SAT, 'R023570', 'Kanha', '甘诃', -100, -70, RAJA, MON, sp='circa', ep='circa', alt_en='Krishna', alt_zh='克里希纳', x_en='Simuka\'s brother; his Nashik cave inscription names a mahāmātra', x_zh='西牟迦之弟；其纳西克窟铭文载大臣', lst=LSa)
R(SAT, 'R023571', 'Satakarni I', '娑多迦尼一世', -70, -60, RAJA, MON, sp='circa', ep='circa', x_en='performed the aśvamedha and rājasūya (Naneghat inscription of his widow Nayanika); Ollett counts one Satakarni, c. 88–42 BCE', x_zh='行马祭与王祭（其遗孀那耶尼迦之那内加特铭文）；奥勒特视为同一娑多迦尼，约前88—前42年', lst=LSa)
R(SAT, 'R023572', 'Satakarni II', '娑多迦尼二世', -50, -25, RAJA, MON, sp='circa', ep='circa', x_en='captured eastern Malwa; his architect Ānanda carved the southern gateway of Sanchi', x_zh='取东摩腊婆；其工匠阿难陀造桑奇南门', lst=LSa)
R(SAT, None, 'Hāla', '哈拉', 20, 24, RAJA, MON, sp='circa', ep='circa', x_en='author of the Gāhā Sattasaī in Maharashtri Prakrit; listed by Ray as a vassal of the Kshatrapas; 61–66 CE in Nagaraju\'s list', x_zh='摩诃剌陀俗语《七百咏》之作者；雷依列为西部总督之附庸；纳加拉朱列为公元61—66年', lst=LSa)
if A4:
    R(SAT, 'R023573', 'Gautamiputra Satakarni', '乔达弥子·娑多迦尼', 106, 130, MAHA, MON, sp='circa', ep='circa', x_en='destroyed the Kshaharatas after Nahapana\'s last date (Saka year 46 = 124 CE), his 18th year (Raychaudhuri); reigned at least 24 years (Nasik); 86–110 in Ray\'s list, 60–85 in Bhandare\'s', x_zh='于那哈帕纳最后纪年（塞种纪元46年即公元124年）后之其第十八年灭克沙哈拉塔（乔度里）；在位至少二十四年（纳西克）；雷依列为86—110年，班达雷作60—85年', lst=LSb, src='enwiki;raychaudhuri_avanti')
    R(SAT, 'R023574', 'Vasishthiputra Pulumavi', '婆悉什蒂子·补卢摩维', 130, 158, RAJA, MON, sp='circa', ep='circa', x_en='Siro Polemaios of Ptolemy, ruling from Paithan; the Nasik prashasti of his grandmother is dated in his 19th year', x_zh='托勒密之Siro Polemaios，都派坦；其祖母之纳西克颂文刻于其在位第十九年', lst=LSb)
    R(SAT, 'R023575', 'Vashishtiputra Satakarni', '婆悉什蒂子·娑多迦尼', 158, 165, RAJA, MON, sp='circa', ep='circa', alt_en='Shiva Sri Satakarni', alt_zh='湿婆室利·娑多迦尼', x_en='married a daughter of Rudradaman I; probably the "Satakarni, lord of Dakshinapatha" twice defeated by him', x_zh='娶楼陀罗达曼一世之女；或即为其两败之“德干之主娑多迦尼”', lst=LSb)
    R(SAT, 'R023576', 'Shivaskanda Satakarni', '湿婆塞建陀·娑多迦尼', 165, 172, RAJA, MON, sp='circa', ep='circa', lst=LSb)
    R(SAT, 'R023577', 'Yajna Sri Satakarni', '耶若室利·娑多迦尼', 172, 201, RAJA, MON, sp='circa', ep='circa', x_en='the last great king of the main line; recovered the western lands; ship coins; 170–199 (Sen), 152–181 (Ray)', x_zh='主系最后一位强王；收复西部之地；船纹钱；森作170—199年，雷依作152—181年', lst=LSb)
    R(SAT, 'R023578', 'Vijaya Satakarni', '毗阇耶·娑多迦尼', 201, 207, RAJA, MON, sp='circa', ep='circa', lst=LSb)
    R(SAT, None, 'Chandra Sri Satakarni', '旃陀罗室利·娑多迦尼', 207, 214, RAJA, MON, sp='circa', ep='circa', alt_en='Vasishthiputra Sri Chadha Satakarni', alt_zh='婆悉什蒂子·室利·查达·娑多迦尼', lst=LSb)
    R(SAT, None, 'Pulumavi IV', '补卢摩维四世', 214, 224, RAJA, MON, sp='circa', ep='circa', x_en='the last king of the main line, ruling until c. 225 CE; after him the kingdom divided', x_zh='主系末王，在位至约公元225年；其后王国分裂', lst=LSb)
else:
    R(SAT, 'R023573', 'Gautamiputra Satakarni', '乔达弥子·娑多迦尼', 86, 110, MAHA, MON, sp='circa', ep='circa', x_en='destroyed the Kshaharatas of Nahapana; 106–130 on the Saka-era reading of Nahapana\'s dates (Raychaudhuri)', x_zh='灭那哈帕纳之克沙哈拉塔；以塞种纪元解那哈帕纳年份则为106—130年（乔度里）', lst=LSa)
    R(SAT, 'R023574', 'Vasishthiputra Pulumavi', '婆悉什蒂子·补卢摩维', 110, 138, RAJA, MON, sp='circa', ep='circa', x_en='Siro Polemaios of Ptolemy, ruling from Paithan', x_zh='托勒密之Siro Polemaios，都派坦', lst=LSa)
    R(SAT, 'R023575', 'Vashishtiputra Satakarni', '婆悉什蒂子·娑多迦尼', 138, 145, RAJA, MON, sp='circa', ep='circa', alt_en='Shiva Sri Satakarni', alt_zh='湿婆室利·娑多迦尼', x_en='married a daughter of Rudradaman I', x_zh='娶楼陀罗达曼一世之女', lst=LSa)
    R(SAT, None, 'Shiva Shri Pulumavi', '湿婆室利·补卢摩维', 145, 152, RAJA, MON, sp='circa', ep='circa', x_en='Ray gives him and Shivaskanda the same years', x_zh='雷依将其与湿婆塞建陀列为同一年代', lst=LSa)
    R(SAT, 'R023576', 'Shivaskanda Satakarni', '湿婆塞建陀·娑多迦尼', 145, 152, RAJA, MON, sp='circa', ep='circa', lst=LSa)
    R(SAT, 'R023577', 'Yajna Sri Satakarni', '耶若室利·娑多迦尼', 152, 181, RAJA, MON, sp='circa', ep='circa', x_en='the last great king of the main line; ship coins', x_zh='主系最后一位强王；船纹钱', lst=LSa)
    R(SAT, 'R023578', 'Vijaya Satakarni', '毗阇耶·娑多迦尼', 181, 200, RAJA, MON, sp='circa', ep='circa', x_en='"until c. 200 CE" (Ray)', x_zh='“至约公元200年”（雷依）', lst=LSa)
    R(SAT, None, 'Chandra Sri Satakarni', '旃陀罗室利·娑多迦尼', 200, '', RAJA, MON, sp='circa', ep='unknown', x_en='a regional king of the south-eastern Deccan, 3rd century CE (Ray)', x_zh='德干东南之地方王，公元3世纪（雷依）', lst=LSa)
    R(SAT, None, 'Pulumavi IV', '补卢摩维四世', 220, '', RAJA, MON, sp='floruit', ep='unknown', alt_en='Pulumavi II', alt_zh='补卢摩维二世', x_en='"Pulumavi II" in Ray\'s list of the regional kings, 3rd century CE', x_zh='雷依地方诸王列表之“补卢摩维二世”，公元3世纪', lst=LSa)
# Tamil crowns (floruits from enwiki where it gives one; undated kings of the poems not added)
LPd = ('enwiki "Early Pandyan kingdom", "Netunceliyan I", "Nedunjeliyan II"', '英文维基“早期潘地亚王国”“内顿切利扬一世”“内顿切利扬二世”')
R(PDY, None, 'Netunceliyan', '内顿切利扬', -200, '', KO, MON, sp='floruit', ep='unknown', alt_en='Ariyappadai Kadantha Nedunjeliyan', alt_zh='战胜雅利安军之内顿切利扬',
  x_en='named in the Mangulam Tamil-Brāhmī inscriptions, 2nd century BCE (Mahadevan; enwiki c. 270 BCE); moved the capital from Korkai to Madurai', x_zh='见于曼古拉姆泰米尔婆罗米铭文，前2世纪（马哈德万；英文维基作约前270年）；自科凯迁都马杜赖', lst=LPd, src='enwiki;mahadevan2003')
R(PDY, None, 'Mudukudumi Peruvaludhi', '穆杜古迪米·佩鲁瓦卢提', -200, '', KO, MON, sp='floruit', ep='unknown',
  x_en='his coins from the Madurai area are dated to around 200 BCE; performed Vedic sacrifices', x_zh='马杜赖一带出土其钱币，定于约前200年；行吠陀祭', lst=LPd)
R(PDY, None, 'Nedunjeliyan II', '内顿切利扬二世', 210, '', KO, MON, sp='floruit', ep='unknown', alt_en='Talaiyalanganattu Seruvendra Nedunjeliyan', alt_zh='塔莱亚兰加南之胜者内顿切利扬',
  x_en='defeated the Chola, the Chera and five other kings at Talaiyalanganam and captured Mantharam Cheral Irumporai (early 3rd century CE); the king of the Maduraikkanchi', x_zh='于塔莱亚兰加南击败朱罗、哲罗及其他五王，俘曼塔拉姆·哲拉尔·伊伦波莱（3世纪初）；《马杜赖颂》所咏之王', lst=LPd)
LCo = ('enwiki "Early Cholas", "Karikala"', '英文维基“早期朱罗王朝”“卡里卡拉”')
R(CHO, None, 'Karikala', '卡里卡拉', -90, '', KO, MON, sp='floruit', ep='unknown', alt_en='Thirumavalavan', alt_zh='蒂鲁马瓦拉万',
  x_en='son of Ilamcetcenni; victor of Venni over the Chera and the Pandya (Paṭṭiṉappālai); c. 90 BCE in enwiki "Early Cholas", while the Venni synchronism with Adu Kottu Pattu Cheralathan (c. 180–190 CE in enwiki "Chera dynasty") would place him in the late 2nd century CE', x_zh='伊兰切特切尼之子；文尼之役击败哲罗与潘地亚（《港口之歌》）；英文维基“早期朱罗王朝”作约前90年，然与阿杜·科图·帕图·哲罗拉坦（英文维基“哲罗王朝”作约180—190年）文尼之役同时之说则将其置于2世纪末', lst=LCo)
R(CHO, None, 'Mudittalai Ko Perunar Killi', '穆迪塔莱·科·佩鲁纳尔吉利', 140, '', KO, MON, sp='floruit', ep='unknown',
  x_en='contemporary of the Chera Anthuvan Cheral Irumporai (c. 140 CE), whose city Karuvur his royal elephant entered', x_zh='与哲罗之安图万·哲拉尔·伊伦波莱（约140年）同时，其御象曾闯入卡鲁武尔城', lst=('enwiki "Chera dynasty"', '英文维基“哲罗王朝”'))
R(CHO, None, 'Nalankilli', '纳兰吉利', 180, '', KO, MON, sp='floruit', ep='unknown', alt_en='Killi', alt_zh='吉利',
  x_en='placed on the Chola throne by his relative, the Chera Chenguttuvan (c. 180 CE), after the battle of Neri-Vayil; fought a civil war with Nedunkilli', x_zh='哲罗森古图万（约180年）于内里-瓦伊尔之役后扶其亲属登朱罗王位；与内敦吉利内战', lst=('enwiki "Chera dynasty", "Early Cholas"', '英文维基“哲罗王朝”“早期朱罗王朝”'))
LCh = ('enwiki "Chera dynasty" (Pathitrupathu decads and dates)', '英文维基“哲罗王朝”（《十首十组》各组及年代）')
for en, zh, s, e, sp, ep, alt_en, alt_zh, xen, xzh in [
        ('Uthiyan Cheralathan', '乌提延·哲罗拉坦', 130, '', 'floruit', 'unknown', 'Vanavarampan', '瓦纳瓦兰班', 'earliest recorded king of the western branch (Muchiri-Vanchi); the hero of the lost first decad', '西支（穆吉里斯-万吉）最早有记载之王；佚失之第一组所咏'),
        ('Nedum Cheralathan', '内敦·哲罗拉坦', 155, '', 'floruit', 'unknown', 'Imayavaramban', '伊马亚瓦兰班', 'son of Uthiyan; Decad II; defeated the Kadambu and held Yavana sailors to ransom', '乌提延之子；第二组；击败卡丹布族，扣押耶槃那水手索赎'),
        ('Palyanai Chel Kelu Kuttuvan', '帕利亚奈·切尔·克卢·库图万', 155, 165, 'circa', 'circa', '', '', 'younger son of Uthiyan; Decad III; conquered the Kongu country', '乌提延之幼子；第三组；征服孔古地区'),
        ('Narmudi Cheral', '纳尔穆迪·哲拉尔', 180, 190, 'circa', 'circa', 'Kalankaikanni Narmudi Cheral', '卡兰凯坎尼·纳尔穆迪·哲拉尔', 'son of Nedum Cheralathan; Decad IV; killed Nannan of Ezhimala', '内敦·哲罗拉坦之子；第四组；杀埃齐马拉之南南'),
        ('Chenguttuvan', '森古图万', 180, '', 'floruit', 'unknown', 'Kadal Pirakottiya Vel Kelu Kuttuvan', '驱海之韦尔·克卢·库图万', 'son of Nedum Cheralathan; Decad V; hero of the Cilappatikāram; placed Killi on the Chola throne', '内敦·哲罗拉坦之子；第五组；《脚镯记》之主角；扶吉利登朱罗王位'),
        ('Adu Kottu Pattu Cheralathan', '阿杜·科图·帕图·哲罗拉坦', 180, 190, 'circa', 'circa', 'Perum Cheralathan', '佩伦·哲罗拉坦', 'son of Nedum Cheralathan; Decad VI; probably the Perum Cheralathan wounded by Karikala at Venni, who starved himself to death', '内敦·哲罗拉坦之子；第六组；或即文尼之役为卡里卡拉所伤而绝食死之佩伦·哲罗拉坦'),
        ('Anthuvan Cheral Irumporai', '安图万·哲拉尔·伊伦波莱', 140, '', 'floruit', 'unknown', '', '', 'Irumporai branch at Karuvur; father of Chelva Kadumko Vali Athan', '卡鲁武尔伊伦波莱支；切尔瓦·卡敦科·瓦利·阿坦之父'),
        ('Chelva Kadumko Vali Athan', '切尔瓦·卡敦科·瓦利·阿坦', 165, '', 'floruit', 'unknown', 'Athan Cheral Irumporai', '阿坦·哲拉尔·伊伦波莱', 'Decad VII; defeated the Pandyas and Cholas together; identified with Ko Athan Cheral Irumporai of the Pugalur inscriptions', '第七组；同时击败潘地亚与朱罗；比定为布格卢尔铭文之科·阿坦·哲拉尔·伊伦波莱'),
        ('Perum Cheral Irumporai', '佩伦·哲拉尔·伊伦波莱', 190, '', 'floruit', 'unknown', 'Perum Kadungon', '佩伦·卡敦贡', 'Decad VIII; took Thagadur from the Satyaputra Adigaiman; the Perum Kadungon of the Pugalur inscriptions', '第八组；自萨蒂亚补多罗阿迪盖曼取塔加杜尔；布格卢尔铭文之佩伦·卡敦贡'),
        ('Ilam Cheral Irumporai', '伊兰·哲拉尔·伊伦波莱', 190, 215, 'circa', 'circa', 'Kadungon Ilam Kadungo', '卡敦贡·伊兰·卡敦戈', 'Decad IX; defeated the Chola Perum Chola; the Ilam Kadungo invested in the Pugalur inscriptions', '第九组；击败朱罗之佩伦·朱罗；布格卢尔铭文所载受封之伊兰·卡敦戈'),
        ('Mantharam Cheral Irumporai', '曼塔拉姆·哲拉尔·伊伦波莱', 215, '', 'floruit', 'unknown', 'Yanaikatchai Mantharam Cheral Irumporai', '亚奈卡查伊·曼塔拉姆·哲拉尔·伊伦波莱', 'ruled from the Kolli Hills to Thondi; captured by Nedunjeliyan II at Talaiyalanganam, he escaped and recovered his lands', '据有自科利山至通迪之地；塔莱亚兰加南之役为内顿切利扬二世所俘，后脱逃并收复失地')]:
    R(CHE, None, en, zh, s, e, KO, MON, sp=sp, ep=ep, alt_en=alt_en, alt_zh=alt_zh, x_en=xen, x_zh=xzh, lst=LCh)
LEFT = sorted(LEGACY - USED)
assert not LEFT, LEFT

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY14:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
ABS, OLI = 'gov.mon.absolute', 'gov.rep.oligarchic'
VED, BRA, JAI, ZOR = 'rel.vedism', 'rel.brahmanism', 'rel.jainism', 'rel.zoroastrianism'
SKT, SHA_L, MAH_L, GAN_L, AMG, OTA = 'lang.sanskrit', 'lang.shauraseni_prakrit', 'lang.maharashtri_prakrit', 'lang.gandhari', 'lang.ardhamagadhi_prakrit', 'lang.old_tamil'
IA, TAM = 'eth.indo_aryan', 'eth.tamil'
IAN = ('Grouping kept: the ruling clans are not named as peoples in the vocabulary', '保留族群总称：统治氏族在词表中无单列民族')
MVD = ('Vedic royal ritual; the śramaṇa movements beside it', '吠陀王家祭祀，与沙门诸派并存')
def jbasic(pid, gov, gnote, seat, snote, rel, rnote, lang, lnote, eth=IA, enote=IAN, rcert='probable'):
    s0, e0 = span_of(pid)
    att(pid, 'government_type', gov, '', s0, e0, nen=gnote[0], nzh=gnote[1])
    if seat:
        att(pid, 'capital', seat, 'seat', s0, e0, nen=snote[0], nzh=snote[1])
    att(pid, 'religion', rel, 'official', s0, e0, nen=rnote[0], nzh=rnote[1], cert=rcert)
    att(pid, 'language', lang, 'official', s0, e0, nen=lnote[0], nzh=lnote[1], cert='disputed')
    att(pid, 'ethnic_group', eth, 'ruling', s0, e0, nen=enote[0], nzh=enote[1])
SHN = ('A Middle Indo-Aryan vernacular of the Doab and Mathurā (the later Shauraseni Prakrit)', '河间地与秣菟罗之中古印度-雅利安俗语（后来之首罗犀那俗语）')
jbasic(MAT, ABS, ('Hereditary kings (Virāṭa in the epic)', '世袭国王（史诗中之毗罗吒）'), 'place.viratanagara', ('Virāṭanagara (Bairat)', '毗罗城（拜拉特）'), VED, MVD, SHA_L, SHN)
jbasic(CED, ABS, ('Hereditary kings (Śiśupāla in the epic)', '世袭国王（史诗中之童护）'), 'place.suktimati', ('Suktimatī (Sotthivatīnagara), site uncertain', '苏克蒂马提（索蒂瓦蒂城），地望未定'), VED, MVD, SHA_L, SHN)
jbasic(GAN, ABS, ('Hereditary kings (Nagnajit, Pukkusāti)', '世袭国王（那揭尼耆、布色羯逻娑利）'), 'place.taksasila', ('Takṣaśilā, with Puṣkalāvatī', '呾叉始罗，另有布色羯逻伐底'), VED,
       ('Vedic religion; the Brāhmaṇas note the royal family\'s non-Brahmanical leanings', '吠陀宗教；梵书称其王室有非婆罗门倾向'), GAN_L, ('Gāndhārī, the Middle Indo-Aryan language of the north-west (written in Kharoṣṭhī from the Achaemenid period)', '犍陀罗语，西北之中古印度-雅利安语（阿契美尼德时期起以佉卢文书写）'))
jbasic(ASM, ABS, ('Hereditary kings of Potana', '褒怛那之世袭国王'), 'place.podana', ('Potana (Bodhan)', '褒怛那（博丹）'), VED, MVD, MAH_L, ('A southern Middle Indo-Aryan vernacular (the later Maharashtri Prakrit)', '南部中古印度-雅利安俗语（后来之摩诃剌陀俗语）'))
jbasic(AVA, ABS, ('Hereditary kings of the Pradyota house; Āryaka raised by a popular revolt', '钵罗殊陀王族之世袭国王；阿哩耶迦由民变拥立'), 'place.ujjayini', ('Ujjayinī (Ujjain), the capital of the united Avanti', '邬阇衍那（乌贾因），统一之阿槃提都城'), VED,
       ('Brahmanical royal religion; Jain and Buddhist sources each claim Pradyota; Avanti a centre of early Buddhism', '婆罗门王家宗教；耆那教与佛教文献各称钵罗殊陀为其信徒；阿槃提为早期佛教中心'), MAH_L, ('A western Middle Indo-Aryan vernacular (Avantī Prakrit has no code of its own)', '西部中古印度-雅利安俗语（阿槃提俗语无单独代码）'), rcert='disputed')
s0, e0 = span_of(AVA)
att(AVA, 'capital', 'place.mahishmati', 'secondary', s0, e0, 'false', 'Māhiṣmatī, the centre of southern Avanti', '摩酰湿摩蒂，南阿槃提之中心')
jbasic(SUR, ABS, ('Hereditary kings of Mathurā (Avantiputra)', '秣菟罗之世袭国王（阿槃提子）'), 'place.mathura', ('Mathurā', '秣菟罗'), VED, MVD, SHA_L, ('The vernacular of the Śūrasena country, from which Shauraseni Prakrit takes its name', '首罗犀那之俗语，首罗犀那俗语即以此得名'))
jbasic(KAM, OLI, ('A republic (saṅgha) under a titular king-consul (Pāṇini, Arthaśāstra)', '以名义上之王—执政官为首之共和国（僧伽；波你尼、《政事论》）'), None, None, ZOR,
       ('Zoroastrian practices (the killing of noxious creatures, as in the Vendidad) recorded in the Jātakas', '本生经所载拜火教习俗（如《辟邪经》所言杀害害虫）'), 'lang.avestan', ('An Eastern Iranian language close to Younger Avestan (Yāska\'s śavati); not Avestan itself', '近于新阿维斯陀语之东伊朗语（雅斯迦所举śavati一词）；非阿维斯陀语本身'),
       eth='eth.iranian_peoples', enote=('Grouping: the Kambojas are not a separate people in the vocabulary', '族群总称：词表中无单列剑浮沙人'), rcert='disputed')
d.delete_term('places', 'place.rajapuri', reason='legacy capital of Kamboja (Rajouri) dropped: the Kamboja capital Rājapura is unlocated and the Kambojas are placed in eastern Afghanistan (S153); no other use', source=W)
# Kuru and Pañcāla: monarchy, then republic
def kuru_rows(pid, s0, e0, early, late):
    if early and late:
        att(pid, 'government_type', ABS, '', s0, -550, 'true', 'Kings with the sabhā and samiti, a purohita, army chief and heralds; tribute (bali) from the people and neighbours', '国王设议事会与民众大会、宫廷祭司、军队首领与传令官；向民众与邻族征收贡赋')
        att(pid, 'government_type', OLI, '', -550, e0, 'false', 'A republic under a king-consul (rājaśabdopajīvin) by the Buddha\'s time (Arthaśāstra)', '佛陀时代为以王—执政官为首之共和国（“以王号为生”，《政事论》）', cert='disputed')
        att(pid, 'capital', 'place.hastinapura', 'seat', s0, -550, 'true', 'Āsandīvat (Assandh) first, then Hastinapura', '先都阿桑迪瓦特（阿桑德），后都象城', cert='disputed')
        att(pid, 'capital', 'place.indraprastha', 'seat', -550, e0, 'false', 'Indapatta (Indraprastha) in the Jātakas', '本生经之因陀波特（天帝城）', cert='disputed')
        att(pid, 'language', SKT, 'official', s0, -550, 'true', 'Vedic Sanskrit, the language of the Kuru dialect of the Mantras and Brāhmaṇas (Witzel)', '吠陀梵语，曼怛罗与梵书之俱卢方言（维策尔）', cert='disputed')
        att(pid, 'language', SHA_L, 'official', -550, e0, 'false', SHN[0], SHN[1], cert='disputed')
    elif early:
        att(pid, 'government_type', ABS, '', s0, e0, 'true', 'Kings with the sabhā and samiti, a purohita, army chief and heralds; tribute (bali) from the people and neighbours', '国王设议事会与民众大会、宫廷祭司、军队首领与传令官；向民众与邻族征收贡赋')
        att(pid, 'capital', 'place.hastinapura', 'seat', s0, e0, 'true', 'Āsandīvat (Assandh) first, then Hastinapura', '先都阿桑迪瓦特（阿桑德），后都象城', cert='disputed')
        att(pid, 'language', SKT, 'official', s0, e0, 'true', 'Vedic Sanskrit, the language of the Kuru dialect of the Mantras and Brāhmaṇas (Witzel)', '吠陀梵语，曼怛罗与梵书之俱卢方言（维策尔）', cert='disputed')
    else:
        att(pid, 'government_type', OLI, '', s0, e0, 'true', 'A republic under a king-consul (rājaśabdopajīvin) by the Buddha\'s time (Arthaśāstra)', '佛陀时代为以王—执政官为首之共和国（“以王号为生”，《政事论》）', cert='disputed')
        att(pid, 'capital', 'place.indraprastha', 'seat', s0, e0, 'true', 'Indapatta (Indraprastha) in the Jātakas', '本生经之因陀波特（天帝城）', cert='disputed')
        att(pid, 'language', SHA_L, 'official', s0, e0, 'true', SHN[0], SHN[1], cert='disputed')
    att(pid, 'religion', VED, 'official', s0, e0, nen='Vedic religion, transformed into Brahmanism by the śrauta reform of the Kuru kings (Witzel)', nzh='吠陀宗教，经俱卢诸王之天启祭改革转为婆罗门教（维策尔）')
    att(pid, 'ethnic_group', IA, 'ruling', s0, e0, nen='Grouping kept: the Bharata and Pūru clans are not named as peoples in the vocabulary', nzh='保留族群总称：婆罗多与补卢氏族在词表中无单列民族')
s0, e0 = span_of(KUR)
kuru_rows(KUR, s0, e0, A2, True)
if VKU:
    kuru_rows(VKU, -1200, -800, True, False)
s0, e0 = span_of(PCH)
att(PCH, 'government_type', ABS, '', s0, -500, 'true', 'Hereditary kings (Keśin Dālbhya, Pravāhaṇa Jaivali)', '世袭国王（盖辛·达尔比亚、钵罗婆诃那·耆婆利）')
att(PCH, 'government_type', OLI, '', -500, e0, 'false', 'An oligarchic confederacy under a king-consul from c. 500 BCE (Arthaśāstra)', '约前500年起为以王—执政官为首之寡头联盟（《政事论》）', cert='disputed')
att(PCH, 'capital', 'place.kampilya', 'seat', s0, e0, 'true', 'Kāmpilya (Kampil), capital of southern Pañcāla', '劫比罗（坎皮尔），南般遮罗之都', cert='disputed')
att(PCH, 'capital', 'place.ahichchhatra', 'secondary', s0, e0, 'false', 'Ahichchhatra, capital of northern Pañcāla', '阿希奇切特拉，北般遮罗之都', cert='disputed')
att(PCH, 'religion', VED, 'official', s0, e0, nen='The centre of Vedic culture after the Kurus; the Upaniṣadic teachings of Pravāhaṇa Jaivali', nzh='俱卢之后之吠陀文化中心；钵罗婆诃那·耆婆利之奥义书教说')
att(PCH, 'language', SKT, 'official', s0, -500, 'false', 'Vedic Sanskrit of the late Vedic texts', '晚期吠陀文献之吠陀梵语', cert='disputed')
att(PCH, 'language', SHA_L, 'official', -500, e0, 'true', SHN[0], SHN[1], cert='disputed')
att(PCH, 'ethnic_group', IA, 'ruling', s0, e0, nen=IAN[0], nzh=IAN[1])
# Kalinga, Satavahanas, Tamil crowns
s0, e0 = span_of(KAL)
att(KAL, 'government_type', ABS, '', s0, e0, nen='Hereditary kings (Kalingādhipati) with officials, regular taxes and remissions (Hāthigumphā inscription)', nzh='世袭国王（羯陵伽之主），设官吏，定期征税与蠲免（象窟铭文）')
att(KAL, 'capital', 'place.toshali', 'seat', s0, e0, nen='Kalinganagara, identified with Tosali (Sisupalgarh)', nzh='羯陵伽城，比定为托萨利（西苏帕尔加尔）', cert='disputed')
att(KAL, 'religion', JAI, 'official', s0, e0, nen='Khāravela\'s inscription opens with the Jain salutation; he honoured all sects', nzh='卡拉维拉铭文以耆那教礼敬文开篇；其尊崇各派')
att(KAL, 'language', AMG, 'official', s0, e0, nen='The Prakrit of the Hāthigumphā inscription (Brāhmī script)', nzh='象窟铭文之俗语（婆罗米文）', cert='disputed')
att(KAL, 'ethnic_group', IA, 'ruling', s0, e0, nen=IAN[0], nzh=IAN[1])
att(SAT, 'government_type', ABS, '', -120, 224, nen='Hereditary kings with princely viceroys, mahārathis and mahābhojas, and districts (āhāras) under governors', nzh='世袭国王，以王子为总督，设大车骑与大食邑主，诸县（阿诃罗）由总督治理')
att(SAT, 'capital', 'place.pratishthana', 'seat', -120, 224, 'true', 'Pratiṣṭhāna (Paithan); Ptolemy\'s capital of Pulumavi', '普拉提须萨纳（派坦）；托勒密所载补卢摩维之都')
att(SAT, 'capital', 'place.dhanyakataka', 'secondary', G1, 224, 'false', 'Dhānyakaṭaka (Dharanikota) by the Amaravati stupa, the eastern centre of the later kings', '阿马拉瓦蒂大塔旁之驮那羯磔迦（达拉尼科塔），后期诸王之东部中心', cert='disputed')
att(SAT, 'religion', BRA, 'official', -120, 224, nen='Vedic sacrifices of Satakarni I; Gautamiputra "unique Brahmana"; generous patronage of Buddhist monasteries', nzh='娑多迦尼一世之吠陀祭；乔达弥子称“独一婆罗门”；广施佛教寺院')
att(SAT, 'language', MAH_L, 'official', -120, 224, nen='Prakrit of the inscriptions and of Hāla\'s Gāhā Sattasaī', nzh='诸铭文与哈拉《七百咏》之俗语')
att(SAT, 'ethnic_group', IA, 'ruling', -120, 224, nen='Grouping kept: the Andhra of the Purāṇas is not a people in the vocabulary', nzh='保留族群总称：往世书之安达罗在词表中无单列民族')
TRL = ('Vedic sacrifices performed by kings (Mudukudumi Peruvaludhi, Rajasuyam Vetta Perunar Killi) beside Tamil cults; kings and officers gave cave beds to Jain monks (Mangulam, Pugalur)', '诸王行吠陀祭（穆杜古迪米·佩鲁瓦卢提、行王祭之佩鲁纳尔吉利），与泰米尔本土崇拜并存；国王与官员为耆那教僧凿石床（曼古拉姆、布格卢尔）')
for pid, seats in [(PDY, [('place.korkai', 'seat', None, -200, 'false', 'Korkai, the first capital', '科凯，初都'),
                          ('place.madurai', 'seat', -200, None, 'true', 'Madurai (Koodal), the capital from Netunceliyan', '马杜赖（古达尔），自内顿切利扬起为都')]),
                   (CHO, [('place.uraiyur', 'seat', None, None, 'true', 'Uraiyur', '乌拉尤尔'), ('place.puhar', 'secondary', None, None, 'false', 'Kaveripattinam (Puhar), the port capital', '高韦里帕蒂纳姆（普哈尔），港都')]),
                   (CHE, [('place.karur', 'seat', None, None, 'true', 'Vanchi-Karuvur (Karur), seat of the Irumporai branch', '万吉-卡鲁武尔（格鲁尔），伊伦波莱支驻地'),
                          ('place.vanchi', 'secondary', None, None, 'false', 'Muchiri-Vanchi, seat of the western branch', '穆吉里斯-万吉，西支驻地')])]:
    s0, e0 = span_of(pid)
    att(pid, 'government_type', ABS, '', s0, e0, nen='Hereditary kings (vendar) with assemblies and officers; disputed successions common', nzh='世袭国王（文达尔），设会议与官吏；王位之争常见')
    for seat, role, a, b, prim, nen, nzh in seats:
        att(pid, 'capital', seat, role, a if a is not None else s0, b if b is not None else e0, prim, nen, nzh, cert='disputed')
    att(pid, 'religion', BRA, 'official', s0, e0, nen=TRL[0], nzh=TRL[1], cert='disputed')
    att(pid, 'language', OTA, 'official', s0, e0, nen='Old Tamil of the Sangam poems and the Tamil-Brāhmī inscriptions', nzh='桑伽姆诗歌与泰米尔婆罗米铭文之古泰米尔语')
    att(pid, 'ethnic_group', TAM, 'ruling', s0, e0)

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen.strip(), note_zh=nzh.strip(), source=W)
POPN = ('Population: estimate from an assumed density (order of magnitude; every credible value gives the same grade, D11).',
        '人口：按假定密度估计（数量级；一切可信数值所得等级相同，D11）。')
def J(a, y, nen, nzh, p, py=None):
    return [(a, y, 'derived', W, 'disputed', p, py or y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + POPN[0], '面积：' + nzh + '（推算；数量级）。' + POPN[1])]
TABLE = {
 MAT: J(20, -450, 'the Matsya country of Alwar, Jaipur and part of Bharatpur, about 20 thousand km²', '阿尔瓦尔、斋浦尔及巴拉特布尔一部之摩差国，约2万平方公里', 0.5),
 CED: J(25, -500, 'Bundelkhand between the Yamunā and the Ken, about 25 thousand km²', '亚穆纳河与肯河之间之本德尔肯德，约2.5万平方公里', 0.5),
 PCH: J(50, -700, 'northern and southern Pañcāla in Rohilkhand and the central Doab, about 50 thousand km²', '罗希尔坎德与中河间地之南北般遮罗，约5万平方公里', 1.1) + J(48, -450, 'the Pañcāla confederacy of the Mahājanapada list, about 48 thousand km²', '列国名录中之般遮罗联盟，约4.8万平方公里', 1.05),
 GAN: J(40, -550, 'the Peshawar valley and the north-western Punjab round Takṣaśilā, about 40 thousand km² (Kashmir, held at times, excluded)', '白沙瓦河谷与呾叉始罗周围之旁遮普西北，约4万平方公里（时或兼有之迦湿弥罗不计）', 0.9),
 ASM: J(30, -450, 'the upper Godāvarī round Potana with Mūlaka, about 30 thousand km²', '褒怛那周围之戈达瓦里河上游连同慕罗迦，约3万平方公里', 0.6),
 AVA: J(85, -425, 'Malwa and the Narmadā valley, about 85 thousand km² (the legacy figure 83; Vatsa, annexed c. 425 BCE, was governed by a prince at Kauśāmbī)', '摩腊婆与讷尔默达河谷，约8.5万平方公里（旧数据8.3万；约前425年所吞之跋蹉由王子治于憍赏弥）', 2.0),
 SUR: J(10, -450, 'the Braj country round Mathurā, about 10 thousand km²', '秣菟罗周围之布拉吉地区，约1万平方公里', 0.35),
 KAM: J(25, -550, 'the Kamboja country of eastern Afghanistan, about 25 thousand km² (location disputed)', '阿富汗东部之剑浮沙国，约2.5万平方公里（地望有争议）', 0.3),
 KAL: J(150, -60, 'Kalinga (Cliopatria 129 thousand km² for the Maurya-era region) with South Kosala under Khāravela, about 150 thousand km²; Cliopatria\'s Mahāmeghavāhana polygon (1.66 million km², 170–165 BCE) maps his claimed campaigns and is not used', '卡拉维拉时之羯陵伽（Cliopatria孔雀时期区域12.9万平方公里）连同南憍萨罗，约15万平方公里；Cliopatria摩诃美伽婆诃那多边形（166万平方公里，前170—前165年）绘其所称征伐之地，不采用', 2.3),
 PDY: J(40, 100, 'the Pandya country of the Vaigai and Tamraparni basins, about 40 thousand km² (the legacy 150 exceeded the Tamil country\'s share)', '韦盖河与塔姆拉帕尔尼河流域之潘地亚国，约4万平方公里（旧数据15万超出其在泰米尔地区之份额）', 1.2),
 CHO: J(30, 100, 'the Kaveri valley and delta, about 30 thousand km² (Cliopatria\'s symbolic polygon 29 thousand)', '高韦里河谷与三角洲，约3万平方公里（Cliopatria象征性多边形2.9万）', 0.95),
 CHE: J(40, 150, 'central Kerala and the Kongu country, about 40 thousand km² (the legacy 100 is too large; Cliopatria 25 thousand)', '喀拉拉中部与孔古地区，约4万平方公里（旧数据10万过大；Cliopatria为2.5万）', 0.85),
}
if A2:
    TABLE[KUR] = J(45, -1000, 'the Kuru realm of Kurukṣetra, Haryana and the upper Doab at its height, about 45 thousand km²', '鼎盛时据俱卢之野、哈里亚纳与上河间地之俱卢国，约4.5万平方公里', 0.6) + J(15, -450, 'the Kuru republic of the Buddha\'s time round Indapatta and Thanesar, about 15 thousand km²', '佛陀时代因陀波特与塔内萨尔周围之俱卢共和国，约1.5万平方公里', 0.42)
else:
    TABLE[KUR] = J(15, -450, 'the Kuru republic of the Buddha\'s time round Indapatta and Thanesar, about 15 thousand km²', '佛陀时代因陀波特与塔内萨尔周围之俱卢共和国，约1.5万平方公里', 0.4)
    TABLE[VKU] = J(45, -1000, 'the Kuru realm of Kurukṣetra, Haryana and the upper Doab, about 45 thousand km²', '据俱卢之野、哈里亚纳与上河间地之俱卢国，约4.5万平方公里', 0.5)
SATP = ('Population: estimate at about 8–9 persons per km² of the controlled Deccan (order of magnitude; D11).', '人口：按所控德干每平方公里约8至9人估计（数量级；D11）。')
TABLE[SAT] = [(658, -100, 'gis', 'cliopatria', 'disputed', 5.5, -100, 'estimate', W, 'disputed', 'Area: Cliopatria\'s Satavahana polygon of 144–92 BCE, 658 thousand km². ' + SATP[0], '面积：Cliopatria前144—前92年百乘多边形，65.8万平方公里。' + SATP[1]),
              (600, 50, 'derived', W, 'disputed', 5.0, 50, 'estimate', W, 'disputed', 'Area: Cliopatria\'s polygons (658–890 thousand km²) without the north-western Deccan held by Nahapana, about 600 thousand km² (derived). ' + SATP[0], '面积：Cliopatria多边形（65.8万至89万平方公里）除去那哈帕纳所据之德干西北，约60万平方公里（推算）。' + SATP[1]),
              (890, 120 if A4 else 100, 'gis', 'cliopatria', 'disputed', 8.0, 120 if A4 else 100, 'estimate', W, 'disputed', 'Area: Cliopatria\'s Satavahana polygon of ' + ('106–126 CE' if A4 else '27 BCE–105 CE') + ', 890 thousand km² (Gautamiputra\'s realm at its widest). ' + SATP[0], '面积：Cliopatria ' + ('公元106—126年' if A4 else '前27—公元105年') + '百乘多边形，89万平方公里（乔达弥子疆域最广时）。' + SATP[1]),
              (750, 190, 'gis', 'cliopatria', 'disputed', 6.8, 190, 'estimate', W, 'disputed', 'Area: Cliopatria\'s Satavahana polygon of 184–206 CE, 750 thousand km². ' + SATP[0], '面积：Cliopatria公元184—206年百乘多边形，75万平方公里。' + SATP[1])]
for pid in B2:
    rows = ph_rows(pid)
    assert len(rows) == len(TABLE[pid]), (pid, rows)
    for (sid, s, e), vals in zip(rows, TABLE[pid]):
        M(sid, *vals)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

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
        if not pid or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    if not any(p in B2 for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
CC_ = dict(start_precision='circa', end_precision='circa', certainty='disputed')
EVS = []
EVS.append(ev('Pradyota\'s accession in Avanti', '钵罗殊陀登阿槃提王位', 'evt.coup', -546, -546, [(AVA, 'party', 'start')],
              'The minister Pulika (Puṇika) killed his master, the last Vītihotra king of Ujjayinī, and anointed his son Pradyota "in the very sight of the Kshatriyas" (Purāṇas).',
              '大臣布利迦杀其主邬阇衍那末代毗底诃特罗王，“当诸刹帝利之面”为其子钵罗殊陀灌顶（往世书）。', src='enwiki;raychaudhuri_avanti', **CC_))
EVS.append(ev('Achaemenid conquest of the Indus borderlands', '阿契美尼德征服印度河边地', 'evt.invasion', -535, -518, [(ACH, 'party', ''), (KAM, 'party', 'end'), (GAN, 'party', 'end')],
              'Cyrus II annexed the land west of the Indus and destroyed the Kamboja city of Kāpiśī (c. 535–530 BCE); Darius I pushed to the Jhelum and made Gandhāra a satrapy (c. 518 BCE; Gandāra in the Behistun inscription).',
              '居鲁士二世并印度河以西之地，毁剑浮沙城迦毕试（约前535—前530年）；大流士一世推进至杰赫勒姆河，设健驮逻行省（约前518年；贝希斯敦铭文之Gandāra）。', src='enwiki', **CC_))
EVS.append(ev('Avanti–Gandhāra war', '阿槃提—健驮逻战争', 'evt.war', -530, -530, [(AVA, 'party', ''), (GAN, 'party', '')],
              'Pradyota of Avanti attacked Pukkusāti of Gandhāra and failed; he was saved only because Pukkusāti was drawn into a war with the Pāṇḍavas of the Punjab (Buddhist tradition).',
              '阿槃提钵罗殊陀攻健驮逻弗迦沙王未果，因弗迦沙王卷入与旁遮普般度族之战方得幸免（佛教传说）。', **CC_))
EVS.append(ev('Avanti–Vatsa war', '阿槃提—跋蹉战争', 'evt.war', -495, -495, [(AVA, 'party', ''), (VAT, 'party', '')],
              'Pradyota\'s second campaign against Vatsa, during which King Śatānīka died; Pradyota took the young Udayana captive, married him to his daughter Vāsavadattā and restored him under his influence.',
              '钵罗殊陀第二次攻跋蹉，跋蹉王百军卒于其间；钵罗殊陀俘年幼之优填王，以女瓦萨瓦达塔妻之，复其位而控之。', **CC_))
EVS.append(ev('Conquests of Mahapadma Nanda', '摩诃帕德摩·难陀之征服', 'evt.invasion', -345, -340, [(NAN, 'party', ''), (MAT, 'party', 'end'), (KUR, 'party', 'end'), (PCH, 'party', 'end'), (SUR, 'party', 'end'), (ASM, 'party', 'end')],
              'Mahapadma Nanda, "destroyer of all Kshatriyas", subdued the Kurus, Pañcālas, Śūrasenas, Aśmakas, Kalingas and other peoples and brought most of northern India under one sovereign at Pāṭaliputra (Purāṇas; Raychaudhuri). Matsya is not named but lies inside Cliopatria\'s Nanda realm.',
              '摩诃帕德摩·难陀号“刹帝利之灭者”，征服俱卢、般遮罗、苏罗娑、阿湿波、羯陵伽等族，使北印度大部归华氏城一主（往世书；乔度里）。摩差未见于列表，然在Cliopatria之难陀疆域内。', src='enwiki;raychaudhuri_avanti', **CC_))
if VKU:
    EVS.append(ev('Defeat of the Kurus by the Śālvas', '俱卢为沙鲁瓦人所败', 'evt.invasion', -800, -800, [(VKU, 'party', 'end'), (PCH, 'affected', '')],
                  'The Kurus declined after a defeat by the non-Vedic Śālva tribe; the centre of Vedic culture moved east to Pañcāla under Keśin Dālbhya, nephew of the last Kuru king.',
                  '俱卢为非吠陀之沙鲁瓦部所败而衰落；吠陀文化中心东移至末代俱卢王之甥盖辛·达尔比亚治下之般遮罗。', src='enwiki;witzel1995', **CC_))
EVS.append(ev('Khāravela\'s western campaign', '卡拉维拉之西征', 'evt.war', -65, -65, [(KAL, 'party', ''), (SAT, 'party', '')],
              'In his second year Khāravela sent an army of cavalry, elephants, infantry and chariots westward "disregarding Satakarni" and threatened the city of the Asikas (or Musikas) on the Krishna; scholars read it as a war, a tribute or a march through friendly land.',
              '卡拉维拉在位第二年“不顾娑多迦尼”遣骑、象、步、车之军西进，威胁克里希纳河畔阿西迦（或穆西迦）之城；学者或解为战争，或解为纳贡，或解为借道友邦。', src='enwiki', **CC_))
EVS.append(ev('Khāravela\'s campaigns in Magadha', '卡拉维拉征摩揭陀', 'evt.invasion', -60, -55, [(KAL, 'party', '')],
              'In his eighth and twelfth years Khāravela stormed Gorathagiri, besieged Rājagṛha and made the king of Magadha (Bahasatimita) bow at his feet, bringing back a Jina image taken by a Nanda king.',
              '卡拉维拉在位第八与第十二年攻破戈拉塔吉里，围王舍城，使摩揭陀王（巴哈萨提密多）拜伏，携回昔日难陀王所掠之耆那像。', src='enwiki', **CC_))
EVS.append(ev('Khāravela\'s victory over the Tamil confederacy', '卡拉维拉击破泰米尔联盟', 'evt.war', -58, -58, [(KAL, 'party', ''), (PDY, 'party', '')],
              'Khāravela broke up the confederacy of the Tamil (Tramira) countries, 113 years old, that had threatened Kalinga, and the Pandya king sent pearls and jewels to Kalinganagara.',
              '卡拉维拉击破威胁羯陵伽已达一百一十三年之泰米尔（Tramira）诸国联盟，潘地亚王送珍珠珠宝至羯陵伽城。', src='enwiki', **CC_))
EVS.append(ev('Pandyan embassy to Augustus', '潘地亚遣使奥古斯都', 'evt.treaty', 13, 13, [(PDY, 'party', ''), (ROM, 'party', '')],
              'An Indian king "named Pandion or, according to others, Porus" sent an embassy to Augustus, met at Damascus by Nicolaus of Damascus (Strabo XV.1.4, 73).',
              '一位“名为潘迪翁、或曰波鲁斯”之印度王遣使奥古斯都，大马士革之尼古拉于大马士革遇之（斯特拉波XV.1.4、73）。', src='enwiki', **CC_))
EVS.append(ev('Western Kshatrapa conquest of the north-western Deccan', '西部总督征服德干西北', 'evt.invasion', 15, 40, [(SAT, 'party', 'phase'), (KSH, 'party', '')],
              'The Kshaharata Kshatrapas under Nahapana extended their rule over the northern Deccan, the northern Konkan and the passes between, attested by the inscriptions of his son-in-law Rishabhadatta at Nashik and Karla.',
              '那哈帕纳治下之克沙哈拉塔总督将统治扩展至德干北部、北孔坎及其间山口，其婿里沙跋达多于纳西克与卡尔拉之铭文为证。', src='enwiki', **CC_))
GV = 124 if A4 else 104
EVS.append(ev('Gautamiputra Satakarni\'s victory over Nahapana', '乔达弥子·娑多迦尼击败那哈帕纳', 'evt.war', GV, GV, [(SAT, 'party', ''), (KSH, 'party', 'end')],
              'In his 18th year Gautamiputra Satakarni destroyed the Kshaharata family, restruck Nahapana\'s coins (the Jogalthembi hoard) and regranted land at Nashik that had belonged to Rishabhadatta; ' + ('Raychaudhuri dates it after Nahapana\'s Saka year 46 (124 CE).' if A4 else 'c. 104 CE on Ray\'s chronology (Saka year 46 = 124 CE on the alternative).'),
              '乔达弥子·娑多迦尼于在位第十八年灭克沙哈拉塔家族，重打那哈帕纳钱币（焦加尔滕比窖藏），并将原属里沙跋达多之纳西克土地重新赐予；' + ('乔度里定于那哈帕纳塞种纪元46年（公元124年）之后。' if A4 else '按雷依纪年约在公元104年（另说塞种纪元46年即公元124年）。'), src='enwiki;raychaudhuri_avanti', **CC_))
EVS.append(ev('Rudradaman I\'s victories over the Satavahanas', '楼陀罗达曼一世击败百乘王朝', 'evt.war', 150, 150, [(SAT, 'party', ''), (WSA, 'party', '')],
              'The Junagadh inscription of Rudradaman I (150 CE) records that he twice defeated "Satakarni, lord of Dakshinapatha" but spared him because of their close relationship, regaining Nahapana\'s former lands except Pune and Nashik.',
              '楼陀罗达曼一世之朱纳格特铭文（公元150年）载其两败“德干之主娑多迦尼”，因亲缘而不灭之，收复那哈帕纳旧地（浦那与纳西克除外）。', src='enwiki', **CC_))
EVS.append(ev('Chenguttuvan\'s intervention in the Chola succession', '森古图万干预朱罗王位继承', 'evt.succession', 180, 180, [(CHE, 'party', ''), (CHO, 'party', '')],
              'The Chera Chenguttuvan defeated the rivals of his relative Killi (Nalankilli) at Neri-Vayil and placed him on the Chola throne (Pathitrupathu, decad V).',
              '哲罗森古图万于内里-瓦伊尔击败其亲属吉利（纳兰吉利）之对手，扶之登朱罗王位（《十首十组》第五组）。', src='enwiki', **CC_))
EVS.append(ev('Battle of Talaiyalanganam', '塔莱亚兰加南之战', 'evt.battle', 210, 210, [(PDY, 'party', ''), (CHO, 'party', ''), (CHE, 'party', '')],
              'The young Pandya Nedunjeliyan II defeated the invading Chola and Chera kings and five other chiefs at Talaiyalanganam near Tiruvarur and took the Chera Mantharam Cheral Irumporai captive.',
              '年轻之潘地亚王内顿切利扬二世于蒂鲁瓦鲁尔附近之塔莱亚兰加南击败入侵之朱罗、哲罗二王及另五位首领，俘哲罗王曼塔拉姆·哲拉尔·伊伦波莱。', src='enwiki', **CC_))
EVS.append(ev('Kalabhra conquest of the Tamil country', '卡拉布拉征服泰米尔地区', 'evt.invasion', 300, 300, [(PDY, 'party', 'end'), (CHO, 'party', 'end')],
              'The Kalabhras, of uncertain origin, overthrew the Pandyas and Cholas (Velvikudi grant and other later records) and dominated the Tamil country until the Pallavas and Pandyas drove them out in the later 6th century (the Kalabhra interregnum).',
              '来历不明之卡拉布拉推翻潘地亚与朱罗（韦尔维库迪铜版等后世记载），统治泰米尔地区至6世纪后期为帕拉瓦与潘地亚所逐（卡拉布拉空位期）。', src='enwiki', **CC_))
EVS = [x for x in EVS if x]
d.link_event('E01698', AVA, 'party', 'end', source='enwiki;raychaudhuri_avanti')
d.link_event('E01698', CED, 'affected', 'end', 'Cliopatria places Cedī inside Śiśunāga\'s realm after the conquest of Avanti (no source dates its fall)', 'Cliopatria将车底置于悉输那伽征服阿槃提后之疆域内（无确切年代记载）', source='cliopatria')

# ------------------------------------------------------------------ 8. exclusions (§2a; S151 record)
d.add_exclusion(name_en='Kalabhra dynasty', name_zh='卡拉布拉王朝', start=250, end=600, start_precision='century', end_precision='century', region_id=SA, outcome='i4',
                source='enwiki;cliopatria', related_polity_id=PDY,
                reason_en='Rulers of the Tamil country between the early Pandyas and Cholas and the Pallava–Pandya revival (the Kalabhra interregnum, c. 250–600): known only from later Pandya and Pallava grants (Velvikudi) and Buddhist and Jain texts naming Accuta Vikkanta; no dated ruler, capital or extent (I4: a period of domination, not a datable polity) (S151 C049, recorded in S153)',
                reason_zh='早期潘地亚与朱罗之后、帕拉瓦与潘地亚复兴之前统治泰米尔地区者（卡拉布拉空位期，约250—600年）：仅见于后世潘地亚与帕拉瓦铜版（韦尔维库迪）及提及阿朱多·毗羯兰多之佛教、耆那教文献；无有年代之统治者、都城或疆域（I4：一段统治时期，非可定年之政权）（S151 C049，S153记录）')

# ------------------------------------------------------------------ 9. flags (§7c, strict; rows in notes/review/S3-G04-flag-check.csv): none attested
# ------------------------------------------------------------------ 10. administrations (W10): none (the Achaemenid satrapies count to the empire, §7b)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-14)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(MAT, 'Janapada of Matsya', 'same', 'Q2665398', 'Snapshots 600–405 BCE (5,220 km², a symbolic polygon round the capital); this polity ends c. 345 BCE (date_check)', '快照前600—前405年（5,220平方公里，都城周围之象征性多边形）；本政权约前345年终（date_check）')
CW(KUR, 'Janapada of Kuru', 'same', 'Q1068408', 'Snapshots 600–405 BCE (5,232 km²); ' + ('this polity runs c. 1200–345 BCE (date_check)' if A2 else 'this polity ends c. 345 BCE (date_check)'), '快照前600—前405年（5,232平方公里）；' + ('本政权为约前1200—前345年（date_check）' if A2 else '本政权约前345年终（date_check）'))
CW(CED, 'Janapada of Cedī', 'same', 'Q124207979', 'Snapshots 600–451 BCE (4,396 km²); this polity ends c. 400 BCE inside Śiśunāga\'s realm (date_check)', '快照前600—前451年（4,396平方公里）；本政权约前400年并入悉输那伽疆域（date_check）')
CW(PCH, 'Janapada of Pañcāla', 'same', 'Q558603', 'Snapshots 600–405 BCE (4,959 km²); this polity runs c. ' + ('900' if A1 else '1100') + '–345 BCE (date_check)', '快照前600—前405年（4,959平方公里）；本政权为约前' + ('900' if A1 else '1100') + '—前345年（date_check）')
CW(GAN, 'Janapada of Gandhāra', 'same', 'Q112980583', 'Snapshots 600–501 BCE (4,988 km²); this polity ends c. 518 BCE (Achaemenid conquest)', '快照前600—前501年（4,988平方公里）；本政权约前518年终（阿契美尼德征服）')
CW(ASM, 'Janapada of Aśmaka', 'same', 'Q1194906', 'Snapshots 600–351 BCE (5,412–5,467 km²)', '快照前600—前351年（5,412至5,467平方公里）')
CW(AVA, 'Janapada of Avanti', 'same', 'Q4827705', 'Snapshots 600–405 BCE (5,104 km²); Cliopatria then shows Avanti inside the Shaishunaga realm', '快照前600—前405年（5,104平方公里）；其后Cliopatria将阿槃提置于幼龙王朝疆域内')
CW(SUR, 'Janapada of Surasena', 'same', 'Q1330149', 'Snapshots 600–405 BCE (5,199 km²); this polity ends c. 345 BCE (date_check)', '快照前600—前405年（5,199平方公里）；本政权约前345年终（date_check）')
CW(KAM, 'Janapada of Kamboja', 'same', 'Q2586782', 'Snapshots 600–501 BCE (5,087 km²); this polity ends c. 530 BCE (date_check)', '快照前600—前501年（5,087平方公里）；本政权约前530年终（date_check）')
CW(KAL, 'Mahameghavahana Dynasty', 'same', 'Q6733051', 'One snapshot 170–165 BCE (1.66 million km², Khāravela\'s claimed campaigns; not used for the measure); this polity runs c. 150 BCE–' + ('100' if A3 else '350') + ' CE (date_check)', '仅前170—前165年一个快照（166万平方公里，卡拉维拉所称征伐之地；未用于面积）；本政权为约前150—公元' + ('100' if A3 else '350') + '年（date_check）')
CW(SAT, 'Satavahana Dynasty', 'same', 'Q5257', 'Snapshots 225 BCE–223 CE (535–890 thousand km²) on the long chronology; this polity starts c. 120 BCE (date_check)', '快照前225—公元223年（53.5万至89万平方公里），采长纪年；本政权始于约前120年（date_check）')
CW(PDY, 'Early Pandyas', 'same', 'Q3532152', 'Snapshots 291 BCE–305 CE (32,556 km², a symbolic polygon)', '快照前291—公元305年（32,556平方公里，象征性多边形）')
CW(CHO, 'Early Cholas', 'same', 'Q3532146', 'Snapshots 291 BCE–305 CE (28,856 km²)', '快照前291—公元305年（28,856平方公里）')
CW(CHE, 'Early Cheras', 'same', 'Q877155', 'Snapshots 291 BCE–305 CE (25,181 km²); this polity ends c. 450 CE (date_check)', '快照前291—公元305年（25,181平方公里）；本政权约公元450年终（date_check）')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #7 Maurya Empire (Ashoka)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
ORD = le('C', 'ordinary for the region.', '本地区一般水平。')
T_IA = g('C', 'Iron Age technology: iron tools, rice farming and the Northern Black Polished Ware.', '铁器时代技术：铁器、稻作与北方黑色磨光陶。')
T_LE = le('C', 'standard technology of the time.', '当时通行技术。')
def small(cult=None, econ=None, mil=None, gov=None):
    return [CC(econ or le('C', 'agrarian kingdom of the plain.', '平原农业王国。'), mil or le('C', 'no campaigns recorded.', '无征战之记载。'),
               cult or le('C', 'known from canonical lists only.', '仅见于经典名录。'), T_LE, gov or le('C', 'hereditary kingship.', '世袭王权。'), ORD)]
VKUR = CC(g('C', 'Painted Grey Ware farming of rice and barley; surplus production and specialised craftsmen.', '彩绘灰陶时期之稻麦农业；剩余生产与专业工匠。'),
          g('B', 'Frequent raids and conquests to the east and south; Janamejaya\'s aśvamedha as a conqueror.', '屡向东、南侵掠征服；镇群王以征服者身份行马祭。'),
          g('A', 'Collected the Vedas and created the śrauta ritual, the core of later Brahmanical culture (Witzel).', '编集吠陀、创立天启祭，奠定后世婆罗门文化之核心（维策尔）。'),
          g('C', 'Painted Grey Ware towns with ditches and palisades; iron first named in the Atharvaveda.', '有壕沟木栅之彩绘灰陶城镇；铁首见于《阿闼婆吠陀》。'),
          g('B', 'The first state-level society: sabhā and samiti, officials and tribute (bali) from subjects and neighbours.', '首个国家级社会：议事会与民众大会、官吏，及向民众与邻族所征之贡赋。'),
          g('C', 'The fourfold varṇa order took shape, fixing a hierarchy over commoners and labourers.', '四种姓制度成形，固定平民与劳役者之等级。'))
RT = {}
RT[MAT] = small()
RT[CED] = small()
RT[ASM] = small(econ=le('C', 'the Aṅguttara calls it rich in food and gems.', '《增支部》称其富于粮食与宝石。'))
RT[SUR] = small(econ=g('C', 'Mathurā at the junction of the northern road and the routes to Malwa and the coast.', '秣菟罗位于北道与通往摩腊婆及海岸诸路之交汇处。'),
                cult=g('C', 'Buddhism brought to Mathurā by Mahākaccāna.', '摩诃迦旃延将佛教传入秣菟罗。'))
RT[KAM] = small(econ=g('C', 'Renowned horse-breeding; horses traded and given as tribute.', '以养马著称；马匹用于贸易与纳贡。'),
                gov=g('C', 'A republic under a titular king-consul.', '以名义上之王—执政官为首之共和国。'))
RT[PCH] = [CC(le('C', 'agrarian kingdom of the Doab.', '河间地农业王国。'), le('C', 'no campaigns recorded.', '无征战之记载。'),
              g('B', 'Centre of Vedic culture after the Kurus; Pravāhaṇa Jaivali\'s Upaniṣadic teaching.', '俱卢之后之吠陀文化中心；钵罗婆诃那·耆婆利之奥义书教说。'), T_IA,
              le('C', 'hereditary kingship.', '世袭王权。'), ORD),
           CC(le('C', 'agrarian country of the Doab.', '河间地农业地区。'), le('C', 'no campaigns recorded.', '无征战之记载。'),
              le('C', 'known from canonical lists and the Arthaśāstra.', '见于经典名录与《政事论》。'), T_IA,
              g('C', 'An oligarchic confederacy under a king-consul.', '以王—执政官为首之寡头联盟。'), ORD)]
RT[GAN] = [CC(g('B', 'Takṣaśilā on the northern road (Uttarāpatha), a centre of trade with Persia and Central Asia.', '呾叉始罗位于北道，为通波斯与中亚之贸易中心。'),
              g('C', 'Repelled Pradyota of Avanti; fell to Persia.', '击退阿槃提之钵罗殊陀；终为波斯所灭。'),
              g('B', 'Takṣaśilā a seat of learning for students from the Gangetic plain (Uddālaka Āruṇi).', '呾叉始罗为恒河平原学子求学之地（优陀罗迦·阿卢尼）。'), T_LE,
              le('C', 'hereditary kingship.', '世袭王权。'), ORD)]
RT[AVA] = [CC(g('B', 'Ujjayinī on the southern road; the port of Bharukaccha traded with Babylonia and Persia.', '邬阇衍那位于南道；婆楼羯车港与巴比伦、波斯通商。'),
              g('B', 'Pradyota captured Udayana, attacked Gandhāra and threatened Rājagṛha; Pālaka annexed Vatsa.', '钵罗殊陀俘优填王，攻健驮逻，威胁王舍城；波罗迦吞跋蹉。'),
              g('B', 'A centre of early Buddhism: Mahākaccāna; Queen Gopālamātā\'s stupa at Ujjayinī.', '早期佛教中心：摩诃迦旃延；王后瞿波罗之母于邬阇衍那建塔。'), T_IA,
              g('C', 'A minister\'s coup founded the house and a popular revolt deposed Pālaka.', '大臣政变开国，民变废波罗迦。'), ORD)]
KREP = CC(le('C', 'farming country of the upper Doab.', '上河间地之农业地区。'), le('C', 'no campaigns recorded.', '无征战之记载。'),
                  g('C', 'Kept its reputation for wisdom in the Buddhist texts.', '佛教文献中仍以智慧著称。'), T_LE,
                  g('C', 'A small republic under a king-consul.', '以王—执政官为首之小共和国。'), ORD)
RT[KUR] = [VKUR, KREP] if A2 else [KREP]
if VKU:
    RT[VKU] = [VKUR]
RT[KAL] = [CC(g('B', 'Extended a Nanda-era canal to the capital; regular taxes and remissions; coastal trade.', '将难陀时代运河延至都城；定期征税与蠲免；沿海贸易。'),
              g('B', 'Campaigns against Magadha, the Satavahanas and the Tamil confederacy (Hāthigumphā).', '征摩揭陀、百乘王朝与泰米尔联盟（象窟铭文）。'),
              g('B', 'The Udayagiri–Khandagiri caves and the Hāthigumphā prashasti; Jain patronage.', '乌达耶吉里与坎达吉里石窟及象窟颂文；护持耆那教。'),
              g('C', 'Rock-cut caves; walls and gates of the capital rebuilt after a storm.', '石窟；都城墙门于风灾后重修。'),
              g('B', 'Officials, regular taxation and a king trained in writing, coinage, accounts and law.', '设官吏，定期征税；国王习书写、钱币、算术与律法。'),
              g('C', 'Tax remissions and festivals for the people of the capital.', '为都城百姓蠲免赋税并举行节庆。'))]
RT[SAT] = [CC(g('B', 'Early royal coinage and the Deccan trade routes (Dakṣiṇāpatha).', '早期王家钱币与德干商路（南道）。'),
              g('B', 'Satakarni I conquered western Malwa, Anupa and Vidarbha; Satakarni II took eastern Malwa.', '娑多迦尼一世征服西摩腊婆、阿努帕与毗陀婆；娑多迦尼二世取东摩腊婆。'),
              g('B', 'The Naneghat inscriptions; the carved gateways of Sanchi.', '那内加特铭文；桑奇雕刻门楼。'),
              g('B', 'Rock-cut caves and the stone gateways of Sanchi.', '石窟与桑奇石门楼。'),
              g('C', 'Mahāmātras on the Mauryan model.', '仿孔雀之制设大臣。'), ORD),
           CC(g('B', 'Indo-Roman trade through Kalyan and Sopara (Periplus).', '经卡利安与索帕拉之印度—罗马贸易（《周航志》）。'),
              g('C', 'Lost the north-western Deccan to the Kshatrapas.', '德干西北失于西部总督。'),
              g('B', 'Hāla\'s Gāhā Sattasaī, a classic of Prakrit poetry.', '哈拉《七百咏》，俗语诗歌之经典。'), T_LE,
              le('C', 'a succession of short reigns.', '诸王在位短暂。'), ORD),
           CC(g('B', 'Ship coins, Roman trade and guild donations at Nashik and Karla.', '船纹钱、罗马贸易与纳西克、卡尔拉之行会施舍。'),
              g('B', 'Destroyed the Kshaharatas; later defeated twice by Rudradaman I.', '灭克沙哈拉塔；后两败于楼陀罗达曼一世。'),
              g('B', 'The Nasik prashasti; the Karla and Nashik caves; the Amaravati stupa.', '纳西克颂文；卡尔拉与纳西克石窟；阿马拉瓦蒂大塔。'),
              g('B', 'Rock-cut chaitya halls such as Karla.', '卡尔拉等石凿支提堂。'),
              g('B', 'Districts (āhāras) under governors and princely viceroys.', '诸县（阿诃罗）由总督治理，王子任总督。'),
              g('C', 'Tax-exempt grants to monastic communities.', '对僧团之免税赐地。')),
           CC(g('B', 'Yajna Sri\'s ship coins and silver issues.', '耶若室利之船纹钱与银币。'),
              g('B', 'Recovered the western lands from the Kshatrapas.', '自西部总督收复西部之地。'),
              g('B', 'Amaravati and Nagarjunakonda monuments.', '阿马拉瓦蒂与那加尔朱纳康达之建筑。'),
              g('B', 'The Amaravati limestone sculpture.', '阿马拉瓦蒂石灰岩雕刻。'),
              g('C', 'Feudatories rose as central power waned.', '中央权力衰退，诸藩兴起。'), ORD)]
TAM_T = g('C', 'Iron Age megalithic technology; Black-and-Red Ware.', '铁器时代巨石文化技术；黑红陶。')
TAM_G = g('C', 'Hereditary kings with assemblies and ministers; disputed successions.', '世袭国王，设会议与大臣；王位之争。')
RT[PDY] = [CC(g('B', 'Pearl fisheries of Korkai and the Roman trade at Alagankulam.', '科凯之采珠业与阿拉甘古拉姆之罗马贸易。'),
              g('B', 'Nedunjeliyan II defeated the Chola, the Chera and five chiefs at Talaiyalanganam.', '内顿切利扬二世于塔莱亚兰加南击败朱罗、哲罗及五位首领。'),
              g('B', 'Madurai the centre of the Sangam poets; the earliest Tamil-Brāhmī inscriptions.', '马杜赖为桑伽姆诗人之中心；最早之泰米尔婆罗米铭文。'), TAM_T, TAM_G, ORD)]
RT[CHO] = [CC(g('B', 'Puhar a major port of the Roman trade (Periplus, Ptolemy).', '普哈尔为罗马贸易之大港（《周航志》、托勒密）。'),
              g('B', 'Karikala\'s victory over the Chera and the Pandya at Venni.', '卡里卡拉于文尼击败哲罗与潘地亚。'),
              g('B', 'The Paṭṭiṉappālai and other Sangam poems on the Chola kings.', '《港口之歌》等咏朱罗诸王之桑伽姆诗歌。'),
              g('C', 'Kaveri flood banks traditionally credited to Karikala, absent from the Sangam poems.', '高韦里河堤相传为卡里卡拉所筑，然桑伽姆诗歌未载。'), TAM_G, ORD)]
RT[CHE] = [CC(g('B', 'The pepper trade of Muziris with the Roman world; Roman coins at Karur.', '穆吉里斯与罗马世界之胡椒贸易；格鲁尔出土罗马钱币。'),
              g('C', 'Wars with the Cholas and Pandyas, with kings captured on both sides.', '与朱罗、潘地亚互有征战，双方皆有王被俘。'),
              g('B', 'The Pathitrupathu decads and the Pugalur inscriptions; the Cilappatikāram tradition.', '《十首十组》与布格卢尔铭文；《脚镯记》传统。'),
              g('C', 'Silver portrait coins and the brick wharf at Pattanam.', '银质肖像钱币与帕塔南之砖砌码头。'),
              g('C', 'Rival branches at Muchiri-Vanchi and Karur.', '穆吉里斯-万吉与格鲁尔两支并立。'), ORD)]
RSRC = {KUR: 'enwiki;witzel1995' if A2 else W, AVA: 'enwiki;raychaudhuri_avanti', SAT: 'enwiki;cliopatria', PDY: 'enwiki;mahadevan2003'}
if VKU:
    RSRC[VKU] = 'enwiki;witzel1995'
for pid in B2:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE, **f)
for pid in B2:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in B2:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
print('S153 applied with', SW, 'add:', VKU, 'events:', len(EVS))
