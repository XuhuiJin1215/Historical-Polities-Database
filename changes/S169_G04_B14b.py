"""S169 — S3-G04-B14b: the Kerala kingdoms, c. 1124–1795. PROPOSED 2026-11-16.
Report notes/sessions/2026-11-16-S169-G04-B14b.md. Template: changes/S168_G04_B14a.py. South Asia Rules R1–R7 a (standards v1.49).

B14 was split by Xuhui (W6, 2026-11-16): B14a (S168) took the Tamil and Karnataka states; this script takes the Kerala kingdoms.

Batch: the Kingdom of Kozhikode (P01385) and the Kingdom of Travancore (P01390) with its Venad span (S151 C152 "part", §3.2
growth); adds from the S151 screening: the Kingdom of Cochin (C150) and Kolathunadu (C151); test: the Arakkal kingdom (C153);
records: the other Malabar swaroopams and naduvazhis (C154); administrations (W10).

Switches (recommendation first; see the report):
  D1 Venad–Travancore, label (§8 rule 2): 'a' Kingdom of Venad / 韦纳德王国 (the Venad name covers c. 1124–1729, about 90% of the
     years; "Kingdom of Travancore" kept as the official name from 1729) | 'b' keep Kingdom of Travancore (Europeans called the
     Venad king the king of Travancore, after Thiruvithamcode, from the 16th century).
  D2 Venad, the Pandya supremacy of the late 13th century: 'a' no gap (Pandya titles and tribute; no Pandya choice of the Venad
     king is recorded) | 'b' a dependency gap 1275–1299 (Maravarman Kulasekhara "destroyed the Chera ruler and captured Kollam";
     Venad a Pandya mandalam until Ravi Varma Kulasekhara).
  D3 Kozhikode, end: 'a' 1774, with a gap 1766–1768 (the Zamorin prince restored at Calicut after the Nayar risings and Hyder
     Ali's withdrawal, 1768; Mysore's reconquest, 1774) | 'b' 1766 (the legacy end: Hyder's conquest and the Zamorin's death).
  D4 Cochin, start: 'a' 1500 (the alliance with Cabral, which freed the raja from his vassalage to the Zamorin, whose consent his
     succession needed: I5 V1; "Nominal start: c. 1124") | 'b' c. 1124 (the Perumpadappu Swaroopam), with a dependency gap
     c. 1475–1500 (the Zamorin's conquest of Cochin and his installed king).
  D5 Arakkal: 'a' recorded as `filter` (R3 a, F3: Cannanore town and the southern Laccadives, no lesser chiefs; allegiance to
     the Kolathiri for the islands) | 'b' added, c. 1663–1783 (the Ali Rajas' own wars and treaties from the Dutch capture of
     Cannanore to the British capture of 1783).

Run from the repo root:  python changes/S169_G04_B14b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5')
SW = {k: os.environ.get(f'S169_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S169')
DATE = '2026-11-16'
W = 'enwiki'
SA = 'reg.south_asia'
KOZ, VEN = 'P01385', 'P01390'
LEGACY = [KOZ, VEN]
CHE, PAN2, VIJ, POR, DUT, MING, MYS, KEL, MAD, UK, DOM = ('P01373', 'P01371', 'P00640', 'P00528', 'P00812', 'P00664', 'P00690',
                                                     'P00756', 'P00786', 'P00859', 'P01122')
TAG = ('S3-G04-B14b (S169): ', 'S3-G04-B14b（S169）：')
EX = dict(start_precision='exact', end_precision='exact')
EBK = 'eb1911_kerala'
LOG = 'logan_malabar'
EB2 = 'enwiki;' + EBK
KOZ_E = 1774 if A3 else 1766

# ------------------------------------------------------------------ sources
EB = 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/'
d.add_source(EBK, 'Encyclopaedia Britannica, 11th ed. (1911), "Calicut", "Cochin (state)", "Cannanore", "Travancore", "Quilon", "Malabar", "Laccadive Islands" (read at en.wikisource)',
             EB + 'Calicut', DATE,
             'Read: Calicut — Vasco da Gama arrived in May 1498 and met persistent hostility from the zamorin; Cabral\'s factory destroyed; Albuquerque repulsed (1510); a fortified factory allowed and abandoned (1525); Keeling\'s treaty (1615); the English settlement (1664); taken in 1765 by Hyder Ali; the British drove out his troops in 1782; destroyed by Tippoo in 1788; by the treaty of 1792 Calicut fell to the British. Cochin (state) — area 1361 sq. m.; Portuguese settled in 1502 and gave effective aid to the rajas in their wars with the Zamorin; the Dutch took Cochin in 1663 and their ascendancy lasted about a hundred years; in 1776 Hyder Ali forced the raja to acknowledge his suzerainty and pay tribute; in 1791 Tippoo ceded the sovereignty to the British, who made a treaty by which the raja became their vassal and paid a tribute of a lakh of rupees; the treaty of 17 October 1809. Cannanore — belonged to the Cherakal rajas till Hyder Ali\'s invasion; da Gama\'s treaty with the raja (1502), the fort (1505); the Dutch fort sold to Ali Raja (1771); captured by the British in 1783, when the reigning princess became tributary to the Company; the Ali Raja owns most of the Laccadives. Travancore — area 7091 sq. m.; the maharaja claims descent from Cheraman Perumal. Quilon — one of the oldest towns on the Malabar coast, of considerable importance down to the beginning of the 16th century. Malabar — district area 5795 sq. m. Laccadive Islands — the southern group under the raja of Cannanore after the Portuguese were driven out (about 1545), left to the native chief at a yearly tribute after 1792.')
d.add_source(LOG, 'William Logan, Malabar Manual, vol. 1 (Madras, 1887), ch. III, section (F) "The Mysorean conquest, A.D. 1766–1792" (transcription at victoriainstitutions.com, found by web search; read in part)',
             'https://victoriainstitutions.com/malabar/17', DATE,
             'Read: the Zamorin set fire to his house and perished (1766); Hyder retired to Coimbatore; in December 1768 the Malayali chiefs accepted Hyder\'s terms (Kadattanad paying Rs. 80,000); Ali Raja of Cannanore made High Admiral and then civil governor of Kolattunad (1766); between September 1773 and February 1774 Hyder regained his territories and the Malayali chiefs yielded without a blow; the Chirakkal prince regent restored with Mysore\'s backing (1775); in 1766 the Cochin raja agreed to a subsidy of 2 lakhs and 8 elephants, and in 1776 to an annual tribute of Rs. 1,20,000.')
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
NEWPL = [('place.kozhikode', 'Kozhikode (Calicut)', '科泽科德（卡利卡特）', 'Kozhikode', '科泽科德', '11.249', '75.784', 'Q28729', 'Port and seat of the Zamorins from the 12th–13th century (their first seat was Nediyiruppu in Eranad)', '12—13世纪起扎莫林之港口与驻地（其最初驻地为埃拉纳德之内迪伊鲁普）'),
         ('place.kollam', 'Kollam (Quilon)', '奎隆', 'Kollam', '奎隆', '8.893', '76.614', 'Q321475', 'Port and traditional seat of the kings of Venad', '韦纳德诸王之港口与传统驻地'),
         ('place.padmanabhapuram', 'Padmanabhapuram', '帕德马纳巴普拉姆', 'Padmanabhapuram, Kanyakumari district', '帕德马纳巴普拉姆（坎尼亚库马里县）', '8.245', '77.337', 'Q1815867', 'Seat of the Venad (Trippappur) kings from 1601 near Thiruvithamcode, and of Travancore until 1795', '1601年起韦纳德（特里帕普尔）诸王于蒂鲁维坦科德附近之驻地，至1795年为特拉凡哥尔之都'),
         ('place.kochi', 'Kochi (Cochin)', '科钦', 'Kochi', '科契', '9.931', '76.267', 'Q1800', 'Port and seat of the rajas of Cochin from about 1405 (Mattancherry)', '约1405年起科钦诸罗阇之港口与驻地（马坦切里）'),
         ('place.valapattanam', 'Valapattanam (Baliapatam)', '瓦拉帕塔南', 'Valapattanam, Kannur district', '瓦拉帕塔南（坎努尔县）', '11.93', '75.35', 'Q2720800', 'Seat of the Kolathiris in the 14th–16th centuries (Ibn Battuta\'s Balia Patanam) (hand point, approximate: the enwiki API gives no coordinates)', '14—16世纪科拉蒂里之驻地（伊本·白图泰之巴利亚帕塔南）（手定坐标，约略：英文维基API未给坐标）'),
         ('place.ezhimala', 'Ezhimala (Mount Eli)', '埃齐马拉', 'Ezhimala, Kannur district', '埃齐马拉（坎努尔县）', '12.03', '75.21', 'Q5423276', 'Hill and ancient seat of the Mushika kings and the early Kolathiris (Marco Polo\'s kingdom of Eli) (hand point, approximate)', '穆希卡诸王与早期科拉蒂里之古驻地山丘（马可·波罗之埃利王国）（手定坐标，约略）'),
         ('place.kannur', 'Kannur (Cannanore)', '坎努尔', 'Kannur', '坎努尔', '11.874', '75.37', 'Q4789666', 'Port with the Portuguese Fort St Angelo (1505); seat of the Ali Rajas of Arakkal', '有葡萄牙圣安杰洛堡（1505年）之港口；阿拉卡尔阿里罗阇之驻地')]
for pid_, en, zh, men, mzh, lat, lon, qid, nen, nzh in NEWPL:
    if pid_ == 'place.kannur' and A5:
        continue
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='IND', source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, wikidata=qid)
for tid, en, zh, nen, nzh, gen in [
        ('title.zamorin', 'Zamorin (Samoothiri)', '扎莫林（萨穆蒂里）', 'Title of the kings of Kozhikode (Calicut), from Svami-tiri; Punthurakkon in the inscriptions', '科泽科德（卡利卡特）诸王之号，源自“斯瓦米-蒂里”；铭文称“蓬图拉孔”', 'm'),
        ('title.kolathiri', 'Kolathiri', '科拉蒂里', 'Title of the senior king of the Kola Swarupam (Kolathunadu, Cannanore)', '科拉王室（科拉图纳杜、坎努尔）长王之号', 'm'),
        ] + ([] if A5 else [
        ('title.ali_raja', 'Ali Raja', '阿里罗阇', 'Title of the male heads of the Arakkal house of Cannanore', '坎努尔阿拉卡尔家族男性家长之号', 'm'),
        ('title.arakkal_bibi', 'Arakkal Bibi', '阿拉卡尔比比', 'Title of the female heads of the Arakkal house of Cannanore, who ruled in their own right under the matrilineal rule', '坎努尔阿拉卡尔家族女性家长之号，依母系继承自行统治', 'f')]):
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=gen, source=W)
d.add_term('languages', id='lang.malayalam', en='Malayalam', zh='马拉雅拉姆语', parent='lang.dravidian', level='language', iso639_3='mal', glottocode='mala1464',
           note_en='The language of Kerala, emerging from western Tamil from about the 12th century', note_zh='喀拉拉之语言，约12世纪起自西部泰米尔语分出', source=W)
d.add_term('ethnic_groups', id='eth.malayali', en='Malayali', zh='马拉雅利', parent='eth.dravidian_peoples', level='people',
           note_en='The Malayalam-speaking people of Kerala (Nair and Kshatriya ruling houses)', note_zh='喀拉拉之操马拉雅拉姆语者（奈尔与刹帝利统治家族）', source=W)
if not A5:
  d.add_term('ethnic_groups', id='eth.mappila', en='Mappila', zh='马皮拉', parent='eth.malayali', level='people',
           note_en='Malayalam-speaking Muslims of the Malabar coast; the Arakkal house', note_zh='马拉巴尔海岸操马拉雅拉姆语之穆斯林；阿拉卡尔家族', source=W)

# ------------------------------------------------------------------ 1. names and polity fields
VGAP = [(1124, 1729)] if A2 else [(1124, 1275), (1299, 1729)]   # dated Venad names split at the D2 b gap (V10)
if A1:
    d.set_polity(VEN, name_en='Kingdom of Venad', name_zh='韦纳德王国', founder_en='Vira Kerala Varma', founder_zh='维拉·喀拉拉·瓦尔马',
                 enwiki='Venadu kingdom', wikidata='Q3532158', present_day_codes='IND', source=W)
    d.add_name(VEN, 'official', 'Kingdom of Travancore', '特拉凡哥尔王国', start=1729, end=1795, source=W,
               note_en='Thiruvithamkoor (Travancore), the official name from Marthanda Varma (1729); the label of the polity before S169', note_zh='蒂鲁维坦科尔（特拉凡哥尔），自马尔坦达·瓦尔马（1729年）起之正式名称；S169以前本政权之标签')
else:
    d.set_polity(VEN, founder_en='Vira Kerala Varma', founder_zh='维拉·喀拉拉·瓦尔马', enwiki='Travancore', wikidata='Q150058', present_day_codes='IND', source=W)
    for a_, b_ in VGAP:
        d.add_name(VEN, 'historiographic', 'Kingdom of Venad', '韦纳德王国', start=a_, end=b_, source=W,
                   note_en='Venad (Venadu), the name of the kingdom until Marthanda Varma (1729)', note_zh='韦纳德（韦纳杜），马尔坦达·瓦尔马（1729年）以前王国之名')
for a_, b_ in VGAP:
    d.add_name(VEN, 'alternative', 'Kingdom of Quilon', '奎隆王国', start=a_, end=b_, source=W, note_en='Name after the capital Kollam (Quilon) in foreign accounts', note_zh='外国记载依都城奎隆之称')
    d.add_name(VEN, 'historiographic', 'Kulasekharas of Venad', '韦纳德库拉塞卡拉王朝', start=a_, end=b_, source=W, note_en='The kings styled themselves Cheras or Kulasekharas after the Perumals', note_zh='佩鲁马尔以后诸王自称哲罗或库拉塞卡拉')
d.set_polity(KOZ, qualifier_en='', qualifier_zh='', enwiki='Calicut kingdom', wikidata='Q130261957', present_day_codes='IND', founder_en='Mana Vikrama', founder_zh='马纳·维克拉玛', source=W)
d.add_name(KOZ, 'historiographic', 'Zamorins of Calicut', '卡利卡特扎莫林', source=W, note_en='The ruling house by its title; the qualifier of the label before S169', note_zh='以称号称统治家族；S169以前标签之限定语')
d.add_name(KOZ, 'alternative', 'Nediyiruppu Swaroopam', '内迪伊鲁普王室', source=W, note_en='Name after the original house of the Eradis at Nediyiruppu', note_zh='依埃拉迪家族原居内迪伊鲁普之称')

# ------------------------------------------------------------------ 2. spans of the legacy polities
def snote(pid, no, src, en, zh, cert='probable', sp=None, ep=None, tag=True):
    kw = {}
    if sp is not None:
        kw['start_precision'] = sp
    if ep is not None:
        kw['end_precision'] = ep
    d.set_span(pid, no, certainty=cert, source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), **kw)
# --- Kozhikode
KT = TIER('A', 'the 13th-century Muchundi mosque inscription of the Punthurakkon (ruler of Eranad) and Ibn Battuta\'s account of the Samuri of Calicut (1342); the chief of Eranad is a signatory of the Jewish copper plates (c. 1000) and the Kollam inscription of 1102 under the Perumals.',
        '13世纪蓬图拉孔（埃拉纳德统治者）之穆昆迪清真寺铭文及伊本·白图泰记卡利卡特之萨穆里（1342年）；埃拉纳德首领为佩鲁马尔时期犹太铜版（约1000年）与1102年奎隆铭文之署名者。')
KOZ1 = ('the kingdom of the Eradi house of Eranad, the Zamorins, counted from c. 1124, the dissolution of the Chera Perumal kingdom, after which the governor (Utaiyavar) of Eranad ruled on his own and won an outlet to the sea from the Porlatiri of Polanad, founding the city of Calicut (12th–13th century), through the conquest of Thirunavaya and Ponnani from Valluvanad, the expulsion of the Perumpadappu kings to Cochin (c. 1405), the Ming investiture (1408), the tribute exacted by Vijayanagara (1443), the long war with the Portuguese from 1500 with the Kunjali Marakkars\' fleet, the recapture of Chaliyam (1571), the Dutch treaty (1604), the Dutch wars, the adoption of a new line from Nileshwaram (1706), and the defeat by Travancore at Purakkad (1755), ',
        '埃拉纳德埃拉迪家族即扎莫林之王国，自约1124年起计：哲罗佩鲁马尔王国解体后，埃拉纳德总督（乌泰亚瓦尔）自行统治，并自波拉纳德之波尔拉蒂里手中取得出海口，建卡利卡特城（12—13世纪）；经自瓦卢瓦纳德夺蒂鲁纳瓦耶与波纳尼，逐佩鲁姆帕达普诸王至科钦（约1405年），明朝册封（1408年），毗奢耶那伽罗索贡（1443年），1500年起以昆贾利·马拉卡尔舰队与葡萄牙人之长期战争，收复查利亚姆（1571年），荷兰条约（1604年），对荷诸战，自尼莱什瓦拉姆收养新世系（1706年），及于普拉卡德败于特拉凡哥尔（1755年），')
if A3:
    d.set_span(KOZ, 1, end=1774, end_precision='exact', source=W + ';' + LOG)
    d.add_gap(KOZ, last_year=1766, resume_year=1768, source=W + ';' + LOG, reason_en='Hyder Ali\'s occupation of Malabar (1766–1768) (S169 D3 a)')
    snote(KOZ, 1, EB2, KOZ1[0] + 'to Hyder Ali\'s invasion of Malabar (1766; EB 1911: 1765), when the Zamorin sent his family to Ponnani and burnt himself in his palace (27 April 1766). ' + KT[0],
          KOZ1[1] + '至海德尔·阿里入侵马拉巴尔（1766年；《大英百科全书》1911年版作1765年）止，时扎莫林遣家人往波纳尼，并自焚于宫中（1766年4月27日）。' + KT[1], cert='probable', sp='circa', ep='exact')
    snote(KOZ, 2, W + ';' + LOG, 'After a gap (1766–1768: Hyder Ali\'s occupation of Malabar), the Nayar risings, with the Eralppad Krishna Varma and his nephew Ravi Varma, forced Hyder to withdraw, and the Zamorin prince was restored at Calicut, agreeing to pay a tribute to Mysore (December 1768: the Malayali chiefs accepted Hyder\'s terms, Logan), read as a real recovery by the house (S169 D3 a); tribute does not fail V2. The tribute was never paid, and the Mysore army under Srinivasa Rao reoccupied Calicut (1774), the prince retiring to Travancore. Nominal end: 1806 (the agreement that made the Zamorin a pensioner of the Company).',
          '经中断（1766—1768年：海德尔·阿里占领马拉巴尔）后，奈尔人起事——由埃拉尔帕德克里希纳·瓦尔马及其甥拉维·瓦尔马领导——迫使海德尔撤兵，扎莫林王子复位于卡利卡特，许向迈索尔纳贡（1768年12月：马拉雅拉姆诸首领接受海德尔之条件，洛根），视为家族之真正恢复（S169 D3 a）；纳贡不违V2。贡赋从未缴纳，斯里尼瓦萨·拉奥所率迈索尔军重占卡利卡特（1774年），王子退往特拉凡哥尔。名义终止：1806年（使扎莫林成为公司领年金者之协定）。', cert='probable', sp='exact', ep='exact', tag=False)
else:
    snote(KOZ, 1, EB2, KOZ1[0] + 'to Hyder Ali\'s invasion of Malabar (1766; EB 1911: 1765), when the Zamorin sent his family to Ponnani and burnt himself in his palace (27 April 1766) (S169 D3 b: the restoration of 1768–1774 as a Mysore tributary is not counted). Nominal end: 1806 (the agreement that made the Zamorin a pensioner of the Company). ' + KT[0],
          KOZ1[1] + '至海德尔·阿里入侵马拉巴尔（1766年；《大英百科全书》1911年版作1765年）止，时扎莫林遣家人往波纳尼，并自焚于宫中（1766年4月27日）（S169 D3 b：1768—1774年作为迈索尔纳贡者之复位不计）。名义终止：1806年（使扎莫林成为公司领年金者之协定）。' + KT[1], cert='probable', sp='circa', ep='exact')
# --- Venad and Travancore
VT = TIER('A', 'the Kollam inscriptions of the Venad kings from Vira Kerala (Cholapuram, c. 1126) and the Ramesvaram temple inscription of 1102 naming the Venad chief Kumara Udaya Varma; Benjamin of Tudela and al-Idrisi on Quilon.', '自维拉·喀拉拉（乔拉普拉姆，约1126年）起之韦纳德诸王奎隆铭文，及记韦纳德首领鸠摩罗·乌达亚·瓦尔马之1102年拉梅斯瓦拉姆神庙铭文；图德拉的本杰明与伊德里西记奎隆。')
VEN1 = ('the kingdom of Venad (Quilon), counted from c. 1124, when the Venad chiefs, feudatories of the Chera Perumals since the Quilon plates (c. 849), ruled on their own after the dissolution of the Perumal kingdom and styled themselves Kulasekharas, through the conquest of Nanjinad, ',
        '韦纳德（奎隆）王国，自约1124年起计：奎隆铜版（约849年）以来为哲罗佩鲁马尔藩属之韦纳德首领，于佩鲁马尔王国解体后自行统治并自称库拉塞卡拉；经征服南吉纳德，')
VEN2 = ('Ravi Varma Kulasekhara\'s campaigns in the Tamil country (1312–1316), the raids of the Madurai sultans, the tribute exacted by Vijayanagara (1443) and the submission of Vira Udaya Marthanda Varma (1516–1535), the Portuguese factory at Quilon (1504), the fragmentation into collateral branches (Trippappur, Desinganad, Elayadam, Nedumangad) and the queens of Attingal, the tribute to the Madurai Nayaks in the 17th century, Marthanda Varma\'s destruction of the nobles and conquest of the central Kerala principalities, which made Venad the Kingdom of Travancore (Thiruvithamkoor, from 1729), the victory over the Dutch at Colachel (1741) and Dharma Raja\'s repulse of Tipu Sultan at the Nedumkotta (1789), to the treaty of 1795 with the Company, which made it a subsidiary ally (R7 a). Nominal end: 1949 (the merger into Travancore-Cochin). ',
        '拉维·瓦尔马·库拉塞卡拉征战泰米尔地区（1312—1316年），马杜赖苏丹之侵掠，毗奢耶那伽罗索贡（1443年）及维拉·乌达亚·马尔坦达·瓦尔马（1516—1535年）之臣服，葡萄牙人于奎隆设商馆（1504年），分裂为诸旁支（特里帕普尔、德辛加纳德、埃拉亚达姆、内杜曼加德）及阿廷加尔诸王后，17世纪向马杜赖纳亚克纳贡，马尔坦达·瓦尔马摧毁贵族并征服喀拉拉中部诸公国——韦纳德由此成为特拉凡哥尔王国（蒂鲁维坦科尔，1729年起），于科拉切尔胜荷兰人（1741年），达摩罗阇于内杜姆科塔击退提普苏丹（1789年），至1795年与公司订约成为附属盟邦止（R7 a）。名义终止：1949年（并入特拉凡哥尔-科钦）。')
d.set_span(VEN, 1, start=1124, start_precision='circa', end_precision='exact', source=W, drop_phases=True)
if A2:
    snote(VEN, 1, W + ';' + EBK, VEN1[0] + 'the Pandya overlordship under Maravarman Sri Vallabha (1139–1169) and again after Jatavarman Sundara Pandya and Maravarman Kulasekhara (who captured Kollam, c. 1275), read as tribute (Pandya titles, no Pandya choice of the Venad king recorded: S169 D2 a), ' + VEN2[0] + VT[0],
          VEN1[1] + '经马拉瓦尔曼·室利·瓦拉巴（1139—1169年）之潘地亚宗主权，及其后贾塔瓦尔曼·孙陀罗·潘地亚与马拉瓦尔曼·库拉塞卡拉（约1275年攻取奎隆）时之宗主权——视为纳贡（采用潘地亚称号，无潘地亚择立韦纳德国王之记载：S169 D2 a），' + VEN2[1] + VT[1], sp='circa', ep='exact')
else:
    d.add_gap(VEN, last_year=1275, resume_year=1299, source=W, reason_en='the Pandya conquest of Kollam and Venad as a Pandya mandalam (S169 D2 b)')
    snote(VEN, 1, W, VEN1[0] + 'the Pandya overlordship under Maravarman Sri Vallabha (1139–1169), to Maravarman Kulasekhara Pandya\'s capture of Kollam (c. 1275; "the one who destroyed the Chera ruler and captured Kollam"), after which Venad was a Pandya mandalam and its kings\' records cease (S169 D2 b). ' + VT[0],
          VEN1[1] + '经马拉瓦尔曼·室利·瓦拉巴（1139—1169年）之潘地亚宗主权，至马拉瓦尔曼·库拉塞卡拉·潘地亚攻取奎隆（约1275年；“摧毁哲罗统治者、攻取奎隆者”）止，此后韦纳德为潘地亚之一曼荼罗，其诸王记载中断（S169 D2 b）。' + VT[1], cert='disputed', sp='circa', ep='circa')
    snote(VEN, 2, W + ';' + EBK, 'After a dependency gap (1275–1299: Venad a mandalam of the Pandya state), Ravi Varma Kulasekhara (c. 1299) led Venad out of Pandya control in the Pandya civil wars, through ' + VEN2[0],
          '经依附中断（1275—1299年：韦纳德为潘地亚国家之一曼荼罗）后，拉维·瓦尔马·库拉塞卡拉（约1299年）乘潘地亚内战使韦纳德脱离潘地亚控制，经' + VEN2[1], cert='disputed', sp='circa', ep='exact', tag=False)

# ------------------------------------------------------------------ 3. adds
ADDS = {}
def ADD(key, en, zh, cc, src, wiki, qid, founder, spans, phases, tier='A', reason='added'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=spans, phases=phases, ratings={}, source=src, reason_en='S3-G04-B14b (S169): ' + reason)
    ADDS[key] = pid
    return pid
def SP(s, e, src, en, zh, cert='probable', sp='', ep='', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': ((TAG[0] if tag else '') + en).strip(), 'note_zh': ((TAG[1] if tag else '') + zh).strip()}
# --- Cochin (C150)
CT = TIER('A', 'the Syrian Christian copper plates of Viraraghava (1225) of the Kodungallur house, the Ming record of Keyili of Cochin and Zheng He\'s tablet (1416), and the Portuguese chronicles from 1500; the dynasty\'s own records begin in 1503.',
        '科东格鲁尔家族之维拉拉加瓦叙利亚基督徒铜版（1225年），明朝记科钦“可亦里”及郑和所立碑（1416年），及1500年起之葡萄牙编年史；王室自身记录始于1503年。')
COC2 = ('through the Portuguese alliance, Fort Manuel (1503) and the defence of Cochin against the Zamorin\'s armies (1503–1504), the coronations of the raja by the Portuguese (the backing of a prince of the house: investiture, S134–S136 reading), the Dutch capture of Cochin (1663) and the Dutch installation of Vira Kerala Varma of the elder branch, the wars with Calicut and the alliance with Travancore (1757), Hyder Ali\'s invasion and the tribute imposed in 1776 (EB 1911; tribute does not fail V2), to the treaty of 1791 with the Company, by which the raja became its vassal and paid a tribute of a lakh of rupees (EB 1911; R7 a: Cochin 1791). Nominal end: 1949 (the merger into Travancore-Cochin). ',
        '经葡萄牙同盟、曼努埃尔堡（1503年）及抵御扎莫林大军保卫科钦（1503—1504年），葡萄牙人为罗阇加冕（扶持本家族之王子：册封，S134—S136之解读），荷兰攻取科钦（1663年）并立长支之维拉·喀拉拉·瓦尔马，与卡利卡特之战及与特拉凡哥尔结盟（1757年），海德尔·阿里入侵并于1776年强加贡赋（《大英百科全书》1911年版；纳贡不违V2），至1791年与公司订约、罗阇成为其藩属并年纳贡十万卢比止（《大英百科全书》1911年版；R7 a：科钦1791年）。名义终止：1949年（并入特拉凡哥尔-科钦）。')
if A4:
    CSP = [SP(1500, 1791, EB2,
              'the kingdom of the Perumpadappu Swaroopam at Cochin, counted from 1500 (S169 D4 a), when Unni Goda Varma welcomed Cabral (24 December 1500) and made an alliance with Portugal against the Zamorin, ending the vassalage under which the Zamorin had installed the king of Cochin and his consent was needed at each succession (I5 V1), ' + COC2[0]
              + 'Nominal start: c. 1124 (the Perumpadappu Swaroopam of Vanneri and Kodungallur after the Perumals; the move to Cochin c. 1405 and the Ming seal of 1416). ' + CT[0],
              '科钦佩鲁姆帕达普王室之王国，自1500年起计（S169 D4 a）：时乌尼·科达·瓦尔马迎卡布拉尔（1500年12月24日）并与葡萄牙结盟对抗扎莫林，结束扎莫林立科钦国王、每次继位须其同意之藩属地位（I5 V1），' + COC2[1]
              + '名义起始：约1124年（佩鲁马尔以后瓦内里与科东格鲁尔之佩鲁姆帕达普王室；约1405年迁科钦，1416年明朝赐印）。' + CT[1], sp='exact', ep='exact')]
else:
    CSP = [SP(1124, 1475, W,
              'the kingdom of the Perumpadappu Swaroopam, counted from c. 1124 (S169 D4 b), when the Perumpadappu chiefs of Vanneri ruled on their own after the Perumals, through the loss of Vanneri and Ponnani to the Zamorin and the move to Kodungallur (Mahodayapuram), the move to Cochin (c. 1405) and the Ming seal conferred on Keyili of Cochin with Zheng He\'s tablet (1416), to the Zamorin\'s conquest of Cochin in the late 15th century, when he installed a prince of the elder branch as his vassal, whose succession needed his consent (I5 V1). ' + CT[0],
              '佩鲁姆帕达普王室之王国，自约1124年起计（S169 D4 b）：时瓦内里之佩鲁姆帕达普首领于佩鲁马尔以后自行统治；经瓦内里与波纳尼失于扎莫林而迁科东格鲁尔（摩诃陀耶补罗），约1405年迁科钦，明朝赐科钦“可亦里”印并由郑和立碑（1416年），至15世纪后期扎莫林征服科钦、立长支王子为其藩属且继位须其同意止（I5 V1）。' + CT[1], cert='disputed', sp='circa', ep='circa'),
           SP(1500, 1791, EB2,
              'After a dependency gap (1475–1500: the king of Cochin installed by the Zamorin as his vassal), Unni Goda Varma welcomed Cabral (24 December 1500) and made an alliance with Portugal against the Zamorin, ' + COC2[0],
              '经依附中断（1475—1500年：科钦国王由扎莫林立为藩属）后，乌尼·科达·瓦尔马迎卡布拉尔（1500年12月24日）并与葡萄牙结盟对抗扎莫林，' + COC2[1], sp='exact', ep='exact', tag=False)]
CPH = []
if not A4:
    CPH.append(P(1124, 1475, 'Perumpadappu Swaroopam', '佩鲁姆帕达普王室', 'Long phase: the kings of Perumpadappu are known only from the Viraraghava plates (1225) and the Ming records, with no datable turning point before the Zamorin\'s conquest. From the end of the Perumals (c. 1124): Vanneri and Kodungallur, the move to Cochin (c. 1405) and the Ming seal (1416), until the Zamorin\'s conquest (c. 1475).',
                 '长阶段：佩鲁姆帕达普诸王仅见于维拉拉加瓦铜版（1225年）与明朝记载，扎莫林征服以前无可定年之转折。自佩鲁马尔终结（约1124年）起：瓦内里与科东格鲁尔，约1405年迁科钦及明朝赐印（1416年），至扎莫林征服（约1475年）止。'))
CPH += [P(1500, 1537, 'Unni Goda Varma and Unniraman Koyikal II', '乌尼·科达·瓦尔马与乌尼拉曼·科伊卡尔二世', 'From the alliance with Cabral (1500): the Portuguese factory and Fort Manuel (1503), the defence against the Zamorin\'s armies (1503–1504) and the Portuguese pepper trade, until the accession of Vira Kerala Varma I (1537).',
          '自与卡布拉尔结盟（1500年）起：葡萄牙商馆与曼努埃尔堡（1503年），抵御扎莫林大军（1503—1504年）及葡萄牙胡椒贸易，至维拉·喀拉拉·瓦尔马一世即位（1537年）止。'),
        P(1537, 1601, 'Vira Kerala Varma I and Keshava Rama Varma', '维拉·喀拉拉·瓦尔马一世与克沙瓦·拉玛·瓦尔马', 'From the accession of Vira Kerala Varma I (1537): the wars with the Zamorin near Kodungallur (1564), the Mattancherry palace and the Synod of Diamper (1599), until the death of Keshava Rama Varma (1601).',
          '自维拉·喀拉拉·瓦尔马一世即位（1537年）起：与扎莫林于科东格鲁尔附近之战（1564年），马坦切里宫及迪安佩尔宗教会议（1599年），至克沙瓦·拉玛·瓦尔马卒（1601年）止。'),
        P(1601, 1663, 'Vira Kerala Varma II to Goda Varma II', '维拉·喀拉拉·瓦尔马二世至科达·瓦尔马二世', 'From the accession of Vira Kerala Varma II (1601): the disputes among the branches, the regency of Rani Gangadharalakshmi and the Dutch war against the Portuguese, until the Dutch capture of Cochin (1663).',
          '自维拉·喀拉拉·瓦尔马二世即位（1601年）起：诸支之争，甘加达拉拉克希米王后摄政及荷兰对葡萄牙之战，至荷兰攻取科钦（1663年）止。'),
        P(1663, 1731, 'Dutch alliance', '荷兰同盟时期', 'From the Dutch capture of Cochin and the installation of Vira Kerala Varma V (1663): the Dutch monopoly of the pepper trade and the wars of the Zamorin and the Dutch, until the accession of Rama Varma VI (1731).',
          '自荷兰攻取科钦并立维拉·喀拉拉·瓦尔马五世（1663年）起：荷兰垄断胡椒贸易，扎莫林与荷兰之诸战，至拉玛·瓦尔马六世即位（1731年）止。'),
        P(1731, 1776, 'Rama Varma VI to Kerala Varma II', '拉玛·瓦尔马六世至喀拉拉·瓦尔马二世', 'From the accession of Rama Varma VI (1731): the Zamorin\'s occupation of northern Cochin, the alliance with Travancore (1757) and the subsidy to Hyder Ali (1766), until Hyder\'s capture of Trichur and the tribute (1776).',
          '自拉玛·瓦尔马六世即位（1731年）起：扎莫林占领科钦北部，与特拉凡哥尔结盟（1757年）及向海德尔·阿里纳贿（1766年），至海德尔取特里丘尔并定贡赋（1776年）止。'),
        P(1776, 1791, 'Mysore tributary', '迈索尔纳贡时期', 'From the tribute imposed by Hyder Ali (1776): Cochin as a tributary of Mysore, Tipu\'s invasion (1789) and the accession of Shaktan Thampuran (1790), until the treaty with the Company (1791).',
          '自海德尔·阿里强加贡赋（1776年）起：科钦为迈索尔之纳贡国，提普入侵（1789年）及沙克坦·坦普兰即位（1790年），至与公司订约（1791年）止。')]
COC = ADD('COC', 'Kingdom of Cochin', '科钦王国', 'IND', EB2, 'Kingdom of Cochin', 'Q150056', ('Unni Goda Varma' if A4 else 'Vira Kerala Varma (traditional)', '乌尼·科达·瓦尔马' if A4 else '维拉·喀拉拉·瓦尔马（传说）'),
          CSP, CPH, reason='added (S151 C150)')
# --- Kolathunadu (C151)
KLT = TIER('A', 'Marco Polo\'s kingdom of Eli (1290s) and Ibn Battuta\'s king at Balia Patanam (1342); the Mushika line before it is known from inscriptions (929) and the Mushikavamsha (11th century).', '马可·波罗之埃利王国（1290年代）及伊本·白图泰记巴利亚帕塔南之王（1342年）；其前之穆希卡世系见于铭文（929年）与《穆希卡世系》（11世纪）。')
KOL = ADD('KOL', 'Kingdom of Kolathunadu', '科拉图纳杜王国', 'IND', W + ';' + EBK + ';' + LOG, 'Kolathunadu', 'Q6427080', ('Kolathiri (Mushika line)', '科拉蒂里（穆希卡世系）'),
          [SP(1124, 1766, W + ';' + EBK + ';' + LOG,
              'the kingdom of the Kolathiris (Kola Swarupam, the Kingdom of Cannanore of foreign accounts, Chirakkal later), counted from c. 1124, when the Mushika kings of Ezhimala, the leading subordinates of the Chera Perumals (recorded as X0465, S159), ruled on their own after the dissolution of the Perumal kingdom, through the moves to Valapattanam (by 1342), the wars with the Zamorin and the cession of Pantalayini Kollam, the court of Udaya Varma where Cherusseri wrote the Krishnagatha (15th century), the alliance with the Portuguese (da Gama\'s treaty, 1502; Fort St Angelo, 1505), the rise of the Arakkal house at Cannanore and the Dutch fort (1663), the Bednur invasions (1732–1737), the debts to the Company at Tellicherry and the breakaway of Kadathanad (1749), to Hyder Ali\'s invasion (February 1766), when the Mysore army guided by the Ali Raja took the palace at Chirakkal and the Raja fled to Tellicherry (Logan; EB 1911: Cannanore belonged to the Cherakal rajas till Hyder\'s invasion); the prince regent restored with Mysore\'s backing in 1775 is no real recovery. Nominal end: 1801 (the last Kolathiri, the first raja of Chirakkal under the Company). '
              + KLT[0],
              '科拉蒂里（科拉王室，外国记载之坎努尔王国，后称奇拉卡尔）之王国，自约1124年起计：哲罗佩鲁马尔之首要臣属埃齐马拉穆希卡诸王（记录为X0465，S159）于佩鲁马尔王国解体后自行统治；经迁瓦拉帕塔南（1342年以前），与扎莫林之战及割让潘塔拉亚尼·奎隆，切卢塞里于乌达亚·瓦尔马宫廷作《克里希纳颂》（15世纪），与葡萄牙结盟（达·伽马之条约，1502年；圣安杰洛堡，1505年），坎努尔阿拉卡尔家族之兴起及荷兰堡（1663年），比达努尔入侵（1732—1737年），欠泰利切里公司之债及卡达塔纳德分离（1749年），至海德尔·阿里入侵（1766年2月）止，时阿里罗阇引导之迈索尔军取奇拉卡尔宫，罗阇逃往泰利切里（洛根；《大英百科全书》1911年版：海德尔入侵前坎努尔属奇拉卡尔罗阇）；1775年借迈索尔之力复位之摄政王子非真正恢复。名义终止：1801年（末代科拉蒂里，公司治下之首任奇拉卡尔罗阇）。'
              + KLT[1], cert='probable', sp='circa', ep='exact')],
          [P(1124, 1300, 'Kolathiris at Ezhimala', '埃齐马拉之科拉蒂里', 'Long phase: no datable turning point in the sources read between the end of the Perumals and the accounts of Marco Polo and Ibn Battuta. From the end of the Perumals (c. 1124): the Mushika line at Ezhimala, the Madayi mosque (1124) and Marco Polo\'s kingdom of Eli, until about 1300.',
             '长阶段：佩鲁马尔终结至马可·波罗与伊本·白图泰之记述间，所读资料中无可定年之转折。自佩鲁马尔终结（约1124年）起：埃齐马拉之穆希卡世系，马达伊清真寺（1124年）及马可·波罗之埃利王国，至约1300年止。'),
           P(1300, 1498, 'Valapattanam and the Krishnagatha', '瓦拉帕塔南与《克里希纳颂》', 'Long phase: the wars with the Zamorin cannot be dated more closely. From about 1300: the seat at Valapattanam (Ibn Battuta, 1342), the wars with the Zamorin and the cession of Pantalayini Kollam, and the court of Udaya Varma (the Krishnagatha), until the arrival of the Portuguese (1498).',
             '长阶段：与扎莫林之战无法更精确定年。自约1300年起：瓦拉帕塔南之驻地（伊本·白图泰，1342年），与扎莫林之战及割让潘塔拉亚尼·奎隆，乌达亚·瓦尔马之宫廷（《克里希纳颂》），至葡萄牙人到来（1498年）止。'),
           P(1498, 1663, 'Portuguese at Cannanore', '坎努尔之葡萄牙人', 'Long phase: the Portuguese period is one alliance without a datable internal break in the sources read. From da Gama\'s visit (1498): the treaty of 1502, Fort St Angelo (1505) and the siege of 1507, the horse trade, the rise of the Arakkal house and Udaya Varma\'s Gokarna Brahmins (1617), until the Dutch capture of Cannanore (1663).',
             '长阶段：葡萄牙时期为同一同盟，所读资料中无可定年之内部断裂。自达·伽马来访（1498年）起：1502年之条约，圣安杰洛堡（1505年）与1507年之围，马匹贸易，阿拉卡尔家族之兴起及乌达亚·瓦尔马引入戈卡尔纳婆罗门（1617年），至荷兰攻取坎努尔（1663年）止。'),
           P(1663, 1766, 'Princes regent and the Bednur wars', '摄政王子与比达努尔诸战', 'From the Dutch capture of Cannanore (1663): the English factory at Tellicherry, the Bednur invasions (1732–1737), the princes regent in debt to the Company, the breakaway of Kadathanad (1749) and the cession of Randuthara (1765), until Hyder Ali\'s invasion (1766).',
             '自荷兰攻取坎努尔（1663年）起：泰利切里之英国商馆，比达努尔入侵（1732—1737年），欠公司之债之摄政王子，卡达塔纳德分离（1749年）及割让兰杜塔拉（1765年），至海德尔·阿里入侵（1766年）止。')],
          reason='added (S151 C151)')
ADD_IDS = [COC, KOL]
# --- Arakkal (C153), D5 b only
ARK = None
if not A5:
    AKT = TIER('A', 'the Portuguese and Dutch records of the Ali Rajas of Cannanore (the palace bought from the Dutch, 1663; Fort St Angelo bought in 1771/1772) and the Ali Raja\'s letter to the Ottomans (1777).', '坎努尔阿里罗阇之葡萄牙与荷兰记录（1663年自荷兰购宫；1771/1772年购圣安杰洛堡）及阿里罗阇致奥斯曼之信（1777年）。')
    ARK = ADD('ARK', 'Kingdom of Arakkal', '阿拉卡尔王国', 'IND', W + ';' + EBK + ';' + LOG, 'Arakkal kingdom', 'Q4783847', ('Muhammad Ali (Mammali)', '穆罕默德·阿里（马马利）'),
              [SP(1663, 1783, W + ';' + EBK,
                  'the Muslim kingdom of the Ali Rajas and Bibis of Cannanore with the southern Laccadive Islands, counted from c. 1663 (S169 D5 b), when after the Dutch capture of Cannanore the Arakkal house, which had held the Laccadives as a jagir of the Kolathiri since the 16th century, dealt with the Dutch Company as a power of its own (the palace bought from the Dutch, 1663; by the 17th century the Arakkal Swarupam claimed an independent political identity), through its war with the prince regent of Kolathunadu (1720s), the invitation to Bednur (1732), the purchase of Fort St Angelo (1771) and the alliance with Hyder Ali, whose admiral and governor of Kolattunad the Ali Raja became (1766), to the British capture of Cannanore (1783), when the reigning Bibi became tributary to the Company (EB 1911). Nominal end: 1819 (the end of the rule of Bibi Junumabe II). '
                  + AKT[0],
                  '坎努尔阿里罗阇与比比统治之穆斯林王国，兼领南拉克代夫群岛，自约1663年起计（S169 D5 b）：荷兰攻取坎努尔后，自16世纪起以科拉蒂里之采邑领拉克代夫之阿拉卡尔家族以独立势力与荷兰公司往来（1663年自荷兰购宫；17世纪时阿拉卡尔王室已自称独立政治实体）；经与科拉图纳杜摄政王子之战（1720年代），邀比达努尔入侵（1732年），购圣安杰洛堡（1771年）及与海德尔·阿里结盟——阿里罗阇任其海军统帅与科拉图纳杜总督（1766年），至英国攻取坎努尔（1783年）、在位比比向公司纳贡止（《大英百科全书》1911年版）。名义终止：1819年（比比朱努马贝二世统治结束）。'
                  + AKT[1], cert='disputed', sp='circa', ep='exact')],
              [P(1663, 1728, 'Ali Rajas of Cannanore', '坎努尔之阿里罗阇', 'From the Dutch capture of Cannanore (c. 1663): the Ali Rajas\' Laccadive coir and the horse trade, and the war with the prince regent of Kolathunadu, until the accession of Bibi Harrabichi Kadavube (1728).',
                 '自荷兰攻取坎努尔（约1663年）起：阿里罗阇之拉克代夫椰纤与马匹贸易，及与科拉图纳杜摄政王子之战，至比比哈拉比奇·卡达武贝即位（1728年）止。'),
               P(1728, 1783, 'Bibis and the Mysore alliance', '诸比比与迈索尔同盟', 'From the accession of Bibi Harrabichi Kadavube (1728): the Bednur invasion (1732), Kunhi Amsa II\'s alliance with Hyder Ali (1766) and the raid on the Maldives, until the British capture of Cannanore (1783).',
                 '自比比哈拉比奇·卡达武贝即位（1728年）起：比达努尔入侵（1732年），昆希·阿姆萨二世与海德尔·阿里结盟（1766年）及袭击马尔代夫，至英国攻取坎努尔（1783年）止。')],
              reason='added (S151 C153 test, D5 b)')
    ADD_IDS.append(ARK)
BATCH = LEGACY + ADD_IDS

# ------------------------------------------------------------------ 4. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
LIM = g('C', 'Limited evidence; ordinary for the region and time.', '证据有限；本地区当时一般水平。')
T_STD = g('C', 'Nair militia with swords, bows and matchlocks.', '持刀、弓与火绳枪之奈尔民兵。')
GOVC = g('C', 'Hereditary rule through ministers and naduvazhi chiefs.', '依靠大臣与地方领主之世袭统治。')
SC = g('C', 'Ordinary for the time: caste strata and matrilineal houses.', '同时代一般水平：种姓分层与母系家族。')
PEP = g('B', 'Pepper port drawing Arab, Chinese and Indian traders.', '吸引阿拉伯、中国与印度商人之胡椒港口。')
DEN = ('Population: estimate from an assumed density of {d}/km² over the stored area (order of magnitude; disputed).', '人口：按所存面积与每平方公里{d}人之假定密度估计（数量级；有争议）。')
def J(a, y, nen, nzh, p, dens=50):
    return (a, y, 'derived', EBK, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived from EB 1911 areas of the Malabar district and the Travancore and Cochin states; order of magnitude). ' + DEN[0].format(d=dens),
            '面积：' + nzh + '（据《大英百科全书》1911年版马拉巴尔县及特拉凡哥尔与科钦二邦之面积推算；数量级）。' + DEN[1].format(d=dens))
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)
SPEC = {}
# --- Kozhikode
KS = [
    X3(1124, 1300, 'Eradis of Eranad and the founding of Calicut', '埃拉纳德之埃拉迪与卡利卡特之建立', 'Long phase: the founding of Calicut and the Polanad war are not datable more closely than the 12th–13th centuries. From the end of the Perumals (c. 1124): the Eradis of Nediyiruppu, the war with the Porlatiri of Polanad and the founding of Calicut, until about 1300.',
       '长阶段：卡利卡特之建立与波拉纳德之战仅可定于12—13世纪。自佩鲁马尔终结（约1124年）起：内迪伊鲁普之埃拉迪，与波拉纳德之波尔拉蒂里之战及卡利卡特之建立，至约1300年止。',
       J(3.1, 1250, 'Eranad and Polanad', '埃拉纳德与波拉纳德', 0.12, 40),
       CC(LIM, g('C', 'Won Polanad after a long siege of Panniyankara.', '经长期围攻潘尼扬卡拉而取波拉纳德。'), LIM, T_STD, GOVC, SC)),
    X3(1300, 1405, 'Expansion over Valluvanad and Perumpadappu', '对瓦卢瓦纳德与佩鲁姆帕达普之扩张', 'From about 1300: Calicut\'s rise over Kodungallur (Ibn Battuta, 1342), the conquest of Thirunavaya and Ponnani from Valluvanad and the advance on Perumpadappu, until its king moved to Cochin (c. 1405).',
       '自约1300年起：卡利卡特凌驾科东格鲁尔而兴（伊本·白图泰，1342年），自瓦卢瓦纳德夺蒂鲁纳瓦耶与波纳尼并进逼佩鲁姆帕达普，至其王迁科钦（约1405年）止。',
       J(6.4, 1400, 'Calicut with Ponnani, Thirunavaya and the Perar valley', '卡利卡特兼波纳尼、蒂鲁纳瓦耶与佩拉尔河谷', 0.29, 45),
       CC(PEP, g('B', 'Took Thirunavaya and Ponnani from Valluvanad.', '自瓦卢瓦纳德夺蒂鲁纳瓦耶与波纳尼。'), ORD, T_STD, GOVC, SC)),
    X3(1405, 1498, 'Ming fleets to the arrival of the Portuguese', '明朝船队至葡萄牙人到来', 'From the move of the Perumpadappu kings to Cochin (c. 1405): Zheng He\'s visits and the Ming investiture (1408), the embassy to Herat and Abdur Razzaq (1442–1443), the Vijayanagara tribute (1443) and the subjugation of Cochin, until Vasco da Gama\'s arrival (1498).',
       '自佩鲁姆帕达普诸王迁科钦（约1405年）起：郑和来访与明朝册封（1408年），遣使赫拉特及阿卜杜·拉扎克来访（1442—1443年），毗奢耶那伽罗索贡（1443年）及征服科钦，至达·伽马到来（1498年）止。',
       J(9.2, 1480, 'from Pantalayini Kollam to Chetwai with Palakkad lands, Cochin as a vassal not counted', '自潘塔拉亚尼·奎隆至切图瓦伊兼帕拉卡德诸地，不计藩属科钦', 0.46, 50),
       CC(g('A', 'Chief pepper entrepôt of the Indian Ocean; Ming fleets; EB 1911.', '印度洋首要胡椒集散港；明朝船队；《大英百科全书》1911年版。'), g('B', 'Subjugated Cochin and Valluvanad lands.', '征服科钦与瓦卢瓦纳德之地。'),
          g('B', 'Revathi Pattathanam assembly of scholars at Tali.', '塔利之雷瓦蒂学者大会。'), T_STD, g('C', 'Hereditary ministers; the Shahbandar Koya ran the port.', '世袭大臣；港务长科亚管理港口。'), SC)),
    X3(1498, 1571, 'Wars with the Portuguese', '对葡萄牙之战', 'From Vasco da Gama\'s arrival (1498): the destruction of Cabral\'s factory, the sieges of Cochin (1503–1504), Diu (1509), the Portuguese fort at Calicut (1514–1525) and Chaliyam (1531), and the Kunjali Marakkars\' naval war, until the recapture of Chaliyam (1571).',
       '自达·伽马到来（1498年）起：卡布拉尔商馆被毁，围攻科钦（1503—1504年），第乌之战（1509年），葡萄牙卡利卡特堡（1514—1525年）与查利亚姆堡（1531年），及昆贾利·马拉卡尔之海战，至收复查利亚姆（1571年）止。',
       J(9.1, 1510, 'Calicut\'s lands from Pantalayini Kollam to Chetwai', '自潘塔拉亚尼·奎隆至切图瓦伊之卡利卡特领土', 0.5, 55),
       CC(g('B', 'Spice trade cut by Portuguese passes and blockades.', '香料贸易受葡萄牙通行证与封锁所阻。'), g('B', 'Kunjali Marakkar fleets fought Portugal; retook Chaliyam (1571).', '昆贾利·马拉卡尔舰队抗葡；收复查利亚姆（1571年）。'),
          g('B', 'Zainuddin\'s Tuhfat al-Mujahidin written in the kingdom.', '王国内撰成宰努丁之《圣战者之礼》。'), T_STD, GOVC, SC)),
    X3(1571, 1663, 'From Chaliyam to the Dutch conquest of Cochin', '自查利亚姆至荷兰征服科钦', 'From the recapture of Chaliyam (1571): the Portuguese factories at Ponnani and Calicut, the destruction of Kunjali Marakkar IV with Portuguese help (1600), the Dutch treaty (1604) and the English (1615), and the Dutch coalition against Portugal, until the fall of Cochin (1663).',
       '自收复查利亚姆（1571年）起：葡萄牙于波纳尼与卡利卡特之商馆，借葡萄牙之力消灭昆贾利·马拉卡尔四世（1600年），荷兰条约（1604年）与英国条约（1615年），及对葡之荷兰联盟，至科钦陷落（1663年）止。',
       J(8.6, 1610, 'Calicut\'s lands as in the 16th century', '与16世纪相若之卡利卡特领土', 0.52, 60),
       CC(g('C', 'Calicut surpassed by Cochin as a port.', '卡利卡特作为港口为科钦所超越。'), g('C', 'Destroyed Marakkar\'s fort only with Portuguese help (1600).', '仅借葡萄牙之力摧毁马拉卡尔之堡（1600年）。'),
          g('B', 'Manaveda\'s Krishnanattam dance-drama (1650s).', '马纳维达之《克里希纳舞剧》（1650年代）。'), T_STD, GOVC, SC)),
    X3(1663, 1741, 'Dutch wars and the Nileshwaram line', '对荷诸战与尼莱什瓦拉姆世系', 'From the fall of Cochin (1663): the English factory (1664), the Dutch raid on Kodungallur (1670), the cession of Chetwai, the adoptions from Nileshwaram (1706–1707) and the Dutch War (1715–1718), until the first Zamorin of the new line (1741).',
       '自科钦陷落（1663年）起：英国商馆（1664年），荷兰袭科东格鲁尔（1670年），割让切图瓦伊，自尼莱什瓦拉姆收养（1706—1707年）及对荷之战（1715—1718年），至新世系首位扎莫林（1741年）止。',
       J(7.6, 1700, 'Calicut\'s lands less Chetwai', '不含切图瓦伊之卡利卡特领土', 0.46, 60),
       CC(ORD, g('C', 'Dutch War of 1715–1718 fought to a draw.', '1715—1718年对荷之战打成平手。'), ORD, T_STD, GOVC, SC)),
    X3(1741, 1766, 'The second line to the Mysore conquest', '第二世系至迈索尔征服', 'From the accession of the first Zamorin of the second line (1741): the Mysore raids (1745, 1756) and the unpaid indemnity, the Dutch War (1753–1758) and the defeat by Travancore at Purakkad (1755), until Hyder Ali\'s conquest (1766).',
       '自第二世系首位扎莫林即位（1741年）起：迈索尔侵袭（1745年、1756年）及未付之赔款，对荷之战（1753—1758年）及于普拉卡德败于特拉凡哥尔（1755年），至海德尔·阿里征服（1766年）止。',
       J(6.5, 1750, 'the late 18th-century lands (Payyanadu to Nedunganadu)', '18世纪后期领土（自帕亚纳杜至内敦加纳杜）', 0.39, 60),
       CC(g('D', 'Could not pay the Mysore indemnity of 1756.', '无力支付1756年之迈索尔赔款。'), g('D', 'Beaten by Travancore (1755) and by Hyder Ali (1766).', '败于特拉凡哥尔（1755年）与海德尔·阿里（1766年）。'), ORD,
          g('D', 'Feudal levies against Mysore\'s drilled army and guns.', '以封建征兵对抗迈索尔之操练军队与火炮。'), GOVC, SC))]
if A3:
    KS.append(X3(1768, 1774, 'Restored Zamorin', '复位之扎莫林', 'Short phase: the span after the gap (Ph2 c). From the restoration of the Zamorin prince at Calicut (1768) until the Mysore reoccupation (1774).',
                 '短阶段：中断后之存续期（Ph2 c）。自扎莫林王子复位于卡利卡特（1768年）起，至迈索尔重占（1774年）止。',
                 J(5.2, 1770, 'the Zamorin\'s hereditary lands around Calicut', '卡利卡特周围之扎莫林世袭领地', 0.29, 56),
                 CC(g('D', 'Owed a tribute to Mysore it never paid.', '欠迈索尔之贡赋从未缴纳。'), g('D', 'No resistance to the Mysore return (1774).', '迈索尔重返时未作抵抗（1774年）。'), ORD, T_STD,
                    g('D', 'A prince ruling on Mysore\'s sufferance.', '仰迈索尔鼻息统治之王子。'), g('D', 'Countryside devastated by the occupation and risings.', '占领与起事使乡村残破。'))))
SPEC[KOZ] = KS
# --- Venad and Travancore
VS = [
    X3(1124, 1196, 'Vira Kerala Varma to Udaya Martanda Varma', '维拉·喀拉拉·瓦尔马至乌达亚·马尔坦达·瓦尔马', 'From the end of the Perumals (c. 1124): the Kulasekhara kings at Kollam, the conquest of Nanjinad, the Pandya overlordship of Maravarman Sri Vallabha (1139–1169) and the asylum given to Vira Pandya (1182), until the accession of Vira Rama Varma (1196).',
       '自佩鲁马尔终结（约1124年）起：奎隆之库拉塞卡拉诸王，征服南吉纳德，马拉瓦尔曼·室利·瓦拉巴之潘地亚宗主权（1139—1169年）及收容毗罗·潘地亚（1182年），至维拉·拉玛·瓦尔马即位（1196年）止。',
       J(6.1, 1160, 'Kollam to Nanjinad (Kollam, Thiruvananthapuram and Kanyakumari districts)', '自奎隆至南吉纳德（奎隆、蒂鲁文南特布勒姆与坎尼亚库马里三县）', 0.27, 45),
       CC(g('B', 'Kollam a leading pepper port (Benjamin of Tudela).', '奎隆为首要胡椒港（图德拉的本杰明）。'), g('C', 'Took Nanjinad; under Pandya overlordship.', '取南吉纳德；处潘地亚宗主之下。'), ORD, T_STD, GOVC, SC))]
if A2:
    VS.append(X3(1196, 1299, 'Kizhperur kings and the Pandya supremacy', '基兹佩鲁尔诸王与潘地亚宗主时期', 'From the accession of Vira Rama Varma (1196): the Kizhperur kings, Kollam\'s trade with China and the Middle East (Marco Polo), and the Pandya supremacy after Jatavarman Sundara Pandya and Maravarman Kulasekhara\'s capture of Kollam (c. 1275), until the accession of Ravi Varma Kulasekhara (c. 1299).',
                 '自维拉·拉玛·瓦尔马即位（1196年）起：基兹佩鲁尔诸王，奎隆与中国及中东之贸易（马可·波罗），及贾塔瓦尔曼·孙陀罗·潘地亚与马拉瓦尔曼·库拉塞卡拉攻取奎隆（约1275年）后之潘地亚宗主时期，至拉维·瓦尔马·库拉塞卡拉即位（约1299年）止。',
                 J(6.3, 1250, 'Kollam to Nanjinad', '自奎隆至南吉纳德', 0.28, 45),
                 CC(PEP, g('D', 'Beaten by the Pandyas, who took Kollam (c. 1275).', '败于潘地亚，奎隆被取（约1275年）。'), ORD, T_STD, g('D', 'Kings adopted Pandya titles; records cease.', '诸王采用潘地亚称号；记录中断。'), SC)))
else:
    VS.append(X3(1196, 1275, 'Kizhperur kings', '基兹佩鲁尔诸王', 'From the accession of Vira Rama Varma (1196): the Kizhperur kings and Kollam\'s trade with China and the Middle East, until Maravarman Kulasekhara\'s capture of Kollam (c. 1275).',
                 '自维拉·拉玛·瓦尔马即位（1196年）起：基兹佩鲁尔诸王及奎隆与中国及中东之贸易，至马拉瓦尔曼·库拉塞卡拉攻取奎隆（约1275年）止。',
                 J(6.3, 1250, 'Kollam to Nanjinad', '自奎隆至南吉纳德', 0.28, 45),
                 CC(PEP, g('D', 'Lost Kollam to the Pandyas (c. 1275).', '奎隆失于潘地亚（约1275年）。'), ORD, T_STD, GOVC, SC)))
VS += [
    X3(1299, 1314, 'Reign of Ravi Varma Kulasekhara', '拉维·瓦尔马·库拉塞卡拉时期', 'From the accession of Ravi Varma Kulasekhara (c. 1299): his marriage into the Pandya house and his campaigns in the Tamil country in the Pandya civil wars and the Khalji invasions (1312–1316), with inscriptions at Srirangam and Kanchi (1314), until the accession of Vira Udaya Martanda Varma (1314).',
       '自拉维·瓦尔马·库拉塞卡拉即位（约1299年）起：与潘地亚王室联姻，乘潘地亚内战与卡尔吉入侵征战泰米尔地区（1312—1316年），于斯里兰甘与甘吉留有铭文（1314年），至维拉·乌达亚·马尔坦达·瓦尔马即位（1314年）止。',
       J(6.95, 1312, 'Venad with Nanjinad and its Tirunelveli border lands (the raids into the Tamil country not counted)', '韦纳德兼南吉纳德及蒂鲁内尔维利边地（不计泰米尔地区之侵袭）', 0.33, 47),
       CC(PEP, g('B', 'Raided to Madurai and Kanchi (1312–1316).', '侵袭至马杜赖与甘吉（1312—1316年）。'), g('B', 'The king wrote the Sanskrit play Pradyumnabhyudaya.', '国王著梵语剧《明光喜庆》。'), T_STD, GOVC, SC)),
    X3(1314, 1383, 'Vira Udaya Martanda to Aditya Varma', '维拉·乌达亚·马尔坦达至阿迭多·瓦尔马', 'From the accession of Vira Udaya Martanda Varma (1314), a Pandya tributary: the raids of the Madurai sultans into Nanjinad, the palaces at Thovalai and Kottar, and Aditya Varma\'s defence of the border, until the accession of Chera Udaya Martanda Varma (1383).',
       '自身为潘地亚纳贡者之维拉·乌达亚·马尔坦达·瓦尔马即位（1314年）起：马杜赖苏丹侵掠南吉纳德，托瓦莱与科塔尔之宫殿，及阿迭多·瓦尔马守边，至哲罗·乌达亚·马尔坦达·瓦尔马即位（1383年）止。',
       J(6.6, 1350, 'Kollam to Nanjinad', '自奎隆至南吉纳德', 0.3, 45),
       CC(ORD, g('C', 'Held Nanjinad against the Madurai sultans.', '抵御马杜赖苏丹守住南吉纳德。'), ORD, T_STD, GOVC, SC)),
    X3(1383, 1516, 'Chera Udaya Martanda Varma to Jayasimha', '哲罗·乌达亚·马尔坦达·瓦尔马至贾亚辛哈', 'From the accession of Chera Udaya Martanda Varma (1383): Venad\'s reach into Tirunelveli, Ma Huan\'s account of its coinage, the Vijayanagara tribute (1443) and the Portuguese factory at Quilon (1504), until the accession of Vira Udaya Martanda Varma (1516).',
       '自哲罗·乌达亚·马尔坦达·瓦尔马即位（1383年）起：韦纳德势力伸入蒂鲁内尔维利，马欢记其铸币，毗奢耶那伽罗索贡（1443年）及葡萄牙人于奎隆设商馆（1504年），至维拉·乌达亚·马尔坦达·瓦尔马即位（1516年）止。',
       J(7.2, 1430, 'Venad with its Tirunelveli lands', '韦纳德兼蒂鲁内尔维利诸地', 0.36, 50),
       CC(g('B', 'Minted coins (Ma Huan); Quilon\'s pepper trade.', '铸币（马欢）；奎隆之胡椒贸易。'), g('D', 'Subjugated by Deva Raya II (1443).', '为德瓦·拉亚二世所征服（1443年）。'), ORD, T_STD, GOVC, SC)),
    X3(1516, 1630, 'Under Vijayanagara and the Portuguese', '处毗奢耶那伽罗与葡萄牙人之间', 'From the accession of Vira Udaya Martanda Varma (1516): his submission to Vijayanagara, the defeats by Rama Raya Vithala (1544), the Portuguese wars at Quilon and the move of the Trippappur seat to Padmanabhapuram (1601), until the adoption of Aditya Varma from Cochin (1630).',
       '自维拉·乌达亚·马尔坦达·瓦尔马即位（1516年）起：其臣服毗奢耶那伽罗，为罗摩·拉亚·维塔拉所败（1544年），奎隆之对葡诸战及特里帕普尔驻地迁帕德马纳巴普拉姆（1601年），至自科钦收养阿迭多·瓦尔马（1630年）止。',
       J(7.1, 1560, 'Venad with Nanjinad', '韦纳德兼南吉纳德', 0.38, 53),
       CC(ORD, g('D', 'Defeated by the Vijayanagara commanders (1544).', '为毗奢耶那伽罗将领所败（1544年）。'), ORD, T_STD, GOVC, SC)),
    X3(1630, 1729, 'Divided Venad and the queens of Attingal', '分裂之韦纳德与阿廷加尔诸王后', 'From the adoption of Aditya Varma (1630): the collateral branches, Umayamma\'s regency (1677–1684) and the overrunning of Nanjinad, the tribute to the Madurai Nayaks, the English at Vizhinjam and Anjengo, and the Attingal outbreak (1721), until the accession of Marthanda Varma (1729).',
       '自收养阿迭多·瓦尔马（1630年）起：诸旁支，乌马雅玛摄政（1677—1684年）及南吉纳德被侵占，向马杜赖纳亚克纳贡，英国人于维津贾姆与安金戈，及阿廷加尔事件（1721年），至马尔坦达·瓦尔马即位（1729年）止。',
       J(5.1, 1690, 'the Trippappur domains with the branches\' lands acknowledging its senior king', '特里帕普尔领地兼奉其长王之诸支领地', 0.3, 58),
       CC(ORD, g('D', 'Nanjinad overrun (1677–1684); tribute to Madurai.', '南吉纳德被侵占（1677—1684年）；向马杜赖纳贡。'), ORD, T_STD, g('D', 'Collateral branches and the Ettuvittil Pillamar held real power.', '诸旁支与八家族领主掌实权。'), SC)),
    X3(1729, 1758, 'Reign of Marthanda Varma', '马尔坦达·瓦尔马时期', 'From the accession of Marthanda Varma (1729): the destruction of the Ettuvittil Pillamar, the conquest of Attingal, Desinganad, Kayamkulam and the central principalities, Colachel (1741), the treaty of Mavelikkara (1753), Purakkad (1755) and the dedication to Padmanabha (1750), until his death (1758).',
       '自马尔坦达·瓦尔马即位（1729年）起：摧毁八家族领主，征服阿廷加尔、德辛加纳德、卡亚姆库拉姆及中部诸公国，科拉切尔之战（1741年），《马维利卡拉条约》（1753年），普拉卡德之战（1755年）及献国于帕德马纳巴（1750年），至其卒（1758年）止。',
       J(17.2, 1755, 'Travancore from Cape Comorin to the Cochin border', '自科摩林角至科钦边界之特拉凡哥尔', 0.74, 43),
       CC(g('B', 'State monopoly of pepper and other trade goods.', '国家垄断胡椒等贸易品。'), g('A', 'Beat the Dutch at Colachel (1741); standing army of 50,000.', '于科拉切尔胜荷兰（1741年）；常备军五万。'), ORD,
          g('B', 'European drill and artillery under De Lannoy.', '德兰诺伊主持之欧式操练与炮兵。'), g('B', 'Centralised state replacing the nobles\' power.', '以中央集权国家取代贵族势力。'), SC)),
    X3(1758, 1795, 'Reign of Dharma Raja', '达摩罗阇时期', 'From the accession of Karthika Thirunal Rama Varma, Dharma Raja (1758): Raja Kesavadas\'s administration, asylum for the refugees from Mysore\'s Malabar, the Nedumkotta lines and the repulse of Tipu (1789), the Third Anglo-Mysore War and the move to Thiruvananthapuram, until the treaty of 1795.',
       '自卡尔提卡·蒂鲁纳尔·拉玛·瓦尔马即达摩罗阇即位（1758年）起：拉贾·克沙瓦达斯之治，庇护迈索尔治下马拉巴尔之难民，内杜姆科塔防线与击退提普（1789年），第三次英迈战争及迁都蒂鲁文南特布勒姆，至1795年条约止。',
       J(18.4, 1790, 'Travancore (EB 1911: 7091 square miles, 18,366 km²)', '特拉凡哥尔（《大英百科全书》1911年版：7091平方英里，18,366平方公里）', 0.85, 46),
       CC(g('B', 'Ports and roads under Raja Kesavadas.', '拉贾·克沙瓦达斯治下之港口与道路。'), g('B', 'Held the Nedumkotta against Tipu (1789).', '于内杜姆科塔抵御提普（1789年）。'),
          g('B', 'Kathakali plays of the king\'s court (Balarama Bharatam).', '国王宫廷之卡塔卡利剧（《巴拉罗摩婆罗多》）。'), g('B', 'Fortified lines and a drilled army.', '筑垒防线与操练之军。'), g('B', 'Efficient dewans and a centralised revenue.', '能干之首相与中央集中之税收。'), SC))]
SPEC[VEN] = VS
d.rephase(KOZ, [x[0] for x in SPEC[KOZ]], source=W)
d.rephase(VEN, [x[0] for x in SPEC[VEN]], source=W)

ADDSPEC = {}
CM = []
if not A4:
    CM.append((J(4.9, 1400, 'Perumpadappu from Vanneri to Kodungallur and Cochin (before the losses to the Zamorin)', '自瓦内里至科东格鲁尔与科钦之佩鲁姆帕达普（失地于扎莫林以前）', 0.21, 43),
               CC(LIM, g('C', 'Lost Vanneri and Ponnani to the Zamorin.', '瓦内里与波纳尼失于扎莫林。'), LIM, T_STD, GOVC, SC)))
CM += [(J(3.6, 1520, 'Cochin (EB 1911: 1361 square miles, 3,525 km²) without the vassals lost to Calicut', '科钦（《大英百科全书》1911年版：1361平方英里，3,525平方公里），不含失于卡利卡特之藩属', 0.2, 55),
        CC(g('B', 'Chief Portuguese pepper port in India until Goa.', '果阿以前葡萄牙在印度之首要胡椒港。'), g('C', 'Held Cochin against Calicut with Portuguese help.', '借葡萄牙之力守科钦抗卡利卡特。'), ORD, T_STD, GOVC, SC)),
       (J(3.7, 1580, 'Cochin with its northern lands', '科钦兼北部诸地', 0.22, 58),
        CC(g('B', 'Kochi the dominant Kerala port by 1600.', '至1600年科契为喀拉拉首要港口。'), ORD, ORD, T_STD, GOVC, SC)),
       (J(3.5, 1640, 'Cochin', '科钦', 0.21, 60),
        CC(ORD, g('D', 'Could not stop the Dutch conquest (1663).', '无力阻止荷兰征服（1663年）。'), ORD, T_STD, g('D', 'Disputes among the branches; regency.', '诸支之争；摄政。'), SC)),
       (J(3.4, 1700, 'Cochin', '科钦', 0.22, 64),
        CC(g('C', 'Pepper sold under the Dutch monopoly.', '胡椒依荷兰垄断出售。'), ORD, ORD, T_STD, GOVC, SC)),
       (J(3.3, 1750, 'Cochin less the lands held by the Zamorin', '不含扎莫林所占诸地之科钦', 0.23, 70),
        CC(ORD, g('D', 'Lost its north to the Zamorin; saved by Travancore.', '北部失于扎莫林；赖特拉凡哥尔得救。'), ORD, T_STD, GOVC, SC)),
       (J(3.52, 1785, 'Cochin (1361 square miles)', '科钦（1361平方英里）', 0.25, 71),
        CC(g('D', 'Annual tribute of Rs. 1,20,000 to Mysore (1776).', '年纳迈索尔十二万卢比（1776年）。'), g('D', 'Submitted to Hyder Ali without a war.', '未战即臣服海德尔·阿里。'), ORD, T_STD, GOVC, SC))]
ADDSPEC[COC] = CM
ADDSPEC[KOL] = [(J(5.1, 1250, 'North Malabar from the Kavvayi to the Korapuzha', '自卡瓦伊河至科拉普扎河之北马拉巴尔', 0.2, 40),
                 CC(LIM, LIM, LIM, T_STD, GOVC, SC)),
                (J(6.0, 1400, 'North Malabar with Pantalayini Kollam and the Kumbla vassals', '北马拉巴尔兼潘塔拉亚尼·奎隆及昆布拉藩属', 0.27, 45),
                 CC(ORD, g('C', 'Ceded Pantalayini Kollam to the Zamorin.', '割潘塔拉亚尼·奎隆予扎莫林。'), g('B', 'Cherusseri\'s Krishnagatha written at Udaya Varma\'s court.', '切卢塞里于乌达亚·瓦尔马宫廷作《克里希纳颂》。'), T_STD, GOVC, SC)),
                (J(5.55, 1550, 'North Malabar less the Arakkal and Nileshwaram lands', '不含阿拉卡尔与尼莱什瓦拉姆领地之北马拉巴尔', 0.31, 56),
                 CC(g('B', 'Horse imports and pepper at Cannanore.', '坎努尔之马匹进口与胡椒。'), g('C', 'Besieged the Portuguese fort with Calicut (1507).', '联合卡利卡特围攻葡萄牙堡（1507年）。'), ORD, T_STD,
                    g('C', 'Power shared among kovilakams and Nair houses.', '权力分属诸宫系与奈尔家族。'), SC)),
                (J(4.1, 1700, 'Kolathunadu proper (the later Chirakkal) with its vassals', '科拉图纳杜本部（后之奇拉卡尔）兼其藩属', 0.25, 61),
                 CC(g('D', 'Revenues mortgaged to the Company at Tellicherry.', '税收抵押予泰利切里之公司。'), g('D', 'Overrun by Bednur (1732–1734); Company help needed.', '为比达努尔所侵占（1732—1734年）；须借公司之助。'), ORD, T_STD,
                    g('D', 'Vassals broke away (Kadathanad, 1749).', '藩属分离（卡达塔纳德，1749年）。'), SC))]
if ARK:
    ADDSPEC[ARK] = [(('0.05', 1700, 'derived', EBK, 'disputed', '0.02', 1700, 'estimate', W, 'disputed',
                      'Area: Cannanore town and the southern Laccadive Islands (Agatti, Kavaratti, Androth, Kalpeni; EB 1911: about 80 square miles for all the islands); order of magnitude. Population: estimate (order of magnitude; disputed).',
                      '面积：坎努尔城及南拉克代夫群岛（阿加蒂、卡瓦拉蒂、安德罗特、卡尔佩尼；《大英百科全书》1911年版：全部岛屿约80平方英里）；数量级。人口：估计（数量级；有争议）。'),
                     CC(g('B', 'Laccadive coir and the horse trade at Cannanore.', '拉克代夫椰纤与坎努尔马匹贸易。'), g('C', 'Fought the Kolathunadu regent (1720s).', '与科拉图纳杜摄政交战（1720年代）。'), ORD, T_STD,
                        g('C', 'Matrilineal Ali Rajas and Bibis.', '母系继承之阿里罗阇与比比。'), SC)),
                    (('0.051', 1770, 'derived', EBK, 'disputed', '0.021', 1770, 'estimate', W, 'disputed',
                      'Area: Cannanore town with Fort St Angelo (1771) and the southern Laccadives; order of magnitude. Population: estimate (order of magnitude; disputed).',
                      '面积：坎努尔城兼圣安杰洛堡（1771年）及南拉克代夫；数量级。人口：估计（数量级；有争议）。'),
                     CC(ORD, g('C', 'Admiral of Hyder Ali; raided the Maldives.', '任海德尔·阿里之海军统帅；袭马尔代夫。'), ORD, T_STD, g('C', 'Ruling Bibis; office under Hyder Ali.', '在位之比比；任职于海德尔·阿里。'), SC))]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
MEAS = {pid: [x[1] for x in SPEC[pid]] for pid in LEGACY}
RATE = {pid: [x[2] for x in SPEC[pid]] for pid in LEGACY}
for pid, lst in ADDSPEC.items():
    MEAS[pid] = [x[0] for x in lst]; RATE[pid] = [x[1] for x in lst]
SRCMAP = {EBK: 'enwiki;' + EBK}
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows)
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e, (sid, v[1])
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
    if en.endswith(')') and ' (' in en and not alt_en:        # "Name (other name)": the other name goes to alt_name_* (V20)
        en, alt_en = en[:-1].split(' (', 1)
        zh, alt_zh = zh[:-1].split('（', 1)
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
ZAM, RAJ, MRJ, RANI, KLR, ALR, BIB = ('title.zamorin', 'title.raja', 'title.maharaja', 'title.rani', 'title.kolathiri', 'title.ali_raja', 'title.arakkal_bibi')
# --- Kozhikode (enwiki "Zamorin", list after K. V. Krishna Iyer, The Zamorins of Calicut, 1938; numbers after de Couto)
LZ = ('enwiki "Zamorin" (list after K. V. Krishna Iyer 1938)', '英文维基“扎莫林”（据K. V. 克里希纳·艾耶尔1938年之王表）')
R(KOZ, None, 'Mana Vikrama', '马纳·维克拉玛', 1124, '', ZAM, sp='circa', cert='disputed', lst=LZ, alt_en='Manikkan', alt_zh='马尼坎',
  x_en='1st Zamorin, the founder in the family tradition; a Punthurakkon Manavikrama, chief of Eranad, signs the Kollam inscription of 1102', x_zh='第1代扎莫林，家族传说之始祖；埃拉纳德首领蓬图拉孔·马纳维克拉玛署名于1102年奎隆铭文')
ZROWS = [(65, 'Rama Varma Kulashekhara', '拉玛·瓦尔马·库拉塞卡拉', 1339, 1347, 'Ibn Battuta at Calicut (1342–1347)', '伊本·白图泰在卡利卡特（1342—1347年）'),
         (73, 'Raja Raja Varma', '罗阇·罗阇·瓦尔马', 1402, 1410, 'invested by the Ming envoys (1408–1409, "Mana Piehchialaman")', '受明朝使者册封（1408—1409年，“马那必加剌满”）'),
         (78, '', '', 1442, 1450, 'the visits of Abdur Razzaq (1442) and Niccolò de\' Conti (1444)', '阿卜杜·拉扎克（1442年）与尼科洛·德·孔蒂（1444年）来访'),
         (81, 'Mana Vikrama the Great', '大马纳·维克拉玛', 1466, 1474, '', ''),
         (82, 'Mana Veda', '马纳·维达', 1474, 1482, '', ''),
         (84, 'Manavikraman Raja', '马纳维克拉曼·罗阇', 1495, 1500, 'received Vasco da Gama (1498)', '接见达·伽马（1498年）'),
         (85, '', '', 1500, 1513, 'occupations of Kochi (1503–1504)', '占领科契（1503—1504年）'), (86, '', '', 1513, 1522, 'treaty with the Portuguese (1513)', '与葡萄牙订约（1513年）'),
         (87, '', '', 1522, 1529, 'expulsion of the Portuguese from Calicut', '逐葡萄牙人出卡利卡特'), (88, '', '', 1529, 1531, '', ''), (89, '', '', 1531, 1540, '', ''),
         (90, '', '', 1540, 1548, 'treaty with the Portuguese (1540)', '与葡萄牙订约（1540年）'), (91, '', '', 1548, 1560, '', ''), (92, 'Vira Raya', '维拉·拉亚', 1560, 1562, '', ''),
         (93, 'Mana Vikrama', '马纳·维克拉玛', 1572, 1574, 'the list has no Zamorin for 1562–1572; Chaliyam retaken (1571)', '王表无1562—1572年之扎莫林；收复查利亚姆（1571年）'),
         (94, '', '', 1574, 1578, '', ''), (95, '', '', 1578, 1588, '', ''), (96, '', '', 1588, 1597, '', ''), (97, '', '', 1597, 1599, '', ''),
         (98, '', '', 1599, 1604, 'capture of Marakkar\'s stronghold (1600)', '攻取马拉卡尔之堡（1600年）'), (99, '', '', 1604, 1617, 'treaties with the Dutch (1604, 1608) and the English (1615)', '与荷兰（1604年、1608年）及英国（1615年）订约'),
         (100, 'Mana Vikrama', '马纳·维克拉玛', 1617, 1627, '', ''), (101, '', '', 1627, 1630, '', ''), (102, '', '', 1630, 1637, '', ''),
         (103, 'Mana Vikrama', '马纳·维克拉玛', 1637, 1648, '', ''), (104, 'Tiruvonam Tirunal', '蒂鲁沃南·蒂鲁纳尔', 1648, 1655, '', ''),
         (105, 'Mana Veda', '马纳·维达', 1655, 1658, 'author of the Krishnanattam', '《克里希纳舞剧》作者'), (106, 'Asvati Tirunal', '阿斯瓦蒂·蒂鲁纳尔', 1658, 1662, '', ''),
         (107, 'Puratam Tirunal', '普拉塔姆·蒂鲁纳尔', 1662, 1666, '', ''), (108, '', '', 1666, 1668, '', ''), (109, '', '', 1668, 1671, '', ''),
         (110, 'Uttrattati Tirunal', '乌特拉塔蒂·蒂鲁纳尔', 1671, 1684, 'cession of Chetwai to the Dutch', '割切图瓦伊予荷兰'), (111, 'Bharani Tirunal Mana Vikrama', '巴拉尼·蒂鲁纳尔·马纳·维克拉玛', 1684, 1705, '', ''),
         (112, 'Nileswaram Tirunal', '尼莱斯瓦拉姆·蒂鲁纳尔', 1705, 1711, 'adoptions from Nileshwaram (1706, 1707)', '自尼莱什瓦拉姆收养（1706年、1707年）'), (113, 'Vira Raya', '维拉·拉亚', 1711, 1729, 'the Dutch War (1715–1718)', '对荷之战（1715—1718年）'),
         (114, 'Mana Vikrama', '马纳·维克拉玛', 1729, 1741, 'the last of the first line', '第一世系之末代'),
         (115, '', '', 1741, 1746, 'of the Kizhakke Kovilakam; the first of the second line', '属东宫系；第二世系之首'), (116, '', '', 1746, 1758, 'of the Puthiya Kovilakam; the Dutch War (1753–1758)', '属新宫系；对荷之战（1753—1758年）'),
         (117, '', '', 1758, 1766, 'of the Kizhakke Kovilakam; burnt himself in his palace on Hyder Ali\'s approach (27 April 1766)', '属东宫系；海德尔·阿里逼近时自焚于宫中（1766年4月27日）')]
ALTZ = {84: ('Mankurussi', '曼库鲁西'), 103: ('Saktan Tampuran', '沙克坦·坦普兰')}
for n, en, zh, s, e, xe, xz in ZROWS:
    nm_en, nm_zh = (en, zh) if en else (f'{n}th Zamorin', f'第{n}代扎莫林')
    ae, az = ALTZ.get(n, ('', ''))
    xe2 = f'{n}th Zamorin' + (f'; {xe}' if xe else '') if en else xe
    xz2 = f'第{n}代扎莫林' + (f'；{xz}' if xz else '') if zh else xz
    R(KOZ, None, nm_en, nm_zh, s, e, ZAM, lst=LZ, cert='disputed' if s < 1498 else 'probable', x_en=xe2, x_zh=xz2, alt_en=ae, alt_zh=az)
if A3:
    R(KOZ, None, '118th Zamorin', '第118代扎莫林', 1768, 1774, ZAM, lst=LZ, cert='disputed',
      x_en='of the Puthiya Kovilakam (list: 1766–1788); the prince restored at Calicut in 1768 who retired to Travancore in 1774', x_zh='属新宫系（王表：1766—1788年）；1768年复位于卡利卡特、1774年退往特拉凡哥尔之王子')
# --- Venad and Travancore (enwiki "Venadu kingdom", table after Chackochan 1979 and Gurukkal and Varier 2018; "Umayamma Rani"; "Marthanda Varma")
LV = ('enwiki "Venadu kingdom" (Chackochan 1979; Gurukkal and Varier 2018)', '英文维基“韦纳德王国”（查科钱1979年；古鲁卡尔与瓦里尔2018年）')
for en, zh, s, e, xe, xz, role, sp in [
        ('Vira Kerala Varma', '维拉·喀拉拉·瓦尔马', 1124, 1145, 'reigning from 1117 (Chackochan; Gurukkal and Varier c. 1125); the row starts at the start of the polity; probably a son of Rama Kulasekhara (Cholapuram inscription, c. 1126)', '自1117年在位（查科钱；古鲁卡尔与瓦里尔作约1125年）；本行始于政权起始；或为拉玛·库拉塞卡拉之子（乔拉普拉姆铭文，约1126年）', 'monarch', 'circa'),
        ('Goda Kerala Varma', '科达·喀拉拉·瓦尔马', 1145, 1161, '', '', 'monarch', 'exact'),
        ('Vira Ravi Varma', '维拉·拉维·瓦尔马', 1161, 1167, 'Gurukkal and Varier: c. 1151–c. 1164', '古鲁卡尔与瓦里尔：约1151—约1164年', 'monarch', 'exact'),
        ('Vira Aditya Varma', '维拉·阿迭多·瓦尔马', 1167, 1179, 'perhaps a regent (Chackochan)', '或为摄政（查科钱）', 'regent', 'exact'),
        ('Vira Udaya Martanda Varma', '维拉·乌达亚·马尔坦达·瓦尔马', 1167, 1196, 'Gurukkal and Varier: 1175–1195', '古鲁卡尔与瓦里尔：1175—1195年', 'monarch', 'exact'),
        ('Vira Rama Varma', '维拉·拉玛·瓦尔马', 1196, 1209, 'also Manikantha Rama Varma or Sri Aditya Rama Varma', '又称摩尼甘塔·拉玛·瓦尔马或室利·阿迭多·拉玛·瓦尔马', 'monarch', 'exact'),
        ('Vira Rama Kerala Varma', '维拉·拉玛·喀拉拉·瓦尔马', 1209, 1236, 'Devadara Kerala Varma Kizhperur', '德瓦达拉·喀拉拉·瓦尔马·基兹佩鲁尔', 'monarch', 'exact'),
        ('Vira Ravi Kerala Varma', '维拉·拉维·喀拉拉·瓦尔马', 1236, 1251, '', '', 'monarch', 'exact'),
        ('Vira Padmanabha Martanda Varma', '维拉·帕德马纳巴·马尔坦达·瓦尔马', 1251, 1263, 'Gurukkal and Varier list Goda Martanda Varma for 1251–1299; no ruler is recorded for 1263–1299 by Chackochan', '古鲁卡尔与瓦里尔列科达·马尔坦达·瓦尔马于1251—1299年；查科钱未录1263—1299年之统治者', 'monarch', 'exact')]:
    R(VEN, None, en, zh, s, e, RAJ, role=role, sp=sp, cert='disputed', lst=LV, x_en=xe, x_zh=xz)
for en, zh, s, e, xe, xz, sp in [
        ('Ravi Varma Kulasekhara', '拉维·瓦尔马·库拉塞卡拉', 1299, 1314, 'Gurukkal and Varier c. 1299; Chackochan from 1296; campaigns in the Tamil country (1312–1316) and inscriptions at Kanchi (1314)', '古鲁卡尔与瓦里尔作约1299年；查科钱作1296年起；征战泰米尔地区（1312—1316年），甘吉有其铭文（1314年）', 'circa'),
        ('Vira Udaya Martanda Varma (Vira Pandya Deva)', '维拉·乌达亚·马尔坦达·瓦尔马（毗罗·潘地亚·德瓦）', 1314, 1336, 'a Pandya tributary; Gurukkal and Varier 1313–1345', '潘地亚纳贡者；古鲁卡尔与瓦里尔作1313—1345年', 'exact'),
        ('Vira Rama Udaya Martanda', '维拉·拉玛·乌达亚·马尔坦达', 1336, 1349, '', '', 'exact'),
        ('Ravi Ravi Varma', '拉维·拉维·瓦尔马', 1349, 1373, '', '', 'exact'),
        ('Aditya Varma Sarvanganatha', '阿迭多·瓦尔马·萨尔万加纳塔', 1373, 1383, 'uncertain (Chackochan); resisted the Madurai raids', '不确定（查科钱）；抵御马杜赖之侵掠', 'exact'),
        ('Chera Udaya Martanda Varma', '哲罗·乌达亚·马尔坦达·瓦尔马', 1383, 1436, 'Gurukkal and Varier 1383–1444', '古鲁卡尔与瓦里尔作1383—1444年', 'exact'),
        ('Vira Rama Martanda Varma', '维拉·拉玛·马尔坦达·瓦尔马', 1458, 1469, 'no ruler is listed for 1436–1458', '1436—1458年未列统治者', 'exact'),
        ('Chempaka Aditya Varma', '琼帕卡·阿迭多·瓦尔马', 1469, 1479, 'Vira Goda Aditya Varma', '维拉·科达·阿迭多·瓦尔马', 'exact'),
        ('Vira Kerala Rama Varma (Jayasimha)', '维拉·喀拉拉·拉玛·瓦尔马（贾亚辛哈）', 1479, 1506, '', '', 'exact'),
        ('Vira Udaya Martanda Varma', '维拉·乌达亚·马尔坦达·瓦尔马', 1506, 1537, 'Sankhara Vira Rama Martanda Varma (Chackochan); Gurukkal and Varier 1516–1535; acknowledged Vijayanagara', '商卡拉·维拉·拉玛·马尔坦达·瓦尔马（查科钱）；古鲁卡尔与瓦里尔作1516—1535年；承认毗奢耶那伽罗宗主', 'exact'),
        ('Vira Kerala Varma', '维拉·喀拉拉·瓦尔马', 1544, 1545, 'defeated by Rama Raya Vithala; the enwiki lists end in 1537 and no other king of 1537–1630 is named in the articles read', '为罗摩·拉亚·维塔拉所败；英文维基王表止于1537年，所读条目未载1537—1630年其他国王之名', 'exact')]:
    R(VEN, None, en, zh, s, e, RAJ, sp=sp, cert='disputed', lst=LV, x_en=xe, x_zh=xz)
LU = ('enwiki "Umayamma Rani"', '英文维基“乌马雅玛王后”')
R(VEN, None, 'Aditya Varma', '阿迭多·瓦尔马', 1674, 1677, RAJ, sp='floruit', cert='disputed', lst=LU, x_en='adopted into the Trippappur house from the Vallarapalli branch of Cochin (1630); king in 1674; died 1677', x_zh='1630年自科钦瓦拉拉帕利支收养入特里帕普尔家族；1674年在位；1677年卒')
R(VEN, None, 'Umayamma', '乌马雅玛', 1677, 1684, 'title.queen_regent', role='regent', lst=LU, x_en='Aswathi Thirunal, junior queen of Attingal, regent for her nephew Ravi Varma', x_zh='阿斯瓦蒂·蒂鲁纳尔，阿廷加尔幼王后，为其甥拉维·瓦尔马摄政')
R(VEN, None, 'Ravi Varma', '拉维·瓦尔马', 1684, 1718, RAJ, lst=LU, x_en='king of Trippappur; adoptions from the Kolathunadu house (1684, 1688)', x_zh='特里帕普尔国王；自科拉图纳杜家族收养（1684年、1688年）')
R(VEN, None, 'Rama Varma', '拉玛·瓦尔马', 1721, 1729, RAJ, cert='disputed', alt_en='Ravi Varma', alt_zh='拉维·瓦尔马', lst=('enwiki "Venadu kingdom", "Marthanda Varma"', '英文维基“韦纳德王国”“马尔坦达·瓦尔马”'),
  x_en='"Ravi Varma, who ruled from 1721 to 1729" (Venadu kingdom), "Raja Rama Varma died in 1729" (Marthanda Varma); treaties with the Company and the Madurai Nayaks; no king is named for 1718–1721', x_zh='“1721至1729年在位之拉维·瓦尔马”（韦纳德王国），“罗阇拉玛·瓦尔马卒于1729年”（马尔坦达·瓦尔马）；与公司及马杜赖纳亚克订约；1718—1721年未载国王之名')
R(VEN, 'R023650', 'Marthanda Varma', '马尔坦达·瓦尔马', 1729, 1758, MRJ, alt_en='Anizham Thirunal Marthanda Varma', alt_zh='阿尼赞·蒂鲁纳尔·马尔坦达·瓦尔马', lst=('enwiki "Marthanda Varma"', '英文维基“马尔坦达·瓦尔马”'),
  x_en='"the Maker of Travancore"; Colachel (1741)', x_zh='“特拉凡哥尔之缔造者”；科拉切尔之战（1741年）')
R(VEN, 'R023651', 'Dharma Raja', '达摩罗阇', 1758, 1795, MRJ, alt_en='Karthika Thirunal Rama Varma', alt_zh='卡尔提卡·蒂鲁纳尔·拉玛·瓦尔马', lst=('enwiki "Travancore"', '英文维基“特拉凡哥尔”'),
  x_en='reigned to 1798; the row ends at the end of the polity (1795, R7 a)', x_zh='在位至1798年；本行止于政权终止（1795年，R7 a）')
# --- Cochin (enwiki "Kingdom of Cochin", list of Maharajas)
LC = ('enwiki "Kingdom of Cochin"', '英文维基“科钦王国”')
if not A4:
    R(COC, None, 'Keyili', '可亦里', 1416, 1416, RAJ, sp='floruit', ep='floruit', cert='disputed', lst=LC, x_en='the king of Cochin to whom Zheng He brought the Ming seal and the Yongle Emperor\'s tablet (fifth voyage)', x_zh='郑和第五次下西洋时赐明朝印与永乐帝碑文之科钦国王')
R(COC, None, 'Unni Goda Varma', '乌尼·科达·瓦尔马', 1500, 1503, RAJ, cert='probable', lst=('enwiki "Kingdom of Cochin", "Zamorin"', '英文维基“科钦王国”“扎莫林”'),
  x_en='the "Trimumpara Raja" of the Portuguese chronicles; welcomed Cabral (24 December 1500); retired in 1503', x_zh='葡萄牙编年史之“特里蒙帕拉罗阇”；迎卡布拉尔（1500年12月24日）；1503年退位')
for en, zh, s, e, xe, xz in [
        ('Unniraman Koyikal II', '乌尼拉曼·科伊卡尔二世', 1503, 1537, 'crowned with Portuguese backing (1503)', '借葡萄牙支持加冕（1503年）'),
        ('Vira Kerala Varma I', '维拉·喀拉拉·瓦尔马一世', 1537, 1565, '', ''), ('Keshava Rama Varma', '克沙瓦·拉玛·瓦尔马', 1565, 1601, '', ''),
        ('Vira Kerala Varma II', '维拉·喀拉拉·瓦尔马二世', 1601, 1615, '', ''), ('Ravi Varma I', '拉维·瓦尔马一世', 1615, 1624, '', ''),
        ('Vira Kerala Varma III', '维拉·喀拉拉·瓦尔马三世', 1624, 1637, '', ''), ('Goda Varma I', '科达·瓦尔马一世', 1637, 1645, '', ''),
        ('Virarayira Varma', '维拉拉伊拉·瓦尔马', 1645, 1646, '', ''), ('Vira Kerala Varma IV', '维拉·喀拉拉·瓦尔马四世', 1646, 1650, '', ''),
        ('Rama Varma I', '拉玛·瓦尔马一世', 1650, 1656, '', '')]:
    R(COC, None, en, zh, s, e, RAJ, lst=LC, x_en=xe, x_zh=xz)
R(COC, None, 'Gangadharalakshmi', '甘加达拉拉克希米', 1656, 1658, RANI, role='regent', lst=LC, x_en='regency', x_zh='摄政')
for en, zh, s, e, xe, xz in [
        ('Rama Varma II', '拉玛·瓦尔马二世', 1658, 1662, '', ''), ('Goda Varma II', '科达·瓦尔马二世', 1662, 1663, 'deposed at the Dutch capture of Cochin', '荷兰攻取科钦时被废'),
        ('Vira Kerala Varma V', '维拉·喀拉拉·瓦尔马五世', 1663, 1687, 'of the elder branch, installed with Dutch backing', '长支，借荷兰支持即位'), ('Rama Varma III', '拉玛·瓦尔马三世', 1687, 1693, '', ''),
        ('Ravi Varma II', '拉维·瓦尔马二世', 1693, 1697, '', ''), ('Rama Varma IV', '拉玛·瓦尔马四世', 1697, 1701, '', ''), ('Rama Varma V', '拉玛·瓦尔马五世', 1701, 1721, '', ''),
        ('Ravi Varma III', '拉维·瓦尔马三世', 1721, 1731, '', ''), ('Rama Varma VI', '拉玛·瓦尔马六世', 1731, 1746, '', ''), ('Kerala Varma I', '喀拉拉·瓦尔马一世', 1746, 1749, '', ''),
        ('Rama Varma VII', '拉玛·瓦尔马七世', 1749, 1760, '', ''), ('Kerala Varma II', '喀拉拉·瓦尔马二世', 1760, 1775, '', ''), ('Rama Varma VIII', '拉玛·瓦尔马八世', 1775, 1790, '', ''),
        ('Rama Varma IX (Shaktan Thampuran)', '拉玛·瓦尔马九世（沙克坦·坦普兰）', 1790, 1791, 'reigned to 1805; the row ends at the end of the polity (1791, R7 a)', '在位至1805年；本行止于政权终止（1791年，R7 a）')]:
    R(COC, None, en, zh, s, e, RAJ, lst=LC, x_en=xe, x_zh=xz)
# --- Kolathunadu (enwiki "Kolathunadu": no list of kings; rows from the text)
LK = ('enwiki "Kolathunadu"', '英文维基“科拉图纳杜”')
R(KOL, None, 'Udaya Varma', '乌达亚·瓦尔马', 1446, 1475, KLR, sp='floruit', ep='floruit', cert='disputed', lst=LK, x_en='patron of Cherusseri, the author of the Krishnagatha; years of the court as usually given', x_zh='《克里希纳颂》作者切卢塞里之庇护者；宫廷年代依通常之说')
R(KOL, None, 'Kolathiri of da Gama\'s time', '达·伽马时之科拉蒂里', 1498, 1507, KLR, sp='floruit', ep='exact', cert='disputed', lst=('enwiki "Zamorin" (timeline)', '英文维基“扎莫林”（年表）'),
  x_en='unnamed; received da Gama (1498, 1502) and died before April 1507', x_zh='名不详；接见达·伽马（1498年、1502年），1507年4月以前卒')
R(KOL, None, 'Udaya Varma', '乌达亚·瓦尔马', 1617, 1617, KLR, sp='floruit', ep='floruit', cert='disputed', lst=LK, x_en='brought Brahmins from Gokarna to perform the Hiranyagarbha (1617)', x_zh='自戈卡尔纳引婆罗门行金胎礼（1617年）')
for en, zh, s, e, sp, ep, xe, xz in [
        ('Kunhi Homo (Udaya Varma)', '昆希·霍莫（乌达亚·瓦尔马）', 1727, 1746, 'floruit', 'exact', 'prince regent (Vadakkalankur); fought the Ali Raja and the Bednur invasion; died 1746', '摄政王子（北宫系）；抗阿里罗阇与比达努尔入侵；1746年卒'),
        ('Cunhi Raman', '昆希·拉曼', 1747, 1751, 'exact', 'exact', 'prince regent, dismissed in 1751 at the Company\'s urging', '摄政王子，1751年在公司促使下被免'),
        ('Ambu Tamban', '安布·坦班', 1751, 1756, 'exact', 'circa', 'prince regent appointed in 1751', '1751年受任之摄政王子'),
        ('Rama Varma', '拉玛·瓦尔马', 1756, 1760, 'exact', 'exact', 'prince regent', '摄政王子'),
        ('Unanamen Tamban', '乌纳纳门·坦班', 1760, 1761, 'exact', 'exact', 'prince regent, dismissed by the Kolathiri (1761)', '摄政王子，为科拉蒂里所免（1761年）')]:
    R(KOL, None, en, zh, s, e, 'title.regent', role='effective_ruler', sp=sp, ep=ep, cert='disputed', lst=LK, x_en=xe, x_zh=xz)
R(KOL, None, 'Prince of Chirakkal', '奇拉卡尔王子', 1764, 1766, 'title.regent', role='effective_ruler', cert='disputed', lst=LK, x_en='took over the administration (1764); fled to Tellicherry on Hyder Ali\'s invasion (1766)', x_zh='接管行政（1764年）；海德尔·阿里入侵时逃往泰利切里（1766年）')
# --- Arakkal (D5 b; enwiki "Arakkal kingdom", list of rulers)
if ARK:
    LA = ('enwiki "Arakkal kingdom"', '英文维基“阿拉卡尔王国”')
    for en, zh, s, e, t, xe, xz in [
            ('Muhammad Ali III', '穆罕默德·阿里三世', 1663, 1691, ALR, 'reigning from 1656; the row starts at the start of the polity', '自1656年在位；本行始于政权起始'),
            ('Ali II', '阿里二世', 1691, 1704, ALR, '', ''), ('Kunhi Amsa I', '昆希·阿姆萨一世', 1704, 1720, ALR, '', ''), ('Muhammad Ali IV', '穆罕默德·阿里四世', 1720, 1728, ALR, '', ''),
            ('Harrabichi Kadavube', '哈拉比奇·卡达武贝', 1728, 1732, BIB, '', ''), ('Junumabe I', '朱努马贝一世', 1732, 1745, BIB, '', ''),
            ('Kunhi Amsa II', '昆希·阿姆萨二世', 1745, 1777, ALR, 'admiral and governor of Kolattunad for Hyder Ali (1766); letter to the Ottomans (1777)', '为海德尔·阿里任海军统帅与科拉图纳杜总督（1766年）；致奥斯曼之信（1777年）'),
            ('Junumabe II', '朱努马贝二世', 1777, 1783, BIB, 'ruled to 1819; the row ends at the end of the polity (1783)', '统治至1819年；本行止于政权终止（1783年）')]:
        R(ARK, None, en, zh, s, e, t, sp='circa' if s == 1663 else 'exact', cert='disputed', lst=LA, x_en=xe, x_zh=xz)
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
ABS = 'gov.mon.absolute'
HIN, SUN = 'rel.hinduism', 'rel.sunni_islam'
MAL, TAM, SKT = 'lang.malayalam', 'lang.tamil', 'lang.sanskrit'
def basic(pid, seats, rels, langs, eths, gnote=('Hereditary kings (matrilineal succession)', '世袭国王（母系继承）')):
    s0, e0 = span_all(pid)
    att(pid, 'government_type', ABS, '', s0, e0, 'true', gnote[0], gnote[1])
    for kind, lst in (('capital', seats), ('religion', rels), ('language', langs), ('ethnic_group', eths)):
        for i, x in enumerate(lst):
            val, a, b, nen, nzh = x[:5]
            cert = x[5] if len(x) > 5 else 'probable'
            role = x[6] if len(x) > 6 else {'capital': 'seat', 'religion': 'official', 'language': 'official', 'ethnic_group': 'ruling'}[kind]
            att(pid, kind, val, role, a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
basic(KOZ, [('place.kozhikode', None, None, 'Calicut (the first seat was Nediyiruppu in Eranad)', '卡利卡特（最初驻地为埃拉纳德之内迪伊鲁普）')],
      [(HIN, None, None, 'Hindu kings; Muslim traders and the Shahbandar Koya at the port', '印度教诸王；港口之穆斯林商人与港务长科亚')],
      [(MAL, None, None, 'Malayalam (Old Malayalam in vatteluttu)', '马拉雅拉姆语（瓦泰卢图文字之古马拉雅拉姆语）'), (SKT, None, None, 'Sanskrit at court (the Revathi Pattathanam)', '宫廷用梵语（雷瓦蒂学者大会）')],
      [('eth.malayali', None, None, 'the Eradi (Samantan Nair) house', '埃拉迪（萨曼坦奈尔）家族')])
VEN_SEATS = [('place.kollam', None, 1601, 'Kollam (Quilon); residences at Trippappur and Thiruvithamcode', '奎隆；特里帕普尔与蒂鲁维坦科德之行宫', 'disputed'),
             ('place.padmanabhapuram', 1601, None, 'Padmanabhapuram near Thiruvithamcode, from 1601', '蒂鲁维坦科德附近之帕德马纳巴普拉姆，1601年起')]
basic(VEN, VEN_SEATS, [(HIN, None, None, 'Hindu kings; from 1750 servants of Padmanabha', '印度教诸王；1750年起为帕德马纳巴之仆')],
      [(MAL, None, None, 'Malayalam', '马拉雅拉姆语'), (TAM, None, None, 'Tamil in Nanjinad and the Tirunelveli lands', '南吉纳德与蒂鲁内尔维利诸地之泰米尔语')],
      [('eth.malayali', None, None, 'the Venad (Kulasekhara) house', '韦纳德（库拉塞卡拉）家族')])
s0, e0 = span_all(COC)
basic(COC, ([('place.mahodayapuram', None, 1405, 'Vanneri, then Kodungallur (Mahodayapuram)', '瓦内里，后为科东格鲁尔（摩诃陀耶补罗）', 'disputed')] if not A4 else [])
      + [('place.kochi', 1405 if not A4 else None, None, 'Kochi (Mattancherry palace from 1555; Thrissur and Tripunithura in the 18th century)', '科契（1555年起马坦切里宫；18世纪特里苏尔与特里普尼图拉）')],
      [(HIN, None, None, 'Hindu kings; Christian, Jewish and Muslim communities at Cochin', '印度教诸王；科钦之基督徒、犹太人与穆斯林社群')],
      [(MAL, None, None, 'Malayalam', '马拉雅拉姆语')], [('eth.malayali', None, None, 'the Perumpadappu (Kshatriya) house', '佩鲁姆帕达普（刹帝利）家族')])
basic(KOL, [('place.ezhimala', None, 1300, 'Ezhimala', '埃齐马拉', 'disputed'), ('place.valapattanam', 1300, None, 'Valapattanam (Baliapatam), later Chirakkal', '瓦拉帕塔南，后为奇拉卡尔')],
      [(HIN, None, None, 'Hindu kings (the Taliparamba temple)', '印度教诸王（塔利帕兰巴神庙）')], [(MAL, None, None, 'Malayalam', '马拉雅拉姆语')],
      [('eth.malayali', None, None, 'the Kolathiri house, of the Mushika line', '穆希卡世系之科拉蒂里家族')])
if ARK:
    basic(ARK, [('place.kannur', None, None, 'Cannanore (Arakkal palace)', '坎努尔（阿拉卡尔宫）')], [(SUN, None, None, 'Sunni (Shafi\'i) Muslim rulers', '逊尼派（沙斐仪派）穆斯林统治者')],
          [(MAL, None, None, 'Malayalam (Arabi Malayalam)', '马拉雅拉姆语（阿拉伯字马拉雅拉姆语）')], [('eth.mappila', None, None, 'the Mappila house of Arakkal', '阿拉卡尔之马皮拉家族')],
          gnote=('Hereditary Ali Rajas and Bibis (matrilineal succession)', '世袭阿里罗阇与比比（母系继承）'))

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
lk('E02143', KOZ, 'party', '')   # Battle of Diu (1509)
E(ev('Pandya capture of Kollam', '潘地亚攻取奎隆', 'evt.invasion', 1275, 1275, [(VEN, 'affected', '' if A2 else 'end'), (PAN2, 'party', '')],
     'Maravarman Kulasekhara Pandya, "the one who destroyed the Chera ruler and captured Kollam", brought Venad under Pandya control; the Venad kings\' records cease until Ravi Varma Kulasekhara.', '马拉瓦尔曼·库拉塞卡拉·潘地亚——“摧毁哲罗统治者、攻取奎隆者”——使韦纳德受潘地亚控制；韦纳德诸王之记录中断，至拉维·瓦尔马·库拉塞卡拉方复见。', certainty='disputed'))
E(ev('Ravi Varma Kulasekhara\'s campaigns in the Tamil country', '拉维·瓦尔马·库拉塞卡拉征战泰米尔地区', 'evt.war', 1312, 1316, [(VEN, 'party', ''), (PAN2, 'affected', '')],
     'Taking advantage of the Pandya civil war and the Khalji invasions, Ravi Varma Kulasekhara of Venad marched through the Tamil country, celebrated his victories at Madurai and left inscriptions at Srirangam, Kanchi (1314) and Poonamallee.', '韦纳德之拉维·瓦尔马·库拉塞卡拉乘潘地亚内战与卡尔吉入侵，进军泰米尔地区，于马杜赖庆功，并于斯里兰甘、甘吉（1314年）与布纳马利留下铭文。', certainty='disputed'))
E(ev('Calicut\'s conquest of Thirunavaya and Ponnani', '卡利卡特攻取蒂鲁纳瓦耶与波纳尼', 'evt.war', 1300, 1350, [(KOZ, 'party', 'phase')],
     'The Zamorin, helped by the Muslim fleet under the Koya of Calicut and the Brahmins of Thirumanasseri, who ceded Ponnani, stormed the sacred settlement of Thirunavaya from Valluvanad and its ally Perumpadappu (14th century; the date is not known more closely).', '扎莫林得卡利卡特科亚所率穆斯林船队及割让波纳尼之蒂鲁马纳塞里婆罗门之助，自瓦卢瓦纳德及其盟友佩鲁姆帕达普手中攻取圣地蒂鲁纳瓦耶（14世纪；确切年代不详）。', certainty='disputed'))
E(ev('Move of the Perumpadappu kings to Cochin', '佩鲁姆帕达普诸王迁科钦', 'evt.annexation', 1405, 1405, [(KOZ, 'party', 'phase'), (COC, 'affected', '')],
     'When the Zamorin took Thrikkanamathilakam near Thiruvanchikulam, the Perumpadappu king moved his seat from Mahodayapuram to Cochin (c. 1405), leaving the north of his kingdom to Calicut.', '扎莫林取蒂鲁瓦恩奇库拉姆附近之特里卡纳马蒂拉卡姆后，佩鲁姆帕达普国王自摩诃陀耶补罗迁驻科钦（约1405年），王国北部归卡利卡特。', certainty='disputed'))
E(ev('Venad\'s submission to Vijayanagara (1516)', '韦纳德臣服毗奢耶那伽罗（1516年）', 'evt.war', 1516, 1535, [(VEN, 'affected', 'phase'), (VIJ, 'party', '')],
     'After minor clashes with Vijayanagara forces on the banks of the Thamirabarani, Vira Udaya Marthanda Varma (1516–1535) acknowledged the supremacy of the Vijayanagara rulers.', '经与毗奢耶那伽罗军于塔米拉巴拉尼河畔之小规模冲突，维拉·乌达亚·马尔坦达·瓦尔马（1516—1535年）承认毗奢耶那伽罗诸王之宗主权。', certainty='disputed'))
E(ev('Adoption of Aditya Varma into the Trippappur house', '阿迭多·瓦尔马收养入特里帕普尔家族', 'evt.succession', 1630, 1630, [(VEN, 'party', 'phase')],
     'Aditya Varma was adopted from the Vallarapalli branch of the Cochin royal family into the Trippappur house (1630), offending the claims of the collateral branches of Venad and opening the disputes of the later 17th century.', '阿迭多·瓦尔马自科钦王室瓦拉拉帕利支收养入特里帕普尔家族（1630年），触犯韦纳德诸旁支之继承权，开启17世纪后期之纷争。', **EX))
E(ev('Ming investiture of the Zamorin', '明朝册封扎莫林', 'evt.treaty', 1408, 1409, [(KOZ, 'party', ''), (MING, 'party', '')],
     'On Zheng He\'s second voyage the Ming envoys invested the Zamorin ("Mana Piehchialaman") with Chinese titles and gifts and set up a memorial inscription at Calicut; Calicut sent tribute missions to Nanjing and Beijing (1407, 1421, 1423, 1433). Named by its content.', '郑和第二次下西洋时，明朝使者以中国封号与赐物册封扎莫林（“马那必加剌满”），并于卡利卡特立碑纪念；卡利卡特遣贡使赴南京与北京（1407、1421、1423、1433年）。依其内容命名。'))
E(ev('Ming seal for the king of Cochin', '明朝赐科钦国王印', 'evt.treaty', 1416, 1416, [(COC, 'party', ''), (MING, 'party', '')],
     'On the Yongle Emperor\'s orders Zheng He conferred a seal on Keyili of Cochin and set up a tablet naming a mountain of his kingdom the "Mountain which protects the country". Named by its content.', '郑和奉永乐帝之命赐科钦“可亦里”印，并立碑封其国中一山为“镇国之山”。依其内容命名。'))
E(ev('Vijayanagara conquest of Kerala (1443)', '毗奢耶那伽罗征服喀拉拉（1443年）', 'evt.invasion', 1443, 1443, [(VIJ, 'party', ''), (VEN, 'affected', ''), (KOZ, 'affected', '')],
     'Deva Raya II defeated the rulers of Venad and Calicut and exacted tribute; Abdur Razzaq found the Zamorin "in great awe of the Vijayanagar king" though not under his jurisdiction.', '德瓦·拉亚二世败韦纳德与卡利卡特之统治者并索取贡赋；阿卜杜·拉扎克见扎莫林虽不受其管辖，然“甚畏毗奢耶那伽罗之王”。', certainty='disputed'))
E(ev('Vasco da Gama at Calicut', '达·伽马至卡利卡特', 'evt.treaty', 1498, 1498, [(KOZ, 'party', 'phase'), (POR, 'party', '')],
     'Vasco da Gama, sent by Manuel I, landed near Calicut (May 1498); the Zamorin allowed trade but required customs to be paid like any trader, and the fleet left in August after visiting the Kolathiri at Cannanore (EB 1911). Named as a mission.', '曼努埃尔一世所遣之达·伽马于卡利卡特附近登陆（1498年5月）；扎莫林许其贸易，然令其如他商般纳关税，船队于8月访坎努尔之科拉蒂里后离去（《大英百科全书》1911年版）。作为使团命名。', src=EB2, start_month=5, **EX))
E(ev('Alliance of Cochin and Portugal (1500)', '科钦与葡萄牙结盟（1500年）', 'evt.treaty', 1500, 1501, [(COC, 'party', 'start' if A4 else ''), (POR, 'party', '')],
     'Unni Goda Varma received Cabral at Cochin (24 December 1500) and made a treaty of friendship allowing a Portuguese factory, directed against the Zamorin, his overlord (EB 1911: the Portuguese settled at Cochin in 1502).', '乌尼·科达·瓦尔马于科钦迎卡布拉尔（1500年12月24日），订友好条约许设葡萄牙商馆，矛头指向其宗主扎莫林（《大英百科全书》1911年版：葡萄牙人1502年定居科钦）。', src=EB2, **EX))
E(ev('Battle of Cochin (1504)', '科钦之战（1504年）', 'evt.battle', 1503, 1504, [(KOZ, 'party', ''), (COC, 'party', ''), (POR, 'party', '')],
     'The Zamorin\'s armies burnt Cochin (1503) and then, with tens of thousands of Nairs, besieged it for five months; Duarte Pacheco Pereira and the raja\'s men held the fords until the Zamorin withdrew (July 1504).', '扎莫林之军焚科钦（1503年），继以数万奈尔兵围攻五月；杜阿尔特·帕谢科·佩雷拉与罗阇之兵扼守渡口，至扎莫林撤兵（1504年7月）。', **EX))
E(ev('Siege of Cannanore (1507)', '坎努尔之围（1507年）', 'evt.siege', 1507, 1507, [(KOL, 'party', ''), (KOZ, 'party', ''), (POR, 'party', '')],
     'The new Kolathiri and the Zamorin besieged the Portuguese Fort St Angelo at Cannanore for four months until a Portuguese fleet broke the blockade (August 1507).', '新任科拉蒂里与扎莫林围攻坎努尔之葡萄牙圣安杰洛堡四月，至葡萄牙船队解围（1507年8月）。', **EX))
E(ev('Treaty of Calicut and Portugal (1513)', '卡利卡特与葡萄牙条约（1513年）', 'evt.treaty', 1513, 1513, [(KOZ, 'party', ''), (POR, 'party', '')],
     'After the failed Portuguese attack on Calicut (1510), Albuquerque made peace with the Zamorin, who allowed a fortified factory at Calicut (abandoned in 1525) (EB 1911).', '葡萄牙攻卡利卡特失败（1510年）后，阿尔布克尔克与扎莫林议和，扎莫林许于卡利卡特设筑垒商馆（1525年弃）（《大英百科全书》1911年版）。', src=EB2, **EX))
E(ev('Siege of Chaliyam', '查利亚姆之围', 'evt.siege', 1571, 1571, [(KOZ, 'party', 'phase'), (POR, 'affected', '')],
     'The Zamorin, with the fleet of Pattu Kunjali Marakkar, besieged the Portuguese fort at Chaliyam, which surrendered in September 1571 and was demolished.', '扎莫林率帕图·昆贾利·马拉卡尔之舰队围攻查利亚姆之葡萄牙堡，该堡于1571年9月投降并被拆毁。', **EX))
E(ev('Siege of Kottakkal (1600)', '科塔卡尔之围（1600年）', 'evt.siege', 1600, 1600, [(KOZ, 'party', ''), (POR, 'party', '')],
     'The Zamorin\'s Nairs and a Portuguese fleet under André Furtado took Fort Marakkar at Kottakkal; Kunjali Marakkar IV surrendered to the Zamorin and was executed at Goa.', '扎莫林之奈尔兵与安德烈·富尔塔多所率葡萄牙船队攻取科塔卡尔之马拉卡尔堡；昆贾利·马拉卡尔四世向扎莫林投降，于果阿被处决。', **EX))
E(ev('Treaty of Calicut and the Dutch Company (1604)', '卡利卡特与荷兰公司条约（1604年）', 'evt.treaty', 1604, 1604, [(KOZ, 'party', ''), (DUT, 'party', '')],
     'Admiral Steven van der Hagen concluded with the Zamorin, on 11 November 1604, the first treaty of the Dutch East India Company with an Indian ruler: an alliance to expel the Portuguese from Malabar, with trading rights at Calicut and Ponnani.', '海军上将史蒂文·范德哈亨于1604年11月11日与扎莫林缔结荷兰东印度公司与印度统治者之首个条约：结盟逐葡萄牙人出马拉巴尔，并予卡利卡特与波纳尼之贸易权。', start_month=11, start_day=11, **EX))
E(ev('Dutch capture of Cochin (1663)', '荷兰攻取科钦（1663年）', 'evt.siege', 1662, 1663, [(COC, 'affected', 'phase'), (DUT, 'party', ''), (KOZ, 'party', ''), (POR, 'affected', ''), (KOL, 'affected', 'phase')],
     'The Dutch, with the Zamorin, took Kodungallur (1662) and Cochin (January 1663) from the Portuguese, installed Vira Kerala Varma of the elder branch, and then took Cannanore (EB 1911: Portuguese domination ended with the capture of Cochin by the Dutch).', '荷兰人联合扎莫林自葡萄牙人手中取科东格鲁尔（1662年）与科钦（1663年1月），立长支之维拉·喀拉拉·瓦尔马，继取坎努尔（《大英百科全书》1911年版：荷兰攻取科钦，葡萄牙之支配告终）。', src=EB2, **EX))
E(ev('Attingal outbreak', '阿廷加尔事件', 'evt.revolt', 1721, 1721, [(VEN, 'affected', '')],
     'About 150 men of the English factory at Anjengo, going to an audience with the queen of Attingal, were killed by a local mob; Ravi (Rama) Varma afterwards made treaties with the Company and the Madurai Nayaks against the nobles.', '安金戈英国商馆约150人前往觐见阿廷加尔王后，为当地民众所杀；其后拉维（拉玛）·瓦尔马与公司及马杜赖纳亚克订约以制贵族。', **EX))
E(ev('Bednur invasion of Kolathunadu', '比达努尔入侵科拉图纳杜', 'evt.invasion', 1732, 1737, [(KOL, 'affected', ''), (KEL, 'party', ''), (ARK, 'party', '')],
     'At the invitation of the Ali Raja, a Kanarese army of the Keladi Nayaka under Gopalaji overran the forts of northern Kolathunadu (1732–1734); driven out with English help (1736), the prince regent made peace with Bednur, fixing the border on the Madday (1737).', '应阿里罗阇之邀，戈帕拉吉所率凯拉迪纳亚卡之卡纳拉军攻占科拉图纳杜北部诸堡（1732—1734年）；借英国之助逐之（1736年）后，摄政王子与比达努尔议和，定界于马达伊（1737年）。', certainty='disputed'))
E(ev('Battle of Colachel', '科拉切尔之战', 'evt.battle', 1741, 1741, [(VEN, 'party', ''), (DUT, 'affected', '')],
     'Marthanda Varma\'s army defeated the Dutch East India Company\'s force at Colachel in the Travancore–Dutch War (1739–1753), capturing Eustachius De Lannoy, who then modernised the Travancore army.', '特拉凡哥尔—荷兰战争（1739—1753年）中，马尔坦达·瓦尔马之军于科拉切尔败荷兰东印度公司之军，俘欧斯塔基乌斯·德兰诺伊，后者继而使特拉凡哥尔军队近代化。', start_month=8, **EX))
E(ev('Treaty of Mavelikkara', '《马维利卡拉条约》', 'evt.treaty', 1753, 1753, [(VEN, 'party', ''), (DUT, 'party', '')],
     'The Dutch Company made peace with Travancore, undertaking not to oppose its conquests or aid the princes it had deposed, in return for pepper supplies.', '荷兰公司与特拉凡哥尔议和，承诺不阻其征服、不助其所废诸王，以换取胡椒供应。', **EX))
E(ev('Battle of Purakkad', '普拉卡德之战', 'evt.battle', 1755, 1755, [(VEN, 'party', ''), (KOZ, 'affected', '')],
     'Travancore defeated the Zamorin of Calicut at Purakkad and became the dominant state in Kerala.', '特拉凡哥尔于普拉卡德败卡利卡特扎莫林，成为喀拉拉之主导国家。', **EX))
E(ev('Mysore invasion of Malabar (1766)', '迈索尔入侵马拉巴尔（1766年）', 'evt.invasion', 1766, 1766, [(MYS, 'party', ''), (KOZ, 'affected', 'end'), (KOL, 'affected', 'end'), (COC, 'affected', ''), (ARK, 'party', '')],
     'Hyder Ali, invited and guided by the Ali Raja of Cannanore, took the Kolathiri\'s palace at Chirakkal (February) and Calicut, where the Zamorin burnt himself in his palace (27 April); the raja of Cochin bought peace with a subsidy (Logan; EB 1911 dates the capture of Calicut to 1765).', '海德尔·阿里应坎努尔阿里罗阇之邀并由其引导，取奇拉卡尔之科拉蒂里宫（2月）及卡利卡特——扎莫林自焚于宫中（4月27日）；科钦罗阇纳贿求和（洛根；《大英百科全书》1911年版作1765年取卡利卡特）。', src=W + ';' + LOG, **EX))
if A3:
    E(ev('Restoration of the Zamorin (1768)', '扎莫林复位（1768年）', 'evt.restoration', 1768, 1768, [(KOZ, 'party', 'start'), (MYS, 'affected', '')],
         'After the Nayar risings led by the Eralppad Krishna Varma and Ravi Varma, Hyder Ali withdrew from Malabar and the Zamorin prince returned to Calicut, agreeing to pay a tribute (December 1768: the Malayali chiefs accepted Hyder\'s terms, Logan).', '经埃拉尔帕德克里希纳·瓦尔马与拉维·瓦尔马领导之奈尔人起事，海德尔·阿里撤出马拉巴尔，扎莫林王子返卡利卡特并许纳贡（1768年12月：马拉雅拉姆诸首领接受海德尔之条件，洛根）。', src=W + ';' + LOG, certainty='probable', **EX))
    E(ev('Mysore reconquest of Malabar (1774)', '迈索尔重征马拉巴尔（1774年）', 'evt.invasion', 1773, 1774, [(KOZ, 'affected', 'end'), (MYS, 'party', '')],
         'Mysore armies under Syed Sahib and Srinivasa Rao entered Malabar (December 1773) for the unpaid tribute; the chiefs yielded without a blow and the Zamorin, refused French protection, retired to Travancore (Logan).', '赛义德·萨希布与斯里尼瓦萨·拉奥所率迈索尔军因贡赋未缴进入马拉巴尔（1773年12月）；诸首领不战而降，扎莫林未获法国保护，退往特拉凡哥尔（洛根）。', src=W + ';' + LOG, **EX))
E(ev('Mysore tribute imposed on Cochin (1776)', '迈索尔强加科钦贡赋（1776年）', 'evt.invasion', 1776, 1776, [(COC, 'affected', 'phase'), (MYS, 'party', '')],
     'Sirdar Khan took Trichur (August 1776); the raja of Cochin acknowledged Hyder Ali\'s suzerainty, paying a nazar of four lakhs and an annual tribute of Rs. 1,20,000 (Logan; EB 1911).', '西尔达尔汗取特里丘尔（1776年8月）；科钦罗阇承认海德尔·阿里之宗主权，献礼四拉克并年纳贡十二万卢比（洛根；《大英百科全书》1911年版）。', src=EB2 + ';' + LOG, **EX))
if ARK:
    E(ev('British capture of Cannanore (1783)', '英国攻取坎努尔（1783年）', 'evt.siege', 1783, 1783, [(ARK, 'affected', 'end'), (UK, 'party', '')],
         'In the Second Anglo-Mysore War a Company force took Cannanore, and the reigning Bibi became tributary to the Company (EB 1911).', '第二次英迈战争中公司之军攻取坎努尔，在位比比成为公司之纳贡者（《大英百科全书》1911年版）。', src=EB2, **EX))
E(ev('Battle of the Nedumkotta', '内杜姆科塔之战', 'evt.battle', 1789, 1789, [(VEN, 'party', ''), (MYS, 'affected', '')],
     'Tipu Sultan attacked the Travancore lines (the Nedumkotta) from the north on 28 December 1789 and was repulsed; his attack on the Company\'s ally opened the Third Anglo-Mysore War.', '1789年12月28日提普苏丹自北攻特拉凡哥尔防线（内杜姆科塔）而被击退；其攻击公司之盟邦引发第三次英迈战争。', start_month=12, start_day=28, **EX))
E(ev('Cochin\'s treaty with the Company (1791)', '科钦与公司之条约（1791年）', 'evt.treaty', 1791, 1791, [(COC, 'party', 'end'), (UK, 'party', '')],
     'Tipu having ceded the sovereignty of Cochin, the raja made a treaty with the Company by which he became its vassal, paying a tribute of a lakh of rupees (EB 1911).', '提普既让出科钦主权，罗阇与公司订约，成为其藩属，年纳贡十万卢比（《大英百科全书》1911年版）。', src=EB2, **EX))
E(ev('Travancore\'s subsidiary treaty (1795)', '特拉凡哥尔之附属条约（1795年）', 'evt.treaty', 1795, 1795, [(VEN, 'party', 'end'), (UK, 'party', '')],
     'A treaty brought Travancore under a subsidiary alliance with the East India Company (R7 a: Travancore 1795); revised in 1805.', '一项条约使特拉凡哥尔与东印度公司结成附属同盟（R7 a：特拉凡哥尔1795年）；1805年修订。', **EX))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Other Malabar swaroopams and naduvazhis', '马拉巴尔其他王室与地方领主', 1124, 1766, 'filter', KOZ,
   'About 30–40 hereditary principalities of Kerala at once (Tanur, Valluvanad, Kottayam, Kadathanad, Kurumbranad, Nileshwaram, Thekkumkur, Vadakkumkur, Kayamkulam, Ambalappuzha, Pandalam, Poonjar, Edappally, Parappanad, Palakkad and others): F1 applies, and only Kozhikode, Cochin, Kolathunadu and Venad pass F3 by holding lesser chiefs (R3 a); most were vassals of the Zamorin or the Kolathiri and were absorbed by Travancore (1730s–1750s) or Mysore (1766) (S151 C154; S169)',
   '喀拉拉同时并存之约三四十个世袭公国（塔努尔、瓦卢瓦纳德、科塔亚姆、卡达塔纳德、库鲁姆布拉纳德、尼莱什瓦拉姆、特库姆库尔、瓦达库姆库尔、卡亚姆库拉姆、安巴拉普扎、潘达拉姆、蓬贾尔、埃达帕利、帕拉帕纳德、帕拉卡德等）：适用F1，仅科泽科德、科钦、科拉图纳杜与韦纳德以统辖较小首领而通过F3（R3 a）；多数为扎莫林或科拉蒂里之藩属，为特拉凡哥尔（1730—1750年代）或迈索尔（1766年）所并（S151 C154；S169）')
if A5:
    XC('Arakkal kingdom (Ali Rajas of Cannanore)', '阿拉卡尔王国（坎努尔阿里罗阇）', 1545, 1819, 'filter', KOL,
       'The Muslim house of the Ali Rajas and Bibis of Cannanore with the southern Laccadive Islands, held as a jagir of the Kolathiri from the 16th century: from the 17th century it made its own wars and treaties (the palace and Fort St Angelo bought from the Dutch, the war with the Kolathunadu regent, the invitation to Bednur in 1732, the alliance with Hyder Ali in 1766), but it held Cannanore town and the islands without lesser chiefs, below the significance filter for the Malabar principalities (R3 a, F3); from 1766 its ruler served Mysore as admiral and governor, and from 1783 the Bibi was tributary to the Company (EB 1911) (S151 C153 test; S169 D5 a)',
       '坎努尔阿里罗阇与比比之穆斯林家族，兼领16世纪起为科拉蒂里采邑之南拉克代夫群岛：17世纪起自主战和（自荷兰购宫与圣安杰洛堡，与科拉图纳杜摄政之战，1732年邀比达努尔，1766年与海德尔·阿里结盟），然仅领坎努尔城与诸岛而无较小首领，未达马拉巴尔诸公国之显著性筛选（R3 a，F3）；1766年起其统治者为迈索尔任海军统帅与总督，1783年起比比向公司纳贡（《大英百科全书》1911年版）（S151 C153检验；S169 D5 a）', src=W + ';' + EBK)

# ------------------------------------------------------------------ 9. flags (§7c, strict): none recorded (see notes/scripts/s169_flag_check.py)

# ------------------------------------------------------------------ 10. administrations (W10)
AD = [('Travancore under British protection', '英国保护下之特拉凡哥尔', 'protectorate', 1795, 1947, UK, VEN, 'probable',
       'The nominal continuation of the Venad–Travancore kingdom (native polity P01390): the subsidiary treaties of 1795 and 1805, the princely state to Indian independence (S169).',
       '韦纳德—特拉凡哥尔王国之名义延续（本土政权P01390）：1795年与1805年之附属条约，至印度独立为土邦（S169）。'),
      ('Travancore State under the Dominion of India', '印度自治领下之特拉凡哥尔邦', 'protectorate', 1947, 1949, DOM, VEN, 'probable',
       'The princely state between its accession to the Dominion of India (1947, after its brief declaration of independence, X0439) and the merger into Travancore-Cochin (1 July 1949) (S169).', '加入印度自治领（1947年，曾短暂宣布独立，X0439）至并入特拉凡哥尔-科钦（1949年7月1日）间之土邦（S169）。'),
      ('Cochin under British protection', '英国保护下之科钦', 'protectorate', 1791, 1947, UK, COC, 'probable',
       'The Kingdom of Cochin\'s nominal continuation (native polity ' + COC + '): the treaties of 1791 and 17 October 1809, the princely state to Indian independence (EB 1911; S169).', '科钦王国之名义延续（本土政权' + COC + '）：1791年与1809年10月17日之条约，至印度独立为土邦（《大英百科全书》1911年版；S169）。'),
      ('Cochin State under the Dominion of India', '印度自治领下之科钦邦', 'protectorate', 1947, 1949, DOM, COC, 'probable',
       'The princely state, the first to accede to the Dominion of India (1947), until the merger into Travancore-Cochin (1 July 1949) (S169).', '首个加入印度自治领之土邦（1947年），至并入特拉凡哥尔-科钦（1949年7月1日）（S169）。'),
      ('Malabar Province (Bombay Presidency)', '马拉巴尔省（孟买管区）', 'colony', 1792, 1800, UK, '', 'probable',
       'The Malabar lands ceded by Tipu Sultan at the Treaty of Seringapatam (1792), including the former Kozhikode and Kolathunadu, governed by the Company\'s Bombay government with the Zamorin and the Malabar rajas as revenue lessees until the transfer to the Madras Presidency (1 July 1800) (S169).',
       '提普苏丹依《塞林伽巴丹条约》（1792年）割让之马拉巴尔诸地，包括原科泽科德与科拉图纳杜，由公司孟买政府治理，扎莫林与马拉巴尔诸罗阇为承租税收者，至移交马德拉斯管区（1800年7月1日）（S169）。')]
if ARK:
    AD.append(('Arakkal under British protection', '英国保护下之阿拉卡尔', 'protectorate', 1783, 1819, UK, ARK, 'disputed',
               'The Arakkal kingdom\'s nominal continuation (native polity ' + ARK + '): the Bibi tributary to the Company from 1783 and under the agreement of 1796, which left her Cannanore and the Laccadives without sovereignty, to the end of Bibi Junumabe II\'s rule (S169 D5 b).',
               '阿拉卡尔王国之名义延续（本土政权' + ARK + '）：1783年起比比向公司纳贡，依1796年协定保有坎努尔与拉克代夫而无主权，至比比朱努马贝二世统治结束（S169 D5 b）。'))
for name_en, name_zh, typ, s, e, adm, native, cert, note_en, note_zh in AD:
    kw = dict(native_polity_id=native) if native else {}
    d.add_administration(name_en=name_en, name_zh=name_zh, type=typ, start=s, end=e, admin_polity_ids=adm, present_day_codes='IND', certainty=cert,
                         source=EB2, note_en=note_en, note_zh=note_zh, **kw)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16): no polygons for the
# Kerala kingdoms (only "Early Cheras", -291–305); no rows.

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
