"""S23 — Stage 2.6, regional pass G03, batch B1: South Asia to c. 550 (45 polities).

The Vedic janapadas and Mahajanapadas, Magadha (Haryanka to Maurya), the Sangam kingdoms, the Indo-Greek, Indo-Scythian,
Indo-Parthian, Kushan and Satrap states, the Satavahanas, Guptas and their contemporaries, early Sri Lanka and the
Licchavis of Nepal. Spans checked against English Wikipedia. Rules applied: R2, §3.3, §3.3a, I5 V1–V3, A.3/A.7, §6.1
(uncertain dates), §10 (evidence tiers).
Decisions are switches below (see notes/sessions/2026-11-02-S23-G03-B1.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S23_G03_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S23) -----------------------------------------------------------------------------------------
TIERS_CIRCA = True        # D1: legendary/literary polities to tier B; approximate dates marked circa (all were 'exact')
PANDYA_SPLIT = True       # D2: Pandya split into Early (to c. 300), First Empire (c. 560–920), Second Empire (1216–1345)
TENKASI_DROP = True       # D2b: the Tenkasi Pandyas (1422–1618), Vijayanagara/Nayak feudatories, are not a polity (I5)
NANDA_MAURYA_322 = True   # D3: Nanda ends and Maurya begins c. 322 BCE (Wikipedia), not 321/320
INDO_SCYTHIAN_20 = True   # D4: Indo-Scythian Kingdom c. 85 BCE – c. 20 CE; later Saka rule is the Satraps (separate polities)
SATRAPS_SPLIT = True      # D5: Kshaharata satraps (c. 35–c. 124) split from the Western Satraps (Kardamaka, c. 78–415) (R2)
LICCHAVI = True           # D6: Licchavis of Nepal c. 400–879 (Wikipedia); 10 kings added
SATAVAHANA = True         # D7: Satavahanas kept as one polity, no gap (the Kshatrapa interregnum is disputed); 10 kings added (Saka-era chronology)

d = Data('.', session='S23')
W = 'enwiki'

JANAPADAS = ['P00025', 'P00032', 'P00034', 'P00035', 'P00036', 'P00054', 'P00072', 'P00074', 'P00075', 'P00076',
             'P00079', 'P00080', 'P00081', 'P00084', 'P00086']
B1 = JANAPADAS + ['P00087', 'P00088', 'P00091', 'P00092', 'P00099', 'P00102', 'P00105', 'P00110', 'P00115', 'P00125',
                  'P00128', 'P00132', 'P00134', 'P00136', 'P00138', 'P00145', 'P00148', 'P00149', 'P00159', 'P00163',
                  'P00173', 'P00178', 'P00181', 'P00182', 'P00213', 'P00220', 'P00227', 'P00228', 'P00231', 'P00240']
EXACT = {('P00173', 'start'), ('P00231', 'end'), ('P00240', 'start'), ('P00091', 'end')}   # Gupta era 319; Harsha 647; Badami 543; 1017


def clone(pid, *, fields, start, end, phase_en, phase_zh='', note_en='', note_zh='', reason):
    """New polity with the parent's grades and attributes (flagged for Stage 3 review)."""
    P = d.polity(pid)
    f = {k: P[k] for k in ('region_id', 'region2_id', 'present_day_codes', 'evidence_tier')}
    f.update(fields)
    rat = next(r for r in d.t['ratings'] if r['scope_id'] == pid)
    grades = {k: rat[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}
    attrs = [{k: a[k] for k in ('attribute', 'value_id', 'role')} for a in d.t['polity_attributes']
             if a['polity_id'] == pid and not a['start']]
    nid = d.add_polity(fields=f, spans=[{'start': start, 'end': end, 'start_precision': 'circa', 'end_precision': 'circa',
                                         'certainty': 'disputed', 'note_en': note_en, 'note_zh': note_zh}],
                       phases=[{'name_en': phase_en, 'name_zh': phase_zh, 'start': start, 'end': end}],
                       ratings=grades, attributes=attrs, source=W, reason_en=reason)
    d._say(f'{nid} {d.label(nid)}: grades and attributes copied from {pid}; review them')
    return nid


def kings(pid, rows, title, certainty='', precision='circa'):
    for n, z, s, e in rows:
        d.add_ruler(pid, role='monarch', title_id=title, name_en=n, name_zh=z, start=s, end=e, start_precision=precision,
                    end_precision=precision, certainty=certainty, source=W, reason='king per English Wikipedia list')


# ======================================================================================================================
# D1 evidence tiers and uncertain dates
# ======================================================================================================================
if TIERS_CIRCA:
    for pid in JANAPADAS + ['P00088', 'P00110', 'P00115']:
        d.set_polity(pid, evidence_tier='B', source=W)
    for pid in JANAPADAS:
        d.set_span(pid, certainty='disputed', source=W,
                   note_en='Known from Vedic, Puranic, Buddhist and Jain texts; dates approximate',
                   note_zh='见于吠陀、往世书、佛教及耆那教文献；年代为约数')
    for pid in B1:
        for s in d.spans(pid):
            kw = {}
            if s['start_precision'] in ('', 'exact') and (pid, 'start') not in EXACT:
                kw['start_precision'] = 'circa'
            if s['end'] and s['end_precision'] in ('', 'exact') and (pid, 'end') not in EXACT:
                kw['end_precision'] = 'circa'
            if kw:
                d.set_span(pid, int(s['span_no']), source=s['source'] or W, **kw)

# ======================================================================================================================
# D2 Pandyas
# ======================================================================================================================
if PANDYA_SPLIT:
    first = d.split('P00099', 560, source=W, link='',
                    new={'name_en': 'First Pandyan Empire', 'name_zh': '第一潘地亚帝国', 'founder_en': 'Kadungon', 'founder_zh': '卡敦贡',
                         'evidence_tier': 'A',
                         'note_en': 'Kadungon restored Pandya rule after the Kalabhra interregnum (c. 560/590); ended by the Chola conquest (920)',
                         'note_zh': '卡敦贡于卡拉布拉空位期后恢复潘地亚统治（约560/590）；920年为朱罗所灭'},
                    reason_en='restoration after the Kalabhra interregnum (gap > 25 years, §3.3)', reason_zh='卡拉布拉空位期后复国（间隔>25年，§3.3）')
    second = d.split(first, 1216, source=W, link='',
                     new={'name_en': 'Second Pandyan Empire', 'name_zh': '第二潘地亚帝国', 'founder_en': 'Maravarman Sundara Pandyan I',
                          'founder_zh': '摩罗跋摩·孙陀罗·潘地亚一世', 'evidence_tier': 'A',
                          'note_en': 'Pandya revival under Maravarman Sundara Pandyan I (1216) after three centuries of Chola dominance',
                          'note_zh': '摩罗跋摩·孙陀罗·潘地亚一世（1216）于朱罗统治三百年后复兴潘地亚'},
                     reason_en='revival after the Chola period (gap > 25 years, §3.3)', reason_zh='朱罗时期后复兴（间隔>25年，§3.3）')
    d.set_polity('P00099', name_en='Early Pandyan Kingdom', name_zh='早期潘地亚王国', evidence_tier='B', source=W)
    d.set_span('P00099', end=300, end_precision='circa', certainty='disputed', drop_phases=True, source=W,
               note_en='Sangam-age Pandyas (Korkai, Madurai), known from Tamil-Brahmi inscriptions and Sangam poetry; eclipsed in the Kalabhra interregnum',
               note_zh='桑伽姆时代之潘地亚（科凯、马杜赖），见于泰米尔婆罗米碑铭与桑伽姆诗歌；于卡拉布拉空位期湮没')
    d.set_span(first, end=920, start_precision='circa', drop_phases=True, source=W,
               note_en='Kadungon (c. 560 or 590) to the expulsion of Rajasimha II by Parantaka I Chola (920)',
               note_zh='卡敦贡（约560或590年）至920年朱罗帕兰塔卡一世逐罗阇僧诃二世')
    for r in d.rulers(first):
        if int(r['start']) >= 1100:
            d.delete_ruler(r['ruler_id'], source=W, reason='Pandya prince under Chola suzerainty (1101–1216), not a sovereign ruler (I5)')
    d.set_span(second, end=1345, drop_phases=True, source=W,
               note_en='1216 to 1345; Madurai was lost to the Delhi Sultanate (1311, 1323) while the Pandyas held the far south (§3.3a)',
               note_zh='1216—1345年；马杜赖于1311、1323年失于德里苏丹国，潘地亚仍据最南部（§3.3a）')
    if TENKASI_DROP:
        for r in d.rulers(second):
            if int(r['start']) >= 1400:
                d.delete_ruler(r['ruler_id'], source=W, reason='Tenkasi Pandya, a Vijayanagara/Nayak feudatory (I5)')
    d.add_relation(first, 'P00099', 'restoration_of', source=W)
    d.add_relation(second, first, 'restoration_of', source=W)
    d.add_lineage('Pandya', '潘地亚', ['P00099', first, second], source=W,
                  note_en='The Pandya house across the Kalabhra interregnum and the Chola period',
                  note_zh='跨越卡拉布拉空位期与朱罗时期之潘地亚王室')

# ======================================================================================================================
# D3–D7
# ======================================================================================================================
if NANDA_MAURYA_322:
    d.set_span('P00102', end=-322, source=W)
    d.set_ruler(d.rulers('P00102')[-1]['ruler_id'], end=-322, source=W, reason='overthrown c. 322 BCE')
    d.set_span('P00105', start=-322, source=W)
    d.set_ruler(d.rulers('P00105')[0]['ruler_id'], start=-322, source=W, reason='accession c. 322 BCE')
    if not any(r['from_id'] == 'P00102' and r['to_id'] == 'P00105' for r in d.t['relations']):
        d.add_relation('P00102', 'P00105', 'succeeded_by', source=W)

if INDO_SCYTHIAN_20:
    d.set_span('P00136', end=20, end_precision='circa', certainty='disputed', drop_phases=True, source=W,
               note_en='Maues (c. 85 BCE) to the loss of Gandhara to the Indo-Parthians (c. 20 CE); later Saka rule is recorded as the '
                       'Western Satraps (and Kshaharatas); Wikipedia’s 150 BCE–400 CE counts all of them',
               note_zh='自毛埃斯（约前85年）至约20年犍陀罗失于印度-帕提亚；此后塞种统治另列为西萨特拉普（及卡沙哈拉塔）；维基百科前150—400年合计其全部')
    kings('P00136', (('Maues', '毛埃斯', -85, -60), ('Azes I', '阿泽斯一世', -47, -25), ('Azilises', '阿齐利塞斯', -25, -10)),
          'title.king', certainty='disputed')

if SATRAPS_SPLIT:
    d.set_polity('P00149', founder_en='Chastana', founder_zh='查斯塔纳', source=W)
    d.set_span('P00149', start=78, certainty='disputed', drop_phases=True, source=W,
               note_en='Kardamaka line from Chastana (c. 78, or c. 120–130 by other readings of the Saka era) to the Gupta conquest '
                       '(c. 415); the earlier Kshaharata satraps are a separate polity',
               note_zh='自查斯塔纳（约78年，另说约120—130年）之卡尔达马卡系至约415年为笈多所灭；此前之卡沙哈拉塔另列')
    kings('P00149', (('Chastana', '查斯塔纳', 78, 130), ('Rudradaman I', '楼陀罗达曼一世', 130, 150)), 'title.king', certainty='disputed')
    ks = clone('P00149', fields={'name_en': 'Kshaharata Satraps', 'name_zh': '卡沙哈拉塔萨特拉普', 'founder_en': 'Abhiraka',
                                 'founder_zh': '阿比拉卡', 'note_en': '', 'note_zh': ''},
               start=35, end=124, phase_en='Kshaharata rule', phase_zh='卡沙哈拉塔统治',
               note_en='Saka satraps of Gujarat and the western Deccan (Bhumaka, Nahapana); ended when Gautamiputra Satakarni defeated '
                       'Nahapana (c. 124; others date Nahapana c. 54–100)',
               note_zh='古吉拉特及西德干之塞种总督（布玛卡、纳哈帕纳）；约124年乔达弥子·娑多迦尼败纳哈帕纳而亡（另说纳哈帕纳约54—100年）',
               reason='Kshaharata satraps, a different house from Chastana’s (R2)')
    kings(ks, (('Bhumaka', '布玛卡', 35, 50), ('Nahapana', '纳哈帕纳', 100, 124)), 'title.king', certainty='disputed')
    d.add_relation(ks, 'P00149', 'succeeded_by', source=W)

if LICCHAVI:
    d.set_span('P00213', start=400, end=879, start_precision='circa', end_precision='circa', drop_phases=True, source=W,
               note_en='Earliest inscription Manadeva I, 464 (three earlier kings named); last inscription 733; kings recorded to 879',
               note_zh='最早碑铭为摩那天一世464年碑（载此前三王）；末碑733年；王名记至879年')
    kings('P00213', (('Manadeva I', '摩那天一世', 464, 505), ('Vasantadeva', '婆珊多天', 506, 532), ('Shivadeva I', '湿婆天一世', 590, 604),
                     ('Amshuverma', '鸯输伐摩', 605, 621), ('Udayadeva', '优陀耶天', 621, 624), ('Narendradeva', '那连提婆', 643, 679),
                     ('Shivadeva II', '湿婆天二世', 694, 705), ('Jayadeva II', '阇耶天二世', 713, 733),
                     ('Shankaradeva II', '商羯罗天二世', 748, 749), ('Manadeva IV', '摩那天四世', 875, 879)), 'title.king')
    for r in d.rulers('P00213'):
        if r['name_en'] == 'Amshuverma':
            d.set_ruler(r['ruler_id'], source=W, reason='Thakuri minister who married into the dynasty',
                        note_en='Mahasamanta who married Shivadeva I’s daughter and succeeded him', note_zh='大封臣，娶湿婆天一世之女而继位')

if SATAVAHANA:
    d.set_span('P00134', certainty='disputed', source=W,
               note_en='Short chronology (Simuka before 100 BCE) as in the Wikipedia list; a Kshatrapa interregnum c. 25 BCE–86 CE is '
                       'proposed by some and disputed, so not recorded as a gap; the long chronology starts c. 228 BCE',
               note_zh='采维基百科列表之短年表（西牟迦前100年以前）；有学者主张约前25—86年为克沙特拉帕空位期，有争议，不计为间断；长年表始于约前228年')
    kings('P00134', (('Simuka', '西牟迦', -120, -100), ('Kanha', '甘诃', -100, -70), ('Satakarni I', '娑多迦尼一世', -70, -60),
                     ('Satakarni II', '娑多迦尼二世', -50, -25), ('Gautamiputra Satakarni', '乔达弥子·娑多迦尼', 106, 130),
                     ('Vasishthiputra Pulumavi', '婆悉什蒂子·补卢摩维', 130, 158), ('Shiva Sri Satakarni', '湿婆室利·娑多迦尼', 158, 165),
                     ('Shivaskanda Satakarni', '湿婆塞建陀·娑多迦尼', 165, 172), ('Yajna Sri Satakarni', '耶若室利·娑多迦尼', 172, 201),
                     ('Vijaya Satakarni', '毗阇耶·娑多迦尼', 201, 207)),
          'title.king', certainty='disputed')

# ======================================================================================================================
# By rule
# ======================================================================================================================
d.set_ruler('R002493', end=1017, source=W, reason='captured by the Cholas 1017; clipped to the span (A.7)')
d.set_ruler('R002443', start=473, end=495, source=W, reason='Kashyapa I 473–495 (Wikipedia)')
d.save()
