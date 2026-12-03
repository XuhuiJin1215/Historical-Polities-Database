"""S158 — S3-G04-B7a: the Deccan, 543–1327. PROPOSED 2026-11-15.
Report notes/sessions/2026-11-15-S158-G04-B7a.md. Template: changes/S157_G04_B6.py. South Asia Rules R1–R7 a (standards v1.49).

B7 was over the W1 size limit after re-phasing (about 47–51 phases); Xuhui chose the split (2026-11-15): B7a = the Deccan
(this script), B7b = the Tamil south and Odisha (both Pandyan states, the Chera Perumals, the Cholas, the Eastern Gangas and
the tests Ay, Mushika, Sambuvarayas).

Batch: the Chalukyas of Badami (P00240), the Eastern Chalukyas (P00268), the Rashtrakutas (P00314), the Western Chalukyas
(P00424), the Hoysalas (P00417), the Kalachuris of Kalyani (P00535), the Kakatiyas (P00540), the Seunas (P00546); add: the
Kampili kingdom (S151 C099). Records: the Deccan feudatories of C085 (i5_v3, with the Shilahara tests, D6) and the Alupas
(C086, i5_v3). Administrations (W10): none (the land passes to polities in the data).

Switches (recommendation first; see the report):
  D1 Eastern Chalukya start: 'a' c. 631 (Vishnuvardhana I a yuvaraja in Pulakeshin II's Kopparam plates of 631 and king in his
     own name after them, EI 31; "Nominal start: 624", the epoch of the regnal years) | 'b' 624 kept.
  D2 Vengi interregnum, 973–999: 'a' a gap, with continuity (Jata Choda Bhima of the Telugu-Choda house held Vengi; Danarnava's
     son Shaktivarman restored by Rajaraja I; 26 years, about one generation) | 'b' a new polity from 999 (criterion 5 read
     strictly: more than 25 years), linked by restoration_of | 'c' no gap (Bhima counted as a ruler of Vengi, the legacy reading).
  D3 Rashtrakuta end: 'a' 973 (Tailapa II overthrew Karka II; "Nominal end: 982", Indra IV's death) | 'b' 982 kept.
  D4 Hoysala start: 'a' c. 1192 (Ballala II takes the imperial titles after Soratur; R1 a; "Nominal start: c. 950") |
     'b' c. 1116 (Vishnuvardhana's victory at Talakad and his wars with the Chalukyas).
  D5 Seuna end: 'a' spans 1187–1308 and 1311–1313 (Ramachandra reinstated as a vassal who served Delhi's wars, 1308–1311, I5 V3:
     a dependency gap; Simhana III's revolt to the annexation of 1313; "Nominal end: 1317") | 'b' one span 1187–1317 (legacy).
  D6 Shilahara tests (C085): 'a' both recorded i5_v3 (independence under a single king and for under about 25 years:
     Aparajita of North Konkan c. 993–1010, Bhoja II of Kolhapur c. 1189–1212) | 'b' both added.
  D7 Kampili start: 'a' c. 1294 (enwiki: Singeya Nayaka III declared independence after Delhi's defeat of the Seunas; own wars
     with the Seunas and Hoysalas before 1311) | 'b' c. 1313 (after the Seuna annexation; the view that Kampili's independent
     history "must have commenced in AD 1312", Seshat).

Run from the repo root:  python changes/S158_G04_B7a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7')
SW = {k: os.environ.get(f'S158_{k}', 'a') for k in KEYS}
assert SW['D2'] in 'abc' and all(SW[k] in 'ab' for k in KEYS if k != 'D2'), SW
A1, A3, A4, A5, A6, A7 = (SW[k] == 'a' for k in ('D1', 'D3', 'D4', 'D5', 'D6', 'D7'))
D2 = SW['D2']
d = Data('.', session='S158')
DATE = '2026-11-15'
W = 'enwiki'
SA = 'reg.south_asia'
CHL, ECH, RAS, WCH, HOY, KAL, KAK, SEU = 'P00240', 'P00268', 'P00314', 'P00424', 'P00417', 'P00535', 'P00540', 'P00546'
LEGACY = [CHL, ECH, RAS, WCH, HOY, KAL, KAK, SEU]
PAL_, PUS, VKU, PRA, PAR, CHO, PAN2, DEL, MAD, KDB = 'P00163', 'P00231', 'P01681', 'P00305', 'P00415', 'P00342', 'P01371', 'P00562', 'P00636', 'P00178'
TAG = ('S3-G04-B7a (S158): ', 'S3-G04-B7a（S158）：')
EC_S = 631 if A1 else 624
HO_S = 1192 if A4 else 1116
RK_E = 973 if A3 else 982
KM_S = 1294 if A7 else 1313

# ------------------------------------------------------------------ sources
for args in [
        ('ei31_eastern_chalukya', 'Epigraphia Indica vol. 31, no. 20, "Three grants of Chalukya Jayasimha I" (read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_31/032585/195', DATE,
         'Read: the Kopparam plates of Pulakesin II (631, Hultzsch and Sewell) name Vishnuvardhana I as yuvaraja, and "some time after that date he proclaimed his independence"; his regnal years count from 624–25 (Saka 546), his 18th year being 641–42; Jayasimha I\'s years count from 641–42'),
        ('ei21_ei30_vengi', 'Epigraphia Indica vols. 21, 22 and 30 (notes on the Vengi interregnum and the Leiden plates; read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_30/032584/332', DATE,
         'Read: the Eastern Chalukya grants give the interregnum before Shaktivarman 27 years, about 972–73 to 999 (Shaktivarman\'s accession placed in 999 from Vimaladitya\'s first year, 1011); Danarnava was deposed in 972–73 and the Telugu-Choda chief Bhima (Jata-Choda) held the Eastern Chalukya dominions; Rajaraja I recovered Vengi from Bhima and installed his relative Shaktivarman, son of Danarnava, about 999 (EI 30); EI 22 adds that Taila II overthrew Kakkala (Karka II) in 973–74'),
        ('srikanta_sastri_hoysala', 'S. Srikanta Sastri, review of J. D. M. Derrett, The Hoysalas: A Medieval Indian Royal Family (1957) (srikanta-sastri.org; read through search extracts)', 'https://www.srikanta-sastri.org/review-of-jdm-derretts-the-hoysalas-a-medieval-indian-royal-family', DATE,
         'Read (extracts): Ballala II defeated the Yadava Bhillama at Soratur and assumed imperial titles for the first time in Hoysala history; he used the imperial titles from 1191–92 (Derrett dates Soratur to 1192)'),
        ('mirashi_cii6_silahara', 'V. V. Mirashi (ed.), Inscriptions of the Silaharas, Corpus Inscriptionum Indicarum vol. 6 (ASI, 1977), introduction (read at whatisindia.com)', 'https://whatisindia.com/inscriptions/silaharas/thesilaharasofnorthkonkan7.html', DATE,
         'Read (extracts): Aparajita of North Konkan, after Tailapa II overthrew the Rashtrakutas, did not submit, assumed high-sounding titles and omits the Chalukya suzerain in his grants of 993 and 997; he closed his reign c. 1010, after which the line acknowledged the Later Chalukyas; Bhoja II of Kolhapur, the last of the line, is given the imperial titles Rajadhiraja and Paramesvara in the Sabdarnavachandrika while using Mahamandalesvara in some grants; Simhana invaded, besieged Panhala and took him captive; the kingdom was annexed by 1212 (Simhana\'s Khidrapur inscription of 1213)'),
        ('seshat_kampili', 'Seshat Global History Databank, polity "Kampili Kingdom" (in_kampili_k), narrative and quoted sources (read through a search extract)', 'https://seshat-db.com/core/polity/96', DATE,
         'Read (extract): Mummadi Singeya Nayaka, a Hoysala (or Seuna) feudatory, is said to have declared independence around 1280; one quoted source holds that Kampili\'s history as an independent kingdom "must have commenced in AD 1312" and lasted to its destruction in 1327–28 under Mummadi Singa and Kampili Raya; gold coins are catalogued "Kingdom, c. 1280–1327"'),
        ('sahapedia_devagiri', 'Sahapedia, "The Fortress of Daulatabad" (read through a search extract)', 'https://www.sahapedia.org/the-fortress-of-daulatabad', DATE,
         'Read (extract): Simhana, Ramachandra\'s successor, stopped paying tribute; Malik Kafur occupied the citadel virtually unopposed; a last attempt at resistance by Harpaladeva and Raghava came to nought when Qutb al-Din Mubarak Shah led his army to Deogiri'),
        ('cliopatria', 'Cliopatria v0.21 (Seshat Global History Databank)', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE, '')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (places)
for pid_, lat, lon, q, why in [('place.badami', '15.92', '75.68', 'Q590751', 'Badami'), ('place.halebidu', '13.216', '75.991', 'Q1013556', 'Halebidu'),
                              ('place.kalyani', '17.873', '76.95', 'Q712521', 'Basavakalyan'), ('place.devagiri', '19.943', '75.213', 'Q88667786', 'Daulatabad Fort')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=q, source=W, reason=f'coordinates and QID from the English Wikipedia API ({why}; S158)')
d.set_term('places', 'place.manyakheta', lat='17.195', lon='77.162', source=W, reason='hand point at Malkhed (S158; the enwiki article has no coordinates; Wikidata not set)')
d.set_term('places', 'place.orugallu', lat='17.957', lon='79.613', source=W, reason='hand point at Warangal Fort (S158; the enwiki article has no coordinates; Wikidata not set)')
NEWPLACES = [('place.rajamahendravaram', 'Rājamahendravaram', '罗阇摩亨陀罗伐罗姆', 'Rajahmundry', '拉贾蒙德里', 'IND', '17.009', '81.778', 'Q1639492', 'Capital of the later Eastern Chalukyas (Rajaraja Narendra)', '后期东遮娄其之都（罗阇罗阇·那连陀罗）'),
             ('place.belur', 'Belūr', '贝鲁尔', 'Belur', '贝鲁尔', 'IND', '13.163', '75.857', 'Q760603', 'Early Hoysala capital (Velapura)', '曷萨拉早期之都（韦拉补罗）'),
             ('place.annigeri', 'Annigeri', '安尼盖里', 'Annigeri', '安尼盖里', 'IND', '15.43', '75.43', 'Q589122', 'Seat of the Western Chalukyas after the Kalachuris took Kalyani (1157)', '迦罗朱利取卡利亚尼后西遮娄其之驻地（1157年）'),
             ('place.achalapura', 'Acalapura', '阿遮罗补罗', 'Achalpur', '阿恰尔普尔', 'IND', '21.257', '77.509', 'Q490886', 'Probable early seat of Dantidurga (Elichpur in Berar)', '檀提杜伽早期可能之驻地（贝拉尔之埃利奇普尔）'),
             ('place.kummata', 'Kummaṭa', '库马塔', 'Kummatadurga (Kampli, Ballari)', '库马塔堡（巴拉里之坎普利）', 'IND', '15.37', '76.55', '', 'Fortified capital of the Kampili kingdom (hand point near Kampli; Wikidata not requested)', '坎皮利王国之要塞都城（手定坐标于坎普利附近；未请求维基数据）')]
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in NEWPLACES:
    if pid_ == 'place.belur' and A4:
        continue                                   # Belur is a Hoysala seat only before c. 1150 (used under D4 b)
    kw = dict(id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon)
    if qid:
        kw['wikidata'] = qid
    d.add_term('places', **kw)

# ------------------------------------------------------------------ 1. names and polity fields
for pid, en_, q in [(CHL, 'Chalukya dynasty', 'Q1395011'), (ECH, 'Eastern Chalukyas', 'Q3765117'), (RAS, 'Rashtrakuta Empire', 'Q856691'),
                    (WCH, 'Western Chalukya Empire', 'Q14624218'), (HOY, 'Hoysala Kingdom', 'Q466581'), (KAL, 'Kalachuris of Kalyani', 'Q5175'),
                    (KAK, 'Kakatiya dynasty', 'Q2086556'), (SEU, 'Seuna dynasty', 'Q5790')]:
    d.set_polity(pid, enwiki=en_, wikidata=q, present_day_codes='IND', source=W)
d.set_polity(CHL, qualifier_en='Badami', qualifier_zh='巴达米', founder_en='Pulakeśin I', founder_zh='补罗稽舍一世', source=W)
d.set_polity(ECH, founder_en='Kubja Viṣṇuvardhana', founder_zh='驼背毗湿奴跋弹那', source=W)
d.set_polity(RAS, name_zh='罗湿陀罗拘陀王朝', founder_en='Dantidurga', founder_zh='檀提杜伽', source=W)
d.set_polity(WCH, founder_en='Tailapa II', founder_zh='逮罗二世', source=W)
d.set_polity(HOY, founder_en='Vīra Ballāla II' if A4 else 'Viṣṇuvardhana', founder_zh='毗罗婆罗罗二世' if A4 else '毗湿奴跋弹那', source=W)
d.set_polity(KAL, name_en='Kalachuris of Kalyani', name_zh='卡利亚尼迦罗朱利王朝', founder_en='Bijjala II', founder_zh='毗阇罗二世', source=W)
d.set_polity(KAK, founder_en='Rudradeva', founder_zh='楼陀罗提婆', source=W)
d.set_polity(SEU, name_en='Seuna dynasty', founder_en='Bhillama V', founder_zh='毗罗摩五世', source=W)
for pid, en, zh, nen, nzh in [(CHL, 'Chalukyas of Badami', '巴达米遮娄其', 'The usual name of the first Chalukya line, after its capital Vātāpi', '以其都城伐陀毗命名之第一遮娄其世系通称'),
                              (ECH, 'Chalukyas of Vengi', '文耆遮娄其', 'Name after the kingdom\'s core and capital', '以其核心地区与都城命名'),
                              (WCH, 'Chalukyas of Kalyani', '卡利亚尼遮娄其', 'Name after the capital from Someśvara I', '以苏摩湿伐罗一世以来之都城命名'),
                              (KAL, 'Southern Kalachuris', '南迦罗朱利', 'Name distinguishing them from the Kalachuris of central India', '以别于中印度诸迦罗朱利'),
                              (SEU, 'Yadavas of Devagiri', '德瓦吉里雅达瓦', 'The dynasty\'s claimed descent and its capital', '王朝自称之世系与其都城')]:
    d.add_name(pid, 'alternative', en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans of the legacy polities
def sspan(pid, s, e, src, en, zh, cert='probable', sp='exact', ep='exact', no=1):
    d.set_span(pid, no, start=s, end=e, certainty=cert, start_precision=sp, end_precision=ep, source=src,
               note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True)
sspan(CHL, 543, 753, 'enwiki;ei21_ei30_vengi',
      'the Chalukya kingdom of Vātāpi (Badami), from Pulakeśin I, who fortified Vātāpi and performed the horse sacrifice (Badami cliff inscription, Śaka 465 = 543), through Pulakeśin II\'s victory over Harsha on the Narmada, the Pallava occupation of Vātāpi (642–655), during which his sons kept the north of the kingdom, and Vikramāditya I\'s restoration, to Kīrtivarman II, overthrown by the Rāṣṭrakūṭa Dantidurga (753). ' + TIER('A', 'first contemporary record the Badami cliff inscription of Pulakeśin I (543).', '最早同时代记载为补罗稽舍一世之巴达米崖铭（543年）。')[0],
      '以伐陀毗（巴达米）为都之遮娄其王国，自筑伐陀毗城并行马祭之补罗稽舍一世（巴达米崖铭，塞种纪元465年＝543年）起，经补罗稽舍二世于讷尔默达河败戒日王、帕拉瓦占据伐陀毗（642—655年，其间诸子保有王国北部）及毗迦罗摩阿迭多一世之复国，至为罗湿陀罗拘陀之檀提杜伽所推翻之吉帝跋摩二世（753年）止。' + TIER('A', '', '最早同时代记载为补罗稽舍一世之巴达米崖铭（543年）。')[1])
ECT = TIER('A', 'first contemporary record the Kopparam plates of Pulakeśin II (631), with Viṣṇuvardhana as yuvarāja, and his own Chipurupalli and Timmapuram plates.', '最早同时代记载为补罗稽舍二世之科帕拉姆铜版（631年，毗湿奴跋弹那为太子）及其自颁之奇普鲁帕利与蒂马普拉姆铜版。')
ECHB = ('ruled Vengi between the Krishna and the Godavari from Piṣṭapura and Vengi, through the Rāṣṭrakūṭa wars of the 8th and 9th centuries, Vijayāditya III\'s independence and campaigns, and the succession wars of 921–945',
        '据克里希纳河与戈达瓦里河间之文耆，先后以毕湿吒补罗与文耆为都，经八至九世纪与罗湿陀罗拘陀之战、毗阇耶阿迭多三世之独立与征伐，及921—945年之继承之争')
EC1 = (f'the Eastern Chalukya kingdom of Vengi, counted from c. {EC_S} ' + ('(S158 D1 a: Viṣṇuvardhana, Pulakeśin II\'s brother, appears as yuvarāja in the Kopparam plates of 631 and "some time after that date proclaimed his independence", EI 31; R1 a)' if A1 else '(S158 D1 b: the epoch of the dynasty\'s regnal years, 624–625)') + '. The house ' + ECHB[0] + '.',
       f'文耆之东遮娄其王国，自约{EC_S}年起计' + ('（S158 D1 a：补罗稽舍二世之弟毗湿奴跋弹那于631年科帕拉姆铜版中为太子，“其后某时宣布独立”，《印度碑铭集》第31卷；R1 a）' if A1 else '（S158 D1 b：该朝纪年之起点，624—625年）') + '。此王族' + ECHB[1] + '。')
EC_NOM = (' Nominal start: 624 (Viṣṇuvardhana\'s governorship of the conquered coast, from which his regnal years were counted).', '名义起始：624年（毗湿奴跋弹那受命统治所征服之沿海，其纪年自此起算）。') if A1 else ('', '')
EC_END = ('Ends when Kulottuṅga I, an Eastern Chalukya prince who had taken the Chola throne (1070), made his sons viceroys of Vengi after Vijayāditya VII (1075/1076).', '东遮娄其王子俱罗同伽一世取朱罗王位（1070年）后，于毗阇耶阿迭多七世之后以诸子为文耆副王（1075/1076年），本政权止。')
INTER = ('the Telugu-Coḍa chief Bhīma (Jaṭā Coḍa Bhīma) deposed Dānārṇava and held Vengi for the 27 years the grants count as an interregnum', '泰卢固朱罗首领毗摩（阇吒乔陀毗摩）废达那罗那婆，据文耆二十七年，诸铜版记为空位期')
if D2 == 'a':
    sspan(ECH, EC_S, 1075, 'enwiki;ei31_eastern_chalukya' if A1 else 'enwiki', EC1[0] + ' The span ends when ' + INTER[0] + ' (972–973, EI 21).' + EC_NOM[0] + ' ' + ECT[0],
          EC1[1] + '此跨度止于' + INTER[1] + '（972—973年，《印度碑铭集》第21卷）。' + EC_NOM[1] + ECT[1], sp='circa', ep='circa', cert='disputed')
    d.add_gap(ECH, last_year=973, resume_year=999, source='enwiki;ei21_ei30_vengi', reason_en='Jata Choda Bhima\'s rule of Vengi (S158 D2 a)', reason_zh='阇吒乔陀毗摩据文耆',
              note_en='After a gap (973–999: ' + INTER[0] + '), Rājarāja I Chola recovered Vengi from Bhīma and installed Śaktivarman I, son of Dānārṇava (c. 999, EI 30). The same house returns under the same title after about one generation (26 years in stored years; S158 D2 a reads criterion 5 as "about one generation", §3.3, with the other four criteria met and historiography counting one dynasty). Under Chola protection the kings married into the Chola house; Western Chalukya attempts on Vengi were repulsed. ' + EC_END[0],
              note_zh='经中断（973—999年：' + INTER[1] + '）后，朱罗之罗阇罗阇一世自毗摩手中收复文耆，立达那罗那婆之子奢底跋摩一世（约999年，《印度碑铭集》第30卷）。同一王族以同一称号于约一代之后复归（所存年份为26年；S158 D2 a以第5条为“约一代”，§3.3，其余四条均符合，史学视为同一王朝）。在朱罗保护下诸王与朱罗王室联姻；西遮娄其对文耆之图谋被击退。' + EC_END[1])
    d.set_span(ECH, 2, start_precision='circa', end_precision='circa', certainty='disputed', source='enwiki;ei21_ei30_vengi')
elif D2 == 'b':
    sspan(ECH, EC_S, 973, 'enwiki;ei31_eastern_chalukya' if A1 else 'enwiki', EC1[0] + ' Ends when ' + INTER[0] + ' (972–973, EI 21); the house restored by Rājarāja I Chola in 999 after more than 25 years is counted as a new polity (S158 D2 b, §3.3 criterion 5).' + EC_NOM[0] + ' ' + ECT[0],
          EC1[1] + '止于' + INTER[1] + '（972—973年，《印度碑铭集》第21卷）；朱罗之罗阇罗阇一世于999年所复之王族，中断逾二十五年，计为新政权（S158 D2 b，§3.3第5条）。' + EC_NOM[1] + ECT[1], sp='circa', ep='circa', cert='disputed')
else:
    sspan(ECH, EC_S, 1075, 'enwiki;ei31_eastern_chalukya' if A1 else 'enwiki', EC1[0] + ' The 27-year interregnum, when ' + INTER[0] + ', is not stored as a gap (S158 D2 c): Bhīma is listed as a ruler of Vengi, and Rājarāja I Chola installed Dānārṇava\'s son Śaktivarman I (c. 999). ' + EC_END[0] + EC_NOM[0] + ' ' + ECT[0],
          EC1[1] + '二十七年之空位期——' + INTER[1] + '——未记为中断（S158 D2 c）：毗摩列为文耆统治者，朱罗之罗阇罗阇一世立达那罗那婆之子奢底跋摩一世（约999年）。' + EC_END[1] + EC_NOM[1] + ECT[1], sp='circa', ep='circa', cert='disputed')
RKT = TIER('A', 'first contemporary record the Samangadh plates of Dantidurga (753).', '最早同时代记载为檀提杜伽之萨曼加德铜版（753年）。')
RKB = ('the Rāṣṭrakūṭa empire of the Deccan, from Dantidurga, a Chalukya feudatory who defeated Kīrtivarman II (753; Samangadh plates), through Krishna I\'s Kailāsa temple at Ellora, the northern campaigns of Dhruva and Govinda III, Amoghavarsha I\'s capital at Mānyakheṭa and Indra III\'s sack of Kannauj (916), to Krishna III\'s victory at Takkolam (949) and the sack of Mānyakheṭa by the Paramāra Sīyaka (972)',
       '德干之罗湿陀罗拘陀帝国，自击败吉帝跋摩二世之遮娄其藩臣檀提杜伽（753年；萨曼加德铜版）起，经黑天一世之埃洛拉凯拉萨神庙、陀鲁婆与瞿频陀三世之北征、阿摩伽跋沙一世都曼尼亚克塔及因陀罗三世劫掠曲女城（916年），至黑天三世之塔克科拉姆之胜（949年）与波罗摩罗之悉耶迦劫掠曼尼亚克塔（972年）')
if A3:
    sspan(RAS, 753, 973, 'enwiki;ei21_ei30_vengi', RKB[0] + '. Ends when the feudatory Tailapa II overthrew Karka II (973; EI 22: 973–974; S158 D3 a). Nominal end: 982 (Indra IV, a grandson of Krishna III crowned by the Western Ganga Mārasiṃha II, held no kingdom and died by sallekhana at Shravanabelagola). ' + RKT[0],
          RKB[1] + '。止于藩臣逮罗二世推翻迦尔迦二世（973年；《印度碑铭集》第22卷：973—974年；S158 D3 a）。名义终止：982年（黑天三世之孙因陀罗四世，由西恒伽之摩罗僧诃二世拥立，无国可治，于斯拉瓦纳贝拉戈拉绝食而终）。' + RKT[1])
else:
    sspan(RAS, 753, 982, 'enwiki', RKB[0] + ', and Indra IV\'s claim after Tailapa II overthrew Karka II (973) until his death at Shravanabelagola (982; S158 D3 b). ' + RKT[0],
          RKB[1] + '，及逮罗二世推翻迦尔迦二世（973年）后因陀罗四世之争位，至其卒于斯拉瓦纳贝拉戈拉（982年；S158 D3 b）。' + RKT[1])
sspan(WCH, 973, 1189, 'enwiki;ei21_ei30_vengi',
      'the Chalukya empire of Kalyāṇī, from Tailapa II, a Rāṣṭrakūṭa feudatory at Tardavadi who overthrew Karka II (973), through the wars with the Cholas over Vengi, Someśvara I\'s capital at Kalyāṇī (c. 1042) and Vikramāditya VI\'s long reign, to the loss of Kalyāṇī to the Kalachuri Bijjala II (1157), when the kings held the south of the kingdom from Annigeri and Banavasi, and Someśvara IV, driven out by the Seuna Bhillama V (1189). Nominal end: c. 1200 (Someśvara IV in exile at Banavasi). ' + TIER('A', 'first contemporary record the inscriptions of Tailapa II as a feudatory (957) and as king (973).', '最早同时代记载为逮罗二世为藩臣时（957年）及称王后（973年）之铭文。')[0],
      '卡利亚尼之遮娄其帝国，自推翻迦尔迦二世之塔尔达瓦迪罗湿陀罗拘陀藩臣逮罗二世（973年）起，经与朱罗争文耆之战、苏摩湿伐罗一世都卡利亚尼（约1042年）及毗迦罗摩阿迭多六世之长期统治，至卡利亚尼为迦罗朱利之毗阇罗二世所夺（1157年，诸王以安尼盖里与巴纳瓦西保有王国南部），及为塞乌纳之毗罗摩五世所逐之苏摩湿伐罗四世（1189年）止。名义终止：约1200年（苏摩湿伐罗四世流亡于巴纳瓦西）。' + TIER('A', '', '最早同时代记载为逮罗二世为藩臣时（957年）及称王后（973年）之铭文。')[1])
HOT = TIER('A', 'first contemporary record a record of Arekalla as a local chieftain (c. 950).', '最早同时代记载为阿利迦罗为地方首领之记载（约950年）。')
HOE = ('Ends with Vīra Ballāla IV, killed by the Madurai Sultanate (c. 1346), after Ballāla III\'s death at Kannanur (1343); Vijayanagara took over the land.', '止于为马杜赖苏丹国所杀之毗罗婆罗罗四世（约1346年），时婆罗罗三世已死于坎纳努尔（1343年）；其地归毗奢耶那伽罗。')
if A4:
    sspan(HOY, 1192, 1346, 'enwiki;srikanta_sastri_hoysala',
          'the Hoysala kingdom of Dvārasamudra (Halebidu), counted from c. 1192 (S158 D4 a, R1 a), when Vīra Ballāla II, after defeating the Seuna Bhillama V at Soratur, crowned himself emperor and used the imperial titles for the first time in Hoysala history (Srikanta Sastri: from 1191–92), through the Hoysala hegemony in the Kaveri country, the division between Narasiṃha III and Rāmanātha (1263–1295) and the Delhi invasions of 1311 and 1327. ' + HOE[0] + ' Nominal start: c. 950 (Arekalla, the first recorded chieftain; the house were feudatories of the Western Chalukyas, and in c. 1179 Ballāla II accepted nominal subordination to the Kalachuris). ' + HOT[0],
          '以多罗萨蒙德拉（哈勒比德）为都之曷萨拉王国，自约1192年起计（S158 D4 a，R1 a），时毗罗婆罗罗二世于索拉图尔败塞乌纳之毗罗摩五世后自立为帝，首次于曷萨拉史上称帝号（室利犍陀·夏斯特里：自1191—1192年），经曷萨拉于高韦里河流域之霸权、那罗僧诃三世与罗摩那陀之分治（1263—1295年）及德里1311年与1327年之入侵。' + HOE[1] + '名义起始：约950年（首位见于记载之首领阿利迦罗；此家族为西遮娄其藩臣，约1179年婆罗罗二世名义上臣服迦罗朱利）。' + HOT[1], sp='circa', ep='circa', cert='disputed')
else:
    sspan(HOY, 1116, 1346, 'enwiki',
          'the Hoysala kingdom, counted from c. 1116 (S158 D4 b), when Viṣṇuvardhana defeated the Cholas at Talakad and fought the Western Chalukyas in Nolambavadi "asserting his independence", through Ballāla II\'s imperial titles (c. 1192), the Hoysala hegemony in the Kaveri country, the division between Narasiṃha III and Rāmanātha (1263–1295) and the Delhi invasions of 1311 and 1327. ' + HOE[0] + ' Nominal start: c. 950 (Arekalla, the first recorded chieftain, as a Western Chalukya feudatory). ' + HOT[0],
          '曷萨拉王国，自约1116年起计（S158 D4 b），时毗湿奴跋弹那于塔拉卡德败朱罗，并于诺兰巴瓦迪与西遮娄其交战“以示独立”，经婆罗罗二世称帝号（约1192年）、曷萨拉于高韦里河流域之霸权、那罗僧诃三世与罗摩那陀之分治（1263—1295年）及德里1311年与1327年之入侵。' + HOE[1] + '名义起始：约950年（首位见于记载之首领阿利迦罗，为西遮娄其藩臣）。' + HOT[1], sp='circa', ep='circa', cert='disputed')
sspan(KAL, 1162, 1183, 'enwiki',
      'the Kalachuri kingdom of Kalyāṇī, from Bijjala II, a Chalukya mahāmaṇḍaleśvara of Karhad and Tardavadi who took Kalyāṇī (1157; the Chikkalagi record calls him chakravarti) and became suzerain there with the imperial titles (1162), through Sovideva and his brothers, to Āhavamalla and the recovery of Kalyāṇī by Someśvara IV (1183). The usual date 1162 is kept; the 1157 record is noted. Siṅghaṇa (1183–1184) held no kingdom and is not listed. ' + TIER('A', 'first contemporary record the inscription of 1163 recording Bijjala\'s mahādāna at Hampi.', '最早同时代记载为1163年记毗阇罗于亨比行大布施之铭文。')[0],
      '卡利亚尼之迦罗朱利王国，自卡尔哈德与塔尔达瓦迪之遮娄其大藩臣毗阇罗二世取卡利亚尼（1157年；奇卡拉吉铭文称之转轮王）并以帝号为其地宗主（1162年）起，经苏毗提婆及其诸弟，至阿诃婆摩罗及苏摩湿伐罗四世收复卡利亚尼（1183年）止。沿用通行之1162年，1157年之铭文附记。辛加那（1183—1184年）无国，不列。' + TIER('A', '', '最早同时代记载为1163年记毗阇罗于亨比行大布施之铭文。')[1], ep='circa')
sspan(KAK, 1163, 1323, 'enwiki',
      'the Kakatiya kingdom of Orugallu (Warangal), from Rudradeva, son of the Chalukya feudatory Prola II, who became sovereign in 1163 (Anumakonda inscription), through Gaṇapati\'s conquest of coastal Andhra and Rudrama Devi\'s reign, to Prataparudra, tributary to Delhi after the siege of 1309–1310 but keeping wars of his own, defeated by Ulugh Khan (1323). The tribute years 1310–1320 are not a gap: Prataparudra quelled his Nellore vassals and fought on his own account. ' + TIER('A', 'first contemporary record the Anumakonda (Thousand Pillar) inscription of Rudradeva (1163).', '最早同时代记载为楼陀罗提婆之阿努马孔达（千柱神庙）铭文（1163年）。')[0],
      '以奥鲁加路（瓦朗加尔）为都之卡卡提亚王国，自遮娄其藩臣钵罗罗二世之子、于1163年称君之楼陀罗提婆（阿努马孔达铭文）起，经伽那钵底征服安得拉沿海与楼陀罗摩提毗之统治，至钵罗多波楼陀罗——其于1309—1310年之围城后向德里纳贡而仍自有征战——为乌鲁格汗所败（1323年）止。1310—1320年纳贡期不计为中断：钵罗多波楼陀罗平定内洛尔藩臣并自行作战。' + TIER('A', '', '最早同时代记载为楼陀罗提婆之阿努马孔达（千柱神庙）铭文（1163年）。')[1])
SET = TIER('A', 'first contemporary record the inscriptions of Bhillama V as sovereign at Kalyāṇī and Devagiri (1187–1191).', '最早同时代记载为毗罗摩五世以君主身份于卡利亚尼与德瓦吉里之铭文（1187—1191年）。')
SEB = ('the Seuna (Yādava) kingdom of Devagiri, from Bhillama V, a Chalukya feudatory who took Kalyāṇī, declared himself sovereign and founded Devagiri (c. 1187), through Siṃhaṇa II\'s conquests of the Kolhapur Śilāhāras, Lāṭa and the Paramāra north and Rāmacandra\'s reign, tributary to Delhi after the raid of 1296',
       '德瓦吉里之塞乌纳（雅达瓦）王国，自取卡利亚尼、自称君主并建德瓦吉里之遮娄其藩臣毗罗摩五世（约1187年）起，经僧诃那二世征服戈尔哈布尔湿罗诃罗、罗吒与波罗摩罗之北境，及罗摩旃陀罗之统治——1296年之袭掠后向德里纳贡')
if A5:
    sspan(SEU, 1187, 1317, 'enwiki;sahapedia_devagiri', SEB[0] + '. The span ends when Malik Kafur took Devagiri and Rāmacandra, taken to Delhi, was reinstated as a vassal who served Delhi\'s campaigns against the Kakatiyas and Hoysalas (1308; S158 D5 a: I5 V3). ' + SET[0],
          SEB[1] + '。此跨度止于马利克·卡富尔取德瓦吉里，罗摩旃陀罗被押至德里后复位为藩属，为德里征讨卡卡提亚与曷萨拉效力（1308年；S158 D5 a：I5 V3）。' + SET[1], ep='circa')
    d.add_gap(SEU, last_year=1308, resume_year=1311, source='enwiki;sahapedia_devagiri', reason_en='Ramachandra a Delhi vassal (S158 D5 a)', reason_zh='罗摩旃陀罗为德里藩属',
              note_en='After a dependency gap (1308–1311: Rāmacandra, reinstated by Alauddin Khalji, ruled Devagiri as a vassal and served the Delhi armies against Warangal and Dvārasamudra; internal self-government kept), his son Siṃhaṇa III (Śaṅkaradeva) stopped the tribute (1311) until Malik Kafur killed him and annexed Devagiri (1313). Short span. Nominal end: 1317 (Harapāladeva, Rāmacandra\'s son-in-law, retook Devagiri after Alauddin\'s death and was executed by Qutb al-Din Mubarak Shah; not of the house by descent, §3.3 criterion 1).',
              note_zh='经依附中断（1308—1311年：罗摩旃陀罗经阿拉乌丁·卡尔吉复位，以藩属统治德瓦吉里，并随德里军征讨瓦朗加尔与多罗萨蒙德拉；内政自主保留）后，其子僧诃那三世（商羯罗提婆）停止纳贡（1311年），至马利克·卡富尔杀之并吞并德瓦吉里（1313年）止。短跨度。名义终止：1317年（罗摩旃陀罗之婿诃罗波罗提婆于阿拉乌丁死后复取德瓦吉里，为库特布丁·穆巴拉克沙所处死；非本王族直系后裔，§3.3第1条）。')
    d.set_span(SEU, 2, end=1313, start_precision='circa', end_precision='exact', certainty='probable', source='enwiki;sahapedia_devagiri')
else:
    sspan(SEU, 1187, 1317, 'enwiki;sahapedia_devagiri', SEB[0] + ', and his vassalage after Malik Kafur\'s conquest (1308), Siṃhaṇa III\'s revolt and death (1313) and Harapāladeva\'s rising, crushed by Qutb al-Din Mubarak Shah (1317; S158 D5 b: no gap stored). ' + SET[0],
          SEB[1] + '，及马利克·卡富尔征服（1308年）后之藩属地位、僧诃那三世之反抗与死（1313年）以及为库特布丁·穆巴拉克沙所平之诃罗波罗提婆起事（1317年；S158 D5 b：未记中断）。' + SET[1], ep='exact')

# ------------------------------------------------------------------ 3. adds (S151 screen and the B7a tests)
ADDS = {}
def ADD(key, en, zh, s, e, cc, src, wiki, qid, founder, nen, nzh, phases, qual=('', ''), tier='A', reason='added (S151 screen)', cert='disputed'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'qualifier_en': qual[0], 'qualifier_zh': qual[1], 'enwiki': wiki, 'wikidata': qid,
                               'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=[{'start': s, 'end': e, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': cert, 'source': src,
                               'note_en': TAG[0] + nen, 'note_zh': TAG[1] + nzh}],
                       phases=phases, ratings={}, source=src, reason_en='S3-G04-B7a (S158): ' + reason)
    ADDS[key] = pid
    return pid
def one(s, e, en, zh, nen, nzh):
    return [P(s, e, en, zh, 'The whole polity: ' + nen, '政权全期：' + nzh)]
KMN = ('Nominal start: c. 1280 (Mummaḍi Siṅgeya Nāyaka III as a feudatory governor of Kummaṭa; the date of his independence is disputed).', '名义起始：约1280年（穆马迪·辛盖耶·那耶伽三世以藩属身份任库马塔总督；其独立年份有争议）。')
KMP = ADD('KMP', 'Kampili kingdom', '坎皮利王国', KM_S, 1327, 'IND', 'enwiki;seshat_kampili', 'Kampili kingdom', 'Q1446192', ('Siṅgeya Nāyaka III', '辛盖耶·那耶伽三世'),
          f'the Kampili kingdom on the Tungabhadra with its forts at Kummaṭa and Hosadurga, counted from c. {KM_S} ' + ('(S158 D7 a: Siṅgeya Nāyaka III, a commander who had served the Hoysalas or the Seunas, declared independence after Delhi\'s defeat of the Seunas in the 1290s; enwiki, Stein)' if A7 else '(S158 D7 b: after the Seuna kingdom was annexed by Delhi; the view quoted by Seshat that Kampili\'s independent history "must have commenced in AD 1312")') + ', through Kampiladeva\'s wars with the Hoysalas and the Kakatiyas and his shelter of the rebel Bahāuddīn Gurshasp, to its conquest by Muhammad bin Tughlaq, with the jauhar of the royal women and the deaths of Kampiladeva and his son Kumāra Rāma (1327). ' + KMN[0] + ' ' + TIER('A', 'first contemporary record the Kannada inscriptions of Kampiladeva on Hemakuta hill at Hampi (1309 and 1326) and the gold coins of the kingdom.', '最早同时代记载为甘毗罗提婆于亨比赫马库塔山之坎纳达语铭文（1309年与1326年）及王国金币。')[0],
          f'通加巴德拉河畔以库马塔与霍萨杜尔加为要塞之坎皮利王国，自约{KM_S}年起计' + ('（S158 D7 a：曾事曷萨拉或塞乌纳之将领辛盖耶·那耶伽三世于1290年代德里败塞乌纳后宣布独立；英文维基，斯坦因）' if A7 else '（S158 D7 b：塞乌纳王国为德里吞并之后；塞沙特所引“其独立史必始于公元1312年”之说）') + '，经甘毗罗提婆与曷萨拉、卡卡提亚之战及其收容叛臣巴哈乌丁·古尔沙斯普，至为穆罕默德·宾·图格鲁克所征服——王室妇女行焚身殉节，甘毗罗提婆与其子鸠摩罗·罗摩战死（1327年）止。' + KMN[1] + TIER('A', '', '最早同时代记载为甘毗罗提婆于亨比赫马库塔山之坎纳达语铭文（1309年与1326年）及王国金币。')[1],
          one(KM_S, 1327, 'Kings of Kampili', '坎皮利诸王', 'Siṅgeya Nāyaka III\'s independence, Kampiladeva\'s wars with the Hoysalas and Kakatiyas, his shelter of Bahāuddīn Gurshasp, until Muhammad bin Tughlaq\'s conquest (1327).',
              '辛盖耶·那耶伽三世之独立，甘毗罗提婆与曷萨拉、卡卡提亚之战，其收容巴哈乌丁·古尔沙斯普，至穆罕默德·宾·图格鲁克之征服（1327年）止。'),
          reason='added (S151 C099)')
SNK = SKH = None
if not A6:
    SNK = ADD('SNK', 'Shilahara dynasty', '湿罗诃罗王朝', 993, 1010, 'IND', 'enwiki;mirashi_cii6_silahara', 'Shilahara dynasty', 'Q1748614', ('Aparājita', '阿波罗吉多'),
              'the Śilāhāra kingdom of North Konkan with its capital at Sthānaka (Thane), counted from c. 993 (S158 D6 b, R1 a), when Aparājita, after Tailapa II overthrew the Rāṣṭrakūṭas, refused to recognise the Later Chalukyas, allied with the Paramāras, took grandiloquent titles and omitted any suzerain in his grants of 993 and 997 (Mirashi, CII 6), to the end of his reign (c. 1010), after which his successors acknowledged the Chalukyas. Nominal start: c. 800 (Kapardin I, set over North Konkan as a Rāṣṭrakūṭa feudatory). ' + TIER('A', 'first contemporary record the Janjira plates of Aparājita (993).', '最早同时代记载为阿波罗吉多之詹吉拉铜版（993年）。')[0],
              '以斯塔那迦（塔那）为都之北孔坎湿罗诃罗王国，自约993年起计（S158 D6 b，R1 a），时逮罗二世推翻罗湿陀罗拘陀之后，阿波罗吉多拒认后期遮娄其，与波罗摩罗结盟，称宏大之号，993年与997年之赐地不书宗主（米拉希，《印度铭文集成》第6卷），至其在位之终（约1010年）止，其后继者承认遮娄其。名义起始：约800年（迦帕尔丁一世以罗湿陀罗拘陀藩臣身份受封北孔坎）。' + TIER('A', '', '最早同时代记载为阿波罗吉多之詹吉拉铜版（993年）。')[1],
              one(993, 1010, 'Reign of Aparājita', '阿波罗吉多时期', 'Aparājita\'s refusal of Chalukya suzerainty, his conquests and his alliance with the Paramāras, until the end of his reign (c. 1010).', '阿波罗吉多拒认遮娄其宗主，其征伐及与波罗摩罗之结盟，至其在位之终（约1010年）止。'),
              qual=('North Konkan', '北孔坎'), reason='added (S151 C085 test, S158 D6 b)')
    SKH = ADD('SKH', 'Shilahara dynasty', '湿罗诃罗王朝', 1189, 1212, 'IND', 'enwiki;mirashi_cii6_silahara', 'Bhoja II (Shilahara dynasty)', 'Q4901896', ('Bhoja II', '菩阇二世'),
              'the Śilāhāra kingdom of Kolhapur with its fort at Panhala, counted from c. 1189 (S158 D6 b, R1 a), when the fall of Someśvara IV left Bhoja II, whom the Śabdārṇavachandrikā calls Rājādhirāja and Parameśvara, without an overlord, to Siṃhaṇa II\'s conquest, the siege of Panhala and Bhoja\'s captivity (by 1212; Mirashi, CII 6). Nominal start: c. 940 (the branch founded as Rāṣṭrakūṭa feudatories; Vijayāditya assumed full sovereignty only after Bijjala\'s death). ' + TIER('A', 'first contemporary record the inscriptions of Bhoja II.', '最早同时代记载为菩阇二世之铭文。')[0],
              '以潘哈拉为要塞之戈尔哈布尔湿罗诃罗王国，自约1189年起计（S158 D6 b，R1 a），时苏摩湿伐罗四世覆亡，使《词海月》称为王中之王、至尊主之菩阇二世无所宗主，至僧诃那二世之征服、潘哈拉之围与菩阇被俘（至迟1212年；米拉希，《印度铭文集成》第6卷）止。名义起始：约940年（此支以罗湿陀罗拘陀藩臣身份立家；毗阇耶阿迭多于毗阇罗死后方得完全主权）。' + TIER('A', '', '最早同时代记载为菩阇二世之铭文。')[1],
              one(1189, 1212, 'Reign of Bhoja II', '菩阇二世时期', 'Bhoja II\'s imperial claims after the Chalukya collapse, until Siṃhaṇa II took Panhala (by 1212).', '遮娄其崩溃后菩阇二世之帝号，至僧诃那二世取潘哈拉（至迟1212年）止。'),
              qual=('Kolhapur', '戈尔哈布尔'), reason='added (S151 C085 test, S158 D6 b)')
ECR = None
if D2 == 'b':
    ECR = ADD('ECR', 'Eastern Chalukya dynasty', '东遮娄其王朝', 999, 1075, 'IND', 'enwiki;ei21_ei30_vengi', '', '', ('Śaktivarman I', '奢底跋摩一世'),
              'the Eastern Chalukya kingdom of Vengi restored by Rājarāja I Chola, who recovered Vengi from the Telugu-Coḍa Bhīma and installed Śaktivarman I, son of Dānārṇava (c. 999, EI 30), counted as a new polity because the interregnum of 27 years exceeds 25 (S158 D2 b, §3.3 criterion 5), through Vimalāditya and Rājarāja Narendra under Chola protection, to Vijayāditya VII. ' + EC_END[0] + ' ' + TIER('A', 'first contemporary record the plates of Vimalāditya (1011).', '最早同时代记载为毗摩罗阿迭多之铜版（1011年）。')[0],
              '朱罗之罗阇罗阇一世所复之文耆东遮娄其王国——其自泰卢固朱罗之毗摩手中收复文耆，立达那罗那婆之子奢底跋摩一世（约999年，《印度碑铭集》第30卷）——因二十七年之空位逾二十五年计为新政权（S158 D2 b，§3.3第5条），经朱罗保护下之毗摩罗阿迭多与罗阇罗阇·那连陀罗，至毗阇耶阿迭多七世止。' + EC_END[1] + TIER('A', '', '最早同时代记载为毗摩罗阿迭多之铜版（1011年）。')[1],
              one(999, 1075, 'Under Chola protection', '朱罗保护时期', 'Śaktivarman I\'s restoration by Rājarāja I, the Chola marriages, Rājarāja Narendra\'s capital at Rājamahendravaram and Nannaya\'s Telugu Mahābhārata, until Kulottuṅga I made his sons viceroys (1075/1076).',
                  '罗阇罗阇一世复立奢底跋摩一世，与朱罗之联姻，罗阇罗阇·那连陀罗都罗阇摩亨陀罗伐罗姆及南那耶之泰卢固语《摩诃婆罗多》，至俱罗同伽一世以诸子为副王（1075/1076年）止。'),
              qual=('Vengi, from 999', '文耆，999年起'), reason='S158 D2 b: restoration after more than 25 years (§3.3)')
    d.add_relation(ECR, ECH, 'restoration_of', start=999, certainty='disputed', source='enwiki;ei21_ei30_vengi',
                   note_en='The Eastern Chalukya house restored in Vengi by Rājarāja I Chola after the 27-year interregnum (S158 D2 b)', note_zh='朱罗之罗阇罗阇一世于二十七年空位后复立于文耆之东遮娄其王族（S158 D2 b）')
ADD_IDS = [v for v in ADDS.values() if v]
BATCH = LEGACY + ADD_IDS

# ------------------------------------------------------------------ 4. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = le('C', 'ordinary for the region.', '本地区一般水平。')
T_LE = le('C', 'standard technology of the time.', '当时通行技术。')
AGR = le('C', 'agrarian kingdom.', '农业王国。')
KG = le('C', 'hereditary kings with royal grants.', '有王家赐地之世袭国王。')
TEMPLE_T = g('B', 'Large stone temples in the Karnataka Dravida manner.', '卡纳塔克达罗毗荼式大型石构神庙。')
POPN = ('Population: estimate from an assumed density (order of magnitude; every credible value gives the same grade, D11).', '人口：按假定密度估计（数量级；一切可信数值所得等级相同，D11）。')
def J(a, y, nen, nzh, p):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + POPN[0], '面积：' + nzh + '（推算；数量级）。' + POPN[1])
def G(a, y, snap, p, ent='Cliopatria', extra=('', '')):
    return (a, y, 'gis', 'cliopatria', 'disputed', p, y, 'estimate', W, 'disputed', f'Area: {ent} polygon {snap}, {a} thousand km².{extra[0]} ' + POPN[0], f'面积：{ent} {snap}多边形，{a}千平方公里。{extra[1]}' + POPN[1])
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)

# --- Chalukyas of Badami (P00240)
SPEC[CHL] = [
    X3(543, 609, 'Pulakeśin I to Maṅgaleśa', '补罗稽舍一世至忙伽罗奢',
       'From Pulakeśin I\'s fortification of Vātāpi and his horse sacrifice (543): Kīrtivarman I\'s wars against the Kadambas, Nalas and Mauryas of Konkan, Maṅgaleśa\'s defeat of the Kalachuris and the Badami cave temples (cave 3 dated 578), until the war of succession won by Pulakeśin II (609).',
       '自补罗稽舍一世筑伐陀毗城并行马祭（543年）起：吉帝跋摩一世征讨卡丹巴、那罗与孔坎孔雀诸族，忙伽罗奢败迦罗朱利及巴达米石窟神庙（第三窟纪年578年），至补罗稽舍二世赢得继位之争（609年）止。',
       G(203.4, 580, '555–601 CE (Chalukya Dynasty)', 4.1),
       CC(AGR, g('B', 'Kīrtivarman I\'s conquests of the Kadambas, Nalas and Konkan Mauryas.', '吉帝跋摩一世征服卡丹巴、那罗与孔坎孔雀。'), g('B', 'Badami rock-cut cave temples, cave 3 dated 578.', '巴达米石窟神庙，第三窟纪年578年。'), T_LE, KG, ORD)),
    X3(609, 642, 'Reign of Pulakeśin II', '补罗稽舍二世时期',
       'From Pulakeśin II\'s victory over his uncle Maṅgaleśa (609): his defeat of Harsha on the Narmada, the conquest of Vengi entrusted to his brother Viṣṇuvardhana, the Aihole inscription of Ravikīrti (634) and Xuanzang\'s visit, until the Pallava capture of Vātāpi (642).',
       '自补罗稽舍二世胜其叔忙伽罗奢（609年）起：于讷尔默达河败戒日王，征服文耆并委其弟毗湿奴跋弹那，罗毗吉尔提之艾霍莱铭文（634年）及玄奘来访，至帕拉瓦攻取伐陀毗（642年）止。',
       G(749.8, 630, '626–632 CE (Chalukya Dynasty)', 15.0),
       CC(g('B', 'Western ports and the rich Deccan described by Xuanzang.', '西海岸港口及玄奘所述之富庶德干。'), g('A', 'Defeated Harsha on the Narmada and conquered Vengi.', '于讷尔默达河败戒日王并征服文耆。'),
          g('B', 'Ravikīrti\'s Aihole praśasti; temples at Aihole.', '罗毗吉尔提之艾霍莱颂铭；艾霍莱诸神庙。'), TEMPLE_T, g('B', 'Royal princes governing provinces such as Vengi.', '王子分治文耆等省。'), ORD)),
    X3(642, 655, 'Pallava occupation of Vātāpi', '帕拉瓦占据伐陀毗时期',
       'From Narasiṃhavarman I\'s capture of Vātāpi (642), when Pulakeśin II probably fell: the Pallavas held the capital while his sons Ādityavarman, Abhinavāditya and Candrāditya ruled the north and Vijayabhaṭṭārikā acted as regent, until Vikramāditya I\'s recovery of Vātāpi (655).',
       '自那罗僧诃跋摩一世攻取伐陀毗（642年，补罗稽舍二世或死于此役）起：帕拉瓦据都城，其子阿迭多跋摩、阿毗那婆阿迭多与旃陀罗阿迭多统治北部，毗阇耶婆吒利迦摄政，至毗迦罗摩阿迭多一世收复伐陀毗（655年）止。',
       J(380, 650, 'the northern and eastern Deccan held by Pulakeśin II\'s sons while the Pallavas held Vātāpi', '帕拉瓦据伐陀毗时补罗稽舍二世诸子所保之德干北部与东部', 7.6),
       CC(AGR, le('C', 'lost the capital to the Pallavas.', '都城为帕拉瓦所失。'), le('C', 'little recorded.', '记载甚少。'), T_LE, le('C', 'rival princes and a regency.', '诸王子争立与摄政。'), ORD)),
    X3(655, 753, 'From Vikramāditya I', '自毗迦罗摩阿迭多一世起',
       'From Vikramāditya I\'s recovery of Vātāpi (655): Vinayāditya\'s and Vijayāditya\'s long reigns and the temples of Pattadakal, Vikramāditya II\'s occupation of Kāñcī (c. 740) and the defeat of the Arabs in Lāṭa, until Dantidurga overthrew Kīrtivarman II (753).',
       '自毗迦罗摩阿迭多一世收复伐陀毗（655年）起：毗那耶阿迭多与毗阇耶阿迭多之长期统治及帕塔达卡尔诸神庙，毗迦罗摩阿迭多二世占领建志（约740年）及罗吒支系败阿拉伯人，至檀提杜伽推翻吉帝跋摩二世（753年）止。',
       J(560, 740, 'Karnataka, Maharashtra and the Lāṭa branch in south Gujarat (the Cliopatria 661–749 polygons of 804–810 thousand km² include Vengi)', '卡纳塔克、马哈拉施特拉及南古吉拉特之罗吒支系（Cliopatria 661—749年多边形80.4万至81万平方公里含文耆）', 11.2),
       CC(g('B', 'Agrarian Deccan with Konkan and Gujarat ports.', '德干农业及孔坎与古吉拉特港口。'), g('B', 'Vikramāditya II took Kāñcī; the Lāṭa branch repulsed the Arabs.', '毗迦罗摩阿迭多二世取建志；罗吒支系击退阿拉伯人。'),
          g('A', 'The Pattadakal temples, among them the Virūpākṣa (c. 740).', '帕塔达卡尔诸神庙，包括维鲁帕克沙神庙（约740年）。'), TEMPLE_T, g('B', 'Provinces and a strong central court at Vātāpi.', '诸省与伐陀毗之强大中央朝廷。'), ORD))]
# --- Eastern Chalukyas (P00268)
EC_P1 = X3(EC_S, 772, 'Viṣṇuvardhana I to Vijayāditya I', '毗湿奴跋弹那一世至毗阇耶阿迭多一世',
           f'From the kingdom of Viṣṇuvardhana I (c. {EC_S}): Jayasiṃha I\'s long reign and the first Telugu inscriptions, the short reigns and family feuds of the 7th and early 8th centuries, and Viṣṇuvardhana III\'s and Vijayāditya I\'s reigns, until the accession of Viṣṇuvardhana IV (772).',
           f'自毗湿奴跋弹那一世之王国（约{EC_S}年）起：阇耶僧诃一世之长期统治与最早之泰卢固语铭文，七至八世纪初之短暂在位与家族纷争，及毗湿奴跋弹那三世与毗阇耶阿迭多一世之统治，至毗湿奴跋弹那四世即位（772年）止。',
           J(62, 700, 'Vengi from Nellore to Visakhapatnam', '自内洛尔至维沙卡帕特南之文耆', 1.7),
           CC(g('B', 'The fertile Krishna–Godavari delta.', '肥沃之克里希纳—戈达瓦里三角洲。'), le('C', 'no campaigns of note recorded.', '无重要征战之记载。'), le('C', 'Jain caves at Ambapuram and early Telugu inscriptions.', '安巴普拉姆耆那教石窟与早期泰卢固语铭文。'), T_LE, KG, ORD))
EC_P2 = X3(772, 849, 'The Rāṣṭrakūṭa wars', '与罗湿陀罗拘陀之战',
           'From Viṣṇuvardhana IV\'s accession (772): his submission to Dhruva, Govinda III\'s intervention in the succession, Vijayāditya II\'s "108 battles" with the Rāṣṭrakūṭas and his 108 temples, and the defeat at Vingavalli by Amoghavarsha I, until the accession of Guṇaga Vijayāditya III (849).',
           '自毗湿奴跋弹那四世即位（772年）起：其臣服陀鲁婆，瞿频陀三世干预继位，毗阇耶阿迭多二世与罗湿陀罗拘陀之“百零八战”及其百零八神庙，及于文伽瓦利败于阿摩伽跋沙一世，至伽那伽·毗阇耶阿迭多三世即位（849年）止。',
           J(58, 800, 'Vengi between the Krishna and the Godavari', '克里希纳河与戈达瓦里河间之文耆', 1.6),
           CC(g('B', 'The delta\'s rice economy and coastal trade.', '三角洲稻作经济与沿海贸易。'), g('B', 'Vijayāditya II\'s long war with the Rāṣṭrakūṭas.', '毗阇耶阿迭多二世与罗湿陀罗拘陀之长期战争。'), g('B', 'Vijayāditya II credited with 108 Śiva temples.', '毗阇耶阿迭多二世相传建湿婆庙百零八座。'), T_LE, KG, ORD))
EC_P3 = X3(849, 973, 'From Vijayāditya III', '自毗阇耶阿迭多三世起',
           'From Guṇaga Vijayāditya III\'s accession (849): his independence after Amoghavarsha I\'s death and his campaigns, Bhīma I\'s victories over Krishna II and the Draksharama temple, the succession wars of 921–945, until Dānārṇava was deposed (973).',
           '自伽那伽·毗阇耶阿迭多三世即位（849年）起：阿摩伽跋沙一世死后之独立及其征伐，毗摩一世胜黑天二世与德拉克沙拉玛神庙，921—945年之继承战争，至达那罗那婆被废（973年）止。',
           J(80, 880, 'Vengi with Vijayāditya III\'s conquests from Kaliṅga to Nellore', '文耆及毗阇耶阿迭多三世自羯陵伽至内洛尔之征服', 2.2),
           CC(g('B', 'Komati merchant guilds of Penugonda.', '佩努贡达之科马蒂商会。'), g('B', 'Bhīma I defeated Krishna II at Niravadyapura and Peruvanguru.', '毗摩一世于尼罗瓦迪亚补罗与佩鲁万古鲁败黑天二世。'),
              g('B', 'Draksharama temple; Pāṇḍaraṅga\'s early Telugu verse.', '德拉克沙拉玛神庙；般陀罗伽之早期泰卢固诗。'), T_LE, g('B', 'Royal grants and eighteen offices (tīrthas).', '王家赐地与十八官职。'), ORD))
EC_P4 = X3(999, 1075, 'Under Chola protection', '朱罗保护时期',
           'From Śaktivarman I\'s installation by Rājarāja I (c. 999): the Chola marriages of Vimalāditya and Rājarāja Narendra, the capital at Rājamahendravaram and Nannaya\'s Telugu Mahābhārata, the wars over Vengi with the Western Chalukyas, until Kulottuṅga I made his sons viceroys (1075/1076).',
           '自罗阇罗阇一世立奢底跋摩一世（约999年）起：毗摩罗阿迭多与罗阇罗阇·那连陀罗之朱罗联姻，都罗阇摩亨陀罗伐罗姆及南那耶之泰卢固语《摩诃婆罗多》，与西遮娄其争文耆之战，至俱罗同伽一世以诸子为副王（1075/1076年）止。',
           J(68, 1040, 'Vengi under Chola protection', '朱罗保护下之文耆', 2.0),
           CC(g('B', 'Delta agriculture and ports trading overseas.', '三角洲农业与海外通商港口。'), le('C', 'defended by Chola armies against the Western Chalukyas.', '赖朱罗军抵御西遮娄其。'),
              g('B', 'Nannaya\'s Telugu Mahābhārata at Rājarāja Narendra\'s court.', '罗阇罗阇·那连陀罗宫廷中南那耶之泰卢固语《摩诃婆罗多》。'), T_LE, KG, ORD))
if D2 == 'a':
    SPEC[ECH] = [EC_P1, EC_P2, EC_P3, EC_P4]
elif D2 == 'b':
    SPEC[ECH] = [EC_P1, EC_P2, EC_P3]
else:
    SPEC[ECH] = [EC_P1, EC_P2, EC_P3,
                 X3(973, 999, 'Jaṭā Coḍa Bhīma\'s rule', '阇吒乔陀毗摩时期',
                    'Short of a gap (S158 D2 c): from the deposition of Dānārṇava (973), the Telugu-Coḍa Bhīma\'s rule of Vengi while Dānārṇava\'s sons were in exile, until Rājarāja I Chola recovered Vengi (999).',
                    '未记中断（S158 D2 c）：自达那罗那婆被废（973年）起，泰卢固朱罗之毗摩统治文耆，达那罗那婆诸子流亡，至朱罗之罗阇罗阇一世收复文耆（999年）止。',
                    J(55, 985, 'Vengi under Jaṭā Coḍa Bhīma', '阇吒乔陀毗摩治下之文耆', 1.5),
                    CC(AGR, le('C', 'expelled by Rājarāja I.', '为罗阇罗阇一世所逐。'), le('C', 'little recorded.', '记载甚少。'), T_LE, le('C', 'a usurper from a neighbouring house.', '邻近家族之篡位者。'), ORD)),
                 EC_P4]
# --- Rashtrakutas (P00314)
SPEC[RAS] = [
    X3(753, 780, 'Dantidurga to Govinda II', '檀提杜伽至瞿频陀二世',
       'From Dantidurga\'s victory over Kīrtivarman II (753): his campaigns against the Gurjaras, Kaliṅga and Kosala, Krishna I\'s conquest of Karnataka and Konkan and the rock-cut Kailāsa temple at Ellora, Govinda II\'s short reign, until Dhruva seized the throne (780).',
       '自檀提杜伽胜吉帝跋摩二世（753年）起：其征讨古尔贾拉、羯陵伽与憍萨罗，黑天一世征服卡纳塔克与孔坎及埃洛拉之凿岩凯拉萨神庙，瞿频陀二世之短暂统治，至陀鲁婆夺位（780年）止。',
       G(734.8, 765, '757–771 CE (Rashtrakuta Dynasty)', 14.7),
       CC(g('B', 'The Deccan plateau with Konkan ports.', '德干高原及孔坎港口。'), g('A', 'Overthrew the Chalukyas and conquered Karnataka and Konkan.', '推翻遮娄其，征服卡纳塔克与孔坎。'),
          g('A', 'The monolithic Kailāsa temple at Ellora under Krishna I.', '黑天一世时埃洛拉之整石凯拉萨神庙。'), g('B', 'Carved a whole temple out of living rock.', '自整块山岩凿出整座神庙。'), KG, ORD)),
    X3(780, 814, 'Dhruva and Govinda III', '陀鲁婆与瞿频陀三世',
       'From Dhruva\'s accession (780): his northern campaign against Vatsarāja and Dharmapāla, Govinda III\'s victories over Nāgabhaṭa II and Dharmapāla, his ruler of choice in Vengi and the tribute of the Tamil kings, until his death (814).',
       '自陀鲁婆即位（780年）起：其北征筏蹉罗阇与达摩波罗，瞿频陀三世胜那伽跋吒二世与达摩波罗，于文耆立其所择之君及泰米尔诸王纳贡，至其去世（814年）止。',
       G(910.5, 800, '793–805 CE (Rashtrakuta Dynasty)', 18.2, extra=(' The 788–792 (1,144) and 806–839 (1,064) polygons include campaign claims and the Gujarat branch, not counted (§7b).', '788—792年（114.4万）与806—839年（106.4万）多边形含征战所称之地与古吉拉特支系，不计（§7b）。')),
       CC(g('B', 'Tribute and plunder from the northern and Tamil kings.', '北方与泰米尔诸王之贡赋与掳掠。'), g('A', 'Campaigns to the Ganges and the Himalaya (Sanjan plates).', '远征恒河与喜马拉雅（桑詹铜版）。'), le('B', 'temples continued at Ellora.', '埃洛拉继续营建神庙。'), T_LE, g('B', 'Installed rulers in Vengi and Gujarat.', '于文耆与古吉拉特立君。'), ORD)),
    X3(814, 939, 'Amoghavarsha I to Amoghavarsha III', '阿摩伽跋沙一世至阿摩伽跋沙三世',
       'From Amoghavarsha I\'s accession (814): the capital at Mānyakheṭa, the Kavirājamārga and Jain learning, Arab accounts of a great empire, Krishna II\'s wars with the Eastern Chalukyas and Pratihāras, Indra III\'s sack of Kannauj (916), until Krishna III\'s accession (939).',
       '自阿摩伽跋沙一世即位（814年）起：都曼尼亚克塔，《诗王道》与耆那学术，阿拉伯人所记之大帝国，黑天二世与东遮娄其及普拉蒂哈拉之战，因陀罗三世劫掠曲女城（916年），至黑天三世即位（939年）止。',
       G(887.5, 855, '850–859 CE (Rashtrakuta Dynasty)', 17.8),
       CC(g('A', 'Sulaiman (851) counts it among the four great empires; Arab trade on the coast.', '苏莱曼（851年）列为世界四大帝国之一；沿海阿拉伯贸易。'), g('B', 'Indra III sacked Kannauj (916).', '因陀罗三世劫掠曲女城（916年）。'),
          g('A', 'Kavirājamārga, Jinasena\'s Ādipurāṇa and the Ellora Jain caves.', '《诗王道》、耆那犀那之《初往世书》与埃洛拉耆那石窟。'), T_LE, g('B', 'Imperial capital at Mānyakheṭa with feudatory provinces.', '曼尼亚克塔帝都与诸藩属省。'), g('B', 'Patronage of learning across faiths.', '护持各教派之学术。'))),
    X3(939, RK_E, 'Krishna III and the end' if A3 else 'Krishna III, the fall and Indra IV', '黑天三世与终结' if A3 else '黑天三世、覆亡与因陀罗四世',
       'From Krishna III\'s accession (939): his victory over the Cholas at Takkolam (949) and the conquest of Tondaimandalam, Ponna\'s Kannada poetry, the Paramāra sack of Mānyakheṭa (972), until Tailapa II overthrew Karka II (973)' + ('.' if A3 else ' and Indra IV\'s death at Shravanabelagola (982).'),
       '自黑天三世即位（939年）起：于塔克科拉姆败朱罗（949年）并征服通戴曼达拉姆，蓬纳之坎纳达语诗，波罗摩罗劫掠曼尼亚克塔（972年），至逮罗二世推翻迦尔迦二世（973年）' + ('止。' if A3 else '及因陀罗四世卒于斯拉瓦纳贝拉戈拉（982年）止。'),
       G(768.4, 960, '947–979 CE (Rashtrakuta Dynasty)', 15.4),
       CC(g('B', 'Deccan revenue and the plunder of the Tamil country.', '德干税入与泰米尔地区之掳掠。'), g('A', 'Defeated the Cholas at Takkolam (949); held Tondaimandalam.', '于塔克科拉姆败朱罗（949年）；据通戴曼达拉姆。'), g('B', 'Ponna and other Kannada poets at court.', '蓬纳等坎纳达诗人在朝。'), T_LE, le('C', 'feudatories rose after 967.', '967年后藩臣崛起。'), ORD))]
# --- Western Chalukyas (P00424)
SPEC[WCH] = [
    X3(973, 1042, 'Tailapa II to Jayasiṃha II', '逮罗二世至阇耶僧诃二世',
       'From Tailapa II\'s victory over Karka II (973): the subjugation of the Rāṣṭrakūṭa feudatories, the defeat and death of the Paramāra Muñja, Rajendra Chola\'s invasion to Donur (1007), Ranna\'s Gadāyuddha, and Jayasiṃha II\'s wars over Vengi, until the accession of Someśvara I (1042).',
       '自逮罗二世胜迦尔迦二世（973年）起：平定罗湿陀罗拘陀诸藩臣，败杀波罗摩罗之蒙阇，罗贞陀罗·朱罗进至多努尔（1007年），兰那之《杵战记》，及阇耶僧诃二世争文耆之战，至苏摩湿伐罗一世即位（1042年）止。',
       G(754.2, 1005, '1000–1009 CE (Western Chalukya Empire)', 15.1),
       CC(g('B', 'The Rāṣṭrakūṭa heartland and its revenue.', '罗湿陀罗拘陀故地及其税入。'), g('B', 'Defeated and killed the Paramāra Muñja; held off the Cholas.', '败杀波罗摩罗之蒙阇；抵御朱罗。'), g('B', 'Ranna\'s Gadāyuddha (982).', '兰那之《杵战记》（982年）。'), TEMPLE_T, KG, ORD)),
    X3(1042, 1076, 'Someśvara I and Someśvara II', '苏摩湿伐罗一世与二世',
       'From Someśvara I\'s accession (1042): the new capital at Kalyāṇī, the battles of Koppam (1054) and Kudalasangamam with the Cholas, the loss of Vengi at Vijayawada (1068), Someśvara I\'s death in the Tungabhadra, until Vikramāditya VI overthrew his brother Someśvara II (1076).',
       '自苏摩湿伐罗一世即位（1042年）起：新都卡利亚尼，与朱罗之科帕姆（1054年）与库达拉桑加姆之战，于维杰亚瓦达失文耆（1068年），苏摩湿伐罗一世殁于通加巴德拉河，至毗迦罗摩阿迭多六世推翻其兄苏摩湿伐罗二世（1076年）止。',
       G(602.4, 1060, '1040–1093 CE (Western Chalukya Empire)', 12.1),
       CC(g('B', 'Temple towns and merchant guilds (the Ayyavole Five Hundred).', '神庙市镇与商会（阿亚沃莱五百商会）。'), g('B', 'Long wars with the Cholas, won and lost.', '与朱罗之长期战争，互有胜负。'), g('B', 'Temples at Lakkundi and Kalyāṇī.', '拉昆迪与卡利亚尼诸神庙。'), TEMPLE_T, g('B', 'Imperial court at Kalyāṇī.', '卡利亚尼之帝国宫廷。'), g('B', 'Agrahāras and temple schools (ghaṭikās).', '婆罗门村与神庙学校。'))),
    X3(1076, 1126, 'Reign of Vikramāditya VI', '毗迦罗摩阿迭多六世时期',
       'From Vikramāditya VI\'s accession (1076): the Cālukya-Vikrama era, Bilhaṇa\'s Vikramāṅkadevacarita and Vijñāneśvara\'s Mitākṣarā at Kalyāṇī, campaigns from the Kaveri to the Narmada and against the Hoysalas, until his death (1126).',
       '自毗迦罗摩阿迭多六世即位（1076年）起：遮娄其—毗迦罗摩纪元，卡利亚尼之比尔哈纳《毗迦罗摩天王传》与毗吉涅湿伐罗《密多刹罗》，自高韦里河至讷尔默达河之征伐及对曷萨拉之战，至其去世（1126年）止。',
       G(639.3, 1096, '1094–1098 CE (Western Chalukya Empire)', 12.8),
       CC(g('B', 'Prosperous temple towns; a new era used in records.', '繁荣之神庙市镇；铭文行用新纪元。'), g('A', 'Fifty years of dominance from the Kaveri to the Narmada.', '五十年间称霸于高韦里河至讷尔默达河。'),
          g('A', 'Bilhaṇa\'s biography and the Mitākṣarā law code at court.', '宫廷中之比尔哈纳传记与《密多刹罗》法典。'), TEMPLE_T, g('B', 'Large feudatory network under the king.', '国王之下庞大之藩属网络。'), g('B', 'Mitākṣarā shaped inheritance law for centuries.', '《密多刹罗》塑造此后数百年之继承法。'))),
    X3(1126, 1189, 'Someśvara III to Someśvara IV', '苏摩湿伐罗三世至苏摩湿伐罗四世',
       'From Someśvara III\'s accession (1126): the loss of Vengi, Tailapa III\'s capture by the Kakatiya Prola II, the Kalachuri seizure of Kalyāṇī (1157) and the court at Annigeri and Banavasi, Someśvara IV\'s recovery of Kalyāṇī (1183), until Bhillama V drove him out (1189).',
       '自苏摩湿伐罗三世即位（1126年）起：失文耆，逮罗三世为卡卡提亚之钵罗罗二世所俘，迦罗朱利夺卡利亚尼（1157年）及安尼盖里与巴纳瓦西之朝廷，苏摩湿伐罗四世收复卡利亚尼（1183年），至毗罗摩五世逐之（1189年）止。',
       G(636.2, 1130, '1126–1138 CE (Western Chalukya Empire)', 12.7),
       CC(g('B', 'Temple economy continued under the feudatories.', '神庙经济于诸藩臣下延续。'), le('C', 'lost Kalyāṇī and Vengi; feudatories broke away.', '失卡利亚尼与文耆；藩臣离析。'), g('B', 'Someśvara III\'s Mānasollāsa encyclopedia.', '苏摩湿伐罗三世之百科全书《心之悦》。'), TEMPLE_T, le('C', 'king in exile at Banavasi for two decades.', '国王流亡巴纳瓦西二十年。'), ORD))]
# --- Hoysalas (P00417)
HOY_P = []
if not A4:
    HOY_P.append(X3(1116, 1192, 'Viṣṇuvardhana to Ballāla II', '毗湿奴跋弹那至婆罗罗二世',
                    'From Viṣṇuvardhana\'s victory at Talakad (1116): his wars with the Chalukyas, the Chennakeśava temple at Belur (1117) and the Hoysaleśvara temple at Halebidu, Narasiṃha I\'s reign, until Ballāla II took the imperial titles (c. 1192).',
                    '自毗湿奴跋弹那之塔拉卡德之胜（1116年）起：其与遮娄其之战，贝鲁尔之谦纳凯沙瓦神庙（1117年）与哈勒比德之曷萨拉自在天神庙，那罗僧诃一世之统治，至婆罗罗二世称帝号（约1192年）止。',
                    G(110.8, 1150, '1126–1187 CE (Hoysala Kingdom)', 2.2),
                    CC(g('B', 'Malnad and Gangavadi agriculture with tanks.', '马尔纳德与甘加瓦迪之陂塘农业。'), g('B', 'Defeated the Cholas at Talakad (1116).', '于塔拉卡德败朱罗（1116年）。'),
                       g('A', 'The Belur and Halebidu temples.', '贝鲁尔与哈勒比德诸神庙。'), g('B', 'Soapstone temples on stellate plans.', '星形平面之皂石神庙。'), KG, ORD)))
HOY_P += [
    X3(HO_S if A4 else 1192, 1220, 'Reign of Ballāla II as emperor', '婆罗罗二世称帝时期',
       'From Ballāla II\'s victory at Soratur and his imperial titles (c. 1192): the conquest of the Krishna–Tungabhadra country, its loss north of the Tungabhadra to Siṃhaṇa II (after 1212), and the restoration of the Chola king against the Pandyas (1217), until his death (1220).',
       '自婆罗罗二世之索拉图尔之胜及其帝号（约1192年）起：征服克里希纳—通加巴德拉之地，1212年后通加巴德拉以北失于僧诃那二世，及助朱罗王抗潘地亚复位（1217年），至其去世（1220年）止。',
       J(165, 1200, 'southern Karnataka to the Malaprabha and the Krishna (the Cliopatria 1188–1240 polygon has 111 thousand km²)', '南卡纳塔克至马拉普拉巴河与克里希纳河（Cliopatria 1188—1240年多边形为11.1万平方公里）', 3.6),
       CC(g('B', 'Tank-irrigated agriculture and temple towns.', '陂塘灌溉农业与神庙市镇。'), g('A', 'Won at Soratur; restored the Chola king against the Pandyas.', '索拉图尔之胜；助朱罗王抗潘地亚复位。'),
          g('A', 'Janna, Rudrabhaṭṭa and the Amṛteśvara and Kedāreśvara temples.', '詹那、楼陀罗跋吒及阿姆利特湿伐罗与凯达雷湿伐罗神庙。'), g('B', 'Soapstone temples on stellate plans.', '星形平面之皂石神庙。'), KG, ORD)),
    X3(1220, 1263, 'Hegemony in the Kaveri country', '高韦里河流域之霸权',
       'From Narasiṃha II\'s accession (1220): Hoysala armies in the Chola and Pandya wars, the provincial capital at Kannanur Kuppam near Srirangam, Someśvara\'s title "uncle" of the Pandyas and Cholas, until the division of the kingdom (1263).',
       '自那罗僧诃二世即位（1220年）起：曷萨拉军介入朱罗与潘地亚之战，斯里伦格姆附近坎纳努尔库帕姆之省都，苏摩湿伐罗称潘地亚与朱罗之“舅父”，至王国分治（1263年）止。',
       J(150, 1240, 'southern Karnataka with provinces in the Kaveri country (Kannanur)', '南卡纳塔克及高韦里河流域诸省（坎纳努尔）', 3.4),
       CC(g('B', 'Agriculture and trade into the Kaveri delta.', '农业及通往高韦里三角洲之贸易。'), g('B', 'Arbiter of the Chola–Pandya wars.', '朱罗—潘地亚战争之仲裁者。'), g('B', 'Temples and Kannada literature continued.', '神庙与坎纳达文学延续。'), TEMPLE_T, KG, ORD)),
    X3(1263, 1311, 'The divided kingdom', '分治之王国',
       'From the division on Someśvara\'s death (1263): Narasiṃha III at Dvārasamudra and Rāmanātha at Kannanur, the Chennakeśava temple at Somanathapura (1268), the Seuna invasions, until Ballāla III reunited the kingdom and Malik Kafur sacked Dvārasamudra (1311).',
       '自苏摩湿伐罗死后之分治（1263年）起：那罗僧诃三世据多罗萨蒙德拉，罗摩那陀据坎纳努尔，索马纳塔普拉之谦纳凯沙瓦神庙（1268年），塞乌纳之入侵，至婆罗罗三世重新统一王国、马利克·卡富尔劫掠多罗萨蒙德拉（1311年）止。',
       J(112, 1290, 'the two Hoysala realms of Dvārasamudra and Kannanur', '多罗萨蒙德拉与坎纳努尔两曷萨拉王国', 2.5),
       CC(g('B', 'Agrarian temple economy.', '农业神庙经济。'), le('C', 'repulsed the Seuna invasion of 1275–1276.', '击退1275—1276年塞乌纳入侵。'), g('A', 'The Somanathapura Chennakeśava temple (1268).', '索马纳塔普拉谦纳凯沙瓦神庙（1268年）。'), TEMPLE_T, le('C', 'the kingdom divided between two brothers.', '王国为兄弟二人分治。'), ORD)),
    X3(1311, 1346, 'Ballāla III and the end', '婆罗罗三世与终结',
       'From Malik Kafur\'s sack of Dvārasamudra (1311): tribute and a hostage son, the war with Kampili, the second sack (1327) and the court at Tiruvannamalai, Hosapattana on the Tungabhadra, Ballāla III\'s death at Kannanur (1343), until Ballāla IV\'s death (c. 1346).',
       '自马利克·卡富尔劫掠多罗萨蒙德拉（1311年）起：纳贡与人质王子，与坎皮利之战，第二次劫掠（1327年）及蒂鲁瓦纳马莱之朝廷，通加巴德拉河畔之霍萨帕塔纳，婆罗罗三世死于坎纳努尔（1343年），至婆罗罗四世之死（约1346年）止。',
       J(118, 1335, 'southern Karnataka and the north of Tamil Nadu (the Cliopatria 1333–1343 polygon has 111 thousand km²)', '南卡纳塔克与泰米尔纳德北部（Cliopatria 1333—1343年多边形为11.1万平方公里）', 2.4),
       CC(le('C', 'plundered twice by Delhi armies.', '两遭德里军劫掠。'), g('B', 'Fought the Madurai Sultanate until 1343.', '与马杜赖苏丹国作战至1343年。'), le('C', 'little new building.', '少有新建。'), T_LE, le('C', 'court moved to Tiruvannamalai.', '朝廷迁至蒂鲁瓦纳马莱。'), ORD))]
SPEC[HOY] = HOY_P
# --- Kalachuris of Kalyani (P00535)
SPEC[KAL] = [X3(1162, 1183, 'Kalachuri kings of Kalyāṇī', '卡利亚尼之迦罗朱利诸王',
                'The whole polity: Bijjala II\'s imperial titles at Kalyāṇī (1162), Basava and the Vīraśaiva vacana movement, Bijjala\'s assassination (1167/1168), Sovideva and his brothers, until Someśvara IV\'s recovery of Kalyāṇī (1183).',
                '政权全期：毗阇罗二世于卡利亚尼称帝号（1162年），巴萨瓦与韦拉湿婆派语录运动，毗阇罗遇刺（1167/1168年），苏毗提婆及其诸弟，至苏摩湿伐罗四世收复卡利亚尼（1183年）止。',
                J(130, 1170, 'the Kalyāṇī country between the Krishna and the Godavari (Karhad and Tardavadi)', '克里希纳河与戈达瓦里河间之卡利亚尼一带（卡尔哈德与塔尔达瓦迪）', 3.7),
                CC(AGR, g('B', 'Took and held the Chalukya capital for over twenty years.', '夺占遮娄其都城二十余年。'), g('B', 'Basava\'s vacana literature at Bijjala\'s court.', '毗阇罗宫廷中巴萨瓦之语录文学。'), T_LE, le('C', 'short reigns after an assassination.', '遇刺后诸王在位短暂。'), g('B', 'The vacana movement rejected caste distinctions.', '语录运动反对种姓区分。')))]
# --- Kakatiyas (P00540)
SPEC[KAK] = [
    X3(1163, 1199, 'Rudradeva and Mahādeva', '楼陀罗提婆与摩诃提婆',
       'From Rudradeva\'s sovereignty (1163): the Thousand Pillar temple at Anumakonda, his conquests in Telangana and the new capital at Orugallu, Mahādeva\'s death fighting the Seunas, until Gaṇapati\'s accession (1199).',
       '自楼陀罗提婆称君（1163年）起：阿努马孔达之千柱神庙，其于特伦甘纳之征服与新都奥鲁加路，摩诃提婆战死于对塞乌纳之役，至伽那钵底即位（1199年）止。',
       J(140, 1190, 'Telangana (the Cliopatria 1177–1187 polygon, 255 thousand km², already includes coastal Andhra)', '特伦甘纳（Cliopatria 1177—1187年多边形25.5万平方公里，已含安得拉沿海）', 3.5),
       CC(g('B', 'Tank irrigation opened the Telangana uplands.', '陂塘灌溉开发特伦甘纳高地。'), g('B', 'Conquests in Telangana; Mahādeva fell against the Seunas.', '征服特伦甘纳；摩诃提婆战死于塞乌纳之役。'), g('B', 'The Thousand Pillar temple (1163).', '千柱神庙（1163年）。'), g('B', 'Large irrigation tanks.', '大型灌溉陂塘。'), KG, ORD)),
    X3(1199, 1262, 'Reign of Gaṇapati', '伽那钵底时期',
       'From Gaṇapati\'s accession (1199): his release from the Seuna court, the conquest of the coastal Andhra kingdoms, the port of Motupalli and its abhaya charter to merchants, the Ramappa temple (1213), until Rudrama Devi\'s accession (1262).',
       '自伽那钵底即位（1199年）起：其自塞乌纳宫廷获释，征服安得拉沿海诸国，莫图帕利港及其护商诏令，拉玛帕神庙（1213年），至楼陀罗摩提毗即位（1262年）止。',
       G(254.9, 1240, '1188–1259 CE (Kakatiya Dynasty)', 6.4),
       CC(g('B', 'Motupalli port charter guaranteeing merchants\' safety.', '保障商人安全之莫图帕利港诏令。'), g('B', 'Conquered the coastal Andhra kingdoms.', '征服安得拉沿海诸国。'),
          g('A', 'The Ramappa temple (1213).', '拉玛帕神庙（1213年）。'), g('B', 'Tanks such as Pakhal and Ramappa lakes.', '帕卡尔湖与拉玛帕湖等陂塘。'), g('B', 'Nāyaka commanders holding land for service.', '以服役领地之那耶伽将领。'), ORD)),
    X3(1262, 1310, 'Rudrama Devi and Prataparudra', '楼陀罗摩提毗与钵罗多波楼陀罗',
       'From Rudrama Devi\'s accession (1262): the Pandya victory at Muttukur, the Kāyastha Ambadeva\'s revolt, Marco Polo\'s account of Motupalli, Prataparudra\'s repulse of the first Delhi army (1303), until Malik Kafur\'s siege of Warangal (1309–1310).',
       '自楼陀罗摩提毗即位（1262年）起：潘地亚之穆图库尔之胜，卡雅斯塔之安巴提婆起事，马可·波罗所记莫图帕利，钵罗多波楼陀罗击退德里第一次进军（1303年），至马利克·卡富尔围瓦朗加尔（1309—1310年）止。',
       G(297.6, 1290, '1260–1313 CE (Kakatiya Dynasty)', 7.4),
       CC(g('B', 'Diamond and textile trade through Motupalli (Marco Polo).', '经莫图帕利之钻石与纺织品贸易（马可·波罗）。'), g('B', 'Repulsed the Delhi army at Upparapalli (1303).', '于乌帕拉帕利击退德里军（1303年）。'), g('B', 'Temples and Telugu literature.', '神庙与泰卢固文学。'), g('B', 'Warangal Fort\'s stone and earth walls.', '瓦朗加尔堡之石墙与土墙。'), g('B', 'A queen regnant held the kingdom against revolts.', '女王平定叛乱保有王国。'), ORD)),
    X3(1310, 1323, 'Tribute to Delhi and the end', '向德里纳贡与终结',
       'From Prataparudra\'s submission after the siege of Warangal (1310): tribute to Delhi and service in the Ma\'bar campaign, his own wars with his Nellore vassals and Kampili, the second submission (1318), the refusal of tribute (1320), until Ulugh Khan took Warangal (1323).',
       '自钵罗多波楼陀罗于瓦朗加尔之围后臣服（1310年）起：向德里纳贡并随征马八儿，其与内洛尔藩臣及坎皮利之自主战争，第二次臣服（1318年），拒绝纳贡（1320年），至乌鲁格汗取瓦朗加尔（1323年）止。',
       G(297.6, 1315, '1314–1325 CE (Kakatiya Dynasty)', 7.1),
       CC(le('C', 'heavy tribute in elephants, horses and treasure.', '以象、马与财宝缴纳重贡。'), g('B', 'Held off Ulugh Khan\'s first siege (1321).', '抵御乌鲁格汗之第一次围城（1321年）。'), le('C', 'little new building.', '少有新建。'), T_LE, le('C', 'tributary court under pressure.', '受压之纳贡朝廷。'), ORD))]
# --- Seunas (P00546)
SEU_P = [
    X3(1187, 1210, 'Bhillama V and Jaitugi', '毗罗摩五世与阇伊图伽',
       'From Bhillama V\'s sovereignty and the founding of Devagiri (c. 1187): the defeat at Soratur by Ballāla II, Jaitugi\'s invasion of the Kakatiya kingdom (c. 1194), until Siṃhaṇa II\'s accession (c. 1210).',
       '自毗罗摩五世称君并建德瓦吉里（约1187年）起：于索拉图尔败于婆罗罗二世，阇伊图伽入侵卡卡提亚王国（约1194年），至僧诃那二世即位（约1210年）止。',
       J(260, 1200, 'Seuṇadeśa and the Kalyāṇī country', '塞乌纳地区与卡利亚尼一带', 6.5),
       CC(AGR, g('B', 'Took Kalyāṇī; forced the Kakatiyas to accept suzerainty.', '取卡利亚尼；迫卡卡提亚承认宗主。'), le('C', 'Devagiri founded.', '建德瓦吉里。'), T_LE, KG, ORD)),
    X3(1210, 1271, 'Siṃhaṇa II to Mahādeva', '僧诃那二世至摩诃提婆',
       'From Siṃhaṇa II\'s accession (c. 1210): the conquest of the Kolhapur Śilāhāras, Lāṭa and the Paramāra north, Śārṅgadeva\'s Saṅgīta Ratnākara and Changadeva\'s school of astronomy, Krishna\'s and Mahādeva\'s wars, until Rāmacandra seized the throne (1271).',
       '自僧诃那二世即位（约1210年）起：征服戈尔哈布尔湿罗诃罗、罗吒与波罗摩罗北境，夏尔伽提婆之《乐海》与昌加提婆之天文学校，黑天与摩诃提婆之战，至罗摩旃陀罗夺位（1271年）止。',
       G(446.9, 1245, '1236–1259 CE (Yadava Dynasty)', 11.2),
       CC(g('B', 'Devagiri a trading capital of the Deccan.', '德瓦吉里为德干贸易之都。'), g('B', 'Siṃhaṇa II\'s conquests from Kolhapur to Lāṭa and Malwa.', '僧诃那二世自戈尔哈布尔至罗吒与摩腊婆之征服。'),
          g('B', 'Śārṅgadeva\'s Saṅgīta Ratnākara.', '夏尔伽提婆之《乐海》。'), g('B', 'Changadeva\'s school for Bhāskara II\'s astronomy (1207).', '研习婆什迦罗二世天文学之昌加提婆学校（1207年）。'), KG, ORD)),
    X3(1271, 1308, 'Reign of Rāmacandra', '罗摩旃陀罗时期',
       'From Rāmacandra\'s accession (1271): Hemādri\'s administration and works, the Marathi Jñāneśvarī (1290) and the Mahānubhāvas, campaigns against the Paramāras and Hoysalas, Alauddin Khalji\'s raid on Devagiri (1296) and the unpaid tribute, until Malik Kafur took Devagiri (1308).',
       '自罗摩旃陀罗即位（1271年）起：赫马德里之治与著述，马拉地语《智慧天经注》（1290年）与摩诃努巴婆派，征讨波罗摩罗与曷萨拉，阿拉乌丁·卡尔吉袭掠德瓦吉里（1296年）及积欠之贡，至马利克·卡富尔取德瓦吉里（1308年）止。',
       G(484.1, 1290, '1260–1313 CE (Yadava Dynasty)', 12.1),
       CC(g('B', 'Wealth that drew Alauddin\'s raid (1296).', '引来阿拉乌丁袭掠之财富（1296年）。'), le('C', 'raided Malwa; ransomed Devagiri in 1296.', '袭掠摩腊婆；1296年赎回德瓦吉里。'),
          g('A', 'Jñāneśvara\'s Marathi Jñāneśvarī; Hemādri\'s Caturvargacintāmaṇi.', '智慧天之马拉地语《智慧天经注》；赫马德里之《四果宝珠》。'), T_LE, g('B', 'Hemādri\'s administration and the Hemāḍpantī temples.', '赫马德里之治与赫马德潘提式神庙。'), ORD))]
if A5:
    SEU_P.append(X3(1311, 1313, 'Siṃhaṇa III', '僧诃那三世时期',
                    'Short phase: the span after the dependency gap, from Siṃhaṇa III\'s refusal of the tribute (1311) until Malik Kafur killed him and annexed Devagiri (1313).',
                    '短阶段：依附中断后之跨度，自僧诃那三世拒绝纳贡（1311年）起，至马利克·卡富尔杀之并吞并德瓦吉里（1313年）止。',
                    J(150, 1312, 'Devagiri and Seuṇadeśa', '德瓦吉里与塞乌纳地区', 3.8),
                    CC(AGR, le('C', 'defeated and killed by Malik Kafur.', '为马利克·卡富尔所败杀。'), le('C', 'little recorded.', '记载甚少。'), T_LE, le('C', 'a two-year revolt.', '两年之反抗。'), ORD)))
else:
    SEU_P.append(X3(1308, 1317, 'Vassalage to Delhi and the end', '臣属德里与终结',
                    'Short phase: from Malik Kafur\'s conquest of Devagiri (1308), Rāmacandra\'s vassalage and service in Delhi\'s southern campaigns, Siṃhaṇa III\'s revolt and death (1313), until Harapāladeva\'s rising was crushed (1317).',
                    '短阶段：自马利克·卡富尔征服德瓦吉里（1308年）起，罗摩旃陀罗之藩属地位与随德里南征，僧诃那三世之反抗与死（1313年），至诃罗波罗提婆起事被平（1317年）止。',
                    J(300, 1310, 'the Seuna kingdom as a Delhi vassal', '为德里藩属之塞乌纳王国', 7.5),
                    CC(le('C', 'tribute to Delhi.', '向德里纳贡。'), le('C', 'served Delhi\'s campaigns; revolts crushed.', '随德里出征；反抗被平。'), le('C', 'little recorded.', '记载甚少。'), T_LE, le('C', 'a vassal court and a governor at Devagiri.', '藩属朝廷与德瓦吉里总督。'), ORD)))
SPEC[SEU] = SEU_P

# rephase the legacy polities
for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

# --- adds: measures and grades
ADDSPEC = {}
ADDSPEC[KMP] = [(J(20, 1320, 'the Tungabhadra country around Kummaṭa and Hosadurga (the Cliopatria 1285–1325 polygon has 5.4 thousand km²)', '库马塔与霍萨杜尔加周围之通加巴德拉一带（Cliopatria 1285—1325年多边形为5.4千平方公里）', 0.55),
                 CC(AGR, g('B', 'Fought the Hoysalas, Kakatiyas and three Delhi armies.', '与曷萨拉、卡卡提亚及三支德里军作战。'), le('C', 'a temple on Hemakuta hill at Hampi.', '亨比赫马库塔山之神庙。'), T_LE, KG, ORD))]
if SNK:
    ADDSPEC[SNK] = [(J(28, 1000, 'North Konkan (Thane, Mumbai and Raigad)', '北孔坎（塔那、孟买与赖加德）', 0.85),
                     CC(g('B', 'Konkan ports trading with the Arabs.', '与阿拉伯人通商之孔坎港口。'), le('C', 'conquests claimed in his grants.', '其赐地所称之征服。'), le('C', 'Śaiva grants.', '湿婆派赐地。'), T_LE, KG, ORD))]
    ADDSPEC[SKH] = [(J(22, 1200, 'Kolhapur, Satara and Belagavi with Panhala', '戈尔哈布尔、萨塔拉与贝拉加维及潘哈拉', 0.7),
                     CC(AGR, le('C', 'defeated at Khidrapur by Siṃhaṇa II.', '于基德拉布尔败于僧诃那二世。'), g('B', 'Kopeśvara temple at Khidrapur and Jain basadis.', '基德拉布尔之科佩湿伐罗神庙与耆那寺。'), T_LE, KG, ORD))]
if ECR:
    ADDSPEC[ECR] = [(EC_P4[1], EC_P4[2])]

def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
MEAS = {pid: [x[1] for x in SPEC[pid]] for pid in LEGACY}
RATE = {pid: [x[2] for x in SPEC[pid]] for pid in LEGACY}
for pid, lst in ADDSPEC.items():
    MEAS[pid] = [x[0] for x in lst]; RATE[pid] = [x[1] for x in lst]
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows)
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row)
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        if row(rid)['polity_id'] != pid:
            d.move_rulers([rid], pid, reason='belongs to this polity (S158)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DEL(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
MAHA, MAD, MADF, QREG = 'title.maharaja', 'title.maharajadhiraja', 'title.maharajadhiraja_f', 'title.queen_regent'

# Chalukyas of Badami
LC = ('enwiki "Chalukya dynasty" and the king articles', '英文维基“遮娄其王朝”及诸王条目')
for rid, en, zh, s, e, t, xe, xz, ae in [
        ('R004522', 'Pulakeśin I', '补罗稽舍一世', 543, 566, MAHA, 'Badami cliff inscription, Śaka 465 (543); horse sacrifice', '巴达米崖铭，塞种纪元465年（543年）；行马祭', 'Pulakeshin I'),
        ('R004523', 'Kīrtivarman I', '吉帝跋摩一世', 566, 597, MAHA, 'son of Pulakeśin I', '补罗稽舍一世之子', 'Kirtivarman I'),
        ('R004524', 'Maṅgaleśa', '忙伽罗奢', 597, 609, MAHA, 'brother of Kīrtivarman I; regent who took the throne, killed in the war with Pulakeśin II', '吉帝跋摩一世之弟；摄政而登位，死于与补罗稽舍二世之战', 'Mangalesha'),
        ('R004525', 'Pulakeśin II', '补罗稽舍二世', 609, 642, MAD, 'Satyāśraya, Parameśvara after his victory over Harsha; probably fell when the Pallavas took Vātāpi', '萨底耶奢罗耶，胜戒日王后称至尊主；或死于帕拉瓦取伐陀毗之役', 'Pulakeshin II'),
        ('R004526', 'Ādityavarman', '阿迭多跋摩', 643, 645, MAD, 'son of Pulakeśin II, ruling the north during the Pallava occupation (Kurnool plates)', '补罗稽舍二世之子，帕拉瓦占据期间统治北部（库尔努尔铜版）', 'Adityavarman'),
        ('R004527', 'Abhinavāditya', '阿毗那婆阿迭多', 645, 646, MAD, 'son of Ādityavarman', '阿迭多跋摩之子', 'Abhinavaditya'),
        ('R004528', 'Candrāditya', '旃陀罗阿迭多', 646, 649, MAD, 'son of Pulakeśin II', '补罗稽舍二世之子', 'Chandraditya'),
        ('R004530', 'Vikramāditya I', '毗迦罗摩阿迭多一世', 655, 680, MAD, 'recovered Vātāpi from the Pallavas (655); Rājamalla', '自帕拉瓦收复伐陀毗（655年）；称王中之摩罗', 'Vikramaditya I'),
        ('R004531', 'Vinayāditya', '毗那耶阿迭多', 680, 696, MAD, 'son of Vikramāditya I', '毗迦罗摩阿迭多一世之子', 'Vinayaditya'),
        ('R004532', 'Vijayāditya', '毗阇耶阿迭多', 696, 733, MAD, '37 years; temple building at Pattadakal', '在位三十七年；营建帕塔达卡尔神庙', 'Vijayaditya'),
        ('R004533', 'Vikramāditya II', '毗迦罗摩阿迭多二世', 733, 744, MAD, 'took Kāñcī; enwiki 733–744 (the legacy row had 746)', '取建志；英文维基作733—744年（旧行作746年）', 'Vikramaditya II'),
        ('R004534', 'Kīrtivarman II', '吉帝跋摩二世', 744, 753, MAD, 'overthrown by Dantidurga (753)', '为檀提杜伽所推翻（753年）', 'Kirtivarman II')]:
    R(CHL, rid, en, zh, s, e, t, lst=LC, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
R(CHL, 'R004529', 'Vijayabhaṭṭārikā', '毗阇耶婆吒利迦', 650, 655, QREG, 'regent', lst=LC, x_en='queen of Candrāditya, regent for her son (Nerur and Kochre grants)', x_zh='旃陀罗阿迭多之后，为其子摄政（内鲁尔与科奇雷赐地）', alt_en='Vijaya-Bhattarika', alt_zh='毗阇耶婆吒利迦')
# Eastern Chalukyas
LE_ = ('enwiki "Eastern Chalukyas" (list of rulers)', '英文维基“东遮娄其”（统治者列表）')
ECLIST = [('R004832', 'Jayasiṃha I', '阇耶僧诃一世', 641, 673, MAHA, 'regnal years from 641–42 (EI 31)', '纪年自641—642年起（《印度碑铭集》第31卷）', 'Jayasimha I'),
          ('R004833', 'Indra Bhaṭṭāraka', '因陀罗婆吒罗迦', 673, 673, MAHA, 'seven days', '七日', 'Indra Bhattaraka'),
          ('R004834', 'Viṣṇuvardhana II', '毗湿奴跋弹那二世', 673, 682, MAHA, '', '', 'Vishnuvardhana II'),
          ('R004835', 'Maṅgi Yuvarāja', '忙伽育婆罗阇', 682, 706, MAHA, '', '', 'Mangi Yuvaraja'),
          ('R004836', 'Jayasiṃha II', '阇耶僧诃二世', 706, 718, MAHA, '', '', 'Jayasimha II'),
          ('R004837', 'Kokkili', '俱吉利', 718, 719, MAHA, 'six months', '六个月', 'Kokkili'),
          ('R004838', 'Viṣṇuvardhana III', '毗湿奴跋弹那三世', 719, 755, MAHA, '', '', 'Vishnuvardhana III'),
          ('R004839', 'Vijayāditya I', '毗阇耶阿迭多一世', 755, 772, MAHA, 'Bhaṭṭāraka', '婆吒罗迦', 'Vijayaditya I'),
          ('R004840', 'Viṣṇuvardhana IV', '毗湿奴跋弹那四世', 772, 808, MAHA, 'Viṣṇurāja; submitted to Dhruva', '毗湿奴罗阇；臣服陀鲁婆', 'Vishnuvardhana IV'),
          ('R004841', 'Vijayāditya II', '毗阇耶阿迭多二世', 808, 847, MAHA, 'Narendramṛgarāja; his rival Bhīma Salukki was set up by Govinda III for a time', '那连陀罗兽王；其对手毗摩·萨卢基一度为瞿频陀三世所立', 'Vijayaditya II'),
          ('R004842', 'Viṣṇuvardhana V', '毗湿奴跋弹那五世', 847, 849, MAHA, 'Kali Viṣṇuvardhana', '迦利毗湿奴跋弹那', 'Kali Vishnuvardhana V'),
          ('R004843', 'Vijayāditya III', '毗阇耶阿迭多三世', 849, 892, MAD, 'Guṇaga; proclaimed independence after Amoghavarsha I\'s death; with his brothers Vikramāditya I (yuvarāja) and Yuddhamalla I', '伽那伽；阿摩伽跋沙一世死后宣布独立；与其弟毗迦罗摩阿迭多一世（太子）及战摩罗一世共治', 'Gunaga Vijayaditya III'),
          ('R004844', 'Bhīma I', '毗摩一世', 892, 921, MAD, 'Droṇārjuna; from 17 April 892', '德罗那阿周那；892年4月17日起', 'Bhima I'),
          ('R004845', 'Vijayāditya IV', '毗阇耶阿迭多四世', 921, 921, MAD, 'Kollabhigaṇḍa; six months', '科拉毗甘达；六个月', 'Vijayaditya IV'),
          ('R004846', 'Amma I', '阿摩一世', 921, 927, MAD, 'Viṣṇuvardhana VI', '毗湿奴跋弹那六世', 'Amma I'),
          ('R004847', 'Vijayāditya V', '毗阇耶阿迭多五世', 927, 927, MAD, 'Beta; fifteen days', '贝塔；十五日', 'Vijayaditya V'),
          ('R004848', 'Tāḍapa', '陀达波', 927, 927, MAD, 'one month', '一个月', 'Tadapa'),
          ('R004849', 'Vikramāditya II', '毗迦罗摩阿迭多二世', 927, 928, MAD, 'eleven months', '十一个月', 'Vikramaditya II of Vengi'),
          ('R004850', 'Bhīma II', '毗摩二世', 928, 929, MAD, 'eight months', '八个月', 'Bhima II'),
          ('R004851', 'Yuddhamalla II', '战摩罗二世', 929, 934, MAD, '', '', 'Yuddhamalla II'),
          ('R004852', 'Bhīma III', '毗摩三世', 934, 945, MAD, 'Viṣṇuvardhana VII', '毗湿奴跋弹那七世', 'Bhima III'),
          ('R004853', 'Amma II', '阿摩二世', 945, 970, MAD, 'Vijayāditya VI; from 5 December 945', '毗阇耶阿迭多六世；945年12月5日起', 'Amma II'),
          ('R004854', 'Dānārṇava', '达那罗那婆', 970, 973, MAD, 'deposed in 972–973 (EI 21)', '972—973年被废（《印度碑铭集》第21卷）', 'Danarnava')]
if A1:
    R(ECH, 'R004831', 'Kubja Viṣṇuvardhana', '驼背毗湿奴跋弹那', 631, 641, MAHA, lst=LE_, x_en='yuvarāja in the Kopparam plates of Pulakeśin II (631), king in his own name after them (EI 31); regnal years counted from 624', x_zh='于补罗稽舍二世科帕拉姆铜版（631年）中为太子，此后以己名称王（《印度碑铭集》第31卷）；纪年自624年起算', alt_en='Vishnuvardhana I', alt_zh='毗湿奴跋弹那一世')
else:
    R(ECH, 'R004831', 'Kubja Viṣṇuvardhana', '驼背毗湿奴跋弹那', 624, 641, MAHA, lst=LE_, x_en='regnal years counted from 624–25; a yuvarāja under Pulakeśin II in 631 (EI 31)', x_zh='纪年自624—625年起；631年为补罗稽舍二世之太子（《印度碑铭集》第31卷）', alt_en='Vishnuvardhana I', alt_zh='毗湿奴跋弹那一世')
for rid, en, zh, s, e, t, xe, xz, ae in ECLIST:
    R(ECH, rid, en, zh, s, e, t, lst=LE_, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
if D2 == 'c':
    R(ECH, 'R004855', 'Jaṭā Coḍa Bhīma', '阇吒乔陀毗摩', 973, 999, 'title.king', lst=LE_, x_en='a Telugu-Coḍa chief who deposed Dānārṇava; usurper (the 27-year interregnum of the grants)', x_zh='废达那罗那婆之泰卢固朱罗首领；篡位者（诸铜版所记二十七年空位期）', alt_en='Jata Choda Bhima', alt_zh='阇吒乔陀毗摩')
else:
    DEL('R004855', 'Jata Choda Bhima, a Telugu-Choda chief who held Vengi during the interregnum, is not a ruler of the polity (§3.3a: rulers during a gap are not listed; S158 D2 ' + D2 + ')')
LATE = [('R004856', 'Śaktivarman I', '奢底跋摩一世', 999, 1011, MAD, 'Cālukyacandra; son of Dānārṇava, installed by Rājarāja I Chola (EI 30)', '遮娄其之月；达那罗那婆之子，朱罗之罗阇罗阇一世所立（《印度碑铭集》第30卷）', 'Shaktivarman I'),
        ('R004857', 'Vimalāditya', '毗摩罗阿迭多', 1011, 1018, MAD, 'from 10 May 1011; married Kundavai, daughter of Rājarāja I', '1011年5月10日起；娶罗阇罗阇一世之女昆达瓦伊', 'Vimaladitya'),
        ('R004858', 'Rājarāja Narendra', '罗阇罗阇·那连陀罗', 1022, 1061, MAD, 'Viṣṇuvardhana VIII; crowned 16 August 1022 after a succession war with Vijayāditya VII (1018–1022)', '毗湿奴跋弹那八世；与毗阇耶阿迭多七世之继承战争（1018—1022年）后于1022年8月16日加冕', 'Rajaraja Narendra I'),
        ('R004859', 'Śaktivarman II', '奢底跋摩二世', 1061, 1063, MAD, '', '', 'Shaktivarman II'),
        ('R004860', 'Vijayāditya VII', '毗阇耶阿迭多七世', 1063, 1075, MAD, '1063–1068 and 1072–1075 in enwiki; Vengi was held by his nephew Rājendra (Kulottuṅga I) in between', '英文维基作1063—1068年与1072—1075年；其间文耆由其侄罗贞陀罗（俱罗同伽一世）据有', 'Vijayaditya VII')]
TGT = ECR if ECR else ECH
for rid, en, zh, s, e, t, xe, xz, ae in LATE:
    R(TGT, rid, en, zh, s, e, t, lst=LE_, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
DEL('R004861', 'duplicate: "Rajaraja II 1068–1075" is Kulottunga I\'s son, viceroy of Vengi 1075–1079 after the end of the polity (enwiki list)')
DEL('R004862', 'duplicate row of Vijayaditya VII (kept as R004860, 1063–1075)')
# Rashtrakutas
LR = ('enwiki "Rashtrakuta Empire" (list of rulers)', '英文维基“罗湿陀罗拘陀帝国”（统治者列表）')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R005704', 'Dantidurga', '檀提杜伽', 753, 756, 'defeated Kīrtivarman II (Samangadh plates, 753)', '败吉帝跋摩二世（萨曼加德铜版，753年）', 'Dantidurga'),
        ('R005705', 'Krishna I', '黑天一世', 756, 774, 'builder of the Kailāsa temple at Ellora', '埃洛拉凯拉萨神庙之建造者', 'Krishna I'),
        ('R005706', 'Govinda II', '瞿频陀二世', 774, 780, '', '', 'Govinda II'),
        ('R005707', 'Dhruva', '陀鲁婆', 780, 793, 'Dhārāvarṣa; issued grants with his queen Śīla Mahādevī', '达罗跋沙；与王后室罗大天后共颁赐地', 'Dhruva Dharavarsha'),
        ('R005708', 'Govinda III', '瞿频陀三世', 793, 814, '', '', 'Govinda III'),
        ('R005709', 'Amoghavarsha I', '阿摩伽跋沙一世', 814, 878, 'Nṛpatuṅga; author of the Kavirājamārga', '纳利波通伽；《诗王道》之作者', 'Amoghavarsha'),
        ('R005710', 'Krishna II', '黑天二世', 878, 914, '', '', 'Krishna II'),
        ('R005711', 'Indra III', '因陀罗三世', 914, 929, 'sacked Kannauj (916)', '劫掠曲女城（916年）', 'Indra III'),
        ('R005712', 'Amoghavarsha II', '阿摩伽跋沙二世', 929, 930, '', '', 'Amoghavarsha II'),
        ('R005713', 'Govinda IV', '瞿频陀四世', 930, 936, '', '', 'Govinda IV'),
        ('R005714', 'Amoghavarsha III', '阿摩伽跋沙三世', 936, 939, '', '', 'Amoghavarsha III'),
        ('R005715', 'Krishna III', '黑天三世', 939, 967, 'victor at Takkolam (949)', '塔克科拉姆之胜者（949年）', 'Krishna III'),
        ('R005716', 'Khoṭṭiga', '佉底伽', 967, 972, 'Mānyakheṭa sacked by Sīyaka (972)', '曼尼亚克塔为悉耶迦所劫（972年）', 'Khottiga'),
        ('R005717', 'Karka II', '迦尔迦二世', 972, 973, 'Kakkala; overthrown by Tailapa II (EI 22: 973–974)', '迦迦罗；为逮罗二世所推翻（《印度碑铭集》第22卷：973—974年）', 'Karka II')]:
    R(RAS, rid, en, zh, s, e, MAD, lst=LR, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
R(RAS, None, 'Śīla Mahādevī', '室罗大天后', 780, 793, MADF, lst=LR, x_en='queen of Dhruva, issued land grants as co-ruler with the titles Parameśvarī and Paramabhaṭṭārikā', x_zh='陀鲁婆之后，以至尊女主与至尊女尊者之号共颁赐地', alt_en='Sila Mahadevi', alt_zh='希拉大天后')
if A3:
    DEL('R005718', 'Indra IV (973–982) held no kingdom after Tailapa II\'s victory; he is named in the span note as the nominal end (S158 D3 a)')
else:
    R(RAS, 'R005718', 'Indra IV', '因陀罗四世', 973, 982, MAD, lst=LR, x_en='grandson of Krishna III, crowned by the Western Ganga Mārasiṃha II; died by sallekhana (982)', x_zh='黑天三世之孙，由西恒伽之摩罗僧诃二世拥立；绝食而终（982年）', alt_en='Indra IV', alt_zh='因陀罗四世')
# Western Chalukyas
LW = ('enwiki "Western Chalukya Empire" and the king articles', '英文维基“西遮娄其王朝”及诸王条目')
for rid, en, zh, s, e, xe, xz, ae in [
        ('R007182', 'Tailapa II', '逮罗二世', 973, 997, 'Āhavamalla; a feudatory at Tardavadi from 957', '阿诃婆摩罗；957年起为塔尔达瓦迪之藩臣', 'Tailapa II'),
        ('R007183', 'Satyāśraya', '萨底耶奢罗耶', 997, 1008, 'Iriva Bedaṅga', '伊利瓦·贝当伽', 'Satyashraya'),
        ('R007184', 'Vikramāditya V', '毗迦罗摩阿迭多五世', 1008, 1015, 'nephew of Satyāśraya', '萨底耶奢罗耶之侄', 'Vikramaditya V'),
        ('R007185', 'Jayasiṃha II', '阇耶僧诃二世', 1015, 1042, 'Jagadekamalla I', '阇伽地迦摩罗一世', 'Jayasimha II'),
        ('R007186', 'Someśvara I', '苏摩湿伐罗一世', 1042, 1068, 'moved the capital to Kalyāṇī', '迁都卡利亚尼', 'Someshvara I'),
        ('R007187', 'Someśvara II', '苏摩湿伐罗二世', 1068, 1076, 'overthrown by his brother', '为其弟所推翻', 'Someshvara II'),
        ('R007188', 'Vikramāditya VI', '毗迦罗摩阿迭多六世', 1076, 1126, 'Tribhuvanamalla; the Cālukya-Vikrama era', '三界摩罗；遮娄其—毗迦罗摩纪元', 'Vikramaditya VI'),
        ('R007189', 'Someśvara III', '苏摩湿伐罗三世', 1126, 1138, 'author of the Mānasollāsa', '《心之悦》之作者', 'Someshvara III'),
        ('R007190', 'Jagadekamalla II', '阇伽地迦摩罗二世', 1138, 1151, '', '', 'Jagadhekamalla II'),
        ('R007191', 'Tailapa III', '逮罗三世', 1151, 1162, 'captured by the Kakatiya Prola II; fled to Annigeri (1157)', '为卡卡提亚之钵罗罗二世所俘；1157年逃往安尼盖里', 'Tailapa III'),
        ('R007192', 'Jagadekamalla III', '阇伽地迦摩罗三世', 1163, 1183, 'ruled from the Banavasi region while the Kalachuris held Kalyāṇī', '迦罗朱利据卡利亚尼时据巴纳瓦西一带', 'Jagadhekamalla III'),
        ('R007193', 'Someśvara IV', '苏摩湿伐罗四世', 1181, 1189, 'recovered Kalyāṇī (1183); driven out by Bhillama V (1189), in exile at Banavasi to c. 1200', '收复卡利亚尼（1183年）；为毗罗摩五世所逐（1189年），流亡巴纳瓦西至约1200年', 'Someshvara IV')]:
    R(WCH, rid, en, zh, s, e, MAD, lst=LW, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
# Hoysalas
LH = ('enwiki "Hoysala Kingdom" (list of monarchs)', '英文维基“曷萨拉王朝”（君主列表）')
for rid in ['R007155', 'R007156', 'R007157', 'R007158', 'R007159', 'R007160', 'R007161', 'R007162'] + (['R007163', 'R007164'] if A4 else []):
    DEL(rid, f'feudatory years before the Hoysala span (R1 a; S158 D4 {SW["D4"]}): the reign is named in the span note\'s nominal start or not counted')
if not A4:
    R(HOY, 'R007163', 'Viṣṇuvardhana', '毗湿奴跋弹那', 1116, 1152, MAHA, lst=LH, x_en='reign from 1108; victor at Talakad (1116), counted from then (S158 D4 b)', x_zh='1108年即位；塔拉卡德之胜者（1116年），自此计（S158 D4 b）', alt_en='Bittiga', alt_zh='比提伽')
    R(HOY, 'R007164', 'Narasiṃha I', '那罗僧诃一世', 1152, 1173, MAHA, lst=LH, alt_en='Narasimha I', alt_zh='那罗僧诃一世')
R(HOY, 'R007165', 'Vīra Ballāla II', '毗罗婆罗罗二世', HO_S if A4 else 1173, 1220, MAD, sp='circa' if A4 else 'exact', lst=LH, x_en=('reign from 22 July 1173; counted from his imperial titles (c. 1192; S158 D4 a)' if A4 else 'from 22 July 1173; imperial titles from c. 1192'), x_zh=('1173年7月22日即位；自其称帝号（约1192年；S158 D4 a）起计' if A4 else '1173年7月22日即位；约1192年起称帝号'), alt_en='Veera Ballala II', alt_zh='维拉·巴拉拉二世')
R(HOY, 'R007166', 'Vīra Narasiṃha II', '毗罗那罗僧诃二世', 1220, 1234, MAD, lst=LH, alt_en='Narasimha II', alt_zh='那罗僧诃二世')
R(HOY, 'R007167', 'Vīra Someśvara', '毗罗苏摩湿伐罗', 1234, 1263, MAD, lst=LH, alt_en='Someshwara', alt_zh='苏摩湿伐罗')
R(HOY, 'R007168', 'Narasiṃha III', '那罗僧诃三世', 1263, 1292, MAD, lst=LH, x_en='king at Dvārasamudra in the division of 1263', x_zh='1263年分治时据多罗萨蒙德拉', alt_en='Narasimha III', alt_zh='那罗僧诃三世')
R(HOY, None, 'Rāmanātha', '罗摩那陀', 1263, 1295, MAD, lst=LH, x_en='brother of Narasiṃha III, king of the southern half from Kannanur Kuppam (Hoysala history; not in the enwiki list)', x_zh='那罗僧诃三世之弟，以坎纳努尔库帕姆为都统治南半部（曷萨拉史；英文维基列表未列）', alt_en='Ramanatha', alt_zh='罗摩那陀')
R(HOY, 'R007169', 'Vīra Ballāla III', '毗罗婆罗罗三世', 1292, 1343, MAD, ep='exact', lst=LH, x_en='died 8 September 1342 or 1343 at Kannanur', x_zh='1342或1343年9月8日死于坎纳努尔', alt_en='Veera Ballala III', alt_zh='维拉·巴拉拉三世')
R(HOY, 'R007170', 'Vīra Ballāla IV', '毗罗婆罗罗四世', 1343, 1346, MAD, lst=LH, alt_en='Veera Ballala IV', alt_zh='维拉·巴拉拉四世')
# Kalachuris of Kalyani
LK = ('enwiki "Kalachuris of Kalyani" (rulers)', '英文维基“卡利亚尼迦罗朱利王朝”（统治者）')
R(KAL, 'R009031', 'Bijjala II', '毗阇罗二世', 1162, 1167, MAD, sp='exact', lst=LK, x_en='reign from 1130 as a Chalukya feudatory; took Kalyāṇī (1157) and proclaimed independence (1162); assassinated', x_zh='1130年起为遮娄其藩臣；取卡利亚尼（1157年），宣布独立（1162年）；遇刺', alt_en='Bijjala II', alt_zh='比贾拉二世')
R(KAL, 'R009032', 'Sovideva', '苏毗提婆', 1168, 1176, MAD, lst=LK, x_en='Rāyamurāri', x_zh='罗耶穆罗利', alt_en='Someshvara', alt_zh='苏摩湿伐罗')
R(KAL, None, 'Mallugi', '摩卢吉', 1176, '', MAD, sp='floruit', lst=LK, x_en='overthrown by his brother Saṅkama', x_zh='为其弟商迦摩所推翻', alt_en='Mallugi', alt_zh='摩卢吉')
R(KAL, 'R009033', 'Saṅkama', '商迦摩', 1176, 1180, MAD, lst=LK, alt_en='Sankama', alt_zh='桑卡马')
R(KAL, 'R009034', 'Āhavamalla', '阿诃婆摩罗', 1180, 1183, MAD, lst=LK, x_en='lost Kalyāṇī to Someśvara IV (1183); Siṅghaṇa (1183–1184) not listed', x_zh='卡利亚尼为苏摩湿伐罗四世所复（1183年）；辛加那（1183—1184年）不列', alt_en='Ahavamalla', alt_zh='阿哈瓦马拉')
# Kakatiyas
LKK = ('enwiki "Kakatiya dynasty" (sovereign rulers)', '英文维基“卡卡提亚王朝”（君主）')
R(KAK, 'R009058', 'Rudradeva', '楼陀罗提婆', 1163, 1195, MAD, sp='exact', lst=LKK, x_en='Prataparudra I; reign from c. 1158, sovereign from 1163 (Anumakonda inscription)', x_zh='钵罗多波楼陀罗一世；约1158年即位，1163年称君（阿努马孔达铭文）', alt_en='Prataparudra I', alt_zh='钵罗多波楼陀罗一世')
R(KAK, 'R009059', 'Mahādeva', '摩诃提婆', 1196, 1199, MAD, lst=LKK, x_en='killed fighting the Seunas', x_zh='战死于对塞乌纳之役', alt_en='Mahadeva', alt_zh='摩诃提婆')
R(KAK, 'R009060', 'Gaṇapati', '伽那钵底', 1199, 1262, MAD, lst=LKK, alt_en='Ganapati-deva', alt_zh='伽那钵底提婆')
R(KAK, 'R009061', 'Rudrama Devi', '楼陀罗摩提毗', 1262, 1289, MADF, lst=LKK, x_en='queen regnant, styled Rudradeva Mahārāja in her records', x_zh='女王，铭文中自称楼陀罗提婆大王', alt_en='Rudrama-devi', alt_zh='鲁德拉玛·德维')
R(KAK, 'R009062', 'Prataparudra', '钵罗多波楼陀罗', 1289, 1323, MAD, lst=LKK, x_en='Prataparudra II; tributary to Delhi at times (1310–1320); taken prisoner (1323)', x_zh='钵罗多波楼陀罗二世；一度向德里纳贡（1310—1320年）；被俘（1323年）', alt_en='Prataparudra II', alt_zh='钵罗多波楼陀罗二世')
# Seunas
LS = ('enwiki "Seuna dynasty" (sovereigns)', '英文维基“塞乌纳王朝”（君主）')
R(SEU, 'R009176', 'Bhillama V', '毗罗摩五世', 1187, 1191, MAD, lst=LS, x_en='reign from c. 1175 as a feudatory; sovereign from c. 1187', x_zh='约1175年起为藩臣；约1187年起称君', alt_en='Bhillama V', alt_zh='比拉马五世')
R(SEU, 'R009177', 'Jaitugi I', '阇伊图伽一世', 1191, 1210, MAD, lst=LS, x_en='1191–1200 or 1191–1210', x_zh='1191—1200年或1191—1210年', alt_en='Jaitugi I', alt_zh='贾伊图吉一世')
R(SEU, 'R009178', 'Siṃhaṇa II', '僧诃那二世', 1210, 1246, MAD, lst=LS, x_en='accession c. 1200 or c. 1210', x_zh='约1200年或约1210年即位', alt_en='Simhana II', alt_zh='辛哈纳二世')
R(SEU, 'R009179', 'Krishna', '黑天', 1246, 1261, MAD, lst=LS, x_en='Kannara', x_zh='坎纳罗', alt_en='Kannara', alt_zh='坎纳罗')
R(SEU, 'R009180', 'Mahādeva', '摩诃提婆', 1261, 1270, MAD, lst=LS, alt_en='Mahadeva', alt_zh='摩诃提婆')
R(SEU, 'R009181', 'Ammaṇa', '阿摩那', 1270, 1270, MAD, lst=LS, x_en='dethroned by Rāmacandra', x_zh='为罗摩旃陀罗所废', alt_en='Ammana', alt_zh='阿摩那')
if A5:
    R(SEU, 'R009182', 'Rāmacandra', '罗摩旃陀罗', 1271, 1308, MAD, lst=LS, x_en='Rāmadeva; a Delhi vassal from 1308 (the dependency gap, rulers not listed); died c. 1311', x_zh='罗摩提婆；1308年起为德里藩属（依附中断期，不列统治者）；约1311年卒', alt_en='Ramadeva', alt_zh='罗摩提婆')
    R(SEU, 'R009183', 'Siṃhaṇa III', '僧诃那三世', 1311, 1313, MAD, lst=LS, x_en='Śaṅkaradeva; stopped the tribute and was killed by Malik Kafur (1313)', x_zh='商羯罗提婆；停止纳贡，为马利克·卡富尔所杀（1313年）', alt_en='Shankaradeva', alt_zh='商羯罗提婆')
    DEL('R009184', 'Harapaladeva (1316–1317), Ramachandra\'s son-in-law, ruled after the annexation of 1313 and is named in the span note\'s nominal end (S158 D5 a; §3.3 criterion 1)')
else:
    R(SEU, 'R009182', 'Rāmacandra', '罗摩旃陀罗', 1271, 1311, MAD, lst=LS, x_en='Rāmadeva; a Delhi vassal from 1308', x_zh='罗摩提婆；1308年起为德里藩属', alt_en='Ramadeva', alt_zh='罗摩提婆')
    R(SEU, 'R009183', 'Siṃhaṇa III', '僧诃那三世', 1311, 1313, MAD, lst=LS, x_en='Śaṅkaradeva; killed by Malik Kafur (1313)', x_zh='商羯罗提婆；为马利克·卡富尔所杀（1313年）', alt_en='Shankaradeva', alt_zh='商羯罗提婆')
    R(SEU, 'R009184', 'Harapāladeva', '诃罗波罗提婆', 1316, 1317, MAD, lst=LS, x_en='son-in-law of Rāmacandra; retook Devagiri after Alauddin\'s death; executed by Mubarak Shah (enwiki 1313–1317)', x_zh='罗摩旃陀罗之婿；阿拉乌丁死后复取德瓦吉里；为穆巴拉克沙所处死（英文维基作1313—1317年）', alt_en='Harapaladeva', alt_zh='哈拉帕拉提婆')
# Kampili
LKM = ('enwiki "Kampili kingdom", "Kampilideva"; Seshat', '英文维基“坎皮利王国”“甘毗罗提婆”；塞沙特')
R(KMP, None, 'Siṅgeya Nāyaka III', '辛盖耶·那耶伽三世', KM_S, 1300 if A7 else 1313, 'title.raja', lst=LKM, cert='disputed', src='enwiki;seshat_kampili', x_en='Mummaḍi Siṅga; enwiki 1280–1300; other sources give his death as 1313 or 1325', x_zh='穆马迪·辛加；英文维基作1280—1300年；他说其卒于1313或1325年', alt_en='Mummadi Singeya Nayaka', alt_zh='穆马迪·辛盖耶·那耶伽')
R(KMP, None, 'Kampiladeva', '甘毗罗提婆', 1300 if A7 else 1313, 1327, 'title.raja', lst=LKM, cert='disputed', src='enwiki;seshat_kampili', x_en='Kampili Rāya; killed in battle against Muhammad bin Tughlaq\'s army (1327)', x_zh='坎皮利罗耶；战死于对穆罕默德·宾·图格鲁克之役（1327年）', alt_en='Kampili Raya', alt_zh='坎皮利罗耶')
if SNK:
    R(SNK, None, 'Aparājita', '阿波罗吉多', 993, 1010, MAHA, lst=('Mirashi, CII 6; enwiki "Shilahara dynasty"', '米拉希，《印度铭文集成》第6卷；英文维基“湿罗诃罗王朝”'), src='enwiki;mirashi_cii6_silahara', x_en='reign from c. 975; grants of 993 and 997 without a suzerain', x_zh='约975年即位；993年与997年之赐地不书宗主', alt_en='Aparajita', alt_zh='阿帕拉吉塔')
    R(SKH, None, 'Bhoja II', '菩阇二世', 1189, 1212, MAD, lst=('Mirashi, CII 6; enwiki "Bhoja II (Shilahara dynasty)"', '米拉希，《印度铭文集成》第6卷；英文维基“菩阇二世（湿罗诃罗王朝）”'), src='enwiki;mirashi_cii6_silahara', x_en='reign from c. 1175 (Mirashi: after 1181); captured by Siṃhaṇa II at Panhala', x_zh='约1175年即位（米拉希：1181年后）；于潘哈拉为僧诃那二世所俘', alt_en='Vira Bhoja', alt_zh='毗罗菩阇')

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
HIN, JAIN = 'rel.hinduism', 'rel.jainism'
SKT, KAN, TEL, MAR = 'lang.sanskrit', 'lang.kannada', 'lang.telugu', 'lang.marathi'
def basic(pid, seats, rels, langs, eth, enote=('', ''), ecert='probable', gnote=('Hereditary kings', '世袭国王')):
    s0, e0 = span_all(pid)
    att(pid, 'government_type', ABS, '', s0, e0, nen=gnote[0], nzh=gnote[1])
    for i, (seat, a, b, nen, nzh) in enumerate(seats):
        att(pid, 'capital', seat, 'seat', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert='disputed')
    for i, (val, a, b, nen, nzh, cert) in enumerate(rels):
        att(pid, 'religion', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(langs):
        att(pid, 'language', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    att(pid, 'ethnic_group', eth, 'ruling', s0, e0, nen=enote[0], nzh=enote[1], cert=ecert)
L_SK = (SKT, None, None, 'Sanskrit grants and praśastis', '梵语赐地与颂铭', 'probable')
L_KA = lambda en, zh: (KAN, None, None, en, zh, 'probable')
HINR = lambda en, zh: (HIN, None, None, en, zh, 'probable')
basic(CHL, [('place.badami', None, None, 'Vātāpi (Badami)', '伐陀毗（巴达米）')], [HINR('Vedic sacrifices and Śaiva and Vaiṣṇava temples; Jain patronage (Ravikīrti)', '吠陀祭祀与湿婆派、毗湿奴派神庙；护持耆那教（罗毗吉尔提）')],
      [L_SK, L_KA('Kannada inscriptions alongside Sanskrit', '与梵语并行之坎纳达语铭文')], 'eth.kannadiga')
basic(ECH, [('place.pishtapura', None, 700, 'Piṣṭapura (Pithapuram)', '毕湿吒补罗（皮塔普拉姆）'), ('place.vengi', 700, 1022, 'Vengi (Pedavegi near Eluru)', '文耆（埃卢鲁附近之佩达韦吉）'), ('place.rajamahendravaram', 1022, None, 'Rājamahendravaram (Rajahmundry), under Rājarāja Narendra', '罗阇罗阇·那连陀罗时之罗阇摩亨陀罗伐罗姆（拉贾蒙德里）')],
      [HINR('Śaiva royal religion (Paramamāheśvara); Jain patronage', '湿婆派王家宗教（至尊大自在天信徒）；护持耆那教')],
      [L_SK, (TEL, None, None, 'Telugu inscriptions from the 7th century and Telugu literature at court (Nannaya)', '七世纪起之泰卢固语铭文与宫廷泰卢固文学（南那耶）', 'probable')], 'eth.telugu',
      ('house of Kannada origin from Badami ruling a Telugu country', '出自巴达米之坎纳达裔王族统治泰卢固地区'), 'disputed')
if ECR:
    basic(ECR, [('place.rajamahendravaram', None, None, 'Rājamahendravaram (Rajahmundry)', '罗阇摩亨陀罗伐罗姆（拉贾蒙德里）')], [HINR('Śaiva royal religion', '湿婆派王家宗教')],
          [L_SK, (TEL, None, None, 'Telugu at court (Nannaya)', '宫廷泰卢固语（南那耶）', 'probable')], 'eth.telugu', ('house of Kannada origin', '坎纳达裔王族'), 'disputed')
basic(RAS, [('place.achalapura', None, 814, 'Acalapura (Elichpur) and other early seats (uncertain)', '阿遮罗补罗（埃利奇普尔）等早期驻地（不确定）'), ('place.manyakheta', 814, None, 'Mānyakheṭa (Malkhed), from Amoghavarsha I', '自阿摩伽跋沙一世起之曼尼亚克塔（马尔凯德）')],
      [HINR('Śaiva and Vaiṣṇava kings (the Kailāsa temple)', '湿婆派与毗湿奴派诸王（凯拉萨神庙）'), (JAIN, 814, 878, 'Jain patronage under Amoghavarsha I (Jinasena)', '阿摩伽跋沙一世时护持耆那教（耆那犀那）', 'disputed')],
      [L_KA('Kannada inscriptions and the Kavirājamārga', '坎纳达语铭文与《诗王道》'), L_SK], 'eth.kannadiga')
basic(WCH, [('place.manyakheta', None, 1042, 'Mānyakheṭa (Malkhed)', '曼尼亚克塔（马尔凯德）'), ('place.kalyani', 1042, 1157, 'Kalyāṇī (Basavakalyan), from Someśvara I', '自苏摩湿伐罗一世起之卡利亚尼（巴萨瓦卡尔延）'), ('place.annigeri', 1157, 1183, 'Annigeri, while the Kalachuris held Kalyāṇī', '迦罗朱利据卡利亚尼时之安尼盖里'), ('place.kalyani', 1183, None, 'Kalyāṇī again under Someśvara IV', '苏摩湿伐罗四世时再都卡利亚尼')],
      [HINR('Śaiva royal religion with grants to Jain and Vaiṣṇava foundations', '湿婆派王家宗教，兼赐耆那教与毗湿奴派之寺院')], [L_KA('Kannada in about 90 per cent of the royal inscriptions', '王家铭文约九成为坎纳达语'), L_SK], 'eth.kannadiga')
basic(HOY, [('place.belur', None, 1192 if A4 else 1150, 'Belūr (Velapura)', '贝鲁尔（韦拉补罗）'), ('place.halebidu', 1192 if A4 else 1150, None, 'Dvārasamudra (Halebidu)', '多罗萨蒙德拉（哈勒比德）')] if not A4 else [('place.halebidu', None, None, 'Dvārasamudra (Halebidu); Kannanur and Tiruvannamalai at times', '多罗萨蒙德拉（哈勒比德）；间或坎纳努尔与蒂鲁瓦纳马莱')],
      [HINR('Vaiṣṇava and Śaiva kings; Jain patronage', '毗湿奴派与湿婆派诸王；护持耆那教')], [L_KA('Kannada inscriptions and court literature', '坎纳达语铭文与宫廷文学'), L_SK], 'eth.kannadiga',
      ('house from the Malnad hills (Maleparolganda)', '出自马尔纳德山区之王族（山地之主）'))
basic(KAL, [('place.kalyani', None, None, 'Kalyāṇī (Basavakalyan); earlier seat at Maṅgalaveḍhe', '卡利亚尼（巴萨瓦卡尔延）；早期驻地在芒加拉韦德')],
      [(JAIN, None, None, 'Bijjala II and his ministers patronised Jainism; Basava\'s Vīraśaiva movement at court', '毗阇罗二世及其诸臣护持耆那教；巴萨瓦之韦拉湿婆运动兴于其朝', 'disputed')], [L_KA('Kannada inscriptions, coins and vacanas', '坎纳达语铭文、钱币与语录'), L_SK], 'eth.kannadiga',
      ('house claiming descent from the Kalachuris of central India', '自称出自中印度迦罗朱利之王族'), 'disputed')
basic(KAK, [('place.orugallu', None, None, 'Orugallu (Warangal); Anumakonda earlier', '奥鲁加路（瓦朗加尔）；早期为阿努马孔达')],
      [HINR('Śaiva royal religion (Kālāmukha and Pāśupata teachers)', '湿婆派王家宗教（迦罗目伽与兽主派导师）')], [(TEL, None, None, 'Telugu inscriptions and literature', '泰卢固语铭文与文学', 'probable'), L_SK], 'eth.telugu')
basic(SEU, [('place.devagiri', None, None, 'Devagiri (Daulatabad)', '德瓦吉里（道拉塔巴德）')], [HINR('Vaiṣṇava and Śaiva kings; the Mahānubhāva and Vārkarī movements', '毗湿奴派与湿婆派诸王；摩诃努巴婆派与瓦尔卡里运动')],
      [(MAR, None, None, 'the first major dynasty to use Marathi as an official language', '首个以马拉地语为官方语言之主要王朝', 'probable'), L_KA('Kannada inscriptions in the south of the kingdom', '王国南部之坎纳达语铭文'), L_SK], 'eth.kannadiga',
      ('origin disputed (Kannada or Marathi)', '起源有争议（坎纳达或马拉地）'), 'disputed')
basic(KMP, [('place.kummata', None, None, 'Kummaṭa (Kummatadurga) and Hosadurga (Anegundi)', '库马塔（库马塔堡）与霍萨杜尔加（阿内贡迪）')], [HINR('Śaiva kings (temple on Hemakuta hill)', '湿婆派诸王（赫马库塔山神庙）')], [L_KA('Kannada inscriptions at Hampi', '亨比之坎纳达语铭文')], 'eth.kannadiga')
if SNK:
    basic(SNK, [], [HINR('Śaiva grants', '湿婆派赐地')], [L_SK], 'eth.marathi', ('origin disputed (Kannada or Marathi)', '起源有争议（坎纳达或马拉地）'), 'disputed')
    basic(SKH, [], [(JAIN, None, None, 'Jain patronage with Hindu temples (Kopeśvara)', '护持耆那教兼建印度教神庙（科佩湿伐罗）', 'probable')], [L_KA('Kannada inscriptions', '坎纳达语铭文'), L_SK], 'eth.kannadiga')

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
EVS = []
E = EVS.append
E(ev('Pulakeśin I\'s horse sacrifice at Vātāpi', '补罗稽舍一世于伐陀毗行马祭', 'evt.independence', 543, 543, [(CHL, 'party', 'start')],
     'Pulakeśin I fortified the hill of Vātāpi and performed the aśvamedha, the claim of a sovereign king (Badami cliff inscription, Śaka 465).', '补罗稽舍一世筑伐陀毗山城并行马祭，以示为主权之王（巴达米崖铭，塞种纪元465年）。', start_precision='exact', end_precision='exact'))
E(ev('Pulakeśin II\'s war of succession', '补罗稽舍二世之继位战争', 'evt.succession', 609, 610, [(CHL, 'party', 'phase')],
     'Pulakeśin II defeated and killed his uncle Maṅgaleśa, who had tried to secure the throne for his own son, and put down the revolts that followed (Aihole inscription).', '补罗稽舍二世败杀欲传位于己子之叔父忙伽罗奢，并平定随之而起之叛乱（艾霍莱铭文）。'))
E(ev('Battle of the Narmada', '讷尔默达河之战', 'evt.battle', 618, 619, [(CHL, 'party', ''), (PUS, 'affected', '')],
     'Pulakeśin II stopped Harsha\'s southward advance on the Narmada and took the title Parameśvara (Aihole inscription; date disputed, 618–619 or later).', '补罗稽舍二世于讷尔默达河阻止戒日王南进，称至尊主（艾霍莱铭文；年代有争议，618—619年或更晚）。', certainty='disputed'))
E(ev('Pulakeśin II\'s conquest of Vengi', '补罗稽舍二世征服文耆', 'evt.invasion', 616, 624, [(CHL, 'party', ''), (VKU, 'affected', 'end'), (ECH, 'party', 'start')],
     'Pulakeśin II conquered the coastal Andhra country from the Vishnukundins and set his brother Viṣṇuvardhana over it; Viṣṇuvardhana counted his regnal years from 624–625 (EI 31).', '补罗稽舍二世自毗湿奴昆丁手中征服安得拉沿海，以其弟毗湿奴跋弹那治之；毗湿奴跋弹那之纪年自624—625年起（《印度碑铭集》第31卷）。', src='enwiki;ei31_eastern_chalukya'))
E(ev('Narasiṃhavarman I\'s capture of Vātāpi', '那罗僧诃跋摩一世攻取伐陀毗', 'evt.invasion', 642, 642, [(PAL_, 'party', ''), (CHL, 'affected', 'phase')],
     'The Pallava Narasiṃhavarman I defeated Pulakeśin II in three battles, took and burnt Vātāpi and called himself Vātāpikoṇḍa; Pulakeśin II probably died, and the Pallavas held the capital for thirteen years.', '帕拉瓦之那罗僧诃跋摩一世三战败补罗稽舍二世，攻取并焚烧伐陀毗，自号“伐陀毗征服者”；补罗稽舍二世或死，帕拉瓦据都城十三年。'))
E(ev('Vikramāditya I\'s recovery of Vātāpi', '毗迦罗摩阿迭多一世收复伐陀毗', 'evt.war', 654, 655, [(CHL, 'party', 'phase'), (PAL_, 'affected', '')],
     'Vikramāditya I, a son of Pulakeśin II, defeated his brothers\' rivals and the "three kings", recovered Vātāpi and restored the grants they had confiscated, taking the title Rājamalla.', '补罗稽舍二世之子毗迦罗摩阿迭多一世击败其兄弟之对手及“三王”，收复伐陀毗并恢复被没收之赐地，号王中之摩罗。'))
E(ev('Vikramāditya II\'s occupation of Kāñcī', '毗迦罗摩阿迭多二世占领建志', 'evt.invasion', 740, 742, [(CHL, 'party', ''), (PAL_, 'affected', '')],
     'Vikramāditya II defeated Nandivarman II, entered Kāñcī, spared and endowed its temples and engraved a Kannada inscription on the Kailāsanātha temple.', '毗迦罗摩阿迭多二世败难提跋摩二世，入建志，保全并捐赠其神庙，于凯拉萨纳塔神庙刻坎纳达语铭文。'))
E(ev('Dantidurga\'s overthrow of Kīrtivarman II', '檀提杜伽推翻吉帝跋摩二世', 'evt.war', 753, 753, [(RAS, 'party', 'start'), (CHL, 'affected', 'end')],
     'The Chalukya feudatory Dantidurga defeated the "Karnāṭa army" of Kīrtivarman II and took the north of the Chalukya kingdom (Samangadh plates, 753); Krishna I completed the conquest.', '遮娄其藩臣檀提杜伽击败吉帝跋摩二世之“羯那吒军”，取遮娄其王国北部（萨曼加德铜版，753年）；黑天一世完成征服。'))
E(ev('Govinda III\'s northern campaign', '瞿频陀三世之北征', 'evt.invasion', 800, 801, [(RAS, 'party', ''), (PRA, 'affected', '')],
     'Govinda III defeated the Pratihāra Nāgabhaṭa II, received the submission of Dharmapāla and Cakrāyudha and, in the words of the Sanjan inscription, watered his horses in the Himalayan streams, without annexing the north.', '瞿频陀三世败普拉蒂哈拉之那伽跋吒二世，受达摩波罗与斫羯罗阿瑜陀之臣服，桑詹铭文称其饮马于喜马拉雅之溪，然未并北方。'))
E(ev('Battle of Vingavalli', '文伽瓦利之战', 'evt.battle', 830, 830, [(RAS, 'party', ''), (ECH, 'affected', '')],
     'Amoghavarsha I defeated the invading Eastern Chalukyas under Vijayāditya II at Vingavalli and took the title Vīranārāyaṇa.', '阿摩伽跋沙一世于文伽瓦利败入侵之毗阇耶阿迭多二世之东遮娄其军，号勇士那罗延。', certainty='disputed'))
E(ev('Bhīma I\'s victories over Krishna II', '毗摩一世胜黑天二世', 'evt.war', 892, 900, [(ECH, 'party', ''), (RAS, 'affected', '')],
     'After the Rāṣṭrakūṭas had overrun Vengi, Bhīma I defeated Krishna II\'s armies at Niravadyapura and Peruvanguru and recovered his kingdom.', '罗湿陀罗拘陀蹂躏文耆后，毗摩一世于尼罗瓦迪亚补罗与佩鲁万古鲁败黑天二世之军，收复其国。', certainty='disputed'))
E(ev('Indra III\'s sack of Kannauj', '因陀罗三世劫掠曲女城', 'evt.invasion', 916, 916, [(RAS, 'party', ''), (PRA, 'affected', '')],
     'Indra III crossed the Yamuna and sacked Kannauj, the Pratihāra capital, driving out Mahīpāla.', '因陀罗三世渡亚穆纳河，劫掠普拉蒂哈拉之都曲女城，逐摩希波罗。'))
E(ev('Battle of Takkolam', '塔克科拉姆之战', 'evt.battle', 949, 949, [(RAS, 'party', ''), (CHO, 'affected', '')],
     'Krishna III, with the Western Ganga Būtuga II, defeated the Chola army under the crown prince Rājāditya, who was killed; the Rāṣṭrakūṭas held Tondaimandalam for two decades.', '黑天三世与西恒伽之布图伽二世败朱罗太子罗阇阿迭多所统之军，太子战死；罗湿陀罗拘陀据通戴曼达拉姆二十年。', start_precision='exact', end_precision='exact'))
E(ev('Sīyaka\'s sack of Mānyakheṭa', '悉耶迦劫掠曼尼亚克塔', 'evt.invasion', 972, 972, [(PAR, 'party', ''), (RAS, 'affected', '')],
     'The Paramāra Sīyaka Harṣa defeated Khoṭṭiga and plundered Mānyakheṭa, which ruined the prestige of the Rāṣṭrakūṭas.', '波罗摩罗之悉耶迦·曷利沙败佉底伽并劫掠曼尼亚克塔，罗湿陀罗拘陀威望扫地。'))
E(ev('Tailapa II\'s overthrow of Karka II', '逮罗二世推翻迦尔迦二世', 'evt.war', 973, 973, [(WCH, 'party', 'start'), (RAS, 'affected', 'end' if A3 else '')],
     'Tailapa II, a Rāṣṭrakūṭa feudatory at Tardavadi, overthrew Karka II amid the confusion after the Paramāra raid and took Mānyakheṭa (EI 22: 973–974).', '塔尔达瓦迪之罗湿陀罗拘陀藩臣逮罗二世于波罗摩罗袭掠后之混乱中推翻迦尔迦二世，取曼尼亚克塔（《印度碑铭集》第22卷：973—974年）。', src='enwiki;ei21_ei30_vengi'))
E(ev('Jaṭā Coḍa Bhīma\'s seizure of Vengi', '阇吒乔陀毗摩夺取文耆', 'evt.invasion', 972, 973, [(ECH, 'affected', 'end' if D2 != 'c' else 'phase')],
     'The Telugu-Coḍa chief Bhīma deposed Dānārṇava, perhaps after an Eastern Ganga counter-invasion, and held Vengi for the 27 years the grants call an interregnum (EI 21).', '泰卢固朱罗首领毗摩废达那罗那婆（或在东恒伽反攻之后），据文耆二十七年，诸铜版称之空位期（《印度碑铭集》第21卷）。', src='enwiki;ei21_ei30_vengi', certainty='disputed'))
E(ev('Rājarāja I\'s restoration of Śaktivarman', '罗阇罗阇一世复立奢底跋摩', 'evt.restoration', 999, 999, [(CHO, 'party', ''), (ECH, 'party', 'start' if D2 == 'a' else 'phase'), (ECR, 'party', 'start')],
     'Rājarāja I Chola recovered Vengi from Bhīma and installed Śaktivarman I, son of Dānārṇava; Bhīma returned with Kaliṅga help (1001–1002) and was expelled again (EI 30).', '朱罗之罗阇罗阇一世自毗摩手中收复文耆，立达那罗那婆之子奢底跋摩一世；毗摩借羯陵伽之助复来（1001—1002年），再被逐（《印度碑铭集》第30卷）。', src='enwiki;ei21_ei30_vengi'))
E(ev('Rājendra Cola\'s invasion of the Chalukya country', '罗贞陀罗·朱罗入侵遮娄其', 'evt.invasion', 1007, 1007, [(CHO, 'party', ''), (WCH, 'affected', '')],
     'The Chola crown prince Rājendra invaded the Western Chalukya kingdom as far as Donur in Bijapur district; the Cholas took Gangavadi and Nolambavadi.', '朱罗太子罗贞陀罗入侵西遮娄其，远至比贾布尔县之多努尔；朱罗取甘加瓦迪与诺兰巴瓦迪。'))
E(ev('Battle of Koppam', '科帕姆之战', 'evt.battle', 1054, 1054, [(CHO, 'party', ''), (WCH, 'affected', '')],
     'Rājādhirāja Chola died in battle against Someśvara I at Koppam; his brother Rājendra II took command, claimed the victory and set up a pillar at Kolhapur.', '朱罗之罗阇地罗阇于科帕姆与苏摩湿伐罗一世交战阵亡；其弟罗贞陀罗二世接掌，自称胜利，于戈尔哈布尔立柱。'))
E(ev('Battle of Vijayawada', '维杰亚瓦达之战', 'evt.battle', 1068, 1068, [(CHO, 'party', ''), (WCH, 'affected', ''), (ECH, 'affected', ''), (ECR, 'affected', '')],
     'Vīrarājendra Chola defeated Someśvara I and Vikramāditya VI at Vijayawada and kept Vengi in the Chola sphere, installing Vijayāditya VII.', '朱罗之毗罗罗阇因陀罗于维杰亚瓦达败苏摩湿伐罗一世与毗迦罗摩阿迭多六世，使文耆仍在朱罗势力之下，立毗阇耶阿迭多七世。'))
E(ev('Incorporation of Vengi by Kulottuṅga I', '俱罗同伽一世并文耆', 'evt.annexation', 1075, 1076, [(CHO, 'party', ''), (ECH, 'affected', 'end'), (ECR, 'affected', 'end')],
     'Kulottuṅga I, an Eastern Chalukya prince who had become Chola king (1070), made his sons viceroys of Vengi after the death of his uncle Vijayāditya VII.', '已为朱罗王之东遮娄其王子俱罗同伽一世（1070年）于其叔毗阇耶阿迭多七世死后以诸子为文耆副王。'))
E(ev('Vikramāditya VI\'s overthrow of Someśvara II', '毗迦罗摩阿迭多六世推翻苏摩湿伐罗二世', 'evt.succession', 1076, 1076, [(WCH, 'party', '')],
     'Vikramāditya VI, governor of Gangavadi, deposed his elder brother Someśvara II with Hoysala and Kadamba help and began the Cālukya-Vikrama era.', '甘加瓦迪总督毗迦罗摩阿迭多六世借曷萨拉与卡丹巴之助废其兄苏摩湿伐罗二世，始遮娄其—毗迦罗摩纪元。'))
E(ev('Bijjala II\'s seizure of Kalyāṇī', '毗阇罗二世夺取卡利亚尼', 'evt.invasion', 1157, 1162, [(KAL, 'party', 'start'), (WCH, 'affected', '')],
     'The Kalachuri Bijjala II, a Chalukya mahāmaṇḍaleśvara, took Kalyāṇī (1157), forcing Tailapa III to Annigeri, and proclaimed himself sovereign (1162).', '迦罗朱利之毗阇罗二世以遮娄其大藩臣身份取卡利亚尼（1157年），逼逮罗三世往安尼盖里，并自称君主（1162年）。'))
E(ev('Assassination of Bijjala II', '毗阇罗二世遇刺', 'evt.assassination', 1167, 1168, [(KAL, 'affected', '')],
     'Bijjala II was killed in the unrest that followed his persecution of the Vīraśaiva followers of Basava; his sons succeeded him.', '毗阇罗二世迫害巴萨瓦之韦拉湿婆信徒后，死于随之而起之动乱；其诸子相继。', certainty='disputed'))
E(ev('Someśvara IV\'s recovery of Kalyāṇī', '苏摩湿伐罗四世收复卡利亚尼', 'evt.war', 1183, 1183, [(WCH, 'party', ''), (KAL, 'affected', 'end')],
     'Someśvara IV recaptured Kalyāṇī with the help of the Kalachuri commander Brahma; the Kalachuri Saṅkama was killed by the Chalukya general Narasiṃha.', '苏摩湿伐罗四世借迦罗朱利将领梵天之助收复卡利亚尼；迦罗朱利之商迦摩为遮娄其将领那罗僧诃所杀。'))
E(ev('Bhillama V\'s capture of Kalyāṇī', '毗罗摩五世夺取卡利亚尼', 'evt.invasion', 1187, 1189, [(SEU, 'party', 'start'), (WCH, 'affected', 'end')],
     'Bhillama V took Kalyāṇī, declared himself sovereign and founded Devagiri (c. 1187); by 1189 he had driven Someśvara IV into exile at Banavasi.', '毗罗摩五世取卡利亚尼，自称君主并建德瓦吉里（约1187年）；至1189年逐苏摩湿伐罗四世流亡巴纳瓦西。'))
E(ev('Battle of Talakad', '塔拉卡德之战', 'evt.battle', 1116, 1116, [(HOY, 'party', 'start'), (CHO, 'affected', '')],
     'Viṣṇuvardhana\'s general Gaṅgarāja defeated the Chola governor Adiyama at Talakad and recovered Gangavadi; Viṣṇuvardhana took the title Talakāḍugoṇḍa.', '毗湿奴跋弹那之将甘伽罗阇于塔拉卡德败朱罗总督阿迪耶摩，收复甘加瓦迪；毗湿奴跋弹那号“塔拉卡德征服者”。'))
E(ev('Battle of Soratur', '索拉图尔之战', 'evt.battle', 1190, 1191, [(HOY, 'party', ''), (SEU, 'affected', '')],
     'Ballāla II defeated the Seuna Bhillama V at Soratur and Lakkundi and pushed the Hoysala frontier to the Malaprabha and the Krishna; he took the imperial titles soon after (Srikanta Sastri: 1191–92).', '婆罗罗二世于索拉图尔与拉昆迪败塞乌纳之毗罗摩五世，推曷萨拉边界至马拉普拉巴河与克里希纳河；旋即称帝号（室利犍陀·夏斯特里：1191—1192年）。', src='enwiki;srikanta_sastri_hoysala'))
E(ev('Hoysala restoration of Kulottuṅga III', '曷萨拉复立俱罗同伽三世', 'evt.war', 1217, 1217, [(HOY, 'party', ''), (CHO, 'party', ''), (PAN2, 'affected', '')],
     'Ballāla II sent his son Narasiṃha II to drive out Māravarman Sundara Pandya, who had expelled Kulottuṅga III, and restored the Chola king; Ballāla took the title "establisher of the Chola kingdom".', '婆罗罗二世遣其子那罗僧诃二世逐出驱逐俱罗同伽三世之马拉瓦尔曼·孙达拉·潘地亚，复立朱罗王；婆罗罗号“朱罗王国之奠立者”。'))
E(ev('Partition of the Hoysala kingdom', '曷萨拉王国之分治', 'evt.partition', 1263, 1263, [(HOY, 'party', 'phase')],
     'On Someśvara\'s death the kingdom was divided between his sons: Narasiṃha III at Dvārasamudra in the north and Rāmanātha at Kannanur in the south, until Ballāla III reunited it.', '苏摩湿伐罗死后王国分予其子：那罗僧诃三世据北部之多罗萨蒙德拉，罗摩那陀据南部之坎纳努尔，至婆罗罗三世重新统一。'))
E(ev('Malik Kafur\'s sack of Dvārasamudra', '马利克·卡富尔劫掠多罗萨蒙德拉', 'evt.invasion', 1311, 1311, [(DEL, 'party', ''), (HOY, 'affected', 'phase')],
     'Malik Kafur, guided by the Seunas, sacked Dvārasamudra (26 February 1311); Ballāla III paid tribute and sent his son Virūpākṣa to Delhi, who returned in 1313.', '马利克·卡富尔在塞乌纳引导下劫掠多罗萨蒙德拉（1311年2月26日）；婆罗罗三世纳贡并遣其子维鲁帕克沙赴德里，1313年归。', start_month=2, start_day=26, start_precision='exact', end_precision='exact'))
E(ev('Death of Ballāla III at Kannanur', '婆罗罗三世死于坎纳努尔', 'evt.battle', 1343, 1343, [(MAD, 'party', ''), (HOY, 'affected', '')],
     'In the decisive war with the Madurai Sultanate, Ballāla III was captured at Kannanur and killed by Ghiyas-ud-din; his son Ballāla IV met the same fate (c. 1346).', '与马杜赖苏丹国之决战中，婆罗罗三世于坎纳努尔被俘，为吉亚斯丁所杀；其子婆罗罗四世亦同遭此运（约1346年）。'))
E(ev('Battle of Muttukur', '穆图库尔之战', 'evt.battle', 1263, 1263, [(PAN2, 'party', ''), (KAK, 'affected', '')],
     'Jaṭāvarman Sundara Pandya I defeated the Kakatiya army at Muttukur near Nellore, ending Kakatiya influence in the south early in Rudrama Devi\'s reign.', '贾塔瓦尔曼·孙达拉·潘地亚一世于内洛尔附近之穆图库尔败卡卡提亚军，楼陀罗摩提毗初年卡卡提亚在南方之势力告终。', certainty='disputed'))
E(ev('Siege of Warangal', '瓦朗加尔之围', 'evt.siege', 1309, 1310, [(DEL, 'party', ''), (KAK, 'affected', 'phase')],
     'Malik Kafur besieged Orugallu for a month until Prataparudra submitted (February 1310), paid tribute and was left as ruler; the Koh-i-Noor probably passed to Alauddin.', '马利克·卡富尔围奥鲁加路一月，至钵罗多波楼陀罗臣服（1310年2月），纳贡而留任；光之山钻石或于此时归阿拉乌丁。'))
E(ev('Ulugh Khan\'s conquest of Warangal', '乌鲁格汗征服瓦朗加尔', 'evt.invasion', 1321, 1323, [(DEL, 'party', ''), (KAK, 'affected', 'end')],
     'After Prataparudra stopped the tribute (1320), Jauna Khan (Ulugh Khan) besieged Orugallu, was repulsed (1321), returned and took it after five months (1323); Prataparudra died a prisoner.', '钵罗多波楼陀罗停止纳贡（1320年）后，乔纳汗（乌鲁格汗）围奥鲁加路，被击退（1321年），复来，五月后取之（1323年）；钵罗多波楼陀罗死于囚途。'))
E(ev('Alauddin Khalji\'s raid on Devagiri', '阿拉乌丁·卡尔吉袭掠德瓦吉里', 'evt.invasion', 1296, 1296, [(DEL, 'party', ''), (SEU, 'affected', '')],
     'Alauddin, then governor of Kara, raided Devagiri and restored it to Rāmacandra for a ransom and the promise of an annual tribute, which was not paid.', '时任卡拉总督之阿拉乌丁袭掠德瓦吉里，以赎金及岁贡之诺将其归还罗摩旃陀罗，岁贡未付。'))
E(ev('Alauddin Khalji\'s conquest of Devagiri', '阿拉乌丁·卡尔吉征服德瓦吉里', 'evt.invasion', 1308, 1308, [(DEL, 'party', ''), (SEU, 'affected', 'end' if A5 else 'phase')],
     'Malik Kafur took Devagiri after weak resistance; Rāmacandra stayed six months in Delhi, was reinstated as a vassal and helped the Delhi armies against Warangal and Dvārasamudra.', '马利克·卡富尔于微弱抵抗后取德瓦吉里；罗摩旃陀罗留德里六个月，复位为藩属，并助德里军征讨瓦朗加尔与多罗萨蒙德拉。', src='enwiki;sahapedia_devagiri'))
E(ev('Malik Kafur\'s annexation of Devagiri', '马利克·卡富尔吞并德瓦吉里', 'evt.annexation', 1313, 1313, [(DEL, 'party', ''), (SEU, 'affected', 'end' if A5 else '')],
     'Siṃhaṇa III stopped the tribute; Malik Kafur defeated and killed him, annexed Devagiri and governed it until 1315.', '僧诃那三世停止纳贡；马利克·卡富尔败杀之，吞并德瓦吉里并治之至1315年。', src='enwiki;sahapedia_devagiri'))
E(ev('Harapāladeva\'s revolt', '诃罗波罗提婆起事', 'evt.revolt', 1316, 1317, [(SEU, 'party', 'end' if not A5 else ''), (DEL, 'affected', '')],
     'Harapāladeva, Rāmacandra\'s son-in-law, and the minister Rāghava seized Devagiri after Alauddin\'s death; Qutb al-Din Mubarak Shah marched south (April 1317), and Harapāla was captured and executed.', '罗摩旃陀罗之婿诃罗波罗提婆与大臣罗伽婆于阿拉乌丁死后夺取德瓦吉里；库特布丁·穆巴拉克沙南征（1317年4月），诃罗波罗被擒处死。', src='enwiki;sahapedia_devagiri'))
E(ev('Siṃhaṇa II\'s conquest of Kolhapur', '僧诃那二世征服戈尔哈布尔', 'evt.invasion', 1209, 1212, [(SEU, 'party', ''), (SKH, 'affected', 'end')],
     'Siṃhaṇa II defeated the Śilāhāra Bhoja II at Khidrapur, besieged Panhala, took Bhoja captive and annexed his kingdom (by 1212; Mirashi, CII 6).', '僧诃那二世于基德拉布尔败湿罗诃罗之菩阇二世，围潘哈拉，俘菩阇并吞并其国（至迟1212年；米拉希，《印度铭文集成》第6卷）。', src='enwiki;mirashi_cii6_silahara'))
E(ev('Muhammad bin Tughlaq\'s conquest of Kampili', '穆罕默德·宾·图格鲁克征服坎皮利', 'evt.invasion', 1327, 1327, [(DEL, 'party', ''), (KMP, 'affected', 'end')],
     'After two failed expeditions, a Delhi army took Kummaṭa and Hosadurga; the royal women committed jauhar and Kampiladeva, who had sheltered the rebel Bahāuddīn Gurshasp, died with his son Kumāra Rāma.', '两次远征失败后，德里军取库马塔与霍萨杜尔加；王室妇女行焚身殉节，曾收容叛臣巴哈乌丁·古尔沙斯普之甘毗罗提婆与其子鸠摩罗·罗摩一同战死。', src='enwiki;seshat_kampili'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Deccan feudatory houses (Chalukyas of Vemulavada, Śilāhāras, Sindas, Rattas of Saundatti, Kadambas of Goa and Hangal, Nolambas, Santaras, Telugu Codas)', '德干藩属诸家（韦穆拉瓦达遮娄其、湿罗诃罗、辛达、绍恩达提之罗塔、果阿与汉加尔卡丹巴、诺兰巴、桑塔拉、泰卢固朱罗）',
   750, 1300, 'i5_v3', WCH,
   'Hereditary feudatories (mahāmaṇḍaleśvaras) of the Rāṣṭrakūṭas, Western Chalukyas, Hoysalas and Seunas, with their own troops and grants but at war with or for their overlords; the Kadambas of Goa were appointed mahāmaṇḍaleśvaras by Tailapa II and served the Seunas after 1189. No house had a lasting independent period (R1 a). '
   + ('The two Śilāhāra tests are recorded here (S158 D6 a): Aparājita of North Konkan omitted the Chalukya suzerain in his grants of 993 and 997 but his successors acknowledged the Chalukyas after c. 1010, and Bhoja II of Kolhapur bore imperial titles in a court work after the Chalukya collapse (1189) until Siṃhaṇa II took Panhala (by 1212), while using Mahāmaṇḍaleśvara in some grants (Mirashi, CII 6): independence under one king and for under about 25 years. ' if A6 else 'The Śilāhāras of North Konkan (Aparājita, c. 993–1010) and of Kolhapur (Bhoja II, c. 1189–1212) are added (S158 D6 b). ')
   + 'The Tamil members of the S151 group row (Bāṇas, Vaidumbas, Kongu Cheras, Mutharaiyar) are tested in B7b (S151 C085, recorded in S158)',
   '罗湿陀罗拘陀、西遮娄其、曷萨拉与塞乌纳之世袭藩臣（大藩臣），拥兵并赐地，然其战争皆与宗主同战或为宗主而战；果阿卡丹巴由逮罗二世任为大藩臣，1189年后事塞乌纳。无一家族有持久之独立时期（R1 a）。'
   + ('两湿罗诃罗之检验记于此（S158 D6 a）：北孔坎之阿波罗吉多于993年与997年之赐地不书遮娄其宗主，然约1010年后其继者承认遮娄其；戈尔哈布尔之菩阇二世于遮娄其崩溃（1189年）后在宫廷著作中称帝号，至僧诃那二世取潘哈拉（至迟1212年），而部分赐地仍用大藩臣之号（米拉希，《印度铭文集成》第6卷）：独立仅一王、不足约二十五年。' if A6 else '北孔坎（阿波罗吉多，约993—1010年）与戈尔哈布尔（菩阇二世，约1189—1212年）之湿罗诃罗增列（S158 D6 b）。')
   + 'S151组行中之泰米尔诸家（巴纳、韦敦巴、孔古哲罗、穆塔拉亚尔）于B7b检验（S151 C085，S158记录）', src='enwiki;mirashi_cii6_silahara')
XC('Alupa dynasty', '阿卢帕王朝', 200, 1444, 'i5_v3', CHL,
   'The Ālupas of Tulu Nadu were "local feudatories at different times" of the Kadambas, Badami Chalukyas, Rāṣṭrakūṭas, Hoysalas and Vijayanagara; Ballāla III subdued them in c. 1303. No independent period with own external action is shown (R1 a) (S151 C086, recorded in S158)',
   '图卢地区之阿卢帕“于不同时期为地方藩属”，先后事卡丹巴、巴达米遮娄其、罗湿陀罗拘陀、曷萨拉与毗奢耶那伽罗；约1303年婆罗罗三世平之。未见有自主对外行动之独立时期（R1 a）（S151 C086，S158记录）')

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested (rows in notes/review/S3-G04-flag-check.csv)
# ------------------------------------------------------------------ 10. administrations (W10): none (Delhi, Vijayanagara and other polities in the data follow)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-15)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(CHL, 'Chalukya Dynasty', 'same', 'Q1395011', 'Snapshots 555–756 (203–928 thousand km²; the polygons after 631 include Vengi); this polity is 543–753 (date_check)', '快照555—756年（20.3万至92.8万平方公里；631年后之多边形含文耆）；本政权为543—753年（date_check）')
CW(RAS, 'Rashtrakuta Dynasty', 'same', 'Q856691', f'Snapshots 755–989 (22–1,144 thousand km²; the peaks include campaign claims); this polity is 753–{RK_E} (date_check: Cliopatria runs to 989)', f'快照755—989年（2.2万至114.4万平方公里；峰值含征战所称之地）；本政权为753—{RK_E}年（date_check：Cliopatria延至989年）')
CW(WCH, 'Western Chalukya Empire', 'same', 'Q14624218', 'Snapshots 980–1187 (511–754 thousand km²); this polity is 973–1189 (date_check)', '快照980—1187年（51.1万至75.4万平方公里）；本政权为973—1189年（date_check）')
CW(HOY, 'Hoysala Kingdom', 'same', 'Q466581', f'Snapshots 1111–1351 (55–111 thousand km²); this polity is c. {HO_S}–1346 (date_check: Cliopatria starts in 1111 and runs to 1351)', f'快照1111—1351年（5.5万至11.1万平方公里）；本政权为约{HO_S}—1346年（date_check：Cliopatria始于1111年，延至1351年）')
CW(KAK, 'Kakatiya Dynasty', 'same', 'Q2086556', 'Snapshots 1177–1325 (255–298 thousand km²); this polity is 1163–1323 (date_check)', '快照1177—1325年（25.5万至29.8万平方公里）；本政权为1163—1323年（date_check）')
CW(SEU, 'Yadava Dynasty', 'same', 'Q5790', f'Snapshots 1188–1325 (447–484 thousand km²); this polity is 1187–{1313 if A5 else 1317} (date_check: Cliopatria runs to 1325)', f'快照1188—1325年（44.7万至48.4万平方公里）；本政权为1187—{1313 if A5 else 1317}年（date_check：Cliopatria延至1325年）')
CW(KMP, 'Kampili Kingdom', 'same', 'Q1446192', f'Snapshots 1285–1332 (5.4–5.8 thousand km²); this polity is c. {KM_S}–1327 (date_check)', f'快照1285—1332年（5.4千至5.8千平方公里）；本政权为约{KM_S}—1327年（date_check）')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #7 Maurya Empire
RSRC = {CHL: 'enwiki', ECH: 'enwiki;ei31_eastern_chalukya', RAS: 'enwiki', WCH: 'enwiki', HOY: 'enwiki;srikanta_sastri_hoysala', KAL: 'enwiki', KAK: 'enwiki', SEU: 'enwiki;sahapedia_devagiri', KMP: 'enwiki;seshat_kampili'}
for k in (SNK, SKH):
    if k:
        RSRC[k] = 'enwiki;mirashi_cii6_silahara'
if ECR:
    RSRC[ECR] = 'enwiki;ei21_ei30_vengi'
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(RATE[pid]), (pid, len(rows), len(RATE[pid]))
    for (sid, s, e), gr in zip(rows, RATE[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE, **f)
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
print('S158 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
