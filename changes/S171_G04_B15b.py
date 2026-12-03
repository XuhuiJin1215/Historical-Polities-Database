"""S171 — S3-G04-B15b: the western Himalaya, c. 850–1840. PROPOSED 2026-11-16.
Report notes/sessions/2026-11-16-S171-G04-B15b.md. Template: changes/S170_G04_B15a.py. South Asia Rules R1–R7 a (standards v1.49).

Batch (B15 split east/west by Xuhui under W6, 2026-11-16): the Katyuri kingdom (P00300) and the Kingdom of Ladakh (P01384); adds from
the S151 screening (R3 a, F3): Kumaon (C138), Garhwal (C137), Kangra (C135), Jammu (C136); tests: Baltistan (C147), Kullu, Sirmur,
Bashahr; records: the other Punjab and Shimla hill states (C134); administrations (W10).

Switches (recommendation first; see the report):
  D1 Kumaon, start: 'a' c. 1374 (Garur Gyan Chand, the first Chand king making war on his own account, as the Khasa Malla kingdom
     broke up) | 'b' c. 1437 (Bharati Chand's war that ended Doti's dominance and opened the unification of Kumaon).
  D2 Garhwal, start: 'a' c. 1358 (Ajay Pal in the enwiki list; EB 1911: "nearly 500 years ago") | 'b' c. 1500 (Ajay Pal as the
     opponent of Kirti Chand of Kumaon, 1488–1503, in the enwiki Chand list).
  D3 Ladakh, start: 'a' 1460 (Lhachen Bhagan's reunification; the first dynasty of Maryul recorded as `defer`) | 'b' c. 930
     (Maryul and Ladakh one kingdom of one royal lineage, as Petech's "The Kingdom of Ladakh, c. 950–1842").
  D4 Ladakh, end: 'a' 1836 (Zorawar Singh deposed Tsepal Namgyal and made the Ladakhi general Ngorub Stanzin king: V1) | 'b' 1834
     (the Dogra invasion, the legacy end).
  D5 Jammu, end: 'a' 1808 (the Sikh annexation after the battle of Gumat) | 'b' 1787 (Braj Dev killed in the Sikh invasion; the infant
     Sampuran Dev under Sikh sway).
  D6 Baltistan: 'a' added as the Maqpon kingdom of Skardu, c. 1565–1840 | 'b' recorded as `defer`.

Run from the repo root:  python changes/S171_G04_B15b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')
SW = {k: os.environ.get(f'S171_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S171')
DATE = '2026-11-16'
W = 'enwiki'
SA = 'reg.south_asia'
KAT, LAD = 'P00300', 'P01384'
LEGACY = [KAT, LAD]
MUGHAL, NEP, SIKH, MISL, DURR, GUGE, KHOSHUT, UK, DOM, KHASA = ('P00782', 'P00892', 'P00911', 'P01392', 'P00883', 'P01532', 'P00835',
                                                               'P00859', 'P01122', 'P00479')
TAG = ('S3-G04-B15b (S171): ', 'S3-G04-B15b（S171）：')
EBW = 'eb1911_west_himalaya'
CLIO = 'cliopatria'
KUM_S = 1374 if A1 else 1437
GAR_S = 1358 if A2 else 1500
LAD_S = 1460 if A3 else 930
LAD_E = 1836 if A4 else 1834
JAM_E = 1808 if A5 else 1787

# ------------------------------------------------------------------ sources
EB = 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/'
d.add_source(EBW, 'Encyclopaedia Britannica, 11th ed. (1911), "Garhwal", "Kumaon", "Almora", "Tehri", "Kangra", "Jammu", "Kashmir", "Leh", "Chamba", "Kulu", "Sirmur", "Bashahr", "Mandi", "Dogra" (read at en.wikisource)',
             EB + 'Garhwal', DATE,
             'Read: Garhwal — 52 petty chieftainships each with its garh; "nearly 500 years ago" Ajai Pal reduced them and founded the Garhwal kingdom; his line ruled Garhwal and Tehri uninterruptedly until 1803, when the Gurkhas drove the chief into the plains; twelve years of Gurkha rule; after the war of 1814–1815 Garhwal and Kumaon became British districts and the Tehri principality was restored to a son of the former chief; Garhwal district 5629 sq. m., Tehri 4180 sq. m. Kumaon — an old Rajput principality, extinct at the beginning of the 19th century, annexed after the Gurkha war of 1815; the division 13,725 sq. m. Almora — captured by the Gurkhas in 1790; the British victory of April 1815. Kangra — the Katoch rajas\' stronghold (Nagarkot); Mahmud took the fort in 1009, Feroz Shah plundered it in 1360; Kangra proper 2725 sq. m. Jammu — once the seat of a Rajput dynasty whose dominions reached the plains (Sialkot); conquered by the Sikhs; Gulab Singh\'s nucleus; Jammu province 5,223 sq. m. Kashmir — Gulab Singh raised by Ranjit Singh, given the principality of Jammu; conquered Ladakh ("till then subject to Lhasa") and annexed Skardo, "under independent Mahommedan rulers"; the Treaty of Amritsar (1846). Chamba — founded in the 6th century, "always practically maintained its independence". Kulu — an ancient Rajput principality conquered by Ranjit Singh about 1812. Mandi — town founded 1527.')
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
NEWPL = [('place.champawat', 'Champawat', '金帕沃特', 'Champawat', '金帕沃特', 'IND', '29.33', '80.1', 'Q861153',
          'First seat of the Chand kings of Kumaon (Kali Kumaon), until 1563', '库马盎钱德诸王之首个驻地（卡利库马盎），至1563年'),
         ('place.almora', 'Almora (Alamnagar)', '阿尔莫拉', 'Almora', '阿尔莫拉', 'IND', '29.5971', '79.6591', 'Q588817',
          'Seat of the Chand kings from Kalyan Chand (1563) until the Gorkha conquest (1790)', '自卡利安·钱德（1563年）至廓尔喀征服（1790年）钱德诸王之驻地'),
         ('place.srinagar_garhwal', 'Srinagar (Garhwal)', '斯利那加（加瓦尔）', 'Srinagar, Pauri Garhwal district', '斯利那加（保里加瓦尔县）', 'IND', '30.22', '78.78', 'Q2548709',
          'Seat of the Panwar rajas of Garhwal from Mahipat Shah (1622) until the Gorkha conquest (1804)', '自马希帕特·沙阿（1622年）至廓尔喀征服（1804年）加瓦尔潘瓦尔诸罗阇之驻地'),
         ('place.jammu', 'Jammu', '查谟', 'Jammu', '查谟', 'IND', '32.73', '74.87', 'Q255455',
          'Seat of the Deva rajas of Jammu (Purani Mandi, then Mubarak Mandi from 1710)', '查谟德瓦诸罗阇之驻地（旧曼迪，1710年起穆巴拉克曼迪）'),
         ('place.leh', 'Leh', '列城', 'Leh', '列城', 'IND', '34.15287', '77.57726', 'Q230818',
          'Seat of the Namgyal kings of Ladakh (the Leh Palace of Sengge Namgyal)', '拉达克南嘉诸王之驻地（僧格南嘉之列城宫）'),
         ('place.shey', 'Shey', '谢伊', 'Shey', '谢伊', 'IND', '34.07318', '77.63929', 'Q427918',
          'Old royal seat of Maryul and Ladakh, before the move to the Leh Palace under Sengge Namgyal', '玛域与拉达克之旧王都，僧格南嘉迁列城宫以前'),
         ('place.skardu', 'Skardu (Skardo)', '斯卡杜', 'Skardu', '斯卡杜', 'PAK', '35.29028', '75.64444', 'Q976955',
          'Seat of the Maqpon kings of Baltistan (Kharpocho fort)', '巴尔蒂斯坦马克蓬诸王之驻地（卡尔波乔堡）')]
for pid_, en, zh, men, mzh, ctry, lat, lon, qid, nen, nzh in NEWPL:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=ctry, source=W, note_en=nen, note_zh=nzh, lat=lat, lon=lon, wikidata=qid)
d.add_term('places', id='place.devalgarh', en='Devalgarh', zh='德瓦尔加尔', modern_en='Devalgarh, Pauri Garhwal district', modern_zh='德瓦尔加尔（保里加瓦尔县）', country='IND', source=W,
           note_en='First capital of the united Garhwal kingdom under Ajay Pal (hand point, approximate; no Wikipedia article)', note_zh='阿杰伊·帕尔统一之加瓦尔王国首都（手定坐标，约略；无维基百科条目）', lat='30.28', lon='78.77')
d.add_term('places', id='place.sujanpur_tira', en='Sujanpur Tira', zh='苏詹布尔蒂拉', modern_en='Sujanpur Tira, Hamirpur district', modern_zh='苏詹布尔蒂拉（哈米尔布尔县）', country='IND', source=W,
           note_en='Fort and palace built by Ghamand Chand of Kangra on the Beas, the Katoch seat before the recovery of Kangra Fort (1786) (hand point, approximate)', note_zh='康格拉之加曼德·钱德于比亚斯河畔所建之堡与宫，收复康格拉堡（1786年）前卡托奇之驻地（手定坐标，约略）', lat='31.83', lon='76.5')
d.set_term('places', 'place.baijnath', source=W, reason='coordinates and QID from the enwiki API ("Baijnath, Uttarakhand")', lat='29.92', lon='79.62', wikidata='Q2565071',
           note_en='Kartikeyapura, the Katyuri capital in the Katyur valley', note_zh='迦底乌里于迦底乌尔谷地之都城迦絺吉夜补罗')
for lid, en, zh, iso, glot in [('lang.kumaoni', 'Kumaoni', '库马盎语', 'kfy', 'kuma1273'), ('lang.garhwali', 'Garhwali', '加瓦尔语', 'gbm', 'garh1243'),
                               ('lang.dogri', 'Dogri', '多格拉语', 'dgo', ''), ('lang.kangri', 'Kangri', '康格拉语', 'xnr', ''),
                               ('lang.ladakhi', 'Ladakhi', '拉达克语', 'lbj', ''), ('lang.balti', 'Balti', '巴尔蒂语', 'bft', '')]:
    par = 'lang.sino_tibetan' if lid in ('lang.ladakhi', 'lang.balti') else 'lang.indo_aryan'
    d.add_term('languages', id=lid, en=en, zh=zh, parent=par, level='language', iso639_3=iso, glottocode=glot, source=W)
for eid, en, zh, par, nen, nzh in [
        ('eth.kumaoni', 'Kumaoni', '库马盎人', 'eth.indo_aryan', 'The people of Kumaon (Central Pahari)', '库马盎之民（中帕哈里）'),
        ('eth.garhwali', 'Garhwali', '加瓦尔人', 'eth.indo_aryan', 'The people of Garhwal (Central Pahari)', '加瓦尔之民（中帕哈里）'),
        ('eth.kangri', 'Kangri', '康格拉人', 'eth.indo_aryan', 'The people of the Kangra valley (Western Pahari); the Katoch Rajput house', '康格拉河谷之民（西帕哈里）；卡托奇拉杰普特家族'),
        ('eth.dogra', 'Dogra', '多格拉人', 'eth.indo_aryan', 'The people of the Jammu hills (Duggar); the Jamwal Rajput house', '查谟山地之民（杜加尔）；贾姆瓦尔拉杰普特家族'),
        ('eth.ladakhi', 'Ladakhi', '拉达克人', 'eth.sino_tibetan_peoples', 'The Tibetan-speaking people of Ladakh', '拉达克之藏语民'),
        ('eth.balti', 'Balti', '巴尔蒂人', 'eth.sino_tibetan_peoples', 'The Tibetan-speaking (Muslim) people of Baltistan', '巴尔蒂斯坦之藏语（穆斯林）民')]:
    d.add_term('ethnic_groups', id=eid, en=en, zh=zh, parent=par, level='people', note_en=nen, note_zh=nzh, source=W)

# ------------------------------------------------------------------ 1. names and polity fields of the legacy polities
d.set_polity(KAT, enwiki='Katyuri dynasty', wikidata='Q1754099', founder_en='Basantana Dev', founder_zh='婆娑陀那提婆', source=W)
d.add_name(KAT, 'alternative', 'Katyuri kingdom', '迦底乌里王国', source=W, note_en='"The Katyuri kingdom, also known as the Katyuri dynasty" (enwiki)', note_zh='“迦底乌里王国，亦称迦底乌里王朝”（英文维基）')
if A3:
    d.set_polity(LAD, qualifier_en='', qualifier_zh='', enwiki='Namgyal dynasty of Ladakh', wikidata='Q2709041', source=W)
    d.add_name(LAD, 'historiographic', 'Namgyal dynasty', '南嘉王朝', source=W, note_en='The ruling house; the qualifier of the label before S171', note_zh='统治家族；S171以前标签之限定语')
    d.add_name(LAD, 'alternative', 'Maryul', '玛域', start=1460, end=1631, source=W, note_en='Mar-yul, the older name of the country, used by Mirza Haidar and by Azevedo (1631)', note_zh='玛域，旧国名，米尔扎·海达尔与阿泽维多（1631年）所用')
else:
    d.set_polity(LAD, qualifier_en='', qualifier_zh='', enwiki='Kingdom of Maryul', wikidata='Q6794098', founder_en='Lhachen Palgyigon', founder_zh='拉钦·贝吉衮', source=W)
    d.add_name(LAD, 'historiographic', 'Namgyal dynasty', '南嘉王朝', start=1460, end=LAD_E, source=W, note_en='The second dynasty (1460–1842); the qualifier of the label before S171', note_zh='第二王朝（1460—1842年）；S171以前标签之限定语')
    d.add_name(LAD, 'official', 'Maryul', '玛域', start=930, end=1631, source=W, note_en='Mar-yul of mNga\'-ris, the name of the kingdom until the 16th–17th century; "Ladakh" (La-dwags) later', note_zh='阿里之玛域，至16—17世纪之国名；其后称拉达克')

# ------------------------------------------------------------------ 2. spans of the legacy polities
def snote(pid, no, src, en, zh, cert='probable', sp=None, ep=None, **kw):
    if sp is not None:
        kw['start_precision'] = sp
    if ep is not None:
        kw['end_precision'] = ep
    d.set_span(pid, no, certainty=cert, source=src, note_en=(TAG[0] + en).strip(), note_zh=(TAG[1] + zh).strip(), **kw)
KT_ = TIER('A', 'the Pandukeshwar copper plates of Lalitasura and Padmata and the Bageshwar stone inscription, which name the three Katyuri lines with the imperial titles.', '潘杜凯什瓦尔之罗利多修罗与钵陀摩多铜版及巴格什瓦尔石刻，载迦底乌里三支并其帝号。')
d.set_span(KAT, 1, start=850, start_precision='circa', end_precision='circa', source=W, drop_phases=True)
snote(KAT, 1, W,
      'the kingdom of the Katyuri kings of Kumaon and Garhwal (Kurmanchal), counted from c. 850, the first king of the inscribed lines, Basantana Dev (enwiki list 850–870; the Bageshwar inscription), through the kings of the Nimbara line, who held the title Parama-bhattaraka Maharajadhiraja Parameshvara (Lalitasura, Pandukeshwar plates), with their capital at Kartikeyapura (Baijnath) after Joshimath, the temples of Jageshwar, Baijnath and Katarmal, and the line of Salonaditya, to the civil war among the sons of Bir Dev and the division of the kingdom among the branches of the house (Askot, Doti, Baramandal, Pali, Katyur and Sui), c. 1065. Traditional (nominal) start: 700 (Vasu Dev, possibly legendary in the enwiki list). ' + KT_[0],
      '库马盎与加瓦尔（库尔曼查尔）迦底乌里诸王之王国，自约850年起计：铭文所载诸支之首王婆娑陀那提婆（英文维基列表850—870年；巴格什瓦尔铭文）；经尼婆罗一支诸王，号“至尊大王众王之王最胜自在”（罗利多修罗，潘杜凯什瓦尔铜版），自乔希马特迁都迦絺吉夜补罗（拜杰纳特），营建贾格什瓦尔、拜杰纳特与卡塔尔马尔诸神庙，及萨罗那阿迭多一支，至毗罗提婆诸子内战、王国分于家族诸支（阿斯科特、多蒂、巴拉曼达尔、帕利、迦底乌尔与苏伊），约1065年止。传统（名义）起始：700年（婆苏提婆，英文维基列表称或属传说）。' + KT_[1],
      cert='disputed')
LT = TIER('A', 'the Ladakh Chronicles (La dvags rgyal rabs), the Tibetan and Mughal records of the wars of 1679–1684 and the Treaty of Tingmosgang, and Moorcroft\'s account (1820–1822).', '《拉达克王统记》，1679—1684年战争与《丁莫冈条约》之藏文与莫卧儿记录，及穆尔克罗夫特之记述（1820—1822年）。')
LAD_END_EN = ('to Zorawar Singh\'s second campaign (1836), when the Dogra general deposed Tsepal Namgyal to an estate and made the Ladakhi general Ngorub Stanzin king (an outsider chosen by a foreign power: V1); the Gyalpo was restored as a tributary (1838–1839) and his grandson Kunga Namgyal II deposed after the Dogra–Tibetan war. Nominal end: 1842 (the last Gyalpo deposed; the Namgyal house kept the jagir of Stok).'
              if A4 else 'to the Dogra invasion of Zorawar Singh, general of Gulab Singh of Jammu under the Sikh Empire (1834), after which the Gyalpo paid an indemnity and tribute (1835) and was deposed (1836). Nominal end: 1842 (the last Gyalpo deposed; the Namgyal house kept the jagir of Stok).')
LAD_END_ZH = ('至佐拉瓦尔·辛格第二次征伐（1836年）止：多格拉将军废次巴南嘉为采邑主，立拉达克将领恩古鲁·斯坦津为王（外国势力所选之外人：V1）；嘉波作为纳贡者复位（1838—1839年），其孙衮噶南嘉二世于多格拉—西藏战争后被废。名义终止：1842年（末代嘉波被废；南嘉家族保有斯托克采邑）。'
              if A4 else '至锡克帝国下查谟古拉布·辛格之将佐拉瓦尔·辛格之多格拉入侵（1834年）止，其后嘉波缴纳赔款与年贡（1835年）并被废（1836年）。名义终止：1842年（末代嘉波被废；南嘉家族保有斯托克采邑）。')
if A3:
    d.set_span(LAD, 1, end=LAD_E, start_precision='circa', end_precision='exact', source=W)
    snote(LAD, 1, W + ';' + EBW,
          'the Buddhist kingdom of the Namgyal Gyalpos, counted from 1460, when Lhachen Bhagan, a king of Basgo (Lower Ladakh), allied with the people of Leh and Shey, dethroned the king of Upper Ladakh, Lodro Chokden, and reunited the country divided between the Leh and Basgo kings (the first dynasty of Maryul, c. 930–1460, is recorded separately: S171 D3 a), through Tashi Namgyal\'s fort on the Namgyal peak (1555–1575), the Balti invasion and Jamyang Namgyal\'s captivity (c. 1594), Sengge Namgyal\'s conquests of Guge, Zanskar and Spiti and the Leh Palace (1616–1642), the Tibet–Ladakh–Mughal war and the Treaty of Tingmosgang (1684: tribute missions to Lhasa and a nominal allegiance to the Mughals, with Ladakh\'s own wars and Lhasa diplomacy kept; R2 a reading), and the 18th-century kings, ' + LAD_END_EN + ' ' + LT[0],
          '南嘉嘉波之佛教王国，自1460年起计：下拉达克巴斯戈之王拉钦·巴甘联合列城与谢伊之民，废上拉达克王洛卓却丹，重新统一列城与巴斯戈二王分治之国（玛域第一王朝约930—1460年另行记录：S171 D3 a）；经扎西南嘉于南嘉峰筑堡（1555—1575年），巴尔蒂入侵与降央南嘉被俘（约1594年），僧格南嘉征服古格、赞斯卡与斯皮提并建列城宫（1616—1642年），西藏—拉达克—莫卧儿战争与《丁莫冈条约》（1684年：遣使拉萨纳贡并名义上奉莫卧儿，拉达克仍自主征战并与拉萨交往；按R2 a理解），及18世纪诸王，' + LAD_END_ZH + LT[1],
          cert='probable', sp='exact', ep='exact')
else:
    d.set_span(LAD, 1, start=930, end=LAD_E, start_precision='circa', end_precision='exact', source=W)
    snote(LAD, 1, W + ';' + EBW,
          'the western Tibetan kingdom of Maryul and Ladakh, counted from c. 930, when Lhachen Palgyigon, eldest son of Kyide Nyimagon, received and conquered Maryul at the division of his father\'s kingdom, through Lhachen Utpala\'s overlordship of Guge (c. 1100), the Kashmiri invasions of the 15th century and the division between the kings of Leh and Basgo, the reunification by Lhachen Bhagan of the Basgo branch (1460; a junior line of the same house, Petech: not a new house under the title rule v1.10), Sengge Namgyal\'s conquests and the Leh Palace (1616–1642), the Tibet–Ladakh–Mughal war and the Treaty of Tingmosgang (1684; R2 a reading), ' + LAD_END_EN + ' ' + LT[0],
          '玛域与拉达克之西藏西部王国，自约930年起计：吉德尼玛衮长子拉钦·贝吉衮于其父分国时得并征服玛域；经拉钦·乌巴拉统辖古格（约1100年），15世纪克什米尔入侵与列城、巴斯戈二王分治，巴斯戈支系拉钦·巴甘重新统一（1460年；同一家族之幼支，伯戴克：依称号规则v1.10非新家族），僧格南嘉之征服与列城宫（1616—1642年），西藏—拉达克—莫卧儿战争与《丁莫冈条约》（1684年；按R2 a理解），' + LAD_END_ZH + LT[1],
          cert='disputed', sp='circa', ep='exact')

# ------------------------------------------------------------------ 3. adds
ADDS = {}
def ADD(key, en, zh, cc, src, wiki, qid, founder, spans, phases, tier='A', reason='added'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'enwiki': wiki, 'wikidata': qid, 'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=spans, phases=phases, ratings={}, source=src, reason_en='S3-G04-B15b (S171): ' + reason)
    ADDS[key] = pid
    return pid
def SP(s, e, src, en, zh, cert='probable', sp='', ep='', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': ((TAG[0] if tag else '') + en).strip(), 'note_zh': ((TAG[1] if tag else '') + zh).strip()}
# --- Kumaon (C138)
CT = TIER('A', 'the Baleshwar temple inscription of Krachalla (1223) naming Chand feudatories, the Chand copper plates (katardar grants) and the Akbarnama on Rudra Chand.', '克拉恰拉之巴莱什瓦尔神庙铭文（1223年）载钱德家族封臣，钱德铜版（带匕首印之赐令），及《阿克巴本纪》记鲁德拉·钱德。')
KUM_START_EN = ('counted from c. 1374, the accession of Garur Gyan Chand, the first Chand king who made war on his own account (he won the Bhabar and the Terai and fought the governor of Sambhal), as the Khasa Malla kingdom (P00479), under which the Chands of Champawat had been feudatories (the Baleshwar inscription of 1223), broke up (S171 D1 a), through Bharati Chand\'s war with Doti (c. 1437–1450), '
                if A1 else 'counted from c. 1437, the accession of Bharati Chand, whose war of about twelve years with the Raikas of Doti ended their dominance over Kali Kumaon and opened the unification (S171 D1 b), ')
KUM_START_ZH = ('自约1374年加鲁尔·吉安·钱德即位起计：钱德家族原为卡萨马拉王国（P00479）之封臣（1223年巴莱什瓦尔铭文），卡萨瓦解之际，吉安·钱德为首位自主征战之钱德王（取巴巴尔与特莱，并与桑巴尔总督交战）（S171 D1 a）；经巴拉蒂·钱德与多蒂之战（约1437—1450年），'
                if A1 else '自约1437年巴拉蒂·钱德即位起计：其与多蒂赖卡约十二年之战终结赖卡对卡利库马盎之支配并开启统一（S171 D1 b）；')
KUM = ADD('KUM', 'Kingdom of Kumaon', '库马盎王国', 'IND;NPL', W + ';' + EBW, 'Chand dynasty', 'Q2082737', (('Garur Gyan Chand', '加鲁尔·吉安·钱德') if A1 else ('Bharati Chand', '巴拉蒂·钱德')),
          [SP(KUM_S, 1779, W + ';' + EBW,
              'the kingdom of the Chand rajas of Kumaon (Kurmanchal), ' + KUM_START_EN + 'the unification of the Kumaon garhs under Ratna Chand and Kirti Chand (Sor, Barahmandal, Pali and Faldakot, to 1503; R3 a, F3), the move to Almora (1563), Rudra Chand\'s visit to Akbar at Lahore (1587: tribute and the sarkar of Kumaon in the Ain-i-Akbari, without Mughal choice of the ruler or service in Mughal wars, so no R2 a dependency gap), Baz Bahadur Chand\'s conquest of the Dun (1655) and of Taklakot (1670), the wars with Garhwal (Srinagar taken c. 1709) and the Rohilla invasions (1743–1744), to the conquest of Kumaon by Lalit Shah of Garhwal (1779). ' + CT[0] + ' Nominal start: c. 1020 (Som Chand at Champawat, after Krishna Pal Singh; 700 in the vamshavalis).',
              '库马盎（库尔曼查尔）钱德诸罗阇之王国，' + KUM_START_ZH + '拉特纳·钱德与基尔蒂·钱德统一库马盎诸堡（索尔、巴拉曼达尔、帕利与法尔达科特，至1503年；R3 a，F3），迁都阿尔莫拉（1563年），鲁德拉·钱德赴拉合尔觐见阿克巴（1587年：纳贡，《阿克巴则例》载库马盎萨卡尔，莫卧儿既不择立君主，亦不令其从征，故无R2 a依附中断），巴兹·巴哈杜尔·钱德取杜恩（1655年）与塔克拉科特（1670年），与加瓦尔之战（约1709年取斯利那加）及罗希拉入侵（1743—1744年），至加瓦尔之拉利特·沙阿征服库马盎（1779年）止。' + CT[1] + '名义起始：约1020年（金帕沃特之索姆·钱德，据克里希纳·帕尔·辛格；世系作700年）。',
              cert='disputed', sp='circa', ep='exact'),
           SP(1786, 1790, W + ';' + EBW,
              'After a gap (1779–1786: Lalit Shah of Garhwal took Kumaon and set his son Pradyumna Shah on its throne as Pradyumna Chand, an outsider chosen by a foreign power, V1), Mohan Chand overthrew Pradyumna and became raja a second time (1786), followed by Shiv Chand and Mahendra Chand amid the strife of the Joshi ministers, to the Gorkha conquest of Almora (1790; EB 1911), after which Mahendra Chand fled to the Bhabar. ' + CT[0],
              '经中断（1779—1786年：加瓦尔之拉利特·沙阿取库马盎，立其子普拉迪乌姆纳·沙阿为王，号普拉迪乌姆纳·钱德，乃外国势力所选之外人，V1）后，莫汉·钱德推翻普拉迪乌姆纳，第二次为罗阇（1786年），继以希夫·钱德与马亨德拉·钱德，处乔希诸大臣争斗之中，至廓尔喀攻取阿尔莫拉（1790年；《大英百科全书》1911年版）止，其后马亨德拉·钱德逃往巴巴尔。' + CT[1],
              cert='probable', sp='exact', ep='exact', tag=False)],
          ([P(1374, 1450, 'Garur Gyan Chand to Bharati Chand', '加鲁尔·吉安·钱德至巴拉蒂·钱德', 'From the accession of Garur Gyan Chand (c. 1374): the Bhabar and the Terai won and lost to Sambhal, Udyan Chand\'s Baleshwar temple and Bharati Chand\'s war with Doti, until the accession of Ratna Chand (1450).',
              '自加鲁尔·吉安·钱德即位（约1374年）起：取巴巴尔与特莱而复失于桑巴尔，乌迪安·钱德建巴莱什瓦尔神庙及巴拉蒂·钱德与多蒂之战，至拉特纳·钱德即位（1450年）止。'),
            P(1450, 1563, 'Unification of Kumaon', '库马盎之统一', 'From the accession of Ratna Chand (1450): the defeat of the Bams of Sor and of Doti, Kirti Chand\'s conquest of Barahmandal, Pali and Faldakot, and the Khas rising in Barahmandal, until the move to Almora (1563).',
              '自拉特纳·钱德即位（1450年）起：击败索尔之巴姆氏与多蒂，基尔蒂·钱德征服巴拉曼达尔、帕利与法尔达科特，及巴拉曼达尔之卡萨起事，至迁都阿尔莫拉（1563年）止。')]
           if A1 else
           [P(1437, 1563, 'Bharati Chand to the unification', '巴拉蒂·钱德至统一', 'From the accession of Bharati Chand (c. 1437): the war with Doti, Ratna Chand\'s defeat of the Bams of Sor, Kirti Chand\'s conquest of Barahmandal, Pali and Faldakot, until the move to Almora (1563).',
              '自巴拉蒂·钱德即位（约1437年）起：与多蒂之战，拉特纳·钱德击败索尔之巴姆氏，基尔蒂·钱德征服巴拉曼达尔、帕利与法尔达科特，至迁都阿尔莫拉（1563年）止。')]) + [
           P(1563, 1638, 'Almora and the Mughal court', '阿尔莫拉与莫卧儿宫廷', 'From the move to Almora (1563): Rudra Chand\'s Terai, Sira (1581) and visit to Akbar (1587), Lakshmi Chand\'s wars with Garhwal, until the accession of Baz Bahadur Chand (1638).',
             '自迁都阿尔莫拉（1563年）起：鲁德拉·钱德之特莱、取锡拉（1581年）与觐见阿克巴（1587年），拉克希米·钱德与加瓦尔之战，至巴兹·巴哈杜尔·钱德即位（1638年）止。'),
           P(1638, 1698, 'Baz Bahadur Chand and Udyot Chand', '巴兹·巴哈杜尔·钱德与乌迪奥特·钱德', 'From the accession of Baz Bahadur Chand (1638): the Dun taken from Garhwal with Shah Jahan (1655), the capture of Taklakot (1670), the poll tax for Delhi (1672) and Udyot Chand\'s victories over Garhwal and Doti, until the accession of Gyan Chand (1698).',
             '自巴兹·巴哈杜尔·钱德即位（1638年）起：联合沙贾汗自加瓦尔取杜恩（1655年），攻取塔克拉科特（1670年），为德里征人头税（1672年）及乌迪奥特·钱德胜加瓦尔与多蒂，至吉安·钱德即位（1698年）止。'),
           P(1698, 1744, 'Wars with Garhwal and the Rohillas', '与加瓦尔及罗希拉之战', 'From the accession of Gyan Chand (1698): the capture of Srinagar from Garhwal (c. 1709), Devi Chand\'s wars in Rohilkhand, until the Rohilla occupation of Almora and its ransom (1743–1744).',
             '自吉安·钱德即位（1698年）起：自加瓦尔取斯利那加（约1709年），德维·钱德于罗希尔坎德之战，至罗希拉占领阿尔莫拉并受赎（1743—1744年）止。'),
           P(1744, 1779, 'Deep Chand and the Joshi ministers', '迪普·钱德与乔希诸大臣', 'From the Rohilla withdrawal (1744): Deep Chand\'s troops at Panipat (1761), the loss of the plains and the power of the Joshi ministers, until Lalit Shah of Garhwal took Kumaon (1779).',
             '自罗希拉撤出（1744年）起：迪普·钱德之军参与帕尼帕特之战（1761年），失平原诸地及乔希诸大臣之专权，至加瓦尔之拉利特·沙阿取库马盎（1779年）止。'),
           P(1786, 1790, 'Mohan Chand restored', '莫汉·钱德复位', 'Short phase: the span after the Garhwal gap. From Mohan Chand\'s second accession (1786): Shiv Chand and Mahendra Chand, until the Gorkha conquest (1790).',
             '短阶段：加瓦尔中断后之时段。自莫汉·钱德第二次即位（1786年）起：希夫·钱德与马亨德拉·钱德，至廓尔喀征服（1790年）止。')],
          reason='added (S151 C138)')
# --- Garhwal (C137)
GT = TIER('A', 'the Garhwal copper plates and temple inscriptions of the Shah rajas, the Mughal chronicles of the invasions of 1640 and 1655, Mola Ram\'s Garhrajvansh ka Itihas and the Bichitra Natak on Bhangani (1688).', '沙阿诸罗阇之加瓦尔铜版与神庙铭文，莫卧儿编年记1640年与1655年之入侵，莫拉·拉姆《加瓦尔王统史》及《奇异剧》记班加尼之战（1688年）。')
GAR_START_EN = ('counted from c. 1358, when Ajay Pal, the 37th raja of the Panwar list, brought the 52 garhs of Garhwal under his rule with his capital at Devalgarh (enwiki; EB 1911: "nearly 500 years ago"; S171 D2 a), '
                if A2 else 'counted from c. 1500, Ajay Pal\'s unification of the 52 garhs, placed after Kirti Chand of Kumaon (1488–1503), who fought him (the enwiki Chand list; S171 D2 b), ')
GAR_START_ZH = ('自约1358年起计：潘瓦尔世系第37位罗阇阿杰伊·帕尔将加瓦尔52堡置于其统治下，都德瓦尔加尔（英文维基；《大英百科全书》1911年版：“近五百年前”；S171 D2 a）；'
                if A2 else '自约1500年阿杰伊·帕尔统一52堡起计，其时在曾与之交战之库马盎基尔蒂·钱德（1488—1503年）以后（英文维基钱德列表；S171 D2 b）；')
GAR = ADD('GAR', 'Kingdom of Garhwal', '加瓦尔王国', 'IND', W + ';' + EBW, 'Garhwal kingdom', 'Q1381495', ('Ajay Pal', '阿杰伊·帕尔'),
          [SP(GAR_S, 1804, W + ';' + EBW,
              'the kingdom of the Panwar (Parmar) rajas of Garhwal, ' + GAR_START_EN + 'through the Shah title (Balbhadra Shah, r. 1575–1591), the move to Srinagar under Mahipat Shah (1622), the regency of Rani Karnavati and the defeat of Najabat Khan\'s Mughal army (1640), the loss of the Dun to Kumaon and the Mughals (1655), Fateh Shah\'s wars (Bhangani, 1688) and his raids into western Tibet, the Kumaon capture of Srinagar (c. 1709), Pradip Shah\'s recovery of the Dun from the Rohillas (1770), Lalit Shah\'s conquest of Kumaon (1779) and Pradyumna Shah, to the Gorkha conquest and his death at Khurbura near Dehradun (14 May 1804; EB 1911: the Gurkhas drove the chief into the plains in 1803). Garhwal and Kumaon "united many garhs" (R3 a, F3). Nominal end: 1949 (Tehri Garhwal, the half of the kingdom restored to Sudarshan Shah by the British in 1815, acceded to India). ' + GT[0],
              '加瓦尔潘瓦尔（帕尔马尔）诸罗阇之王国，' + GAR_START_ZH + '经沙阿称号（巴尔巴德拉·沙阿，1575—1591年在位），马希帕特·沙阿迁都斯利那加（1622年），卡尔纳瓦蒂王后摄政并击败纳贾巴特汗之莫卧儿军（1640年），杜恩失于库马盎与莫卧儿（1655年），法特赫·沙阿之战（班加尼，1688年）及其袭掠西藏西部，库马盎攻取斯利那加（约1709年），普拉迪普·沙阿自罗希拉收复杜恩（1770年），拉利特·沙阿征服库马盎（1779年）及普拉迪乌姆纳·沙阿，至廓尔喀征服并其战死于德拉敦附近之库尔布拉（1804年5月14日；《大英百科全书》1911年版：1803年廓尔喀将其逐入平原）止。加瓦尔与库马盎“统一诸堡”（R3 a，F3）。名义终止：1949年（1815年英国归还苏达山·沙阿之半个王国——德赫里加瓦尔并入印度）。' + GT[1],
              cert='disputed', sp='circa', ep='exact')],
          [P(GAR_S, 1622, 'Rajas of Devalgarh', '德瓦尔加尔诸罗阇', ('Long phase: the rajas before Mahipat Shah are known mainly from the genealogies, without a datable turning point. ' if A2 else '') + 'From Ajay Pal\'s unification of the garhs (c. ' + str(GAR_S) + '): the rajas at Devalgarh, the Shah title (Balbhadra Shah, 1575–1591) and the Kumaon attacks of Rudra Chand and Lakshmi Chand, until Mahipat Shah\'s move to Srinagar (1622).',
             ('长阶段：马希帕特·沙阿以前诸罗阇主要见于世系，无可定年之转折。' if A2 else '') + '自阿杰伊·帕尔统一诸堡（约' + str(GAR_S) + '年）起：德瓦尔加尔诸罗阇，沙阿称号（巴尔巴德拉·沙阿，1575—1591年）及鲁德拉·钱德与拉克希米·钱德之库马盎攻势，至马希帕特·沙阿迁都斯利那加（1622年）止。'),
           P(1622, 1655, 'Srinagar and Rani Karnavati', '斯利那加与卡尔纳瓦蒂王后', 'From the move to Srinagar (1622): Mahipat Shah\'s death (1631), Rani Karnavati\'s regency for the child Prithvi Shah and the defeat of Najabat Khan (1640), until the loss of the Dun to Kumaon and the Mughals (1655).',
             '自迁都斯利那加（1622年）起：马希帕特·沙阿卒（1631年），卡尔纳瓦蒂王后为幼主普里特维·沙阿摄政并击败纳贾巴特汗（1640年），至杜恩失于库马盎与莫卧儿（1655年）止。'),
           P(1655, 1709, 'From the loss of the Dun to Fateh Shah', '自失杜恩至法特赫·沙阿', 'From the loss of the Dun (1655): Prithvi Shah and Medini Shah, Fateh Shah (1684–1716), Bhangani (1688), the raids into western Tibet and Ram Rai at Dehradun, until the Kumaon capture of Srinagar (1709).',
             '自失杜恩（1655年）起：普里特维·沙阿与梅迪尼·沙阿，法特赫·沙阿（1684—1716年），班加尼之战（1688年），袭掠西藏西部与拉姆·拉伊居德拉敦，至库马盎攻取斯利那加（1709年）止。'),
           P(1709, 1779, 'Pradip Shah and Lalit Shah', '普拉迪普·沙阿与拉利特·沙阿', 'From the Kumaon capture of Srinagar (1709): its recovery, Pradip Shah (1717–1772), the Rohilla capture of the Dun (1757) and its recovery (1770), Lalit Shah, until his conquest of Kumaon (1779).',
             '自库马盎攻取斯利那加（1709年）起：收复之，普拉迪普·沙阿（1717—1772年），罗希拉取杜恩（1757年）及收复（1770年），拉利特·沙阿，至其征服库马盎（1779年）止。'),
           P(1779, 1804, 'Garhwal and Kumaon to the Gorkha conquest', '加瓦尔与库马盎至廓尔喀征服', 'From the conquest of Kumaon (1779): Pradyumna Shah on the Kumaon throne (to 1786) and then on Garhwal\'s, the Gorkha conquest of Kumaon (1790), until the Gorkha conquest of Garhwal (1804).',
             '自征服库马盎（1779年）起：普拉迪乌姆纳·沙阿登库马盎王位（至1786年），继登加瓦尔王位，廓尔喀征服库马盎（1790年），至廓尔喀征服加瓦尔（1804年）止。')],
          reason='added (S151 C137)')
# --- Kangra (C135)
KGT = TIER('A', 'the Katoch grants and the Persian chronicles of the Sikh and Afghan courts; Forster (1783), Moorcroft (1820) and the Kangra paintings of Sansar Chand\'s court.', '卡托奇赐令及锡克与阿富汗宫廷之波斯文编年；福斯特（1783年）、穆尔克罗夫特（1820年）及桑萨尔·钱德宫廷之康格拉画。')
KAN = ADD('KAN', 'Kingdom of Kangra', '康格拉王国', 'IND', W + ';' + EBW, 'Kangra State', 'Q3192661', ('Ghamand Chand', '加曼德·钱德'),
          [SP(1751, 1809, W + ';' + EBW,
              'the kingdom of the Katoch rajas of Kangra, counted from 1751, the accession of Ghamand Chand, who as the Mughal power in the hills failed recovered most of the Katoch lands lost to the Mughals since Jahangir\'s capture of Kangra Fort (1620) and built the fort of Sujanpur Tira (enwiki "Katoch"; he also held the governorship of the Jullundur Doab for Ahmad Shah Durrani from 1758, an office outside his kingdom), through Sansar Chand\'s recovery of Kangra Fort by treaty with Jai Singh Kanhaiya (1786) and his supremacy over the hill states (Guler 1786, Mandi 1792, Chamba at Rehlu 1794; R3 a, F3: the S151 screening read this as the hegemony route; the earlier Katoch kingdom is recorded separately, S171), to the Gorkha and hill-state invasion (1806), the siege of Kangra Fort and the Treaty of Jawalamukhi (1809), by which Sansar Chand gave the fort to Ranjit Singh and held his remaining lands as a Sikh vassal (V3). ' + KGT[0],
              '康格拉卡托奇诸罗阇之王国，自1751年加曼德·钱德即位起计：值莫卧儿在山地之势衰，其收复自贾汉吉尔攻取康格拉堡（1620年）以来失于莫卧儿之卡托奇大部领地，并筑苏詹布尔蒂拉堡（英文维基“卡托奇”；1758年起又为艾哈迈德·沙·杜兰尼任贾朗达尔河间地总督，乃其王国以外之职）；经桑萨尔·钱德与贾伊·辛格·坎海亚立约收复康格拉堡（1786年）并凌驾诸山邦（1786年古勒尔，1792年曼迪，1794年于雷赫卢胜昌巴；R3 a，F3：S151甄别视此为霸权途径；此前之卡托奇王国另行记录，S171），至廓尔喀与诸山邦入侵（1806年），康格拉堡被围及《贾瓦拉穆基条约》（1809年）止，据此桑萨尔·钱德以康格拉堡予兰吉特·辛格，以锡克藩属身份保有余地（V3）。' + KGT[1],
              cert='probable', sp='exact', ep='exact')],
          [P(1751, 1775, 'Ghamand Chand\'s recovery', '加曼德·钱德之收复', 'From the accession of Ghamand Chand (1751): the Katoch lands recovered from the Mughals, the fort of Sujanpur Tira and the Durrani governorship of the Jullundur Doab (1758), until the accession of Sansar Chand (1775).',
             '自加曼德·钱德即位（1751年）起：自莫卧儿收复卡托奇领地，筑苏詹布尔蒂拉堡及任杜兰尼之贾朗达尔河间地总督（1758年），至桑萨尔·钱德即位（1775年）止。'),
           P(1775, 1786, 'Sansar Chand and the Sikh misls', '桑萨尔·钱德与锡克诸米斯尔', 'From the accession of Sansar Chand (1775): the siege of Kangra Fort with the Kanhaiya misl and its capture by Jai Singh Kanhaiya (1783), until Sansar Chand obtained the fort (1786).',
             '自桑萨尔·钱德即位（1775年）起：与坎海亚米斯尔围康格拉堡及贾伊·辛格·坎海亚取之（1783年），至桑萨尔·钱德得堡（1786年）止。'),
           P(1786, 1806, 'Supremacy over the hill states', '凌驾诸山邦', 'From the recovery of Kangra Fort (1786): Guler, Mandi and Chamba subdued, the court of Nadaun and Sujanpur and the Kangra school of painting, until the Gorkha and hill-state invasion (1806).',
             '自收复康格拉堡（1786年）起：降服古勒尔、曼迪与昌巴，纳道恩与苏詹布尔之宫廷及康格拉画派，至廓尔喀与诸山邦入侵（1806年）止。'),
           P(1806, 1809, 'Gorkha siege of Kangra', '廓尔喀围康格拉', 'Short phase: the invasion and siege that ended the kingdom. From the Gorkha invasion (1806): Sansar Chand confined to the fort, until the Treaty of Jawalamukhi (1809).',
             '短阶段：终结王国之入侵与围城。自廓尔喀入侵（1806年）起：桑萨尔·钱德困守堡中，至《贾瓦拉穆基条约》（1809年）止。')],
          reason='added (S151 C135)')
# --- Jammu (C136)
JT = TIER('A', 'Ranjit Dev\'s coins struck in his own name with Bikrami dates, the Persian chronicles of the Sikh misls and the despatches to the Company, and Forster\'s account of Jammu (1783).', '兰吉特·德夫以己名并毗讫罗摩纪年铸造之钱币，锡克诸米斯尔之波斯文编年与致公司之报告，及福斯特记查谟（1783年）。')
JAM_END_EN = ('to the battle of Gumat (1808), after which Jammu paid tribute and was annexed by Ranjit Singh\'s Sikh Empire (c. 1808; 1812 in other sources) and Jit Singh exiled (S171 D5 a). Nominal end: 1822 (Jit Singh resigned his rights in favour of Gulab Singh, installed as raja by Ranjit Singh).'
              if A5 else 'to the Sikh invasion of 1787, in which Braj Dev was killed, after which the infant Sampuran Dev ruled as a tributary under the sway of the Sikh misls (S171 D5 b). Nominal end: 1822 (Jit Singh resigned his rights in favour of Gulab Singh, installed as raja by Ranjit Singh).')
JAM_END_ZH = ('至古马特之战（1808年）止，其后查谟纳贡，并为兰吉特·辛格之锡克帝国所吞并（约1808年；他说1812年），吉特·辛格流亡（S171 D5 a）。名义终止：1822年（吉特·辛格将其权利让予兰吉特·辛格所立之罗阇古拉布·辛格）。'
              if A5 else '至1787年锡克入侵止，布拉吉·德夫死于是役，其后幼主桑普兰·德夫在锡克诸米斯尔支配下作为纳贡者统治（S171 D5 b）。名义终止：1822年（吉特·辛格将其权利让予兰吉特·辛格所立之罗阇古拉布·辛格）。')
JAM = ADD('JAM', 'Kingdom of Jammu', '查谟王国', 'IND;PAK', W + ';' + EBW, 'Deva dynasty of Jammu', 'Q131753648', ('Dhruv Dev', '德鲁夫·德夫'),
          [SP(1703, JAM_E, W + ';' + EBW,
              'the kingdom of the Deva (Jamwal) rajas of Jammu, counted from c. 1703, the accession of Dhruv Dev (1707 in enwiki "Deva dynasty of Jammu"), who after the mansabdari of Bhup Dev and Hari Dev (1624–1686: an R2 a dependency, not counted) and Gaje Dev\'s first moves towards independence united Jammu and brought Jasrota, Basohli, Mankot and Bandralta under its writ (R3 a, F3), through Ranjit Dev\'s reign (1735–1781), his detention by the Mughal governor at Lahore (1735–1747, Ghansar Dev regent), the absorption of Bahu, the dominance over the twenty-two hill states ("of the 22 principalities of the mountain land, Jammu is the leader"), his own coinage, the tribute to the Bhangi misl (c. 1770; tribute does not fail V2) and his failed invasion of Kashmir (1779), Braj Dev\'s accession with Sukerchakia and Kanhaiya help (1781/1782; a prince of the house: investiture), ' + JAM_END_EN + ' ' + JT[0],
              '查谟德瓦（贾姆瓦尔）诸罗阇之王国，自约1703年德鲁夫·德夫即位起计（英文维基“查谟德瓦王朝”作1707年）：继布普·德夫与哈里·德夫之曼萨卜达尔时期（1624—1686年：R2 a依附，不计）及加杰·德夫谋求独立之后，德鲁夫·德夫统一查谟，并将贾斯罗塔、巴索赫利、曼科特与班德拉尔塔置于其号令下（R3 a，F3）；经兰吉特·德夫在位（1735—1781年），其被拉合尔莫卧儿总督拘押（1735—1747年，甘萨尔·德夫摄政），并入巴胡，支配二十二山邦（“山地二十二邦中，查谟为首”），自铸钱币，向班吉米斯尔纳贡（约1770年；纳贡不违V2）及进攻克什米尔失败（1779年），布拉吉·德夫借苏克查基亚与坎海亚之助即位（1781/1782年；本家族之王子：册封），' + JAM_END_ZH + JT[1],
              cert='probable', sp='circa', ep='exact')],
          [P(1703, 1735, 'Dhruv Dev', '德鲁夫·德夫', 'From the accession of Dhruv Dev (c. 1703): Jasrota, Basohli, Mankot and Bandralta brought under Jammu, the battle with Banda Singh Bahadur (1712) and the Mubarak Mandi palace (1710), until the accession of Ranjit Dev (1735).',
             '自德鲁夫·德夫即位（约1703年）起：贾斯罗塔、巴索赫利、曼科特与班德拉尔塔归查谟，与班达·辛格·巴哈杜尔之战（1712年）及建穆巴拉克曼迪宫（1710年），至兰吉特·德夫即位（1735年）止。'),
           P(1735, 1781, 'Ranjit Dev and the twenty-two hill states', '兰吉特·德夫与二十二山邦', 'From the accession of Ranjit Dev (1735): his detention at Lahore and Ghansar Dev\'s regency (to 1747), the hegemony over the hill states, the refugees from the Punjab and the coinage in his own name, the Bhangi tribute (c. 1770) and the Kashmir campaign (1779), until his death (1781).',
             '自兰吉特·德夫即位（1735年）起：其被拘拉合尔与甘萨尔·德夫摄政（至1747年），统辖诸山邦，旁遮普难民来归及以己名铸币，向班吉纳贡（约1770年）与克什米尔之役（1779年），至其卒（1781年）止。'),
           (P(1781, 1808, 'Sikh ascendancy', '锡克之支配', 'From the death of Ranjit Dev (1781): Braj Dev, the sack of Jammu by Mahan Singh and Braj Dev\'s death (1787), Sampuran Dev and Jit Singh under Sikh tribute, until the battle of Gumat and the Sikh annexation (1808).',
              '自兰吉特·德夫卒（1781年）起：布拉吉·德夫，马汉·辛格洗劫查谟与布拉吉·德夫之死（1787年），桑普兰·德夫与吉特·辛格向锡克纳贡，至古马特之战与锡克吞并（1808年）止。')
            if A5 else
            P(1781, 1787, 'Braj Dev', '布拉吉·德夫', 'Short phase: the reign that ended the kingdom. From the death of Ranjit Dev (1781): Braj Dev\'s accession with Sikh help, the sack of Jammu by Mahan Singh, until Braj Dev\'s death in the Sikh invasion (1787).',
              '短阶段：终结王国之一朝。自兰吉特·德夫卒（1781年）起：布拉吉·德夫借锡克之助即位，马汉·辛格洗劫查谟，至布拉吉·德夫死于锡克入侵（1787年）止。'))],
          reason='added (S151 C136)')
ADD_IDS = [KUM, GAR, KAN, JAM]
# --- Baltistan (C147 test), D6 a only
BAL = None
if A6:
    BT = TIER('A', 'the Mughal chronicles of Abdul Hamid Lahori and Muhammad Saleh Kamboh on Ali Rai and the expeditions of 1634–1637, the Ladakh Chronicles ("Ali Mir"), and Vigne\'s and Moorcroft\'s accounts of Ahmad Shah.', '阿卜杜勒·哈米德·拉合里与穆罕默德·萨利赫·坎博之莫卧儿编年记阿里·拉伊及1634—1637年之役，《拉达克王统记》（“阿里·米尔”），及维涅与穆尔克罗夫特记艾哈迈德·沙。')
    BAL = ADD('BAL', 'Kingdom of Baltistan', '巴尔蒂斯坦王国', 'PAK;IND', W + ';' + EBW, '', '', ('Ghazi Mir', '加齐·米尔'),
              [SP(1565, 1840, W + ';' + EBW,
                  'the kingdom of the Maqpon rulers of Skardu, counted from c. 1565, the accession of Ghazi Mir, the first Maqpon ruler with a dated reign (Dani; diplomatic relations with the Mughals after their conquest of Kashmir in 1586), who annexed Roundu and took the Kartaksha valley from Ladakh, through Ali Sher Khan Anchan (1595–1633: Purig annexed, Leh occupied and Ladakh made tributary c. 1594, Astore, Chilas and Gilgit, a Mughal invasion repulsed under Jahangir; F3 is not needed, as Baltistan is not a crowded system), the succession war of his sons, the Mughal occupation of Skardu (1634–1637) and Adam Khan\'s reinstatement as a Mughal vassal (a prince of the house: investiture; tribute does not fail V2), to Zorawar Singh\'s capture of Skardu fort for Gulab Singh of Jammu under the Sikh Empire (1840), after which Ahmad Shah was deposed and his son Muhammad Shah set up for a tribute. Traditional (nominal) start: c. 1190 (Ibrahim Shah, founder of the Maqpon house in the tradition; Maqpon Bokha consolidated its power c. 1500). ' + BT[0],
                  '斯卡杜马克蓬诸王之王国，自约1565年加齐·米尔即位起计：加齐·米尔为首位在位有纪年之马克蓬王（达尼；1586年莫卧儿征服克什米尔后与之通使），并鲁恩都，自拉达克取卡尔塔克沙河谷；经阿里·谢尔汗·安钱（1595—1633年：并普里格，约1594年占列城并使拉达克纳贡，取阿斯托尔、奇拉斯与吉尔吉特，贾汉吉尔时击退莫卧儿入侵；巴尔蒂斯坦非拥挤体系，无须F3），其诸子争位，莫卧儿占领斯卡杜（1634—1637年）及阿丹汗作为莫卧儿藩属复位（本家族之王子：册封；纳贡不违V2），至锡克帝国下查谟古拉布·辛格之将佐拉瓦尔·辛格攻取斯卡杜堡（1840年）止，其后艾哈迈德·沙被废，其子穆罕默德·沙被立为纳贡者。传统（名义）起始：约1190年（传说中马克蓬家族之祖易卜拉欣·沙；马克蓬·博卡约1500年巩固其势）。' + BT[1],
                  cert='disputed', sp='circa', ep='exact')],
              [P(1565, 1595, 'Ghazi Mir', '加齐·米尔', 'From the accession of Ghazi Mir (c. 1565): Roundu annexed, the Kartaksha valley taken from Ladakh and the first relations with the Mughals, until the accession of Ali Sher Khan Anchan (1595).',
                 '自加齐·米尔即位（约1565年）起：并鲁恩都，自拉达克取卡尔塔克沙河谷及与莫卧儿初通，至阿里·谢尔汗·安钱即位（1595年）止。'),
               P(1595, 1633, 'Ali Sher Khan Anchan', '阿里·谢尔汗·安钱', 'From the accession of Anchan (1595): Purig, Leh and the Ladakhi tribute, Astore, Chilas and Gilgit, the Mughal invasion repulsed and the Satpara works, until his death (1633).',
                 '自安钱即位（1595年）起：普里格、列城与拉达克之贡，阿斯托尔、奇拉斯与吉尔吉特，击退莫卧儿入侵及萨特帕拉水利，至其卒（1633年）止。'),
               P(1633, 1840, 'Later Maqpons under Mughal suzerainty', '莫卧儿宗主下之后期马克蓬诸王', 'Long phase: no dated turning point between the Mughal occupation and the Dogra conquest in the sources read. From Anchan\'s death (1633): the succession war, the Mughal occupation (1634–1637) and Adam Khan\'s reinstatement, Murad Khan and the later rulers, until the Dogra conquest (1840).',
                 '长阶段：所读资料中莫卧儿占领至多格拉征服间无纪年转折。自安钱卒（1633年）起：诸子争位，莫卧儿占领（1634—1637年）与阿丹汗复位，穆拉德汗及后继诸王，至多格拉征服（1840年）止。')],
              reason='added (S151 C147 test, D6 a)')
    ADD_IDS.append(BAL)
BATCH = LEGACY + ADD_IDS

# ------------------------------------------------------------------ 4. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
LIM = g('C', 'Limited evidence; ordinary for the region and time.', '证据有限；本地区当时一般水平。')
T_HILL = g('C', 'Hill militia with swords, bows and matchlocks.', '持刀、弓与火绳枪之山地民兵。')
T_EARLY = g('C', 'Hill militia with swords, spears and bows.', '持刀、矛与弓之山地民兵。')
GOV_H = g('C', 'Hereditary raja ruling through a diwan and hill chiefs.', '依靠迪万与山地首领统治之世袭罗阇。')
SOC_C = g('C', 'Ordinary for the time: caste strata and begar labour.', '同时代一般水平：种姓分层与贝加尔劳役。')
def M(a, y, asrc, nen, nzh, p, dens=None, amethod='estimate', acert='disputed', pmethod='estimate', psrc=W, pcert='disputed', pnote=None):
    pe = pnote or ('Population: estimate from an assumed density of {d}/km² over the stored area (order of magnitude; disputed).'.format(d=dens),
                   '人口：按所存面积与每平方公里{d}人之假定密度估计（数量级；有争议）。'.format(d=dens))
    return (a, y, amethod, asrc, acert, p, y, pmethod, psrc, pcert, 'Area: ' + nen + ' ' + pe[0], '面积：' + nzh + pe[1])
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)
SPEC = {}
# --- Katyuri
KAT_A = ('estimate for Kumaon (EB 1911: the division less Garhwal district, about 21 thousand km²) with {x} (order of magnitude).',
         '据库马盎（《大英百科全书》1911年版：该区减加瓦尔县，约21千平方公里）兼{x}估计（数量级）。')
def KM(a, y, xen, xzh, p):
    return M(a, y, EBW, KAT_A[0].format(x=xen), KAT_A[1].format(x=xzh), p, dens=round(p * 1000 / a, 1))
KAT_C = g('B', 'Stone temples of Jageshwar, Baijnath and Katarmal; Sanskrit grants.', '贾格什瓦尔、拜杰纳特与卡塔尔马尔之石庙；梵文赐令。')
KAT_G = g('C', 'Maharajadhiraja over feudatory hill chiefs (samantas).', '统辖山地封臣（萨曼塔）之众王之王。')
SPEC[KAT] = [
    X3(850, 900, 'Basantana and Kharpara lines', '婆娑陀那与佉罗波罗二支', 'From Basantana Dev (c. 850): the first two inscribed lines of the Bageshwar inscription and the seat at Kartikeyapura, until the accession of Nimbarta Dev (c. 900).',
       '自婆娑陀那提婆（约850年）起：巴格什瓦尔铭文所载前二支及迦絺吉夜补罗之驻地，至尼婆多提婆即位（约900年）止。',
       KM(28, 875, 'the upper Alaknanda valley', '阿拉克南达河上游', 0.28), CC(LIM, ORD, KAT_C, T_EARLY, KAT_G, ORD)),
    X3(900, 970, 'Nimbara line', '尼婆罗一支', 'From Nimbarta Dev (c. 900): Istanga, Lalitasura with the imperial titles of the Pandukeshwar plates and Bhu Dev\'s Bageshwar inscription, until the accession of Salonaditya (c. 970).',
       '自尼婆多提婆（约900年）起：伊悉檀伽，具潘杜凯什瓦尔铜版帝号之罗利多修罗，及婆提婆之巴格什瓦尔铭文，至萨罗那阿迭多即位（约970年）止。',
       KM(35, 940, 'much of Garhwal (Pandukeshwar)', '加瓦尔大部（潘杜凯什瓦尔）', 0.37), CC(LIM, ORD, KAT_C, T_EARLY, KAT_G, ORD)),
    X3(970, 1065, 'Salonaditya line to the division', '萨罗那阿迭多一支至分裂', 'From Salonaditya (c. 970): Ichchhata, Deshat, Padmata and Subhiksharaja, then Dham Dev and Bir Dev, until the civil war and the division of the kingdom (c. 1065).',
       '自萨罗那阿迭多（约970年）起：伊遮多、提奢多、钵陀摩多与须婆乞叉罗阇，继以达摩提婆与毗罗提婆，至内战与王国分裂（约1065年）止。',
       KM(30, 1020, 'part of Garhwal', '加瓦尔一部', 0.33), CC(LIM, ORD, KAT_C, T_EARLY, g('D', 'Bir Dev\'s oppression; civil war among his sons ended the kingdom.', '毗罗提婆暴政；其诸子内战终结王国。'), ORD))]
# --- Ladakh
LAD_A = ('estimate for Ladakh (the present-day Leh and Kargil districts, about 59 thousand km²) {x} (order of magnitude).',
         '据拉达克（今列城与卡尔吉尔二县，约59千平方公里）{x}估计（数量级）。')
def LM_(a, y, xen, xzh, p):
    return M(a, y, W, LAD_A[0].format(x=xen), LAD_A[1].format(x=xzh), p, dens=round(p * 1000 / a, 1))
LAD_E_ = g('B', 'Leh entrepôt of the Kashmir–Yarkand–Lhasa trade; pashmina wool.', '克什米尔—叶尔羌—拉萨贸易之列城转口地；羊绒。')
LAD_T = g('C', 'Militia of the estates; forts and matchlocks.', '庄园民兵；堡垒与火绳枪。')
LAD_G = g('B', 'Gyalpo with ministers (kalon) and district governors; monastic estates.', '嘉波以大臣（噶伦）与地区长官统治；寺院庄园。')
LAD_S = g('C', 'Monastic and noble estates; ordinary for the time.', '寺院与贵族庄园；同时代一般水平。')
LAD_C = g('B', 'Gompas and Tibetan Buddhist art; the Ladakh Chronicles.', '寺院与藏传佛教艺术；《拉达克王统记》。')
SPEC[LAD] = []
if not A3:
    SPEC[LAD] += [
        X3(930, 1100, 'Lhachen Palgyigon\'s kingdom', '拉钦·贝吉衮之王国', 'From the division of Kyide Nyimagon\'s kingdom (c. 930): Maryul with Rudok and its seat at Shey, the early Lhachen kings, until Lhachen Utpala\'s overlordship of Guge (c. 1100).',
           '自吉德尼玛衮分国（约930年）起：玛域兼日土，以谢伊为驻地，早期拉钦诸王，至拉钦·乌巴拉统辖古格（约1100年）止。',
           LM_(75, 1000, 'with Rudok', '兼日土', 0.08), CC(LIM, ORD, LAD_C, LAD_T, LAD_G, LAD_S)),
        X3(1100, 1460, 'Lhachen kings after Utpala', '乌巴拉以后之拉钦诸王', 'Long phase: the first dynasty is known from the chronicles only, without a datable turning point. From Lhachen Utpala\'s overlordship of Guge (c. 1100): the later Lhachen kings, the Kashmiri invasions and the division between Leh and Basgo, until Lhachen Bhagan\'s reunification (1460).',
           '长阶段：第一王朝仅见于王统记，无可定年之转折。自拉钦·乌巴拉统辖古格（约1100年）起：后期拉钦诸王，克什米尔入侵与列城、巴斯戈之分治，至拉钦·巴甘重新统一（1460年）止。',
           LM_(70, 1300, 'with Rudok and the overlordship of Guge (not counted, §7b)', '兼日土，对古格之统辖不计（§7b）', 0.09), CC(LIM, g('C', 'Utpala\'s campaigns into Kulu and Mustang; later Kashmiri raids.', '乌巴拉征库卢与木斯塘；后遭克什米尔侵掠。'), LAD_C, LAD_T, LAD_G, LAD_S))]
SPEC[LAD] += [
    X3(1460, 1555, 'Bhagan to Kunga Namgyal', '巴甘至衮噶南嘉', 'From Lhachen Bhagan\'s reunification of Ladakh (1460): the early Namgyal kings and the Yarkent campaign of Mirza Haidar (1531–1533), until the accession of Tashi Namgyal (1555).',
       '自拉钦·巴甘重新统一拉达克（1460年）起：早期南嘉诸王及米尔扎·海达尔之叶尔羌征伐（1531—1533年），至扎西南嘉即位（1555年）止。',
       LM_(62, 1500, 'with Rudok', '兼日土', 0.12), CC(LAD_E_, g('D', 'Overrun by the Yarkent army of Mirza Haidar (1531–1533).', '为米尔扎·海达尔之叶尔羌军所蹂躏（1531—1533年）。'), LAD_C, LAD_T, LAD_G, LAD_S)),
    X3(1555, 1616, 'Tashi Namgyal to Jamyang Namgyal', '扎西南嘉至降央南嘉', 'From the accession of Tashi Namgyal (1555): the fort on the Namgyal peak, Tsewang Namgyal\'s campaigns, the loss of Purig and the Balti occupation of Leh (c. 1594), until the accession of Sengge Namgyal (1616).',
       '自扎西南嘉即位（1555年）起：南嘉峰之堡，次旺南嘉之征伐，失普里格及巴尔蒂占领列城（约1594年），至僧格南嘉即位（1616年）止。',
       LM_(55, 1600, 'less Purig, lost to Baltistan', '减失于巴尔蒂斯坦之普里格', 0.13), CC(LAD_E_, g('D', 'Leh taken and the king captured by Ali Sher Khan Anchan (c. 1594).', '列城被阿里·谢尔汗·安钱攻取，国王被俘（约1594年）。'), LAD_C, LAD_T, LAD_G, LAD_S)),
    X3(1616, 1684, 'Sengge Namgyal and the Tibet war', '僧格南嘉与西藏之战', 'From the accession of Sengge Namgyal (1616): the conquest of Guge (1630), Zanskar and Spiti, the Leh Palace and Hemis, Deldan Namgyal and the war with Tibet and the Mughals (1679–1684), until the Treaty of Tingmosgang (1684).',
       '自僧格南嘉即位（1616年）起：征服古格（1630年）、赞斯卡与斯皮提，列城宫与海米斯寺，德丹南嘉及与西藏和莫卧儿之战（1679—1684年），至《丁莫冈条约》（1684年）止。',
       LM_(115, 1650, 'with Guge, Purang, Rudok, Zanskar and Spiti', '兼古格、普兰、日土、赞斯卡与斯皮提', 0.2),
       CC(LAD_E_, g('B', 'Conquered Guge (1630); defeated in Baltistan by the Mughals (1639).', '征服古格（1630年）；于巴尔蒂斯坦败于莫卧儿（1639年）。'), g('A', 'Leh Palace, Hemis and Hanle under Sengge Namgyal; Taktsang Repa.', '僧格南嘉时之列城宫、海米斯寺与汉勒寺；达仓热巴。'), LAD_T, LAD_G, LAD_S)),
    X3(1684, 1753, 'After Tingmosgang', '丁莫冈条约之后', 'From the Treaty of Tingmosgang (1684): Ladakh reduced to its present extent with the tribute missions to Lhasa and the nominal Mughal allegiance, Nyima Namgyal and Deskyong Namgyal, until the accession of Tsewang Namgyal II (1753).',
       '自《丁莫冈条约》（1684年）起：拉达克缩至今之疆域，遣使拉萨纳贡并名义上奉莫卧儿，尼玛南嘉与德炯南嘉，至次旺南嘉二世即位（1753年）止。',
       LM_(66, 1700, 'with Zanskar and the Minsar enclave', '兼赞斯卡与敏萨尔飞地', 0.148), CC(LAD_E_, ORD, LAD_C, LAD_T, LAD_G, LAD_S)),
    X3(1753, LAD_E if not A4 else 1834, 'Late Namgyal kings', '晚期南嘉诸王', 'From the accession of Tsewang Namgyal II (1753): Tseten Namgyal and Tsepal Namgyal, Moorcroft\'s visit (1820–1822) and the Sikh conquest of Kashmir to the west, until the Dogra invasion (1834).',
       '自次旺南嘉二世即位（1753年）起：次丹南嘉与次巴南嘉，穆尔克罗夫特来访（1820—1822年）及锡克征服西邻克什米尔，至多格拉入侵（1834年）止。',
       LM_(64, 1800, 'with Zanskar', '兼赞斯卡', 0.16), CC(LAD_E_, g('D', 'Weak militia; overrun by the Dogras (1834).', '民兵孱弱；为多格拉所征服（1834年）。'), LAD_C, LAD_T, g('C', 'Gyalpo ruling through ministers; succession quarrels.', '嘉波依大臣统治；继承之争。'), LAD_S))]
if A4:
    SPEC[LAD].append(X3(1834, 1836, 'Dogra conquest', '多格拉征服', 'Short phase: the conquest that ended the kingdom. From Zorawar Singh\'s invasion (1834): the Ladakhi defeat, the indemnity and tribute (1835) and the revolt of 1836, until the Gyalpo was deposed (1836).',
                        '短阶段：终结王国之征服。自佐拉瓦尔·辛格入侵（1834年）起：拉达克战败，赔款与年贡（1835年）及1836年之起事，至嘉波被废（1836年）止。',
                        LM_(63, 1835, 'with Zanskar, paying tribute to Jammu', '兼赞斯卡，向查谟纳贡', 0.155), CC(g('D', 'Indemnity of 50,000 rupees and an annual tribute to Jammu.', '向查谟赔款五万卢比并纳年贡。'), g('D', 'Defeated by Zorawar Singh (1834–1836).', '败于佐拉瓦尔·辛格（1834—1836年）。'), LAD_C, LAD_T, g('D', 'Gyalpo deposed by the Dogra general (1836).', '嘉波为多格拉将军所废（1836年）。'), LAD_S)))
for pid in LEGACY:
    d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

ADDSPEC = {}
KUM_A = ('estimate for {x} (Kumaon proper: EB 1911, the division less Garhwal district, about 21 thousand km²; order of magnitude).',
         '据{x}估计（库马盎本部：《大英百科全书》1911年版，该区减加瓦尔县，约21千平方公里；数量级）。')
def KUM_M(a, y, xen, xzh, p):
    return M(a, y, EBW, KUM_A[0].format(x=xen), KUM_A[1].format(x=xzh), p, dens=round(p * 1000 / a, 1))
KUM_C = g('C', 'Temples of Champawat (Baleshwar) and Almora; Kumaoni copper plates.', '金帕沃特（巴莱什瓦尔）与阿尔莫拉之神庙；库马盎语铜版。')
KUM_G = g('C', 'Raja with a diwan from the Mahar and Phartyal factions and the burhas.', '罗阇与出自马哈尔、法尔蒂亚尔两派之迪万及诸布尔哈共治。')
ADDSPEC[KUM] = ([(KUM_M(5.5, 1410, 'Kali Kumaon around Champawat with the Bhabar', '金帕沃特周围之卡利库马盎兼巴巴尔', 0.1), CC(LIM, g('C', 'Won the Bhabar and the Terai; war with Doti.', '取巴巴尔与特莱；与多蒂交战。'), KUM_C, T_EARLY, GOV_H, SOC_C)),
                 (KUM_M(13.5, 1500, 'Kali Kumaon with Sor, Barahmandal and Pali', '卡利库马盎兼索尔、巴拉曼达尔与帕利', 0.25), CC(ORD, g('B', 'United the Kumaon garhs; defeated Doti and Sor.', '统一库马盎诸堡；击败多蒂与索尔。'), KUM_C, T_EARLY, GOV_H, SOC_C))]
                if A1 else
                [(KUM_M(11.5, 1490, 'Kali Kumaon with Sor and part of Barahmandal', '卡利库马盎兼索尔与巴拉曼达尔一部', 0.21), CC(ORD, g('B', 'Ended Doti\'s dominance; united the Kumaon garhs.', '终结多蒂之支配；统一库马盎诸堡。'), KUM_C, T_EARLY, GOV_H, SOC_C))]) + [
    (KUM_M(19.5, 1600, 'Kumaon proper with the Terai of Rudrapur', '库马盎本部兼鲁德拉布尔之特莱', 0.42), CC(g('B', 'Gold, copper and iron mines; the Tibet trade (Ain-i-Akbari).', '金、铜、铁矿；对藏贸易（《阿克巴则例》）。'), g('C', 'Took Sira (1581); Garhwal raids repulsed.', '取锡拉（1581年）；加瓦尔之袭被击退。'), KUM_C, T_HILL, KUM_G, SOC_C)),
    (KUM_M(24, 1660, 'Kumaon proper with the Terai and the Dun', '库马盎本部兼特莱与杜恩', 0.53), CC(g('B', 'Terai agriculture developed; mines and Tibet trade.', '开发特莱农业；矿业与对藏贸易。'), g('B', 'Took the Dun (1655) and Taklakot in Tibet (1670).', '取杜恩（1655年）与西藏之塔克拉科特（1670年）。'), g('B', 'Temples at Almora and Bhimtal; Udyot Chand\'s court.', '阿尔莫拉与比姆塔尔之神庙；乌迪奥特·钱德之宫廷。'), T_HILL, KUM_G, SOC_C)),
    (KUM_M(22.5, 1720, 'Kumaon proper with the Terai', '库马盎本部兼特莱', 0.51), CC(ORD, g('B', 'Took Srinagar from Garhwal (c. 1709); Rohillas defeated at Barakheri.', '自加瓦尔取斯利那加（约1709年）；于巴拉凯里击败罗希拉。'), KUM_C, T_HILL, KUM_G, SOC_C)),
    (KUM_M(18, 1760, 'Kumaon proper with the Bhabar, the plains lost', '库马盎本部兼巴巴尔，平原已失', 0.47), CC(ORD, g('D', 'Lost the plains; conquered by Garhwal (1779).', '失平原；为加瓦尔所征服（1779年）。'), KUM_C, T_HILL, g('D', 'Joshi ministers dominated; Kumaon taken by Garhwal.', '乔希诸大臣专权；库马盎为加瓦尔所取。'), SOC_C)),
    (KUM_M(17.5, 1788, 'Kumaon proper with the Bhabar', '库马盎本部兼巴巴尔', 0.46), CC(ORD, g('D', 'Conquered by the Gorkhas (1790).', '为廓尔喀所征服（1790年）。'), KUM_C, T_HILL, g('D', 'Rival rajas set up by the Joshi faction.', '乔希一派拥立对立罗阇。'), SOC_C))]
GAR_A = ('estimate for {x} (EB 1911: Garhwal district 5629 sq. m. and Tehri 4180 sq. m., together 25.4 thousand km²; order of magnitude).',
         '据{x}估计（《大英百科全书》1911年版：加瓦尔县5629平方英里，德赫里4180平方英里，合25.4千平方公里；数量级）。')
def GAR_M(a, y, xen, xzh, p):
    return M(a, y, EBW, GAR_A[0].format(x=xen), GAR_A[1].format(x=xzh), p, dens=round(p * 1000 / a, 1))
GAR_C = g('C', 'Temples of Badrinath and Kedarnath under royal patronage.', '王室护持之巴德里纳特与凯达尔纳特神庙。')
ADDSPEC[GAR] = [
    (GAR_M(22 if A2 else 23, 1500 if A2 else 1560, 'Garhwal and Tehri without the Dun', '加瓦尔与德赫里，不含杜恩', 0.27 if A2 else 0.29), CC(LIM, g('C', 'United the 52 garhs; repulsed the Kumaon attacks (1581 onwards).', '统一52堡；击退库马盎之攻势（1581年起）。'), GAR_C, T_EARLY if A2 else T_HILL, GOV_H, SOC_C)),
    (GAR_M(25.5, 1640, 'Garhwal and Tehri with the Dun', '加瓦尔与德赫里兼杜恩', 0.34), CC(ORD, g('C', 'Defeated Najabat Khan (1640); lost the Dun (1655).', '击败纳贾巴特汗（1640年）；失杜恩（1655年）。'), GAR_C, T_HILL, g('C', 'Rani Karnavati\'s regency for the child king.', '卡尔纳瓦蒂王后为幼主摄政。'), SOC_C)),
    (GAR_M(24.5, 1690, 'Garhwal and Tehri, the Dun recovered under Fateh Shah', '加瓦尔与德赫里，法特赫·沙阿时收复杜恩', 0.37), CC(ORD, g('C', 'Bhangani (1688); raids into western Tibet; lost Srinagar (1709).', '班加尼之战（1688年）；袭掠西藏西部；失斯利那加（1709年）。'), g('B', 'Garhwal school of Pahari painting; Ram Rai\'s Dehradun.', '帕哈里画之加瓦尔画派；拉姆·拉伊之德拉敦。'), T_HILL, GOV_H, SOC_C)),
    (GAR_M(26.5, 1750, 'Garhwal and Tehri with the Dun (lost 1757–1770)', '加瓦尔与德赫里兼杜恩（1757—1770年失之）', 0.42), CC(ORD, g('B', 'Recovered the Dun (1770); conquered Kumaon (1779).', '收复杜恩（1770年）；征服库马盎（1779年）。'), g('B', 'Mola Ram, painter and historian, at the court.', '画家兼史家莫拉·拉姆在宫廷。'), T_HILL, GOV_H, SOC_C)),
    (GAR_M(25, 1790, 'Garhwal and Tehri with the Dun, Kumaon not counted (§7b)', '加瓦尔与德赫里兼杜恩，库马盎不计（§7b）', 0.41), CC(ORD, g('D', 'Defeated and conquered by the Gorkhas (1803–1804).', '为廓尔喀所败并征服（1803—1804年）。'), GAR_C, T_HILL, GOV_H, SOC_C))]
KAN_A = ('estimate for {x} (EB 1911: Kangra proper 2725 sq. m., 7.1 thousand km²; order of magnitude).', '据{x}估计（《大英百科全书》1911年版：康格拉本部2725平方英里，7.1千平方公里；数量级）。')
def KAN_M(a, y, xen, xzh, p):
    return M(a, y, EBW, KAN_A[0].format(x=xen), KAN_A[1].format(x=xzh), p, dens=round(p * 1000 / a, 1))
ADDSPEC[KAN] = [
    (KAN_M(5, 1760, 'the Katoch lands without Kangra Fort', '不含康格拉堡之卡托奇领地', 0.19), CC(ORD, g('C', 'Recovered the Katoch lands from the Mughals.', '自莫卧儿收复卡托奇领地。'), ORD, T_HILL, GOV_H, SOC_C)),
    (KAN_M(6, 1780, 'the Katoch lands without Kangra Fort', '不含康格拉堡之卡托奇领地', 0.24), CC(ORD, g('C', 'Besieged Kangra Fort with the Kanhaiya misl.', '与坎海亚米斯尔围康格拉堡。'), ORD, T_HILL, GOV_H, SOC_C)),
    (KAN_M(8.5, 1795, 'Kangra proper with lands taken from its neighbours, the tributary hill states not counted (§7b)', '康格拉本部兼取自邻邦之地，纳贡山邦不计（§7b）', 0.36),
     CC(g('B', 'Kangra valley agriculture and trade; Sansar Chand\'s water works.', '康格拉河谷农业与贸易；桑萨尔·钱德之水利。'), g('B', 'Subdued Guler, Mandi and Chamba (1786–1794).', '降服古勒尔、曼迪与昌巴（1786—1794年）。'), g('A', 'Kangra school of painting at Sansar Chand\'s court.', '桑萨尔·钱德宫廷之康格拉画派。'), T_HILL, GOV_H, SOC_C)),
    (KAN_M(1.5, 1808, 'the surroundings of Kangra Fort only', '仅康格拉堡周围', 0.05), CC(g('D', 'Country laid waste by the Gorkha siege.', '廓尔喀围城使地方残破。'), g('D', 'Besieged in Kangra Fort by the Gorkhas (1806–1809).', '为廓尔喀围于康格拉堡（1806—1809年）。'), g('B', 'Kangra painting continued at the court.', '康格拉画仍在宫廷延续。'), T_HILL, GOV_H, SOC_C))]
JAM_A = ('estimate for {x} (EB 1911: Jammu province 5,223 sq. m., 13.5 thousand km²; order of magnitude).', '据{x}估计（《大英百科全书》1911年版：查谟省5223平方英里，13.5千平方公里；数量级）。')
def JAM_M(a, y, xen, xzh, p):
    return M(a, y, EBW, JAM_A[0].format(x=xen), JAM_A[1].format(x=xzh), p, dens=round(p * 1000 / a, 1))
ADDSPEC[JAM] = [
    (JAM_M(5, 1720, 'Jammu with Jasrota and the Tawi hills, the tributaries not counted (§7b)', '查谟兼贾斯罗塔与塔维山地，纳贡者不计（§7b）', 0.25), CC(ORD, g('C', 'Brought Jasrota, Basohli, Mankot and Bandralta under Jammu.', '使贾斯罗塔、巴索赫利、曼科特与班德拉尔塔归查谟。'), ORD, T_HILL, GOV_H, SOC_C)),
    (JAM_M(8, 1760, 'Jammu with Bahu and Reasi and the plain towards Sialkot', '查谟兼巴胡、雷亚西与至锡亚尔科特之平原', 0.42), CC(g('B', 'Shawl and Kashmir trade route; refugees from the Punjab.', '披肩与克什米尔商路；旁遮普难民来归。'), g('B', 'Hegemony over the 22 hill states; Kashmir campaign failed (1779).', '统辖二十二山邦；克什米尔之役失败（1779年）。'), g('B', 'Pahari painting at Jammu and Jasrota (Nainsukh).', '查谟与贾斯罗塔之帕哈里画（奈恩苏克）。'), T_HILL, g('C', 'Raja with his own mint; Ghansar Dev\'s regency (1735–1747).', '罗阇自铸钱币；甘萨尔·德夫摄政（1735—1747年）。'), SOC_C)),
    (JAM_M(6 if A5 else 6.5, 1790 if A5 else 1784, 'Jammu without the plains lost to the misls', '查谟，不含失于米斯尔之平原', 0.3 if A5 else 0.32), CC(g('D', 'Jammu sacked by Mahan Singh; tribute to the Sikhs.', '查谟为马汉·辛格所洗劫；向锡克纳贡。'), g('D', 'Defeated by the Sukerchakia misl; Braj Dev killed (1787).', '败于苏克查基亚米斯尔；布拉吉·德夫战死（1787年）。'), ORD, T_HILL, g('D', 'Factional rule; regents and queens under Sikh sway.', '派系统治；锡克支配下之摄政与王后。'), SOC_C))]
if BAL:
    BAL_A = ('estimate for {x} (the present-day Baltistan division, about 31 thousand km²; order of magnitude).', '据{x}估计（今巴尔蒂斯坦区约31千平方公里；数量级）。')
    def BAL_M(a, y, xen, xzh, p):
        return M(a, y, W, BAL_A[0].format(x=xen), BAL_A[1].format(x=xzh), p, dens=round(p * 1000 / a, 1))
    BAL_G = g('C', 'Maqpon raja with kharpon governors of the valleys.', '马克蓬罗阇以卡尔蓬治理诸河谷。')
    ADDSPEC[BAL] = [
        (BAL_M(14, 1580, 'Skardu with Roundu and Kartaksha', '斯卡杜兼鲁恩都与卡尔塔克沙', 0.065), CC(LIM, g('C', 'Annexed Roundu; took Kartaksha from Ladakh.', '并鲁恩都；自拉达克取卡尔塔克沙。'), LIM, T_EARLY, BAL_G, ORD)),
        (BAL_M(33, 1615, 'Baltistan with Purig, Astore and Khaplu, Gilgit and Ladakh not counted (§7b)', '巴尔蒂斯坦兼普里格、阿斯托尔与卡普卢，吉尔吉特与拉达克不计（§7b）', 0.12),
         CC(ORD, g('B', 'Took Leh (c. 1594), Astore, Chilas and Gilgit; repulsed the Mughals.', '取列城（约1594年）、阿斯托尔、奇拉斯与吉尔吉特；击退莫卧儿。'), g('C', 'Kharpocho fort; Satpara lake works; polo.', '卡尔波乔堡；萨特帕拉湖水利；马球。'), T_EARLY, BAL_G, ORD)),
        (BAL_M(28, 1720, 'Baltistan with Khaplu and Shigar', '巴尔蒂斯坦兼卡普卢与希格尔', 0.11), CC(ORD, g('D', 'Occupied by the Mughals (1634–1637); conquered by the Dogras (1840).', '为莫卧儿占领（1634—1637年）；为多格拉所征服（1840年）。'), LIM, T_EARLY, BAL_G, ORD))]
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
    if en.endswith(')') and ' (' in en and not alt_en:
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
KING, RAJA, REG = 'title.king', 'title.raja', 'title.regent'
# --- Katyuri (enwiki "Katyuri dynasty": the legacy rows match the list; Vasu Dev, possibly legendary, is not stored)
LK = ('enwiki "Katyuri dynasty" (list: "some ambiguity in respect to exact number of years")', '英文维基“迦底乌里王朝”（列表：“各王在位年数有若干不确定”）')
for rid, en, zh, s, e, xe, xz in [
        ('R005379', 'Basantana Dev', '婆娑陀那提婆', 850, 870, 'first king of the Bageshwar inscription', '巴格什瓦尔铭文之首王'), ('R005380', 'Kharpar Dev', '佉罗波罗提婆', 870, 880, '', ''),
        ('R005381', 'Abhiraj Dev', '阿毗罗阇提婆', 880, 890, '', ''), ('R005382', 'Tribhuvanraj Dev', '多罗婆那罗阇提婆', 890, 900, '', ''),
        ('R005383', 'Nimbarta Dev', '尼婆多提婆', 900, 915, 'founder of the Nimbara line', '尼婆罗一支之祖'), ('R005384', 'Istanga', '伊悉檀伽', 915, 930, '', ''),
        ('R005385', 'Lalitasura Dev', '罗利多修罗提婆', 930, 955, 'Pandukeshwar plates with the imperial titles (9th century in the enwiki Chand article)', '潘杜凯什瓦尔铜版具帝号（英文维基钱德条作9世纪）'),
        ('R005386', 'Bhu Dev', '婆提婆', 955, 970, 'Bageshwar stone inscription', '巴格什瓦尔石刻'), ('R005387', 'Salonaditya', '萨罗那阿迭多', 970, 985, '', ''),
        ('R005388', 'Ichchhata Dev', '伊遮多提婆', 985, 1000, '', ''), ('R005389', 'Deshat Dev', '提奢多提婆', 1000, 1015, '', ''),
        ('R005390', 'Padmata Dev', '钵陀摩多提婆', 1015, 1045, '', ''), ('R005391', 'Subhiksharaja Dev', '须婆乞叉罗阇提婆', 1045, 1060, '', ''),
        ('R005392', 'Dham Dev', '达摩提婆', 1060, 1064, '', ''), ('R005393', 'Bir Dev', '毗罗提婆', 1064, 1065, 'after his death his sons divided the kingdom', '其卒后诸子分国')]:
    R(KAT, rid, en, zh, s, e, RAJA, sp='circa', ep='circa', cert='disputed', lst=LK, x_en=xe, x_zh=xz)
# --- Ladakh (enwiki "Namgyal dynasty of Ladakh": Gyalpo of Ladakh)
LL = ('enwiki "Namgyal dynasty of Ladakh"', '英文维基“拉达克南嘉王朝”')
if not A3:
    LMY = ('enwiki "Kingdom of Maryul" (floruit; no dated list read)', '英文维基“玛域王国”（在世年代；未读到纪年列表）')
    R(LAD, None, 'Lhachen Palgyigon', '拉钦·贝吉衮', 930, 930, KING, sp='floruit', ep='floruit', cert='disputed', lst=LMY, x_en='received Maryul at his father\'s division of the kingdom (c. 930)', x_zh='于其父分国时得玛域（约930年）')
    R(LAD, None, 'Lhachen Utpala', '拉钦·乌巴拉', 1100, 1100, KING, sp='floruit', ep='floruit', cert='disputed', lst=LMY, x_en='brought Guge under his control by 1100', x_zh='至1100年使古格归其控制')
    R(LAD, None, 'Lodro Chokden', '洛卓却丹', 1435, 1460, KING, sp='circa', ep='exact', cert='disputed', lst=LMY, x_en='the last king of the first dynasty, deposed by Lhachen Bhagan', x_zh='第一王朝末王，为拉钦·巴甘所废')
for rid, en, zh, s, e, sp, ep, xe, xz in [
        ('R023634', 'Lhachen Bhagan', '拉钦·巴甘', 1460, 1485, 'exact', 'circa', 'a king of Basgo; reunited Ladakh and took the name Namgyal', '巴斯戈之王；重新统一拉达克，取名南嘉'),
        (None, 'Lata Jughdan', '拉塔·居丹', 1510, 1535, 'circa', 'circa', 'the king of c. 1485–1510 is unknown in the list', '列表中约1485—1510年之王不详'),
        (None, 'Kunga Namgyal I', '衮噶南嘉一世', 1535, 1555, 'circa', 'circa', '', ''), (None, 'Tashi Namgyal I', '扎西南嘉一世', 1555, 1575, 'circa', 'circa', 'built the fort on the Namgyal peak', '于南嘉峰筑堡'),
        (None, 'Tsewang Namgyal I', '次旺南嘉一世', 1575, 1595, 'circa', 'circa', 'nephew; extended the kingdom towards Nepal', '侄；向尼泊尔方向扩张'),
        (None, 'Namgyal Gonpo', '南嘉贡布', 1595, 1600, 'circa', 'circa', 'brother; overlapping the next row in the list', '弟；列表中与下一行重叠'),
        (None, 'Jamyang Namgyal', '降央南嘉', 1595, 1616, 'circa', 'exact', 'brother; taken prisoner by Ali Sher Khan Anchan (c. 1594)', '弟；为阿里·谢尔汗·安钱所俘（约1594年）'),
        ('R023635', 'Sengge Namgyal', '僧格南嘉', 1616, 1623, 'exact', 'exact', 'first reign', '第一次在位'),
        (None, 'Norbu Namgyal', '诺布南嘉', 1623, 1624, 'exact', 'exact', 'brother', '弟'),
        (None, 'Sengge Namgyal', '僧格南嘉', 1624, 1642, 'exact', 'exact', 'second reign; conquered Guge (1630)', '第二次在位；征服古格（1630年）'),
        (None, 'Deldan Namgyal', '德丹南嘉', 1642, 1694, 'exact', 'exact', 'list: 1647–1694; "History of Ladakh": 1642–1694', '列表：1647—1694年；“拉达克历史”条：1642—1694年')]:
    R(LAD, rid, en, zh, s, e, KING, sp=sp, ep=ep, cert='probable' if sp == 'exact' else 'disputed', lst=LL, x_en=xe, x_zh=xz)
R(LAD, None, 'Delek Namgyal', '德勒南嘉', 1678, 1691, REG, role='regent', lst=LL, x_en='son of Deldan Namgyal, prince regent during his father\'s reign', x_zh='德丹南嘉之子，其父在位时为摄政王子')
for en, zh, s, e in [('Nyima Namgyal', '尼玛南嘉', 1691, 1729), ('Deskyong Namgyal', '德炯南嘉', 1729, 1739), ('Phuntsog Namgyal', '彭措南嘉', 1739, 1753),
                     ('Tsewang Namgyal II', '次旺南嘉二世', 1753, 1782), ('Tseten Namgyal', '次丹南嘉', 1782, 1802)]:
    R(LAD, None, en, zh, s, e, KING, lst=LL)
R(LAD, 'R023636', 'Tsepal Dondup Namgyal', '次巴顿珠南嘉', 1802, LAD_E, KING, lst=LL,
  x_en=('list: 1802–1837 and 1839–1840; deposed by Zorawar Singh in 1836 (the row ends at the end of the polity)' if A4 else 'list: 1802–1837 and 1839–1840; the row ends at the Dogra invasion, the end of the polity'),
  x_zh=('列表：1802—1837年与1839—1840年；1836年为佐拉瓦尔·辛格所废（本行止于政权终止）' if A4 else '列表：1802—1837年与1839—1840年；本行止于多格拉入侵，即政权终止'))
# --- Kumaon (enwiki "Chand dynasty", after Badri Datt Pandey)
LC = ('enwiki "Chand dynasty" (Pandey\'s list)', '英文维基“钱德王朝”（潘迪列表）')
KUM_ROWS = [('Garur Gyan Chand', '加鲁尔·吉安·钱德', 1374, 1419, 'won the Bhabar and the Terai and fought the governor of Sambhal', '取巴巴尔与特莱并与桑巴尔总督交战'),
            ('Harihar Chand', '哈里哈尔·钱德', 1419, 1420, '', ''), ('Udyan Chand', '乌迪安·钱德', 1420, 1421, 'built the Baleshwar temple; took Chaugarkha', '建巴莱什瓦尔神庙；取乔加尔卡'),
            ('Atma Chand II', '阿特玛·钱德二世', 1421, 1422, '', ''), ('Hari Chand II', '哈里·钱德二世', 1422, 1423, '', ''),
            ('Vikram Chand', '维克拉姆·钱德', 1423, 1437, 'completed the Baleshwar temple', '完成巴莱什瓦尔神庙')] if A1 else []
KUM_ROWS += [('Bharati Chand', '巴拉蒂·钱德', 1437, 1450, 'defeated Doti', '击败多蒂'), ('Ratna Chand', '拉特纳·钱德', 1450, 1488, 'defeated the Bams of Sor and Doti again', '击败索尔之巴姆氏并再败多蒂'),
             ('Kirti Chand', '基尔蒂·钱德', 1488, 1503, 'annexed Barahmandal, Pali and Faldakot', '并巴拉曼达尔、帕利与法尔达科特'), ('Pratap Chand', '普拉塔普·钱德', 1503, 1517, '', ''),
             ('Tara Chand', '塔拉·钱德', 1517, 1533, '', ''), ('Manik Chand', '马尼克·钱德', 1533, 1542, 'sheltered Khawas Khan against Islam Shah', '庇护卡瓦斯汗以抗伊斯兰·沙'),
             ('Kalyan Chand III', '卡利安·钱德三世', 1542, 1551, '', ''), ('Purna Chand', '普尔纳·钱德', 1551, 1555, '', ''),
             ('Bhishm Chand', '比什姆·钱德', 1555, 1560, 'laid the foundation of Alamnagar; lost Barahmandal', '奠阿拉姆讷格尔之基；失巴拉曼达尔'),
             ('Balo Kalyan Chand', '巴洛·卡利安·钱德', 1560, 1568, 'moved the capital to Almora (1563, enwiki text)', '迁都阿尔莫拉（1563年，英文维基正文）'),
             ('Rudra Chand', '鲁德拉·钱德', 1568, 1597, 'the text gives 1565–1597; visited Akbar at Lahore (1587)', '正文作1565—1597年；赴拉合尔觐见阿克巴（1587年）'),
             ('Laxmi Chand', '拉克希米·钱德', 1597, 1621, 'built the Bagnath temple (1602)', '建巴格纳特神庙（1602年）'), ('Dilip Chand', '迪利普·钱德', 1621, 1624, '', ''),
             ('Vijay Chand', '维杰·钱德', 1624, 1625, '', ''), ('Trimal Chand', '特里马尔·钱德', 1625, 1638, '', ''),
             ('Baz Bahadur Chand', '巴兹·巴哈杜尔·钱德', 1638, 1678, 'took the Dun (1655) and Taklakot (1670)', '取杜恩（1655年）与塔克拉科特（1670年）'),
             ('Udyot Chand', '乌迪奥特·钱德', 1678, 1698, '', ''), ('Gyan Chand', '吉安·钱德', 1698, 1708, '', ''),
             ('Jagat Chand', '贾加特·钱德', 1708, 1720, 'captured Srinagar from Garhwal', '自加瓦尔攻取斯利那加'), ('Devi Chand', '德维·钱德', 1720, 1726, '', ''),
             ('Ajit Chand', '阿吉特·钱德', 1726, 1729, '', ''), ('Kalyan Chand V', '卡利安·钱德五世', 1729, 1747, 'Almora taken by the Rohillas (1743–1744)', '阿尔莫拉为罗希拉所取（1743—1744年）'),
             ('Deep Chand', '迪普·钱德', 1747, 1777, '', ''), ('Mohan Chand', '莫汉·钱德', 1777, 1779, 'defeated by Lalit Shah of Garhwal', '败于加瓦尔之拉利特·沙阿'),
             ('Mohan Chand', '莫汉·钱德', 1786, 1788, 'overthrew Pradyumna Chand of Garhwal (1779–1786, inside the gap, not stored); second reign', '推翻加瓦尔之普拉迪乌姆纳·钱德（1779—1786年，处中断内，不存）；第二次在位'),
             ('Shiv Chand', '希夫·钱德', 1788, 1788, '', ''), ('Mahendra Chand', '马亨德拉·钱德', 1788, 1790, 'fled before the Gorkhas', '于廓尔喀前出逃')]
for en, zh, s, e, xe, xz in KUM_ROWS:
    pre = s < 1450
    R(KUM, None, en, zh, s, e, RAJA, sp='circa' if pre else 'exact', ep='circa' if pre else 'exact', cert='disputed' if pre else 'probable', lst=LC, x_en=xe, x_zh=xz)
# --- Garhwal (enwiki "Garhwal kingdom", table of the Panwar rulers; the article's text dates noted where they differ)
LGR = ('enwiki "Garhwal kingdom" (table of the Panwar rulers)', '英文维基“加瓦尔王国”（潘瓦尔诸王表）')
GAR_ROWS = ([('Ajay Pal', '阿杰伊·帕尔', 1358, 1389, 'united the 52 garhs', '统一52堡'), ('Kalyan Shah', '卡利安·沙阿', 1389, 1398, '', ''), ('Sundar Pal', '孙达尔·帕尔', 1398, 1413, '', ''),
             ('Hansadev Pal', '汉萨德夫·帕尔', 1413, 1426, '', ''), ('Vijay Pal', '维杰·帕尔', 1426, 1437, '', ''), ('Sahaj Pal', '萨哈杰·帕尔', 1437, 1473, '', ''),
             ('Bahadur Shah', '巴哈杜尔·沙阿', 1473, 1498, 'the text names Balbhadra Shah (r. 1575–1591) as the first raja to use the title Shah', '正文称巴尔巴德拉·沙阿（1575—1591年在位）为首位称沙阿之罗阇')]
            if A2 else [])
GAR_ROWS += [('Man Shah', '曼·沙阿', 1498, 1518, '', ''), ('Shyam Shah', '夏姆·沙阿', 1518, 1527, '', ''),
             ('Mahipat Shah', '马希帕特·沙阿', 1527, 1552, 'the text: acceded 1622, moved the capital to Srinagar, died 1631', '正文：1622年即位，迁都斯利那加，1631年卒'),
             ('Prithvi Shah', '普里特维·沙阿', 1552, 1614, 'the text: a child of seven at his accession (1631), with Rani Karnavati as regent', '正文：即位时（1631年）年七岁，卡尔纳瓦蒂王后摄政'),
             ('Medini Shah', '梅迪尼·沙阿', 1614, 1660, '', ''), ('Fateh Shah', '法特赫·沙阿', 1660, 1708, 'his own article and the text: 1684–1716; fought at Bhangani (1688)', '其本条与正文：1684—1716年；参与班加尼之战（1688年）'),
             ('Upendra Shah', '乌彭德拉·沙阿', 1708, 1709, 'the text: died within a year of his accession (1717)', '正文：即位（1717年）后一年内卒'),
             ('Pradip Shah', '普拉迪普·沙阿', 1709, 1772, 'the text and the enwiki Chand article: 1717–1772', '正文与英文维基钱德条：1717—1772年'),
             ('Lalit Shah', '拉利特·沙阿', 1772, 1780, 'conquered Kumaon (1779)', '征服库马盎（1779年）'), ('Jayakrit Shah', '贾亚克里特·沙阿', 1780, 1786, '', ''),
             ('Pradyumna Shah', '普拉迪乌姆纳·沙阿', 1786, 1804, 'raja of Kumaon 1779–1786 as Pradyumna Chand; his article: 1785–1804; killed at Khurbura (14 May 1804)', '1779—1786年以普拉迪乌姆纳·钱德之名为库马盎罗阇；其本条：1785—1804年；战死于库尔布拉（1804年5月14日）')]
if not A2:
    R(GAR, None, 'Ajay Pal', '阿杰伊·帕尔', 1500, 1500, RAJA, sp='floruit', ep='floruit', cert='disputed', lst=('enwiki "Chand dynasty" (Kirti Chand, 1488–1503, "defeating Ajaypal")', '英文维基“钱德王朝”（基尔蒂·钱德，1488—1503年，“击败阿杰伊帕尔”）'),
      x_en='the Garhwal table dates him 1358–1389', x_zh='加瓦尔表作1358—1389年')
for en, zh, s, e, xe, xz in GAR_ROWS:
    if not A2 and en == 'Man Shah':
        s = 1500
        xe = (xe + '; ' if xe else '') + 'table: 1498–1518, the row starts at the start of the polity'
        xz = (xz + '；' if xz else '') + '表：1498—1518年，本行始于政权起始'
    R(GAR, None, en, zh, s, e, RAJA, sp='circa', ep='circa' if e != 1804 else 'exact', cert='disputed', lst=LGR, x_en=xe, x_zh=xz)
# --- Kangra (enwiki "Katoch", "Kangra district", "Sansar Chand")
LKG = ('enwiki "Katoch"; "Kangra district"', '英文维基“卡托奇”；“康格拉县”')
R(KAN, None, 'Ghamand Chand', '加曼德·钱德', 1751, 1774, RAJA, lst=LKG, x_en='governor of the Jullundur Doab for Ahmad Shah Durrani from 1758', x_zh='1758年起为艾哈迈德·沙·杜兰尼之贾朗达尔河间地总督')
R(KAN, None, 'Tegh Chand', '泰格·钱德', 1774, 1775, RAJA, lst=LKG)
R(KAN, None, 'Sansar Chand II', '桑萨尔·钱德二世', 1775, 1809, RAJA, lst=LKG, x_en='reigned to 1823/1824 as a Sikh vassal (the row ends at the end of the polity); patron of the Kangra painters', x_zh='作为锡克藩属在位至1823/1824年（本行止于政权终止）；康格拉画家之护主')
# --- Jammu (enwiki "Deva dynasty of Jammu", "Ranjit Dev")
LJ = ('enwiki "Deva dynasty of Jammu"', '英文维基“查谟德瓦王朝”')
R(JAM, None, 'Dhruv Dev', '德鲁夫·德夫', 1703, 1735, RAJA, sp='circa', cert='disputed', lst=LJ, x_en='the article gives 1707–1733 and "laid down the foundations of the Jamwal rulers of Jammu in 1703"', x_zh='该条作1707—1733年，并称其“1703年奠定查谟贾姆瓦尔统治者之基”')
R(JAM, None, 'Ranjit Dev', '兰吉特·德夫', 1735, 1781, RAJA, lst=LJ, x_en='Encyclopedia of Sikhism: 1733–1781; R. L. Mehta: 1750–1781; detained at Lahore 1735–1747', x_zh='《锡克教百科》：1733—1781年；R. L. 梅塔：1750—1781年；1735—1747年被拘拉合尔')
R(JAM, None, 'Ghansar Dev', '甘萨尔·德夫', 1735, 1747, REG, role='regent', lst=LJ, x_en='regent during Ranjit Dev\'s detention at Lahore', x_zh='兰吉特·德夫被拘拉合尔期间之摄政')
R(JAM, None, 'Braj Dev', '布拉吉·德夫', 1781, 1787, RAJA, lst=LJ, x_en='killed in the Sikh invasion of 1787', x_zh='死于1787年锡克入侵')
if A5:
    R(JAM, None, 'Sampuran Dev', '桑普兰·德夫', 1787, 1797, RAJA, lst=LJ, x_en='an infant, under the watch of his uncle Mian Mota', x_zh='幼主，由其叔米安·莫塔监护')
    R(JAM, None, 'Jit Singh', '吉特·辛格', 1797, 1808, RAJA, lst=LJ, x_en='exiled after the Sikh annexation; resigned his rights to Gulab Singh (1822)', x_zh='锡克吞并后流亡；1822年将权利让予古拉布·辛格')
# --- Baltistan (enwiki "Ali Sher Khan Anchan", after Dani)
if BAL:
    LBA = ('enwiki "Ali Sher Khan Anchan" (after Dani)', '英文维基“阿里·谢尔汗·安钱”（据达尼）')
    R(BAL, None, 'Ghazi Mir', '加齐·米尔', 1565, 1595, RAJA, sp='circa', cert='disputed', lst=LBA)
    R(BAL, None, 'Ali Sher Khan Anchan', '阿里·谢尔汗·安钱', 1595, 1633, RAJA, cert='disputed', lst=LBA, x_en='Ali Mir of the Ladakh Chronicles, Ali Rai of the Mughal historians; other lists 1580–1624', x_zh='《拉达克王统记》之阿里·米尔，莫卧儿史家之阿里·拉伊；他表作1580—1624年')
    R(BAL, None, 'Abdal Khan', '阿卜达尔汗', 1633, 1634, RAJA, cert='disputed', lst=LBA, x_en='expelled his brother Adam from Skardu; captured in the Mughal expedition', x_zh='逐其弟阿丹出斯卡杜；于莫卧儿征伐中被俘')
    R(BAL, None, 'Adam Khan', '阿丹汗', 1634, '', RAJA, cert='disputed', lst=('enwiki "Ali Sher Khan Anchan"; "Baltistan"', '英文维基“阿里·谢尔汗·安钱”；“巴尔蒂斯坦”'), x_en='reinstalled as a Mughal vassal; his successor Murad Khan also acknowledged Mughal suzerainty (undated, not listed: A.2)', x_zh='作为莫卧儿藩属复位；其继任者穆拉德汗亦奉莫卧儿宗主（无纪年，不列：A.2）')
    R(BAL, None, 'Ahmad Shah', '艾哈迈德·沙', '', 1840, RAJA, cert='probable', lst=('enwiki "Zorawar Singh Kahluria"', '英文维基“佐拉瓦尔·辛格·卡赫卢里亚”'), x_en='raja of Skardu in 1835–1840; surrendered Skardu fort to Zorawar Singh', x_zh='1835—1840年为斯卡杜罗阇；向佐拉瓦尔·辛格交出斯卡杜堡')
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
HIN, VAJ = 'rel.hinduism', 'rel.vajrayana_buddhism'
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
HILL = ('Hereditary rajas ruling through a diwan and hill chiefs', '依靠迪万与山地首领统治之世袭罗阇')
basic(KAT, [(ABS, None, None, 'Maharajadhiraja over feudatory hill chiefs', '统辖山地封臣之众王之王')],
      [('place.baijnath', None, None, 'Kartikeyapura (Baijnath) in the Katyur valley; earlier at Joshimath by tradition', '迦底乌尔谷地之迦絺吉夜补罗（拜杰纳特）；传说早期在乔希马特', 'disputed')],
      [(HIN, None, None, 'Shaivism (the Jageshwar and Baijnath temples); Buddhism before Bhu Dev', '湿婆派（贾格什瓦尔与拜杰纳特诸庙）；婆提婆以前有佛教')],
      [('lang.sanskrit', None, None, 'Sanskrit in the copper plates and inscriptions', '铜版与铭文用梵语')],
      [('eth.khasa', None, None, 'the Katyuri house claimed Khasa descent', '迦底乌里家族自称卡萨后裔', 'disputed')])
basic(LAD, [(ABS, None, None, 'Hereditary Gyalpo with ministers (kalon) and monastic estates', '世袭嘉波，兼大臣（噶伦）与寺院庄园')],
      ([('place.shey', None, 1616, 'Shey', '谢伊'), ('place.leh', 1616, None, 'Leh (the Leh Palace of Sengge Namgyal)', '列城（僧格南嘉之列城宫）')]),
      [(VAJ, None, None, 'Tibetan Buddhism (Drukpa Kagyu at Hemis, Gelug); Islam among the subjects from the 17th century', '藏传佛教（海米斯之竹巴噶举、格鲁派）；17世纪起臣民中有伊斯兰教')],
      [('lang.ladakhi', None, None, 'Ladakhi; Classical Tibetan for the chronicles and religion', '拉达克语；王统记与宗教用古典藏语')],
      [('eth.ladakhi', None, None, 'the royal house of Tibetan descent and Ladakhi subjects', '藏裔王室与拉达克臣民')])
basic(KUM, [(ABS, None, None, *HILL)], [('place.champawat', None, 1563, 'Champawat (Kali Kumaon)', '金帕沃特（卡利库马盎）'), ('place.almora', 1563, None, 'Almora (Alamnagar)', '阿尔莫拉（阿拉姆讷格尔）')],
      [(HIN, None, None, 'Hindu kings; Shaiva and folk cults (Golu Devata)', '印度教诸王；湿婆派与民间崇拜（戈卢神）')], [('lang.kumaoni', None, None, 'Kumaoni in the copper plates; Sanskrit for religion', '铜版用库马盎语；宗教用梵语')],
      [('eth.kumaoni', None, None, 'the Chand house (claiming Rajput descent from Jhusi) and Kumaoni subjects', '钱德家族（自称出自朱西之拉杰普特）与库马盎臣民')])
basic(GAR, [(ABS, None, None, *HILL)], [('place.devalgarh', None, 1622, 'Devalgarh', '德瓦尔加尔', 'disputed'), ('place.srinagar_garhwal', 1622, None, 'Srinagar (Garhwal), from Mahipat Shah', '斯利那加（加瓦尔），自马希帕特·沙阿起')],
      [(HIN, None, None, 'Hindu kings, guardians of Badrinath', '印度教诸王，巴德里纳特之护持者')], [('lang.garhwali', None, None, 'Garhwali; Sanskrit for religion', '加瓦尔语；宗教用梵语')],
      [('eth.garhwali', None, None, 'the Panwar house and Garhwali subjects', '潘瓦尔家族与加瓦尔臣民')])
basic(KAN, [(ABS, None, None, *HILL)], [('place.sujanpur_tira', None, 1786, 'Sujanpur Tira', '苏詹布尔蒂拉'), ('place.nagarkot', 1786, None, 'Kangra Fort (Nagarkot), recovered in 1786', '康格拉堡（那揭罗科特），1786年收复')],
      [(HIN, None, None, 'Hindu kings (the Bajreshwari temple)', '印度教诸王（巴杰雷什瓦里神庙）')], [('lang.kangri', None, None, 'Kangri (Takri script); Persian for correspondence', '康格拉语（塔克里文）；书信用波斯语')],
      [('eth.kangri', None, None, 'the Katoch house and Kangri subjects', '卡托奇家族与康格拉臣民')])
basic(JAM, [(ABS, None, None, *HILL)], [('place.jammu', None, None, 'Jammu (Purani Mandi, then Mubarak Mandi)', '查谟（旧曼迪，后穆巴拉克曼迪）')],
      [(HIN, None, None, 'Hindu kings', '印度教诸王')], [('lang.dogri', None, None, 'Dogri (Takri script); Persian for correspondence and coins', '多格拉语（塔克里文）；书信与钱币用波斯语')],
      [('eth.dogra', None, None, 'the Jamwal Rajput house and Dogra subjects', '贾姆瓦尔拉杰普特家族与多格拉臣民')])
if BAL:
    basic(BAL, [(ABS, None, None, 'Hereditary Maqpon rajas with kharpon governors', '世袭马克蓬罗阇，兼卡尔蓬地方长官')], [('place.skardu', None, None, 'Skardu (Kharpocho fort)', '斯卡杜（卡尔波乔堡）')],
          [('rel.shia_islam', None, None, 'Noorbakhshia and Shia Islam (the school is not distinguished in the sources read)', '努尔巴赫什派与什叶派伊斯兰教（所读资料未分派别）')],
          [('lang.balti', None, None, 'Balti; Persian at court', '巴尔蒂语；宫廷用波斯语')], [('eth.balti', None, None, 'the Maqpon house and Balti subjects', '马克蓬家族与巴尔蒂臣民')])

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
        if mark and not _ok_mark(pid, mark, s_, e_):
            mark = ''
        d.link_event(eid, pid, role, mark, source=W)
EVS = []
def E(x):
    if x:
        EVS.append(x)
E(ev('Division of the Katyuri kingdom', '迦底乌里王国之分裂', 'evt.partition', 1065, 1065, [(KAT, 'affected', 'end')],
     'After the death of Bir Dev a civil war among his sons ruined the kingdom; the branches of the house declared themselves kings at Sui, Doti, Askot, Baramandal, Katyur and Pali.', '毗罗提婆卒后诸子内战，王国残破；家族诸支于苏伊、多蒂、阿斯科特、巴拉曼达尔、迦底乌尔与帕利各自称王。', certainty='disputed'))
E(ev('Bharati Chand\'s war with Doti', '巴拉蒂·钱德与多蒂之战', 'evt.war', 1437, 1450, [(KUM, 'party', 'start')],
     'Bharati Chand fought the Raikas of Doti for about twelve years and ended their dominance over Kali Kumaon; Ratna Chand defeated Doti again.', '巴拉蒂·钱德与多蒂赖卡交战约十二年，终结其对卡利库马盎之支配；拉特纳·钱德再败多蒂。', certainty='disputed'))
E(ev('Kirti Chand\'s conquests in Kumaon', '基尔蒂·钱德于库马盎之征服', 'evt.unification', 1488, 1503, [(KUM, 'party', '')],
     'Kirti Chand annexed Barahmandal, Pali and Faldakot, completing the unification of the Kumaon garhs under the Chands.', '基尔蒂·钱德并巴拉曼达尔、帕利与法尔达科特，完成钱德统一库马盎诸堡。', certainty='disputed'))
E(ev('Rudra Chand\'s visit to Akbar', '鲁德拉·钱德觐见阿克巴', 'evt.treaty', 1587, 1587, [(KUM, 'party', ''), (MUGHAL, 'party', '')],
     'Reassured by Todar Mal\'s son, Rudra Chand met Akbar at Lahore as "one of the great landlords of India"; the Ain-i-Akbari lists the sarkar of Kumaon and its revenue.', '经托达尔·马尔之子劝说，鲁德拉·钱德于拉合尔觐见阿克巴，被称“印度大地主之一”；《阿克巴则例》载库马盎萨卡尔及其岁入。'))
E(ev('Mughal invasion of Garhwal under Najabat Khan', '纳贾巴特汗之莫卧儿入侵加瓦尔', 'evt.invasion', 1640, 1640, [(GAR, 'affected', ''), (MUGHAL, 'party', '')],
     'Rani Karnavati, regent for Prithvi Shah, repelled the Mughal army of Najabat Khan ("Nakti Rani").', '为普里特维·沙阿摄政之卡尔纳瓦蒂王后击退纳贾巴特汗之莫卧儿军（“割鼻王后”）。'))
E(ev('Kumaon–Mughal campaign against Garhwal', '库马盎与莫卧儿攻加瓦尔之役', 'evt.invasion', 1655, 1655, [(KUM, 'party', ''), (GAR, 'affected', 'phase'), (MUGHAL, 'party', '')],
     'Baz Bahadur Chand joined Shah Jahan\'s forces against Pirthi Sah of Garhwal and took the Terai and the Dun, separated from Garhwal.', '巴兹·巴哈杜尔·钱德联合沙贾汗之军攻加瓦尔之普里特维·沙阿，取特莱与杜恩，使之脱离加瓦尔。'))
E(ev('Baz Bahadur Chand\'s capture of Taklakot', '巴兹·巴哈杜尔·钱德攻取塔克拉科特', 'evt.invasion', 1670, 1670, [(KUM, 'party', ''), (KHOSHUT, 'affected', '')],
     'Baz Bahadur Chand led his army through the Johar pass into western Tibet, then under the Khoshut Khanate, and took the fort of Taklakot.', '巴兹·巴哈杜尔·钱德率军经约哈尔山口入时属和硕特汗国之西藏西部，攻取塔克拉科特堡。', certainty='disputed'))
E(ev('Battle of Bhangani', '班加尼之战', 'evt.battle', 1688, 1688, [(GAR, 'party', '')],
     'Fateh Shah of Garhwal and Bhim Chand of Kahlur with other hill rajas fought Guru Gobind Singh near Paonta (18 September 1688).', '加瓦尔之法特赫·沙阿与卡赫卢尔之比姆·钱德等山地诸罗阇于帕翁塔附近与古鲁戈宾德·辛格交战（1688年9月18日）。',
     start_precision='exact', end_precision='exact', start_month=9, start_day=18, wikidata='Q4870478'))
E(ev('Kumaon capture of Srinagar', '库马盎攻取斯利那加', 'evt.invasion', 1709, 1715, [(KUM, 'party', ''), (GAR, 'affected', 'phase')],
     'Jagat Chand defeated the raja of Garhwal and drove him from Srinagar (1709 onwards; Srinagar held to 1715 in the Mughal records).', '贾加特·钱德击败加瓦尔罗阇，逐之出斯利那加（1709年起；莫卧儿记录称占至1715年）。', certainty='disputed'))
E(ev('Rohilla invasion of Kumaon', '罗希拉入侵库马盎', 'evt.invasion', 1743, 1744, [(KUM, 'affected', 'phase')],
     'Ali Mohammed Khan\'s Rohillas took Almora and stayed seven months until bought off for three lakh rupees; a second invasion was stopped at Barakheri.', '阿里·穆罕默德汗之罗希拉取阿尔莫拉，驻七月，得三十万卢比而去；第二次入侵止于巴拉凯里。'))
E(ev('Garhwal conquest of Kumaon', '加瓦尔征服库马盎', 'evt.invasion', 1779, 1779, [(GAR, 'party', 'phase'), (KUM, 'affected', 'end')],
     'Lalit Shah of Garhwal defeated Mohan Chand and set his son Pradyumna Shah on the throne of Kumaon as Pradyumna Chand.', '加瓦尔之拉利特·沙阿击败莫汉·钱德，立其子普拉迪乌姆纳·沙阿为库马盎王，号普拉迪乌姆纳·钱德。'))
E(ev('Restoration of Mohan Chand', '莫汉·钱德复位', 'evt.restoration', 1786, 1786, [(KUM, 'party', 'start'), (GAR, 'affected', '')],
     'Mohan Chand overthrew Pradyumna Chand and became raja of Kumaon a second time; Pradyumna went to the throne of Garhwal.', '莫汉·钱德推翻普拉迪乌姆纳·钱德，第二次为库马盎罗阇；普拉迪乌姆纳登加瓦尔王位。'))
E(ev('Gorkha conquest of Kumaon', '廓尔喀征服库马盎', 'evt.invasion', 1790, 1790, [(NEP, 'party', ''), (KUM, 'affected', 'end')],
     'Gorkha forces under Bahadur Shah, Jagjit Pande and Amar Singh Thapa invaded from Doti, defeated the Kumaon troops and took Almora; Mahendra Chand fled (EB 1911: Almora captured in 1790).', '巴哈杜尔·沙阿、贾吉特·潘德与阿马尔·辛格·塔帕所率廓尔喀军自多蒂入侵，击败库马盎军并取阿尔莫拉；马亨德拉·钱德出逃（《大英百科全书》1911年版：1790年阿尔莫拉被攻取）。', src=W + ';' + EBW))
E(ev('Gorkha conquest of Garhwal', '廓尔喀征服加瓦尔', 'evt.invasion', 1803, 1804, [(NEP, 'party', ''), (GAR, 'affected', 'end')],
     'The Gorkhas invaded Garhwal (1803) and defeated Pradyumna Shah, who was killed at Khurbura near Dehradun (14 May 1804).', '廓尔喀入侵加瓦尔（1803年），击败普拉迪乌姆纳·沙阿，其战死于德拉敦附近之库尔布拉（1804年5月14日）。', src=W + ';' + EBW))
E(ev('Sansar Chand\'s recovery of Kangra Fort', '桑萨尔·钱德收复康格拉堡', 'evt.treaty', 1786, 1786, [(KAN, 'party', 'phase'), (MISL, 'party', '')],
     'Sansar Chand obtained Kangra Fort from Jai Singh Kanhaiya by treaty in return for territorial concessions in the Punjab, the first Katoch raja to hold it since 1620.', '桑萨尔·钱德以旁遮普之地为交换，与贾伊·辛格·坎海亚立约得康格拉堡，为1620年以来首位据之之卡托奇罗阇。'))
E(ev('Battle of Rehlu', '雷赫卢之战', 'evt.battle', 1794, 1794, [(KAN, 'party', '')],
     'Sansar Chand, with the chief of Guler, defeated Raj Singh of Chamba and the Raja of Nurpur near Rait; Raj Singh was killed and Rehlu passed to Kangra.', '桑萨尔·钱德会同古勒尔首领于赖特附近击败昌巴之拉吉·辛格与努尔普尔罗阇；拉吉·辛格战死，雷赫卢归康格拉。'))
E(ev('Gorkha siege of Kangra', '廓尔喀围康格拉', 'evt.siege', 1806, 1809, [(NEP, 'party', ''), (KAN, 'affected', 'phase')],
     'The Gorkhas and the hill states allied against Sansar Chand invaded Kangra, defeated him and besieged him in Kangra Fort until Ranjit Singh\'s force relieved it.', '廓尔喀与诸山邦联合进攻桑萨尔·钱德，入康格拉，败之并围之于康格拉堡，至兰吉特·辛格之军解围。'))
E(ev('Treaty of Jawalamukhi', '贾瓦拉穆基条约', 'evt.treaty', 1809, 1809, [(KAN, 'party', 'end'), (SIKH, 'party', '')],
     'Sansar Chand surrendered Kangra Fort and his state to Ranjit Singh in return for a fief held under Sikh suzerainty.', '桑萨尔·钱德以康格拉堡及其国交予兰吉特·辛格，换取于锡克宗主下保有之采邑。'))
E(ev('Bhangi attack on Jammu', '班吉米斯尔攻查谟', 'evt.invasion', 1770, 1770, [(JAM, 'affected', ''), (MISL, 'party', '')],
     'Jhanda Singh Bhangi threatened Jammu with an army; Ranjit Dev secured peace by a tribute to the Bhangis.', '詹达·辛格·班吉率军威胁查谟；兰吉特·德夫向班吉纳贡以求和。', certainty='disputed'))
E(ev('Battle of Jammu (1774)', '查谟之战（1774年）', 'evt.battle', 1774, 1774, [(JAM, 'party', ''), (MISL, 'party', '')],
     'In the quarrel between Ranjit Dev and his son Braj Dev both sides called in Sikh misls; the Bhangi chief Jhanda Singh was shot dead.', '兰吉特·德夫与其子布拉吉·德夫相争，双方皆招锡克诸米斯尔；班吉首领詹达·辛格中弹身亡。', wikidata='Q131447767'))
E(ev('Ranjit Dev\'s invasion of Kashmir', '兰吉特·德夫进攻克什米尔', 'evt.invasion', 1779, 1779, [(JAM, 'party', ''), (DURR, 'affected', '')],
     'Ranjit Dev invaded Afghan-ruled Kashmir with 20,000 troops on promises of local support; the governor Haji Karim Dad repelled him.', '兰吉特·德夫凭当地支持之许诺率两万人进攻阿富汗治下之克什米尔；总督哈吉·卡里姆·达德击退之。'))
E(ev('Sikh invasion of Jammu (1787)', '锡克入侵查谟（1787年）', 'evt.invasion', 1787, 1787, [(JAM, 'affected', 'end'), (MISL, 'party', '')],
     'Mahan Singh Sukerchakia sacked Jammu; Braj Dev was killed in the Sikh invasion and Jammu paid tribute to the Sikhs.', '马汉·辛格·苏克查基亚洗劫查谟；布拉吉·德夫死于锡克入侵，查谟向锡克纳贡。', certainty='disputed'))
E(ev('Battle of Gumat', '古马特之战', 'evt.battle', 1808, 1808, [(JAM, 'party', 'end'), (SIKH, 'party', '')],
     'Hukma Singh Chimni\'s Sikh force was defeated at the Tawi opposite the Gumat gate; Jammu agreed a tribute of 73,000 rupees and was annexed by Ranjit Singh soon after (1808; 1812 in other sources).', '胡克马·辛格·奇姆尼之锡克军于古马特门对岸塔维河畔战败；查谟议定年贡七万三千卢比，旋为兰吉特·辛格所吞并（1808年；他说1812年）。', certainty='disputed'))
E(ev('Balti invasion of Ladakh', '巴尔蒂入侵拉达克', 'evt.invasion', 1594, 1594, [(LAD, 'affected', ''), (BAL, 'party', '')],
     'After Jamyang Namgyal attacked Purig, Ali Sher Khan Anchan bypassed the Ladakhi army, occupied Leh and took the king prisoner; the peace gave Purig to Skardu, a tribute and a marriage alliance.', '降央南嘉攻普里格后，阿里·谢尔汗·安钱绕过拉达克军，占列城并俘国王；和约以普里格归斯卡杜，并定纳贡与联姻。', certainty='disputed'))
E(ev('Mughal occupation of Skardu', '莫卧儿占领斯卡杜', 'evt.invasion', 1634, 1637, [(BAL, 'affected', ''), (MUGHAL, 'party', '')],
     'Shah Jahan sent an army from Kashmir under Zafar Khan for Adam Khan against his brother Abdal; Skardu was occupied and Adam Khan reinstalled as a Mughal vassal.', '沙贾汗遣扎法尔汗率克什米尔之军助阿丹汗攻其兄阿卜达尔；斯卡杜被占，阿丹汗作为莫卧儿藩属复位。', certainty='disputed'))
E(ev('Treaty of Tingmosgang', '丁莫冈条约', 'evt.treaty', 1684, 1684, [(LAD, 'party', 'phase')],
     'The peace after the Tibet–Ladakh–Mughal war fixed the frontier with Tibet at Demchok, left Guge, Purang and Rudok to Tibet, kept the Minsar enclave for Ladakh and bound it to tribute missions to Lhasa.', '西藏—拉达克—莫卧儿战争后之和约：定与西藏之界于典角，以古格、普兰与日土归西藏，拉达克保有敏萨尔飞地并须遣使拉萨纳贡。', wikidata='Q130417234'))
E(ev('Dogra invasion of Ladakh', '多格拉入侵拉达克', 'evt.invasion', 1834, 1835, [(LAD, 'affected', 'phase' if A4 else 'end'), (SIKH, 'party', '')],
     'Zorawar Singh, general of Gulab Singh of Jammu under the Sikh Empire, invaded through the Suru valley (1834), defeated the Ladakhi army of Banko Kahlon (spring 1835) and imposed an indemnity of 50,000 rupees and an annual tribute of 20,000.', '锡克帝国下查谟古拉布·辛格之将佐拉瓦尔·辛格经苏鲁河谷入侵（1834年），败班科噶伦之拉达克军（1835年春），课以赔款五万卢比与年贡两万卢比。'))
if A4:
    E(ev('Deposition of Tsepal Namgyal', '次巴南嘉被废', 'evt.succession', 1836, 1836, [(LAD, 'affected', 'end'), (SIKH, 'party', '')],
         'After a revolt instigated by the governor of Kashmir, Zorawar Singh force-marched on Leh, built a fort with a garrison, deposed the Gyalpo to an estate and made the Ladakhi general Ngorub Stanzin king; the Gyalpo was restored in 1838.', '克什米尔总督煽动起事后，佐拉瓦尔·辛格急行至列城，筑堡驻军，废嘉波为采邑主，立拉达克将领恩古鲁·斯坦津为王；1838年嘉波复位。'))
E(ev('Dogra conquest of Baltistan', '多格拉征服巴尔蒂斯坦', 'evt.invasion', 1839, 1840, [(BAL, 'affected', 'end'), (SIKH, 'party', '')],
     'Zorawar Singh invaded Baltistan in the winter of 1839–1840, took Skardu fort after a night assault and set up Muhammad Shah for a tribute of 7,000 rupees.', '佐拉瓦尔·辛格于1839—1840年冬入侵巴尔蒂斯坦，夜袭后取斯卡杜堡，立穆罕默德·沙为年贡七千卢比之纳贡者。'))
lk('E00652', LAD, 'party', 'phase')
lk('E00658', LAD, 'affected', '')
if not A3:
    lk('E00974', LAD, 'party', 'start')

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch records)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Other hill states of the Punjab and Shimla', '旁遮普与西姆拉其他山邦', 700, 1846, 'filter', KAN,
   'About 45–50 hereditary hill states at once between the Chenab and the Jumna (Chamba, Nurpur, Guler, Jaswan, Datarpur, Siba, Kutlehar, Mandi, Suket, Bilaspur (Kahlur), Hindur, Basohli, Bhadrawah, Jasrota, Mankot, Bandralta, Kishtwar, Chenani and the Shimla thakurais): F1 applies, and under R3 a only Kangra under the Katoch and Jammu under the Deva rajas pass F3 by holding the others as tributaries; Kullu, Sirmur and Bashahr are recorded singly; Chamba "always practically maintained its independence" (EB 1911) but held no other state as a dependant in the sources read (S151 C134; S171)',
   '奇纳布河与朱木拿河间同时并存之约45—50个世袭山邦（昌巴、努尔普尔、古勒尔、贾斯万、达塔尔布尔、锡巴、库特莱哈尔、曼迪、苏凯特、比拉斯普尔（卡赫卢尔）、欣杜尔、巴索赫利、巴德拉瓦、贾斯罗塔、曼科特、班德拉尔塔、基什特瓦尔、切纳尼与西姆拉诸塔库拉伊）：F1适用，按R3 a仅卡托奇之康格拉与德瓦诸罗阇之查谟以他邦为纳贡者而通过F3；库卢、锡尔穆尔与巴沙尔分别记录；昌巴“实际上始终保持独立”（《大英百科全书》1911年版），然所读资料中未见其以他邦为依附（S151 C134；S171）', src=W + ';' + EBW)
XC('Kingdom of Kullu', '库卢王国', 1500, 1840, 'filter', KAN,
   'The Rajput kingdom of the upper Beas (Naggar, then Sultanpur under Jagat Singh, 1637–1672), conquered by Ranjit Singh (c. 1812; EB 1911) and annexed by the Sikhs (1839–1840): Jagat Singh\'s and his successors\' gains in Saraj and Lahul are not dated as rule well beyond the valley or over tributary states for about 25 years in the sources read (R3 a, F3; S151 test; S171)',
   '比亚斯河上游之拉杰普特王国（纳加尔，贾加特·辛格时（1637—1672年）迁苏尔坦布尔），为兰吉特·辛格所征服（约1812年；《大英百科全书》1911年版），1839—1840年并于锡克：所读资料中贾加特·辛格及其后继者于萨拉吉与拉胡尔之所得未见有约25年远超本谷或统辖纳贡国之纪年记载（R3 a，F3；S151检验；S171）', src=W + ';' + EBW)
XC('Sirmur (Nahan) State', '锡尔穆尔（纳汉）邦', 1095, 1815, 'filter', GAR,
   'The kingdom of the Prakash rajas at Sirmur and Nahan (from 1621), which joined the Mughal campaigns against Garhwal and took Naraingarh, Morni and Pinjaur from the Sikhs under Kirat Prakash (c. 1750); occupied by the Gorkhas (1803–1814) and restored by the British with a raja of their choice (1815): its "predominant" rank among the Punjab hill states is not a rank the system recognised, and no tributary hill state is dated in the sources read (R3 a, F3; S151 test; S171)',
   '锡尔穆尔与纳汉（1621年起）普拉卡什诸罗阇之王国，曾随莫卧儿攻加瓦尔，基拉特·普拉卡什时（约1750年）自锡克取纳拉因加尔、莫尔尼与平乔尔；1803—1814年为廓尔喀占领，1815年英国另立罗阇复国：其在旁遮普山邦中“居首”之地位非体系所认可之等级，所读资料中亦无其纳贡山邦之纪年记载（R3 a，F3；S151检验；S171）', src=W + ';' + EBW)
XC('Bashahr State', '巴沙尔邦', 1412, 1803, 'filter', GAR,
   'The kingdom of the Sutlej valley and Kinnaur (Kamru, Sarahan, then Rampur), whose Kehri Singh (17th century) is said to have subdued Keonthal, Kothkhai, Kumharsain, Balsan, Theog and Jubbal and made a treaty with Tibet (1683); occupied by the Gorkhas (1803–1815) and a protected Shimla hill state afterwards: Kehri Singh\'s overlordship is undated and not dated for about 25 years in the sources read (R3 a, F3; S151 test; S171)',
   '萨特莱杰河谷与金瑙尔之王国（卡姆鲁、萨拉汉，后兰布尔），其克里·辛格（17世纪）据称降服基翁塔尔、科特凯、昆哈尔赛恩、巴尔桑、特奥格与朱巴尔，并与西藏立约（1683年）；1803—1815年为廓尔喀占领，其后为受保护之西姆拉山邦：所读资料中克里·辛格之宗主地位无纪年，亦无约25年之纪年记载（R3 a，F3；S151检验；S171）')
XC('Katoch kingdom of Kangra before 1620', '1620年以前之康格拉卡托奇王国', 1009, 1620, 'defer', KAN,
   'The Katoch rajas of Kangra (Nagarkot), whose fort was taken by Mahmud (1009) and Firuz Shah (1360) and by Jahangir\'s army (November 1620), after which the rajas were Mughal vassals until Ghamand Chand: possibly an earlier span of the Kingdom of Kangra (S171) under the gate reading of F3, but no dated list of the medieval rajas was read (Hutchison and Vogel, History of the Panjab Hill States, not reachable) (S171)',
   '康格拉（那揭罗科特）之卡托奇诸罗阇，其堡先后为马哈茂德（1009年）、菲鲁兹·沙（1360年）及贾汉吉尔之军（1620年11月）所取，此后诸罗阇为莫卧儿藩属至加曼德·钱德：按F3门槛之理解或为康格拉王国（S171）之较早时段，然未读到中世纪诸罗阇之纪年列表（哈奇森与福格尔《旁遮普山邦史》无法访问）（S171）', src=W + ';' + EBW)
if A3:
    XC('First dynasty of Maryul', '玛域第一王朝', 930, 1460, 'defer', LAD,
       'The kingdom founded by Lhachen Palgyigon at the division of Kyide Nyimagon\'s kingdom (c. 930), with Lhachen Utpala\'s overlordship of Guge (c. 1100) and the division between the kings of Leh and Basgo, until Lhachen Bhagan of Basgo reunited the country (1460): one kingdom with Ladakh in Petech\'s reading, but the S151 screening did not list it, the first dynasty has no dated king list in the sources read, and the division between Leh and Basgo reads as a partition that ended it (S170); deferred (S171 D3 a)',
       '拉钦·贝吉衮于吉德尼玛衮分国时所建之王国（约930年），经拉钦·乌巴拉统辖古格（约1100年）及列城与巴斯戈二王分治，至巴斯戈之拉钦·巴甘重新统一（1460年）：伯戴克视之与拉达克为一国，然S151甄别未列入，所读资料中第一王朝无纪年王表，且列城与巴斯戈之分治可视为终结之之分国（S170）；暂缓（S171 D3 a）')
if not A6:
    XC('Kingdom of Baltistan (Maqpon of Skardu)', '巴尔蒂斯坦王国（斯卡杜马克蓬）', 1565, 1840, 'defer', LAD,
       'The Maqpon kingdom of Skardu under Ghazi Mir (c. 1565–1595) and Ali Sher Khan Anchan (1595–1633), a Mughal vassal from 1634–1637, conquered by the Dogras (1840): the later Maqpon rulers have dated reigns only in lists of doubtful reliability; deferred (S151 C147 test; S171 D6 b)',
       '加齐·米尔（约1565—1595年）与阿里·谢尔汗·安钱（1595—1633年）时之斯卡杜马克蓬王国，1634—1637年起为莫卧儿藩属，1840年为多格拉所征服：后期马克蓬诸王仅于可靠性存疑之列表中有在位年代；暂缓（S151 C147检验；S171 D6 b）')

# ------------------------------------------------------------------ 9. flags (§7c, strict; see notes/scripts/s171_flag_check.py): none recorded

# ------------------------------------------------------------------ 10. administrations (W10)
for name_en, name_zh, typ, s, e, adm, cert, note_en, note_zh in [
        ('Tehri Garhwal under British protection', '英国保护下之德赫里加瓦尔', 'protectorate', 1815, 1947, UK, 'probable',
         'The Kingdom of Garhwal\'s nominal continuation (native polity: the Kingdom of Garhwal): after the Treaty of Sugauli the British annexed eastern Garhwal and restored the western half to Sudarshan Shah as the subordinate state of Tehri (EB 1911: "created by the British after the war with Nepal in 1815"), until Indian independence (S171).',
         '加瓦尔王国之名义延续（本土政权：加瓦尔王国）：《苏高利条约》后英国吞并东加瓦尔，以西半部归苏达山·沙阿为从属之德赫里邦（《大英百科全书》1911年版：“1815年对尼泊尔战争后由英国设立”），至印度独立（S171）。'),
        ('Tehri Garhwal under the Dominion of India', '印度自治领下之德赫里加瓦尔', 'protectorate', 1947, 1949, DOM, 'probable',
         'The accession of Tehri Garhwal to the Dominion of India (1947) until its merger into the United Provinces (1 August 1949) (S171).', '德赫里加瓦尔加入印度自治领（1947年）至并入联合省（1949年8月1日）（S171）。')]:
    d.add_administration(name_en=name_en, name_zh=name_zh, type=typ, start=s, end=e, admin_polity_ids=adm, present_day_codes='IND', certainty=cert,
                         source=W + ';' + EBW, note_en=note_en, note_zh=note_zh, native_polity_id=GAR)

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16): no polygon for any polity of the batch

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchor compared: #6 Western Qin (typical small state)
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
