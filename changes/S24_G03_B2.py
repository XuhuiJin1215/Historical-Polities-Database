"""S24 — Stage 2.6, regional pass G03, batch B2: South Asia c. 550–1200 (40 polities).

Early medieval India, Nepal and Sri Lanka: the Chalukyas, Rashtrakutas, Palas, Pratiharas, Cholas, Rajput houses, Kashmir,
Sind and Bengal. Spans checked against English Wikipedia. Rules applied: R2, §3.2, §3.3, §3.3a, I1, I5 V1–V3, A.3/A.7.
Decisions are switches below (see notes/sessions/2026-11-02-S24-G03-B2.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S24_G03_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S24) -----------------------------------------------------------------------------------------
ADD_MISSING = True        # D1: add four missing polities: Chera Perumals (844–1124), Chaulukyas of Gujarat (940–1244),
                          #     Gahadavalas (1089–1197), Lohara dynasty of Kashmir (1003–1320)
W_CHALUKYA = True         # D2: Western Chalukyas 973–1189 (Rashtrakuta feudatories until 973; Someshvara IV exiled 1189);
                          #     the Kalachuri usurpation (1162–1183) is not a gap: Jagadhekamalla III held Banavasi (§3.3a)
KALACHURI_1162 = True     # D2b: Kalachuris of Kalyani from 1162, when Bijjala II became suzerain at Kalyana
E_CHALUKYA_1075 = True    # D3: Eastern Chalukyas end 1075; Vengi then ruled by Chola viceroys (Kulottunga I's sons; A.3)
POLONNARUWA_1215 = True   # D4: Polonnaruwa ends 1215 (Kalinga Magha's conquest, R2); Magha belongs to the Jaffna Kingdom
MEWAR_GAP = True          # D5: Mewar gap 1303–1326 (Alauddin Khalji took Chittor; Sisodia branch restored it, §3.3)

d = Data('.', session='S24')
W = 'enwiki'
B2 = ['P00244', 'P00249', 'P00251', 'P00255', 'P00268', 'P00269', 'P00271', 'P00275', 'P00279', 'P00291', 'P00295',
      'P00300', 'P00305', 'P00310', 'P00312', 'P00314', 'P00332', 'P00334', 'P00342', 'P00349', 'P00351', 'P00357',
      'P00371', 'P00415', 'P00417', 'P00419', 'P00424', 'P00465', 'P00467', 'P00479', 'P00483', 'P00488', 'P00494',
      'P00498', 'P00512', 'P00530', 'P00532', 'P00535', 'P00540', 'P00546']


def new_polity(parent, *, fields, start, end, phase_en, phase_zh, note_en, note_zh, attrs, reason, sp='', ep=''):
    rat = next(r for r in d.t['ratings'] if r['scope_id'] == parent)
    grades = {k: rat[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}
    f = {'region_id': 'reg.south_asia', 'present_day_codes': 'IND', 'evidence_tier': 'A'}
    f.update(fields)
    nid = d.add_polity(fields=f, spans=[{'start': start, 'end': end, 'start_precision': sp, 'end_precision': ep,
                                         'note_en': note_en, 'note_zh': note_zh}],
                       phases=[{'name_en': phase_en, 'name_zh': phase_zh, 'start': start, 'end': end}],
                       ratings=grades, attributes=attrs, source=W, reason_en=reason)
    d._say(f'{nid} {d.label(nid)}: grades copied from {parent} as a placeholder; review in Stage 3')
    return nid


def kings(pid, rows, title, precision='circa', certainty=''):
    for row in rows:
        n, z, s, e = row[:4]
        c = row[4] if len(row) > 4 else certainty
        d.add_ruler(pid, role='monarch', title_id=title, name_en=n, name_zh=z, start=s, end=e, start_precision=precision,
                    end_precision=precision, certainty=c, source=W, reason='king per English Wikipedia')


HINDU = {'attribute': 'religion', 'value_id': 'rel.hinduism', 'role': 'official'}

# ======================================================================================================================
# D1 missing polities
# ======================================================================================================================
if ADD_MISSING:
    chera = new_polity('P00115', fields={'name_en': 'Chera Perumals of Makotai', 'name_zh': '马科泰哲罗佩鲁马尔王朝',
                                         'founder_en': 'Sthanu Ravi Kulasekhara', 'founder_zh': '斯塔努·拉维·库拉塞卡拉'},
                       start=844, end=1124, sp='circa', ep='circa', phase_en='Perumal kingdom', phase_zh='佩鲁马尔王国',
                       note_en='Kingdom of Mahodayapuram (Kodungallur) in Kerala, known from inscriptions from Sthanu Ravi (c. 844) to Rama '
                               'Kulasekhara (c. 1124)',
                       note_zh='喀拉拉之马霍达亚普拉姆（科东格鲁尔）王国，碑铭自斯塔努·拉维（约844年）至拉玛·库拉塞卡拉（约1124年）',
                       attrs=[HINDU, {'attribute': 'language', 'value_id': 'lang.tamil', 'role': 'official'}],
                       reason='missing polity (I1; enwiki Chera Perumals of Makotai)')
    kings(chera, (('Sthanu Ravi Kulasekhara', '斯塔努·拉维·库拉塞卡拉', 844, 870), ('Rama Rajasekhara', '拉玛·拉贾塞卡拉', 870, 883, 'disputed'),
                  ('Vijayaraga', '维贾亚拉加', 883, 895), ('Goda Goda', '戈达·戈达', 895, 905, 'disputed'), ('Goda Ravi', '戈达·拉维', 905, 943),
                  ('Indu Goda', '因杜·戈达', 943, 962, 'disputed'), ('Bhaskara Ravi Manukuladitya', '巴斯卡拉·拉维', 962, 1021),
                  ('Ravi Kota Rajasimha', '拉维·科塔', 1021, 1036, 'disputed'), ('Raja Raja', '罗阇罗阇', 1036, 1089, 'disputed'),
                  ('Rama Kulasekhara', '拉玛·库拉塞卡拉', 1089, 1124)), 'title.king')
    d.add_relation(chera, 'P00115', 'claims_succession_of', source=W,
                   note_en='The Perumals claimed descent from the early historic Cheras', note_zh='佩鲁马尔王朝自称出自早期哲罗')

    chau = new_polity('P00415', fields={'name_en': 'Chaulukya Dynasty', 'name_zh': '遮娄其王朝（古吉拉特）',
                                        'qualifier_en': 'Solankis of Gujarat', 'qualifier_zh': '索兰基',
                                        'founder_en': 'Mularaja', 'founder_zh': '穆拉罗阇'},
                      start=940, end=1244, sp='circa', phase_en='Solanki Gujarat', phase_zh='索兰基古吉拉特',
                      note_en='Mularaja supplanted the last Chavda king c. 940; the Vaghela Visaladeva took the throne in 1244',
                      note_zh='约940年穆拉罗阇取代末代查夫达王；1244年瓦格拉之维沙拉提婆篡位',
                      attrs=[HINDU, {'attribute': 'language', 'value_id': 'lang.sanskrit', 'role': 'official'},
                             {'attribute': 'capital', 'value_id': 'place.anahilavada', 'role': 'symbolic'}],
                      reason='missing polity (I1; enwiki Chaulukya dynasty)')
    kings(chau, (('Mularaja', '穆拉罗阇', 941, 996), ('Chamundaraja', '查蒙达罗阇', 996, 1008), ('Vallabharaja', '瓦拉巴罗阇', 1008, 1008),
                 ('Durlabharaja', '杜尔拉巴罗阇', 1008, 1022), ('Bhima I', '毗摩一世', 1022, 1064), ('Karna', '迦尔纳', 1064, 1092),
                 ('Jayasimha Siddharaja', '阇耶僧诃·悉陀罗阇', 1094, 1143), ('Kumarapala', '鸠摩罗波罗', 1143, 1172),
                 ('Ajayapala', '阿阇耶波罗', 1172, 1175), ('Mularaja II', '穆拉罗阇二世', 1175, 1178), ('Bhima II', '毗摩二世', 1178, 1240),
                 ('Tribhuvanapala', '特里布婆那波罗', 1240, 1244)), 'title.king')
    if not any(r['from_id'] == 'P00295' and r['to_id'] == chau for r in d.t['relations']):
        d.add_relation('P00295', chau, 'succeeded_by', source=W)

    gaha = new_polity('P00305', fields={'name_en': 'Gahadavala Dynasty', 'name_zh': '伽哈达瓦拉王朝', 'founder_en': 'Chandradeva',
                                        'founder_zh': '旃陀罗提婆'},
                      start=1089, end=1197, sp='circa', phase_en='Kannauj and Varanasi', phase_zh='曲女城与瓦拉纳西',
                      note_en='Chandradeva (independent before 1089) to Harishchandra’s last inscription (1197); Jayachandra was killed by '
                              'the Ghurids at Chandawar (1194)',
                      note_zh='旃陀罗提婆（1089年前独立）至诃利旃陀罗末碑（1197）；1194年阇耶旃陀罗于钱达瓦尔为古尔王朝所杀',
                      attrs=[HINDU, {'attribute': 'language', 'value_id': 'lang.sanskrit', 'role': 'official'}],
                      reason='missing polity (I1; enwiki Gahadavala dynasty)')
    kings(gaha, (('Chandradeva', '旃陀罗提婆', 1089, 1103), ('Madanapala', '摩陀那波罗', 1104, 1113), ('Govindachandra', '哥文陀旃陀罗', 1114, 1155),
                 ('Vijayachandra', '毗阇耶旃陀罗', 1155, 1169), ('Jayachandra', '阇耶旃陀罗', 1170, 1194),
                 ('Harishchandra', '诃利旃陀罗', 1194, 1197)), 'title.king')

    loh = new_polity('P00349', fields={'name_en': 'Lohara Dynasty', 'name_zh': '洛哈拉王朝', 'present_day_codes': 'IND;PAK',
                                       'founder_en': 'Sangramaraja', 'founder_zh': '僧伽罗摩罗阇'},
                     start=1003, end=1320, phase_en='Kashmir under the Loharas', phase_zh='洛哈拉治下之克什米尔',
                     note_en='Sangramaraja succeeded his aunt Didda (1003); the second Lohara line (Uchchala, 1101) was a branch of the same '
                             'house (§3.2); ended by Zulju’s invasion and Suhadeva’s flight (1320)',
                     note_zh='1003年僧伽罗摩罗阇继其姑母迪达；第二洛哈拉系（乌恰拉，1101）为同一王室支系（§3.2）；1320年祖尔朱入侵、苏哈提婆出逃而终',
                     attrs=[HINDU, {'attribute': 'language', 'value_id': 'lang.sanskrit', 'role': 'official'}],
                     reason='missing polity (I1; enwiki Lohara dynasty)')
    kings(loh, (('Sangramaraja', '僧伽罗摩罗阇', 1003, 1028), ('Ananta', '阿难多', 1028, 1063), ('Kalasha', '迦拉沙', 1063, 1089),
                ('Harsha', '曷利沙', 1089, 1101), ('Uchchala', '乌恰拉', 1101, 1111), ('Sussala', '苏萨拉', 1112, 1128),
                ('Jayasimha', '阇耶僧诃', 1128, 1155), ('Suhadeva', '苏哈提婆', 1301, 1320)), 'title.king', precision='')
    d.add_relation('P00349', loh, 'succeeded_by', source=W)

# ======================================================================================================================
# D2–D5
# ======================================================================================================================
if W_CHALUKYA:
    d.set_span('P00424', start=973, end=1189, drop_phases=True, source=W,
               note_en='Tailapa II, a Rashtrakuta feudatory from 957, overthrew Karka II in 973; Kalyani was held by the Kalachuris '
                       '1162–1183 while Jagadhekamalla III kept Banavasi; Someshvara IV was driven out by the Seunas in 1189',
               note_zh='泰拉帕二世957年起为罗湿陀罗拘陀封臣，973年推翻迦尔卡二世；1162—1183年卡利亚尼为卡拉丘里所据，阇格德卡摩罗三世仍保巴纳瓦西；1189年苏美湿伐罗四世为塞乌纳所逐')
    d.set_ruler('R007182', start=973, source=W, reason='clipped to the span (A.7); feudatory from 957')
    d.set_ruler('R007193', end=1189, source=W, reason='exiled 1189')
if KALACHURI_1162:
    d.set_span('P00535', start=1162, source=W,
               note_en='Bijjala II became suzerain at Kalyana in 1162 (feudatory before); Someshvara IV restored the Chalukyas c. 1183',
               note_zh='1162年比贾拉二世于卡利亚纳称宗主（此前为封臣）；约1183年苏美湿伐罗四世恢复遮娄其')
    d.set_ruler('R009031', start=1162, source=W, reason='clipped to the span (A.7)')
if E_CHALUKYA_1075:
    d.set_span('P00268', end=1075, drop_phases=True, source=W,
               note_en='Vengi passed under Chola control when Kulottunga I, himself an Eastern Chalukya, named his sons viceroys (c. 1075)',
               note_zh='约1075年本身出自东遮娄其之库洛同伽一世命诸子为总督，文吉归朱罗控制')
    for r in d.rulers('P00268'):
        if int(r['start']) >= 1075:
            d.delete_ruler(r['ruler_id'], source=W, reason='Chola viceroy of Vengi (A.3)')
    for r in d.rulers('P00268'):
        if r['end'] and int(r['end']) > 1075:
            d.set_ruler(r['ruler_id'], end=1075, source=W, reason='clipped to the span (A.7)')
if POLONNARUWA_1215:
    d.set_span('P00483', end=1215, drop_phases=True, source=W,
               note_en='Ended by Kalinga Magha’s conquest (1215); Magha’s rule is recorded under the Jaffna Kingdom',
               note_zh='1215年迦陵伽·摩伽征服而亡；摩伽之统治记于贾夫纳王国')
    d.delete_ruler('R008058', source=W, reason='Kalinga Magha, recorded under the Jaffna Kingdom (R009367)')
if MEWAR_GAP:
    d.add_gap('P00255', last_year=1303, resume_year=1326, source=W,
              reason_en='Alauddin Khalji took Chittor (1303); Hammir Singh of the Sisodia branch recovered it (1326)',
              note_en='Restored by Hammir Singh of the Sisodia branch of the Guhila house (1326; §3.3, gap 23 years); ends with the '
                      'British treaty of 1818 (I2)',
              note_zh='1326年古希拉王室西索迪亚支系之哈米尔·辛格恢复（§3.3，间隔23年）；1818年与英国订约而终（I2）')

# ======================================================================================================================
# Uncertain dates: early-medieval start dates are approximate
# ======================================================================================================================
for pid in ['P00244', 'P00249', 'P00251', 'P00255', 'P00269', 'P00271', 'P00279', 'P00291', 'P00295', 'P00300', 'P00310',
            'P00351', 'P00357', 'P00371', 'P00419', 'P00465', 'P00467', 'P00479', 'P00512', 'P00530']:
    s = d.spans(pid)[0]
    if s['start_precision'] in ('', 'exact'):
        d.set_span(pid, 1, start_precision='circa', source=s['source'] or W)
d.save()
