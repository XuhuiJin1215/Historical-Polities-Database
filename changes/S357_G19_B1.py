"""S357 — S3-G19-B1: Formative and Classic Mesoamerica. Mutal (P00151) and Kaan (P00196) re-phased and their ruler lists checked
against Martin & Grube; Teotihuacan and Monte Albán added under tier C; the nine remaining Classic Maya kingdoms of the I6 list (v1.33)
added (Uxwitza' of Caracol, Sa'aal of Naranjo, Dos Pilas, Pa' Chan of Yaxchilan, Yokib' of Piedras Negras, B'aakal of Palenque, Popo' of
Toniná, Oxwitik of Copán, Quiriguá); Coba and Chichen Itza added by F3; Ek' Balam and Uxmal, the other emblem-glyph kingdoms and the
Formative and Preclassic centres (San Lorenzo, La Venta, El Mirador, Kaminaljuyu) recorded.
Standards v1.66 (the I6 row "Classic Maya", v1.33: Martin & Grube's eleven kingdoms plus F3, each from its first attested ruler and only
while it passes V1–V3; tier C T-C1–T-C7; the S328 labels: every span note states its start and end status in both languages).
Every ruler row checked against the English Wikipedia ("Maya monarchs", which tabulates Martin & Grube 2008, and the site and ruler
articles) and an independent source (the epigraphic and archaeological publications listed in source MYX).
PROPOSED 2026-12-01 (S357). Report notes/sessions/2026-12-01-S357-G19-B1.md. Templates: changes/S346_G17_B1.py, S152_G04_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Mutal: 'a' span c. 90–869 kept (S56: the dynastic count from Yax Ehb Xook), four phases | 'b' start c. 292 (Stela 29, the first
     contemporary royal monument; −202 years).
  D2 Kaan: 'a' span c. 400–909 kept, four phases, capitals Dzibanche to 636 and Calakmul from 636 | 'b' start c. 322 (Chak Yak? Ixiim?,
     the first ruler named at Dzibanche; +78 years).
  D3 Teotihuacan (C005): 'a' added c. 100 BCE – c. 550 CE, tier C, to the burning of the centre | 'b' end c. 650 (Cowgill: the state
     collapsed by 600/650; +100 years).
  D4 Monte Albán (C004): 'a' added c. 500 BCE – c. 800 CE, tier C | 'b' start c. 300 BCE (the "first conquest state", Flannery & Marcus).
  D5 Caracol: 'a' Uxwitza' added from Te' K'ab Chaak (c. 331) to Stela 10 (c. 859) | 'b' start 484 (the first contemporary accession).
  D6 Naranjo: 'a' Sa'aal added c. 475 – c. 820 without a break: Lady Six Sky married into the house and her son succeeded (V1 passes) |
     'b' a gap 682–693 (her arrival from Dos Pilas read as an installation by Kaan's ally).
  D7 Dos Pilas: 'a' added from the break with Tikal (648) to the flight from Dos Pilas (761) | 'b' start 629 (a Tikal outpost from its
     founding).
  D8 Pa' Chan (Yaxchilan) 359–808, Yokib' (Piedras Negras) c. 460–808, B'aakal (Palenque) 431–799, Popo' (Toniná) c. 501–909, Oxwitik
     (Copán) 426–822 and Quiriguá 738–810: 'a' added as planned | 'b' Yokib' from K'an Ahk I (c. 297; +163).
  D9 Coba (C010): 'a' added c. 500 – c. 780 by F3 (the Yaxuna causeway and the seventh-century hegemony) | 'b' `filter`.
  D10 Chichen Itza (C010): 'a' added c. 869 – c. 1100 by F3 (hegemony over north and central Yucatán, c. 900–1050) | 'b' end c. 1200.
  D11 Ek' Balam and Uxmal (C010): 'a' `filter` (X1575) | 'b' Ek' Balam added c. 770–840 (+1).
  D12 San Lorenzo, La Venta, El Mirador, Kaminaljuyu (C002, C003): 'a' `non_polity` (X1576): central administration not shown (T-C4) |
     'b' San Lorenzo (c. 1400–900 BCE) and El Mirador (c. 300 BCE – 150 CE) added (+2).
  D13 The other Classic emblem-glyph kingdoms (C006): 'a' `filter` (X1577) | no b.
Run from the repo root:  python changes/S357_G19_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S357')
DATE = '2026-12-01'
W = 'enwiki'
MUT, KAA = 'P00151', 'P00196'
TAG = ('S3-G19-B1 (S357): ', 'S3-G19-B1（S357）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.central_america'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    MMW=('enwiki_maya_monarchs_g19b1', 'English Wikipedia, "Maya monarchs" (the tables of Calakmul, Dzibanche, Caracol, Naranjo, Dos Pilas, '
         'Yaxchilan, Piedras Negras, Palenque, Tikal, Toniná, Copán, Quiriguá, Cobá, Chichen Itzá and Uxmal, after S. Martin and N. Grube, '
         'Chronicle of the Maya Kings and Queens, 2nd ed., 2008), read as wikitext through the API in the built-in browser (S357)',
         'https://en.wikipedia.org/wiki/Maya_monarchs',
         'Reign tables with accession and death dates for each kingdom; the Caracol founder Te\' K\'ab Chaak (331/349), the Naranjo kings from '
         'Naatz Chan Ahk (c. 475) and Lady Six Sky\'s arrival (682), the Dos Pilas kings from 648, the Yaxchilan count from Yopaat Bahlam I '
         '(359), the Palenque kings from K\'uk\' Bahlam I (431), Toniná from Witz\' (c. 501/514) to Ruler 10 (c. 901), Copán from K\'inich Yax '
         'K\'uk\' Mo\' (426) to Ukit Took\' (822), Quiriguá to K\'ahk\' Jolow Chan Yopaat (c. 800–810), Cobá\'s two dynasties (c. 500–780), '
         'Chichen Itzá\'s Chok Wa\'j Aab\' and K\'ahk\' Upakal (869–890).'),
    MSW=('enwiki_maya_sites_g19b1', 'English Wikipedia, "Tikal", "Calakmul", "Kaan kingdom", "Dzibanche", "Caracol", "List of lords of '
         'Caracol", "Naranjo", "Dos Pilas", "Bʼalaj Chan Kʼawiil", "Yaxchilan", "Piedras Negras (Maya site)", "Kʼinich Yat Ahk II", "Palenque", '
         '"Kʼukʼ Bahlam I", "Toniná", "Copán", "Uaxaclajuun Ubʼaah Kʼawiil", "Quiriguá", "Kʼakʼ Tiliw Chan Yopaat", "Tikal–Calakmul wars", '
         '"Coba", "Chichen Itza", "Kʼakʼupakal", "Ekʼ Balam", "Uxmal" (built-in browser, S357)', 'https://en.wikipedia.org/wiki/Kaan_kingdom',
         'Kaan "established already in the 4th century at Dzibanche", capital moved to Calakmul in 636, extinct by the early 10th century; Tikal\'s '
         'dynasty from c. 90 to Stela 11 (869); Uxwitza\' the ancient name of Caracol; Sa\'aal the emblem of Naranjo; Dos Pilas broke from Tikal in '
         '648 and its king fled in 761; Pa\' Chan, Yo\'k\'ib\', B\'aakal (Lakamha), Po\' or Popo\' and Oxwitik the ancient names of Yaxchilan, Piedras '
         'Negras, Palenque, Toniná and Copán; Quiriguá\'s king took the title k\'uhul ajaw in 734 and captured Copán\'s king in 738; Coba\'s causeway '
         'of over 100 km to Yaxuna and its dominance of north-eastern Yucatán; Chichen Itza "a powerful regional capital controlling north and '
         'central Yucatán" between 900 and 1050; Ek\' Balam at its height 770–840 under Ukit Kan Le\'k Tok\'; Uxmal\'s Lord Chak (dedication of 901).'),
    TCW=('enwiki_formative_centres_g19b1', 'English Wikipedia, "Teotihuacan", "Monte Albán", "Zapotec civilization", "San Lorenzo Tenochtitlán", '
         '"La Venta", "El Mirador", "Kaminaljuyu" (built-in browser, S357)', 'https://en.wikipedia.org/wiki/Teotihuacan',
         'Teotihuacan "established around 100 BCE", monuments built to about 250 CE, 25,000–100,000 people over 21 km², "sacked and '
         'systematically burned around 550 CE"; "evidence of a king or other authoritarian ruler is strikingly absent" ("collective governance"); '
         'Monte Albán founded about 500 BCE, by 100 BCE – 200 CE "the capital of a large-scale expansionist polity that dominated much of the '
         'Oaxacan highlands", 500–750 and then largely abandoned; San Lorenzo "the first Olmec site that demonstrates state level complexity", the '
         'major centre 1400–900 BCE; La Venta pre-eminent for 500 years to the 4th century BCE; El Mirador linked by causeways to Nakbe and El '
         'Tintal, thriving 300 BCE – CE and abandoned by about 150 CE; Kaminaljuyu the greatest centre of the southern Maya area in the '
         'Miraflores period, with two royal tombs.'),
    MYX=('maya_independent_g19b1', 'Independent sources (search extracts, 2026-12-01): A. Tokovinine, F. Estrada-Belli and V. Fialko, "The '
         'team for a new age: Naranjo and Holmul under Kaanu\'l\'s sway", Ancient Mesoamerica (2022); S. Martin and D. Beliaev, "K\'ahk\' Ti\' '
         'Ch\'ich\': a new Snake king", PARI Journal 17(3) (2017); C. Helmke and S. Vepretskii, "Reading the regnal names of Rulers III and V of '
         'Caracol", PARI Journal 22(4) (2022); D. Stuart, The Rulers of Palenque (Mesoweb, 2005); the Penn Museum Expedition on Copán Altar Q; '
         'PBS NOVA, "Quiriguá"; Encyclopedia.com, "Quirigua"; Archaeology (AIA), "The calendar inscriptions" (Toniná 909); the Tonina study of '
         'K\'inich Muhk (HSE, PARI Journal); a UNAM thesis on the Dos Pilas documents of B\'ajlaj Chan K\'awiil (643–c. 697); Archaeology (2020), '
         '"Eroded glyphs revealed at Maya city" (Coba, 14 rulers c. 500–780); the Coba–Yaxuna Sacbe 1 study (Cambridge Core); "The Caracol Disk of '
         'Chichén Itzá" (Redalyc) and Penn Museum Expedition, "Lords of the northern Maya"', 'https://www.mesoweb.org/palenque/resources/rulers/PalenqueRulers-05.pdf',
         'Naatz Chan Ahk\'s Stela 45 (mid-5th century) and Stela 41 (475) at Naranjo; Kaan\'s early kings at Dzibanche; the Palenque dynasty '
         'founded "on March 10, 431"; Altar Q: K\'inich Yax K\'uk\' Mo\' took the scepter on 5–6 September 426, sixteen kings; Quiriguá under '
         'Copán from 724–725, Cauac Sky "defeated 18 Rabbit ... bringing Quiriguá independence ... until at least 810, the city\'s last recorded '
         'date"; Toniná\'s Witz\' "whose reign began around ad 501–514" and the last Long Count date (909); Coba\'s rulers from about 500 to 780 '
         'and "an ambitious seventh-century queen" who used the sacbe "to expand the political and cultural influence of their dynasty into the '
         'center of the peninsula"; K\'ahk\' Upakal\'s Chichén Itzá (the Caracol building dated by 890).'),
    TCX=('formative_independent_g19b1', 'Independent sources (search extracts, 2026-12-01): K. V. Flannery and J. Marcus, "The origin of war: '
         'new 14C dates from ancient Mexico", PNAS (2003) and the University of Michigan Oaxaca project page "Origins of the State"; the '
         'Metropolitan Museum essay "Monte Albán: sacred architecture"; G. L. Cowgill, Ancient Mesoamerica (2013); L. R. Manzanilla, as cited in '
         'Ancient Mesoamerica (the Great Fire c. 550–570); M. E. Smith et al., "Apartment compounds, households, and population in the ancient '
         'city of Teotihuacan" (Ancient Mesoamerica)', 'https://sites.lsa.umich.edu/oaxaca-archaeology/origins-of-the-state/',
         'Monte Albán "the Zapotec state capital between 300 B.C. and" the Classic, "the region\'s first conquest state" (300–100 BCE), the conquest '
         'slabs of Building J (about fifty) naming "places brought under Monte Albán\'s control"; Teotihuacan "the capital of a regional state '
         'until the AD 500s", "the fall of Teotihuacan began with the Great Fire event occurring around AD 550–570", which burned "the complexes '
         'of the ruling elite"; 100,000 people "the most reasonable estimate" for the Xolalpan–Metepec city; "600/650 ... the Teotihuacan state '
         'collapsed" (Cowgill).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
MS_ = X2(W, MMW, MSW, MYX)
TC_ = X2(W, TCW, TCX)

# ------------------------------------------------------------------ vocabulary (16 Wikidata requests)
d.add_term('ethnic_groups', source=TCW, id='eth.zapotec', en='Zapotec', zh='萨波特克', parent='', note_en='The Zapotec-speaking peoples of Oaxaca',
           note_zh='瓦哈卡讲萨波特克语诸民族', level='people')
d.request_wikidata('ethnic_groups', 'eth.zapotec', 'Zapotec peoples')
d.add_term('languages', source=TCW, id='lang.zapotec', en='Zapotec', zh='萨波特克语', parent='', note_en='The Zapotecan languages of Oaxaca (Oto-Manguean)',
           note_zh='瓦哈卡之萨波特克诸语（奥托-曼格语系）', level='language')
d.request_wikidata('languages', 'lang.zapotec', 'Zapotec languages')
for src, tid, en, zh, nen, nzh, men, mzh, cc, req in [
        (MSW, 'place.dzibanche', 'Dzibanche (Kaanu\'l)', '济班切（卡阿努尔）', 'The first seat of the Kaan kings', '卡安诸王之初都', 'Dzibanche', '济班切', 'MEX', 'Dzibanche'),
        (TCW, 'place.teotihuacan', 'Teotihuacan', '特奥蒂瓦坎', 'The Classic city of the Basin of Mexico', '墨西哥盆地之古典期城市', 'Teotihuacan', '特奥蒂瓦坎', 'MEX', 'Teotihuacan'),
        (TCW, 'place.monte_alban', 'Monte Albán', '阿尔班山', 'The Zapotec capital above the Valley of Oaxaca', '瓦哈卡谷地之上之萨波特克都城', 'Monte Albán', '阿尔班山', 'MEX', 'Monte Albán'),
        (MSW, 'place.caracol', 'Uxwitza\' (Caracol)', '乌斯维察（卡拉科尔）', 'Classic Maya city of the Vaca plateau', '瓦卡高原之古典期玛雅城市', 'Caracol', '卡拉科尔', 'BLZ', 'Caracol'),
        (MSW, 'place.naranjo', 'Naranjo', '纳兰霍', 'Classic Maya city of the Holmul-Mopan region', '霍尔穆尔—莫潘地区之古典期玛雅城市', 'Naranjo', '纳兰霍', 'GTM', 'Naranjo'),
        (MSW, 'place.dos_pilas', 'Dos Pilas', '多斯皮拉斯', 'Classic Maya city of the Petexbatun', '佩特克斯巴吞之古典期玛雅城市', 'Dos Pilas', '多斯皮拉斯', 'GTM', 'Dos Pilas'),
        (MSW, 'place.yaxchilan', 'Yaxchilan (Pa\' Chan)', '亚斯奇兰（帕昌）', 'Classic Maya city on the Usumacinta', '乌苏马辛塔河畔之古典期玛雅城市', 'Yaxchilan', '亚斯奇兰', 'MEX', 'Yaxchilan'),
        (MSW, 'place.piedras_negras', 'Piedras Negras (Yokib\')', '彼德拉斯内格拉斯（约基布）', 'Classic Maya city on the Usumacinta', '乌苏马辛塔河畔之古典期玛雅城市',
         'Piedras Negras', '彼德拉斯内格拉斯', 'GTM', 'Piedras Negras (Maya site)'),
        (MSW, 'place.palenque', 'Palenque (Lakamha)', '帕伦克（拉坎哈）', 'Classic Maya city of B\'aakal', '巴卡尔之古典期玛雅城市', 'Palenque', '帕伦克', 'MEX', 'Palenque'),
        (MSW, 'place.tonina', 'Toniná (Popo\')', '托尼纳（波波）', 'Classic Maya city of the Ocosingo valley', '奥科辛戈河谷之古典期玛雅城市', 'Toniná', '托尼纳', 'MEX', 'Toniná'),
        (MSW, 'place.copan', 'Copán (Oxwitik)', '科潘（奥斯维蒂克）', 'Classic Maya city of the Copán valley', '科潘河谷之古典期玛雅城市', 'Copán', '科潘', 'HND', 'Copán'),
        (MSW, 'place.quirigua', 'Quiriguá', '基里瓜', 'Classic Maya city on the lower Motagua', '莫塔瓜河下游之古典期玛雅城市', 'Quiriguá', '基里瓜', 'GTM', 'Quiriguá'),
        (MSW, 'place.coba', 'Coba', '科巴', 'Classic Maya city of north-eastern Yucatán', '尤卡坦东北部之古典期玛雅城市', 'Coba', '科巴', 'MEX', 'Coba'),
        (MSW, 'place.chichen_itza', 'Chichen Itza', '奇琴伊察', 'Terminal Classic and Early Postclassic city of northern Yucatán', '尤卡坦北部之终末古典期与早后古典期城市',
         'Chichen Itza', '奇琴伊察', 'MEX', 'Chichen Itza')]:
    d.add_term('places', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc)
    d.request_wikidata('places', tid, req)


def P(s, e, en, zh, nen, nzh, short=None, long=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if long:
        nen, nzh = f'Long phase: {long[0]} ({n} years). ' + nen, f'长阶段：{long[1]}（{n}年）。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def NEW(fields, spans, phases, src):
    return d.add_polity(fields=dict(region_id=REG, **fields), spans=spans, phases=phases, ratings={}, source=src)


def SPAN(s, e, sp, ep, cert, src, nen, nzh):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)


I6 = ('One of the eleven kingdoms of Martin & Grube\'s Chronicle of the Maya Kings and Queens (I6 row "Classic Maya", v1.33). ',
      '马丁与格鲁贝《玛雅王与女王编年史》十一王国之一（I6“古典玛雅”行，v1.33）。')
VAS = ('Tribute and attendance at an overlord\'s rites under the Tikal and Kaan hegemonies do not break the span while the kingdom kept its own '
       'succession, army and wars (V1–V3; the Rus model, S30). ', '在蒂卡尔与卡安霸权下纳贡、出席宗主之仪典，只要王国保有自身继承、军队与战争，即不中断其存续（V1—V3；罗斯模式，S30）。')

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in (MUT, KAA):
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    if any(m['scope_id'] == pid_ for m in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. Mutal and Kaan: spans and re-phasing (D1, D2)
SRC = {MUT: MS_, KAA: MS_}
d.set_polity(MUT, source=MS_, enwiki='Tikal', wikidata='Q181172')
d.set_span(MUT, 1, start=90, end=869, start_precision=CA, end_precision=CA, certainty=PB, source=MS_,
    note_en=TAG[0] + I6[0] + 'The kingdom of the Mutal emblem glyph, seated at Tikal. Traditional (nominal) start: c. 90 (Yax Ehb Xook, the founder '
    'in the later dynastic counts, which number the kings to the 33rd; the stored start, S56; D1 a). The first contemporary royal monument is '
    'Stela 29 (292; D1 b would start there). The Teotihuacan entrada of 378 killed Chak Tok Ich\'aak I and placed Yax Nuun Ahiin I, son of '
    '"Spearthrower Owl", on the throne: a new ruling line within the same kingdom, which went on to rule the Petén as the Early Classic '
    'hegemon (no overlord removed its kings afterwards). Defeated by Caracol and Kaan (562), conquered by Kaan in 657, recovered under Jasaw '
    'Chan K\'awiil I (682, victory over Calakmul 695). ' + VAS[0] + 'Ends c. 869: the last dated monument (Stela 11, Jasaw Chan K\'awiil II); the '
    'city was abandoned in the 10th century and the line held no state after it. Evidence tier A (I4 v1.24): first contemporary record 292 '
    '(Stela 29).',
    note_zh=TAG[1] + I6[1] + '以穆塔尔徽章字为号、都于蒂卡尔之王国。传统（名义）起始：约90年（后世王统世次中之开创者亚什·埃布·肖克，世次排至第三十三王；即所存起始，S56；D1 a）。'
    '最早之同时代王室纪念碑为29号石碑（292年；依D1 b则自此起算）。378年特奥蒂瓦坎“入侵”杀查克·托克·伊查克一世，立“掷矛器猫头鹰”之子亚克斯·努恩·阿因一世：'
    '同一王国内之新统治世系，其后成为早古典期佩滕之霸主（此后无宗主废立其王）。562年为卡拉科尔与卡安所败，657年为卡安所征服，哈萨乌·昌·卡维尔一世（682年；695年胜卡拉克穆尔）'
    '时复兴。' + VAS[1] + '约869年终：最后之纪年碑（11号石碑，哈萨乌·昌·卡维尔二世）；城市于10世纪废弃，此后其王系不复有国。证据等级A（I4 v1.24）：'
    '最早同时代记载为292年（29号石碑）。')
d.set_polity(KAA, source=MS_, enwiki='Kaan kingdom', wikidata='Q4212707')
d.set_span(KAA, 1, start=400, end=909, start_precision=CA, end_precision=CA, certainty=PB, source=MS_,
    note_en=TAG[0] + I6[0] + 'The kingdom of the Kaanu\'l (Snake) dynasty, "established already in the 4th century at Dzibanche" (enwiki "Kaan '
    'kingdom"), from 636 seated at Calakmul. The stored start is c. 400 (Taaj Yohl Bahlam and Yuknoom Ch\'een I, the first kings of the '
    'contemporary record; S56; D2 a). Nominal start: c. 322 (Chak Yak? Ixiim?, named on a miniature stela at Dzibanche as the first ruler, and the '
    'longer king lists of the codex-style dynastic vases; D2 b would start there). Hegemon of the lowlands from Tuun K\'ab\' Hix (c. 520) and '
    'the defeat of Tikal (562) to Yuknoom Ch\'een II (636–686); its power broke after Tikal\'s victories of 695 and 736. Ends c. 909: the last '
    'dated monuments of the dynasty (Aj Took\', Calakmul Stela 61); the line held no state after it. Evidence tier A (I4 v1.24): first '
    'contemporary record in the 5th century (Dzibanche, the Temple of the Captives).',
    note_zh=TAG[1] + I6[1] + '卡阿努尔（蛇）王朝之王国，“早在4世纪已建于济班切”（英文维基“Kaan kingdom”），636年起都于卡拉克穆尔。所存起始为约400年（同时代记载中最早之'
    '塔赫·约尔·巴兰与尤克努姆·琴一世；S56；D2 a）。名义起始：约322年（济班切小石碑所载首位统治者查克·亚克·伊希姆，及抄本风格王统陶瓶上之较长王表；依D2 b则自此起算）。'
    '自图恩·卡布·希克斯（约520年）与击败蒂卡尔（562年）至尤克努姆·琴二世（636—686年）为低地霸主；695年与736年蒂卡尔获胜后其势衰。约909年终：该王朝最后之纪年碑'
    '（阿赫·托克，卡拉克穆尔61号石碑）；此后其王系不复有国。证据等级A（I4 v1.24）：最早同时代记载在5世纪（济班切俘虏神庙）。')
d.rephase(MUT, [
    P(90, 378, 'The early dynasty', '早期王朝', 'From Yax Ehb Xook of the dynastic count (c. 90): the North Acropolis kings and the first dated '
      'monuments (Stela 29, 292), until the Teotihuacan entrada (378).', '自王统世次中之亚什·埃布·肖克（约90年）起：北卫城诸王与最早之纪年碑（29号石碑，292年），至特奥蒂瓦坎“入侵”（378年）止。'),
    P(378, 562, 'The Early Classic hegemony', '早古典期霸权', 'From the entrada (378): Yax Nuun Ahiin I and Sihyaj Chan K\'awiil II, Tikal\'s hegemony '
      'over the Petén and its links to Copán, until the defeat by Caracol and Kaan (562).', '自“入侵”（378年）起：亚克斯·努恩·阿因一世与西亚哈伊·昌·卡维尔二世，蒂卡尔称霸佩滕并联结科潘，至为卡拉科尔与卡安所败（562年）止。'),
    P(562, 682, 'The hiatus and the wars with Kaan', '中断期与对卡安之战', 'From the defeat of 562: the monumental hiatus, the secession of Dos '
      'Pilas (648) and Kaan\'s conquest (657), until Jasaw Chan K\'awiil I\'s accession (682).', '自562年之败起：纪念碑中断期，多斯皮拉斯分离（648年）与卡安之征服（657年），至哈萨乌·昌·卡维尔一世即位（682年）止。'),
    P(682, 869, 'The Late Classic revival', '晚古典期复兴', 'From Jasaw Chan K\'awiil I (682): the victory over Calakmul (695), the great temples, '
      'Yik\'in Chan K\'awiil\'s conquests and the decline, until the last monument (869).', '自哈萨乌·昌·卡维尔一世（682年）起：胜卡拉克穆尔（695年），诸大神庙，伊金·昌·卡维尔之征服与衰落，至最后之纪念碑（869年）止。')],
    source=MS_, reason='four phases (A.3): the early dynasty, the Early Classic hegemony, the hiatus, the Late Classic revival')
d.rephase(KAA, [
    P(400, 520, 'Dzibanche: the early Snake kings', '济班切：早期蛇王', 'From the first kings of the contemporary record (c. 400): Yuknoom Ch\'een I\'s '
      'captives and the consolidation of the Dzibanche region, until Tuun K\'ab\' Hix (c. 520).', '自同时代记载中最早之诸王（约400年）起：尤克努姆·琴一世之俘虏与济班切地区之整合，至图恩·卡布·希克斯（约520年）止。'),
    P(520, 636, 'The Dzibanche hegemony', '济班切霸权', 'From Tuun K\'ab\' Hix (c. 520): the alliances with Caracol, Naranjo and La Corona, the defeat '
      'of Tikal (562) and the sacks of Palenque (599, 611), until the move to Calakmul (636).', '自图恩·卡布·希克斯（约520年）起：与卡拉科尔、纳兰霍、拉科罗纳结盟，击败蒂卡尔（562年），两掠帕伦克（599、611年），至迁都卡拉克穆尔（636年）止。'),
    P(636, 736, 'The Calakmul hegemony', '卡拉克穆尔霸权', 'From Yuknoom Ch\'een II\'s accession at Calakmul (636): the conquest of Tikal (657), '
      'the network of vassal kings, the defeat of 695, until Tikal\'s victory of 736.', '自尤克努姆·琴二世于卡拉克穆尔即位（636年）起：征服蒂卡尔（657年），附庸诸王之网，695年之败，至736年蒂卡尔之胜止。'),
    P(736, 909, 'The late kingdom', '晚期王国', 'From the defeat of 736: Wamaw K\'awiil and the later Calakmul kings, the Terminal Classic decline, until '
      'the last monument (c. 909).', '自736年之败起：瓦茂·卡维尔与后期卡拉克穆尔诸王，终末古典期之衰落，至最后之纪念碑（约909年）止。')],
    source=MS_, reason='four phases (A.3): Dzibanche, the Dzibanche hegemony, the Calakmul hegemony, the late kingdom')

# ------------------------------------------------------------------ 3. new polities
TC = ('Evidence tier C (I4 v1.24): no readable contemporary record; ', '证据等级C（I4 v1.24）：无可释读的同时代记载；')
TEO = NEW(dict(evidence_tier='C', name_en='Teotihuacan', name_zh='特奥蒂瓦坎', founder_en='', founder_zh='', present_day_codes='MEX',
               enwiki='Teotihuacan', wikidata='Q172613'),
    [SPAN(-100, 550, CA, CA, DP, TC_,
        'The city-state of the Basin of Mexico, the largest city of the Classic Americas (S356 C005; named in T-C2; D3 a). The stored start is the '
        'city\'s rise from scattered villages (c. 100 BCE, the Patlachique and Tzacualli phases); no earlier start is claimed. ' + TC[0] +
        'hierarchy: a city of 25,000–100,000 people over 21 km² holding 80–90 per cent of the valley\'s population, with secondary towns and '
        'villages in the Basin; monuments: the Pyramids of the Sun and the Moon, the Feathered Serpent temple and the Street of the Dead; '
        'administration: the planned grid of some 2,000 apartment compounds, the Street of the Dead complex and the tributary relations whose '
        'disruption hastened the fall (enwiki; Cowgill: "the capital of a regional state"). Its signs are not a readable script (T-C7), and "evidence '
        'of a king ... is strikingly absent": the government is read as collective. The intervention at Tikal (378) and Copán (426) was led by '
        'figures tied to the city. Ends c. 550, when the elite complexes of the Street of the Dead were burned (the Great Fire, c. 550–570) and the '
        'state broke up (D3 b: c. 650, Cowgill\'s collapse by 600/650). The city lived on as a reduced town; no state continued. No rulers are '
        'known by name, so none are entered (T-C5).',
        '墨西哥盆地之城邦，古典期美洲最大之城市（S356 C005；T-C2列名；D3 a）。所存起始为该城自散居村落兴起（约前100年，帕特拉奇克与察夸利期）；不另立更早之起始。' + TC[1] +
        '聚落层级：二十一平方公里、二万五千至十万人之城市，容谷地人口百分之八十至九十，盆地中有次级城镇与村落；纪念性建筑：太阳与月亮金字塔、羽蛇神庙与亡灵大道；'
        '中央管理：约二千座公寓院落之规划网格、亡灵大道建筑群，及其中断促成衰亡之纳贡关系（英文维基；考吉尔：“区域性国家之都”）。其符号非可释读之文字（T-C7），'
        '“国王……之证据显著缺失”：其政体被视为集体统治。对蒂卡尔（378年）与科潘（426年）之干预由与该城相关之人物主导。约550年亡灵大道之精英建筑群被焚（大火，约550—570年）、'
        '国家瓦解而止（D3 b：约650年，考吉尔谓600/650年崩溃）。城市以缩小之镇延续；国家未延续。统治者姓名不详，故不录（T-C5）。')],
    [P(-100, 550, 'The city-state of Teotihuacan', '特奥蒂瓦坎城邦', 'One phase (T-C5): from the growth of the city (c. 100 BCE) through the Patlachique, '
       'Tzacualli and Miccaotli phases, the pyramids and the apartment-compound city of the Tlamimilolpa and Xolalpan phases and the reach to the Maya '
       'lowlands (378), until the burning of the centre (c. 550).', '单一阶段（T-C5）：自城市之兴起（约前100年）起，历帕特拉奇克、察夸利与米考特利期，诸金字塔与特拉米米洛尔帕、索拉尔潘期之公寓院落之城，'
       '远及玛雅低地（378年），至中心被焚（约550年）止。')], TC_)

MAB = NEW(dict(evidence_tier='C', name_en='Monte Albán', name_zh='阿尔班山', founder_en='', founder_zh='', present_day_codes='MEX',
               enwiki='Monte Albán', wikidata='Q464899'),
    [SPAN(-500, 800, CA, CA, DP, TC_,
        'The Zapotec capital on the hills above the Valley of Oaxaca (S356 C004; named in T-C2; D4 a). The stored start is the founding of the city '
        'in the unsettled centre of the valley (c. 500 BCE, the "Monte Albán synoikism" of the San José Mogote elite); no earlier start is claimed '
        '(D4 b: c. 300 BCE, when Flannery and Marcus date "the region\'s first conquest state"). ' + TC[0] + 'hierarchy: a capital of 5,000 people by '
        'c. 300 BCE and some 25,000 at its height over a three-tier settlement system of the valley; monuments: the Main Plaza of some 16 ha, the '
        'Danzantes of Building L and the palaces and tombs of Period III; administration: the about fifty "conquest slabs" of Building J naming places '
        '"brought under Monte Albán\'s control" (100 BCE – 200 CE), and the palaces and administrative buildings of the plaza (Flannery and Marcus). '
        'Zapotec writing is not deciphered (T-C7). Ends c. 800, when the city was largely abandoned (Monte Albán IIIB–IV) and the valley split '
        'among the later Zapotec señoríos (Zaachila, tested in B2). The state did not live on. No rulers are known by name (the Danzantes and lords '
        'of the slabs are unread), so none are entered (T-C5).',
        '瓦哈卡谷地之上山丘之萨波特克都城（S356 C004；T-C2列名；D4 a）。所存起始为于谷地中部无人之地建城（约前500年，圣何塞莫戈特精英之“阿尔班山合并建城”）；不另立更早之起始'
        '（D4 b：约前300年，弗兰纳里与马库斯所定“本地区第一个征服国家”之年）。' + TC[1] + '聚落层级：约前300年都城已有五千人，极盛时约二万五千人，统辖谷地三级聚落体系；'
        '纪念性建筑：约十六公顷之中央广场、L号建筑之“舞者”浮雕与第三期之宫殿与墓葬；中央管理：J号建筑约五十块“征服石板”，载“归阿尔班山控制”之地名（前100—200年），'
        '及广场之宫殿与行政建筑（弗兰纳里与马库斯）。萨波特克文字尚未释读（T-C7）。约800年城市大体废弃（阿尔班山第三期B—第四期）、谷地分属后期诸萨波特克领主国（萨奇拉，B2检验）而止。'
        '国家未延续。统治者姓名不详（“舞者”与石板所载领主均未释读），故不录（T-C5）。')],
    [P(-500, -100, 'The founding of the city (Monte Albán I)', '建城（阿尔班山第一期）', 'From the founding (c. 500 BCE): the Danzantes, the growth to a city '
       'of 5,000 and the struggle with San Martín Tilcajete, until Period II (c. 100 BCE).', '自建城（约前500年）起：“舞者”浮雕，增至五千人之城，与圣马丁蒂尔卡赫特之争，至第二期（约前100年）止。'),
     P(-100, 800, 'The Zapotec state (Monte Albán II–III)', '萨波特克国家（阿尔班山第二至第三期）', 'From Period II (c. 100 BCE): the conquest of Cuicatlán '
       'and the highlands named on Building J, the plaza palaces of Period III, the ties to Teotihuacan and the Classic city at its largest, until its '
       'abandonment (c. 800).', '自第二期（约前100年）起：征服奎卡特兰及J号建筑所载高地诸地，第三期广场诸宫殿，与特奥蒂瓦坎之往来，古典期城市之极盛，至其废弃（约800年）止。')], TC_)

TA = lambda yr, what_en, what_zh: (f'Evidence tier A (I4 v1.24): first contemporary record {yr} ({what_en}).', f'证据等级A（I4 v1.24）：最早同时代记载为{yr}年（{what_zh}）。')
def MAYA(name_en, name_zh, codes, wiki, qid, s, e, sp, ep, cert, nen, nzh, phases, founder=('', '')):
    return NEW(dict(evidence_tier='A', name_en=name_en, name_zh=name_zh, founder_en=founder[0], founder_zh=founder[1], present_day_codes=codes,
                    enwiki=wiki, wikidata=qid), [SPAN(s, e, sp, ep, cert, MS_, I6[0] + nen, I6[1] + nzh)], phases, MS_)

t = TA(484, 'Altar 4 of Yajaw Te\' K\'inich I, 495', '亚哈乌·特·基尼奇一世之4号祭坛，495年')
CAR = MAYA('Uxwitza\'', '乌斯维察', 'BLZ', 'Caracol', 'Q1035336', 331, 859, CA, CA, PB,
    'The kingdom seated at Caracol, whose ancient name was Uxwitza\'. Traditional (nominal) start: c. 331 (Te\' K\'ab Chaak, "founder of the dynasty, or at '
    'least the first recorded ruler", known from two backdated Late Classic texts; the stored start; D5 a). No earlier start is claimed (D5 b: '
    '484, the first contemporary accession). The accessions of 553 under the auspices of Tikal\'s king and of K\'an II under Kaan\'s are '
    'investiture (V1 passes). Victor over Tikal (562) and Naranjo (626–631) as Kaan\'s ally; defeated by Naranjo (680), followed by a hiatus to '
    '798 and a revival under K\'inich Joy K\'awiil. ' + VAS[0] + 'Ends c. 859: Stela 10, the last monument of the dynasty; the city was abandoned '
    'about 900 and the line held no state after it. ' + t[0],
    '都于卡拉科尔之王国，其古名乌斯维察。传统（名义）起始：约331年（特·卡布·查克，“王朝之开创者，或至少为最早有记载之统治者”，见于两件晚古典期追记文献；即所存起始；D5 a）。'
    '不另立更早之起始（D5 b：484年，最早之同时代即位）。553年在蒂卡尔王主持下即位、坎二世在卡安主持下即位，皆为册封（V1通过）。作为卡安之盟友胜蒂卡尔（562年）与纳兰霍'
    '（626—631年）；680年为纳兰霍所败，此后至798年中断，基尼奇·霍伊·卡维尔时复兴。' + VAS[1] + '约859年终：10号石碑，该王朝最后之纪念碑；城市约900年废弃，此后其王系不复有国。' + t[1],
    [P(331, 553, 'The early dynasty', '早期王朝', 'From Te\' K\'ab Chaak (c. 331): the first stelae (400), Yajaw Te\' K\'inich I and K\'an I, until '
       'Yajaw Te\' K\'inich II\'s accession (553).', '自特·卡布·查克（约331年）起：最早之石碑（400年），亚哈乌·特·基尼奇一世与坎一世，至亚哈乌·特·基尼奇二世即位（553年）止。'),
     P(553, 680, 'The wars with Tikal and Naranjo', '对蒂卡尔与纳兰霍之战', 'From Yajaw Te\' K\'inich II (553): the war of 562 against Tikal, K\'an II\'s '
       'conquest of Naranjo (626–631) and the great causeways, until the defeat by Naranjo (680).', '自亚哈乌·特·基尼奇二世（553年）起：562年对蒂卡尔之战，坎二世征服纳兰霍（626—631年）与诸大堤道，至为纳兰霍所败（680年）止。'),
     P(680, 859, 'The hiatus and the revival', '中断与复兴', 'From the defeat of 680: the epigraphic hiatus, K\'inich Joy K\'awiil\'s revival (799) and '
       'the last kings, until Stela 10 (c. 859).', '自680年之败起：铭文中断期，基尼奇·霍伊·卡维尔之复兴（799年）与末代诸王，至10号石碑（约859年）止。')],
    founder=('Te\' K\'ab Chaak', '特·卡布·查克'))

t = TA(475, 'Stela 41 of Naatz Chan Ahk', '纳茨·昌·阿克之41号石碑')
NAR = MAYA('Sa\'aal', '萨阿尔', 'GTM', 'Naranjo', 'Q2662467', 475, 820, CA, CA, PB,
    'The kingdom of the Sa\'aal emblem glyph, seated at Naranjo. The stored start is Naatz Chan Ahk (c. 475; Stela 45 of the mid-5th century and '
    'Stela 41 of 475, Tokovinine et al. 2022). Nominal start: c. 258 BCE (Ichpuy Ajaw of the dynastic count, which made K\'ahk\' Xiiw Chan Chaahk '
    'the 37th king). Conquered by Caracol for Kaan (631); the house went on under K\'ahk\' Xiiw Chan Chaahk, who won the war of 680. Lady Six Sky '
    'of Dos Pilas arrived in 682, married into the house and governed for her son K\'ak\' Tiliw Chan Chaak, enthroned in 693 at the age of five: '
    'a marriage alliance of Kaan\'s allies, not an overlord\'s installation of an outsider (V1 passes; D6 a; D6 b would leave a gap 682–693). '
    + VAS[0] + 'Ends c. 820: Waxaklajuun Ubaah K\'awiil, the last king named (c. 814, Ucanal Stela 32); the city declined in the 9th century '
    'and the line held no state after it. ' + t[0],
    '以萨阿尔徽章字为号、都于纳兰霍之王国。所存起始为纳茨·昌·阿克（约475年；5世纪中叶之45号石碑与475年之41号石碑，托科维宁等2022年）。名义起始：约前258年（王统世次中之'
    '伊奇普伊·阿哈乌；该世次以卡克·希乌·昌·查克为第三十七王）。631年卡拉科尔代卡安征服之；王室在卡克·希乌·昌·查克治下延续，并于680年之战获胜。多斯皮拉斯之“六天女士”于682年到来，'
    '嫁入王室，为其子卡克·蒂利乌·昌·查克（693年五岁即位）摄政：为卡安盟友间之婚姻联盟，而非宗主扶立外人（V1通过；D6 a；依D6 b则682—693年中断）。' + VAS[1] +
    '约820年终：最后具名之王瓦沙克拉洪·乌巴·卡维尔（约814年，乌卡纳尔32号石碑）；城市于9世纪衰落，此后其王系不复有国。' + t[1],
    [P(475, 626, 'The early kingdom', '早期王国', 'From Naatz Chan Ahk (c. 475): Aj Wosal Chan K\'inich\'s long reign (546–615) under Kaan\'s '
       'patronage, until the war with Caracol (626).', '自纳茨·昌·阿克（约475年）起：阿赫·沃萨尔·昌·基尼奇在卡安庇护下之长期在位（546—615年），至与卡拉科尔开战（626年）止。',
       long=('the 6th-century kings are known mainly from Aj Wosal\'s long reign, with no datable turning point before the war of 626', '6世纪诸王主要见于阿赫·沃萨尔之长期在位，626年战争前无可据以分期之转折')),
     P(626, 693, 'Defeat and re-foundation', '战败与重建', 'From the war with Caracol and Kaan (626–631): the conquest, K\'ahk\' Xiiw Chan Chaahk and the war of 680, '
       'Lady Six Sky\'s arrival (682), until her son\'s accession (693).', '自对卡拉科尔与卡安之战（626—631年）起：被征服，卡克·希乌·昌·查克与680年之战，“六天女士”之到来（682年），至其子即位（693年）止。'),
     P(693, 820, 'The kingdom of K\'ak\' Tiliw Chan Chaak and his successors', '卡克·蒂利乌·昌·查克及其后继者之王国', 'From K\'ak\' Tiliw Chan Chaak\'s '
       'accession (693): his conquests in the Holmul-Mopan region, the defeat by Tikal (744), Itzam K\'awiil\'s revival, until the last king (c. 820).',
       '自卡克·蒂利乌·昌·查克即位（693年）起：其在霍尔穆尔—莫潘地区之征服，为蒂卡尔所败（744年），伊察姆·卡维尔之复兴，至末王（约820年）止。')])

t = TA(649, 'Hieroglyphic Stairway 2 of B\'alaj Chan K\'awiil', '巴拉赫·昌·卡维尔之2号象形文字阶梯')
DPI = MAYA('Dos Pilas', '多斯皮拉斯', 'GTM', 'Dos Pilas', 'Q909286', 648, 761, XA, XA, PB,
    'The Petexbatun kingdom of B\'alaj Chan K\'awiil, a son of the Tikal king K\'inich Muwaan Jol II, which used the Mutal emblem glyph. Tikal '
    'placed him at Dos Pilas as a boy (629); in 648, after Calakmul\'s attack, he "defected from Tikal ... to found Dos Pilas as a rival kingdom '
    'under the overlordship of Calakmul" (enwiki). The stored start is the break with Tikal (648; D7 a): before it he ruled an outpost of Tikal '
    '(V1; D7 b would start at 629). Dos Pilas conquered Itzan, Arroyo de Piedra and Tamarindito and with Aguateca became the twin capital of the '
    'Petexbatun. ' + VAS[0] + 'Ends 761, when K\'awiil Chan K\'inich "was forced to flee Dos Pilas" (the stored end). Nominal end: c. 810 (Tahn Te\' '
    'K\'inich, king at Aguateca from c. 770, and the sack of Aguateca about 810). ' + t[0],
    '蒂卡尔王基尼奇·穆万·霍尔二世之子巴拉赫·昌·卡维尔之佩特克斯巴吞王国，沿用穆塔尔徽章字。蒂卡尔于其幼时（629年）立之于多斯皮拉斯；648年卡拉克穆尔进攻后，他“背叛蒂卡尔……'
    '在卡拉克穆尔宗主权下建立多斯皮拉斯为敌对王国”（英文维基）。所存起始即与蒂卡尔决裂之年（648年；D7 a）：此前其所治为蒂卡尔之前哨（V1；依D7 b则自629年起算）。'
    '多斯皮拉斯征服伊特桑、阿罗约德彼德拉与塔马林迪托，并与阿瓜特卡为佩特克斯巴吞之双都。' + VAS[1] + '761年终，基尼奇·昌·基尼奇“被迫逃离多斯皮拉斯”（即所存终止）。'
    '名义终止：约810年（约770年起于阿瓜特卡为王之坦·特·基尼奇，及约810年阿瓜特卡被劫）。' + t[1],
    [P(648, 698, 'B\'alaj Chan K\'awiil\'s kingdom', '巴拉赫·昌·卡维尔之王国', 'From the break with Tikal (648): the wars with Tikal, the exile of 672 '
       'and the victory of 679, until Itzamnaaj K\'awiil\'s accession (698).', '自与蒂卡尔决裂（648年）起：对蒂卡尔之战，672年之流亡与679年之胜，至伊察姆纳赫·卡维尔即位（698年）止。'),
     P(698, 761, 'The Petexbatun hegemony', '佩特克斯巴吞霸权', 'From Itzamnaaj K\'awiil (698): the conquests on the Pasión, the twin capital at '
       'Aguateca, until K\'awiil Chan K\'inich\'s flight (761).', '自伊察姆纳赫·卡维尔（698年）起：帕西翁河上之征服，阿瓜特卡之双都，至基尼奇·昌·基尼奇出逃（761年）止。')],
    founder=('B\'alaj Chan K\'awiil', '巴拉赫·昌·卡维尔'))

t = TA(454, 'the monuments of Jatz\'o\' Jo\'l, the earliest dated texts of the kingdom', '哈措·霍尔之纪念碑，王国最早之纪年文字')
YAX = MAYA('Pa\' Chan', '帕昌', 'MEX', 'Yaxchilan', 'Q662263', 359, 808, XA, CA, PB,
    'The kingdom of Pa\' Chan, seated at Yaxchilan on the Usumacinta. Traditional (nominal) start: 359 (Yopaat Bahlam I, founder of the lineage, 23 July '
    '359, from the dynastic count of later texts, in which Bird Jaguar III is fifteenth in line; the stored start). No earlier start is claimed. Rival of '
    'Piedras Negras for the Usumacinta; Shield Jaguar III (681–742) and Bird Jaguar IV (752–768) were its greatest kings. ' + VAS[0] + 'Ends '
    'c. 808: K\'inich Tatb\'u Jol IV, "last known ruler of the city", captured the king of Piedras Negras in 808 (Lintel 10); no later king '
    'is known and the line held no state after it. ' + t[0],
    '都于乌苏马辛塔河畔亚斯奇兰之帕昌王国。传统（名义）起始：359年（世系之开创者约帕特·巴兰一世，359年7月23日，据后世文献之王统世次，其中鸟美洲豹三世为第十五代；即所存起始）。不另立更早之起始。'
    '与彼德拉斯内格拉斯争夺乌苏马辛塔；盾美洲豹三世（681—742年）与鸟美洲豹四世（752—768年）为其最盛之王。' + VAS[1] + '约808年终：“该城最后已知之统治者”基尼奇·塔特布·霍尔四世于808年'
    '俘获彼德拉斯内格拉斯之王（10号门楣）；此后无王可考，其王系不复有国。' + t[1],
    [P(359, 681, 'The early dynasty', '早期王朝', 'From Yopaat Bahlam I (359): the wars with Piedras Negras, Bonampak and Tikal and the kings of the '
       'Early Classic, until Shield Jaguar III\'s accession (681).', '自约帕特·巴兰一世（359年）起：与彼德拉斯内格拉斯、博南帕克及蒂卡尔之战与早古典期诸王，至盾美洲豹三世即位（681年）止。'),
     P(681, 768, 'Shield Jaguar III and Bird Jaguar IV', '盾美洲豹三世与鸟美洲豹四世', 'From Shield Jaguar III\'s accession (681): the great lintels '
       'and temples, the interregnum (742–752) and Bird Jaguar IV, until Shield Jaguar IV\'s accession (769).', '自盾美洲豹三世即位（681年）起：诸大门楣与神庙，空位期（742—752年）与鸟美洲豹四世，至盾美洲豹四世即位（769年）止。'),
     P(769, 808, 'The late kingdom', '晚期王国', 'From Shield Jaguar IV (769): the last wars on the Usumacinta, until the capture of the king of Piedras '
       'Negras (808).', '自盾美洲豹四世（769年）起：乌苏马辛塔河上最后之战，至俘获彼德拉斯内格拉斯之王（808年）止。')],
    founder=('Yopaat Bahlam I', '约帕特·巴兰一世'))

t = TA(514, 'Ruler C\'s accession on Lintel 12', 'C号统治者即位，载于12号门楣')
PNG = MAYA('Yokib\'', '约基布', 'GTM', 'Piedras Negras (Maya site)', 'Q2031261', 460, 808, CA, XA, PB,
    'The kingdom of Yokib\', seated at Piedras Negras on the Usumacinta. The stored start is K\'an Ahk II (c. 460–478), the first king who can be '
    'placed in the contemporary record (D8 a). Nominal start: c. 297 (K\'an Ahk I, from the Long Count 8.13.0.0.0 in a later text; D8 b would '
    'start there). Rival of Yaxchilan and Palenque; Ruler 1 to Ruler 7 left the long series of accession stelae from which Proskouriakoff read '
    'Maya dynastic history. A second patriline from Itzam K\'an Ahk II (729). ' + VAS[0] + 'Ends 808, when Yaxchilan captured K\'inich Yat Ahk II '
    '(Yaxchilan Lintel 10); the city "might have been abandoned within several years" and the line held no state after it. ' + t[0],
    '都于乌苏马辛塔河畔彼德拉斯内格拉斯之约基布王国。所存起始为同时代记载中最早可定之王坎·阿克二世（约460—478年；D8 a）。名义起始：约297年（坎·阿克一世，据后世文献之长纪历'
    '8.13.0.0.0；依D8 b则自此起算）。与亚斯奇兰、帕伦克为敌；一号至七号统治者所立之长串即位石碑，乃普罗斯库里亚科夫释读玛雅王统史之依据。729年起伊察姆·坎·阿克二世开第二父系。'
    + VAS[1] + '808年终，亚斯奇兰俘获基尼奇·亚特·阿克二世（亚斯奇兰10号门楣）；城市“或于数年内废弃”，此后其王系不复有国。' + t[1],
    [P(460, 603, 'The early kingdom', '早期王国', 'From K\'an Ahk II (c. 460): Turtle Tooth and Ruler C, the captives taken from Yaxchilan, until Ruler 1\'s '
       'accession (603).', '自坎·阿克二世（约460年）起：龟牙与C号统治者，俘获亚斯奇兰之人，至一号统治者即位（603年）止。'),
     P(603, 729, 'Rulers 1 to 3', '一号至三号统治者', 'From K\'inich Yo\'nal Ahk I (603): the victory over Palenque (628) and the long reigns of Rulers 2 '
       'and 3, until the second patriline (729).', '自基尼奇·约纳尔·阿克一世（603年）起：胜帕伦克（628年）与二号、三号统治者之长期在位，至第二父系（729年）止。'),
     P(729, 808, 'The second dynasty', '第二王朝', 'From Itzam K\'an Ahk II (729): the throne and acropolis of Rulers 4 to 7, the destruction of Pomona, '
       'until the capture of the last king (808).', '自伊察姆·坎·阿克二世（729年）起：四号至七号统治者之王座与卫城，毁波莫纳，至末王被俘（808年）止。')])

t = TA(431, 'the founding of the dynasty in the Temple of the Inscriptions text', '铭文神庙文字所载王朝之建立')
PAL = MAYA('B\'aakal', '巴卡尔', 'MEX', 'Palenque', 'Q181427', 431, 799, XA, CA, PB,
    'The kingdom of B\'aakal, seated at Lakamha (Palenque). Counted from K\'uk\' Bahlam I, who "founded the Palenque dynasty on March 10, 431" '
    '(Stuart, Mesoweb; the stored start). Nominal start: c. 2325 BCE (the mythological kings of the dynastic texts, to "Casper" c. 252 BCE). '
    'Sacked twice by Kaan (599, 611); Pakal the Great (615–683) and his sons built the palace and the Cross Group; K\'an Joy Chitam II was '
    'captured by Toniná (711) and the kingdom recovered. ' + VAS[0] + 'Ends c. 799: Janaab Pakal III, the last king named (13 November 799); the '
    'city was abandoned in the 9th century and the line held no state after it. ' + t[0],
    '都于拉坎哈（帕伦克）之巴卡尔王国。自坎·巴兰一世起算，其“于431年3月10日建立帕伦克王朝”（斯图尔特，Mesoweb；即所存起始）。名义起始：约前2325年（王统文献中之神话诸王，'
    '至约前252年之“卡斯珀”）。两度为卡安所掠（599、611年）；帕卡尔大王（615—683年）及其子建宫殿与十字建筑群；坎·霍伊·奇坦二世为托尼纳所俘（711年），王国复振。' + VAS[1] +
    '约799年终：最后具名之王贾纳布·帕卡尔三世（799年11月13日）；城市于9世纪废弃，此后其王系不复有国。' + t[1],
    [P(431, 615, 'The early dynasty and the Kaan wars', '早期王朝与对卡安之战', 'From K\'uk\' Bahlam I (431): the early kings, Lady Yohl Ik\'nal and the sacks '
       'by Kaan (599, 611), until Pakal\'s accession (615).', '自坎·巴兰一世（431年）起：早期诸王，约尔·伊克纳尔女王与卡安之两度劫掠（599、611年），至帕卡尔即位（615年）止。'),
     P(615, 702, 'Pakal the Great and Kan Bahlam II', '帕卡尔大王与坎·巴兰二世', 'From Pakal\'s accession (615): the palace, the Temple of the Inscriptions '
       'and the Cross Group, until Kan Bahlam II\'s death (702).', '自帕卡尔即位（615年）起：宫殿、铭文神庙与十字建筑群，至坎·巴兰二世之卒（702年）止。'),
     P(702, 799, 'The late kingdom', '晚期王国', 'From K\'an Joy Chitam II (702): his capture by Toniná (711), Ahkal Mo\' Nahb III\'s revival, until the '
       'last king (799).', '自坎·霍伊·奇坦二世（702年）起：其为托尼纳所俘（711年），阿卡尔·莫·纳布三世之复兴，至末王（799年）止。')],
    founder=('K\'uk\' Bahlam I', '坎·巴兰一世'))

t = TA(568, 'the monuments of K\'inich Sawan Bahlam', '基尼奇·萨万·巴兰之纪念碑')
TON = MAYA('Popo\'', '波波', 'MEX', 'Toniná', 'Q1042074', 501, 909, CA, CA, PB,
    'The kingdom of the k\'uhul po\' ajaw, seated at Toniná in the Ocosingo valley. Counted from Witz\', "the earliest recorded king of Tonina, '
    'whose reign began around ad 501–514" (the stored start); no earlier start is claimed. Under Ruler 2 and K\'inich B\'aaknal Chaak it became "the '
    'dominant city in the west", capturing K\'an Joy Chitam II of Palenque (711) and the lords of the Usumacinta. ' + VAS[0] + 'Ends c. 909: Monument '
    '101, "the last known Long Count date on any Maya monument" (15 January 909), under Ruler 10; the line held no state after it. ' + t[0],
    '奥科辛戈河谷托尼纳之“波地神圣之主”之王国。自维茨起算，“托尼纳最早有记载之王，约公元501—514年即位”（即所存起始）；不另立更早之起始。二号统治者与基尼奇·巴克纳尔·查克时'
    '成为“西部之主导城市”，俘获帕伦克之坎·霍伊·奇坦二世（711年）与乌苏马辛塔诸领主。' + VAS[1] + '约909年终：101号纪念碑，“玛雅纪念碑上已知最后之长纪历日期”（909年1月15日），'
    '十号统治者时；此后其王系不复有国。' + t[1],
    [P(501, 668, 'The early kingdom', '早期王国', 'From Witz\' (c. 501): the 6th-century kings and K\'inich Bahlam Chapat (615–668), until Ruler 2\'s accession '
       '(668).', '自维茨（约501年）起：6世纪诸王与基尼奇·巴兰·查帕特（615—668年），至二号统治者即位（668年）止。'),
     P(668, 739, 'The hegemony in the west', '西部霸权', 'From Ruler 2 (668): K\'inich B\'aaknal Chaak\'s wars with Palenque, the capture of K\'an Joy Chitam II '
       '(711), until K\'inich Ich\'aak Chapat\'s death (739).', '自二号统治者（668年）起：基尼奇·巴克纳尔·查克对帕伦克之战，俘坎·霍伊·奇坦二世（711年），至基尼奇·伊查克·查帕特之卒（739年）止。'),
     P(739, 909, 'The late kingdom', '晚期王国', 'From K\'inich Tuun Chapat (739): the victory over Palenque (c. 764), the last warrior king and the '
       'Terminal Classic, until Monument 101 (909).', '自基尼奇·图恩·查帕特（739年）起：胜帕伦克（约764年），最后之武士王与终末古典期，至101号纪念碑（909年）止。')],
    founder=('Witz\'', '维茨'))

t = TA(435, 'the Motmot marker and Stela 63 of K\'inich Popol Hol', '基尼奇·波波尔·霍尔之翠鴗标石与63号石碑')
COP = MAYA('Oxwitik', '奥斯维蒂克', 'HND', 'Copán', 'Q214827', 426, 822, XA, XA, PB,
    'The kingdom seated at Copán, whose ancient name was probably Oxwitik. Counted from K\'inich Yax K\'uk\' Mo\', who "took the k\'awiil scepter" on 5–6 '
    'September 426 (Altar Q; Penn Museum) and founded the dynasty of sixteen kings (the stored start). Nominal start: 159 (Foliated Ajaw, a figure of '
    'the earlier texts). Overlord of Quiriguá from 426; Uaxaclajuun Ub\'aah K\'awiil was captured and beheaded by his vassal (738), and the kingdom '
    'recovered under Yax Pasaj Chan Yopaat (763–c. 810). ' + VAS[0] + 'Ends 822: Ukit Took\', a claimant who "tried to take power around the year 822", '
    'on the unfinished Altar L; the line held no state after it. ' + t[0],
    '都于科潘之王国，古名或为奥斯维蒂克。自基尼奇·亚什·库克·莫起算，其于426年9月5—6日“执卡维尔权杖”（Q号祭坛；宾夕法尼亚博物馆），开十六王之王朝（即所存起始）。名义起始：159年'
    '（较早文献中之人物“叶饰阿哈乌”）。自426年为基里瓜之宗主；瓦沙克拉洪·乌巴·卡维尔为其附庸所俘斩（738年），王国于亚什·帕萨赫·昌·约帕特（763—约810年）时复振。' + VAS[1] +
    '822年终：乌基特·托克，“约822年图谋掌权”之僭位者，见于未完成之L号祭坛；此后其王系不复有国。' + t[1],
    [P(426, 628, 'The founder\'s dynasty', '开创者之王朝', 'From K\'inich Yax K\'uk\' Mo\' (426): the early kings, the Rosalila temple, Moon Jaguar and '
       'Smoke Serpent, until Smoke Imix\'s accession (628).', '自基尼奇·亚什·库克·莫（426年）起：早期诸王、罗萨利拉神庙、月美洲豹与烟蛇，至烟伊米什即位（628年）止。'),
     P(628, 738, 'Smoke Imix and 18 Rabbit', '烟伊米什与十八兔', 'From Smoke Imix (628): the longest reign, the stelae and ballcourt of 18 Rabbit, until '
       'his capture by Quiriguá (738).', '自烟伊米什（628年）起：最长之在位，十八兔之石碑与球场，至其为基里瓜所俘（738年）止。'),
     P(738, 822, 'The late kingdom', '晚期王国', 'From the defeat of 738: the Hieroglyphic Stairway, Yax Pasaj\'s Altar Q, until Ukit Took\' (822).',
       '自738年之败起：象形文字阶梯，亚什·帕萨赫之Q号祭坛，至乌基特·托克（822年）止。')],
    founder=('K\'inich Yax K\'uk\' Mo\'', '基尼奇·亚什·库克·莫'))

t = TA(738, 'the monuments of K\'ak\' Tiliw Chan Yopaat; Quiriguá texts from 426', '卡克·蒂利乌·昌·约帕特之纪念碑；基里瓜自426年起有文字')
QUI = MAYA('Quiriguá', '基里瓜', 'GTM', 'Quiriguá', 'Q318422', 738, 810, XA, CA, PB,
    'The kingdom seated at Quiriguá on the lower Motagua. Founded as a vassal of Copán in 426 (Tok Ch\'ich\', installed by K\'inich Yax K\'uk\' Mo\'), '
    'it fails V1 while Copán installed its kings: in 724 Uaxaclajuun Ub\'aah K\'awiil "installed K\'ak\' Tiliw Chan Yopaat upon Quiriguá\'s throne as '
    'his vassal". He took the title k\'uhul ajaw in 734 and on 27 April 738 captured the Copán king, who was beheaded on 3 May 738, "bringing Quiriguá '
    'independence" (PBS NOVA). The stored start is the break with Copán (738), as the I6 row prescribes; no earlier start is claimed (the vassal '
    'kings from 426 are noted). Ends c. 810, the city\'s last recorded date (Structure 1B-1 of Jade Sky); the line held no state after it. ' + t[0],
    '都于莫塔瓜河下游基里瓜之王国。426年作为科潘之附庸建立（托克·奇奇，由基尼奇·亚什·库克·莫所立），科潘册立其王期间未通过V1：724年瓦沙克拉洪·乌巴·卡维尔'
    '“立卡克·蒂利乌·昌·约帕特为基里瓜王，作其附庸”。734年其自称“神圣之主”，738年4月27日俘科潘王，后者于738年5月3日被斩，“使基里瓜获得独立”（PBS NOVA）。'
    '所存起始即依I6行与科潘决裂之年（738年）；不另立更早之起始（426年起之附庸诸王载于此注）。约810年终，城市最后之纪年（玉天之1B-1号建筑）；此后其王系不复有国。' + t[1],
    [P(738, 810, 'The independent kingdom', '独立王国', 'From the capture of the Copán king (738): K\'ak\' Tiliw Chan Yopaat\'s great stelae and zoomorphs, '
       'Sky Xul and Jade Sky, until the last date (c. 810).', '自俘获科潘王（738年）起：卡克·蒂利乌·昌·约帕特之巨型石碑与兽形石，天斯库尔与玉天，至最后之纪年（约810年）止。')])

t = TA(569, 'the stelae of Lady Ix Ch\'ak Ch\'een', '伊什·查克·琴女士之石碑')
COB = NEW(dict(evidence_tier='A', name_en='Coba', name_zh='科巴', founder_en='Yu\'npik Tok\'', founder_zh='尤恩皮克·托克', present_day_codes='MEX',
               enwiki='Coba', wikidata='Q1104936'),
    [SPAN(500, 780, CA, CA, PB, MS_,
        'The Classic kingdom seated at Coba in north-eastern Yucatán, outside Martin & Grube\'s list and so admitted by F3 under the I6 row (S356 C010; '
        'D9 a). Its inscriptions name fourteen rulers from about 500 to 780 (INAH, 2020), from Yu\'npik Tok\', "founder of the ruling family" (the '
        'stored start), and a second line from Lady Ix Ch\'ak Ch\'een, probably a daughter of the Kaan king Yax Yopaat. F3: Coba "dominated a vast '
        'area, including the north of the state of Quintana Roo and areas in the east of the state of Yucatán", and its rulers, "in particular, an '
        'ambitious seventh-century queen", built Sacbe 1, the causeway of over 100 km to Yaxuna, to expand the dynasty\'s influence "into the center '
        'of the peninsula while securing territory" (the Coba–Yaxuna study): other centres held as dependants for well over 25 years. V1–V3: the '
        'Kaan marriage did not install its kings. Ends c. 780: Chan K\'inich (773) and Ruler E, the last of the line; Coba lived on as a town in '
        'rivalry with Chichen Itza, which took Yaxuna, and the line held no state after it (D9 b: `filter`). Evidence tier A (I4 v1.24): first '
        'contemporary record 569 (the stelae of Lady Ix Ch\'ak Ch\'een).',
        '都于尤卡坦东北部科巴之古典期王国，不在马丁与格鲁贝名单内，故依I6行以F3准入（S356 C010；D9 a）。其铭文载约500至780年之十四位统治者（墨西哥国家人类学与历史研究所，2020年），'
        '自“统治家族之开创者”尤恩皮克·托克起（即所存起始），并有出自伊什·查克·琴女士之第二世系，其或为卡安王亚克斯·约帕特之女。F3：科巴“统辖广大地区，包括今金塔纳罗奥州北部与尤卡坦州东部”，'
        '其统治者，“尤其是一位雄心勃勃之7世纪女王”，修筑通往亚舒纳、长逾百公里之1号白道，将王朝影响“扩展至半岛中部并确保领土”（科巴—亚舒纳研究）：以其他中心为附庸远逾二十五年。'
        'V1—V3：与卡安之联姻未扶立其王。约780年终：昌·基尼奇（773年）与E号统治者为该世系最后之王；科巴以城镇延续，与夺取亚舒纳之奇琴伊察相争，此后其王系不复有国（D9 b：`filter`）。'
        '证据等级A（I4 v1.24）：最早同时代记载为569年（伊什·查克·琴女士之石碑）。')],
    [P(500, 640, 'The first dynasty and the Kaan marriage', '第一王朝与卡安之联姻', 'From Yu\'npik Tok\' (c. 500): the Coba Group, the four unknown '
       'rulers, Lady Ix Ch\'ak Ch\'een and K\'ahk Bahlam, until Lady K\'awiil Ek\'s accession (640).', '自尤恩皮克·托克（约500年）起：科巴建筑群，四位不详之君，伊什·查克·琴女士与卡克·巴兰，至卡维尔·埃克女士即位（640年）止。'),
     P(640, 780, 'The hegemony of north-eastern Yucatán', '尤卡坦东北部之霸权', 'From Lady K\'awiil Ek\' (640): the kaloomte\' queen, Sacbe 1 to Yaxuna and '
       'the later kings, until the last ruler (c. 780).', '自卡维尔·埃克女士（640年）起：“至高武士”女王，通往亚舒纳之1号白道与后期诸王，至末代统治者（约780年）止。')], MS_)

CHI = NEW(dict(evidence_tier='A', name_en='Chichen Itza', name_zh='奇琴伊察', founder_en='', founder_zh='', present_day_codes='MEX',
               enwiki='Chichen Itza', wikidata='Q5859'),
    [SPAN(869, 1100, CA, CA, DP, MS_,
        'The Terminal Classic and Early Postclassic city-state of the Itza in northern Yucatán, outside Martin & Grube\'s list and so admitted by F3 '
        'under the I6 row (S356 C010; D10 a). The stored start is the first rulers of its own inscriptions: Chok Wa\'j Aab\' (c. 869–878) and his son '
        'K\'ahk\' Upakal K\'inich K\'awiil (878–890), "the most widely mentioned personal name" at Chichen Itza, also named at Uxmal (I4: two '
        'successive rulers); no earlier start is claimed (the core grew from c. 750). F3: "between 900 and 1050 AD Chichen Itza expanded to become a '
        'powerful regional capital controlling north and central Yucatán", gained Yaxuna and the port of Isla Cerritos, and drew wealth from "cities it '
        'conquered militarily": other cities held for well over 25 years. Government by a council of elite lineages (multepal) is argued for the later '
        'city; the inscriptions show kings or high office-holders. Ends c. 1100, when the city declined and lost its hegemony before the rise of '
        'Mayapan (P00443, from c. 1200; D10 b: c. 1200); the Itza lineage lived on in the later Itza polities (B2). Evidence tier A (I4 v1.24): first '
        'contemporary record 869 (the dated lintels of the Casa Colorada and the Initial Series group).',
        '尤卡坦北部伊察人之终末古典期与早后古典期城邦，不在马丁与格鲁贝名单内，故依I6行以F3准入（S356 C010；D10 a）。所存起始为其自身铭文所载最早之统治者：乔克·瓦赫·阿布'
        '（约869—878年）及其子卡克·乌帕卡尔·基尼奇·卡维尔（878—890年），后者为奇琴伊察“最常见之人名”，亦见于乌斯马尔（I4：两代相继之统治者）；不另立更早之起始（城市核心约750年起兴）。'
        'F3：“公元900至1050年间奇琴伊察扩张为统辖尤卡坦北部与中部之强大区域都城”，取亚舒纳与伊斯拉塞里托斯港，并自“以武力征服之城市”获取财富：以其他城市为附庸远逾二十五年。'
        '后期城市被认为由精英世系之议会共治（multepal）；铭文所见为王或高级官员。约1100年城市衰落、在马亚潘（P00443，约1200年起）兴起前失其霸权而止（D10 b：约1200年）；'
        '伊察世系延续于后期伊察政体（B2）。证据等级A（I4 v1.24）：最早同时代记载为869年（红屋与初始系列建筑群之纪年门楣）。')],
    [P(869, 1100, 'The hegemony of northern Yucatán', '尤卡坦北部之霸权', 'From Chok Wa\'j Aab\' (c. 869): the dated lintels, K\'ahk\' Upakal\'s reign and the '
       'Caracol building, the conquests in north and central Yucatán, Yaxuna and Isla Cerritos, the Castillo and the Great Ballcourt, until the decline (c. 1100).',
       '自乔克·瓦赫·阿布（约869年）起：纪年门楣，卡克·乌帕卡尔之在位与卡拉科尔建筑，征服尤卡坦北部与中部，亚舒纳与伊斯拉塞里托斯，城堡金字塔与大球场，至衰落（约1100年）止。',
       long=('the inscriptions end about 900 and the later city is known from archaeology, which dates the expansion only to c. 900–1050', '铭文约止于900年，后期城市仅见于考古，扩张仅能定于约900—1050年'))], MS_)

NEWP = [TEO, MAB, CAR, NAR, DPI, YAX, PNG, PAL, TON, COP, QUI, COB, CHI]
for p_ in NEWP:
    SRC[p_] = TC_ if p_ in (TEO, MAB) else MS_
ALL = [MUT, KAA] + NEWP
LONG = {
    (MUT, 90): ('the early kings are known from later counts and a few monuments, with no datable turning point before 378', '早期诸王见于后世世次与少数纪念碑，378年前无可据以分期之转折'),
    (MUT, 378): ('the Early Classic hegemony is one era in the sources, from the entrada to the defeat of 562', '早古典期霸权在史料中为一个时代，自“入侵”至562年之败'),
    (MUT, 682): ('the Late Classic revival and decline have no datable break after Yax Nuun Ahiin II (794) that the record makes sharp', '晚古典期之复兴与衰落，亚克斯·努恩·阿因二世（794年）后记载无清晰之分界'),
    (KAA, 736): ('after 736 the kings are known from scattered dates only', '736年后诸王仅见于零散纪年'),
    (CAR, 331): ('the early kings are known from few and partly retrospective texts', '早期诸王仅见于少数且部分为追记之文献'),
    (CAR, 680): ('the hiatus to 798 leaves no datable turning point before the revival', '至798年之中断期在复兴前无可据以分期之转折'),
    (YAX, 359): ('the early kings are known mostly from the later dynastic count, with no datable turning point before 681', '早期诸王多见于后世王统世次，681年前无可据以分期之转折'),
    (PAL, 431): ('the early kings are known from Pakal\'s king lists, with the Kaan wars at its end', '早期诸王见于帕卡尔之王表，卡安之战在其末'),
    (TON, 501): ('the early kings are known from few monuments', '早期诸王仅见于少数纪念碑'),
    (TON, 739): ('the late kings are known from scattered monuments to 909', '晚期诸王仅见于至909年之零散纪念碑'),
    (COP, 426): ('the founder\'s successors are known mainly from Altar Q and buried temples, with no datable turning point before 628', '开创者之后继者主要见于Q号祭坛与埋藏之神庙，628年前无可据以分期之转折')}
for (pid_, st), (len_en, len_zh) in LONG.items():
    ph = next(x for x in d.phases(pid_) if int(x['start']) == st)
    n = int(ph['end']) - int(ph['start'])
    assert n > 150 and 'Long phase' not in ph['note_en'], (pid_, st, n)
    d.set_phase(ph['phase_id'], source=SRC[pid_], note_en=f'Long phase: {len_en} ({n} years). ' + ph['note_en'],
                note_zh=f'长阶段：{len_zh}（{n}年）。' + ph['note_zh'], reason='V25 long-phase note')

# ------------------------------------------------------------------ 4. RULERS (a source on every row)
N_SET = N_ADD = 0
def chk(pid_, rid, s, e, cert, nen, nzh, sp=XA, ep=XA, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title='title.king', sp=XA, ep=XA, role='monarch', acting=F, **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def rows(pid_, lst):
    """lst: (name_en, name_zh, s, e, sp, ep, cert, note_en, note_zh[, title[, extra dict]])"""
    for x in lst:
        en, zh, s, e, sp, ep, cert, nen, nzh = x[:9]
        title = x[9] if len(x) > 9 else 'title.king'
        extra = x[10] if len(x) > 10 else {}
        add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=sp, ep=ep, **extra)
MG = ('Martin & Grube (2008) via enwiki "Maya monarchs"', '马丁与格鲁贝（2008年），据英文维基“Maya monarchs”')
CO = ('Known only from a passing or retrospective mention; reign length unknown.', '仅见于附带或追记之提及；在位年数不详。')
QN, RG = 'title.queen', 'title.regent'
# --- Mutal: the 24 legacy rows checked; three added
for rid, s, e, sp, ep, cert, nen, nzh in [
    ('R003197', 90, 90, CA, CA, DP, 'Founder in the dynastic counts of later texts; c. 90 (enwiki "Tikal"; c. 60 in "Maya monarchs")', '后世文献王统世次中之开创者；约90年（英文维基“Tikal”；“Maya monarchs”作约60年）'),
    ('R003198', 292, 307, CA, CA, DP, 'K\'inich Ehb\' (Animal Headdress), recorded with the date 292 (Stela 29 era); succeeded by his son', '基尼奇·埃布（动物头饰），与292年之日期相关（29号石碑时期）；其子继位'),
    ('R003199', 307, 317, CA, CA, DP, 'Son of K\'inich Ehb\'; c. 307', '基尼奇·埃布之子；约307年'),
    ('R003200', 317, 330, CA, CA, DP, 'Known from a sherd; assumed female, though the sex is unclear; c. 317', '见于一陶片；被认为是女性，然性别不明；约317年'),
    ('R003201', 330, 359, CA, XA, PB, 'K\'inich Muwaan Jol; died 22 May 359', '基尼奇·穆万·霍尔；359年5月22日卒'),
    ('R003202', 360, 378, XA, XA, PB, 'Acceded 7 August 360; died on 16 January 378, the day of the Teotihuacan entrada (Chak Tok Ich\'aak II in the "Maya monarchs" numbering)',
     '360年8月7日即位；378年1月16日即特奥蒂瓦坎“入侵”之日卒（“Maya monarchs”编号作查克·托克·伊查克二世）'),
    ('R003203', 379, 404, XA, XA, PB, 'Son of "Spearthrower Owl", placed on the throne by Siyaj K\'ahk\' (12 September 379); died 18 June 404', '“掷矛器猫头鹰”之子，由西亚赫·卡克立为王（379年9月12日）；404年6月18日卒'),
    ('R003204', 411, 456, XA, XA, PB, 'Son of Yax Nuun Ahiin I; acceded 26 November 411; died 3 February 456 (Stela 31)', '亚克斯·努恩·阿因一世之子；411年11月26日即位；456年2月3日卒（31号石碑）'),
    ('R003205', 458, 486, XA, CA, PB, 'K\'an Chitam; acceded 8 August 458', '坎·奇坦姆；458年8月8日即位'),
    ('R003206', 486, 508, CA, XA, PB, 'Son of K\'an Chitam; died 24 July 508 (Chak Tok Ich\'aak III in the "Maya monarchs" numbering)', '坎·奇坦姆之子；508年7月24日卒（“Maya monarchs”编号作查克·托克·伊查克三世）'),
    ('R003207', 511, 527, XA, CA, PB, 'Lady of Tikal (Ch\'ajan Mut, Yo K\'in), born 504, acceded 19 April 511; ruled jointly with Kaloomte\' Bahlam', '蒂卡尔夫人（查詹·穆特，约·金），504年生，511年4月19日即位；与卡罗姆特·巴兰共治'),
    ('R003208', 511, 527, CA, CA, DP, 'Co-ruler (perhaps regent or consort) of the Lady of Tikal', '蒂卡尔夫人之共治者（或为摄政或配偶）'),
    ('R003209', 527, 537, CA, CA, DP, 'K\'inich Waaw I (Bird Claw), ruled after the Lady of Tikal; carried no Tikal emblem', '基尼奇·瓦乌一世（鸟爪），继蒂卡尔夫人之后；未带蒂卡尔徽章字'),
    ('R003210', 537, 562, XA, CA, PB, 'Son of Chak Tok Ich\'aak II; acceded 27 December 537; defeated by Caracol and Kaan (562)', '查克·托克·伊查克二世之子；537年12月27日即位；562年为卡拉科尔与卡安所败'),
    ('R003211', 593, 628, CA, XA, DP, 'K\'inich Waaw II (Animal Skull); acceded 562 or 593; died 628; probably the first of a new line', '基尼奇·瓦乌二世（动物头骨）；562或593年即位；628年卒；或为新世系之首'),
    ('R003212', 650, 679, CA, XA, PB, 'Son of K\'inich Muwaan Jol II; driven from Tikal by Kaan (657); died 679', '基尼奇·穆万·霍尔二世之子；657年为卡安逐出蒂卡尔；679年卒'),
    ('R003213', 682, 734, XA, XA, PB, 'Acceded 3 May 682; defeated Calakmul (695); buried in Temple I', '682年5月3日即位；695年胜卡拉克穆尔；葬于一号神庙'),
    ('R003214', 734, 766, XA, CA, PB, 'Acceded 8 December 734; defeated Calakmul (736), El Perú and Naranjo (744)', '734年12月8日即位；胜卡拉克穆尔（736年）、埃尔佩鲁与纳兰霍（744年）'),
    ('R003215', 766, 768, CA, CA, DP, 'The 28th ruler, son of Yik\'in Chan K\'awiil', '第二十八王，伊金·昌·卡维尔之子'),
    ('R003216', 768, 794, XA, CA, PB, 'Acceded 25 December 768', '768年12月25日即位'),
    ('R003217', 800, 800, CA, CA, DP, 'Reigned between 794 and 810', '在位于794至810年间'),
    ('R003218', 810, 810, CA, CA, DP, 'Dark Sun (Nuno\'m Ch\'e\'en), son of Nuun Ujol K\'inich; Temple III (810)', '暗日（努诺姆·切恩），努恩·乌霍尔·基尼奇之子；三号神庙（810年）'),
    ('R003219', 849, 849, CA, CA, DP, 'Jewel K\'awiil, named at Seibal (849)', '珠宝·卡维尔，见于塞巴尔（849年）'),
    ('R003220', 869, 869, CA, CA, PB, 'The last king, Stela 11 (869)', '末王，11号石碑（869年）')]:
    chk(MUT, rid, s, e, cert, f'{nen} ({MG[0]}).', f'{nzh}（{MG[1]}）。', sp=sp, ep=ep)
rows(MUT, [
    ('Sihyaj Chan K\'inich', '西亚哈伊·昌·基尼奇', 406, 411, XA, XA, DP, 'Regent between Yax Nuun Ahiin I and Sihyaj Chan K\'awiil II (406–November 411) (' + MG[0] + ').',
     '亚克斯·努恩·阿因一世与西亚哈伊·昌·卡维尔二世之间之摄政（406年至411年11月）（' + MG[1] + '）。', RG, dict(role='regent')),
    ('K\'inich Wayaan', '基尼奇·瓦扬', 628, 645, CA, CA, DP, 'Probably the 23rd ruler (c. 628–650) (' + MG[0] + ').', '或为第二十三王（约628—650年）（' + MG[1] + '）。'),
    ('K\'inich Muwaan Jol II', '基尼奇·穆万·霍尔二世', 645, 650, CA, CA, DP, 'Probably the 24th ruler; father of Nuun Ujol Chaak and B\'alaj Chan K\'awiil of Dos Pilas (' + MG[0] + ').',
     '或为第二十四王；努恩·乌霍尔·查克与多斯皮拉斯之巴拉赫·昌·卡维尔之父（' + MG[1] + '）。')])
# --- Kaan: the 21 legacy rows checked; two added
for rid, s, e, sp, ep, cert, nen, nzh in [
    ('R003839', 400, 402, CA, CA, DP, 'At Dzibanche; reign from c. 374/381 in "Maya monarchs", this row from the stored start; probably co-ruled with Chak Yak? Ixiim?', '于济班切；“Maya monarchs”作约374/381年起，本行自所存起始；或与查克·亚克·伊希姆共治'),
    ('R003840', 402, 455, CA, CA, PB, 'Took as many as 16 captives and consolidated the Dzibanche region', '俘获多达十六人，整合济班切地区'),
    ('R003841', 455, 455, XA, CA, DP, 'Yukno\'m Jom? Chan Kaanal, recorded 24 October 455', '尤克诺姆·霍姆·昌·卡纳尔，455年10月24日有记载'),
    ('R003842', 520, 546, CA, CA, PB, 'Tuun K\'ab\' Hix; began the expansion over the lowlands; oversaw the accession at Naranjo (546)', '图恩·卡布·希克斯；始向低地扩张；监临纳兰霍之即位（546年）'),
    ('R003843', 550, 568, XA, XA, PB, 'K\'ahk\' Ti\' Ch\'ich\' Aj Saakil, the Snake king identified by Martin and Beliaev (2017)', '卡克·蒂·奇奇·阿赫·萨基尔，马丁与别利亚耶夫（2017年）所识之蛇王'),
    ('R003844', 561, 572, XA, XA, PB, 'Co-ruler of K\'ahk\' Ti\' Ch\'ich\'; victor over Tikal (562)', '卡克·蒂·奇奇之共治者；胜蒂卡尔（562年）'),
    ('R003845', 572, 579, XA, XA, PB, 'Yax Yopaat Yukno\'m Ti? Kaan, son of Ut Chanal', '亚克斯·约帕特·尤克诺姆·蒂·卡安，乌特·查纳尔之子'),
    ('R003846', 579, 611, XA, XA, PB, 'Uk\'ay Kaan; acceded 2 September 579; sacked Palenque (599, 611)', '乌卡伊·卡安；579年9月2日即位；两掠帕伦克（599、611年）'),
    ('R003847', 619, 619, CA, CA, DP, 'Recorded at Caracol (619)', '见于卡拉科尔（619年）'),
    ('R003848', 622, 630, XA, XA, PB, 'Acceded 28 March 622; died 1 October 630', '622年3月28日即位；630年10月1日卒'),
    ('R003849', 630, 636, XA, XA, PB, 'Probably at Dzibanche; lost the throne to his relative Yuknoom Head', '或在济班切；王位为其亲属尤克努姆·赫德所夺'),
    ('R003850', 630, 636, XA, XA, DP, 'Rival king, probably at Calakmul; perhaps the pre-accession name of Yuknoom Ch\'een II', '敌对之王，或在卡拉克穆尔；或为尤克努姆·琴二世即位前之名'),
    ('R003851', 636, 686, XA, XA, PB, 'Acceded 28 April 636 at Calakmul; conquered Tikal (657)', '636年4月28日于卡拉克穆尔即位；征服蒂卡尔（657年）'),
    ('R003852', 686, 698, XA, XA, PB, 'Acceded 3 April 686; defeated by Tikal (695); died 31 March 698', '686年4月3日即位；695年为蒂卡尔所败；698年3月31日卒'),
    ('R003853', 702, 736, XA, CA, PB, 'Acceded 26 January 702; defeated by Tikal (736)', '702年1月26日即位；736年为蒂卡尔所败'),
    ('R003854', 736, 736, CA, CA, DP, 'Possibly son of Yuknoom Took\' K\'awiil', '或为尤克努姆·托克·卡维尔之子'),
    ('R003855', 741, 741, CA, CA, DP, 'Son of Wamaw K\'awiil', '瓦茂·卡维尔之子'),
    ('R003856', 751, 751, CA, CA, DP, 'Great Serpent (Ruler 9)', '大蛇（九号统治者）'),
    ('R003857', 771, 789, CA, CA, DP, 'Bolon K\'awiil II', '博隆·卡维尔二世'),
    ('R003858', 849, 849, CA, CA, DP, 'Named in 849', '849年有记载'),
    ('R003859', 909, 909, CA, CA, PB, 'Last known ruler (c. 909)', '最后已知之统治者（约909年）')]:
    chk(KAA, rid, s, e, cert, f'{nen} ({MG[0]}).', f'{nzh}（{MG[1]}）。', sp=sp, ep=ep)
rows(KAA, [
    ('Yuknoom ... K\'ahk\'', '尤克努姆……卡克', 464, 464, CA, CA, DP, 'Named in 464 (' + MG[0] + ').', '464年有记载（' + MG[1] + '）。'),
    ('Yuknoom Ek\' Ti Chan', '尤克努姆·埃克·蒂·昌', 479, 479, CA, CA, DP, 'Named in 479 (' + MG[0] + ').', '479年有记载（' + MG[1] + '）。')])
# --- Uxwitza' (Caracol)
rows(CAR, [
    ('Te\' K\'ab Chaak', '特·卡布·查克', 331, 349, CA, CA, DP, 'First recorded ruler, known from two backdated Late Classic texts (331, 349); tomb found 2025 (' + MG[0] + ').', '最早有记载之统治者，见于两件晚古典期追记文献（331、349年）；2025年发现其墓（' + MG[1] + '）。'),
    ('K\'inich Tz\'uutz\'', '基尼奇·祖茨', 400, 400, CA, CA, DP, 'Erected Stela 20, the oldest stela of the site (400) (' + MG[0] + ').', '立20号石碑，遗址最早之石碑（400年）（' + MG[1] + '）。'),
    ('K\'ahk\' Ujol K\'inich I', '卡克·乌霍尔·基尼奇一世', 470, 484, CA, CA, DP, 'Named on Stela 16; place in the line unknown (' + MG[0] + ').', '见于16号石碑；在王系中之位次不详（' + MG[1] + '）。'),
    ('Yajaw Te\' K\'inich I', '亚哈乌·特·基尼奇一世', 484, 514, XA, CA, PB, 'Acceded 12 April 484; Stela 13 (514) (' + MG[0] + '; Helmke and Vepretskii 2022).', '484年4月12日即位；13号石碑（514年）（' + MG[1] + '；赫尔姆克与维普列茨基2022年）。'),
    ('K\'an I', '坎一世', 531, 534, XA, CA, PB, 'Son of Yajaw Te\' K\'inich I; acceded 13 April 531 under a "higher authority" (Stela 16) (' + MG[0] + ').', '亚哈乌·特·基尼奇一世之子；531年4月13日在“更高权威”主持下即位（16号石碑）（' + MG[1] + '）。'),
    ('Yajaw Te\' K\'inich II', '亚哈乌·特·基尼奇二世', 553, 599, XA, CA, PB, 'Son of K\'an I; acceded 18 April 553 under the Tikal king Wak Chan K\'awiil; war against Tikal (562) (' + MG[0] + ').', '坎一世之子；553年4月18日在蒂卡尔王瓦克·昌·卡维尔主持下即位；562年对蒂卡尔之战（' + MG[1] + '）。'),
    ('Knot Ajaw', '结阿哈乌', 599, 613, XA, CA, PB, 'Saak? Ti\' Huun, son of Yajaw Te\' K\'inich II; acceded 24 June 599 (' + MG[0] + ').', '萨克·蒂·胡恩，亚哈乌·特·基尼奇二世之子；599年6月24日即位（' + MG[1] + '）。', 'title.king', dict(alt_name_en='Saak Ti\' Huun', alt_name_zh='萨克·蒂·胡恩')),
    ('K\'an II', '坎二世', 618, 658, XA, XA, PB, 'Half-brother of Knot Ajaw; acceded 6 March 618; conquered Naranjo with Kaan (626–631); died 21 July 658 (' + MG[0] + '; Helmke and Vepretskii 2022).', '结阿哈乌之异母弟；618年3月6日即位；与卡安共征纳兰霍（626—631年）；658年7月21日卒（' + MG[1] + '；赫尔姆克与维普列茨基2022年）。', 'title.king', dict(alt_name_en='Tutum Yohl K\'inich II', alt_name_zh='图图姆·约尔·基尼奇二世')),
    ('K\'ahk\' Ujol K\'inich II', '卡克·乌霍尔·基尼奇二世', 658, 680, XA, CA, PB, 'Acceded 22 June 658; driven out by Naranjo\'s attack (680) (' + MG[0] + ').', '658年6月22日即位；为纳兰霍之进攻所逐（680年）（' + MG[1] + '）。'),
    ('Tz\'ayaj K\'ajk\'', '察亚赫·卡赫克', 700, 702, CA, CA, DP, 'Ruler VII, during the hiatus (Stela 21, 702); royal status uncertain (' + MG[0] + ').', '七号统治者，于中断期（21号石碑，702年）；王者身份未定（' + MG[1] + '）。'),
    ('Tutum Yohl K\'inich', '图图姆·约尔·基尼奇', 744, 793, CA, CA, DP, 'Ruler VIII, at Naj Tunich (744); royal status uncertain (' + MG[0] + ').', '八号统治者，见于纳赫图尼奇（744年）；王者身份未定（' + MG[1] + '）。'),
    ('K\'inich Joy K\'awiil', '基尼奇·霍伊·卡维尔', 799, 810, XA, CA, PB, 'Acceded 10 December 799; began the revival (Altar 23) (' + MG[0] + ').', '799年12月10日即位；开启复兴（23号祭坛）（' + MG[1] + '）。'),
    ('K\'inich Yuhkbil Yopaat', '基尼奇·尤克比尔·约帕特', 810, 830, CA, CA, PB, 'Stelae 8, 18 and 19 (810–820) (' + MG[0] + ').', '8、18、19号石碑（810—820年）（' + MG[1] + '）。'),
    ('K\'an III', '坎三世', 835, 849, CA, CA, PB, 'Tun Yohl K\'inich; Stela 17 (849) (' + MG[0] + ').', '屯·约尔·基尼奇；17号石碑（849年）（' + MG[1] + '）。'),
    ('Ruler XIII', '十三号统治者', 859, 859, CA, CA, PB, 'K\'inich ?-?-?, last known lord; Stela 10 (859) (' + MG[0] + ').', '基尼奇·……，最后已知之君；10号石碑（859年）（' + MG[1] + '）。')])
# --- Sa'aal (Naranjo)
rows(NAR, [
    ('Naatz Chan Ahk', '纳茨·昌·阿克', 475, 500, CA, CA, PB, 'Stela 45 (mid-5th century) and Stela 41 (475) (Tokovinine, Estrada-Belli and Fialko 2022; ' + MG[0] + ').', '45号石碑（5世纪中叶）与41号石碑（475年）（托科维宁、埃斯特拉达-贝利与菲亚尔科2022年；' + MG[1] + '）。'),
    ('K\'inich Tajal Chaak', '基尼奇·塔哈尔·查克', 500, 520, CA, CA, DP, 'Son of Naatz Chan Ahk (Stela 15) (Tokovinine et al. 2022; ' + MG[0] + ').', '纳茨·昌·阿克之子（15号石碑）（托科维宁等2022年；' + MG[1] + '）。'),
    ('Pik Chan Ahkul', '皮克·昌·阿库尔', 520, 546, CA, CA, DP, 'Inferred as king from his son\'s inscriptions (' + MG[0] + ').', '据其子铭文推断为王（' + MG[1] + '）。'),
    ('Aj Wosal Chan K\'inich', '阿赫·沃萨尔·昌·基尼奇', 546, 615, XA, CA, PB, 'Acceded 5 May 546 under the Kaan king Tuun K\'ab\' Hix; reigned some 69 years (' + MG[0] + ').', '546年5月5日在卡安王图恩·卡布·希克斯主持下即位；在位约六十九年（' + MG[1] + '）。'),
    ('K\'uxaj Chan K\'inich', '库沙赫·昌·基尼奇', 615, 631, CA, XA, PB, 'Son of Aj Wosal; defeated by Caracol (626) and Kaan (631); died 27 December 631 (' + MG[0] + ').', '阿赫·沃萨尔之子；为卡拉科尔（626年）与卡安（631年）所败；631年12月27日卒（' + MG[1] + '）。'),
    ('K\'ahk\' Xiiw Chan Chaahk', '卡克·希乌·昌·查克', 644, 680, CA, CA, PB, '37th king of Naranjo in its inscriptions; victorious against Caracol (680) (' + MG[0] + ').', '铭文中纳兰霍第三十七王；680年胜卡拉科尔（' + MG[1] + '）。'),
    ('Lady Six Sky', '六天女士', 682, 693, XA, XA, PB, 'Wak Chanil Ajaw, daughter of B\'alaj Chan K\'awiil of Dos Pilas; arrived 30 August 682; this row to her son\'s accession, then regent to 706; died 16 February 741 (' + MG[0] + ').', '瓦克·查尼尔·阿哈乌，多斯皮拉斯之巴拉赫·昌·卡维尔之女；682年8月30日到来；本行至其子即位，此后摄政至706年；741年2月16日卒（' + MG[1] + '）。', QN, dict(alt_name_en='Wak Chanil Ajaw', alt_name_zh='瓦克·查尼尔·阿哈乌')),
    ('K\'ak\' Tiliw Chan Chaak', '卡克·蒂利乌·昌·查克', 693, 728, XA, CA, PB, 'Son of Lady Six Sky; born 688, acceded 31 May 693 under her regency (to 706) (' + MG[0] + ').', '六天女士之子；688年生，693年5月31日即位，由其母摄政至706年（' + MG[1] + '）。', 'title.king', dict(alt_name_en='Smoking Squirrel', alt_name_zh='烟松鼠')),
    ('Lady Six Sky', '六天女士', 693, 706, XA, XA, PB, 'Regent for her son K\'ak\' Tiliw Chan Chaak (693–26 March 706) (' + MG[0] + ').', '为其子卡克·蒂利乌·昌·查克摄政（693年至706年3月26日）（' + MG[1] + '）。', 'title.queen_regent', dict(role='regent')),
    ('Yax Mayuy Chan Chaak', '亚克斯·马尤伊·昌·查克', 741, 744, CA, XA, PB, 'Defeated by Tikal (4 February 744) and sacrificed months later (' + MG[0] + ').', '为蒂卡尔所败（744年2月4日），数月后被献祭（' + MG[1] + '）。'),
    ('K\'ak\' Yipiiy Chan Chaak', '卡克·伊皮伊·昌·查克', 746, 755, XA, CA, DP, 'Acceded 15 August 746; Stela 20 (' + MG[0] + ').', '746年8月15日即位；20号石碑（' + MG[1] + '）。'),
    ('K\'ahk\' Ukalaw Chan Chaak', '卡克·乌卡劳·昌·查克', 755, 780, XA, CA, PB, 'Son of K\'ak\' Tiliw Chan Chaak; acceded 20 November 755 (' + MG[0] + ').', '卡克·蒂利乌·昌·查克之子；755年11月20日即位（' + MG[1] + '）。'),
    ('Itzam K\'awiil', '伊察姆·卡维尔', 784, 810, XA, CA, PB, 'Itzam Kokaaj K\'awiil, son of K\'ahk\' Ukalaw Chan Chaak; acceded 4 February 784; victorious against Yaxha (' + MG[0] + ').', '伊察姆·科卡赫·卡维尔，卡克·乌卡劳·昌·查克之子；784年2月4日即位；胜亚克萨（' + MG[1] + '）。'),
    ('Waxaklajuun Ubaah K\'awiil', '瓦沙克拉洪·乌巴·卡维尔', 814, 820, CA, CA, PB, 'Last king named (c. 814, Ucanal Stela 32) (' + MG[0] + ').', '最后具名之王（约814年，乌卡纳尔32号石碑）（' + MG[1] + '）。')])
# --- Dos Pilas
rows(DPI, [
    ('B\'alaj Chan K\'awiil', '巴拉赫·昌·卡维尔', 648, 692, XA, CA, PB, 'Son of the Tikal king K\'inich Muwaan Jol II, born 15 October 625; ruler of Dos Pilas for Tikal from 629 and on his own account from 648; died c. 692 (' + MG[0] + '; the UNAM study of his documents, 643–c. 697).', '蒂卡尔王基尼奇·穆万·霍尔二世之子，625年10月15日生；629年起代蒂卡尔治多斯皮拉斯，648年起自立；约692年卒（' + MG[1] + '；墨西哥国立自治大学关于其文献之研究，643—约697年）。'),
    ('Itzamnaaj B\'alam', '伊察姆纳赫·巴兰', 692, 698, CA, XA, DP, 'Kokaj B\'alam, son of B\'alaj Chan K\'awiil; a short reign (c. 695) (' + MG[0] + ').', '科卡赫·巴兰，巴拉赫·昌·卡维尔之子；在位短暂（约695年）（' + MG[1] + '）。'),
    ('Itzamnaaj K\'awiil', '伊察姆纳赫·卡维尔', 698, 726, XA, XA, PB, 'Son of B\'alaj Chan K\'awiil; acceded 24 March 698; died 22 October 726 (' + MG[0] + ').', '巴拉赫·昌·卡维尔之子；698年3月24日即位；726年10月22日卒（' + MG[1] + '）。'),
    ('Ucha\'an K\'in B\'alam', '乌查安·金·巴兰', 727, 741, XA, XA, PB, '"Master of the Sun Jaguar", probably a regent who reigned; acceded 10 January 727; died 28 May 741 (' + MG[0] + ').', '“太阳美洲豹之主”，或为摄政而称王者；727年1月10日即位；741年5月28日卒（' + MG[1] + '）。'),
    ('K\'awiil Chan K\'inich', '卡维尔·昌·基尼奇', 741, 761, XA, XA, PB, 'Son of Itzamnaaj K\'awiil; acceded 23 June 741; forced to flee Dos Pilas in 761 (' + MG[0] + ').', '伊察姆纳赫·卡维尔之子；741年6月23日即位；761年被迫逃离多斯皮拉斯（' + MG[1] + '）。')])
# --- Pa' Chan (Yaxchilan)
rows(YAX, [
    ('Yopaat Bahlam I', '约帕特·巴兰一世', 359, 359, XA, CA, PB, 'Founder of the lineage; acceded 23 July 359 (' + MG[0] + ').', '世系之开创者；359年7月23日即位（' + MG[1] + '）。'),
    ('Itzamnaaj Bahlam I', '伊察姆纳赫·巴兰一世', 359, 378, CA, CA, DP, 'Shield Jaguar I; second in the dynastic count (' + MG[0] + ').', '盾美洲豹一世；王统世次第二（' + MG[1] + '）。'),
    ('Yaxun Bahlam I', '亚克松·巴兰一世', 378, 389, XA, XA, PB, 'Bird Jaguar I (' + MG[0] + ').', '鸟美洲豹一世（' + MG[1] + '）。'),
    ('Yax Deer-Antler Skull', '亚克斯鹿角头骨', 389, 402, XA, XA, PB, CO[0] + ' (' + MG[0] + ').', CO[1] + '（' + MG[1] + '）。'),
    ('Ruler 5', '五号统治者', 402, 420, XA, CA, DP, CO[0] + ' (' + MG[0] + ').', CO[1] + '（' + MG[1] + '）。'),
    ('K\'inich Tatb\'u Jol I', '基尼奇·塔特布·霍尔一世', 420, 454, CA, CA, DP, CO[0] + ' (' + MG[0] + ').', CO[1] + '（' + MG[1] + '）。'),
    ('Jatz\'o\' Jo\'l', '哈措·霍尔', 454, 467, XA, XA, PB, 'Moon Skull; captured Ruler A of Piedras Negras (' + MG[0] + ').', '月头骨；俘彼德拉斯内格拉斯之A号统治者（' + MG[1] + '）。', 'title.king', dict(alt_name_en='Moon Skull', alt_name_zh='月头骨')),
    ('Yaxun Bahlam II', '亚克松·巴兰二世', 467, 508, XA, CA, PB, 'Bird Jaguar II, eighth king in the dynastic record (' + MG[0] + ').', '鸟美洲豹二世，王统第八王（' + MG[1] + '）。'),
    ('Joy Bahlam I', '霍伊·巴兰一世', 508, 518, XA, XA, PB, 'Knot-eye Jaguar I, son of Yaxun Bahlam II; ninth king (' + MG[0] + ').', '结眼美洲豹一世，亚克松·巴兰二世之子；第九王（' + MG[1] + '）。'),
    ('K\'inich Tatb\'u Jol II', '基尼奇·塔特布·霍尔二世', 526, 537, XA, XA, PB, 'Son of Yaxun Bahlam II; acceded 11 February 526; tenth king (' + MG[0] + ').', '亚克松·巴兰二世之子；526年2月11日即位；第十王（' + MG[1] + '）。'),
    ('Joy Bahlam II', '霍伊·巴兰二世', 560, 570, CA, CA, DP, CO[0] + ' (' + MG[0] + ').', CO[1] + '（' + MG[1] + '）。'),
    ('Itzamnaaj Bahlam II', '伊察姆纳赫·巴兰二世', 599, 611, CA, CA, DP, 'Shield Jaguar II (c. 599–611) (' + MG[0] + ').', '盾美洲豹二世（约599—611年）（' + MG[1] + '）。'),
    ('K\'inich Tatb\'u Jol III', '基尼奇·塔特布·霍尔三世', 611, 631, CA, CA, DP, CO[0] + ' (' + MG[0] + ').', CO[1] + '（' + MG[1] + '）。'),
    ('Yaxun Bahlam III', '亚克松·巴兰三世', 631, 681, CA, XA, PB, 'Bird Jaguar III, fifteenth in line from Yopaat Bahlam I (' + MG[0] + ').', '鸟美洲豹三世，自约帕特·巴兰一世起第十五代（' + MG[1] + '）。'),
    ('Itzamnaaj Bahlam III', '伊察姆纳赫·巴兰三世', 681, 742, XA, XA, PB, 'Shield Jaguar III (the Great); acceded 23 October 681; died 15 June 742 (' + MG[0] + ').', '盾美洲豹三世（大王）；681年10月23日即位；742年6月15日卒（' + MG[1] + '）。', 'title.king', dict(alt_name_en='Shield Jaguar III', alt_name_zh='盾美洲豹三世')),
    ('Yopaat Bahlam II', '约帕特·巴兰二世', 749, 749, CA, CA, DP, 'Known only from a Piedras Negras text (c. 749), during the interregnum (' + MG[0] + ').', '仅见于彼德拉斯内格拉斯一文献（约749年），时值空位期（' + MG[1] + '）。'),
    ('Yaxun Bahlam IV', '亚克松·巴兰四世', 752, 768, XA, XA, PB, 'Bird Jaguar IV, son of Itzamnaaj Bahlam III and the Lady of Calakmul (' + MG[0] + ').', '鸟美洲豹四世，伊察姆纳赫·巴兰三世与卡拉克穆尔女士之子（' + MG[1] + '）。', 'title.king', dict(alt_name_en='Bird Jaguar IV', alt_name_zh='鸟美洲豹四世')),
    ('Itzamnaaj Bahlam IV', '伊察姆纳赫·巴兰四世', 769, 800, XA, CA, PB, 'Shield Jaguar IV, Chele\'w Chan K\'inich, son of Yaxun Bahlam IV (' + MG[0] + ').', '盾美洲豹四世，切莱乌·昌·基尼奇，亚克松·巴兰四世之子（' + MG[1] + '）。'),
    ('K\'inich Tatb\'u Jol IV', '基尼奇·塔特布·霍尔四世', 800, 808, CA, CA, PB, 'Last known ruler; captured the king of Piedras Negras (808, Lintel 10) (' + MG[0] + ').', '最后已知之统治者；俘彼德拉斯内格拉斯之王（808年，10号门楣）（' + MG[1] + '）。')])
# --- Yokib' (Piedras Negras)
rows(PNG, [
    ('K\'an Ahk II', '坎·阿克二世', 460, 478, CA, CA, DP, 'Ruler B (c. 460–478) (' + MG[0] + '; enwiki "Piedras Negras (Maya site)").', 'B号统治者（约460—478年）（' + MG[1] + '；英文维基“Piedras Negras (Maya site)”）。'),
    ('Yat Ahk I', '亚特·阿克一世', 510, 510, CA, CA, DP, 'Turtle Tooth (c. 510) (' + MG[0] + ').', '龟牙（约510年）（' + MG[1] + '）。'),
    ('Ruler C', 'C号统治者', 514, 520, XA, CA, PB, 'Acceded 30 June 514 (9.4.0.0.0); Lintel 12 shows captives from Yaxchilan (' + MG[0] + ').', '514年6月30日即位（9.4.0.0.0）；12号门楣示其所俘亚斯奇兰之人（' + MG[1] + '）。'),
    ('K\'inich Yo\'nal Ahk I', '基尼奇·约纳尔·阿克一世', 603, 639, XA, XA, PB, 'Ruler 1; acceded 14 November 603; defeated Palenque (628); died 3 February 639 (' + MG[0] + ').', '一号统治者；603年11月14日即位；胜帕伦克（628年）；639年2月3日卒（' + MG[1] + '）。'),
    ('Itzam K\'an Ahk I', '伊察姆·坎·阿克一世', 639, 686, XA, XA, PB, 'Ruler 2; acceded 12 April 639; died 15 November 686 (' + MG[0] + ').', '二号统治者；639年4月12日即位；686年11月15日卒（' + MG[1] + '）。'),
    ('K\'inich Yo\'nal Ahk II', '基尼奇·约纳尔·阿克二世', 687, 729, XA, CA, PB, 'Ruler 3; acceded 2 January 687 (' + MG[0] + ').', '三号统治者；687年1月2日即位（' + MG[1] + '）。'),
    ('Itzam K\'an Ahk II', '伊察姆·坎·阿克二世', 729, 757, XA, XA, PB, 'Ruler 4; acceded 9 November 729, probably of a new patriline; died 26 November 757 (' + MG[0] + ').', '四号统治者；729年11月9日即位，或属新父系；757年11月26日卒（' + MG[1] + '）。'),
    ('Yo\'nal Ahk III', '约纳尔·阿克三世', 758, 767, XA, CA, PB, 'Ruler 5, son of Itzam K\'an Ahk II; acceded 10 March 758 (' + MG[0] + ').', '五号统治者，伊察姆·坎·阿克二世之子；758年3月10日即位（' + MG[1] + '）。'),
    ('Ha\' K\'in Xook', '哈·金·肖克', 767, 780, XA, XA, PB, 'Ruler 6, son of Itzam K\'an Ahk II; acceded 14 February 767; died or abdicated 24 March 780 (' + MG[0] + ').', '六号统治者，伊察姆·坎·阿克二世之子；767年2月14日即位；780年3月24日卒或退位（' + MG[1] + '）。'),
    ('K\'inich Yat Ahk II', '基尼奇·亚特·阿克二世', 781, 808, XA, XA, PB, 'Ruler 7; acceded 31 May 781; captured by K\'inich Tatb\'u Jol IV of Yaxchilan (808) (' + MG[0] + ').', '七号统治者；781年5月31日即位；808年为亚斯奇兰之基尼奇·塔特布·霍尔四世所俘（' + MG[1] + '）。')])
# --- B'aakal (Palenque)
rows(PAL, [
    ('K\'uk\' Bahlam I', '坎·巴兰一世', 431, 435, XA, CA, PB, 'Founded the dynasty on 10 March 431; born 30 March 397 (Stuart 2005; ' + MG[0] + ').', '431年3月10日建立王朝；397年3月30日生（斯图尔特2005年；' + MG[1] + '）。'),
    ('Casper', '卡斯珀', 435, 487, XA, CA, PB, 'Ch\'aaj Ch\'ich\' ("Casper"), acceded 9 August 435 (' + MG[0] + ').', '查赫·奇奇（“卡斯珀”），435年8月9日即位（' + MG[1] + '）。', 'title.king', dict(alt_name_en='Ch\'aaj Ch\'ich\'', alt_name_zh='查赫·奇奇')),
    ('B\'utz Aj Sak Chiik', '布茨·阿赫·萨克·奇克', 487, 501, XA, CA, PB, 'Acceded 28 July 487 (' + MG[0] + ').', '487年7月28日即位（' + MG[1] + '）。'),
    ('Ahkal Mo\' Nahb I', '阿卡尔·莫·纳布一世', 501, 524, XA, XA, PB, 'Acceded 3 June 501; died 29 November 524; interregnum 524–529 (' + MG[0] + ').', '501年6月3日即位；524年11月29日卒；524—529年空位（' + MG[1] + '）。'),
    ('K\'an Joy Chitam I', '坎·霍伊·奇坦一世', 529, 565, XA, XA, PB, 'Acceded 6 February 529; died 6 February 565 (' + MG[0] + ').', '529年2月6日即位；565年2月6日卒（' + MG[1] + '）。'),
    ('Ahkal Mo\' Nahb II', '阿卡尔·莫·纳布二世', 565, 570, XA, XA, PB, 'Acceded 2 May 565; died 21 July 570 (' + MG[0] + ').', '565年5月2日即位；570年7月21日卒（' + MG[1] + '）。'),
    ('Kan Bahlam I', '坎·巴兰一世', 572, 583, XA, XA, PB, 'Acceded 6 April 572; died 1 February 583 (' + MG[0] + ').', '572年4月6日即位；583年2月1日卒（' + MG[1] + '）。'),
    ('Yohl Ik\'nal', '约尔·伊克纳尔', 583, 604, XA, XA, PB, 'Queen regnant; acceded 21 December 583; sacked by Kaan (599); died 5 November 604 (' + MG[0] + ').', '女王；583年12月21日即位；599年为卡安所掠；604年11月5日卒（' + MG[1] + '）。', QN),
    ('Ajen Yohl Mat', '阿亨·约尔·马特', 605, 612, XA, XA, PB, 'Acceded 1 January 605; Palenque invaded by Calakmul (4 April 611); died August 612 (' + MG[0] + ').', '605年1月1日即位；帕伦克为卡拉克穆尔所侵（611年4月4日）；612年8月卒（' + MG[1] + '）。'),
    ('Sak K\'uk\'', '萨克·库克', 612, 615, XA, XA, PB, 'Queen regnant (Muwaan Mat); acceded 20 October 612; abdicated to her son Pakal 27 July 615 (' + MG[0] + ').', '女王（穆万·马特）；612年10月20日即位；615年7月27日让位于其子帕卡尔（' + MG[1] + '）。', QN),
    ('K\'inich Janaab\' Pakal I', '基尼奇·贾纳布·帕卡尔一世', 615, 683, XA, XA, PB, 'Pakal the Great; acceded 27 July 615; died 26 August 683 (' + MG[0] + ').', '帕卡尔大王；615年7月27日即位；683年8月26日卒（' + MG[1] + '）。', 'title.king', dict(alt_name_en='Pakal the Great', alt_name_zh='帕卡尔大王')),
    ('K\'inich Kan Bahlam II', '基尼奇·坎·巴兰二世', 684, 702, XA, XA, PB, 'Son of Pakal; acceded 10 January 684; died 20 February 702 (' + MG[0] + ').', '帕卡尔之子；684年1月10日即位；702年2月20日卒（' + MG[1] + '）。'),
    ('K\'inich K\'an Joy Chitam II', '基尼奇·坎·霍伊·奇坦二世', 702, 721, XA, CA, PB, 'Son of Pakal; acceded 28 May 702; captured by Toniná (711), possibly restored (' + MG[0] + ').', '帕卡尔之子；702年5月28日即位；711年为托尼纳所俘，或获复位（' + MG[1] + '）。'),
    ('K\'inich Ahkal Mo\' Nahb III', '基尼奇·阿卡尔·莫·纳布三世', 721, 736, XA, CA, PB, 'Grandson of Pakal; acceded 30 December 721 (' + MG[0] + ').', '帕卡尔之孙；721年12月30日即位（' + MG[1] + '）。'),
    ('K\'inich Janaab Pakal II', '基尼奇·贾纳布·帕卡尔二世', 742, 742, CA, CA, DP, 'Upakal K\'inich, probable brother of the predecessor (c. 742) (' + MG[0] + ').', '乌帕卡尔·基尼奇，或为前王之弟（约742年）（' + MG[1] + '）。'),
    ('K\'inich Kan Bahlam III', '基尼奇·坎·巴兰三世', 751, 751, CA, CA, DP, 'Known only from a text at Pomona (c. 751) (' + MG[0] + ').', '仅见于波莫纳一文献（约751年）（' + MG[1] + '）。'),
    ('K\'inich K\'uk\' Bahlam II', '基尼奇·库克·巴兰二世', 764, 783, XA, CA, PB, 'Son of Ahkal Mo\' Nahb III; acceded 4 March 764 (' + MG[0] + ').', '阿卡尔·莫·纳布三世之子；764年3月4日即位（' + MG[1] + '）。'),
    ('Janaab Pakal III', '贾纳布·帕卡尔三世', 799, 799, XA, CA, PB, 'Last king named (13 November 799) (' + MG[0] + ').', '最后具名之王（799年11月13日）（' + MG[1] + '）。')])
# --- Popo' (Toniná)
rows(TON, [
    ('Witz\'', '维茨', 501, 514, CA, CA, PB, 'Ruler 1, "the earliest recorded king of Tonina, whose reign began around ad 501–514" (PARI study of K\'inich Muhk; ' + MG[0] + ').', '一号统治者，“托尼纳最早有记载之王，约公元501—514年即位”（PARI关于基尼奇·穆克之研究；' + MG[1] + '）。'),
    ('Chak Baluun Chahk', '查克·巴伦·查克', 562, 564, CA, CA, DP, CO[0] + ' (' + MG[0] + ').', CO[1] + '（' + MG[1] + '）。'),
    ('K\'inich Sawan Bahlam', '基尼奇·萨万·巴兰', 568, 573, XA, XA, PB, 'Yaxuun Tihl; acceded 16 January 568 (' + MG[0] + ').', '亚克松·蒂赫尔；568年1月16日即位（' + MG[1] + '）。'),
    ('K\'inich Muhk', '基尼奇·穆克', 589, 600, CA, XA, PB, 'Identified in the PARI study of Tonina\'s Early Classic kings (' + MG[0] + ').', '见于PARI关于托尼纳早古典期诸王之研究（' + MG[1] + '）。'),
    ('K\'inich Sanaw Bahlam', '基尼奇·萨瑙·巴兰', 600, 615, XA, XA, PB, 'Yaxuun Tihl; acceded 10 March 600; died 4 January 615 (' + MG[0] + ').', '亚克松·蒂赫尔；600年3月10日即位；615年1月4日卒（' + MG[1] + '）。'),
    ('K\'inich Bahlam Chapat', '基尼奇·巴兰·查帕特', 615, 668, XA, XA, PB, 'K\'inich Hix Chapat; acceded 31 January 615 (' + MG[0] + ').', '基尼奇·希克斯·查帕特；615年1月31日即位（' + MG[1] + '）。'),
    ('Yuknoom Wahywal', '尤克努姆·瓦伊瓦尔', 668, 687, XA, XA, PB, 'Ruler 2; acceded 23 July 668; died 12 September 687 (' + MG[0] + ').', '二号统治者；668年7月23日即位；687年9月12日卒（' + MG[1] + '）。'),
    ('K\'inich B\'aaknal Chaak', '基尼奇·巴克纳尔·查克', 688, 715, XA, CA, PB, 'Ruler 3; acceded 17 June 688; wars with Palenque (' + MG[0] + ').', '三号统治者；688年6月17日即位；对帕伦克之战（' + MG[1] + '）。'),
    ('K\'inich Chuwaaj Chaak', '基尼奇·丘瓦赫·查克', 708, 723, XA, CA, PB, 'Ruler 4; acceded 28 November 708 aged two, co-ruling with K\'inich B\'aaknal Chaak to 715 and under his mother\'s regency to 722 (' + MG[0] + ').', '四号统治者；708年11月28日两岁即位，至715年与基尼奇·巴克纳尔·查克共治，至722年由其母摄政（' + MG[1] + '）。'),
    ('Lady K\'awill Chan', '卡维尔·昌女士', 715, 722, CA, CA, DP, 'Regent for her son K\'inich Chuwaaj Chaak (708/715–722) (' + MG[0] + ').', '为其子基尼奇·丘瓦赫·查克摄政（708/715—722年）（' + MG[1] + '）。', 'title.queen_regent', dict(role='regent')),
    ('K\'inich Ich\'aak Chapat', '基尼奇·伊查克·查帕特', 723, 739, XA, CA, PB, 'Ruler 5; acceded 19 November 723, of a new line (' + MG[0] + ').', '五号统治者；723年11月19日即位，属新世系（' + MG[1] + '）。'),
    ('K\'inich Tuun Chapat', '基尼奇·图恩·查帕特', 739, 762, CA, XA, PB, 'Son of K\'inich Ich\'aak Chapat; died 15 February 762 (' + MG[0] + ').', '基尼奇·伊查克·查帕特之子；762年2月15日卒（' + MG[1] + '）。'),
    ('Lady K\'awiil Yopaat', '卡维尔·约帕特女士', 762, 774, XA, CA, PB, 'Queen regnant (Ruler 7), daughter of K\'inich Tuun Chapat; defeated Palenque (c. 764) (' + MG[0] + ').', '女王（七号统治者），基尼奇·图恩·查帕特之女；约764年胜帕伦克（' + MG[1] + '）。', QN),
    ('K\'inich Chapat', '基尼奇·查帕特', 787, 810, CA, CA, PB, 'Ruler 8, son of Lady K\'awiil Yopaat; the last warrior king (c. 787–806/810) (' + MG[0] + ').', '八号统治者，卡维尔·约帕特女士之子；最后之武士王（约787—806/810年）（' + MG[1] + '）。'),
    ('Uh Chapat', '乌·查帕特', 830, 837, CA, CA, DP, 'Ruler 9 (c. 830–837) (' + MG[0] + ').', '九号统治者（约830—837年）（' + MG[1] + '）。'),
    ('Ruler 10', '十号统治者', 901, 909, CA, CA, DP, 'Last known ruler (c. 901–909); Monument 101 (909) (' + MG[0] + '; Archaeology, "The calendar inscriptions").', '最后已知之统治者（约901—909年）；101号纪念碑（909年）（' + MG[1] + '；《考古》“历法铭文”）。')])
# --- Oxwitik (Copán)
rows(COP, [
    ('K\'inich Yax K\'uk\' Mo\'', '基尼奇·亚什·库克·莫', 426, 437, XA, CA, PB, 'Took the k\'awiil scepter 5–6 September 426 and arrived at Copán on 8 February 427 (Altar Q; Penn Museum); founder of the dynasty (' + MG[0] + ').', '426年9月5—6日执卡维尔权杖，427年2月8日至科潘（Q号祭坛；宾夕法尼亚博物馆）；王朝之开创者（' + MG[1] + '）。'),
    ('K\'inich Popol Hol', '基尼奇·波波尔·霍尔', 437, 470, CA, CA, PB, 'Son of the founder; co-ruler from 430 (' + MG[0] + ').', '开创者之子；430年起共治（' + MG[1] + '）。'),
    ('Ruler 3', '三号统治者', 455, 465, CA, CA, DP, 'K\'ahk\'-?-Ajaw? (' + MG[0] + ').', '卡克……阿哈乌（' + MG[1] + '）。'),
    ('K\'altuun Hix', '卡尔屯·希克斯', 465, 476, CA, CA, DP, 'Ruler 4, co-ruler from 465 (' + MG[0] + ').', '四号统治者，465年起共治（' + MG[1] + '）。'),
    ('Ruler 5', '五号统治者', 476, 485, CA, CA, DP, 'Yuhkua\'? (' + MG[0] + ').', '尤夸（' + MG[1] + '）。'),
    ('Muyal Jol', '穆亚尔·霍尔', 485, 504, CA, CA, DP, 'Ruler 6 (' + MG[0] + ').', '六号统治者（' + MG[1] + '）。'),
    ('B\'alam Nehn', '巴兰·嫩', 504, 532, XA, CA, PB, 'Ruler 7 (Waterlily Jaguar) (' + MG[0] + ').', '七号统治者（睡莲美洲豹）（' + MG[1] + '）。'),
    ('Wil Ohl K\'inich', '维尔·奥尔·基尼奇', 532, 551, XA, XA, PB, 'Ruler 8, son of B\'alam Nehn (' + MG[0] + ').', '八号统治者，巴兰·嫩之子（' + MG[1] + '）。'),
    ('Sak-Lu', '萨克-卢', 551, 553, XA, XA, PB, 'Ruler 9 (' + MG[0] + ').', '九号统治者（' + MG[1] + '）。'),
    ('Tzi-B\'alam', '齐-巴兰', 553, 578, XA, XA, PB, 'Ruler 10 (Moon Jaguar); acceded 26 May 553; died 22 October 578 (' + MG[0] + ').', '十号统治者（月美洲豹）；553年5月26日即位；578年10月22日卒（' + MG[1] + '）。'),
    ('K\'ak\' Chan Yopaat', '卡克·昌·约帕特', 578, 628, XA, XA, PB, 'Ruler 11 (Smoke Serpent); acceded 15 November 578; died 23 January 628 (' + MG[0] + ').', '十一号统治者（烟蛇）；578年11月15日即位；628年1月23日卒（' + MG[1] + '）。'),
    ('K\'ahk\' Uti\' Witz\' K\'awiil', '卡克·乌蒂·维茨·卡维尔', 628, 695, XA, XA, PB, 'Ruler 12 (Smoke Imix); acceded February 628; died 18 June 695 (' + MG[0] + ').', '十二号统治者（烟伊米什）；628年2月即位；695年6月18日卒（' + MG[1] + '）。', 'title.king', dict(alt_name_en='Smoke Imix', alt_name_zh='烟伊米什')),
    ('Uaxaclajuun Ub\'aah K\'awiil', '瓦沙克拉洪·乌巴·卡维尔', 695, 738, XA, XA, PB, 'Ruler 13 (18 Rabbit); captured by Quiriguá and beheaded 3 May 738 (' + MG[0] + '; PBS NOVA).', '十三号统治者（十八兔）；为基里瓜所俘，738年5月3日被斩（' + MG[1] + '；PBS NOVA）。', 'title.king', dict(alt_name_en='18 Rabbit', alt_name_zh='十八兔')),
    ('K\'ak\' Joplaj Chan K\'awiil', '卡克·霍普拉赫·昌·卡维尔', 738, 749, XA, XA, PB, 'Ruler 14 (Smoke Monkey); acceded 11 June 738; died 4 February 749 (' + MG[0] + ').', '十四号统治者（烟猴）；738年6月11日即位；749年2月4日卒（' + MG[1] + '）。'),
    ('K\'ak\' Yipyaj Chan K\'awiil', '卡克·伊普亚赫·昌·卡维尔', 749, 763, XA, CA, PB, 'Ruler 15 (Smoke Shell); the Hieroglyphic Stairway (' + MG[0] + ').', '十五号统治者（烟贝）；象形文字阶梯（' + MG[1] + '）。'),
    ('Yax Pasaj Chan Yopaat', '亚什·帕萨赫·昌·约帕特', 763, 810, XA, CA, PB, 'Ruler 16; acceded 2 July 763; commissioned Altar Q (776) (' + MG[0] + '; Penn Museum).', '十六号统治者；763年7月2日即位；造Q号祭坛（776年）（' + MG[1] + '；宾夕法尼亚博物馆）。'),
    ('Ukit Took\'', '乌基特·托克', 822, 822, XA, CA, DP, 'A claimant who sought to take power in February 822 (Altar L, unfinished) (' + MG[0] + ').', '822年2月图谋掌权之僭位者（未完成之L号祭坛）（' + MG[1] + '）。')])
# --- Quiriguá (from the break with Copán)
rows(QUI, [
    ('K\'ak\' Tiliw Chan Yopaat', '卡克·蒂利乌·昌·约帕特', 738, 785, XA, XA, PB, 'Cauac Sky; installed by Copán on 29 December 724, took the title k\'uhul ajaw in 734 and captured the Copán king on 27 April 738; this row from 738; died 27 July 785 (' + MG[0] + '; PBS NOVA).', '考瓦克天；724年12月29日由科潘所立，734年自称“神圣之主”，738年4月27日俘科潘王；本行自738年起；785年7月27日卒（' + MG[1] + '；PBS NOVA）。', 'title.king', dict(alt_name_en='Cauac Sky', alt_name_zh='考瓦克天')),
    ('Chan Tiliw Yopaat', '昌·蒂利乌·约帕特', 785, 795, XA, CA, PB, 'Sky Xul (' + MG[0] + ').', '天斯库尔（' + MG[1] + '）。', 'title.king', dict(alt_name_en='Sky Xul', alt_name_zh='天斯库尔')),
    ('K\'ahk\' Jolow Chan Yopaat', '卡克·霍洛·昌·约帕特', 800, 810, CA, CA, PB, 'Jade Sky; built Structure 1B-1, with the last date of the site (810; Encyclopedia.com) (' + MG[0] + ').', '玉天；建1B-1号建筑，载遗址最后之纪年（810年；Encyclopedia.com）（' + MG[1] + '）。', 'title.king', dict(alt_name_en='Jade Sky', alt_name_zh='玉天'))])
# --- Coba
rows(COB, [
    ('Yu\'npik Tok\'', '尤恩皮克·托克', 500, 520, CA, CA, DP, 'Founder of the first ruling family (c. 500); three unknown rulers follow (' + MG[0] + '; Archaeology 2020).', '第一统治家族之开创者（约500年）；其后有三位不详之君（' + MG[1] + '；《考古》2020年）。'),
    ('Ix Ch\'ak Ch\'een', '伊什·查克·琴', 569, 573, CA, CA, PB, 'Queen, probably a daughter of the Kaan king Yax Yopaat; recorded 569–573 (' + MG[0] + ').', '女王，或为卡安王亚克斯·约帕特之女；569—573年有记载（' + MG[1] + '）。', QN),
    ('K\'ahk Bahlam', '卡克·巴兰', 574, 610, XA, CA, PB, 'Acceded 21 September 574 (' + MG[0] + ').', '574年9月21日即位（' + MG[1] + '）。'),
    ('Sihyaj Chan K\'awiil', '西亚哈伊·昌·卡维尔', 610, 632, CA, XA, PB, 'Ruler A, son of K\'ahk Bahlam and Lady Ix Ch\'ak Ch\'een (' + MG[0] + ').', 'A号统治者，卡克·巴兰与伊什·查克·琴女士之子（' + MG[1] + '）。'),
    ('Unnamed king', '无名之王', 632, 640, XA, XA, DP, 'Son of Sihyaj Chan K\'awiil; acceded 16 March 632 (' + MG[0] + ').', '西亚哈伊·昌·卡维尔之子；632年3月16日即位（' + MG[1] + '）。'),
    ('K\'awiil Ek\'', '卡维尔·埃克', 640, 682, XA, XA, PB, 'Queen (Ruler B), with the title kaloomte\'; acceded 7 April 640; the queen of the Yaxuna causeway (' + MG[0] + '; the Coba–Yaxuna Sacbe 1 study).', '女王（B号统治者），称“至高武士”；640年4月7日即位；修亚舒纳白道之女王（' + MG[1] + '；科巴—亚舒纳1号白道研究）。', QN),
    ('Chan Yopaat', '昌·约帕特', 682, 692, XA, XA, PB, 'Ruler C, son of K\'awiil Ek\'; acceded 28 August 682 (' + MG[0] + ').', 'C号统治者，卡维尔·埃克之子；682年8月28日即位（' + MG[1] + '）。'),
    ('Mat K\'awiil', '马特·卡维尔', 692, 711, CA, CA, DP, 'Son of Chan Yopaat (' + MG[0] + ').', '昌·约帕特之子（' + MG[1] + '）。'),
    ('Chan K\'inich', '昌·基尼奇', 773, 780, XA, CA, PB, 'Acceded 16 January 773; the last of the line with Ruler E (' + MG[0] + ').', '773年1月16日即位；与E号统治者同为该世系之末（' + MG[1] + '）。')])
# --- Chichen Itza
rows(CHI, [
    ('Chok Wa\'j Aab\'', '乔克·瓦赫·阿布', 869, 878, CA, CA, DP, 'Father of K\'inil Kopol and K\'ahk\' Upakal (c. 869–878) (' + MG[0] + ').', '基尼尔·科波尔与卡克·乌帕卡尔之父（约869—878年）（' + MG[1] + '）。'),
    ('K\'ahk\' Upakal K\'inich K\'awiil', '卡克·乌帕卡尔·基尼奇·卡维尔', 878, 890, CA, CA, DP, 'Ruler or high-ranking office-holder (fl. c. 869–890), the most widely named person at Chichen Itza, also at Uxmal (' + MG[0] + '; the Caracol Disk study).', '统治者或高级官员（约869—890年在世），奇琴伊察最常见之人名，亦见于乌斯马尔（' + MG[1] + '；卡拉科尔圆盘研究）。', 'title.king', dict(alt_name_en='K\'ak\'upakal', alt_name_zh='卡库帕卡尔'))])

# ------------------------------------------------------------------ 5. attributes (§7): dated rows over the whole polity
def span1(pid_):
    s_ = d.spans(pid_)[0]
    return int(s_['start']), int(s_['end']), s_['start_precision'], s_['end_precision']
def A(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None, sp=None, ep=None):
    s0, e0, sp0, ep0 = span1(pid_)
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s if s is not None else s0), end=str(e if e is not None else e0), start_precision=sp if sp is not None else sp0,
                    end_precision=ep if ep is not None else ep0, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=SRC[pid_])
MK = ('The k\'uhul ajaw (holy lord) with his court; queens and regents in the record', '“神圣之主”及其宫廷；记载中有女王与摄政')
for pid_ in [MUT, KAA, CAR, NAR, DPI, YAX, PNG, PAL, TON, COP, QUI, COB]:
    A(pid_, 'government_type', 'gov.mon', '', *MK, cert=CT)
A(CHI, 'government_type', 'gov.mon', '', 'Kings or high office-holders in the inscriptions; a council of lineages (multepal) is argued for the later city', '铭文中之王或高级官员；后期城市被认为由世系议会共治（multepal）', DP)
A(TEO, 'government_type', 'gov.rep.oligarchic', '', '"Collective governance" by elite groups; no king is shown (archaeology)', '精英群体之“集体统治”；不见国王（考古）', DP)
A(MAB, 'government_type', 'gov.mon', '', 'Zapotec lords shown on the plaza monuments (archaeology)', '广场纪念碑所示之萨波特克领主（考古）', DP)
for pid_, pl, nen, nzh in [(MUT, 'place.tikal', 'Tikal', '蒂卡尔'), (TEO, 'place.teotihuacan', 'Teotihuacan', '特奥蒂瓦坎'), (MAB, 'place.monte_alban', 'Monte Albán', '阿尔班山'),
        (CAR, 'place.caracol', 'Uxwitza\' (Caracol)', '乌斯维察（卡拉科尔）'), (NAR, 'place.naranjo', 'Naranjo', '纳兰霍'), (YAX, 'place.yaxchilan', 'Yaxchilan', '亚斯奇兰'),
        (PNG, 'place.piedras_negras', 'Piedras Negras', '彼德拉斯内格拉斯'), (PAL, 'place.palenque', 'Lakamha (Palenque)', '拉坎哈（帕伦克）'), (TON, 'place.tonina', 'Toniná', '托尼纳'),
        (COP, 'place.copan', 'Copán', '科潘'), (QUI, 'place.quirigua', 'Quiriguá', '基里瓜'), (COB, 'place.coba', 'Coba', '科巴'), (CHI, 'place.chichen_itza', 'Chichen Itza', '奇琴伊察')]:
    A(pid_, 'capital', pl, 'seat', nen, nzh, CT)
A(DPI, 'capital', 'place.dos_pilas', 'seat', 'Dos Pilas, with Aguateca as a twin capital from the 8th century', '多斯皮拉斯，8世纪起以阿瓜特卡为双都', CT)
A(KAA, 'capital', 'place.dzibanche', 'seat', 'Dzibanche (Kaanu\'l)', '济班切（卡阿努尔）', PB, s=400, e=636, sp=CA, ep=XA)
A(KAA, 'capital', 'place.calakmul', 'seat', 'Calakmul (Chi\'k Nab) from 636', '636年起之卡拉克穆尔（奇克纳布）', CT, s=636, e=909, sp=XA, ep=CA)
for pid_ in [MUT, KAA, CAR, NAR, DPI, YAX, PNG, PAL, TON, COP, QUI, COB, CHI]:
    A(pid_, 'ethnic_group', 'eth.maya', 'ruling', 'The Maya royal court', '玛雅王廷', CT)
    A(pid_, 'language', 'lang.classical_maya', 'official', 'Classic Maya, the language of the inscriptions', '古典玛雅语，铭文之语言', CT)
    A(pid_, 'religion', 'rel.maya_polytheism', 'official', 'The royal cult of the gods and ancestors', '诸神与祖先之王室崇拜', CT)
for pid_ in [COB, CHI]:
    A(pid_, 'language', 'lang.yucatec_maya', 'predominant', 'The Yucatec language of the northern lowlands', '北部低地之尤卡坦玛雅语', PB)
A(MAB, 'ethnic_group', 'eth.zapotec', 'ruling', 'The Zapotec', '萨波特克人', PB)
A(MAB, 'language', 'lang.zapotec', 'predominant', 'An early form of Zapotec (the unread inscriptions)', '萨波特克语之早期形式（未释读之铭文）', DP)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (KAA, 'alternative', 'Kaanu\'l', '卡阿努尔', 400, 909, 'The dynasty\'s name and the toponym of Dzibanche', '王朝之名，亦济班切之古地名'),
        (CAR, 'historiographic', 'Caracol', '卡拉科尔', 331, 859, 'The site\'s modern name (enwiki)', '遗址之现代名（英文维基）'),
        (NAR, 'historiographic', 'Naranjo', '纳兰霍', 475, 820, 'The site\'s modern name (enwiki)', '遗址之现代名（英文维基）'),
        (DPI, 'historiographic', 'Petexbatun kingdom', '佩特克斯巴吞王国', 648, 761, 'The modern name of the kingdom of Dos Pilas and Aguateca (enwiki)', '多斯皮拉斯与阿瓜特卡王国之现代称呼（英文维基）'),
        (YAX, 'historiographic', 'Yaxchilan', '亚斯奇兰', 359, 808, 'The site\'s modern name (enwiki)', '遗址之现代名（英文维基）'),
        (PNG, 'historiographic', 'Piedras Negras', '彼德拉斯内格拉斯', 460, 808, 'The site\'s modern name (enwiki)', '遗址之现代名（英文维基）'),
        (PAL, 'historiographic', 'Palenque', '帕伦克', 431, 799, 'The site\'s modern name (enwiki)', '遗址之现代名（英文维基）'),
        (PAL, 'alternative', 'Lakamha', '拉坎哈', 431, 799, 'The ancient name of the city', '城市之古名'),
        (TON, 'historiographic', 'Toniná', '托尼纳', 501, 909, 'The site\'s modern name (enwiki)', '遗址之现代名（英文维基）'),
        (COP, 'historiographic', 'Copán', '科潘', 426, 822, 'The site\'s modern name (enwiki)', '遗址之现代名（英文维基）'),
        (TEO, 'alternative', 'Puh', '普', -100, 550, 'The "Place of Reeds" of the Maya texts', '玛雅文献中之“芦苇之地”'),
        (MAB, 'historiographic', 'Zapotec state', '萨波特克国家', -500, 800, 'The culture\'s name (T-C2)', '文化之名（T-C2）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, aen, azh, p, py, psrc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=DP,
                  population_m=f'{p:g}', population_year=str(py), population_method='estimate', population_source=psrc, population_certainty=DP,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}; rough estimate).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}；粗略估计）。', source=asrc)
NC = ('no Cliopatria layer for the kingdom', 'Cliopatria无该王国图层')
K = lambda en, zh: (en + '; ' + NC[0], zh + '；' + NC[1])
MEAS = {
    MUT: [(2, 300, 'estimate', *K('Tikal and its near hinterland', '蒂卡尔及其近郊'), 0.05, 300, 'the early kingdom', '早期王国'),
          (20, 500, 'estimate', *K('the central Petén under Tikal', '蒂卡尔治下之佩滕中部'), 0.4, 500, 'the kingdom at its Early Classic height', '早古典期极盛之王国'),
          (8, 620, 'estimate', *K('the reduced kingdom of the hiatus', '中断期缩小之王国'), 0.25, 620, 'Tikal and its villages', '蒂卡尔及其村落'),
          (18, 750, 'estimate', *K('the Late Classic kingdom', '晚古典期王国'), 0.45, 750, 'Tikal city of 60,000–90,000 and its realm', '六至九万人之蒂卡尔城及其领地')],
    KAA: [(5, 450, 'estimate', *K('the Dzibanche region', '济班切地区'), 0.1, 450, 'the early kingdom', '早期王国'),
          (15, 580, 'estimate', *K('the core realm of the Dzibanche kings', '济班切诸王之核心领地'), 0.3, 580, 'the core realm', '核心领地'),
          (22, 680, 'estimate', *K('Calakmul and its core realm, beyond which lay vassal kingdoms', '卡拉克穆尔及其核心领地，其外为附庸王国'), 0.55, 680, 'Calakmul of some 50,000 and its realm', '约五万人之卡拉克穆尔及其领地'),
          (10, 800, 'estimate', *K('the late kingdom', '晚期王国'), 0.2, 800, 'the declining kingdom', '衰落中之王国')],
    TEO: [(5.7, 450, 'gis', 'Cliopatria\'s "Teotihuacan" −50 to 704, peak 5,674 km²', 'Cliopatria“Teotihuacan”前50—704年，峰值5,674平方公里', 0.2, 450, 'the city of about 100,000 (Smith et al.) and the Basin settlements', '约十万人之城市（史密斯等）与盆地聚落')],
    MAB: [(2, -300, 'estimate', *K('the central Valley of Oaxaca', '瓦哈卡谷地中部'), 0.03, -300, 'Monte Albán of 5,000 and the valley', '五千人之阿尔班山与谷地'),
          (70, 500, 'gis', 'Cliopatria\'s "Zapotec Civilization" −500 to 895, peak 69,768 km²', 'Cliopatria“Zapotec Civilization”前500—895年，峰值69,768平方公里', 0.15, 500, 'Monte Albán of about 25,000 and the valley', '约二万五千人之阿尔班山与谷地')],
    CAR: [(1, 450, 'estimate', *K('the Vaca plateau', '瓦卡高原'), 0.02, 450, 'the early city', '早期城市'),
          (2, 650, 'estimate', *K('Caracol\'s causeway landscape', '卡拉科尔之堤道景观'), 0.12, 650, 'Caracol at 100,000–150,000', '十至十五万人之卡拉科尔'),
          (1.5, 800, 'estimate', *K('the reduced kingdom', '缩小之王国'), 0.08, 800, 'the revived city', '复兴之城市')],
    NAR: [(1.5, 550, 'estimate', *K('the Holmul-Mopan region', '霍尔穆尔—莫潘地区'), 0.03, 550, 'the early kingdom', '早期王国'),
          (1.2, 660, 'estimate', *K('the defeated kingdom', '战败之王国'), 0.025, 660, 'the defeated kingdom', '战败之王国'),
          (3, 720, 'estimate', *K('the kingdom with the conquered Holmul-Mopan towns', '含所征服霍尔穆尔—莫潘诸镇之王国'), 0.06, 720, 'the kingdom at its height', '极盛之王国')],
    DPI: [(2, 670, 'estimate', *K('the Petexbatun', '佩特克斯巴吞'), 0.02, 670, 'Dos Pilas and its villages', '多斯皮拉斯及其村落'),
          (4, 740, 'estimate', *K('the Petexbatun and the conquered Pasión towns', '佩特克斯巴吞与所征服帕西翁河诸镇'), 0.05, 740, 'the Petexbatun kingdom', '佩特克斯巴吞王国')],
    YAX: [(1, 500, 'estimate', *K('the Yaxchilan bend of the Usumacinta', '乌苏马辛塔河亚斯奇兰河湾'), 0.015, 500, 'the early kingdom', '早期王国'),
          (3, 740, 'estimate', *K('Yaxchilan with its sajal provinces', '亚斯奇兰及其萨哈尔辖区'), 0.05, 740, 'the kingdom at its height', '极盛之王国'),
          (3.5, 790, 'estimate', *K('the late kingdom', '晚期王国'), 0.045, 790, 'the late kingdom', '晚期王国')],
    PNG: [(1.5, 550, 'estimate', *K('the Piedras Negras reach of the Usumacinta', '乌苏马辛塔河彼德拉斯内格拉斯段'), 0.025, 550, 'the early kingdom', '早期王国'),
          (3, 650, 'estimate', *K('the kingdom with its dependent towns', '王国及其附属城镇'), 0.05, 650, 'the kingdom at its height', '极盛之王国'),
          (3.2, 750, 'estimate', *K('the late kingdom', '晚期王国'), 0.055, 750, 'the late kingdom', '晚期王国')],
    PAL: [(1, 500, 'estimate', *K('the Palenque plain and foothills', '帕伦克平原与山麓'), 0.02, 500, 'the early kingdom', '早期王国'),
          (2.5, 680, 'estimate', *K('B\'aakal with its dependants on the plain', '巴卡尔及平原上之附属'), 0.06, 680, 'the kingdom at its height', '极盛之王国'),
          (2, 750, 'estimate', *K('the late kingdom', '晚期王国'), 0.045, 750, 'the late kingdom', '晚期王国')],
    TON: [(1, 600, 'estimate', *K('the Ocosingo valley', '奥科辛戈河谷'), 0.02, 600, 'the early kingdom', '早期王国'),
          (3, 700, 'estimate', *K('the Ocosingo valley with the conquered western lords', '奥科辛戈河谷与所征服之西部诸领主'), 0.04, 700, 'the kingdom at its height', '极盛之王国'),
          (2.2, 780, 'estimate', *K('the late kingdom', '晚期王国'), 0.035, 780, 'the late kingdom', '晚期王国')],
    COP: [(0.5, 500, 'estimate', *K('the Copán valley', '科潘河谷'), 0.01, 500, 'the early kingdom', '早期王国'),
          (2.5, 700, 'estimate', *K('the Copán valley with the lower Motagua under Quiriguá', '科潘河谷及基里瓜治下之莫塔瓜河下游'), 0.03, 700, 'the kingdom of at least 20,000 with Quiriguá', '至少二万人之王国并基里瓜'),
          (0.4, 780, 'estimate', *K('the Copán valley, over 250 km²', '逾二百五十平方公里之科潘河谷'), 0.022, 780, 'the kingdom of at least 20,000', '至少二万人之王国')],
    QUI: [(1.5, 750, 'estimate', *K('the lower Motagua valley', '莫塔瓜河下游河谷'), 0.016, 750, 'Quiriguá of some 16,000', '约一万六千人之基里瓜')],
    COB: [(2, 600, 'estimate', *K('Coba and its lakes', '科巴及其湖区'), 0.035, 600, 'the early kingdom', '早期王国'),
          (5, 680, 'estimate', *K('Coba with the Yaxuna causeway and north-eastern Yucatán', '科巴并亚舒纳白道与尤卡坦东北部'), 0.06, 680, 'Coba of some 50,000 and its realm', '约五万人之科巴及其领地')],
    CHI: [(30, 1000, 'estimate', *K('north and central Yucatán under Chichen Itza', '奇琴伊察治下之尤卡坦北部与中部'), 0.35, 1000, 'the city of 35,000–50,000 and its hegemony', '三万五千至五万人之城市及其霸权范围')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), m in zip(rows_, MEAS[pid_]):
        a, ay, am, aen, azh, p, py, pen, pzh = m
        assert s <= ay <= e and s <= py <= e, (sid, s, e, ay, py)
        asrc = X2(SRC[pid_], CLIO) if am == 'gis' else SRC[pid_]
        MS(sid, a, ay, am, asrc, aen, azh, p, py, SRC[pid_], pen, pzh)
        OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 8. events (§4a)
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PB)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
ev('Teotihuacan entrada at Tikal', '特奥蒂瓦坎“入侵”蒂卡尔', 'evt.invasion', 378, 378, [(TEO, 'party', ''), (MUT, 'affected', PH_)],
   'Siyaj K\'ahk\' arrived on 16 January 378; Chak Tok Ich\'aak I died the same day and Yax Nuun Ahiin I was enthroned in 379', '西亚赫·卡克于378年1月16日到达；查克·托克·伊查克一世同日而亡，亚克斯·努恩·阿因一世于379年登位', MS_)
ev('Monte Albán\'s conquest of the Cañada de Cuicatlán', '阿尔班山征服奎卡特兰峡谷', 'evt.invasion', -100, -100, [(MAB, 'party', PH_)],
   'Monte Albán "sent warriors into the Cuicatlán area to conquer a less-well-organized polity" and used it as a tributary province (Monte Albán II; Flannery and Marcus)',
   '阿尔班山“遣武士入奎卡特兰地区，征服一组织较松散之政体”，用作纳贡之省（阿尔班山第二期；弗兰纳里与马库斯）', TC_, start_precision=CA, end_precision=CA, certainty=DP)
ev('Founding of the Copán dynasty', '科潘王朝之建立', 'evt.succession', 426, 426, [(COP, 'party', ST_)],
   'K\'uk\' Mo\' Ajaw took the k\'awiil scepter (5–6 September 426) and arrived at Copán in February 427 (Altar Q)', '库克·莫·阿哈乌执卡维尔权杖（426年9月5—6日），427年2月至科潘（Q号祭坛）', MS_)
ev('Great Fire of Teotihuacan', '特奥蒂瓦坎大火', 'evt.revolt', 550, 550, [(TEO, 'affected', EN_)],
   'The elite complexes of the Street of the Dead burned and their sculptures broken (c. 550–570); internal strife is the usual reading', '亡灵大道之精英建筑群被焚、雕像被毁（约550—570年）；通常解读为内乱', TC_, start_precision=CA, end_precision=CA, certainty=DP)
ev('Defeat of Tikal in 562', '562年蒂卡尔之败', 'evt.war', 562, 562, [(MUT, 'affected', PH_), (CAR, 'party', ''), (KAA, 'party', '')],
   'Wak Chan K\'awiil of Tikal was defeated in a "star war" recorded at Caracol (Altar 21), waged with the Kaan king', '蒂卡尔之瓦克·昌·卡维尔于卡拉科尔所载之“星战”中败北（21号祭坛），战事与卡安王共同进行', MS_)
ev('Kaan sacks of Palenque', '卡安劫掠帕伦克', 'evt.invasion', 599, 611, [(KAA, 'party', ''), (PAL, 'affected', '')],
   'Uk\'ay Kaan\'s armies sacked Palenque on 21 April 599 and 4 April 611', '乌卡伊·卡安之军于599年4月21日与611年4月4日两掠帕伦克', MS_)
ev('Caracol–Naranjo war', '卡拉科尔—纳兰霍战争', 'evt.war', 626, 631, [(CAR, 'party', ''), (KAA, 'party', ''), (NAR, 'affected', PH_)],
   'K\'an II of Caracol, coordinating with Kaan, defeated Naranjo; K\'uxaj Chan K\'inich died in 631', '卡拉科尔之坎二世与卡安协同击败纳兰霍；库沙赫·昌·基尼奇卒于631年', MS_)
ev('Dos Pilas\'s break with Tikal', '多斯皮拉斯与蒂卡尔决裂', 'evt.independence', 648, 648, [(DPI, 'party', ST_), (MUT, 'affected', ''), (KAA, 'party', '')],
   'After Calakmul\'s attack B\'alaj Chan K\'awiil defeated Tikal\'s forces and went over to Kaan', '卡拉克穆尔进攻后巴拉赫·昌·卡维尔击败蒂卡尔之军，转投卡安', MS_)
ev('Kaan conquest of Tikal', '卡安征服蒂卡尔', 'evt.invasion', 657, 657, [(KAA, 'party', ''), (MUT, 'affected', '')],
   'Yuknoom Ch\'een II drove Nuun Ujol Chaak from Tikal', '尤克努姆·琴二世将努恩·乌霍尔·查克逐出蒂卡尔', MS_)
ev('Naranjo\'s war against Caracol', '纳兰霍对卡拉科尔之战', 'evt.war', 680, 680, [(NAR, 'party', ''), (CAR, 'affected', PH_)],
   'K\'ahk\' Xiiw Chan Chaahk\'s "star war" against Caracol, which began Caracol\'s epigraphic hiatus', '卡克·希乌·昌·查克对卡拉科尔之“星战”，卡拉科尔铭文中断由此开始', MS_)
ev('Tikal\'s victory over Calakmul', '蒂卡尔胜卡拉克穆尔', 'evt.battle', 695, 695, [(MUT, 'party', ''), (KAA, 'affected', '')],
   'Jasaw Chan K\'awiil I defeated Yuknoom Yich\'aak K\'ahk\' (5 August 695)', '哈萨乌·昌·卡维尔一世击败尤克努姆·伊查克·卡克（695年8月5日）', MS_)
ev('Toniná\'s capture of K\'an Joy Chitam II', '托尼纳俘坎·霍伊·奇坦二世', 'evt.battle', 711, 711, [(TON, 'party', ''), (PAL, 'affected', '')],
   'K\'inich B\'aaknal Chaak\'s Toniná captured the Palenque king (Monument 122)', '基尼奇·巴克纳尔·查克之托尼纳俘获帕伦克王（122号纪念碑）', MS_)
ev('Tikal\'s victory of 736 over Calakmul', '736年蒂卡尔胜卡拉克穆尔', 'evt.war', 736, 736, [(MUT, 'party', ''), (KAA, 'affected', PH_)],
   'Yik\'in Chan K\'awiil defeated Calakmul; the end of Kaan\'s hegemony', '伊金·昌·卡维尔击败卡拉克穆尔；卡安霸权之终', MS_)
ev('Quiriguá\'s capture of Uaxaclajuun Ub\'aah K\'awiil', '基里瓜俘瓦沙克拉洪·乌巴·卡维尔', 'evt.independence', 738, 738, [(QUI, 'party', ST_), (COP, 'affected', PH_)],
   'Captured on 27 April 738 and beheaded at Quiriguá on 3 May 738; Quiriguá became independent', '738年4月27日被俘，5月3日于基里瓜被斩；基里瓜独立', MS_, start_month='4', start_day='27')
ev('Flight from Dos Pilas', '弃多斯皮拉斯出逃', 'evt.war', 761, 761, [(DPI, 'affected', EN_)],
   'K\'awiil Chan K\'inich was forced to flee Dos Pilas, which was abandoned; the dynasty went on at Aguateca', '卡维尔·昌·基尼奇被迫逃离多斯皮拉斯，城遭废弃；王朝于阿瓜特卡延续', MS_)
ev('Yaxchilan\'s conquest of Piedras Negras', '亚斯奇兰征服彼德拉斯内格拉斯', 'evt.war', 808, 808, [(YAX, 'party', ''), (PNG, 'affected', EN_)],
   'K\'inich Tatb\'u Jol IV captured K\'inich Yat Ahk II (Yaxchilan Lintel 10)', '基尼奇·塔特布·霍尔四世俘基尼奇·亚特·阿克二世（亚斯奇兰10号门楣）', MS_)

# ------------------------------------------------------------------ 9. records (exclusions.csv): D11–D13
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=REG, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S357)', reason_zh=rzh + '（S357）'))
X('Ek\' Balam and Uxmal, Terminal Classic kingdoms of northern Yucatán (Ek\' Balam c. 770–840; Uxmal c. 890–925)', '埃克巴兰与乌斯马尔，尤卡坦北部之终末古典期王国（埃克巴兰约770—840年；乌斯马尔约890—925年）',
  770, 925, CA, CA, 'filter', CHI, MS_,
  'Tested under the I6 row (v1.33) by F3 (S356 C010; S357 D11 a). Ek\' Balam was "the capital of the polity that controlled the region" (Talol) and '
  'at its height under Ukit Kan Le\'k Tok\' (770–797/802), but no other kingdom is shown as its dependant for about 25 years; Uxmal\'s Lord Chak '
  '(Chan Chak K\'ak\'nal Ajaw, dedication of 901) led the Puuc towns for one reign, and the second ruler of I4 is known only as his parent. Under D11 b '
  'Ek\' Balam would be added c. 770–840', '依I6行（v1.33）以F3检验（S356 C010；S357 D11 a）。埃克巴兰为“控制该地区之政体之都”（塔洛尔），乌基特·坎·莱克·托克（770—797/802年）时极盛，'
  '然无其他王国可见为其附庸约二十五年；乌斯马尔之查克王（昌·查克·卡克纳尔·阿哈乌，901年之献祭）仅一代统率普克诸镇，I4所需之第二位统治者仅以其父母身份见载。依D11 b则埃克巴兰'
  '约770—840年列入')
X('Formative and Preclassic centres: San Lorenzo (c. 1400–900 BCE), La Venta (c. 900–400 BCE), El Mirador (c. 300 BCE – 150 CE) and Kaminaljuyu (c. 100 BCE – 200 CE)',
  '形成期与前古典期中心：圣洛伦索（约前1400—前900年）、拉文塔（约前900—前400年）、埃尔米拉多尔（约前300—公元150年）与卡米纳尔胡尤（约前100—公元200年）', -1400, 200, CA, CA, 'non_polity', '', TC_,
  'Tested under tier C, T-C1–T-C7 (S356 C002, C003; S357 D12 a). Each shows a centre over a settlement hierarchy and monuments (the colossal heads and '
  'thrones of San Lorenzo, "the first Olmec site that demonstrates state level complexity"; La Venta\'s Complex A and Great Pyramid; El Mirador\'s '
  'La Danta and the causeways to Nakbe and El Tintal; Kaminaljuyu\'s Miraflores sculpture and royal tombs), but none shows central administration '
  '(T-C4) in the way the Monte Albán conquest slabs or the Teotihuacan grid do, and the chiefdom and state readings of the Olmec centres are still '
  'argued. Recorded with the cultures of X1568. Under D12 b San Lorenzo (c. 1400–900 BCE) and El Mirador (c. 300 BCE – 150 CE) would be added',
  '依证据等级C之T-C1—T-C7检验（S356 C002、C003；S357 D12 a）。各有统辖聚落层级之中心与纪念性建筑（圣洛伦索之巨石头像与王座，“首个显示国家级复杂性之奥尔梅克遗址”；拉文塔之A建筑群与大金字塔；'
  '埃尔米拉多尔之丹塔金字塔与通往纳克贝、埃尔廷塔尔之堤道；卡米纳尔胡尤之米拉弗洛雷斯雕刻与王墓），然无一如阿尔班山征服石板或特奥蒂瓦坎网格般显示中央管理（T-C4），奥尔梅克诸中心为酋邦'
  '抑或国家仍有争议。与X1568诸文化一并记录。依D12 b则圣洛伦索（约前1400—前900年）与埃尔米拉多尔（约前300—公元150年）列入')
X('Other Classic Maya kingdoms with emblem glyphs (El Perú-Waka\', La Corona, Motul de San José, Cancuén, Machaquila, Ucanal, Seibal, Aguateca, '
  'Tamarindito, Xultun, Holmul, Naachtun, Uaxactun, Yaxha, Bonampak, Lacanha, Sak Tz\'i\', Pomona, Tortuguero, Comalcalco, Moral-Reforma, Pusilha, '
  'Nim Li Punit, Altun Ha, Lamanai, Río Azul, El Zotz, Dzibilchaltun, Edzná, Itzimté and the others)',
  '其他有徽章字之古典玛雅王国（埃尔佩鲁—瓦卡、拉科罗纳、莫图尔德圣何塞、坎昆、马查基拉、乌卡纳尔、塞巴尔、阿瓜特卡、塔马林迪托、舒尔通、奥尔穆尔、纳赫通、瓦夏克通、亚克萨、博南帕克、拉坎哈、'
  '萨克齐、波莫纳、托尔图格罗、科马尔卡尔科、莫拉尔—雷福尔马、普西尔哈、尼姆利普尼特、阿尔屯哈、拉马奈、里奥阿苏尔、埃尔索茨、齐维尔查尔通、埃德斯纳、伊齐姆特等）', 250, 950, CA, CA, 'filter', KAA, MS_,
  'Checked for F3 under the I6 row "Classic Maya" (v1.33; S356 C006; S357 D13). Most were vassals of Kaan or Tikal (El Perú, La Corona, Holmul and '
  'Uxul under Kaan; Uaxactun under Tikal) or of their neighbours (Bonampak and Lacanha under Yaxchilan; Machaquila and Tamarindito under Dos '
  'Pilas). The borderline cases are Tortuguero under B\'ahlam Ajaw (644–679), whose conquests of Comalcalco and the Tabasco plain lasted one reign, '
  'Cancuén after 761 (one reign over Machaquila) and Ucanal under Papmalil (9th century, a short Terminal Classic hegemony): none holds other '
  'kingdoms as dependants for about 25 years on present evidence. Aguateca is the twin capital of Dos Pilas (see its span note: the nominal end)',
  '依I6“古典玛雅”行（v1.33；S356 C006；S357 D13）检验F3。多数为卡安或蒂卡尔之附庸（埃尔佩鲁、拉科罗纳、奥尔穆尔与乌苏尔属卡安；瓦夏克通属蒂卡尔），或其邻国之附庸（博南帕克与拉坎哈属亚斯奇兰；'
  '马查基拉与塔马林迪托属多斯皮拉斯）。边缘案例为巴兰·阿哈乌（644—679年）治下之托尔图格罗，其对科马尔卡尔科与塔巴斯科平原之征服仅持续一代；761年后之坎昆（一代统辖马查基拉）；'
  '帕普马利尔治下之乌卡纳尔（9世纪，短暂之终末古典期霸权）：依现有证据均未以其他王国为附庸约二十五年。阿瓜特卡为多斯皮拉斯之双都（见其存续注释：名义终止）')

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21; the A7 screen, S356)
MCS = ('Cliopatria maps the Classic Maya lowlands as one entity (−247 to 849); no single-city entity', 'Cliopatria将古典期玛雅低地作为一个实体（前247年至849年），无单个城邦实体')
for pid_ in [CAR, NAR, DPI, YAX, PNG, PAL, TON, COP, QUI, COB]:
    d.set_crosswalk(pid_, 'Mayan City-States', relation='part', wikidata='Q28567', source=CLIO, note_en=MCS[0], note_zh=MCS[1])
for pid_, nen, nzh in [(CAR, 'The kingdom\'s last decade (850–859) falls in Cliopatria\'s later entity', '该王国最后十年（850—859年）属Cliopatria之后期实体'),
                       (TON, 'Toniná\'s last decades (850–909) fall in Cliopatria\'s later entity', '托尼纳最后数十年（850—909年）属Cliopatria之后期实体'),
                       (CHI, 'Chichen Itza lies within Cliopatria\'s later lowland entity (850–1546)', '奇琴伊察属Cliopatria之后期低地实体（850—1546年）')]:
    d.set_crosswalk(pid_, 'Later Mayan City-States', relation='part', wikidata='Q28567', source=CLIO, note_en=nen, note_zh=nzh)
d.set_crosswalk(TEO, 'Teotihuacan', relation='same', wikidata='Q172613', source=CLIO,
                note_en='The layer −50 to 704 (peak 5.7 thousand km²); the data has c. 100 BCE – c. 550 (date_check: start 50 years earlier, end 154 years earlier)',
                note_zh='图层前50—704年（峰值5.7千平方公里）；本数据作约前100—约550年（date_check：起始早50年，终止早154年）')
d.set_crosswalk(MAB, 'Zapotec Civilization', relation='same', wikidata='Q844750', source=CLIO,
                note_en='The layer −500 to 895 (peak 69.8 thousand km²; Seshat Monte Albán I–IIIb/IV) is this polity; the data ends c. 800 (date_check: end 95 years earlier)',
                note_zh='图层前500—895年（峰值69.8千平方公里；Seshat阿尔班山第一期至第三期B/第四期）即本政体；本数据约800年止（date_check：终止早95年）')

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = g('C', 'Limited evidence; archaeology only.', '证据有限；仅有考古证据。')
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
ME = g('C', 'Maize farming, markets and tribute.', '玉米农业、集市与贡赋。')
MW = g('C', 'Raids and captive-taking wars.', '劫掠与俘虏之战。')
MC = g('B', 'Stelae, writing and royal art.', '石碑、文字与王室艺术。')
MT = g('B', 'Stone architecture and the Long Count.', '石构建筑与长纪历。')
KG = g('C', 'Divine kingship with a small court.', '神圣王权与小宫廷。')
SO = g('C', 'Nobles over commoner farmers.', '贵族统治平民农夫。')
RT = {
  MUT: [CC(ME, OR, g('C', 'Early royal tombs and stelae.', '早期王墓与石碑。'), OR, KG, SO),
        CC(g('B', 'Hub of lowland exchange.', '低地交换之枢纽。'), g('A', 'Hegemon of the Early Classic Petén.', '早古典期佩滕之霸主。'), MC, MT, g('B', 'A kingdom ruling vassal cities.', '统辖附庸城邦之王国。'), SO),
        CC(ME, g('C', 'Defeated in 562 and 657.', '562年与657年两败。'), g('C', 'A monumental hiatus.', '纪念碑中断。'), OR, KG, SO),
        CC(g('B', 'Large city and reservoirs.', '大城与水库。'), g('B', 'Defeated Calakmul in 695 and 736.', '695与736年胜卡拉克穆尔。'), g('A', 'Temples I–VI and twin-pyramid groups.', '一至六号神庙与双金字塔群。'), MT,
           g('B', 'Restored hegemony over the Petén.', '恢复对佩滕之霸权。'), SO)],
  KAA: [CC(ME, MW, MC, MT, KG, SO),
        CC(g('B', 'Tribute from allied and vassal kings.', '来自盟邦与附庸诸王之贡赋。'), g('A', 'Defeated Tikal and sacked Palenque.', '败蒂卡尔，掠帕伦克。'), MC, MT, g('B', 'A network of vassal kings.', '附庸诸王之网络。'), SO),
        CC(g('B', 'Tribute from a wide hegemony.', '广大霸权之贡赋。'), g('A', 'Conquered Tikal in 657.', '657年征服蒂卡尔。'), g('A', 'Calakmul\'s great pyramids and codex style.', '卡拉克穆尔之大金字塔与抄本风格。'), MT,
           g('A', 'Overlord of the lowland kings.', '低地诸王之宗主。'), SO),
        CC(ME, g('C', 'Lost its wars with Tikal.', '败于蒂卡尔。'), g('C', 'Fewer and poorer monuments.', '纪念碑渐少而简陋。'), OR, KG, SO)],
  TEO: [CC(g('A', 'Obsidian industry and wide trade.', '黑曜石工业与远程贸易。'), g('B', 'Reach to Tikal and Copán.', '影响远及蒂卡尔与科潘。'), g('A', 'Murals and the Feathered Serpent cult.', '壁画与羽蛇崇拜。'),
           g('A', 'Planned grid of apartment compounds.', '公寓院落之网格规划。'), g('B', 'Collective rule of a great city.', '大城之集体统治。'), g('B', 'Multi-ethnic barrios in compounds.', '院落中之多民族街区。'))],
  MAB: [CC(OR, g('C', 'Conflict with Tilcajete.', '与蒂尔卡赫特之冲突。'), g('B', 'The Danzantes of Building L.', 'L号建筑之“舞者”。'), OR, LE, LE),
        CC(g('B', 'Tribute from conquered provinces.', '来自所征服省份之贡赋。'), g('B', 'Conquests named on Building J.', 'J号建筑所载之征服。'), g('B', 'Early writing, palaces and tombs.', '早期文字、宫殿与墓葬。'), OR,
           g('B', 'An expansionist conquest state.', '扩张之征服国家。'), LE)],
  CAR: [CC(ME, MW, MC, MT, KG, SO),
        CC(g('B', 'Terraced fields and causeways.', '梯田与堤道。'), g('A', 'Defeated Tikal and conquered Naranjo.', '败蒂卡尔，征服纳兰霍。'), MC, g('B', 'Causeways and terracing on a large scale.', '大规模之堤道与梯田。'),
           g('B', 'A kingdom with vassal centres.', '有附庸中心之王国。'), g('B', 'Broad prosperity in the suburbs.', '郊区普遍富足。')),
        CC(ME, g('C', 'Defeated in 680; later revival.', '680年战败；后复兴。'), g('C', 'A hiatus, then new monuments.', '中断后复有新碑。'), MT, KG, SO)],
  NAR: [CC(ME, MW, MC, MT, KG, SO),
        CC(ME, g('D', 'Conquered in 631.', '631年被征服。'), g('C', 'Few monuments.', '纪念碑稀少。'), OR, g('C', 'A defeated and refounded court.', '战败后重建之宫廷。'), SO),
        CC(ME, g('B', 'K\'ak\' Tiliw\'s many conquests.', '卡克·蒂利乌之多次征服。'), MC, MT, KG, SO)],
  DPI: [CC(ME, g('B', 'Wars with Tikal as Kaan\'s ally.', '作为卡安盟友对蒂卡尔作战。'), MC, MT, KG, SO),
        CC(ME, g('B', 'Conquered the Pasión towns.', '征服帕西翁河诸镇。'), MC, g('C', 'Hasty walls and twin capitals.', '仓促之城墙与双都。'), g('B', 'A small predatory hegemony.', '小型掠夺性霸权。'), SO)],
  YAX: [CC(ME, MW, MC, MT, KG, SO),
        CC(ME, g('B', 'Wars on the Usumacinta.', '乌苏马辛塔河上之战。'), g('A', 'The carved lintels of Shield Jaguar.', '盾美洲豹之雕刻门楣。'), MT, g('B', 'Sajal lords in its provinces.', '各辖区之萨哈尔领主。'), SO),
        CC(ME, g('B', 'Captured the Piedras Negras king.', '俘彼德拉斯内格拉斯王。'), MC, MT, KG, SO)],
  PNG: [CC(ME, MW, MC, MT, KG, SO),
        CC(ME, g('B', 'Defeated Palenque in 628.', '628年胜帕伦克。'), MC, MT, KG, SO),
        CC(ME, MW, g('A', 'Accession stelae and Throne 1.', '即位石碑与一号王座。'), MT, KG, SO)],
  PAL: [CC(ME, g('D', 'Sacked twice by Kaan.', '两度为卡安所掠。'), MC, MT, KG, SO),
        CC(g('B', 'Aqueducts and a rich court.', '引水渠与富庶之宫廷。'), MW, g('S', 'Pakal\'s tomb and the Cross Group texts.', '帕卡尔之墓与十字建筑群文献。'), g('B', 'Aqueducts and corbelled palaces.', '引水渠与叠涩拱宫殿。'), KG, SO),
        CC(ME, g('C', 'Its king captured in 711.', '711年其王被俘。'), MC, MT, KG, SO)],
  TON: [CC(ME, MW, MC, MT, KG, SO),
        CC(ME, g('B', 'Dominant city of the west.', '西部之主导城市。'), g('B', 'Captive sculpture and the acropolis.', '俘虏雕刻与卫城。'), MT, KG, SO),
        CC(ME, MW, MC, MT, KG, SO)],
  COP: [CC(ME, OR, MC, MT, KG, SO),
        CC(ME, OR, g('A', 'The stelae and ballcourt of 18 Rabbit.', '十八兔之石碑与球场。'), MT, g('B', 'Overlord of Quiriguá.', '基里瓜之宗主。'), SO),
        CC(ME, g('D', 'Its king beheaded by a vassal.', '其王为附庸所斩。'), g('A', 'The Hieroglyphic Stairway and Altar Q.', '象形文字阶梯与Q号祭坛。'), MT, KG, SO)],
  QUI: [CC(g('B', 'Jade and obsidian trade on the Motagua.', '莫塔瓜河上之玉与黑曜石贸易。'), g('B', 'Captured the Copán king.', '俘科潘王。'), g('A', 'The tallest Maya stelae and zoomorphs.', '最高之玛雅石碑与兽形石。'), MT, KG, SO)],
  COB: [CC(ME, MW, MC, MT, KG, SO),
        CC(g('B', 'Lakes, farmland and trade routes.', '湖泊、农田与商路。'), MW, MC, g('A', 'Sacbe 1 of over 100 km.', '逾百公里之1号白道。'), g('B', 'Hegemony over north-east Yucatán.', '尤卡坦东北部之霸权。'), SO)],
  CHI: [CC(g('A', 'Maritime trade through Isla Cerritos.', '经伊斯拉塞里托斯之海上贸易。'), g('B', 'Conquered cities of northern Yucatán.', '征服尤卡坦北部诸城。'),
           g('A', 'The Castillo and the Great Ballcourt.', '城堡金字塔与大球场。'), g('B', 'Colonnades and large masonry halls.', '柱廊与大型石砌厅堂。'), g('B', 'Regional capital, perhaps a council.', '区域都城，或为议会共治。'), SO)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if pid_ in NEWP:
        d.delete_rating(pid_, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=SRC[pid_])

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))
assert NEWP == ['P02431', 'P02432', 'P02433', 'P02434', 'P02435', 'P02436', 'P02437', 'P02438', 'P02439', 'P02440', 'P02441', 'P02442', 'P02443'], NEWP
assert XS == ['X1575', 'X1576', 'X1577'], XS

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: (int(q['start']), int(q['end'] or 2026)))])
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS)
