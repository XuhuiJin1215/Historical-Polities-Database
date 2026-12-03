"""S186 — S3-G06-B2: Mesopotamia and Elam, 2050–1155 BCE. PROPOSED 2026-11-17 (awaiting Xuhui's decisions).
Report notes/sessions/2026-11-17-S186-G06-B2.md. Template: changes/S185_G06_B1.py.
West Asia Rules R1–R8 a (standards v1.51; R1 a: Elam cut by §3.1/§3.3; R2 a: the great kings of the Mari letter, F3, filters).

Batch (S184 plan): First Dynasty of Isin (P00011), Old Babylonian Empire (P00012), Kassite dynasty (P00020). Adds (S184 C019,
C021, C022, C025, C028, C029, C034, C039): Elam under the Shimashki and Sukkalmah kings (R1), Eshnunna, the Old Assyrian city-state,
Larsa, Mari under the Lim dynasty, the Kingdom of Upper Mesopotamia, the First Sealand dynasty, the Middle Elamite kingdom (R1).
Test: Hana (C035, D6). Records: the minor Isin–Larsa kingdoms (C026, filter), the petty kingdoms of Upper Mesopotamia and Syria
(C030, filter), the rebel kings against Samsu-iluna (filter), Simurrum under Iddi-Sin (from S185 X0622, filter). The start of
Assyria (P00026, batch B4) against Assur after Shamshi-Adad's line is decided here (D1). Fetch lines: none (S185 wrote none).
Administrations (W10): none (the land passes between polities in the data).

All dates on the middle chronology (Hammurabi 1792–1750 BCE), as in the data, the CDLI wiki and enwiki's Mesopotamian lists.

Switches (recommendation first; see the report):
  D1 Assur after Shamshi-Adad's line (c. 1735–1363 BCE), tested against the start of Assyria (P00026): 'a' Assyria starts c. 1735
     BCE (Puzur-Sin's liberation of Assur; the Adaside dynasty from c. 1700 continues to 609) with one span: Assur under Mitanni
     (c. 1430–1363) kept its own kings, building, treaties with Babylon and gifts from Egypt, so I2 holds (a vassal relation) |
     'b' the same start with a dependency gap c. 1430–1363 (§3.3a) | 'c' Assyria unchanged (1363); Assur c. 1735–1363 recorded defer
     and settled in B4.
  D2 Start of the Kassite dynasty: 'a' c. 1570 BCE with Agum II, the first Kassite king associated with Babylon (CDLI) | 'b' c. 1530
     BCE with Burnaburiash I, the earliest Kassite confidently attested as ruling Babylon (Beaulieu 2018 in enwiki) | 'c' unchanged
     (1595, the Hittite sack).
  D3 Babylon under Tukulti-Ninurta I (c. 1225–1216 BCE): 'a' a gap in the Kassite span (§3.3: seven years of Assyrian rule with
     three vassal kings; Kashtiliash IV's son Adad-shuma-usur restored the house) | 'b' one span, the three kings kept as rulers
     (disputed; Beaulieu: perhaps rival kings rather than vassals).
  D4 Start of Eshnunna: 'a' c. 2026 BCE with Shu-iliya (Nur-ahum's rule after Ishbi-Erra expelled Subartu, c. 2010, read as Isin's
     backing: his descent is unknown and no Isin governor or tribute is recorded later) | 'b' c. 1985 BCE with Kirikiri, Nur-ahum
     read as Isin's appointee (V1); Shu-iliya's independence is the nominal start.
  D5 Mari under the Lim dynasty: 'a' one polity with a gap 1796–1775 (§3.3: Zimri-Lim of Yahdun-Lim's family, nephew or grandson,
     returned after twenty years of Upper Mesopotamian rule under the same title) | 'b' two polities (Yaggid-Lim to Sumu-Yamam;
     Zimri-Lim), the collateral link not counted (S28).
  D6 Hana (S184 C035): 'a' added for c. 1750–1723 BCE (Yapah-Sumu-abu, Isi-Sumu-abu, Yadikh-Abu: two successive kings with year
     names; ends with Samsu-iluna's victory, Kashtiliashu probably his deputy); the later kings of Hana recorded defer |
     'b' recorded defer as a whole (dates rest on contract typology; settle with Mitanni in B3).

Run from the repo root:  python changes/S186_G06_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')
SW = {k: os.environ.get(f'S186_{k}', 'a') for k in KEYS}
assert SW['D1'] in 'abc' and SW['D2'] in 'abc' and all(SW[k] in 'ab' for k in ('D3', 'D4', 'D5', 'D6')), SW
D1, D2 = SW['D1'], SW['D2']
A3, A4, A5, A6 = (SW[k] == 'a' for k in ('D3', 'D4', 'D5', 'D6'))
d = Data('.', session='S186')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
ISIN, BAB, KAS, ASY, UR3 = 'P00011', 'P00012', 'P00020', 'P00026', 'P00008'
HIT, MIT = 'P00017', 'P00023'
TAG = ('S3-G06-B2 (S186): ', 'S3-G06-B2（S186）：')
CLIO = 'cliopatria'
CDR, WHE = 'cdli_rulers', 'worldhistory_elam'
BUK, BRA = 'buccellati_khana', 'britannica_rise_assyria'
MC = ('Middle chronology. ', '中年代学。')
CR = 'enwiki;' + CDR

# ------------------------------------------------------------------ sources
for args in [
        (BUK, 'G. Buccellati, "The Kingdom and Period of Khana", BASOR 270 (1988) (terqa.org PDF; read through a search extract)', 'https://terqa.org/EL-TQ/Buccellati_1988_Kingdom_and_Period_of_Khana_Part_2.pdf', DATE,
         'Read through a search extract: Yadikh-Abu of Khana appears as an adversary of Samsu-iluna in Samsu-iluna\'s 28th year, which can be set to 1723 BC (middle chronology); the kings in sequence Yapah-[Sumu], Isi-sumu-Abu (oath formulae), Yadikh-Abu (7 year names), Kastiliyasu (4 year names), Sunuhru-Ammu, Ammi-Madar.'),
        (BRA, 'Encyclopaedia Britannica, "Mesopotamia: The rise of Assyria" (read through a search extract)', 'https://www.britannica.com/place/Mesopotamia-historical-region-Asia/The-rise-of-Assyria', DATE,
         'Read through a search extract: Puzur-Ashur III concluded a border treaty with Babylonia about 1480, as did Ashur-bel-nisheshu about 1405; Ashur-nadin-ahhe II (c. 1392–c. 1383) obtained support from Egypt, which sent him gold; Ashur-uballit I, taking parts of north-eastern Mesopotamia from Mitanni, called himself "Great King".')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API)
d.add_term('titles', id='title.sukkalmah', en='Sukkalmah', zh='苏卡尔马赫', gender='m', source=W,
           note_en='"Grand regent": the title of the supreme rulers of Elam c. 1980–1500 BCE, who shared rule with a sukkal of Elam and Shimashki and a sukkal of Susa; kept untranslated (A.4)',
           note_zh='“大摄政”：约前1980—前1500年埃兰最高统治者之号，与埃兰及希马什基之苏卡尔、苏萨之苏卡尔共治；保留原称（A.4）')
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.larsa', 'Larsa', '拉尔萨', 'Tell as-Senkereh', '森凯雷丘', 'IRQ', '31.286', '45.854', 'Q244746',
         'Seat of the kings of Larsa, with the Ebabbar temple of Utu (Shamash)', '拉尔萨诸王驻地，有乌图（沙马什）之埃巴巴尔神庙'),
        ('place.eshnunna', 'Eshnunna', '埃什努纳', 'Tell Asmar', '阿斯马尔丘', 'IRQ', '33.484', '44.728', 'Q375685',
         'Chief city of the Diyala valley, with the temple of Tishpak', '迪亚拉河谷首要城市，有提什帕克神庙'),
        ('place.shubat_enlil', 'Shubat-Enlil', '舒巴特-恩利尔', 'Tell Leilan', '莱兰丘', 'SYR', '36.957', '41.505', 'Q588192',
         'Shamshi-Adad I\'s capital in the Khabur basin (formerly Shehna)', '沙姆希-阿达德一世于哈布尔盆地之都（旧名舍赫纳）'),
        ('place.ekallatum', 'Ekallatum', '埃卡拉图姆', 'Unlocated, on the Tigris near Assur', '未定位，在亚述城附近底格里斯河畔', 'IRQ', '', '', '',
         'Seat of Shamshi-Adad\'s house and of Ishme-Dagan I; the site has not been found', '沙姆希-阿达德家族与伊什梅-达干一世之驻地；遗址未发现'),
        ('place.terqa', 'Terqa', '泰尔卡', 'Tell Ashara', '阿沙拉丘', 'SYR', '34.923', '40.569', 'Q644872',
         'City of Dagan on the middle Euphrates, capital of the land of Hana', '幼发拉底河中游之达干神城，哈纳之地之都'),
        ('place.anshan', 'Anshan', '安善', 'Tal-e Malyan', '马尔扬丘', 'IRN', '30.011', '52.409', 'Q569107',
         'Highland capital of Elam in Fars', '法尔斯之埃兰高地都城'),
        ('place.dur_kurigalzu', 'Dur-Kurigalzu', '杜尔-库里加尔祖', 'Aqar Quf', '阿卡尔库夫', 'IRQ', '33.354', '44.202', 'Q622719',
         'Royal city founded by Kurigalzu I west of Baghdad, with a ziggurat and palace', '库里加尔祖一世于巴格达以西所建王城，有塔庙与王宫'),
        ('place.dur_untash', 'Dur-Untash', '杜尔-温塔什', 'Chogha Zanbil', '恰高·占比尔', 'IRN', '32.008', '48.521', 'Q4523',
         'Temple city with the ziggurat built by Untash-Napirisha south-east of Susa', '温塔什-纳皮里沙于苏萨东南所建之神庙城，有塔庙')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.isin', '31.885', '45.269', 'Q501259'), ('place.babylon', '32.542', '44.421', 'Q5684'), ('place.assur', '35.457', '43.263', 'Q200200')):
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S186)')

# ------------------------------------------------------------------ 1. fields and names (existing polities)
d.set_polity(ISIN, enwiki='Dynasty of Isin', wikidata='Q55610176', source=W)
d.set_polity(BAB, enwiki='Old Babylonian Empire', wikidata='Q733897', source=W + ';' + CLIO)
d.set_polity(KAS, enwiki='Kassite dynasty', wikidata='Q16630263', founder_en='Burnaburiash I' if D2 == 'b' else 'Agum II',
             founder_zh='布尔纳布里亚什一世' if D2 == 'b' else '阿古姆二世', source=W + ';' + CLIO)
for pid, typ, en, zh, nen, nzh in [
        (ISIN, 'historiographic', 'Isin-Larsa period', '伊辛-拉尔萨时期', 'The period of Isin and Larsa after Ur III (c. 2004–1763 BCE) in Assyriological usage', '亚述学所称乌尔第三王朝之后伊辛与拉尔萨之时期（约前2004—前1763年）'),
        (BAB, 'historiographic', 'First Dynasty of Babylon', '巴比伦第一王朝', 'Dynasty I of the Babylonian king lists (the Amorite dynasty)', '巴比伦王表之第一王朝（亚摩利王朝）'),
        (KAS, 'historiographic', 'Third Dynasty of Babylon', '巴比伦第三王朝', 'Dynasty III of the Babylonian king lists', '巴比伦王表之第三王朝'),
        (KAS, 'alternative', 'Karduniash', '卡尔杜尼亚什', 'The Kassite name of Babylonia, used in the Amarna letters', '加喜特人对巴比伦尼亚之称，见于阿马尔纳书信')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. adds (S184 C019–C039; R1 a, R2 a; D4–D6)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
GK = ('R2 a (standards v1.51 I6: the great kings of the Mari letter pass F2(a)): ', 'R2 a（标准v1.51 I6：马里书信所列“大王”依F2(a)通过）：')

def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}

# --- Larsa (C025)
LAR = add('larsa', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Larsa', 'name_zh': '拉尔萨', 'enwiki': 'Larsa', 'wikidata': 'Q244746',
                    'founder_en': 'Gungunum', 'founder_zh': '衮古努姆'},
          [SP(-1932, -1763, CR,
              'S184 C025. ' + GK[0] + 'Rim-Sin of Larsa is one of the five great kings of the Mari letter. The kingdom of Larsa from its independence. Starts c. 1932 BCE: Gungunum, who governed Larsa for Isin, took the royal title, captured Ur and cut Isin off from the Gulf trade; Abisare and Sumuel cut Isin\'s canals. After Silli-Adad (c. 1835), Kudur-Mabuk, chief of the Yamutbal Amorites, set his sons Warad-Sin and Rim-Sin I on the throne; Rim-Sin took Uruk (1803) and Isin (1794) and ruled the south with about 10–15 cities, with Mashkan-shapir as a second capital. Ends 1763 BCE when Hammurabi of Babylon took Larsa after a siege; Rim-Sin II\'s revolt against Samsu-iluna (c. 1742–1736) is recorded with the rebel kingdoms (filter, R2 a). Traditional (nominal) start: c. 2025 BCE (Naplanum, the first name of the Larsa king list; he and his three successors were Amorite chiefs and governors under Isin). ' + MC[0] + T_A[0] + 'year names, royal inscriptions and the Larsa date lists.',
              'S184 C025。' + GK[1] + '拉尔萨之里姆-辛为马里书信所列五大王之一。拉尔萨王国，自其独立起。约前1932年为始：为伊辛治理拉尔萨之衮古努姆称王，取乌尔，断伊辛海湾之贸易；阿比萨雷与苏穆埃勒截断伊辛之运河。西利-阿达德（约前1835年）之后，亚穆特巴勒亚摩利部落首领库杜尔-马布克立其子瓦拉德-辛与里姆-辛一世为王；里姆-辛取乌鲁克（前1803年）与伊辛（前1794年），统南方约十至十五城，以马什坎-沙皮尔为第二都城。前1763年止：巴比伦之汉谟拉比围取拉尔萨；里姆-辛二世反萨姆苏-伊卢纳之叛（约前1742—前1736年）列入叛王诸国之记录（filter，R2 a）。传统（名义）起始：约前2025年（拉尔萨王表首名纳普拉努姆；其与后继三人为伊辛治下之亚摩利酋长与总督）。' + MC[1] + T_A[1] + '年名、王室铭文与拉尔萨年名表。')],
          [P(-1932, -1834, 'Gungunum\'s dynasty', '衮古努姆之王朝',
             'From Gungunum\'s kingship (c. 1932 BCE): the capture of Ur, the canal war with Isin, the rebuilding of Nur-Adad and Sin-iddinam, until Kudur-Mabuk set Warad-Sin on the throne (c. 1834 BCE).',
             '自衮古努姆称王（约前1932年）起：取乌尔，与伊辛争运河，努尔-阿达德与辛-伊丁纳姆之重建，至库杜尔-马布克立瓦拉德-辛为王（约前1834年）止。'),
           P(-1834, -1794, 'Warad-Sin and the early Rim-Sin', '瓦拉德-辛与里姆-辛前期',
             'From Warad-Sin\'s accession under his father Kudur-Mabuk (c. 1834 BCE): the house of the Yamutbal, the wars with Uruk, Isin and Babylon and Rim-Sin\'s conquest of Uruk (1803), until he took Isin (1794 BCE).',
             '自瓦拉德-辛于其父库杜尔-马布克治下即位（约前1834年）起：亚穆特巴勒之家，与乌鲁克、伊辛、巴比伦之战，里姆-辛取乌鲁克（前1803年），至其取伊辛（前1794年）止。'),
           P(-1794, -1763, 'Rim-Sin I after the conquest of Isin', '取伊辛后之里姆-辛一世',
             'From the conquest of Isin (1794 BCE): Rim-Sin I master of southern Mesopotamia in the age of the Mari letters, with Mashkan-shapir as second capital, until Hammurabi took Larsa (1763 BCE).',
             '自取伊辛（前1794年）起：马里书信时代里姆-辛一世为南美索不达米亚之主，以马什坎-沙皮尔为第二都城，至汉谟拉比取拉尔萨（前1763年）止。')],
          CR, TAG[0] + 'S184 C025 added (R2 a)')

# --- Eshnunna (C021; D4)
ESH_S = -2026 if A4 else -1985
ESH_EN_A = ('Starts c. 2026 BCE: Shu-iliya, son of Ur\'s governor Ituria, broke away from Ibbi-Sin and ruled the land of Warum as steward of the god Tishpak, whom the rulers called king; after Subartu\'s brief seizure, Nur-ahum ruled with the backing of Ishbi-Erra of Isin (c. 2010; S186 D4 a: his descent is unknown and no Isin governor or tribute is recorded later), and Kirikiri and his son Bilalama founded a new line. ')
ESH_ZH_A = ('约前2026年为始：乌尔总督伊图里亚之子舒-伊利亚脱离伊比-辛，以提什帕克神之管家统治瓦鲁姆之地，统治者尊神为王；苏巴尔图短暂占据之后，努尔-阿洪在伊辛之伊什比-埃拉支持下统治（约前2010年；S186 D4 a：其出身不明，此后无伊辛总督或贡赋之记载），继而基里基里与其子比拉拉马另立一系。')
ESH_EN_B = ('Starts c. 1985 BCE with Kirikiri, who ousted Nur-ahum, the ruler Ishbi-Erra of Isin had installed after expelling Subartu (c. 2010; V1, S186 D4 b), and founded a line with his son Bilalama; the rulers called the god Tishpak king and themselves his stewards. Nominal start: c. 2026 BCE (Shu-iliya, son of Ur\'s governor Ituria, broke away from Ibbi-Sin). ')
ESH_ZH_B = ('约前1985年为始，以基里基里为首：其逐努尔-阿洪（伊辛之伊什比-埃拉逐苏巴尔图后所立之统治者，约前2010年；V1，S186 D4 b），与其子比拉拉马另立一系；统治者尊提什帕克神为王，自称其管家。名义起始：约前2026年（乌尔总督伊图里亚之子舒-伊利亚脱离伊比-辛）。')
ESH = add('eshnunna', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Eshnunna', 'name_zh': '埃什努纳', 'enwiki': 'Eshnunna', 'wikidata': 'Q375685',
                       'founder_en': 'Shu-iliya' if A4 else 'Kirikiri', 'founder_zh': '舒-伊利亚' if A4 else '基里基里'},
          [SP(ESH_S, -1762, CR,
              'S184 C021. ' + GK[0] + 'Ibal-pi-El of Eshnunna is one of the five great kings of the Mari letter. The kingdom of Eshnunna in the Diyala valley. ' + (ESH_EN_A if A4 else ESH_EN_B) + 'From Ipiq-Adad II (c. 1857) the rulers took the royal title again and Eshnunna united the Diyala and reached the Tigris and the middle Euphrates; Dadusha and Ibal-pi-El II were great kings beside Shamshi-Adad and Hammurabi. Elam took Eshnunna and killed Ibal-pi-El II (c. 1765); the army made Silli-Sin king. Ends 1762 BCE (Hammurabi\'s year 31), when Babylon occupied Eshnunna; the later kingdom of Lipissa and Iluni under Samsu-iluna is recorded with the rebel kingdoms (filter, R2 a). ' + MC[0] + T_A[0] + 'year names, royal inscriptions, the Laws of Eshnunna and the Mari letters.',
              'S184 C021。' + GK[1] + '埃什努纳之伊巴勒-皮-埃勒为马里书信所列五大王之一。迪亚拉河谷之埃什努纳王国。' + (ESH_ZH_A if A4 else ESH_ZH_B) + '自伊皮克-阿达德二世（约前1857年）起统治者复称王，埃什努纳统一迪亚拉河谷，兵及底格里斯河与幼发拉底河中游；达杜沙与伊巴勒-皮-埃勒二世与沙姆希-阿达德、汉谟拉比并为大王。埃兰取埃什努纳，杀伊巴勒-皮-埃勒二世（约前1765年）；军队立西利-辛为王。前1762年止（汉谟拉比第31年），巴比伦占领埃什努纳；萨姆苏-伊卢纳时利皮萨与伊卢尼之王国列入叛王诸国之记录（filter，R2 a）。' + MC[1] + T_A[1] + '年名、王室铭文、《埃什努纳法典》与马里书信。')],
          [P(ESH_S, -1857, 'Rulers as stewards of Tishpak', '提什帕克之管家',
             ('Long phase: no datable turning point is recorded between Shu-iliya and Ipiq-Adad II. ' if A4 else '') + 'From ' + ('Shu-iliya\'s independence (c. 2026 BCE)' if A4 else 'Kirikiri (c. 1985 BCE)') + ': rulers as stewards (ensi) of the god Tishpak, Bilalama\'s marriage alliance with Elam and his palace, and the smaller rulers after him, until Ipiq-Adad II took the royal title (c. 1857 BCE).',
             ('长阶段：舒-伊利亚至伊皮克-阿达德二世之间无可考年代之转折。' if A4 else '') + '自' + ('舒-伊利亚独立（约前2026年）' if A4 else '基里基里（约前1985年）') + '起：统治者为提什帕克神之管家（恩西），比拉拉马与埃兰联姻并建王宫，其后诸小统治者，至伊皮克-阿达德二世称王（约前1857年）止。'),
           P(-1857, -1790, 'Ipiq-Adad II and Naram-Sin', '伊皮克-阿达德二世与纳拉姆-辛',
             'From Ipiq-Adad II\'s kingship (c. 1857 BCE): the royal title restored, the Diyala united and the Tigris reached, Naram-Sin\'s campaigns to the north, and the short reigns after him, until Dadusha (c. 1790 BCE).',
             '自伊皮克-阿达德二世称王（约前1857年）起：复称王号，统一迪亚拉河谷，兵及底格里斯河，纳拉姆-辛北征，其后诸短暂之王，至达杜沙（约前1790年）止。'),
           P(-1790, -1762, 'Dadusha and Ibal-pi-El II', '达杜沙与伊巴勒-皮-埃勒二世',
             'From Dadusha (c. 1790 BCE): the Laws of Eshnunna, alliance with Shamshi-Adad, Ibal-pi-El II\'s wars with Mari and Babylon, the Elamite capture (c. 1765) and Silli-Sin\'s reign, until Hammurabi occupied Eshnunna (1762 BCE).',
             '自达杜沙（约前1790年）起：《埃什努纳法典》，与沙姆希-阿达德结盟，伊巴勒-皮-埃勒二世与马里、巴比伦之战，埃兰攻占（约前1765年）与西利-辛在位，至汉谟拉比占领埃什努纳（前1762年）止。')],
          CR, TAG[0] + 'S184 C021 added (R2 a; D4 ' + SW['D4'] + ')')

# --- Mari under the Lim dynasty (C028; D5)
MARI_S1 = SP(-1830, -1796, CR,
             'S184 C028. ' + GK[0] + 'the king of Mari is a great king of the Mari letters. The kingdom of the Lim house over Mari and the Bensim\'alite tribes. Starts c. 1830 BCE with Yaggid-Lim, who ruled from Suprum near Mari and fought Ila-kabkabu, Shamshi-Adad\'s father; his son Yahdun-Lim (c. 1820–1797), "king of Mari, Tuttul and the land of Hana", took Mari, rebuilt the walls of Mari and Terqa and campaigned to the Mediterranean. Sumu-Yamam was murdered and Shamshi-Adad took Mari (c. 1796 BCE), ending the span. Dates from enwiki (middle chronology); CDLI gives Yahdun-Lim 1810–1794 and Sumu-Yamam 1793–1792. The shakkanakku dynasty ended c. 1900 (G06-B1) and is not continued (§3.3). ' + (
                 '' if A5 else 'S186 D5 b: Zimri-Lim\'s kingdom is a separate polity. ') + T_A[0] + 'Yahdun-Lim\'s inscriptions and year names and the Mari archive.',
             'S184 C028。' + GK[1] + '马里之王为马里书信中之大王。利姆家族统治马里与本西马勒部落之王国。约前1830年为始，以亚吉德-利姆为首：其以马里附近之苏普鲁姆为驻地，与沙姆希-阿达德之父伊拉-卡布卡布交战；其子亚赫敦-利姆（约前1820—前1797年）号“马里、图图勒与哈纳之地之王”，取马里，重建马里与泰尔卡城墙，远征地中海。苏穆-亚马姆遇弑，沙姆希-阿达德取马里（约前1796年），本段止。年代据英文维基（中年代学）；CDLI作亚赫敦-利姆前1810—前1794年、苏穆-亚马姆前1793—前1792年。沙卡纳库王朝约前1900年终（G06-B1），不相接续（§3.3）。' + (
                 '' if A5 else 'S186 D5 b：齐姆里-利姆之王国另为一政权。') + T_A[1] + '亚赫敦-利姆之铭文与年名及马里档案。')
ZL_EN = ('Zimri-Lim, of Yahdun-Lim\'s family (his nephew or grandson; he called himself his son), returned from exile with the support of Yarim-Lim of Yamhad and took Mari (c. 1775 BCE) as king of Mari and the land of the Bensim\'alites; his palace archive of some 20,000 tablets records the whole Near East. He allied with Hammurabi, who took Mari (1761 BCE) and destroyed it (1759). ')
ZL_ZH = ('亚赫敦-利姆家族之齐姆里-利姆（其侄或孙；自称其子）得亚姆哈德之亚里姆-利姆支持自流亡归来，取马里（约前1775年），为马里与本西马勒之地之王；其王宫档案约两万件泥板，记载整个近东。其与汉谟拉比结盟，后者取马里（前1761年）并毁之（前1759年）。')
MARI_S2 = SP(-1775, -1761, CR,
             'After a gap (1796–1775: Shamshi-Adad\'s kingdom of Upper Mesopotamia ruled Mari through his son Yasmah-Addu, then the usurper Ishar-Lim for a few months), ' + ZL_EN + TAG[0] + '§3.3 holds: the same house returns under the same title after a gap of under 25 years (S186 D5 a; Charpin 2008 and Ziegler 2017 in enwiki "Zimri-Lim").',
             '经中断（1796—1775年：沙姆希-阿达德之上美索不达米亚王国以其子亚斯马赫-阿杜统治马里，继有篡位者伊沙尔-利姆数月）后，' + ZL_ZH + TAG[1] + '§3.3成立：同一家族以同一称号于不足25年之中断后复位（S186 D5 a；英文维基“齐姆里-利姆”引沙尔潘2008年与齐格勒2017年）。', tag=False)
MP1 = P(-1830, -1796, 'Yaggid-Lim and Yahdun-Lim', '亚吉德-利姆与亚赫敦-利姆',
        'From Yaggid-Lim at Suprum (c. 1830 BCE): Yahdun-Lim\'s capture of Mari, his walls and canals and his march to the Mediterranean, until Shamshi-Adad took Mari after Sumu-Yamam\'s murder (c. 1796 BCE).',
        '自苏普鲁姆之亚吉德-利姆（约前1830年）起：亚赫敦-利姆取马里，筑城开渠，进军地中海，至苏穆-亚马姆遇弑后沙姆希-阿达德取马里（约前1796年）止。')
MP2 = P(-1775, -1761, 'Reign of Zimri-Lim', '齐姆里-利姆在位时期',
        'From Zimri-Lim\'s return (c. 1775 BCE): the age of the Mari letters, wars with Eshnunna and Elam and alliance with Babylon and Yamhad, until Hammurabi took Mari (1761 BCE).',
        '自齐姆里-利姆复位（约前1775年）起：马里书信时代，与埃什努纳、埃兰交战，与巴比伦、亚姆哈德结盟，至汉谟拉比取马里（前1761年）止。')
MARF = {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Mari', 'name_zh': '马里', 'enwiki': 'Mari, Syria'}
if A5:
    MARI = add('mari_lim', {**MARF, 'qualifier_en': 'Lim dynasty', 'qualifier_zh': '利姆王朝', 'founder_en': 'Yaggid-Lim', 'founder_zh': '亚吉德-利姆'},
               [MARI_S1, MARI_S2], [MP1, MP2], CR, TAG[0] + 'S184 C028 added (R2 a; D5 a: one polity with a gap 1796–1775)')
    MARZ = MARI
else:
    MARI = add('mari_lim', {**MARF, 'qualifier_en': 'Yaggid-Lim to Sumu-Yamam', 'qualifier_zh': '亚吉德-利姆至苏穆-亚马姆', 'founder_en': 'Yaggid-Lim', 'founder_zh': '亚吉德-利姆'},
               [MARI_S1], [MP1], CR, TAG[0] + 'S184 C028 added (R2 a; D5 b)')
    MARZ = add('mari_zimri', {**MARF, 'qualifier_en': 'Zimri-Lim', 'qualifier_zh': '齐姆里-利姆', 'founder_en': 'Zimri-Lim', 'founder_zh': '齐姆里-利姆'},
               [SP(-1775, -1761, CR, 'S184 C028 (S186 D5 b: a new polity, the collateral link to Yahdun-Lim not counted under §3.3 as read in S28). ' + GK[0] + 'Zimri-Lim is a great king of the Mari letters. ' + ZL_EN + MC[0] + T_A[0] + 'the Mari archive.',
                   'S184 C028（S186 D5 b：新政权，依S28之§3.3解读，与亚赫敦-利姆之旁系关系不计）。' + GK[1] + '齐姆里-利姆为马里书信中之大王。' + ZL_ZH + MC[1] + T_A[1] + '马里档案。')],
               [{**MP2, 'note_en': MP2['note_en'], 'note_zh': MP2['note_zh']}], CR, TAG[0] + 'S184 C028 added (R2 a; D5 b)')

# --- Old Assyrian city-state (C022)
OAS = add('old_assur', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Assur', 'name_zh': '亚述城', 'qualifier_en': 'Old Assyrian city-state', 'qualifier_zh': '古亚述城邦',
                        'enwiki': 'Old Assyrian period', 'wikidata': 'Q15782728', 'founder_en': 'Puzur-Ashur I', 'founder_zh': '普祖尔-亚述一世'},
          [SP(-2025, -1808, CR,
              'S184 C022 (a city-state culture of its own in Hansen 2000, tested singly). The city-state of Assur after Ur III. Starts c. 2025 BCE with Puzur-Ashur I, probably the first independent ruler after Ur\'s governor Zariqum, whose dynasty ruled as steward of the god Ashur (išši\'ak Aššur) beside the city assembly; Ilu-shuma proclaimed the "freedom" of the merchants of the south, and from Erishum I (1974) the merchants of Assur ran the tin and textile trade with Kanesh in Anatolia, dated by yearly eponyms. Ends c. 1808 BCE when Shamshi-Adad I of Ekallatum deposed Erishum II and took Assur. Traditional (nominal) start: the seventeen "kings who lived in tents" of the Assyrian King List. ' + MC[0] + T_A[0] + 'royal inscriptions from Assur and the eponym lists and letters of the Kanesh archive (over 22,000 tablets).',
              'S184 C022（汉森2000年视为独立之城邦文化，单独检验）。乌尔第三王朝之后之亚述城邦。约前2025年为始，以普祖尔-亚述一世为首：其或为乌尔总督扎里库姆之后首位独立统治者，其王朝以亚述神之管家（išši\'ak Aššur）与城市议会共治；伊卢-舒马宣布南方商人之“自由”，自埃里舒姆一世（前1974年）起亚述商人经营与安纳托利亚卡内什之锡与纺织品贸易，以年度名年官纪年。约前1808年止：埃卡拉图姆之沙姆希-阿达德一世废埃里舒姆二世，取亚述城。传统（名义）起始：《亚述王表》之十七位“居于帐中之王”。' + MC[1] + T_A[1] + '亚述城之王室铭文及卡内什档案之名年官表与书信（逾两万二千件泥板）。')],
          [P(-2025, -1974, 'Puzur-Ashur I to Ilu-shuma', '普祖尔-亚述一世至伊卢-舒马',
             'From Puzur-Ashur I (c. 2025 BCE): Assur independent after Ur III, Shalim-ahum\'s temple of Ashur and Ilu-shuma\'s "freedom" for the merchants of the south, until Erishum I (1974 BCE).',
             '自普祖尔-亚述一世（约前2025年）起：乌尔第三王朝之后亚述独立，沙利姆-阿洪之亚述神庙，伊卢-舒马予南方商人“自由”，至埃里舒姆一世（前1974年）止。'),
           P(-1974, -1880, 'Erishum I to Sargon I', '埃里舒姆一世至萨尔贡一世',
             'From Erishum I (1974 BCE): the eponym system, the laws of the city assembly and the height of the Kanesh trade (kārum level II), until the death of Sargon I (1881 BCE).',
             '自埃里舒姆一世（前1974年）起：名年官制度，城市议会之法律，卡内什贸易之鼎盛（商站第二层），至萨尔贡一世之卒（前1881年）止。'),
           P(-1880, -1808, 'Puzur-Ashur II to Erishum II', '普祖尔-亚述二世至埃里舒姆二世',
             'From Puzur-Ashur II (1880 BCE): the trade interrupted with the destruction of the Kanesh kārum and later resumed, until Shamshi-Adad I took Assur (c. 1808 BCE).',
             '自普祖尔-亚述二世（前1880年）起：卡内什商站被毁而贸易中断，后复兴，至沙姆希-阿达德一世取亚述城（约前1808年）止。')],
          CR, TAG[0] + 'S184 C022 added')

# --- Kingdom of Upper Mesopotamia (C029)
UMK = add('upper_meso', {'evidence_tier': 'A', 'present_day_codes': 'IRQ;SYR', 'name_en': 'Kingdom of Upper Mesopotamia', 'name_zh': '上美索不达米亚王国',
                         'enwiki': 'Kingdom of Upper Mesopotamia', 'wikidata': 'Q140544569', 'founder_en': 'Shamshi-Adad I', 'founder_zh': '沙姆希-阿达德一世'},
          [SP(-1808, -1735, CR,
              'S184 C029 (passes under both R2 options: a great kingdom of its time and by F3, holding Assur and Mari). The kingdom of Shamshi-Adad I and his house. Starts c. 1808 BCE: Shamshi-Adad, an Amorite who had inherited Ekallatum, took Assur from Erishum II (the Assyrian King List counts him), then Mari (c. 1796) and the Khabur, ruling from Shubat-Enlil with his sons as kings at Ekallatum (Ishme-Dagan) and Mari (Yasmah-Addu). After his death (1776) Zimri-Lim retook Mari and Eshnunna the west; Ishme-Dagan kept a rump kingdom of Ekallatum and Assur, at times dependent on Eshnunna, Elam and Babylon, and his descendants Mut-Ashkur, Rimush and Asinum followed. Ends c. 1735 BCE when Puzur-Sin drove Asinum, "of foreign seed", from Assur. ' + MC[0] + T_A[0] + 'the Mari archive and the Shemshara, Chagar Bazar and Tell Leilan tablets.',
              'S184 C029（R2两种选项下皆通过：当时之大王国，且依F3据有亚述城与马里）。沙姆希-阿达德一世及其家族之王国。约前1808年为始：继承埃卡拉图姆之亚摩利人沙姆希-阿达德自埃里舒姆二世手中取亚述城（《亚述王表》列其名），继取马里（约前1796年）与哈布尔河流域，以舒巴特-恩利尔为都，立其子为埃卡拉图姆之王（伊什梅-达干）与马里之王（亚斯马赫-阿杜）。其卒（前1776年）后，齐姆里-利姆复取马里，埃什努纳取西部；伊什梅-达干保有埃卡拉图姆与亚述城之残余王国，时而依附埃什努纳、埃兰与巴比伦，其后裔穆特-阿什库尔、里木什与阿西努姆相继。约前1735年止：普祖尔-辛将“异族之种”阿西努姆逐出亚述城。' + MC[1] + T_A[1] + '马里档案与舍姆沙拉、查加尔巴扎尔、莱兰丘泥板。')],
          [P(-1808, -1776, 'Reign of Shamshi-Adad I', '沙姆希-阿达德一世在位时期',
             'From the capture of Assur (c. 1808 BCE): the conquest of Mari and the Khabur, Shubat-Enlil as capital, the eastern wars against Arrapha, Qabra and Nurrugum, with his sons at Ekallatum and Mari, until his death (1776 BCE).',
             '自取亚述城（约前1808年）起：征服马里与哈布尔河流域，以舒巴特-恩利尔为都，东征阿拉法、卡布拉与努鲁古姆，二子分镇埃卡拉图姆与马里，至其卒（前1776年）止。'),
           P(-1776, -1735, 'Ishme-Dagan\'s kingdom and his heirs', '伊什梅-达干之王国及其后裔',
             'From Shamshi-Adad\'s death (1776 BCE): the loss of Mari and the west, Ishme-Dagan\'s rump kingdom of Ekallatum and Assur between Eshnunna, Elam and Babylon, and his successors, until Puzur-Sin took Assur (c. 1735 BCE).',
             '自沙姆希-阿达德之卒（前1776年）起：失马里与西部，伊什梅-达干据埃卡拉图姆与亚述城之残余王国，周旋于埃什努纳、埃兰与巴比伦之间，其后裔相继，至普祖尔-辛取亚述城（约前1735年）止。')],
          CR, TAG[0] + 'S184 C029 added')

# --- First Sealand dynasty (C034)
SEA = add('sealand', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'First Sealand dynasty', 'name_zh': '第一海国王朝',
                      'enwiki': 'First Sealand dynasty', 'wikidata': 'Q7440601', 'founder_en': 'Ilum-ma-ili', 'founder_zh': '伊卢姆-马-伊利'},
          [SP(-1732, -1475, CR,
              'S184 C034 (passes under both R2 options: after the Mari period the system is below the F1 threshold). The kingdom of the "Sealand" in the marshes of southern Babylonia, which broke away from Babylon. Starts c. 1732 BCE: Ilum-ma-ili, contemporary of Samsu-iluna and Abi-eshuh, fought Babylon and took the south; the later kings bore Sumerian-style names and ruled from a capital not yet found (Dur-Enlil is proposed; the king lists call the dynasty "of Urukug"). Gulkishar fought Samsu-ditana; the archives of Peshgaldaramesh and Ayadaragalama (the Schøyen tablets and the fortress of Tell Khaiber near Ur) show a working state. Ends c. 1475 BCE when the Kassite Ulamburiash defeated Ea-gamil, who fled to Elam (dates after Beaulieu 2018 in enwiki; CDLI gives Ilum-ma-ili c. 1732 and the early kings in the 17th century). ' + MC[0] + T_A[0] + 'the Schøyen and Tell Khaiber archives and year names at Nippur.',
              'S184 C034（R2两种选项下皆通过：马里时期之后该体系低于F1门槛）。巴比伦尼亚南部沼泽之“海国”王国，脱离巴比伦而立。约前1732年为始：与萨姆苏-伊卢纳及阿比-埃舒赫同时之伊卢姆-马-伊利与巴比伦交战，取南方；后来诸王用苏美尔式之名，都城尚未发现（或为杜尔-恩利尔；王表称此王朝“属乌鲁库格”）。古尔基沙尔与萨姆苏-迪塔纳交战；佩什加尔达拉梅什与阿亚达拉加拉马之档案（舍恩泥板与乌尔附近之凯伯丘要塞）显示国家运作正常。约前1475年止：加喜特之乌兰布里亚什败埃亚-加米勒，后者逃往埃兰（年代据英文维基所引博利厄2018年；CDLI作伊卢姆-马-伊利约前1732年，早期诸王在前17世纪）。' + MC[1] + T_A[1] + '舍恩与凯伯丘档案及尼普尔之年名。', cert='disputed')],
          [P(-1732, -1600, 'Ilum-ma-ili to Shushshi', '伊卢姆-马-伊利至舒什',
             'From Ilum-ma-ili\'s revolt against Samsu-iluna (c. 1732 BCE): the Sealand kingdom in the south beside Babylon, through Itti-ili-nibi, Damqi-ilishu, Ishkibal and Shushshi, until Gulkishar (c. 1600 BCE).',
             '自伊卢姆-马-伊利反萨姆苏-伊卢纳（约前1732年）起：与巴比伦并立于南方之海国王国，历伊提-伊利-尼比、达姆基-伊利舒、伊什基巴勒与舒什，至古尔基沙尔（约前1600年）止。'),
           P(-1600, -1475, 'Gulkishar to Ea-gamil', '古尔基沙尔至埃亚-加米勒',
             'From Gulkishar (c. 1600 BCE), who fought Samsu-ditana: the archives of Peshgaldaramesh and Ayadaragalama and the fortress of Tell Khaiber, until Ulamburiash conquered the Sealand (c. 1475 BCE).',
             '自与萨姆苏-迪塔纳交战之古尔基沙尔（约前1600年）起：佩什加尔达拉梅什与阿亚达拉加拉马之档案及凯伯丘要塞，至乌兰布里亚什征服海国（约前1475年）止。')],
          CR, TAG[0] + 'S184 C034 added')

# --- Elam under the Shimashki and Sukkalmah kings (C019, R1 a)
SHS = add('shimashki_sukkalmah', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Elam', 'name_zh': '埃兰', 'qualifier_en': 'Shimashki and Sukkalmah kings',
                                  'qualifier_zh': '希马什基与苏卡尔马赫诸王', 'enwiki': 'Sukkalmah dynasty', 'wikidata': 'Q16611086', 'founder_en': 'Girnamme', 'founder_zh': '吉尔纳美'},
          [SP(-2050, -1500, 'enwiki;' + WHE,
              'S184 C019 (R1 a, standards v1.51: Elam under the Shimashki and Sukkalmah kings, c. 2050–1500 BCE, one polity; the sukkalmah grew out of the Shimashki house, an internal change, v1.11; Elam is a great king under R2 a). Starts c. 2050 BCE with the kings of Shimashki in the Zagros attested in Ur III texts of Shulgi\'s last years (Girnamme, Tazitta, Ebarti I), at war and in marriage alliance with Ur; Kindattu took Susa and sacked Ur (2004), leading Ibbi-Sin captive to Anshan. Ebarti II (c. 1980) founded the line of the sukkalmah ("grand regent"), who ruled with a sukkal of Elam and Shimashki and a sukkal of Susa, succession passing to the "son of the sister" of Shilhaha. Siwe-palar-huppak, a great king of the Mari letters, took Eshnunna (1765) and was driven back by Hammurabi\'s coalition. Ends c. 1500 BCE with the last sukkalmahs (Kuk-Nashur IV), after which Elam\'s history is lost until the Middle Elamite kings (c. 1450; gap over §3.3\'s 25 years). Dates are approximate and the order of many rulers uncertain (enwiki lists; WHE). ' + T_A[0] + 'Ur III and Isin–Larsa records, the Susa tablets and the Mari letters.',
              'S184 C019（R1 a，标准v1.51：希马什基与苏卡尔马赫诸王治下之埃兰，约前2050—前1500年，为一政权；苏卡尔马赫出自希马什基家族，属内部更替，v1.11；依R2 a埃兰为大王）。约前2050年为始，以舒尔吉晚年乌尔第三王朝文书所见之扎格罗斯山希马什基诸王为首（吉尔纳美、塔齐塔、埃巴尔提一世），与乌尔时战时婚；金达图取苏萨，洗劫乌尔（前2004年），掳伊比-辛至安善。埃巴尔提二世（约前1980年）开苏卡尔马赫（“大摄政”）一系，与埃兰及希马什基之苏卡尔、苏萨之苏卡尔共治，王位传于希尔哈哈“姊妹之子”。马里书信中之大王西韦-帕拉尔-胡帕克取埃什努纳（前1765年），为汉谟拉比之联盟击退。约前1500年止，以最后之苏卡尔马赫（库克-纳舒尔四世）为限，此后埃兰史事湮没，至中埃兰诸王（约前1450年；中断逾§3.3之25年）。年代皆约数，多位统治者之次序不明（英文维基列表；WHE）。' + T_A[1] + '乌尔第三王朝与伊辛-拉尔萨时期之记载、苏萨泥板与马里书信。', cert='disputed')],
          [P(-2050, -1980, 'The kings of Shimashki', '希马什基诸王',
             'From the Shimashki kings of Shulgi\'s last years (c. 2050 BCE): the wars and marriages with Ur, Kindattu\'s sack of Ur (2004) and the rule of Susa and Anshan by his sons, until Ebarti II (c. 1980 BCE).',
             '自舒尔吉晚年之希马什基诸王（约前2050年）起：与乌尔之战争与联姻，金达图洗劫乌尔（前2004年），其子统治苏萨与安善，至埃巴尔提二世（约前1980年）止。'),
           P(-1980, -1778, 'The first sukkalmahs', '早期苏卡尔马赫',
             'Long phase: the order and dates of the early sukkalmahs are uncertain and no datable turning point is recorded. From Ebarti II (c. 1980 BCE): the shared rule of the sukkalmah and the sukkals, Shilhaha\'s house and Atta-hushu at Susa, until Siwe-palar-huppak (c. 1778 BCE).',
             '长阶段：早期苏卡尔马赫之次序与年代不明，无可考年代之转折。自埃巴尔提二世（约前1980年）起：苏卡尔马赫与诸苏卡尔共治，希尔哈哈之家与苏萨之阿塔-胡舒，至西韦-帕拉尔-胡帕克（约前1778年）止。'),
           P(-1778, -1698, 'Elam in the age of the Mari letters', '马里书信时代之埃兰',
             'From Siwe-palar-huppak (c. 1778 BCE): Elam a great king beside Babylon and Mari, its capture of Eshnunna (1765) and defeat by Hammurabi\'s coalition, Kutir-Nahhunte I\'s wars, until Temti-Agun II (c. 1698 BCE).',
             '自西韦-帕拉尔-胡帕克（约前1778年）起：埃兰与巴比伦、马里并为大王，攻取埃什努纳（前1765年）而为汉谟拉比之联盟所败，库提尔-纳洪特一世之战事，至泰姆提-阿根二世（约前1698年）止。'),
           P(-1698, -1500, 'The later sukkalmahs', '晚期苏卡尔马赫',
             'Long phase: the later sukkalmahs and kings of Susa (Kuk-Nashur II, Kutir-Shilhaha, Temti-raptash, Tan-Uli, Temti-halki, Kuk-Nashur IV) are known from Susa tablets and seals without a datable turning point, from Temti-Agun II (c. 1698 BCE) until the end of the line (c. 1500 BCE).',
             '长阶段：晚期苏卡尔马赫与苏萨诸王（库克-纳舒尔二世、库提尔-希尔哈哈、泰姆提-拉普塔什、坦-乌利、泰姆提-哈勒基、库克-纳舒尔四世）见于苏萨泥板与印章，无可考年代之转折，自泰姆提-阿根二世（约前1698年）起至该系终结（约前1500年）止。')],
          'enwiki;' + WHE, TAG[0] + 'S184 C019 added (R1 a)')

# --- Middle Elamite kingdom (C039, R1 a)
MEL = add('middle_elam', {'evidence_tier': 'A', 'present_day_codes': 'IRN', 'name_en': 'Elam', 'name_zh': '埃兰', 'qualifier_en': 'Middle Elamite kingdom', 'qualifier_zh': '中埃兰王国',
                          'enwiki': 'Elam', 'founder_en': 'Igi-hatet', 'founder_zh': '伊吉-哈特特'},
          [SP(-1450, -1100, 'enwiki;' + WHE,
              'S184 C039 (R1 a, standards v1.51: the Middle Elamite kingdom c. 1450–1100 BCE; the Kidinuid, Igihalkid and Shutrukid dynasties are phases, v1.11). The kingdom of the kings of Anshan and Susa. Starts c. 1450 BCE with the first rulers of the Kidinuid group (Igi-hatet, Kidinu, Tan-Ruhuratir II), who styled themselves "king of Susa and Anshan" after the obscure end of the sukkalmah line (a gap of about 50 years, over §3.3\'s limit: a new polity). The Igihalkids (from c. 1400) married into the Kassite royal house, Untash-Napirisha built Dur-Untash (Chogha Zanbil), Kurigalzu II of Babylon briefly occupied Susa (c. 1320) and Kidin-Hutran raided Babylonia (c. 1224–1217). Under the Shutrukids (from c. 1190) Shutruk-Nahhunte and his sons conquered Babylonia, ended the Kassite dynasty (1155) and carried the stele of Hammurabi to Susa. Ends c. 1100 BCE: after Nebuchadnezzar I of Babylon sacked Susa (c. 1110) and the reigns of Hutelutush-Inshushinak and Shilhina-hamru-Lagamar, Elam disappears from the records until c. 770 BCE. Dates approximate (enwiki list; WHE). ' + T_A[0] + 'royal inscriptions in Elamite and Akkadian, the inscribed bricks of Chogha Zanbil and the Babylonian chronicles.',
              'S184 C039（R1 a，标准v1.51：中埃兰王国约前1450—前1100年；基迪努、伊吉哈尔基、舒特鲁克三王朝为阶段，v1.11）。安善与苏萨诸王之王国。约前1450年为始，以基迪努一系首批统治者为首（伊吉-哈特特、基迪努、坦-鲁胡拉蒂尔二世），于苏卡尔马赫一系湮没之后自称“苏萨与安善之王”（中断约50年，逾§3.3之限：新政权）。伊吉哈尔基诸王（约前1400年起）与加喜特王室联姻，温塔什-纳皮里沙建杜尔-温塔什（恰高·占比尔），巴比伦之库里加尔祖二世一度占领苏萨（约前1320年），基丁-胡特兰侵掠巴比伦尼亚（约前1224—前1217年）。舒特鲁克诸王（约前1190年起）治下，舒特鲁克-纳洪特及其子征服巴比伦尼亚，终结加喜特王朝（前1155年），将汉谟拉比石碑运至苏萨。约前1100年止：巴比伦之尼布甲尼撒一世洗劫苏萨（约前1110年），胡特卢图什-因舒希纳克与希尔希纳-哈姆鲁-拉加马尔之后，埃兰自记载中消失，至约前770年。年代皆约数（英文维基列表；WHE）。' + T_A[1] + '埃兰语与阿卡德语王室铭文、恰高·占比尔铭文砖与巴比伦编年史。', cert='disputed')],
          [P(-1450, -1400, 'The Kidinuid kings', '基迪努诸王',
             'From the first kings of Susa and Anshan (c. 1450 BCE): Igi-hatet, Kidinu, Tan-Ruhuratir II, Tepti-ahar and Inshushinak-shar-ili, who wrote mostly in Akkadian and called themselves servants of Kirwashir, until Igi-halki\'s line (c. 1400 BCE).',
             '自首批苏萨与安善之王（约前1450年）起：伊吉-哈特特、基迪努、坦-鲁胡拉蒂尔二世、泰普提-阿哈尔与因舒希纳克-沙尔-伊利，多以阿卡德语书写，自称基尔瓦希尔之仆，至伊吉-哈尔基一系（约前1400年）止。'),
           P(-1400, -1340, 'The first Igihalkids', '早期伊吉哈尔基诸王',
             'From Igi-halki\'s line (c. 1400 BCE): Pahir-ishshan, Attar-kittah and Humban-numena I, married into the Kassite royal house, until Untash-Napirisha (c. 1340 BCE).',
             '自伊吉-哈尔基一系（约前1400年）起：帕希尔-伊尚、阿塔尔-基塔赫与洪班-努梅纳一世，与加喜特王室联姻，至温塔什-纳皮里沙（约前1340年）止。'),
           P(-1340, -1190, 'Untash-Napirisha to the last Igihalkids', '温塔什-纳皮里沙至末代伊吉哈尔基诸王',
             'Long phase: 151 years without a datable turning point after Untash-Napirisha; Kurigalzu II\'s occupation of Susa was brief. From Untash-Napirisha (c. 1340 BCE): the temple city of Dur-Untash, Kurigalzu II\'s occupation of Susa (c. 1320), the later Igihalkids and Kidin-Hutran\'s raids on Babylonia, until Shutruk-Nahhunte (c. 1190 BCE).',
             '长阶段：温塔什-纳皮里沙之后151年无可考年代之转折；库里加尔祖二世占领苏萨为时甚短。自温塔什-纳皮里沙（约前1340年）起：神庙城杜尔-温塔什，库里加尔祖二世占领苏萨（约前1320年），晚期伊吉哈尔基诸王与基丁-胡特兰侵掠巴比伦尼亚，至舒特鲁克-纳洪特（约前1190年）止。'),
           P(-1190, -1100, 'The Shutrukid empire', '舒特鲁克帝国',
             'From Shutruk-Nahhunte (c. 1190 BCE): the conquest of Babylonia and the end of the Kassites (1155), Shilhak-Inshushinak\'s campaigns on the Tigris and in the Diyala, Nebuchadnezzar I\'s sack of Susa (c. 1110), until Elam disappears from the records (c. 1100 BCE).',
             '自舒特鲁克-纳洪特（约前1190年）起：征服巴比伦尼亚，终结加喜特王朝（前1155年），希尔哈克-因舒希纳克征战底格里斯河与迪亚拉河谷，尼布甲尼撒一世洗劫苏萨（约前1110年），至埃兰自记载中消失（约前1100年）止。')],
          'enwiki;' + WHE, TAG[0] + 'S184 C039 added (R1 a)')

# --- Hana (C035 test; D6)
HANA = None
if A6:
    HANA = add('hana', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Hana', 'name_zh': '哈纳', 'enwiki': 'Kingdom of Ḫana', 'wikidata': 'Q425405',
                        'founder_en': 'Yapah-Sumu-abu', 'founder_zh': '亚帕赫-苏穆-阿布'},
               [SP(-1750, -1723, 'enwiki;' + BUK,
                   'S184 C035 (tested in S186, D6 a: after the Mari period the R2 system is below the F1 threshold, so Hana is tested singly; two successive kings with year names). The kingdom of the land of Hana on the middle Euphrates, heir to Mari\'s lands upstream, with its capital at Terqa. Starts c. 1750 BCE with Yapah-Sumu-abu, after Hammurabi destroyed Mari (1761–1759), when Hana\'s kings took the title "king of the land of Hana" and held the Euphrates and the lower Khabur; Isi-Sumu-abu and his son Yadikh-Abu (seven year names) ruled independently and fought Babylon. Ends c. 1723 BCE when Samsu-iluna defeated Yadikh-Abu (his year 28; Buccellati 1988: 1723, middle chronology); his successor Kashtiliashu, with a Kassite name and not of the house, was probably Samsu-iluna\'s deputy (V1; enwiki "Yadih-Abu"). The later kings of Hana (Kashtiliashu to Hammurapih, c. 1700–1350, many under Mitanni) are recorded as deferred. ' + MC[0] + T_A[0] + 'year names and sale contracts from Terqa.',
                   'S184 C035（S186 D6 a检验：马里时期之后R2体系低于F1门槛，故哈纳单独检验；有年名之两位相继之王）。幼发拉底河中游哈纳之地之王国，承马里上游之地，都泰尔卡。约前1750年为始，以亚帕赫-苏穆-阿布为首：汉谟拉比毁马里（前1761—前1759年）之后，哈纳诸王号“哈纳之地之王”，据幼发拉底河与哈布尔河下游；伊西-苏穆-阿布及其子亚迪赫-阿布（七个年名）独立统治，与巴比伦交战。约前1723年止：萨姆苏-伊卢纳败亚迪赫-阿布（其第28年；布切拉蒂1988年：中年代学前1723年）；继位之卡什提利亚舒有加喜特之名，非出其家族，或为萨姆苏-伊卢纳之代理人（V1；英文维基“亚迪赫-阿布”）。哈纳后来诸王（卡什提利亚舒至哈穆拉皮赫，约前1700—前1350年，多在米坦尼治下）列为暂缓。' + MC[1] + T_A[1] + '泰尔卡之年名与买卖契约。', cert='disputed')],
               [P(-1750, -1723, 'The first kings of Hana', '哈纳早期诸王',
                  'The whole polity: from Yapah-Sumu-abu (c. 1750 BCE) through Isi-Sumu-abu and Yadikh-Abu, who fought Babylon, until Samsu-iluna\'s victory (c. 1723 BCE).',
                  '政权全期：自亚帕赫-苏穆-阿布（约前1750年）起，历伊西-苏穆-阿布与亚迪赫-阿布（与巴比伦交战），至萨姆苏-伊卢纳得胜（约前1723年）止。')],
               'enwiki;' + BUK, TAG[0] + 'S184 C035 added (D6 a)')

NEW = [LAR, ESH, MARI] + ([MARZ] if not A5 else []) + [OAS, UMK, SEA, SHS, MEL] + ([HANA] if A6 else [])
LEG = [ISIN, BAB, KAS]
for pid, typ, en, zh, nen, nzh in [
        (SHS, 'historiographic', 'Shimashki dynasty', '希马什基王朝', 'The kings of Shimashki (c. 2050–1900 BCE), the first part of the polity', '希马什基诸王（约前2050—前1900年），本政权之前段'),
        (SHS, 'historiographic', 'Epartid dynasty', '埃帕尔提王朝', 'The sukkalmahs descended from Ebarti II', '埃巴尔提二世后裔之苏卡尔马赫'),
        (MEL, 'historiographic', 'Middle Elamite period', '中埃兰时期', 'The Assyriological period name', '亚述学之时期名'),
        (OAS, 'historiographic', 'Old Assyrian period', '古亚述时期', 'The period name; the Assyrian King List\'s "Puzur-Ashur dynasty"', '时期名；《亚述王表》之“普祖尔-亚述王朝”'),
        (UMK, 'alternative', 'Upper Mesopotamian Kingdom', '上美索不达米亚王国', 'French "Royaume de Haute-Mésopotamie" (Charpin and Ziegler)', '法文“Royaume de Haute-Mésopotamie”（沙尔潘与齐格勒）')] + (
        [(HANA, 'alternative', 'Khana', '哈纳', 'Alternative spelling (Ḫana)', '异写（Ḫana）')] if A6 else []):
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=TAG[0] + en, note_zh=TAG[1] + zh, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Isin
SPN(ISIN, 1, CR,
    'the kingdom of Isin, heir of Ur III in Sumer and Akkad. Starts 2017 BCE: Ishbi-Erra, Ibbi-Sin\'s official at Isin, made himself independent while Ur was failing, expelled the Elamite garrison from Ur (c. 1985) and took the title king of Sumer and Akkad; Lipit-Ishtar (1934–1924) issued a law code. Larsa under Gungunum took Ur (c. 1926), and Nippur changed hands between the two; Enlil-bani, Erra-imitti\'s gardener and substitute king, kept the throne (1860). Ends 1794 BCE when Rim-Sin I of Larsa took Isin from Damiq-ilishu (CDLI; enwiki gives c. 1953–1717 BCE on the short chronology). ' + MC[0] + T_A[0] + 'royal inscriptions, year names and hymns of Ishbi-Erra and his successors.',
    '伊辛王国，乌尔第三王朝在苏美尔与阿卡德之继承者。前2017年为始：伊比-辛驻伊辛之官员伊什比-埃拉趁乌尔衰败自立，逐埃兰驻军出乌尔（约前1985年），号苏美尔与阿卡德之王；利皮特-伊什塔尔（前1934—前1924年）颁布法典。拉尔萨之衮古努姆取乌尔（约前1926年），尼普尔于两国间数易其手；埃拉-伊米提之园丁、替身王恩利尔-巴尼保住王位（前1860年）。前1794年止：拉尔萨之里姆-辛一世自达米克-伊里舒手中取伊辛（CDLI；英文维基按短年代学作约前1953—前1717年）。' + MC[1] + T_A[1] + '伊什比-埃拉及其后继者之王室铭文、年名与赞美诗。',
    start_precision='circa', end_precision='circa')
rp(ISIN, [P(-2017, -1926, 'Ishbi-Erra and the heirs of Ur', '伊什比-埃拉与乌尔之继承者',
            'From Ishbi-Erra\'s independence at Isin (2017 BCE): the expulsion of the Elamites from Ur, Isin\'s rule over Ur, Uruk, Nippur and Eridu, and Lipit-Ishtar\'s law code, until Gungunum of Larsa took Ur (c. 1926 BCE).',
            '自伊什比-埃拉于伊辛自立（前2017年）起：逐埃兰人出乌尔，伊辛统辖乌尔、乌鲁克、尼普尔与埃利都，利皮特-伊什塔尔之法典，至拉尔萨之衮古努姆取乌尔（约前1926年）止。'),
          P(-1926, -1860, 'Contest with Larsa', '与拉尔萨之争',
            'From the loss of Ur (c. 1926 BCE): Isin and Larsa contend for Nippur and the canals, Ur-Ninurta and Bur-Sin rule a shrinking kingdom, until Erra-imitti dies leaving his substitute king on the throne (1860 BCE).',
            '自失乌尔（约前1926年）起：伊辛与拉尔萨争夺尼普尔与运河，乌尔-尼努尔塔与布尔-辛统治日蹙之王国，至埃拉-伊米提卒而替身王留居王位（前1860年）止。'),
          P(-1860, -1794, 'Enlil-bani to Damiq-ilishu', '恩利尔-巴尼至达米克-伊里舒',
            'From Enlil-bani\'s accession (1860 BCE): a smaller kingdom round Isin and Nippur, the brief reigns after him and Damiq-ilishu\'s defence, until Rim-Sin I of Larsa took Isin (1794 BCE).',
            '自恩利尔-巴尼即位（前1860年）起：局促于伊辛与尼普尔一带之小国，其后诸短暂之王与达米克-伊里舒之守御，至拉尔萨之里姆-辛一世取伊辛（前1794年）止。')], src=CR)
# Old Babylon
SPN(BAB, 1, CR + ';' + CLIO,
    'the kingdom of Babylon under its First (Amorite) Dynasty. Starts 1894 BCE with Sumu-abum, an Amorite chief who made Babylon a kingdom (later Babylonian tradition named Sumu-la-El the founder); a small kingdom of the Isin–Larsa period until Hammurabi (1792–1750) defeated Larsa (1763), Eshnunna (1762) and Mari (1761) and ruled Mesopotamia from the Gulf to the middle Euphrates, issuing his law code. Samsu-iluna (1749–1712) put down the revolts of Rim-Sin II, Iluni and the southern cities and lost the south to the Sealand; the later kings ruled northern Babylonia. Ends 1595 BCE when the Hittite king Mursili I sacked Babylon in the reign of Samsu-ditana (CDLI). ' + MC[0] + T_A[0] + 'year names, royal inscriptions, letters and the Code of Hammurabi.',
    '巴比伦第一（亚摩利）王朝之巴比伦王国。前1894年为始，以亚摩利酋长苏穆-阿布姆为首，其立巴比伦为王国（后世巴比伦传统以苏穆-拉-埃勒为开国之君）；伊辛-拉尔萨时期之小国，至汉谟拉比（前1792—前1750年）败拉尔萨（前1763年）、埃什努纳（前1762年）与马里（前1761年），统治自海湾至幼发拉底河中游之美索不达米亚，并颁布法典。萨姆苏-伊卢纳（前1749—前1712年）平定里姆-辛二世、伊卢尼与南方诸城之叛，失南方于海国；后来诸王统治巴比伦尼亚北部。前1595年止：赫梯王穆尔西利一世于萨姆苏-迪塔纳在位时洗劫巴比伦（CDLI）。' + MC[1] + T_A[1] + '年名、王室铭文、书信与《汉谟拉比法典》。',
    start_precision='circa', end_precision='circa')
rp(BAB, [P(-1894, -1792, 'Sumu-abum to Sin-muballit', '苏穆-阿布姆至辛-穆巴利特',
           'From Sumu-abum (1894 BCE): Babylon one kingdom among many in the Isin–Larsa period, growing under Sumu-la-El and Sin-muballit, until Hammurabi\'s accession (1792 BCE).',
           '自苏穆-阿布姆（前1894年）起：伊辛-拉尔萨时期诸国之一，于苏穆-拉-埃勒与辛-穆巴利特时渐强，至汉谟拉比即位（前1792年）止。'),
         P(-1792, -1749, 'Reign of Hammurabi', '汉谟拉比在位时期',
           'From Hammurabi\'s accession (1792 BCE): alliances in the age of the Mari letters, then the conquests of Larsa (1763), Eshnunna (1762) and Mari (1761), and the Code of Hammurabi, until his death (1750 BCE).',
           '自汉谟拉比即位（前1792年）起：马里书信时代之结盟，继而征服拉尔萨（前1763年）、埃什努纳（前1762年）与马里（前1761年），颁布《汉谟拉比法典》，至其卒（前1750年）止。'),
         P(-1749, -1711, 'Reign of Samsu-iluna', '萨姆苏-伊卢纳在位时期',
           'From Samsu-iluna\'s accession (1749 BCE): the revolts of Rim-Sin II, Iluni and the southern cities, the abandonment of the south and the rise of the Sealand, until his death (1712 BCE).',
           '自萨姆苏-伊卢纳即位（前1749年）起：里姆-辛二世、伊卢尼与南方诸城之叛，放弃南方，海国兴起，至其卒（前1712年）止。'),
         P(-1711, -1595, 'Abi-eshuh to Samsu-ditana', '阿比-埃舒赫至萨姆苏-迪塔纳',
           'From Abi-eshuh\'s accession (1711 BCE): a kingdom of northern Babylonia against the Sealand and the Kassites, Ammi-saduqa\'s edict and the Venus tablet, until Mursili I sacked Babylon (1595 BCE).',
           '自阿比-埃舒赫即位（前1711年）起：与海国及加喜特人相抗之巴比伦尼亚北部王国，阿米-萨杜卡之敕令与金星泥板，至穆尔西利一世洗劫巴比伦（前1595年）止。')], src=CR)
# Kassites (D2 start, D3 gap)
KS = {'a': -1570, 'b': -1530, 'c': -1595}[D2]
KS_EN = {'a': 'Starts c. 1570 BCE with Agum II, the first Kassite king associated with Babylon, who records the return of Marduk\'s statue from Hana (CDLI c. 1570; S186 D2 a). The earlier kings of the Kassite line (Gandash c. 1729 to Urzigurumash) are known from the king lists and did not rule Babylon (Beaulieu 2018 in enwiki). Nominal start: 1595 BCE (the Hittite sack of Babylon, the conventional start). ',
         'b': 'Starts c. 1530 BCE with Burnaburiash I, the earliest Kassite confidently attested as ruling Babylon (Beaulieu 2018 in enwiki; S186 D2 b); Agum II\'s inscription on the return of Marduk\'s statue survives only in late copies. Nominal start: 1595 BCE (the Hittite sack of Babylon, the conventional start). ',
         'c': 'Starts 1595 BCE, the conventional date: the Hittite sack of Babylon ended the First Dynasty and the Kassites took the city at an unrecorded date, Agum II (CDLI c. 1570) being the first Kassite king associated with it (S186 D2 c). '}[D2]
KS_ZH = {'a': '约前1570年为始，以阿古姆二世为首：首位与巴比伦相关之加喜特王，自述自哈纳迎回马尔杜克神像（CDLI约前1570年；S186 D2 a）。加喜特一系更早诸王（甘达什约前1729年至乌尔齐古鲁马什）仅见于王表，未统治巴比伦（英文维基引博利厄2018年）。名义起始：前1595年（赫梯洗劫巴比伦，通行之起始年）。',
         'b': '约前1530年为始，以布尔纳布里亚什一世为首：首位确证统治巴比伦之加喜特王（英文维基引博利厄2018年；S186 D2 b）；阿古姆二世迎回马尔杜克神像之铭文仅存晚期抄本。名义起始：前1595年（赫梯洗劫巴比伦，通行之起始年）。',
         'c': '前1595年为始，即通行之年：赫梯洗劫巴比伦，第一王朝终结，加喜特人于未载之年入据该城，阿古姆二世（CDLI约前1570年）为首位与之相关之加喜特王（S186 D2 c）。'}[D2]
KAS_GAP_EN = 'Tukulti-Ninurta I of Assyria captured Kashtiliash IV and ruled Babylon for seven years through three vassal kings, Enlil-nadin-shumi, Kadashman-Harbe II and Adad-shuma-iddina, with Elamite raids under Kidin-Hutran'
KAS_GAP_ZH = '亚述之图库尔蒂-尼努尔塔一世擒卡什提利亚什四世，借恩利尔-纳丁-舒米、卡达什曼-哈尔贝二世与阿达德-舒马-伊迪纳三位附庸之王统治巴比伦七年，期间埃兰之基丁-胡特兰侵掠'
SPN(KAS, 1, CR + ';' + CLIO,
    'the Kassite kingdom of Babylon (Karduniash). ' + KS_EN + 'Ulamburiash conquered the Sealand (c. 1475) and reunited Babylonia; Kurigalzu I built Dur-Kurigalzu, and the kings of the Amarna age wrote to Egypt as great kings. ' + (
        'Tukulti-Ninurta I of Assyria captured Kashtiliash IV (c. 1225), ending the span. ' if A3 else 'Tukulti-Ninurta I of Assyria captured Kashtiliash IV (c. 1225) and the three kings after him ruled for seven years, as his vassals or as rivals (S186 D3 b: one span, the three kings disputed); Adad-shuma-usur, Kashtiliash\'s son, took Babylon (c. 1216). Elamite invasions under Shutruk-Nahhunte and Kutir-Nahhunte ended the dynasty: Enlil-nadin-ahi was deposed (c. 1155 BCE). ') + MC[0] + T_A[0] + 'royal inscriptions, kudurrus, the Nippur archives and the Amarna letters.',
    '加喜特人之巴比伦王国（卡尔杜尼亚什）。' + KS_ZH + '乌兰布里亚什征服海国（约前1475年），重新统一巴比伦尼亚；库里加尔祖一世建杜尔-库里加尔祖，阿马尔纳时代诸王以大王身份致书埃及。' + (
        '亚述之图库尔蒂-尼努尔塔一世擒卡什提利亚什四世（约前1225年），本段止。' if A3 else '亚述之图库尔蒂-尼努尔塔一世擒卡什提利亚什四世（约前1225年），其后三王统治七年，或为其附庸，或为争立者（S186 D3 b：一段，三王存疑）；卡什提利亚什之子阿达德-舒马-乌苏尔取巴比伦（约前1216年）。舒特鲁克-纳洪特与库提尔-纳洪特之埃兰入侵终结王朝：恩利尔-纳丁-阿希被废（约前1155年）。') + MC[1] + T_A[1] + '王室铭文、界碑（库杜鲁）、尼普尔档案与阿马尔纳书信。',
    certainty='disputed' if D2 != 'c' else 'probable', start_precision='circa', end_precision='circa')
KAS_P = [P(KS, -1475, 'Early Kassite Babylon', '早期加喜特巴比伦',
           'From ' + {'a': 'Agum II (c. 1570 BCE)', 'b': 'Burnaburiash I (c. 1530 BCE)', 'c': 'the fall of the First Dynasty (1595 BCE)'}[D2] + ': Kassite kings in northern Babylonia beside the Sealand in the south, the return of Marduk\'s statue and Burnaburiash I\'s border treaty with Assur, until Ulamburiash took the Sealand (c. 1475 BCE).',
           '自' + {'a': '阿古姆二世（约前1570年）', 'b': '布尔纳布里亚什一世（约前1530年）', 'c': '第一王朝覆亡（前1595年）'}[D2] + '起：加喜特诸王据巴比伦尼亚北部，与南方之海国并立，迎回马尔杜克神像，布尔纳布里亚什一世与亚述立边界之约，至乌兰布里亚什取海国（约前1475年）止。'),
         P(-1475, -1374, 'Reunited Babylonia', '统一之巴比伦尼亚',
           'From Ulamburiash\'s conquest of the Sealand (c. 1475 BCE): Babylonia united under Agum III, Karaindash and Kurigalzu I, who built Dur-Kurigalzu and married daughters to Elam and Egypt, until Kadashman-Enlil I (c. 1374 BCE).',
           '自乌兰布里亚什征服海国（约前1475年）起：阿古姆三世、卡拉因达什与库里加尔祖一世治下巴比伦尼亚统一，库里加尔祖建杜尔-库里加尔祖，嫁女于埃兰与埃及，至卡达什曼-恩利尔一世（约前1374年）止。'),
         P(-1374, -1225, 'The Amarna age to Kashtiliash IV', '阿马尔纳时代至卡什提利亚什四世',
           'From Kadashman-Enlil I (c. 1374 BCE): Babylon among the great kings of the Amarna letters, Assyria\'s interventions after Burnaburiash II and the wars of Kurigalzu II and Nazi-Maruttash, until Tukulti-Ninurta I captured Kashtiliash IV (c. 1225 BCE).',
           '自卡达什曼-恩利尔一世（约前1374年）起：巴比伦列阿马尔纳书信之大王，布尔纳布里亚什二世之后亚述之干预，库里加尔祖二世与纳齐-马鲁塔什之战，至图库尔蒂-尼努尔塔一世擒卡什提利亚什四世（约前1225年）止。'),
         P(-1216 if A3 else -1225, -1155, 'From Adad-shuma-usur to the fall' if A3 else 'Assyrian rule and the last Kassite kings', '自阿达德-舒马-乌苏尔至亡' if A3 else '亚述统治与末代加喜特诸王',
           ('After Assyrian rule, from Adad-shuma-usur (c. 1216 BCE): ' if A3 else 'From the capture of Kashtiliash IV (c. 1225 BCE): seven years of Assyrian rule and the three kings of the king list, then Adad-shuma-usur (c. 1216): ') + 'the restored kingdom of Meli-Shipak and Marduk-apla-iddina I, then the Elamite invasions of Shutruk-Nahhunte, until the last king Enlil-nadin-ahi was deposed (c. 1155 BCE).',
           ('亚述统治之后，自阿达德-舒马-乌苏尔（约前1216年）起：' if A3 else '自卡什提利亚什四世被擒（约前1225年）起：亚述统治七年及王表所列三王，继以阿达德-舒马-乌苏尔（约前1216年）：') + '梅利-希帕克与马尔杜克-阿普拉-伊迪纳一世之复兴王国，继以舒特鲁克-纳洪特之埃兰入侵，至末代君主恩利尔-纳丁-阿希被废（约前1155年）止。')]
rp(KAS, KAS_P, src=CR)
if KS != -1595:
    d.set_span(KAS, 1, start=KS, source=CR)
if A3:
    d.add_gap(KAS, last_year=-1225, resume_year=-1216, source=CR,
              reason_en='Assyrian rule under Tukulti-Ninurta I (S186 D3 a)',
              note_en='After a gap (1225–1216: ' + KAS_GAP_EN + '), Adad-shuma-usur, probably Kashtiliash IV\'s son, took the throne of Babylon (c. 1216 BCE) as the Babylonians rebelled; §3.3 holds (the same house and title after a gap of under 25 years). ' + TAG[0] + 'Elamite invasions under Shutruk-Nahhunte and Kutir-Nahhunte ended the dynasty: Enlil-nadin-ahi was deposed (c. 1155 BCE). ' + MC[0] + T_A[0] + 'royal inscriptions, kudurrus and the Babylonian chronicles.',
              note_zh='经中断（1225—1216年：' + KAS_GAP_ZH + '）后，或为卡什提利亚什四世之子之阿达德-舒马-乌苏尔趁巴比伦人起事即王位（约前1216年）；§3.3成立（同一家族与称号，中断不足25年）。' + TAG[1] + '舒特鲁克-纳洪特与库提尔-纳洪特之埃兰入侵终结王朝：恩利尔-纳丁-阿希被废（约前1155年）。' + MC[1] + T_A[1] + '王室铭文、界碑（库杜鲁）与巴比伦编年史。')
    d.set_span(KAS, 2, certainty='probable', start_precision='circa', end_precision='circa', source=CR)

# Assyria (P00026, batch B4): D1
ASY_PH = [P(-1735, -1700, 'Puzur-Sin and the usurpers', '普祖尔-辛与诸篡位者',
            'From Puzur-Sin\'s expulsion of Shamshi-Adad\'s descendant (c. 1735 BCE): native rule restored at Assur, then Ashur-dugul and the six usurpers of the king list, until Bel-bani (c. 1700 BCE).',
            '自普祖尔-辛逐沙姆希-阿达德之后裔（约前1735年）起：亚述城恢复本土统治，继以阿舒尔-杜古尔与王表所列六位篡位者，至贝勒-巴尼（约前1700年）止。'),
          P(-1700, -1521, 'The early Adaside kings', '早期阿达西王朝诸王',
            'Long phase: the Assyrian dark age has almost no records and no datable turning point. From Bel-bani (c. 1700 BCE), founder of the Adaside dynasty, through his descendants, until Puzur-Ashur III (c. 1521 BCE).',
            '长阶段：亚述黑暗时代几无记载，无可考年代之转折。自阿达西王朝开创者贝勒-巴尼（约前1700年）起，历其后裔，至普祖尔-亚述三世（约前1521年）止。'),
          P(-1521, -1430, 'Puzur-Ashur III to Ashur-nadin-ahhe I', '普祖尔-亚述三世至亚述-纳丁-阿赫一世',
            'From Puzur-Ashur III (c. 1521 BCE): the city walls extended, border treaties with Babylonia and gifts from Egypt, until Mitanni\'s overlordship (c. 1430 BCE).',
            '自普祖尔-亚述三世（约前1521年）起：扩建城墙，与巴比伦尼亚立边界之约，得埃及之赠礼，至米坦尼宗主权确立（约前1430年）止。')]
ASY_MIT = P(-1430, -1363, 'Assur under Mitanni\'s overlordship', '米坦尼宗主权下之亚述城',
            'From Saushtatar\'s sack of Assur (c. 1430 BCE): Assur a tributary of Mitanni that kept its own kings, building and treaties with Babylon and Egypt, until Ashur-uballit I (c. 1363 BCE).',
            '自绍什塔塔尔洗劫亚述城（约前1430年）起：亚述城为米坦尼之纳贡国，仍有其王，营建如故，与巴比伦、埃及立约通好，至亚述-乌巴利特一世（约前1363年）止。')
ASY_EN = ('Assyria from the end of Shamshi-Adad\'s line. Starts c. 1735 BCE: Puzur-Sin drove Asinum, "of foreign seed", from Assur and restored native rule (his inscriptions; he is not on the king list); after the usurpers, Bel-bani founded the Adaside dynasty (c. 1700), which ruled Assyria to its end. Puzur-Ashur III and his successors made border treaties with Babylon and received gifts from Egypt. ')
ASY_ZH = ('沙姆希-阿达德一系终结后之亚述。约前1735年为始：普祖尔-辛将“异族之种”阿西努姆逐出亚述城，恢复本土统治（见其铭文；不见于王表）；诸篡位者之后，贝勒-巴尼开阿达西王朝（约前1700年），统治亚述至终。普祖尔-亚述三世及其后继者与巴比伦立边界之约，得埃及之赠礼。')
if D1 in 'ab':
    old = [P(x['start'], x['end'], x['name_en'], x['name_zh'], x['note_en'], x['note_zh']) for x in sorted(d.phases(ASY), key=lambda p: int(p['start']))]
    rp(ASY, ASY_PH + ([ASY_MIT] if D1 == 'a' else []) + old, src=CR)
    d.set_span(ASY, 1, start=-1735, start_precision='circa', certainty='probable', source=CR + ';' + BRA,
               note_en=TAG[0] + ASY_EN + ('Assur was a tributary of Mitanni c. 1430–1363 but kept its own kings, building, border treaties with Babylon and gifts from Egypt, so I2 holds (S186 D1 a; Yamada 2017 in enwiki, Britannica); Ashur-uballit I (1363–1328) threw off the overlordship and called himself great king. ' if D1 == 'a' else 'Ends the first span c. 1430 BCE, when Saushtatar of Mitanni sacked Assur and made it a vassal (S186 D1 b). ') + 'The rest of the span is reviewed in G06-B4 (until then the legacy phases and dates stand: Ashur-uballit I to the fall of Harran, 609 BCE). ' + T_A[0] + 'royal inscriptions from Assur and the Assyrian King List.',
               note_zh=TAG[1] + ASY_ZH + ('约前1430—前1363年亚述城为米坦尼之纳贡国，然仍有其王，营建如故，与巴比伦立边界之约，得埃及之赠礼，故I2成立（S186 D1 a；英文维基引山田2017年，大英百科）；亚述-乌巴利特一世（前1363—前1328年）摆脱宗主，自称大王。' if D1 == 'a' else '约前1430年第一段止：米坦尼之绍什塔塔尔洗劫亚述城，使之为附庸（S186 D1 b）。') + '本段其余部分于G06-B4审校（此前旧有阶段与年代不变：亚述-乌巴利特一世至哈兰陷落，前609年）。' + T_A[1] + '亚述城之王室铭文与《亚述王表》。')
    first_old = old[0]
    ph0 = next(x for x in d.t['phases'] if x['polity_id'] == ASY and x['name_en'] == first_old['name_en'] and x['note_en'] == first_old['note_en'])
    if ph0['start'] != '-1363':
        d.set_phase(ph0['phase_id'], start='-1363', source=CR, reason='the legacy first phase keeps its start; the earlier years are the new phases (S186 D1)')
    d.set_polity(ASY, founder_en='Puzur-Sin', founder_zh='普祖尔-辛', enwiki='Assyria', wikidata='Q41137', source=CR)
    r_ = dict(next(x for x in d.t['polity_attributes'] if x['polity_id'] == ASY and x['attribute'] == 'capital' and x['value_id'] == 'place.assur'))
    d.delete_attribute(ASY, 'capital', 'place.assur', r_['role'], r_['start'], reason='re-entered from c. 1735 (S186 D1)', source=CR)
    d.add_attribute(ASY, 'capital', 'place.assur', r_['role'], start=-1735, end=r_['end'], is_primary=r_['is_primary'], source=CR, start_precision='circa',
                    **{k: r_[k] for k in ('end_precision', 'certainty', 'note_en', 'note_zh') if r_.get(k)})
    if D1 == 'b':
        d.add_gap(ASY, last_year=-1430, resume_year=-1363, source=CR + ';' + BRA, reason_en='Mitanni overlordship (S186 D1 b)',
                  note_en='After a dependency gap (1430–1363: Saushtatar of Mitanni sacked Assur and held it as a vassal; the Adaside kings kept the city\'s government), Ashur-uballit I threw off Mitanni\'s overlordship (c. 1363) and called himself great king (S186 D1 b). Falls with Harran (609 BCE); the span is reviewed in G06-B4.',
                  note_zh='经依附中断（1430—1363年：米坦尼之绍什塔塔尔洗劫亚述城，以之为附庸；阿达西诸王保有城邦之治）后，亚述-乌巴利特一世摆脱米坦尼宗主（约前1363年），自称大王（S186 D1 b）。随哈兰陷落而亡（前609年）；本段于G06-B4审校。')
        d.set_span(ASY, 2, start_precision='circa', source=CR)
ASY_NEW = D1 in 'ab'

# ------------------------------------------------------------------ 4. RULERS (enwiki lists checked row by row against the CDLI wiki table; zhwiki has no usable lists)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEG}
USED, DROP = set(), set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=CR, lst=('enwiki', '英文维基')):
    if e == '' and s != '':
        ep = 'unknown'
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def FL(pid, en, zh, y, title, x_en='', x_zh='', cert='disputed', lst=('enwiki', '英文维基'), src=CR, alt_en='', alt_zh='', rid=None):
    return R(pid, rid, en, zh, y, '', title, sp='floruit', cert=cert, x_en=x_en, x_zh=x_zh, lst=lst, src=src, alt_en=alt_en, alt_zh=alt_zh)
KING, ENSI, SUKM = 'title.king', 'title.ensi', 'title.sukkalmah'

# --- Isin (legacy; enwiki "Isin" list, middle chronology; CDLI)
LIS = ('enwiki "Isin" (list of rulers, middle chronology); CDLI', '英文维基“伊辛”（统治者列表，中年代学）；CDLI')
for rid, en, zh, s, e, cert, x_en, x_zh in [
        ('R000139', 'Ishbi-Erra', '伊什比-埃拉', -2017, -1985, 'certain', 'CDLI 2017–1985; Ibbi-Sin\'s official at Isin, founder', 'CDLI前2017—前1985年；伊比-辛驻伊辛之官员，开国之君'),
        ('R000140', 'Shu-ilishu', '舒-伊利舒', -1984, -1975, 'certain', 'CDLI 1984–1975; son of Ishbi-Erra', 'CDLI前1984—前1975年；伊什比-埃拉之子'),
        ('R000141', 'Iddin-Dagan', '伊丁-达干', -1974, -1954, 'certain', 'CDLI 1974–1954; son of Shu-ilishu', 'CDLI前1974—前1954年；舒-伊利舒之子'),
        ('R000142', 'Ishme-Dagan', '伊什梅-达干', -1953, -1935, 'certain', 'CDLI 1953–1935; son of Iddin-Dagan', 'CDLI前1953—前1935年；伊丁-达干之子'),
        ('R000143', 'Lipit-Ishtar', '利皮特-伊什塔尔', -1934, -1924, 'certain', 'CDLI 1934–1924; issued a law code', 'CDLI前1934—前1924年；颁布法典'),
        ('R000144', 'Ur-Ninurta', '乌尔-尼努尔塔', -1923, -1896, 'certain', 'CDLI 1923–1896', 'CDLI前1923—前1896年'),
        ('R000145', 'Bur-Sin', '布尔-辛', -1895, -1874, 'certain', 'CDLI 1895–1874; son of Ur-Ninurta', 'CDLI前1895—前1874年；乌尔-尼努尔塔之子'),
        ('R000146', 'Lipit-Enlil', '利皮特-恩利尔', -1873, -1869, 'certain', 'CDLI 1873–1869; son of Bur-Sin', 'CDLI前1873—前1869年；布尔-辛之子'),
        ('R000147', 'Erra-imitti', '埃拉-伊米提', -1868, -1861, 'certain', 'CDLI 1868–1861; appointed his gardener substitute king and died', 'CDLI前1868—前1861年；立其园丁为替身王后猝卒'),
        ('R000148', 'Ikun-pi-Ishtar', '伊昆-皮-伊什塔尔', -1861, -1860, 'probable', 'enwiki c. 1861–1860; six months or a year between Erra-imitti and Enlil-bani in two chronicle copies and year names; not in the CDLI table', '英文维基约前1861—前1860年；两部编年史抄本与年名载其于埃拉-伊米提与恩利尔-巴尼之间在位半年或一年；不见于CDLI表'),
        ('R000149', 'Enlil-bani', '恩利尔-巴尼', -1860, -1837, 'certain', 'CDLI 1860–1837; Erra-imitti\'s gardener, kept the throne', 'CDLI前1860—前1837年；埃拉-伊米提之园丁，保住王位'),
        ('R000150', 'Zambiya', '赞比亚', -1836, -1834, 'certain', 'CDLI 1836–?; enwiki three years', 'CDLI前1836年—？；英文维基三年'),
        ('R000151', 'Iter-pisha', '伊特尔-皮沙', -1833, -1831, 'certain', 'CDLI 1833–1831', 'CDLI前1833—前1831年'),
        ('R000152', 'Ur-du-kuga', '乌尔-杜-库加', -1830, -1828, 'certain', 'CDLI 1830–1828', 'CDLI前1830—前1828年'),
        ('R000153', 'Sin-magir', '辛-马吉尔', -1827, -1817, 'certain', 'CDLI 1827–1817; the last king on the Sumerian King List', 'CDLI前1827—前1817年；《苏美尔王表》所列末王'),
        ('R000154', 'Damiq-ilishu', '达米克-伊里舒', -1816, -1794, 'certain', 'CDLI 1816–1794; lost Isin to Rim-Sin I', 'CDLI前1816—前1794年；伊辛失于里姆-辛一世')]:
    R(ISIN, rid, en, zh, s, e, KING, cert=cert, lst=LIS, x_en=x_en, x_zh=x_zh,
      alt_en={'R000140': 'Shu-Ilishu', 'R000145': 'Bur-Suen', 'R000148': 'Ikūn-pî-Ištar', 'R000153': 'Suen-magir'}.get(rid, ''),
      alt_zh={'R000140': '舒伊里苏', 'R000145': '布尔苏恩', 'R000148': '伊昆皮伊什塔尔', 'R000153': '苏恩马吉尔'}.get(rid, ''))
# --- Old Babylon (legacy; enwiki "List of kings of Babylon"; CDLI)
LBA = ('enwiki "List of kings of Babylon" (Dynasty I); CDLI', '英文维基“巴比伦国王列表”（第一王朝）；CDLI')
for rid, en, zh, s, e, x_en, x_zh, alt in [
        ('R000155', 'Sumu-abum', '苏穆-阿布姆', -1894, -1881, 'CDLI 1894–1881; Amorite founder', 'CDLI前1894—前1881年；亚摩利开国之君', ''),
        ('R000156', 'Sumu-la-El', '苏穆-拉-埃勒', -1880, -1845, 'CDLI 1880–1845; named founder in later tradition', 'CDLI前1880—前1845年；后世传统以为开国之君', ''),
        ('R000157', 'Sabium', '萨比乌姆', -1844, -1831, 'CDLI 1844–1831', 'CDLI前1844—前1831年', ''),
        ('R000158', 'Apil-Sin', '阿皮勒-辛', -1830, -1813, 'CDLI 1830–1813', 'CDLI前1830—前1813年', ''),
        ('R000159', 'Sin-muballit', '辛-穆巴利特', -1812, -1793, 'CDLI 1812–1793', 'CDLI前1812—前1793年', ''),
        ('R000160', 'Hammurabi', '汉谟拉比', -1792, -1750, 'CDLI 1792–1750; conquered Larsa, Eshnunna and Mari; law code', 'CDLI前1792—前1750年；征服拉尔萨、埃什努纳与马里；颁布法典', ''),
        ('R000161', 'Samsu-iluna', '萨姆苏-伊卢纳', -1749, -1712, 'CDLI 1749–1712', 'CDLI前1749—前1712年', ''),
        ('R000162', 'Abi-eshuh', '阿比-埃舒赫', -1711, -1684, 'CDLI 1711–1684', 'CDLI前1711—前1684年', 'Abieshu'),
        ('R000163', 'Ammi-ditana', '阿米-迪塔纳', -1683, -1647, 'CDLI 1683–1647', 'CDLI前1683—前1647年', 'Ammiditana'),
        ('R000164', 'Ammi-saduqa', '阿米-萨杜卡', -1646, -1626, 'CDLI 1646–1626; the Venus tablet and the debt-release edict', 'CDLI前1646—前1626年；金星泥板与免债敕令', 'Ammisaduqa'),
        ('R000165', 'Samsu-ditana', '萨姆苏-迪塔纳', -1625, -1595, 'CDLI 1625–1595; Babylon sacked by Mursili I', 'CDLI前1625—前1595年；巴比伦为穆尔西利一世所洗劫', 'Samsuditana')]:
    R(BAB, rid, en, zh, s, e, KING, cert='certain', lst=LBA, x_en=x_en, x_zh=x_zh, alt_en=alt, alt_zh={'Abieshu': '阿比埃苏', 'Ammiditana': '阿米迪塔纳', 'Ammisaduqa': '阿米萨杜卡', 'Samsuditana': '萨姆苏迪塔纳'}.get(alt, ''))
# --- Kassites (legacy; enwiki "List of kings of Babylon" (Dynasty III, after Beaulieu 2018); CDLI)
LKA = ('enwiki "List of kings of Babylon" (Dynasty III); CDLI', '英文维基“巴比伦国王列表”（第三王朝）；CDLI')
if D2 != 'b':
    FL(KAS, 'Agum II', '阿古姆二世', -1570, KING, 'CDLI c. 1570; Agum-kakrime, son of Urzigurumash, recorded the return of Marduk\'s statue from Hana (later copies); placed later by Chen 2020', 'CDLI约前1570年；乌尔齐古鲁马什之子阿古姆-卡克里美，自述自哈纳迎回马尔杜克神像（晚期抄本）；陈2020年置之于更晚', lst=LKA, alt_en='Agum-kakrime', alt_zh='阿古姆-卡克里美')
R(KAS, 'R000246', 'Burnaburiash I', '布尔纳布里亚什一世', -1530, -1500, KING, lst=LKA, x_en='enwiki c. 1530–1500; the earliest Kassite confidently attested as ruling Babylon (Beaulieu 2018); border treaty with Puzur-Ashur III', x_zh='英文维基约前1530—前1500年；首位确证统治巴比伦之加喜特王（博利厄2018年）；与普祖尔-亚述三世立边界之约')
FL(KAS, 'Ulamburiash', '乌兰布里亚什', -1475, KING, 'enwiki c. 1475; defeated Ea-gamil and took the Sealand', '英文维基约前1475年；败埃亚-加米勒，取海国', lst=LKA, cert='probable', rid='R000247')
FL(KAS, 'Agum III', '阿古姆三世', -1470, KING, 'no dated record; between Ulamburiash (c. 1475) and Karaindash (c. 1415) in the king lists; son of Kashtiliash III', '无纪年记载；王表中居乌兰布里亚什（约前1475年）与卡拉因达什（约前1415年）之间；卡什提利亚什三世之子', lst=LKA, rid='R000248')
FL(KAS, 'Karaindash', '卡拉因达什', -1415, KING, 'enwiki c. 1415; corresponded with Egypt; temple of Inanna at Uruk', '英文维基约前1415年；与埃及通信；乌鲁克之伊南娜神庙', lst=LKA, cert='probable', rid='R000249')
FL(KAS, 'Kadashman-Harbe I', '卡达什曼-哈尔贝一世', -1400, KING, 'enwiki c. 1400; son of Karaindash (?)', '英文维基约前1400年；卡拉因达什之子（？）', lst=LKA, rid='R000250')
R(KAS, 'R000251', 'Kurigalzu I', '库里加尔祖一世', -1399, -1375, KING, lst=LKA, cert='probable', sp='circa', x_en='no dates in enwiki; son of Kadashman-Harbe I, founded Dur-Kurigalzu; to Kadashman-Enlil I (c. 1374)', x_zh='英文维基无年代；卡达什曼-哈尔贝一世之子，建杜尔-库里加尔祖；至卡达什曼-恩利尔一世（约前1374年）')
for rid, en, zh, s, e, x_en, x_zh, cert in [
        ('R000252', 'Kadashman-Enlil I', '卡达什曼-恩利尔一世', -1374, -1360, 'c. 1374–1360; Amarna letters with Amenhotep III', '约前1374—前1360年；与阿蒙霍特普三世之阿马尔纳书信', 'probable'),
        ('R000253', 'Burnaburiash II', '布尔纳布里亚什二世', -1359, -1333, 'c. 1359–1333; Amarna letters; married Ashur-uballit I\'s daughter', '约前1359—前1333年；阿马尔纳书信；娶亚述-乌巴利特一世之女', 'certain'),
        ('R000254', 'Kara-hardash', '卡拉-哈尔达什', -1333, -1333, 'c. 1333; son of Burnaburiash II, killed in a revolt', '约前1333年；布尔纳布里亚什二世之子，死于叛乱', 'probable'),
        ('R000255', 'Nazi-Bugash', '纳齐-布加什', -1333, -1333, 'c. 1333; usurper, removed by Ashur-uballit I', '约前1333年；篡位者，为亚述-乌巴利特一世所除', 'probable'),
        ('R000256', 'Kurigalzu II', '库里加尔祖二世', -1332, -1308, 'c. 1332–1308; installed by Ashur-uballit I as a prince of the house (investiture); occupied Susa', '约前1332—前1308年；亚述-乌巴利特一世所立之本家王子（册封）；占领苏萨', 'certain'),
        ('R000257', 'Nazi-Maruttash', '纳齐-马鲁塔什', -1307, -1282, 'c. 1307–1282', '约前1307—前1282年', 'certain'),
        ('R000258', 'Kadashman-Turgu', '卡达什曼-图尔古', -1281, -1264, 'c. 1281–1264', '约前1281—前1264年', 'certain'),
        ('R000259', 'Kadashman-Enlil II', '卡达什曼-恩利尔二世', -1263, -1255, 'c. 1263–1255', '约前1263—前1255年', 'certain'),
        ('R000260', 'Kudur-Enlil', '库杜尔-恩利尔', -1254, -1246, 'c. 1254–1246', '约前1254—前1246年', 'certain'),
        ('R000261', 'Shagarakti-Shuriash', '沙加拉克提-舒里亚什', -1245, -1233, 'c. 1245–1233', '约前1245—前1233年', 'certain'),
        ('R000262', 'Kashtiliash IV', '卡什提利亚什四世', -1232, -1225, 'c. 1232–1225; captured by Tukulti-Ninurta I', '约前1232—前1225年；为图库尔蒂-尼努尔塔一世所擒', 'certain'),
        ('R000266', 'Adad-shuma-usur', '阿达德-舒马-乌苏尔', -1216, -1187, 'c. 1216–1187; son of Kashtiliash IV (?)', '约前1216—前1187年；卡什提利亚什四世之子（？）', 'certain'),
        ('R000267', 'Meli-Shipak', '梅利-希帕克', -1186, -1172, 'c. 1186–1172; son of Adad-shuma-usur', '约前1186—前1172年；阿达德-舒马-乌苏尔之子', 'certain'),
        ('R000268', 'Marduk-apla-iddina I', '马尔杜克-阿普拉-伊迪纳一世', -1171, -1159, 'c. 1171–1159; son of Meli-Shipak', '约前1171—前1159年；梅利-希帕克之子', 'certain'),
        ('R000269', 'Zababa-shuma-iddin', '扎巴巴-舒马-伊丁', -1158, -1158, 'c. 1158; killed by Shutruk-Nahhunte\'s invasion', '约前1158年；死于舒特鲁克-纳洪特之入侵', 'certain'),
        ('R000270', 'Enlil-nadin-ahi', '恩利尔-纳丁-阿希', -1157, -1155, 'c. 1157–1155; the last king, deposed by the Elamites', '约前1157—前1155年；末代君主，为埃兰人所废', 'certain')]:
    R(KAS, rid, en, zh, s, e, KING, cert=cert, lst=LKA, x_en=x_en, x_zh=x_zh, alt_en='Meli-Shipak II' if rid == 'R000267' else '', alt_zh='梅利-希帕克二世' if rid == 'R000267' else '')
VAS = [('R000263', 'Enlil-nadin-shumi', '恩利尔-纳丁-舒米', -1224, -1224), ('R000264', 'Kadashman-Harbe II', '卡达什曼-哈尔贝二世', -1223, -1223), ('R000265', 'Adad-shuma-iddina', '阿达德-舒马-伊迪纳', -1222, -1217)]
for rid, en, zh, s, e in VAS:
    if A3:
        d.delete_ruler(rid, reason='Assyria\'s vassal king during the gap 1225–1216 (S186 D3 a; §3.3a: rulers during a gap are not listed; named in the span note)', source=CR)
        DROP.add(rid)
    else:
        R(KAS, rid, en, zh, s, e, KING, cert='disputed', lst=LKA, x_en=f'c. {-s}' + (f'–{-e}' if e != s else '') + '; one of the three kings after Kashtiliash IV, vassals of Tukulti-Ninurta I or rivals (Beaulieu 2018)',
          x_zh=f'约前{-s}年' + (f'至前{-e}年' if e != s else '') + '；卡什提利亚什四世之后三王之一，或为图库尔蒂-尼努尔塔一世之附庸，或为争立者（博利厄2018年）')
assert USED | DROP == LEGACY, LEGACY - USED - DROP

# --- Larsa (enwiki "Larsa" list; CDLI dates)
LLA = ('enwiki "Larsa" (list of rulers); CDLI', '英文维基“拉尔萨”（统治者列表）；CDLI')
for en, zh, s, e, cert, x_en, x_zh in [
        ('Gungunum', '衮古努姆', -1932, -1906, 'certain', 'CDLI 1932–1906; took the royal title and captured Ur', 'CDLI前1932—前1906年；称王，取乌尔'),
        ('Abisare', '阿比萨雷', -1905, -1895, 'certain', 'CDLI 1905–1895', 'CDLI前1905—前1895年'),
        ('Sumuel', '苏穆埃勒', -1894, -1866, 'certain', 'CDLI 1894–1866', 'CDLI前1894—前1866年'),
        ('Nur-Adad', '努尔-阿达德', -1865, -1850, 'certain', 'CDLI 1865–1850', 'CDLI前1865—前1850年'),
        ('Sin-iddinam', '辛-伊丁纳姆', -1849, -1843, 'certain', 'CDLI 1849–1843; son of Nur-Adad', 'CDLI前1849—前1843年；努尔-阿达德之子'),
        ('Sin-eribam', '辛-埃里巴姆', -1842, -1841, 'certain', 'CDLI 1842–1841', 'CDLI前1842—前1841年'),
        ('Sin-iqisham', '辛-伊基沙姆', -1840, -1836, 'certain', 'CDLI 1840–1836', 'CDLI前1840—前1836年'),
        ('Silli-Adad', '西利-阿达德', -1835, -1835, 'certain', 'CDLI 1835; removed by Kudur-Mabuk', 'CDLI前1835年；为库杜尔-马布克所废'),
        ('Warad-Sin', '瓦拉德-辛', -1834, -1823, 'certain', 'CDLI 1834–1823; son of Kudur-Mabuk, chief of the Yamutbal, who ruled beside him', 'CDLI前1834—前1823年；亚穆特巴勒首领库杜尔-马布克之子，其父与之共治'),
        ('Rim-Sin I', '里姆-辛一世', -1822, -1763, 'certain', 'CDLI 1822–1763; took Uruk and Isin; defeated by Hammurabi', 'CDLI前1822—前1763年；取乌鲁克与伊辛；为汉谟拉比所败')]:
    R(LAR, None, en, zh, s, e, KING, cert=cert, lst=LLA, x_en=x_en, x_zh=x_zh)
# --- Eshnunna (enwiki "Eshnunna" list; CDLI dates)
LES = ('enwiki "Eshnunna" (list of rulers); CDLI', '英文维基“埃什努纳”（统治者列表）；CDLI')
if A4:
    FL(ESH, 'Shu-iliya', '舒-伊利亚', -2026, KING, 'enwiki c. 2026; son of Ur\'s governor Ituria, independent of Ibbi-Sin, deified', '英文维基约前2026年；乌尔总督伊图里亚之子，脱离伊比-辛独立，自神化', lst=LES, cert='probable')
    FL(ESH, 'Nur-ahum', '努尔-阿洪', -2010, ENSI, 'enwiki c. 2010; ruled after Ishbi-Erra expelled Subartu (S186 D4 a); "governor of Eshnunna" for Tishpak', '英文维基约前2010年；伊什比-埃拉逐苏巴尔图后统治（S186 D4 a）；为提什帕克之“埃什努纳总督”', lst=LES)
FL(ESH, 'Kirikiri', '基里基里', -1985, ENSI, 'enwiki: contemporary of Shu-ilishu of Isin; ousted Nur-ahum; an Elamite name', '英文维基：与伊辛之舒-伊利舒同时；逐努尔-阿洪；名为埃兰语', lst=LES)
R(ESH, None, 'Bilalama', '比拉拉马', -1981, -1962, ENSI, cert='probable', lst=LES, x_en='enwiki fl. c. 1981–1962; son of Kirikiri; married his daughter to Tan-Ruhuratir of Elam', x_zh='英文维基约前1981—前1962年；基里基里之子；嫁女于埃兰之坦-鲁胡拉蒂尔')
FL(ESH, 'Usur-awassu', '乌苏尔-阿瓦苏', -1940, ENSI, 'enwiki fl. c. 1940', '英文维基约前1940年', lst=LES)
FL(ESH, 'Ipiq-Adad I', '伊皮克-阿达德一世', -1900, ENSI, 'enwiki fl. c. 1900; son of Ur-Ninmar', '英文维基约前1900年；乌尔-宁马尔之子', lst=LES)
FL(ESH, 'Ibal-pi-El I', '伊巴勒-皮-埃勒一世', -1870, ENSI, 'enwiki fl. c. 1870; built a throne "inlaid with gold and Meluhha pearls"', '英文维基约前1870年；造“镶以黄金与麦路哈珍珠”之宝座', lst=LES)
for en, zh, s, e, cert, x_en, x_zh in [
        ('Ipiq-Adad II', '伊皮克-阿达德二世', -1857, -1817, 'probable', 'CDLI 1857–1817 (enwiki c. 1862); took the title "king of the universe", deified; expanded Eshnunna', 'CDLI前1857—前1817年（英文维基约前1862年）；号“宇宙之王”，自神化；扩张埃什努纳'),
        ('Naram-Sin', '纳拉姆-辛', -1816, -1798, 'probable', 'CDLI 1816–1798; son of Ipiq-Adad II', 'CDLI前1816—前1798年；伊皮克-阿达德二世之子'),
        ('Dannum-tahaz', '丹努姆-塔哈兹', -1797, -1792, 'disputed', 'CDLI 1797–1792?', 'CDLI前1797—前1792年？'),
        ('Dadusha', '达杜沙', -1790, -1780, 'probable', 'CDLI 1790–1780?; son of Ipiq-Adad II; the Laws of Eshnunna are attributed to his reign', 'CDLI前1790—前1780年？；伊皮克-阿达德二世之子；《埃什努纳法典》归于其在位时'),
        ('Ibal-pi-El II', '伊巴勒-皮-埃勒二世', -1779, -1765, 'certain', 'CDLI 1779–1765; son of Dadusha; killed when Elam took Eshnunna', 'CDLI前1779—前1765年；达杜沙之子；埃兰攻取埃什努纳时被杀'),
        ('Silli-Sin', '西利-辛', -1764, -1762, 'probable', 'CDLI 1763–1756?; made king by the army, not of the royal family; Hammurabi occupied Eshnunna in 1762 and his fate is unknown', 'CDLI前1763—前1756年？；军队所立，非王族；前1762年汉谟拉比占领埃什努纳，其下落不明')]:
    R(ESH, None, en, zh, s, e, KING, cert=cert, lst=LES, x_en=x_en, x_zh=x_zh)
# --- Mari (Lim dynasty)
LMR = ('enwiki "List of kings of Mari"; CDLI', '英文维基“马里国王列表”；CDLI')
R(MARI, None, 'Yaggid-Lim', '亚吉德-利姆', -1830, -1820, KING, cert='disputed', lst=LMR, x_en='enwiki c. 1830–1820; may have ruled in Suprum rather than Mari', x_zh='英文维基约前1830—前1820年；或驻苏普鲁姆而非马里')
R(MARI, None, 'Yahdun-Lim', '亚赫敦-利姆', -1820, -1797, KING, cert='certain', lst=LMR, x_en='enwiki c. 1820–1797, CDLI 1810–1794; son of Yaggid-Lim, "king of Mari, Tuttul and the land of Hana"', x_zh='英文维基约前1820—前1797年，CDLI前1810—前1794年；亚吉德-利姆之子，“马里、图图勒与哈纳之地之王”')
R(MARI, None, 'Sumu-Yamam', '苏穆-亚马姆', -1797, -1796, KING, cert='probable', lst=LMR, x_en='enwiki c. 1797–1796, CDLI 1793–1792; murdered', x_zh='英文维基约前1797—前1796年，CDLI前1793—前1792年；遇弑')
R(MARZ, None, 'Zimri-Lim', '齐姆里-利姆', -1775, -1761, KING, cert='certain', lst=LMR, x_en='enwiki c. 1775–1761, CDLI 1774–1762; of Yahdun-Lim\'s family (nephew or grandson)', x_zh='英文维基约前1775—前1761年，CDLI前1774—前1762年；亚赫敦-利姆家族成员（侄或孙）')
# --- Old Assyrian city-state (enwiki "List of Assyrian kings"; CDLI)
LAS = ('enwiki "List of Assyrian kings"; CDLI', '英文维基“亚述国王列表”；CDLI')
FL(OAS, 'Puzur-Ashur I', '普祖尔-亚述一世', -2025, ENSI, 'enwiki c. 2025; possibly the first independent ruler of Assur; the king list gives no reign lengths for him, Shalim-ahum and Ilu-shuma', '英文维基约前2025年；或为亚述城首位独立统治者；王表未载其与沙利姆-阿洪、伊卢-舒马之在位年数', lst=LAS)
for en, zh, s, e, cert, x_en, x_zh in [
        ('Erishum I', '埃里舒姆一世', -1974, -1935, 'certain', 'c. 1974–1935; son of Ilu-shuma; the eponym system', '约前1974—前1935年；伊卢-舒马之子；名年官制度'),
        ('Ikunum', '伊库努姆', -1934, -1921, 'certain', 'c. 1934–1921; son of Erishum I', '约前1934—前1921年；埃里舒姆一世之子'),
        ('Sargon I', '萨尔贡一世', -1920, -1881, 'certain', 'c. 1920–1881; son of Ikunum', '约前1920—前1881年；伊库努姆之子'),
        ('Puzur-Ashur II', '普祖尔-亚述二世', -1880, -1873, 'certain', 'c. 1880–1873; son of Sargon I', '约前1880—前1873年；萨尔贡一世之子'),
        ('Naram-Sin', '纳拉姆-辛', -1872, -1829, 'probable', 'c. 1872–1829/1819; son of Puzur-Ashur II; he and Erishum II ruled 64 years together', '约前1872—前1829/前1819年；普祖尔-亚述二世之子；其与埃里舒姆二世共在位64年'),
        ('Erishum II', '埃里舒姆二世', -1828, -1809, 'probable', 'c. 1828/1818–1809; son of Naram-Sin; deposed by Shamshi-Adad I', '约前1828/前1818—前1809年；纳拉姆-辛之子；为沙姆希-阿达德一世所废')]:
    R(OAS, None, en, zh, s, e, ENSI, cert=cert, lst=LAS, x_en=x_en, x_zh=x_zh)
# --- Upper Mesopotamia
LUM = ('enwiki "List of Assyrian kings" and "Kingdom of Upper Mesopotamia"; CDLI', '英文维基“亚述国王列表”与“上美索不达米亚王国”；CDLI')
R(UMK, None, 'Shamshi-Adad I', '沙姆希-阿达德一世', -1808, -1776, KING, cert='certain', lst=LUM, x_en='c. 1808–1776 (CDLI gives 1796–1775 for his years at Mari\'s capture); king of Ekallatum, conqueror of Assur and Mari', x_zh='约前1808—前1776年（CDLI作前1796—前1775年，自取马里起）；埃卡拉图姆之王，征服亚述城与马里')
R(UMK, None, 'Ishme-Dagan I', '伊什梅-达干一世', -1775, -1765, KING, cert='probable', lst=LUM, x_en='enwiki c. 1775–1765 from the Mari letters; CDLI 1775–1735 after the king list\'s 40 years; king of Ekallatum under his father', x_zh='英文维基据马里书信作约前1775—前1765年；CDLI依王表40年作前1775—前1735年；其父在时为埃卡拉图姆之王')
FL(UMK, 'Mut-Ashkur', '穆特-阿什库尔', -1760, KING, 'son of Ishme-Dagan I (Mari documents and a variant king list); married a daughter of Zaziya of Turukku', '伊什梅-达干一世之子（见马里文书与一种王表异本）；娶图鲁库之扎齐亚之女', lst=LUM)
# --- First Sealand dynasty (enwiki "List of kings of Babylon" (Dynasty II, Beaulieu 2018); CDLI for the early kings)
LSE = ('enwiki "List of kings of Babylon" (Dynasty II) and "First Sealand dynasty"; CDLI', '英文维基“巴比伦国王列表”（第二王朝）与“第一海国王朝”；CDLI')
FL(SEA, 'Ilum-ma-ili', '伊卢姆-马-伊利', -1732, KING, 'CDLI c. 1732; contemporary of Samsu-iluna and Abi-eshuh', 'CDLI约前1732年；与萨姆苏-伊卢纳及阿比-埃舒赫同时', lst=LSE, cert='probable')
FL(SEA, 'Damqi-ilishu II', '达姆基-伊利舒二世', -1677, KING, 'CDLI 1677–1642; [26 years?] in the king lists', 'CDLI前1677—前1642年；王表作［26年？］', lst=LSE, alt_en='Damqi-ilishu', alt_zh='达姆基-伊利舒')
FL(SEA, 'Ishkibal', '伊什基巴勒', -1641, KING, 'CDLI 1641–1617; [15 years]', 'CDLI前1641—前1617年；［15年］', lst=LSE)
FL(SEA, 'Shushshi', '舒什', -1616, KING, 'CDLI 1616–1590; brother of Ishkibal; [24 years]', 'CDLI前1616—前1590年；伊什基巴勒之弟；［24年］', lst=LSE)
FL(SEA, 'Gulkishar', '古尔基沙尔', -1600, KING, 'contemporary of Samsu-ditana (1625–1595) in the Synchronistic King List; CDLI from 1589; [55 years]', '《同步王表》载其与萨姆苏-迪塔纳（前1625—前1595年）同时；CDLI自前1589年；［55年］', lst=LSE)
for en, zh, s, e, cert, x_en, x_zh in [
        ('Peshgaldaramesh', '佩什加尔达拉梅什', -1599, -1549, 'probable', 'c. 1599–1549 (Beaulieu 2018); son of Gulkishar; the Schøyen archive', '约前1599—前1549年（博利厄2018年）；古尔基沙尔之子；舍恩档案'),
        ('Ayadaragalama', '阿亚达拉加拉马', -1548, -1520, 'probable', 'c. 1548–1520; son of Peshgaldaramesh; the Tell Khaiber archive', '约前1548—前1520年；佩什加尔达拉梅什之子；凯伯丘档案'),
        ('Akurduana', '阿库尔杜阿纳', -1519, -1493, 'disputed', 'c. 1519–1493', '约前1519—前1493年'),
        ('Melamkurkurra', '梅兰库尔库拉', -1492, -1485, 'disputed', 'c. 1492–1485', '约前1492—前1485年'),
        ('Ea-gamil', '埃亚-加米勒', -1484, -1475, 'probable', 'c. 1484–1475; defeated by Ulamburiash, fled to Elam', '约前1484—前1475年；为乌兰布里亚什所败，逃往埃兰')]:
    R(SEA, None, en, zh, s, e, KING, cert=cert, lst=LSE, x_en=x_en, x_zh=x_zh)
# --- Elam: Shimashki and Sukkalmah kings (enwiki "List of Elamite kings" and "Sukkalmah dynasty"; WHE)
LEL = ('enwiki "List of Elamite kings"', '英文维基“埃兰国王列表”')
for en, zh, y, title, cert, x_en, x_zh in [
        ('Girnamme', '吉尔纳美', -2044, KING, 'disputed', 'c. 2044 (?); king of Shimashki, contemporary of Ebarti I and Tazitta I', '约前2044年（？）；希马什基之王，与埃巴尔提一世、塔齐塔一世同时'),
        ('Tazitta I', '塔齐塔一世', -2040, KING, 'disputed', 'c. 2040 (?)', '约前2040年（？）'),
        ('Ebarti I', '埃巴尔提一世', -2037, KING, 'disputed', 'c. 2037 (?); attested from Shulgi\'s late reign to Shu-Sin', '约前2037年（？）；见于舒尔吉晚年至舒-辛时'),
        ('Idattu I', '伊达图一世', -1995, KING, 'disputed', 'c. 1995 (?); son of Kindattu', '约前1995年（？）；金达图之子'),
        ('Tan-Ruhuratir I', '坦-鲁胡拉蒂尔一世', -1990, KING, 'probable', 'c. 1990 (?); son of Idattu I; married a daughter of Bilalama of Eshnunna', '约前1990年（？）；伊达图一世之子；娶埃什努纳比拉拉马之女'),
        ('Ebarti II', '埃巴尔提二世', -1980, SUKM, 'disputed', 'c. 1980 (?); the first ruler of the Sukkalmah dynasty, "king of Anshan and Susa"', '约前1980年（？）；苏卡尔马赫王朝首位统治者，“安善与苏萨之王”'),
        ('Idattu II', '伊达图二世', -1965, KING, 'disputed', 'c. 1965 (?); son of Tan-Ruhuratir I', '约前1965年（？）；坦-鲁胡拉蒂尔一世之子'),
        ('Shilhaha', '希尔哈哈', -1950, SUKM, 'disputed', 'c. 1950 (?); son of Ebarti II; ancestor of the later sukkalmahs', '约前1950年（？）；埃巴尔提二世之子；后来诸苏卡尔马赫之祖'),
        ('Pala-ishshan', '帕拉-伊尚', -1920, SUKM, 'disputed', 'c. 1920 (?)', '约前1920年（？）'),
        ('Kuk-Kirwash', '库克-基尔瓦什', -1900, SUKM, 'disputed', 'c. 1900 (?); "sukkal of Elam and Shimashki and Susa"', '约前1900年（？）；“埃兰、希马什基与苏萨之苏卡尔”'),
        ('Shiruk-tuh', '希鲁克-图赫', -1790, SUKM, 'probable', 'late 19th–early 18th century; contemporary of Shamshi-Adad I', '前19世纪末至前18世纪初；与沙姆希-阿达德一世同时'),
        ('Kutir-Nahhunte I', '库提尔-纳洪特一世', -1730, SUKM, 'disputed', 'fl. c. 1730–1700; contemporary of Abi-eshuh (?)', '约前1730—前1700年；与阿比-埃舒赫同时（？）'),
        ('Kuk-Nashur II', '库克-纳舒尔二世', -1646, SUKM, 'probable', 'middle 17th century; a tablet dated by him and Ammi-saduqa\'s first year', '前17世纪中叶；有以其与阿米-萨杜卡元年纪年之泥板'),
        ('Kutir-Shilhaha', '库提尔-希尔哈哈', -1630, SUKM, 'disputed', 'fl. c. 1650–1625', '约前1650—前1625年'),
        ('Temti-raptash', '泰姆提-拉普塔什', -1620, KING, 'disputed', 'fl. c. 1625–1605; king of Susa', '约前1625—前1605年；苏萨之王'),
        ('Tan-Uli', '坦-乌利', -1600, SUKM, 'disputed', 'fl. c. 1690–1600; descendant of Shilhaha', '约前1690—前1600年；希尔哈哈之后裔'),
        ('Temti-halki', '泰姆提-哈勒基', -1580, SUKM, 'disputed', 'sukkalmah, "sukkal of Elam and Shimashki and Susa"; date uncertain', '苏卡尔马赫，“埃兰、希马什基与苏萨之苏卡尔”；年代不明'),
        ('Kuk-Nashur IV', '库克-纳舒尔四世', -1520, SUKM, 'disputed', 'late 16th century (?); son of a sister of Tan-Uli; the last known sukkalmah', '前16世纪末（？）；坦-乌利姊妹之子；已知之末代苏卡尔马赫')]:
    FL(SHS, en, zh, y, title, x_en, x_zh, cert=cert, lst=LEL, src='enwiki;' + WHE)
R(SHS, None, 'Kindattu', '金达图', -2028, -2001, KING, cert='probable', lst=LEL, src='enwiki;' + WHE, x_en='fl. c. 2028–2001; son of Ebarti I; sacked Ur (2004) and took Ibbi-Sin captive', x_zh='约前2028—前2001年；埃巴尔提一世之子；洗劫乌尔（前2004年），掳伊比-辛')
R(SHS, None, 'Siwe-palar-huppak', '西韦-帕拉尔-胡帕克', -1778, -1745, SUKM, cert='probable', lst=LEL, src='enwiki;' + WHE, x_en='c. 1778–1745; great king of the Mari letters; took Eshnunna (1765)', x_zh='约前1778—前1745年；马里书信中之大王；取埃什努纳（前1765年）', alt_en='Siwe-Palar-Khuppak', alt_zh='西韦-帕拉尔-胡帕克')
R(SHS, None, 'Temti-Agun II', '泰姆提-阿根二世', -1698, -1690, SUKM, cert='disputed', lst=LEL, src='enwiki;' + WHE, x_en='c. 1698–1690; claimed to be the son of a sister of Shiruk-tuh', x_zh='约前1698—前1690年；自称希鲁克-图赫姊妹之子')
# --- Middle Elamite kingdom
for en, zh, y, cert, x_en, x_zh in [
        ('Igi-hatet', '伊吉-哈特特', -1450, 'disputed', 'early 15th century; known from one inscription, probably the earliest Middle Elamite ruler', '前15世纪初；仅见于一篇铭文，或为最早之中埃兰统治者'),
        ('Kidinu', '基迪努', -1440, 'disputed', 'early 15th century; known from his seal impression', '前15世纪初；见于其印鉴'),
        ('Tan-Ruhuratir II', '坦-鲁胡拉蒂尔二世', -1430, 'disputed', 'early 15th century; known from his seal impression', '前15世纪初；见于其印鉴'),
        ('Tepti-ahar', '泰普提-阿哈尔', -1420, 'disputed', 'late 15th century; inscribed bricks', '前15世纪末；铭文砖'),
        ('Inshushinak-shar-ili', '因舒希纳克-沙尔-伊利', -1410, 'disputed', 'late 15th century; inscribed bricks', '前15世纪末；铭文砖'),
        ('Igi-halki', '伊吉-哈尔基', -1400, 'disputed', 'c. 1400; progenitor of the Igihalkids, his kingship questioned', '约前1400年；伊吉哈尔基诸王之祖，其王位存疑'),
        ('Pahir-ishshan', '帕希尔-伊尚', -1390, 'disputed', 'c. 1390 (?); married a sister of Kurigalzu I', '约前1390年（？）；娶库里加尔祖一世之妹'),
        ('Attar-kittah', '阿塔尔-基塔赫', -1380, 'disputed', 'c. 1380 (?); son of Igi-halki', '约前1380年（？）；伊吉-哈尔基之子'),
        ('Humban-numena I', '洪班-努梅纳一世', -1370, 'disputed', 'c. 1370 (?); son of Attar-kittah; married a daughter of Kurigalzu I', '约前1370年（？）；阿塔尔-基塔赫之子；娶库里加尔祖一世之女'),
        ('Untash-Napirisha', '温塔什-纳皮里沙', -1340, 'probable', 'c. 1340 (?) in the list, c. 1300 in his own enwiki article; built Dur-Untash', '列表作约前1340年（？），英文维基本条作约前1300年；建杜尔-温塔什'),
        ('Unpahash-Napirisha', '温帕哈什-纳皮里沙', -1300, 'disputed', 'late 14th/early 13th century; son of Pahir-ishshan', '前14世纪末/前13世纪初；帕希尔-伊尚之子'),
        ('Kidin-Hutran I', '基丁-胡特兰一世', -1240, 'disputed', 'c. 1240 (?); son of Pahir-ishshan', '约前1240年（？）；帕希尔-伊尚之子'),
        ('Kidin-Hutran II', '基丁-胡特兰二世', -1235, 'disputed', 'c. 1235 (?); son of Unpahash-Napirisha', '约前1235年（？）；温帕哈什-纳皮里沙之子'),
        ('Napirisha-Untash', '纳皮里沙-温塔什', -1230, 'disputed', 'c. 1230 (?); son of Kidin-Hutran II', '约前1230年（？）；基丁-胡特兰二世之子'),
        ('Kidin-Hutran III', '基丁-胡特兰三世', -1224, 'disputed', 'existence inferred from records of a Kidin-Hutran who invaded Babylonia (Enlil-nadin-shumi, Adad-shuma-iddina)', '据侵掠巴比伦尼亚之基丁-胡特兰之记载推定其存在（恩利尔-纳丁-舒米、阿达德-舒马-伊迪纳时）'),
        ('Shutruk-Nahhunte I', '舒特鲁克-纳洪特一世', -1190, 'probable', 'c. 1190 (?); founder of the Shutrukids; conquered Babylonia, killed Zababa-shuma-iddin', '约前1190年（？）；舒特鲁克王朝开创者；征服巴比伦尼亚，杀扎巴巴-舒马-伊丁'),
        ('Kutir-Nahhunte II', '库提尔-纳洪特二世', -1155, 'probable', 'c. 1155; son of Shutruk-Nahhunte; took Marduk\'s statue from Babylon', '约前1155年；舒特鲁克-纳洪特之子；自巴比伦掠走马尔杜克神像'),
        ('Shilhina-hamru-Lagamar', '希尔希纳-哈姆鲁-拉加马尔', -1100, 'disputed', 'early 11th century; son of Shilhak-Inshushinak, named as king by Shutur-Nahhunte II', '前11世纪初；希尔哈克-因舒希纳克之子，舒图尔-纳洪特二世称其为王')]:
    FL(MEL, en, zh, y, KING, x_en, x_zh, cert=cert, lst=LEL, src='enwiki;' + WHE, alt_en='Shutruk-Nakhunte' if en == 'Shutruk-Nahhunte I' else '', alt_zh='舒特鲁克-纳克洪特' if en == 'Shutruk-Nahhunte I' else '')
R(MEL, None, 'Shilhak-Inshushinak', '希尔哈克-因舒希纳克', -1150, -1120, KING, cert='probable', lst=LEL, src='enwiki;' + WHE, x_en='c. 1150–1120; son of Shutruk-Nahhunte; held many cities of Babylonia and Assyria', x_zh='约前1150—前1120年；舒特鲁克-纳洪特之子；据有巴比伦尼亚与亚述诸城')
R(MEL, None, 'Hutelutush-Inshushinak', '胡特卢图什-因舒希纳克', -1120, -1110, KING, cert='disputed', lst=LEL, src='enwiki;' + WHE, x_en='c. 1120–1115 in the list; "king of Elam and Susiana"; Nebuchadnezzar I sacked Susa in his reign', x_zh='列表作约前1120—前1115年；“埃兰与苏西亚那之王”；其在位时尼布甲尼撒一世洗劫苏萨')
# --- Hana
if A6:
    LHA = ('enwiki "Terqa" and "Kingdom of Ḫana"; Buccellati 1988', '英文维基“泰尔卡”与“哈纳王国”；布切拉蒂1988年')
    FL(HANA, 'Yapah-Sumu-abu', '亚帕赫-苏穆-阿布', -1750, KING, 'enwiki c. 1755 (infobox), c. 1700 (Terqa list); the first king of Hana', '英文维基约前1755年（信息框），约前1700年（泰尔卡列表）；哈纳首王', lst=LHA, src='enwiki;' + BUK)
    FL(HANA, 'Isi-Sumu-abu', '伊西-苏穆-阿布', -1740, KING, 'known from oath formulae; father of Yadikh-Abu', '见于誓言格式；亚迪赫-阿布之父', lst=LHA, src='enwiki;' + BUK)
    FL(HANA, 'Yadikh-Abu', '亚迪赫-阿布', -1723, KING, 'seven year names; defeated by Samsu-iluna in his year 28 (1723, middle chronology: Buccellati 1988)', '七个年名；萨姆苏-伊卢纳第28年败之（中年代学前1723年：布切拉蒂1988年）', lst=LHA, src='enwiki;' + BUK, cert='probable', alt_en='Yadih-Abu', alt_zh='亚迪赫-阿布')
# --- Assyria c. 1735–1363 (D1 a/b; P00026, batch B4)
if ASY_NEW:
    LAY = ('enwiki "List of Assyrian kings"; Britannica', '英文维基“亚述国王列表”；大英百科')
    FL(ASY, 'Puzur-Sin', '普祖尔-辛', -1735, ENSI, 'his inscriptions: drove Asinum, descendant of Shamshi-Adad, from Assur; not on the king list', '见其铭文：将沙姆希-阿达德之后裔阿西努姆逐出亚述城；不见于王表', lst=LAY, src=CR + ';' + BRA)
    FL(ASY, 'Ashur-dugul', '阿舒尔-杜古尔', -1720, ENSI, 'usurper, six years in the king list; the six one-year usurpers after him (Ashur-apla-idi to Adasi) are named in the span note', '篡位者，王表载六年；其后六位一年内之篡位者（阿舒尔-阿普拉-伊迪至阿达西）列于时段说明', lst=LAY, src=CR + ';' + BRA)
    for en, zh, s, e, cert, x_en, x_zh in [
            ('Bel-bani', '贝勒-巴尼', -1700, -1691, 'probable', 'c. 1700–1691; son of Adasi, founder of the Adaside dynasty', '约前1700—前1691年；阿达西之子，阿达西王朝之开创者'),
            ('Libaya', '利巴亚', -1690, -1674, 'probable', 'c. 1690–1674', '约前1690—前1674年'),
            ('Sharma-Adad I', '沙尔马-阿达德一世', -1673, -1662, 'probable', 'c. 1673–1662', '约前1673—前1662年'),
            ('Iptar-Sin', '伊普塔尔-辛', -1661, -1650, 'probable', 'c. 1661–1650', '约前1661—前1650年'),
            ('Bazaya', '巴扎亚', -1649, -1622, 'probable', 'c. 1649–1622; son of Bel-bani', '约前1649—前1622年；贝勒-巴尼之子'),
            ('Lullaya', '卢拉亚', -1621, -1616, 'disputed', 'c. 1621–1616; possibly a usurper', '约前1621—前1616年；或为篡位者'),
            ('Shu-Ninua', '舒-尼努阿', -1615, -1602, 'probable', 'c. 1615–1602; son of Bazaya', '约前1615—前1602年；巴扎亚之子'),
            ('Sharma-Adad II', '沙尔马-阿达德二世', -1601, -1599, 'probable', 'c. 1601–1599', '约前1601—前1599年'),
            ('Erishum III', '埃里舒姆三世', -1598, -1586, 'probable', 'c. 1598–1586', '约前1598—前1586年'),
            ('Shamshi-Adad II', '沙姆希-阿达德二世', -1585, -1580, 'probable', 'c. 1585–1580', '约前1585—前1580年'),
            ('Ishme-Dagan II', '伊什梅-达干二世', -1579, -1564, 'probable', 'c. 1579–1564', '约前1579—前1564年'),
            ('Shamshi-Adad III', '沙姆希-阿达德三世', -1563, -1548, 'probable', 'c. 1563–1548; royal inscriptions', '约前1563—前1548年；有王室铭文'),
            ('Ashur-nirari I', '亚述-尼拉里一世', -1547, -1522, 'probable', 'c. 1547–1522', '约前1547—前1522年'),
            ('Puzur-Ashur III', '普祖尔-亚述三世', -1521, -1498, 'certain', 'c. 1521–1498; border treaty with Babylonia (Britannica c. 1480)', '约前1521—前1498年；与巴比伦尼亚立边界之约（大英百科作约前1480年）'),
            ('Enlil-nasir I', '恩利尔-纳西尔一世', -1497, -1485, 'probable', 'c. 1497–1485', '约前1497—前1485年'),
            ('Nur-ili', '努尔-伊利', -1484, -1473, 'probable', 'c. 1484–1473', '约前1484—前1473年'),
            ('Ashur-shaduni', '亚述-沙杜尼', -1473, -1473, 'probable', 'c. 1473', '约前1473年'),
            ('Ashur-rabi I', '亚述-拉比一世', -1472, -1453, 'probable', 'c. 1472–1453 (Düring 2020)', '约前1472—前1453年（迪林2020年）'),
            ('Ashur-nadin-ahhe I', '亚述-纳丁-阿赫一世', -1452, -1431, 'probable', 'c. 1452–1431; gold from Egypt', '约前1452—前1431年；得埃及之金')] + ([
            ('Enlil-nasir II', '恩利尔-纳西尔二世', -1430, -1425, 'probable', 'c. 1430–1425; usurped from his brother', '约前1430—前1425年；篡其兄之位'),
            ('Ashur-nirari II', '亚述-尼拉里二世', -1424, -1418, 'probable', 'c. 1424–1418', '约前1424—前1418年'),
            ('Ashur-bel-nisheshu', '亚述-贝勒-尼舍舒', -1417, -1409, 'certain', 'c. 1417–1409; border treaty with Babylonia (Britannica c. 1405)', '约前1417—前1409年；与巴比伦尼亚立边界之约（大英百科作约前1405年）'),
            ('Ashur-rim-nisheshu', '亚述-里姆-尼舍舒', -1408, -1401, 'probable', 'c. 1408–1401', '约前1408—前1401年'),
            ('Ashur-nadin-ahhe II', '亚述-纳丁-阿赫二世', -1400, -1391, 'certain', 'c. 1400–1391; gold from Egypt (Britannica)', '约前1400—前1391年；得埃及之金（大英百科）'),
            ('Eriba-Adad I', '埃里巴-阿达德一世', -1390, -1364, 'certain', 'c. 1390–1364; father of Ashur-uballit I', '约前1390—前1364年；亚述-乌巴利特一世之父')] if D1 == 'a' else []):
        R(ASY, None, en, zh, s, e, ENSI, cert=cert, lst=LAY, x_en=x_en, x_zh=x_zh, src=CR + ';' + BRA)

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows of the batch polities replaced by dated rows
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
def whole(pid):
    sp = spans_of(pid); return sp[0][0], sp[-1][1]
ABS, MON, MESO, SUM, AKL = 'gov.mon.absolute', 'gov.mon', 'rel.mesopotamia_polytheism', 'lang.sumerian', 'lang.akkadian'
ELR, ELL, ELE = 'rel.elamite_religion', 'lang.elamite', 'eth.elamite'
def std(pid, seat, gov_n, rel_n, lang, lang_n, eth, eth_n=('', ''), eth_cert='probable', cap_n=('', ''), rel=MESO, gov=ABS):
    s, e = whole(pid)
    att_rng(pid, 'government_type', gov, '', s, e, 'true', *gov_n)
    if seat:
        att_rng(pid, 'capital', seat, 'seat', s, e, 'true', *cap_n)
    att_rng(pid, 'religion', rel, 'official', s, e, 'true', *rel_n)
    att_rng(pid, 'language', lang, 'official', s, e, 'true', *lang_n)
    att_rng(pid, 'ethnic_group', eth, 'ruling', s, e, 'true', *eth_n, cert=eth_cert)
KGN = ('Hereditary kingship over the city and its dependent towns, with royal and temple estates', '世袭王权，统辖城市及附属城镇，有王室与神庙庄园')
std(ISIN, 'place.isin', ('Hereditary kingship of Sumer and Akkad in the tradition of Ur III, with deified kings and governors of the cities', '承乌尔第三王朝传统之苏美尔与阿卡德世袭王权，王者神化，诸城设总督'),
    ('Ninisina, goddess of Isin, and the Nippur pantheon (Enlil)', '伊辛女神宁伊西娜与尼普尔众神（恩利尔）'), SUM, ('Sumerian, the language of the royal inscriptions and hymns', '苏美尔语，王室铭文与赞美诗之语言'),
    'eth.amorite', ('Ishbi-Erra came from Mari and his house honoured Dagan, an Amorite god (enwiki)', '伊什比-埃拉出自马里，其家族尊奉亚摩利神达干（英文维基）'), 'disputed')
att_rng(ISIN, 'language', AKL, 'official', -2017, -1794, 'false', 'Akkadian in letters and administration', '书信与行政用阿卡德语')
std(BAB, 'place.babylon', ('Hereditary kingship; from Hammurabi governors over the conquered cities and codified law', '世袭王权；汉谟拉比起以总督治被征服诸城并颁成文法'),
    ('Marduk of Babylon at the head of the Mesopotamian pantheon, with Shamash', '巴比伦之马尔杜克居美索不达米亚众神之首，并尊沙马什'), AKL, ('Old Babylonian Akkadian, the language of law, letters and literature', '古巴比伦阿卡德语，法律、书信与文学之语言'),
    'eth.amorite', ('The Amorite First Dynasty (its kings\' names are Amorite)', '亚摩利人之第一王朝（诸王之名为亚摩利语）'))
std(KAS, 'place.babylon', ('Hereditary kingship over Babylonia with provincial governors and land grants recorded on kudurrus', '统治巴比伦尼亚之世袭王权，设行省总督，以界碑（库杜鲁）载赐地'),
    ('Marduk and the Babylonian pantheon, with the Kassite gods Shuqamuna and Shumaliya at court', '马尔杜克与巴比伦众神，宫廷并祀加喜特神舒卡穆纳与舒马利亚'), AKL, ('Akkadian (Middle Babylonian), also the diplomatic language of the Amarna age', '阿卡德语（中巴比伦语），亦为阿马尔纳时代之外交语言'),
    'eth.kassite')
att_rng(KAS, 'capital', 'place.dur_kurigalzu', 'secondary', -1400, -1155, 'false', 'Dur-Kurigalzu, the royal city founded by Kurigalzu I', '库里加尔祖一世所建王城杜尔-库里加尔祖')
std(LAR, 'place.larsa', KGN, ('Utu (Shamash) of Larsa and the Nippur pantheon', '拉尔萨之乌图（沙马什）与尼普尔众神'), SUM, ('Sumerian in the royal inscriptions and year names', '王室铭文与年名用苏美尔语'),
    'eth.amorite', ('Gungunum\'s house and the Yamutbal house of Kudur-Mabuk were Amorite', '衮古努姆家族与库杜尔-马布克之亚穆特巴勒家族皆为亚摩利人'))
att_rng(LAR, 'language', AKL, 'official', -1932, -1763, 'false', 'Akkadian in letters and administration', '书信与行政用阿卡德语')
s0 = whole(ESH)[0]
att_rng(ESH, 'government_type', ABS, '', s0, -1762, 'true', 'The god Tishpak as king and the ruler as his steward (ensi); from Ipiq-Adad II the ruler as king', '提什帕克神为王，统治者为其管家（恩西）；伊皮克-阿达德二世起统治者称王')
att_rng(ESH, 'capital', 'place.eshnunna', 'seat', s0, -1762, 'true', 'Eshnunna (Tell Asmar)', '埃什努纳（阿斯马尔丘）')
att_rng(ESH, 'religion', MESO, 'official', s0, -1762, 'true', 'Tishpak of Eshnunna', '埃什努纳之提什帕克')
att_rng(ESH, 'language', AKL, 'official', s0, -1762, 'true', 'Akkadian, the language of the Laws of Eshnunna', '阿卡德语，《埃什努纳法典》之语言')
att_rng(ESH, 'ethnic_group', 'eth.akkadian', 'ruling', s0, -1857, 'true', 'Rulers with Akkadian names (Shu-iliya, Nur-ahum, Bilalama); Kirikiri\'s name is Elamite', '统治者多用阿卡德语名（舒-伊利亚、努尔-阿洪、比拉拉马）；基里基里之名为埃兰语', cert='disputed')
att_rng(ESH, 'ethnic_group', 'eth.amorite', 'ruling', -1857, -1762, 'false', 'The later kings bear Amorite names (Ibal-pi-El, Dadusha)', '晚期诸王用亚摩利语名（伊巴勒-皮-埃勒、达杜沙）', cert='disputed')
for pid in [MARI] + ([MARZ] if not A5 else []):
    std(pid, 'place.mari', ('Kings of Mari and of the Bensim\'alite tribes, ruling the river and the steppe with governors of the districts', '马里与本西马勒诸部之王，以各区总督统治河谷与草原'),
        ('Dagan, Itur-Mer and the gods of Mari within the Mesopotamian tradition', '达干、伊图尔-梅尔与马里诸神，属美索不达米亚传统'), AKL, ('Akkadian, the language of the Mari archive', '阿卡德语，马里档案之语言'),
        'eth.amorite', ('The Lim house led the Bensim\'alite Amorites', '利姆家族统领本西马勒亚摩利人'))
std(OAS, 'place.assur', ('The steward of Ashur (išši\'ak Aššur), a hereditary ruler, with the city assembly and the yearly eponym', '亚述神之管家（išši\'ak Aššur），世袭统治者，与城市议会及年度名年官共治'),
    ('Ashur, the god of the city, with Ishtar and Adad', '城神亚述，并祀伊什塔尔与阿达德'), AKL, ('Old Assyrian Akkadian, the language of the Kanesh letters', '古亚述阿卡德语，卡内什书信之语言'),
    'eth.assyrian', gov=MON)
std(UMK, 'place.shubat_enlil', ('Shamshi-Adad as "king of the totality" with his sons as kings at Ekallatum and Mari and governors elsewhere', '沙姆希-阿达德号“全地之王”，二子为埃卡拉图姆与马里之王，余地设总督'),
    ('Ashur, Enlil and Dagan, whose temples Shamshi-Adad built', '沙姆希-阿达德所建神庙之亚述、恩利尔与达干'), AKL, ('Akkadian, the language of the letters of the house', '阿卡德语，王室书信之语言'),
    'eth.amorite', ('Shamshi-Adad was an Amorite from Ekallatum', '沙姆希-阿达德为埃卡拉图姆之亚摩利人'), cap_n=('Shubat-Enlil (Tell Leilan), Shamshi-Adad\'s capital', '舒巴特-恩利尔（莱兰丘），沙姆希-阿达德之都'))
# Shubat-Enlil as primary seat for 1808–1776 only; Ekallatum for Ishme-Dagan's kingdom
r_ = next(x for x in d.t['polity_attributes'] if x['polity_id'] == UMK and x['attribute'] == 'capital')
d.set_attribute(UMK, 'capital', 'place.shubat_enlil', 'seat', r_['start'], end='-1776', source=W, reason='Shubat-Enlil the capital until Shamshi-Adad\'s death (S186)')
att_rng(UMK, 'capital', 'place.ekallatum', 'seat', -1776, -1735, 'false', 'Ekallatum, Ishme-Dagan\'s seat (unlocated)', '埃卡拉图姆，伊什梅-达干之驻地（未定位）', cert='probable')
std(SEA, '', KGN, ('The Mesopotamian pantheon, with Nippur\'s gods and the Dilmun god Inzak in names', '美索不达米亚众神，并有尼普尔诸神与人名中之迪尔蒙神因扎克'), AKL, ('Akkadian in the archives; the kings took pseudo-Sumerian names', '档案用阿卡德语；诸王取仿苏美尔语之名'),
    'eth.akkadian', ('The population of the archives bore Akkadian names (enwiki)', '档案所见人口多用阿卡德语名（英文维基）'), 'disputed')
std(SHS, 'place.susa', ('The sukkalmah with a sukkal of Elam and Shimashki and a sukkal of Susa, succession passing to the sister\'s son', '苏卡尔马赫与埃兰及希马什基之苏卡尔、苏萨之苏卡尔共治，王位传于姊妹之子'),
    ('Inshushinak of Susa and the gods of the highlands (Humban, Kiririsha)', '苏萨之因舒希纳克与高地诸神（洪班、基里里沙）'), AKL, ('Akkadian in the inscriptions and legal texts of Susa; Elamite spoken', '苏萨铭文与法律文书用阿卡德语；口语为埃兰语'),
    ELE, rel=ELR, cap_n=('Susa, seat of the sukkalmahs; the Shimashki kings ruled from the highlands and Anshan', '苏萨，苏卡尔马赫之驻地；希马什基诸王据高地与安善'))
att_rng(SHS, 'capital', 'place.anshan', 'secondary', -2050, -1500, 'false', 'Anshan in the highlands of Fars', '法尔斯高地之安善', cert='disputed')
att_rng(SHS, 'language', ELL, 'official', -2050, -1500, 'false', 'Elamite, the spoken language and of some inscriptions', '埃兰语，口语，亦见于部分铭文')
std(MEL, 'place.susa', ('Kings of Anshan and Susa, succession within the royal family', '安善与苏萨之王，王位于王族内传承'),
    ('Inshushinak and Napirisha with the highland gods; the temples of Dur-Untash', '因舒希纳克与纳皮里沙及高地诸神；杜尔-温塔什诸神庙'), ELL, ('Elamite, increasingly the language of the royal inscriptions from the Igihalkids', '埃兰语，自伊吉哈尔基诸王起日益成为王室铭文之语言'),
    ELE, rel=ELR)
att_rng(MEL, 'language', AKL, 'official', -1450, -1400, 'false', 'Akkadian in most Kidinuid inscriptions', '基迪努诸王之铭文多用阿卡德语')
att_rng(MEL, 'capital', 'place.anshan', 'secondary', -1450, -1100, 'false', 'Anshan, the kings\' highland seat ("king of Anshan and Susa")', '安善，诸王之高地驻地（“安善与苏萨之王”）')
att_rng(MEL, 'capital', 'place.dur_untash', 'secondary', -1340, -1190, 'false', 'Dur-Untash, Untash-Napirisha\'s temple city', '温塔什-纳皮里沙之神庙城杜尔-温塔什')
if A6:
    std(HANA, 'place.terqa', ('Kings of the land of Hana', '哈纳之地之王'), ('Dagan of Terqa', '泰尔卡之达干'), AKL, ('Akkadian in the year names and contracts', '年名与契约用阿卡德语'),
        'eth.amorite', ('The Hanaean Amorites', '哈纳亚摩利人'), rel='rel.west_semitic_polytheism')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
EPOP = ('Population: estimate (order of magnitude; no published figure was found; every credible value gives Population D).',
        '人口：估计（数量级；未见已发表数字；一切可信数值所得人口等级均为D）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, py, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, py, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, py, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, py, f'Area: Cliopatria polygon "{name}" {yrs} BCE, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”前{yrs.replace("–", "—前")}年多边形，{a:g}千平方公里。' + azh)
MEAS = {
    ISIN: [E(32, -1990, 0.5, -1990, 'Isin with Ur, Uruk, Nippur and Eridu (Cliopatria\'s composite "Sumerian City-States" of 2000–1801 BCE covers 54 thousand km² for all Sumer).', '伊辛连同乌尔、乌鲁克、尼普尔与埃利都（Cliopatria前2000—前1801年合成实体“Sumerian City-States”合苏美尔全境5.4万平方公里）。'),
           E(16.5, -1900, 0.3, -1900, 'Isin and Nippur after the loss of Ur.', '失乌尔后之伊辛与尼普尔。'),
           E(8, -1830, 0.18, -1830, 'the kingdom round Isin.', '伊辛周边之王国。')],
    BAB: [G(7.8, -1795, 0.2, -1795, 'Babylonia', '1800–1761'),
          G(97.1, -1755, 1.2, -1755, 'Babylonia', '1760–1751', 'Hammurabi\'s realm after the conquests.', '汉谟拉比诸征服后之疆域。'),
          G(220.1, -1745, 1.6, -1745, 'Babylonia', '1750–1701', 'Includes the middle Euphrates; the south was lost in the 1730s.', '含幼发拉底河中游；南方于前1730年代失去。', 'disputed'),
          G(126.7, -1650, 1.0, -1650, 'Babylonia', '1700–1601', 'Northern Babylonia and the middle Euphrates.', '巴比伦尼亚北部与幼发拉底河中游。', 'disputed')],
    KAS: [G(126.8, -1510, 0.9, -1510, 'Babylonia', '1600–1501', 'Drawn without the Sealand.', '不含海国。', 'disputed'),
          G(119.5, -1450, 1.1, -1450, 'Babylonia', '1500–1401'),
          G(226.5, -1350, 1.5, -1350, 'Babylonia', '1400–1301', 'Includes the Diyala and the middle Euphrates.', '含迪亚拉河谷与幼发拉底河中游。', 'disputed'),
          G(132.6, -1180, 1.2, -1180, 'Babylonia', '1200–1151')],
    LAR: [E(6, -1900, 0.15, -1900, 'Larsa with Ur and the Gulf ports.', '拉尔萨连同乌尔与海湾诸港。'),
          E(12, -1810, 0.3, -1810, 'Larsa with Ur and Uruk under Warad-Sin and Rim-Sin.', '瓦拉德-辛与里姆-辛时拉尔萨连同乌尔与乌鲁克。'),
          G(48.5, -1780, 0.6, -1780, 'Sumerian City-States', '1800–1761', 'The composite for all Sumer, which Rim-Sin then ruled.', '合苏美尔全境之合成实体，时为里姆-辛所统。', 'disputed')],
    ESH: [E(4.2, -1975, 0.08, -1975, 'Eshnunna and the lower Diyala.', '埃什努纳与迪亚拉河下游。'),
          E(15, -1830, 0.25, -1830, 'the Diyala valley united by Ipiq-Adad II and Naram-Sin.', '伊皮克-阿达德二世与纳拉姆-辛所统一之迪亚拉河谷。'),
          E(24, -1780, 0.4, -1780, 'the Diyala, the Tigris and Rapiqum under Dadusha and Ibal-pi-El II.', '达杜沙与伊巴勒-皮-埃勒二世时之迪亚拉河谷、底格里斯河与拉皮库姆。')],
    MARI: [E(27, -1810, 0.25, -1810, 'the Euphrates valley from Mari to Tuttul and the Hana steppe under Yahdun-Lim.', '亚赫敦-利姆时自马里至图图勒之幼发拉底河谷与哈纳草原。')] + (
          [E(33, -1770, 0.3, -1770, 'Zimri-Lim\'s kingdom from Mari to the lower Khabur.', '齐姆里-利姆自马里至哈布尔河下游之王国。')] if A5 else []),
    OAS: [E(1.5, -2000, 0.02, -2000, 'the city of Assur and its fields.', '亚述城及其田地。'),
          E(2, -1930, 0.03, -1930, 'Assur and its hinterland; the Kanesh colonies were merchant settlements under Anatolian rulers.', '亚述城及其腹地；卡内什诸商站为安纳托利亚统治者治下之商人聚落。'),
          E(2.2, -1850, 0.032, -1850, 'Assur and its hinterland.', '亚述城及其腹地。')],
    UMK: [E(150, -1780, 1.1, -1780, 'Shamshi-Adad\'s kingdom from the Euphrates at Mari to the Zagros foothills (enwiki map; Cliopatria\'s "Assyria" of 1800–1761 BCE, 77 thousand km², omits Mari).', '沙姆希-阿达德自马里之幼发拉底河至扎格罗斯山麓之王国（英文维基地图；Cliopatria前1800—前1761年“Assyria”7.7万平方公里，不含马里）。'),
          G(25.6, -1750, 0.25, -1750, 'Assyria', '1760–1701', 'Ishme-Dagan\'s kingdom of Ekallatum and Assur.', '伊什梅-达干之埃卡拉图姆与亚述城王国。', 'disputed')],
    SEA: [G(8.3, -1650, 0.15, -1650, 'First Sealand Dynasty', '1700–1601', cert='disputed'),
          G(13.1, -1540, 0.2, -1540, 'First Sealand Dynasty', '1600–1501', cert='disputed')],
    SHS: [G(25.3, -2010, 0.2, -2010, 'Elam', '2100–2001', cert='disputed'),
          G(111.3, -1900, 0.6, -1900, 'Elam', '2000–1801', cert='disputed'),
          G(145.5, -1770, 0.7, -1770, 'Elam', '1800–1761', cert='disputed'),
          G(79.4, -1650, 0.5, -1650, 'Elam', '1760–1601', cert='disputed')],
    MEL: [G(79.4, -1420, 0.4, -1420, 'Elam', '1600–1401', cert='disputed'),
          G(82, -1370, 0.45, -1370, 'Elam', '1400–1301', cert='disputed'),
          G(82, -1250, 0.5, -1250, 'Elam', '1300–1151', cert='disputed'),
          G(215.1, -1140, 1.0, -1140, 'Elam', '1150–1101', 'With the conquests in Babylonia.', '含巴比伦尼亚之征服地。', 'disputed')],
}
if not A5:
    MEAS[MARZ] = [E(33, -1770, 0.3, -1770, 'Zimri-Lim\'s kingdom from Mari to the lower Khabur.', '齐姆里-利姆自马里至哈布尔河下游之王国。')]
if A6:
    MEAS[HANA] = [E(14, -1735, 0.1, -1735, 'the Euphrates from Terqa to the lower Khabur.', '自泰尔卡至哈布尔河下游之幼发拉底河谷。')]
ASY_M = [G(25.4, -1720, 0.15, -1720, 'Assyria', '1760–1701', 'Assur and its hinterland (the polygon is shared with Ishme-Dagan\'s kingdom; 25.4 taken to keep the two phases distinct, V29).', '亚述城及其腹地（与伊什梅-达干王国共用此多边形）。', 'disputed'),
         G(63.7, -1600, 0.3, -1600, 'Assyria', '1700–1501', cert='disputed'),
         G(35.8, -1470, 0.25, -1470, 'Assyria', '1500–1401', cert='disputed')] + (
        [G(34.4, -1400, 0.25, -1400, 'Assyria', '1400–1301', 'Assur under Mitanni.', '米坦尼治下之亚述城。', 'disputed')] if D1 == 'a' else [])
GRADED = LEG + NEW
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
if ASY_NEW:
    for (sid, s, e), v in zip([r for r in ph_rows(ASY) if r[1] < -1363], ASY_M):
        assert s <= int(v[1]) <= e, (sid, s, e, v)
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))

# ------------------------------------------------------------------ 7. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=CR, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', 'circa'); kw.setdefault('end_precision', 'circa')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
SACK_UR = next(e['event_id'] for e in d.t['events'] if e['name_en'] == 'Sack of Ur (2004 BCE)')
d.link_event(SACK_UR, SHS, 'party', '', source='enwiki;' + WHE)
ev('Ishbi-Erra\'s expulsion of the Elamites from Ur', '伊什比-埃拉逐埃兰人出乌尔', 'evt.war', -1985, -1985, [(ISIN, 'party', ''), (SHS, 'affected', '')],
   'Ishbi-Erra of Isin drove the Elamite garrison left by Kindattu out of Ur and took the city, claiming the heritage of Ur III.',
   '伊辛之伊什比-埃拉逐金达图所留之埃兰驻军出乌尔，取其城，承乌尔第三王朝之遗绪。')
ev('Code of Lipit-Ishtar', '利皮特-伊什塔尔法典', 'evt.constitution', -1930, -1930, [(ISIN, 'party', '')],
   'Lipit-Ishtar of Isin issued a Sumerian law code with prologue and epilogue, a model for later Mesopotamian codes.',
   '伊辛之利皮特-伊什塔尔颁布苏美尔语法典，有序言与结语，为后世美索不达米亚法典之范本。', wikidata='Q502513')
ev('Gungunum\'s capture of Ur', '衮古努姆取乌尔', 'evt.invasion', -1926, -1926, [(LAR, 'party', ''), (ISIN, 'affected', 'phase')],
   'Gungunum of Larsa took Ur from Isin, cutting Isin off from the Gulf trade; the two kingdoms then contended for Nippur.',
   '拉尔萨之衮古努姆自伊辛取乌尔，断伊辛之海湾贸易；两国继而争夺尼普尔。')
ev('Rim-Sin I\'s conquest of Isin', '里姆-辛一世征服伊辛', 'evt.invasion', -1794, -1794, [(LAR, 'party', 'phase'), (ISIN, 'affected', 'end')],
   'Rim-Sin I of Larsa took Isin from Damiq-ilishu and began a new era of year names counted from the conquest.',
   '拉尔萨之里姆-辛一世自达米克-伊里舒手中取伊辛，自此以征服之年起算年名。')
ev('Shamshi-Adad I\'s conquest of Assur', '沙姆希-阿达德一世征服亚述城', 'evt.invasion', -1808, -1808, [(UMK, 'party', 'start'), (OAS, 'affected', 'end')],
   'Shamshi-Adad of Ekallatum deposed Erishum II and took Assur, the start of his Upper Mesopotamian kingdom.',
   '埃卡拉图姆之沙姆希-阿达德废埃里舒姆二世，取亚述城，其上美索不达米亚王国由此而始。')
ev('Shamshi-Adad I\'s conquest of Mari', '沙姆希-阿达德一世征服马里', 'evt.invasion', -1796, -1796, [(UMK, 'party', ''), (MARI, 'affected', 'end' if not A5 else '')],
   'After Sumu-Yamam was murdered, Shamshi-Adad took Mari and made his son Yasmah-Addu its king; the Lim family went into exile.',
   '苏穆-亚马姆遇弑后，沙姆希-阿达德取马里，立其子亚斯马赫-阿杜为王；利姆家族流亡。')
ev('Elamite capture of Eshnunna', '埃兰攻取埃什努纳', 'evt.invasion', -1765, -1765, [(SHS, 'party', ''), (ESH, 'affected', ''), (MARZ, 'party', ''), (BAB, 'party', '')],
   'The sukkalmah Siwe-palar-huppak, with troops of Mari and Babylon, took Eshnunna and killed Ibal-pi-El II; Elam then turned on Babylon and was driven back by Hammurabi\'s coalition.',
   '苏卡尔马赫西韦-帕拉尔-胡帕克率马里与巴比伦之兵取埃什努纳，杀伊巴勒-皮-埃勒二世；埃兰继而攻巴比伦，为汉谟拉比之联盟击退。', src='enwiki')
ev('Hammurabi\'s conquest of Larsa', '汉谟拉比征服拉尔萨', 'evt.invasion', -1763, -1763, [(BAB, 'party', ''), (LAR, 'affected', 'end')],
   'Hammurabi besieged Larsa for months and captured Rim-Sin I, taking the south (his year 31 names the defeat of Larsa).',
   '汉谟拉比围拉尔萨数月，擒里姆-辛一世，取南方。')
ev('Hammurabi\'s occupation of Eshnunna', '汉谟拉比占领埃什努纳', 'evt.invasion', -1762, -1762, [(BAB, 'party', ''), (ESH, 'affected', 'end')],
   'Babylonian troops occupied Eshnunna in Hammurabi\'s year 31 and returned the statue of Ashur that Eshnunna had taken; his year 38 records its destruction by a flood.',
   '汉谟拉比第31年巴比伦军占领埃什努纳，归还埃什努纳所掠之亚述神像；其第38年年名记以洪水毁之。', src='enwiki')
ev('Hammurabi\'s conquest of Mari', '汉谟拉比征服马里', 'evt.invasion', -1761, -1759, [(BAB, 'party', ''), (MARZ, 'affected', 'end')],
   'Hammurabi turned on his ally Zimri-Lim, took Mari (his year 33) and destroyed its walls two years later; the palace archive was left in the ruins.',
   '汉谟拉比背弃盟友齐姆里-利姆，取马里（其第33年），两年后毁其城墙；王宫档案遗于废墟之中。', src='enwiki')
ev('Code of Hammurabi', '汉谟拉比法典', 'evt.constitution', -1754, -1754, [(BAB, 'party', '')],
   'Hammurabi set up a stele with 282 laws, prologue and epilogue near the end of his reign; it was later carried to Susa by Shutruk-Nahhunte.',
   '汉谟拉比晚年立碑刻法律282条及序言与结语；后为舒特鲁克-纳洪特掠至苏萨。', src='enwiki', wikidata='Q93304')
ev('Revolts against Samsu-iluna', '反萨姆苏-伊卢纳之叛乱', 'evt.revolt', -1742, -1736, [(BAB, 'affected', '')],
   'Rim-Sin II at Larsa, Rim-Anum at Uruk, Iluni at Eshnunna and other cities rose against Babylon; Samsu-iluna defeated them and tore down city walls in the south.',
   '拉尔萨之里姆-辛二世、乌鲁克之里姆-阿努姆、埃什努纳之伊卢尼与他城反巴比伦；萨姆苏-伊卢纳平之，拆毁南方城墙。', src='enwiki')
ev('Samsu-iluna\'s war against Yadikh-Abu', '萨姆苏-伊卢纳对亚迪赫-阿布之战', 'evt.war', -1723, -1723, [(BAB, 'party', ''), (HANA, 'affected', 'end')],
   'Samsu-iluna\'s year 28 records his defeat of Yadikh-Abu of Hana; a deputy with a Kassite name, Kashtiliashu, followed at Terqa.',
   '萨姆苏-伊卢纳第28年年名记其败哈纳之亚迪赫-阿布；继之于泰尔卡者为有加喜特之名之代理人卡什提利亚舒。', src='enwiki;' + BUK)
ev('Puzur-Sin\'s expulsion of Asinum', '普祖尔-辛逐阿西努姆', 'evt.revolt', -1735, -1735, [(ASY if ASY_NEW else None, 'party', 'start'), (UMK, 'affected', 'end')],
   'Puzur-Sin drove Asinum, descendant of Shamshi-Adad and "of foreign seed", from Assur, demolished his palace and restored native rule.',
   '普祖尔-辛将沙姆希-阿达德之后裔、“异族之种”阿西努姆逐出亚述城，拆其宫殿，恢复本土统治。', src='enwiki')
ev('Hittite sack of Babylon', '赫梯洗劫巴比伦', 'evt.invasion', -1595, -1595, [(HIT, 'party', ''), (BAB, 'affected', 'end')],
   'Mursili I of the Hittites marched down the Euphrates, sacked Babylon and carried off Marduk\'s statue, ending the First Dynasty under Samsu-ditana.',
   '赫梯之穆尔西利一世沿幼发拉底河而下，洗劫巴比伦，掠走马尔杜克神像，第一王朝于萨姆苏-迪塔纳时终结。', src='enwiki', wikidata='Q28169617')
ev('Ulamburiash\'s conquest of the Sealand', '乌兰布里亚什征服海国', 'evt.invasion', -1475, -1475, [(KAS, 'party', 'phase'), (SEA, 'affected', 'end')],
   'The Kassite Ulamburiash defeated Ea-gamil, last king of the Sealand, who fled to Elam, and reunited Babylonia.',
   '加喜特之乌兰布里亚什败海国末王埃亚-加米勒，后者逃往埃兰，巴比伦尼亚复归统一。')
ev('Saushtatar\'s sack of Assur', '绍什塔塔尔洗劫亚述城', 'evt.invasion', -1430, -1430, [(MIT, 'party', ''), (ASY if ASY_NEW else None, 'affected', 'phase' if D1 == 'a' else '')],
   'Saushtatar of Mitanni sacked Assur and carried its silver and gold doors to Washukanni; Assur became Mitanni\'s tributary until Ashur-uballit I.',
   '米坦尼之绍什塔塔尔洗劫亚述城，将其金银之门运往瓦舒卡尼；亚述城为米坦尼之纳贡国，至亚述-乌巴利特一世止。', src='enwiki', certainty='disputed')
ev('Tukulti-Ninurta I\'s conquest of Babylon', '图库尔蒂-尼努尔塔一世征服巴比伦', 'evt.invasion', -1225, -1225, [(ASY, 'party', ''), (KAS, 'affected', '' if A3 else 'phase')],
   'Tukulti-Ninurta I of Assyria defeated and captured Kashtiliash IV, tore down Babylon\'s walls and ruled it for seven years.',
   '亚述之图库尔蒂-尼努尔塔一世败擒卡什提利亚什四世，拆巴比伦城墙，统治其城七年。', src='enwiki')
ev('Elamite conquest of Babylonia', '埃兰征服巴比伦尼亚', 'evt.invasion', -1158, -1155, [(MEL, 'party', ''), (KAS, 'affected', 'end')],
   'Shutruk-Nahhunte killed Zababa-shuma-iddin and carried the stele of Hammurabi and other monuments to Susa; his son Kutir-Nahhunte deposed Enlil-nadin-ahi and took Marduk\'s statue.',
   '舒特鲁克-纳洪特杀扎巴巴-舒马-伊丁，将汉谟拉比石碑等纪念物运至苏萨；其子库提尔-纳洪特废恩利尔-纳丁-阿希，掠马尔杜克神像。', src='enwiki;' + WHE)
ev('Nebuchadnezzar I\'s sack of Susa', '尼布甲尼撒一世洗劫苏萨', 'evt.invasion', -1110, -1110, [(MEL, 'affected', '')],
   'Nebuchadnezzar I of Babylon defeated Hutelutush-Inshushinak, sacked Susa and brought back Marduk\'s statue.',
   '巴比伦之尼布甲尼撒一世败胡特卢图什-因舒希纳克，洗劫苏萨，迎回马尔杜克神像。', src='enwiki;' + WHE)

# ------------------------------------------------------------------ 8. records (exclusions.csv)
REC = [dict(name_en='Minor kingdoms of the Isin–Larsa period (Uruk under Sin-kashid, Kazallu, Malgium, Der, Kish, Sippar)', name_zh='伊辛-拉尔萨时期诸小王国（辛-卡希德之乌鲁克、卡扎卢、马尔吉乌姆、德尔、基什、西帕尔）',
            start=-1900, end=-1760, outcome='filter', region_id=WA, source=CR, related_polity_id=BAB,
            reason_en='Kingdoms of the Amorite period that are neither great kings of the Mari letter nor held other kingdoms as dependants for about 25 years (R2 a: F2(a), F3); several, as Uruk under Sin-kashid and his successors, had their own year names and kings in succession and would pass if tested singly (R2 b) (S184 C026; S186)',
            reason_zh='亚摩利时期诸王国，既非马里书信所列之大王，亦未以他国为附属达约25年（R2 a：F2(a)、F3）；其中如辛-卡希德及其后继者之乌鲁克有自身年名与相继之王，若单独检验当可通过（R2 b）（S184 C026；S186）'),
       dict(name_en='Petty kingdoms of Upper Mesopotamia and Syria (Andarig, Kurda, Karana, Apum, Ashnakkum, Ilansura, Kahat, Talhayum, Tuttul …)', name_zh='上美索不达米亚与叙利亚诸小王国（安达里格、库尔达、卡拉纳、阿普姆、阿什纳库姆、伊兰苏拉、卡哈特、塔勒哈尤姆、图图勒……）',
            start=-1800, end=-1700, outcome='filter', region_id=WA, source=CR, related_polity_id=UMK,
            reason_en='The "kings who follow" a great king in the Mari letters ("ten or fifteen kings follow Hammurabi …"), dozens at once (F1), whose wars were made with or for their patron; R2 a admits only the great kings and F3 (S184 C030; S186)',
            reason_zh='马里书信所谓追随大王之诸王（“十至十五王追随汉谟拉比……”），同时有数十（F1），其战事与宗主同进或为宗主而战；R2 a仅纳入大王与F3（S184 C030；S186）'),
       dict(name_en='Rebel kingdoms against Samsu-iluna (Rim-Sin II of Larsa, Rim-Anum of Uruk, Lipissa and Iluni of Eshnunna)', name_zh='反萨姆苏-伊卢纳之叛王诸国（拉尔萨之里姆-辛二世、乌鲁克之里姆-阿努姆、埃什努纳之利皮萨与伊卢尼）',
            start=-1742, end=-1729, outcome='filter', region_id=WA, source=CR, related_polity_id=BAB,
            reason_en='Kings who rose against Babylon after Hammurabi; each held its city for one to a few years (Iluni has six or seven year names), they are not of the earlier houses (§3.3 fails: a new polity each), and none is a great king or held others as dependants for about 25 years (R2 a: F2(a), F3); under R2 b they would be tested singly (S186)',
            reason_zh='汉谟拉比之后起而反巴比伦之诸王；各据其城一至数年（伊卢尼有六至七个年名），皆非旧王室（§3.3不成立：各为新政权），且无一为大王或以他国为附属达约25年（R2 a：F2(a)、F3）；依R2 b则单独检验（S186）'),
       dict(name_en='Simurrum under Iddi-Sin and Zabazuna', name_zh='伊迪-辛与扎巴祖纳治下之西穆鲁姆', start=-2000, end=-1980, outcome='filter', region_id=WA, source='enwiki', related_polity_id=ISIN,
            reason_en='The Hurrian kingdom of Simurrum in the Zagros became independent after Ur III; Iddi-Sin and his son Zabazuna, contemporaries of Ishbi-Erra, are known from their own inscriptions and reliefs (two successive kings), but it is neither a great king nor shown to hold others as dependants for about 25 years (R2 a: F2(a), F3; handed over from S185 X0622) (S186)',
            reason_zh='扎格罗斯山之胡里安王国西穆鲁姆于乌尔第三王朝之后独立；与伊什比-埃拉同时之伊迪-辛及其子扎巴祖纳见于其铭文与浮雕（两位相继之王），然既非大王，亦无证据表明其以他国为附属达约25年（R2 a：F2(a)、F3；承S185 X0622）（S186）')]
if A6:
    REC.append(dict(name_en='Later kings of Hana (Kashtiliashu to Hammurapih)', name_zh='哈纳后期诸王（卡什提利亚舒至哈穆拉皮赫）', start=-1720, end=-1350, outcome='defer', region_id=WA, source='enwiki;' + BUK, related_polity_id=HANA,
                    reason_en='After Samsu-iluna\'s victory (1723) Kashtiliashu was probably his deputy (V1); the later kings of the land of Hana (Sunuhru-Ammu, Ammi-madar, then after a gap Iddin-Kakka, Ishar-Lim, Iggid-Lim, Isih-Dagan, Hammurapih) are dated only by contract typology (Podany 2002), and Sinia and Qish-Addu ruled under the Mitanni kings Saushtatar and Parattarna; their independence is settled with Mitanni (G06-B3) or at the Stage 3 close (S186 D6 a)',
                    reason_zh='萨姆苏-伊卢纳得胜（前1723年）后，卡什提利亚舒或为其代理人（V1）；哈纳之地后期诸王（苏努赫鲁-阿穆、阿米-马达尔，中断后伊丁-卡卡、伊沙尔-利姆、伊吉德-利姆、伊西赫-达干、哈穆拉皮赫）仅依契约类型定年（波达尼2002年），西尼亚与基什-阿杜在米坦尼王绍什塔塔尔与帕拉塔尔纳治下；其独立与否随米坦尼（G06-B3）或于第三阶段收尾时裁定（S186 D6 a）'))
else:
    REC.append(dict(name_en='Hana (Terqa)', name_zh='哈纳（泰尔卡）', start=-1750, end=-1350, outcome='defer', region_id=WA, source='enwiki;' + BUK, related_polity_id=BAB,
                    reason_en='The kingdom of the land of Hana on the middle Euphrates after Mari\'s fall: Yapah-Sumu-abu, Isi-Sumu-abu and Yadikh-Abu (two successive kings with year names, defeated by Samsu-iluna in 1723), then later kings dated only by contract typology (Podany 2002), some under Mitanni; deferred as a whole to be settled with Mitanni (G06-B3) (S184 C035; S186 D6 b)',
                    reason_zh='马里覆亡后幼发拉底河中游哈纳之地之王国：亚帕赫-苏穆-阿布、伊西-苏穆-阿布与亚迪赫-阿布（有年名之两位相继之王，前1723年为萨姆苏-伊卢纳所败），其后诸王仅依契约类型定年（波达尼2002年），部分在米坦尼治下；整体暂缓，随米坦尼（G06-B3）裁定（S184 C035；S186 D6 b）'))
if D1 == 'c':
    REC.append(dict(name_en='Assur after Shamshi-Adad\'s line (Puzur-Sin to Eriba-Adad I)', name_zh='沙姆希-阿达德一系之后之亚述城（普祖尔-辛至埃里巴-阿达德一世）', start=-1735, end=-1363, outcome='defer', region_id=WA, source=CR + ';' + BRA, related_polity_id=ASY,
                    reason_en='Assur under Puzur-Sin, the usurpers and the Adaside dynasty to Eriba-Adad I, a tributary of Mitanni c. 1430–1363 that kept its own kings and treaties; whether Assyria (P00026) starts here or in 1363 is settled with its review in G06-B4 (S186 D1 c)',
                    reason_zh='普祖尔-辛、诸篡位者与阿达西王朝至埃里巴-阿达德一世之亚述城，约前1430—前1363年为米坦尼之纳贡国而仍有其王与条约；亚述（P00026）起于此抑或前1363年，于G06-B4审校时裁定（S186 D1 c）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', **r)

# ------------------------------------------------------------------ 9. administrations (W10): none — the land passes between polities in the data

# ------------------------------------------------------------------ 10. relations
for f_, t_, typ, y, en, zh in [
        (ISIN, UR3, 'claims_succession_of', -2017, 'Ishbi-Erra took the title king of Sumer and Akkad as heir of Ur III.', '伊什比-埃拉以乌尔第三王朝继承者自居，号苏美尔与阿卡德之王。'),
        (ISIN, LAR, 'merged_into', -1794, 'Rim-Sin I took Isin.', '里姆-辛一世取伊辛。'),
        (LAR, BAB, 'merged_into', -1763, 'Hammurabi took Larsa and the south.', '汉谟拉比取拉尔萨与南方。'),
        (ESH, BAB, 'merged_into', -1762, 'Babylon occupied Eshnunna.', '巴比伦占领埃什努纳。'),
        (MARZ, BAB, 'merged_into', -1761, 'Hammurabi took Mari.', '汉谟拉比取马里。'),
        (OAS, UMK, 'merged_into', -1808, 'Shamshi-Adad I took Assur.', '沙姆希-阿达德一世取亚述城。'),
        (SEA, KAS, 'merged_into', -1475, 'Ulamburiash conquered the Sealand.', '乌兰布里亚什征服海国。'),
        ] + (
        [(MARI, UMK, 'merged_into', -1796, 'Shamshi-Adad took Mari.', '沙姆希-阿达德取马里。')] if not A5 else []) + (
        [(HANA, BAB, 'merged_into', -1723, 'Samsu-iluna defeated Yadikh-Abu; Kashtiliashu was probably his deputy.', '萨姆苏-伊卢纳败亚迪赫-阿布；卡什提利亚舒或为其代理人。')] if A6 else []) + (
        [(UMK, ASY, 'succeeded_by', -1735, 'Puzur-Sin drove Shamshi-Adad\'s descendant from Assur.', '普祖尔-辛将沙姆希-阿达德之后裔逐出亚述城。')] if ASY_NEW else []):
    d.add_relation(f_, t_, typ, start=y, certainty='probable', source=CR, note_en=en, note_zh=zh)
if D1 == 'a':
    d.add_relation(ASY, MIT, 'vassal_of', start=-1430, end=-1363, certainty='probable', source=CR + ';' + BRA,
                   note_en='Assur paid tribute to Mitanni after Saushtatar\'s sack but kept its own kings and treaties (S186 D1 a).', note_zh='绍什塔塔尔洗劫后亚述城向米坦尼纳贡，然仍有其王与条约（S186 D1 a）。')
if not A3:
    d.add_relation(KAS, ASY, 'vassal_of', start=-1225, end=-1216, certainty='disputed', source=CR,
                   note_en='Tukulti-Ninurta I ruled Babylon through three kings, or they were rivals (S186 D3 b).', note_zh='图库尔蒂-尼努尔塔一世借三王统治巴比伦，或三王为争立者（S186 D3 b）。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(BAB, 'Babylonia', 'part', 'Q47690', 'Snapshots 1800–1601 BCE of the composite "Babylonia" (7.8–220 thousand km²); the data has 1894–1595 BCE (date_check: start 94 years late)',
   '合成实体“Babylonia”前1800—前1601年快照（0.78万至22万平方公里）；本数据为前1894—前1595年（date_check：起始晚94年）')
CW(KAS, 'Babylonia', 'part', 'Q47690', 'Snapshots 1600–1151 BCE of the composite "Babylonia" (119–227 thousand km²)', '合成实体“Babylonia”前1600—前1151年快照（11.9万至22.7万平方公里）')
for pid in (ISIN, LAR):
    CW(pid, 'Sumerian City-States', 'part', 'Q2345840', 'One of the kingdoms inside Cliopatria\'s composite "Sumerian City-States" (2000–1761 BCE: 54 and 48.5 thousand km²)', 'Cliopatria合成实体“Sumerian City-States”（前2000—前1761年：5.4万与4.85万平方公里）内之王国之一')
CW(SEA, 'First Sealand Dynasty', 'same', 'Q7440601', 'Snapshots 1700–1401 BCE (8.3–15.4 thousand km²); the data has c. 1732–1475 BCE (date_check: end 74 years later in Cliopatria)', '快照前1700—前1401年（0.83万至1.54万平方公里）；本数据为约前1732—前1475年（date_check：Cliopatria之终止晚74年）')
CW(SHS, 'Elam', 'part', 'Q128904', 'The part of Cliopatria\'s "Elam" for 2100–1601 BCE (25–146 thousand km²)', 'Cliopatria“Elam”前2100—前1601年部分（2.5万至14.6万平方公里）')
CW(MEL, 'Elam', 'part', 'Q128904', 'The part of Cliopatria\'s "Elam" for 1600–1101 BCE (79–215 thousand km²)', 'Cliopatria“Elam”前1600—前1101年部分（7.9万至21.5万平方公里）')
CW(UMK, 'Assyria', 'part', 'Q41137', 'Cliopatria\'s "Assyria" snapshots 1800–1701 BCE (77 and 26 thousand km²) draw the Assur part of the kingdom', 'Cliopatria“Assyria”前1800—前1701年快照（7.7万与2.6万平方公里）绘出王国之亚述部分')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #14 Old Kingdom of Egypt (A C A A A B), #6 Western Qin (typical small state);
#     the Akkadian Empire and Ur III (S185) as the earlier Mesopotamian empires; city-kingdoms default to C (G5) with B where a record shows more.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
ORD = g('C', 'Ordinary for the region and time.', '本地区当时一般水平。')
CT = g('C', 'Bronze-casting, irrigation and brick building standard in Mesopotamia.', '青铜铸造、灌溉与砖构为美索不达米亚通行技术。')
SC = g('C', 'Palace and temple rations; scribal schooling for the few.', '王宫与神庙配给；书吏教育限于少数人。')
CU = g('C', 'Royal inscriptions and temple building in the common tradition.', '王室铭文与神庙营建，属共同传统。')
GC = g('C', 'Hereditary kingship with governors of the dependent towns.', '世袭王权，附属城镇设总督。')
EC = g('C', 'Irrigated barley, dates and wool; temple and palace estates.', '灌溉大麦、椰枣与羊毛；神庙与王宫庄园。')
ELC = g('C', 'Highland herding and the farms of Susiana.', '高地畜牧与苏西亚那之农田。')
RT = {}
RT[ISIN] = [CC(g('B', 'Gulf trade through Ur and the Ur III estates inherited.', '经乌尔之海湾贸易，继承乌尔第三王朝之庄园。'), g('B', 'Expelled the Elamites from Ur.', '逐埃兰人出乌尔。'),
               g('B', 'Isin hymns and copies of Sumerian literature; Lipit-Ishtar\'s code.', '伊辛赞美诗与苏美尔文学抄本；利皮特-伊什塔尔法典。'), CT,
               g('B', 'A written law code and governors over Sumer\'s cities.', '成文法典与苏美尔诸城之总督。'), SC),
            CC(g('C', 'Cut off from the Gulf and the canals by Larsa.', '为拉尔萨所阻，失海湾与运河。'), g('C', 'Lost Ur; Nippur changed hands.', '失乌尔；尼普尔数易其手。'), CU, CT, GC, SC),
            CC(EC, g('C', 'Held Isin until Rim-Sin took it.', '守伊辛至里姆-辛取之。'), g('C', 'Enlil-bani\'s temples at Isin.', '恩利尔-巴尼于伊辛所建神庙。'), CT, GC, SC)]
RT[BAB] = [CC(EC, g('C', 'Wars with Kazallu and Larsa\'s neighbours.', '与卡扎卢及拉尔萨邻国交战。'), CU, CT, GC, SC),
           CC(g('A', 'Mesopotamia\'s canals and trade under one king; tariffs fixed in law.', '美索不达米亚运河与贸易归于一王；法定价格。'), g('A', 'Conquered Larsa, Eshnunna and Mari within four years.', '四年之内征服拉尔萨、埃什努纳与马里。'),
              g('A', 'The Code of Hammurabi; Old Babylonian the classical form of Akkadian.', '《汉谟拉比法典》；古巴比伦语为阿卡德语之经典形态。'), g('B', 'Old Babylonian mathematics and canal engineering.', '古巴比伦数学与运河工程。'),
              g('A', 'Codified law and governors reporting by letter to the king.', '成文法与以书信向王禀报之总督。'), g('B', 'The code protects widows, orphans and debtors.', '法典保护寡妇、孤儿与债务人。')),
           CC(g('B', 'The south\'s economy collapsed after the revolts.', '叛乱之后南方经济崩溃。'), g('B', 'Crushed the revolts of 1742–1736.', '平定前1742—前1736年之叛乱。'),
              g('B', 'Old Babylonian scribal schools at Nippur and Sippar.', '尼普尔与西帕尔之古巴比伦书吏学校。'), g('B', 'Old Babylonian mathematics and astronomy.', '古巴比伦数学与天文。'), g('B', 'Governors and law kept; the south abandoned.', '保持总督与法律；放弃南方。'), SC),
           CC(EC, g('C', 'Held northern Babylonia against the Sealand and Kassites.', '守巴比伦尼亚北部以抗海国与加喜特人。'), g('B', 'The Atrahasis epic and the Venus tablet.', '《阿特拉哈西斯》史诗与金星泥板。'),
              g('B', 'Systematic records of Venus observations.', '系统之金星观测记录。'), GC, g('B', 'Ammi-saduqa\'s edict cancelling debts.', '阿米-萨杜卡免除债务之敕令。'))]
RT[KAS] = [CC(le('C', 'few texts survive.', '存世文献甚少。'), g('C', 'Shared Babylonia with the Sealand.', '与海国分据巴比伦尼亚。'), CU, CT, le('C', 'little known of the government.', '政府所知甚少。'), SC),
           CC(g('B', 'Babylonia reunited; trade with Dilmun and Egypt.', '巴比伦尼亚重归统一；与迪尔蒙及埃及通商。'), g('B', 'Ulamburiash conquered the Sealand.', '乌兰布里亚什征服海国。'),
              g('B', 'Karaindash\'s temple at Uruk; the ziggurat of Dur-Kurigalzu.', '卡拉因达什之乌鲁克神庙；杜尔-库里加尔祖塔庙。'), CT, g('B', 'Provinces under governors; land grants on kudurrus.', '行省设总督；界碑载赐地。'), SC),
           CC(g('B', 'Gold from Egypt and lapis in the Amarna exchange of gifts.', '阿马尔纳礼物往来中之埃及黄金与青金石。'), g('B', 'Kurigalzu II defeated Elam and took Susa.', '库里加尔祖二世败埃兰，取苏萨。'),
              g('A', 'Babylonian the diplomatic language from Egypt to Hatti; literature standardised.', '巴比伦语为自埃及至赫梯之外交语言；文学经典定型。'), g('B', 'Glassmaking and moulded brick reliefs.', '玻璃制造与模制砖浮雕。'),
              g('B', 'The Nippur archives of provincial administration.', '尼普尔行省行政档案。'), SC),
           CC(EC, g('D', 'Lost Babylon to Elam; the last kings deposed.', '巴比伦失于埃兰；末代诸王被废。'), g('B', 'Kudurrus and the Marduk theology of Babylon.', '界碑与巴比伦之马尔杜克神学。'), CT, GC, SC)]
RT[LAR] = [CC(g('B', 'Gulf trade through Ur and Dilmun.', '经乌尔与迪尔蒙之海湾贸易。'), g('B', 'Gungunum took Ur and raided Anshan.', '衮古努姆取乌尔，侵掠安善。'), CU, CT, GC, SC),
           CC(g('B', 'Canals and new land under Warad-Sin.', '瓦拉德-辛时之运河与新垦地。'), g('B', 'Rim-Sin took Uruk against a coalition.', '里姆-辛破联盟取乌鲁克。'), CU, CT, GC, SC),
           CC(g('B', 'Crown land and canals across the south.', '南方各地之王田与运河。'), g('B', 'Rim-Sin I conquered Isin.', '里姆-辛一世征服伊辛。'), g('B', 'Rim-Sin\'s temples and hymns.', '里姆-辛之神庙与赞美诗。'), CT,
              g('B', 'Two capitals and royal administration of the south.', '两都与南方之王室行政。'), SC)]
RT[ESH] = [CC(EC, le('C', 'local wars with Der and Isin.', '与德尔及伊辛之地方战事。'), g('C', 'Bilalama\'s palace and temples.', '比拉拉马之王宫与神庙。'), CT, GC, SC),
           CC(g('B', 'The Diyala united and the Tigris trade.', '统一迪亚拉河谷，控底格里斯河贸易。'), g('B', 'Ipiq-Adad II and Naram-Sin conquered far afield.', '伊皮克-阿达德二世与纳拉姆-辛远征。'), CU, CT, GC, SC),
           CC(g('B', 'Price tariffs and trade on the Tigris.', '价格表与底格里斯河贸易。'), g('B', 'Wars with Mari, Babylon and Upper Mesopotamia.', '与马里、巴比伦及上美索不达米亚交战。'),
              g('B', 'The Laws of Eshnunna.', '《埃什努纳法典》。'), CT, g('B', 'Written laws with set prices and wages.', '定有物价与工钱之成文法。'), g('B', 'Laws on wives, slaves and debts.', '关于妻子、奴隶与债务之法律。'))]
MARI_R = CC(g('B', 'The Euphrates route between Babylonia and Syria.', '巴比伦尼亚与叙利亚间之幼发拉底河道。'), g('B', 'Yahdun-Lim marched to the Mediterranean.', '亚赫敦-利姆进军地中海。'), CU, CT, GC, SC)
ZIM_R = CC(g('B', 'Tin, textile and grain trade recorded in the archive.', '档案所载锡、纺织品与粮食贸易。'), g('B', 'Wars with Eshnunna; troops for Babylon.', '与埃什努纳交战；为巴比伦出兵。'),
           g('B', 'The palace of Zimri-Lim and its wall paintings.', '齐姆里-利姆王宫及其壁画。'), CT, g('B', 'An administration of some 20,000 tablets.', '约两万件泥板之行政体系。'), SC)
RT[OAS] = [CC(g('C', 'Ilu-shuma\'s freedom for the merchants.', '伊卢-舒马予商人之自由。'), le('C', 'no recorded wars.', '无战争记载。'), CU, CT, g('C', 'The ruler beside the city assembly.', '统治者与城市议会共治。'), SC),
           CC(g('A', 'The Kanesh trade in tin and textiles: merchant houses, credit and partnerships.', '卡内什之锡与纺织品贸易：商行、信贷与合伙。'), le('C', 'no recorded wars.', '无战争记载。'), CU,
              g('B', 'Commercial bookkeeping and letters across Anatolia.', '遍及安纳托利亚之商业簿记与书信。'), g('B', 'Assembly, eponyms and written city laws.', '议会、名年官与城市成文法。'), g('B', 'Private contracts and widespread literacy among merchants.', '私人契约，商人普遍识字。')),
           CC(g('B', 'The trade interrupted and then resumed.', '贸易中断而后复兴。'), le('C', 'no recorded wars.', '无战争记载。'), CU, CT, g('B', 'Assembly and eponyms kept.', '保持议会与名年官。'), g('B', 'Merchant families and private contracts.', '商人家族与私人契约。'))]
RT[UMK] = [CC(g('B', 'Khabur farmland and the Euphrates trade of Mari.', '哈布尔河农田与马里之幼发拉底河贸易。'), g('A', 'Took Assur, Mari, Arrapha and Nurrugum; armies of tens of thousands.', '取亚述城、马里、阿拉法与努鲁古姆；军队数以万计。'),
              CU, CT, g('B', 'Sons as viceroys directed by letter.', '以书信指挥为副王之二子。'), SC),
           CC(EC, g('C', 'Lost the west; fought Eshnunna and Elam.', '失西部；与埃什努纳及埃兰交战。'), CU, CT, g('C', 'A rump kingdom often dependent on neighbours.', '常依附邻国之残余王国。'), SC)]
RT[SEA] = [CC(EC, g('B', 'Ilum-ma-ili defeated Babylon\'s armies and took the south.', '伊卢姆-马-伊利败巴比伦之军，取南方。'), CU, CT, le('C', 'the capital is unknown.', '都城不明。'), SC),
           CC(EC, g('C', 'Held the south until the Kassites.', '守南方至加喜特人至。'), g('B', 'A Gilgamesh edition, omens and hymns.', '吉尔伽美什史诗版本、预兆文与赞美诗。'), CT, g('C', 'Archives of a working palace administration.', '运作正常之王宫行政档案。'), SC)]
RT[SHS] = [CC(ELC, g('A', 'Kindattu sacked Ur and led its king captive.', '金达图洗劫乌尔，掳其王。'), le('C', 'few Shimashki inscriptions.', '希马什基铭文甚少。'), CT, le('C', 'little known of the government.', '政府所知甚少。'), SC),
           CC(g('B', 'Tin and stone traded to Mesopotamia.', '向美索不达米亚输出锡与石材。'), g('B', 'A power feared by Isin and Larsa.', '为伊辛与拉尔萨所畏之强国。'), CU, CT,
              g('B', 'Shared rule of sukkalmah and sukkals.', '苏卡尔马赫与诸苏卡尔共治。'), SC),
           CC(g('B', 'Tin supplier to Mari and Babylon.', '马里与巴比伦之锡供应者。'), g('B', 'Took Eshnunna; then defeated by Hammurabi\'s coalition.', '取埃什努纳；继为汉谟拉比之联盟所败。'), CU, CT,
              g('B', 'Addressed as father by the kings of Mari and Babylon.', '马里与巴比伦诸王以父相称。'), SC),
           CC(ELC, le('C', 'no recorded wars.', '无战争记载。'), le('C', 'legal tablets from Susa.', '苏萨之法律泥板。'), CT, le('C', 'the order of rulers is uncertain.', '统治者次序不明。'), SC)]
RT[MEL] = [CC(ELC, le('C', 'no recorded wars.', '无战争记载。'), le('C', 'a few inscriptions and seals.', '少量铭文与印章。'), CT, le('C', 'rulers known from single records.', '统治者仅见于零星记载。'), SC),
           CC(ELC, le('C', 'no recorded wars.', '无战争记载。'), g('C', 'Marriages with the Kassite house.', '与加喜特王室联姻。'), CT, GC, SC),
           CC(g('B', 'Temple estates of Dur-Untash and Susa.', '杜尔-温塔什与苏萨之神庙庄园。'), g('C', 'Susa occupied by Kurigalzu II; raids on Babylonia.', '苏萨为库里加尔祖二世所占；侵掠巴比伦尼亚。'),
              g('B', 'The ziggurat of Chogha Zanbil and Elamite royal inscriptions.', '恰高·占比尔塔庙与埃兰语王室铭文。'), g('B', 'Glazed bricks and a planned temple city.', '釉砖与规划之神庙城。'), GC, SC),
           CC(g('B', 'Booty and tribute from Babylonia.', '自巴比伦尼亚所得战利品与贡赋。'), g('A', 'Conquered Babylonia and ended the Kassite dynasty.', '征服巴比伦尼亚，终结加喜特王朝。'),
              g('B', 'Temples of Shilhak-Inshushinak; Mesopotamian monuments brought to Susa.', '希尔哈克-因舒希纳克之神庙；美索不达米亚纪念物运至苏萨。'), g('B', 'Glazed and moulded brick reliefs.', '釉面与模制砖浮雕。'),
              g('B', 'Kings and princes ruling a wide realm.', '诸王与王子统治广大疆域。'), SC)]
RT[MARI] = [MARI_R] + ([ZIM_R] if A5 else [])
if not A5:
    RT[MARZ] = [ZIM_R]
if A6:
    RT[HANA] = [CC(EC, g('C', 'Yadikh-Abu fought Babylon and lost.', '亚迪赫-阿布与巴比伦交战而败。'), CU, CT, GC, SC)]
ASY_R = [CC(EC, le('C', 'no recorded wars.', '无战争记载。'), g('C', 'Puzur-Sin\'s sanctuary on the palace site.', '普祖尔-辛于宫址所建圣所。'), CT, g('D', 'Seven usurpers in a few years.', '数年间七位篡位者。'), SC),
         CC(EC, le('C', 'no recorded wars.', '无战争记载。'), le('C', 'almost no records.', '几无记载。'), CT, le('C', 'the king list only.', '仅见于王表。'), SC),
         CC(g('B', 'Prosperity: walls extended and a new city built.', '繁荣：扩建城墙，营建新城。'), g('C', 'Border treaties with Babylonia.', '与巴比伦尼亚立边界之约。'), CU, CT, GC, SC)] + (
        [CC(EC, g('C', 'A tributary of Mitanni.', '米坦尼之纳贡国。'), CU, CT, g('C', 'Own kings and treaties under Mitanni.', '米坦尼治下仍有其王与条约。'), SC)] if D1 == 'a' else [])
RSRC = {p: CR for p in GRADED}
RSRC.update({SHS: 'enwiki;' + WHE, MEL: 'enwiki;' + WHE})
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
for pid in GRADED:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
if ASY_NEW:
    for (sid, s, e), gr in zip([r for r in ph_rows(ASY) if r[1] < -1363], ASY_R):
        rate(sid, gr, CR + ';' + BRA)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in GRADED + ([ASY] if ASY_NEW else []):
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
