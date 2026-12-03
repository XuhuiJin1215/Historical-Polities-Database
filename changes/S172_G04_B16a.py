"""S172 — S3-G04-B16a: the successor states, 1656–1839. PROPOSED 2026-11-16.
Report notes/sessions/2026-11-16-S172-G04-B16a.md. Template: changes/S171_G04_B15b.py. South Asia Rules R1–R7 a (standards v1.49).

Batch (B16 split by Xuhui under W6, 2026-11-16: the Hindu Kush tests go to B16b): the Maratha Empire (P00847), the Nawabs of Bengal
(P01389), Oudh (P00872), Hyderabad (P00874), Nagpur (P01395), the Sikh Confederacy (P01392), Gwalior (P01393), Indore (P01394) and the
Sikh Empire (P00911); adds from the S151 screening: Banda Singh Bahadur's state (C161), Rohilkhand (C162), Bharatpur (C164), Patiala
(C166), the Kalhoras (C167), the Talpurs (C168), Kalat (C169), Bahawalpur (C171); tests: Kolhapur and Sawantwadi (C172), Janjira
(C173), Benares (C165), Farrukhabad (C163); crosswalk C182; administrations (W10).

Switches (recommendation first; see the report):
  D1 Maratha start: 'a' 1656 (Javali; own wars and the Bijapur peace of 1662), with a dependency gap 1665–1670 (Treaty of Purandar:
     Mughal vassal and mansabdar, R2 a) | 'b' 1674 (the coronation, the legacy start).
  D2 Bharatpur start: 'a' 1745 (Suraj Mal's war at Chandaus, the house's first war on its own account) | 'b' 1722 (Badan Singh, an ally
     and dependant of Jai Singh II of Amber).
  D3 Bharatpur end: 'a' 1826 (the Company stormed Bharatpur and installed Balwant Singh: R7 a, T2) | 'b' 1805 (the peace after Lake's
     siege: guarantee and indemnity, the screening's date).
  D4 Gwalior end: 'a' 1817 (Treaty of Gwalior; legacy) | 'b' 1804 (Treaty of Burhanpur: a subsidiary force by the text).
  D5 Bahawalpur end: 'a' 1838 (the treaty of subordinate co-operation, barring dealings with other states: R7 a, T1) | 'b' 1833 (the
     first treaty, on the Indus traffic).
  D6 Kalhora start: 'a' c. 1720 (Noor Muhammad's succession, the first hereditary one, after Aurangzeb's death) | 'b' 1701 (Yar
     Muhammad made subahdar of upper Sindh under Aurangzeb).
  D7 Rohilkhand start: 'a' 1748 (Ali Mohammed Khan's return and independent rule) | 'b' 1737 with a gap 1745–1748 (his capture by the
     emperor and the governorship of Sirhind).
  D8 Kolhapur (C172 test): 'a' added, 1710–1812, a member of the Maratha state from the Treaty of Warna (1731) | 'b' recorded as `defer`.

Run from the repo root:  python changes/S172_G04_B16a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8')
SW = {k: os.environ.get(f'S172_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7, A8 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S172')
DATE = '2026-11-16'
W = 'enwiki'
SA = 'reg.south_asia'
MAR, BEN, OUD, HYD, NAG, SCF, GWA, IND, SKE = 'P00847', 'P01389', 'P00872', 'P00874', 'P01395', 'P01392', 'P01393', 'P01394', 'P00911'
LEGACY = [MAR, BEN, OUD, HYD, NAG, SCF, GWA, IND, SKE]
MUGHAL, DURR, IRAN, UK, DOM, PAK, MYS, BIJ, KUM, JAMMU, KANGRA = ('P00782', 'P00883', 'P00879', 'P00859', 'P01122', 'P01123', 'P00690',
                                                                'P00751', 'P01746', 'P01749', 'P01748')
TAG = ('S3-G04-B16a (S172): ', 'S3-G04-B16a（S172）：')
EBM = 'eb1911_successor_states'
CLIO = 'cliopatria'
MAR_S = 1656 if A1 else 1674
BHA_S = 1745 if A2 else 1722
BHA_E = 1826 if A3 else 1805
GWA_E = 1817 if A4 else 1804
BAH_E = 1838 if A5 else 1833
KAL_S = 1720 if A6 else 1701
ROH_S = 1748 if A7 else 1737

# ------------------------------------------------------------------ sources
EB = 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/'
d.add_source(EBM, 'Encyclopaedia Britannica, 11th ed. (1911), "Mahrattas", "Sivaji", "Bharatpur", "Bahawalpur", "Kolhapur", "Kalat", "Patiala", "Janjira", "Rampur", "Rohilla", "Sind", "Khairpur", "Gwalior", "Indore", "Punjab", "Benares", "Ranjit Singh", "Nana Farnavis" (read at en.wikisource)',
             EB + 'Mahrattas', DATE,
             'Read: Sivaji — son of Shahji, a jagirdar of Bijapur; opposed in turn Bijapur and the Mughals; killed Afzal Khan (1659); arrested at the Mughal court (1666), escaped, assumed the title of raja and coined money; died 5 April 1680. Mahrattas — Kolhapur, a younger branch of Sivaji\'s family, "independent respecting internal administration, and making war or peace with their neighbours", owned allegiance to the peshwa as head of the Mahratta race; the peshwa obtained the sanction of his nominal sovereign at Satara for every important act. Bharatpur — Suraj Mall built Dig and Kumbher (1730), received the title of raja (1756), left the Mahratta army before Panipat; offensive and defensive treaty with the Company (1803); helped Holkar (1804); Lake\'s four failed assaults; treaty of 17 April 1805 "guaranteed the raja\'s territory" for an indemnity of £200,000; Combermere stormed Bharatpur (18 January 1826) and installed an infant son of the former raja; area 1982 sq. m. Bahawalpur — Daudputra nawabs; "established its independence of the Afghans towards the end of the 18th century, and made a treaty with the British in 1838"; area 15,918 sq. m. Kolhapur — area 3165 sq. m.; British expeditions against its piracy (1765, 1792). Kalat — Mehrab Khan killed in the storming of the town by British troops (1839). Patiala — "founded by a Sikh chieftain about 1763, and came under British protection, with the other cis-Sutlej states, in 1809"; area 5412 sq. m. Janjira — the Sidi chiefs, admirals of the Deccan sultans; "did not come under direct subordination to the British until 1870". Rampur — Faiz-ullah Khan allowed to keep Rampur after the Rohillas were subjugated by the nawab of Oudh with Warren Hastings\' force. Sind — the Kalhoras, then the Talpurs (Baluch) as mirs at Hyderabad; the treaty of 1838–1839 forced on the mirs (tribute to Shah Shuja, Bukkur fort surrendered, steam flotilla on the Indus); loss of independence in 1842–1843. Khairpur — tribute to Kabul withheld from about 1813; separate treaty of 1832. Gwalior — the treaty of Burhanpur: a subsidiary force paid from ceded revenue; the treaty of Gwalior (1817) and that of 1818. Indore — Tulsi Bai\'s regency to 1817; after Mehidpur (1818) the state acknowledged the British protectorate. Punjab — the Treaty of Lahore (9 March 1846), a British force left at Lahore at the durbar\'s request, and a resident to guide and control the council of regency (December 1846).')
d.add_source(CLIO, 'Cliopatria (Seshat Global History Databank), polities-only release v0.21, CC BY 4.0', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE,
             'Polygons checked for the batch: Maratha Empire (1677–1845), Nawabs of Bengal (1718–1761), Nawab of Awadh (1727–1802), Hyderabad State (1727–1947), Sikh Confederacy (1762–1806), Sikh Empire (1799–1848), Sikhs (1709–1717), Talpur Dynasty (1820–1894); none for Rohilkhand, Bharatpur, Patiala, the Kalhoras, Kalat, Bahawalpur, Kolhapur, Gwalior, Indore or Nagpur.') if not any(s['source_id'] == CLIO for s in d.t['sources']) else None
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
NEWPL = [('place.murshidabad', 'Murshidabad', '穆尔希达巴德', 'Murshidabad', '穆尔希达巴德', 'IND', '24.18', '88.27', 'Q1017175',
          'Capital of the Nawabs of Bengal from Murshid Quli Khan', '自穆尔希德·库利汗起孟加拉纳瓦卜之都城'),
         ('place.patiala', 'Patiala', '帕蒂亚拉', 'Patiala', '帕蒂亚拉', 'IND', '30.34083', '76.40111', 'Q208162',
          'Founded by Ala Singh around the Qila Mubarak (1763)', '阿拉·辛格围绕穆巴拉克堡所建（1763年）'),
         ('place.hyderabad_sindh', 'Hyderabad (Sindh)', '海得拉巴（信德）', 'Hyderabad, Pakistan', '海得拉巴（巴基斯坦）', 'PAK', '25.37917', '68.36833', 'Q1640079',
          'Founded by Ghulam Shah Kalhoro (1768) on the site of Neroon Kot; seat of the Talpur mirs', '古拉姆·沙·卡尔霍罗建于内伦科特旧址（1768年）；塔尔普尔诸米尔之驻地'),
         ('place.kalat', 'Kalat', '卡拉特', 'Kalat, Balochistan', '卡拉特（俾路支斯坦）', 'PAK', '29.03', '66.589', 'Q2581527',
          'The Miri citadel of the khans of Kalat', '卡拉特诸汗之米里城堡'),
         ('place.bahawalpur', 'Bahawalpur', '巴哈瓦尔布尔', 'Bahawalpur', '巴哈瓦尔布尔', 'PAK', '29.39556', '71.68361', 'Q318156',
          'Founded by Bahawal Khan I (1748)', '巴哈瓦尔汗一世所建（1748年）'),
         ('place.kolhapur', 'Kolhapur (Karvir)', '戈尔哈布尔', 'Kolhapur', '戈尔哈布尔', 'IND', '16.69167', '74.23333', 'Q209698',
          'Seat of the Kolhapur Bhonsles from 1782', '1782年起戈尔哈布尔蓬斯勒家族之驻地'),
         ('place.panhala', 'Panhala', '本哈拉', 'Panhala', '本哈拉', 'IND', '16.82', '74.12', 'Q2719424',
          'Hill fort, seat of Tarabai and the Kolhapur rajas until 1782', '山堡，塔拉巴伊与戈尔哈布尔诸罗阇之驻地，至1782年'),
         ('place.gwalior', 'Gwalior (Lashkar)', '瓜廖尔（拉什卡尔）', 'Gwalior', '瓜廖尔', 'IND', '26.2125', '78.1775', 'Q158467',
          'Daulat Rao Scindia\'s camp (lashkar) below Gwalior Fort, his capital from 1810', '道拉特·拉奥·辛迪亚于瓜廖尔堡下之营地（拉什卡尔），1810年起为其都城'),
         ('place.indore', 'Indore', '印多尔', 'Indore', '印多尔', 'IND', '22.71861', '75.855', 'Q66616',
          'Seat of Malhar Rao Holkar\'s assignment in Malwa', '马尔哈尔·拉奥·霍尔卡于马尔瓦之封地驻所')]
for pid_, en, zh, men, mzh, ctry, lat, lon, qid, nen, nzh in NEWPL:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=ctry, source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, wikidata=qid)
for pid_, en, zh, men, mzh, ctry, lat, lon, nen, nzh in [
        ('place.rajgad', 'Rajgad', '拉杰加德', 'Rajgad Fort, Pune district', '拉杰加德堡（浦那县）', 'IND', '18.246', '73.682', 'Shivaji\'s first capital, a hill fort south-west of Pune (hand point, approximate)', '希瓦吉之首个都城，浦那西南之山堡（手定坐标，约略）'),
        ('place.raigad', 'Raigad', '赖加德', 'Raigad Fort, Raigad district', '赖加德堡（赖加德县）', 'IND', '18.234', '73.44', 'Hill fort where Shivaji was crowned (1674); capital until 1689 (hand point, approximate)', '希瓦吉加冕之山堡（1674年）；至1689年为都城（手定坐标，约略）'),
        ('place.satara', 'Satara', '萨塔拉', 'Satara', '萨塔拉', 'IND', '17.68', '74', 'Seat of the Chhatrapatis from 1699 (Ajinkyatara fort) (hand point, approximate)', '1699年起贾特拉帕蒂之驻地（阿金基亚塔拉堡）（手定坐标，约略）'),
        ('place.faizabad', 'Faizabad', '法扎巴德', 'Faizabad (Ayodhya district)', '法扎巴德（阿约提亚县）', 'IND', '26.78', '82.14', 'Seat of the nawabs of Oudh until Asaf ud-Daula moved to Lucknow (1775) (hand point, approximate)', '奥德纳瓦卜之驻地，至阿萨夫·乌德·道拉迁勒克瑙（1775年）（手定坐标，约略）'),
        ('place.lohgarh', 'Lohgarh', '洛加尔', 'Lohgarh, Yamunanagar district', '洛加尔（亚穆纳讷格尔县）', 'IND', '30.38', '77.24', 'Banda Singh Bahadur\'s fort in the Shivalik foothills (hand point, approximate)', '班达·辛格·巴哈杜尔于西瓦利克山麓之堡（手定坐标，约略）'),
        ('place.aonla', 'Aonla', '奥恩拉', 'Aonla, Bareilly district', '奥恩拉（巴雷利县）', 'IND', '28.28', '79.16', 'Ali Mohammed Khan\'s capital (hand point, approximate)', '阿里·穆罕默德汗之都城（手定坐标，约略）'),
        ('place.bareilly', 'Bareilly', '巴雷利', 'Bareilly', '巴雷利', 'IND', '28.36', '79.42', 'Seat of Hafiz Rahmat Khan (hand point, approximate)', '哈菲兹·拉赫马特汗之驻地（手定坐标，约略）'),
        ('place.bharatpur', 'Bharatpur', '珀勒德布尔', 'Bharatpur', '珀勒德布尔', 'IND', '27.22', '77.49', 'Lohagarh fort of the Jat rajas, with the palaces of Deeg (hand point, approximate)', '贾特诸罗阇之洛哈加尔堡，兼迪格诸宫（手定坐标，约略）'),
        ('place.khudabad', 'Khudabad', '胡达巴德', 'Khudabad, Dadu district', '胡达巴德（达杜县）', 'PAK', '26.76', '67.74', 'Capital of the Kalhoras until Hyderabad (1768) (hand point, approximate)', '卡尔霍拉之都城，至迁海得拉巴（1768年）（手定坐标，约略）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=ctry, source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon)
d.set_term('places', 'place.amritsar', source=W, reason='coordinates and QID from the enwiki API ("Amritsar")', lat='31.64', lon='74.86', wikidata='Q48403')
d.set_term('places', 'place.maheshwar', source=W, reason='coordinates and QID from the enwiki API ("Maheshwar")', lat='22.11', lon='75.35', wikidata='Q1023674')
for lid, en, zh, par, iso, glot in [('lang.balochi', 'Balochi', '俾路支语', 'lang.iranian', 'bal', ''), ('lang.brahui', 'Brahui', '布拉灰语', 'lang.dravidian', 'brh', 'brah1256'),
                                    ('lang.saraiki', 'Saraiki', '西莱基语', 'lang.indo_aryan', 'skr', 'sera1259'), ('lang.braj', 'Braj Bhasha', '布拉吉语', 'lang.indo_aryan', 'bra', 'braj1242')]:
    d.add_term('languages', id=lid, en=en, zh=zh, parent=par, level='language', iso639_3=iso, glottocode=glot, source=W)
for eid, en, zh, par, nen, nzh in [
        ('eth.jat', 'Jat', '贾特人', 'eth.indo_aryan', 'The Jat peasant clans of the Punjab, Haryana and the Braj country', '旁遮普、哈里亚纳与布拉吉地区之贾特农民诸氏族'),
        ('eth.baloch', 'Baloch', '俾路支人', 'eth.iranian_peoples', 'The Baloch tribes of Balochistan and Sindh', '俾路支斯坦与信德之俾路支诸部落'),
        ('eth.brahui', 'Brahui', '布拉灰人', 'eth.dravidian_peoples', 'The Brahui tribes of the Kalat highlands', '卡拉特高原之布拉灰诸部落')]:
    d.add_term('ethnic_groups', id=eid, en=en, zh=zh, parent=par, level='people', note_en=nen, note_zh=nzh, source=W)
d.add_term('titles', id='title.peshwa', en='Peshwa', zh='佩什瓦', gender='m', source=W,
           note_en='Chief minister of the Maratha Chhatrapati, hereditary in the Bhat family from 1713 and the effective ruler from 1749', note_zh='马拉塔贾特拉帕蒂之首相，1713年起由巴特家族世袭，1749年起为实际统治者')

# ------------------------------------------------------------------ 1. names and polity fields of the legacy polities
d.set_polity(MAR, enwiki='Maratha Empire', wikidata='Q83618', source=W)
d.add_name(MAR, 'alternative', 'Maratha Confederacy', '马拉塔邦联', start=1761, end=1802, source=W,
           note_en='The Peshwa\'s state with the confederate chiefs (Scindia, Holkar, Bhonsle, Gaekwad) after Panipat', note_zh='帕尼帕特之后佩什瓦之国与诸邦联首领（辛迪亚、霍尔卡、蓬斯勒、盖克瓦德）')
d.set_polity(BEN, enwiki='Nawabs of Bengal', wikidata='Q2637089', source=W)
d.add_name(BEN, 'alternative', 'Nawabate of Bengal', '孟加拉纳瓦卜国', source=W, note_en='The hereditary nawabs of Bengal, Bihar and Orissa (enwiki "Nawabs of Bengal")', note_zh='孟加拉、比哈尔与奥里萨之世袭纳瓦卜（英文维基“孟加拉纳瓦卜”）')
d.set_polity(OUD, enwiki='Oudh State', wikidata='Q18129046', source=W)
d.add_name(OUD, 'alternative', 'Awadh', '阿瓦德', source=W, note_en='The Hindustani name of the province; "Oudh" is the British spelling', note_zh='该省之印度斯坦语名；“奥德”为英国拼法')
d.set_polity(HYD, enwiki='Hyderabad State', wikidata='Q1240096', source=W)
d.set_polity(NAG, enwiki='Kingdom of Nagpur', wikidata='Q4311709', source=W)
d.set_polity(SCF, enwiki='Sikh Confederacy', wikidata='Q2578028', source=W)
d.set_polity(GWA, enwiki='Gwalior State', wikidata='Q1557792', source=W)
d.set_polity(IND, enwiki='Indore State', wikidata='Q716890', source=W)
d.set_polity(SKE, enwiki='Sikh Empire', wikidata='Q83572', present_day_codes='PAK;IND', source=W)

# ------------------------------------------------------------------ 2. spans of the legacy polities
def snote(pid, no, src, en, zh, cert='probable', sp=None, ep=None, tag=True, **kw):
    if sp is not None:
        kw['start_precision'] = sp
    if ep is not None:
        kw['end_precision'] = ep
    d.set_span(pid, no, certainty=cert, source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), **kw)
# --- Maratha Empire
MT = TIER('A', 'the Marathi bakhars and the Peshwa daftar (the Peshwa\'s revenue and state papers at Pune), the Mughal chronicles, and the Company\'s and European factory records.',
          '马拉地语编年（巴喀尔）与佩什瓦档案（浦那之佩什瓦岁入与国务文书），莫卧儿编年，及公司与欧洲商馆记录。')
MAR_END_EN = ('to Yashwant Rao Holkar\'s victory at Poona (October 1802) and the Treaty of Bassein (31 December 1802), by which Baji Rao II accepted a Company subsidiary force and agreed to make no treaty with any other power (R7 a, T1); the confederates continued on their own (Gwalior, Indore, Nagpur). Nominal end: 1818 (Baji Rao II\'s war of 1817–1818 and his surrender; the Satara state of Pratap Singh under the Company to 1848).')
MAR_END_ZH = ('至亚什万特·拉奥·霍尔卡浦那之胜（1802年10月）与《巴塞因条约》（1802年12月31日）止：巴吉·拉奥二世接受公司之附属军，并约定不与他国缔约（R7 a，T1）；诸邦联首领各自延续（瓜廖尔、印多尔、那格浦尔）。名义终止：1818年（巴吉·拉奥二世1817—1818年之战及其投降；普拉塔普·辛格之萨塔拉国在公司之下延至1848年）。')
if A1:
    d.set_span(MAR, 1, start=1656, end=1802, start_precision='circa', end_precision='exact', source=W)
    d.add_gap(MAR, last_year=1665, resume_year=1670, source=W, reason_en='Treaty of Purandar: Mughal vassalage and mansab (R2 a), to the renewed war of 1670', reason_zh='《普兰达尔条约》：臣属莫卧儿并受曼萨卜（R2 a），至1670年再战')
    snote(MAR, 1, W + ';' + EBM,
          'the Maratha state of Shivaji, counted from 1656, when Shivaji, son of Shahji, a jagirdar of Bijapur, killed Chandrarao More and seized Javali, and made war on his own account against Bijapur (Afzal Khan killed at Pratapgad, 1659; EB 1911) and the Mughals (the sack of Surat, 1664), with a peace in which Bijapur ceded him the Konkan forts (1662) (S172 D1 a), to the Treaty of Purandar (11 June 1665), by which he ceded 23 forts, became a Mughal vassal bound to serve "whenever and wherever required" and sent his son Sambhaji into the imperial service as a mansabdar of 5,000 (R2 a). Nominal start: 1645 (Shivaji\'s first forts, Torna and Rajgad, taken while a Bijapur jagirdar). ' + MT[0],
          '希瓦吉之马拉塔国，自1656年起计：比贾布尔贾吉达尔沙吉之子希瓦吉杀昌德拉劳·莫雷，取贾瓦利，并自主与比贾布尔（1659年于普拉塔普加德杀阿夫扎尔汗；《大英百科全书》1911年版）及莫卧儿（1664年洗劫苏拉特）交战，1662年和约中比贾布尔割让康坎诸堡予之（S172 D1 a）；至《普兰达尔条约》（1665年6月11日）止：割23堡，成为须“随时随地”效力之莫卧儿藩属，并遣其子桑巴吉入帝国任五千曼萨卜达尔（R2 a）。名义起始：1645年（希瓦吉为比贾布尔贾吉达尔时取托尔纳与拉杰加德诸堡）。' + MT[1],
          cert='probable', sp='circa', ep='exact')
    snote(MAR, 2, W + ';' + EBM,
          'After a dependency gap (1665–1670: Shivaji a Mughal vassal under the Treaty of Purandar, serving against Bijapur (1665–1666), arrested at Agra and escaped (1666), titled Raja by Aurangzeb (1668), with Sambhaji\'s contingent in Mughal service in the Deccan; R2 a), the war with the Mughals resumed (1670) and Shivaji recovered most of the ceded forts, was crowned Chhatrapati at Raigad (1674) and conquered Gingee and Vellore (1677–1678); Sambhaji\'s war with Aurangzeb and his execution (1689), the defence under Rajaram at Gingee and Tarabai\'s regency, Shahu\'s return and the split with Kolhapur (1707–1710), the Mughal sanads for chauth and sardeshmukhi (1719), Baji Rao\'s victories over the Nizam (Palkhed 1728, Bhopal 1737) and the raid on Delhi (1737), the Peshwa\'s rule in the Chhatrapati\'s name after Shahu\'s death (1749; the Sangola agreement, 1750), Attock (1758) and the defeat at Panipat (1761), Madhavrao\'s recovery, the confederacy of the Peshwa with Scindia, Holkar, Bhonsle and Gaekwad, the First Anglo-Maratha War (Treaty of Salbai, 1782) and Kharda (1795), ' + MAR_END_EN + ' ' + MT[0],
          '经依附中断（1665—1670年：希瓦吉依《普兰达尔条约》为莫卧儿藩属，随征比贾布尔（1665—1666年），于阿格拉被拘而脱逃（1666年），奥朗则布封以罗阇号（1668年），桑巴吉之军在德干为莫卧儿效力；R2 a）后，1670年与莫卧儿再战，希瓦吉收复所割诸堡之大部，1674年于赖加德加冕为贾特拉帕蒂，1677—1678年征服金吉与韦洛尔；桑巴吉与奥朗则布之战及其被处死（1689年），拉贾拉姆于金吉坚守与塔拉巴伊摄政，沙胡归来与戈尔哈布尔分立（1707—1710年），莫卧儿授征收乔特与萨尔德什穆基之敕令（1719年），巴吉·拉奥胜尼扎姆（帕尔凯德1728年、博帕尔1737年）并袭德里（1737年），沙胡卒后佩什瓦以贾特拉帕蒂之名执政（1749年；1750年桑戈拉协议），阿托克（1758年）与帕尼帕特之败（1761年），马达夫拉奥之复兴，佩什瓦与辛迪亚、霍尔卡、蓬斯勒及盖克瓦德之邦联，第一次英马战争（1782年《萨尔拜条约》）与卡尔达之战（1795年），' + MAR_END_ZH + MT[1],
          cert='probable', sp='exact', ep='exact', tag=False)
else:
    d.set_span(MAR, 1, start=1674, end=1802, start_precision='exact', end_precision='exact', source=W)
    snote(MAR, 1, W + ';' + EBM,
          'the Maratha kingdom, counted from Shivaji\'s coronation as Chhatrapati at Raigad (1674; S172 D1 b), through Sambhaji\'s war with Aurangzeb and his execution (1689), the defence under Rajaram and Tarabai, Shahu\'s return and the split with Kolhapur (1707–1710), the Mughal sanads (1719), Baji Rao\'s victories over the Nizam and the raid on Delhi (1737), the Peshwa\'s rule in the Chhatrapati\'s name after 1749, the defeat at Panipat (1761), the confederacy and the First Anglo-Maratha War (Salbai, 1782), ' + MAR_END_EN + ' Nominal start: 1656 (Javali and Shivaji\'s own wars against Bijapur and the Mughals, before the Treaty of Purandar, 1665). ' + MT[0],
          '马拉塔王国，自希瓦吉于赖加德加冕为贾特拉帕蒂（1674年；S172 D1 b）起计；经桑巴吉与奥朗则布之战及其被处死（1689年），拉贾拉姆与塔拉巴伊之坚守，沙胡归来与戈尔哈布尔分立（1707—1710年），莫卧儿敕令（1719年），巴吉·拉奥胜尼扎姆并袭德里（1737年），1749年后佩什瓦以贾特拉帕蒂之名执政，帕尼帕特之败（1761年），邦联与第一次英马战争（1782年萨尔拜），' + MAR_END_ZH + '名义起始：1656年（《普兰达尔条约》（1665年）以前之贾瓦利及希瓦吉自主对比贾布尔与莫卧儿之战）。' + MT[1],
          cert='probable', sp='exact', ep='exact')
# --- Nawabs of Bengal
BT = TIER('A', 'the Persian chronicles (Riyaz-us-Salatin, Siyar-ul-Mutaqherin), the Mughal farmans and the records of the English, Dutch and French companies in Bengal.', '波斯文编年（《列王园》《近代人物志》），莫卧儿敕令，及英、荷、法公司在孟加拉之记录。')
snote(BEN, 1, W,
      'the hereditary nawabs of Bengal, Bihar and Orissa, counted from 1717, when Murshid Quli Khan, diwan of Bengal since 1700, was made subahdar by Farrukhsiyar and held the nizamat and the diwani together at Murshidabad, remitting tribute to Delhi but ruling and passing on the province without imperial choice (his son-in-law Shuja-ud-Din, 1727), through Alivardi Khan\'s usurpation after Giria (1740), the Maratha invasions and the cession of Orissa\'s chauth (1742–1751), to the battle of Plassey (23 June 1757), after which the Company installed Mir Jafar, a ruler of its choice (R7 a, T2/V1). Nominal end: 1880 (the Company-installed nawabs, the Company\'s diwani from 1765, and the title replaced by Nawab of Murshidabad). ' + BT[0],
      '孟加拉、比哈尔与奥里萨之世袭纳瓦卜，自1717年起计：1700年起任孟加拉迪万之穆尔希德·库利汗经法鲁克锡亚尔授为省督，于穆尔希达巴德兼掌尼扎马特与迪瓦尼，向德里纳贡，然统治并传袭该省无须帝国选立（1727年传其婿舒贾丁）；经吉里亚之战后阿里瓦尔迪汗篡位（1740年），马拉塔入侵并割奥里萨之乔特（1742—1751年），至普拉西之战（1757年6月23日）止，其后公司立其所选之米尔·贾法尔（R7 a，T2/V1）。名义终止：1880年（公司所立诸纳瓦卜，1765年起公司掌迪瓦尼，此号改为穆尔希达巴德纳瓦卜）。' + BT[1],
      cert='probable', sp='exact', ep='exact')
# --- Oudh
OT = TIER('A', 'the Persian chronicles of the nawabs (Imad-us-Saadat), the Mughal records and the Company\'s treaties and residency papers at Lucknow.', '纳瓦卜之波斯文编年（《幸福之柱》），莫卧儿记录，及公司之条约与勒克瑙驻扎官文书。')
d.set_span(OUD, 1, end=1798, start_precision='exact', end_precision='exact', source=W)
snote(OUD, 1, W,
      'the hereditary nawabs of Awadh, counted from 1722, when Saadat Khan Burhan-ul-Mulk was made governor of Awadh and founded the dynasty at Faizabad, through his nephew and son-in-law Safdar Jang (1739–1754), Mughal wazir from 1748, Shuja-ud-Daula\'s defeat with the emperor at Buxar (1764) and the Treaty of Allahabad (1765), the conquest of Rohilkhand with Company troops (1774), and Asaf-ud-Daula\'s court at Lucknow (from 1775), to January 1798, when Sir John Shore deposed Wazir Ali Khan and installed Saadat Ali Khan II under a treaty that raised the subsidiary force and barred correspondence with foreign powers (R7 a, T1 and T2). Nominal end: 1856 (the Treaty of 1801 ceded half the state; a kingdom from 1819; annexed by the Company in 1856). ' + OT[0],
      '阿瓦德之世袭纳瓦卜，自1722年起计：萨阿达特汗·布尔汉·穆尔克受任阿瓦德总督，于法扎巴德开创王朝；经其甥兼婿萨夫达尔·姜（1739—1754年，1748年起任莫卧儿首相），舒贾·乌德·道拉随皇帝败于巴克萨尔（1764年）与《安拉阿巴德条约》（1765年），借公司军征服罗希尔坎德（1774年），及阿萨夫·乌德·道拉之勒克瑙宫廷（1775年起），至1798年1月止：约翰·肖尔爵士废瓦齐尔·阿里汗，立萨阿达特·阿里汗二世，所订条约增附属军并禁其与外国通信（R7 a，T1与T2）。名义终止：1856年（1801年条约割半；1819年起称王国；1856年为公司吞并）。' + OT[1],
      cert='probable', sp='exact', ep='exact')
# --- Hyderabad
HT = TIER('A', 'the Persian chronicles of the Asaf Jahi court, the Maratha and Mughal records and the French and English company papers of the Carnatic wars.', '阿萨夫·贾希宫廷之波斯文编年，马拉塔与莫卧儿记录，及卡纳蒂克战争之法英公司文书。')
snote(HYD, 1, W,
      'the state of the Asaf Jahi nizams of the Deccan, counted from 1724, when Nizam-ul-Mulk Asaf Jah I, viceroy of the Deccan, defeated the imperial governor Mubariz Khan at Shakar Kheda and ruled the six Deccan subahs from Aurangabad on his own account, through the defeats by Baji Rao (Palkhed 1728, Bhopal 1737), the succession wars with French and English backing (1748–1762), Nizam Ali Khan\'s reign and the move to Hyderabad (1763), and the defeat by the Marathas at Kharda (1795), to the subsidiary treaty of 1 September 1798 (R7 a, T1), which disbanded the French corps and placed a Company force and the Company\'s control of foreign relations at Hyderabad. Nominal end: 1948 (the princely state annexed by India after Operation Polo). ' + HT[0],
      '德干阿萨夫·贾希诸尼扎姆之国，自1724年起计：德干总督尼扎姆·穆尔克·阿萨夫·贾一世于沙卡尔凯达击败帝国总督穆巴里兹汗，自奥兰加巴德自主统治德干六省；经败于巴吉·拉奥（帕尔凯德1728年、博帕尔1737年），法英各有支持之继承战争（1748—1762年），尼扎姆·阿里汗之治与迁都海得拉巴（1763年），及卡尔达败于马拉塔（1795年），至1798年9月1日附属条约（R7 a，T1）止：解散法国兵团，公司军驻海得拉巴并掌其外交。名义终止：1948年（土邦经“北极星行动”为印度吞并）。' + HT[1],
      cert='probable', sp='exact', ep='exact')
# --- Nagpur
NT = TIER('A', 'the Marathi records of the Bhonsle court, the Peshwa daftar, and the Company\'s treaties and residency papers at Nagpur (from 1799).', '蓬斯勒宫廷之马拉地语记录，佩什瓦档案，及公司之条约与那格浦尔驻扎官文书（1799年起）。')
d.set_span(NAG, 1, end=1816, start_precision='exact', end_precision='exact', source=W)
snote(NAG, 1, W,
      'the kingdom of the Bhonsles of Nagpur, a member of the Maratha state (I5, v1.12), counted from 1739, when Raghuji I Bhonsle took Nagpur from its Gond rulers and made his own wars (the Bengal campaigns, ended by the cession of Orissa\'s revenue by Alivardi Khan, 1751; Chanda, Chhattisgarh and Sambalpur), through the sack of Nagpur by the Peshwa and the Nizam (1765), Mudhoji\'s regency for Raghuji II (1772–1788), the defeats at Assaye and Argaon and the Treaty of Deogaon (1803: Cuttack and western Berar ceded, a resident and British arbitration), to the subsidiary treaty of 27 May 1816, by which the regent Appa Sahib accepted a Company subsidiary force and the Company\'s control of his foreign relations (R7 a, T1; the war of November 1817 lasted weeks and ended at Sitabuldi: no recovery). Nominal end: 1853 (Raghuji III, installed by the Company in 1818, died without an heir and the kingdom was annexed under the doctrine of lapse). ' + NT[0],
      '那格浦尔蓬斯勒家族之王国，马拉塔国之成员（I5，v1.12），自1739年起计：拉古吉一世·蓬斯勒自贡德统治者手中取那格浦尔并自主征战（孟加拉之役，1751年以阿里瓦尔迪汗割让奥里萨岁入告终；昌达、恰蒂斯加尔与桑巴尔普尔）；经佩什瓦与尼扎姆洗劫那格浦尔（1765年），穆德霍吉为拉古吉二世摄政（1772—1788年），阿萨耶与阿尔冈之败及《德奥冈条约》（1803年：割卡塔克与西贝拉尔，设驻扎官并接受英国仲裁），至1816年5月27日附属条约止：摄政阿帕·萨希布接受公司附属军并由公司掌其外交（R7 a，T1；1817年11月之战仅数周，终于西塔布尔迪：无复兴）。名义终止：1853年（1818年公司所立之拉古吉三世无嗣而卒，王国依“无嗣失权”原则被吞并）。' + NT[1],
      cert='probable', sp='exact', ep='exact')
# --- Sikh Confederacy
ST = TIER('A', 'the gurmatas of the Sarbat Khalsa, the misl chiefs\' coins (struck from 1765) and the Persian, Afghan and Company accounts (Forster 1783, Browne 1788).', '萨尔巴特·卡尔萨之决议，诸米斯尔首领之钱币（1765年起铸），及波斯、阿富汗与公司记述（福斯特1783年，布朗1788年）。')
snote(SCF, 1, W,
      'the confederacy of the Sikh misls, counted from the gurmata of the Sarbat Khalsa at Amritsar (1748) that organised the jathas into misls with a common army, the Dal Khalsa, which met twice a year and acted together towards other states (I5, v1.12; the misls are not recorded separately), through the wars with Ahmad Shah Durrani (the Vadda Ghalughara, 1762; Sirhind, 1764; Lahore taken and coins struck in the Gurus\' name, 1765) and the misl chiefs\' rule over the Punjab and raids into the Doab and Delhi (1783), to 7 July 1799, when Ranjit Singh of the Sukerchakia misl took Lahore (the Sikh Empire). ' + ST[0],
      '锡克诸米斯尔之邦联，自阿姆利则萨尔巴特·卡尔萨之决议（1748年）起计：该决议将诸军团编为米斯尔，并设共同军队“达尔·卡尔萨”，每年两会，对外共同行动（I5，v1.12；诸米斯尔不另行记录）；经与艾哈迈德·沙·杜兰尼之战（1762年大屠杀；1764年锡尔欣德；1765年取拉合尔并以诸古鲁之名铸币）及诸米斯尔首领统治旁遮普、袭掠河间地与德里（1783年），至1799年7月7日苏克查基亚米斯尔之兰吉特·辛格取拉合尔（锡克帝国）止。' + ST[1],
      cert='probable', sp='exact', ep='exact')
# --- Gwalior
GT_ = TIER('A', 'the Scindia papers and the Peshwa daftar, the Mughal court records of Shah Alam II, and the Company\'s treaties and despatches.', '辛迪亚档案与佩什瓦档案，沙·阿拉姆二世之莫卧儿宫廷记录，及公司之条约与函报。')
GWA_END_EN = ('to the Treaty of Gwalior (5 November 1817), by which Daulat Rao promised his co-operation against the Pindaris and accepted British control of his relations with the Rajput states (I2); the Treaty of Burhanpur (1804) had provided a subsidiary force paid from ceded revenue, but in 1805 Gohad and Gwalior were restored and the Company bound itself to make no treaties with the Rajput chiefs tributary to Scindia, and Scindia kept his own wars and policy (Chanderi annexed, 1811; the Pindaris) (S172 D4 a). Nominal end: 1948 (the princely state merged into Madhya Bharat).'
              if A4 else 'to the Treaty of Burhanpur (27 February 1804), by which Daulat Rao agreed to maintain a Company subsidiary force paid from ceded revenue after the treaty of Surji-Anjangaon (30 December 1803) had taken his lands between the Jumna and the Ganges and barred him from employing Europeans (R7 a, T1; S172 D4 b). Nominal end: 1948 (the princely state merged into Madhya Bharat).')
GWA_END_ZH = ('至《瓜廖尔条约》（1817年11月5日）止：道拉特·拉奥承诺协同剿平平达里，并接受英国控制其与拉杰普特诸邦之关系（I2）；《布尔汉布尔条约》（1804年）虽约以割地岁入供养附属军，然1805年戈哈德与瓜廖尔归还，公司约定不与向辛迪亚纳贡之拉杰普特首领缔约，辛迪亚仍自主征战行政（1811年并钱德里；平达里）（S172 D4 a）。名义终止：1948年（土邦并入中央邦联）。'
              if A4 else '至《布尔汉布尔条约》（1804年2月27日）止：《苏尔吉-安詹冈条约》（1803年12月30日）夺其朱木拿河与恒河间之地并禁其雇用欧洲人之后，道拉特·拉奥约定以割地岁入供养公司附属军（R7 a，T1；S172 D4 b）。名义终止：1948年（土邦并入中央邦联）。')
d.set_span(GWA, 1, end=GWA_E, start_precision='circa', end_precision='exact', source=W)
snote(GWA, 1, W + (';' + EBM if A4 else ''),
      'the state of the Scindias, a member of the Maratha state (I5, v1.12), counted from c. 1761, when after Panipat the Scindias kept their own succession, army and revenue and made their own wars and treaties, through Mahadji Scindia\'s return to Malwa (1764), his restoration of Shah Alam II at Delhi (1771), his role as guarantor of the Treaty of Salbai (1782) and as the emperor\'s regent (vakil-i-mutlaq, 1784) with de Boigne\'s European-trained brigades, and Daulat Rao\'s defeats at Assaye and Laswari (1803), ' + GWA_END_EN + ' Capital Ujjain, then Lashkar (Gwalior) from 1810. ' + GT_[0],
      '辛迪亚家族之国，马拉塔国之成员（I5，v1.12），自约1761年起计：帕尼帕特之后辛迪亚家族自主继承、自有军队与岁入并自主征战缔约；经马哈吉·辛迪亚重返马尔瓦（1764年），于德里扶沙·阿拉姆二世复位（1771年），任《萨尔拜条约》保证人（1782年）及皇帝之摄政（全权代理，1784年）并有德布瓦涅之欧式训练旅团，及道拉特·拉奥于阿萨耶与拉斯瓦里之败（1803年），' + GWA_END_ZH + '都城乌贾因，1810年起拉什卡尔（瓜廖尔）。' + GT_[1],
      cert='probable', sp='circa', ep='exact')
# --- Indore
IT = TIER('A', 'the Holkar papers and the Peshwa daftar, Malcolm\'s Memoir of Central India (1823), and the Company\'s treaties.', '霍尔卡档案与佩什瓦档案，马尔科姆《中印度纪略》（1823年），及公司之条约。')
snote(IND, 1, W + ';' + EBM,
      'the state of the Holkars, a member of the Maratha state (I5, v1.12), counted from c. 1761, when after Panipat Malhar Rao Holkar kept his own succession, army and revenue and made his own wars and treaties, through Ahilyabai Holkar\'s reign at Maheshwar (1767–1795) with Tukoji commanding the army, the succession war after Tukoji\'s death (1797–1799), Yashwant Rao\'s capture of Poona (1802) and war with the Company (1804–1805; Treaty of Rajghat), and Tulsi Bai\'s regency, to the Treaty of Mandsaur (6 January 1818) after the defeat at Mehidpur, by which the state ceded territory and suzerainty over its tributaries and acknowledged the British protectorate (I2; EB 1911). Capital Indore, then Maheshwar from 1767. Nominal end: 1948 (the princely state merged into Madhya Bharat). ' + IT[0],
      '霍尔卡家族之国，马拉塔国之成员（I5，v1.12），自约1761年起计：帕尼帕特之后马尔哈尔·拉奥·霍尔卡自主继承、自有军队与岁入并自主征战缔约；经阿希利娅·拜·霍尔卡于马赫什瓦尔之治（1767—1795年，图科吉统军），图科吉卒后之继承战争（1797—1799年），亚什万特·拉奥取浦那（1802年）并与公司交战（1804—1805年；《拉杰加特条约》），及图尔西·拜摄政，至梅希德布尔败后之《曼德索尔条约》（1818年1月6日）止：割地并让出对纳贡诸邦之宗主权，承认英国保护（I2；《大英百科全书》1911年版）。都城印多尔，1767年起马赫什瓦尔。名义终止：1948年（土邦并入中央邦联）。' + IT[1],
      cert='probable', sp='circa', ep='exact')
# --- Sikh Empire
KT = TIER('A', 'the Persian court diaries of Ranjit Singh (Umdat-ut-Tawarikh), his coins and treaties, and the accounts of the Company\'s envoys and European officers.', '兰吉特·辛格之波斯文宫廷日志（《史书精华》），其钱币与条约，及公司使节与欧洲军官之记述。')
snote(SKE, 1, W + ';' + EBM,
      'the empire of Ranjit Singh and his successors (Sarkar-i-Khalsa), counted from 7 July 1799, when Ranjit Singh of the Sukerchakia misl took Lahore, through his proclamation as Maharaja (12 April 1801), the Treaty of Amritsar with the Company (1809), the conquests of Multan (1818), Kashmir (1819) and Peshawar (1823–1834) with the European-drilled Fauj-i-Khas, and the succession crisis after his death (1839–1845), to the First Anglo-Sikh War and the treaties of Lahore (9 March 1846: the Jullundur Doab and the hills ceded, a British force left at Lahore at the durbar\'s request) and Bhyrowal (16 December 1846), which gave a British resident control of the government during Duleep Singh\'s minority (I2). Nominal end: 1849 (annexed by the Company after the Second Anglo-Sikh War). ' + KT[0],
      '兰吉特·辛格及其后继者之帝国（卡尔萨政府），自1799年7月7日苏克查基亚米斯尔之兰吉特·辛格取拉合尔起计；经其称摩诃罗阇（1801年4月12日），与公司订《阿姆利则条约》（1809年），以欧式训练之“御营”征服木尔坦（1818年）、克什米尔（1819年）与白沙瓦（1823—1834年），及其卒后之继承危机（1839—1845年），至第一次英锡战争与《拉合尔条约》（1846年3月9日：割贾朗达尔河间地与山地，应宫廷之请英军留驻拉合尔）及《巴伊罗瓦尔条约》（1846年12月16日）止，后者使英国驻扎官在杜利普·辛格未成年期间控制政府（I2）。名义终止：1849年（第二次英锡战争后为公司吞并）。' + KT[1],
      cert='probable', sp='exact', ep='exact')

# ------------------------------------------------------------------ 3. adds
ADDS = {}
def ADD(key, en, zh, cc, src, wiki, qid, founder, spans, phases, tier='A', reason='added'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=spans, phases=phases, ratings={}, source=src, reason_en='S3-G04-B16a (S172): ' + reason)
    ADDS[key] = pid
    return pid
def SP(s, e, src, en, zh, cert='probable', sp='', ep='', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': ((TAG[0] if tag else '') + en).strip(), 'note_zh': ((TAG[1] if tag else '') + zh).strip()}
# --- Banda Singh Bahadur's state (C161)
BAT = TIER('A', 'the Mughal court newsletters (Akhbarat-i-Darbar-i-Mualla), the Persian chronicles of Bahadur Shah and Farrukhsiyar, and Banda Singh\'s seal and coins.', '莫卧儿宫廷新闻（《至高宫廷消息》），巴哈杜尔·沙与法鲁克锡亚尔之波斯文编年，及班达·辛格之印与钱币。')
BAN = ADD('BAN', 'Sikh state of Banda Singh Bahadur', '班达·辛格·巴哈杜尔之锡克国家', 'IND', W + ';' + CLIO, '', '', ('Banda Singh Bahadur', '班达·辛格·巴哈杜尔'),
          [SP(1710, 1715, W + ';' + CLIO,
              'the Khalsa state of Banda Singh Bahadur, counted from his victory at Chappar Chiri and the capture of Sirhind (May 1710), after the sack of Samana (1709), with its seat at Lohgarh in the Shivalik foothills, a seal and coins struck in the name of Guru Nanak and Guru Gobind Singh, and the grant of land to its tillers (I3: more than a year with territory), through the loss of Lohgarh to Bahadur Shah (December 1710) and the renewed campaigns in the Punjab, to the siege of Gurdas Nangal and Banda Singh\'s capture (December 1715). ' + BAT[0],
              '班达·辛格·巴哈杜尔之卡尔萨国家，自其于查帕尔奇里获胜并取锡尔欣德（1710年5月）起计：先已洗劫萨马纳（1709年）；驻西瓦利克山麓之洛加尔，以古鲁那纳克与古鲁戈宾德·辛格之名用印铸币，并授地予耕者（I3：据有领土逾一年）；经洛加尔失于巴哈杜尔·沙（1710年12月）及其后旁遮普之再战，至古尔达斯南加尔之围与班达·辛格被俘（1715年12月）止。' + BAT[1],
              cert='disputed', sp='exact', ep='exact')],
          [P(1710, 1715, 'Khalsa rule from Lohgarh', '以洛加尔为中心之卡尔萨统治', 'Short phase: the whole of the state. From the capture of Sirhind (1710): Lohgarh, the coins and seal, the Mughal recapture of Lohgarh and the campaigns in the Punjab, until the siege of Gurdas Nangal (1715).',
             '短阶段：该国之全部。自取锡尔欣德（1710年）起：洛加尔、钱币与印，莫卧儿夺回洛加尔及旁遮普诸役，至古尔达斯南加尔之围（1715年）止。')],
          reason='added (S151 C161)')
# --- Kingdom of Rohilkhand (C162)
RT = TIER('A', 'the Persian chronicles of the Rohillas (Gulistan-i-Rahmat by Hafiz Rahmat Khan\'s son) and of Oudh, and the Company\'s records of the Rohilla War.', '罗希拉之波斯文编年（哈菲兹·拉赫马特汗之子所著《仁慈园》）与奥德之编年，及公司之罗希拉战争记录。')
ROH_END_EN = ('to the First Rohilla War, when Shuja-ud-Daula of Oudh with a Company brigade defeated and killed Hafiz Rahmat Khan at Miranpur Katra (23 April 1774) and annexed Rohilkhand to Oudh. Nominal end: 1949 (Faizullah Khan kept Rampur under Oudh and Company protection from 7 October 1774; the state merged into the United Provinces).')
ROH_END_ZH = ('至第一次罗希拉战争止：奥德之舒贾·乌德·道拉偕公司旅团于米兰布尔卡特拉击败并杀哈菲兹·拉赫马特汗（1774年4月23日），并罗希尔坎德于奥德。名义终止：1949年（法伊祖拉汗自1774年10月7日起于奥德与公司保护下保有兰普尔；该邦并入联合省）。')
ROH_SP = ([SP(1748, 1774, W,
              'the Rohilla kingdom of Katehir, counted from 1748, when Ali Mohammed Khan, adopted son of the Barech chief Daud Khan, titled Nawab by Muhammad Shah (1737) but captured by the imperial army (1745) and sent as governor to Sirhind, returned during Ahmad Shah Durrani\'s invasion and ruled Rohilkhand "virtually independent" (S172 D7 a), through the regency of Hafiz Rahmat Khan for his sons (1749), the division of 1754 that left Hafiz Rahmat the larger share and a council of Rohilla chiefs, the Maratha and Oudh siege (1751–1752), Najib-ud-Daula\'s part at Panipat (1761) and the Maratha invasions (1772–1773), ' + ROH_END_EN + ' Nominal start: 1721 (Ali Mohammed Khan elected chief by the Afghan bands of Katehir). ' + RT[0],
              '卡特希尔之罗希拉王国，自1748年起计：巴雷奇首领达乌德汗之养子阿里·穆罕默德汗，1737年获穆罕默德·沙授纳瓦卜号，1745年为帝国军所俘并遣任锡尔欣德总督，至艾哈迈德·沙·杜兰尼入侵时返回，统治罗希尔坎德而“实际独立”（S172 D7 a）；经哈菲兹·拉赫马特汗为其诸子摄政（1749年），1754年分国使哈菲兹·拉赫马特得较大份额并成罗希拉首领会议，马拉塔与奥德之围（1751—1752年），纳吉布·乌德·道拉参与帕尼帕特之战（1761年）及马拉塔入侵（1772—1773年），' + ROH_END_ZH + '名义起始：1721年（阿里·穆罕默德汗被卡特希尔诸阿富汗队伍推为首领）。' + RT[1],
              cert='probable', sp='exact', ep='exact')]
          if A7 else
          [SP(1737, 1745, W,
              'the Rohilla state of Katehir, counted from 1737, when Ali Mohammed Khan, adopted son of the Barech chief Daud Khan and the most powerful man in Katehir, was titled Nawab by Muhammad Shah and, after Nadir Shah\'s invasion (1739), ruled his lands "unchallenged" (S172 D7 b), to his quarrel with Safdar Jang of Oudh and his capture by the imperial army led by the emperor (1745). Nominal start: 1721 (Ali Mohammed Khan elected chief by the Afghan bands of Katehir). ' + RT[0],
              '卡特希尔之罗希拉国，自1737年起计：巴雷奇首领达乌德汗之养子、卡特希尔最强者阿里·穆罕默德汗获穆罕默德·沙授纳瓦卜号，纳迪尔·沙入侵（1739年）后统治其地“无人挑战”（S172 D7 b）；至其与奥德之萨夫达尔·姜相争，为皇帝亲率之帝国军所俘（1745年）止。名义起始：1721年（阿里·穆罕默德汗被卡特希尔诸阿富汗队伍推为首领）。' + RT[1],
              cert='probable', sp='exact', ep='exact'),
           SP(1748, 1774, W,
              'After a gap (1745–1748: Ali Mohammed Khan held at Delhi and sent as governor to Sirhind, Rohilkhand under imperial officers), Ali Mohammed Khan returned during Ahmad Shah Durrani\'s invasion (1748) and ruled Rohilkhand virtually independent, through the regency of Hafiz Rahmat Khan (1749), the division of 1754, the Maratha and Oudh siege (1751–1752), Panipat (1761) and the Maratha invasions (1772–1773), ' + ROH_END_EN,
              '经中断（1745—1748年：阿里·穆罕默德汗被拘德里并遣任锡尔欣德总督，罗希尔坎德由帝国官员治理）后，阿里·穆罕默德汗于艾哈迈德·沙·杜兰尼入侵时返回（1748年），统治罗希尔坎德而实际独立；经哈菲兹·拉赫马特汗摄政（1749年），1754年分国，马拉塔与奥德之围（1751—1752年），帕尼帕特（1761年）及马拉塔入侵（1772—1773年），' + ROH_END_ZH,
              cert='probable', sp='exact', ep='exact', tag=False)])
ROH_PH = (([] if A7 else [P(1737, 1745, 'Ali Mohammed Khan in Katehir', '阿里·穆罕默德汗于卡特希尔', 'From the title of Nawab (1737): Ali Mohammed Khan\'s Afghan following after Nadir Shah\'s invasion, until his capture (1745).',
                            '自获纳瓦卜号（1737年）起：纳迪尔·沙入侵后阿里·穆罕默德汗之阿富汗部众，至其被俘（1745年）止。')]) +
          [P(1748, 1754, 'Ali Mohammed Khan and the regency', '阿里·穆罕默德汗与摄政', 'Short phase: the founder\'s return and his heirs\' regency before the division. From Ali Mohammed Khan\'s return (1748): his death (1749), Hafiz Rahmat Khan\'s regency and the Maratha and Oudh siege (1751–1752), until the division of the kingdom (1754).',
             '短阶段：创建者返回及分国前其嗣之摄政。自阿里·穆罕默德汗返回（1748年）起：其卒（1749年），哈菲兹·拉赫马特汗摄政及马拉塔与奥德之围（1751—1752年），至分国（1754年）止。'),
           P(1754, 1774, 'Hafiz Rahmat Khan and the Rohilla chiefs', '哈菲兹·拉赫马特汗与罗希拉诸首领', 'From the division of 1754: Hafiz Rahmat Khan\'s rule from Bareilly with the Rohilla chiefs, Panipat (1761) and the Maratha invasions (1772–1773), until the First Rohilla War (1774).',
             '自1754年分国起：哈菲兹·拉赫马特汗与罗希拉诸首领自巴雷利统治，帕尼帕特（1761年）及马拉塔入侵（1772—1773年），至第一次罗希拉战争（1774年）止。')])
ROH = ADD('ROH', 'Kingdom of Rohilkhand', '罗希尔坎德王国', 'IND', W + ';' + EBM, 'Kingdom of Rohilkhand', 'Q81893195', ('Ali Mohammed Khan', '阿里·穆罕默德汗'),
          ROH_SP, ROH_PH, reason='added (S151 C162)')
# --- Bharatpur (C164)
BHT = TIER('A', 'the Persian and Braj chronicles of the Jat court (Sujan Charit), the Mughal and Maratha records, and the Company\'s treaties (1803, 1805, 1826).', '贾特宫廷之波斯文与布拉吉语编年（《苏詹传》），莫卧儿与马拉塔记录，及公司之条约（1803、1805、1826年）。')
BHA_START_EN = ('counted from 1745, when Suraj Mal, managing the state for his father Badan Singh, took "his first independent decision in external political and army affairs" and defeated the imperial army of Asad Khan at Chandaus (S172 D2 a; Badan Singh, recognised as thakur by Jai Singh II of Amber in 1722, had fought as his ally in the Mughal wars at Mandu and Bhopal), '
                if A2 else 'counted from 1722, when Badan Singh ousted his cousin Muhkam Singh with Jai Singh II of Amber and was recognised as thakur of the Jats of Braj (S172 D2 b), through Suraj Mal\'s war at Chandaus (1745), ')
BHA_START_ZH = ('自1745年起计：为其父巴丹·辛格主持国政之苏拉吉·马尔“首次就对外政治与军事自主决断”，于钱道斯击败阿萨德汗之帝国军（S172 D2 a；巴丹·辛格1722年获阿梅尔之贾伊·辛格二世承认为塔库尔，曾以盟友身份参与曼杜与博帕尔之莫卧儿战事）；'
                if A2 else '自1722年起计：巴丹·辛格借阿梅尔之贾伊·辛格二世之力逐其堂兄穆卡姆·辛格，获承认为布拉吉贾特人之塔库尔（S172 D2 b）；经苏拉吉·马尔钱道斯之战（1745年），')
BHA_END_EN = ('the Treaty of 1805 (17 April), which guaranteed the raja\'s territory for an indemnity (EB 1911) without a subsidiary force or control of his foreign relations, and the years under it, to the succession dispute of 1825, when Lord Combermere stormed Bharatpur (18 January 1826) and the Company installed the infant Balwant Singh against the usurper Durjan Sal (R7 a, T2; S172 D3 a). Nominal end: 1948 (the princely state merged into the Matsya Union).'
              if A3 else 'to the peace of 17 April 1805 after Lake\'s failed siege, by which the raja paid an indemnity and his territory was guaranteed by the Company (S172 D3 b). Nominal end: 1948 (the princely state merged into the Matsya Union).')
BHA_END_ZH = ('1805年4月17日条约以赔款换取公司保证其领土（《大英百科全书》1911年版），并无附属军或外交控制，及其后诸年，至1825年继承之争：康伯米尔勋爵攻破珀勒德布尔（1826年1月18日），公司立幼主巴尔万特·辛格以拒篡位者杜尔詹·萨尔（R7 a，T2；S172 D3 a）止。名义终止：1948年（土邦并入马特斯亚联邦）。'
              if A3 else '至莱克围城失利后1805年4月17日之和约止：罗阇缴付赔款，公司保证其领土（S172 D3 b）。名义终止：1948年（土邦并入马特斯亚联邦）。')
BHA = ADD('BHA', 'Bharatpur State', '珀勒德布尔邦', 'IND', W + ';' + EBM, 'Bharatpur State', 'Q854850', ('Badan Singh', '巴丹·辛格'),
          [SP(BHA_S, BHA_E, W + ';' + EBM,
              'the Jat kingdom of the Sinsinwar rajas of Bharatpur, ' + BHA_START_EN + 'through Bagru (1748), the plunder of Delhi with Safdar Jang (1753), the defence of Kumher against the Marathas (1754) and of Dig against Ahmad Shah Durrani (1760), Suraj Mal\'s title of raja (1756) and capture of Agra (1761), Jawahar Singh\'s sack of Delhi (1764), the loss of Agra to Najaf Khan (1774), Scindia\'s overlordship (tribute), the alliance with the Company (1803) and Lake\'s four failed assaults (1805), ' + BHA_END_EN + ' ' + BHT[0],
              '珀勒德布尔辛辛瓦尔诸罗阇之贾特王国，' + BHA_START_ZH + '经巴格鲁之战（1748年），随萨夫达尔·姜洗劫德里（1753年），抵御马拉塔守库姆赫尔（1754年）与抵御艾哈迈德·沙·杜兰尼守迪格（1760年），苏拉吉·马尔获罗阇号（1756年）并取阿格拉（1761年），贾瓦哈尔·辛格洗劫德里（1764年），阿格拉失于纳贾夫汗（1774年），辛迪亚之宗主（纳贡），与公司结盟（1803年）及莱克四次强攻失利（1805年），' + BHA_END_ZH + BHT[1],
              cert='probable', sp='exact', ep='exact')],
          ([] if A2 else [P(1722, 1745, 'Badan Singh', '巴丹·辛格', 'From Badan Singh\'s recognition (1722): Deeg and the forts of the Braj country, the Jat contingents in Jai Singh\'s wars, until Suraj Mal\'s war at Chandaus (1745).',
                            '自巴丹·辛格获承认（1722年）起：迪格与布拉吉诸堡，贾特军随贾伊·辛格征战，至苏拉吉·马尔钱道斯之战（1745年）止。')]) +
          [P(1745, 1763, 'Suraj Mal', '苏拉吉·马尔', 'From Chandaus (1745): Bagru, the plunder of Delhi (1753), Kumher (1754), Dig against Abdali (1760) and the capture of Agra (1761), until Suraj Mal\'s death (1763).',
             '自钱道斯（1745年）起：巴格鲁，洗劫德里（1753年），库姆赫尔（1754年），迪格抗阿卜达里（1760年）与取阿格拉（1761年），至苏拉吉·马尔卒（1763年）止。'),
           P(1763, 1777, 'Jawahar Singh and the regency', '贾瓦哈尔·辛格与摄政', 'From Suraj Mal\'s death (1763): Jawahar Singh\'s sack of Delhi (1764), the murders of Jawahar and Ratan Singh, Nawal Singh\'s regency and the loss of Agra (1774), until Ranjit Singh\'s accession (1777).',
             '自苏拉吉·马尔卒（1763年）起：贾瓦哈尔·辛格洗劫德里（1764年），贾瓦哈尔与拉坦·辛格相继遇害，纳瓦尔·辛格摄政及阿格拉之失（1774年），至兰吉特·辛格即位（1777年）止。'),
           P(1777, 1805, 'Ranjit Singh of Bharatpur', '珀勒德布尔之兰吉特·辛格', 'From Ranjit Singh\'s accession (1777): the small state under Scindia\'s overlordship, the alliance with the Company (1803) and the siege by Lake, until the peace of 1805.',
             '自兰吉特·辛格即位（1777年）起：辛迪亚宗主下之小邦，与公司结盟（1803年）及莱克之围，至1805年和约止。')] +
          ([P(1805, 1826, 'Under the guarantee of 1805', '1805年保证之下', 'From the peace of 1805: Randhir Singh and Baldeo Singh, the succession dispute and Durjan Sal\'s usurpation, until the British storm of Bharatpur (1826).',
              '自1805年和约起：兰迪尔·辛格与巴尔德奥·辛格，继承之争与杜尔詹·萨尔篡位，至英军攻破珀勒德布尔（1826年）止。')] if A3 else []),
          reason='added (S151 C164)')
# --- Patiala (C166)
PT = TIER('A', 'Ahmad Shah Durrani\'s firman of 1761 and sanad of 1762, the Phulkian family records (Phulkian States Gazetteer) and the Company\'s Cis-Sutlej papers.', '艾哈迈德·沙·杜兰尼1761年之敕令与1762年之委任状，富尔基安家族记录（《富尔基安诸邦志》），及公司之萨特莱杰河南岸文书。')
PAT = ADD('PAT', 'Patiala State', '帕蒂亚拉邦', 'IND', W + ';' + EBM, 'Patiala State', 'Q917553', ('Ala Singh', '阿拉·辛格'),
          [SP(1762, 1809, W + ';' + EBM,
              'the Sikh kingdom of the Phulkian rajas of Patiala, counted from March 1762, when Ahmad Shah Durrani, whose vassal Ala Singh had become, confirmed him as raja with drums, the right to coin and a robe of honour for an annual tribute (investiture of the house\'s own chief, V1), outside the misl confederacy, through the share of Sirhind after the battle of Sirhind (1764), Amar Singh\'s conquests and the title Raja-i-Rajgan (1767), the succession disputes and the defence against the Marathas under Rani Rajinder Kaur and Rani Sahib Kaur (1790s), to the Company\'s protection of the Cis-Sutlej states against Ranjit Singh (proclamation of 3 May 1809; EB 1911: "came under British protection ... in 1809") (I2). Nominal start: c. 1731 (Ala Singh\'s first conquests). Nominal end: 1948 (the princely state merged into PEPSU). ' + PT[0],
              '帕蒂亚拉富尔基安诸罗阇之锡克王国，自1762年3月起计：阿拉·辛格已为艾哈迈德·沙·杜兰尼之藩属，杜兰尼以鼓、铸币权与荣誉袍确认其为罗阇，令岁纳贡（对本家族首领之册封，V1），在米斯尔邦联之外；经锡尔欣德之战（1764年）后分得锡尔欣德，阿马尔·辛格之征服与“众罗阇之罗阇”号（1767年），继承之争及拉金德尔·考尔与萨希布·考尔二王后抵御马拉塔（1790年代），至公司保护萨特莱杰河南岸诸邦以拒兰吉特·辛格（1809年5月3日公告；《大英百科全书》1911年版：“1809年……归英国保护”）止（I2）。名义起始：约1731年（阿拉·辛格最初之征服）。名义终止：1948年（土邦并入帕蒂亚拉与东旁遮普诸邦联盟）。' + PT[1],
              cert='probable', sp='exact', ep='exact')],
          [P(1762, 1781, 'Ala Singh and Amar Singh', '阿拉·辛格与阿马尔·辛格', 'From the Durrani sanad (1762): the Qila Mubarak at Patiala, Sirhind (1764), Amar Singh\'s conquests of Bhatinda and the hill forts, until his death (1781).',
             '自杜兰尼委任状（1762年）起：帕蒂亚拉之穆巴拉克堡，锡尔欣德（1764年），阿马尔·辛格征服巴廷达与山地诸堡，至其卒（1781年）止。'),
           P(1781, 1809, 'Sahib Singh and the ranis', '萨希布·辛格与诸王后', 'From the accession of the child Sahib Singh (1781): the Chalisa famine (1783), the regencies and wars of the ranis against the Marathas, until the Company\'s protection (1809).',
             '自幼主萨希布·辛格即位（1781年）起：恰利萨饥荒（1783年），诸王后之摄政与抗马拉塔之战，至公司保护（1809年）止。')],
          reason='added (S151 C166)')
# --- Kalhora dynasty (C167)
KHT = TIER('A', 'the Persian chronicles of Sindh (Tuhfat-ul-Kiram, Fathnama), the Mughal and Afsharid records and the Company factory papers at Thatta.', '信德之波斯文编年（《贵人之礼》《胜利书》），莫卧儿与阿夫沙尔记录，及公司塔塔商馆文书。')
KAL_START_EN = ('counted from c. 1720, when Noor Muhammad Kalhoro succeeded his father Yar Muhammad, Mughal subahdar of upper Sindh since 1701 as Khuda Yar Khan, the first hereditary succession of the house after Aurangzeb\'s death, and added the subahdari of Sehwan and most of Sindh (S172 D6 a), '
                if A6 else 'counted from 1701, when Mian Yar Muhammad Kalhoro, whose Sufi-led clan had fought the Mughals, took Khudabad and was invested by Aurangzeb with the title of Khuda Yar Khan as subahdar of upper Sindh (S172 D6 b), through Noor Muhammad\'s succession (c. 1720), ')
KAL_START_ZH = ('自约1720年起计：努尔·穆罕默德·卡尔霍罗继其父亚尔·穆罕默德（1701年起以“胡达·亚尔汗”之号任上信德莫卧儿省督），为奥朗则布卒后该家族首次世袭继承，并加领塞赫万省督而有信德之大部（S172 D6 a）；'
                if A6 else '自1701年起计：其苏非派领导之氏族曾与莫卧儿交战之米安·亚尔·穆罕默德·卡尔霍罗取胡达巴德，受奥朗则布册为上信德省督，号“胡达·亚尔汗”（S172 D6 b）；经努尔·穆罕默德继位（约1720年），')
KAL = ADD('KAL', 'Kalhora dynasty', '卡尔霍拉王朝', 'PAK', W + ';' + EBM, 'Kalhora dynasty', 'Q6352367', ('Yar Muhammad Kalhoro', '亚尔·穆罕默德·卡尔霍罗'),
          [SP(KAL_S, 1783, W + ';' + EBM,
              'the Kalhora state of Sindh, ' + KAL_START_EN + 'through Nadir Shah\'s invasion (1739: Noor Muhammad defeated, west Sindh and Kacchi ceded, tribute and the title Shah Quli Khan, his own rule confirmed), the Durrani overlordship from 1748 (tribute; the Durranis confirmed princes of the house: investiture), Ghulam Shah\'s wars in Kutch (Jara, 1762) and the founding of Hyderabad (1768), and the Talpur revolt after the killing of Mir Bahram Khan (1775), to the battle of Halani (1783), where Mir Fateh Ali Khan Talpur overthrew Abdul Nabi Kalhoro. ' + KHT[0],
              '信德之卡尔霍拉国，' + KAL_START_ZH + '经纳迪尔·沙入侵（1739年：努尔·穆罕默德战败，割西信德与卡奇，纳贡并受“沙·库利汗”号，其统治获确认），1748年起杜兰尼之宗主（纳贡；杜兰尼确认本家族之王子：册封），古拉姆·沙于库奇之战（贾拉，1762年）与建海得拉巴（1768年），及杀米尔·巴赫拉姆汗后塔尔普尔之反叛（1775年），至哈拉尼之战（1783年）米尔·法特赫·阿里汗·塔尔普尔推翻阿卜杜勒·纳比·卡尔霍罗止。' + KHT[1],
              cert='probable', sp='circa', ep='exact')],
          ([] if A6 else [P(1701, 1720, 'Yar Muhammad Kalhoro', '亚尔·穆罕默德·卡尔霍罗', 'From the subahdari of upper Sindh (1701): Khudabad and the Kalhora clan\'s lands under Aurangzeb and his successors, until Noor Muhammad\'s succession (c. 1720).',
                            '自任上信德省督（1701年）起：胡达巴德及奥朗则布与其后继者治下之卡尔霍拉氏族领地，至努尔·穆罕默德继位（约1720年）止。')]) +
          [P(1720, 1739, 'Noor Muhammad Kalhoro', '努尔·穆罕默德·卡尔霍罗', 'From Noor Muhammad\'s succession (c. 1720): Sehwan and most of Sindh under one ruler, the wars with Kalat, until Nadir Shah\'s invasion (1739).',
             '自努尔·穆罕默德继位（约1720年）起：塞赫万与信德大部归于一主，与卡拉特之战，至纳迪尔·沙入侵（1739年）止。'),
           P(1739, 1758, 'Under Nadir Shah and the Durranis', '纳迪尔·沙与杜兰尼之下', 'From Nadir Shah\'s invasion (1739): the tribute to Persia, the Durrani overlordship (1748), Noor Muhammad\'s death and the succession quarrel, until Ghulam Shah\'s accession (1758).',
             '自纳迪尔·沙入侵（1739年）起：向波斯纳贡，杜兰尼之宗主（1748年），努尔·穆罕默德卒与继承之争，至古拉姆·沙即位（1758年）止。'),
           P(1758, 1783, 'Ghulam Shah and the fall of the Kalhoras', '古拉姆·沙与卡尔霍拉之亡', 'From Ghulam Shah\'s accession (1758): the wars in Kutch, Hyderabad (1768), Sarfaraz and Abdul Nabi and the Talpur revolt, until Halani (1783).',
             '自古拉姆·沙即位（1758年）起：库奇之战，海得拉巴（1768年），萨尔法拉兹与阿卜杜勒·纳比及塔尔普尔之反叛，至哈拉尼之战（1783年）止。')],
          reason='added (S151 C167)')
# --- Talpur dynasty (C168)
TPT = TIER('A', 'the Persian chronicles of Sindh, the Talpurs\' treaties with the Company (1809, 1820, 1832, 1838–1839) and the accounts of Pottinger, Burnes and the Bombay residency.', '信德之波斯文编年，塔尔普尔与公司之条约（1809、1820、1832、1838—1839年），及波廷杰、伯恩斯与孟买驻扎处之记述。')
TAL = ADD('TAL', 'Talpur dynasty', '塔尔普尔王朝', 'PAK', W + ';' + EBM, 'Talpur dynasty', 'Q19569014', ('Mir Fateh Ali Khan Talpur', '米尔·法特赫·阿里汗·塔尔普尔'),
          [SP(1783, 1839, W + ';' + EBM,
              'the Baloch Talpur state of Sindh, counted from the battle of Halani (1783), after which Mir Fateh Ali Khan Talpur declared himself Rais of Sindh at Hyderabad and ruled with his brothers (the First Chauyari, "rule of four friends"), while kinsmen founded the Khairpur and Mirpur branches under the Hyderabad mirs, through the Durrani tribute withheld from about 1813 (EB 1911, "Khairpur"), the capture of Karachi (1795), Shah Shuja\'s defeat at Shikarpur (1834) and the treaties of 1809 and 1832 with the Company, to the treaty forced on the Hyderabad amirs during the march of the Army of the Indus (February 1839), by which they accepted a Company subsidiary force with a payment for its upkeep and the Company\'s control of their foreign relations, paid tribute to Shah Shuja and surrendered Bukkur (R7 a, T1; EB 1911, "Sind"). Nominal end: 1843 (Napier\'s conquest after Miani and Dubbo; Khairpur continued as a princely state to 1955). ' + TPT[0],
              '信德之俾路支塔尔普尔国，自哈拉尼之战（1783年）起计：米尔·法特赫·阿里汗·塔尔普尔于海得拉巴自称信德之主（赖斯），与诸兄弟共治（第一次“四友之治”），宗亲于海得拉巴诸米尔之下建海尔布尔与米尔布尔二支；经约1813年起停付杜兰尼之贡（《大英百科全书》1911年版“海尔布尔”），取卡拉奇（1795年），于希卡尔布尔击败沙·舒贾（1834年），及1809年与1832年与公司之条约，至印度河军团行军期间强加于海得拉巴诸埃米尔之条约（1839年2月）止：接受公司附属军并付其给养，由公司掌其外交，向沙·舒贾纳贡并交出布库尔堡（R7 a，T1；《大英百科全书》1911年版“信德”）。名义终止：1843年（纳皮尔于米亚尼与杜博之战后征服；海尔布尔作为土邦延续至1955年）。' + TPT[1],
              cert='probable', sp='exact', ep='exact')],
          [P(1783, 1811, 'The First Chauyari', '第一次四友之治', 'From Halani (1783): Fateh Ali Khan and his brothers at Hyderabad, Khairpur and Mirpur, Karachi taken from Kalat (1795) and the Durrani tribute, until Ghulam Ali\'s death (1811).',
             '自哈拉尼之战（1783年）起：法特赫·阿里汗与诸兄弟据海得拉巴、海尔布尔与米尔布尔，自卡拉特取卡拉奇（1795年）并向杜兰尼纳贡，至古拉姆·阿里卒（1811年）止。'),
           P(1811, 1839, 'The amirs of Sind', '信德诸埃米尔', 'From Karam Ali\'s accession (1811): the Durrani tribute withheld (c. 1813), Murad Ali, the treaties of 1820 and 1832, Shah Shuja\'s defeat (1834), until the subsidiary treaty of 1839.',
             '自卡拉姆·阿里即位（1811年）起：停付杜兰尼之贡（约1813年），穆拉德·阿里，1820年与1832年之条约，击败沙·舒贾（1834年），至1839年附属条约止。')],
          reason='added (S151 C168)')
# --- Khanate of Kalat (C169)
KAT_ = TIER('B', 'the Brahui and Baloch traditions of the khans written down from the 18th century (Tuhfat al-Aja\'ib) and the Mughal, Afsharid and Durrani records; the early khans\' dates differ between lists.', '18世纪起成文之布拉灰与俾路支诸汗传统（《奇珍录》）及莫卧儿、阿夫沙尔与杜兰尼记录；早期诸汗年代各表不一。')
KLT = ADD('KLT', 'Khanate of Kalat', '卡拉特汗国', 'PAK;IRN', W + ';' + EBM, 'Khanate of Kalat', 'Q139948', ('Mir Ahmad Khan I', '米尔·艾哈迈德汗一世'),
          [SP(1666, 1839, W + ';' + EBM,
              'the Brahui confederacy of the Ahmadzai khans of Kalat, counted from 1666, when Mir Ahmad Khan I declared independence from Mughal suzerainty and took Quetta, Mastung and Pishin from the Mughal governor of Kandahar, through Samandar Khan\'s expansion to Karachi, Abdullah Khan\'s wars from Kandahar to the Persian coast, Nadir Shah\'s grant of Kacchi (1730s), the Durrani vassalage from 1748 and Nasir Khan I\'s revolt and the treaty after Ahmad Shah\'s siege of Kalat (1758: no tribute, contingents only for pay; the khan\'s own wars against the Talpurs and in Persian Baluchistan kept), Nasir Khan\'s centralised state (1749–1794), and the losses to the Talpurs, Persia and Afghanistan, to the storming of Kalat by the Army of the Indus (13 November 1839), in which Mehrab Khan was killed and the British installed Shah Nawaz Khan (V1; EB 1911). Nominal end: 1955 (the khans under British protection from the treaties of 1841, 1854 and 1876; independent in 1947–1948; merged into West Pakistan). ' + KAT_[0],
              '卡拉特艾哈迈德扎伊诸汗之布拉灰联盟，自1666年起计：米尔·艾哈迈德汗一世宣布脱离莫卧儿宗主，自坎大哈莫卧儿总督手中取奎达、马斯通与皮欣；经萨曼达尔汗扩至卡拉奇，阿卜杜拉汗自坎大哈至波斯沿岸之战，纳迪尔·沙赐卡奇（1730年代），1748年起臣属杜兰尼，纳西尔汗一世反叛及艾哈迈德·沙围卡拉特后之条约（1758年：不纳贡，仅受雇出兵；汗仍自主征讨塔尔普尔与波斯俾路支斯坦），纳西尔汗之集权国家（1749—1794年），及失地于塔尔普尔、波斯与阿富汗，至印度河军团攻破卡拉特（1839年11月13日）止：梅赫拉布汗战死，英国立沙·纳瓦兹汗（V1；《大英百科全书》1911年版）。名义终止：1955年（1841、1854与1876年诸条约后诸汗受英国保护；1947—1948年独立；并入西巴基斯坦）。' + KAT_[1],
              cert='probable', sp='exact', ep='exact')],
          [P(1666, 1714, 'Ahmad Khan I and Samandar Khan', '艾哈迈德汗一世与萨曼达尔汗', 'From Ahmad Khan\'s independence (1666): Quetta, Mastung and Pishin, the wars with the Afghans and the Kalhoras, Samandar Khan\'s defeat of a Safavid army and the gift of Karachi, until Samandar Khan\'s death (1714).',
             '自艾哈迈德汗独立（1666年）起：奎达、马斯通与皮欣，与阿富汗及卡尔霍拉之战，萨曼达尔汗击败萨法维军并获赠卡拉奇，至萨曼达尔汗卒（1714年）止。'),
           P(1714, 1749, 'Abdullah Khan and Muhabbat Khan', '阿卜杜拉汗与穆哈巴特汗', 'From Samandar Khan\'s death (1714): Abdullah Khan\'s wars from Kandahar to the Persian coast and his death in battle with the Kalhoras, Muhabbat Khan under Nadir Shah, until Nasir Khan I (1749).',
             '自萨曼达尔汗卒（1714年）起：阿卜杜拉汗自坎大哈至波斯沿岸之战及其与卡尔霍拉交战阵亡，穆哈巴特汗臣属纳迪尔·沙，至纳西尔汗一世（1749年）止。'),
           P(1749, 1794, 'Nasir Khan I the Great', '纳西尔汗一世（大汗）', 'From Nasir Khan\'s accession (1749): the Durrani campaigns, the revolt and the siege of Kalat (1758), the conquests in Persian Baluchistan, the grand vizier, standing army and coinage, Gwadar given to Oman (1784), until his death (1794).',
             '自纳西尔汗即位（1749年）起：随杜兰尼征战，反叛与卡拉特之围（1758年），征服波斯俾路支斯坦，设大维齐尔、常备军并铸币，以瓜达尔赠阿曼（1784年），至其卒（1794年）止。'),
           P(1794, 1839, 'Mahmud Khan I and Mehrab Khan II', '马哈茂德汗一世与梅赫拉布汗二世', 'From Nasir Khan\'s death (1794): Karachi lost to the Talpurs (1795), losses to Persia and the Afghans, the sardars\' revolts, until the British storm of Kalat (1839).',
             '自纳西尔汗卒（1794年）起：卡拉奇失于塔尔普尔（1795年），失地于波斯与阿富汗，萨达尔之反叛，至英军攻破卡拉特（1839年）止。')],
          tier='B', reason='added (S151 C169)')
# --- Bahawalpur (C171)
BWT = TIER('A', 'the Persian chronicles of the Daudpotra nawabs, the Durrani and Sikh records and the Company\'s treaties (1833, 1838).', '达乌德波特拉诸纳瓦卜之波斯文编年，杜兰尼与锡克记录，及公司之条约（1833、1838年）。')
BAH_END_EN = ('to the treaty of October 1838, by which the nawab agreed to act in subordinate co-operation with the British Government, acknowledge its supremacy and have no dealings with any other chief or state (R7 a, T1; EB 1911: "made a treaty with the British in 1838"); the treaty of 1833 had only opened the Indus and Sutlej to traffic and "secured the independence of the Nawab within his own territories" (S172 D5 a). Nominal end: 1955 (the princely state merged into West Pakistan).'
              if A5 else 'to the first treaty with the Company (22 February 1833), on the traffic of the Indus and the Sutlej, treated as the start of the subsidiary alliance in enwiki (S172 D5 b). Nominal end: 1955 (the princely state merged into West Pakistan).')
BAH_END_ZH = ('至1838年10月条约止：纳瓦卜约定与英国政府“从属合作”，承认其至上地位，并不与任何其他首领或国家往来（R7 a，T1；《大英百科全书》1911年版：“1838年与英国订约”）；1833年条约仅开放印度河与萨特莱杰河之航运，且“确保纳瓦卜于其境内之独立”（S172 D5 a）。名义终止：1955年（土邦并入西巴基斯坦）。'
              if A5 else '至与公司之首个条约（1833年2月22日，关于印度河与萨特莱杰河之航运）止，英文维基视之为附属同盟之始（S172 D5 b）。名义终止：1955年（土邦并入西巴基斯坦）。')
BAH = ADD('BAH', 'Bahawalpur State', '巴哈瓦尔布尔邦', 'PAK', W + ';' + EBM, 'Bahawalpur (princely state)', 'Q800236', ('Bahawal Khan I', '巴哈瓦尔汗一世'),
          [SP(1748, BAH_E, W + ';' + EBM,
              'the state of the Daudpotra (Abbasi) nawabs on the Sutlej and the Indus, counted from 1748, when Bahawal Khan I founded Bahawalpur after the Daudpotras had moved from Shikarpur, enwiki\'s "sovereign polity from 1748", through the Durrani overlordship (tribute; independence of the Afghans "towards the end of the 18th century", EB 1911), the canal colonies of Daudpotra kinsmen, and the Sikh pressure after the Treaty of Amritsar (1809), ' + BAH_END_EN + ' ' + BWT[0],
              '萨特莱杰河与印度河畔达乌德波特拉（阿拔斯）诸纳瓦卜之国，自1748年起计：达乌德波特拉人自希卡尔布尔迁来后，巴哈瓦尔汗一世建巴哈瓦尔布尔，英文维基称其“1748年起为主权政体”；经杜兰尼之宗主（纳贡；“18世纪末”脱离阿富汗而独立，《大英百科全书》1911年版），达乌德波特拉宗亲之运河垦区，及《阿姆利则条约》（1809年）后锡克之压力，' + BAH_END_ZH + BWT[1],
              cert='probable', sp='exact', ep='exact')],
          [P(1748, 1772, 'Bahawal Khan I and Mubarak Khan II', '巴哈瓦尔汗一世与穆巴拉克汗二世', 'From the founding of Bahawalpur (1748): the Daudpotra settlements on the Sutlej under Durrani overlordship, until the accession of Bahawal Khan II (1772).',
             '自建巴哈瓦尔布尔（1748年）起：杜兰尼宗主下萨特莱杰河畔之达乌德波特拉聚落，至巴哈瓦尔汗二世即位（1772年）止。'),
           P(1772, 1809, 'Bahawal Khan II', '巴哈瓦尔汗二世', 'From the accession of Bahawal Khan II (1772): the canals, the end of Afghan overlordship, until his death (1809).',
             '自巴哈瓦尔汗二世即位（1772年）起：开渠，脱离阿富汗宗主，至其卒（1809年）止。'),
           P(1809, BAH_E, 'Between the Sikhs and the Company', '介于锡克与公司之间', 'From the accession of Sadiq Muhammad Khan II (1809): the Sikh pressure from the north, Bahawal Khan III, until the treaty of ' + str(BAH_E) + '.',
             '自萨迪克·穆罕默德汗二世即位（1809年）起：北方锡克之压力，巴哈瓦尔汗三世，至' + str(BAH_E) + '年条约止。')],
          reason='added (S151 C171)')
ADD_IDS = [BAN, ROH, BHA, PAT, KAL, TAL, KLT, BAH]
# --- Kolhapur (C172 test), D8 a only
KOL = None
if A8:
    KOT = TIER('A', 'the Marathi records of the Kolhapur and Satara courts, the Treaty of Warna (1731), and the Company\'s Bombay records (expeditions of 1765 and 1792, treaty of 1812).', '戈尔哈布尔与萨塔拉宫廷之马拉地语记录，《瓦尔纳条约》（1731年），及公司孟买记录（1765与1792年之征伐，1812年之条约）。')
    KOL = ADD('KOL', 'Kolhapur State', '戈尔哈布尔邦', 'IND', W + ';' + EBM, 'Kolhapur State', 'Q657946', ('Tarabai', '塔拉巴伊'),
              [SP(1710, 1812, W + ';' + EBM,
                  'the Bhonsle kingdom of Kolhapur, counted from 1710, when the split of the Maratha state became "an established fact": Tarabai, defeated by Shahu at Khed (1707), ruled for her son Shivaji from Panhala, through Rajasbai\'s coup for Sambhaji (1714), his alliance with the Nizam against Shahu until Palkhed (1728), the Treaty of Warna (1731), after which Kolhapur kept its own administration and made war or peace with its neighbours while owning allegiance to the Peshwa as head of the Marathas (member of the Maratha state; EB 1911, "Mahrattas"), Jijabai\'s regency (1760–1773), the move to Kolhapur (1782) and the Company\'s expeditions against its piracy (1765, 1792; EB 1911), to the treaty with the Company of 1812, by which the raja ceded Chikodi and Manoli and gave up his relations with other states to British arbitration (R7 a; certainty disputed: enwiki dates Kolhapur\'s treaty relations after 1818). Nominal end: 1949 (the princely state merged into Bombay State). ' + KOT[0],
                  '戈尔哈布尔之蓬斯勒王国，自1710年起计：马拉塔国之分立“已成事实”：1707年于凯德败于沙胡之塔拉巴伊于本哈拉为其子希瓦吉统治；经拉贾斯拜为桑巴吉发动之政变（1714年），桑巴吉与尼扎姆结盟抗沙胡至帕尔凯德（1728年），《瓦尔纳条约》（1731年）——此后戈尔哈布尔自主内政，与邻邦自行和战，而奉佩什瓦为马拉塔之首（马拉塔国成员；《大英百科全书》1911年版“马拉塔”），吉贾拜摄政（1760—1773年），迁至戈尔哈布尔（1782年）及公司讨其海盗之征伐（1765、1792年；《大英百科全书》1911年版），至1812年与公司之条约止：罗阇割奇科迪与马诺利，并将其与他国之关系交英国仲裁（R7 a；确定性有争议：英文维基将戈尔哈布尔之条约关系定于1818年以后）。名义终止：1949年（土邦并入孟买邦）。' + KOT[1],
                  cert='disputed', sp='exact', ep='exact')],
              [P(1710, 1762, 'Tarabai and Sambhaji of Kolhapur', '塔拉巴伊与戈尔哈布尔之桑巴吉', 'From the split of the Maratha state (1710): Tarabai\'s regency at Panhala, Rajasbai\'s coup (1714), Sambhaji\'s wars with Satara and the Treaty of Warna (1731), his death (1760) and Jijabai\'s interregnum, until the adoption of Shivaji (1762).',
                 '自马拉塔国分立（1710年）起：塔拉巴伊于本哈拉摄政，拉贾斯拜之政变（1714年），桑巴吉与萨塔拉之战及《瓦尔纳条约》（1731年），其卒（1760年）与吉贾拜之空位期，至收养希瓦吉（1762年）止。'),
               P(1762, 1812, 'Jijabai and Shivaji of Kolhapur', '吉贾拜与戈尔哈布尔之希瓦吉', 'From the adoption of Shivaji (1762): Jijabai\'s regency (to 1773), the move to Kolhapur (1782), the expeditions against the pirates (1765, 1792), until the treaty of 1812.',
                 '自收养希瓦吉（1762年）起：吉贾拜摄政（至1773年），迁至戈尔哈布尔（1782年），讨伐海盗之役（1765、1792年），至1812年条约止。')],
              reason='added (S151 C172 test, D8 a)')
    ADD_IDS.append(KOL)
BATCH = LEGACY + ADD_IDS

# ------------------------------------------------------------------ 4. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
LIM = g('C', 'Limited evidence; ordinary for the region and time.', '证据有限；本地区当时一般水平。')
SOC_C = g('C', 'Ordinary for the time: caste strata, recurrent dearth.', '同时代一般水平：种姓分层，时有饥荒。')
T_MAT = g('C', 'Cavalry, matchlocks and artillery of the region.', '本地区通行之骑兵、火绳枪与火炮。')
def M(a, y, asrc, nen, nzh, p, dens=None, amethod='estimate', acert='disputed', pmethod='estimate', psrc=W, pcert='disputed', pnote=None):
    pe = pnote or ('Population: estimate from an assumed density of {d}/km² over the stored area (order of magnitude; disputed).'.format(d=dens),
                   '人口：按所存面积与每平方公里{d}人之假定密度估计（数量级；有争议）。'.format(d=dens))
    return (a, y, amethod, asrc, acert, p, y, pmethod, psrc, pcert, 'Area: ' + nen + ' ' + pe[0], '面积：' + nzh + pe[1])
def EST(a, y, en, zh, p, src=W):
    return M(a, y, src, f'estimate for {en} (order of magnitude).', f'据{zh}估计（数量级）。', p, dens=round(p * 1000 / a, 1))
def CLI(a, y, en, zh, p):
    return M(a, y, CLIO, f'Cliopatria v0.21 polygon ({en}).', f'Cliopatria v0.21多边形（{zh}）。', p, dens=round(p * 1000 / a, 1), amethod='gis', acert='probable')
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)
SPEC = {}
# --- Maratha Empire
MAR_G1 = g('B', 'Peshwa\'s secretariat at Pune; hereditary chiefs with assigned shares of revenue.', '浦那佩什瓦之秘书署；世袭首领分享指定岁入。')
SPEC[MAR] = []
if A1:
    SPEC[MAR].append(X3(1656, 1665, 'Shivaji\'s rise', '希瓦吉之崛起', 'From the seizure of Javali (1656): Pratapgad (1659), the peace with Bijapur (1662) and the sack of Surat (1664), until the Treaty of Purandar (1665).',
                        '自取贾瓦利（1656年）起：普拉塔普加德（1659年），与比贾布尔之和（1662年）及洗劫苏拉特（1664年），至《普兰达尔条约》（1665年）止。',
                        EST(20, 1662, 'the Pune jagir, Javali and the Konkan forts', '浦那贾吉尔、贾瓦利与康坎诸堡', 1.2),
                        CC(ORD, g('B', 'Killed Afzal Khan at Pratapgad (1659) and sacked Surat (1664).', '于普拉塔普加德杀阿夫扎尔汗（1659年），洗劫苏拉特（1664年）。'), ORD,
                           g('C', 'Hill forts and light cavalry; matchlocks.', '山堡与轻骑；火绳枪。'), g('C', 'Personal rule through fort commanders and deshmukhs.', '通过堡垒指挥官与德什穆克个人统治。'), SOC_C)))
SPEC[MAR] += [
    X3(MAR_S if not A1 else 1670, 1689, 'Chhatrapati Shivaji and Sambhaji', '贾特拉帕蒂希瓦吉与桑巴吉',
       ('After the dependency gap: the war resumed (1670), the coronation at Raigad (1674), ' if A1 else 'From the coronation at Raigad (1674): ') + 'the southern campaign to Gingee and Vellore (1677–1678), Sambhaji\'s war with Aurangzeb, until his capture and execution (1689).',
       ('依附中断之后：再战（1670年），于赖加德加冕（1674年），' if A1 else '自于赖加德加冕（1674年）起：') + '南征金吉与韦洛尔（1677—1678年），桑巴吉与奥朗则布之战，至其被俘处死（1689年）止。',
       CLI(34, 1680, 'Maratha Empire, 1677–1686', '马拉塔帝国，1677—1686年', 3.6),
       CC(g('C', 'Chauth levied on Mughal and Bijapur lands; Surat sacked again (1670).', '向莫卧儿与比贾布尔之地征乔特；再掠苏拉特（1670年）。'),
          g('B', 'Recovered the ceded forts; conquered Gingee and Vellore (1677–1678).', '收复所割诸堡；征服金吉与韦洛尔（1677—1678年）。'), ORD,
          g('B', 'Sea forts such as Sindhudurg and a Maratha navy; the hill-fort system.', '辛杜杜尔格等海堡与马拉塔水师；山堡体系。'),
          g('B', 'Council of eight ministers (Ashta Pradhan); salaried officials and revenue assessment.', '八大臣会议；领俸官员与田赋估定。'), SOC_C)),
    X3(1689, 1707, 'War of Maratha independence', '马拉塔独立战争', 'From Sambhaji\'s execution (1689): Rajaram at Gingee (1689–1698), Tarabai\'s regency for Shivaji II and the war against Aurangzeb\'s armies, until his death and the release of Shahu (1707).',
       '自桑巴吉被处死（1689年）起：拉贾拉姆坚守金吉（1689—1698年），塔拉巴伊为希瓦吉二世摄政并抗击奥朗则布之军，至其卒与沙胡获释（1707年）止。',
       CLI(33, 1690, 'Maratha Empire, 1687–1690', '马拉塔帝国，1687—1690年', 3.4),
       CC(g('D', 'Two decades of war devastated the Deccan; revenue from raids.', '二十年战争使德干残破；岁入赖于袭掠。'),
          g('B', 'Wore down Aurangzeb\'s armies; raided Malwa and Gujarat (1703–1706).', '拖垮奥朗则布之军；袭掠马尔瓦与古吉拉特（1703—1706年）。'), ORD, T_MAT,
          g('C', 'Court at Gingee, then Satara; commanders acting on their own.', '宫廷先在金吉后在萨塔拉；诸将各自为战。'),
          g('D', 'The Deccan famine of 1702–1704 amid the war.', '战乱中之德干大饥荒（1702—1704年）。'))),
    X3(1707, 1749, 'Shahu and the early Peshwas', '沙胡与早期佩什瓦', 'From the release of Shahu (1707): the civil war with Tarabai and the split of Kolhapur (1710), the Mughal sanads (1719), Palkhed (1728), Bhopal and the raid on Delhi (1737), until Shahu\'s death (1749).',
       '自沙胡获释（1707年）起：与塔拉巴伊之内战及戈尔哈布尔分立（1710年），莫卧儿敕令（1719年），帕尔凯德（1728年），博帕尔与袭德里（1737年），至沙胡卒（1749年）止。',
       CLI(396, 1748, 'Maratha Empire, 1748–1751', '马拉塔帝国，1748—1751年', 24),
       CC(g('B', 'Chauth and sardeshmukhi over the Deccan, Malwa and Gujarat (sanads of 1719).', '于德干、马尔瓦与古吉拉特征收乔特与萨尔德什穆基（1719年敕令）。'),
          g('A', 'Baji Rao routed the Nizam (Palkhed 1728, Bhopal 1737) and raided Delhi (1737).', '巴吉·拉奥大败尼扎姆（帕尔凯德1728年、博帕尔1737年）并袭德里（1737年）。'), ORD, T_MAT, MAR_G1, SOC_C)),
    X3(1749, 1761, 'Peshwa rule to Panipat', '佩什瓦执政至帕尼帕特', 'From Shahu\'s death (1749) and the Sangola agreement (1750) the Peshwa ruled in the Chhatrapati\'s name: Bengal\'s and the Rohillas\' lands, Attock and Peshawar (1758), until the defeat at Panipat (1761).',
       '自沙胡卒（1749年）与桑戈拉协议（1750年）起，佩什瓦以贾特拉帕蒂之名执政：孟加拉与罗希拉之地，阿托克与白沙瓦（1758年），至帕尼帕特之败（1761年）止。',
       CLI(1017, 1758, 'Maratha Empire, 1757–1761, with the later confederates\' lands', '马拉塔帝国，1757—1761年，含后来诸邦联首领之地', 50),
       CC(g('B', 'Revenue of the empire at its height; Pune grew into a large city.', '帝国岁入达于极盛；浦那成为大城。'),
          g('A', 'Reached Attock and Peshawar (1758); routed at Panipat (1761).', '兵至阿托克与白沙瓦（1758年）；帕尼帕特大败（1761年）。'),
          g('C', 'Marathi bakhar chronicles; the Parvati temple at Pune.', '马拉地语编年（巴喀尔）；浦那帕尔瓦蒂神庙。'), T_MAT,
          g('B', 'Peshwa\'s daftar with revenue records; the Chhatrapati a figurehead at Satara.', '佩什瓦档案署掌岁入册籍；贾特拉帕蒂居萨塔拉为虚君。'), SOC_C)),
    X3(1761, 1802, 'Recovery and the confederacy', '复兴与邦联', 'From Panipat (1761): Madhavrao\'s recovery, Narayanrao\'s murder (1773), Nana Fadnavis\' regency, the First Anglo-Maratha War and Salbai (1782), Kharda (1795), until Poona and the Treaty of Bassein (1802).',
       '自帕尼帕特（1761年）起：马达夫拉奥之复兴，纳拉扬拉奥遇害（1773年），纳纳·法德纳维斯摄政，第一次英马战争与萨尔拜（1782年），卡尔达（1795年），至浦那之战与《巴塞因条约》（1802年）止。',
       EST(300, 1780, 'the Peshwa\'s own lands in the Deccan, the Konkan, Khandesh and Bundelkhand; the confederates\' lands counted to Gwalior, Indore and Nagpur (§7b)', '佩什瓦于德干、康坎、坎德什与本德尔坎德之直辖地；诸邦联首领之地计入瓜廖尔、印多尔与那格浦尔（§7b）', 15),
       CC(g('C', 'Revenue strained by war, debts and the confederates\' independence.', '岁入为战争、债务及诸邦联首领之自立所困。'),
          g('B', 'Won the First Anglo-Maratha War (Salbai 1782); beat the Nizam at Kharda (1795).', '赢得第一次英马战争（1782年萨尔拜）；于卡尔达击败尼扎姆（1795年）。'), ORD, T_MAT,
          g('B', 'Nana Fadnavis\' administration; succession murders and strife (1773, 1795–1802).', '纳纳·法德纳维斯之治理；继承谋杀与内争（1773年、1795—1802年）。'), SOC_C))]
# --- Nawabs of Bengal
BEN_A = 'Nawabs of Bengal'
SPEC[BEN] = [
    X3(1717, 1740, 'Nasiri nawabs', '纳西里诸纳瓦卜', 'From Murshid Quli Khan\'s appointment (1717): the revenue settlement and the move to Murshidabad, Shuja-ud-Din and Sarfaraz Khan, until Alivardi Khan\'s victory at Giria (1740).',
       '自穆尔希德·库利汗受任（1717年）起：田赋厘定与迁都穆尔希达巴德，舒贾丁与萨尔法拉兹汗，至阿里瓦尔迪汗吉里亚之胜（1740年）止。',
       CLI(385, 1730, 'Nawabs of Bengal, 1727–1743', '孟加拉纳瓦卜，1727—1743年', 25),
       CC(g('A', 'Muslin, silk and saltpetre exports through the European companies; Jagat Seth banking.', '经欧洲诸公司出口细布、丝与硝石；贾加特·塞特之银行业。'),
          g('C', 'Held its own; tribute remitted to Delhi.', '自保有余；向德里纳贡。'), ORD, ORD,
          g('B', 'Murshid Quli\'s revenue farming system; diwani and nizamat in one hand.', '穆尔希德·库利之包税制度；迪瓦尼与尼扎马特集于一手。'), SOC_C)),
    X3(1740, 1757, 'Alivardi Khan and Siraj ud-Daulah', '阿里瓦尔迪汗与西拉杰·乌德·达乌拉', 'From Giria (1740): the Maratha invasions and the cession of Orissa\'s chauth (1742–1751), Siraj ud-Daulah\'s capture of Calcutta (1756), until Plassey (1757).',
       '自吉里亚（1740年）起：马拉塔入侵与割奥里萨之乔特（1742—1751年），西拉杰·乌德·达乌拉攻取加尔各答（1756年），至普拉西（1757年）止。',
       CLI(385, 1745, 'Nawabs of Bengal, 1744–1751', '孟加拉纳瓦卜，1744—1751年', 26),
       CC(g('B', 'Trade continued but the Maratha raids wasted western Bengal.', '贸易持续，然马拉塔袭掠使西孟加拉残破。'),
          g('C', 'Repelled the Maratha raids but ceded Orissa\'s revenue (1751); lost at Plassey.', '击退马拉塔袭掠然割奥里萨岁入（1751年）；败于普拉西。'), ORD, ORD,
          g('B', 'Alivardi\'s strong rule; the succession quarrel and the conspiracy of 1757.', '阿里瓦尔迪之强力统治；继承之争与1757年之密谋。'), SOC_C))]
# --- Oudh
SPEC[OUD] = [
    X3(1722, 1754, 'Saadat Khan and Safdar Jang', '萨阿达特汗与萨夫达尔·姜', 'From Saadat Khan\'s appointment (1722): Faizabad, his defeat of the Marathas (1737) and Karnal (1739), Safdar Jang as Mughal wazir (1748–1753), until his death (1754).',
       '自萨阿达特汗受任（1722年）起：法扎巴德，击败马拉塔（1737年）与卡尔纳尔（1739年），萨夫达尔·姜任莫卧儿首相（1748—1753年），至其卒（1754年）止。',
       CLI(103, 1740, 'Nawab of Awadh, 1727–1743', '奥德纳瓦卜，1727—1743年', 12),
       CC(g('B', 'Fertile Awadh and Allahabad; revenue farming under Saadat Khan.', '阿瓦德与安拉阿巴德沃土；萨阿达特汗之包税。'),
          g('C', 'Beat Maratha raiders (1737); Safdar Jang\'s wars with the Rohillas.', '击退马拉塔袭掠者（1737年）；萨夫达尔·姜与罗希拉之战。'),
          g('C', 'Persianate court at Faizabad; Shia observance.', '法扎巴德之波斯化宫廷；什叶派礼俗。'), T_MAT,
          g('B', 'Mughal provincial administration made hereditary; revenue farming.', '莫卧儿省级行政世袭化；包税。'), SOC_C)),
    X3(1754, 1775, 'Shuja-ud-Daula', '舒贾·乌德·道拉', 'From Shuja-ud-Daula\'s accession (1754): Panipat (1761) on the Durrani side, Buxar (1764) and the Treaty of Allahabad (1765), the Rohilla War (1774), until his death (1775).',
       '自舒贾·乌德·道拉即位（1754年）起：帕尼帕特（1761年）站在杜兰尼一方，巴克萨尔（1764年）与《安拉阿巴德条约》（1765年），罗希拉战争（1774年），至其卒（1775年）止。',
       CLI(103, 1765, 'Nawab of Awadh, 1762–1768', '奥德纳瓦卜，1762—1768年', 13),
       CC(g('B', 'Awadh\'s revenue rebuilt after Buxar to pay the indemnity.', '巴克萨尔后重建阿瓦德岁入以付赔款。'),
          g('C', 'Defeated at Buxar (1764); conquered Rohilkhand with Company troops (1774).', '败于巴克萨尔（1764年）；借公司军征服罗希尔坎德（1774年）。'), ORD,
          g('C', 'New battalions drilled by French officers after Buxar.', '巴克萨尔后由法国军官训练之新营。'),
          g('B', 'Hereditary nawab-wazir with a revenue administration.', '世袭纳瓦卜兼首相，设田赋行政。'), SOC_C)),
    X3(1775, 1798, 'Asaf-ud-Daula at Lucknow', '阿萨夫·乌德·道拉于勒克瑙', 'From Asaf-ud-Daula\'s accession (1775): the move to Lucknow and the Treaty of Faizabad (1775), the Bara Imambara (1784), until Wazir Ali Khan\'s deposition and the treaty of 1798.',
       '自阿萨夫·乌德·道拉即位（1775年）起：迁都勒克瑙与《法扎巴德条约》（1775年），大伊玛目堂（1784年），至瓦齐尔·阿里汗被废与1798年条约止。',
       CLI(116, 1795, 'Nawab of Awadh, 1794–1795', '奥德纳瓦卜，1794—1795年', 14),
       CC(g('B', 'Lucknow\'s crafts and markets; heavy subsidy payments to the Company.', '勒克瑙之手工业与市场；向公司缴付沉重之附属军费。'),
          g('D', 'Defence left to the Company\'s subsidiary brigade.', '防务委于公司附属旅团。'),
          g('B', 'Lucknow\'s Bara Imambara and Rumi Darwaza; Urdu poetry of Mir and Sauda.', '勒克瑙大伊玛目堂与鲁米门；米尔与绍达之乌尔都语诗。'), ORD,
          g('C', 'Revenue dissipated; the Company\'s resident gained control.', '岁入散失；公司驻扎官渐握实权。'), SOC_C))]
# --- Hyderabad
SPEC[HYD] = [
    X3(1724, 1748, 'Asaf Jah I', '阿萨夫·贾一世', 'From Shakar Kheda (1724): the Deccan subahs ruled from Aurangabad, the defeats at Palkhed (1728) and Bhopal (1737), until Asaf Jah\'s death (1748).',
       '自沙卡尔凯达（1724年）起：自奥兰加巴德统治德干诸省，败于帕尔凯德（1728年）与博帕尔（1737年），至阿萨夫·贾卒（1748年）止。',
       CLI(261, 1740, 'Hyderabad State, 1727–1743', '海得拉巴土邦，1727—1743年', 15),
       CC(g('B', 'Revenue of the six Deccan subahs; Golconda\'s diamonds and textiles.', '德干六省之岁入；戈尔康达之钻石与纺织。'),
          g('C', 'Won Shakar Kheda (1724) but was beaten by Baji Rao (1728, 1737).', '胜于沙卡尔凯达（1724年），然屡败于巴吉·拉奥（1728、1737年）。'),
          g('C', 'Persianate court at Aurangabad; Asaf Jah\'s Persian verse.', '奥兰加巴德之波斯化宫廷；阿萨夫·贾之波斯语诗。'), T_MAT,
          g('B', 'Mughal Deccan administration under a hereditary nizam; jagirdars.', '世袭尼扎姆治下之莫卧儿德干行政；贾吉达尔。'), SOC_C)),
    X3(1748, 1762, 'Succession wars', '继承战争', 'From Asaf Jah\'s death (1748): Nasir Jung and Muzaffar Jung with French and English backing, Salabat Jung under Bussy\'s protection, Udgir (1760), until Nizam Ali Khan\'s seizure of power (1762).',
       '自阿萨夫·贾卒（1748年）起：纳西尔·姜与穆扎法尔·姜各得法英支持，萨拉巴特·姜受布西保护，乌德吉尔（1760年），至尼扎姆·阿里汗夺权（1762年）止。',
       CLI(261, 1755, 'Hyderabad State, 1752–1756', '海得拉巴土邦，1752—1756年', 16),
       CC(g('C', 'Northern Circars\' revenue assigned to Bussy\'s French troops (1753).', '北部诸县岁入划归布西之法军（1753年）。'),
          g('D', 'Dependent on Bussy\'s French force; defeated at Udgir (1760).', '依赖布西之法军；败于乌德吉尔（1760年）。'), ORD, T_MAT,
          g('D', 'Three nizams in four years: murders and French-backed successions.', '四年三易尼扎姆：谋杀与法国支持之继位。'), SOC_C)),
    X3(1762, 1798, 'Nizam Ali Khan', '尼扎姆·阿里汗', 'From Nizam Ali Khan\'s seizure of power (1762): the move to Hyderabad (1763), the wars with Mysore, Kharda (1795) and Raymond\'s French corps, until the subsidiary treaty (1798).',
       '自尼扎姆·阿里汗夺权（1762年）起：迁都海得拉巴（1763年），与迈索尔之战，卡尔达（1795年）与雷蒙之法国兵团，至附属条约（1798年）止。',
       CLI(184, 1780, 'Hyderabad State, 1780–1787', '海得拉巴土邦，1780—1787年', 12),
       CC(ORD, g('C', 'Joined the alliances against Mysore; routed by the Marathas at Kharda (1795).', '加入反迈索尔同盟；于卡尔达为马拉塔所败（1795年）。'), ORD,
          g('C', 'French-trained corps of Raymond with a gun foundry.', '雷蒙之法式兵团并设铸炮厂。'),
          g('B', 'Long reign of Nizam Ali; ministers ran the revenue system.', '尼扎姆·阿里长期在位；诸大臣主持田赋。'), SOC_C))]
# --- Nagpur
NAG_G = g('C', 'Military chiefs ruling through kinsmen and officers.', '军事首领依靠宗亲与将官统治。')
SPEC[NAG] = [
    X3(1739, 1755, 'Raghuji I Bhonsle', '拉古吉一世·蓬斯勒', 'From the taking of Nagpur (1739): the Bengal campaigns and Orissa\'s revenue (1751), Chanda, Chhattisgarh and Sambalpur, until Raghuji\'s death (1755).',
       '自取那格浦尔（1739年）起：孟加拉之役与奥里萨岁入（1751年），昌达、恰蒂斯加尔与桑巴尔普尔，至拉古吉卒（1755年）止。',
       EST(180, 1752, 'Berar, Gondwana, Chhattisgarh and Cuttack', '贝拉尔、贡德瓦纳、恰蒂斯加尔与卡塔克', 5),
       CC(ORD, g('B', 'Raided Bengal for a decade and won Orissa\'s revenue (1751).', '袭掠孟加拉十年，取得奥里萨岁入（1751年）。'), ORD, T_MAT, NAG_G, SOC_C)),
    X3(1755, 1772, 'Janoji Bhonsle', '贾诺吉·蓬斯勒', 'From Janoji\'s accession (1755): his wars between the Peshwa and the Nizam and the sack of Nagpur by both (1765), until his death and the succession war (1772).',
       '自贾诺吉即位（1755年）起：其周旋于佩什瓦与尼扎姆之间之战及二者洗劫那格浦尔（1765年），至其卒与继承战争（1772年）止。',
       EST(200, 1765, 'Berar, Gondwana, Chhattisgarh, Cuttack and Mandla', '贝拉尔、贡德瓦纳、恰蒂斯加尔、卡塔克与曼德拉', 6),
       CC(ORD, g('C', 'Nagpur sacked by the Peshwa and the Nizam (1765).', '那格浦尔遭佩什瓦与尼扎姆洗劫（1765年）。'), ORD, T_MAT,
          g('C', 'Succession war (1772); Mudhoji ruled as regent.', '继承战争（1772年）；穆德霍吉以摄政统治。'), SOC_C)),
    X3(1772, 1816, 'Mudhoji\'s regency and Raghuji II', '穆德霍吉摄政与拉古吉二世', 'From the accession of the child Raghuji II under Mudhoji\'s regency (1772): Mandla (1785), Hoshangabad, the Company resident (1799), Assaye, Argaon and the Treaty of Deogaon (1803), until the subsidiary treaty (1816).',
       '自幼主拉古吉二世于穆德霍吉摄政下即位（1772年）起：曼德拉（1785年），霍尚加巴德，公司驻扎官（1799年），阿萨耶、阿尔冈与《德奥冈条约》（1803年），至附属条约（1816年）止。',
       EST(220, 1800, 'the Nagpur kingdom before the cessions of 1803', '1803年割地以前之那格浦尔王国', 6.5),
       CC(g('C', 'Revenue cut by a third after Deogaon (1803).', '德奥冈后岁入减三分之一（1803年）。'),
          g('D', 'Defeated at Assaye and Argaon (1803).', '败于阿萨耶与阿尔冈（1803年）。'), ORD, T_MAT, NAG_G, SOC_C))]
# --- Sikh Confederacy
SC_G = g('C', 'Misl chiefs meeting in the Sarbat Khalsa; no central administration.', '诸米斯尔首领会于萨尔巴特·卡尔萨；无中央行政。')
SPEC[SCF] = [
    X3(1748, 1765, 'Dal Khalsa against the Durranis', '达尔·卡尔萨抗杜兰尼', 'From the gurmata of 1748: the Durrani invasions, the Vadda Ghalughara (1762) and Sirhind (1764), until the capture of Lahore and the first Sikh coins (1765).',
       '自1748年之决议起：杜兰尼诸次入侵，大屠杀（1762年）与锡尔欣德（1764年），至取拉合尔并首铸锡克钱币（1765年）止。',
       CLI(63, 1762, 'Sikh Confederacy, 1762', '锡克邦联，1762年', 2.5),
       CC(ORD, g('B', 'Defeated the Durrani governors; took Sirhind (1764) and Lahore (1765).', '击败杜兰尼诸总督；取锡尔欣德（1764年）与拉合尔（1765年）。'), ORD, T_MAT, SC_G, SOC_C)),
    X3(1765, 1799, 'Rule of the misls', '诸米斯尔之治', 'From the capture of Lahore (1765): the misls\' rule over the Punjab, the rebuilt Harmandir Sahib, the raids into the Doab and Delhi (1783), until Ranjit Singh took Lahore (1799).',
       '自取拉合尔（1765年）起：诸米斯尔统治旁遮普，重建金庙，袭掠河间地与德里（1783年），至兰吉特·辛格取拉合尔（1799年）止。',
       CLI(63, 1780, 'Sikh Confederacy, 1772–1798', '锡克邦联，1772—1798年', 3.5),
       CC(ORD, g('B', 'Raided the Doab and Delhi (1783); held the Punjab against Zaman Shah (1798).', '袭掠河间地与德里（1783年）；抵御扎曼·沙保有旁遮普（1798年）。'),
          g('B', 'Harmandir Sahib rebuilt at Amritsar (1764–1776); Sikh shrines and coins.', '阿姆利则金庙重建（1764—1776年）；锡克圣祠与钱币。'), T_MAT,
          g('C', 'Feuding misls; the Sarbat Khalsa lapsed after the 1760s.', '诸米斯尔相争；1760年代后萨尔巴特·卡尔萨渐废。'), SOC_C))]
# --- Gwalior
SPEC[GWA] = [
    X3(1761, 1771, 'Scindia succession after Panipat', '帕尼帕特后辛迪亚之继承', 'From Panipat (c. 1761): the disputed succession, Mahadji\'s return to Malwa (1764) and recovery of his lands, until he restored Shah Alam II at Delhi (1771).',
       '自帕尼帕特（约1761年）起：继承之争，马哈吉重返马尔瓦（1764年）并收复其地，至其于德里扶沙·阿拉姆二世复位（1771年）止。',
       EST(62, 1765, 'Scindia\'s lands in Malwa around Ujjain', '辛迪亚于乌贾因周围之马尔瓦领地', 3.5),
       CC(ORD, g('C', 'Recovered the Malwa lands after Panipat.', '帕尼帕特后收复马尔瓦领地。'), ORD, T_MAT, g('C', 'Disputed succession; rule through Maratha officers.', '继承有争议；依靠马拉塔将官统治。'), SOC_C)),
    X3(1771, 1794, 'Mahadji Scindia at Delhi', '马哈吉·辛迪亚于德里', 'From Shah Alam\'s restoration (1771): the First Anglo-Maratha War and Salbai (1782), the regency of the empire (1784), de Boigne\'s brigades and Lakheri (1793), until Mahadji\'s death (1794).',
       '自沙·阿拉姆复位（1771年）起：第一次英马战争与萨尔拜（1782年），帝国摄政（1784年），德布瓦涅之旅团与拉凯里（1793年），至马哈吉卒（1794年）止。',
       EST(180, 1790, 'Malwa, Gwalior and the upper Doab; the emperor\'s Delhi territory recorded as an administration and not counted', '马尔瓦、瓜廖尔与上河间地；皇帝之德里领地作为行政记录，不计', 9),
       CC(g('B', 'Revenue of Malwa and Hindustan; jagirs assigned to the brigades.', '马尔瓦与印度斯坦之岁入；以贾吉尔供养旅团。'),
          g('A', 'De Boigne\'s brigades dominated Hindustan (Patan, Merta 1790; Lakheri 1793).', '德布瓦涅之旅团称雄印度斯坦（1790年帕坦、梅尔塔；1793年拉凯里）。'), ORD,
          g('B', 'European-drilled brigades; artillery cast under de Boigne at Agra.', '欧式训练之旅团；德布瓦涅于阿格拉铸炮。'),
          g('B', 'Mahadji as the emperor\'s regent; brigades paid from assigned districts.', '马哈吉任皇帝之摄政；以划拨之县供养旅团。'), SOC_C)),
    X3(1794, GWA_E, 'Daulat Rao Scindia', '道拉特·拉奥·辛迪亚', 'From Daulat Rao\'s accession (1794): the wars of the Bais, Assaye and Laswari (1803), ' + ('Chanderi (1811) and the Pindaris, until the Treaty of Gwalior (1817).' if A4 else 'until the Treaty of Burhanpur (1804).'),
       '自道拉特·拉奥即位（1794年）起：诸王妃之战，阿萨耶与拉斯瓦里（1803年），' + ('钱德里（1811年）与平达里，至《瓜廖尔条约》（1817年）止。' if A4 else '至《布尔汉布尔条约》（1804年）止。'),
       EST(150, 1800, 'Scindia\'s dominions before the cessions of 1803', '1803年割地以前之辛迪亚领地', 8),
       CC(ORD, g('D', 'Perron\'s brigades destroyed at Assaye and Laswari (1803).', '佩龙之旅团于阿萨耶与拉斯瓦里覆没（1803年）。'), ORD, T_MAT,
          g('C', 'Court torn by the Bais\' war and the Pindari leaders.', '宫廷为诸王妃之战与平达里首领所扰。'), SOC_C))]
# --- Indore
SPEC[IND] = [
    X3(1761, 1767, 'Malhar Rao Holkar', '马尔哈尔·拉奥·霍尔卡', 'Short phase: from the inclusion after Panipat to Ahilyabai\'s government. From Panipat (c. 1761): Malhar Rao\'s wars in Hindustan and Male Rao, until Ahilyabai took the government (1767).',
       '短阶段：自帕尼帕特后计入至阿希利娅·拜执政。自帕尼帕特（约1761年）起：马尔哈尔·拉奥于印度斯坦之战与马莱·拉奥，至阿希利娅·拜执政（1767年）止。',
       EST(50, 1765, 'Holkar\'s lands in Malwa and Khandesh', '霍尔卡于马尔瓦与坎德什之领地', 2.5),
       CC(ORD, g('C', 'Malhar Rao\'s campaigns in Hindustan after Panipat.', '帕尼帕特后马尔哈尔·拉奥于印度斯坦之征战。'), ORD, T_MAT, g('C', 'Personal rule through Maratha officers.', '依靠马拉塔将官个人统治。'), SOC_C)),
    X3(1767, 1795, 'Ahilyabai Holkar', '阿希利娅·拜·霍尔卡', 'From Ahilyabai\'s accession (1767): her government at Maheshwar with Tukoji commanding the army, the temples and ghats across India, until her death (1795).',
       '自阿希利娅·拜即位（1767年）起：其于马赫什瓦尔执政，图科吉统军，于全印度修建神庙与河坛，至其卒（1795年）止。',
       EST(65, 1780, 'Holkar\'s lands in Malwa, Khandesh and Nimar', '霍尔卡于马尔瓦、坎德什与尼马尔之领地', 3.8),
       CC(g('B', 'Maheshwar\'s weaving and trade under light assessment.', '轻赋之下马赫什瓦尔之织造与贸易。'),
          g('C', 'Tukoji led Holkar\'s army in the north.', '图科吉于北方率霍尔卡之军。'),
          g('B', 'Rebuilt the Kashi Vishwanath temple (1780) and temples and ghats across India.', '重建卡西维什瓦纳特神庙（1780年）并于全印度修建神庙与河坛。'), T_MAT,
          g('B', 'Ahilyabai\'s personal administration and justice, praised by Malcolm.', '阿希利娅·拜亲理政务与司法，为马尔科姆所称道。'),
          g('B', 'Wells, rest houses and roads; relief in dearth.', '水井、旅舍与道路；荒年赈济。'))),
    X3(1795, 1818, 'Yashwant Rao and the wars', '亚什万特·拉奥与诸战', 'From Ahilyabai\'s death (1795): the succession war (1797–1799), Yashwant Rao\'s capture of Poona (1802) and war with the Company (1804–1805), Tulsi Bai\'s regency, until Mehidpur and Mandsaur (1818).',
       '自阿希利娅·拜卒（1795年）起：继承战争（1797—1799年），亚什万特·拉奥取浦那（1802年）并与公司交战（1804—1805年），图尔西·拜摄政，至梅希德布尔与曼德索尔（1818年）止。',
       EST(75, 1803, 'Holkar\'s dominions with the lands taken in Malwa and Rajputana', '霍尔卡领地并于马尔瓦与拉杰普塔纳所取之地', 3.5),
       CC(g('D', 'War and plunder ruined Malwa (1797–1806).', '战乱与劫掠使马尔瓦残破（1797—1806年）。'),
          g('B', 'Took Poona (1802); held off Lake until the Treaty of Rajghat (1805).', '取浦那（1802年）；抗莱克至《拉杰加特条约》（1805年）。'), ORD, T_MAT,
          g('D', 'Succession war, Yashwant Rao\'s madness and Tulsi Bai\'s murder (1817).', '继承战争，亚什万特·拉奥之疯癫与图尔西·拜遇害（1817年）。'), SOC_C))]
# --- Sikh Empire
SPEC[SKE] = [
    X3(1799, 1809, 'Ranjit Singh\'s unification', '兰吉特·辛格之统一', 'From the capture of Lahore (1799): the title of Maharaja (1801), Amritsar (1802) and the misls subdued, until the Treaty of Amritsar (1809).',
       '自取拉合尔（1799年）起：称摩诃罗阇（1801年），阿姆利则（1802年）与降服诸米斯尔，至《阿姆利则条约》（1809年）止。',
       CLI(60, 1805, 'Sikh Empire, 1803–1806', '锡克帝国，1803—1806年', 3.5),
       CC(ORD, g('B', 'United the misls of the central Punjab; took Lahore and Amritsar.', '统一中旁遮普诸米斯尔；取拉合尔与阿姆利则。'), ORD, T_MAT,
          g('C', 'Personal rule through misl chiefs brought into his service.', '依靠收编之米斯尔首领个人统治。'), SOC_C)),
    X3(1809, 1839, 'Conquests of Ranjit Singh', '兰吉特·辛格之征服', 'From the Treaty of Amritsar (1809): Kangra (1809), Attock (1813), Multan (1818), Kashmir (1819), Peshawar (1823–1834) and Ladakh (1834), the Fauj-i-Khas, until Ranjit Singh\'s death (1839).',
       '自《阿姆利则条约》（1809年）起：康格拉（1809年），阿托克（1813年），木尔坦（1818年），克什米尔（1819年），白沙瓦（1823—1834年）与拉达克（1834年），御营，至兰吉特·辛格卒（1839年）止。',
       CLI(349, 1838, 'Sikh Empire, 1836–1839', '锡克帝国，1836—1839年', 12),
       CC(g('B', 'Revenue of the Punjab, Kashmir\'s shawls and Multan\'s trade.', '旁遮普之岁入，克什米尔之披肩与木尔坦之贸易。'),
          g('A', 'European-drilled Fauj-i-Khas took Multan, Kashmir and Peshawar from the Afghans.', '欧式训练之御营自阿富汗人手中夺取木尔坦、克什米尔与白沙瓦。'),
          g('B', 'Gilded Harmandir Sahib; the Lahore court\'s painting and architecture.', '金庙贴金；拉合尔宫廷之绘画与建筑。'),
          g('B', 'Lahore foundries casting European-pattern artillery.', '拉合尔铸造欧式火炮。'),
          g('B', 'Diwans and kardars under Ranjit Singh\'s personal rule.', '兰吉特·辛格亲政之下之迪万与卡达尔。'), SOC_C)),
    X3(1839, 1846, 'Succession crisis and the Anglo-Sikh war', '继承危机与英锡战争', 'Short phase: the crisis that ended the empire. From Ranjit Singh\'s death (1839): Kharak Singh and Nau Nihal Singh, Chand Kaur, Sher Singh and Duleep Singh with the wazirs\' murders, the First Anglo-Sikh War, until Bhyrowal (1846).',
       '短阶段：终结帝国之危机。自兰吉特·辛格卒（1839年）起：卡拉克·辛格与瑙·尼哈尔·辛格，昌德·考尔，谢尔·辛格与杜利普·辛格及诸维齐尔遇害，第一次英锡战争，至巴伊罗瓦尔（1846年）止。',
       CLI(398, 1843, 'Sikh Empire, 1842–1845', '锡克帝国，1842—1845年', 13),
       CC(ORD, g('C', 'The Khalsa army beaten in the First Anglo-Sikh War (1845–1846).', '卡尔萨军败于第一次英锡战争（1845—1846年）。'), ORD, T_MAT,
          g('D', 'Four rulers and several wazirs murdered or killed in six years.', '六年间四主与数位维齐尔遇害或死于非命。'), SOC_C))]
for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

ADDSPEC = {}
ADDSPEC[BAN] = [(CLI(25, 1711, 'Sikhs, 1709–1712', '锡克人，1709—1712年', 1.5),
                 CC(g('C', 'Zamindari dues abolished and land given to its tillers; coins struck at Lohgarh.', '废除柴明达尔之租，授地予耕者；于洛加尔铸币。'),
                    g('B', 'Took Samana and Sirhind (1709–1710); fought Bahadur Shah\'s armies for five years.', '取萨马纳与锡尔欣德（1709—1710年）；与巴哈杜尔·沙之军周旋五年。'), ORD, T_MAT,
                    g('C', 'Rule by Khalsa commanders; seal and coins in the Gurus\' name.', '由卡尔萨将领统治；以诸古鲁之名用印铸币。'), SOC_C))]
ROH_G = g('C', 'Afghan chiefs holding districts under the nawab or regent.', '阿富汗首领于纳瓦卜或摄政之下据县。')
ADDSPEC[ROH] = ([] if A7 else [(EST(20, 1740, 'Katehir around Aonla', '奥恩拉周围之卡特希尔', 2.5), CC(ORD, ORD, ORD, T_MAT, ROH_G, SOC_C))]) + [
    (EST(25, 1750, 'Rohilkhand (Katehir) between the Ganges and Kumaon', '恒河与库马盎之间之罗希尔坎德（卡特希尔）', 2.6),
     CC(ORD, g('C', 'Retook Rohilkhand (1748); besieged by the Marathas and Oudh (1751–1752).', '收复罗希尔坎德（1748年）；遭马拉塔与奥德围攻（1751—1752年）。'), ORD, T_MAT, ROH_G, SOC_C)),
    (EST(30, 1765, 'Rohilkhand with Pilibhit and Najibabad', '罗希尔坎德兼皮利比特与纳吉巴巴德', 3.5),
     CC(ORD, g('C', 'Rohillas fought at Panipat (1761); overrun by the Marathas (1772).', '罗希拉参与帕尼帕特之战（1761年）；为马拉塔所蹂躏（1772年）。'),
        g('C', 'Mosques and gardens of Bareilly and Pilibhit.', '巴雷利与皮利比特之清真寺与园林。'), T_MAT,
        g('C', 'Council of Rohilla chiefs under the regent Hafiz Rahmat Khan.', '摄政哈菲兹·拉赫马特汗下之罗希拉首领会议。'), SOC_C))]
BHA_G = g('C', 'Jat clan chiefs under the raja\'s personal rule.', '罗阇亲政下之贾特氏族首领。')
ADDSPEC[BHA] = ([] if A2 else [(EST(15, 1735, 'Deeg, Thun and the Braj country', '迪格、图恩与布拉吉地区', 1.5), CC(ORD, ORD, ORD, T_MAT, BHA_G, SOC_C))]) + [
    (EST(70, 1761, 'the Jat lands of Suraj Mal with Agra, Mathura, Aligarh and Mewat', '苏拉吉·马尔之贾特领地兼阿格拉、马图拉、阿利格尔与梅瓦特', 7),
     CC(g('B', 'Revenue of the Braj country and Agra; prosperous Jat farmland.', '布拉吉地区与阿格拉之岁入；富庶之贾特农田。'),
        g('B', 'Held Kumher (1754) and Dig against Abdali (1760); took Agra (1761).', '守库姆赫尔（1754年）与迪格以抗阿卜达里（1760年）；取阿格拉（1761年）。'),
        g('B', 'Palaces and gardens of Deeg; the Lohagarh fort.', '迪格之宫苑；洛哈加尔堡。'), T_MAT, BHA_G, SOC_C)),
    (EST(50, 1768, 'the Jat kingdom before the loss of Agra', '失阿格拉以前之贾特王国', 5),
     CC(ORD, g('C', 'Sacked Delhi (1764) with Sikh allies; lost Agra to Najaf Khan (1774).', '联合锡克洗劫德里（1764年）；阿格拉失于纳贾夫汗（1774年）。'), ORD, T_MAT,
        g('C', 'Murders of two rajas and a regency.', '二罗阇遇害与摄政。'), SOC_C)),
    (EST(6, 1790, 'Bharatpur and Deeg (EB 1911: the state 1982 sq. m.)', '珀勒德布尔与迪格（《大英百科全书》1911年版：该邦1982平方英里）', 0.6, src=W + ';' + EBM),
     CC(ORD, g('C', 'Repulsed four British assaults on Bharatpur (1805).', '击退英军对珀勒德布尔之四次强攻（1805年）。'), ORD, T_MAT, BHA_G, SOC_C))] + (
    [(EST(5.2, 1815, 'Bharatpur State (EB 1911: 1982 sq. m.)', '珀勒德布尔邦（《大英百科全书》1911年版：1982平方英里）', 0.55, src=W + ';' + EBM),
      CC(ORD, g('D', 'Bharatpur stormed by Combermere (1826).', '珀勒德布尔为康伯米尔所攻破（1826年）。'), ORD, T_MAT,
         g('D', 'Succession dispute and usurpation (1823–1826).', '继承之争与篡位（1823—1826年）。'), SOC_C))] if A3 else [])
PAT_G = g('C', 'Raja\'s personal rule; primogeniture fixed by Ala Singh.', '罗阇亲政；阿拉·辛格定长子继承。')
ADDSPEC[PAT] = [
    (EST(12, 1775, 'Patiala with Sirhind\'s share and Bhatinda (EB 1911: 5412 sq. m. in 1901, with later gains)', '帕蒂亚拉兼所分锡尔欣德与巴廷达（《大英百科全书》1911年版：1901年5412平方英里，含后来所得）', 0.9, src=W + ';' + EBM),
     CC(ORD, g('C', 'Amar Singh took Bhatinda and the hill forts.', '阿马尔·辛格取巴廷达与山地诸堡。'), ORD, T_MAT, PAT_G, SOC_C)),
    (EST(13, 1795, 'Patiala before the Cis-Sutlej protection', '萨特莱杰河南岸保护以前之帕蒂亚拉', 1.0),
     CC(ORD, g('C', 'The ranis repelled the Marathas in the 1790s.', '诸王后于1790年代击退马拉塔。'), ORD, T_MAT,
        g('C', 'Child ruler; the ranis and diwans governed.', '幼主在位；诸王后与迪万执政。'),
        g('D', 'The Chalisa famine (1783) depopulated the country.', '恰利萨饥荒（1783年）致人口锐减。')))]
KAL_G = g('C', 'Kalhora pirs ruling through Baloch and Sindhi chiefs.', '卡尔霍拉皮尔依靠俾路支与信德首领统治。')
ADDSPEC[KAL] = ([] if A6 else [(EST(60, 1710, 'upper Sindh around Khudabad', '胡达巴德周围之上信德', 1.5), CC(ORD, ORD, ORD, T_MAT, KAL_G, SOC_C))]) + [
    (EST(112, 1730, 'Sindh from Sehwan to the Indus delta', '自塞赫万至印度河三角洲之信德', 2.0),
     CC(ORD, g('C', 'Wars with Kalat over Kacchi; held its own.', '与卡拉特争卡奇；自保有余。'),
        g('B', 'Shah Abdul Latif Bhittai\'s Sindhi poetry (the Risalo) under Kalhora patronage.', '卡尔霍拉庇护下沙·阿卜杜勒·拉蒂夫·比塔伊之信德语诗（《诗集》）。'), T_MAT, KAL_G, SOC_C)),
    (EST(90, 1745, 'Sindh less the lands ceded to Nadir Shah and Kalat', '信德减割予纳迪尔·沙与卡拉特之地', 2.1),
     CC(ORD, g('D', 'Beaten by Nadir Shah (1739); tribute to Persia and the Durranis.', '败于纳迪尔·沙（1739年）；向波斯与杜兰尼纳贡。'), ORD, T_MAT, KAL_G, SOC_C)),
    (EST(125, 1765, 'Sindh with the conquests in Kutch and the delta', '信德兼库奇与三角洲之所得', 2.6),
     CC(g('B', 'Indus inundation canals extended; Hyderabad founded (1768).', '扩展印度河泛滥渠；建海得拉巴（1768年）。'),
        g('C', 'Ghulam Shah\'s raids into Kutch (Jara, 1762).', '古拉姆·沙袭掠库奇（贾拉，1762年）。'), ORD, T_MAT, KAL_G, SOC_C))]
TAL_G = g('C', 'Rule shared among the Talpur branches of Hyderabad, Khairpur and Mirpur.', '海得拉巴、海尔布尔与米尔布尔诸塔尔普尔支系分治。')
ADDSPEC[TAL] = [
    (EST(112, 1800, 'Sindh with Karachi and Umarkot (enwiki: over 100,000 km²; the Cliopatria polygon, 535,000 km² for 1822–1835, includes Baluchistan and is not used)', '信德兼卡拉奇与乌默尔果德（英文维基：逾10万平方公里；Cliopatria多边形1822—1835年为53.5万平方公里，含俾路支斯坦，不采用）', 3.4),
     CC(ORD, g('C', 'Took Karachi from Kalat (1795) and Umarkot.', '自卡拉特取卡拉奇（1795年）与乌默尔果德。'), ORD, T_MAT, TAL_G, SOC_C)),
    (EST(118, 1830, 'Sindh under the Hyderabad, Khairpur and Mirpur mirs', '海得拉巴、海尔布尔与米尔布尔诸米尔治下之信德', 3.8),
     CC(g('C', 'Hunting reserves (shikargahs) over farmland; Indus trade restricted.', '以农田为猎苑；印度河贸易受限。'),
        g('C', 'Defeated Shah Shuja at Shikarpur (1834).', '于希卡尔布尔击败沙·舒贾（1834年）。'),
        g('C', 'Shia shrines of Hyderabad (Qadamgah) and Talpur tombs.', '海得拉巴之什叶派圣祠（足迹圣所）与塔尔普尔陵墓。'), T_MAT, TAL_G, SOC_C))]
KLT_G = g('C', 'Tribal confederacy of Brahui and Baloch sardars under the khan.', '汗统辖下之布拉灰与俾路支萨达尔部落联盟。')
KLT_C = g('D', 'Mainly oral Brahui and Baloch culture.', '以口述之布拉灰与俾路支文化为主。')
ADDSPEC[KLT] = [
    (EST(120, 1700, 'the Kalat highlands with Quetta, Mastung and Pishin', '卡拉特高原兼奎达、马斯通与皮欣', 0.4),
     CC(g('C', 'Pastoral and oasis economy; caravan routes to Sindh.', '游牧与绿洲经济；通信德之商路。'), g('C', 'Took Quetta, Mastung and Pishin from the Mughal governor.', '自莫卧儿总督手中取奎达、马斯通与皮欣。'), KLT_C, T_MAT, KLT_G, SOC_C)),
    (EST(200, 1730, 'Kalat with Kacchi and the Makran coast', '卡拉特兼卡奇与莫克兰沿海', 0.6),
     CC(g('C', 'Pastoral and oasis economy; caravan routes to Sindh.', '游牧与绿洲经济；通信德之商路。'), g('B', 'Abdullah Khan\'s raids from Kandahar to the Persian coast.', '阿卜杜拉汗自坎大哈至波斯沿岸之袭掠。'), KLT_C, T_MAT, KLT_G, SOC_C)),
    (EST(300, 1780, 'Kalat with Kacchi, Makran, Kharan and western Baluchistan to Bampur', '卡拉特兼卡奇、莫克兰、哈兰与西俾路支斯坦至巴姆普尔', 0.9),
     CC(ORD, g('B', 'Repulsed Ahmad Shah\'s siege (1758); twenty-five campaigns; the Talpurs tributary.', '击退艾哈迈德·沙之围（1758年）；二十五次征战；塔尔普尔纳贡。'),
        g('C', 'Brahui literature at court (Tuhfat al-Aja\'ib); own coinage.', '宫廷之布拉灰语文献（《奇珍录》）；自铸钱币。'), T_MAT,
        g('B', 'Grand vizier, standing army and a central bureaucracy under Nasir Khan I.', '纳西尔汗一世时之大维齐尔、常备军与中央官僚。'), SOC_C)),
    (EST(220, 1810, 'Kalat after the losses to the Talpurs and Persia', '失地于塔尔普尔与波斯后之卡拉特', 0.6),
     CC(ORD, g('D', 'Lost Karachi and western lands; Kalat stormed by the British (1839).', '失卡拉奇与西部诸地；卡拉特为英军攻破（1839年）。'), KLT_C, T_MAT,
        g('C', 'Sardars\' revolts against Mehrab Khan.', '萨达尔反叛梅赫拉布汗。'), SOC_C))]
BAH_G = g('C', 'Nawab ruling through Daudpotra kinsmen settled on canal lands.', '纳瓦卜依靠定居运河地之达乌德波特拉宗亲统治。')
ADDSPEC[BAH] = [
    (EST(35, 1760, 'the Daudpotra lands along the Sutlej (EB 1911: the state 15,918 sq. m.)', '萨特莱杰河沿岸之达乌德波特拉领地（《大英百科全书》1911年版：该邦15,918平方英里）', 0.5, src=W + ';' + EBM),
     CC(ORD, ORD, ORD, T_MAT, BAH_G, SOC_C)),
    (EST(40, 1790, 'Bahawalpur along the Sutlej, the Panjnad and the Indus', '萨特莱杰河、五河与印度河沿岸之巴哈瓦尔布尔', 0.6),
     CC(g('C', 'Canals dug by Daudpotra settlers.', '达乌德波特拉移民开渠。'), g('C', 'Threw off Afghan overlordship.', '摆脱阿富汗宗主。'), ORD, T_MAT, BAH_G, SOC_C)),
    (EST(41, 1825, 'Bahawalpur before its treaties with the Company', '与公司订约以前之巴哈瓦尔布尔', 0.65),
     CC(ORD, g('C', 'Held its land against the Sikhs south of the Sutlej.', '于萨特莱杰河南抵御锡克保有其地。'), ORD, T_MAT, BAH_G, SOC_C))]
if KOL:
    KOL_G = g('C', 'Raja with a regency and Maratha officers; forts of the Ghats.', '罗阇与摄政及马拉塔官员；西高止诸堡。')
    ADDSPEC[KOL] = [
        (EST(11, 1735, 'the Kolhapur lands with Panhala and Vishalgad', '戈尔哈布尔领地兼本哈拉与维沙尔加德', 0.65),
         CC(ORD, g('C', 'Fought Satara with the Nizam\'s help until Warna (1731).', '借尼扎姆之助与萨塔拉交战至瓦尔纳（1731年）。'), ORD, T_MAT, KOL_G, SOC_C)),
        (EST(8.5, 1790, 'Kolhapur (EB 1911: 3165 sq. m. with its jagirs)', '戈尔哈布尔（《大英百科全书》1911年版：连其贾吉尔共3165平方英里）', 0.55, src=W + ';' + EBM),
         CC(ORD, g('D', 'British expeditions against its piracy (1765, 1792).', '英国讨其海盗之征伐（1765、1792年）。'), ORD, T_MAT, KOL_G, SOC_C))]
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
        assert s <= int(v[1]) <= e, (sid, v[1])
        srcs = ';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x))
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=srcs)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row)
USED = set()
MAXR = max(int(x['ruler_id'][1:]) for x in d.t['rulers'])
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
RAJA, NAWAB, CHH, REG, REGN, MJ = 'title.raja', 'title.nawab', 'title.chhatrapati', 'title.regent', 'title.regent_shezheng', 'title.maharaja'
# --- Maratha Empire (enwiki "Maratha Empire", "Peshwa"; EB 1911 "Sivaji")
LM = ('enwiki "Maratha Empire" (Chhatrapatis)', '英文维基“马拉塔帝国”（贾特拉帕蒂）')
LP = ('enwiki "Peshwa" (list of Peshwas)', '英文维基“佩什瓦”（佩什瓦列表）')
if A1:
    R(MAR, None, 'Shivaji', '希瓦吉', 1656, 1665, RAJA, sp='circa', lst=LM, src=W + ';' + EBM, x_en='styled Raje; Bijapur jagirdar\'s son making his own wars', x_zh='称“拉杰”；比贾布尔贾吉达尔之子而自主征战')
    R(MAR, None, 'Shivaji', '希瓦吉', 1670, 1674, RAJA, lst=LM, src=W + ';' + EBM, x_en='title of Raja recognised by Aurangzeb (1668); renewed war from 1670', x_zh='奥朗则布承认其罗阇号（1668年）；1670年起再战')
R(MAR, 'R016062', 'Shivaji', '希瓦吉', 1674, 1680, CHH, lst=LM, src=W + ';' + EBM, x_en='crowned at Raigad on 6 June 1674; died 3 April 1680 (EB 1911: 5 April)', x_zh='1674年6月6日于赖加德加冕；1680年4月3日卒（《大英百科全书》1911年版：4月5日）')
R(MAR, 'R016063', 'Sambhaji', '桑巴吉', 1681, 1689, CHH, lst=LM, x_en='crowned January 1681 after Rajaram\'s brief installation (1680); executed by Aurangzeb (1689)', x_zh='拉贾拉姆短暂即位（1680年）后于1681年1月加冕；为奥朗则布处死（1689年）')
R(MAR, 'R016064', 'Rajaram', '拉贾拉姆', 1689, 1700, CHH, lst=LM, x_en='ruled from Gingee (1689–1698), then Satara', x_zh='自金吉（1689—1698年）后自萨塔拉统治')
R(MAR, 'R016065', 'Shivaji II', '希瓦吉二世', 1700, 1707, CHH, lst=LM, x_en='an infant under Tarabai\'s regency; later raja of Kolhapur', x_zh='塔拉巴伊摄政下之幼主；后为戈尔哈布尔罗阇')
R(MAR, 'R016066', 'Tarabai', '塔拉巴伊', 1700, 1707, REGN, 'regent', lst=LM)
R(MAR, 'R016067', 'Shahu', '沙胡', 1708, 1749, CHH, lst=LM, x_en='released by the Mughals (1707), crowned at Satara (January 1708)', x_zh='为莫卧儿所释（1707年），于萨塔拉加冕（1708年1月）')
R(MAR, 'R016068', 'Rajaram II', '拉贾拉姆二世', 1749, 1777, CHH, lst=LM, x_en='a figurehead at Satara under the Peshwa (Sangola agreement, 1750)', x_zh='佩什瓦之下居萨塔拉之虚君（1750年桑戈拉协议）')
R(MAR, 'R016069', 'Shahu II', '沙胡二世', 1777, 1802, CHH, lst=LM, x_en='a figurehead; reigned to 1808, after the end of the polity (1802)', x_zh='虚君；在位至1808年，在该政权终止（1802年）之后')
DEL('R016070', 'Pratap Singh (1808–1818) reigned after the end of the Maratha state at the Treaty of Bassein (1802; R7 a); his Satara state is outside the span (S172)')
for en, zh, s, e, xe, xz in [
        ('Balaji Bajirao', '巴拉吉·巴吉拉奥', 1749, 1761, 'Nanasaheb; Peshwa from 1740, ruler in the Chhatrapati\'s name after Shahu\'s death', '纳纳萨赫布；1740年起任佩什瓦，沙胡卒后以贾特拉帕蒂之名执政'),
        ('Madhavrao I', '马达夫拉奥一世', 1761, 1772, 'the recovery after Panipat', '帕尼帕特后之复兴'),
        ('Narayanrao', '纳拉扬拉奥', 1772, 1773, 'murdered by the Gardi guards', '为加尔迪卫兵所杀'),
        ('Raghunathrao', '拉古纳特拉奥', 1773, 1774, 'deposed by the Barbhai council', '为“十二人会议”所废'),
        ('Madhavrao II', '马达夫拉奥二世', 1774, 1795, 'an infant; Nana Fadnavis and the ministers governed', '幼主；纳纳·法德纳维斯与诸大臣执政'),
        ('Baji Rao II', '巴吉·拉奥二世', 1796, 1802, 'fled to the Company after Poona and signed the Treaty of Bassein (1802)', '浦那之败后投奔公司，签订《巴塞因条约》（1802年）')]:
    R(MAR, None, en, zh, s, e, 'title.peshwa', 'effective_ruler', lst=LP, x_en=xe, x_zh=xz)
# --- Nawabs of Bengal (enwiki "Nawabs of Bengal": the legacy rows match the list)
LB = ('enwiki "Nawabs of Bengal"', '英文维基“孟加拉纳瓦卜”')
for rid, en, zh, s, e, xe, xz in [('R023645', 'Murshid Quli Khan', '穆尔希德·库利汗', 1717, 1727, '', ''), ('R023646', 'Shuja-ud-Din Muhammad Khan', '舒贾丁·穆罕默德汗', 1727, 1739, 'son-in-law of Murshid Quli Khan', '穆尔希德·库利汗之婿'),
                                  ('R023647', 'Sarfaraz Khan', '萨尔法拉兹汗', 1739, 1740, 'killed at Giria', '战死于吉里亚'), ('R023648', 'Alivardi Khan', '阿里瓦尔迪汗', 1740, 1756, 'usurped after Giria (Afshar house)', '吉里亚之战后篡位（阿夫沙尔家族）'),
                                  ('R023649', 'Siraj ud-Daulah', '西拉杰·乌德·达乌拉', 1756, 1757, 'defeated at Plassey and killed', '败于普拉西并被杀')]:
    R(BEN, rid, en, zh, s, e, NAWAB, lst=LB, x_en=xe, x_zh=xz)
# --- Oudh (enwiki "Oudh State", "Nawab of Awadh", "Safdar Jang")
LO = ('enwiki "Oudh State"; "Safdar Jang"', '英文维基“奥德土邦”；“萨夫达尔·姜”')
R(OUD, 'R016294', 'Saadat Ali Khan I', '萨阿达特·阿里汗一世', 1722, 1739, NAWAB, lst=LO, x_en='Burhan-ul-Mulk Saadat Khan', x_zh='布尔汉·穆尔克·萨阿达特汗')
R(OUD, 'R016295', 'Safdar Jang', '萨夫达尔·姜', 1739, 1754, NAWAB, lst=LO, alt_en='Abu\'l Mansur Mohammad Moqim Khan', alt_zh='阿布·曼苏尔·穆罕默德·莫基姆汗', x_en='end corrected from 1748 to his death (1754); Mughal wazir 1748–1753', x_zh='终年由1748年改为其卒年（1754年）；1748—1753年任莫卧儿首相')
R(OUD, 'R016296', 'Shuja-ud-Daula', '舒贾·乌德·道拉', 1754, 1775, NAWAB, lst=LO, alt_en='Shojaʾ ad-Dowla', alt_zh='舒贾·道拉', x_en='start corrected from 1748 to 1754', x_zh='起年由1748年改为1754年')
R(OUD, 'R016297', 'Asaf-ud-Daula', '阿萨夫·乌德·道拉', 1775, 1797, NAWAB, lst=LO, alt_en='Asaf ad-Dowla', alt_zh='阿萨夫·道拉')
R(OUD, 'R016298', 'Mirza Wazir Ali Khan', '米尔扎·瓦齐尔·阿里汗', 1797, 1798, NAWAB, lst=LO, x_en='deposed by Sir John Shore (January 1798)', x_zh='为约翰·肖尔爵士所废（1798年1月）')
DEL('R016299', 'Saadat Ali Khan II was installed by the Company in 1798, the year the polity ends (R7 a, T2); not stored (S172)')
# --- Hyderabad (enwiki "Nizam of Hyderabad": the legacy rows match the list)
LH = ('enwiki "Nizam of Hyderabad"', '英文维基“海得拉巴尼扎姆”')
for rid, en, zh, s, e, xe, xz in [('R016312', 'Asaf Jah I', '阿萨夫·贾一世', 1724, 1748, 'Nizam-ul-Mulk', '尼扎姆·穆尔克'), ('R016313', 'Nasir Jung', '纳西尔·姜', 1748, 1750, 'killed in battle with Muzaffar Jung\'s French allies', '与穆扎法尔·姜之法国盟军交战被杀'),
                                  ('R016314', 'Muzaffar Jung', '穆扎法尔·姜', 1750, 1751, 'killed by Pathan nawabs', '为帕坦诸纳瓦卜所杀'), ('R016315', 'Salabat Jung', '萨拉巴特·姜', 1751, 1762, 'deposed by his brother Nizam Ali Khan', '为其弟尼扎姆·阿里汗所废'),
                                  ('R016316', 'Asaf Jah II', '阿萨夫·贾二世', 1762, 1798, 'Nizam Ali Khan; reigned to 1803, after the end of the polity (1798)', '尼扎姆·阿里汗；在位至1803年，在该政权终止（1798年）之后')]:
    R(HYD, rid, en, zh, s, e, 'title.nizam', lst=LH, x_en=xe, x_zh=xz)
# --- Nagpur (enwiki "Kingdom of Nagpur")
LN = ('enwiki "Kingdom of Nagpur"', '英文维基“那格浦尔王国”')
R(NAG, 'R023672', 'Raghuji I Bhonsle', '拉古吉一世·蓬斯勒', 1739, 1755, RAJA, lst=LN)
R(NAG, 'R023673', 'Janoji Bhonsle', '贾诺吉·蓬斯勒', 1755, 1772, RAJA, lst=LN, x_en='died 21 May 1772', x_zh='1772年5月21日卒')
R(NAG, 'R023674', 'Mudhoji I Bhonsle', '穆德霍吉一世·蓬斯勒', 1772, 1788, REG, 'regent', lst=LN, x_en='won the succession war at Panchgaon and ruled as regent for his son Raghuji II, Janoji\'s adopted heir (was stored as raja)', x_zh='于潘奇冈赢得继承战争，为其子、贾诺吉之嗣子拉古吉二世摄政（原存为罗阇）')
R(NAG, 'R023675', 'Raghuji II Bhonsle', '拉古吉二世·蓬斯勒', 1772, 1816, RAJA, lst=LN, x_en='raja from 1772 as Janoji\'s adopted heir, ruling from 1788 (start corrected from 1788)', x_zh='1772年起以贾诺吉嗣子为罗阇，1788年起亲政（起年由1788年更正）')
R(NAG, 'R023676', 'Parsoji Bhonsle', '帕尔索吉·蓬斯勒', 1816, 1816, RAJA, lst=LN, x_en='an incapable heir, supplanted by Appa Sahib (1817)', x_zh='无能之嗣，为阿帕·萨希布所取代（1817年）')
R(NAG, 'R023677', 'Mudhoji II Bhonsle', '穆德霍吉二世·蓬斯勒', 1816, 1816, REG, 'regent', lst=LN, x_en='Appa Sahib, regent for Parsoji, who signed the subsidiary treaty (1816); raja 1817–1818, after the end of the polity (was stored as raja 1817–1818)', x_zh='阿帕·萨希布，为帕尔索吉摄政，签订附属条约（1816年）；1817—1818年为罗阇，在该政权终止之后（原存为1817—1818年罗阇）')
# --- Sikh Confederacy (enwiki "Sikh Confederacy", "Jassa Singh Ahluwalia", "Nawab Kapur Singh")
LS = ('enwiki "Sikh Confederacy"; "Jassa Singh Ahluwalia"; "Nawab Kapur Singh"', '英文维基“锡克邦联”；“贾萨·辛格·阿卢瓦利亚”；“纳瓦卜·卡普尔·辛格”')
R(SCF, 'R023657', 'Nawab Kapur Singh', '纳瓦卜·卡普尔·辛格', 1748, 1753, 'title.jathedar', 'head_of_state', lst=LS, x_en='leader of the Dal Khalsa; died 1753', x_zh='达尔·卡尔萨之领袖；1753年卒')
R(SCF, 'R023658', 'Jassa Singh Ahluwalia', '贾萨·辛格·阿卢瓦利亚', 1753, 1783, 'title.jathedar', 'head_of_state', lst=LS, x_en='commander of the Dal Khalsa; died 1783', x_zh='达尔·卡尔萨之统帅；1783年卒')
R(SCF, 'R023659', 'Naina Singh', '奈纳·辛格', 1783, 1799, 'title.jathedar', 'head_of_state', cert='disputed', lst=LS, x_en='jathedar of the Budha Dal; his leadership of the whole confederacy is not stated in the sources read', x_zh='布达·达尔之贾特达尔；所读资料未言其统领整个邦联')
# --- Gwalior (enwiki "Gwalior State")
LG = ('enwiki "Gwalior State"', '英文维基“瓜廖尔土邦”')
R(GWA, 'R023660', 'Jankoji Rao Scindia', '詹科吉·拉奥·辛迪亚', 1761, 1761, MJ, sp='circa', lst=LG, x_en='captured and put to death after Panipat (January 1761)', x_zh='帕尼帕特后被俘处死（1761年1月）')
R(GWA, 'R023661', 'Kedarji Rao Scindia', '凯达尔吉·拉奥·辛迪亚', 1763, 1764, MJ, cert='disputed', lst=LG, x_en='the enwiki article has Mahadji succeed in 1761', x_zh='英文维基该条称马哈吉于1761年继位')
R(GWA, 'R023662', 'Manaji Rao Scindia', '马纳吉·拉奥·辛迪亚', 1764, 1768, MJ, cert='disputed', lst=LG, x_en='a rival of Mahadji recognised by Raghunathrao', x_zh='马哈吉之对手，获拉古纳特拉奥承认')
R(GWA, 'R023663', 'Mahadji Scindia', '马哈吉·辛迪亚', 1768, 1794, MJ, lst=LG, x_en='head of the house from 1761 in the enwiki article; the emperor\'s regent from 1784', x_zh='英文维基该条称其1761年起为家长；1784年起为皇帝之摄政')
R(GWA, 'R023664', 'Daulat Rao Scindia', '道拉特·拉奥·辛迪亚', 1794, GWA_E, MJ, lst=LG, x_en='reigned to 1827', x_zh='在位至1827年')
# --- Indore (enwiki "Indore State", list of maharajas)
LI = ('enwiki "Indore State" (list of maharajas)', '英文维基“印多尔土邦”（摩诃罗阇列表）')
R(IND, 'R023665', 'Malhar Rao Holkar', '马尔哈尔·拉奥·霍尔卡', 1761, 1766, MJ, sp='circa', lst=LI, x_en='held his assignment from 1731; died 20 May 1766', x_zh='1731年起领封地；1766年5月20日卒')
R(IND, 'R023666', 'Male Rao Holkar', '马莱·拉奥·霍尔卡', 1766, 1767, MJ, lst=LI)
R(IND, 'R023667', 'Ahilyabai Holkar', '阿希利娅·拜·霍尔卡', 1767, 1795, 'title.maharani', lst=LI, x_en='regent and then ruling queen; Tukoji Holkar co-ruler and commander from 1767', x_zh='先摄政后为执政女王；图科吉·霍尔卡1767年起为共治者与统帅')
R(IND, 'R023668', 'Tukoji Rao Holkar I', '图科吉·拉奥·霍尔卡一世', 1795, 1797, MJ, lst=LI)
R(IND, 'R023669', 'Kashi Rao Holkar', '卡希·拉奥·霍尔卡', 1797, 1799, MJ, lst=LI, x_en='end corrected from 1798 to January 1799', x_zh='终年由1798年更正为1799年1月')
R(IND, None, 'Khande Rao Holkar', '坎德·拉奥·霍尔卡', 1799, 1806, MJ, lst=LI, x_en='an infant; Yashwant Rao ruled as regent', x_zh='幼主；亚什万特·拉奥以摄政统治')
R(IND, 'R023670', 'Yashwant Rao Holkar', '亚什万特·拉奥·霍尔卡', 1799, 1806, REG, 'regent', lst=LI, x_en='regent for Khande Rao (was stored as maharaja 1798–1811)', x_zh='为坎德·拉奥摄政（原存为1798—1811年摩诃罗阇）')
R(IND, None, 'Yashwant Rao Holkar', '亚什万特·拉奥·霍尔卡', 1806, 1811, MJ, lst=LI, x_en='maharaja after Khande Rao\'s death; insane from 1808', x_zh='坎德·拉奥卒后为摩诃罗阇；1808年起疯癫')
R(IND, 'R023671', 'Malhar Rao Holkar III', '马尔哈尔·拉奥·霍尔卡三世', 1811, 1818, MJ, lst=LI, x_en='a child; reigned to 1833', x_zh='幼主；在位至1833年')
R(IND, None, 'Tulsi Bai', '图尔西·拜', 1811, 1817, REGN, 'regent', lst=LI, src=W + ';' + EBM, x_en='murdered by the army commanders (20 December 1817)', x_zh='为诸军统领所杀（1817年12月20日）')
# --- Sikh Empire (enwiki "Sikh Empire")
LK = ('enwiki "Sikh Empire"', '英文维基“锡克帝国”')
R(SKE, 'R016702', 'Ranjit Singh', '兰吉特·辛格', 1799, 1800, 'title.sardar_of_sukerchakia_misl', lst=LK)
R(SKE, 'R016703', 'Ranjit Singh', '兰吉特·辛格', 1801, 1839, MJ, lst=LK, x_en='proclaimed Maharaja on 12 April 1801', x_zh='1801年4月12日称摩诃罗阇')
R(SKE, 'R016704', 'Kharak Singh', '卡拉克·辛格', 1839, 1840, MJ, lst=LK, x_en='set aside by his son (October 1839); died 5 November 1840 (end corrected from 1839)', x_zh='为其子架空（1839年10月）；1840年11月5日卒（终年由1839年更正）')
R(SKE, 'R016705', 'Nau Nihal Singh', '瑙·尼哈尔·辛格', 1840, 1840, MJ, lst=LK, x_en='held power from October 1839; maharaja on his father\'s death and killed the same day by a falling arch (start corrected from 1839)', x_zh='1839年10月起掌权；父卒时继为摩诃罗阇，当日为坠落之拱门所杀（起年由1839年更正）')
R(SKE, 'R016706', 'Chand Kaur', '昌德·考尔', 1840, 1841, REGN, 'regent', lst=LK)
R(SKE, 'R016707', 'Sher Singh', '谢尔·辛格', 1841, 1843, MJ, lst=LK, x_en='assassinated (1843)', x_zh='遇刺（1843年）')
R(SKE, 'R016708', 'Duleep Singh', '杜利普·辛格', 1843, 1846, MJ, lst=LK, x_en='a child; reigned to the annexation (1849)', x_zh='幼主；在位至吞并（1849年）')
R(SKE, 'R016709', 'Jind Kaur', '金德·考尔', 1843, 1846, REGN, 'regent', lst=LK, x_en='regent for her son; removed under the Treaty of Bhyrowal (1846)', x_zh='为其子摄政；依《巴伊罗瓦尔条约》被解除（1846年）')
# --- Banda Singh Bahadur's state
R(BAN, None, 'Banda Singh Bahadur', '班达·辛格·巴哈杜尔', 1710, 1715, 'title.leader', 'head_of_state', cert='disputed', lst=('enwiki "Banda Singh Bahadur"', '英文维基“班达·辛格·巴哈杜尔”'), x_en='captured at Gurdas Nangal (December 1715) and executed at Delhi (June 1716)', x_zh='于古尔达斯南加尔被俘（1715年12月），于德里被处死（1716年6月）')
# --- Rohilkhand (enwiki "Kingdom of Rohilkhand", list of nawabs; green rows = Hafiz Rahmat Khan's regency)
LR = ('enwiki "Kingdom of Rohilkhand" (list of nawabs)', '英文维基“罗希尔坎德王国”（纳瓦卜列表）')
if not A7:
    R(ROH, None, 'Ali Mohammed Khan', '阿里·穆罕默德汗', 1737, 1745, NAWAB, lst=LR, x_en='titled Nawab by Muhammad Shah (1737); captured by the imperial army (1745)', x_zh='1737年获穆罕默德·沙授纳瓦卜号；1745年为帝国军所俘')
R(ROH, None, 'Ali Mohammed Khan', '阿里·穆罕默德汗', 1748, 1749, NAWAB, lst=LR, x_en='the list gives 1721–1748; the text has his return in 1748 and his death in 1749', x_zh='列表作1721—1748年；正文称其1748年返回、1749年卒')
R(ROH, None, 'Abdullah Khan', '阿卜杜拉汗', 1749, 1754, NAWAB, lst=LR, x_en='son; list 1748–1754', x_zh='其子；列表作1748—1754年')
R(ROH, None, 'Saadullah Khan', '萨杜拉汗', 1754, 1764, NAWAB, lst=LR)
R(ROH, None, 'Faizullah Khan', '法伊祖拉汗', 1764, 1774, NAWAB, lst=LR, x_en='nawab of Rampur from 1774', x_zh='1774年起为兰普尔纳瓦卜')
R(ROH, None, 'Hafiz Rahmat Khan', '哈菲兹·拉赫马特汗', 1749, 1774, REG, 'regent', lst=LR, x_en='guardian (hafiz) of Ali Mohammed Khan\'s sons and the real ruler; killed at Miranpur Katra', x_zh='阿里·穆罕默德汗诸子之监护人（哈菲兹）与实际统治者；战死于米兰布尔卡特拉')
# --- Bharatpur (enwiki "Bharatpur State", list of maharajas; "Badan Singh"; "Suraj Mal")
LBH = ('enwiki "Bharatpur State" (list); "Badan Singh"; "Suraj Mal"', '英文维基“珀勒德布尔邦”（列表）；“巴丹·辛格”；“苏拉吉·马尔”')
R(BHA, None, 'Badan Singh', '巴丹·辛格', BHA_S, 1755, RAJA, lst=LBH, x_en=('reigned from 1722; Suraj Mal managed the state from c. 1745 and fully from 1750' if A2 else 'recognised as thakur by Jai Singh II (1722); Suraj Mal managed the state from 1750'), x_zh=('1722年起在位；苏拉吉·马尔约1745年起主持国政，1750年起全权' if A2 else '1722年获贾伊·辛格二世承认为塔库尔；苏拉吉·马尔1750年起主持国政'))
R(BHA, None, 'Suraj Mal', '苏拉吉·马尔', 1755, 1763, RAJA, lst=LBH, src=W + ';' + EBM, x_en='succeeded officially in 1756 (enwiki "Suraj Mal"; EB 1911: title of raja 1756)', x_zh='1756年正式继位（英文维基“苏拉吉·马尔”；《大英百科全书》1911年版：1756年获罗阇号）')
R(BHA, None, 'Jawahar Singh', '贾瓦哈尔·辛格', 1763, 1768, RAJA, lst=LBH)
R(BHA, None, 'Ratan Singh', '拉坦·辛格', 1768, 1769, RAJA, lst=LBH)
R(BHA, None, 'Kehri Singh', '凯里·辛格', 1769, 1777, RAJA, lst=LBH, x_en='a minor', x_zh='未成年')
R(BHA, None, 'Nawal Singh', '纳瓦尔·辛格', 1769, 1776, REG, 'regent', lst=LBH, x_en='regent for Kehri Singh (dates from the list\'s span of Kehri Singh)', x_zh='为凯里·辛格摄政（年代据列表中凯里·辛格之期）')
R(BHA, None, 'Ranjit Singh', '兰吉特·辛格', 1777, 1805, RAJA, lst=LBH, x_en='son of Suraj Mal', x_zh='苏拉吉·马尔之子')
if A3:
    R(BHA, None, 'Randhir Singh', '兰迪尔·辛格', 1805, 1823, RAJA, lst=LBH)
    R(BHA, None, 'Baldeo Singh', '巴尔德奥·辛格', 1823, 1825, RAJA, lst=LBH)
    R(BHA, None, 'Balwant Singh', '巴尔万特·辛格', 1825, 1826, RAJA, lst=LBH, src=W + ';' + EBM, x_en='an infant, displaced by Durjan Sal and installed by the Company (1826); reigned to 1853', x_zh='幼主，为杜尔詹·萨尔所逐，1826年由公司扶立；在位至1853年')
    R(BHA, None, 'Durjan Sal', '杜尔詹·萨尔', 1825, 1826, RAJA, 'rival_claimant', lst=('enwiki "Siege of Bharatpur (1825–1826)"', '英文维基“珀勒德布尔之围（1825—1826年）”'), src=W + ';' + EBM, x_en='usurper; deported to Benares after the siege (EB 1911)', x_zh='篡位者；围城后被流放贝拿勒斯（《大英百科全书》1911年版）')
# --- Patiala (enwiki "Patiala State")
LPA = ('enwiki "Patiala State"', '英文维基“帕蒂亚拉邦”')
R(PAT, None, 'Ala Singh', '阿拉·辛格', 1762, 1765, RAJA, lst=LPA, x_en='head of the family from 1714', x_zh='1714年起为家长')
R(PAT, None, 'Amar Singh', '阿马尔·辛格', 1765, 1781, RAJA, lst=LPA, x_en='Raja-i-Rajgan from 1767; enwiki gives 1782 for his death in one place', x_zh='1767年起称“众罗阇之罗阇”；英文维基一处作1782年卒')
R(PAT, None, 'Sahib Singh', '萨希布·辛格', 1781, 1809, RAJA, lst=LPA, x_en='a child at accession; the first to hold the title of maharaja; reigned to 1813', x_zh='即位时年幼；首位称摩诃罗阇者；在位至1813年')
# --- Kalhora dynasty (enwiki "Kalhora dynasty", list of rulers)
LKH = ('enwiki "Kalhora dynasty" (list of rulers)', '英文维基“卡尔霍拉王朝”（统治者列表）')
if not A6:
    R(KAL, None, 'Yar Muhammad Kalhoro', '亚尔·穆罕默德·卡尔霍罗', 1701, 1720, NAWAB, lst=LKH, x_en='Khuda Yar Khan, Mughal subahdar of upper Sindh; the list gives 1700', x_zh='胡达·亚尔汗，上信德莫卧儿省督；列表作1700年')
R(KAL, None, 'Noor Mohammad Kalhoro', '努尔·穆罕默德·卡尔霍罗', 1720, 1756, NAWAB, sp='circa', lst=LKH, x_en='Shah Quli Khan under Nadir Shah (1739)', x_zh='纳迪尔·沙之下号沙·库利汗（1739年）')
R(KAL, None, 'Muhammad Muradyab Kalhoro', '穆罕默德·穆拉德亚卜·卡尔霍罗', 1756, 1758, NAWAB, lst=LKH)
R(KAL, None, 'Ghulam Shah Kalhoro', '古拉姆·沙·卡尔霍罗', 1758, 1772, NAWAB, lst=LKH)
R(KAL, None, 'Sarfaraz Kalhoro', '萨尔法拉兹·卡尔霍罗', 1772, 1775, NAWAB, lst=LKH)
R(KAL, None, 'Abdul Nabi Kalhoro', '阿卜杜勒·纳比·卡尔霍罗', 1775, 1783, NAWAB, lst=LKH, x_en='the list ends his reign in 1782; overthrown at Halani (1783)', x_zh='列表作1782年止；于哈拉尼被推翻（1783年）')
# --- Talpur dynasty (enwiki "Talpur dynasty": Amir-e-Sindh at Hyderabad)
LT = ('enwiki "Talpur dynasty" (list of monarchs; the Shahdadani branch at Hyderabad)', '英文维基“塔尔普尔王朝”（君主列表；海得拉巴之沙赫达达尼支）')
for en, zh, s, e, xe, xz in [('Mir Fateh Ali Khan Talpur', '米尔·法特赫·阿里汗·塔尔普尔', 1783, 1801, 'the list gives 1802; the text has his death in 1801', '列表作1802年；正文称其1801年卒'),
                             ('Mir Ghulam Ali Khan Talpur', '米尔·古拉姆·阿里汗·塔尔普尔', 1801, 1811, '', ''), ('Mir Karam Ali Khan Talpur', '米尔·卡拉姆·阿里汗·塔尔普尔', 1811, 1828, '', ''),
                             ('Mir Murad Ali Khan Talpur', '米尔·穆拉德·阿里汗·塔尔普尔', 1828, 1833, 'the list gives 1832; the text 1833', '列表作1832年；正文作1833年'),
                             ('Mir Noor Muhammad Khan Talpur', '米尔·努尔·穆罕默德汗·塔尔普尔', 1833, 1839, 'reigned to 1840', '在位至1840年')]:
    R(TAL, None, en, zh, s, e, 'title.amir_aimier', lst=LT, x_en=xe, x_zh=xz)
# --- Khanate of Kalat (enwiki "Khanate of Kalat", rulers of Kalat: Wali, and from 1739 Begler Begi Khan)
LKA = ('enwiki "Khanate of Kalat" (rulers of Kalat)', '英文维基“卡拉特汗国”（卡拉特统治者）')
for en, zh, s, e, t, xe, xz in [('Mir Ahmad Khan I', '米尔·艾哈迈德汗一世', 1666, 1695, 'title.wali', '', ''), ('Mir Mehrab Khan I', '米尔·梅赫拉布汗一世', 1695, 1697, 'title.wali', '', ''),
                                ('Mir Samandar Khan', '米尔·萨曼达尔汗', 1697, 1714, 'title.wali', '', ''), ('Mir Ahmad Khan II', '米尔·艾哈迈德汗二世', 1714, 1716, 'title.wali', '', ''),
                                ('Mir Abdullah Khan', '米尔·阿卜杜拉汗', 1716, 1731, 'title.wali', 'the article text has him killed in 1734', '正文称其1734年阵亡'),
                                ('Mir Muhabbat Khan', '米尔·穆哈巴特汗', 1731, 1739, 'title.wali', 'the article text names Mehrab Khan (1734–1749) here', '正文于此作梅赫拉布汗（1734—1749年）'),
                                ('Mir Muhabbat Khan', '米尔·穆哈巴特汗', 1739, 1749, 'title.khan', 'Begler Begi Khan from 1739', '1739年起称贝格勒贝吉汗'),
                                ('Mir Nasir Khan I', '米尔·纳西尔汗一世', 1749, 1794, 'title.khan', 'the Great', '大汗'), ('Mir Mahmud Khan I', '米尔·马哈茂德汗一世', 1794, 1817, 'title.khan', '', ''),
                                ('Mir Mehrab Khan II', '米尔·梅赫拉布汗二世', 1817, 1839, 'title.khan', 'killed in the British storm of Kalat (EB 1911)', '于英军攻破卡拉特时战死（《大英百科全书》1911年版）')]:
    R(KLT, None, en, zh, s, e, t, cert='disputed' if s < 1749 else 'probable', lst=LKA, x_en=xe, x_zh=xz)
# --- Bahawalpur (enwiki "Bahawalpur (princely state)", rulers)
LBW = ('enwiki "Bahawalpur (princely state)" (rulers)', '英文维基“巴哈瓦尔布尔（土邦）”（统治者）')
for en, zh, s, e, xe, xz in [('Muhammad Bahawal Khan I', '穆罕默德·巴哈瓦尔汗一世', 1748, 1749, 'the list gives 1743–1749', '列表作1743—1749年'),
                             ('Muhammad Mubarak Khan II', '穆罕默德·穆巴拉克汗二世', 1749, 1772, '', ''), ('Muhammad Bahawal Khan II', '穆罕默德·巴哈瓦尔汗二世', 1772, 1809, '', ''),
                             ('Sadiq Muhammad Khan II', '萨迪克·穆罕默德汗二世', 1809, 1827, '', ''), ('Muhammad Bahawal Khan III', '穆罕默德·巴哈瓦尔汗三世', 1827, BAH_E, 'reigned to 1852', '在位至1852年')]:
    R(BAH, None, en, zh, s, e, NAWAB, lst=LBW, x_en=xe, x_zh=xz)
# --- Kolhapur (enwiki "Kolhapur State", rajas of Kolhapur)
if KOL:
    LKO = ('enwiki "Kolhapur State" (rajas of Kolhapur)', '英文维基“戈尔哈布尔邦”（戈尔哈布尔诸罗阇）')
    R(KOL, None, 'Shivaji I of Kolhapur', '戈尔哈布尔之希瓦吉一世', 1710, 1714, CHH, lst=LKO, x_en='Shivaji II of the Maratha list; deposed by Rajasbai (2 August 1714)', x_zh='即马拉塔列表之希瓦吉二世；为拉贾斯拜所废（1714年8月2日）')
    R(KOL, None, 'Tarabai', '塔拉巴伊', 1710, 1714, REGN, 'regent', lst=LKO)
    R(KOL, None, 'Sambhaji I of Kolhapur', '戈尔哈布尔之桑巴吉一世', 1714, 1760, CHH, lst=LKO, x_en='son of Rajaram and Rajasbai; died 18 December 1760', x_zh='拉贾拉姆与拉贾斯拜之子；1760年12月18日卒')
    R(KOL, None, 'Jijabai', '吉贾拜', 1760, 1773, REGN, 'regent', lst=LKO, x_en='Rani Jiji Bai, widow of Sambhaji', x_zh='桑巴吉之遗孀吉吉拜王后')
    R(KOL, None, 'Shivaji II of Kolhapur', '戈尔哈布尔之希瓦吉二世', 1762, 1812, CHH, lst=LKO, x_en='adopted (22 September 1762); reigned to 1813', x_zh='1762年9月22日被收养；在位至1813年')
for pid in LEGACY:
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
HIN, SUN, SHI, SIK = 'rel.hinduism', 'rel.sunni_islam', 'rel.shia_islam', 'rel.sikhism'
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
MAR_SEATS = ([('place.rajgad', None, 1674, 'Rajgad', '拉杰加德')] + [('place.raigad', 1674, 1689, 'Raigad, where Shivaji was crowned', '赖加德，希瓦吉加冕之地')] +
             [('place.gingee_fort', 1689, 1698, 'Gingee, Rajaram\'s refuge', '金吉，拉贾拉姆之避难所'), ('place.satara', 1699, 1749, 'Satara (Ajinkyatara)', '萨塔拉（阿金基亚塔拉）'),
              ('place.poona', 1749, None, 'Pune, the Peshwa\'s seat (Shaniwar Wada); the Chhatrapati at Satara', '浦那，佩什瓦之驻地（沙尼瓦尔宫）；贾特拉帕蒂居萨塔拉')])
if not A1:
    MAR_SEATS = MAR_SEATS[1:]
basic(MAR, [(ABS, None, 1749, 'Chhatrapati with the council of eight ministers', '贾特拉帕蒂与八大臣会议'), (DUAL, 1749, None, 'The Peshwa ruling in the name of the Chhatrapati at Satara', '佩什瓦以萨塔拉贾特拉帕蒂之名执政')],
      MAR_SEATS, [(HIN, None, None, 'Hindu kings (Hindavi Swarajya)', '印度教诸王（“印度人自治”）')],
      [('lang.marathi', None, None, 'Marathi in administration (Modi script); Persian in diplomacy', '行政用马拉地语（莫迪文）；外交用波斯语')],
      [('eth.marathi', None, None, 'the Maratha Bhonsle house and Chitpavan Brahmin Peshwas', '马拉塔蓬斯勒家族与奇特帕万婆罗门佩什瓦')])
basic(BEN, [(ABS, None, None, 'Hereditary nawab holding the nizamat and the diwani', '兼掌尼扎马特与迪瓦尼之世袭纳瓦卜')], [('place.murshidabad', None, None, 'Murshidabad', '穆尔希达巴德')],
      [('rel.islam', None, None, 'Muslim nawabs over a Hindu and Muslim population', '穆斯林纳瓦卜统治印度教徒与穆斯林')],
      [('lang.persian', None, None, 'Persian at court and in revenue; Bengali the vernacular', '宫廷与田赋用波斯语；孟加拉语为通行语'), ('lang.bengali', None, None, 'Bengali, the language of most subjects', '孟加拉语，多数臣民之语', 'probable', 'majority')],
      [('eth.persian', None, None, 'Persianate Mughal nobility (Murshid Quli Khan a convert from the Deccan; Alivardi of Arab and Afshar descent)', '波斯化之莫卧儿贵族（穆尔希德·库利汗为德干改宗者；阿里瓦尔迪为阿拉伯与阿夫沙尔裔）', 'disputed')])
basic(OUD, [(ABS, None, None, 'Hereditary nawab-wazir with a revenue administration', '世袭纳瓦卜兼首相，设田赋行政')],
      [('place.faizabad', None, 1775, 'Faizabad', '法扎巴德'), ('place.lucknow', 1775, None, 'Lucknow, from Asaf-ud-Daula', '勒克瑙，自阿萨夫·乌德·道拉起')],
      [(SHI, None, None, 'Twelver Shia dynasty from Nishapur', '出自内沙布尔之十二伊玛目派王朝')], [('lang.persian', None, None, 'Persian at court; Urdu poetry at Lucknow', '宫廷用波斯语；勒克瑙之乌尔都语诗')],
      [('eth.persian', None, None, 'the Nishapuri Sayyid house', '内沙布尔赛义德家族')])
basic(HYD, [(ABS, None, None, 'Hereditary nizam of the Mughal Deccan', '莫卧儿德干之世袭尼扎姆')],
      [('place.khadki', None, 1763, 'Aurangabad', '奥兰加巴德'), ('place.hyderabad', 1763, None, 'Hyderabad, from Nizam Ali Khan', '海得拉巴，自尼扎姆·阿里汗起')],
      [(SUN, None, None, 'Sunni Asaf Jahi house', '逊尼派阿萨夫·贾希家族')], [('lang.persian', None, None, 'Persian at court and in revenue', '宫廷与田赋用波斯语')],
      [('eth.turkic', None, None, 'the Asaf Jahi house of Turanian (Central Asian) descent', '出自图兰（中亚）之阿萨夫·贾希家族')])
basic(NAG, [(ABS, None, None, 'Bhonsle raja ruling with kinsmen and officers', '与宗亲及将官共治之蓬斯勒罗阇')], [('place.nagpur', None, None, 'Nagpur', '那格浦尔')],
      [(HIN, None, None, 'Hindu', '印度教')], [('lang.marathi', None, None, 'Marathi', '马拉地语')], [('eth.marathi', None, None, 'the Bhonsle house of Nagpur', '那格浦尔蓬斯勒家族')])
basic(SCF, [('gov.rep.oligarchic', None, None, 'Misl chiefs meeting in the Sarbat Khalsa, with a common army (Dal Khalsa)', '诸米斯尔首领会于萨尔巴特·卡尔萨，并有共同军队（达尔·卡尔萨）')],
      [('place.amritsar', None, None, 'Amritsar, seat of the Sarbat Khalsa', '阿姆利则，萨尔巴特·卡尔萨之会所')], [(SIK, None, None, 'Khalsa Sikhism', '卡尔萨锡克教')],
      [('lang.punjabi', None, None, 'Punjabi (Gurmukhi); Persian on coins and in correspondence', '旁遮普语（古鲁穆奇文）；钱币与书信用波斯语')], [('eth.punjabi', None, None, 'Jat and other Punjabi Sikh chiefs', '贾特及其他旁遮普锡克首领')])
basic(GWA, [(ABS, None, None, 'Scindia maharaja with brigades under European officers', '辛迪亚摩诃罗阇，拥欧洲军官统领之旅团')],
      [('place.ujjayini', None, 1810, 'Ujjain', '乌贾因')] + ([('place.gwalior', 1810, None, 'Lashkar (Gwalior)', '拉什卡尔（瓜廖尔）')] if A4 else []),
      [(HIN, None, None, 'Hindu', '印度教')], [('lang.marathi', None, None, 'Marathi; Persian in the Delhi affairs', '马拉地语；德里事务用波斯语')], [('eth.marathi', None, None, 'the Scindia house', '辛迪亚家族')])
basic(IND, [(ABS, None, None, 'Holkar ruler with Maratha officers', '霍尔卡统治者与马拉塔将官')],
      [('place.indore', None, 1767, 'Indore', '印多尔'), ('place.maheshwar', 1767, None, 'Maheshwar, Ahilyabai\'s seat', '马赫什瓦尔，阿希利娅·拜之驻地')],
      [(HIN, None, None, 'Hindu', '印度教')], [('lang.marathi', None, None, 'Marathi', '马拉地语')], [('eth.marathi', None, None, 'the Holkar house (Dhangar)', '霍尔卡家族（丹加尔）')])
basic(SKE, [(ABS, None, None, 'Maharaja with diwans, kardars and the Khalsa army', '摩诃罗阇与迪万、卡达尔及卡尔萨军')], [('place.lahore', None, None, 'Lahore', '拉合尔')],
      [(SIK, None, None, 'Sikh court ruling Muslim, Hindu and Sikh subjects', '统治穆斯林、印度教徒与锡克教徒之锡克宫廷')],
      [('lang.persian', None, None, 'Persian at court and in revenue', '宫廷与田赋用波斯语'), ('lang.punjabi', None, None, 'Punjabi, the language of most subjects', '旁遮普语，多数臣民之语', 'probable', 'majority')],
      [('eth.punjabi', None, None, 'the Sandhawalia Jat house', '桑达瓦利亚贾特家族')])
basic(BAN, [('gov.personalist', None, None, 'Banda Singh ruling with Khalsa commanders in the Gurus\' name', '班达·辛格与卡尔萨将领以诸古鲁之名统治')],
      [('place.lohgarh', None, None, 'Lohgarh', '洛加尔')], [(SIK, None, None, 'Khalsa Sikhism', '卡尔萨锡克教')], [('lang.punjabi', None, None, 'Punjabi; Persian on the seal and coins', '旁遮普语；印与钱币用波斯语')],
      [('eth.punjabi', None, None, 'Sikh peasants of the Punjab', '旁遮普之锡克农民')])
basic(ROH, [(ABS, None, None, 'Rohilla nawab, with a regent and Afghan chiefs from 1749', 'Rohilla纳瓦卜，1749年起有摄政与阿富汗首领'.replace('Rohilla', '罗希拉'))],
      [('place.aonla', None, 1754, 'Aonla', '奥恩拉'), ('place.bareilly', 1754, None, 'Bareilly, Hafiz Rahmat Khan\'s seat', '巴雷利，哈菲兹·拉赫马特汗之驻地')],
      [(SUN, None, None, 'Sunni', '逊尼派')], [('lang.persian', None, None, 'Persian; Pashto among the Rohillas', '波斯语；罗希拉间用普什图语'), ('lang.pashto', None, None, 'Pashto among the Rohilla settlers', '罗希拉移民所用之普什图语', 'disputed', 'minor')],
      [('eth.pashtun', None, None, 'Rohilla Afghans (the founder a Jat adopted by the Barech chief)', '罗希拉阿富汗人（创建者为巴雷奇首领收养之贾特人）')])
basic(BHA, [(ABS, None, None, 'Jat raja with the chiefs of the Sinsinwar clan', '贾特罗阇与辛辛瓦尔氏族首领')], [('place.bharatpur', None, None, 'Bharatpur (Lohagarh), with Deeg', '珀勒德布尔（洛哈加尔），兼迪格')],
      [(HIN, None, None, 'Hindu', '印度教')], [('lang.braj', None, None, 'Braj Bhasha at court (Sujan Charit); Persian in correspondence', '宫廷用布拉吉语（《苏詹传》）；书信用波斯语')],
      [('eth.jat', None, None, 'the Sinsinwar Jat house', '辛辛瓦尔贾特家族')])
basic(PAT, [(ABS, None, None, 'Phulkian raja', '富尔基安罗阇')], [('place.patiala', None, None, 'Patiala (Qila Mubarak)', '帕蒂亚拉（穆巴拉克堡）')],
      [(SIK, None, None, 'Sikh', '锡克教')], [('lang.punjabi', None, None, 'Punjabi; Persian in correspondence', '旁遮普语；书信用波斯语')], [('eth.jat', None, None, 'the Sidhu Jat house', '西杜贾特家族')])
basic(KAL, [(ABS, None, None, 'Hereditary Kalhora pir-rulers', '世袭卡尔霍拉皮尔统治者')], [('place.khudabad', None, 1768, 'Khudabad', '胡达巴德'), ('place.hyderabad_sindh', 1768, None, 'Hyderabad (Sindh)', '海得拉巴（信德）')],
      [(SUN, None, None, 'Sunni; the Kalhoras a Sufi order', '逊尼派；卡尔霍拉为苏非教团')], [('lang.sindhi', None, None, 'Sindhi at court; Persian in records', '宫廷用信德语；文书用波斯语')],
      [('eth.sindhi', None, None, 'the Kalhora house', '卡尔霍拉家族')])
basic(TAL, [(ABS, None, None, 'Talpur mirs ruling jointly by branches', '诸塔尔普尔米尔分支共治')], [('place.hyderabad_sindh', None, None, 'Hyderabad (Sindh)', '海得拉巴（信德）')],
      [(SHI, None, None, 'Shia (the state religion of the Talpurs)', '什叶派（塔尔普尔之国教）')], [('lang.persian', None, None, 'Persian in records; Sindhi and Balochi spoken', '文书用波斯语；通行信德语与俾路支语'), ('lang.sindhi', None, None, 'Sindhi, the language of most subjects', '信德语，多数臣民之语', 'probable', 'majority')],
      [('eth.baloch', None, None, 'the Baloch Talpur house', '俾路支塔尔普尔家族')])
basic(KLT, [('gov.confed.tribal', None, 1749, 'Brahui and Baloch tribal confederacy under the Ahmadzai khan', '艾哈迈德扎伊汗统辖之布拉灰与俾路支部落联盟'), (ABS, 1749, None, 'Nasir Khan I\'s centralised khanate with a grand vizier and standing army', '纳西尔汗一世之集权汗国，设大维齐尔与常备军')],
      [('place.kalat', None, None, 'Kalat', '卡拉特')], [(SUN, None, None, 'Sunni', '逊尼派')],
      [('lang.persian', None, None, 'Persian in administration', '行政用波斯语'), ('lang.brahui', None, None, 'Brahui, the dynasty\'s language', '布拉灰语，王朝之语', 'disputed', 'major'), ('lang.balochi', None, None, 'Balochi, spoken in the khan\'s household', '俾路支语，汗之家中所用', 'disputed', 'major')],
      [('eth.brahui', None, None, 'the Ahmadzai house and the Brahui tribes', '艾哈迈德扎伊家族与布拉灰诸部')])
basic(BAH, [(ABS, None, None, 'Daudpotra nawab', '达乌德波特拉纳瓦卜')], [('place.bahawalpur', None, None, 'Bahawalpur', '巴哈瓦尔布尔')],
      [(SUN, None, None, 'Sunni', '逊尼派')], [('lang.persian', None, None, 'Persian in records; Saraiki spoken', '文书用波斯语；通行西莱基语'), ('lang.saraiki', None, None, 'Saraiki, the language of most subjects', '西莱基语，多数臣民之语', 'probable', 'majority')],
      [('eth.sindhi', None, None, 'the Daudpotra house from Sindh, claiming Abbasid descent', '出自信德之达乌德波特拉家族，自称阿拔斯后裔')])
if KOL:
    basic(KOL, [(ABS, None, None, 'Bhonsle chhatrapati of Kolhapur', '戈尔哈布尔之蓬斯勒贾特拉帕蒂')], [('place.panhala', None, 1782, 'Panhala', '本哈拉'), ('place.kolhapur', 1782, None, 'Kolhapur', '戈尔哈布尔')],
          [(HIN, None, None, 'Hindu', '印度教')], [('lang.marathi', None, None, 'Marathi', '马拉地语')], [('eth.marathi', None, None, 'the Bhonsle house of Kolhapur', '戈尔哈布尔蓬斯勒家族')])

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
    kw.setdefault('certainty', 'probable'); kw.setdefault('start_precision', 'exact'); kw.setdefault('end_precision', 'exact')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def lk(eid, pid, role, mark):
    if not pid:
        return
    s_, e_ = int(d.event(eid)['start']), int(d.event(eid)['end'] or d.event(eid)['start'])
    if _in(pid, s_, e_):
        if mark and not _ok_mark(pid, mark, s_, e_):
            mark = ''
        d.link_event(eid, pid, role, mark, source=W)
EVS = []
def E(x):
    if x:
        EVS.append(x)
E(ev('Treaty of Purandar (1665)', '普兰达尔条约（1665年）', 'evt.treaty', 1665, 1665, [(MAR, 'party', 'end' if A1 else ''), (MUGHAL, 'party', '')],
     'After Jai Singh I besieged Purandar, Shivaji ceded 23 forts, agreed to serve the Mughals whenever required and sent Sambhaji as a mansabdar of 5,000 (11 June 1665).', '贾伊·辛格一世围普兰达尔后，希瓦吉割23堡，约定随时为莫卧儿效力，并遣桑巴吉任五千曼萨卜达尔（1665年6月11日）。',
     start_month=6, start_day=11))
E(ev('Coronation of Shivaji', '希瓦吉加冕', 'evt.succession', 1674, 1674, [(MAR, 'party', '' if A1 else 'start')],
     'Shivaji was crowned Chhatrapati at Raigad (6 June 1674), proclaiming a sovereign Maratha kingdom.', '希瓦吉于赖加德加冕为贾特拉帕蒂（1674年6月6日），宣告马拉塔王国之主权。', start_month=6, start_day=6))
E(ev('Mughal–Maratha Wars', '莫卧儿—马拉塔战争', 'evt.war', 1680, 1707, [(MAR, 'party', 'phase'), (MUGHAL, 'party', '')],
     'Aurangzeb\'s war to destroy the Maratha state after Shivaji\'s death: Sambhaji executed (1689), Rajaram besieged at Gingee, and a guerrilla war that outlasted the emperor (died 1707).', '希瓦吉卒后奥朗则布欲灭马拉塔国之战：桑巴吉被处死（1689年），拉贾拉姆被围金吉，游击战延至皇帝之死（1707年）。'))
E(ev('Battle of Shakar Kheda', '沙卡尔凯达之战', 'evt.battle', 1724, 1724, [(HYD, 'party', 'start'), (MUGHAL, 'affected', '')],
     'Nizam-ul-Mulk defeated and killed the imperial governor of the Deccan, Mubariz Khan (October 1724), and took the Deccan for himself.', '尼扎姆·穆尔克击败并杀德干帝国总督穆巴里兹汗（1724年10月），据德干为己有。'))
E(ev('Battle of Palkhed', '帕尔凯德之战', 'evt.battle', 1728, 1728, [(MAR, 'party', ''), (HYD, 'party', '')],
     'Peshwa Baji Rao I outmanoeuvred and surrounded the Nizam\'s army (28 February 1728), forcing the Treaty of Mungi Shevgaon and the end of the Nizam\'s support for Kolhapur.', '佩什瓦巴吉·拉奥一世以机动包围尼扎姆之军（1728年2月28日），迫订《蒙吉谢夫冈条约》，尼扎姆遂停止支持戈尔哈布尔。', start_month=2, start_day=28))
E(ev('Treaty of Warna', '瓦尔纳条约', 'evt.treaty', 1731, 1731, [(MAR, 'party', ''), (KOL, 'party', '') if KOL else (None, '', '')],
     'Shahu and Sambhaji II of Kolhapur divided the Bhonsle kingdom between the seats of Satara and Kolhapur along the Warna river.', '沙胡与戈尔哈布尔之桑巴吉二世沿瓦尔纳河划分萨塔拉与戈尔哈布尔二支之蓬斯勒王国。'))
E(ev('Battle of Bhopal (1737)', '博帕尔之战（1737年）', 'evt.battle', 1737, 1738, [(MAR, 'party', ''), (HYD, 'party', ''), (OUD, 'party', '')],
     'Baji Rao I besieged the Nizam\'s imperial army at Bhopal; the Convention of Doraha (January 1738) ceded Malwa to the Marathas.', '巴吉·拉奥一世围尼扎姆之帝国军于博帕尔；《多拉哈协定》（1738年1月）割马尔瓦予马拉塔。'))
E(ev('Maratha invasions of Bengal', '马拉塔入侵孟加拉', 'evt.invasion', 1741, 1751, [(NAG, 'party', ''), (BEN, 'affected', ''), (MAR, 'party', '')],
     'Raghuji Bhonsle\'s Bargi raids devastated western Bengal for a decade until Alivardi Khan ceded the chauth of Bengal and the revenue of Orissa (1751).', '拉古吉·蓬斯勒之“巴尔吉”袭掠使西孟加拉残破十年，至阿里瓦尔迪汗割孟加拉之乔特与奥里萨之岁入（1751年）。'))
E(ev('Battle of Chandaus', '钱道斯之战', 'evt.battle', 1745, 1745, [(BHA, 'party', 'start' if A2 else ''), (MUGHAL, 'affected', '')],
     'Suraj Mal\'s Jats, called in by Fateh Ali Khan of Koil, defeated and killed the Mughal commander Asad Khan (November 1745).', '苏拉吉·马尔之贾特军应科伊尔之法特赫·阿里汗之请，击败并杀莫卧儿统帅阿萨德汗（1745年11月）。', certainty='disputed'))
E(ev('Battle of Plassey', '普拉西战役', 'evt.battle', 1757, 1757, [(BEN, 'affected', 'end'), (UK, 'party', '')],
     'Robert Clive\'s Company army defeated Siraj ud-Daulah after Mir Jafar\'s defection (23 June 1757); the Company installed Mir Jafar as nawab.', '罗伯特·克莱武之公司军于米尔·贾法尔倒戈后击败西拉杰·乌德·达乌拉（1757年6月23日）；公司立米尔·贾法尔为纳瓦卜。',
     start_month=6, start_day=23))
E(ev('Third Battle of Panipat', '第三次帕尼帕特战役', 'evt.battle', 1761, 1761, [(MAR, 'party', 'phase'), (DURR, 'party', ''), (OUD, 'party', ''), (ROH, 'party', ''), (GWA, 'party', 'start'), (IND, 'party', 'start')],
     'Ahmad Shah Durrani, with the Rohillas and Shuja-ud-Daula of Oudh, routed the Maratha army of Sadashivrao Bhau (14 January 1761).', '艾哈迈德·沙·杜兰尼会同罗希拉与奥德之舒贾·乌德·道拉，大败萨达希夫拉奥·巴乌之马拉塔军（1761年1月14日）。',
     start_month=1, start_day=14))
E(ev('Capture of Agra by Suraj Mal', '苏拉吉·马尔攻取阿格拉', 'evt.invasion', 1761, 1761, [(BHA, 'party', ''), (MUGHAL, 'affected', '')],
     'The Jats took Agra and its fort from the Mughal garrison (12 June 1761) and held it until Najaf Khan retook it (1774).', '贾特人自莫卧儿守军手中取阿格拉城及堡（1761年6月12日），守至纳贾夫汗收复（1774年）。', start_month=6, start_day=12))
E(ev('Vadda Ghalughara', '大屠杀（1762年）', 'evt.mass_atrocity', 1762, 1762, [(SCF, 'affected', ''), (DURR, 'party', ''), (PAT, 'affected', '')],
     'Ahmad Shah Durrani\'s army surprised the Sikh camp near Kup and killed a large part of the Sikhs (5 February 1762).', '艾哈迈德·沙·杜兰尼之军于库普附近突袭锡克营地，杀锡克人甚众（1762年2月5日）。', start_month=2, start_day=5))
E(ev('Battle of Sirhind (1764)', '锡尔欣德之战（1764年）', 'evt.battle', 1764, 1764, [(SCF, 'party', ''), (PAT, 'party', ''), (DURR, 'affected', '')],
     'The Dal Khalsa, joined by Ala Singh, defeated and killed the Durrani governor Zain Khan (13 January 1764) and divided the Sirhind country.', '达尔·卡尔萨会同阿拉·辛格击败并杀杜兰尼总督扎因汗（1764年1月13日），瓜分锡尔欣德地区。', start_month=1, start_day=13))
E(ev('Sikh capture of Lahore (1765)', '锡克攻取拉合尔（1765年）', 'evt.invasion', 1765, 1765, [(SCF, 'party', 'phase'), (DURR, 'affected', '')],
     'The Bhangi and Kanhaiya chiefs took Lahore from the Durrani governor; the Sikhs struck coins in the name of the Gurus.', '班吉与坎海亚首领自杜兰尼总督手中取拉合尔；锡克人以诸古鲁之名铸币。'))
E(ev('First Rohilla War', '第一次罗希拉战争', 'evt.war', 1773, 1774, [(ROH, 'affected', 'end'), (OUD, 'party', ''), (UK, 'party', '')],
     'Shuja-ud-Daula with a Company brigade under Colonel Champion invaded Rohilkhand; Hafiz Rahmat Khan was killed at Miranpur Katra (23 April 1774) and the country annexed to Oudh.', '舒贾·乌德·道拉偕尚皮恩上校之公司旅团入侵罗希尔坎德；哈菲兹·拉赫马特汗战死于米兰布尔卡特拉（1774年4月23日），其地并于奥德。'))
E(ev('First Anglo-Maratha War', '第一次英国—马拉塔战争', 'evt.war', 1775, 1782, [(MAR, 'party', ''), (GWA, 'party', ''), (UK, 'party', '')],
     'The war over the Company\'s support for Raghunathrao ended with the Treaty of Salbai (1782), guaranteed by Mahadji Scindia, which restored the status quo.', '因公司支持拉古纳特拉奥而起之战，以马哈吉·辛迪亚保证之《萨尔拜条约》（1782年）告终，恢复原状。'))
E(ev('Battle of Halani', '哈拉尼之战', 'evt.battle', 1783, 1783, [(KAL, 'affected', 'end'), (TAL, 'party', 'start')],
     'Mir Fateh Ali Khan Talpur defeated Abdul Nabi Kalhoro and became ruler of Sindh.', '米尔·法特赫·阿里汗·塔尔普尔击败阿卜杜勒·纳比·卡尔霍罗，成为信德之主。'))
E(ev('Nadir Shah\'s invasion of Sindh', '纳迪尔·沙入侵信德', 'evt.invasion', 1739, 1740, [(KAL, 'affected', 'phase'), (IRAN, 'party', '')],
     'Returning from Delhi, Nadir Shah defeated Noor Muhammad Kalhoro at Umarkot, took his sons as hostages, annexed the lands west of the Indus and gave Kacchi to Kalat.', '纳迪尔·沙自德里返程，于乌默尔果德击败努尔·穆罕默德·卡尔霍罗，以其诸子为质，并印度河以西之地，以卡奇赐卡拉特。', certainty='disputed'))
E(ev('Siege of Kalat (1758)', '卡拉特之围（1758年）', 'evt.siege', 1758, 1758, [(KLT, 'party', ''), (DURR, 'party', '')],
     'After Nasir Khan I revolted, Ahmad Shah Durrani besieged Kalat for over forty days without taking it; the treaty that followed freed Kalat from tribute.', '纳西尔汗一世反叛后，艾哈迈德·沙·杜兰尼围卡拉特四十余日未能攻克；其后之条约免卡拉特之贡。', certainty='disputed'))
E(ev('Battle of Kharda', '卡尔达之战', 'evt.battle', 1795, 1795, [(MAR, 'party', ''), (HYD, 'affected', ''), (GWA, 'party', ''), (IND, 'party', ''), (NAG, 'party', '')],
     'The united Maratha armies routed the Nizam at Kharda (March 1795); he ceded territory and paid an indemnity.', '马拉塔联军于卡尔达大败尼扎姆（1795年3月）；尼扎姆割地赔款。'))
E(ev('Treaty of 1798 with Oudh', '1798年奥德条约', 'evt.treaty', 1798, 1798, [(OUD, 'affected', 'end'), (UK, 'party', '')],
     'Sir John Shore deposed Wazir Ali Khan and installed Saadat Ali Khan II under a treaty raising the subsidiary force and barring correspondence with foreign powers (January 1798).', '约翰·肖尔爵士废瓦齐尔·阿里汗，立萨阿达特·阿里汗二世，所订条约增附属军并禁其与外国通信（1798年1月）。'))
E(ev('Subsidiary treaty of Hyderabad (1798)', '海得拉巴附属条约（1798年）', 'evt.treaty', 1798, 1798, [(HYD, 'party', 'end'), (UK, 'party', '')],
     'The Nizam disbanded his French corps and accepted a Company subsidiary force, with the Company controlling his foreign relations (1 September 1798).', '尼扎姆解散法国兵团，接受公司附属军，外交由公司掌控（1798年9月1日）。', start_month=9, start_day=1))
E(ev('Capture of Lahore by Ranjit Singh', '兰吉特·辛格攻取拉合尔', 'evt.invasion', 1799, 1799, [(SKE, 'party', 'start'), (SCF, 'affected', 'end')],
     'Ranjit Singh of the Sukerchakia misl took Lahore from the Bhangi chiefs (7 July 1799).', '苏克查基亚米斯尔之兰吉特·辛格自班吉首领手中取拉合尔（1799年7月7日）。', start_month=7, start_day=7))
E(ev('Battle of Poona', '浦那之战', 'evt.battle', 1802, 1802, [(IND, 'party', ''), (MAR, 'affected', 'end'), (GWA, 'party', '')],
     'Yashwant Rao Holkar defeated the armies of the Peshwa and Scindia at Hadapsar (25 October 1802); Baji Rao II fled to the Company.', '亚什万特·拉奥·霍尔卡于哈达普萨尔击败佩什瓦与辛迪亚之军（1802年10月25日）；巴吉·拉奥二世投奔公司。', start_month=10, start_day=25))
E(ev('Treaty of Bassein (1802)', '巴塞因条约（1802年）', 'evt.treaty', 1802, 1802, [(MAR, 'party', 'end'), (UK, 'party', '')],
     'Baji Rao II accepted a Company subsidiary force, ceded territory for its upkeep and agreed to make no treaty with any other power (31 December 1802).', '巴吉·拉奥二世接受公司附属军，割地以供其给养，并约定不与他国缔约（1802年12月31日）。', start_month=12, start_day=31, wikidata='Q2518823'))
E(ev('Second Anglo-Maratha War', '第二次英国—马拉塔战争', 'evt.war', 1803, 1805, [(GWA, 'party', 'end' if not A4 else ''), (NAG, 'party', ''), (IND, 'party', ''), (BHA, 'party', 'end' if not A3 else ''), (UK, 'party', '')],
     'Wellesley and Lake defeated Scindia and the Bhonsle (Assaye, Argaon, Laswari, 1803; treaties of Deogaon and Surji-Anjangaon) and fought Holkar and Bharatpur (1804–1805).', '韦尔斯利与莱克击败辛迪亚与蓬斯勒（1803年阿萨耶、阿尔冈、拉斯瓦里；《德奥冈条约》与《苏尔吉-安詹冈条约》），并与霍尔卡及珀勒德布尔交战（1804—1805年）。'))
E(ev('Siege of Bharatpur (1805)', '珀勒德布尔之围（1805年）', 'evt.siege', 1805, 1805, [(BHA, 'party', 'phase' if A3 else 'end'), (UK, 'party', '')],
     'Lord Lake\'s four assaults on Bharatpur failed (January–February 1805); the raja made peace on 17 April 1805 for an indemnity.', '莱克勋爵四次强攻珀勒德布尔失利（1805年1—2月）；罗阇于1805年4月17日以赔款求和。', src=W + ';' + EBM))
E(ev('Treaty of Amritsar (1809)', '阿姆利则条约（1809年）', 'evt.treaty', 1809, 1809, [(SKE, 'party', 'phase'), (UK, 'party', ''), (PAT, 'affected', 'end')],
     'Ranjit Singh agreed with the Company that the Sutlej would bound his conquests (25 April 1809); the Cis-Sutlej states, Patiala among them, came under British protection.', '兰吉特·辛格与公司约定以萨特莱杰河为其征服之界（1809年4月25日）；萨特莱杰河南岸诸邦（含帕蒂亚拉）归英国保护。', start_month=4, start_day=25, wikidata='Q17035527'))
if KOL:
    E(ev('Treaty of 1812 with Kolhapur', '1812年戈尔哈布尔条约', 'evt.treaty', 1812, 1812, [(KOL, 'party', 'end'), (UK, 'party', '')],
         'The raja of Kolhapur ceded Chikodi and Manoli and gave the Company the arbitration of his relations with other states.', '戈尔哈布尔罗阇割奇科迪与马诺利，并将其与他国之关系交公司仲裁。', certainty='disputed'))
E(ev('Subsidiary treaty of Nagpur (1816)', '那格浦尔附属条约（1816年）', 'evt.treaty', 1816, 1816, [(NAG, 'party', 'end'), (UK, 'party', '')],
     'Appa Sahib, regent for Parsoji, accepted a Company subsidiary force and the Company\'s control of Nagpur\'s foreign relations (27 May 1816).', '为帕尔索吉摄政之阿帕·萨希布接受公司附属军，由公司掌那格浦尔之外交（1816年5月27日）。', start_month=5, start_day=27))
E(ev('Third Anglo-Maratha War', '第三次英国—马拉塔战争', 'evt.war', 1817, 1818, [(GWA, 'party', 'end' if A4 else ''), (IND, 'party', 'end'), (UK, 'party', '')],
     'The Company\'s war against the Pindaris and the Peshwa, Nagpur and Holkar: the treaty of Gwalior (1817), Sitabuldi, Mehidpur and the Treaty of Mandsaur (6 January 1818), and Baji Rao II\'s surrender.', '公司对平达里及佩什瓦、那格浦尔与霍尔卡之战：《瓜廖尔条约》（1817年），西塔布尔迪、梅希德布尔与《曼德索尔条约》（1818年1月6日），及巴吉·拉奥二世投降。'))
E(ev('Siege of Bharatpur (1825–1826)', '珀勒德布尔之围（1825—1826年）', 'evt.siege', 1825, 1826, [(BHA, 'affected', 'end'), (UK, 'party', '')],
     'Lord Combermere stormed Bharatpur (18 January 1826), deported the usurper Durjan Sal and installed the infant Balwant Singh (EB 1911).', '康伯米尔勋爵攻破珀勒德布尔（1826年1月18日），流放篡位者杜尔詹·萨尔，立幼主巴尔万特·辛格（《大英百科全书》1911年版）。', src=W + ';' + EBM))
E(ev('Treaty of 1838 with Bahawalpur', '1838年巴哈瓦尔布尔条约', 'evt.treaty', 1838, 1838, [(BAH, 'party', 'end'), (UK, 'party', '')],
     'The nawab agreed to act in subordinate co-operation with the British Government and to have no dealings with any other chief or state (October 1838).', '纳瓦卜约定与英国政府从属合作，并不与任何其他首领或国家往来（1838年10月）。', src=W + ';' + EBM, certainty='probable'))
E(ev('Treaty of 1833 with Bahawalpur', '1833年巴哈瓦尔布尔条约', 'evt.treaty', 1833, 1833, [(BAH, 'party', 'end' if not A5 else ''), (UK, 'party', '')],
     'The first treaty with the Company opened the Indus and the Sutlej to traffic and recognised the nawab\'s independence within his territories (22 February 1833).', '与公司之首个条约开放印度河与萨特莱杰河之航运，并承认纳瓦卜于其境内之独立（1833年2月22日）。', start_month=2, start_day=22))
E(ev('Subsidiary treaty with the amirs of Sind (1839)', '信德诸埃米尔附属条约（1839年）', 'evt.treaty', 1839, 1839, [(TAL, 'party', 'end'), (UK, 'party', '')],
     'During the march of the Army of the Indus the Hyderabad amirs accepted a Company force paid by them, gave up Bukkur and paid tribute to Shah Shuja (EB 1911).', '印度河军团行军期间，海得拉巴诸埃米尔接受由其供养之公司军，交出布库尔并向沙·舒贾纳贡（《大英百科全书》1911年版）。', src=W + ';' + EBM))
E(ev('Storming of Kalat (1839)', '攻破卡拉特（1839年）', 'evt.siege', 1839, 1839, [(KLT, 'affected', 'end'), (UK, 'party', '')],
     'A British force of the Army of the Indus stormed Kalat; Mehrab Khan was killed and Shah Nawaz Khan installed (13 November 1839).', '印度河军团一部攻破卡拉特；梅赫拉布汗战死，沙·纳瓦兹汗被立（1839年11月13日）。', start_month=11, start_day=13, src=W + ';' + EBM))
E(ev('First Anglo-Sikh War', '第一次英国—锡克战争', 'evt.war', 1845, 1846, [(SKE, 'affected', 'end'), (UK, 'party', '')],
     'The Khalsa army crossed the Sutlej (December 1845) and was beaten at Mudki, Ferozeshah, Aliwal and Sobraon; the treaties of Lahore (March 1846) and Bhyrowal (16 December 1846) followed.', '卡尔萨军渡萨特莱杰河（1845年12月），败于穆德基、菲罗泽沙、阿利瓦尔与索布朗；继以《拉合尔条约》（1846年3月）与《巴伊罗瓦尔条约》（1846年12月16日）。', src=W + ';' + EBM))
E(ev('Capture of Sirhind by Banda Singh Bahadur', '班达·辛格·巴哈杜尔攻取锡尔欣德', 'evt.battle', 1710, 1710, [(BAN, 'party', 'start'), (MUGHAL, 'affected', '')],
     'Banda Singh defeated and killed the faujdar Wazir Khan at Chappar Chiri (12 May 1710) and took Sirhind.', '班达·辛格于查帕尔奇里击败并杀福吉达尔瓦齐尔汗（1710年5月12日），取锡尔欣德。', start_month=5, start_day=12))
E(ev('Siege of Gurdas Nangal', '古尔达斯南加尔之围', 'evt.siege', 1715, 1715, [(BAN, 'affected', 'end'), (MUGHAL, 'party', '')],
     'The Mughal army besieged Banda Singh in the haveli of Gurdas Nangal for eight months until he surrendered (December 1715).', '莫卧儿军围班达·辛格于古尔达斯南加尔之宅院八月，至其投降（1715年12月）。'))
for eid, pid, role, mark in [('E02117', MAR, 'party', ''), ('E02167', OUD, 'party', ''), ('E02168', ROH, 'party', ''), ('E02230', NAG, 'party', ''),
                             ('E02231', HYD, 'party', ''), ('E02236', HYD, 'party', ''), ('E02245', HYD, 'party', ''), ('E02245', MAR, 'party', ''), ('E02325', ROH, 'party', ''),
                             ('E02333', SKE, 'party', 'phase'), ('E02171', GWA, 'party', 'phase')]:
    lk(eid, pid, role, mark)

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Sawantwadi State', '萨万特瓦迪邦', 1627, 1819, 'i5_v3', MAR,
   'The Sawant Bhonsle deshmukhs of Sawantwadi (Hodawade, then Sundarwadi), feudal holders under Bijapur who "made himself independent" in the 17th century, then Maratha feudatories with their own forts on the Konkan coast: their wars are those of their overlords (Bijapur, the Marathas) or local fights with the Portuguese of Goa and Kolhapur, without a dated period of own external action as a state in the sources read (I5 V3; S151 C172 test; S172)',
   '萨万特瓦迪（霍达瓦德，后苏恩达尔瓦迪）之萨万特·蓬斯勒德什穆克，原为比贾布尔之封建领主，17世纪“自立”，继为马拉塔封臣，于康坎沿海自有诸堡：其战事属其宗主（比贾布尔、马拉塔）之战，或与果阿葡萄牙人及戈尔哈布尔之地方冲突，所读资料中无其作为国家自主对外行动之纪年时期（I5 V3；S151 C172检验；S172）')
XC('Janjira State (Siddis of Janjira)', '贾吉拉邦（贾吉拉之西迪）', 1618, 1870, 'defer', MAR,
   'The Siddi admirals of the island fort of Murud-Janjira, nominally the admirals of Ahmadnagar, Bijapur and then the Mughals (with a Mughal subsidy for their fleet from the 1670s), who held their island state and fleet against the Marathas (the Peshwa\'s treaty of 1733 recognised Abdul Rehman and restricted their mainland lands) and "did not come under direct subordination to the British until 1870" (EB 1911): possibly a polity, but the years of Mughal admiralty service (V3) and the ruler list were not read in a dated form; deferred (S151 C173 test; S172)',
   '穆鲁德-贾吉拉岛堡之西迪诸提督，名义上先后为艾哈迈德讷格尔、比贾布尔与莫卧儿之提督（1670年代起莫卧儿资助其舰队），据其岛国与舰队以抗马拉塔（1733年佩什瓦条约承认阿卜杜勒·拉赫曼并限制其陆上领地），“至1870年始直接从属英国”（《大英百科全书》1911年版）：或为政权，然未读到莫卧儿提督服役年代（V3）与统治者列表之纪年记载；暂缓（S151 C173检验；S172）', src=W + ';' + EBM)
XC('Benares State (Narayan dynasty)', '贝拿勒斯邦（纳拉扬王朝）', 1737, 1781, 'i5_v3', OUD,
   'The zamindari of Balwant Singh, who took the jagirs of Jaunpur, Benares and Chunar (1737) and styled himself raja (1740), a hereditary estate under the nawabs of Oudh, with whom it fought a guerrilla war in the 1750s–1760s; transferred to the Company (Treaty of Faizabad, 1775) and its raja Chait Singh deposed (1781): no own diplomacy or wars beyond the quarrel with its overlord in the sources read (I5 V3; S151 C165 test; S172)',
   '巴尔万特·辛格之柴明达尔领地：其取焦恩普尔、贝拿勒斯与丘纳尔诸贾吉尔（1737年），自称罗阇（1740年），为奥德纳瓦卜下之世袭领地，1750—1760年代曾与之游击作战；后转归公司（1775年《法扎巴德条约》），其罗阇柴特·辛格被废（1781年）：所读资料中除与宗主之争外无自主外交或征战（I5 V3；S151 C165检验；S172）')
XC('Farrukhabad (Bangash nawabs)', '法鲁哈巴德（班加什纳瓦卜）', 1714, 1801, 'defer', OUD,
   'Muhammad Khan Bangash\'s state at Farrukhabad, founded while he was a Mughal noble and governor (Malwa, Allahabad), with Ahmad Khan Bangash\'s war against Safdar Jang of Oudh (1750) and Maratha and Oudh overlordship afterwards, ceded to the Company (1801–1802): the years of own external action and the ruler list were not read in a dated form; deferred (S151 C163 test; S172)',
   '穆罕默德汗·班加什于法鲁哈巴德所建之国，建于其任莫卧儿贵族与总督（马尔瓦、安拉阿巴德）之时，艾哈迈德汗·班加什与奥德之萨夫达尔·姜之战（1750年），其后受马拉塔与奥德之宗主，1801—1802年割予公司：未读到其自主对外行动之年代与统治者列表之纪年记载；暂缓（S151 C163检验；S172）')
if not A8:
    XC('Kolhapur State', '戈尔哈布尔邦', 1710, 1812, 'defer', MAR,
       'The Kolhapur Bhonsles from Tarabai\'s split of the Maratha state (1710) and the Treaty of Warna (1731) to their treaty with the Company (1812; enwiki dates their treaty relations after 1818): a possible member of the Maratha state with its own wars; deferred (S151 C172 test; S172 D8 b)',
       '自塔拉巴伊分立马拉塔国（1710年）与《瓦尔纳条约》（1731年）至其与公司之条约（1812年；英文维基将其条约关系定于1818年以后）之戈尔哈布尔蓬斯勒家族：或为自有征战之马拉塔国成员；暂缓（S151 C172检验；S172 D8 b）', src=W + ';' + EBM)

# ------------------------------------------------------------------ 8b. relations: the Maratha confederates and the successions
for frm, st in [(GWA, '1761'), (IND, '1761'), (NAG, '1739')]:
    d.delete_relation(frm, MAR, 'member_of', st, reason='re-dated to the end of the Maratha state at the Treaty of Bassein (1802; R7 a); the confederates continue on their own (S172)', source=W)
    d.add_relation(frm, MAR, 'member_of', start=st, end='1802', certainty='probable', source=W, note_en='Member of the Maratha state (I5, v1.12) until the Treaty of Bassein (1802)', note_zh='马拉塔国之成员（I5，v1.12），至《巴塞因条约》（1802年）')
if KOL:
    d.add_relation(KOL, MAR, 'member_of', start='1731', end='1802', certainty='probable', source=W + ';' + EBM, note_en='From the Treaty of Warna, owning allegiance to the Peshwa as head of the Marathas (EB 1911)', note_zh='自《瓦尔纳条约》起奉佩什瓦为马拉塔之首（《大英百科全书》1911年版）')
d.add_relation(KAL, TAL, 'succeeded_by', start='1783', certainty='probable', source=W, note_en='Overthrown by the Talpurs at Halani', note_zh='于哈拉尼为塔尔普尔所推翻')

# ------------------------------------------------------------------ 9. flags (§7c, strict; see notes/scripts/s172_flag_check.py): none recorded

# ------------------------------------------------------------------ 10. administrations (W10)
ADM = [
    ('Peshwa\'s state under British protection', '英国保护下之佩什瓦国', 'protectorate', 1802, 1818, UK, MAR, 'IND', 'probable',
     'The Maratha state\'s nominal continuation under the Treaty of Bassein: Baji Rao II restored at Poona by the Company (1803) with a subsidiary force, to his war and surrender (1818) (S172).', '依《巴塞因条约》马拉塔国之名义延续：巴吉·拉奥二世由公司扶回浦那（1803年）并驻附属军，至其战败投降（1818年）（S172）。'),
    ('Satara State', '萨塔拉邦', 'protectorate', 1818, 1848, UK, MAR, 'IND', 'probable',
     'The Company set up Pratap Singh, the Chhatrapati, in a principality of Satara after the Third Anglo-Maratha War, annexed under the doctrine of lapse (1848) (S172).', '第三次英马战争后公司立贾特拉帕蒂普拉塔普·辛格于萨塔拉公国，1848年依“无嗣失权”被吞并（S172）。'),
    ('Deccan and Konkan territories of the Bombay Presidency', '孟买管区之德干与康坎领地', 'colony', 1818, 1947, UK, '', 'IND', 'probable',
     'The Peshwa\'s lands annexed by the Company (1818) and governed from Bombay until Indian independence (S172).', '公司吞并之佩什瓦领地（1818年），自孟买治理至印度独立（S172）。'),
    ('Bengal under the Company-installed nawabs', '公司所立纳瓦卜治下之孟加拉', 'protectorate', 1757, 1765, UK, BEN, 'BGD;IND', 'probable',
     'Mir Jafar and Mir Qasim, nawabs installed by the Company after Plassey, until the Company took the diwani (1765) (S172).', '普拉西之后公司所立之米尔·贾法尔与米尔·卡西姆，至公司取得迪瓦尼（1765年）（S172）。'),
    ('Bengal Presidency', '孟加拉管区', 'colony', 1765, 1947, UK, '', 'BGD;IND', 'probable',
     'Bengal, Bihar and Orissa under the Company\'s diwani (1765) and direct administration, then the Crown, until Indian independence and partition (S172).', '孟加拉、比哈尔与奥里萨在公司迪瓦尼（1765年）与直接治理之下，继归王室，至印度独立与分治（S172）。'),
    ('Oudh under British protection', '英国保护下之奥德', 'protectorate', 1798, 1856, UK, OUD, 'IND', 'probable',
     'The nawabs (kings from 1819) under the subsidiary treaties of 1798 and 1801, until the annexation (1856) (S172).', '1798年与1801年附属条约下之诸纳瓦卜（1819年起称王），至吞并（1856年）（S172）。'),
    ('Oudh (British India)', '奥德（英属印度）', 'colony', 1856, 1947, UK, '', 'IND', 'probable',
     'Oudh annexed by the Company (1856), joined to the North-Western Provinces (1877) and the United Provinces, until Indian independence (S172).', '奥德为公司吞并（1856年），并入西北诸省（1877年）与联合省，至印度独立（S172）。'),
    ('Hyderabad under British protection', '英国保护下之海得拉巴', 'protectorate', 1798, 1947, UK, HYD, 'IND', 'probable',
     'The nizams under the subsidiary treaty of 1798, a princely state until Indian independence (S172).', '1798年附属条约下之诸尼扎姆，为土邦至印度独立（S172）。'),
    ('Hyderabad State under the Standstill Agreement', '维持现状协定下之海得拉巴邦', 'protectorate', 1947, 1948, DOM, HYD, 'IND', 'disputed',
     'The nizam refused accession; the Standstill Agreement with the Dominion of India (November 1947) until Operation Polo and the annexation (September 1948) (S172).', '尼扎姆拒绝加入；与印度自治领之维持现状协定（1947年11月）至“北极星行动”与吞并（1948年9月）（S172）。'),
    ('Nagpur under British protection', '英国保护下之那格浦尔', 'protectorate', 1816, 1853, UK, NAG, 'IND', 'probable',
     'The Bhonsles under the subsidiary treaty of 1816; Raghuji III installed by the Company (1818), the state administered by the resident until 1830; annexed under the doctrine of lapse (1853) (S172).', '1816年附属条约下之蓬斯勒家族；1818年公司立拉古吉三世，至1830年由驻扎官治理；1853年依“无嗣失权”被吞并（S172）。'),
    ('Nagpur Province (British India)', '那格浦尔省（英属印度）', 'colony', 1853, 1947, UK, '', 'IND', 'probable',
     'The annexed kingdom of Nagpur, part of the Central Provinces from 1861, until Indian independence (S172).', '被吞并之那格浦尔王国，1861年起属中央省，至印度独立（S172）。'),
    ('Gwalior under British protection', '英国保护下之瓜廖尔', 'protectorate', GWA_E, 1947, UK, GWA, 'IND', 'probable',
     'The Scindias under the treaty of ' + str(GWA_E) + ', a princely state until Indian independence (S172).', str(GWA_E) + '年条约下之辛迪亚家族，为土邦至印度独立（S172）。'),
    ('Gwalior State under the Dominion of India', '印度自治领下之瓜廖尔邦', 'protectorate', 1947, 1948, DOM, GWA, 'IND', 'probable',
     'The accession to the Dominion of India until the merger into Madhya Bharat (1948) (S172).', '加入印度自治领至并入中央邦联（1948年）（S172）。'),
    ('Indore under British protection', '英国保护下之印多尔', 'protectorate', 1818, 1947, UK, IND, 'IND', 'probable',
     'The Holkars under the Treaty of Mandsaur, a princely state until Indian independence (S172).', '《曼德索尔条约》下之霍尔卡家族，为土邦至印度独立（S172）。'),
    ('Indore State under the Dominion of India', '印度自治领下之印多尔邦', 'protectorate', 1947, 1948, DOM, IND, 'IND', 'probable',
     'The accession to the Dominion of India until the merger into Madhya Bharat (1948) (S172).', '加入印度自治领至并入中央邦联（1948年）（S172）。'),
    ('Punjab under the British Resident', '英国驻扎官治下之旁遮普', 'protectorate', 1846, 1849, UK, SKE, 'PAK;IND', 'probable',
     'The Lahore durbar under the Treaty of Bhyrowal, with a British resident controlling the council of regency, until the annexation (1849) (S172).', '《巴伊罗瓦尔条约》下之拉合尔宫廷，英国驻扎官控制摄政会议，至吞并（1849年）（S172）。'),
    ('Punjab Province (British India)', '旁遮普省（英属印度）', 'colony', 1849, 1947, UK, '', 'PAK;IND', 'probable',
     'The Sikh Empire\'s lands annexed after the Second Anglo-Sikh War (1849), until independence and partition (S172).', '第二次英锡战争后被吞并之锡克帝国领地（1849年），至独立与分治（S172）。'),
    ('Rampur State under British protection', '英国保护下之兰普尔邦', 'protectorate', 1774, 1947, UK, ROH, 'IND', 'probable',
     'The Kingdom of Rohilkhand\'s nominal continuation: Faizullah Khan kept Rampur under the protection of Oudh and the Company (1774), a princely state until Indian independence (S172).', '罗希尔坎德王国之名义延续：法伊祖拉汗于奥德与公司保护下保有兰普尔（1774年），为土邦至印度独立（S172）。'),
    ('Rampur State under the Dominion of India', '印度自治领下之兰普尔邦', 'protectorate', 1947, 1949, DOM, ROH, 'IND', 'probable',
     'The accession to the Dominion of India until the merger into the United Provinces (1949) (S172).', '加入印度自治领至并入联合省（1949年）（S172）。'),
    ('Bharatpur under British protection', '英国保护下之珀勒德布尔', 'protectorate', BHA_E, 1947, UK, BHA, 'IND', 'probable',
     'The Jat rajas under British protection from ' + str(BHA_E) + ', a princely state until Indian independence (S172).', str(BHA_E) + '年起英国保护下之贾特诸罗阇，为土邦至印度独立（S172）。'),
    ('Bharatpur State under the Dominion of India', '印度自治领下之珀勒德布尔邦', 'protectorate', 1947, 1948, DOM, BHA, 'IND', 'probable',
     'The accession to the Dominion of India until the merger into the Matsya Union (1948) (S172).', '加入印度自治领至并入马特斯亚联邦（1948年）（S172）。'),
    ('Patiala under British protection', '英国保护下之帕蒂亚拉', 'protectorate', 1809, 1947, UK, PAT, 'IND', 'probable',
     'A Cis-Sutlej state under British protection (1809), a princely state until Indian independence (S172).', '受英国保护之萨特莱杰河南岸邦（1809年），为土邦至印度独立（S172）。'),
    ('Patiala State under the Dominion of India', '印度自治领下之帕蒂亚拉邦', 'protectorate', 1947, 1948, DOM, PAT, 'IND', 'probable',
     'The accession to the Dominion of India until the merger into PEPSU (1948) (S172).', '加入印度自治领至并入帕蒂亚拉与东旁遮普诸邦联盟（1948年）（S172）。'),
    ('Sind under the amirs and the Company', '诸埃米尔与公司治下之信德', 'protectorate', 1839, 1843, UK, TAL, 'PAK', 'probable',
     'The Talpur amirs under the treaties of 1839 and 1842, until Napier\'s conquest (1843) (S172).', '1839年与1842年条约下之塔尔普尔诸埃米尔，至纳皮尔征服（1843年）（S172）。'),
    ('Sind Province (British India)', '信德省（英属印度）', 'colony', 1843, 1947, UK, '', 'PAK', 'probable',
     'Sindh conquered by Napier (1843), part of the Bombay Presidency from 1847 and a province from 1936, until independence (S172).', '纳皮尔征服之信德（1843年），1847年起属孟买管区，1936年起为省，至独立（S172）。'),
    ('Khairpur State under British protection', '英国保护下之海尔布尔邦', 'protectorate', 1843, 1947, UK, TAL, 'PAK', 'probable',
     'The Talpur branch of Khairpur, the only Talpur state allowed to remain after the conquest of Sindh (EB 1911), until independence (S172).', '海尔布尔之塔尔普尔支系，信德被征服后唯一获准存留之塔尔普尔国（《大英百科全书》1911年版），至独立（S172）。'),
    ('Khairpur State under the Dominion of Pakistan', '巴基斯坦自治领下之海尔布尔邦', 'protectorate', 1947, 1955, PAK, TAL, 'PAK', 'probable',
     'The accession to Pakistan until the merger into West Pakistan (1955) (S172).', '加入巴基斯坦至并入西巴基斯坦（1955年）（S172）。'),
    ('British occupation of Kalat', '英国占领卡拉特', 'military_occupation', 1839, 1841, UK, KLT, 'PAK', 'probable',
     'Kalat under Shah Nawaz Khan, installed by the British after the storm (1839), until Nasir Khan II\'s recovery and the treaty of 1841 (S172).', '攻破后英国所立之沙·纳瓦兹汗治下之卡拉特（1839年），至纳西尔汗二世收复与1841年条约（S172）。'),
    ('Kalat under British protection', '英国保护下之卡拉特', 'protectorate', 1841, 1947, UK, KLT, 'PAK', 'probable',
     'The khans under the treaties of 1841, 1854 and 1876, part of the Baluchistan Agency, until British withdrawal (S172).', '1841、1854与1876年诸条约下之诸汗，属俾路支斯坦特区，至英国撤离（S172）。'),
    ('Kalat under the Dominion of Pakistan', '巴基斯坦自治领下之卡拉特', 'protectorate', 1948, 1955, PAK, KLT, 'PAK', 'probable',
     'The accession to Pakistan (27 March 1948) until the merger into West Pakistan (1955); the months of independence from August 1947 are not recorded here (S172).', '加入巴基斯坦（1948年3月27日）至并入西巴基斯坦（1955年）；1947年8月起之独立数月不在此记录（S172）。'),
    ('Bahawalpur under British protection', '英国保护下之巴哈瓦尔布尔', 'protectorate', BAH_E, 1947, UK, BAH, 'PAK', 'probable',
     'The nawabs under British protection from ' + str(BAH_E) + ', a princely state until independence (S172).', str(BAH_E) + '年起英国保护下之诸纳瓦卜，为土邦至独立（S172）。'),
    ('Bahawalpur State under the Dominion of Pakistan', '巴基斯坦自治领下之巴哈瓦尔布尔邦', 'protectorate', 1947, 1955, PAK, BAH, 'PAK', 'probable',
     'The first state to accede to Pakistan (October 1947), until the merger into West Pakistan (1955) (S172).', '首个加入巴基斯坦之邦（1947年10月），至并入西巴基斯坦（1955年）（S172）。')]
if KOL:
    ADM += [('Kolhapur under British protection', '英国保护下之戈尔哈布尔', 'protectorate', 1812, 1947, UK, KOL, 'IND', 'disputed',
             'The Kolhapur rajas under the treaty of 1812 and later British management, a princely state until Indian independence (S172).', '1812年条约及其后英国管理下之戈尔哈布尔诸罗阇，为土邦至印度独立（S172）。'),
            ('Kolhapur State under the Dominion of India', '印度自治领下之戈尔哈布尔邦', 'protectorate', 1947, 1949, DOM, KOL, 'IND', 'probable',
             'The accession to the Dominion of India until the merger into Bombay State (1949) (S172).', '加入印度自治领至并入孟买邦（1949年）（S172）。')]
for name_en, name_zh, typ, s, e, adm, native, cc, cert, note_en, note_zh in ADM:
    kw = dict(native_polity_id=native) if native else {}
    d.add_administration(name_en=name_en, name_zh=name_zh, type=typ, start=s, end=e, admin_polity_ids=adm, present_day_codes=cc, certainty=cert,
                         source=W + ';' + EBM, note_en=note_en, note_zh=note_zh, **kw)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16)
for pid, name, rel, qid, en, zh in [
        (MAR, 'Maratha Empire', 'same', 'Q83618', 'Snapshots 1677–1845 (34 thousand km² in 1677–1686, 1,017 thousand in 1757–1761, about 1,170 thousand in 1762–1802 with the confederates\' lands); this polity ' + str(MAR_S) + '–1802 (date_check)', '快照1677—1845年（1677—1686年3.4万平方公里，1757—1761年101.7万，1762—1802年含诸邦联首领之地约117万）；本政权' + str(MAR_S) + '—1802年（date_check）'),
        (BEN, 'Nawabs of Bengal', 'same', 'Q2637089', 'Snapshots 1718–1761 (about 385 thousand km²); this polity 1717–1757 (date_check: polygons after Plassey)', '快照1718—1761年（约38.5万平方公里）；本政权1717—1757年（date_check：普拉西后仍有多边形）'),
        (OUD, 'Nawab of Awadh', 'same', 'Q2614237', 'Snapshots 1727–1802 (94–116 thousand km²); this polity 1722–1798', '快照1727—1802年（9.4—11.6万平方公里）；本政权1722—1798年'),
        (HYD, 'Hyderabad State', 'same', 'Q1240096', 'Snapshots 1727–1798 (261, then 184 thousand km²) and 1947; this polity 1724–1798', '快照1727—1798年（26.1万，后18.4万平方公里）及1947年；本政权1724—1798年'),
        (SCF, 'Sikh Confederacy', 'same', 'Q2578028', 'Snapshots 1762–1806 (63 thousand km² to 1798); this polity 1748–1799 (date_check)', '快照1762—1806年（至1798年6.3万平方公里）；本政权1748—1799年（date_check）'),
        (SKE, 'Sikh Empire', 'same', 'Q83572', 'Snapshots 1799–1848 (peak 398 thousand km², 1842–1845); this polity 1799–1846', '快照1799—1848年（峰值39.8万平方公里，1842—1845年）；本政权1799—1846年'),
        (BAN, 'Sikhs', 'same', 'Q582779', 'Snapshots 1709–1717 (about 25 thousand km²); this polity 1710–1715 (date_check)', '快照1709—1717年（约2.5万平方公里）；本政权1710—1715年（date_check）'),
        (TAL, 'Talpur Dynasty', 'same', 'Q19569014', 'Snapshots 1820–1894 (535 thousand km² in 1822–1835, apparently with Baluchistan; Khairpur after 1843); this polity 1783–1839 (date_check)', '快照1820—1894年（1822—1835年53.5万平方公里，似含俾路支斯坦；1843年后为海尔布尔）；本政权1783—1839年（date_check）')]:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=en, note_zh=zh, source=CLIO)

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #8 Mughal Empire (1557–1707), #6 Western Qin (typical small state)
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
