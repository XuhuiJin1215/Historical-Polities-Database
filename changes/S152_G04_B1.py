"""S152 — S3-G04-B1: the Indus centres and the Gangetic states to the Kanvas. PROPOSED 2026-11-14.
Report notes/sessions/2026-11-14-S152-G04-B1.md. Template: changes/S150_G03_B3.py. South Asia Rules R1–R7 a (standards v1.49).

Batch: Kosala (P00079), Kāśī (P00054), Anga (P00035), Vajji (P00084), Malla (P00080), Vatsa (P00081), the Haryanka (P00087),
Shaishunaga (P00092), Nanda (P00102), Maurya (P00105), Shunga (P00128) and Kanva (P00138) dynasties. Adds (R5 a): Mohenjo-daro,
Harappa, Dholavira; Rakhigarhi by switch D2. Record: Ganweriwala (i4, R5 a). No administrations (W10): the batch's land passes
from polity to polity, and no polity follows the Indus centres.

Switches (recommendation first; see the report):
  D1 Mahājanapada spans: 'a' start at the earliest datable record of a king, end at the conquest dated in the data's
                  (Mahāvaṃsa) chronology: Anga c. 700–545, Kāśī c. 700–600, Vatsa c. 600–425, Malla c. 600–468, Kosala
                  c. 650–465 | 'b' ends only (the legacy starts −1100, −1000, −650, −650 kept).
  D2 Rakhigarhi:  'a' add as a fourth Indus centre-state (R5 a: hierarchy, fortification and granary, seals and weights shown)
                  | 'b' record i4 (the citadel and the public character of the granary are not established).
  D3 Indus areas: 'a' Kenoyer's city domains (100,000–170,000 km² each; Area C) | 'b' the immediate hinterland of each city
                  (about 15–25 thousand km², the Liangzhu practice; Area D).
  D4 Tiers:       'a' Haryanka, Shaishunaga and Nanda tier A → B by the midpoint test (no contemporary record before the
                  Greek reports of 326 BCE and the Ashokan edicts) | 'b' keep tier A.

Run from the repo root:  python changes/S152_G04_B1.py   then  python scripts/validate.py
"""
import os, sys, csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4')
SW = {k: os.environ.get(f'S152_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S152')
DATE = '2026-11-14'
W = 'enwiki'
SA = 'reg.south_asia'
KOS, KAS, ANG, VAJ, MAL, VAT, HAR, SHA, NAN, MAU, SHU, KAN = ('P00079', 'P00054', 'P00035', 'P00084', 'P00080', 'P00081',
                                                            'P00087', 'P00092', 'P00102', 'P00105', 'P00128', 'P00138')
LEGACY12 = (KOS, KAS, ANG, VAJ, MAL, VAT, HAR, SHA, NAN, MAU, SHU, KAN)
MJP = (KOS, KAS, ANG, VAJ, MAL, VAT)
ACH, MACED, SEL, IGK, KAL, SAT, AVA = 'P00085', 'P00078', 'P00106', 'P00125', 'P00132', 'P00134', 'P00075'

# ------------------------------------------------------------------ sources
for args in [
        ('kenoyer1997', 'J. M. Kenoyer, "Early City-States in South Asia: Comparing the Harappan Phase and the Early Historic Period", in D. L. Nichols and T. H. Charlton (eds), The Archaeology of City-States (1997); and Ancient Cities of the Indus Valley Civilization (1998) (read through web extracts)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7643715/', DATE,
         'Read through web extracts (a copy of the chapter; an open-access 2020 article summarising it): five large cities of the mature Harappan phase (Mohenjo-daro, Harappa, Ganweriwala, Rakhigarhi, Dholavira), each dominating a region of about 100,000–170,000 km², interpreted as separate city-states sharing script, weights and seals'),
        ('raychaudhuri1972', 'H. Raychaudhuri, Political History of Ancient India (University of Calcutta; read in the 1950 edition at jainqq.org and through search extracts)', 'https://jainqq.org/explore/032292/135', DATE,
         'Read: Kāśī the leading kingdom before the Buddha, then absorbed by Kosala; Kosala a mighty kingdom of the 6th–5th centuries BCE whose rivalry with Magadha ended in its absorption; Para Āṭṇāra Hairaṇyanābha, the Kosalan king of the Śatapatha Brāhmaṇa gāthā, placed in the 6th century BCE; Anga annexed by Magadha; the Malla territory finally annexed to Magadha and part of the Maurya Empire by the 3rd century BCE; Bimbisāra\'s Kāsi village (pp. 97–106, 128, 193, 201–206)'),
        ('kosambi1952', 'D. D. Kosambi, "Ancient Kosala and Magadha", Journal of the Bombay Branch of the Royal Asiatic Society 27 (1952) (read at jainqq.org through a search extract)', 'https://jainqq.org/explore/269365/12', DATE,
         'Read through a search extract: the Mallas were not under Pasenadi; it is likely that Kosala was annexed to Magadha either by Ajātaśatru, after settling the Licchavi problem, or by his immediate successor'),
        ('eggeling_sb', 'J. Eggeling (trans.), The Śatapatha-Brāhmaṇa, part V (Sacred Books of the East 44, 1900), XIII.5.4.4 (read at jainqq.org)', 'https://jainqq.org/pagetext/Satapatha_Bramhana_Part_03/007679/2174', DATE,
         'Read: "Aṭṇāra\'s son, the Kausalya Para, Hairaṇyanābha, caused a horse, meet for sacrifice, to be bound" (the Kosalan king of the horse-sacrifice gāthā)'),
        ('wisdomlib_kaushambi', 'Wisdom Library, "A Historical Study of Kaushambi" (essay; search extract)', 'https://www.wisdomlib.org/history/essay/kaushambi-historical-study/d/doc1239610.html', DATE,
         'Read through a search extract: Avanti, Kosala and Vatsa surmised to have kept their independence for about a century after the Buddha\'s death (an older view, cited for the range of dates)')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
T_C = ('Evidence tier C (I4 v1.24): ', '证据等级C（I4 v1.24）：')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (places; coordinates and QIDs from the enwiki API)
for pid_, lat, lon, qid in [('place.pataliputra', '25.6125', '85.128', 'Q389755'), ('place.rajagriha', '25.03', '85.42', 'Q863683'),
                            ('place.shravasti', '27.517', '82.051', 'Q2594448')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S152)')
for pid_, title in [('place.champa', 'Champapuri'), ('place.kasi', 'Varanasi'), ('place.vaishali', 'Vaishali (ancient city)'), ('place.kushinagar', 'Kushinagar')]:
    d.request_wikidata('places', pid_, title)
PLACES = [('place.mohenjo_daro', 'Mohenjo-daro', '摩亨佐-达罗', 'Mohenjo-daro', '摩亨佐-达罗', 'PAK', '27.329', '68.139', 'Q5725', 'The largest city of the southern Indus domain (Sindh), with the Citadel mound and the Great Bath', '印度河南部地区（信德）最大城市，有卫城土丘与大浴池'),
          ('place.harappa', 'Harappa', '哈拉帕', 'Harappa', '哈拉帕', 'PAK', '30.629', '72.864', 'Q185562', 'The city of the Punjab domain on the old course of the Ravi', '旁遮普地区之城市，位于拉维河故道'),
          ('place.dholavira', 'Dholavira', '朵拉维拉', 'Dholavira (Khadir Bet)', '朵拉维拉（卡迪尔岛）', 'IND', '23.889', '70.214', 'Q9468', 'The walled city on Khadir Bet in the Rann of Kutch, with citadel, middle and lower towns and stone reservoirs', '卡奇沼泽卡迪尔岛上之城，分卫城、中城、下城，并有石砌水库'),
          ('place.vidisha', 'Vidisha', '毗底沙', 'Vidisha (Besnagar)', '毗底沙（贝斯那加尔）', 'IND', '23.53', '77.82', 'Q1637471', 'Besnagar, seat of the Shunga viceroys and later kings, site of the Heliodorus pillar', '贝斯那加尔，巽伽总督及后期诸王驻地，赫利奥多罗斯柱所在')]
if A2:
    PLACES.append(('place.rakhigarhi', 'Rakhigarhi', '拉吉加里', 'Rakhigarhi', '拉吉加里', 'IND', '29.293', '76.114', 'Q3418050', 'The largest Ghaggar–Hakra city of the mature Harappan phase, in Haryana', '成熟哈拉帕期加格尔—哈克拉河流域最大城市，在哈里亚纳'))
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in PLACES:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
d.set_term('places', 'place.kosambi', en='Kauśāmbī', zh='憍赏弥', modern_en='Kosam', modern_zh='科萨姆', note_en='Capital of Vatsa on the Yamunā', note_zh='跋蹉国都城，在亚穆纳河畔',
           source=W, reason='unused legacy term named and described for Vatsa (S152)')
d.request_wikidata('places', 'place.kosambi', 'Kaushambi')

# ------------------------------------------------------------------ 1. adds: the Indus centre-states (R5 a, standards v1.49)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': SA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
IVC_C = ('No readable contemporary record (the Indus script is undeciphered; T-C7); ', '无可释读之同时代记载（印度河文字未破译；T-C7）；')
INDUS = [
    ('mohenjo', 'Mohenjo-daro', '摩亨佐-达罗', 'PAK', 'Mohenjo-daro', 'Q5725', 'place.mohenjo_daro', -2500, -1900, 'C002',
     ('the city-state of Mohenjo-daro in Sindh, the centre of Kenoyer\'s southern domain of the mature Harappan phase; counted from the building of the city (c. 2500 BCE, enwiki) to the end of the urban phase (c. 1900 BCE), after which the city declined and was abandoned by c. 1700 BCE.',
      '信德摩亨佐-达罗城邦，成熟哈拉帕期凯诺耶所划南部地区之中心；自建城（约前2500年，英文维基）起算，至城市阶段结束（约前1900年）止，此后城市衰落，约前1700年废弃。'),
     ('hierarchy: the largest settlement of the Indus plain in Sindh, above towns and villages; monuments: the Citadel mound (about 12 m high) with the Great Bath, the "Great Hall" and assembly halls, within a planned city of about 300 ha with covered drains and wells; administration: seals and sealings, the standard Indus weights and balance scales.',
      '聚落层级：信德印度河平原最大聚落，居城镇与村落之上；纪念性建筑：约12米高之卫城土丘，上有大浴池、“大厅”与会堂，城市经规划，约300公顷，有加盖排水沟与水井；中央管理：印章与封泥、标准印度河砝码与天平。')),
    ('harappa', 'Harappa', '哈拉帕', 'PAK', 'Harappa', 'Q185562', 'place.harappa', -2600, -1900, 'C003',
     ('the city-state of Harappa on the old course of the Ravi, the centre of Kenoyer\'s Punjab domain; counted over the mature Harappan phase (c. 2600–1900 BCE), when the city reached about 150 ha.',
      '拉维河故道旁之哈拉帕城邦，凯诺耶所划旁遮普地区之中心；以成熟哈拉帕期（约前2600—前1900年）计，时城市达约150公顷。'),
     ('hierarchy: the principal city of the Punjab plain, above towns and villages; monuments: walled mounds AB, E and F with gateways, the so-called granary (a great hall) and craft quarters; administration: seals and inscribed objects (350 in the 1926–27 season alone), standard weights.',
      '聚落层级：旁遮普平原首要城市，居城镇与村落之上；纪念性建筑：AB、E、F诸围墙土丘及城门，所谓粮仓（大型建筑）与手工业区；中央管理：印章与刻字器物（仅1926—27年度即出土350件），标准砝码。')),
    ('dholavira', 'Dholavira', '朵拉维拉', 'IND', 'Dholavira', 'Q9468', 'place.dholavira', -2600, -1900, 'C004',
     ('the city-state of Dholavira on Khadir Bet in the Rann of Kutch, the centre of the Kutch–Saurashtra domain; counted over the mature Harappan phase (c. 2600–1900 BCE; Stage III of the excavator, the city slowly declining after c. 2100 BCE).',
      '卡奇沼泽卡迪尔岛上之朵拉维拉城邦，卡奇—索拉什特拉地区之中心；以成熟哈拉帕期（约前2600—前1900年；发掘者之第三期，约前2100年后城市渐衰）计。'),
     ('hierarchy: one of the five largest Harappan cities, the principal centre of Kutch; monuments: a fortified citadel, middle and lower towns laid out to a plan within walls of 48 ha, sixteen or more stone-cut reservoirs; administration: seals, weights and the large inscribed signboard at the north gate.',
      '聚落层级：哈拉帕五大城市之一，卡奇之首要中心；纪念性建筑：设防卫城，按规划布局之中城与下城，城墙内48公顷，十六座以上石凿水库；中央管理：印章、砝码与北门之大型铭文招牌。'))]
if A2:
    INDUS.append(('rakhigarhi', 'Rakhigarhi', '拉吉加里', 'IND', 'Rakhigarhi', 'Q3418050', 'place.rakhigarhi', -2600, -1900, 'C005',
     ('the city-state of Rakhigarhi in the Ghaggar plain (Haryana), the centre of Kenoyer\'s Ghaggar–Hakra domain; counted over the mature Harappan phase (c. 2600–1900 BCE), when five integrated mounds covered 80–100 ha or more.',
      '加格尔平原（哈里亚纳）之拉吉加里城邦，凯诺耶所划加格尔—哈克拉地区之中心；以成熟哈拉帕期（约前2600—前1900年）计，时五座相连土丘占地80至100公顷以上。'),
     ('hierarchy: the largest town and regional trade centre of the Ghaggar–Hakra plain, surrounded by smaller sites (Farmana, Banawali and others); monuments: fortification walls, mud-brick platforms and a mud-brick granary of the mature phase, probably public; administration: stamp seals and chert weights of the standard Indus system.',
      '聚落层级：加格尔—哈克拉平原最大城镇与区域贸易中心，周围有法尔马纳、巴纳瓦利等较小遗址；纪念性建筑：城墙、泥砖台基与成熟期泥砖粮仓，或属公共性质；中央管理：印章与标准印度河体系之燧石砝码。')))
NEW = []
for key, en, zh, cc, wk, q, seat, s0, e0, cand, (wen, wzh), (ten, tzh) in INDUS:
    note_en = (f'S3-G04-B1 (S152), S151 {cand} (R5 a, standards v1.49' + ('; S152 D2 a' if key == 'rakhigarhi' else '') + f'): {wen} '
               'The literature identifies individual centre-states in the mature Harappan phase (Kenoyer 1997, 1998: five cities each dominating a region); named after the city (T-C2), the civilisation\'s name is an alternative name. '
               + T_C[0] + IVC_C[0] + ten)
    note_zh = (f'S3-G04-B1（S152），S151 {cand}（R5 a，标准v1.49' + ('；S152 D2 a' if key == 'rakhigarhi' else '') + f'）：{wzh}'
               '学界认为成熟哈拉帕期有各自独立之中心城邦（凯诺耶1997、1998年：五城各领一区）；以城市命名（T-C2），文明名为别名。'
               + T_C[1] + IVC_C[1] + tzh)
    pid = add(key, {'evidence_tier': 'C', 'present_day_codes': cc, 'name_en': en, 'name_zh': zh, 'enwiki': wk, 'wikidata': q},
              [{'start': s0, 'end': e0, 'start_precision': 'century', 'end_precision': 'century', 'certainty': 'disputed', 'source': 'enwiki;kenoyer1997',
                'note_en': note_en, 'note_zh': note_zh}],
              [P(s0, e0, f'{en} city-state', f'{zh}城邦',
                 f'The whole polity: the planned city and its domain in the mature Harappan phase, from c. {-s0} BCE until the end of the urban phase (c. 1900 BCE).',
                 f'政权全期：成熟哈拉帕期之规划城市及其地区，自约前{-s0}年起，至城市阶段结束（约前1900年）止。')],
              'enwiki;kenoyer1997', f'S3-G04-B1 (S152): S151 {cand} added under R5 a')
    d.add_name(pid, 'alternative', 'Indus Valley Civilisation', '印度河流域文明', source=W, note_en='The archaeological civilisation (T-C2); also the Harappan civilisation', note_zh='考古学文明名（T-C2）；亦称哈拉帕文明')
    d.add_attribute(pid, 'capital', seat, 'seat', start=s0, end=e0, is_primary='true', source='enwiki;kenoyer1997', start_precision='century', end_precision='century', certainty='probable')
    NEW.append(pid)
MOH, HRP, DHO = NEW[0], NEW[1], NEW[2]
RAK = NEW[3] if A2 else None
B1 = list(LEGACY12) + NEW

# ------------------------------------------------------------------ 2. names and polity fields
for pid, en_, q in [(KOS, 'Kosala', 'Q756854'), (KAS, 'Kāśī (kingdom)', 'Q12660335'), (ANG, 'Anga', 'Q1155818'), (VAJ, 'Vajjika League', 'Q605199'),
                    (MAL, 'Malla (tribe)', 'Q1376303'), (VAT, 'Vatsa', 'Q1331184'), (HAR, 'Haryanka dynasty', 'Q12459974'),
                    (SHA, 'Shaishunaga dynasty', 'Q972165'), (NAN, 'Nanda Empire', 'Q949268'), (MAU, 'Maurya Empire', 'Q62943'),
                    (SHU, 'Shunga Empire', 'Q651377'), (KAN, 'Kanva dynasty', 'Q784974')]:
    d.set_polity(pid, enwiki=en_, wikidata=q, source=W)
for pid in (KOS, KAS, VAJ, MAL, VAT):   # legendary or wrong founders (Ikshvaku, Kshemaka of Vatsa, "Shaishunaga", "Gaṇasaṅgha", Nicakṣu)
    d.set_polity(pid, founder_en='', founder_zh='', source=W)
d.set_polity(VAJ, present_day_codes='IND;NPL', source=W)
d.set_polity(NAN, present_day_codes='IND;BGD;NPL', source=W)
d.set_polity(MAU, present_day_codes='IND;PAK;BGD;NPL;AFG', source=W)
if A4:
    for pid in (HAR, SHA, NAN):
        d.set_polity(pid, evidence_tier='B', source=W)
NAMES = [(VAJ, 'alternative', 'Vajjika League', '跋耆联盟', 'The confederacy led by the Licchavi republic of Vesālī', '以毗舍离离车共和国为首之联盟'),
         (VAJ, 'alternative', 'Licchavi republic', '离车共和国', 'The leading republic of the league', '联盟之首要共和国'),
         (MAL, 'alternative', 'Malla republics', '末罗诸共和国', 'Two aristocratic republics, of Kusinārā and Pāvā', '拘尸那揭罗与波婆两贵族共和国'),
         (VAT, 'alternative', 'Vamsa', '跋蹉（巴利文Vaṃsa）', 'Pali form', '巴利文形式'),
         (HAR, 'alternative', 'Kingdom of Magadha', '摩揭陀国', 'The kingdom ruled by the house', '该王族所治之国'),
         (SHA, 'alternative', 'Kingdom of Magadha', '摩揭陀国', 'The kingdom ruled by the house', '该王族所治之国'),
         (NAN, 'alternative', 'Nanda dynasty', '难陀王朝', '', ''),
         (MAU, 'alternative', 'Mauryan Empire', '孔雀帝国', '', ''),
         (SHU, 'alternative', 'Shunga dynasty', '巽伽王朝', '', '')]
for pid, typ, en, zh, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. spans (D1, D4; notes restated; nominal years in the standard form)
MJ_S = ('Tier B by the midpoint test: no contemporary written record; the state is known from the late Vedic texts and from the Buddhist and Jain canon, written down centuries later, with the Northern Black Polished Ware towns as archaeological support. ',
        '依中点检验为B级：无同时代文字记载；其国见于晚期吠陀文献及佛教、耆那教经典（成书于数百年后），北方黑色磨光陶城镇为考古佐证。')
def mj(pid, s, e, src, en, zh, cert='disputed'):
    kw = dict(certainty=cert, start_precision='circa', end_precision='circa', source=src, drop_phases=True,
              note_en='S3-G04-B1 (S152): ' + en + ' ' + T_B[0] + MJ_S[0].split(': ', 1)[1].strip(), note_zh='S3-G04-B1（S152）：' + zh + T_B[1] + MJ_S[1].split('：', 1)[1])
    if A1 or s is None:
        d.set_span(pid, 1, **({'start': s} if s is not None else {}), end=e, **kw)
    else:
        d.set_span(pid, 1, end=e, **kw)
mj(KOS, None, -465, 'enwiki;raychaudhuri1972;kosambi1952;eggeling_sb',
   'the Aikṣvāka kingdom of Kosala, with its capital at Śrāvastī (Ayodhyā and Sāketa the other cities), one of the four great powers of northern India in the 6th century BCE. Start c. 650 BCE kept: the Śatapatha Brāhmaṇa (c. 700 BCE, Parpola) names its king Para Āṭṇāra Hairaṇyanābha, whom Raychaudhuri places in the 6th century BCE. Kosala took Kāśī under Kaṃsa shortly before the Buddha; Mahākosala, Pasenadi (Prasenajit) and Viḍūḍabha were the Buddha\'s contemporaries. Ends c. 465 BCE: after Viḍūḍabha\'s war on the Sakyas, Ajātaśatru of Magadha defeated and killed him and annexed Kosala (enwiki), after the Vajjian war (484–468) according to Kosambi, by Ajātaśatru or his immediate successor; the legacy end (c. 450) fell after Ajātaśatru\'s reign in the data\'s chronology.',
   '甘蔗族之拘萨罗王国，都舍卫城（另有阿踰陀与娑枳多），前6世纪北印度四大强国之一。保留约前650年为始：《百道梵书》（约前700年，帕尔波拉）载其王帕拉·阿特纳拉·海拉尼亚那巴，乔度里定其在前6世纪。佛陀前不久，拘萨罗在康沙时取迦尸；大拘萨罗、波斯匿王与毗琉璃王皆与佛陀同时。约前465年终：毗琉璃王攻释迦族之后，摩揭陀阿阇世击杀之并吞拘萨罗（英文维基）；高善必认为在跋耆战争（前484—前468年）之后，由阿阇世或其继任者完成；旧终年（约前450年）按本数据纪年已在阿阇世在位之后。')
mj(KAS, -700, -600, 'enwiki;raychaudhuri1972',
   'the kingdom of Kāśī with its capital at Vārāṇasī, the leading kingdom of the middle Ganges before the Buddha according to the Jātakas. ' + ('Start c. 700 BCE (S152 D1 a): its first kings named in the late Vedic prose, Dhṛtarāṣṭra and Bhadrasena in the Śatapatha Brāhmaṇa (c. 700 BCE) and Ajātaśatru in the Bṛhadāraṇyaka and Kauṣītaki Upaniṣads (7th–6th centuries BCE); the Kāśis are named earlier in the Paippalāda Atharvaveda. Traditional (nominal) start: 877 (King Aśvasena of Kāśī, father of Pārśvanātha, born 877 BCE in the Jain tradition). ' if A1 else 'Start c. 1000 BCE kept (S152 D1 b): the Kāśis are named in the Paippalāda Atharvaveda. ')
   + 'Ends c. 600 BCE: conquered for good by Kaṃsa of Kosala (Barāṇasiggaho, "seizer of Vārāṇasī") shortly before the time of the Buddha, and a part of Kosala under Mahākosala.',
   '迦尸王国，都波罗奈（瓦拉纳西）；据本生经，佛陀以前为恒河中游之首要王国。' + ('约前700年为始（S152 D1 a）：晚期吠陀散文首载其王，《百道梵书》（约前700年）之持国与跋陀罗犀那，《广林奥义书》与《憍尸多基奥义书》（前7—前6世纪）之阿阇世；迦尸人见于更早之《毕钵罗陀阿闼婆吠陀》。传统（名义）起始：877年（耆那教传说中迦尸王马军为巴湿伐那陀之父，后者生于前877年）。' if A1 else '保留约前1000年为始（S152 D1 b）：迦尸人见于《毕钵罗陀阿闼婆吠陀》。')
   + '约前600年终：佛陀以前不久，拘萨罗王康沙（号“取波罗奈者”）将其最终征服，大拘萨罗时为拘萨罗之一部。')
mj(ANG, -700, -545, 'enwiki;raychaudhuri1972',
   'the kingdom of Aṅga with its capital at Campā, a trading port on the Ganges from which merchants sailed to Suvarṇabhūmi. ' + ('Start c. 700 BCE (S152 D1 a): the Aitareya Brāhmaṇa names its consecrated king Aṅga Vairocana and the "world conquest" of an Āṅgeya king; the Aṅgas are named earlier in the Atharvaveda as a people. ' if A1 else 'Start c. 1100 BCE kept (S152 D1 b): the Aṅgas are named in the Atharvaveda. ')
   + 'Under Dadhivāhana (6th century BCE) Aṅga held Magadha for a time. Ends c. 545 BCE: Bimbisāra of Magadha, before or at his accession (544 in the data\'s chronology), defeated and killed King Brahmadatta and made Campā the seat of a Magadhan viceroy (the Magadha–Aṅga war).',
   '鸯伽王国，都瞻波，恒河上之商港，商人自此航往金地。' + ('约前700年为始（S152 D1 a）：《爱达罗氏梵书》载其受灌顶之王鸯伽·毗卢遮那及某鸯伽王之“征服世界”；鸯伽人作为一族见于更早之《阿闼婆吠陀》。' if A1 else '保留约前1100年为始（S152 D1 b）：鸯伽人见于《阿闼婆吠陀》。')
   + '达迪瓦哈纳（前6世纪）时鸯伽一度据有摩揭陀。约前545年终：摩揭陀频毗娑罗于即位前后（本数据纪年为前544年）击杀梵授王，以瞻波为摩揭陀总督驻地（摩揭陀—鸯伽战争）。')
mj(VAJ, None, -468, 'enwiki;raychaudhuri1972',
   'the Vajjika League, a confederacy led by the Licchavi aristocratic republic (gaṇasaṅgha) of Vesālī, with the Videha republic of Mithilā and the Nāyikas as dependencies and the two Malla republics as sovereign members; a council of eighteen, nine of them Licchavis, and the Licchavi army served the league. Start c. 550 BCE kept: the Licchavis replaced the Videha monarchy in the 7th or 6th century BCE. Ends 468 BCE: Ajātaśatru of Magadha declared war in 484 BCE and, with catapults, scythed chariots and intrigue, defeated the league by 468 BCE and annexed Licchavi, Videha and Nāya (the Magadha–Vajji war).',
   '跋耆联盟，以毗舍离离车贵族共和国（伽那僧伽）为首之联盟，弥萨罗之毗提诃共和国与那耶族为其属部，两末罗共和国为有主权之成员；设十八人议会，其中离车九人，离车军即联盟之军。保留约前550年为始：离车于前7或前6世纪取代毗提诃王政。前468年终：摩揭陀阿阇世于前484年宣战，以投石机、镰刀战车与离间之计，至前468年击败联盟，并吞离车、毗提诃与那耶（摩揭陀—跋耆战争）。')
mj(MAL, -600, -468, 'enwiki;raychaudhuri1972',
   'the two aristocratic republics of the Mallas, at Kusinārā and at Pāvā, each governed by an assembly in its santhāgāra and sovereign members of the Vajjika League. ' + ('Start c. 600 BCE (S152 D1 a): first known from the Buddhist canon, which sets the Buddha\'s death at Kusinārā and the division of his relics among the Malla assemblies. ' if A1 else 'Start c. 650 BCE kept (S152 D1 b). ')
   + 'Ends 468 BCE: the Mallas fought on the league\'s side against Ajātaśatru and their territory was annexed to Magadha with the league (enwiki; Raychaudhuri: finally annexed to Magadha, part of the Maurya Empire by the 3rd century BCE); the legacy end (c. 350 BCE) has no source.',
   '末罗两贵族共和国，分据拘尸那揭罗与波婆，各由其议事堂之大会治理，为跋耆联盟中有主权之成员。' + ('约前600年为始（S152 D1 a）：首见于佛教经典，经载佛陀入灭于拘尸那揭罗及末罗诸会分舍利事。' if A1 else '保留约前650年为始（S152 D1 b）。')
   + '前468年终：末罗随联盟抗阿阇世，其地随联盟并入摩揭陀（英文维基；乔度里：最终并入摩揭陀，前3世纪为孔雀帝国之一部）；旧终年（约前350年）无出处。')
mj(VAT, -600, -425, 'enwiki;raychaudhuri1972;wisdomlib_kaushambi',
   'the kingdom of Vatsa (Vaṃsa) with its capital at Kauśāmbī on the Yamunā, ruled by a Bhārata house that traced its descent from the Kurus (Nicakṣu\'s move from Hastināpura is Puranic). ' + ('Start c. 600 BCE (S152 D1 a): the first king of whom definite information survives is Śatānīka II Parantapa, father of Udayana, the Buddha\'s contemporary. ' if A1 else 'Start c. 650 BCE kept (S152 D1 b). ')
   + 'Ends c. 425 BCE: after four successors of Udayana (Puranic list) Vatsa was annexed by Avanti, whose prince Maṇiprabha, great-grandson of Pradyota, ruled at Kauśāmbī; Magadha took it with Avanti under Shishunaga (enwiki; an older view keeps Vatsa independent until the Nandas). The legacy end (c. 250 BCE) fell inside the Maurya Empire.',
   '跋蹉王国（巴利文Vaṃsa），都亚穆纳河畔之憍赏弥，由自称俱卢后裔之婆罗多王族统治（尼遮俱自象城迁都之说出于往世书）。' + ('约前600年为始（S152 D1 a）：首位有确切记载之王为百军二世（舍多尼迦），佛陀同时代人优填王之父。' if A1 else '保留约前650年为始（S152 D1 b）。')
   + '约前425年终：优填王之后四王（往世书列表）后，跋蹉为阿槃提所并，钵罗殊陀之曾孙摩尼钵罗跋以阿槃提王子身份治憍赏弥；幼龙王时摩揭陀连同阿槃提取之（英文维基；旧说认为跋蹉独立至难陀王朝）。旧终年（约前250年）已在孔雀帝国之内。')
TB_HAR = ((T_B if A4 else T_A)[0] + ('no contemporary written record; the house is known from the Buddhist and Jain canon and the Sinhala chronicles (Mahāvaṃsa), written down centuries later.' if A4 else 'tier kept (S152 D4 b).'),
          (T_B if A4 else T_A)[1] + ('无同时代文字记载；其王族见于佛教、耆那教经典与僧伽罗编年史（《大史》），成书于数百年后。' if A4 else '保留原等级（S152 D4 b）。'))
d.set_span(HAR, 1, certainty='disputed', source='enwiki;raychaudhuri1972',
           note_en='S3-G04-B1 (S152): Magadha under the Haryanka house, from the accession of Bimbisāra (544 BCE in the Mahāvaṃsa chronology used by enwiki and the data) to the revolt that put Shishunaga on the throne (413 BCE). Bimbisāra annexed Aṅga and allied himself by marriage with Kosala, Vesālī and Madra; Ajātaśatru took Kosala and the Vajjika League; Udayin moved the capital from Rājagṛha to Pāṭaliputra. The "short chronology" of Sarao and Keay dates Bimbisāra c. 457–405 BCE. ' + TB_HAR[0],
           note_zh='S3-G04-B1（S152）：诃黎王族治下之摩揭陀，自频毗娑罗即位（按英文维基与本数据所用之《大史》纪年为前544年）起，至民变拥立悉输那伽（前413年）止。频毗娑罗吞鸯伽，并与拘萨罗、毗舍离、摩陀罗联姻；阿阇世取拘萨罗与跋耆联盟；优陀夷自王舍城迁都华氏城。萨拉奥与基伊之“短纪年”定频毗娑罗约在前457—前405年。' + TB_HAR[1])
d.set_span(SHA, 1, certainty='disputed', source=W,
           note_en='S3-G04-B1 (S152): Magadha under the house of Shishunaga, an amatya placed on the throne by the people who revolted against the Haryankas (413 BCE), until Mahapadma Nanda killed Mahanandin (345 BCE). Shishunaga ended the Pradyota dynasty of Avanti and annexed Avanti and Vatsa; Kalashoka held the Second Buddhist Council at Vesālī (c. 383 BCE) and fixed the capital at Pāṭaliputra. The Puranas make Bimbisāra a Shaishunaga and give another order of kings. ' + ((T_B[0] + 'no contemporary written record; the house is known from the Puranas and the Sinhala chronicles.') if A4 else (T_A[0] + 'tier kept (S152 D4 b).')),
           note_zh='S3-G04-B1（S152）：悉输那伽王族治下之摩揭陀，悉输那伽本为大臣，民众反诃黎王朝而拥立之（前413年），至摩诃帕德摩·难陀杀摩诃难丁（前345年）止。悉输那伽灭阿槃提之钵罗殊陀王朝，并吞阿槃提与跋蹉；迦罗阿育王于毗舍离召开第二次佛教结集（约前383年），定都华氏城。往世书以频毗娑罗为幼龙王族，所列王序亦异。' + ((T_B[1] + '无同时代文字记载；其王族见于往世书与僧伽罗编年史。') if A4 else (T_A[1] + '保留原等级（S152 D4 b）。')))
d.set_span(NAN, 1, certainty='disputed', source=W,
           note_en='S3-G04-B1 (S152): the Nanda Empire of Magadha, from Mahapadma Nanda\'s seizure of the throne (c. 345 BCE; Habib and Jha c. 344, Upinder Singh 364/345; an astronomical theory 424 BCE) until Chandragupta Maurya took Pāṭaliputra (c. 322 BCE). Mahapadma, "destroyer of all Kshatriyas", conquered the kingdoms of the Gangetic plain and Kalinga; the Greeks reported the large army of Agrammes (Dhana Nanda) beyond the Beas (326 BCE). ' + ((T_B[0] + 'the first contemporary record is the Greek report of 326 BCE, in the second half of the polity\'s years; the Puranas and Jain and Buddhist texts were written later.') if A4 else (T_A[0] + 'tier kept (S152 D4 b).')),
           note_zh='S3-G04-B1（S152）：摩揭陀难陀王朝，自摩诃帕德摩·难陀夺位（约前345年；哈比卜与贾作约前344年，辛格作前364/345年；一种天文推算说作前424年）起，至旃陀罗笈多·孔雀取华氏城（约前322年）止。摩诃帕德摩号“刹帝利之灭者”，征服恒河平原诸国与羯陵伽；希腊人记载比亚斯河以东阿格拉梅斯（达那·难陀）之大军（前326年）。' + ((T_B[1] + '最早之同时代记载为前326年之希腊报道，在本政权年代之后半段；往世书与耆那教、佛教文献成书更晚。') if A4 else (T_A[1] + '保留原等级（S152 D4 b）。')))
d.set_span(MAU, 1, certainty='probable', source='enwiki;cliopatria',
           note_en='S3-G04-B1 (S152): the Maurya Empire, from Chandragupta Maurya\'s conquest of the Nanda Empire (c. 322/321 BCE) until the general Pushyamitra Shunga killed Brihadratha at a military review (185 BCE). The first state to rule nearly the whole subcontinent: Chandragupta won Arachosia and Gedrosia from Seleucus I (305–303 BCE), Bindusara extended it into the Deccan, Ashoka conquered Kalinga (c. 261 BCE); after Ashoka the empire divided and contracted. ' + T_A[0] + 'contemporary records within the first half of its years: Megasthenes\' Indica (c. 300 BCE) and the Edicts of Ashoka (from c. 260 BCE).',
           note_zh='S3-G04-B1（S152）：孔雀帝国，自旃陀罗笈多·孔雀灭难陀王朝（约前322/321年）起，至将军普希亚密特拉·巽伽于阅兵时杀巨车王（前185年）止。首个据有几乎整个次大陆之国家：旃陀罗笈多自塞琉古一世取阿拉霍西亚与格德罗西亚（前305—前303年），频头娑罗拓地至德干，阿育王征服羯陵伽（约前261年）；阿育王之后帝国分裂收缩。' + T_A[1] + '本政权年代前半段已有同时代记载：麦加斯梯尼《印度记》（约前300年）与阿育王敕令（约前260年起）。')
d.set_span(SHU, 1, certainty='probable', source=W,
           note_en='S3-G04-B1 (S152): the Shunga Empire, from Pushyamitra Shunga\'s killing of the last Maurya, Brihadratha (185 BCE), until the minister Vasudeva Kanva killed Devabhuti (73 BCE). Its capitals were Pāṭaliputra and Vidiśā; Pushyamitra performed the Ashvamedha twice and repelled the Yavanas (Indo-Greeks), and the later Shungas ruled mainly from Vidiśā. ' + T_A[0] + 'contemporary records within the first half of its years: the Bharhut gateway inscription "in the reign of the Sugas" and the Heliodorus pillar of Bhagabhadra (c. 113 BCE).',
           note_zh='S3-G04-B1（S152）：巽伽帝国，自普希亚密特拉·巽伽杀末代孔雀王巨车王（前185年）起，至大臣婆薮提婆·甘婆杀提婆菩提（前73年）止。都华氏城与毗底沙；普希亚密特拉两行马祭，击退耶槃那（印度-希腊人），后期诸王主要治毗底沙。' + T_A[1] + '本政权年代前半段已有同时代记载：巴尔胡特门楼铭文“巽伽统治时”与婆伽跋陀罗时之赫利奥多罗斯柱（约前113年）。')
d.set_span(KAN, 1, certainty='probable', source=W,
           note_en='S3-G04-B1 (S152): the Kanva dynasty of Magadha, from Vasudeva Kanva\'s killing of Devabhuti (73 BCE; zhwiki 75 BCE) until the Satavahanas defeated Susarman (c. 28 BCE; the Puranas name Balipuccha, the first Andhra king). Four kings; coins of Bhumimitra and "Kanvasya" coins from Panchala, Vidiśā and Kauśāmbī. Magadha later came under the Mitra kings of Kauśāmbī. ' + T_A[0] + 'contemporary coin legends naming its kings.',
           note_zh='S3-G04-B1（S152）：摩揭陀甘婆王朝，自婆薮提婆·甘婆杀提婆菩提（前73年；中文维基作前75年）起，至百乘王朝击败苏沙尔曼（约前28年；往世书称为首位安达罗王巴利普查）止。凡四王；般遮罗、毗底沙与憍赏弥出土地友王钱币与“甘婆”钱币。其后摩揭陀归憍赏弥之密多罗诸王。' + T_A[1] + '有载其王名之同时代钱币铭文。')

# ------------------------------------------------------------------ 4. re-phasing (§1a): tier B one phase; tier A by datable turning points
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
def span_of(pid):
    s = d.spans(pid)[0]
    return int(s['start']), int(s['end'])
for pid, en, zh, nen, nzh in [
        (KOS, 'Kingdom of Kosala', '拘萨罗王国', 'The whole polity (tier B, §1a Ph5): the kingdom of Śrāvastī, its conquest of Kāśī under Kaṃsa, the reigns of Mahākosala, Pasenadi and Viḍūḍabha, until the annexation by Magadha.', '政权全期（B级，§1a Ph5）：舍卫城王国，康沙时征服迦尸，大拘萨罗、波斯匿王与毗琉璃王之治，至并入摩揭陀止。'),
        (KAS, 'Kingdom of Kāśī', '迦尸王国', 'The whole polity (tier B, §1a Ph5): the kings of Vārāṇasī of the Vedic texts and the Jātakas, until the conquest by Kosala.', '政权全期（B级，§1a Ph5）：吠陀文献与本生经所载之波罗奈诸王，至为拘萨罗所灭止。'),
        (ANG, 'Kingdom of Aṅga', '鸯伽王国', 'The whole polity (tier B, §1a Ph5): the kings of Campā, the trading port on the Ganges, until the conquest by Bimbisāra of Magadha.', '政权全期（B级，§1a Ph5）：恒河商港瞻波之诸王，至为摩揭陀频毗娑罗所灭止。'),
        (VAJ, 'Vajjika League', '跋耆联盟', 'The whole polity (tier B, §1a Ph5): the Licchavi republic of Vesālī and its league under the gaṇa mukhya Ceṭaka, until the Magadhan conquest (484–468 BCE).', '政权全期（B级，§1a Ph5）：毗舍离离车共和国及其联盟，伽那首领车达迦时期，至摩揭陀征服（前484—前468年）止。'),
        (MAL, 'Malla republics', '末罗诸共和国', 'The whole polity (tier B, §1a Ph5): the republics of Kusinārā and Pāvā, the Buddha\'s death at Kusinārā, until the annexation by Magadha with the Vajjika League.', '政权全期（B级，§1a Ph5）：拘尸那揭罗与波婆两共和国，佛陀入灭于拘尸那揭罗，至随跋耆联盟并入摩揭陀止。'),
        (VAT, 'Kingdom of Vatsa', '跋蹉王国', 'The whole polity (tier B, §1a Ph5): the Bhārata kings of Kauśāmbī, Śatānīka II and Udayana, until the annexation by Avanti.', '政权全期（B级，§1a Ph5）：憍赏弥之婆罗多诸王，百军二世与优填王，至并入阿槃提止。')]:
    s0, e0 = span_of(pid)
    rp(pid, [P(s0, e0, en, zh, nen, nzh)], src='enwiki;raychaudhuri1972')
rp(HAR, [P(-544, -460, 'Rājagṛha under Bimbisāra and Ajātaśatru', '频毗娑罗与阿阇世时之王舍城',
           'From the accession of Bimbisāra (544 BCE): the capital at Rājagṛha, the annexation of Aṅga, marriage alliances with Kosala, Vesālī and Madra, Ajātaśatru\'s wars with Kosala and the Vajjika League (484–468 BCE) and the First Buddhist Council (c. 483 BCE), until Udayin moved the capital to Pāṭaliputra (460 BCE).',
           '自频毗娑罗即位（前544年）起：都王舍城，吞鸯伽，与拘萨罗、毗舍离、摩陀罗联姻，阿阇世与拘萨罗及跋耆联盟之战（前484—前468年）与第一次佛教结集（约前483年），至优陀夷迁都华氏城（前460年）止。'),
         P(-460, -413, 'Pāṭaliputra under the later Haryankas', '后期诃黎王族时之华氏城',
           'From the move of the capital to Pāṭaliputra under Udayin (460 BCE): the new fortified capital at the confluence of the Son and the Ganges, a succession of parricides (Anuruddha, Munda, Nāgadāsaka), until the popular revolt that enthroned Shishunaga (413 BCE).',
           '自优陀夷迁都华氏城（前460年）起：恒河与宋河汇流处之新筑都城，诸王相继弑父（阿那律、蒙达、那伽达萨卡），至民变拥立悉输那伽（前413年）止。')])
rp(SHA, [P(-413, -345, 'Magadha under the Shaishunagas', '幼龙王族时之摩揭陀',
           'The whole polity: from the revolt that enthroned Shishunaga (413 BCE): the conquest of Avanti and Vatsa, the second capital at Vesālī, Kalashoka\'s Second Buddhist Council (c. 383 BCE) and the move to Pāṭaliputra, until Mahapadma Nanda killed Mahanandin (345 BCE).',
           '政权全期：自民变拥立悉输那伽（前413年）起：征服阿槃提与跋蹉，以毗舍离为陪都，迦罗阿育王之第二次佛教结集（约前383年）与迁都华氏城，至摩诃帕德摩·难陀杀摩诃难丁（前345年）止。')])
rp(NAN, [P(-345, -322, 'Nanda Empire', '难陀帝国',
           'The whole polity: from Mahapadma Nanda\'s seizure of the throne (c. 345 BCE): the conquest of the Gangetic kingdoms and Kalinga, the treasury and army reported by the Greeks under Dhana Nanda (326 BCE), until Chandragupta Maurya took Pāṭaliputra (c. 322 BCE).',
           '政权全期：自摩诃帕德摩·难陀夺位（约前345年）起：征服恒河诸国与羯陵伽，达那·难陀时希腊人所载之府库与大军（前326年），至旃陀罗笈多·孔雀取华氏城（约前322年）止。')])
rp(MAU, [P(-322, -268, 'Chandragupta and Bindusara', '旃陀罗笈多与频头娑罗',
           'From the conquest of the Nanda Empire (c. 322 BCE): Chandragupta\'s war with Seleucus I and the cession of Arachosia and Gedrosia (305–303 BCE), Megasthenes at Pāṭaliputra, Bindusara\'s campaigns in the Deccan, until the accession of Ashoka after the succession struggle (268 BCE).',
           '自灭难陀王朝（约前322年）起：旃陀罗笈多与塞琉古一世之战及阿拉霍西亚、格德罗西亚之割让（前305—前303年），麦加斯梯尼驻华氏城，频头娑罗之德干征战，至继位之争后阿育王即位（前268年）止。'),
         P(-268, -232, 'Reign of Ashoka', '阿育王时期',
           'From the accession of Ashoka (268 BCE): the Kalinga War (c. 261 BCE) and Ashoka\'s turn to the dhamma, the rock and pillar edicts, the dhamma-mahamattas and the Buddhist missions to Sri Lanka and the Hellenistic kingdoms, until his death (232 BCE).',
           '自阿育王即位（前268年）起：羯陵伽战争（约前261年）与阿育王转向正法，摩崖与石柱敕令，正法官，以及赴斯里兰卡与希腊化诸国之佛教使团，至其去世（前232年）止。'),
         P(-232, -185, 'Later Mauryas', '后期孔雀王朝',
           'From the death of Ashoka (232 BCE): the division of the empire between Dasharatha in the east and Samprati in the west, the loss of the north-west to the Greeks, the Andhras and Kalinga, until Pushyamitra Shunga killed Brihadratha (185 BCE).',
           '自阿育王去世（前232年）起：帝国分裂，东有达沙拉塔，西有三钵罗底，西北失于希腊人，安达罗与羯陵伽自立，至普希亚密特拉·巽伽杀巨车王（前185年）止。')], src='enwiki;cliopatria')
rp(SHU, [P(-185, -149, 'Reign of Pushyamitra', '普希亚密特拉时期',
           'From Pushyamitra\'s killing of Brihadratha (185 BCE): the two Ashvamedha sacrifices, the wars with the Yavanas and Vidarbha, Agnimitra as viceroy at Vidiśā, until Pushyamitra\'s death (149 BCE).',
           '自普希亚密特拉杀巨车王（前185年）起：两次马祭，与耶槃那及毗陀婆之战，火天友为毗底沙总督，至普希亚密特拉去世（前149年）止。'),
         P(-149, -73, 'Later Shungas', '后期巽伽王朝',
           'From the accession of Agnimitra (149 BCE): nine short reigns centred on Vidiśā, the stupa railings and gateways of Bharhut and Sanchi, the embassy of Heliodorus from the Indo-Greek king Antialcidas (c. 113 BCE), until Vasudeva Kanva killed Devabhuti (73 BCE).',
           '自火天友即位（前149年）起：以毗底沙为中心之九代短暂统治，巴尔胡特与桑奇之佛塔栏楯与门楼，印度-希腊王安提亚尔基达斯之使者赫利奥多罗斯来朝（约前113年），至婆薮提婆·甘婆杀提婆菩提（前73年）止。')])
rp(KAN, [P(-73, -28, 'Kanva dynasty', '甘婆王朝',
           'The whole polity: from Vasudeva Kanva\'s killing of Devabhuti (73 BCE): the four Kanva kings of Magadha, until the Satavahanas defeated Susarman (c. 28 BCE).',
           '政权全期：自婆薮提婆·甘婆杀提婆菩提（前73年）起：摩揭陀甘婆四王，至百乘王朝击败苏沙尔曼（约前28年）止。')])
for pid in NEW:
    PH[pid] = [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 5. RULERS (enwiki dynasty lists, checked row by row; zhwiki cross-check)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGACY12}
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role, *, sp='', ep='', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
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
def keep(rid, lst, x_en='', x_zh='', **kw):
    r = row(rid)
    R(r['polity_id'], rid, kw.pop('en', r['name_en']), kw.pop('zh', r['name_zh']), kw.pop('s', r['start']), kw.pop('e', r['end']),
      kw.pop('title', r['title_id']), kw.pop('role', r['role']), sp=kw.pop('sp', 'circa'), ep=kw.pop('ep', 'circa'),
      cert=kw.pop('cert', 'probable'), alt_en=kw.pop('alt_en', r['alt_name_en']), alt_zh=kw.pop('alt_zh', r['alt_name_zh']), x_en=x_en, x_zh=x_zh, lst=lst, src=kw.pop('src', W))
    assert not kw, kw
MON, HOS = 'monarch', 'head_of_state'
RAJA, MAHA, CHAK, CONS = 'title.raja', 'title.maharaja', 'title.chakravarti', 'title.consul'
# Mahājanapada kings and heads named in enwiki with a datable reign or floruit (Buddha's lifetime; the data's Mahāvaṃsa chronology)
LK = ('enwiki "Kosala", "Pasenadi", "Viḍūḍabha"', '英文维基“拘萨罗”“波斯匿王”“毗琉璃王”')
R(KOS, None, 'Mahākosala', '大拘萨罗', -545, '', RAJA, MON, sp='floruit', ep='unknown', cert='disputed', alt_en='Sanjaya Mahākosala', alt_zh='散阇耶·大拘萨罗',
  x_en='father of Pasenadi; gave his daughter Kosalādevī to Bimbisāra (544 BCE in the data\'s chronology) with a Kāśī village as dowry', x_zh='波斯匿王之父；以女憍萨罗提毗嫁频毗娑罗（本数据纪年为前544年），以迦尸一村为嫁妆', lst=LK)
R(KOS, None, 'Pasenadi', '波斯匿王', -500, -485, RAJA, MON, sp='floruit', ep='circa', cert='disputed', alt_en='Prasenajit', alt_zh='胜军王',
  x_en='lay follower of the Buddha; deposed by his son Viḍūḍabha, he died at the gates of Rājagṛha shortly before the Buddha\'s death', x_zh='佛陀之在家弟子；为其子毗琉璃王所废，佛陀入灭前不久死于王舍城门外', lst=LK)
R(KOS, None, 'Viḍūḍabha', '毗琉璃王', -485, -465, RAJA, MON, sp='circa', ep='circa', cert='disputed', alt_en='Virūḍhaka', alt_zh='毗卢择迦',
  x_en='conquered the Sakyas and Koliyas after the Buddha\'s death; defeated and killed by Ajātaśatru, who annexed Kosala', x_zh='佛陀入灭后征服释迦族与拘利族；为阿阇世击杀，拘萨罗遂并于摩揭陀', lst=LK)
R(ANG, None, 'Brahmadatta', '梵授王', '', -545, RAJA, MON, sp='unknown', ep='circa', cert='disputed',
  x_en='defeated Bimbisāra\'s father Bhattiya; killed by Bimbisāra, who annexed Aṅga (Magadha–Aṅga war)', x_zh='曾败频毗娑罗之父巴哈蒂亚；为频毗娑罗所杀，鸯伽遂亡（摩揭陀—鸯伽战争）', lst=('enwiki "Anga", "Magadha–Anga war"', '英文维基“鸯伽”“摩揭陀—鸯伽战争”'))
R(VAT, None, 'Śatānīka II', '百军王', -550, '', RAJA, MON, sp='floruit', ep='unknown', cert='disputed', alt_en='Parantapa', alt_zh='舍多尼迦二世',
  x_en='the first king of Vatsa of whom definite information survives; attacked Campā under Dadhivāhana; died of dysentery during Pradyota\'s campaign against Vatsa', x_zh='跋蹉首位有确切记载之王；攻达迪瓦哈纳之瞻波；阿槃提钵罗殊陀攻跋蹉时死于痢疾', lst=('enwiki "Vatsa", "Anga"', '英文维基“跋蹉”“鸯伽”'))
R(VAT, None, 'Udayana', '优填王', -500, '', RAJA, MON, sp='floruit', ep='unknown', cert='disputed',
  x_en='the Buddha\'s contemporary, captive of Pradyota and restored as his son-in-law; hero of Bhāsa\'s plays; four successors in the Puranas (Vahināra, Daṇḍapāṇi, Niramitra, Kṣemaka)', x_zh='佛陀同时代人，曾为钵罗殊陀所囚，后以其婿身份复位；跋娑剧作之主角；往世书载其后四王（伐希那罗、檀陀波尼、尼罗密多罗、差摩迦）', lst=('enwiki "Vatsa"', '英文维基“跋蹉”'))
R(VAJ, None, 'Ceṭaka', '车达迦', -500, '', CONS, HOS, sp='floruit', ep='unknown', cert='disputed', alt_en='Ceḍaga', alt_zh='切达迦',
  x_en='gaṇa mukhya (consul) of the Licchavi republic and head of the Vajjika Council; uncle of Mahāvīra; led the league against Ajātaśatru', x_zh='离车共和国伽那首领（执政官）兼跋耆议会之首；大雄之舅；率联盟抗阿阇世', lst=('enwiki "Vajjika League", "Chetaka"', '英文维基“跋耆联盟”“车达迦”'))
# Haryanka (List of Rulers per the Mahavamsa; the short chronology in the notes)
LH = ('enwiki "Haryanka dynasty" (list according to the Mahāvaṃsa); zhwiki 诃黎王朝 agrees', '英文维基“诃黎王朝”（据《大史》之列表）；中文维基诃黎王朝相同')
SC = (' (short chronology: Sarao c. 457–405 BCE)', '（短纪年：萨拉奥作约前457—前405年）')
keep('R001390', LH, 'imprisoned and killed by his son Ajātaśatru' + SC[0].replace('c. 457–405', 'c. 457–405'), '为其子阿阇世囚杀' + SC[1], title=RAJA, cert='disputed')
keep('R001391', LH, 'short chronology: Sarao c. 405–373 BCE', '短纪年：萨拉奥作约前405—前373年', title=RAJA, cert='disputed')
keep('R001392', LH, 'moved the capital to Pāṭaliputra; short chronology: Sarao c. 373–357 BCE', '迁都华氏城；短纪年：萨拉奥作约前373—前357年', title=RAJA, cert='disputed', en='Udayin', alt_en='Udayabhadra', alt_zh='优陀跋陀罗')
for rid in ('R001393', 'R001394', 'R001395', 'R001396'):
    keep(rid, LH, title=RAJA, cert='disputed')
# Shaishunaga
LS = ('enwiki "Shaishunaga dynasty" (infobox reigns); zhwiki 幼龙王朝 agrees for Shishunaga', '英文维基“幼龙王朝”（信息框在位年）；中文维基幼龙王朝之悉输那伽相同')
keep('R002494', LS, 'an amatya enthroned by popular revolt; ended the Pradyota dynasty of Avanti', '民变所立之大臣；灭阿槃提之钵罗殊陀王朝', title=RAJA, cert='disputed')
keep('R002495', LS, 'Kakavarna of the Puranas; Second Buddhist Council at Vesālī (c. 383 BCE)', '即往世书之迦迦跋那；毗舍离第二次佛教结集（约前383年）', title=RAJA, cert='disputed', alt_en='Kakavarna', alt_zh='迦迦跋那')
keep('R002496', LS, 'one of the ten sons of Kalashoka in the Buddhist tradition, ninth Shaishunaga in the Puranas', '佛教传说中迦罗阿育王十子之一，往世书列为第九代幼龙王', title=RAJA, cert='disputed')
keep('R002497', LS, 'killed by Mahapadma Nanda', '为摩诃帕德摩·难陀所杀', title=RAJA, cert='disputed')
# Nanda (two generations in the Greek and Puranic accounts; the eight sons between have no dates)
LN = ('enwiki "Nanda Empire" (infobox reigns)', '英文维基“难陀帝国”（信息框在位年）')
keep('R002577', LN, 'c. 345–340 BCE in enwiki (the Puranas give 27, 28 or 88 years); the eight sons who followed him (Pandhuka …) have no dates', '英文维基作约前345—前340年（往世书作27、28或88年）；其后八子（般杜迦等）无年代', s=-345, e=-340, title=RAJA, cert='disputed', alt_en='Ugrasena', alt_zh='大红莲王')
keep('R002578', LN, 'Agrammes or Xandrames of the Greek accounts; c. 329–322 BCE in enwiki', '希腊文献之阿格拉梅斯或桑德拉梅斯；英文维基作约前329—前322年', s=-329, e=-322, title=RAJA, cert='disputed')
# Maurya (List of Maurya emperors; the infobox gives c. 321–298 and 298–272 for the first two)
LM = ('enwiki "List of Maurya emperors"; zhwiki 孔雀王朝 agrees on the order', '英文维基“孔雀王朝君主列表”；中文维基孔雀王朝之次序相同')
keep('R002607', LM, 'c. 321–298 BCE in the enwiki infobox', '英文维基信息框作约前321—前298年')
keep('R002608', LM, 'Amitrochates of the Greeks; 298–272 BCE in the enwiki infobox; interregnum before Ashoka (273–268)', '希腊人称阿米特罗查特斯；英文维基信息框作前298—前272年；阿育王以前有空位（前273—前268年）')
keep('R002609', LM, 'Devanampiya Piyadasi of the edicts', '敕令中之“天爱喜见”', sp='', ep='', cert='certain', src='enwiki;cliopatria')
for rid in ('R002610', 'R002611', 'R002612', 'R002613', 'R002614'):
    keep(rid, LM)
keep('R002615', LM, 'killed by Pushyamitra Shunga at a military review (185 BCE; the list gives 187–184)', '为普希亚密特拉·巽伽于阅兵时所杀（前185年；列表作前187—前184年）', ep='')
# Shunga
LSu = ('enwiki "Shunga Empire" (list of Shunga emperors); zhwiki 巽伽王朝 agrees on the order', '英文维基“巽伽帝国”（巽伽君主列表）；中文维基巽伽王朝之次序相同')
keep('R002890', LSu, sp='')
for rid in ('R002891', 'R002892', 'R002893', 'R002894', 'R002895'):
    keep(rid, LSu)
keep('R002896', LSu, 'listed as "Ghosha or Vajramitra"; the List of monarchs of Magadha separates Ghosha (119–116) and Vajramitra (116–107)', '列表作“瞿沙或伐折罗密多罗”；《摩揭陀君主列表》分为瞿沙（前119—前116年）与伐折罗密多罗（前116—前107年）', alt_en='Vajramitra', alt_zh='伐折罗密多罗')
keep('R002897', LSu, 'received the Indo-Greek envoy Heliodorus (c. 113 BCE)', '接见印度-希腊使者赫利奥多罗斯（约前113年）')
keep('R002898', LSu, 'killed by his minister Vasudeva Kanva', '为大臣婆薮提婆·甘婆所杀', ep='')
# Kanva
LKa = ('enwiki "Kanva dynasty" (list of rulers); zhwiki 甘婆王朝 gives 75–30 BCE for the dynasty', '英文维基“甘婆王朝”（统治者列表）；中文维基甘婆王朝作前75—前30年')
keep('R002948', LKa, sp='')
for rid in ('R002949', 'R002950'):
    keep(rid, LKa)
keep('R002951', LKa, 'Susharman, defeated by the Satavahanas', '即苏沙尔曼，为百乘王朝所败')
LEFT = sorted(LEGACY - USED)
assert not LEFT, LEFT

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY12:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
ABS, OLI = 'gov.mon.absolute', 'gov.rep.oligarchic'
VED, BRA, BUD, JAI = 'rel.vedism', 'rel.brahmanism', 'rel.buddhism', 'rel.jainism'
MAG, SKT, PRA = 'lang.magadhi_prakrit', 'lang.sanskrit', 'eth.indo_aryan'
def basic(pid, gov, gnote, seat, snote, rel, rnote, lang, lnote):
    s0, e0 = span_of(pid)
    att(pid, 'government_type', gov, '', s0, e0, nen=gnote[0], nzh=gnote[1])
    att(pid, 'capital', seat, 'seat', s0, e0, nen=snote[0], nzh=snote[1])
    att(pid, 'religion', rel, 'official', s0, e0, nen=rnote[0], nzh=rnote[1])
    att(pid, 'language', lang, 'official', s0, e0, nen=lnote[0], nzh=lnote[1], cert='disputed')
    att(pid, 'ethnic_group', PRA, 'ruling', s0, e0, nen='Grouping kept: the ruling clans are not named as peoples in the vocabulary', nzh='保留族群总称：统治氏族在词表中无单列民族')
MV = ('Vedic royal ritual (the Brāhmaṇas\' sacrifices), beside the śramaṇa movements', '吠陀王家祭祀（梵书之祭礼），与沙门诸派并存')
PK = ('A Middle Indo-Aryan vernacular of the eastern Ganges (the language of the later Ashokan edicts of the region)', '恒河东部之中古印度-雅利安俗语（其后该区阿育王敕令所用语言）')
basic(KOS, ABS, ('Hereditary Aikṣvāka kings with ministers and a council; suzerain over the Kālāma republic', '世袭甘蔗族王，设大臣与议事；为迦罗摩共和国之宗主'), 'place.shravasti', ('Śrāvastī in the Mahājanapada period', '列国时代都舍卫城'), VED, MV, MAG, PK)
basic(KAS, ABS, ('Kings of Vārāṇasī, at times of foreign or elected houses (the Brahmadattas)', '波罗奈诸王，时由外来或推选之王族（诸梵授王）继统'), 'place.kasi', ('Vārāṇasī', '波罗奈'), VED, MV, MAG, PK)
basic(ANG, ABS, ('Hereditary kings of Campā', '瞻波之世袭国王'), 'place.champa', ('Campā at the confluence of the Campā and the Ganges', '瞻波河与恒河汇流处之瞻波城'), VED, MV, MAG, PK)
basic(VAJ, OLI, ('An aristocratic republic (gaṇasaṅgha): the Licchavi assembly and a council of eighteen under an elected gaṇa mukhya', '贵族共和国（伽那僧伽）：离车大会与十八人议会，以推举之伽那首领为首'), 'place.vaishali', ('Vesālī, the Licchavi capital and seat of the league', '毗舍离，离车都城及联盟所在'), JAI, ('Ceṭaka made Vesālī a bastion of Jainism; the Buddha also taught there', '车达迦使毗舍离成为耆那教重镇；佛陀亦曾在此说法'), MAG, PK)
basic(MAL, OLI, ('Two aristocratic republics, each with an assembly meeting in its santhāgāra', '两贵族共和国，各于议事堂集会'), 'place.kushinagar', ('Kusinārā; Pāvā the seat of the other republic', '拘尸那揭罗；另一共和国驻波婆'), VED, ('Brahmanised clans (Vāseṭṭha gotra) who honoured the Buddha\'s relics', '已婆罗门化之氏族（婆私吒族姓），供奉佛陀舍利'), MAG, PK)
basic(VAT, ABS, ('Hereditary kings of the Bhārata house; Mṛgāvatī regent during Udayana\'s minority or captivity', '婆罗多王族世袭国王；优填王年幼或被囚时由摩利伽婆提摄政'), 'place.kosambi', ('Kauśāmbī on the Yamunā', '亚穆纳河畔之憍赏弥'), VED, MV, 'lang.shauraseni_prakrit', ('A Middle Indo-Aryan vernacular of the Doab', '河间地之中古印度-雅利安俗语'))
# Magadha dynasties
for pid, s0, e0, gnote in [(HAR, -544, -413, ('Hereditary kings with high officers (mahāmātras) and village headmen', '世袭国王，设高官（大臣）与村长')),
                           (SHA, -413, -345, ('Hereditary kings; the Buddhist tradition has ten sons of Kalashoka ruling jointly', '世袭国王；佛教传说迦罗阿育王十子共治')),
                           (NAN, -345, -322, ('Hereditary kings with a strong treasury and standing army', '世袭国王，府库充实，常备大军')),
                           (MAU, -322, -185, ('Imperial monarchy (chakravartin) with provincial viceroys (kumāras), the council of ministers and the officials of the Arthashastra', '帝制君主（转轮王），设省督（王子）、大臣会议与《政事论》所载诸官')),
                           (SHU, -185, -73, ('Hereditary kings with princely viceroys at Vidiśā and Ayodhyā', '世袭国王，以王子为毗底沙、阿踰陀总督')),
                           (KAN, -73, -28, ('Hereditary Brahmin kings', '世袭婆罗门国王'))]:
    att(pid, 'government_type', ABS, '', s0, e0, nen=gnote[0], nzh=gnote[1], sp='', ep='')
att(HAR, 'capital', 'place.rajagriha', 'seat', -544, -460, 'false', 'Rājagṛha (Girivraja), fortified against Avanti', '王舍城（山城），为防阿槃提而加筑', sp='', ep='')
att(HAR, 'capital', 'place.pataliputra', 'seat', -460, -413, 'true', 'Pāṭaliputra, founded by Udayin at the confluence of the Son and the Ganges', '华氏城，优陀夷建于宋河与恒河汇流处', sp='', ep='')
att(SHA, 'capital', 'place.rajagriha', 'seat', -413, -395, 'false', 'Rājagṛha, with Vesālī as a second capital', '王舍城，以毗舍离为陪都', sp='', ep='circa')
att(SHA, 'capital', 'place.vaishali', 'secondary', -413, -395, 'false', '', '', sp='', ep='circa')
att(SHA, 'capital', 'place.pataliputra', 'seat', -395, -345, 'true', 'Kalashoka fixed the capital at Pāṭaliputra', '迦罗阿育王定都华氏城', sp='circa', ep='')
for pid, s0, e0 in [(NAN, -345, -322), (MAU, -322, -185), (KAN, -73, -28)]:
    att(pid, 'capital', 'place.pataliputra', 'seat', s0, e0, nen='Pāṭaliputra', nzh='华氏城', sp='', ep='')
att(SHU, 'capital', 'place.pataliputra', 'seat', -185, -73, 'true', 'Pāṭaliputra', '华氏城', sp='', ep='')
att(SHU, 'capital', 'place.vidisha', 'secondary', -185, -73, 'false', 'Vidiśā (Besnagar), the seat of the viceroy Agnimitra and of the later kings', '毗底沙（贝斯那加尔），火天友总督驻地及后期诸王所居', sp='', ep='')
att(HAR, 'religion', VED, 'official', -544, -413, nen='Vedic and Brahmanical royal ritual; Bimbisāra and Ajātaśatru patronised both the Buddha and Mahāvīra', nzh='吠陀与婆罗门王家祭祀；频毗娑罗与阿阇世兼护佛陀与大雄', sp='', ep='')
att(SHA, 'religion', BRA, 'official', -413, -345, nen='Brahmanical royal religion; Kalashoka hosted the Second Buddhist Council', nzh='婆罗门王家宗教；迦罗阿育王主持第二次佛教结集', sp='', ep='')
att(NAN, 'religion', JAI, 'official', -345, -322, nen='Jain ministers and Jain patronage (Bronkhorst via enwiki); Ajivikas, Buddhists and Brahmins also favoured', nzh='耆那教大臣与耆那教护持（英文维基引布朗克霍斯特）；亦护持阿耆毗伽、佛教与婆罗门', cert='disputed', sp='', ep='')
att(MAU, 'religion', JAI, 'official', -322, -297, 'false', 'Chandragupta became a Jain monk in the Jain tradition', '耆那教传说旃陀罗笈多出家为耆那教僧', cert='disputed', sp='', ep='circa')
att(MAU, 'religion', BRA, 'official', -297, -261, 'false', 'Bindusara favoured the Ajivikas and Brahmins', '频头娑罗护持阿耆毗伽与婆罗门', cert='disputed', sp='circa', ep='circa')
att(MAU, 'religion', BUD, 'official', -261, -232, 'true', 'Ashoka\'s turn to the dhamma after the Kalinga War; the Buddhist missions', '羯陵伽战后阿育王转向正法；佛教使团', sp='circa', ep='')
att(MAU, 'religion', BRA, 'official', -232, -185, 'false', 'Later Mauryas patronised Ajivikas (Dasharatha) and Jains (Samprati)', '后期诸王护持阿耆毗伽（达沙拉塔）与耆那教（三钵罗底）', cert='disputed', sp='', ep='')
att(SHU, 'religion', BRA, 'official', -185, -73, nen='Brahmanical revival: Pushyamitra\'s Ashvamedha; Bhagavata (Vaishnava) cult at Vidiśā', nzh='婆罗门教复兴：普希亚密特拉之马祭；毗底沙之薄伽梵（毗湿奴）崇拜', sp='', ep='')
att(KAN, 'religion', BRA, 'official', -73, -28, nen='Brahmin kings', nzh='婆罗门国王', sp='', ep='')
for pid, s0, e0, l, n in [(HAR, -544, -413, MAG, PK), (SHA, -413, -345, MAG, PK), (NAN, -345, -322, MAG, PK),
                          (MAU, -322, -185, MAG, ('Magadhi Prakrit in the eastern edicts; Gandhari, Greek and Aramaic in the north-west', '东部敕令用摩揭陀俗语；西北用犍陀罗语、希腊语与阿拉米语')),
                          (SHU, -185, -73, SKT, ('Sanskrit revival (Patañjali\'s Mahābhāṣya); Prakrit inscriptions', '梵语复兴（波颠阇利《大疏》）；俗语铭文')), (KAN, -73, -28, SKT, ('Sanskrit (enwiki); Prakrit coin legends', '梵语（英文维基）；俗语钱币铭文'))]:
    att(pid, 'language', l, 'official', s0, e0, nen=n[0], nzh=n[1], cert='disputed', sp='', ep='')
    att(pid, 'ethnic_group', PRA, 'ruling', s0, e0, nen='Grouping kept: no named people in the vocabulary', nzh='保留族群总称：词表中无单列民族', sp='', ep='')
att(MAU, 'language', 'lang.ardhamagadhi_prakrit', 'liturgical', -322, -185, 'false', 'Ardhamagadhi of the Jain canon', '耆那教经典之半摩揭陀语', cert='disputed', sp='', ep='')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen.strip(), note_zh=nzh.strip(), source=W)
POPN = ('Population: estimate from an assumed density of the Ganges plain (order of magnitude; every credible value gives the same grade, D11). ',
        '人口：按恒河平原假定密度估计（数量级；一切可信数值所得等级相同，D11）。')
MAUP = ('Population: enwiki\'s 15–30 million for the 3rd century BCE (citing Dyson 2018), scaled to the area. ', '人口：英文维基所引戴森（2018年）前3世纪1,500万至3,000万，按面积折算。')
TABLE = {
 KOS: [(85, -500, 'derived', W, 'disputed', 1.3, -500, 'estimate', W, 'disputed', 'Area: Kosala with Kāśī and the Sakya and Kālāma lands, about 85 thousand km² (derived from the Awadh region and Kāśī; order of magnitude). ', '面积：拘萨罗连同迦尸及释迦、迦罗摩之地，约8.5万平方公里（据阿瓦德地区与迦尸推算；数量级）。')],
 KAS: [(12, -650, 'derived', W, 'disputed', 0.42, -650, 'estimate', W, 'disputed', 'Area: the Vārāṇasī region between the Sarpikā and the Son, about 12 thousand km² (derived; order of magnitude). ', '面积：萨尔皮卡河与宋河之间之波罗奈地区，约1.2万平方公里（推算；数量级）。')],
 ANG: [(18, -560, 'derived', W, 'disputed', 0.55, -560, 'estimate', W, 'disputed', 'Area: Aṅga between the Campā and the Rajmahal hills (Bhagalpur and Monghyr), about 18 thousand km² (derived; order of magnitude). ', '面积：瞻波河至拉杰马哈尔山之鸯伽（巴加尔布尔与蒙吉尔），约1.8万平方公里（推算；数量级）。')],
 VAJ: [(30, -500, 'derived', W, 'disputed', 0.9, -500, 'estimate', W, 'disputed', 'Area: north Bihar between the Sadānirā, the Mahānanda, the Ganges and the hills, with Videha, about 30 thousand km² (derived; order of magnitude). ', '面积：萨达尼拉河、摩诃难陀河、恒河与山地之间之北比哈尔，含毗提诃，约3万平方公里（推算；数量级）。')],
 MAL: [(5, -500, 'derived', W, 'disputed', 0.16, -500, 'estimate', W, 'disputed', 'Area: the Kushinagar region between the Sakyas, Kosala and the Licchavis, about 5 thousand km² (derived; Cliopatria\'s polygon 5.5 thousand km²). ', '面积：释迦、拘萨罗与离车之间之拘尸那揭罗地区，约5千平方公里（推算；Cliopatria多边形5.5千平方公里）。')],
 VAT: [(15, -500, 'derived', W, 'disputed', 0.52, -500, 'estimate', W, 'disputed', 'Area: the lower Doab south of the Ganges round Kauśāmbī, with the Bhargas, about 15 thousand km² (derived; order of magnitude). ', '面积：恒河以南憍赏弥周围之下河间地，含跋伽，约1.5万平方公里（推算；数量级）。')],
 HAR: [(170, -468, 'derived', W, 'disputed', 2.0, -468, 'estimate', W, 'disputed', 'Area: Magadha with Aṅga, Kosala-Kāśī and the Vajjian lands after 468 BCE, about 170 thousand km² (derived from the parts; Cliopatria, on another chronology, 94–335 thousand km² for 480–405 BCE). ', '面积：前468年后摩揭陀连同鸯伽、拘萨罗—迦尸与跋耆之地，约17万平方公里（据各部推算；Cliopatria按另一纪年，前480—前405年为9.4万至33.5万平方公里）。'),
       (335, -420, 'gis', 'cliopatria', 'disputed', 2.6, -420, 'estimate', W, 'disputed', 'Area: Cliopatria\'s Haryanka polygon of 450–405 BCE, 335 thousand km² (with the Malla and Kosalan lands). ', '面积：Cliopatria前450—前405年诃黎王朝多边形，33.5万平方公里（含末罗与拘萨罗之地）。')],
 SHA: [(797, -360, 'gis', 'cliopatria', 'disputed', 4.8, -360, 'estimate', W, 'disputed', 'Area: Cliopatria\'s Shaishunaga polygon of 404–334 BCE, 797 thousand km² (with Avanti and Vatsa). ', '面积：Cliopatria前404—前334年幼龙王朝多边形，79.7万平方公里（含阿槃提与跋蹉）。')],
 NAN: [(1558, -330, 'gis', 'cliopatria', 'disputed', 9.0, -330, 'derived', W, 'disputed', 'Area: Cliopatria\'s Nanda polygon of 333–327 BCE, 1,558 thousand km². ', '面积：Cliopatria前333—前327年难陀帝国多边形，155.8万平方公里。')],
 MAU: [(3816, -270, 'gis', 'cliopatria', 'probable', 21.8, -270, 'derived', W, 'disputed', 'Area: Cliopatria\'s Maurya polygon of 291–257 BCE, 3,816 thousand km². ', '面积：Cliopatria前291—前257年孔雀帝国多边形，381.6万平方公里。'),
       (3946, -250, 'gis', 'cliopatria', 'probable', 22.5, -250, 'published', W, 'disputed', 'Area: Cliopatria\'s Maurya polygon of 256–226 BCE, 3,946 thousand km² (enwiki\'s map c. 250 BCE). ', '面积：Cliopatria前256—前226年孔雀帝国多边形，394.6万平方公里（英文维基约前250年地图）。'),
       (3946, -232, 'gis', 'cliopatria', 'probable', 22.0, -232, 'derived', W, 'disputed', 'Area: the empire at Ashoka\'s death (Cliopatria 3,946 thousand km² to 226 BCE; 1,140 thousand km² from 225 BCE after the division). ', '面积：阿育王去世时之帝国（Cliopatria至前226年为394.6万平方公里；前225年分裂后为114万平方公里）。')],
 SHU: [(1139, -160, 'gis', 'cliopatria', 'disputed', 6.5, -160, 'derived', W, 'disputed', 'Area: Cliopatria\'s Shunga polygon of 164–145 BCE, 1,139 thousand km². ', '面积：Cliopatria前164—前145年巽伽多边形，113.9万平方公里。'),
       (1156, -90, 'gis', 'cliopatria', 'disputed', 6.6, -90, 'derived', W, 'disputed', 'Area: Cliopatria\'s Shunga polygon of 91–67 BCE, 1,156 thousand km² (probably generous for the later Shungas). ', '面积：Cliopatria前91—前67年巽伽多边形，115.6万平方公里（于后期巽伽或偏大）。')],
 KAN: [(200, -60, 'derived', W, 'disputed', 1.9, -60, 'estimate', W, 'disputed', 'Area: Magadha and the eastern Gangetic plain with Vidiśā, about 200 thousand km² (derived; Cliopatria\'s Kanva polygon, 1,155 thousand km², repeats the Shunga outline). ', '面积：摩揭陀与恒河东部平原连同毗底沙，约20万平方公里（推算；Cliopatria甘婆多边形115.5万平方公里沿用巽伽轮廓）。')],
}
for pid in (MOH, HRP, DHO) + ((RAK,) if RAK else ()):
    pass
IA = {MOH: (135, 20, 0.4), HRP: (140, 22, 0.38), DHO: (125, 15, 0.3)}
if RAK:
    IA[RAK] = (130, 18, 0.32)
for pid, (kd, hl, pop) in IA.items():
    a = kd if A3 else hl
    nen = (f'Area: Kenoyer\'s domain of the city, {a} thousand km² (an estimate within his 100–170 thousand km² per city; S152 D3 a). ' if A3 else
           f'Area: the city\'s immediate hinterland, about {a} thousand km² (estimate; the Liangzhu practice; Kenoyer\'s domains are 100–170 thousand km²; S152 D3 b). ')
    nzh = (f'面积：凯诺耶所划该城地区，{a}千平方公里（于其每城10万至17万平方公里范围内之估计；S152 D3 a）。' if A3 else
           f'面积：该城直接腹地，约{a}千平方公里（估计；依良渚之例；凯诺耶所划地区为10万至17万平方公里；S152 D3 b）。')
    nen += 'Population: an order of magnitude for the city and its domain (Mohenjo-daro city about 40,000; Harappa 23,500–80,000); every credible value gives the same grade (D11).'
    nzh += '人口：城市及其地区之数量级（摩亨佐-达罗城约4万；哈拉帕2.35万至8万）；一切可信数值所得等级相同（D11）。'
    TABLE[pid] = [(a, -2300, 'estimate', 'kenoyer1997' if A3 else W, 'disputed', pop, -2300, 'estimate', W, 'disputed', nen, nzh)]
for pid in B1:
    rows = ph_rows(pid)
    assert len(rows) == len(TABLE[pid]), (pid, rows)
    for (sid, s, e), (a, ay, am, asrc, acert, p, py, pm, psrc, pcert, aen, azh) in zip(rows, TABLE[pid]):
        if pid in IA:
            M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, aen, azh)
        else:
            pn = MAUP if pid in (MAU, SHU, NAN) else POPN
            M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, aen + pn[0], azh + pn[1])
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 8. events (§4a)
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
    if not any(p in B1 for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EVS = []
EVS.append(ev('Kosalan conquest of Kāśī', '拘萨罗征服迦尸', 'evt.invasion', -600, -600, [(KOS, 'party', ''), (KAS, 'party', 'end')],
              'Kaṃsa of Kosala, "seizer of Vārāṇasī", conquered Kāśī for good shortly before the time of the Buddha; under Mahākosala it was part of Kosala.',
              '拘萨罗王康沙（“取波罗奈者”）于佛陀前不久最终征服迦尸；大拘萨罗时其为拘萨罗之一部。', src='enwiki;raychaudhuri1972', start_precision='circa', end_precision='circa', certainty='disputed'))
EVS.append(ev('Magadha–Aṅga war', '摩揭陀—鸯伽战争', 'evt.invasion', -545, -545, [(HAR, 'party', ''), (ANG, 'party', 'end')],
              'Bimbisāra avenged his father\'s defeat, killed King Brahmadatta of Aṅga and annexed the kingdom; Campā became the seat of a Magadhan viceroy.',
              '频毗娑罗为父雪耻，杀鸯伽梵授王并吞其国；瞻波成为摩揭陀总督驻地。', start_precision='circa', end_precision='circa', certainty='disputed', wikidata='Q112108709'))
EVS.append(ev('Magadha–Vajji war', '摩揭陀—跋耆战争', 'evt.war', -484, -468, [(HAR, 'party', ''), (VAJ, 'party', 'end'), (MAL, 'party', 'end')],
              'Ajātaśatru declared war on the Vajjika League in 484 BCE and, after a decade of fighting, diplomacy and intrigue (catapults and scythed chariots in the Jain accounts), annexed Licchavi, Videha, Nāya and the Malla republics by 468 BCE.',
              '阿阇世于前484年对跋耆联盟宣战，经十余年征战、外交与离间（耆那教记载有投石机与镰刀战车），至前468年并吞离车、毗提诃、那耶及末罗诸共和国。', src='enwiki;raychaudhuri1972', wikidata='Q98078069'))
EVS.append(ev('Magadhan annexation of Kosala', '摩揭陀吞并拘萨罗', 'evt.annexation', -465, -465, [(HAR, 'party', ''), (KOS, 'party', 'end')],
              'Weakened by Viḍūḍabha\'s war on the Sakyas, Kosala was annexed by Ajātaśatru, who defeated and killed Viḍūḍabha; Kosambi dates it after the Vajjian war, under Ajātaśatru or his successor.',
              '拘萨罗因毗琉璃王攻释迦族而疲敝，为阿阇世所并，毗琉璃王被杀；高善必定其在跋耆战争之后，由阿阇世或其继任者完成。', src='enwiki;kosambi1952', start_precision='circa', end_precision='circa', certainty='disputed'))
EVS.append(ev('Foundation of Pāṭaliputra as capital', '定都华氏城', 'evt.reform', -460, -460, [(HAR, 'party', 'phase')],
              'Udayin moved the capital of Magadha from Rājagṛha to the new fortified city of Pāṭaliputra at the confluence of the Son and the Ganges.',
              '优陀夷将摩揭陀都城自王舍城迁至宋河与恒河汇流处新筑之华氏城。', start_precision='circa', end_precision='circa'))
EVS.append(ev('Revolt against the Haryankas', '推翻诃黎王朝之民变', 'evt.revolt', -413, -413, [(HAR, 'party', 'end'), (SHA, 'party', 'start')],
              'After a series of parricides the people of Magadha deposed Nāgadāsaka and placed the minister Shishunaga on the throne (Mahāvaṃsa).',
              '诸王相继弑父之后，摩揭陀民众废那伽达萨卡，拥立大臣悉输那伽（《大史》）。', certainty='disputed'))
EVS.append(ev('Magadhan conquest of Avanti', '摩揭陀征服阿槃提', 'evt.invasion', -400, -400, [(SHA, 'party', ''), (AVA, 'party', '')],
              'Shishunaga destroyed the power of the Pradyota dynasty of Avanti and annexed Avanti, with Vatsa, to Magadha.',
              '悉输那伽摧毁阿槃提钵罗殊陀王朝之势力，将阿槃提连同跋蹉并入摩揭陀。', start_precision='circa', end_precision='circa', certainty='disputed'))
EVS.append(ev('Avanti\'s annexation of Vatsa', '阿槃提吞并跋蹉', 'evt.annexation', -425, -425, [(AVA, 'party', ''), (VAT, 'party', 'end')],
              'After the four successors of Udayana, Vatsa was annexed by Avanti, whose prince Maṇiprabha, great-grandson of Pradyota, ruled at Kauśāmbī.',
              '优填王之后四王之后，跋蹉为阿槃提所并，钵罗殊陀之曾孙摩尼钵罗跋以阿槃提王子身份治憍赏弥。', start_precision='circa', end_precision='circa', certainty='disputed'))
EVS.append(ev('Second Buddhist Council', '第二次佛教结集', 'evt.religious', -383, -383, [(SHA, 'party', '')],
              'Held at Vesālī under the patronage of Kalashoka, a century after the Buddha\'s death, on the monks\' disputed practices.',
              '佛灭百年后于毗舍离在迦罗阿育王护持下召开，议僧团有争议之戒律。', start_precision='circa', end_precision='circa', certainty='disputed', wikidata='Q752404'))
EVS.append(ev('Mahapadma Nanda\'s seizure of the throne', '摩诃帕德摩·难陀夺位', 'evt.coup', -345, -345, [(SHA, 'party', 'end'), (NAN, 'party', 'start')],
              'Mahapadma Nanda, son of Mahanandin by a Shudra woman in the Puranas, killed the Shaishunaga king and his sons and took the throne of Magadha.',
              '往世书称摩诃帕德摩·难陀为摩诃难丁与首陀罗女所生，杀幼龙王及其诸子，夺摩揭陀王位。', start_precision='circa', end_precision='circa', certainty='disputed'))
EVS.append(ev('Indian campaign of Alexander the Great', '亚历山大之印度远征', 'evt.invasion', -327, -325, [(MACED, 'party', ''), (ACH, 'affected', ''), (NAN, 'affected', '')],
              'Alexander conquered Gandhara and the Indus valley; at the Hyphasis (Beas) in 326 BCE his army, told of the great army of the Nanda king Agrammes, refused to go further east.',
              '亚历山大征服犍陀罗与印度河流域；前326年其军至希发西斯河（比亚斯河），闻难陀王阿格拉梅斯之大军，拒绝东进。', wikidata='Q4200795', certainty='certain'))
EVS.append(ev('Nanda–Mauryan War', '难陀—孔雀战争', 'evt.war', -323, -322, [(NAN, 'party', 'end'), (MAU, 'party', 'start')],
              'Chandragupta Maurya, guided by Chanakya, overthrew Dhana Nanda and took Pāṭaliputra, founding the Maurya Empire.',
              '旃陀罗笈多·孔雀在考底利耶辅佐下推翻达那·难陀，取华氏城，建立孔雀帝国。', wikidata='Q5162457', start_precision='circa', end_precision='circa'))
EVS.append(ev('Seleucid–Mauryan War', '塞琉古—孔雀战争', 'evt.war', -305, -303, [(MAU, 'party', ''), (SEL, 'party', '')],
              'Seleucus I crossed the Indus; the peace gave Chandragupta Arachosia, Gedrosia and the Paropamisadae in exchange for 500 war elephants, with a marriage alliance and the embassy of Megasthenes.',
              '塞琉古一世渡印度河；和约以五百头战象换取阿拉霍西亚、格德罗西亚与帕罗帕米萨代归旃陀罗笈多，并结姻盟，遣麦加斯梯尼出使。', wikidata='Q7447941'))
EVS.append(ev('Kalinga War', '羯陵伽战争', 'evt.war', -261, -261, [(MAU, 'party', '')],
              'Ashoka conquered Kalinga on the east coast; the slaughter recorded in his thirteenth rock edict led him to renounce conquest and turn to the dhamma.',
              '阿育王征服东海岸之羯陵伽；第十三摩崖敕令所载之杀戮使其放弃征伐，转向正法。', wikidata='Q714557', start_precision='circa', end_precision='circa', certainty='certain'))
EVS.append(ev('Third Buddhist Council', '第三次佛教结集', 'evt.religious', -250, -250, [(MAU, 'party', '')],
              'Held at Pāṭaliputra under Ashoka\'s patronage and Moggaliputta-Tissa (Theravāda tradition); it was followed by the missions to Sri Lanka and other lands.',
              '在阿育王护持下由目犍连子帝须于华氏城召开（上座部传统）；其后派遣使团至斯里兰卡等地。', wikidata='Q752404', start_precision='circa', end_precision='circa', certainty='disputed'))
EVS.append(ev('Pushyamitra Shunga\'s coup', '普希亚密特拉·巽伽政变', 'evt.coup', -185, -185, [(MAU, 'party', 'end'), (SHU, 'party', 'start')],
              'The general Pushyamitra Shunga killed the last Maurya, Brihadratha, while reviewing the army, and took the throne (Harshacharita).',
              '将军普希亚密特拉·巽伽于检阅军队时杀末代孔雀王巨车王，自立为王（《戒日王传》）。', certainty='certain'))
EVS.append(ev('Shunga wars with the Yavanas', '巽伽与耶槃那之战', 'evt.war', -180, -150, [(SHU, 'party', ''), (IGK, 'party', '')],
              'The Indo-Greeks raided the Ganges valley as far as Sāketa and Pāṭaliputra (Yuga Purana); Pushyamitra\'s grandson Vasumitra defeated a Yavana squadron on the Sindhu while guarding the sacrificial horse (Mālavikāgnimitra).',
              '印度-希腊人侵入恒河流域直至娑枳多与华氏城（《时代往世书》）；普希亚密特拉之孙婆苏密多罗护卫祭马时于信度河畔击败耶槃那骑队（《摩罗维迦与火友王》）。', start_precision='circa', end_precision='circa', certainty='disputed'))
EVS.append(ev('Embassy of Heliodorus to Vidiśā', '赫利奥多罗斯出使毗底沙', 'evt.treaty', -113, -113, [(SHU, 'party', ''), (IGK, 'party', '')],
              'Heliodorus, ambassador of the Indo-Greek king Antialcidas of Taxila, set up a Garuda pillar to Vāsudeva at Besnagar in the reign of Bhagabhadra.',
              '塔克西拉印度-希腊王安提亚尔基达斯之使者赫利奥多罗斯，于婆伽跋陀罗在位时在贝斯那加尔立迦楼罗柱献婆薮提婆。', wikidata='Q1854330', start_precision='circa', end_precision='circa'))
EVS.append(ev('Vasudeva Kanva\'s coup', '婆薮提婆·甘婆政变', 'evt.coup', -73, -73, [(SHU, 'party', 'end'), (KAN, 'party', 'start')],
              'The minister Vasudeva Kanva killed the last Shunga king Devabhuti and founded the Kanva dynasty.',
              '大臣婆薮提婆·甘婆杀末代巽伽王提婆菩提，建立甘婆王朝。', certainty='probable'))
EVS.append(ev('Fall of the Kanva dynasty', '甘婆王朝之亡', 'evt.invasion', -28, -28, [(KAN, 'party', 'end'), (SAT, 'party', '')],
              'The Satavahanas defeated the last Kanva king Susarman (the Puranas name the Andhra Balipuccha); the defeat was local, and Magadha later passed to the Mitra kings of Kauśāmbī.',
              '百乘王朝击败末代甘婆王苏沙尔曼（往世书称安达罗王巴利普查）；此败仅为地方性事件，其后摩揭陀归憍赏弥之密多罗诸王。', start_precision='circa', end_precision='circa', certainty='disputed'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 9. exclusions (§2a; S151 records)
d.add_exclusion(name_en='Ganweriwala', name_zh='甘维里瓦拉', start=-2600, end=-1900, start_precision='century', end_precision='century', region_id=SA, outcome='i4',
                source='enwiki;kenoyer1997', reason_en='One of Kenoyer\'s five large Indus cities (about 80 ha), a mound in Cholistan that has not been excavated: its size alone shows none of the tier C criteria (T-C1, T-C5; R5 a, standards v1.49) (S151 C006, recorded in S152)',
                reason_zh='凯诺耶所列印度河五大城市之一（约80公顷），位于乔利斯坦，未经发掘：仅凭规模不能显示任何C级标准（T-C1、T-C5；R5 a，标准v1.49）（S151 C006，S152记录）')
if not A2:
    d.add_exclusion(name_en='Rakhigarhi', name_zh='拉吉加里', start=-2600, end=-1900, start_precision='century', end_precision='century', region_id=SA, outcome='i4',
                    source='enwiki;kenoyer1997', reason_en='The largest Ghaggar–Hakra city of the mature Harappan phase (S151 C005, tested in S152, D2 b): seals, standard weights and a fortification wall are known, but excavation of the 350-ha site is partial and neither a citadel nor the public character of the granary is established, so the three tier C criteria are not all shown (R5 a, standards v1.49)',
                    reason_zh='成熟哈拉帕期加格尔—哈克拉河流域最大城市（S151 C005，S152检验，D2 b）：已知印章、标准砝码与城墙，然350公顷遗址仅部分发掘，卫城与粮仓之公共性质均未确立，故未完全显示C级三项标准（R5 a，标准v1.49）')

# ------------------------------------------------------------------ 10. flags (§7c, strict; rows in notes/review/S3-G04-flag-check.csv): none attested

# ------------------------------------------------------------------ 11. administrations (W10): none (the batch's land passes from polity to polity)

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, checked 2026-11-14)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(KOS, 'Janapada of Kosala', 'same', 'Q756854', 'Snapshots 600–451 BCE (4,990 km², a symbolic polygon round the capital)', '快照前600—前451年（4,990平方公里，都城周围之象征性多边形）')
CW(KAS, 'Janapada of Kāśī', 'same', 'Q12660335', 'Snapshots 600–451 BCE; this polity ends c. 600 BCE (date_check)', '快照前600—前451年；本政权约前600年终（date_check）')
CW(ANG, 'Janapada of Anga', 'same', 'Q1155818', 'Snapshots 600–501 BCE (5,578 km²)', '快照前600—前501年（5,578平方公里）')
CW(VAJ, 'Janapada of Vajji', 'same', 'Q605199', 'Snapshots 600–481 BCE (5,163 km²)', '快照前600—前481年（5,163平方公里）')
CW(MAL, 'Janapada of Malla', 'same', 'Q1376303', 'Snapshots 600–451 BCE (5,486 km²)', '快照前600—前451年（5,486平方公里）')
CW(VAT, 'Janapada of Vatsa', 'same', 'Q1331184', 'Snapshots 600–451 BCE (4,015 km²)', '快照前600—前451年（4,015平方公里）')
CW(HAR, 'Janapada of Magadha', 'part', 'Q234009', 'Magadha before the Haryanka entity (600–501 BCE); the data counts Magadha from Bimbisāra', 'Cliopatria诃黎实体之前之摩揭陀（前600—前501年）；本数据自频毗娑罗计摩揭陀')
CW(HAR, 'Magadha - Haryanka dynasty', 'same', 'Q12459974', 'Snapshots 500–405 BCE on a later chronology (the data: 544–413 BCE; date_check)', '快照前500—前405年，所用纪年较晚（本数据：前544—前413年；date_check）')
CW(SHA, 'Magadha - Shaishunaga dynasty', 'same', 'Q972165', 'Snapshots 404–334 BCE (797,305 km²)', '快照前404—前334年（797,305平方公里）')
CW(NAN, 'Nanda Empire', 'same', 'Q949268', 'Snapshots 333–319 BCE (1.41–1.56 million km²)', '快照前333—前319年（141万至156万平方公里）')
CW(MAU, 'Maurya Empire', 'same', 'Q62943', 'Snapshots 318–171 BCE (peak 3.95 million km², 256–226 BCE); the end is 14 years late (185 BCE): date_check', '快照前318—前171年（高峰394.6万平方公里，前256—前226年）；终年晚十四年（前185年）：date_check')
CW(SHU, 'Shunga Empire', 'same', 'Q651377', 'Snapshots 170–67 BCE (1.14–1.16 million km²)', '快照前170—前67年（114万至116万平方公里）')
CW(KAN, 'Kanva Dynasty', 'same', 'Q784974', 'Snapshots 66–28 BCE; its 1.16 million km² repeats the Shunga outline (not used for the measure)', '快照前66—前28年；其116万平方公里沿用巽伽轮廓（未用于面积）')
for pid in (MOH, HRP, DHO) + ((RAK,) if RAK else ()):
    CW(pid, 'Indus Valley Civilization', 'part', 'Q42534', 'One of the centre-states inside Cliopatria\'s single Indus entity (3000–1701 BCE; 755 thousand km² for 2300–1801 BCE)', 'Cliopatria单一印度河实体（前3000—前1701年；前2300—前1801年为75.5万平方公里）内之中心城邦之一')

# ------------------------------------------------------------------ 13. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #7 Maurya Empire, Ashoka (P00105-02; kept as fixed);
#     #6 Western Qin (typical small state), #14 Old Kingdom of Egypt (for the Indus centres), Liangzhu (G01 tier C)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
T_IA = g('C', 'Iron Age Gangetic technology: iron tools, wet rice and the Northern Black Polished Ware.', '恒河铁器时代技术：铁器、水稻与北方黑色磨光陶。')
RT = {}
RT[KOS] = [CC(g('B', 'Śrāvastī among the six great cities; merchant patrons such as Anāthapiṇḍika.', '舍卫城为六大城之一；有给孤独长者等商人施主。'),
              g('B', 'Conquered Kāśī, the Sakyas and Koliyas; fought Magadha on equal terms.', '征服迦尸、释迦与拘利；与摩揭陀势均力敌。'),
              g('B', 'Śrāvastī\'s Jetavana, the Buddha\'s main residence; Kāṇva Vedic school and the Upaniṣads.', '舍卫城祇园为佛陀主要住处；甘婆吠陀学派与奥义书。'), T_IA,
              g('C', 'Ministers and council around the king; tributary republics.', '国王左右有大臣与议事；附属诸共和国。'), le('C', 'ordinary for the region.', '本地区一般水平。'))]
RT[KAS] = [CC(g('B', 'Vārāṇasī the chief city of the Jātakas, famed for its cloth.', '本生经以波罗奈为首城，以布帛著称。'),
              le('C', 'its kings conquered Kosala at times, then lost to it.', '其王时而征服拘萨罗，终为其所灭。'),
              g('B', 'Ajātaśatru of Kāśī debates in the Upaniṣads; a centre of Vedic learning.', '迦尸王阿阇世见于奥义书之论辩；吠陀学术中心。'), T_IA,
              le('C', 'kings of changing houses.', '王族屡易。'), le('C', 'ordinary for the region.', '本地区一般水平。'))]
RT[ANG] = [CC(g('B', 'Campā a commercial port; traders sailed to Suvarṇabhūmi.', '瞻波为商港；商人航往金地。'),
              g('C', 'Held Magadha for a time under Dadhivāhana; then conquered.', '达迪瓦哈纳时一度据有摩揭陀；后被征服。'),
              le('C', 'one of the Vedic kingdoms of the east.', '东方吠陀王国之一。'), T_IA,
              le('C', 'hereditary kingship.', '世袭王权。'), le('C', 'ordinary for the region.', '本地区一般水平。'))]
RT[VAJ] = [CC(g('B', 'Vesālī a large, wealthy city controlling the Ganges ferry at Koṭigāma.', '毗舍离为富庶大城，控制恒河渡口拘提村。'),
              g('C', 'Resisted Magadha for sixteen years before defeat.', '抵抗摩揭陀十六年后败亡。'),
              g('B', 'Birthplace of Mahāvīra; Vesālī a bastion of Jainism.', '大雄出生地；毗舍离为耆那教重镇。'), le('C', 'standard Gangetic technology.', '恒河地区通行技术。'),
              g('B', 'Republican assembly and a confederate council of eighteen.', '共和大会与十八人联盟议会。'), le('C', 'ordinary for the region.', '本地区一般水平。'))]
RT[MAL] = [CC(le('C', 'farming towns of the Terai edge.', '特莱边缘之农业城镇。'), le('C', 'fought with the Vajjian league.', '随跋耆联盟作战。'),
              g('C', 'The Buddha\'s death at Kusinārā; relic stupas.', '佛陀入灭于拘尸那揭罗；舍利塔。'), le('C', 'standard Gangetic technology.', '恒河地区通行技术。'),
              g('C', 'Assemblies in the santhāgāra; two rival republics.', '议事堂大会；两共和国不和。'), le('C', 'ordinary for the region.', '本地区一般水平。'))]
RT[VAT] = [CC(g('C', 'Kauśāmbī a trading city on the Yamunā route.', '憍赏弥为亚穆纳河商路上之商城。'), g('C', 'Raided Campā; Udayana captive of Avanti.', '袭瞻波；优填王为阿槃提所囚。'),
              g('C', 'Udayana\'s court later celebrated in Sanskrit drama.', '优填王宫廷为后世梵剧所称颂。'), le('C', 'standard Gangetic technology.', '恒河地区通行技术。'),
              le('C', 'hereditary kingship with regencies.', '世袭王权，间有摄政。'), le('C', 'ordinary for the region.', '本地区一般水平。'))]
RT[HAR] = [CC(g('B', 'Control of the Ganges trade after Aṅga; roads from Rājagṛha.', '得鸯伽后控制恒河贸易；自王舍城修路。'),
              g('B', 'Annexed Aṅga, Kosala and the Vajjian league.', '吞并鸯伽、拘萨罗与跋耆联盟。'),
              g('B', 'Patron of the Buddha and Mahāvīra; First Buddhist Council at Rājagṛha.', '护持佛陀与大雄；王舍城第一次佛教结集。'),
              g('B', 'Catapults and scythed chariots against Vesālī; the fort of Pāṭaligrāma.', '以投石机与镰刀战车攻毗舍离；筑华氏村城堡。'),
              g('B', 'High officers (mahāmātras) and village headmen under the king.', '国王之下设大臣与村长。'), le('C', 'ordinary for the region.', '本地区一般水平。')),
           CC(g('B', 'Pāṭaliputra built at the Son–Ganges confluence.', '于宋河与恒河汇流处筑华氏城。'), le('C', 'no new conquests recorded.', '无新征伐之记载。'),
              le('C', 'ordinary for the region.', '本地区一般水平。'), g('C', 'Fortified river capital.', '筑有城防之河畔都城。'),
              g('C', 'Repeated parricides ended in a popular revolt.', '屡屡弑父，终致民变。'), le('C', 'ordinary for the region.', '本地区一般水平。'))]
RT[SHA] = [CC(g('B', 'Revenues of the whole middle Ganges with Avanti.', '据恒河中游连同阿槃提之财赋。'), g('B', 'Destroyed the power of Avanti and annexed Vatsa.', '摧毁阿槃提之势并吞跋蹉。'),
              g('B', 'Second Buddhist Council at Vesālī under Kalashoka.', '迦罗阿育王时毗舍离第二次佛教结集。'), T_IA,
              g('C', 'Two capitals; joint rule by Kalashoka\'s sons.', '两都；迦罗阿育王诸子共治。'), le('C', 'ordinary for the region.', '本地区一般水平。'))]
RT[NAN] = [CC(g('B', 'Proverbial treasury; heavy taxation; punch-marked coinage.', '府库之富见称；重税；打印币。'), g('A', 'Greeks reported 200,000 infantry and thousands of elephants; Alexander\'s army turned back.', '希腊人记载步兵二十万、战象数千；亚历山大之军折返。'),
              le('C', 'Jain and Brahmanical patronage.', '护持耆那教与婆罗门。'), T_IA,
              g('B', 'First state over the whole Gangetic plain, with a standing army and revenue system.', '首个统辖整个恒河平原之国，有常备军与税制。'), le('C', 'unpopular for its exactions.', '因苛敛而不得民心。'))]
RT[MAU] = [CC(g('A', 'Arthashastra state workshops, the northern trunk road and punch-marked coinage.', '《政事论》官营作坊、北方干道与打印币。'),
              g('A', 'Conquered the Nanda Empire and won Arachosia and Gedrosia from Seleucus I.', '灭难陀帝国，自塞琉古一世取阿拉霍西亚与格德罗西亚。'),
              g('B', 'Megasthenes\' Indica; Jain patronage of Chandragupta.', '麦加斯梯尼《印度记》；旃陀罗笈多护持耆那教。'),
              g('B', 'Timber palace of Pāṭaliputra and the war elephant corps.', '华氏城木构宫殿与战象部队。'),
              g('A', 'Provinces under viceroys, city boards and spies described by Megasthenes and the Arthashastra.', '省督治省，麦加斯梯尼与《政事论》所载城市委员会与密探。'),
              g('B', 'Famine relief ordered in the Sohgaura copper plate.', '索高拉铜版载赈济饥荒之令。')),
           CC(g('A', 'An integrated subcontinental market with state workshops, trunk roads (Uttarapatha) and punch-marked coinage.', '整合次大陆市场，官营作坊、北道等干道与打印币。'),
              g('A', 'Conquered Kalinga (c. 261 BCE) and held nearly the whole subcontinent.', '征服羯陵伽（约前261年），据有几乎整个次大陆。'),
              g('A', 'Ashoka\'s edicts and missions spread Buddhism to Sri Lanka and beyond.', '阿育王敕令与传教使团将佛教传至斯里兰卡等地。'),
              g('B', 'Polished stone pillars and rock-cut architecture of regional importance.', '抛光石柱与石窟建筑具区域意义。'),
              g('A', 'Provincial viceroys, dhamma officials (dhamma-mahamattas) and edicts proclaimed in several languages and scripts.', '设省督与正法官，敕令以多种语言文字颁行。'),
              g('B', 'The edicts record wells, rest houses and medical care for people and animals.', '敕令载修井、设驿舍、为人畜施医。')),
           CC(g('B', 'Trade and coinage continued in the divided empire.', '分裂之帝国中商贸与货币延续。'), g('C', 'Lost the north-west to the Greeks; Kalinga and the Andhras broke away.', '西北失于希腊人；羯陵伽与安达罗脱离。'),
              g('B', 'Dasharatha\'s Nagarjuni caves for the Ajivikas; Samprati\'s Jain patronage.', '达沙拉塔为阿耆毗伽开纳加尔朱尼石窟；三钵罗底护持耆那教。'),
              g('B', 'Rock-cut caves with polished interiors.', '内壁抛光之石窟。'),
              g('C', 'The empire divided between Dasharatha and Samprati; short reigns.', '帝国分属达沙拉塔与三钵罗底；诸王在位短暂。'), le('C', 'ordinary for the region.', '本地区一般水平。'))]
RT[SHU] = [CC(g('C', 'Agrarian revenue of the Gangetic plain after the Maurya contraction.', '孔雀收缩后之恒河平原农业财赋。'), g('B', 'Repelled the Yavanas; Vasumitra\'s victory on the Sindhu; war with Vidarbha.', '击退耶槃那；婆苏密多罗信度河之捷；与毗陀婆之战。'),
              g('B', 'Brahmanical revival: two Ashvamedhas; Patañjali\'s Mahābhāṣya.', '婆罗门教复兴：两次马祭；波颠阇利《大疏》。'), le('C', 'standard technology of the time.', '当时通行技术。'),
              g('C', 'Princely viceroys at Vidiśā and Ayodhyā.', '以王子为毗底沙、阿踰陀总督。'), le('C', 'ordinary for the region.', '本地区一般水平。')),
           CC(g('C', 'Donors\' inscriptions at Bharhut and Sanchi show guild wealth.', '巴尔胡特与桑奇施主铭文显示行会之富。'), le('C', 'no major campaigns recorded.', '无重大征战之记载。'),
              g('B', 'Bharhut and Sanchi railings and gateways; the Heliodorus pillar.', '巴尔胡特与桑奇之栏楯与门楼；赫利奥多罗斯柱。'), le('C', 'standard technology of the time.', '当时通行技术。'),
              g('C', 'Nine short reigns centred on Vidiśā.', '以毗底沙为中心之九代短暂统治。'), le('C', 'ordinary for the region.', '本地区一般水平。'))]
RT[KAN] = [CC(le('C', 'Magadhan agrarian revenue; Kanva coins.', '摩揭陀农业财赋；甘婆钱币。'), le('C', 'fell to the Satavahanas.', '亡于百乘王朝。'),
              le('C', 'Brahmanical court.', '婆罗门宫廷。'), le('C', 'standard technology of the time.', '当时通行技术。'),
              le('C', 'four kings in 45 years.', '四十五年间四王。'), le('C', 'ordinary for the region.', '本地区一般水平。'))]
I_ECO = g('B', 'Standard weights, seal-sealed trade and bead crafts; the Meluhha trade with Mesopotamia.', '标准砝码、加印封之贸易与珠饰工艺；与美索不达米亚之麦路哈贸易。')
I_MIL = le('C', 'few weapons and modest fortifications.', '兵器少，城防有限。')
I_CUL = g('B', 'Indus script and carved steatite seals of a distinctive tradition.', '印度河文字与风格独特之皂石印章。')
I_GOV = g('C', 'Seals and standard weights show administration; no palaces or named rulers known.', '印章与标准砝码显示有管理；未知宫殿或王名。')
RT[MOH] = [CC(I_ECO, I_MIL, I_CUL, g('B', 'Baked-brick planned city with covered drains, wells and the Great Bath.', '烧砖规划城市，有加盖排水沟、水井与大浴池。'), I_GOV,
              g('B', 'Wells and bathing rooms in ordinary houses; covered street drains.', '普通民居有水井与浴室；街道有加盖排水沟。'))]
RT[HRP] = [CC(I_ECO, I_MIL, I_CUL, g('B', 'Planned baked-brick city with craft quarters for beads and metal.', '烧砖规划城市，设珠饰与金属工坊区。'), I_GOV,
              g('C', 'Drained streets and separate craft and housing areas.', '街道有排水，手工业区与居住区分开。'))]
RT[DHO] = [CC(I_ECO, I_MIL, g('B', 'The inscribed signboard, the longest known Indus inscription.', '铭文招牌，已知最长之印度河铭文。'),
              g('B', 'Sixteen stone-cut reservoirs and channels, an early large water-conservation system.', '十六座石凿水库与水渠，早期大型蓄水系统。'), I_GOV,
              g('B', 'Reservoirs secured water for a desert-island city.', '水库为沙漠岛城保障供水。'))]
if RAK:
    RT[RAK] = [CC(g('C', 'A regional trade centre with bead-making and standard chert weights.', '区域贸易中心，有珠饰制作与标准燧石砝码。'), I_MIL, I_CUL,
                  le('C', 'planned mud-brick town with drains.', '有排水之泥砖规划城镇。'), I_GOV, le('C', 'ordinary for the region.', '本地区一般水平。'))]
RSRC = {MAU: 'enwiki;cliopatria', MOH: 'enwiki;kenoyer1997', HRP: 'enwiki;kenoyer1997', DHO: 'enwiki;kenoyer1997'}
if RAK:
    RSRC[RAK] = 'enwiki;kenoyer1997'
for pid in B1:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        kw = {}
        if sid == 'P00105-02':
            kw = dict(note_en='Anchor #7 (rubric v2.1 §5): grades and lines fixed by the anchor.', note_zh='锚定政权第7号（评分标准v2.1 §5）：等级与理由依锚定。')
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE, **f, **kw)
for pid in B1:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in B1:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
print('S152 applied with', SW, 'adds:', NEW, 'events:', len(EVS))
